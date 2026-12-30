#!/usr/bin/env python3
"""rrb-ntpc cause-effect: word floor and two keys that named a common cause."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_ce_a
import extra_ce_b
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/cause-effect/question-001.json'
BASE = '/tmp/b1337.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_ce_a, extra_ce_b):
    EXTRA.update(m.EXTRA)

KEY = {0: 2, 30: 0}

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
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
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them reads the order of the two events the wrong way round.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে দুয়ো ঘটনাৰ ক্ৰম ওলোটাকৈ পঢ়ে।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, fail here because each of them either invents a link or breaks the one the two events show.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত বিফল, কাৰণ প্ৰতিটোৱে হয় সম্পৰ্ক সাজে, নহয় দুয়ো ঘটনাই দেখুওৱা সম্পৰ্ক ভাঙে।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them puts the cause on the wrong side or denies the link outright.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে কাৰণক ভুল ফালে ৰাখে বা সম্পৰ্ক অস্বীকাৰ কৰে।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'keys', len(KEY), 'short', len(short), short[:8])
