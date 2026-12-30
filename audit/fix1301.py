#!/usr/bin/env python3
"""Batch 1301, English grammar: rebuild all 80 explanations and gloss the option words.

Every key was decided against the rule it tests before any text was written, so each
explanation states the rule, names the wrong forms and closes with the finished
sentence. Grammar options are the forms under test, so they keep their English text and
carry an Assamese gloss.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1301
import gloss1301
import render

P = 'data/exams/dhs-dme/general-english/grammar/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
# Two stems carried the answer word itself: 22 printed each other and 28 printed deer.
STEM = {22: ('For two persons only, the correct reciprocal pronoun is:',
             'কেৱল দুজন ব্যক্তিৰ বাবে শুদ্ধ পাৰস্পৰিক সৰ্বনামটো হৈছে:'),
        28: ('Which of these animal nouns stays the same in the plural?',
             'এই প্ৰাণীবাচক বিশেষ্যবোৰৰ কোনটো বহুবচনতো একেই থাকে?')}


def main():
    qs = json.load(open('/tmp/b1301.json', encoding='utf8'))
    missing = set()
    filled = 0
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en']:
                got = gloss1301.WORDS.get(o['en'])
                if got:
                    o['as'] = got
                    filled += 1
                else:
                    missing.add(o['en'])
        if i in STEM:
            q['q']['en'], q['q']['as'] = STEM[i]
        fact_en, fact_as, wrong_en, wrong_as = facts1301.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    if missing:
        print('UNTRANSLATED', sorted(missing))
    render.save(P, qs)
    print('wrote', len(qs), 'rows, glossed', filled)


if __name__ == '__main__':
    main()
