#!/usr/bin/env python3
"""Batch 877 part three: the net questions that were printed twice.

Eight net-and-target pairs appear twice in the bank, so the second copy asked exactly what the first one asked.
Each repeat now asks about a different number on the same net, choosing one whose opposite is already among its
printed options, so the options, the key and the explanation all stay honest.
"""
import collections
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    used = set()
    groups = collections.defaultdict(list)
    for i, q in enumerate(d):
        s = q['q']['en']
        if 'net of a cube' in s and 'opposite' in s:
            t = re.search(r'opposite (\d)', s).group(1)
            groups[(q['fig'], t)].append(i)
            used.add((q['fig'], t))
    changed = 0
    for (fig, t), idx in groups.items():
        if len(idx) < 2:
            continue
        pairs = net_pairs(fig)
        for i in idx[1:]:
            q = d[i]
            opts = [o['en'] for o in q['options']]
            pick = None
            for t2 in sorted(pairs):
                if t2 == t:
                    continue
                if str(pairs[t2]) in opts and (fig, str(t2)) not in used:
                    pick = (t2, pairs[t2])
                    break
            if not pick:
                continue
            t2, opp = pick
            q['q']['en'] = re.sub(r'opposite \d', f'opposite {t2}', q['q']['en'])
            q['q']['as'] = re.sub(r'\d+ ৰ বিপৰীত', f'{t2} ৰ বিপৰীত', q['q']['as'])
            q['correct'] = opts.index(str(opp))
            pl = '; '.join(f'{a} faces {b}' for a, b in sorted(pairs.items()) if a < b)
            q['explanation'] = {
                'en': (f'Folding the net along its edges brings two squares face to face at a time, and the fold '
                       f'pairs the squares as {pl}. So the square carrying {t2} ends up facing the square carrying '
                       f'{opp}. The three pairs use all six numbers, so each number has exactly one opposite and '
                       f'the fold alone decides which.'),
                'as': (f'জালটো ধাৰৰ লগে লগে ভাঁজ কৰিলে দুটা বৰ্গ এটা সময়ত ইটোৱে সিটোৰ মুখামুখি হয়, আৰু ভাঁজে '
                       f'বৰ্গবোৰ {pl} হিচাপে যোৰা মিলায়। গতিকে {t2} থকা বৰ্গটো {opp} থকা বৰ্গটোৰ বিপৰীত হয়। '
                       f'তিনিটা যোৰে ছটা সংখ্যাই ব্যৱহাৰ কৰে, গতিকে প্ৰতিটো সংখ্যাৰ এটাই বিপৰীত থাকে।')}
            used.add((fig, str(t2)))
            changed += 1
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{changed} repeated net questions now ask a different number')


if __name__ == '__main__':
    main()
