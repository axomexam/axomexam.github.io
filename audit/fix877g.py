#!/usr/bin/env python3
"""Batch 877 part seven: the two dice rows that had no unused number left.

Six "top face to bottom face" rows already cover all six numbers, so the two extra dice questions could only repeat
one of them. They are turned into two-view questions instead, with views that no other row uses, and their options
are rebuilt around the answer that elimination gives.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import two_views

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'


def main():
    rng = random.Random(87)
    d = json.load(open(P, encoding='utf8'))
    existing = set()
    for q in d:
        m = re.search(r'show ([\d,\sand]+?) in the first view and ([\d,\sand]+?) in the second', q['q']['en'])
        if m:
            existing.add(frozenset(int(x) for x in re.findall(r'\d', m.group(1) + m.group(2))))
    targets = [q for q in d
               if re.match(r'(A standard die shows|On a dice, opposite|A die shows )', q['q']['en'])]
    answers = {}
    for q in targets:
        m = re.search(r'shows (\d)|If (\d) is on', q['q']['en'])
        n = int(m.group(1) or m.group(2))
        answers.setdefault(str(7 - n), []).append(q)
    extras = [q for v in answers.values() for q in v[1:]]
    fixed = 0
    for q in extras:
        while True:
            t = rng.randint(1, 6)
            rest = [x for x in range(1, 7) if x != t]
            rng.shuffle(rest)
            seen = rest[:4]
            if frozenset([t] + seen) in existing:
                continue
            existing.add(frozenset([t] + seen))
            break
        v1, v2 = seen[:2], seen[2:]
        ans = [x for x in range(1, 7) if x != t and x not in seen][0]
        stem = (f'Two views of the same die show {v1[0]}, {v1[1]} and {t} in the first view and '
                f'{v2[0]}, {v2[1]} and {t} in the second. The number on the face opposite {t} is')
        q['q'] = {'en': stem,
                  'as': (f'একে লুডুৰ দুটা দৃশ্যত প্ৰথমটোত {v1[0]}, {v1[1]} আৰু {t}, দ্বিতীয়টোত {v2[0]}, {v2[1]} '
                         f'আৰু {t} দেখা যায়। {t}-ৰ বিপৰীত পিঠিৰ সংখ্যা')}
        others = [x for x in range(1, 7) if x != ans][:3]
        opts = [ans] + others
        rng.shuffle(opts)
        q['options'] = [{'en': str(v), 'as': str(v)} for v in opts]
        q['correct'] = opts.index(ans)
        q['explanation'] = {
            'en': (f'The first view shows {t} next to {v1[0]} and {v1[1]}, the second shows {t} next to {v2[0]} and '
                   f'{v2[1]}, and faces seen together are neighbours. So {t} touches {seen[0]}, {seen[1]}, '
                   f'{seen[2]} and {seen[3]}, which leaves only {ans} among 1 to 6, and that is the face opposite '
                   f'{t}.'),
            'as': (f'প্ৰথম দৃশ্যত {t}-ৰ লগত {v1[0]} আৰু {v1[1]}, দ্বিতীয়ত {t}-ৰ লগত {v2[0]} আৰু {v2[1]} দেখা '
                   f'যায়, আৰু একেলগে দেখা পিঠিবোৰ কাষৰীয়া। গতিকে {t}-এ {seen[0]}, {seen[1]}, {seen[2]} আৰু '
                   f'{seen[3]}-ক স্পৰ্শ কৰে, 1 ৰ পৰা 6 ৰ ভিতৰত কেৱল {ans} বাকী থাকে, সেয়াই {t}-ৰ বিপৰীত।')}
        assert two_views(q['q']['en']) == ans, (stem, ans)
        fixed += 1
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{fixed} extra dice rows turned into two-view questions')


if __name__ == '__main__':
    main()
