#!/usr/bin/env python3
"""rrb-ntpc statement and arguments: word floor, three repeated arguments."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_sa_a
import extra_sa_b
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/statement-arguments/question-001.json'
BASE = '/tmp/b1339.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
CLAUSE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clause-arg-1339.json'), encoding='utf8'))
EXTRA = {}
for m in (extra_sa_a, extra_sa_b):
    EXTRA.update(m.EXTRA)

STEM = {
 34: ('Statement: Should students be given free laptops in government colleges? Arguments: I. No. Laptops are usually grey in colour. II. Yes. Every student will then own two devices. Which of the arguments is strong?',
      'বিবৃতি: চৰকাৰী মহাবিদ্যালয়ৰ ছাত্ৰ-ছাত্ৰীক বিনামূলীয়া লেপটপ দিয়া উচিতনে? যুক্তি: I. নহয়। লেপটপ সাধাৰণতে ধূসৰ ৰঙৰ। II. হয়। তেতিয়া প্ৰতিজন ছাত্ৰৰ দুটা যন্ত্ৰ হ\'ব। কোনটো যুক্তি সবল?'),
 61: ('Statement: Should the retirement age in government service be raised? Argument: Yes. It would reduce the pension bill by shortening the years of retirement. The argument is:',
      'বিবৃতি: চৰকাৰী চাকৰিত অৱসৰৰ বয়স বঢ়োৱা উচিতনে? যুক্তি: হয়। ই অৱসৰৰ বছৰ কমাই পেঞ্চনৰ বিল কমাব। যুক্তিটো:'),
 70: ('Statement: Should students be given free laptops in government colleges? Arguments: I. Yes. It will make the students popular. II. No. The money would be better spent on laboratories and teacher training. Which of the arguments is strong?',
      'বিবৃতি: চৰকাৰী মহাবিদ্যালয়ৰ ছাত্ৰ-ছাত্ৰীক বিনামূলীয়া লেপটপ দিয়া উচিতনে? যুক্তি: I. হয়। ই ছাত্ৰ-ছাত্ৰীক জনপ্ৰিয় কৰিব। II. নহয়। ধনখিনি পৰীক্ষাগাৰ আৰু শিক্ষক প্ৰশিক্ষণত ব্যৱহাৰ কৰিলে ভাল হ\'ব। কোনটো যুক্তি সবল?'),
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
    clause_en, clause_as = CLAUSE[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {clause_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {clause_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'stems', len(STEM), 'short', len(short), short[:8])
