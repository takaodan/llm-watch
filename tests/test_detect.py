# 注意: フィクスチャは私(AI)が仕様の記憶から作った合成データ。実サービスの応答そのものではない。
import json
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import detect  # noqa: E402
import verify  # noqa: E402

ATOM = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>tag:github.com,2008:Repository/1/b1</id><updated>2026-12-01T00:00:00Z</updated>
<link rel="alternate" href="https://github.com/o/r/releases/tag/b1"/><title>b1</title></entry>
<entry><id>tag:github.com,2008:Repository/1/b2</id><updated>2026-12-02T00:00:00Z</updated>
<link rel="alternate" href="https://github.com/o/r/releases/tag/b2"/><title>b2</title></entry></feed>"""
ARX = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>http://arxiv.org/abs/0000.00001v1</id><published>2026-12-01T00:00:00Z</published>
<title>A  Small
 Model</title></entry></feed>"""
PRS = json.dumps([
    {"number": 1, "title": "Add support for X model", "html_url": "u1", "created_at": "t1"},
    {"number": 2, "title": "Fix typo", "html_url": "u2", "created_at": "t2"}]).encode()
HF = json.dumps([{"id": "Qwen/a", "createdAt": "t"}, {"id": "Qwen/b"}]).encode()


class Parse(unittest.TestCase):
    def test_atom(self):
        r = detect.parse_atom_releases(ATOM, "o/r")
        self.assertEqual([x["title"] for x in r], ["b1", "b2"])
        self.assertEqual(r[0]["url"], "https://github.com/o/r/releases/tag/b1")
        self.assertEqual(r[1]["event_time"], "2026-12-02T00:00:00Z")

    def test_arxiv_title_whitespace(self):
        self.assertEqual(detect.parse_arxiv(ARX)[0]["title"], "A Small Model")

    def test_pr_keyword_filter(self):
        r = detect.parse_prs(PRS, "o/r", ["support"])
        self.assertEqual([x["key"] for x in r], ["1"])

    def test_hf_missing_createdAt(self):
        r = detect.parse_hf(HF, "Qwen")
        self.assertEqual(r[1]["event_time"], "")
        self.assertEqual(r[0]["url"], "https://huggingface.co/Qwen/a")


class Run(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        paths = patch.multiple(detect, STATE=base / 'state/seen.json', OUT=base / 'reports')
        paths.start()
        self.addCleanup(paths.stop)
        self.items = [{"key": "k1", "title": "t1", "url": "u", "kind": "K", "event_time": "e"}]
        self.cfg = {"sleep_between_sources_sec": 0}

    def test_dedup_across_runs(self):
        jobs = [("s", lambda: self.items)]
        b1, ok1 = detect.run(self.cfg, jobs=jobs)
        b2, ok2 = detect.run(self.cfg, jobs=jobs)
        self.assertIn("[未検証] t1", b1)
        self.assertNotIn("[未検証] t1", b2)
        self.assertEqual((ok1, ok2), (1, 1))

    def test_baseline_suppresses_then_new_only(self):
        jobs = [("s", lambda: self.items)]
        b0, _ = detect.run(self.cfg, baseline=True, jobs=jobs)
        self.assertNotIn("[未検証]", b0)
        self.items.append({"key": "k2", "title": "t2", "url": "u", "kind": "K", "event_time": ""})
        b1, _ = detect.run(self.cfg, jobs=jobs)
        self.assertIn("[未検証] t2", b1)
        self.assertNotIn("[未検証] t1", b1)

    def test_all_fail_does_not_touch_state(self):
        def boom():
            raise RuntimeError("HTTP 403")
        b, ok = detect.run(self.cfg, jobs=[("s", boom)])
        self.assertEqual(ok, 0)
        self.assertIn("FAIL s: HTTP 403", b)
        self.assertFalse(detect.STATE.exists())

    def test_partial_fail_keeps_good_source(self):
        def boom():
            raise RuntimeError("x")
        b, ok = detect.run(self.cfg, jobs=[("bad", boom), ("good", lambda: self.items)])
        self.assertEqual(ok, 1)
        self.assertIn("FAIL bad", b)
        self.assertIn("[未検証] t1", b)


class Verify(unittest.TestCase):
    def test_summarize_missing_fields(self):
        s = verify.summarize("o/r", "url", {"tags": ["license:apache-2.0", "x"]}, "now")
        self.assertEqual(s["license_tags"], ["license:apache-2.0"])
        self.assertEqual(s["safetensors_total_params"], "未確認")
        self.assertFalse(s["gguf_in_repo"])

    def test_summarize_gguf_and_params(self):
        m = {"siblings": [{"rfilename": "a.Q4_K_M.gguf"}], "safetensors": {"total": 123}}
        s = verify.summarize("o/r", "url", m, "now")
        self.assertTrue(s["gguf_in_repo"])
        self.assertEqual(s["safetensors_total_params"], 123)


if __name__ == "__main__":
    unittest.main(verbosity=2)
