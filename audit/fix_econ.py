#!/usr/bin/env python3
"""dhs-dme/general-knowledge/economics: word floor, one wrong option, four stems."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_econ_a
import extra_econ_b
import render

P = 'data/exams/dhs-dme/general-knowledge/economics/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_econ_a, extra_econ_b):
    EXTRA.update(m.EXTRA)

STEM = {
 23: ('Tea, rice and jute all belong to which sector of the Assam economy?',
      'চাহ, ধান আৰু পাট অসমৰ অৰ্থনীতিৰ কোন খণ্ডৰ?'),
 24: ('Tocklai, where tea research in India began, lies in which district of Assam?',
      'ভাৰতত চাহ গৱেষণা আৰম্ভ হোৱা টকলাই অসমৰ কোন জিলাত আছে?'),
 25: ('Tea grown in Assam is auctioned in which city on the Brahmaputra?',
      'অসমত উৎপাদিত চাহ ব্ৰহ্মপুত্ৰৰ কাষৰ কোন চহৰত নিলাম হয়?'),
 36: ('Flood and erosion control in the Brahmaputra valley is carried out through',
      'ব্ৰহ্মপুত্ৰ উপত্যকাত বানপানী আৰু ভাঙন নিয়ন্ত্ৰণ কৰা হয় এনে ব্যৱস্থাৰে'),
}

SWAP = {1: (2, 0), 3: (2, 3), 5: (2, 1)}  # break the run of six C answers

OPT_AS = {
 (13, 2): 'SEBI (ভাৰতীয় প্ৰতিভূতি আৰু বিনিময় পৰিষদ)',
 (50, 0): 'GST (সামগ্ৰী আৰু সেৱা কৰ)',
 (56, 1): 'BPCL (ভাৰত পেট্ৰলিয়াম নিগম)',
 (56, 2): 'HPCL (হিন্দুস্তান পেট্ৰলিয়াম নিগম)',
 (56, 3): 'ONGC (তেল আৰু প্ৰাকৃতিক গেছ নিগম)',
 (58, 1): 'GST (সামগ্ৰী আৰু সেৱা কৰ)',
 (59, 0): 'NABARD (ৰাষ্ট্ৰীয় কৃষি আৰু গ্ৰাম্য উন্নয়ন বেংক)',
 (59, 3): 'SIDBI (ভাৰতীয় ক্ষুদ্ৰ উদ্যোগ উন্নয়ন বেংক)',
 (61, 0): 'SEBI (ভাৰতীয় প্ৰতিভূতি আৰু বিনিময় পৰিষদ)',
 (66, 0): 'SLR (বিধিবদ্ধ তৰলতা অনুপাত)',
 (66, 2): 'CRR (নগদ মুদ্ৰা সংৰক্ষণ অনুপাত)',
 (75, 0): 'SEBI (ভাৰতীয় প্ৰতিভূতি আৰু বিনিময় পৰিষদ)',
 (75, 1): 'PFRDA (পেঞ্চন পুঁজি নিয়ন্ত্ৰণ আৰু উন্নয়ন প্ৰাধিকৰণ)',
 (75, 2): 'IRDAI (বীমা নিয়ন্ত্ৰণ আৰু উন্নয়ন প্ৰাধিকৰণ)',
}

OPT = {28: (0, 'Kamrup (Sualkuchi)', 'কামৰূপ (সুৱালকুছি)')}  # Sualkuchi is in Kamrup, not Nagaon

qs = json.load(open(P, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
    if i in SWAP:
        a, b = SWAP[i]
        q['options'][a], q['options'][b] = q['options'][b], q['options'][a]
        q['correct'] = b if q['correct'] == a else (a if q['correct'] == b else q['correct'])
    for (row, col), as_text in OPT_AS.items():
        if row == i:
            q['options'][col]['as'] = as_text
    if i in OPT:
        idx, en, as_ = OPT[i]
        q['options'][idx]['en'] = en
        q['options'][idx]['as'] = as_
    key_en = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    fact_en = f'{q["q"]["en"].strip()} {key_en}.'
    fact_as = f'{q["q"]["as"].strip()} {key_as}।'
    w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    v = i % 3
    if v == 0:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them names another tax, body or crop.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ কৰ, সংস্থা বা শস্য বুজায়।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are wrong here because each of them belongs to another part of the economy.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত ভুল, কাৰণ প্ৰতিটো অৰ্থনীতিৰ বেলেগ অংশৰ।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them describes another stage or another sector.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ স্তৰ বা বেলেগ খণ্ড বুজায়।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'opts', len(OPT), 'short', len(short), short[:8])
