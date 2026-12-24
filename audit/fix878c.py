#!/usr/bin/env python3
"""Batch 878 part three: the last rrb-ntpc rows that had no free pairing left.

Fifteen pairings and six numbers give ninety different net puzzles, but the rows that were still repeating had run
out of free pairings for their own asked number. Each of them gets a newly drawn net, a free pairing and a question
about a face whose opposite is worked into a fresh set of four options, so the row is a different puzzle rather than
a copy of another row's.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from fix877d import net_svg, random_net

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/cube-dice/question-001.json'


def optval(o):
    m = re.search(r'>(\d+)</text>', o.get('fig', '') or '')
    return m.group(1) if m else ''


def digit_fig(v):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            f'<text x="50" y="70" font-size="56" font-family="Arial, Helvetica, sans-serif" font-weight="700" '
            f'text-anchor="middle" fill="#334155">{v}</text></svg>')


def pairing(pairs):
    return frozenset(frozenset((a, b)) for a, b in pairs.items())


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


def main():
    rng = random.Random(9878)
    d = json.load(open(P, encoding='utf8'))
    seen = set()
    for q in d:
        pr = net_pairs(q['fig'])
        t = int(re.search(r'marked with (\d+)', q['q']['en']).group(1))
        if pr:
            seen.add((pairing(pr), t))
    fixed = 0
    for q in d:
        pr = net_pairs(q['fig'])
        t = int(re.search(r'marked with (\d+)', q['q']['en']).group(1))
        if not pr or (pairing(pr), t) not in seen:
            continue
        done = False
        for _ in range(6000):
            t2, other = rng.sample(range(1, 7), 2)
            cells, num = random_net(rng, t2, other)
            fig = net_svg(cells, num)
            new_pairs = net_pairs(fig)
            if not new_pairs:
                continue
            sig = (pairing(new_pairs), t2)
            if sig in seen:
                continue
            opp = new_pairs[t2]
            others = [x for x in range(1, 7) if x != opp]
            rng.shuffle(others)
            vals = [str(opp)] + [str(x) for x in others[:3]]
            rng.shuffle(vals)
            q['fig'] = fig
            q['q'] = {'en': f'The given net is folded to form a cube. Which number will be on the face opposite to '
                            f'the face marked with {t2}?',
                      'as': f'দিয়া নেটখন ভাঁজ কৰি এটা ঘনক বনোৱা হ\'ল। {t2} ৰ বিপৰীত পৃষ্ঠত কোনটো সংখ্যা থাকিব?'}
            q['options'] = [{'option': chr(65 + i), 'fig': digit_fig(v)} for i, v in enumerate(vals)]
            q['correct'] = vals.index(str(opp))
            q['explanation'] = dict(zip(('en', 'as'), explain(t2, opp, new_pairs)))
            seen.add(sig)
            fixed += 1
            done = True
            break
        if not done:
            print(f'  {q.get("id")}: no free puzzle found')
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{fixed} rows given a new net and fresh options')


if __name__ == '__main__':
    main()
