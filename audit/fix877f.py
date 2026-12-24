#!/usr/bin/env python3
"""Batch 877 part six: a final pass so that no two questions ask the same thing.

Dice rows are grouped by the number shown and the answer it gives; a repeat takes a number that no other row uses,
keeping its own options where they allow it. Net rows are grouped by the layout of their squares, the opposite
pairs the fold produces and the number asked; a repeat is redrawn until all three differ from every other row.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from fix877d import net_svg, random_net

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'


def shown(q):
    s = q['q']['en']
    m = (re.search(r'shows (\d)', s) or re.search(r'If (\d) is on (?:the )?top', s)
         or re.search(r'(?:die|dice) shows (\d) on its top', s))
    return int(m.group(1)) if m else None


def layout_of(fig):
    return tuple(sorted((round(float(a)), round(float(b)))
                        for a, b in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"', fig)
                        if float(a) > 3 and float(b) > 3))


def pairing(pairs):
    return frozenset(frozenset((a, b)) for a, b in pairs.items())


def main():
    rng = random.Random(87777)
    d = json.load(open(P, encoding='utf8'))
    used = set()
    dice = 0
    for q in d:
        s = q['q']['en']
        if 'net of a cube' in s:
            continue
        n = shown(q)
        if n is None:
            continue
        opts = [o['en'] for o in q['options']]
        if (n, str(7 - n)) in used or str(7 - n) not in opts:
            for cand in (6, 5, 4, 3, 2, 1):
                if (cand, str(7 - cand)) in used or str(7 - cand) not in opts:
                    continue
                q['q']['en'] = re.sub(r'(?:shows |If |die shows )' + str(n) + r'(?= )',
                                      lambda m: m.group(0).replace(str(n), str(cand)), q['q']['en'], count=1)
                q['q']['as'] = re.sub(rf'\b{n}\b', str(cand), q['q']['as'], count=1)
                q['correct'] = opts.index(str(7 - cand))
                n = cand
                dice += 1
                break
        used.add((n, str(7 - n)))
    seen = set()
    nets = 0
    for q in d:
        s = q['q']['en']
        if 'net of a cube' not in s or 'opposite' not in s:
            continue
        t = int(re.search(r'opposite (\d)', s).group(1))
        pairs = net_pairs(q['fig'])
        if not pairs:
            continue
        sig = (layout_of(q['fig']), pairing(pairs), t)
        if sig not in seen:
            seen.add(sig)
            continue
        opp = int(q['options'][q['correct']]['en'])
        for _ in range(2000):
            cells, num = random_net(rng, t, opp)
            fig = net_svg(cells, num)
            new_pairs = net_pairs(fig)
            if not new_pairs or new_pairs.get(t) != opp:
                continue
            new_sig = (layout_of(fig), pairing(new_pairs), t)
            if new_sig in seen:
                continue
            q['fig'] = fig
            seen.add(new_sig)
            pl = '; '.join(f'{a} faces {b}' for a, b in sorted(new_pairs.items()) if a < b)
            q['explanation'] = {
                'en': (f'Folding the net along its edges brings two squares face to face at a time, and the fold '
                       f'pairs the squares as {pl}. So the square carrying {t} ends up facing the square carrying '
                       f'{opp}. The three pairs use all six numbers, so each number has exactly one opposite and '
                       f'the fold alone decides which.'),
                'as': (f'জালটো ধাৰৰ লগে লগে ভাঁজ কৰিলে দুটা বৰ্গ এটা সময়ত ইটোৱে সিটোৰ মুখামুখি হয়, আৰু ভাঁজে '
                       f'বৰ্গবোৰ {pl} হিচাপে যোৰা মিলায়। গতিকে {t} থকা বৰ্গটো {opp} থকা বৰ্গটোৰ বিপৰীত হয়। '
                       f'তিনিটা যোৰে ছটা সংখ্যাই ব্যৱহাৰ কৰে, গতিকে প্ৰতিটো সংখ্যাৰ এটাই বিপৰীত থাকে।')}
            nets += 1
            break
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{dice} dice rows renumbered, {nets} nets redrawn')


if __name__ == '__main__':
    main()
