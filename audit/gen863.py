"""Batch 863: statement-conclusions bank rebuilt so every key can be computed.

The old file had 51 items whose Assamese column was English, whose keys were 33/11/7 across three of the four
answer types, and whose three rows (16, 24, 33) quietly assumed that the subject of "All A are B" exists. The new
bank uses three terms per row, states the no-existence convention in every explanation, spreads the four answer
types, and is checked by a model over the eight Venn regions.
"""
import itertools
import json
import random
import sys

sys.path.insert(0, 'audit')
from data863 import TERMS, SHAPES, TRIPLES, EXCL_TRIPLES, exclusion_ok

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-conclusions/question-001.json'
d = json.load(open(P, encoding='utf8'))

OPT = {
    'both': ('Both I and II follow', 'I আৰু II দুয়োটা গ্ৰহণযোগ্য'),
    'onlyI': ('Only conclusion I follows', 'কেৱল সিদ্ধান্ত I ওলায়'),
    'onlyII': ('Only conclusion II follows', 'কেৱল সিদ্ধান্ত II ওলায়'),
    'neither': ('Neither I nor II follows', 'I বা II কোনোটোৱেই গ্ৰহণযোগ্য নহয়'),
}

# shape reasons: (why I, why II) in English and Assamese, with {A}/{B}/{C} placeholders (plural English)
from data863 import WHY, CONVENTION_EN, CONVENTION_AS  # noqa: F401



PREM = {
    'all': ("All {ap} are {bp}.", "সকলো {as} {bs}।"),
    'no': ("No {as_} is {bs_}.", "কোনো {as} {bs} নহয়।"),
    'some': ("Some {ap} are {bp}.", "কিছু {as} {bs}।"),
    'somenot': ("Some {ap} are not {bp}.", "কিছু {as} {bs} নহয়।"),
}


def render(kind, x, y):
    """x, y are (sing, plur, as) triples."""
    en, as_ = PREM[kind]
    return (en.format(ap=x[1], bp=y[1], **{'as_': x[0], 'bs_': y[0]}),
            as_.format(**{'as': x[2], 'bs': y[2]}))


def models(prem, kind_a, kind_b):
    """Exact check over the eight Venn regions of three terms."""
    k = 3
    out = []
    for bits in range(1 << (1 << k)):
        present = {r for r in range(1 << k) if (bits >> r) & 1}

        def reg(kind, a, b):
            ra = [r for r in range(1 << k) if (r >> a) & 1]
            if kind == 'all' or kind == 'somenot':
                return [r for r in ra if not (r >> b) & 1]
            return [r for r in ra if (r >> b) & 1]

        ok = True
        for kind, a, b in prem:
            rs = reg(kind, a, b)
            if kind in ('all', 'no'):
                if any(r in present for r in rs):
                    ok = False
                    break
            elif not any(r in present for r in rs):
                ok = False
                break
        if ok:
            out.append(present)
    return out


def follows(ms, kind, a, b):
    k = 3
    for present in ms:
        ra = [r for r in range(1 << k) if (r >> a) & 1]
        if kind in ('all', 'no'):
            rs = [r for r in ra if ((r >> b) & 1) == (1 if kind == 'no' else 0)]
            if any(r in present for r in rs):
                return False
        else:
            rs = [r for r in ra if ((r >> b) & 1) == (0 if kind == 'somenot' else 1)]
            if not any(r in present for r in rs):
                return False
    return True


SHAPE_SPEC = [
    (('all', 0, 1), ('all', 1, 2), ('all', 0, 2), ('all', 2, 0)),
    (('all', 0, 1), ('some', 0, 2), ('some', 2, 0), ('some', 2, 1)),
    (('all', 0, 1), ('no', 1, 2), ('no', 0, 2), ('no', 2, 0)),
    (('no', 0, 1), ('all', 2, 0), ('no', 2, 1), ('some', 1, 2)),
    (('all', 0, 1), ('some', 2, 1), ('some', 0, 2), ('all', 2, 0)),
    (('some', 0, 1), ('all', 1, 2), ('some', 0, 2), ('some', 2, 1)),
    (('all', 0, 1), ('all', 2, 1), ('all', 2, 0), ('all', 1, 2)),
    (('some', 0, 1), ('some', 1, 2), ('some', 0, 2), ('no', 0, 2)),
    (('no', 0, 1), ('some', 2, 0), ('somenot', 2, 1), ('some', 2, 1)),
    (('all', 0, 1), ('some', 1, 2), ('some', 0, 2), ('some', 2, 1)),
    (('no', 0, 1), ('all', 1, 2), ('some', 0, 2), ('somenot', 2, 0)),
    (('somenot', 0, 1), ('all', 0, 2), ('somenot', 2, 1), ('all', 2, 0)),
    # only-II shapes: the second conclusion is the premise read backwards
    (('no', 0, 1), ('some', 2, 1), ('some', 0, 2), ('some', 1, 2)),
    (('all', 1, 0), ('some', 1, 2), ('some', 2, 0), ('some', 0, 2)),
]

rng = random.Random(863)
pool = []
seen = set()
for rep in range(40):
    for si, spec in enumerate(SHAPE_SPEC):
        if len(pool) >= 400:
            break
        p1, p2, c1, c2 = spec
        # shapes that carry a "No ..." premise use the exclusion triples, the rest use the chain triples
        has_no = any(x[0] == 'no' for x in spec[:2])
        cand = list(EXCL_TRIPLES) if has_no else list(TRIPLES)
        rng.shuffle(cand)
        for tri in cand:
            # a "No ..." premise must join terms that really are disjoint
            nop = [x for x in spec[:2] if x[0] == 'no']
            if nop and not exclusion_ok(tri[nop[0][1]], tri[nop[0][2]]):
                continue
            a, b, c = (TERMS[i] for i in tri)
            ms = models([(p1[0], p1[1], p1[2]), (p2[0], p2[1], p2[2])], None, None)
            if not ms:
                continue
            f1 = follows(ms, c1[0], c1[1], c1[2])
            f2 = follows(ms, c2[0], c2[1], c2[2])
            kind = 'both' if f1 and f2 else 'onlyI' if f1 else 'onlyII' if f2 else 'neither'
            sig = (p1, p2, tri)
            if sig in seen:
                continue
            seen.add(sig)
            pool.append({'shape': si, 'terms': (a, b, c), 'prem': (p1, p2), 'cons': (c1, c2),
                         'f1': f1, 'f2': f2, 'kind': kind})
            break

from collections import Counter
# one statement pair may appear once only
uniq, sigs = [], set()
for r in pool:
    sig = tuple(sorted((tuple(r['prem'][0]), tuple(r['prem'][1])))) + tuple(sorted(r['terms']))
    if sig in sigs:
        continue
    sigs.add(sig)
    uniq.append(r)
pool = uniq
# balance the four answer types and keep the shape mix
want = {'both': 13, 'onlyI': 13, 'onlyII': 13, 'neither': 12}
rows, used = [], Counter()
for kind, need in want.items():
    picks = [r for r in pool if r['kind'] == kind]
    rng.shuffle(picks)
    by_shape = {}
    for r in picks:
        by_shape.setdefault(r['shape'], []).append(r)
    order = sorted(by_shape, key=lambda s: -len(by_shape[s]))
    while len([r for r in rows if r['kind'] == kind]) < need and any(by_shape.values()):
        for sh in order:
            if by_shape[sh] and len([r for r in rows if r['kind'] == kind]) < need:
                rows.append(by_shape[sh].pop(0))
rng.shuffle(rows)
print('selected', len(rows), Counter(r['kind'] for r in rows), 'shapes', len({r['shape'] for r in rows}))
json.dump(rows, open('audit/rows863.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
