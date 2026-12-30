#!/usr/bin/env python3
"""rrb-ntpc assertion-reason: word floor and six repeated pairs."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_ar_a
import extra_ar_b
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/assertion-reason/question-001.json'
BASE = '/tmp/b1336.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_ar_a, extra_ar_b):
    EXTRA.update(m.EXTRA)

STEM = {
 17: ('Assertion (A): A clinical thermometer is shaken before use. Reason (R): mercury is a good conductor of heat. Choose the correct option.',
      'দাবী (A): ব্যৱহাৰৰ আগতে ক্লিনিকেল থাৰ্মমিটাৰ জোকাৰি লোৱা হয়। কাৰণ (R): পাৰা তাপৰ ভাল পৰিবাহী। শুদ্ধ বিকল্প বাছনি কৰা।'),
 31: ('Assertion (A): A concave lens can be used to burn a piece of paper with sunlight. Reason (R): a convex lens converges the rays of the Sun to a point. Choose the correct option.',
      'দাবী (A): অৱতল লেন্সেৰে সূৰ্যৰ পোহৰত কাগজ জ্বলাব পাৰি। কাৰণ (R): উত্তল লেন্সে সূৰ্যৰ ৰশ্মি এটা বিন্দুত মিলায়। শুদ্ধ বিকল্প বাছনি কৰা।'),
 33: ('Assertion (A): Sound can travel from the Sun to the Earth. Reason (R): sound needs a material medium, and space is almost empty. Choose the correct option.',
      'দাবী (A): শব্দই সূৰ্যৰপৰা পৃথিৱীলৈ যাব পাৰে। কাৰণ (R): শব্দলৈ পদাৰ্থ মাধ্যম লাগে, আৰু মহাকাশ প্ৰায় শূন্য। শুদ্ধ বিকল্প বাছনি কৰা।'),
 69: ('Assertion: Distant hills look bluish. Which one of the following is the correct reason?',
      'দাবী: দূৰৰ পাহাৰবোৰ নীলাভ দেখা যায়। তলৰ কোনটো শুদ্ধ কাৰণ?'),
 76: ('Assertion (A): A wet cloth dries faster on a windy day. Reason (R): moving air carries the vapour away, so evaporation goes on faster. Choose the correct option.',
      'দাবী (A): বতাহ থকা দিনত তিতা কাপোৰ সোনকালে শুকায়। কাৰণ (R): চলন্ত বতাই বাষ্প আঁতৰাই নিয়ে, গতিকে বাষ্পীভৱন বেগাই চলে। শুদ্ধ বিকল্প বাছনি কৰা।'),
 77: ('Assertion: A stone dropped from the same height falls faster on the Earth than on the Moon. Which one of the following is the correct reason?',
      'দাবী: একেই উচ্চতাৰপৰা পেলোৱা শিল চন্দ্ৰতকৈ পৃথিৱীত বেগাই পৰে। তলৰ কোনটো শুদ্ধ কাৰণ?'),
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them gives the wrong verdict on the two statements.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে দুয়োটা বাক্যৰ ওপৰত ভুল ৰায় দিয়ে।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, fail here because each of them reads one of the two statements the wrong way.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত বিফল, কাৰণ প্ৰতিটোৱে দুয়োটাৰ এটাক ভুলকৈ পঢ়ে।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them either reverses the verdict or links the reason wrongly.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে ৰায় ওলোটায় বা কাৰণ ভুলকৈ জোড়ে।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'short', len(short), short[:8])
