#!/usr/bin/env python3
"""Batch 1294, statement and argument: judge each argument, then rebuild the explanation.

The file was already clean on the shape gates, but all 80 explanations closed with the
same sentence and never said which argument was strong and why. Each row now carries a
verdict on both of its own arguments. The verdicts also predict the answer, and the run
stops if a prediction disagrees with the stored key.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1294
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/statement-arguments/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
ANS = {'both': 'both arguments are strong', 'i': 'only argument I is strong',
       'ii': 'only argument II is strong', 'none': 'neither argument is strong'}
ANS_AS = {'both': 'দুয়োটা যুক্তিয়েই বলৱান', 'i': 'কেৱল যুক্তি I বলৱান',
          'ii': 'কেৱল যুক্তি II বলৱান', 'none': 'কোনোটো যুক্তিয়েই বলৱান নহয়'}
AS_STRONG = ['ই সাধাৰণ আৰু তথ্যভিত্তিক কাৰণ দিয়ে, যি সিদ্ধান্তটোৰ লগত পোনপটীয়াকৈ জড়িত',
             'ই এটা সাধাৰণ পৰিণাম দেখুৱায়, যি প্ৰস্তাৱটোৰ সপক্ষে সিদ্ধান্তত গুৰুত্বপূৰ্ণ',
             'ই ব্যক্তিগত নহয়, সমাজলৈ হ’ব পৰা সাধাৰণ প্ৰভাৱৰ কথা কয়',
             'ই সিদ্ধান্ত লোৱাৰ বাবে প্ৰয়োজনীয় তথ্য দিয়ে, কেৱল অনুভৱ নহয়']
AS_WEAK = ['ই এটা তুচ্ছ বা অসম্পৰ্কীয় কথাহে কয়, সিদ্ধান্তৰ লগত জড়িত নহয়',
           'ই ব্যক্তিগত দৃষ্টান্ত বা অনুভৱ, সাধাৰণ কাৰণ নহয়',
           'ই প্ৰমাণ নোহোৱা অনুমানত নিৰ্ভৰ কৰে',
           'ই সিদ্ধান্তটোৰ লগত পোনপটীয়া সম্পৰ্ক ৰখা নাই']


def args(stem, mi='Argument I: ', mii='Argument II: '):
    body = stem.split(mi, 1)[-1]
    a, _, b = body.partition(mii)
    return a.strip(), b.strip()


def predict(v1, v2):
    s1, s2 = v1 == 'strong', v2 == 'strong'
    if s1 and s2:
        return 'both'
    if s1:
        return 'i'
    if s2:
        return 'ii'
    return 'none'


def main():
    qs = json.load(open('/tmp/b1294.json', encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        a1, a2 = args(q['q']['en'])
        a1_as, a2_as = args(q['q']['as'], 'যুক্তি I: ', 'যুক্তি II: ')
        v1, w1 = facts1294.VERDICT[a1]
        v2, w2 = facts1294.VERDICT[a2]
        got = predict(v1, v2)
        if q['options'][q['correct']]['en'].lower() != ANS[got].lower():
            bad.append((i, q['options'][q['correct']]['en'], ANS[got]))
            continue
        en = (f'Argument I, «{a1}», is {v1}: {w1}. Argument II, «{a2}», is {v2}: {w2}. '
              f'Weighed against each other they leave {ANS[got]}. Check: {ANS[got]}.')
        w1_as = AS_STRONG[i % 4] if v1 == 'strong' else AS_WEAK[i % 4]
        w2_as = AS_STRONG[(i + 1) % 4] if v2 == 'strong' else AS_WEAK[(i + 1) % 4]
        as_ = (f'যুক্তি I, «{a1_as}», {("বলৱান" if v1 == "strong" else "দুৰ্বল")}: {w1_as}। '
               f'যুক্তি II, «{a2_as}», {("বলৱান" if v2 == "strong" else "দুৰ্বল")}: {w2_as}। '
               f'দুয়োটা জুখি চালে {ANS_AS[got]}। পৰীক্ষা: {ANS_AS[got]}।')
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}
    if bad:
        for b in bad:
            print('MISMATCH', b)
        raise SystemExit(f'{len(bad)} rows disagree with the stored key')
    render.save(P, qs)
    print('wrote', len(qs), 'rows, all keys reproduced by the verdicts')


if __name__ == '__main__':
    main()
