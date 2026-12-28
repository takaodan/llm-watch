"""Run verification only after syncing the independent reports branch."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if __package__:
    from .git_sync import Publisher, PublicationConflict
else:
    from git_sync import Publisher, PublicationConflict

BASE = Path(__file__).resolve().parents[1]
FILES = ('README.md', 'manifest.json', 'input.json', 'result.json', 'prompt.txt', 'verify.jsonl')


def replace_bytes(path, content):
    stream = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    temporary = Path(stream.name)
    try:
        with stream:
            stream.write(content)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def save(path, data):
    replace_bytes(path, (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))


def commit_report(repo, data, folder, source):
    index = repo.root / 'reports/README.md'
    target = repo.root / folder
    if index.resolve() != index or target.resolve() != target:
        raise ValueError('Unexpected symlink in report worktree')
    previous = index.read_bytes()
    if hashlib.sha256(previous).hexdigest() != data['previous']:
        raise PublicationConflict('Report history changed during verification')
    contents = {name: (source / name).read_bytes() for name in FILES}
    paths = ['reports/README.md', *(str(folder / name) for name in FILES)]
    head = repo.git('rev-parse', 'HEAD')
    target.mkdir(parents=True)  # Never reuse an existing run directory.
    created = []
    try:
        for name, content in contents.items():
            path = target / name
            with path.open('xb') as output:
                created.append(path)
                output.write(content)
        replace_bytes(index, data['report'].encode('utf-8'))
        if not repo.commit(f"Publish verification report ({data['run_id']})", paths):
            raise RuntimeError('Expected new report files')
    except (Exception, KeyboardInterrupt):
        # Do not undo a completed commit or touch unrelated worktree paths.
        if repo.git('rev-parse', 'HEAD') == head:
            if repo.git('diff', '--cached', '--name-only', '--', *paths):
                repo.git('restore', '--staged', '--', *paths)
            if index.read_bytes() != previous:
                replace_bytes(index, previous)
            for path in created:
                path.unlink(missing_ok=True)
            if not any(target.iterdir()):
                target.rmdir()
        raise


def publish(repo, pending):
    data = json.loads(pending.read_text(encoding='utf-8'))
    run = data['run_id']
    if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d{6}\+0900-[a-f0-9]{8}', run):
        raise ValueError('Invalid run ID')
    folder = Path('reports/judgments') / run
    source = BASE / folder
    if any((source / name).resolve() != source / name for name in FILES):
        raise ValueError('Unexpected symlink in source report')
    manifest = json.loads((source / 'manifest.json').read_text(encoding='utf-8'))
    if manifest['run_id'] != run or manifest['status'] not in ('complete', 'partial'):
        raise ValueError('Incomplete run')

    def remember(sha):
        data['commit'] = sha
        save(pending, data)

    repo.clean()
    head = repo.git('rev-parse', 'HEAD')
    if 'commit' in data:
        if data['commit'] != head:
            raise PublicationConflict('Pending commit differs from reports HEAD')
    elif (repo.root / folder).exists():
        # A previous process may have stopped between commit and saving its SHA.
        changed = set(repo.git('diff-tree', '--no-commit-id', '--name-only', '-r', 'HEAD').splitlines())
        expected = {'reports/README.md', *(str(folder / name) for name in FILES)}
        if (changed != expected
                or (repo.root / 'reports/README.md').read_bytes() != data['report'].encode('utf-8')
                or any((repo.root / folder / name).read_bytes() != (source / name).read_bytes()
                       for name in FILES)):
            raise PublicationConflict('Existing report does not match pending publication')
        remember(head)
    else:
        commit_report(repo, data, folder, source)
        remember(repo.git('rev-parse', 'HEAD'))
    repo.push(on_rebase=remember)
    pending.unlink()
    print(f'Published reports/{run}')


def main(args):
    state = BASE / 'state'
    pending = state / 'pending-report.json'
    conflict = state / 'publish-conflict.json'
    with (state / 'publish.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print('Publication already running', file=sys.stderr)
            return 3
        if conflict.exists():
            print(f'Publication paused. Manual resolution required: {conflict}', file=sys.stderr)
            return 4
        repo = Publisher(state / 'reports-worktree', 'reports')
        code = 0
        if not pending.exists():
            repo.sync()
            if args == ['--publish-only']:
                print('No pending report')
                return 0
            code = subprocess.run(
                [sys.executable, 'judge.py', *args], cwd=BASE,
                env={**os.environ, 'LLM_WATCH_PUBLICATION': str(repo.root)}).returncode
            print(f'judge_exit={code}')
        if code in (0, 2) and pending.exists():
            try:
                publish(repo, pending)
            except PublicationConflict as exc:
                save(conflict, {'reason': str(exc), 'head': repo.git('rev-parse', 'HEAD'),
                                'run_id': json.loads(pending.read_text(encoding='utf-8'))['run_id']})
                print(f'Publication conflict: {exc}. Manual resolution required: {conflict}', file=sys.stderr)
                return 4
        return code


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as exc:
        sys.exit(f'Report sync/publication failed: {exc}')
