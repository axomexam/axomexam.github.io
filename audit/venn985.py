#!/usr/bin/env python3
"""Batch 985: Venn diagrams. The numbers are drawn inside the picture, so each row is read from the
circle centres and the text positions: a number belongs to the region of the circles that contain it."""
import json
import re

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/venn-diagrams/question-001.json'


def regions(fig):
    cs = [(int(a), int(b), int(c)) for a, b, c in
          re.findall(r'<circle cx="(\d+)" cy="(\d+)" r="(\d+)"', fig)]
    nums = [(int(x), int(y), int(v)) for x, y, v in
            re.findall(r'<text x="(\d+)" y="(\d+)"[^>]*>(\d+)<', fig)]
    out = {}
    for x, y, v in nums:
        key = frozenset(i for i, (cx, cy, r) in enumerate(cs)
                        if (x - cx) ** 2 + (y - cy) ** 2 <= r * r)
        out[key] = v
    return len(cs), out


def val(reg, k, d=0):
    return reg.get(frozenset(k), d)


def solve(q):
    n, reg = regions(q['fig'])
    t = q['q']['en'].lower()
    if n == 2:
        A, B, AB, N = val(reg, [0]), val(reg, [1]), val(reg, [0, 1]), val(reg, [])
        if 'a only' in t:
            return A
        if 'both a and b' in t:
            return AB
        if 'a (either part)' in t or t.strip().startswith('how many belong to a?'):
            return A + AB
        if 'exactly one' in t:
            return A + B
        if 'at least one' in t:
            return A + B + AB
        if 'neither' in t:
            return N
        if 'total' in t:
            return A + B + AB + N
        if 'not belong to a' in t or 'do not belong to a' in t:
            return B + N
        if re.search(r'\bb only\b', t):
            return B
        if re.search(r'a but not b', t):
            return A
        if re.search(r'b but not a', t):
            return B
    if n == 3:
        A, B, C = val(reg, [0]), val(reg, [1]), val(reg, [2])
        AB, AC, BC = val(reg, [0, 1]), val(reg, [0, 2]), val(reg, [1, 2])
        ABC = val(reg, [0, 1, 2])
        N = val(reg, [])
        if re.search(r'a and b (?:but not c|only)', t):
            return AB
        if re.search(r'a and c (?:but not b|only)', t):
            return AC
        if re.search(r'b and c (?:but not a|only)', t):
            return BC
        if 'all three' in t:
            return ABC
        if 'exactly two' in t:
            return AB + AC + BC
        if 'none of the three' in t:
            return N
        if re.search(r'\ba only\b', t):
            return A
        if re.search(r'\bb only\b', t):
            return B
        if re.search(r'\bc only\b', t):
            return C
        if t.strip().startswith('how many belong to a?'):
            return A + AB + AC + ABC
    return None


def geom(fig):
    """Relation of each pair of circles: contains, overlap or disjoint."""
    cs = [(int(a), int(b), int(c)) for a, b, c in
          re.findall(r'<circle cx="(\d+)" cy="(\d+)" r="(\d+)"', fig)]
    c = o = d = 0
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            x1, y1, r1 = cs[i]
            x2, y2, r2 = cs[j]
            dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            if dist + min(r1, r2) <= max(r1, r2) + 1:
                c += 1
            elif dist < r1 + r2:
                o += 1
            else:
                d += 1
    return (c, o, d)


SHAPE = {'chain': (3, 0, 0), 'two_in_one': (2, 0, 1), 'overlap': (0, 3, 0),
         'pair_apart': (1, 0, 2)}
REL = {30: 'chain', 31: 'two_in_one', 32: 'overlap', 33: 'two_in_one', 34: 'pair_apart',
       35: 'two_in_one', 36: 'two_in_one', 37: 'overlap', 38: 'chain', 39: 'two_in_one',
       40: 'two_in_one', 41: 'chain', 42: 'two_in_one', 43: 'chain', 44: 'two_in_one',
       45: 'chain'}


def solve_rel(q, i):
    want = SHAPE[REL[i]]
    hits = [j for j, o in enumerate(q['options']) if geom(o['fig']) == want]
    if len(hits) == 1:
        return ('rel', hits[0], want)
    return ('rel', None, want)


SHAPE_TXT = {
 'chain': ('each of the three sets sits inside the next, so the circles form a single chain',
           'তিনিওটাই পৰস্পৰৰ ভিতৰত সোমাই আছে, গতিকে বৃত্তবোৰ এটা শৃংখল হয়'),
 'two_in_one': ('two separate groups lie inside the third, so two small circles sit inside one big one',
                'দুটাকৈ সুকীয়া গোট তৃতীয়টোৰ ভিতৰত, গতিকে দুটা সৰু বৃত্ত এটা ডাঙৰ বৃত্তৰ ভিতৰত'),
 'overlap': ('all three sets overlap one another, so the circles cut through each other',
             'তিনিওটাই ইটোৱে সিটোৰ মাজত সোমাই আছে, গতিকে বৃত্তবোৰে এটাই আনটো কাটে'),
 'pair_apart': ('one set lies inside another while the third stands well apart',
                'এটাই আনটোৰ ভিতৰত, কিন্তু তৃতীয়টো বেলেগকৈ আছে'),
}


def write(qs):
    import render
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['option']
        num = re.findall(r'>(\d+)<', q['options'][q['correct']]['fig'])
        wrong = [o['option'] for j, o in enumerate(q['options']) if j != q['correct']]
        if i in REL:
            t_en, t_as = SHAPE_TXT[REL[i]]
            en = ('Work out the relation before looking at the pictures: %s. Of the four options only %s '
                  'draws that relation, while %s, %s and %s show a different one. Check: "%s" so the '
                  'answer is %s.' % (t_en, key, wrong[0], wrong[1], wrong[2],
                                     q['q']['en'].rstrip('?'), key))
            asm = ('ছবি চোৱাৰ আগতে সম্পৰ্কটো ঠিক কৰা: %s। চাৰিটা বিকল্পৰ মাজত কেৱল %s য়ে তাক দেখুৱায়, '
                   'আনহাতে %s, %s আৰু %s বেলেগ সম্পৰ্ক দেখুৱায়। পৰীক্ষা: উত্তৰ %s।'
                   % (t_as, key, wrong[0], wrong[1], wrong[2], key))
        else:
            n, reg = regions(q['fig'])
            drawn = ', '.join('%s in region %s' % (v, '+'.join(str(x + 1) for x in sorted(k)) or 'outside')
                              for k, v in sorted(reg.items(), key=lambda kv: sorted(kv[0])))
            v = solve(q)
            en = ('Read the numbers inside the circles first: %s. The region the question names holds %s, '
                  'so the value is %s and any choice that adds a neighbouring region is one step off. '
                  'Check: "%s" so the answer is %s.'
                  % (drawn, v, v, q['q']['en'].rstrip('?'), num[0] if num else v))
            asm = ('বৃত্তৰ ভিতৰৰ সংখ্যাবোৰ প্ৰথমে পঢ়া: %s। প্ৰশ্নই নাম লোৱা অংশত %s আছে, গতিকে মান %s; '
                   'কাষৰীয়া অংশ যোগ কৰিলে উত্তৰ এখোজ আঁতৰি যায়। পৰীক্ষা: উত্তৰ %s।'
                   % (drawn, v, v, num[0] if num else v))
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = ok = 0
    for i, q in enumerate(qs):
        v = solve(q)
        key = q['options'][q['correct']]['fig']
        k = int(re.findall(r'>(\d+)<', key)[0]) if re.findall(r'>(\d+)<', key) else None
        if v is None:
            print(i, 'unhandled', q['q']['en'][:60])
        elif k is not None and v != k:
            bad += 1
            print(i, 'MISMATCH got', v, 'key', k, '|', q['q']['en'][:60])
        else:
            ok += 1
    print('matched', ok, 'mismatched', bad)
    if not bad:
        write(qs)


if __name__ == '__main__':
    main()
