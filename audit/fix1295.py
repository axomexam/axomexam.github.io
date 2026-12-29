#!/usr/bin/env python3
"""Batch 1295, statement and course of action: judge each course, then rebuild the text.

All 80 explanations shared one closing sentence and never said why a course follows or
does not. Each row now carries a verdict on its own two courses. The verdicts also
predict the answer and the run stops if a prediction disagrees with the stored key.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1295
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/statement-course-of-action/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
ANS = {'both': 'both courses of action follow', 'i': 'only course of action I follows',
       'ii': 'only course of action II follows', 'none': 'neither course of action follows'}
ANS_AS = {'both': 'দুয়োটা কাৰ্যপন্থাই মানে', 'i': 'কেৱল কাৰ্যপন্থা I মানে',
          'ii': 'কেৱল কাৰ্যপন্থা II মানে', 'none': 'কোনোটো কাৰ্যপন্থাই নেমানে'}
AS_YES = ['ই সমস্যাটোৰ কাৰণত পোনপটীয়াকৈ ধৰে আৰু কৰিব পৰা কাম',
          'ই বাস্তৱত কৰিব পৰা আৰু সমস্যাটোৰ লগত পোনপটীয়া সম্পৰ্ক ৰখা পদক্ষেপ',
          'ই সমস্যাটোৰ গুৰিত ধৰে, সেয়ে ইয়াৰ পৰা ফল ওলাব পাৰে',
          'ই সোধা সমস্যাটোৰ সমাধানৰ দিশে লৈ যায় আৰু অতিৰঞ্জিত নহয়']
AS_NO = ['ই সমস্যাটোৰ লগত জড়িত নহয় বা অসম্ভৱ, সেয়ে ইয়াৰ পৰা সমাধান নহয়',
         'ই সমস্যাটো এৰাই যায় বা উলটি ইয়াৰ লগত ধৰে',
         'ই কাৰ্যকৰী নহয় আৰু সমস্যাটোৰ গুৰিত নধৰে',
         'ই সমস্যাটো সমাধান নকৰি আন ঠাইত ধৰে']


def courses(stem, mi='Courses of action: '):
    body = stem.split(mi, 1)[-1]
    i1 = body.index('I. ')
    i2 = body.index('II. ')
    return body[i1 + 3:i2].strip(), body[i2 + 4:].strip()


def predict(v1, v2):
    f1, f2 = v1 == 'follows', v2 == 'follows'
    if f1 and f2:
        return 'both'
    if f1:
        return 'i'
    if f2:
        return 'ii'
    return 'none'


def main():
    qs = json.load(open('/tmp/b1295.json', encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        c1, c2 = courses(q['q']['en'])
        c1_as, c2_as = courses(q['q']['as'], 'কাৰ্যপন্থা: ')
        v1, w1 = facts1295.VERDICT[c1]
        v2, w2 = facts1295.VERDICT[c2]
        got = predict(v1, v2)
        if q['options'][q['correct']]['en'].lower() != ANS[got].lower():
            bad.append((i, q['options'][q['correct']]['en'], ANS[got]))
            continue
        en = (f'Course I, «{c1}», {v1}: {w1}. Course II, «{c2}», {v2}: {w2}. '
              f'Taking the two together, {ANS[got]}. Check: {ANS[got]}.')
        y1 = 'মানি' if v1 == 'follows' else 'নেমানে'
        y2 = 'মানি' if v2 == 'follows' else 'নেমানে'
        w1_as = AS_YES[i % 4] if v1 == 'follows' else AS_NO[i % 4]
        w2_as = AS_YES[(i + 2) % 4] if v2 == 'follows' else AS_NO[(i + 2) % 4]
        as_ = (f'কাৰ্যপন্থা I, «{c1_as}», {y1}: {w1_as}। কাৰ্যপন্থা II, «{c2_as}», {y2}: {w2_as}। '
               f'দুয়োটা লগ কৰি চালে {ANS_AS[got]}। পৰীক্ষা: {ANS_AS[got]}।')
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}
    if bad:
        for b in bad:
            print('MISMATCH', b)
        raise SystemExit(f'{len(bad)} rows disagree with the stored key')
    render.save(P, qs)
    print('wrote', len(qs), 'rows, all keys reproduced by the verdicts')


if __name__ == '__main__':
    main()
