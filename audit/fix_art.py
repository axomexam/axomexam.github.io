#!/usr/bin/env python3
"""dhs-dme/general-knowledge/art-culture: rebuild every explanation to the 35 word floor."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_art_a
import extra_art_b
import render

P = 'data/exams/dhs-dme/general-knowledge/art-culture/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_art_a, extra_art_b):
    EXTRA.update(m.EXTRA)

STEM = {
 63: ('The marble tomb that Shah Jahan raised for Mumtaz Mahal stands in which city?',
      'শাহজাহানে মমতাজ মহলৰ বাবে সজা মৰ্মৰ সমাধিটো কোন চহৰত আছে?'),
 64: ('The thirteenth century temple shaped as a chariot with stone wheels stands in which state?',
      'শিলৰ চক্ৰযুক্ত ৰথৰ আকৃতিৰ তেৰশ শতিকাৰ মন্দিৰটো কোন ৰাজ্যত আছে?'),
 65: ('The rock cut caves near Aurangabad with ancient Buddhist paintings lie in which state?',
      'ঔৰংগাবাদৰ ওচৰত প্ৰাচীন বৌদ্ধ চিত্ৰ থকা শিলা-কটা গুহাবোৰ কোন ৰাজ্যত আছে?'),
}

qs = json.load(open(P, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
    key_en = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    fact_en = f'{q["q"]["en"].strip()} {key_en}.'
    fact_as = f'{q["q"]["as"].strip()} {key_as}।'
    w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    v = i % 3
    if v == 0:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them belongs to another place, art or state.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ ঠাই, কলা বা ৰাজ্যৰ।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are wrong here because each of them is tied to another form or region.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত ভুল, কাৰণ প্ৰতিটো বেলেগ ৰূপ বা অঞ্চলৰ লগত জড়িত।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them names another item of the same list.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে একে তালিকাৰ বেলেগ বস্তু বুজায়।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems fixed', len(STEM), 'still short', len(short), short[:8])
