#!/usr/bin/env python3
"""Batch 1288, DHS/DME Assam history: rebuild all 80 explanations from sourced facts and repair five rows in place.

Five rows could not stand as written. Rows 3 and 4 rested on the Assam Association, for which no Wikipedia page exists, and are
reworded to two sourced facts of the same subject (AASU's founding year, the first Chief Minister). Row 16 asked for the first
Ahom king to take the title "Singha", which no page states, and now asks for the first Hindu title, which the Suhungmung page
carries. Row 43 keyed Bamuni Konwar to Rajeswar Singha, but the page gives that name to Sudangpha, so the row now asks for
Sudangpha's other name and the four options are epithets. Row 79 printed its own answer in the stem ("the title Suklenmung") and
now asks what that king is known for, his Garhgaon capital.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1288
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/assam-history/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEMS = {
    3: ('The All Assam Students Union, a political organisation of Assam, was formed in which year?',
        'অসমৰ ৰাজনৈতিক সংগঠন সৰ্ব অসম ছাত্ৰ সন্থা কোন বছৰত গঠন হয়?'),
    4: ('Who was the first Chief Minister of Assam?', 'অসমৰ প্ৰথম মুখ্যমন্ত্ৰী কোন আছিল?'),
    16: ('Which Ahom king was the first to adopt a Hindu title?', 'কোন আহোম ৰজাই প্ৰথম হিন্দু উপাধি গ্ৰহণ কৰিছিল?'),
    43: ('Sudangpha is also known by which name?', 'সুদাংফা আন কি নামেৰে জনাজাত?'),
    79: ('Which Ahom king established his capital at Garhgaon?', 'কোন আহোম ৰজাই গড়গাঁওত ৰাজধানী স্থাপন কৰিছিল?'),
}
OPTIONS = {
    3: ['1967', '1979', '1985', '1972'],
    43: ['Bamuni Konwar', 'Lora Raja', 'Dihingia Raja', 'Tipam Raja'],
}
OPTIONS_AS = {3: ['1967', '1979', '1985', '1972'],
              43: ['বামুণী কোঁৱৰ', 'লৰা ৰজা', 'দিহিংগীয়া ৰজা', 'টিপাম ৰজা']}
KEY_MOVES = {4: 0, 43: 0}


def main():
    base = '/tmp/b1288.json' if os.path.exists('/tmp/b1288.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        row = facts1288.ROWS[i]
        if i in STEMS:
            q['q'] = {'en': STEMS[i][0], 'as': STEMS[i][1]}
        if i in OPTIONS:
            if len(OPTIONS[i]) != len(q['options']):
                raise SystemExit(f'row {i}: option count changed')
            for opt, text in zip(q['options'], OPTIONS[i]):
                opt['en'] = text
        if i in OPTIONS_AS:
            for opt, text in zip(q['options'], OPTIONS_AS[i]):
                opt['as'] = text
        if i in KEY_MOVES:
            q['correct'] = KEY_MOVES[i]

        key = ' '.join(q['options'][q['correct']]['en'].split())
        en = f"{row['f']}. {row['w']}. Check: {row['c']}."
        as_ = f"{row['fa']}। {row['wa']}। পৰীক্ষা: {row['ca']}।"
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}
        if key != ' '.join(q['options'][q['correct']]['en'].split()):
            raise SystemExit(f'row {i}: key text moved')

    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
