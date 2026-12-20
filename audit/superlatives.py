"""List every question that asks for a superlative so the claim can be checked
against a source one by one. The gate cannot test whether "largest" is true, and
that is exactly the kind of question that carries a wrong key.
"""
import argparse
import glob
import json
import os
import re
import sys

WORDS = r'(largest|biggest|longest|shortest|highest|lowest|smallest|deepest|widest|oldest|youngest|earliest|latest|fastest|slowest|most|least|tallest|hottest|coldest|driest|wettest|richest|poorest|saltiest)'


def text(v):
    return v if isinstance(v, str) else (v or {}).get('en', '')


def load(path):
    with open(path, encoding='utf8') as f:
        data = json.load(f)
    out = []
    qs = data if isinstance(data, list) else data.get('questions', [])
    for i, q in enumerate(qs):
        qs = text(q.get('question_en') or q.get('q'))
        ans = text(q.get('answer_en') or q.get('a'))
        raw = q.get('options_en')
        if raw is None:
            raw = q.get('options')
            raw = raw.get('en') if isinstance(raw, dict) else raw
        opts = [text(o) for o in (raw or [])]
        c = q.get('correct')
        if isinstance(c, str):
            c = 'abcd'.index(c.lower())
        if opts and isinstance(c, int) and 0 <= c < len(opts):
            ans = opts[c]
        out.append((i, qs, ans))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default='data/content/gk')
    ap.add_argument('--glob', default='*.json')
    ap.add_argument('--show', default='')
    args = ap.parse_args()

    total = 0
    rows = []
    for path in sorted(glob.glob(os.path.join(args.dir, args.glob))):
        name = os.path.basename(path)
        for i, qs, ans in load(path):
            if re.search(WORDS, qs, re.I):
                rows.append((name, i, qs, ans))
    total = len(rows)
    for name, i, qs, ans in rows:
        if args.show and args.show not in name:
            continue
        print(f'{name:<50} Q{i:<4} {qs[:78]}')
        print(f'{"":<56} -> {ans[:74]}')
    print(f'\nsuperlative questions: {total} across {args.dir}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
