import fcntl
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from unittest.mock import patch

import detect
import judge
import post_chatbot as chat


class RegressionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)

    def test_model_does_not_follow_a_different_backend(self):
        config: dict[str, str | dict[str, str]] = {'judge_backend': 'agy', 'judge_model': 'legacy'}
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(judge.resolve_model('codex', None, config))
            self.assertEqual(judge.resolve_model('agy', None, config), 'legacy')
            config['judge_models'] = {'codex': 'custom'}
            self.assertEqual(judge.resolve_model('codex', None, config), 'custom')

    def test_invalid_records_do_not_block_good_ones(self):
        path = self.base / 'items.jsonl'
        item = dict(source='test', key='1', title='ok', url='https://example.org')
        path.write_text('bad\n[]\n{}\n' + json.dumps(item))
        with redirect_stderr(io.StringIO()) as warnings:
            self.assertEqual(judge.pending_items(path, {}), [item])
            self.assertEqual(chat.load_latest_items(path)[1], [item])
        for n in (1, 2, 3):
            self.assertIn(f'items.jsonl:{n}', warnings.getvalue())

    def test_detection_lock(self):
        with (self.base / 'detect.lock').open('a') as lock, \
             patch.object(detect, 'STATE', self.base / 'seen.json'), \
             patch.object(detect, 'OUT', self.base / 'reports'):
            fcntl.flock(lock, fcntl.LOCK_EX)
            with self.assertRaises(BlockingIOError):
                detect.run({}, jobs=[])
            self.assertFalse(detect.STATE.exists())

    def test_resume_batch_after_second_part_fails(self):
        items = [dict(source='test', key=str(i), title=str(i)*3000,
                      url='https://example.org', kind='test') for i in range(2)]
        args = ['test', '--batch', '--interval', '0', '--login-id', 'test', '--password', 'test']
        with patch.object(chat, 'BASE', self.base), patch.dict(os.environ, {}, clear=True), \
             patch.object(chat, 'load_latest_items', return_value=(None, items)), \
             patch.object(chat, 'login'), patch.object(chat, 'resolve_room_id', return_value=1), \
             patch.object(chat, 'post_to_room', side_effect=[{}, RuntimeError('mock'), {}, {}]) as post, \
             patch.object(sys, 'argv', args):
            self.assertEqual(chat.main(), 1)
            self.assertEqual(chat.main(), 0)
        self.assertEqual(post.call_count, 3)
        self.assertIn('1'*100, post.call_args.args[-1])
        self.assertEqual(chat.load_sent_keys(chat.sent_state_path(self.base, 'dev')), {'test|0', 'test|1'})

    def test_schema_and_python_types_agree(self):
        from typing import get_args
        from llm_watch.models import Candidate, DECISIONS, Judgment, Source

        schema = json.loads((judge.BASE / 'schemas/judgment.schema.json').read_text())
        candidate = schema['properties']['candidates']['items']
        fields = candidate['properties']
        source = fields['sources']['items']
        for model, definition in ((Judgment, schema), (Candidate, candidate), (Source, source)):
            self.assertEqual(model.__required_keys__, set(definition['required']))
            self.assertEqual(model.__required_keys__, set(definition['properties']))
        self.assertEqual(list(DECISIONS), fields['decision']['enum'])
        statuses = get_args(Candidate.__annotations__['verification_status'])
        self.assertEqual(list(statuses), fields['verification_status']['enum'])

    def test_batch_membership_survives_clipping(self):
        items = [dict(key=str(i), title='新着' * n) for i, n in enumerate((5, 3, 5000, 7, 1))]
        units = chat.build_batch_units(None, items, max_chars=400)
        self.assertEqual([item for unit in units for item in unit.items], items)
        self.assertTrue(all(len(unit.body) <= 400 for unit in units))
        self.assertGreater(len(units), 1)
        self.assertLess(len(units), len(items))

    def test_recent_candidates_only_and_no_change_to_state(self):
        now = judge.datetime.fromisoformat('2026-12-26T10:30:00+09:00')
        path = self.base / 'items.jsonl'
        items = [dict(source='test', key=str(i), title='ok', url='https://example.org',
                      fetched=f'2026-12-25T10:{minute}:00+09:00')
                 for i, minute in enumerate((29, 30, 31))]
        path.write_text(''.join(json.dumps(item) + '\n' for item in items))
        reviewed = {'test|2': {}}
        self.assertEqual(judge.pending_items(path, reviewed, 24, True, now), [items[1]])
        self.assertEqual(reviewed, {'test|2': {}})

    def test_real_prompt_is_passed_to_backend(self):
        from llm_watch.backends import BACKEND_RUNNERS
        prompt = (judge.BASE / 'prompts/judge.txt').read_text()
        for name in ('input.json', 'verify.jsonl', 'checked_at', '第三者による再現', 'failed'):
            self.assertIn(name, prompt)
        (self.base / 'logs').mkdir()
        (self.base / 'verify.jsonl').touch()
        with patch.dict(BACKEND_RUNNERS, {'mock': lambda *args, **kwargs: args[3]}):
            passed = judge.execute_backend(self.base, self.base, [], prompt, 'mock', 'mock', 10, None)
        self.assertEqual(passed, prompt)

    def test_unexpected_cli_output_is_rejected(self):
        for response in ([], {'summary': 'ok', 'candidates': [None]},
                         {'summary': 'ok', 'candidates': [{'id': []}]}):
            with self.subTest(response=response), self.assertRaises(ValueError):
                judge.validate_result(response, [])

    def test_dry_run_never_logs_in_or_marks_items_sent(self):
        args = ['test', '--dry-run', '--no-enrich', '--source', 'items']
        item = dict(source='test', key='1', title='preview', url='https://example.org')
        with patch.object(chat, 'BASE', self.base), patch.dict(os.environ, {}, clear=True), \
             patch.object(chat, 'load_latest_items', return_value=(None, [item])), \
             patch.object(chat, 'login') as login, patch.object(chat, 'post_to_room') as post, \
             patch.object(sys, 'argv', args), patch.object(sys, 'stdout', io.StringIO()) as output:
            self.assertEqual(chat.main(), 0)
        self.assertIn('preview', output.getvalue())
        login.assert_not_called()
        post.assert_not_called()
        self.assertFalse(chat.sent_state_path(self.base, 'dev').exists())
