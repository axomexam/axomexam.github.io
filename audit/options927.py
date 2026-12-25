#!/usr/bin/env python3
"""Give the Assamese side of batch 927 a gloss for every option that is an English grammar word.

An article cannot be translated — "the" stays "the" in an Assamese sentence — so the Assamese option keeps the English
word and adds a short Assamese gloss in brackets. Only the Assamese field changes; the English field and the key are
untouched.
"""
import json
import re

P = 'data/exams/adre-grade-4/general-english/grammar/articles-determiners/question-001.json'
ASSAMESE = re.compile(r'[\u0980-\u09FF]')

GLOSS = {
    'a': 'এটা/এজন (ব্যঞ্জন ধ্বনিৰ আগত)',
    'an': 'এটা/এজন (স্বৰধ্বনিৰ আগত)',
    'the': 'নিৰ্দিষ্ট আৰ্টিকল',
    'some': 'কিছু (অগণনীয় বা ইতিবাচক বাক্যত)',
    'any': 'কোনো (প্ৰশ্ন বা নঞৰ্থক বাক্যত)',
    'much': 'বেছি (অগণনীয়)',
    'many': 'বহুত (গণনীয়)',
    'few': 'খুব কম (নঞৰ্থক)',
    'a few': 'অলপ (কেইটামান)',
    'little': 'খুব কম (নঞৰ্থক, অগণনীয়)',
    'a little': 'অলপ (অগণনীয়)',
    'the few': 'যি অলপ',
    'the little': 'যি অলপ (অগণনীয়)',
    'each': 'প্ৰতিটো (একবচন)',
    'every': 'প্ৰত্যেক',
    'neither': 'দুয়োটা নহয়',
    'either': 'দুয়োটাৰ যিকোনো এটা',
    'both': 'দুটোৱেই',
    'all': 'সকলো',
    'this': 'এই (একবচন)',
    'these': 'এইবোৰ (বহুবচন)',
    'that': 'সেই (একবচন)',
    'those': 'সেইবোৰ (বহুবচন)',
    'my': 'মোৰ',
    'your': 'তোমাৰ',
    'his': 'তাৰ',
    'her': 'তাইৰ',
    'its': 'তাৰ (অচেতন)',
    'our': 'আমাৰ',
    'their': 'সিহঁতৰ',
    'enough': 'যথেষ্ট',
    'several': 'কেইবাটাও',
    'another': 'আন এটা',
    'the other': 'আনটো (দুটামানৰ)',
    'other': 'আন',
    'others': 'আনবোৰ',
    'a lot of': 'বহুত',
    'the number of': 'সংখ্যাটো (একবচন ক্ৰিয়া)',
    'a number of': 'কেইবাটাও (বহুবচন ক্ৰিয়া)',
    'plenty of': 'প্ৰচুৰ',
    'a great deal of': 'বহুত (অগণনীয়)',
    'less': 'কম (অগণনীয়)',
    'fewer': 'কম (গণনীয়)',
    'none': 'একো নহয়',
    'most': 'বেছিভাগ',
    'half': 'আধা',
    'one': 'এটা (সৰ্বনাম)',
    'ones': 'বোৰ (বহুবচন সৰ্বনাম)',
    'no': 'একো নহয়',
    "it's": 'ই হৈছে (it is ৰ সংক্ষিপ্ত)',
    'me': 'মোক (কৰ্ম)',
    'i': 'মই (কৰ্তা)',
    'mine': 'মোৰটো (স্বত্ব)',
    'yours': 'তোমাৰটো (স্বত্ব)',
    "you're": 'তুমি হৈছা (you are ৰ সংক্ষিপ্ত)',
    'you': 'তুমি (কৰ্তা/কৰ্ম)',
    'we': 'আমি (কৰ্তা)',
    'us': 'আমাক (কৰ্ম)',
    'ours': 'আমাৰটো (স্বত্ব)',
}


def main():
    rows = json.load(open(P, encoding='utf8'))
    changed = 0
    for row in rows:
        for opt in row['options']:
            as_text = opt['as'].strip()
            if ASSAMESE.search(as_text) or as_text.lower() != opt['en'].strip().lower():
                continue
            gloss = GLOSS.get(as_text.lower())
            if gloss:
                opt['as'] = f'{as_text} — {gloss}'
                changed += 1
    open(P, 'w', encoding='utf8').write(json.dumps(rows, indent=2, ensure_ascii=False) + '\n')
    print(f'{changed} Assamese options glossed')


if __name__ == '__main__':
    main()
