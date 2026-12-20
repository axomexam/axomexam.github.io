#!/usr/bin/env python3
"""Prove that no question and no option left a file.

The owner's rule is that content is corrected, never removed. A correction may
rewrite a stem, an option, an answer or an explanation, but the file must keep
every question it had and every question must keep its options.

Usage:
    python3 audit/no_removal.py --base <rev>          # every data file changed since <rev>
    python3 audit/no_removal.py --file X --base <rev> # one file

Exit 0 when nothing was lost, 1 when a count went down.
"""
import argparse
import json
import subprocess
import sys


def show(rev, path):
    try:
        raw = subprocess.check_output(['git', 'show', f'{rev}:{path}'],
                                      stderr=subprocess.DEVNULL).decode('utf8')
    except subprocess.CalledProcessError:
        return None
    return json.loads(raw)


def counts(doc):
    qs = doc if isinstance(doc, list) else (doc.get('questions') or [])
    opts = 0
    for q in qs:
        o = q.get('options') or q.get('options_en') or []
        opts += len(o)
    return len(qs), opts


def changed_files(base):
    out = subprocess.check_output(
        ['git', 'log', '--name-only', '--pretty=format:', f'{base}..HEAD',
         '--', 'data/content/']).decode()
    return sorted({f for f in out.split() if f.endswith('.json')})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', required=True, help='git revision to compare against')
    ap.add_argument('--file', help='one data file instead of every changed file')
    args = ap.parse_args()

    files = [args.file] if args.file else changed_files(args.base)
    if not files:
        print(f'no data file changed since {args.base}')
        return 0

    bad = []
    print(f'{"file":<52}{"q":>9}{"options":>12}  verdict')
    for path in files:
        old = show(args.base, path)
        try:
            new = json.load(open(path, encoding='utf8'))
        except FileNotFoundError:
            bad.append((path, 'file is gone'))
            print(f'{path.split("/")[-1]:<52}{"deleted":>21}  REMOVED')
            continue
        if old is None:
            q, o = counts(new)
            print(f'{path.split("/")[-1]:<52}{"new":>9}{o:>12}  OK (new file)')
            continue
        oq, oo = counts(old)
        nq, no = counts(new)
        verdict = 'OK' if nq >= oq and no >= oo else 'REMOVED'
        if verdict != 'OK':
            bad.append((path, f'questions {oq}->{nq}, options {oo}->{no}'))
        print(f'{path.split("/")[-1]:<52}{f"{oq}->{nq}":>9}{f"{oo}->{no}":>12}  {verdict}')

    if bad:
        print('\nRESULT: FAIL - content was removed:')
        for path, why in bad:
            print(f'  {path}: {why}')
        return 1
    print(f'\nRESULT: PASS - {len(files)} files, no question and no option removed since {args.base}.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
