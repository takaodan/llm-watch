import fcntl
import hashlib
import os
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from git_sync import Publisher, PublicationConflict
import publish_reports as cron


def git(root, *args):
    return subprocess.check_output(['git', *args], cwd=root, text=True).strip()


class Publication(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = base = Path(tmp.name)
        self.remote = base / 'remote.git'
        git(base, 'init', '-q', '--bare', str(self.remote))
        git(base, 'init', '-q', '-b', 'main')
        git(base, 'config', 'user.name', 'Test')
        git(base, 'config', 'user.email', 'test@example.org')
        git(base, 'remote', 'add', 'origin', str(self.remote))
        (base/'README.md').write_text('manual')
        git(base, 'add', 'README.md')
        git(base, 'commit', '-qm', 'seed')
        self.tree = base/'state/reports-worktree'
        git(base, 'worktree', 'add', '-qb', 'reports', str(self.tree))
        (self.tree/'reports').mkdir()
        (self.tree/'reports/README.md').write_text('old')
        self.repo = Publisher(self.tree, 'reports')
        self.repo.commit('index', ['reports/README.md'])
        self.repo.push()
        self.patch = patch.object(cron, 'BASE', base)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def test_judge_handoff(self):
        import judge
        from test_judge import Judge
        fixture = Judge()
        base = self.base / 'app'
        base.mkdir()
        fixture.setup_base(base)
        original = (base/'README.md').read_bytes()
        previous = '日本語の履歴\r\n'.encode('utf-8')
        (self.tree/'reports/README.md').write_bytes(previous)
        self.repo.commit('CRLF', ['reports/README.md'])
        self.repo.push()
        with patch('llm_watch.backends.subprocess.run', side_effect=fixture.fake_codex):
            self.assertEqual(judge.run(base, 'codex', publication=self.tree), 0)
        pending = json.loads((base/'state/pending-report.json').read_text(encoding='utf-8'))
        self.assertEqual(pending['previous'], hashlib.sha256(previous).hexdigest())
        with patch.object(cron, 'BASE', base):
            cron.publish(self.repo, base/'state/pending-report.json')
        self.assertEqual(original, (base/'README.md').read_bytes())
        index = git(self.remote, 'show', 'reports:reports/README.md')
        self.assertIn('検証履歴', index)
        self.assertIn('/blob/main/README.md', index)

    def test_no_pending_and_dirty_tree(self):
        self.assertEqual(cron.main(['--publish-only']), 0)
        (self.tree/'extra').write_text('private')
        with self.assertRaises(RuntimeError):
            cron.main([])
        with self.assertRaises(ValueError):
            self.repo.commit('unsafe', ['../README.md'])

    def prepare_pending(self):
        run = '2026-12-21T103001+0900-1234abcd'
        folder = self.base/'reports/judgments'/run
        folder.mkdir(parents=True)
        for name in (*cron.FILES, 'private.log'):
            (folder/name).write_text(json.dumps({'run_id': run, 'status': 'partial'}))
        pending = self.base/'state/pending-report.json'
        pending.write_text(json.dumps(dict(run_id=run, report='new',
                              previous=hashlib.sha256(b'old').hexdigest())))
        return pending

    def test_retry_without_judge(self):
        pending = self.prepare_pending()
        with patch.object(Publisher, 'push', side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                cron.main([])
        self.assertEqual(json.loads(pending.read_text())['commit'], self.repo.git('rev-parse', 'HEAD'))
        self.assertEqual(cron.main([]), 0)
        self.assertFalse(pending.exists())
        self.assertEqual(git(self.remote, 'show', 'reports:reports/README.md'), 'new')
        self.assertNotIn('private.log', git(self.remote, 'ls-tree', '-r', 'reports'))
        self.assertEqual((self.base/'README.md').read_text(), 'manual')

    def test_push_race_and_conflict(self):
        for name in ('other', 'README.md'):
            (self.tree/'README.md').write_text(name)
            self.repo.commit('local', ['README.md'])
            git(self.base, 'fetch', '-q', 'origin', 'reports')
            git(self.base, 'merge', '--ff-only', 'FETCH_HEAD')
            (self.base/name).write_text('remote')
            git(self.base, 'add', name)
            git(self.base, 'commit', '-qm', 'concurrent')
            git(self.base, 'push', '-q', 'origin', 'HEAD:reports')
            if name == 'other':
                self.repo.push()
                self.assertEqual((self.tree/name).read_text(), 'remote')
            else:
                with self.assertRaises(PublicationConflict):
                    self.repo.push()
                self.assertEqual(self.repo.git('branch', '--show-current'), 'reports')
                self.repo.clean()
                self.assertEqual(git(self.remote, 'show', 'reports:README.md'), 'remote')

    def test_failed_commit_restores_index_and_retries(self):
        pending = self.prepare_pending()
        head = self.repo.git('rev-parse', 'HEAD')
        def fail(repo, message, paths):
            repo.git('add', '--', *paths)
            raise RuntimeError('hook failed')
        with patch.object(Publisher, 'commit', fail):
            with self.assertRaisesRegex(RuntimeError, 'hook failed'):
                cron.main([])
        self.repo.clean()
        self.assertTrue(pending.exists())
        self.assertEqual(self.repo.git('rev-parse', 'HEAD'), head)
        self.assertEqual((self.tree/'reports/README.md').read_bytes(), b'old')
        self.assertEqual(cron.main([]), 0)

    def test_copy_interrupted(self):
        self.prepare_pending()
        original = Path.open
        def fail(path, *args, **kwargs):
            if path.name == 'manifest.json' and args == ('xb',):
                raise OSError('disk full')
            return original(path, *args, **kwargs)
        with patch.object(Path, 'open', fail):
            with self.assertRaisesRegex(OSError, 'disk full'):
                cron.main([])
        self.repo.clean()
        self.assertEqual(cron.main([]), 0)

    def test_stopped_after_commit(self):
        self.prepare_pending()
        with patch.object(cron, 'save', side_effect=OSError):
            with self.assertRaises(OSError):
                cron.main([])
        head = self.repo.git('rev-parse', 'HEAD')
        self.assertEqual(cron.main([]), 0)
        self.assertEqual(git(self.remote, 'rev-parse', 'reports'), head)

    def test_pause_on_history_conflict(self):
        pending = self.prepare_pending()
        (self.tree/'reports/README.md').write_text('edited')
        self.repo.commit('edit', ['reports/README.md'])
        self.assertEqual(cron.main([]), 4)
        self.assertTrue(pending.exists())
        self.assertTrue((self.base/'state/publish-conflict.json').exists())
        with patch.object(cron, 'publish') as publish:
            self.assertEqual(cron.main([]), 4)
            publish.assert_not_called()

    def test_rebase_conflict_pauses_cron(self):
        pending = self.prepare_pending()
        git(self.base, 'fetch', '-q', 'origin', 'reports')
        git(self.base, 'merge', '--ff-only', 'FETCH_HEAD')
        (self.base/'reports/README.md').write_text('concurrent')
        git(self.base, 'commit', '-qm', 'race', '--', 'reports/README.md')
        git(self.base, 'push', '-q', 'origin', 'HEAD:reports')
        self.assertEqual(cron.main([]), 4)
        self.repo.clean()
        self.assertTrue(pending.exists())
        with patch.object(Publisher, 'push') as push:
            self.assertEqual(cron.main([]), 4)
            push.assert_not_called()

    def test_lock(self):
        with (self.base/'state/publish.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.assertEqual(cron.main([]), 3)

    def test_retry_only_for_confirmed_remote_advance(self):
        for reason in ('', '!\tHEAD:refs/heads/reports\t[remote rejected] (GH007)',
                       '!\tHEAD:refs/heads/reports\t[rejected] (fetch first)'):
            failure = subprocess.CalledProcessError(1, 'push', output=reason)
            with patch.object(self.repo, 'clean'), patch.object(self.repo, 'fetch') as fetch, \
                 patch.object(self.repo, 'git', side_effect=[failure, '0']) as command:
                with self.assertRaises(subprocess.CalledProcessError) as result:
                    self.repo.push()
                self.assertIs(result.exception, failure)
                self.assertEqual(fetch.call_count, int('fetch first' in reason))
                self.assertEqual(sum(c.args[0] == 'push' for c in command.call_args_list), 1)

    def test_timeout_preserves_pending(self):
        pending = self.prepare_pending()
        with patch('git_sync.NETWORK_TIMEOUT', 0):
            with self.assertRaises(subprocess.TimeoutExpired):
                cron.main([])
        self.assertTrue(pending.exists())
        self.assertEqual(cron.main([]), 0)

    def test_cli(self):
        script = Path(cron.__file__).with_name('git_sync.py')
        args = ['--worktree', str(self.tree), '--branch', 'reports']
        self.assertEqual(subprocess.run([sys.executable, script, *args],
                                        stderr=subprocess.PIPE).returncode, 2)
        for action in ('sync', 'publish'):
            alias = self.base / ('git-' + action)
            alias.symlink_to(script)
            extra = [] if action == 'sync' else ['--message', 'test', '--path', 'README.md']
            for command in ([sys.executable, script, action], [alias]):
                subprocess.run([*command, *args, *extra], check=True,
                               env={**os.environ, 'LANG': 'C', 'PYTHONUTF8': '1'})

    def test_rebased_commit_survives_second_push_failure(self):
        pending = self.prepare_pending()
        git(self.base, 'fetch', '-q', 'origin', 'reports')
        git(self.base, 'merge', '--ff-only', 'FETCH_HEAD')
        (self.base/'other').write_text('other')
        git(self.base, 'add', 'other')
        git(self.base, 'commit', '-qm', 'other')
        git(self.base, 'push', '-q', 'origin', 'HEAD:reports')
        original = Publisher.git
        pushes = []
        def fail_second(repo, *args):
            if args[0] == 'push':
                pushes.append(args)
                if len(pushes) == 2:
                    raise subprocess.TimeoutExpired('push', 120)
            return original(repo, *args)
        with patch.object(Publisher, 'git', fail_second):
            with self.assertRaises(subprocess.TimeoutExpired):
                cron.main([])
        head = self.repo.git('rev-parse', 'HEAD')
        self.assertEqual(json.loads(pending.read_bytes())['commit'], head)
        self.assertEqual(cron.main([]), 0)
        self.assertEqual(git(self.remote, 'rev-parse', 'reports'), head)

    def test_cron_shell_in_c_locale(self):
        import shutil
        root = Path(cron.__file__).resolve().parents[1]
        (self.base/'scripts').mkdir()
        for name in ('run_judge_cron.sh', 'scripts/git_sync.py', 'scripts/publish_reports.py'):
            shutil.copy(root/name, self.base/name)
        pending = self.prepare_pending()
        data = json.loads(pending.read_bytes())
        data['report'] = '検証結果'
        cron.save(pending, data)
        subprocess.run(['bash', 'run_judge_cron.sh', '--publish-only'], cwd=self.base,
                       env={**os.environ, 'LANG': 'C', 'LC_ALL': 'C', 'PYTHONUTF8': '0'},
                       check=True)
        self.assertEqual(git(self.remote, 'show', 'reports:reports/README.md'), '検証結果')
        self.assertTrue((self.base/'logs/judge.log').read_bytes().endswith(b'exit=0\n'))
