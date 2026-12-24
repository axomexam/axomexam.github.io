#!/usr/bin/env python3
"""Batch 878: the rrb-ntpc net-of-a-cube bank (70 q).

All 70 keys were recomputed by folding the drawn net square by square (audit/cubedice.py) and all 70 agree with the
keyed option, so no key was moved. What the bank did carry was 25 questions that repeated another row's puzzle: the
same six numbers pairing up the same way and the same face asked about, only the drawing moved. Each of those nets is
redrawn until its opposite pairs are new, keeping the asked number and the keyed answer as printed.

The explanations were one-liners and the Assamese ones were short stubs of the English. Every row now states the
three opposite pairs its own net folds into, which is the fact the answer follows from.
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


def layout_of(fig):
    return tuple(sorted((round(float(a)), round(float(b)))
                        for a, b in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"', fig)
                        if float(a) > 3 and float(b) > 3))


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
    rng = random.Random(878)
    d = json.load(open(P, encoding='utf8'))
    seen = set()
    redrawn = 0
    explained = 0
    for q in d:
        t = int(re.search(r'marked with (\d+)', q['q']['en']).group(1))
        k = int(optval(q['options'][q['correct']]))
        pairs = net_pairs(q['fig'])
        if not pairs or pairs.get(t) != k:
            print(f'  {q.get("id")}: net does not fold to the keyed answer, left alone')
            continue
        sig = (pairing(pairs), t)
        if sig in seen:
            for _ in range(3000):
                cells, num = random_net(rng, t, k)
                fig = net_svg(cells, num)
                new_pairs = net_pairs(fig)
                if not new_pairs or new_pairs.get(t) != k:
                    continue
                if (pairing(new_pairs), t) in seen:
                    continue
                q['fig'] = fig
                pairs = new_pairs
                sig = (pairing(new_pairs), t)
                redrawn += 1
                break
        seen.add(sig)
        en, as_ = explain(t, k, pairs)
        q['explanation'] = {'en': en, 'as': as_}
        explained += 1
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{explained} explanations written, {redrawn} repeated nets redrawn')


if __name__ == '__main__':
    main()
