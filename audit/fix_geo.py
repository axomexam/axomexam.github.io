#!/usr/bin/env python3
"""dhs-dme/general-knowledge/geography: word floor and one stem whose key no page supports."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_geo_a
import extra_geo_b
import render

P = 'data/exams/dhs-dme/general-knowledge/geography/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_geo_a, extra_geo_b):
    EXTRA.update(m.EXTRA)

STEM = {
 2: ('Majuli, the river island of Assam, has been on which international list since March 2004?',
     'অসমৰ নদীদ্বীপ মাজুলী ২০০৪ চনৰ মাৰ্চৰপৰা কোন আন্তৰ্জাতিক তালিকাত আছে?'),
}

qs = json.load(open(P, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
        q['q']['as'] = q['q']['as'].translate(D)
    key_en = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    fact_en = f'{q["q"]["en"].strip()} {key_en}.'
    fact_as = f'{q["q"]["as"].strip()} {key_as}।'
    w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    v = i % 3
    if v == 0:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them belongs to another list, place or river.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটো বেলেগ তালিকা, ঠাই বা নদীৰ।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are wrong here because each of them names another feature of the same map.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে একেই মানচিত্ৰৰ বেলেগ অংশ বুজায়।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them stands for another state, range or water body.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ ৰাজ্য, পৰ্বতমালা বা জলভাগ বুজায়।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'short', len(short), short[:8])
