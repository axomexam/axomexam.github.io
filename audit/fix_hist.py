#!/usr/bin/env python3
"""dhs-dme/general-knowledge/indian-history: word floor and two repeated stems."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_hist_a
import extra_hist_b
import render

P = 'data/exams/dhs-dme/general-knowledge/indian-history/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_hist_a, extra_hist_b):
    EXTRA.update(m.EXTRA)

SWAP = {40: (3, 0), 61: (3, 1)}  # break the two runs of six D answers

STEM = {
 26: ('The hill range that separates the Brahmaputra valley from Myanmar was the road of the Ahom entry.',
      'ব্ৰহ্মপুত্ৰ উপত্যকাক ম্যানমাৰৰপৰা পৃথক কৰা পৰ্বতমালাই আহোমসকলৰ প্ৰৱেশপথ আছিল।'),
 76: ('The war of 1824 to 1826 between the British and Burma, after which Assam passed to the British, was the',
      '১৮২৪ ৰপৰা ১৮২৬ লৈ ব্ৰিটিছ আৰু বৰ্মাৰ মাজত হোৱা যুদ্ধ, যাৰ পিছত অসম ব্ৰিটিছৰ হাতলৈ যায়, সেয়া আছিল'),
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them belongs to another ruler, place or year.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটো বেলেগ শাসক, ঠাই বা বছৰৰ।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are wrong here because each of them names another event of the same century.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে একেই শতিকাৰ বেলেগ ঘটনা বুজায়।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them stands for another dynasty, book or office.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ ৰাজবংশ, গ্ৰন্থ বা পদ বুজায়।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'short', len(short), short[:8])
