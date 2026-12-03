import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import judge
from update_readme import START, END


ITEM = {'source': 'rel:o/r', 'key': '1', 'title': 'release', 'url': 'https://github.com/o/r/releases/1'}


def result(status='complete'):
    return {'summary': '検証結果', 'candidates': [{
        'id': judge.identity(ITEM), 'decision': '要検討', 'verification_status': status,
        'change': '更新内容', 'reason': '[推論] 根拠に基づく評価', 'environment': 'GPU',
        'claims': ['投稿者の主張'], 'negative': [], 'unknowns': ['独立再現'], 'next_action': '実測',
        'sources': [{'url': ITEM['url'], 'checked_at': '2026-12-03T00:00:00+00:00', 'finding': 'リリース確認'}]
    }]}


class Judge(unittest.TestCase):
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
            with patch('judge.subprocess.run', side_effect=self.fake_codex) as execute:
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
            with patch('judge.subprocess.run', return_value=subprocess.CompletedProcess([], 1)):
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
            with patch('judge.subprocess.run', side_effect=failed):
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
                with patch('judge.subprocess.run', side_effect=execute):
                    self.assertEqual(judge.run(base, 'codex'), 0)
                fetch.assert_called_once_with('Qwen/example')

    def test_prepare_does_not_invoke_codex_or_update_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); self.setup_base(base)
            with patch('judge.subprocess.run') as execute:
                self.assertEqual(judge.run(base, None, prepare_only=True), 0)
                execute.assert_not_called()
            self.assertFalse((base/'state/reviewed.json').exists())


if __name__ == '__main__':
    unittest.main()
