#!/usr/bin/env python3
"""Syllogism: decide every row by enumerating the seven Venn regions."""
import itertools
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/syllogism/question-001.json'
qs = json.load(open(P, encoding='utf8'))

# region bits: 4 = A, 2 = B, 1 = C
REGIONS = list(range(1, 8))


def parse_stmt(t):
    t = t.strip().rstrip('.')
    m = re.match(r'(All|No|Some) ([ABC]) (are|is) (?:not )?([ABC])$', t)
    if not m:
        m2 = re.match(r'Some ([ABC]) are not ([ABC])$', t)
        if m2:
            return ('some_not', m2.group(1), m2.group(2))
        raise ValueError(t)
    q, x, _, y = m.groups()
    if 'not' in t:
        return ('some_not', x, y)
    return ({'All': 'all', 'No': 'no', 'Some': 'some'}[q], x, y)


def holds(kind, x, y, model):
    bx, by = {'A': 4, 'B': 2, 'C': 1}[x], {'A': 4, 'B': 2, 'C': 1}[y]
    if kind == 'all':
        return all(not (r & bx) or (r & by) for r in model)
    if kind == 'no':
        return all(not ((r & bx) and (r & by)) for r in model)
    if kind == 'some':
        return any((r & bx) and (r & by) for r in model)
    if kind == 'some_not':
        return any((r & bx) and not (r & by) for r in model)
    raise ValueError(kind)


def models(premises, existence):
    """Every non-empty set of regions that satisfies the premises."""
    named = {c for p in premises for c in p[1:]}
    subjects = {p[1] for p in premises}
    out = []
    for n in range(1, 8):
        for combo in itertools.combinations(REGIONS, n):
            model = set(combo)
            if all(holds(*p, model) for p in premises):
                if existence == 'all_named' and any(not any(r & {'A': 4, 'B': 2, 'C': 1}[c] for r in model)
                                                    for c in named):
                    continue
                if existence == 'subjects' and any(not any(r & {'A': 4, 'B': 2, 'C': 1}[c] for r in model)
                                                   for c in subjects):
                    continue
                out.append(model)
    return out


def parse_row(stem):
    cut = re.split(r'Conclusions?:', stem, maxsplit=1)
    pre_txt, con_txt = (cut[0], cut[1]) if len(cut) == 2 else (stem, '')
    prem = re.findall(r'(All|No|Some) ([ABC]) (are|is) (?:not )?([ABC])', pre_txt)
    premises = []
    for q, x, _, y in prem:
        premises.append(({'All': 'all', 'No': 'no', 'Some': 'some'}[q], x, y))
    cons = re.findall(r'(I{1,2})\. ((?:All|No|Some) [ABC] (?:are|is)[^;.]*)', con_txt)
    concl = []
    for _, t in cons:
        concl.append(parse_stmt(t))
    if len(premises) != 2 or len(concl) != 2:
        raise ValueError(stem)
    return premises, concl


def verdict(stem, existence):
    premises, concl = parse_row(stem)
    ms = models(premises, existence)
    return tuple(all(holds(*c, m) for m in ms) for c in concl), ms


KEYMAP = {
    'Both conclusions follow': (True, True),
    'Only conclusion I follows': (True, False),
    'Only conclusion II follows': (False, True),
    'Neither conclusion follows': (False, False),
}

# the four word rows: the same engine with the nouns renamed to A, B and C
WORD_ROWS = {
    0: (('all', 'A', 'B'), ('some', 'B', 'C'), ('some', 'A', 'C')),
    1: (('no', 'A', 'B'), ('some', 'B', 'C'), ('some', 'A', 'C')),
    3: (('all', 'A', 'B'), ('some', 'B', 'C'), ('some', 'A', 'C'), ('some', 'C', 'B')),
}


def word_verdict(i, existence):
    row = WORD_ROWS[i]
    premises, concl = row[:2], row[2:]
    ms = models(premises, existence)
    return tuple(all(holds(*c, m) for m in ms) for c in concl)


if __name__ == '__main__':
    for mode in ('none', 'subjects', 'all_named'):
        bad = []
        for i, q in enumerate(qs):
            key = q['options'][q['correct']]['en']
            if i == 2:            # the fill-in row: all mangoes -> fruits -> trees
                ok = key == 'Grow on trees'
            elif i in WORD_ROWS:
                v = word_verdict(i, mode)
                ok = {'Does not follow': (False,), 'Cannot be concluded': (False,),
                      'Only II: Some red things are books': (False, True)}.get(key) == v
            else:
                v, _ = verdict(q['q']['en'], mode)
                ok = v == KEYMAP[key]
            if not ok:
                bad.append(i)
        print(f'{mode:10s} mismatches {len(bad):3d} {bad[:12]}')
