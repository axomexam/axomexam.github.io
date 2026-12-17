#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""axomexam — audit/flip_check.py

Finds questions whose key or answer was changed and then changed back to an
earlier value. A flip is the signature of a correction being undone by a later
batch, which no gate can see because both versions pass.

    python3 audit/flip_check.py                 # every file in data/content/gk
    python3 audit/flip_check.py --file <path>   # one file, with the commit trail
"""
import argparse
import json
import subprocess
import sys


def sh(*args):
    return subprocess.run(args, capture_output=True, text=True)


def commits_for(path):
    out = sh('git', 'log', '--format=%h', '--follow', '--', path).stdout.split()
    return list(reversed(out))


def version(path, commit):
    r = sh('git', 'show', f'{commit}:{path}')
    if r.returncode != 0:
        return None
    try:
        doc = json.loads(r.stdout)
    except Exception:
        return None
    return doc['questions'] if isinstance(doc, dict) else doc


def field(q, *names):
    for n in names:
        v = q.get(n)
        if isinstance(v, dict):
            return v.get('en', '')
        if isinstance(v, str):
            return v
    return ''


def snapshot(qs):
    out = []
    for q in qs:
        c = q.get('correct')
        if isinstance(c, str):
            c = 'abcd'.index(c.lower()) if c.lower() in 'abcd' else c
        out.append((field(q, 'question_en', 'q'), c, field(q, 'answer_en', 'a')))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', default='')
    ap.add_argument('--glob', default='data/content/gk/*.json')
    ap.add_argument('--trail', action='store_true',
                    help='print every answer change for the file, oldest first')
    args = ap.parse_args()

    if args.file:
        paths = [args.file]
    else:
        import glob
        paths = sorted(glob.glob(args.glob))

    flips = []
    for path in paths:
        trail = []
        prev = None
        for c in commits_for(path):
            cur = version(path, c)
            if cur is None:
                continue
            snap = snapshot(cur)
            if prev is not None:
                for i in range(min(len(prev), len(snap))):
                    if prev[i][1:] != snap[i][1:]:
                        trail.append((c, i, prev[i], snap[i]))
            prev = snap
        if args.trail:
            for c, i, old, new in trail:
                print(f'{path} Q{i} {c}: key {old[1]} -> {new[1]} | {new[2][:64]}')
        seen = {}
        for c, i, old, new in trail:
            seen.setdefault(i, []).append((c, old, new))
        for i, seq in seen.items():
            values = [seq[0][1][1:]]
            for _, _, new in seq:
                values.append(new[1:])
            if len(values) >= 3 and values[-1] == values[0]:
                flips.append((path, i, values))
            elif len(values) >= 3 and values[-1] in values[:-1]:
                flips.append((path, i, values))

    for path, i, values in flips:
        print(f'{path} Q{i}')
        for n, v in enumerate(values):
            print(f'   v{n}: key={v[0]} answer={v[1][:70]}')
    print(f'\nquestions whose answer went back to an earlier value: {len(flips)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
