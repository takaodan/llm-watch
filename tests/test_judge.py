import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import judge
from update_readme import render, START, END, SAMPLE_START, SAMPLE_END


ITEM = {'source': 'rel:o/r', 'key': '1', 'title': 'release', 'url': 'https://github.com/o/r/releases/1'}


def result(status='complete'):
    return {'summary': '検証結果', 'candidates': [{
        'id': judge.identity(ITEM), 'decision': '要検討', 'verification_status': status,
        'change': '更新内容', 'reason': '[推論] 根拠に基づく評価', 'environment': 'GPU',
        'claims': ['投稿者の主張'], 'negative': [], 'unknowns': ['第三者による再現'], 'next_action': '実測',
        'sources': [{'url': ITEM['url'], 'checked_at': '2026-12-03T00:00:00+00:00', 'finding': 'リリース確認'}]
    }]}


class Judge(unittest.TestCase):
    def test_latest_three_follow_detection_then_event_time(self):
        times = [
            ('2026-12-01T10:00:00+09:00', None),
            ('2026-12-01T03:00:00Z', '2026-12-01T01:00:00Z'),
            ('2026-12-01T12:00:00+09:00', '2026-12-01T02:00:00Z'),
            ('2026-12-01T04:00:00Z', None),
            (None, None),
        ]
        items = [dict(ITEM, key=str(i), title=f'item-{i}', fetched=f, event_time=e)
                 for i, (f, e) in enumerate(times)]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'items.jsonl'
            path.write_text(''.join(json.dumps(it) + '\n' for it in items))
            selected = judge.pending_items(path, {}, newest_first=True)
            self.assertEqual([it['key'] for it in selected], ['3', '2', '1', '0', '4'])
        data = result()
        data['candidates'] = [dict(data['candidates'][0], id=judge.identity(it))
                              for it in items]
        summary, detail, _ = judge.render_reports(data, items, 'run', judge.datetime.now(judge.JST))
        page = render(SAMPLE_START + SAMPLE_END + START + END, START + summary + END)
        sample = page.split(SAMPLE_END)[0]
        self.assertEqual([line.split(']')[0] for line in sample.splitlines()
                          if line.startswith('| New [')],
                         ['| New [item-3', '| New [item-2', '| New [item-1'])
        self.assertLess(detail.index('New · item-3'), detail.index('New · item-2'))

    def test_japanese_punctuation_is_not_part_of_link(self):
        text = '[事実] 更新（https://github.com/o/r/pull/123、取得日2026-12-03）。'
        rendered = judge.prose(text)
        self.assertIn('[出典](https://github.com/o/r/pull/123)', rendered)
        self.assertNotIn('/123、', rendered)
        self.assertIn('取得日2026-12-03', rendered)
        cell = judge.brief(text, 30)
        self.assertNotIn('https://', cell)
        self.assertNotIn('取得日', cell)

    def test_adjacent_japanese_text_does_not_join_urls(self):
        text = 'https://huggingface.co/Amazon-FMR/ErgoとGGUF参照先https://huggingface.co/ggml-org/Ergo-GGUFを提示'
        rendered = judge.prose(text)
        self.assertIn('[出典](https://huggingface.co/Amazon-FMR/Ergo)とGGUF参照先', rendered)
        self.assertIn('[出典](https://huggingface.co/ggml-org/Ergo-GGUF)を提示', rendered)

    def setup_base(self, base):
        for directory in ('state', 'logs', 'prompts', 'schemas', 'reports'):
            (base/directory).mkdir()
        (base/'prompts/judge.txt').write_text('検証指示')
        (base/'schemas/judgment.schema.json').write_text('{}')
        (base/'README.md').write_text('手動タイトル\n'+START+'\n旧結果\n'+END+'\n手動説明')
        (base/'reports/README.md').write_text('# 検証\n'+START+'\n旧結果\n'+END+'\n\n## 検証履歴\n\n| 日付 | 対象 | 結果 |\n| --- | --- | --- |\n| 過去 | 1件 | 過去の結果 |\n')
        (base/'reports/items.jsonl').write_text(json.dumps(ITEM)+'\n'+json.dumps(ITEM)+'\n')

    def fake_codex(self, command, **kwargs):
        Path(command[command.index('-o')+1]).write_text(json.dumps(result()))
        return subprocess.CompletedProcess(command, 0)

    def test_success_then_no_pending_preserves_manual_and_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            with patch('llm_watch.backends.subprocess.run', side_effect=self.fake_codex) as execute:
                self.assertEqual(judge.run(base, 'codex'), 0)
                self.assertEqual(judge.run(base, 'codex'), 0)
                execute.assert_called_once()
            readme = (base/'README.md').read_text()
            self.assertTrue(readme.startswith('手動タイトル\n'+START))
            self.assertTrue(readme.endswith(END+'\n手動説明'))
            self.assertIn('過去の結果', (base/'reports/README.md').read_text())
            self.assertIn(judge.identity(ITEM), json.loads((base/'state/reviewed.json').read_text())['reviewed'])

    def test_failure_preserves_reports_and_retries(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            original = (base/'README.md').read_bytes()
            report = (base/'reports/README.md').read_bytes()
            with patch('llm_watch.backends.subprocess.run', return_value=subprocess.CompletedProcess([], 1)):
                with self.assertRaises(RuntimeError): judge.run(base, 'codex')
            self.assertEqual((base/'README.md').read_bytes(), original)
            self.assertEqual((base/'reports/README.md').read_bytes(), report)
            self.assertFalse((base/'state/reviewed.json').exists())
            self.assertEqual(len(judge.pending_items(base/'reports/items.jsonl', {})), 1)

    def test_rejects_wrong_ids_and_missing_evidence(self):
        data = result(); data['candidates'][0]['id'] = 'other'
        with self.assertRaises(ValueError): judge.validate_result(data, [ITEM])
        data = result(); data['candidates'][0]['sources'] = []
        with self.assertRaises(ValueError): judge.validate_result(data, [ITEM])

    def test_failed_candidate_is_retryable(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            def failed(command, **kwargs):
                Path(command[command.index('-o')+1]).write_text(json.dumps(result('failed')))
                return subprocess.CompletedProcess(command, 0)
            with patch('llm_watch.backends.subprocess.run', side_effect=failed):
                with self.assertRaises(RuntimeError):
                    judge.run(base, 'codex')
            self.assertFalse((base/'state/reviewed.json').exists())
            self.assertEqual(len(judge.pending_items(base/'reports/items.jsonl', {})), 1)


    def test_hf_metadata_is_forwarded_to_codex(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            hf = dict(ITEM, source='hf:Qwen', key='Qwen/example')
            (base/'reports/items.jsonl').write_text(json.dumps(hf)+'\n')
            def execute(command, **kwargs):
                work = Path(command[command.index('-C')+1])
                self.assertIn('Qwen/example', (work/'verify.jsonl').read_text())
                data = result(); data['candidates'][0]['id'] = judge.identity(hf)
                Path(command[command.index('-o')+1]).write_text(json.dumps(data))
                return subprocess.CompletedProcess(command, 0)
            with patch('verify.fetch', return_value=('https://huggingface.co/api/models/Qwen/example', {})) as fetch:
                with patch('llm_watch.backends.subprocess.run', side_effect=execute):
                    self.assertEqual(judge.run(base, 'codex'), 0)
                fetch.assert_called_once_with('Qwen/example')

    def test_prepare_does_not_invoke_codex_or_update_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            with patch('llm_watch.backends.subprocess.run') as execute:
                self.assertEqual(judge.run(base, None, prepare_only=True), 0)
                execute.assert_not_called()
            self.assertFalse((base/'state/reviewed.json').exists())

    def test_extract_json_object_handles_fences_and_prose(self):
        raw = '前置き\n```json\n{"summary": "ok", "candidates": []}\n```\n後書き'
        self.assertEqual(judge.extract_json_object(raw), {'summary': 'ok', 'candidates': []})
        with self.assertRaises(ValueError):
            judge.extract_json_object('not json')
        with self.assertRaises(ValueError):
            judge.extract_json_object('[1, 2, 3]')

    def test_gemini_backend_runs_and_records_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            (base/'README.md').write_text(
                '手動タイトル\n' + START + '\n旧結果\n' + END + '\n'
                + SAMPLE_START + '\n旧サンプル\n' + SAMPLE_END + '\n手動説明'
            )
            items = [dict(ITEM, key=str(i), title=f'release-{i}', url=f'https://github.com/o/r/releases/{i}')
                     for i in (1, 2, 3)]
            (base/'reports/items.jsonl').write_text('\n'.join(json.dumps(it) for it in items) + '\n')

            def fake_gemini(command, **kwargs):
                self.assertEqual(command[0], 'gemini')
                self.assertIn('--output-format', command)
                self.assertIn('json', command)
                self.assertIn('-m', command)
                self.assertIn('gemini-2.5-pro', command)
                self.assertIn('input.json', (Path(kwargs['cwd']) / 'input.json').name)
                candidates = [dict(result()['candidates'][0], id=judge.identity(it)) for it in items]
                payload = {'response': '```json\n' + json.dumps({'summary': '検証結果', 'candidates': candidates}) + '\n```'}
                return subprocess.CompletedProcess(command, 0, stdout=json.dumps(payload))

            with patch('llm_watch.backends.subprocess.run', side_effect=fake_gemini) as execute:
                self.assertEqual(judge.run(base, 'gemini', backend='gemini', model='gemini-2.5-pro'), 0)
                execute.assert_called_once()
            manifests = list((base/'reports/judgments').glob('*/manifest.json'))
            self.assertEqual(len(manifests), 1)
            manifest = json.loads(manifests[0].read_text())
            self.assertEqual(manifest['backend'], 'gemini')
            self.assertEqual(manifest['model'], 'gemini-2.5-pro')
            reviewed = json.loads((base/'state/reviewed.json').read_text())['reviewed']
            for it in items:
                self.assertIn(judge.identity(it), reviewed)

    def test_gemini_backend_error_in_envelope_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            err_proc = subprocess.CompletedProcess(['gemini'], 0, stdout=json.dumps({'error': {'message': 'quota'}}))
            with patch('llm_watch.backends.subprocess.run', return_value=err_proc):
                with self.assertRaises(RuntimeError):
                    judge.run(base, 'gemini', backend='gemini')
            self.assertFalse((base/'state/reviewed.json').exists())

    def test_agy_backend_runs_with_structured_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            (base/'README.md').write_text(
                '手動タイトル\n' + START + '\n旧結果\n' + END + '\n'
                + SAMPLE_START + '\n旧サンプル\n' + SAMPLE_END + '\n手動説明'
            )
            items = [dict(ITEM, key=str(i), title=f'release-{i}', url=f'https://github.com/o/r/releases/{i}')
                     for i in (1, 2, 3)]
            (base/'reports/items.jsonl').write_text('\n'.join(json.dumps(it) for it in items) + '\n')

            def fake_agy(command, **kwargs):
                self.assertEqual(command[0], 'agy')
                self.assertIn('--output-format', command)
                self.assertIn('--json-schema', command)
                self.assertIn('--print', command)
                candidates = [dict(result()['candidates'][0], id=judge.identity(it)) for it in items]
                payload = {'structured_output': {'summary': '検証結果', 'candidates': candidates}}
                return subprocess.CompletedProcess(command, 0, stdout=json.dumps(payload))

            with patch('llm_watch.backends.subprocess.run', side_effect=fake_agy) as execute:
                self.assertEqual(judge.run(base, 'agy', backend='agy'), 0)
                execute.assert_called_once()
            manifests = list((base/'reports/judgments').glob('*/manifest.json'))
            self.assertEqual(len(manifests), 1)
            manifest = json.loads(manifests[0].read_text())
            self.assertEqual(manifest['backend'], 'agy')

    def test_resolve_backend_binary_and_model(self):
        cfg = {'judge_backend': 'gemini', 'judge_model': 'gemini-2.5-pro'}
        with patch.dict('os.environ', {'GEMINI_BIN': '/custom/gemini', 'GEMINI_MODEL': 'gemini-2.5-flash',
                                       'AGY_BIN': '/custom/agy', 'AGY_MODEL': 'gemini-4-neon'}, clear=False):
            self.assertEqual(judge.resolve_backend(None, cfg), 'gemini')
            self.assertEqual(judge.resolve_backend('codex', cfg), 'codex')
            self.assertEqual(judge.resolve_backend_binary('gemini'), '/custom/gemini')
            self.assertEqual(judge.resolve_backend_binary('agy'), '/custom/agy')
            self.assertEqual(judge.resolve_model('gemini', None, cfg), 'gemini-2.5-flash')
            self.assertEqual(judge.resolve_model('gemini', 'gemini-2.5-pro', cfg), 'gemini-2.5-pro')
            self.assertEqual(judge.resolve_model('agy', None, cfg), 'gemini-4-neon')
        with patch.dict('os.environ', {}, clear=True):
            self.assertEqual(judge.resolve_backend(None, cfg), 'gemini')
            self.assertEqual(judge.resolve_model('gemini', None, cfg), 'gemini-2.5-pro')

    def test_since_hours_and_newest_first_filter_pending_items(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            old_it = dict(ITEM, key='old', fetched='2026-12-10T00:00:00+00:00')
            mid_it = dict(ITEM, key='mid', fetched='2026-12-17T01:00:00+00:00')
            new_it = dict(ITEM, key='new', fetched='2026-12-17T06:00:00+00:00')
            (base/'reports/items.jsonl').write_text(
                '\n'.join(json.dumps(x) for x in (old_it, mid_it, new_it)) + '\n'
            )
            now = judge.datetime.fromisoformat('2026-12-17T08:00:00+00:00')
            filtered = judge.pending_items(base/'reports/items.jsonl', {}, since_hours=24, newest_first=True, now=now)
            self.assertEqual([it['key'] for it in filtered], ['new', 'mid'])

    def test_consecutive_failures_auto_skip_after_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            (base/'README.md').write_text(
                '手動タイトル\n' + START + '\n旧結果\n' + END + '\n'
                + SAMPLE_START + '\n旧サンプル\n' + SAMPLE_END + '\n手動説明'
            )
            items = [dict(ITEM, key=str(i), title=f'release-{i}', url=f'https://github.com/o/r/releases/{i}')
                     for i in (1, 2, 3)]
            (base/'reports/items.jsonl').write_text('\n'.join(json.dumps(it) for it in items) + '\n')

            def partial_fail(command, **kwargs):
                cands = [dict(result()['candidates'][0], id=judge.identity(items[0])),
                         dict(result()['candidates'][0], id=judge.identity(items[1])),
                         dict(result('failed')['candidates'][0], id=judge.identity(items[2]))]
                payload = {'structured_output': {'summary': '検証結果', 'candidates': cands}}
                return subprocess.CompletedProcess(command, 0, stdout=json.dumps(payload))

            state_path = base/'state/reviewed.json'
            state_path.write_text(json.dumps({
                'reviewed': {},
                'failed_counts': {judge.identity(items[2]): judge.MAX_CONSECUTIVE_FAILURES - 1}
            }))
            with patch('llm_watch.backends.subprocess.run', side_effect=partial_fail):
                rc = judge.run(base, 'agy', backend='agy')
            self.assertEqual(rc, 2)
            state = json.loads(state_path.read_text())
            self.assertIn(judge.identity(items[2]), state['reviewed'])
            self.assertEqual(state['reviewed'][judge.identity(items[2])]['decision'], '自動スキップ(連続失敗)')


if __name__ == '__main__':
    unittest.main()
