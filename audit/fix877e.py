#!/usr/bin/env python3
"""Batch 877 part five: the questions that still repeated another row.

Two kinds of repeat were left. Two dice questions asked the same arithmetic (a 3 on top, answer 4) as two other
rows, and several nets carried the same numbering, so the same six numbers paired up the same way even though the
net was drawn differently. The dice rows now use different numbers, and every repeated net is redrawn until its
opposite pairs differ from the row it repeated, which makes it a different puzzle rather than a copy.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from fix877d import net_svg, random_net

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'


def pairing(pairs):
    return frozenset(frozenset((a, b)) for a, b in pairs.items())


def dice_fixes(d):
    n = 0
    for q in d:
        s = q['q']['en']
        opts = [o['en'] for o in q['options']]
        if s == 'On a dice, opposite faces add up to 7. If 3 is on top, which number is at the bottom?':
            q['q'] = {'en': 'On a dice, opposite faces add up to 7. If 5 is on top, which number is at the bottom?',
                      'as': 'পাশাত বিপৰীত পিঠিৰ যোগফল 7। যদি 5 ওপৰত থাকে, তলৰ সংখ্যা কি?'}
            q['correct'] = opts.index('2')
            q['explanation'] = {
                'en': ('Opposite faces of a die add to 7, so the bottom face is 7 minus the top face: 7 − 5 = 2. '
                       'The pairs 1–6, 2–5 and 3–4 always hold, so a 5 on top puts its partner 2 underneath.'),
                'as': ('পাশাৰ বিপৰীত পিঠিৰ যোগফল 7, গতিকে তলৰ পিঠি = 7 − ওপৰৰ পিঠি = 7 − 5 = 2। 1–6, 2–5 আৰু '
                       '3–4 যোৰবোৰ সদায় থাকে, গতিকে ওপৰত 5 থাকিলে তলত তাৰ যোৰধৰা 2 থাকে।')}
            n += 1
        elif s.startswith('A die shows 4 on its top face and 2 on its front face'):
            q['q'] = {'en': 'A die shows 1 on its top face and 3 on its front face. Which number is on the bottom face?',
                      'as': 'পাশাৰ ওপৰৰ পিঠিত 1 আৰু সন্মুখৰ পিঠিত 3 আছে। তলৰ পিঠিত কোন সংখ্যা?'}
            q['options'] = [{'en': '6', 'as': '6'}, {'en': '2', 'as': '2'}, {'en': '4', 'as': '4'},
                            {'en': '5', 'as': '5'}]
            q['correct'] = 0
            q['explanation'] = {
                'en': ('Opposite faces of a die add to 7, so with 1 on top the bottom face is 7 − 1 = 6. The front '
                       'face 3 does not change that, and 3 is a neighbour of 1, which a real die allows.'),
                'as': ('পাশাৰ বিপৰীত পিঠিৰ যোগফল 7, গতিকে ওপৰত 1 থাকিলে তলৰ পিঠি 7 − 1 = 6 হয়। সন্মুখৰ পিঠি '
                       '3-এ এইটো সলনি নকৰে, আৰু প্ৰকৃত পাশাত 3, 1-ৰ কাষৰীয়া পিঠি হয়।')}
            n += 1
    return n


def main():
    rng = random.Random(1877)
    d = json.load(open(P, encoding='utf8'))
    dice = dice_fixes(d)
    seen = {}
    nets = 0
    for i, q in enumerate(d):
        s = q['q']['en']
        if 'net of a cube' not in s or 'opposite' not in s:
            continue
        t = int(re.search(r'opposite (\d)', s).group(1))
        pairs = net_pairs(q['fig'])
        if not pairs:
            continue
        key = pairing(pairs)
        if key not in seen:
            seen[key] = i
            continue
        opp = int(q['options'][q['correct']]['en'])
        for _ in range(400):
            cells, num = random_net(rng, t, opp)
            fig = net_svg(cells, num)
            new_pairs = net_pairs(fig)
            if new_pairs and new_pairs.get(t) == opp and pairing(new_pairs) not in seen:
                q['fig'] = fig
                seen[pairing(new_pairs)] = i
                pl = '; '.join(f'{a} faces {b}' for a, b in sorted(new_pairs.items()) if a < b)
                q['explanation'] = {
                    'en': (f'Folding the net along its edges brings two squares face to face at a time, and the fold '
                           f'pairs the squares as {pl}. So the square carrying {t} ends up facing the square '
                           f'carrying {opp}. The three pairs use all six numbers, so each number has exactly one '
                           f'opposite and the fold alone decides which.'),
                    'as': (f'জালটো ধাৰৰ লগে লগে ভাঁজ কৰিলে দুটা বৰ্গ এটা সময়ত ইটোৱে সিটোৰ মুখামুখি হয়, আৰু ভাঁজে '
                           f'বৰ্গবোৰ {pl} হিচাপে যোৰা মিলায়। গতিকে {t} থকা বৰ্গটো {opp} থকা বৰ্গটোৰ বিপৰীত হয়। '
                           f'তিনিটা যোৰে ছটা সংখ্যাই ব্যৱহাৰ কৰে, গতিকে প্ৰতিটো সংখ্যাৰ এটাই বিপৰীত থাকে।')}
                nets += 1
                break
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{dice} dice questions given different numbers, {nets} repeated nets redrawn with a new pairing')


if __name__ == '__main__':
    main()
