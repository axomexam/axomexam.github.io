#!/usr/bin/env python3
"""Batch 878 part two: the rrb-ntpc rows that still repeated another puzzle.

A net with the numbers 1 to 6 can pair its faces in only fifteen ways, and every one of those fifteen pairings was
already used for the number 2. The rows that still repeated therefore ask about a different face of their net,
choosing a face whose opposite is already printed among that row's four options, so the options keep their meaning
and only the question and the key move.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from fix877d import net_svg, random_net

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/cube-dice/question-001.json'


def optval(o):
    m = re.search(r'>(\d+)</text>', o.get('fig', '') or '')
    return m.group(1) if m else ''


def pairing(pairs):
    return frozenset(frozenset((a, b)) for a, b in pairs.items())


def explain(t, k, pairs):
    pl = sorted((a, b) for a, b in pairs.items() if a < b)
    en_pairs = ', '.join(f'{a} faces {b}' for a, b in pl)
    as_pairs = ', '.join(f'{a} ৰ বিপৰীত {b}' for a, b in pl)
    en = (f'Folding this net along its edges gives three pairs of faces that end up facing each other: {en_pairs}. '
          f'Squares that sit two places apart in one straight strip always fold onto opposite faces, and the squares '
          f'left over close the cube on the two remaining faces. The asked face carries {t}, so the face opposite it '
          f'carries {k}.')
    as_ = (f'এই নেটখন ধাৰে ধাৰে ভাঁজ কৰিলে তিনিটা যোৰ পিঠি ইটোৱে সিটোৰ মুখামুখি হয়: {as_pairs}। এটা সৰল শাৰীত '
           f'দুগৰ বৰ্গ সদায় ইটোৱে সিটোৰ বিপৰীত পিঠিত পৰে, আৰু বাকী থকা বৰ্গবোৰে ঘনকটোৰ বাকী দুখন পিঠি বন্ধ কৰে। '
           f'সোধা পিঠিত {t} আছে, গতিকে তাৰ বিপৰীত পিঠিত {k} থাকে।')
    return en, as_


def main():
    import random
    rng = random.Random(8878)
    d = json.load(open(P, encoding='utf8'))
    seen = set()
    retargeted = 0
    redrawn = 0
    for q in d:
        t = int(re.search(r'marked with (\d+)', q['q']['en']).group(1))
        pairs = net_pairs(q['fig'])
        if not pairs:
            continue
        if (pairing(pairs), t) not in seen:
            seen.add((pairing(pairs), t))
            continue
        opts = [optval(o) for o in q['options']]
        pick = None
        for t2 in range(1, 7):
            if (pairing(pairs), t2) in seen or str(pairs[t2]) not in opts:
                continue
            pick = t2
            break
        if pick:
            opp = pairs[pick]
            q['q']['en'] = re.sub(r'marked with \d+', f'marked with {pick}', q['q']['en'])
            q['q']['as'] = re.sub(r'\d+ ৰ বিপৰীত', f'{pick} ৰ বিপৰীত', q['q']['as'])
            q['correct'] = opts.index(str(opp))
            seen.add((pairing(pairs), pick))
            q['explanation'] = dict(zip(('en', 'as'), explain(pick, opp, pairs)))
            retargeted += 1
            continue
        k = int(optval(q['options'][q['correct']]))
        for _ in range(5000):
            cells, num = random_net(rng, t, k)
            fig = net_svg(cells, num)
            new_pairs = net_pairs(fig)
            if not new_pairs or new_pairs.get(t) != k or (pairing(new_pairs), t) in seen:
                continue
            q['fig'] = fig
            seen.add((pairing(new_pairs), t))
            q['explanation'] = dict(zip(('en', 'as'), explain(t, k, new_pairs)))
            redrawn += 1
            break
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{retargeted} rows now ask about a different face, {redrawn} nets redrawn')


if __name__ == '__main__':
    main()
