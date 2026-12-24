#!/usr/bin/env python3
"""Batch 877 part eight: the last two repeated dice rows.

A two-view question is decided entirely by which five numbers appear, and the bank already holds all six of those,
so no seventh two-view question exists. The two extra rows are therefore turned into net questions: a freshly drawn
net whose fold puts the asked number opposite the number their own options already carry as the key.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from fix877d import net_svg, random_net

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'


def layout_of(fig):
    return tuple(sorted((round(float(a)), round(float(b)))
                        for a, b in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"', fig)
                        if float(a) > 3 and float(b) > 3))


def main():
    rng = random.Random(4242)
    d = json.load(open(P, encoding='utf8'))
    used = set()
    for q in d:
        if 'net of a cube' in q['q']['en'] and q.get('fig'):
            pairs = net_pairs(q['fig'])
            if pairs:
                used.add((layout_of(q['fig']), frozenset(frozenset((a, b)) for a, b in pairs.items())))
    fixed = 0
    seen_answer = set()
    for q in d:
        s = q['q']['en']
        if 'net of a cube' in s or 'Two views' in s or 'painted' in s:
            continue
        m = (re.search(r'shows (\d)', s) or re.search(r'If (\d) is on', s))
        if not m:
            continue
        n = int(m.group(1) or m.group(2))
        ans = 7 - n
        if (n, ans) in seen_answer:
            continue
        seen_answer.add((n, ans))
        if str(ans) not in [o['en'] for o in q['options']]:
            continue
        if 'opposite faces add up to 7' not in s and 'standard die' not in s and 'A die shows' not in s:
            continue
        # this row duplicates a plain top/bottom row: give it a net instead
        if sum(1 for x in d if re.search(r'shows (\d)|If (\d) is on', x['q']['en']) and
               (int(re.search(r'shows (\d)|If (\d) is on', x['q']['en']).group(1) or
                    re.search(r'shows (\d)|If (\d) is on', x['q']['en']).group(2))) == n) < 2:
            continue
        for _ in range(3000):
            cells, num = random_net(rng, n, ans)
            fig = net_svg(cells, num)
            pairs = net_pairs(fig)
            if not pairs or pairs.get(n) != ans:
                continue
            sig = (layout_of(fig), frozenset(frozenset((a, b)) for a, b in pairs.items()))
            if sig in used:
                continue
            used.add(sig)
            q['fig'] = fig
            q['q'] = {'en': f'In the given net of a cube, the number opposite {n} is',
                      'as': f'দিয়া ঘনকৰ নেটত {n} ৰ বিপৰীত সংখ্যা'}
            pl = '; '.join(f'{a} faces {b}' for a, b in sorted(pairs.items()) if a < b)
            q['explanation'] = {
                'en': (f'Folding the net along its edges brings two squares face to face at a time, and the fold '
                       f'pairs the squares as {pl}. So the square carrying {n} ends up facing the square carrying '
                       f'{ans}. The three pairs use all six numbers, so each number has exactly one opposite and '
                       f'the fold alone decides which.'),
                'as': (f'জালটো ধাৰৰ লগে লগে ভাঁজ কৰিলে দুটা বৰ্গ এটা সময়ত ইটোৱে সিটোৰ মুখামুখি হয়, আৰু ভাঁজে '
                       f'বৰ্গবোৰ {pl} হিচাপে যোৰা মিলায়। গতিকে {n} থকা বৰ্গটো {ans} থকা বৰ্গটোৰ বিপৰীত হয়। '
                       f'তিনিটা যোৰে ছটা সংখ্যাই ব্যৱহাৰ কৰে, গতিকে প্ৰতিটো সংখ্যাৰ এটাই বিপৰীত থাকে।')}
            fixed += 1
            break
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{fixed} repeated dice rows turned into net questions')


if __name__ == '__main__':
    main()
