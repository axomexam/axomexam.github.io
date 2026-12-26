#!/usr/bin/env python3
"""Batch 975: settle the number and letter series keys by fitting the run.

The stem holds a comma separated run and the options hold one term each. Every rule family is tried
against the whole run - arithmetic, geometric, squares, cubes, a second difference, two interleaved
runs, a Fibonacci style sum and constant letter steps - and only a rule that fits every drawn term may
speak. The option that follows from the fitted rule must be the only one.
"""
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/number-alphabet-series/'
     'question-001.json')


def run_of(text):
    m = re.search(r'series:\s*(.+?)(?:\s*\?|$)', text, re.I)
    body = m.group(1) if m else text
    return [t.strip() for t in re.split(r'[,\s]+', body) if t.strip() and t.strip() != '?']


def as_int(t):
    try:
        return int(t.replace(' ', ''))
    except ValueError:
        return None


def letter_values(t):
    t = t.upper()
    return [ord(c) - 64 for c in t] if t.isalpha() else None


def num_rules(terms):
    """Every numeric rule that fits every drawn term, with the value it predicts next."""
    out = []
    n = len(terms)
    if n < 3 or any(t is None for t in terms):
        return out
    d = [terms[i + 1] - terms[i] for i in range(n - 1)]
    if len(set(d)) == 1:
        out.append(terms[-1] + d[0])
    if all(x != 0 for x in terms[:-1]) and len({round(terms[i + 1] / terms[i], 6)
                                               for i in range(n - 1)}) == 1:
        out.append(round(terms[-1] * terms[1] / terms[0]))
    roots = [round(x ** 0.5) for x in terms]
    if all(r * r == x for r, x in zip(roots, terms)) and len({roots[i + 1] - roots[i]
                                                             for i in range(n - 1)}) == 1:
        out.append((roots[-1] + (roots[1] - roots[0])) ** 2)
    cubes = [round(abs(x) ** (1 / 3)) for x in terms]
    if all(c ** 3 == x for c, x in zip(cubes, terms)) and len({cubes[i + 1] - cubes[i]
                                                              for i in range(n - 1)}) == 1:
        out.append((cubes[-1] + (cubes[1] - cubes[0])) ** 3)
    if len({d[i + 1] - d[i] for i in range(len(d) - 1)}) == 1:
        out.append(terms[-1] + d[-1] + (d[-1] - d[-2]))
    if n >= 4:
        a, b = terms[0::2], terms[1::2]
        for part in (a, b):
            if len(part) >= 3:
                dd = {part[i + 1] - part[i] for i in range(len(part) - 1)}
                if len(dd) == 1:
                    out.append(part[-1] + dd.pop())
    if n >= 4 and all(terms[i] == terms[i - 1] + terms[i - 2] for i in range(2, n)):
        out.append(terms[-1] + terms[-2])
    if all(t > 1 for t in terms) and all(all(t % p for p in range(2, int(t ** 0.5) + 1))
                                         for t in terms):
        p = max(terms) + 1
        while any(p % q == 0 for q in range(2, int(p ** 0.5) + 1)):
            p += 1
        out.append(p)
    return out


def letter_rules(runs):
    out = []
    if len(runs) < 3:
        return out
    steps = {runs[i + 1] - runs[i] for i in range(len(runs) - 1)}
    if len(steps) == 1:
        out.append(runs[-1] + steps.pop())
    return out


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, multi, thin = [], [], []
    for i, q in enumerate(qs):
        terms = run_of(q['q']['en'])
        nums = [as_int(t) for t in terms]
        preds = []
        if all(t is not None for t in nums):
            preds = num_rules(nums)
            opts = [as_int(o['en']) for o in q['options']]
        else:
            flat = [letter_values(t) for t in terms]
            if all(f and len(f) == 1 for f in flat):
                preds = letter_rules([f[0] for f in flat])
            else:
                preds = []
            opts = None
        if not preds:
            thin.append(i)
            continue
        if opts is not None:
            hits = [j for j, o in enumerate(opts) if o in preds]
        else:
            hits = []
            for j, o in enumerate(q['options']):
                vals = letter_values(o['en'].strip()) or []
                if len(vals) == 1 and vals[0] in preds:
                    hits.append(j)
        if q['correct'] not in hits:
            bad.append((i, preds, q['correct'], hits))
        elif len(hits) > 1:
            multi.append((i, q['correct'], hits))
    print('questions      :', len(qs))
    print('no rule fitted :', len(thin), thin)
    print('key not matched:', len(bad), [(b[0], b[3]) for b in bad])
    print('more than one  :', len(multi), [(m[0], m[2]) for m in multi])
    print('RESULT:', 'PASS' if not bad and not multi and not thin else 'FAIL')


if __name__ == '__main__':
    main()
