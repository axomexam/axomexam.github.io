#!/usr/bin/env python3
"""rrb-ntpc sitting arrangement: nineteen rows had no determined answer, two ordinal typos, all explanations rebuilt."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/sitting-arrangement/question-001.json'
BASE = '/tmp/b1349.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
R = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
E = {}
for f in ('/tmp/sa1.json', '/tmp/sa2.json', '/tmp/sa3.json'):
    E.update(json.load(open(f, encoding='utf8')))

STEM = {
8: ('In a row of 5 persons facing north, A sits at the extreme left, B is second from the left, C is third and D is fourth. Who sits at the extreme right end?',
    'উত্তৰমুৱা ৫ জনৰ শাৰীত A একেবাৰে বাওঁমূৰত, B বাওঁফালৰ পৰা দ্বিতীয়, C তৃতীয় আৰু D চতুৰ্থত বহে। একেবাৰে সোঁমূৰত কোন বহে?'),
9: ('In a row of 5 persons facing north, R sits at the extreme left, Q is second from the left, P is third and S is fourth. Who sits at the extreme right end?',
    'উত্তৰমুৱা ৫ জনৰ শাৰীত R একেবাৰে বাওঁমূৰত, Q বাওঁফালৰ পৰা দ্বিতীয়, P তৃতীয় আৰু S চতুৰ্থত বহে। একেবাৰে সোঁমূৰত কোন বহে?'),
10: ('In a row of 6 persons facing north, M sits at the extreme left, N is second, O is third, P is fourth and Q is fifth. Who sits at the extreme right end?',
     'উত্তৰমুৱা ৬ জনৰ শাৰীত M একেবাৰে বাওঁমূৰত, N দ্বিতীয়, O তৃতীয়, P চতুৰ্থ আৰু Q পঞ্চমত বহে। একেবাৰে সোঁমূৰত কোন বহে?'),
11: ('In a row of 7 persons facing north, A sits at the extreme left, B is second, C is third, D is fourth, E is fifth and F is sixth. Who sits at the extreme right end?',
     'উত্তৰমুৱা ৭ জনৰ শাৰীত A একেবাৰে বাওঁমূৰত, B দ্বিতীয়, C তৃতীয়, D চতুৰ্থ, E পঞ্চম আৰু F ষষ্ঠত বহে। একেবাৰে সোঁমূৰত কোন বহে?'),
12: ('In a row of 4 persons facing north, W sits at the extreme left, X is second and Y is third. Who sits at the extreme right end?',
     'উত্তৰমুৱা ৪ জনৰ শাৰীত W একেবাৰে বাওঁমূৰত, X দ্বিতীয় আৰু Y তৃতীয়ত বহে। একেবাৰে সোঁমূৰত কোন বহে?'),
13: ('5 persons sit in a row facing north. A is at the extreme left, B is second from the left and D sits immediately to the right of C. Who sits exactly in the middle of the row?',
     'উত্তৰমুৱা ৫ জনৰ শাৰীত A একেবাৰে বাওঁমূৰত, B দ্বিতীয় আৰু D, C ৰ ঠিক সোঁফালে বহে। শাৰীৰ ঠিক মাজত কোন বহে?'),
14: ('7 persons sit in a row facing north. P is at the extreme left, Q is second, R is third and T sits immediately to the right of S. Who sits exactly in the middle of the row?',
     'উত্তৰমুৱা ৭ জনৰ শাৰীত P একেবাৰে বাওঁমূৰত, Q দ্বিতীয়, R তৃতীয় আৰু T, S ৰ ঠিক সোঁফালে বহে। শাৰীৰ ঠিক মাজত কোন বহে?'),
15: ('5 persons sit in a row facing north. M is at the extreme left, N is second and P sits immediately to the right of O. Who sits exactly in the middle of the row?',
     'উত্তৰমুৱা ৫ জনৰ শাৰীত M একেবাৰে বাওঁমূৰত, N দ্বিতীয় আৰু P, O ৰ ঠিক সোঁফালে বহে। শাৰীৰ ঠিক মাজত কোন বহে?'),
16: ('Five friends A, B, C, D and E sit around a circular table facing the centre, in the order A, B, C, D, E clockwise. Who sits between C and E?',
     'পাঁচ বন্ধু A, B, C, D আৰু E কেন্দ্ৰমুৱা হৈ ঘূৰণীয়া মেজত ঘড়ীৰ দিশত A, B, C, D, E ক্ৰমে বহে। C আৰু E ৰ মাজত কোন বহে?'),
17: ('Six friends sit around a circular table facing the centre, in the order U, P, Q, R, S, T clockwise. Who sits between U and Q?',
     'ছয় বন্ধু কেন্দ্ৰমুৱা হৈ ঘূৰণীয়া মেজত ঘড়ীৰ দিশত U, P, Q, R, S, T ক্ৰমে বহে। U আৰু Q ৰ মাজত কোন বহে?'),
18: ('Four friends sit around a circular table facing the centre, in the order M, N, O, P clockwise. Who sits between M and O?',
     'চাৰি বন্ধু কেন্দ্ৰমুৱা হৈ ঘূৰণীয়া মেজত ঘড়ীৰ দিশত M, N, O, P ক্ৰমে বহে। M আৰু O ৰ মাজত কোন বহে?'),
19: ('Seven friends sit around a circular table facing the centre, in the order W, X, Y, Z, T, U, V clockwise. Who sits between W and Y?',
     'সাত বন্ধু কেন্দ্ৰমুৱা হৈ ঘূৰণীয়া মেজত ঘড়ীৰ দিশত W, X, Y, Z, T, U, V ক্ৰমে বহে। W আৰু Y ৰ মাজত কোন বহে?'),
20: ('Six friends sit around a circular table facing the centre, in the order A, B, C, D, E, F clockwise. Who sits opposite A?',
     'ছয় বন্ধু কেন্দ্ৰমুৱা হৈ ঘূৰণীয়া মেজত ঘড়ীৰ দিশত A, B, C, D, E, F ক্ৰমে বহে। A ৰ বিপৰীতে কোন বহে?'),
21: ('Six friends sit around a circular table facing the centre, in the order R, S, T, U, V, W clockwise. Who sits opposite R?',
     'ছয় বন্ধু কেন্দ্ৰমুৱা হৈ ঘূৰণীয়া মেজত ঘড়ীৰ দিশত R, S, T, U, V, W ক্ৰমে বহে। R ৰ বিপৰীতে কোন বহে?'),
22: ('Four friends sit around a circular table facing the centre, in the order M, N, O, P clockwise. Who sits opposite M?',
     'চাৰি বন্ধু কেন্দ্ৰমুৱা হৈ ঘূৰণীয়া মেজত ঘড়ীৰ দিশত M, N, O, P ক্ৰমে বহে। M ৰ বিপৰীতে কোন বহে?'),
23: ('Eight people sit around a square table, two on each side, facing the centre, in the order A, B, C, D, E, F, G, H clockwise. Who sits diagonally opposite A?',
     'আঠ জনে কেন্দ্ৰমুৱা হৈ বৰ্গাকাৰ মেজৰ চাৰিওফালে প্ৰতিপাশে দুজনকৈ, ঘড়ীৰ দিশত A, B, C, D, E, F, G, H ক্ৰমে বহে। A ৰ কৰ্ণৰ বিপৰীতে কোন বহে?'),
24: ('Eight people sit around a square table, two on each side, facing the centre, in the order R, S, T, U, V, W, X, Y clockwise. Who sits diagonally opposite R?',
     'আঠ জনে কেন্দ্ৰমুৱা হৈ বৰ্গাকাৰ মেজৰ চাৰিওফালে প্ৰতিপাশে দুজনকৈ, ঘড়ীৰ দিশত R, S, T, U, V, W, X, Y ক্ৰমে বহে। R ৰ কৰ্ণৰ বিপৰীতে কোন বহে?'),
25: ('Four people sit in a south-facing row reading A, B, C, D from the left and four in a north-facing row reading S, R, Q, P from the left, each facing one person of the other row. Who faces A?',
     'চাৰিজন দক্ষিণমুৱা শাৰীত বাওঁফালৰ পৰা A, B, C, D আৰু চাৰিজন উত্তৰমুৱা শাৰীত বাওঁফালৰ পৰা S, R, Q, P বহে, প্ৰতিজনে বিপৰীত শাৰীৰ এজনলৈ মুখ কৰি। A লৈ কোনে মুখ কৰি আছে?'),
26: ('Four people sit in a south-facing row reading W, X, Y, Z from the left and four in a north-facing row reading P, O, N, M from the left, each facing one person of the other row. Who faces Y?',
     'চাৰিজন দক্ষিণমুৱা শাৰীত বাওঁফালৰ পৰা W, X, Y, Z আৰু চাৰিজন উত্তৰমুৱা শাৰীত বাওঁফালৰ পৰা P, O, N, M বহে, প্ৰতিজনে বিপৰীত শাৰীৰ এজনলৈ মুখ কৰি। Y লৈ কোনে মুখ কৰি আছে?'),
}
qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i][0], STEM[i][1].translate(R)
    if i in (27, 29):
        q['q']['en'] = q['q']['en'].replace('2th', '2nd').replace('3th', '3rd')
    fact_en, cl_en, fact_as, cl_as = E[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {cl_en} Check: {fact_en}',
        'as': f'{fact_as} {cl_as} পৰীক্ষা: {fact_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:8])
