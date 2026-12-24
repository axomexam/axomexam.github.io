#!/usr/bin/env python3
"""Batch 900: the adre-grade-3 data-sufficiency bank (55 q).

The keys were checked statement by statement. Three were wrong (a row that needs both statements was keyed to II, a row
that no combination of statements answers was keyed to "both", and the average-age row needs the count of players).
Nine rows were unanswerable as printed because both statements settle the question on their own while the options offer
no "either" choice, one of those nine even contradicting itself (six sides against eight). One stem listed the numbers it
asked about, so the answer stood in the stem. Every Assamese stem carried the English question and statements, and every
explanation was a one-line stub. This rewrites the stems, the keys, the sentences and the Assamese.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import sufficiency as DS  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/data-sufficiency/question-001.json'
LABEL = DS.LABELS

# row: (question, statement I, statement II) in Assamese
AS_STEM = {
    0: ('ৰবিৰ বয়স কিমান?', 'ৰবি তেওঁৰ ভনীতকৈ 5 বছৰ ডাঙৰ।', 'তেওঁৰ ভনীৰ বয়স 10 বছৰ।'),
    1: ('দু-অংকৰ সংখ্যাটো কিমান?', 'তাৰ অংকবোৰৰ যোগফল 9।', 'দহকৰ স্থানত থকা অংকটো 4।'),
    2: ('শ্ৰেণীত কিমান ছাত্ৰ আছে?', "ল'ৰাৰ সংখ্যা 20।", 'ছোৱালীৰ সংখ্যা 15।'),
    3: ('ৰেলখনৰ গতি কিমান?', 'ই 3 ঘণ্টাত 240 কিমি যায়।', 'ৰেলখনৰ দীঘ 200 মিটাৰ।'),
    4: ('x, y তকৈ ডাঙৰনে?', 'x = 15।', 'y = 12।'),
    5: ('আয়তটোৰ কালি কিমান?', 'তাৰ দীঘ 10 ছেমি।', 'তাৰ প্ৰস্থ 5 ছেমি।'),
    6: ('এটা কলমৰ দাম কিমান?', '5 টা কলমৰ দাম 100 টকা।', 'এখন টোকাপদৰ দাম 30 টকা।'),
    7: ('মোহনৰ জন্ম কোন বছৰত হৈছিল?', 'মোহনৰ এতিয়া বয়স 25 বছৰ।', 'চলিত বৰ্ষ 2024।'),
    8: ('x ৰ মান কিমান?', 'x + y = 10।', 'y = 4।'),
    9: ('অনিলৰ কিমান ভাই আছে?', 'অনিলৰ 3 গৰাকী ভনী আছে।', 'অনিলৰ একমাত্ৰ ভনীৰ 2 টা ভাই আছে।'),
    10: ('বৰ্গটোৰ পৰিসীমা কিমান?', 'তাৰ বাহু 7 ছেমি।', 'তাৰ কৰ্ণবোৰ সমান।'),
    11: ('A, B আৰু C ৰ ভিতৰত আটাইতকৈ ওখ কোন?', 'A, B তকৈ ওখ।', 'B, C তকৈ ওখ।'),
    12: ('ছাত্ৰজনৰ মুঠ নম্বৰ কিমান?', 'ছাত্ৰজনে গণিতত 60 পাইছে।', 'ছাত্ৰজনে ইংৰাজীত 70 পাইছে।'),
    13: ('n সংখ্যাটো যুগ্মনে?', 'n, 4 ৰে বিভাজ্য।', 'n, 10 তকৈ ডাঙৰ।'),
    14: ('1 জানুৱাৰী 2025 তাৰিখে কি বাৰ?', '1 জানুৱাৰী 2024 সোমবাৰ আছিল।', '2024 অধিবৰ্ষ।'),
    15: ('বিদ্যালয়খন ৰবিৰ ঘৰৰ পৰা কিমান দূৰ?', 'ৰবিয়ে 20 মিনিটত খোজ কাঢ়ি যায়।',
         'ৰবি ঘণ্টাত 3 কিমি বেগেৰে খোজ কাঢ়ে।'),
    16: ('কিতাপখনত মুঠ কিমান পৃষ্ঠা আছে?', 'ৰবিয়ে 50 পৃষ্ঠা পঢ়িছে।', 'ৰবিয়ে কিতাপখনৰ চাৰিভাগৰ এভাগ পঢ়িছে।'),
    17: ('তিনিটা সংখ্যাৰ মাজত গড় কিমান?', 'সিহঁতৰ যোগফল 90।', 'তাৰে এটা 30।'),
    18: ('ঘনকটোৰ আয়তন কিমান?', 'তাৰ মুঠ পৃষ্ঠকালি 54 বৰ্গ ছেমি।', 'তাৰ প্ৰতিটো পৃষ্ঠ বৰ্গাকৃতিৰ।'),
    19: ('বেটছমেনে কিমান ৰান কৰিলে?', 'তেওঁ 5 টা চাৰি আৰু 3 টা ছয় মাৰিলে।', 'তেওঁ 20 টা একক ৰান দৌৰিলে।'),
    20: ('10 কিলো চাউলৰ দাম কিমান?', '1 কিলো চাউলৰ দাম 40 টকা।', 'চাউল 1 কিলোৰ পেকেটত বিক্ৰী হয়।'),
    21: ('P, Q তকৈ ডাঙৰনে?', 'P ৰ বয়স 30 বছৰ।', 'Q ৰ বয়স 25 বছৰ।'),
    22: ('প্ৰথম n টা স্বাভাৱিক সংখ্যাৰ যোগফল কিমান?', 'n = 10।', 'সংখ্যাবোৰ ক্ৰমিক।'),
    23: ("'E' আখৰটোৰ কোড কিমান?", "'T' ৰ কোড 20।", "'E' ৰ কোড 5।"),
    24: ('শ্ৰী ৰাওৰ কিমান সন্তান আছে?', 'তেওঁৰ 3 টা পুত্ৰ আছে।', 'তেওঁৰ 2 গৰাকী কন্যা আছে।'),
    25: ('a + b ৰাশিটোৰ মান কিমান?', 'a = 7।', 'a − b = 3।'),
    26: ('টাৱাৰটোৰ উচ্চতা কিমান?', 'তাৰ ছাঁ 20 মিটাৰ দীঘল।', 'সূৰ্যৰ উন্নতি কোণ 45 ডিগ্ৰী।'),
    27: ('তিনিটা সংখ্যাৰ ভিতৰত আটাইতকৈ ডাঙৰটো কোন?', 'তিনিওটা দু-অংকৰ সংখ্যা।',
         '31 তিনিটাৰ ভিতৰত আটাইতকৈ ডাঙৰ।'),
    28: ('গোলকটোৰ মুঠ পৃষ্ঠকালি কিমান?', 'তাৰ ব্যাসাৰ্ধ 7 ছেমি।', 'গোলকটো ঘন।'),
    29: ('দেউতাকৰ বৰ্তমান বয়স কিমান?', 'দেউতাক পুত্ৰতকৈ 3 গুণ ডাঙৰ।', 'পুত্ৰৰ বয়স 12 বছৰ।'),
    30: ("বলাৰজনে কিমান উইকেট ল'লে?", 'তেওঁ 10 অভাৰ বল কৰিলে।', "তেওঁ 45 ৰান দি 3 টা উইকেট ল'লে।"),
    31: ('ত্ৰিভুজটোৰ পৰিসীমা কিমান?', 'তাৰ দুটা বাহু 5 ছেমি আৰু 7 ছেমি।', 'তৃতীয় বাহু 8 ছেমি।'),
    32: ('n অখণ্ড সংখ্যাটো 6 ৰে বিভাজ্যনে?', 'n, 2 ৰে বিভাজ্য।', 'n, 3 ৰে বিভাজ্য।'),
    33: ('শান্ত পানীত নাৱৰ গতি কিমান?', 'নাৱে 2 ঘণ্টাত সোঁতৰ দিশে 12 কিমি যায়।', 'সোঁতৰ গতি ঘণ্টাত 2 কিমি।'),
    34: ('100 টকাত কিমান কমলা কিনিব পাৰি?', 'এটা কমলাৰ দাম 5 টকা।', 'কমলা ডজনত বিক্ৰী হয়।'),
    35: ('x² ৰ মান কিমান?', 'x = 9।', 'x ধনাত্মক অখণ্ড সংখ্যা।'),
    36: ('আটাইতকৈ বেছি নম্বৰ কোনে পাইছে?', 'A য়ে B তকৈ বেছি পাইছে।', 'C য়ে B তকৈ কম পাইছে।'),
    37: ('2 বছৰৰ চক্ৰবৃদ্ধি সুত কিমান?', 'মূলধন 1000 টকা।', 'সুতৰ হাৰ বছৰি 10%।'),
    38: ('চতুৰ্ভুজটো সামান্তৰিকনে?', 'তাৰ বিপৰীত বাহুবোৰ সমান।', 'চতুৰ্ভুজটোৰ চাৰিটা বাহু আছে।'),
    39: ('মুঠ কিমান দূৰত্ব অতিক্ৰম কৰিলে?', "গাড়ীখনে ঘণ্টাত 60 কিমি বেগেৰে গ'ল।", 'গাড়ীখনে 2 ঘণ্টা যাত্ৰা কৰিলে।'),
    40: ('বহুভুজটোৰ কিমান বাহু আছে?', 'তাৰ অন্তঃকোণবোৰৰ যোগফল 720 ডিগ্ৰী।', 'বহুভুজটো উত্তল।'),
    41: ('দলটোৰ গড় বয়স কিমান?', 'খেলুৱৈৰ সংখ্যা 11।', 'খেলুৱৈসকলৰ মুঠ বয়স 264 বছৰ।'),
    42: ('x মৌলিক সংখ্যানে?', 'x, 1 তকৈ ডাঙৰ অযুগ্ম সংখ্যা।', 'x ৰ ঠিক দুটা উৎপাদক আছে।'),
    43: ('মুঠ লাভ কিমান?', 'ক্ৰয় মূল্য 500 টকা।', 'বিক্ৰয় মূল্য 600 টকা।'),
    44: ('বহুভুজটোৰ কিমান কৰ্ণ আছে?', 'বহুভুজটোৰ 6 টা বাহু আছে।', 'বহুভুজটো সুষম।'),
    45: ('কোণটোৰ মান কিমান?', 'কোণটো তাৰ পূৰক কোণৰ দুগুণ।', 'কোণটো 90 ডিগ্ৰী তকৈ সৰু।'),
    46: ('চহৰখনৰ জনসংখ্যা কিমান?', 'পুৰুষ 2000 জন।', 'মহিলা 1800 গৰাকী আৰু শিশু 700 জন।'),
    47: ('ত্ৰিভুজটো সমকোণীনে?', 'তাৰ বাহুবোৰ 6 ছেমি, 8 ছেমি আৰু 10 ছেমি।', 'তাৰ দুটা সৰু বাহু অসমান।'),
    48: ('টেংকীত কিমান লিটাৰ পানী ধৰে?', 'টেংকীটো 2 মিটাৰ দীঘল আৰু 1 মিটাৰ বহল।', 'টেংকীটোৰ গভীৰতা 1.5 মিটাৰ।'),
    49: ('দলটোৱে মুঠ কিমান ৰান কৰিলে?', 'প্ৰথম ইনিংছত 250 ৰান।', 'দ্বিতীয় ইনিংছত 300 ৰান।'),
    50: ('1/x ৰ মান কিমান?', 'x = 0.25।', 'x ধনাত্মক সংখ্যা।'),
    51: ("কিমান ছাত্ৰ উত্তীৰ্ণ হ'ল?", "60% ছাত্ৰ উত্তীৰ্ণ হ'ল।", 'মুঠ 50 জন ছাত্ৰ আছিল।'),
    52: ('দুটা সংখ্যাৰ পাৰ্থক্য কিমান?', 'সিহঁতৰ যোগফল 100।', 'এটা সংখ্যা 60।'),
    53: ('ৰেলখনৰ দীঘ কিমান?', 'ৰেলখনে 10 ছেকেণ্ডত এটা খুঁটি পাৰ হয়।', 'ৰেলখনৰ গতি 20 মিটাৰ প্ৰতি ছেকেণ্ড।'),
    54: ('সৰল সুত কিমান?', 'মূলধন 2000 টকা।', 'সুতৰ হাৰ 5% আৰু সময় 3 বছৰ।'),
}

# row: (why I alone falls short or works, why II does, the step that settles it) — English
NOTE_EN = {
    0: ('that only the gap between them is known, so Ravi\'s own age is still open',
        'that only the sister\'s age is known, which leaves Ravi open', 'Adding the two gives 10 + 5 = 15 years'),
    1: ('that the digits add to 9, which 45, 54 and 63 all satisfy',
        'that the tens digit is 4, so the units digit is still free',
        'Together the units digit is 9 − 4 = 5, so the number is 45'),
    2: ('only the number of boys, so the size of the class cannot be found', 'only the number of girls',
        'Together 20 + 15 = 35 students'),
    3: ('240 km in 3 hours, which is 240 ÷ 3 = 80 km/h and answers the question on its own',
        'the length of the train, which has no bearing on its speed', 'Statement I alone settles it'),
    4: ('only x = 15, so y is unknown and nothing can be compared', 'only y = 12',
        'Together 15 > 12, so the comparison is decided'),
    5: ('only the length, so the area is out of reach', 'only the breadth', 'Together 10 × 5 = 50 cm²'),
    6: ('5 pens for Rs 100, so one pen is 100 ÷ 5 = Rs 20 and the question is answered',
        'the price of a notebook, which is a different object', 'Statement I alone settles it'),
    7: ('only the age, so the birth year is not fixed', 'only the current year', 'Together 2024 − 25 = 1999'),
    8: ('x + y = 10, which leaves two unknowns', 'only y = 4', 'Together x = 10 − 4 = 6'),
    9: ('only 3 sisters, which says nothing about boys',
        'that the only sister has 2 brothers, and those two boys are Anil and his brother, so Anil has 1 brother',
        'Statement II alone settles it'),
    10: ('side 7 cm, so the perimeter is 4 × 7 = 28 cm and the question is answered',
         'that the diagonals are equal, which every square has and which measures nothing',
         'Statement I alone settles it'),
    11: ('only A > B', 'only B > C', 'Together A > B > C, so A is the tallest'),
    12: ('only the maths mark', 'only the English mark', 'Together 60 + 70 = 130'),
    13: ('that n divides by 4, and every multiple of 4 is even, so the parity is settled',
         'that n > 10, which is true of odd and even numbers alike', 'Statement I alone settles it'),
    14: ('only the base day', 'only that 2024 has 366 days',
         'Together the 366 days push the day by 2, so 1 January 2025 is a Wednesday'),
    15: ('only the time taken', 'only the speed', 'Together 3 km/h for 20 minutes gives 1 km'),
    16: ('only the pages read', 'only that one-fourth was read, which needs the 50 pages to become a number',
         'Together 50 pages is one-fourth of the book, so the book holds 200 pages'),
    17: ('the sum of three numbers, so the average is 90 ÷ 3 = 30 and the question is answered',
         'only one of the numbers', 'Statement I alone settles it'),
    18: ('surface area 54 cm², so one face is 9 cm², the side is 3 cm and the volume is 27 cm³',
         'that each face is a square, which every cube already has', 'Statement I alone settles it'),
    19: ('38 runs from 5 fours and 3 sixes, but not the singles', 'only the 20 singles',
         'Together 38 + 20 = 58 runs'),
    20: ('Rs 40 a kilo, so 10 kg cost Rs 400 and the question is answered',
         'that rice comes in one-kilo packets, which carries no price', 'Statement I alone settles it'),
    21: ('only the age of P', 'only the age of Q', 'Together 30 > 25, so P is older'),
    22: ('n = 10, so the sum is 10 × 11 ÷ 2 = 55 and the question is answered',
         'that the numbers are consecutive, which the question already says', 'Statement I alone settles it'),
    23: ('the code of T, which says nothing about E', 'the code of E itself, which is exactly what is asked',
         'Statement II alone settles it'),
    24: ('only the number of sons', 'only the number of daughters', 'Together 3 + 2 = 5 children'),
    25: ('only a = 7', 'only a − b = 3', 'Together b = 4, so a + b = 11'),
    26: ('only the shadow', 'only the angle of elevation', 'Together tan 45° = 1 gives a height of 20 m'),
    27: ('that the three numbers have two digits, which orders nothing',
         'that 31 is the greatest of the three, which is the answer itself', 'Statement II alone settles it'),
    28: ('radius 7 cm, so the surface is 4π × 49 = 616 cm² and the question is answered',
         'that the sphere is solid, which carries no measurement', 'Statement I alone settles it'),
    29: ('only the ratio of the two ages', 'only the son\'s age', 'Together 3 × 12 = 36 years'),
    30: ('only the overs bowled', 'that he took 3 wickets, which is the answer itself',
         'Statement II alone settles it'),
    31: ('only two of the sides', 'only the third side', 'Together 5 + 7 + 8 = 20 cm'),
    32: ('only divisibility by 2', 'only divisibility by 3', 'Together 2 and 3 make 6, so n divides by 6'),
    33: ('12 km in 2 hours, which is 6 km/h downstream, but not the still-water speed',
         'only the speed of the stream', 'Together 6 − 2 = 4 km/h'),
    34: ('Rs 5 an orange, so Rs 100 buys 20 and the question is answered',
         'that oranges are sold by the dozen, which carries no price', 'Statement I alone settles it'),
    35: ('x = 9, so x² = 81 and the question is answered', 'only that x is a positive integer',
         'Statement I alone settles it'),
    36: ('only A > B', 'only C < B', 'Together A > B > C, so A scored the highest'),
    37: ('only the principal', 'only the rate', 'Together 1000 × (1.1² − 1) = Rs 210'),
    38: ('that both pairs of opposite sides are equal, which is a test for a parallelogram',
         'that the shape has four sides, which every quadrilateral has', 'Statement I alone settles it'),
    39: ('only the speed', 'only the time', 'Together 60 × 2 = 120 km'),
    40: ('an interior-angle sum of 720°, so (n − 2) × 180 = 720 and n = 6',
         'only that the polygon is convex, which counts nothing', 'Statement I alone settles it'),
    41: ('only the number of players', 'only the total age, which needs the count of 11 to become an average',
         'Together 264 ÷ 11 = 24 years'),
    42: ('only that x is odd and above 1, and 9 is odd but not prime',
         'that x has exactly two factors, which is the definition of a prime', 'Statement II alone settles it'),
    43: ('only the cost price', 'only the selling price', 'Together 600 − 500 = Rs 100'),
    44: ('6 sides, so the diagonals are 6 × 3 ÷ 2 = 9 and the question is answered',
         'only that the polygon is regular, which counts nothing', 'Statement I alone settles it'),
    45: ('that the angle is twice its complement, so 3x = 180 and x = 60°',
         'only that the angle is under 90°', 'Statement I alone settles it'),
    46: ('only the number of men', 'only the women and children',
         'Together 2000 + 1800 + 700 = 4500 people'),
    47: ('sides 6, 8 and 10, and 36 + 64 = 100, so the triangle is right-angled',
         'only that the two shorter sides differ, which says nothing about the angle', 'Statement I alone settles it'),
    48: ('only the length and the width', 'only the depth',
         'Together 2 × 1 × 1.5 = 3 m³, which is 3000 litres'),
    49: ('only the first innings', 'only the second innings', 'Together 250 + 300 = 550 runs'),
    50: ('x = 0.25, so 1/x = 4 and the question is answered',
         'only that x is positive, which fixes no value', 'Statement I alone settles it'),
    51: ('only the pass rate', 'only the number of students', 'Together 60% of 50 = 30 students'),
    52: ('only the sum', 'only one of the numbers', 'Together the other is 40, so the difference is 20'),
    53: ('only the time taken to pass the pole', 'only the speed', 'Together 20 × 10 = 200 m'),
    54: ('only the principal', 'only the rate and the time',
         'Together 2000 × 5 × 3 ÷ 100 = Rs 300'),
}

# row: (why I falls short or works, why II does, the step that settles it) — Assamese
NOTE_AS = {
    0: ('ই কেৱল ব্যৱধানহে দিয়ে, ৰবিৰ বয়স নিদিয়ে', 'ই কেৱল ভনীৰ বয়সহে দিয়ে', 'দুয়োটা যোগ কৰিলে 10 + 5 = 15 বছৰ'),
    1: ('অংকবোৰৰ যোগফল 9, যিটো 45, 54 আৰু 63 ৰ বাবেও সঁচা', 'দহকৰ অংক 4, এককৰ অংক অনিশ্চিত',
        'দুয়োটাৰ পৰা এককৰ অংক 5, সংখ্যাটো 45'),
    2: ("কেৱল ল'ৰাৰ সংখ্যা", 'কেৱল ছোৱালীৰ সংখ্যা', 'দুয়োটা লগে 20 + 15 = 35 জন'),
    3: ('3 ঘণ্টাত 240 কিমি, অৰ্থাৎ 80 কিমি প্ৰতি ঘণ্টা, যিয়ে অকলেই উত্তৰ দিয়ে',
        'ৰেলৰ দীঘ, যিটো গতিৰ লগত সম্পৰ্কহীন', 'কেৱল বিবৃতি I যথেষ্ট'),
    4: ('কেৱল x = 15', 'কেৱল y = 12', 'দুয়োটা লগে 15 > 12 সিদ্ধান্ত দিয়ে'),
    5: ('কেৱল দীঘ', 'কেৱল প্ৰস্থ', 'দুয়োটা লগে 10 × 5 = 50 বৰ্গ ছেমি'),
    6: ('5 টা কলম 100 টকা, অৰ্থাৎ এটা 20 টকা, যিয়ে অকলেই উত্তৰ দিয়ে', 'টোকাপদৰ দাম, যিটো আন বস্তু',
        'কেৱল বিবৃতি I যথেষ্ট'),
    7: ('কেৱল বয়স', 'কেৱল চলিত বৰ্ষ', 'দুয়োটা লগে 2024 − 25 = 1999'),
    8: ('x + y = 10, দুটা অজ্ঞাত ৰাশি', 'কেৱল y = 4', 'দুয়োটা লগে x = 6'),
    9: ("কেৱল 3 গৰাকী ভনী, ল'ৰাৰ কথা নাই",
        'একমাত্ৰ ভনীৰ 2 টা ভাই, তেওঁলোক অনিল আৰু তাৰ ভাই, গতিকে অনিলৰ 1 টা ভাই',
        'কেৱল বিবৃতি II যথেষ্ট'),
    10: ('বাহু 7 ছেমি, পৰিসীমা 4 × 7 = 28 ছেমি, যিয়ে অকলেই উত্তৰ দিয়ে',
         'কৰ্ণবোৰ সমান, যিটো প্ৰতিটো বৰ্গৰে সঁচা', 'কেৱল বিবৃতি I যথেষ্ট'),
    11: ('কেৱল A > B', 'কেৱল B > C', 'দুয়োটা লগে A > B > C, গতিকে A আটাইতকৈ ওখ'),
    12: ('কেৱল গণিতৰ নম্বৰ', 'কেৱল ইংৰাজীৰ নম্বৰ', 'দুয়োটা লগে 60 + 70 = 130'),
    13: ('n, 4 ৰে বিভাজ্য, আৰু 4 ৰ প্ৰতিটো গুণিতক যুগ্ম', 'n > 10, যিটো যুগ্ম আৰু অযুগ্ম দুয়োৰে বাবে সঁচা',
         'কেৱল বিবৃতি I যথেষ্ট'),
    14: ('কেৱল ভিত্তি বাৰ', 'কেৱল 2024 অধিবৰ্ষ',
         'দুয়োটা লগে 366 দিনে বাৰ দুটা আগবঢ়ায়, গতিকে বুধবাৰ'),
    15: ('কেৱল সময়', 'কেৱল গতি', 'দুয়োটা লগে ঘণ্টাত 3 কিমি বেগেৰে 20 মিনিটত 1 কিমি'),
    16: ('কেৱল পঢ়া পৃষ্ঠা', 'কেৱল চাৰিভাগৰ এভাগ, যিটো 50 পৃষ্ঠাৰ লগতহে সংখ্যা হয়',
         'দুয়োটা লগে 50 পৃষ্ঠা = এক-চতুৰ্থাংশ, গতিকে কিতাপত 200 পৃষ্ঠা'),
    17: ('তিনিটা সংখ্যাৰ যোগফল, গড় 90 ÷ 3 = 30, যিয়ে অকলেই উত্তৰ দিয়ে', 'কেৱল এটা সংখ্যা',
         'কেৱল বিবৃতি I যথেষ্ট'),
    18: ('পৃষ্ঠকালি 54, প্ৰতিটো পৃষ্ঠ 9, বাহু 3, আয়তন 27 ঘন ছেমি', 'প্ৰতিটো পৃষ্ঠ বৰ্গ, যিটো ঘনকৰ স্বভাৱ',
         'কেৱল বিবৃতি I যথেষ্ট'),
    19: ('5 টা চাৰি আৰু 3 টা ছয়ত 38 ৰান, একক নাই', 'কেৱল 20 একক ৰান', 'দুয়োটা লগে 58 ৰান'),
    20: ('কিলো 40 টকা, 10 কিলো 400 টকা, যিয়ে অকলেই উত্তৰ দিয়ে', 'চাউল 1 কিলোৰ পেকেটত, দাম নাই',
         'কেৱল বিবৃতি I যথেষ্ট'),
    21: ('কেৱল P ৰ বয়স', 'কেৱল Q ৰ বয়স', 'দুয়োটা লগে 30 > 25, P ডাঙৰ'),
    22: ('n = 10, যোগফল 55, যিয়ে অকলেই উত্তৰ দিয়ে', 'সংখ্যাবোৰ ক্ৰমিক, যিটো প্ৰশ্নই কৈছে',
         'কেৱল বিবৃতি I যথেষ্ট'),
    23: ("'T' ৰ কোড, E ৰ কথা নাই", "'E' ৰ কোড, যিটোৱেই প্ৰশ্ন", 'কেৱল বিবৃতি II যথেষ্ট'),
    24: ('কেৱল পুত্ৰৰ সংখ্যা', 'কেৱল কন্যাৰ সংখ্যা', 'দুয়োটা লগে 3 + 2 = 5'),
    25: ('কেৱল a = 7', 'কেৱল a − b = 3', 'দুয়োটা লগে b = 4, a + b = 11'),
    26: ('কেৱল ছাঁ', 'কেৱল উন্নতি কোণ', 'দুয়োটা লগে tan 45 = 1, উচ্চতা 20 মিটাৰ'),
    27: ('সংখ্যাবোৰ দু-অংকৰ, যিয়ে ক্ৰম নিদিয়ে', '31 আটাইতকৈ ডাঙৰ, যিটোৱেই উত্তৰ', 'কেৱল বিবৃতি II যথেষ্ট'),
    28: ('ব্যাসাৰ্ধ 7, পৃষ্ঠকালি 616 বৰ্গ ছেমি, যিয়ে অকলেই উত্তৰ দিয়ে', 'গোলক ঘন, জোখ নাই',
         'কেৱল বিবৃতি I যথেষ্ট'),
    29: ('কেৱল অনুপাত', 'কেৱল পুত্ৰৰ বয়স', 'দুয়োটা লগে 3 × 12 = 36 বছৰ'),
    30: ('কেৱল অভাৰ', '3 টা উইকেট, যিটোৱেই উত্তৰ', 'কেৱল বিবৃতি II যথেষ্ট'),
    31: ('কেৱল দুটা বাহু', 'কেৱল তৃতীয় বাহু', 'দুয়োটা লগে 5 + 7 + 8 = 20 ছেমি'),
    32: ('কেৱল 2 ৰে বিভাজ্যতা', 'কেৱল 3 ৰে বিভাজ্যতা', 'দুয়োটা লগে 6 ৰে বিভাজ্য হয়'),
    33: ('2 ঘণ্টাত 12 কিমি, সোঁতৰ দিশে 6 কিমি প্ৰতি ঘণ্টা, শান্ত পানীৰ গতি নহয়', 'কেৱল সোঁতৰ গতি',
         'দুয়োটা লগে 6 − 2 = 4 কিমি প্ৰতি ঘণ্টা'),
    34: ('এটা কমলা 5 টকা, 100 টকাত 20 টা, যিয়ে অকলেই উত্তৰ দিয়ে', 'কমলা ডজনত বিক্ৰী হয়, দাম নাই',
         'কেৱল বিবৃতি I যথেষ্ট'),
    35: ('x = 9, x² = 81, যিয়ে অকলেই উত্তৰ দিয়ে', 'কেৱল ধনাত্মক অখণ্ড সংখ্যা', 'কেৱল বিবৃতি I যথেষ্ট'),
    36: ('কেৱল A > B', 'কেৱল C < B', 'দুয়োটা লগে A > B > C, গতিকে A শীৰ্ষত'),
    37: ('কেৱল মূলধন', 'কেৱল সুতৰ হাৰ', 'দুয়োটা লগে 210 টকা'),
    38: ('বিপৰীত বাহুবোৰ সমান, যিটো সামান্তৰিকৰ পৰীক্ষা', 'চাৰিটা বাহু, যিটো প্ৰতিটো চতুৰ্ভুজৰে',
         'কেৱল বিবৃতি I যথেষ্ট'),
    39: ('কেৱল গতি', 'কেৱল সময়', 'দুয়োটা লগে 60 × 2 = 120 কিমি'),
    40: ('অন্তঃকোণৰ যোগফল 720, (n − 2) × 180 = 720, n = 6', 'কেৱল উত্তল, গণনা নাই', 'কেৱল বিবৃতি I যথেষ্ট'),
    41: ('কেৱল খেলুৱৈৰ সংখ্যা', 'কেৱল মুঠ বয়স, 11 জনৰ লগতহে গড় হয়', 'দুয়োটা লগে 264 ÷ 11 = 24 বছৰ'),
    42: ('1 তকৈ ডাঙৰ অযুগ্ম, 9 অযুগ্ম কিন্তু মৌলিক নহয়', 'ঠিক দুটা উৎপাদক, যিটো মৌলিকৰ সংজ্ঞা',
         'কেৱল বিবৃতি II যথেষ্ট'),
    43: ('কেৱল ক্ৰয় মূল্য', 'কেৱল বিক্ৰয় মূল্য', 'দুয়োটা লগে 600 − 500 = 100 টকা'),
    44: ('6 টা বাহু, কৰ্ণ 9, যিয়ে অকলেই উত্তৰ দিয়ে', 'কেৱল সুষম, গণনা নাই', 'কেৱল বিবৃতি I যথেষ্ট'),
    45: ('পূৰকৰ দুগুণ, 3x = 180, x = 60 ডিগ্ৰী', 'কেৱল 90 তকৈ সৰু', 'কেৱল বিবৃতি I যথেষ্ট'),
    46: ('কেৱল পুৰুষ', 'কেৱল মহিলা আৰু শিশু', 'দুয়োটা লগে 2000 + 1800 + 700 = 4500'),
    47: ('6, 8, 10 আৰু 36 + 64 = 100, সমকোণী', 'কেৱল সৰু বাহু অসমান', 'কেৱল বিবৃতি I যথেষ্ট'),
    48: ('কেৱল দীঘ আৰু বহল', 'কেৱল গভীৰতা', 'দুয়োটা লগে 3 ঘন মিটাৰ, অৰ্থাৎ 3000 লিটাৰ'),
    49: ('কেৱল প্ৰথম ইনিংছ', 'কেৱল দ্বিতীয় ইনিংছ', 'দুয়োটা লগে 250 + 300 = 550'),
    50: ('x = 0.25, 1/x = 4, যিয়ে অকলেই উত্তৰ দিয়ে', 'কেৱল ধনাত্মক, মান নাই', 'কেৱল বিবৃতি I যথেষ্ট'),
    51: ('কেৱল শতাংশ', 'কেৱল ছাত্ৰৰ সংখ্যা', "দুয়োটা লগে 50 ৰ 60% = 30 জন"),
    52: ('কেৱল যোগফল', 'কেৱল এটা সংখ্যা', 'দুয়োটা লগে আনটো 40, পাৰ্থক্য 20'),
    53: ('কেৱল খুঁটি পাৰ হোৱা সময়', 'কেৱল গতি', 'দুয়োটা লগে 20 × 10 = 200 মিটাৰ'),
    54: ('কেৱল মূলধন', 'কেৱল হাৰ আৰু সময়', 'দুয়োটা লগে 2000 × 5 × 3 ÷ 100 = 300 টকা'),
}

# The nine rows where both statements answered on their own, so statement II is replaced by a true but idle remark.
IDLE_II = {
    10: 'Its diagonals are equal.',
    18: 'Each of its faces is a square.',
    20: 'Rice is sold in one-kilo packets.',
    28: 'The sphere is a solid.',
    34: 'Oranges are sold by the dozen.',
    38: 'The shape has four sides.',
    40: 'The polygon is convex.',
    47: 'Its two shorter sides are unequal.',
    50: 'x is a positive number.',
}
AS_IDLE = {
    10: 'তাৰ কৰ্ণবোৰ সমান।', 18: 'তাৰ প্ৰতিটো পৃষ্ঠ বৰ্গাকৃতিৰ।', 20: 'চাউল 1 কিলোৰ পেকেটত বিক্ৰী হয়।',
    28: 'গোলকটো ঘন।', 34: 'কমলা ডজনত বিক্ৰী হয়।', 38: 'চতুৰ্ভুজটোৰ চাৰিটা বাহু আছে।',
    40: 'বহুভুজটো উত্তল।', 47: 'তাৰ দুটা সৰু বাহু অসমান।', 50: 'x ধনাত্মক সংখ্যা।',
}

KEY_FIX = {16: 'BOTH', 41: 'BOTH', 23: 'II'}
STEM_FIX = {
    23: ('What is the code for the letter E?', 'The letter T is coded as 20.', 'The letter E is coded as 5.'),
    27: ('Which is the largest of the three numbers?', 'All three numbers have two digits.',
         '31 is the greatest of the three.'),
}


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        stem = q['q']['en']
        if i in STEM_FIX:
            question, s1, s2 = STEM_FIX[i]
        else:
            question = re.search(r'Question: (.*?) Statement I:', stem).group(1)
            s1 = re.search(r'Statement I: (.*?) Statement II:', stem).group(1)
            s2 = re.search(r'Statement II: (.*?) Which statement', stem).group(1)
        if i in IDLE_II:
            s2 = IDLE_II[i]
        q_as, s1_as, s2_as = AS_STEM[i]
        q['q'] = {
            'en': f'Question: {question} Statement I: {s1} Statement II: {s2} '
                  f'Which statement is sufficient to answer the question?',
            'as': f'প্ৰশ্ন: {q_as} বিবৃতি I: {s1_as} বিবৃতি II: {s2_as} '
                  f'প্ৰশ্নটোৰ উত্তৰ দিবলৈ কোনটো বিবৃতি যথেষ্ট?',
        }

        label_key = KEY_FIX.get(i)
        if label_key:
            want = LABEL[label_key]
            q['correct'] = next(j for j, o in enumerate(q['options']) if o['en'] == want)

        i_en, ii_en, concl_en = NOTE_EN[i]
        i_as, ii_as, concl_as = NOTE_AS[i]
        label_en = q['options'][q['correct']]['en']
        label_as = q['options'][q['correct']]['as']
        q['explanation'] = {
            'en': (f'Statement I says: {s1} It gives us {i_en}. Statement II says: {s2} It gives us {ii_en}. '
                   f'{concl_en}. So the row is answered by: {label_en}.'),
            'as': (f'বিবৃতি I য়ে কয় যে {s1_as.rstrip("।")}, অৰ্থাৎ {i_as}। বিবৃতি II য়ে কয় যে '
                   f'{s2_as.rstrip("।")}, অৰ্থাৎ {ii_as}। {concl_as}। গতিকে শুদ্ধ উত্তৰ: {label_as}।'),
        }

    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
