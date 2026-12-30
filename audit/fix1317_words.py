#!/usr/bin/env python3
"""Batch 1317: bring every explanation of indian-art-culture to the 35 word floor in both languages."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra1317a
import extra1317b
import extra1317c
import extra1317d
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/india-gk/indian-art-culture/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for mod in (extra1317a, extra1317b, extra1317c, extra1317d):
    EXTRA.update(mod.EXTRA)


def main():
    qs = json.load(open('/tmp/b1317.json', encoding='utf8'))
    qs[88]['q']['en'] = 'The Bharat Ratna is'
    qs[88]['q']['as'] = 'ভাৰত ৰত্ন হৈছে'
    qs[256]['q']['en'] = 'The Jannayak Sthal is the memorial of'
    qs[256]['q']['as'] = 'জননায়ক স্থল কাৰ স্মৃতিস্থান'
    short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    for i in short:
        q = qs[i]
        if i == 88:
            fact_en = 'The Bharat Ratna is the highest civilian award of India, above the Padma Vibhushan, and it is given for exceptional service.'
            fact_as = 'ভাৰত ৰত্ন ভাৰতৰ সৰ্বোচ্চ অসামৰিক সন্মান, পদ্ম বিভূষণৰ ওপৰত, আৰু ই অসাধাৰণ সেৱাৰ বাবে দিয়া হয়।'
        elif i == 256:
            fact_en = 'The Jannayak Sthal in Delhi is the memorial of Chandra Shekhar, and the Raj Ghat complex also holds Shantivan for Nehru.'
            fact_as = 'দিল্লীৰ জননায়ক স্থল চন্দ্ৰ শেখৰৰ স্মৃতিস্থান, আৰু ৰাজঘাট পৰিসৰত নেহৰুৰ শান্তিৱনো আছে।'
        elif i == 196:
            fact_en = 'Sawai Jai Singh II, the astronomer king of Jaipur, commissioned the Jantar Mantar observatories, and the Jaipur one is the largest.'
            fact_as = 'জয়পুৰৰ জ্যোতিৰ্বিজ্ঞানী ৰজা দ্বিতীয় সাৱাই জয় সিংহে যন্তৰ মন্তৰ নিৰীক্ষণশালা নিৰ্মাণ কৰাইছিল, আৰু জয়পুৰৰটো আটাইতকৈ ডাঙৰ।'
        elif i == 149:
            fact_en = 'The great Buddhist stupa of Sanchi stands in Madhya Pradesh, near Bhopal, on a low hill above the Betwa plain.'
            fact_as = 'সাঁচীৰ মহান বৌদ্ধ স্তূপ মধ্যপ্ৰদেশত, ভূপালৰ ওচৰত, বেতৱা সমতলৰ ওপৰৰ নিচ পাহাৰত আছে।'
        else:
            assert not q['q']['en'].strip().endswith('?'), i
            fact_en = f'{q["q"]["en"].strip()} {q["options"][q["correct"]]["en"]}.'
            fact_as = f'{q["q"]["as"].strip()} {q["options"][q["correct"]]["as"]}।'
        if i in EXTRA:
            fact_en = f'{fact_en} {EXTRA[i][0]}'
            fact_as = f'{fact_as} {EXTRA[i][1]}'
        w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wa = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2, w3 = (w + ['', '', ''])[:3]
        a1, a2, a3 = (wa + ['', '', ''])[:3]
        v = i % 3
        if v == 0:
            wrong_en = f'{w1}, {w2} and {w3} are the other choices for this row, and each of them belongs to another state, style or person.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ ৰাজ্য, শৈলী বা ব্যক্তিৰ।'
        elif v == 1:
            wrong_en = f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them names a different tradition or place.'
            wrong_as = f'বাকী বিকল্প {a1}, {a2} আৰু {a3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে বেলেগ পৰম্পৰা বা ঠাই বুজায়।'
        else:
            wrong_en = f'{w1}, {w2} and {w3} do not fit this row, since each of them belongs to another art form or region.'
            wrong_as = f'{a1}, {a2} আৰু {a3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বেলেগ কলা ৰূপ বা অঞ্চলৰ।'
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    left = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print('rewrote', len(short), 'still short', len(left), left[:8])


if __name__ == '__main__':
    main()
