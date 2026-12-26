#!/usr/bin/env python3
"""Batch 986: word formation and dictionary order. Two of the three families are decidable without a
source: whether a word can be spelled from a bag of letters, and which word sorts first or last."""
import collections
import json
import re

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/word-formation-dictionary/question-001.json'


def letters(w):
    return collections.Counter(re.sub(r'[^A-Za-z]', '', w).upper())


def fits(word, base):
    return not (letters(word) - base)


def solve(q):
    t = q['q']['en']
    m = re.search(r"word\s*['\"]?([A-Za-z]+)['\"]?\s*\??$", t.strip())
    opts = [o['en'] for o in q['options']]
    if m:
        base = letters(m.group(1))
        ok = [j for j, o in enumerate(opts) if fits(o, base)]
        if re.search(r'cannot', t, re.I):
            no = [j for j in range(len(opts)) if j not in ok]
            return (no[0] if len(no) == 1 else None, 'letters')
        return (ok[0] if len(ok) == 1 else None, 'letters')
    m = re.search(r"word\s*['\"]?([A-Za-z]+)['\"]?\s*,\s*if the letters are arranged", t, re.I)
    if m:
        sortd = ''.join(sorted(m.group(1).upper()))
        rank = None
        if re.search(r'third', t, re.I):
            rank = 2
        elif re.search(r'second', t, re.I):
            rank = 1
        elif re.search(r'last', t, re.I):
            rank = -1
        elif re.search(r'first', t, re.I):
            rank = 0
        if rank is None:
            return (None, None)
        want = sortd[rank]
        hit = [j for j, o in enumerate(opts) if o.strip().upper().startswith(want)]
        return (hit[0] if len(hit) == 1 else None, 'rank')
    m = re.search(r"Arrange the letters of the word\s*['\"]?([A-Za-z]+)", t, re.I)
    if m:
        sortd = ''.join(sorted(m.group(1).upper()))
        hit = [j for j, o in enumerate(opts) if re.sub(r'[^A-Za-z]', '', o).upper() == sortd]
        return (hit[0] if len(hit) == 1 else None, 'arrange')
    if re.search(r'comes first|comes last', t, re.I):
        order = sorted(range(len(opts)), key=lambda j: opts[j].lower())
        return ((order[0] if re.search(r'first', t, re.I) else order[-1]), 'order')
    return (None, None)


def main():
    qs = json.load(open(F, encoding='utf8'))
    ok = bad = 0
    for i, q in enumerate(qs):
        v, fam = solve(q)
        if v is None:
            print(i, 'open', q['q']['en'][:70])
        elif v == q['correct']:
            ok += 1
        else:
            bad += 1
            print(i, 'MISMATCH', fam, 'got', v, 'key', q['correct'], '|', q['q']['en'][:60])
    print('matched', ok, 'mismatched', bad, 'of', len(qs))


if __name__ == '__main__':
    main()
