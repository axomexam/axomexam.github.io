#!/usr/bin/env python3
"""Batch 877 part two: give the short explanations a second, teaching sentence.

The gate treats an explanation under 100 characters that repeats the answer as a tautology, and a numeric answer
such as 6 or 12 appears in almost any explanation of it. Each short row therefore gets one more sentence that says
why the count is what it is, so the reasoning stands on its own.
"""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'

EXTRA = {
    'standard': ('A standard die always pairs 1 with 6, 2 with 5 and 3 with 4, so whichever number is on top, the '
                 'two faces of that pair add to 7.',
                 'প্ৰামাণ্য পাশাৰ যোৰবোৰ 1–6, 2–5 আৰু 3–4, গতিকে যিকোনো সংখ্যা ওপৰত থাকক, যোৰটোৰ দুয়োপিঠিৰ '
                 'যোগফল সদায় 7 হয়।'),
    'twoview': ('The two views between them show five different faces, and a die has only six, which is exactly '
                'what fixes the last pair.',
                'দুয়োটা দৃশ্যত মুঠতে পাঁচটা বেলেগ পিঠি দেখা যায়, আৰু পাশাত মুঠ ছটা পিঠি থাকে, সেইটোৱেই শেষ '
                'যোৰটো নিৰ্ধাৰণ কৰে।'),
    'three': ('Every other unit cube lies on an edge, on a face or inside the block, so it shows one, two or no '
              'painted sides.',
              'বাকী ঘনকবোৰ ধাৰত, পিঠিত বা থোকটোৰ ভিতৰত থাকে, গতিকে সিহঁতত এক, দুই বা শূন্য পিঠি ৰঙহে দেখা যায়।'),
    'two': ('The corners show three painted faces and the face centres show one, so the edge cubes are the only ones '
            'with exactly two.',
            'কোণৰ ঘনকত তিনিপিঠি আৰু পিঠিৰ মাজৰ ঘনকত একপিঠি ৰঙ থাকে, গতিকে ধাৰৰ ঘনকবোৰেই ঠিক দুইপিঠি ৰঙযুক্ত।'),
    'one': ('The corners show three painted faces and the edges show two, so only the middle square of a face has '
            'exactly one.',
            'কোণৰ ঘনকত তিনিপিঠি আৰু ধাৰৰ ঘনকত দুইপিঠি ৰঙ থাকে, গতিকে পিঠিৰ মাজৰ বৰ্গতহে ঠিক একপিঠি ৰঙ থাকে।'),
    'inner': ('Adding the four groups back together, 8 + 12(n − 2) + 6(n − 2)² + (n − 2)³ = n³, counts every unit '
              'cube exactly once.',
              'চাৰিওটা দল যোগ কৰিলে 8 + 12(n − 2) + 6(n − 2)² + (n − 2)³ = n³ হয়, অৰ্থাৎ প্ৰতিটো একক ঘনক এবাৰকৈ '
              'ধৰা পৰে।'),
    'net': ('The three pairs use all six numbers, so every number has exactly one opposite and the fold alone '
            'decides which.',
            'তিনিটা যোৰে ছটা সংখ্যাই ব্যৱহাৰ কৰে, গতিকে প্ৰতিটো সংখ্যাৰ এটাই বিপৰীত থাকে আৰু ভাঁজেই সেইটো '
            'নিৰ্ধাৰণ কৰে।'),
}


def family(q):
    s = q['q']['en']
    if 'painted' in s:
        for word in ('three', 'two', 'one'):
            if re.search(rf'{word} faces? painted', s):
                return word
        return 'inner'
    if 'net of a cube' in s and 'opposite' in s:
        return 'net'
    if 'Two views' in s:
        return 'twoview'
    if 'die' in s or 'dice' in s:
        return 'standard'
    return None


def main():
    d = json.load(open(P, encoding='utf8'))
    n = 0
    for q in d:
        fam = family(q)
        if not fam:
            continue
        e = q['explanation']
        add_en, add_as = EXTRA[fam]
        if len(e['en']) < 110 and add_en not in e['en']:
            e['en'] = e['en'].rstrip() + ' ' + add_en
            n += 1
        if len(e['as']) < 110 and add_as not in e['as']:
            e['as'] = e['as'].rstrip() + ' ' + add_as
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{n} short explanations extended')


if __name__ == '__main__':
    main()
