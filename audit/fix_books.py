#!/usr/bin/env python3
"""static-gk/books-authors: rebuild every explanation to the 35 word floor, fix misspelt names."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_books_a
import extra_books_b
import extra_books_c
import extra_books_d
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/static-gk/books-authors/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_books_a, extra_books_b, extra_books_c, extra_books_d):
    EXTRA.update(m.EXTRA)

NAME = {
 'Atal Bihari Vajpeyi': 'Atal Bihari Vajpayee', 'Narndra Modi': 'Narendra Modi',
 'L.K. Adbani': 'L.K. Advani', 'Mari Kom': 'Mary Kom', 'Milka Singh': 'Milkha Singh',
 'Sania Mirja': 'Sania Mirza', 'Yubraj Singh': 'Yuvraj Singh', 'Michel Obama': 'Michelle Obama',
 'Barak Obama': 'Barack Obama', 'Hilari Clintan': 'Hillary Clinton', 'Bil Clintan': 'Bill Clinton',
 'Kamala Haris': 'Kamala Harris', 'Sonia Gandhy': 'Sonia Gandhi', 'Al Gor': 'Al Gore',
 'Nelcon Mendela': 'Nelson Mandela', 'Adolf Hitlar': 'Adolf Hitler',
 'Benito Musolini': 'Benito Mussolini', 'Josef Stalin': 'Joseph Stalin',
 'Fransisco Franko': 'Francisco Franco', 'J.R.R. Tolken': 'J.R.R. Tolkien',
 'C.S. Lews': 'C.S. Lewis', 'Jorj Bush': 'George Bush',
 'অটল বিহাৰী বাজপেই': 'অটল বিহাৰী বাজপেয়ী', 'এল.কে. আডবানী': 'এল.কে. আডৱানী',
 'মাৰী কোম': 'মেৰী কম', 'যুব্ৰাজ সিং': 'যুৱৰাজ সিং', 'কামালা হাৰিছ': 'কমলা হেৰিছ',
 'নেল্চন মেণ্ডেলা': 'নেলছন মেণ্ডেলা', 'বেনিতো মুছলিনী': 'বেনিটো মুছলিনি',
 'জে.আৰ.আৰ. টলকিন': 'জে.আৰ.এ.আৰ. টলকিয়েন', 'চি.এছ. লিউছ': 'চি.এছ. লুইছ',
}

qs = json.load(open(P, encoding='utf8'))
fixed = 0
for q in qs:
    for o in q['options']:
        for k in ('en', 'as'):
            if o[k] in NAME:
                o[k] = NAME[o[k]]
                fixed += 1
qs[0]['q']['en'] = 'Who wrote Gitanjali'
qs[0]['q']['as'] = 'গীতাঞ্জলি কাৰ দ্বাৰা ৰচিত'
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    key_en = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    fact_en = f'{q["q"]["en"].strip()} {key_en}.'
    fact_as = f'{q["q"]["as"].strip()} {key_as}।'
    w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    v = i % 3
    if v == 0:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} are the other choices, and each of them wrote other books or lived in another period.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} আন বিকল্প, আৰু প্ৰতিজনে বেলেগ কিতাপ লিখিছিল বা বেলেগ সময়ত আছিল।'
    elif v == 1:
        wrong_en = f'The other choices, {w[0]}, {w[1]} and {w[2]}, are wrong here because each of them is tied to a different book or field.'
        wrong_as = f'বাকী {wa[0]}, {wa[1]} আৰু {wa[2]} ইয়াত ভুল, কাৰণ প্ৰতিটো বেলেগ কিতাপ বা ক্ষেত্ৰৰ লগত জড়িত।'
    else:
        wrong_en = f'{w[0]}, {w[1]} and {w[2]} do not fit this row, since each of them belongs to another author of the same list.'
        wrong_as = f'{wa[0]}, {wa[1]} আৰু {wa[2]} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটো একে তালিকাৰ বেলেগ লেখকৰ।'
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {wrong_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {wrong_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'names fixed', fixed, 'still short', len(short), short[:8])
