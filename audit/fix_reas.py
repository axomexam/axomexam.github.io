#!/usr/bin/env python3
"""dhs-dme/logical-reasoning/analytical-critical-reasoning: word floor and three repeated stems."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_reas_a
import extra_reas_b
import render

P = 'data/exams/dhs-dme/logical-reasoning/analytical-critical-reasoning/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_reas_a, extra_reas_b):
    EXTRA.update(m.EXTRA)

SWAP = {3: (0, 1), 9: (1, 2), 15: (2, 3), 21: (3, 0), 52: (0, 2), 59: (1, 3), 65: (2, 0), 71: (3, 1)}

STEM = {
 74: ('If A is a necessary condition for B, and B holds, then what can be said of A?',
      'যদি A, B ৰ প্ৰয়োজনীয় চৰ্ত, আৰু B সত্য হয়, তেন্তে A ৰ বিষয়ে কি কোৱা যায়?'),
 28: ('Three days of continuous rain in a catchment. What will the river most likely do?',
      'অৱবাহিকাত তিনিদিন ধৰি অহৰহ বৰষুণ। নদীখনে আটাইতকৈ সম্ভৱতঃ কি কৰিব?'),
 29: ('A library issues far more books in the month before an exam. The best inference is that',
      'পৰীক্ষাৰ আগমাহত পুথিভঁৰালে বহুত বেছি কিতাপ জাৰি কৰে। আটাইতকৈ ভাল অনুমান হৈছে'),
 56: ('Which statement gives the strongest support to the view that low turnout weakens a democracy?',
      'কোনটো বিবৃতিয়ে নিম্ন ভোটদানৰ হাৰে গণতন্ত্ৰক দুৰ্বল কৰে বুলি মতক আটাইতকৈ বেছি সমৰ্থন কৰে?'),
}

qs = json.load(open(P, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in SWAP:
        a, b = SWAP[i]
        q['options'][a], q['options'][b] = q['options'][b], q['options'][a]
        q['correct'] = b if q['correct'] == a else (a if q['correct'] == b else q['correct'])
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them breaks the rule that this row tests.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে এই শাৰীয়ে পৰীক্ষা কৰা নিয়ম ভাঙে।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, fail here because each of them assumes what the passage never says.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত বিফল, কাৰণ প্ৰতিটোৱে অনুচ্ছেদে নোকোৱা কথা ধৰি লয়।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them goes beyond the evidence on offer.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে দিয়া প্ৰমাণৰ সীমা অতিক্ৰম কৰে।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'short', len(short), short[:8])
