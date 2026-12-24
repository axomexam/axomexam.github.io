#!/usr/bin/env python3
"""Coverage tracker for the question-bank audit.

Answers three questions from the ledger files, never from memory:

  which JSON files are already audited   (one ledger per file)
  which files are still pending          (no ledger yet)
  which file to audit next               (--next)

A file counts as audited only when a ledger names it *and* the ledger's
question count still matches the file. That catches a stale ledger left behind
after a file grew.

Usage:
    python3 audit/coverage.py             summary + pending list
    python3 audit/coverage.py --done      files already audited
    python3 audit/coverage.py --next      the next file to audit
    python3 audit/coverage.py --check     exit 1 on duplicates or stale ledgers
"""

import glob
import json
import os
import sys

LEDGERS = 'audit/ledger-*.json'
ROOTS = ('data',)


def load_ledgers():
    done, dupes, broken = {}, [], []
    for path in sorted(glob.glob(LEDGERS)):
        try:
            with open(path, encoding='utf8') as fh:
                entry = json.load(fh)
        except (OSError, ValueError) as exc:
            broken.append((path, str(exc)))
            continue
        if entry.get('superseded_by') or entry.get('scope') == 'batch':
            continue
        targets = [entry['file']] if entry.get('file') else list(entry.get('files') or [])
        if not targets:
            broken.append((path, 'no "file" or "files" key'))
            continue
        for target in targets:
            if target in done:
                dupes.append((target, done[target]['_ledger'], path))
            entry['_ledger'] = path
            done[target] = entry
    return done, dupes, broken


def iter_json_files():
    for root in ROOTS:
        if not os.path.isdir(root):
            continue
        for dirpath, _, names in os.walk(root):
            for name in names:
                if name.endswith('.json'):
                    yield os.path.join(dirpath, name).replace('\\', '/')


def count_questions(path):
    """Number of questions, or None when the file is not a question bank."""
    try:
        with open(path, encoding='utf8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return None
    if isinstance(doc, list):
        return len(doc) or None
    if isinstance(doc, dict):
        questions = doc.get('questions')
        if isinstance(questions, list):
            return len(questions) or None
    return None


def survey():
    done, dupes, broken = load_ledgers()
    pending, audited = [], []
    for path in sorted(iter_json_files()):
        total = count_questions(path)
        if total is None:
            continue
        entry = done.get(path)
        if entry is None:
            pending.append((path, total))
            continue
        per_file = entry.get('per_file') or {}
        recorded = per_file.get(path, entry.get('summary', {}).get('scanned', entry.get('questions')))
        stale = recorded is not None and recorded != total
        audited.append((path, total, entry, stale))
    missing = [(p, e) for p, e in done.items() if not os.path.exists(p)]
    return audited, pending, dupes, broken, missing


def main():
    args = sys.argv[1:]
    audited, pending, dupes, broken, missing = survey()

    if '--next' in args:
        if not pending:
            print('every question file has a ledger')
            return 0
        path, total = pending[0]
        print(f'{path}  ({total} questions)')
        return 0

    if '--done' in args:
        for path, total, entry, stale in audited:
            flag = '  STALE' if stale else ''
            print(f"batch {entry.get('batch', '?'):>3}  {path}  "
                  f"({total} q){flag}")
        return 0

    if '--check' in args:
        bad = 0
        for target, first, second in dupes:
            print(f'DUPLICATE ledger for {target}: {first} and {second}')
            bad += 1
        for path, why in broken:
            print(f'BROKEN ledger {path}: {why}')
            bad += 1
        for path, total, entry, stale in audited:
            if stale:
                recorded = entry.get('summary', {}).get('scanned', entry.get('questions'))
                print(f'STALE ledger {entry["_ledger"]}: records {recorded} '
                      f'questions, file now holds {total}')
                bad += 1
        for path, entry in missing:
            print(f'MISSING file named by {entry["_ledger"]}: {path}')
            bad += 1
        if bad:
            print(f'\nRESULT: FAIL - {bad} coverage problem(s).')
            return 1
        print(f'RESULT: PASS - {len(audited)} files audited, '
              f'{len(pending)} pending, no duplicates, no stale ledgers.')
        return 0

    total_q = sum(t for _, t in pending)
    done_q = sum(t for _, t, _, _ in audited)
    print(f'{"audited files":22} {len(audited):>5}   {done_q:>7} questions')
    print(f'{"pending files":22} {len(pending):>5}   {total_q:>7} questions')
    print(f'{"total question files":22} {len(audited) + len(pending):>5}   '
          f'{done_q + total_q:>7} questions')
    if dupes:
        print(f'\nDUPLICATE ledgers: {len(dupes)}  (run --check)')
    for path, _, entry, stale in audited:
        if stale:
            print(f'STALE ledger: {entry["_ledger"]}')

    print('\nnext 10 pending, smallest first:')
    for path, total in sorted(pending, key=lambda x: x[1])[:10]:
        print(f'  {total:>4} q  {path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
