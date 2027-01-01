#!/usr/bin/env python3
"""Keep the on-demand question index and public update dates consistent."""
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

spec = importlib.util.spec_from_file_location('sync', Path(__file__).with_name('sync-question-pages.py'))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
ROOT = sync.ROOT
INDEX = ROOT / 'data/search-questions.json'


def fold(x):
    if isinstance(x, dict):
        return ' '.join(fold(x.get(k)) for k in ('en', 'as')).strip()
    if isinstance(x, list):
        return ' '.join(map(fold, x))
    text = unicodedata.normalize('NFD', str(x if x is not None else '').lower())
    return re.sub(r'[\u0300-\u036f]', '', text).strip()


def snippet(q):
    question = q.get('q', q.get('question', [q.get('question_en'), q.get('question_as')]))
    answer = q.get('a', q.get('answer', [q.get('answer_en'), q.get('answer_as')]))
    opts = q.get('options')
    key = q.get('correct', q.get('correct_index'))
    if type(key) is int and isinstance(opts, list) and 0 <= key < len(opts):
        answer = opts[key]
    return '\n'.join(filter(None, [fold(question), fold(answer)]))


def search():
    sources = {name: route[6:] for name, route in sync.practice().items()}
    for sub, prefix in [('content/articles', 'articles'), ('trending-topics', 'trending')]:
        for p in sorted((ROOT/'data'/sub).glob('*.json')):
            if p.stem != 'index':
                sources[p.relative_to(ROOT).as_posix()] = prefix + '/' + p.stem
    parts = []
    for path, route in sorted(sources.items()):
        data = sync.load(path)
        rows = data.get('questions', []) if isinstance(data, dict) else data
        parts.append(json.dumps(route) + ':' + json.dumps([snippet(q) for q in rows],
                                                           ensure_ascii=False, separators=(',', ':')))
    payload = ('{\n' + ',\n'.join(parts) + '\n}\n').encode()
    if not INDEX.exists() or INDEX.read_bytes() != payload:
        INDEX.write_bytes(payload)
    print('Indexed', len(parts), 'topics in', len(payload), 'bytes')


def migrate_labels():
    # Initial migration only. Later changes flow through the normal incremental renderer.
    paths = []
    for family in ('content', 'exams', 'mock-test', 'exam-mock-sets', 'current-affairs', 'trending-topics'):
        for f in sorted((ROOT/'data'/family).rglob('*.json')):
            path = f.relative_to(ROOT).as_posix()
            if (f.name in ('index.json', 'notes.json') or '/extra/' in path or
                    (family in ('exams', 'current-affairs') and not f.name.startswith('question-'))):
                continue
            data = sync.load(path)
            rows = data.get('questions', []) if isinstance(data, dict) else data
            if not isinstance(rows, list):
                continue
            for q in rows:
                if not isinstance(q, dict) or not any(k in q for k in ('options','options_as')):
                    continue
                a = sync.normalize(q, 'as')
                if a['options'] and len(set(t for t, _ in a['options'])) < len(a['options']):
                    en = sync.normalize(q, 'en')
                    if any(sync.ambiguous(a, en, text) for text, _ in a['options']):
                        paths.append(path)
                        break
    changes = sync.plan(sync.routes_for(paths))
    for path, content in changes.items():
        sync.local(path).write_bytes(content.encode())
    print('Updated bilingual option labels on', len(changes), 'pages')


def dates(base, first):
    # Run BEFORE asset stamping. Never claim a fresh review for a cache-only change.
    dates = {}
    head = sync.git('show', '-s', '--format=%cs', 'HEAD').strip()
    for path in sync.git('diff', '--name-only', '--', '*.html').splitlines():
        dates[path] = head
    if first:
        # Recover the actual revision dates of pages changed during the original backfill.
        lines = sync.git('log', '--format=DATE%cs', '--name-only', '921a6a8c..HEAD', '--', '*.html')
        for line in lines.splitlines():
            if line.startswith('DATE'):
                day = line[4:]
            elif line.endswith('.html'):
                dates.setdefault(line, day)
    else:
        # Linked banks fan out to many papers. The working-tree HTML diff
        # above already identifies exactly which of those pages changed.
        registry = sync.linked.mapping(ROOT)
        direct = [p for p in sync.pending(base) if p not in registry]
        for route in sync.routes_for(direct):
            for prefix in ('', 'as/'):
                dates.setdefault(prefix + route + '/index.html', head)
    modified = re.compile(r'("dateModified"\s*:\s*")(\d{4}-\d\d-\d\d)(?=")')
    def update(m):
        path = m[2] + ('index.html' if not m[2] or m[2].endswith('/') else '')
        if not first and path not in dates:
            return m[0]
        page = sync.local(path)
        if not page.is_file():
            raise ValueError('Sitemap target missing: ' + path)
        html = sync.read(path)
        day = max([m[3], dates.get(path, '')] + [x[1] for x in modified.findall(html)])
        changed = modified.sub(lambda x: x[1] + day, html)
        if changed != html:
            page.write_bytes(changed.encode())
        return m[1] + day
    sitemap = sync.read('sitemap.xml')
    result = re.sub(r'(<loc>https://axomexam\.in/([^<]*)</loc>\s*<lastmod>)(\d{4}-\d\d-\d\d)', update, sitemap)
    if result != sitemap:
        sync.local('sitemap.xml').write_bytes(result.encode())


if __name__ == '__main__':
    base = sys.argv[1]
    first = not INDEX.exists()
    if first:
        migrate_labels()
    if first or sync.git('diff', '--name-only', base, 'HEAD', '--', 'data/categories.json',
                         'data/content', 'data/trending-topics', 'tools/refresh-student-site.py').strip():
        search()
    dates(base, first)
