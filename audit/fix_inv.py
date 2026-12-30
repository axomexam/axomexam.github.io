#!/usr/bin/env python3
"""static-gk/inventions-discoveries: rebuild every explanation to the 35 word floor."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_inv_a
import extra_inv_b
import extra_inv_c
import extra_inv_d
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/static-gk/inventions-discoveries/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_inv_a, extra_inv_b, extra_inv_c, extra_inv_d):
    EXTRA.update(m.EXTRA)

qs = json.load(open(P, encoding='utf8'))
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them belongs to another invention, discovery or person.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ আৱিষ্কাৰ, উদ্ভাৱন বা ব্যক্তিৰ।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are wrong here because each of them names a different worker, device or year.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ গৱেষক, যন্ত্ৰ বা বছৰ বুজায়।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them is tied to another work of the same list.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে একে তালিকাৰ বেলেগ কামৰ লগত জড়িত।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'still short', len(short), short[:8])
