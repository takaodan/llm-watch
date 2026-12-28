import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
from email.message import Message
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import post_chatbot  # noqa: E402


class TestPostChatbotUnit(unittest.TestCase):
    def test_extract_session_cookie_with_secure_flag(self):
        headers = [
            "other=xyz; Path=/",
            "chabot_session=tok_98765; Path=/; Secure; HttpOnly; SameSite=Strict",
        ]
        self.assertEqual(post_chatbot.extract_session_cookie(headers), ("chabot_session", "tok_98765"))

    def test_extract_dev_session_cookie(self):
        headers = [
            "chabot_dev_session=dev_tok_111; Path=/; HttpOnly; SameSite=Strict",
        ]
        self.assertEqual(post_chatbot.extract_session_cookie(headers), ("chabot_dev_session", "dev_tok_111"))

    def test_extract_session_cookie_missing_raises(self):
        with self.assertRaises(RuntimeError):
            post_chatbot.extract_session_cookie(["other=xyz; Path=/"])

    def test_build_single_item_body(self):
        item = {
            "kind": "arXiv",
            "title": "Test Paper",
            "url": "https://arxiv.org/abs/2612.00001",
            "event_time": "2026-12-15T09:00:00Z",
            "fetched": "2026-12-15T10:00:00+00:00",
        }
        body = post_chatbot.build_single_item_body(item)
        self.assertIn("### [arXiv] Test Paper", body)
        self.assertIn("https://arxiv.org/abs/2612.00001", body)
        self.assertLessEqual(len(body), post_chatbot.MAX_BODY_CHARS)

    def test_build_post_bodies_splits_under_5000_chars(self):
        items = [
            {
                "source": "arxiv",
                "key": f"id-{i}",
                "kind": "arXiv",
                "title": f"Paper title {i} " + ("x" * 120),
                "url": f"https://arxiv.org/abs/2612.{10000 + i}",
                "event_time": "2026-12-15T09:00:00Z",
            }
            for i in range(60)
        ]
        bodies = post_chatbot.build_post_bodies("2026-12-15T09:00:01+00:00", items)
        self.assertGreater(len(bodies), 1)
        for body in bodies:
            self.assertLessEqual(len(body), post_chatbot.MAX_BODY_CHARS)
            self.assertTrue(body.strip())


class TestPostChatbotHttpFlow(unittest.TestCase):
    def setUp(self):
        self.recorded = []
        recorded = self.recorded

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8")
                recorded.append(
                    {
                        "method": "POST",
                        "path": self.path,
                        "headers": {k.lower(): v for k, v in self.headers.items()},
                        "body": json.loads(raw),
                    }
                )
                if self.path == "/api/auth/login":
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header(
                        "Set-Cookie",
                        "chabot_session=secret_sess_123; Path=/; Secure; HttpOnly; SameSite=Strict",
                    )
                    self.end_headers()
                    self.wfile.write(b'{"ok": true}')
                elif self.path == "/api/rooms/7/posts":
                    self.send_response(201)
                    self.send_header("Content-Type", "application/json")
                    self.end_headers()
                    self.wfile.write(b'{"id": 101, "roomId": 7, "userId": 2, "parentPostId": null}')
                else:
                    self.send_response(404)
                    self.end_headers()

            def log_message(self, format, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def test_login_and_post_headers_and_state_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "reports").mkdir()
            (base / "state").mkdir()
            reviewed_before = '{"reviewed": {"existing": true}}\n'
            (base / "state" / "reviewed.json").write_text(reviewed_before, encoding="utf-8")
            (base / "reports" / "items.jsonl").write_text(
                json.dumps(
                    {
                        "source": "rel:ollama/ollama",
                        "key": "v1.0.0",
                        "title": "v1.0.0",
                        "url": "https://github.com/ollama/ollama/releases/tag/v1.0.0",
                        "kind": "GitHub release: ollama/ollama",
                        "event_time": "2026-12-15T09:00:00Z",
                        "fetched": "2026-12-15T10:00:00+00:00",
                    },
                    ensure_ascii=False,
                )
                + "\n",
                encoding="utf-8",
            )

            orig_base = post_chatbot.BASE
            post_chatbot.BASE = base
            try:
                base_url = f"http://127.0.0.1:{self.port}"
                session_cookie = post_chatbot.login(base_url, "bot_user", "very_long_password_123")
                self.assertEqual(session_cookie, ("chabot_session", "secret_sess_123"))

                _, items = post_chatbot.load_latest_items(post_chatbot.items_path(base))
                bodies = post_chatbot.build_post_bodies(items[0]["fetched"], items)
                res = post_chatbot.post_to_room(base_url, session_cookie, 7, bodies[0])
                self.assertEqual(res["id"], 101)

                sent_file = post_chatbot.sent_state_path(base, "dev")
                post_chatbot.save_sent_keys(sent_file, {post_chatbot.item_identity(items[0])})
            finally:
                post_chatbot.BASE = orig_base

            # ログインと投稿のヘッダー検証
            self.assertEqual(len(self.recorded), 2)
            login_req, post_req = self.recorded
            for req in (login_req, post_req):
                self.assertEqual(req["headers"].get("content-type"), "application/json")
                self.assertEqual(req["headers"].get("x-chabot-request"), "1")
                self.assertNotIn("origin", req["headers"])
            self.assertEqual(login_req["body"], {"loginId": "bot_user", "password": "very_long_password_123"})
            self.assertEqual(post_req["headers"].get("cookie"), "chabot_session=secret_sess_123")
            self.assertIn("body", post_req["body"])

            # GitHub README 側の state/reviewed.json に干渉していないこと
            self.assertEqual((base / "state" / "reviewed.json").read_text(encoding="utf-8"), reviewed_before)
            sent_data = json.loads((base / "state" / "chatbot_sent.dev.json").read_text(encoding="utf-8"))
            self.assertEqual(sent_data["sent"], ["rel:ollama/ollama|v1.0.0"])

    def test_main_sleeps_interval_between_per_item_posts(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "reports").mkdir()
            (base / "state").mkdir()
            items = [
                {
                    "source": "rel:ollama/ollama",
                    "key": f"v1.0.{i}",
                    "title": f"v1.0.{i}",
                    "url": f"https://github.com/ollama/ollama/releases/tag/v1.0.{i}",
                    "kind": "GitHub release: ollama/ollama",
                    "event_time": "2026-12-15T09:00:00Z",
                    "fetched": "2026-12-15T10:00:00+00:00",
                }
                for i in range(2)
            ]
            (base / "reports" / "items.jsonl").write_text(
                "\n".join(json.dumps(it, ensure_ascii=False) for it in items) + "\n",
                encoding="utf-8",
            )

            orig_base = post_chatbot.BASE
            post_chatbot.BASE = base
            try:
                argv = [
                    "post_chatbot.py",
                    "--env", "prod",
                    "--base-url", f"http://127.0.0.1:{self.port}",
                    "--login-id", "bot_user",
                    "--password", "very_long_password_123",
                    "--room-id", "7",
                    "--interval", "20",
                    "--no-enrich",
                ]
                with mock.patch.object(sys, "argv", argv), mock.patch("post_chatbot.time.sleep") as mock_sleep:
                    rc = post_chatbot.main()
                self.assertEqual(rc, 0)
                mock_sleep.assert_called_once_with(20.0)
            finally:
                post_chatbot.BASE = orig_base

    def test_env_profiles_and_dotenv_switching(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / ".env.dev").write_text(
                'export CHATBOT_BASE_URL="http://api:3000"\nCHATBOT_ROOM_ID="20"\n',
                encoding="utf-8",
            )
            (base / ".env.prod").write_text(
                'CHATBOT_BASE_URL="http://127.0.0.1:3001"\nCHATBOT_ROOM_ID="99"\n',
                encoding="utf-8",
            )

            clean_env = {k: v for k, v in os.environ.items() if not k.startswith("CHATBOT_")}
            with mock.patch.dict(os.environ, clean_env, clear=True):
                post_chatbot.load_env_profile_files(base, "dev")
                dev_cfg = post_chatbot.resolve_runtime_config("dev")
                self.assertEqual(dev_cfg["base_url"], "http://api:3000")
                self.assertEqual(dev_cfg["cookie_name"], "chabot_dev_session")
                self.assertEqual(dev_cfg["room_id"], "20")

            with mock.patch.dict(os.environ, clean_env, clear=True):
                post_chatbot.load_env_profile_files(base, "prod")
                prod_cfg = post_chatbot.resolve_runtime_config("prod")
                self.assertEqual(prod_cfg["base_url"], "http://127.0.0.1:3001")
                self.assertEqual(prod_cfg["cookie_name"], "chabot_session")
                self.assertEqual(prod_cfg["room_id"], "99")

            self.assertNotEqual(
                post_chatbot.sent_state_path(base, "dev"),
                post_chatbot.sent_state_path(base, "prod"),
            )

    def test_enrich_item_for_github_release_pr_hf_and_arxiv(self):
        # GitHub Release
        with mock.patch("llm_watch.enrichment._fetch_text") as mock_fetch:
            mock_fetch.return_value = json.dumps({
                "prerelease": False,
                "name": "v1.2.3 Release",
                "body": "Added Qwen4 support and CUDA fixes.",
            })
            detail = post_chatbot.enrich_item({
                "source": "rel:ollama/ollama",
                "url": "https://github.com/ollama/ollama/releases/tag/v1.2.3",
                "key": "tag",
            })
            self.assertTrue(any("v1.2.3 Release" in f for f in detail["facts"]))
            self.assertIn("Added Qwen4 support", detail["excerpt"])

        # GitHub PR
        with mock.patch("llm_watch.enrichment._fetch_text") as mock_fetch:
            mock_fetch.return_value = json.dumps({
                "state": "open",
                "merged": False,
                "draft": True,
                "labels": [{"name": "enhancement"}],
                "changed_files": 4,
                "additions": 120,
                "deletions": 15,
                "body": "Implements new parser.",
            })
            detail = post_chatbot.enrich_item({
                "source": "pr:ollama/ollama",
                "url": "https://github.com/ollama/ollama/pull/999",
                "key": "999",
            })
            self.assertTrue(any("open (draft)" in f for f in detail["facts"]))
            self.assertTrue(any("変更ファイル数: 4件 (+120 / -15)" in f for f in detail["facts"]))
            self.assertIn("Implements new parser.", detail["excerpt"])

        # arXiv
        arxiv_xml = """<?xml version="1.0"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry>
            <author><name>Alice</name></author>
            <category term="cs.CL"/>
            <summary>We propose a fast quantization method.</summary>
          </entry>
        </feed>"""
        with mock.patch("llm_watch.enrichment._fetch_text", return_value=arxiv_xml):
            detail = post_chatbot.enrich_item({
                "source": "arxiv",
                "url": "http://arxiv.org/abs/2612.22802v1",
                "key": "http://arxiv.org/abs/2612.22802v1",
            })
            self.assertTrue(any("Alice" in f for f in detail["facts"]))
            self.assertIn("We propose a fast quantization method.", detail["excerpt"])

        # HF
        with mock.patch("llm_watch.enrichment.fetch_hf_api", return_value=("https://huggingface.co/api/models/Qwen/X", {
            "tags": ["license:apache-2.0"],
            "safetensors": {"total": 4000000000},
            "siblings": [{"rfilename": "model.gguf"}],
            "pipeline_tag": "text-generation",
        })), mock.patch("llm_watch.enrichment._fetch_text", return_value="---\nlicense: apache-2.0\n---\n# Model Card\nFast 4B model."):
            detail = post_chatbot.enrich_item({
                "source": "hf:Qwen",
                "url": "https://huggingface.co/Qwen/X",
                "key": "Qwen/X",
            })
            self.assertTrue(any("license:apache-2.0" in f for f in detail["facts"]))
            self.assertTrue(any("4,000,000,000" in f for f in detail["facts"]))
            self.assertIn("Fast 4B model.", detail["excerpt"])

        # GitHub Release 404 はエラー表示しない
        err_404 = urllib.error.HTTPError("https://example.com", 404, "Not Found", Message(), None)
        with mock.patch("llm_watch.enrichment._fetch_text", side_effect=err_404):
            detail = post_chatbot.enrich_item({
                "source": "rel:ggml-org/llama.cpp",
                "url": "https://github.com/ggml-org/llama.cpp/releases/tag/b13313",
                "key": "tag",
            })
            self.assertEqual(detail["facts"], [])
            self.assertEqual(detail["excerpt"], "")

    def test_load_latest_judgments_merges_input_and_filters_failed(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            ok_dir = base / "reports" / "judgments" / "2026-12-16T180000+0900-aaaa"
            fail_dir = base / "reports" / "judgments" / "2026-12-16T190000+0900-bbbb"
            ok_dir.mkdir(parents=True)
            fail_dir.mkdir(parents=True)
            (fail_dir / "manifest.json").write_text('{"run_id": "bbbb", "status": "failed"}', encoding="utf-8")
            (fail_dir / "input.json").write_text("[]", encoding="utf-8")
            (fail_dir / "result.json").write_text('{"candidates": []}', encoding="utf-8")

            (ok_dir / "manifest.json").write_text('{"run_id": "aaaa", "status": "partial", "backend": "agy"}', encoding="utf-8")
            (ok_dir / "input.json").write_text(json.dumps([
                {"source": "hf:org", "key": "org/m1", "kind": "HF repo: org", "title": "Model 1", "url": "https://huggingface.co/org/m1", "event_time": "2026-12-15T00:00:00Z"},
                {"source": "hf:org", "key": "org/m2", "kind": "HF repo: org", "title": "Model 2", "url": "https://huggingface.co/org/m2"},
            ]), encoding="utf-8")
            (ok_dir / "result.json").write_text(json.dumps({
                "summary": "s",
                "candidates": [
                    {"id": "hf:org|org/m1", "decision": "要実測", "verification_status": "complete", "change": "c1", "reason": "r1", "environment": "e1", "negative": [], "unknowns": [], "next_action": "n1", "sources": []},
                    {"id": "hf:org|org/m2", "decision": "保留", "verification_status": "failed", "change": "c2", "reason": "r2", "environment": "e2", "negative": [], "unknowns": [], "next_action": "n2", "sources": []},
                ],
            }), encoding="utf-8")

            manifest, merged = post_chatbot.load_latest_judgments(base)
            if manifest is None:
                self.fail("完了した検証の実行記録がありません")
            self.assertEqual(manifest["run_id"], "aaaa")
            self.assertEqual(len(merged), 1)
            self.assertEqual(merged[0]["title"], "Model 1")
            self.assertEqual(merged[0]["url"], "https://huggingface.co/org/m1")
            self.assertEqual(merged[0]["decision"], "要実測")

    def test_build_judgment_post_body_guardrails(self):
        entry = {
            "id": "hf:org|org/m1",
            "kind": "HF repo: org",
            "title": "Model 1",
            "url": "https://huggingface.co/org/m1",
            "event_time": "2026-12-15T00:00:00Z",
            "run_id": "2026-12-16T180000+0900-aaaa",
            "decision": "要実測",
            "change": "[事実] 重み公開（https://huggingface.co/org/m1/raw/main/README.md , 2026-12-16）。" + ("あ" * 400),
            "reason": "[推論] 検証価値あり。" + ("い" * 400),
            "environment": "GPU 16GB。" + ("う" * 300),
            "negative": ["制限1", "制限2", "制限3"],
            "unknowns": ["未確認1", "未確認2", "未確認3"],
            "next_action": "ベンチ実行",
            "sources": [
                {"url": "https://example.com/1"},
                {"url": "https://example.com/2"},
                {"url": "https://example.com/3"},
            ],
        }
        body = post_chatbot.build_judgment_post_body(entry, max_chars=900)
        self.assertLessEqual(len(body), 900)
        self.assertIn("🟢 [要実測] Model 1 (HF repo: org)", body)
        self.assertNotIn("https://huggingface.co/org/m1/raw/main/README.md", body)
        summary_line = [ln for ln in body.splitlines() if ln.startswith("- **概要**:")][0]
        self.assertNotIn("2026-12-16", summary_line)

        excluded = dict(entry, decision="対象外", reason="気象モデルのため対象外")
        excluded_body = post_chatbot.build_judgment_post_body(excluded, max_chars=900)
        self.assertIn("🔴 [対象外] Model 1", excluded_body)
        self.assertLess(len(excluded_body), 350)

    def test_login_failure_skips_enrich_and_returns_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "reports").mkdir()
            (base / "state").mkdir()
            (base / "reports" / "items.jsonl").write_text(
                json.dumps({
                    "source": "arxiv", "key": "2612.99999", "kind": "arXiv",
                    "title": "Test", "url": "https://arxiv.org/abs/2612.99999",
                    "fetched": "2026-12-19T00:00:00+00:00",
                }) + "\n",
                encoding="utf-8",
            )
            with mock.patch.object(post_chatbot, "BASE", base), \
                 mock.patch.object(post_chatbot, "login", side_effect=RuntimeError("Connection refused")), \
                 mock.patch.object(post_chatbot, "enrich_item") as enrich, \
                 mock.patch.object(sys, "argv", [
                     "post_chatbot.py", "--env", "dev", "--login-id", "u", "--password", "p", "--room-id", "21"
                 ]):
                rc = post_chatbot.main()
            self.assertEqual(rc, 1)
            enrich.assert_not_called()


if __name__ == "__main__":
    unittest.main()
