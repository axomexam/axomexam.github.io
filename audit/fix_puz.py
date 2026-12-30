#!/usr/bin/env python3
"""rrb-ntpc puzzles: row 12 asked the example pair, rows 58 and 59 printed the order, word options translated."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/puzzles/question-001.json'
BASE = '/tmp/b1348.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXPL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'expl-puz-1348.json'), encoding='utf8'))

WORDS = {
    'Monday': 'সোমবাৰ', 'Tuesday': 'মঙ্গলবাৰ', 'Wednesday': 'বুধবাৰ', 'Thursday': 'বৃহস্পতিবাৰ',
    'Friday': 'শুক্ৰবাৰ', 'Saturday': 'শনিবাৰ', 'Sunday': 'দেওবাৰ',
    'north': 'উত্তৰ', 'south': 'দক্ষিণ', 'east': 'পূব', 'west': 'পশ্চিম',
    'Sister': 'ভগ্নী', 'Brother': 'ভাই', 'Father': 'পিতৃ', 'Son': 'পুত্ৰ', 'Husband': 'স্বামী',
    'Maternal uncle': 'মোমায়েক', 'Grandfather': 'ককা', 'Nephew': 'ভতিজা', 'Uncle': 'খুৰা',
    'Cousin': 'সম্পৰ্কীয় ভাই-ভনী', 'Niece': 'ভতিজী', 'Aunt': 'পেহী',
    'Square': 'বৰ্গ', 'Rectangle': 'আয়ত', 'Rhombus': 'ৰম্বাছ', 'Cube': 'ঘনক',
    'Circle': 'বৃত্ত', 'Sphere': 'গোলক', 'Triangle': 'ত্ৰিভুজ',
}
STEM = {
    12: ('In a number puzzle, 3 and 4 are combined to give 25. If the rule is (first)² + (second)², what does 4 and 5 give?',
         'সংখ্যাৰ ধাঁধাত 3 আৰু 4 মিলি 25 দিয়ে। নিয়ম (প্ৰথম)² + (দ্বিতীয়)² হলে 4 আৰু 5 য়ে কি দিব?'),
    58: ('Five friends sit in a row facing north. A sits to the left of B, B to the left of C, C to the left of D and D to the left of E. Who sits 3rd from the left?',
         'পাঁচজন বন্ধু উত্তৰমুৱা হৈ এটা শাৰীত বহে। A, B ৰ বাওঁফালে, B, C ৰ বাওঁফালে, C, D ৰ বাওঁফালে আৰু D, E ৰ বাওঁফালে বহে। বাওঁফালৰ পৰা তৃতীয়জন কোন?'),
    59: ('Five friends sit in a row facing north. P sits to the left of Q, Q to the left of R and R to the left of S. Who sits 2nd from the left?',
         'পাঁচজন বন্ধু উত্তৰমুৱা হৈ এটা শাৰীত বহে। P, Q ৰ বাওঁফালে, Q, R ৰ বাওঁফালে আৰু R, S ৰ বাওঁফালে বহে। বাওঁফালৰ পৰা দ্বিতীয়জন কোন?'),
}
NEWOPTS = {12: [('41', '41'), ('40', '40'), ('42', '42'), ('43', '43')]}

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
    if i in NEWOPTS:
        q['options'] = [{'en': e, 'as': a} for e, a in NEWOPTS[i]]
        q['correct'] = 0
    for o in q['options']:
        if o['as'] == o['en'] and o['en'] in WORDS:
            o['as'] = WORDS[o['en']]
    fact_en, cl_en, fact_as, cl_as = EXPL[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {cl_en} Check: {fact_en}',
        'as': f'{fact_as} {cl_as} পৰীক্ষা: {fact_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:8])
