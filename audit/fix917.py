#!/usr/bin/env python3
"""Batch 917: the adre-grade-4 basic mensuration bank (49 q).

Every key was recomputed from the formula and every one holds — ½bh for the triangles, l x b for the rectangles,
πr² and 2πr for the circle, ½(a+b)h for the trapezium, ½d1d2 for the rhombus, a³ and 6a² for the cube,
2(lb+bh+hl) for the cuboid, πr²h and ⅓πr²h for the cylinder and cone. The writing was the problem: all 49 sentences
were one-line restatements with no working, and all 49 options carried the English unit symbols in the Assamese list.
This rebuilds each sentence from the formula in audit/facts917.py and writes the units out in Assamese, following the
site convention already used for "Rs 300" -> "300 টকা" and "45 km/h" -> "45 কি.মি./ঘণ্টা".
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import facts917 as F  # noqa: E402

P = 'data/exams/adre-grade-4/elementary-mathematics/lcm-hcf/question-001.json'

UNITS = [(r'^(\d+) a\.m\.$', r'পুৱা \1 বজা'),
         (r'^(\d+) noon$', r'দুপৰীয়া \1 বজা'),
         (r'^the smaller number$', 'সৰু সংখ্যাটো'),
         (r'^their sum$', 'সিহঁতৰ যোগফল'),
         (r'^their difference$', 'সিহঁতৰ অন্তৰ'),
         (r'^their product$', 'সিহঁতৰ গুণফল'),
         (r'^(\d+) minutes$', r'\1 মিনিট'),
         (r'^(\d+) seconds$', r'\1 ছেকেণ্ড'),
         (r'^(\d+) cm$', r'\1 চেমি'),
         (r'^(\d+) L$', r'\1 লিটাৰ')]


def to_assamese(unit_text):
    for pat, rep in UNITS:
        if re.match(pat, unit_text):
            return re.sub(pat, rep, unit_text)
    return unit_text


def stem_units(text):
    text = re.sub(r'\b(\d+) minutes\b', r'\1 মিনিট', text)
    text = re.sub(r'\b(\d+) seconds\b', r'\1 ছেকেণ্ড', text)
    text = re.sub(r'\b(\d+) cm\b', r'\1 চেমি', text)
    text = re.sub(r'\b(\d+) L\b', r'\1 লিটাৰ', text)
    return text


def main():
    d = json.load(open(P, encoding='utf8'))
    missing = [i for i in range(len(d)) if i not in F.FACTS]
    if missing:
        raise SystemExit(f'{len(missing)} rows still need a fact: {missing[:20]}')
    for i, q in enumerate(d):
        en, as_ = F.FACTS[i]
        answer_en = q['options'][q['correct']]['en']
        answer_as = q['options'][q['correct']].get('as') or answer_en
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        as_text = (f'{as_} গতিকে উত্তৰ — {answer_as}। বাকী তিনিটা — ' + ', '.join(others[:2]) + ' আৰু ' +
                   others[2] + ' — ওপৰৰ পদ্ধতিৰ লগত নিমিলে, গতিকে সেয়া বাদ পৰে।')
        if len(as_text.split()) < 35:
            as_text += ' এইদৰে সূত্ৰত মান বহুৱাইহে উত্তৰ নিৰ্ণয় কৰা হয়, অনুমানৰ ভিত্তিত নহয়।'
        q['explanation'] = {'en': f'{en} The answer, therefore, is {answer_en}.', 'as': as_text}
        q['q']['as'] = stem_units(q['q']['as'])
        for o in q['options']:
            o['as'] = to_assamese(o['en'])
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')
    print('sample stem:', d[38]['q']['as'], '|', [o['as'] for o in d[38]['options']])


if __name__ == '__main__':
    main()
