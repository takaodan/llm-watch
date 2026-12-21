#!/usr/bin/env python3
"""Git synchronization for a dedicated, single-writer publication worktree."""
import argparse
import os
from pathlib import Path
import subprocess
import sys


NETWORK_TIMEOUT = 120


class PublicationConflict(RuntimeError):
    pass


class Publisher:
    def __init__(self, directory, branch):
        self.root = Path(directory).resolve()
        self.branch = branch
        if not (self.root / '.git').is_file():
            raise RuntimeError('A linked worktree is required')
        self.git('check-ref-format', '--branch', branch)
        if self.git('branch', '--show-current') != branch:
            raise RuntimeError('Unexpected publication branch')

    def git(self, *args):
        return subprocess.run(
            ['git', '--literal-pathspecs', *args], cwd=self.root,
            env={**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'LC_ALL': 'C'},
            timeout=NETWORK_TIMEOUT if args[0] in ('fetch', 'push') else None,
            check=True, encoding='utf-8', errors='replace',
            stdout=subprocess.PIPE).stdout.rstrip('\n')

    def clean(self):
        if self.git('status', '--porcelain', '--untracked-files=all'):
            raise RuntimeError(f'Dirty publication worktree: {self.root}')

    def fetch(self):
        self.git('fetch', '--no-tags', 'origin', 'refs/heads/' + self.branch)
        return self.git('rev-parse', 'FETCH_HEAD')

    def sync(self):
        self.clean()
        remote = self.fetch()
        self.git('merge', '--ff-only', remote)
        if self.git('rev-parse', 'HEAD') != remote:
            raise RuntimeError('Unexpected unpublished commits')

    def commit(self, message, paths):
        if not paths or self.git('diff', '--cached', '--name-only'):
            raise RuntimeError('Expected explicit paths and an empty index')
        for name in paths:
            path = self.root / name
            if not path.is_file() or path.resolve() != path or not path.is_relative_to(self.root):
                raise ValueError(f'Unsafe publication path: {name}')
        self.git('add', '--', *paths)
        if not self.git('diff', '--cached', '--name-only'):
            return False
        self.git('commit', '--only', '-m', message, '--', *paths)
        return True

    def push(self, on_rebase=None):
        """Retry once only for a confirmed non-fast-forward rejection."""
        self.clean()
        command = ('push', '--porcelain', 'origin', 'HEAD:refs/heads/' + self.branch)
        try:
            self.git(*command)
            return
        except subprocess.CalledProcessError as error:
            rejected = ('[rejected] (fetch first)', '[rejected] (non-fast-forward)')
            if not any(line.startswith('!\t') and line.endswith(rejected)
                       for line in (error.stdout or '').splitlines()):
                raise
            try:
                remote = self.fetch()
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as cause:
                raise error from cause
            if self.git('rev-list', '--count', 'HEAD..' + remote) == '0':
                raise

        self.git('merge-base', 'HEAD', remote)
        try:
            self.git('rebase', remote)
        except subprocess.CalledProcessError as exc:
            conflicts = self.git('diff', '--name-only', '--diff-filter=U')
            if not self.git('branch', '--show-current'):
                self.git('rebase', '--abort')
            if conflicts:
                raise PublicationConflict(f'Rebase conflict in {conflicts}; rebase aborted') from exc
            raise
        if on_rebase:
            on_rebase(self.git('rev-parse', 'HEAD'))
        self.git(*command)


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    for name in ('sync', 'publish'):
        command = commands.add_parser(name)
        command.add_argument('--worktree', required=True)
        command.add_argument('--branch', required=True)
        if name == 'publish':
            command.add_argument('--message', required=True)
            command.add_argument('--path', action='append', required=True)
    args = parser.parse_args(argv)
    publisher = Publisher(args.worktree, args.branch)
    if args.action == 'sync':
        publisher.sync()
    elif publisher.commit(args.message, args.path):
        publisher.push()


if __name__ == '__main__':
    alias = {'git-sync': 'sync', 'git-publish': 'publish'}.get(Path(sys.argv[0]).name)
    main(([alias] if alias else []) + sys.argv[1:])
