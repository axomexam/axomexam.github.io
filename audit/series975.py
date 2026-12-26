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


def nxt_side(terms):
    """The parity of the index the answer will take."""
    return len(terms) % 2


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
    if len(d) >= 3 and all(x != 0 for x in d[:-1]) and len({round(d[i + 1] / d[i], 6)
                                                              for i in range(len(d) - 1)}) == 1:
        out.append(terms[-1] + round(d[-1] * d[-1] / d[-2]))
    r = [terms[i + 1] / terms[i] for i in range(n - 1)] if all(terms[:-1]) else []
    if len(r) >= 3 and all(float(x).is_integer() for x in r):
        r = [int(x) for x in r]
        rd = [r[i + 1] - r[i] for i in range(len(r) - 1)]
        if len(set(rd)) == 1:
            out.append(terms[-1] * (r[-1] + rd[0]))
    for period in (2, 3):
        if len(d) >= 2 * period and all(d[i] == d[i - period] for i in range(period, len(d))):
            out.append(terms[-1] + d[len(d) % period])
    for parity in (0, 1):
        part = terms[parity::2]
        if nxt_side(terms) == parity and len(part) >= 2:
            out.extend(fit_component(part))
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




# ---- letter and mixed runs -------------------------------------------------
def tokens(term):
    """A term cut into components: every letter becomes its alphabet value, every number its value."""
    out = []
    for part in re.findall(r'[A-Za-z]+|\d+', term):
        if part.isdigit():
            out.append(int(part))
        else:
            out.extend(ord(c.upper()) - 64 for c in part)
    return out


def letter(v):
    return chr(64 + ((v - 1) % 26) + 1)


def fit_component(vals):
    """The value a constant step or a constant second step predicts."""
    out = []
    if len(vals) < 2:
        return out
    d = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    if len(set(d)) == 1:
        out.append(vals[-1] + d[0])
    if len(d) >= 2 and len({d[i + 1] - d[i] for i in range(len(d) - 1)}) == 1:
        out.append(vals[-1] + d[-1] + (d[-1] - d[-2]))
    for period in (2, 3):
        if len(d) >= 2 * period and all(d[i] == d[i - period] for i in range(period, len(d))):
            out.append(vals[-1] + d[len(d) % period])
    return out


def parity_predict(runs, nxt):
    """Two interleaved runs: the run that owns the next index predicts it."""
    part = runs[nxt % 2]
    return fit_component(part)


def terminal_rules(terms):
    """Predictions for a run of letters or of mixed letter and number terms."""
    toks = [tokens(t) for t in terms]
    out = []
    widths = {len(t) for t in toks}
    if len(widths) == 1 and widths.pop() > 0:
        preds = [set(fit_component([t[i] for t in toks])) for i in range(len(toks[0]))]
        if all(preds):
            for combo in __import__('itertools').product(*preds):
                out.append(show(combo, terms))
    for parity in (0, 1):
        runs = []
        for i in (0, 1):
            seq = [t for j, t in enumerate(toks) if j % 2 == i]
            runs.append(seq)
        if len({len(t) for t in toks}) == 1:
            break
    if len({len(t) for t in toks}) != 1:
        runs = [[t for j, t in enumerate(toks) if j % 2 == i] for i in (0, 1)]
        vals = [[t[0] for t in run] for run in runs]
        for pred in parity_predict(vals, len(toks)):
            out.append(str(pred))
    else:
        runs = [[t for j, t in enumerate(toks) if j % 2 == i] for i in (0, 1)]
        if all(len([t for t in run]) >= 2 for run in runs):
            vals = [[t[0] for t in run] for run in runs]
            owner = [t for j, t in enumerate(terms) if j % 2 == len(toks) % 2]
            face = 'letter' if all(t.isalpha() for t in owner) else 'number'
            for pred in parity_predict(vals, len(toks)):
                out.append(letter(pred) if face == 'letter' else str(pred))
    return out


def show(combo, terms):
    """The predicted tuple written the way the stem writes its terms."""
    sample = [c for c in re.findall(r'[A-Za-z]+|\d+', terms[-1])]
    if len(sample) == len(combo):
        out = ''
        for kind, v in zip(sample, combo):
            out += letter(v) if kind[0].isalpha() else str(v)
        return out
    if len(combo) == 1:
        return letter(combo[0]) if terms[-1].isalpha() else str(combo[0])
    return ''.join(letter(v) for v in combo)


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
            preds = terminal_rules(terms)
            opts = None
        if not preds:
            thin.append(i)
            continue
        if opts is not None:
            hits = [j for j, o in enumerate(opts) if o in preds]
        else:
            hits = []
            want = {str(p).upper() for p in preds}
            for j, o in enumerate(q['options']):
                if o['en'].strip().upper() in want:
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
