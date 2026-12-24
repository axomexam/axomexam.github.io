#!/usr/bin/env python3
"""Batch 863: independent check of the rebuilt statement-conclusion bank.

The statements are canonical ("All A are B", "No A is a B", "Some A are B", "Some A are not B"), so the answer
can be computed: each term is a set, every Venn region may be empty or not, and a conclusion follows only when it
holds in every assignment that satisfies the two premises.
"""
import json
import re
import sys

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-conclusions/question-001.json'
KEY = {('T', 'T'): 'Both I and II follow', ('T', 'F'): 'Only conclusion I follows',
       ('F', 'T'): 'Only conclusion II follows', ('F', 'F'): 'Neither I nor II follows'}


IRR = {'men': 'man', 'women': 'woman', 'children': 'child', 'people': 'person', 'mice': 'mouse',
       'teeth': 'tooth', 'feet': 'foot'}


def norm(p):
    out = []
    for w in p.split():
        w = IRR.get(w, w)
        if len(w) > 3 and w.endswith('ies'):
            w = w[:-3] + 'y'
        elif len(w) > 3 and w.endswith('s') and not w.endswith('ss'):
            w = w[:-1]
        out.append(w)
    return ' '.join(out)


def parse(text):
    s = text.strip().rstrip('.').strip()
    m = re.match(r'^All\s+(.+?)\s+are\s+(.+)$', s, re.I)
    if m:
        return ('all', norm(m.group(1).lower()), norm(m.group(2).lower()))
    m = re.match(r'^No\s+(.+?)\s+is\s+(?:an?\s+)?(.+)$', s, re.I)
    if m:
        return ('no', norm(m.group(1).lower()), norm(m.group(2).lower()))
    m = re.match(r'^Some\s+(.+?)\s+are\s+not\s+(.+)$', s, re.I)
    if m:
        return ('somenot', norm(m.group(1).lower()), norm(m.group(2).lower()))
    m = re.match(r'^Some\s+(.+?)\s+are\s+(.+)$', s, re.I)
    if m:
        return ('some', norm(m.group(1).lower()), norm(m.group(2).lower()))
    return None


def check(pre, cons):
    terms = sorted({t for p in pre for t in p[1:]} | {t for c in cons for t in c[1:]})
    idx = {t: i for i, t in enumerate(terms)}
    k = len(terms)
    if k > 4:
        return 'SKIP'
    models = []
    for bits in range(1 << (1 << k)):
        present = {r for r in range(1 << k) if (bits >> r) & 1}
        ok = True
        for q, a, b in pre:
            ia, ib = idx[a], idx[b]
            rs = [r for r in range(1 << k) if (r >> ia) & 1 and ((r >> ib) & 1) == (0 if q in ('all', 'somenot') else 1)]
            if q in ('all', 'no'):
                if any(r in present for r in rs):
                    ok = False
                    break
            elif not any(r in present for r in rs):
                ok = False
                break
        if ok:
            models.append(present)
    res = ''
    for q, a, b in cons:
        ia, ib = idx[a], idx[b]
        rs = [r for r in range(1 << k) if (r >> ia) & 1 and ((r >> ib) & 1) == (0 if q in ('all', 'somenot') else 1)]
        if q in ('all', 'no'):
            holds = all(not any(r in p for r in rs) for p in models)
        else:
            holds = all(any(r in p for r in rs) for p in models)
        res += 'T' if holds else 'F'
    return res


def main():
    d = json.load(open(P, encoding='utf8'))
    bad = []
    for i, q in enumerate(d):
        m = re.match(r'Statement:\s*(.*?)\nConclusions:\s*I\.\s*(.*?)\s*II\.\s*(.*)$', q['q']['en'], re.S)
        pre_txt, c1, c2 = m.group(1), m.group(2), m.group(3)
        pre = [parse(x) for x in re.split(r'\.\s+', pre_txt) if x.strip()]
        cons = [parse(c1), parse(c2)]
        if None in pre or None in cons or len(pre) != 2:
            bad.append((i, 'parse', pre_txt[:80]))
            continue
        res = check(pre, cons)
        if res == 'SKIP':
            bad.append((i, 'terms>4', [p[1:] for p in pre] + [c[1:] for c in cons]))
            continue
        want = KEY[tuple(res)]
        key = q['options'][q['correct']]['en']
        if key != want:
            bad.append((i, key, want, q['q']['en'].replace('\n', ' / ')))
    print(f'rows {len(d)}  problems {len(bad)}')
    for b in bad:
        print('  ', b)
    return 0


if __name__ == '__main__':
    sys.exit(main())
