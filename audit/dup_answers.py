"""Find questions asked more than once across the GK files where the keyed
answer text disagrees. Same question, two different answers means at least one
of them is wrong, and this finds those pairs without reading anything by hand.
"""
import argparse
import glob
import json
import os
import difflib
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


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
        opts = q.get('options_en')
        if opts is None:
            raw = q.get('options')
            if isinstance(raw, dict):
                opts = raw.get('en') or []
            elif isinstance(raw, list):
                opts = raw
            else:
                opts = []
        opts = [text(o) for o in opts]
        c = q.get('correct')
        if isinstance(c, str):
            c = 'abcd'.index(c.lower())
        if opts and isinstance(c, int) and 0 <= c < len(opts):
            ans = opts[c]
        out.append((i, qs, ans, opts))
    return out


def norm(s):
    s = s.lower()
    s = re.sub(r'\b(is|are|was|were|the|a|an|of|in|to|does|do|did|by|and|it)\b', ' ', s)
    s = re.sub(r'[^a-z0-9]+', '', s)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default='data/content/gk')
    ap.add_argument('--glob', default='*.json')
    args = ap.parse_args()

    index = {}
    files = sorted(glob.glob(os.path.join(args.dir, args.glob)))
    for path in files:
        name = os.path.basename(path)
        for i, qs, ans, _ in load(path):
            k = norm(qs)
            if len(k) < 8:
                continue
            index.setdefault(k, []).append((name, i, qs, ans))

    clashes = 0
    for k, rows in sorted(index.items()):
        answers = [norm(r[3]) for r in rows]

        def agree(a, b):
            if not a or not b:
                return True
            if a in b or b in a:
                return True
            return difflib.SequenceMatcher(None, a, b).ratio() > 0.55

        real = False
        for x in range(len(answers)):
            for y in range(x + 1, len(answers)):
                if not agree(answers[x], answers[y]):
                    real = True
        if len(rows) > 1 and real:
            clashes += 1
            print(f'\n--- {rows[0][2][:78]}')
            for name, i, qs, ans in rows:
                print(f'    {name:<52} Q{i:<3} {ans[:56]}')
    print(f'\nfiles scanned {len(files)}, duplicate questions with conflicting answers: {clashes}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
