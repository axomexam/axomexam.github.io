#!/usr/bin/env python3
"""rrb-ntpc venn diagrams: pair rows rebuilt, arrangement rows explained, three stems repaired."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
import venn_pairs as V

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/venn-diagrams/question-001.json'
BASE = '/tmp/b1346.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXPL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'expl-venn-1346.json'), encoding='utf8'))

T1 = [1, 2, 4, 5, 6, 7, 8, 10, 15, 17, 19, 20, 21, 22, 23, 24, 25, 28, 30, 35, 37, 38, 41, 46,
      49, 51, 55, 58, 61, 62, 64, 65, 70, 71, 73, 77, 78, 79]
INS = list(V.INSIDE) + [('Sparrow', 'Living things', 'চৰাই-জাতি', 'জীৱ')]
OVL = list(V.OVERLAP)
SEP = list(V.SEPARATE)
POOL = {'ins': INS, 'ovl': OVL, 'sep': SEP}

STEM = {
    27: ('Three classes are given: Doctors, Engineers and Singers. Which arrangement of circles represents them?',
         'তিনিটা শ্ৰেণী দিয়া আছে: চিকিৎসক, অভিযন্তা আৰু গায়ক। কোন বিন্যাসে সিহঁতক বুজায়?'),
    43: ('Three classes are given: Workers, Doctors and Teachers. Which arrangement of circles represents them?',
         'তিনিটা শ্ৰেণী দিয়া আছে: কৰ্মী, চিকিৎসক আৰু শিক্ষক। কোন বিন্যাসে সিহঁতক বুজায়?'),
    59: ('Three classes are given: Persons, Tall persons and Players. Which arrangement of circles represents them?',
         'তিনিটা শ্ৰেণী দিয়া আছে: লোক, ওখ লোক আৰু খেলুৱৈ। কোন বিন্যাসে সিহঁতক বুজায়?'),
}
OPTFIX = {
    14: ('One circle completely inside a second, and the third inside the first',
         'A circle for lotus inside flowers, with red flowers separate',
         'পদুম ফুলৰ ভিতৰত, আৰু ৰঙা ফুল বেলেগে'),
    27: ('Three circles that all overlap one another',
         'Two separate circles, and the third inside one of them',
         'দুটা সুকীয়া বৃত্ত, আৰু তৃতীয়টো এটাৰ ভিতৰত'),
    68: ('Three circles that all overlap one another',
         'Two separate circles, and the third inside one of them',
         'দুটা সুকীয়া বৃত্ত, আৰু তৃতীয়টো এটাৰ ভিতৰত'),
}
KEYOVER = {55: ('Cats', 'Horses')}
RELNAME = {'sep': 'two separate circles', 'ins': 'one circle inside another', 'ovl': 'two partly overlapping circles'}

FACT = {
    'sep': 'No member of {a} is a member of {b}, so the two classes need separate circles that do not touch.',
    'ins': 'Every member of {a} is a member of {b}, so the circle of {a} lies completely inside the circle of {b}.',
    'ovl': 'Some members of {a} are members of {b} and some are not, so the two circles partly overlap.',
}
FACTA = {
    'sep': '{a} ৰ কোনো সদস্য {b} নহয়, গতিকে দুয়ো শ্ৰেণীৰ বাবে নুচুই থকা সুকীয়া বৃত্ত লাগে।',
    'ins': '{a} ৰ প্ৰতিটো সদস্য {b} ৰ সদস্য, গতিকে {a} ৰ বৃত্ত {b} ৰ বৃত্তৰ ভিতৰত সম্পূৰ্ণ সোমাই থাকে।',
    'ovl': '{a} ৰ কিছুমান সদস্য {b} আৰু কিছুমান নহয়, গতিকে দুয়ো বৃত্ত আংশিকভাৱে ওপৰত পৰে।',
}
NEED = {'sep': 'two circles that do not touch', 'ins': 'one circle inside the other', 'ovl': 'partly overlapping circles'}
NEEDA = {'sep': 'নুচুই থকা দুটা বৃত্ত', 'ins': 'এটা বৃত্ত আনটোৰ ভিতৰত', 'ovl': 'আংশিক ওপৰত পৰা বৃত্ত'}


def relof(stem):
    if 'two separate circles' in stem:
        return 'sep'
    if 'one circle inside another' in stem:
        return 'ins'
    return 'ovl'


def lookup(a, b):
    for k, pool in POOL.items():
        for t in pool:
            if t[0] == a and t[1] == b:
                return k, t
    raise KeyError((a, b))


qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
    if i in OPTFIX:
        old, new, newa = OPTFIX[i]
        for o in q['options']:
            if o['en'] == old:
                o['en'], o['as'] = new, newa
    if i in T1:
        key = q['options'][q['correct']]['en']
        a, b = [x.strip() for x in key.split(' and ')]
        if i in KEYOVER:
            a, b = KEYOVER[i]
            key = f'{a} and {b}'
        r, t = lookup(a, b)
        q['q']['en'] = q['q']['en'].split('?')[0] + '?'
        q['q']['as'] = q['q']['as'].split('?')[0] + '?'
        others = [k for k in ('ins', 'ovl', 'sep') if k != r]
        picks = []
        for n in range(3):
            pool_key = others[0] if n < 2 else others[1]
            pool = POOL[pool_key]
            start = (i * 7 + n * 5 + i // 3) % len(pool)
            for step in range(len(pool)):
                cand = pool[(start + step) % len(pool)]
                name = f'{cand[0]} and {cand[1]}'
                if name == key or name in [p[0] for p in picks]:
                    continue
                picks.append((name, cand[2] + ' আৰু ' + cand[3], pool_key))
                break
        opts = [(key, t[2] + ' আৰু ' + t[3])] + [(p[0], p[1]) for p in picks]
        q['options'] = [{'en': e, 'as': s.translate(D)} for e, s in opts]
        q['correct'] = 0
        fact = FACT[r].format(a=a, b=b)
        facta = FACTA[r].format(a=t[2], b=t[3])
        cl = '; '.join(f'the {p[0]} pair needs {NEED[p[2]]}' for p in picks)
        cla = ', '.join(f'{p[0]} যোৰৰ বাবে {NEEDA[p[2]]} লাগে' for p in picks)
        q['explanation'] = {
            'en': f'{fact} In the same set {cl}, so only the keyed pair fits {RELNAME[r]}. Check: {fact}',
            'as': f'{facta} একেই শাৰীত {cla}, গতিকে কেৱল মূল যোৰটোৱে মিলে। পৰীক্ষা: {facta}'.translate(D),
        }
    else:
        work_en, clause_en, work_as, clause_as = EXPL[str(i)]
        q['explanation'] = {
            'en': f'{work_en} {clause_en} Check: {work_en}',
            'as': f'{work_as} {clause_as} পৰীক্ষা: {work_as}'.translate(D),
        }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'pair rows', len(T1), 'short', len(short), short[:8])
