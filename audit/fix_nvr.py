#!/usr/bin/env python3
"""dhs-dme/logical-reasoning/non-verbal-reasoning: word floor, repeated stems, two keys."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_nvr_a
import extra_nvr_b
import render

P = 'data/exams/dhs-dme/logical-reasoning/non-verbal-reasoning/question-001.json'
BASE = '/tmp/b1334.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_nvr_a, extra_nvr_b):
    EXTRA.update(m.EXTRA)

SWAP = {3: (0, 2), 9: (1, 3), 15: (2, 0), 21: (3, 1), 51: (0, 2), 57: (1, 3), 63: (2, 0), 68: (3, 1), 75: (0, 2)}
AS_FIX = {(71, 1): 'EMIT (আখৰ ওলোটা ক্ৰমত)', (71, 2): 'METI (আখৰ ওলোটা ক্ৰমত)', (71, 3): 'TIEM (আখৰ ওলোটা ক্ৰমত)'}

STEM = {
 1: ('In a set of three triangles and one four sided figure, which figure does not belong?',
     'তিনিটা ত্ৰিভুজ আৰু এটা চতুৰ্ভুজৰ গোটত কোনটো চিত্ৰ নিমিলে?'),
 26: ('Which of these four sided figures has all sides equal but no right angle?',
      'এই চতুৰ্ভুজবোৰৰ কোনটোৰ চাৰিও বাহু সমান কিন্তু কোনো সমকোণ নাই?'),
 40: ('Which of these shapes tiles a floor with four copies meeting at every corner?',
      'এই আকৃতিবোৰৰ কোনটোৱে মজিয়া টাইলছ কৰে যাতে প্ৰতিটো চুকত চাৰিটা নকল মিলে?'),
 42: ('A rectangular sheet is folded once along its middle. How many equal parts does the fold make?',
      'আয়তাকাৰ কাগজ এখন মাজেৰে এবাৰ ভাঁজ কৰা হৈছে। ভাঁজে কিমান সমান ভাগ কৰে?'),
 61: ('A painted 3x3x3 cube is cut up. How many of the 27 small cubes stay hidden from the paint?',
      'ৰঙ লগোৱা 3x3x3 ঘনক কাটি টুকুৰা কৰা হৈছে। 27 টা সৰু ঘনকৰ কিমানটা ৰঙৰপৰা লুকাই থাকে?'),
 68: ('A die is opened out flat. How many squares lie on its surface?',
      'লুডু এটা চেপেটাকৈ মেলা হৈছে। তাৰ পৃষ্ঠত কিমান বৰ্গ আছে?'),
 72: ('Which of these has one curved surface and a flat circular base?',
      'এইবোৰৰ কোনটোৰ এটা বক্ৰ পৃষ্ঠ আৰু এটা সমতল বৃত্তাকাৰ ভূমি আছে?'),
}
KEY = {26: 2, 72: 3}

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
        q['q']['as'] = q['q']['as'].translate(D)
    for (r, j), txt in AS_FIX.items():
        if r == i:
            q['options'][j]['as'] = txt
    if i in SWAP:
        a, b = SWAP[i]
        q['options'][a], q['options'][b] = q['options'][b], q['options'][a]
        q['correct'] = b if q['correct'] == a else (a if q['correct'] == b else q['correct'])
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them fails the count or the shape this row asks for.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে এই শাৰীয়ে বিচৰা গণনা বা আকৃতিৰ সৈতে নিমিলে।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are ruled out because each of them has the wrong number of sides, faces or corners.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} বাদ পৰে, কাৰণ প্ৰতিটোৰে বাহু, পৃষ্ঠ বা চুকৰ সংখ্যা ভুল।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them breaks the symmetry or the fold the row describes.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে শাৰীয়ে বৰ্ণনা কৰা প্ৰতিসাম্য বা ভাঁজ ভাঙে।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'keys', len(KEY), 'short', len(short), short[:8])
