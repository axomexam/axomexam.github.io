"""Extra defect detectors that the standard gates do not cover.

Usage: python3 audit/deep_extra.py <file> [--cross]

Checks
  X1 cross-file duplicate : same question (normalised) asked in another file
  X2 near-duplicate fact  : two rows of this file with Jaccard >= 0.7 on the stem
  X3 type mismatch        : year question with non-year answer, or "Who" with a year
  X4 option format        : some options carry CE, others do not
  X5 fuzzy answer in stem : answer words leak into the stem (partial name)
  X6 tautology in options : an option restates the stem verbatim
  X7 distractor reuse     : the same wrong option used in 5+ unrelated rows
"""
import glob
import json
import os
import re
import sys

STOP = set('the a an of in on at to for from by with and or is was were are which who whom whose '
           'what when where how did does do first known called also its his her their this that '
           'as per into during after before between among about following'.split())


def words(s):
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def load(p):
    return json.load(open(p, encoding='utf8'))


def norm(s):
    return ' '.join(sorted(words(s)))


def jac(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def yearish(s):
    return bool(re.search(r'\b(1[0-9]{3}|20[0-9]{2})\b', s)) or bool(re.search(r'\b(CE|BCE)\b', s.upper()))


def main():
    P = sys.argv[1]
    cross = '--cross' in sys.argv
    d = load(P)
    out = {k: [] for k in ('X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7')}

    if cross:
        index = {}
        for f in glob.glob('data/exams/**/question-*.json', recursive=True):
            if os.path.abspath(f) == os.path.abspath(P):
                continue
            try:
                other = load(f)
            except Exception:
                continue
            for q in other:
                index.setdefault(norm(q['q']['en']), []).append((f, q['q']['en']))
        for i, q in enumerate(d):
            hit = index.get(norm(q['q']['en']))
            if hit:
                out['X1'].append((i, q['q']['en'], hit[0][0]))

    stems = [words(q['q']['en']) for q in d]
    for i in range(len(d)):
        for j in range(i + 1, len(d)):
            s = jac(stems[i], stems[j])
            if s >= 0.7:
                out['X2'].append((i, j, round(s, 2), d[i]['q']['en'], d[j]['q']['en']))

    for i, q in enumerate(d):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        if re.search(r'\b(in which year|which year)\b', stem, re.I) and not yearish(key):
            out['X3'].append((i, 'year-question', stem, key))
        if re.search(r'^\s*(who|whose)\b', stem, re.I) and yearish(key) and not re.search(r'year|when', stem, re.I):
            out['X3'].append((i, 'who-question', stem, key))
        ce = [bool(re.search(r'\bCE\b', o['en'])) for o in q['options']]
        if any(ce) and not all(ce):
            out['X4'].append((i, stem, [o['en'] for o in q['options']]))
        kw = words(key)
        leak = kw & words(stem)
        if kw and len(leak) / len(kw) >= 0.6:
            out['X5'].append((i, stem, key, sorted(leak)))
        for o in q['options']:
            if o['en'].strip().lower() != key.strip().lower() and jac(words(o['en']), words(stem)) >= 0.6:
                out['X6'].append((i, stem, o['en']))

    pool = {}
    for i, q in enumerate(d):
        for o in q['options']:
            pool.setdefault(o['en'].strip(), set()).add(i)
    for i, q in enumerate(d):
        for o in q['options']:
            if o['en'].strip().lower() == q['options'][q['correct']]['en'].strip().lower():
                continue
            rows = pool[o['en'].strip()]
            if len(rows) >= 5:
                out['X7'].append((i, o['en'], len(rows)))

    for k in ('X1', 'X2', 'X3', 'X4', 'X5', 'X6'):
        print(f'{k}: {len(out[k])}')
        for item in out[k][:25]:
            print('   ', item)
    print(f'X7 (advisory): {len(out["X7"])} rows reuse a distractor seen 5+ times')
    seen = {}
    for i, o, n in out['X7']:
        seen.setdefault(o, 0)
        seen[o] += 1
    for o, n in sorted(seen.items(), key=lambda x: -x[1])[:10]:
        print(f'    {o[:44]:46} as distractor in {n} rows')


main()
