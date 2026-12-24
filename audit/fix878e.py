#!/usr/bin/env python3
"""Batch 878 part five: the last repeated rrb-ntpc rows, built by brute force.

The earlier made-to-order attempt wrote the wanted pairs onto the cross from an assumed cell pairing, which did not
always fold the way it was told. Here every numbering of the cross is tried instead and the first one whose fold
really produces the wanted pairing is drawn, so the row gets the puzzle it was promised.
"""
import collections
import itertools
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from fix877d import net_svg

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/cube-dice/question-001.json'
CROSS = sorted([(0, 1), (1, 1), (2, 1), (3, 1), (1, 0), (1, 2)])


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


def build(want_pairs):
    """Draw the cross numbered so its fold pairs the faces exactly as `want_pairs`."""
    for perm in itertools.permutations(range(1, 7)):
        num = dict(zip(CROSS, perm))
        svg = net_svg(CROSS, num)
        pairs = net_pairs(svg)
        if pairs and pairing(pairs) == want_pairs:
            return svg
    return None


def main():
    import random
    rng = random.Random(5878)
    d = json.load(open(P, encoding='utf8'))
    sigs = collections.Counter()
    for q in d:
        pr = net_pairs(q['fig'])
        sigs[(pairing(pr), int(re.search(r'marked with (\d+)', q['q']['en']).group(1)))] += 1
    seen = {k for k, v in sigs.items() if v == 1}
    fixed = 0
    for q in d:
        pr = net_pairs(q['fig'])
        t = int(re.search(r'marked with (\d+)', q['q']['en']).group(1))
        sig = (pairing(pr), t)
        if sig not in sigs or sig in seen:
            seen.add(sig)
            continue
        done = False
        nums = [1, 2, 3, 4, 5, 6]
        for a in range(1, 7):
            rest = [x for x in nums if x != a]
            for b, c in itertools.combinations(rest, 2):
                left = [x for x in rest if x not in (b, c)]
                want_pairs = frozenset({frozenset((a, b)), frozenset((c, left[0])), frozenset((left[1], left[2]))})
                for target in nums:
                    if (want_pairs, target) in seen:
                        continue
                    fig = build(want_pairs)
                    pairs = net_pairs(fig) if fig else None
                    if not pairs:
                        continue
                    opp = pairs[target]
                    others = [x for x in nums if x != opp]
                    rng.shuffle(others)
                    vals = [str(opp)] + [str(x) for x in others[:3]]
                    rng.shuffle(vals)
                    q['fig'] = fig
                    q['q'] = {'en': f'The given net is folded to form a cube. Which number will be on the face '
                                    f'opposite to the face marked with {target}?',
                              'as': f'দিয়া নেটখন ভাঁজ কৰি এটা ঘনক বনোৱা হ\'ল। {target} ৰ বিপৰীত পৃষ্ঠত কোনটো '
                                    f'সংখ্যা থাকিব?'}
                    q['options'] = [{'option': chr(65 + i), 'fig': digit_fig(v)} for i, v in enumerate(vals)]
                    q['correct'] = vals.index(str(opp))
                    q['explanation'] = dict(zip(('en', 'as'), explain(target, opp, pairs)))
                    seen.add((want_pairs, target))
                    fixed += 1
                    done = True
                    break
                if done:
                    break
            if done:
                break
        if not done:
            print(f'  {q.get("id")}: nothing free found')
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{fixed} rows rebuilt')


if __name__ == '__main__':
    main()
