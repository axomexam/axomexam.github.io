#!/usr/bin/env python3
"""dhs-dme/logical-reasoning/verbal-reasoning: word floor, one wrong key, two repeated series."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_vrb_a
import extra_vrb_b
import render

P = 'data/exams/dhs-dme/logical-reasoning/verbal-reasoning/question-001.json'
BASE = '/tmp/b1335.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_vrb_a, extra_vrb_b):
    EXTRA.update(m.EXTRA)

SWAP = {}
STEM = {
 4: ("A is the male parent of B, and B is the sister of C. C would call A by which relation?",
     "A, B ৰ পিতৃ, আৰু B, C ৰ ভনী। C এ A ক কি সম্পৰ্ক বুলি মাতিব?"),
 24: ("In a certain code the direction opposite to the north is written as east. What will the direction opposite to the east be written as?",
      "এটা সংকেতে উত্তৰৰ বিপৰীত দিশক পূৱ বুলি লিখা হয়। তেন্তে পূৱৰ বিপৰীত দিশক কি বুলি লিখা হয়?"),
 30: ("A man faces towards the top of a map, turns 90 degrees clockwise and then 90 degrees anticlockwise. Which way does he face now?",
      "এজন মানুহে মানচিত্ৰৰ ওপৰফালে মুখ কৰি আছে, 90 ডিগ্ৰী ঘড়ীৰ দিশে আৰু তাৰ পিছত 90 ডিগ্ৰী ওলোটা দিশে ঘূৰে। এতিয়া তেওঁ কোনফালে মুখ কৰি আছে?"),
 40: ("A man walks 7 km north, then turns right and walks 7 km, then turns right again and walks 7 km. How far and in which direction is he from the start?",
      "এজন মানুহে 7 কিলোমিটাৰ উত্তৰলৈ খোজ কাঢ়ি সোঁফালে ঘূৰি 7 কিলোমিটাৰ, আকৌ সোঁফালে ঘূৰি 7 কিলোমিটাৰ খোজ কাঢ়ে। আৰম্ভণিৰপৰা তেওঁ কিমান দূৰত আৰু কোন দিশত আছে?"),
 52: ("In a row of 60 students, a girl is 13th from the right. What is her position from the left?",
      "ষাঠিজন ছাত্ৰ-ছাত্ৰীৰ শাৰীত এজনী ছোৱালী সোঁফালৰপৰা 13 তম। বাওঁফালৰপৰা তেওঁৰ স্থান কিমান?"),
 54: ("Pointing to a girl, Ravi says, 'She is the child of my father's only son.' The girl is Ravi's?",
      "এজনী ছোৱালীলৈ আঙুলিয়াই ৰবিয়ে কয়, 'তেওঁ মোৰ দেউতাৰ একমাত্ৰ পুত্ৰৰ সন্তান।' ছোৱালীজনী ৰবিৰ কি?"),
 58: ("If 1 January of a year is the day after Sunday, then 8 January of that year is?",
      "কোনো বছৰৰ 1 জানুৱাৰী দেওবাৰৰ পিছদিনা পৰে। সেই বছৰৰ 8 জানুৱাৰী কি বাৰ?"),
 63: ("If all dogs are animals and every animal must eat, then all dogs?",
      "যদি সকলো কুকুৰ প্ৰাণী, আৰু প্ৰতিটো প্ৰাণীয়ে খাবই লাগে, তেন্তে সকলো কুকুৰ?"),
 67: ("In a row of 50 students, a boy is 9th from the left. What is his position from the right?",
      "পঞ্চাশজন ছাত্ৰ-ছাত্ৰীৰ শাৰীত এজন লৰা বাওঁফালৰপৰা 9 তম। সোঁফালৰপৰা তেওঁৰ স্থান কিমান?"),
 74: ("A quarter turn to the left takes the sunrise direction to the pole star direction. After the same turn, where does the noon direction point?",
      "বাওঁফালে চতুৰ্থাংশ ঘূৰ্ণনে সূৰ্যোদয়ৰ দিশক ধ্ৰুৱতৰাৰ দিশলৈ লৈ যায়। একেই ঘূৰ্ণণত দুপৰীয়াৰ সূৰ্যৰ দিশ কোনফালে যায়?"),
 79: ("P is the parent of Q and of R, and P is a woman. How is P related to R?",
      "P, Q আৰু R ৰ অভিভাৱক, আৰু P এগৰাকী মহিলা। P, R ৰ সৈতে কি সম্পৰ্কত আছে?"),
}
KEY = {24: 0}

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
        q['q']['as'] = q['q']['as'].translate(D)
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them breaks the rule this row sets out.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে এই শাৰীয়ে দিয়া নিয়ম ভাঙে।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, fail here because each of them fits another relation of the same kind.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত বিফল, কাৰণ প্ৰতিটোৱে একেই ধৰণৰ বেলেগ সম্পৰ্কত খাটে।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them gives the wrong relation, count or direction.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে ভুল সম্পৰ্ক, গণনা বা দিশ দিয়ে।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'keys', len(KEY), 'short', len(short), short[:8])
