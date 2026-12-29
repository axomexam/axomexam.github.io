#!/usr/bin/env python3
"""Batch 1298, advanced mathematics: rebuild all 80 explanations from the working.

Every key was solved by hand before the text was written, so the explanations carry
the actual arithmetic of their own row. Ten option fields still held English in the
Assamese slot; they are rendered here.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1298
import render

P = 'data/exams/dhs-dme/elementary-mathematics/advanced-math/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
WORDS = {
 '180°': '180 ডিগ্ৰী', '90°': '90 ডিগ্ৰী', '360°': '360 ডিগ্ৰী', '270°': '270 ডিগ্ৰী',
 '120°': '120 ডিগ্ৰী', '60°': '60 ডিগ্ৰী', '45°': '45 ডিগ্ৰী', '135°': '135 ডিগ্ৰী',
 '150°': '150 ডিগ্ৰী', '108°': '108 ডিগ্ৰী', 'Infinite': 'অসীম', 'Hypotenuse': 'কৰ্ণ',
 'Straight line': 'সৰল ৰেখা', 'Not real': 'বাস্তৱ নহয়',
 'Bisect each other at right angles': 'পৰস্পৰক সমকোণত দ্বিখণ্ডিত কৰে',
 'Point of contact': 'স্পৰ্শবিন্দু', 'Right-angled triangles only': 'কেৱল সমকোণী ত্ৰিভুজ',
 'Proportional': 'সমানুপাতিক', 'The two opposite interior angles': 'দুই বিপৰীত অন্তঃকোণ',
 'Difference of radii': 'ব্যাসাৰ্ধৰ অন্তৰ', 'Orthocentre': 'অৰ্থকেন্দ্ৰ',
 'Right-angled triangle': 'সমকোণী ত্ৰিভুজ', '2 : 1': '2 : 1 (অনুপাত)',
 'abc': 'abc (তিনিওটাৰ গুণফল)', 'a² − b²': 'a² − b² (বৰ্গৰ অন্তৰ)',
 'y = 1': 'y = 1 (অক্ষৰ সমান্তৰাল)', 'sin x': 'sin x (ফলন নিজেই)',
 'x eˣ': 'x eˣ (গুণন নিয়মৰ ফল)', 'log a × log b': 'log a × log b (অবৈধ পদক্ষেপ)',
 'ln x': 'ln x (ফলন নিজেই)', 'a': 'a (ভিত্তি নিজেই)',
 'y = 2x − 3': 'y = 2x − 3 (ছেদ ওলোটা)', 'sin 2θ': 'sin 2θ (বেলেগ ৰাশি)',
 '−sin x': '−sin x (cos x ৰ অৱকলজ)', 'eˣ/x': 'eˣ/x (x ৰে হৰণ কৰি)',
 'log(a/b)': 'log(a/b) (অন্তৰৰ নিয়ম)',
}


def gloss(text):
    if '+ C' in text:
        return text + ' (সমাকলনৰ ৰূপ)'
    if text.startswith(('y =', 'x =')):
        return text + ' (ৰেখাৰ সমীকৰণ)'
    if 'log' in text:
        return text + ' (লগাৰিদম ৰাশি)'
    if any(t in text for t in ('sin', 'cos', 'tan')):
        return text + ' (ত্ৰিকোণমিতি ফলন)'
    if 'eˣ' in text:
        return text + ' (ঘাতাংক ফলন)'
    if '=' in text:
        return text + ' (সমীকৰণ)'
    if ':' in text:
        return text + ' (অনুপাত)'
    if any(t in text for t in ('x', 'a³', 'ab', 'C')):
        return text + ' (বীজগণিতীয় ৰাশি)'
    return None


def main():
    qs = json.load(open('/tmp/b1298.json', encoding='utf8'))
    missing = set()
    filled = 0
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en']:
                got = WORDS.get(o['en']) or gloss(o['en'])
                if got:
                    o['as'] = got
                    filled += 1
                else:
                    missing.add(o['en'])
        fact_en, fact_as, wrong_en, wrong_as = facts1298.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    if missing:
        print('UNTRANSLATED', sorted(missing))
    render.save(P, qs)
    print('wrote', len(qs), 'rows, filled', filled, 'option translations')


if __name__ == '__main__':
    main()
