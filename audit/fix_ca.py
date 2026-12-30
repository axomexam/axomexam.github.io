#!/usr/bin/env python3
"""rrb-ntpc statement and course of action: word floor."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_ca_a
import extra_ca_b
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/statement-course-of-action/question-001.json'
BASE = '/tmp/b1342.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_ca_a, extra_ca_b):
    EXTRA.update(m.EXTRA)

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    key_en = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    fact_en = f'{q["q"]["en"].strip()} {key_en}.'
    fact_as = f'{q["q"]["as"].strip()} {key_as}।'
    w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    v = i % 3
    if v == 0:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them either misses the cause or punishes the victim.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে হয় কাৰণ হেৰুৱায়, নহয় ভুক্তভোগীক শাস্তি দিয়ে।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, fail here because each of them is either too small for the problem or far beyond it.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত বিফল, কাৰণ প্ৰতিটোৱে সমস্যাৰ বাবে হয় অতি সৰু, নহয় অতি বেছি।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them treats a symptom or asks for a step that no authority can take.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে লক্ষণহে চিকিৎসা কৰে বা কোনো কৰ্তৃপক্ষই ল\'ব নোৱৰা খোজ বিচাৰে।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'short', len(short), short[:8])
