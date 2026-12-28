#!/usr/bin/env python3
"""Quality gate for a deep-scan file.

The owner's rule (AGENTS.md, 22 December 2026) is one question at a time, with
no templated rows. This script enforces the two things a template breaks:

  * every index of the data file appears exactly once,
  * no two rows carry the same reasoning, because a copied sentence is not a scan.

Row shape it expects:
    | n | item | key | test on this item | rejected options | verdict |
"""
import argparse
import json
import re
import sys


def rows(path):
    out = []
    for line in open(path, encoding='utf8'):
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 6 or not cells[0].isdigit():
            continue
        out.append(cells)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('scan')
    ap.add_argument('--file', help='data file whose indices must all appear')
    ap.add_argument('--min-words', type=int, default=6,
                    help='words required in the test cell (default 6)')
    a = ap.parse_args()

    rs = rows(a.scan)
    seen = [int(r[0]) for r in rs]
    tests = [r[3] for r in rs]
    fails = []

    if not rs:
        fails.append('no scan rows found')
    if a.file:
        doc = json.load(open(a.file, encoding='utf8'))
        n = len(doc['questions']) if isinstance(doc, dict) and 'questions' in doc else len(doc)
        missing = [i for i in range(n) if i not in set(seen)]
        dup = sorted({i for i in seen if seen.count(i) > 1})
        if missing:
            fails.append(f'{len(missing)} indices missing: {missing[:12]}')
        if dup:
            fails.append(f'{len(dup)} indices repeated: {dup[:12]}')
        if len(seen) != n:
            fails.append(f'{len(seen)} rows for {n} questions')

    dup_tests = {t for t in tests if tests.count(t) > 1}
    if dup_tests:
        fails.append(f'{len(dup_tests)} reasoning cells reused across rows, e.g. '
                     f'{sorted(dup_tests)[0][:70]!r}')

    thin = [(int(r[0]), len(r[3].split())) for r in rs if len(r[3].split()) < a.min_words]
    if thin:
        fails.append(f'{len(thin)} rows with a test cell under {a.min_words} words: {thin[:8]}')

    empty = [int(r[0]) for r in rs if not r[4] or not r[5]]
    if empty:
        fails.append(f'{len(empty)} rows with an empty rejected-option or verdict cell: {empty[:8]}')

    print(f'rows      : {len(rs)}')
    print(f'duplicate reasoning cells : {len(dup_tests)}')
    for f in fails:
        print(f'FAIL      : {f}')
    print('RESULT: FAIL - the scan is templated or incomplete' if fails
          else 'RESULT: PASS - one row per question, every row reasoned on its own item')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
