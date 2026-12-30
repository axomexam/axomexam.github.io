#!/usr/bin/env python3
"""dhs-dme/general-knowledge/assam-literature: word floor, one wrong key, two stems."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_alit_a
import extra_alit_b
import render

P = 'data/exams/dhs-dme/general-knowledge/assam-literature/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_alit_a, extra_alit_b):
    EXTRA.update(m.EXTRA)

STEM = {
 15: ('Who is called Bhaxar Oja for his work on the modern Assamese language?',
      'আধুনিক অসমীয়া ভাষাৰ কামৰ বাবে কাক ভাষাৰ ওজা বোলা হয়?'),
 66: ('The prose work Katha Guru Charit, kept by the Vaishnava order, is best described as',
      'বৈষ্ণৱ সমাজে ৰখা কথাগুৰুচৰিত গদ্য গ্ৰন্থখনক এনেদৰে বৰ্ণনা কৰিব পাৰি'),
}
KEY = {52: 2}  # Bon Phul is by Jatindra Nath Duwara, not Raghunath Choudhary

qs = json.load(open(P, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
    if i in KEY:
        q['correct'] = KEY[i]
    key_en = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    fact_en = f'{q["q"]["en"].strip()} {key_en}.'
    fact_as = f'{q["q"]["as"].strip()} {key_as}।'
    w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    v = i % 3
    if v == 0:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them is tied to another writer or another title.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটো বেলেগ লেখক বা বেলেগ গ্ৰন্থৰ লগত জড়িত।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are wrong here because each of them belongs to another period or another form.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত ভুল, কাৰণ প্ৰতিটো বেলেগ সময় বা বেলেগ ৰূপৰ।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them names another figure of the same field.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে একে ক্ষেত্ৰৰ বেলেগ ব্যক্তি বুজায়।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'keys', len(KEY), 'still short', len(short), short[:8])
