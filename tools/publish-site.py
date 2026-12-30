#!/usr/bin/env python3
"""Build the public Pages tree directly from the tested commit, including sparse checkouts."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = set("""
.nojekyll .well-known CNAME _headers _redirects about ads.txt app as categories
category contact css current-affairs data disclaimer download-app downloads ebooks
editorial-policy editorial-team exam-wise-mock-test exams feed.xml images js
leaderboard llms.txt manifest.webmanifest map mock-test previous-year privacy
privacy-policy robots.txt search short-notes sitemap.xml solar-system sources
submit sw.js terms topic trending updates
""".split())
REQUIRED = {'.well-known', '.nojekyll', 'index.html', 'as', 'CNAME', 'data', 'css', 'js',
            'topic', 'exams', 'mock-test', 'exam-wise-mock-test', 'current-affairs', 'sitemap.xml'}


def git(*args, data=None):
    return subprocess.check_output(['git', *args], input=data, cwd=ROOT)


def rev(ref):
    return git('rev-parse', '--verify', ref).decode().strip()


def public_tree(commit):
    entries = []
    kept = set()
    for item in git('ls-tree', '-z', commit).split(b'\0'):
        if not item:
            continue
        meta, name = item.split(b'\t', 1)
        name = name.decode('utf8')
        if name in PUBLIC or (b' blob ' in meta and not name.startswith('.') and
                              name.endswith(('.html', '.png', '.ico', '.svg', '.txt'))):
            entries.append(item + b'\0')
            kept.add(name)
    if REQUIRED - kept:
        raise ValueError(f'Incomplete site, missing {sorted(REQUIRED - kept)}')
    if git('show', commit + ':CNAME').strip() != b'axomexam.in':
        raise ValueError('Unexpected custom domain')
    return git('mktree', '-z', data=b''.join(entries)).decode().strip()


def publish():
    if os.environ.get('GITHUB_REF') != 'refs/heads/main':
        sys.exit('Only the main workflow can publish')
    head = rev('HEAD')
    git('fetch', '--quiet', 'origin', 'refs/heads/main:refs/remotes/origin/main',
        'refs/heads/gh-pages:refs/remotes/origin/gh-pages')
    if head != rev('origin/main'):
        sys.exit('Main moved during the build. The next run will deploy its tested revision.')
    parent = rev('origin/gh-pages')
    tree = public_tree(head)
    if tree == rev(parent + '^{tree}'):
        print('Public site already matches main.')
        return
    commit = git('commit-tree', tree, '-p', parent, '-m', 'Publish site from ' + head).decode().strip()
    git('push', 'origin', commit + ':refs/heads/gh-pages')
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf8') as output:
        print('published=true', file=output)
    print('Published public tree', tree, 'as', commit)


if __name__ == '__main__':
    publish()
