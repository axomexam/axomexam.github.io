#!/usr/bin/env python3
"""Batch 878 part four: the two rows that were left when random nets ran out.

Random hexominoes only ever produced a handful of the fifteen possible pairings, so the last two rows could not find
a free puzzle that way. Here the net is built to order instead: the cross shape has a fixed set of three opposite
square-pairs, so any pairing of the numbers 1 to 6 can be written onto it, and the row gets exactly the puzzle that
no other row asks.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from fix877d import fold, net_svg

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/cube-dice/question-001.json'
CROSS = [(0, 1), (1, 1), (2, 1), (3, 1), (1, 0), (1, 2)]


def pairing(pairs):
    return frozenset(frozenset((a, b)) for a, b in pairs.items())


def optval(o):
    m = re.search(r'>(\d+)</text>', o.get('fig', '') or '')
    return m.group(1) if m else ''


def digit_fig(v):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            f'<text x="50" y="70" font-size="56" font-family="Arial, Helvetica, sans-serif" font-weight="700" '
            f'text-anchor="middle" fill="#334155">{v}</text></svg>')


def explain(t, k, pairs):
    pl = sorted((a, b) for a, b in pairs.items() if a < b)
    en_pairs = ', '.join(f'{a} faces {b}' for a, b in pl)
    as_pairs = ', '.join(f'{a} ৰ বিপৰীত {b}' for a, b in pl)
    return ((f'Folding this net along its edges gives three pairs of faces that end up facing each other: {en_pairs}. '
             f'Squares that sit two places apart in one straight strip always fold onto opposite faces, and the '
             f'squares left over close the cube on the two remaining faces. The asked face carries {t}, so the face '
             f'opposite it carries {k}.'),
            (f'এই নেটখন ধাৰে ধাৰে ভাঁজ কৰিলে তিনিটা যোৰ পিঠি ইটোৱে সিটোৰ মুখামুখি হয়: {as_pairs}। এটা সৰল শাৰীত '
             f'দুগৰ বৰ্গ সদায় ইটোৱে সিটোৰ বিপৰীত পিঠিত পৰে, আৰু বাকী থকা বৰ্গবোৰে ঘনকটোৰ বাকী দুখন পিঠি বন্ধ কৰে। '
             f'সোধা পিঠিত {t} আছে, গতিকে তাৰ বিপৰীত পিঠিত {k} থাকে।'))


def cell_pairs():
    normals = fold(set(CROSS))
    cells = sorted(CROSS)
    pairs, used = [], set()
    for c in cells:
        if c in used:
            continue
        opp = [x for x in cells if normals[x] == tuple(-v for v in normals[c])][0]
        pairs.append((c, opp))
        used.update({c, opp})
    return pairs


def net_for(numbers_pairs, order):
    """Write the wanted opposite pairs onto the cross so the fold produces exactly them."""
    cp = cell_pairs()
    num = {}
    for (a, b), (c1, c2) in zip(numbers_pairs, cp):
        if order:
            num[c1], num[c2] = a, b
        else:
            num[c1], num[c2] = b, a
    return net_svg(CROSS, num)


def main():
    import itertools
    import random
    rng = random.Random(7788)
    d = json.load(open(P, encoding='utf8'))
    seen = set()
    for q in d:
        pr = net_pairs(q['fig'])
        if pr:
            seen.add((pairing(pr), int(re.search(r'marked with (\d+)', q['q']['en']).group(1))))
    nums = [1, 2, 3, 4, 5, 6]
    combos = []
    first = nums[0]
    for rest in itertools.permutations(nums[1:]):
        seq = (first,) + rest
        if seq[0] > seq[1]:
            continue
        pairs = [(seq[0], seq[1]), (seq[2], seq[3]), (seq[4], seq[5])]
        for t in nums:
            combos.append((pairs, t))
    fixed = 0
    for q in d:
        pr = net_pairs(q['fig'])
        t = int(re.search(r'marked with (\d+)', q['q']['en']).group(1))
        if not pr or (pairing(pr), t) not in seen:
            continue
        for pairs, target in combos:
            fig = net_for(pairs, rng.random() < 0.5)
            got = net_pairs(fig)
            if not got:
                continue
            sig = (pairing(got), target)
            if sig in seen:
                continue
            opp = got[target]
            others = [x for x in nums if x != opp]
            rng.shuffle(others)
            vals = [str(opp)] + [str(x) for x in others[:3]]
            rng.shuffle(vals)
            q['fig'] = fig
            q['q'] = {'en': f'The given net is folded to form a cube. Which number will be on the face opposite to '
                            f'the face marked with {target}?',
                      'as': f'দিয়া নেটখন ভাঁজ কৰি এটা ঘনক বনোৱা হ\'ল। {target} ৰ বিপৰীত পৃষ্ঠত কোনটো সংখ্যা থাকিব?'}
            q['options'] = [{'option': chr(65 + i), 'fig': digit_fig(v)} for i, v in enumerate(vals)]
            q['correct'] = vals.index(str(opp))
            q['explanation'] = dict(zip(('en', 'as'), explain(target, opp, got)))
            seen.add(sig)
            fixed += 1
            break
        else:
            print(f'  {q.get("id")}: no unused puzzle left at all')
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{fixed} rows given a made-to-order net')


if __name__ == '__main__':
    main()
