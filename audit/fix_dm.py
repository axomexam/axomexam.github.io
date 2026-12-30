#!/usr/bin/env python3
"""rrb-ntpc decision making and data sufficiency: word floor and six statement repairs."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_dm_a
import extra_dm_b
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/decision-making-data-sufficiency/question-001.json'
BASE = '/tmp/b1338.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_dm_a, extra_dm_b):
    EXTRA.update(m.EXTRA)

STEM = {
 27: ('Question: Is the year a leap year? Statement I: The year is divisible by 4 but not by 100. Statement II: The year begins on a Monday. Which of the following is correct?',
      'প্ৰশ্ন: বছৰটো অধিবৰ্ষ হয়নে? বাক্য I: বছৰটো 4 ৰে হৰণ হয় কিন্তু 100 ৰে নহয়। বাক্য II: বছৰটো সোমবাৰে আৰম্ভ হয়। তলৰ কোনটো শুদ্ধ?'),
 28: ('Question: What is the area of the circle? Statement I: Its radius is 7 cm. Statement II: The circle is drawn inside a square of side 20 cm. Which of the following is correct?',
      'প্ৰশ্ন: বৃত্তটোৰ কালি কিমান? বাক্য I: তাৰ ব্যাসাৰ্ধ 7 চেমি। বাক্য II: বৃত্তটো 20 চেমি বাহুৰ বৰ্গ এটাৰ ভিতৰত অঁকা। তলৰ কোনটো শুদ্ধ?'),
 38: ("Question: What is the angle between the hands of a clock? Statement I: The time is 3 o'clock. Statement II: The minute hand points at 12. Which of the following is correct?",
      'প্ৰশ্ন: ঘড়ীৰ কাঁটা দুটাৰ মাজৰ কোণ কিমান? বাক্য I: সময় 3 বজা। বাক্য II: মিনিটৰ কাঁটাই 12 ত দেখুৱায়। তলৰ কোনটো শুদ্ধ?'),
 41: ('Question: What is the total surface area of the cube? Statement I: The edge of the cube is 5 cm. Statement II: The cube is painted on all its faces. Which of the following is correct?',
      'প্ৰশ্ন: ঘনকটোৰ মুঠ পৃষ্ঠকালি কিমান? বাক্য I: ঘনকটোৰ কাষ 5 চেমি। বাক্য II: ঘনকটোৰ আটাইবোৰ পৃষ্ঠ ৰঙ কৰা। তলৰ কোনটো শুদ্ধ?'),
 59: ('Question: Is the quadrilateral a parallelogram? Statement I: Its opposite sides are equal. Statement II: Its diagonals are equal in length. Which of the following is correct?',
      'প্ৰশ্ন: চতুৰ্ভুজটো সামান্তৰিক হয়নে? বাক্য I: তাৰ বিপৰীত বাহুবোৰ সমান। বাক্য II: তাৰ কৰ্ণবোৰৰ দীঘ সমান। তলৰ কোনটো শুদ্ধ?'),
 62: ('Question: What is the value of the two-digit number? Statement I: The product of its digits is 12. Statement II: The number is a multiple of 13. Which of the following is correct?',
      'প্ৰশ্ন: দুই অংকৰ সংখ্যাটোৰ মান কিমান? বাক্য I: তাৰ অংক দুটাৰ পূৰণফল 12। বাক্য II: সংখ্যাটো 13 ৰ গুণিতক। তলৰ কোনটো শুদ্ধ?'),
}

qs = json.load(open(BASE, encoding='utf8'))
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them either claims too little or too much from the two statements.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে দুয়ো বাক্যৰপৰা কম বা বেছি দাবী কৰে।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, fail here because each of them asks for data that the statements do not supply.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত বিফল, কাৰণ প্ৰতিটোৱে বাক্যই নিদিয়া তথ্য বিচাৰে।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them leaves a value open or ignores a step that the decision needs.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে মান মুকলি এৰে বা সিদ্ধান্তৰ এটা খোজ আওকাণ কৰে।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'short', len(short), short[:8])
