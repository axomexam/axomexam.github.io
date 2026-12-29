#!/usr/bin/env python3
"""Batch 1289, DHS/DME geography: rebuild all 80 explanations and repair five rows in place.

Rows 2 and 11 carried an epithet that several states or countries share, so each stem now names the
fact the page states (the Krishna-Godavari delta, the golden fibre of jute). Row 53 printed its own
answer in the stem. Row 57 carried a wrong key: Assam has seven national parks, not eight, and no
option held the right number, so the first two options were renumbered. Row 70 keeps its key on
current official output; the Cotton article's percentages come from a 2001-02 budget table.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1289
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/geography/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEMS = {
    2: ("The Krishna-Godavari delta, known as the 'Rice Granary of India', lies mainly in which state?",
        'কৃষ্ণা-গোদাবৰী ব-দ্বীপ, যাক ভাৰতৰ ধানৰ ভঁৰাল বোলা হয়, মূলত কোন ৰাজ্যত আছে?'),
    11: ("Which crop is known as the 'Golden Fibre'?", 'কোন শস্যক সোণালী আঁহ বুলি জনা যায়?'),
    53: ('Which river drains the southern valley of Assam?', 'অসমৰ দক্ষিণ উপত্যকা কোন নদীয়ে নিষ্কাশন কৰে?'),
}
OPTIONS = {57: ['7', '8', '4', '5']}
OPTIONS_AS = {57: ['7', '8', '4', '5']}


def main():
    base = '/tmp/b1289.json' if os.path.exists('/tmp/b1289.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        row = facts1289.ROWS[i]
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
        q['q']['as'] = q['q']['as'].translate(ASSAMESE_DIGITS)
        for opt in q['options']:
            opt['as'] = opt['as'].translate(ASSAMESE_DIGITS)
        en = f"{row['f']}. {row['w']}. Check: {row['c']}."
        as_ = f"{row['fa']}। {row['wa']}। পৰীক্ষা: {row['ca']}।"
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}

    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
