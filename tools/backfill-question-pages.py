#!/usr/bin/env python3
"""One-time backfill of existing bilingual pages with a reviewed content digest."""
import hashlib
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('sync', Path(__file__).with_name('sync-question-pages.py'))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


def rebuild():
    if sync.read(sync.CHECKPOINT).strip() != '896eba81f9c346e4547c6d510173ec9cce0d5f5b':
        return
    banks = list(sync.practice())
    for folder in ['trending-topics', 'mock-test', 'exam-mock-sets', 'exams', 'current-affairs']:
        for path in (sync.ROOT / 'data' / folder).rglob('*.json'):
            name = path.relative_to(sync.ROOT).as_posix()
            if folder in ('exams', 'current-affairs'):
                if path.name == 'index.json' and sync.load(name).get('files'):
                    banks.append(name)
            elif folder == 'trending-topics' or path.name.startswith('set-'):
                banks.append(name)
    tasks = sync.routes_for(banks)
    sync.require(len(tasks) == 1311, 'Unexpected number of pages during backfill')
    hashes = {}
    for route, sources in sorted(tasks.items()):
        rows = sync.questions(sources)
        for lang in ('en', 'as'):
            page = ('as/' if lang == 'as' else '') + route + '/index.html'
            old = sync.read(page)
            new = sync.render(old, rows, lang, page)
            sync.require(sync.render(new, rows, lang, page) == new, 'Unstable page ' + page)
            data = new.encode('utf8')
            hashes[page] = hashlib.sha256(data).hexdigest()
            if old != new:
                sync.local(page).write_bytes(data)
    manifest = ''.join(p + ' ' + hashes[p] + '\n' for p in sorted(hashes))
    sync.require(hashlib.sha256(manifest.encode()).hexdigest() ==
                 'c571599c88a2e7af8e6e8098c4c831bc74d1cd5bdc6f4dff44d276b29ac9ba80',
                 'Page output differs from the independently verified bilingual content')
    print('Verified 2622 bilingual HTML pages against the reviewed backfill.')


if __name__ == '__main__':
    rebuild()
