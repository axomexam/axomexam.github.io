"""Reasoning for rows 0-24 of batch 1257, average."""

ROWS = {}

ROWS[0] = (
    'Add the three numbers and divide by three: 30 ÷ 3 = 10.',
    'তিনিটা সংখ্যা যোগ কৰি তিনিৰে ভাগ: 30 ÷ 3 = 10।',
    {'15': ('it picks the largest number of the set',
            'ই সেটৰ ডাঙৰ সংখ্যাটো বাছে'),
     '12': ('it adds 5, 10 and 15 as 36',
            'ই 5, 10 আৰু 15 ৰ যোগফল 36 ধৰে'),
     '30': ('it gives the total and forgets to divide',
            'ই মুঠটো দি ভাগ কৰিব পাহৰে')},
    'Check: 5 + 10 + 15 = 30, and 30/3 = 10.', 'পৰীক্ষা: 30 ÷ 3 = 10।')

ROWS[1] = (
    'The average of the first n natural numbers is (n + 1)/2, so (20 + 1)/2 = 10.5.',
    'প্ৰথম n স্বাভাৱিক সংখ্যাৰ গড় (n + 1)/2 = 21/2 = 10.5।',
    {'11': ('it rounds 10.5 up',
            'ই 10.5 ক ওপৰলৈ ঘূৰায়'),
     '10': ('it drops the half',
            'ই আধাখিনি পেলায়'),
     '12': ('it takes (20 + 4)/2',
            'ই (20 + 4)/2 লয়')},
    'Check: 210/20 = 10.5.', 'পৰীক্ষা: 210 ÷ 20 = 10.5।')

ROWS[2] = (
    'The sum of the squares of the first n numbers is n(n + 1)(2n + 1)/6 = 385 for n = 10, so the average is 38.5.',
    'প্ৰথম 10 সংখ্যাৰ বৰ্গৰ যোগফল 385, গড় 38.5।',
    {'35': ('it takes the average of the numbers themselves, not their squares',
            'ই বৰ্গ নলৈ সংখ্যাবোৰৰ গড় লয়'),
     '40': ('it rounds 38.5 up',
            'ই 38.5 ক ওপৰলৈ ঘূৰায়'),
     '42': ('it takes 385/9',
            'ই 385 ক 9 ৰে ভাগ কৰে')},
    'Check: 385/10 = 38.5.', 'পৰীক্ষা: 385 ÷ 10 = 38.5।')

ROWS[3] = (
    'The sum of the cubes of the first n numbers is the square of their sum: 55² = 3025, so the average is 302.5.',
    'প্ৰথম 10 সংখ্যাৰ ঘনৰ যোগফল (55)² = 3025, গড় 302.5।',
    {'300': ('it rounds 302.5 down',
             'ই 302.5 ক তললৈ ঘূৰায়'),
     '305': ('it takes the sum as 3050',
             'ই যোগফল 3050 ধৰে'),
     '275': ('it takes 3025/11',
             'ই 3025 ক 11 ৰে ভাগ কৰে')},
    'Check: 3025/10 = 302.5.', 'পৰীক্ষা: 3025 ÷ 10 = 302.5।')

ROWS[4] = (
    'The ten multiples run 3 to 30, and the average of an evenly spaced list is (first + last)/2 = 33/2 = 16.5.',
    'দহটা গুণিতক 3 ৰ পৰা 30, গড় (3 + 30)/2 = 16.5।',
    {'15': ('it takes the middle multiple as 15',
            'ই মাজৰ গুণিতক 15 ধৰে'),
     '18': ('it takes (3 + 33)/2',
            'ই (3 + 33)/2 লয়'),
     '16': ('it drops the half',
            'ই আধাখিনি পেলায়')},
    'Check: 165/10 = 16.5.', 'পৰীক্ষা: 165 ÷ 10 = 16.5।')

ROWS[5] = (
    'The ten multiples run 5 to 50, so the average is (5 + 50)/2 = 27.5.',
    'দহটা গুণিতক 5 ৰ পৰা 50, গড় (5 + 50)/2 = 27.5।',
    {'25': ('it takes the middle multiple as 25',
            'ই মাজৰ গুণিতক 25 ধৰে'),
     '30': ('it rounds 27.5 up',
            'ই 27.5 ক ওপৰলৈ ঘূৰায়'),
     '26': ('it drops the half',
            'ই আধাখিনি পেলায়')},
    'Check: 275/10 = 27.5.', 'পৰীক্ষা: 275 ÷ 10 = 27.5।')

ROWS[6] = (
    'For consecutive numbers the average is the middle term, so the seven numbers run 17 to 23 and the largest is 23.',
    'ক্ৰমিক সংখ্যাৰ গড় মাজৰ পদ = 20, সাতটা সংখ্যা 17 ৰ পৰা 23, ডাঙৰ 23।',
    {'24': ('it adds 4 to the average instead of 3',
            'ই গড়ত 3 ৰ সলনি 4 যোগ কৰে'),
     '22': ('it takes the average as the second largest',
            'ই গড়ক দ্বিতীয় ডাঙৰ ধৰে'),
     '26': ('it adds 6 to the average',
            'ই গড়ত 6 যোগ কৰে')},
    'Check: 17 + 18 + 19 + 20 + 21 + 22 + 23 = 140, and 140/7 = 20.',
    'পৰীক্ষা: 140 ÷ 7 = 20।')

ROWS[7] = (
    'Five consecutive even numbers average to their middle term 30, so they run 26 to 34 and the largest is 34.',
    'পাঁচটা ক্ৰমিক যুগ্ম সংখ্যাৰ মাজৰ পদ 30, সংখ্যা 26 ৰ পৰা 34, ডাঙৰ 34।',
    {'32': ('it adds 2 to the average only',
            'ই গড়ত মাথোঁ 2 যোগ কৰে'),
     '36': ('it adds 6 to the average',
            'ই গড়ত 6 যোগ কৰে'),
     '38': ('it adds 8 to the average',
            'ই গড়ত 8 যোগ কৰে')},
    'Check: 26 + 28 + 30 + 32 + 34 = 150, and 150/5 = 30.',
    'পৰীক্ষা: 150 ÷ 5 = 30।')

ROWS[8] = (
    'Six consecutive numbers average to the mean of the middle pair, so the list is 23 to 28 and the largest is 28.',
    'ছয়টা ক্ৰমিক সংখ্যাৰ গড় 25.5, সংখ্যা 23 ৰ পৰা 28, ডাঙৰ 28।',
    {'27': ('it drops the half and stops at 27',
            'ই আধাখিনি পেলাই 27 ত ৰয়'),
     '29': ('it adds 3.5 to the average',
            'ই গড়ত 3.5 যোগ কৰে'),
     '30': ('it adds 4.5 to the average',
            'ই গড়ত 4.5 যোগ কৰে')},
    'Check: 23 + 24 + 25 + 26 + 27 + 28 = 153, and 153/6 = 25.5.',
    'পৰীক্ষা: 153 ÷ 6 = 25.5।')

ROWS[9] = (
    'Adding the same number to every item adds that number to the average, so 25 + 3 = 28.',
    'প্ৰতিটো সংখ্যাত 3 যোগ কৰিলে গড়তো 3 যোগ হয়: 28।',
    {'25': ('it leaves the average unchanged',
            'ই গড় অটুট ৰাখে'),
     '30': ('it adds 5 to the average',
            'ই গড়ত 5 যোগ কৰে'),
     '27': ('it adds 2 to the average',
            'ই গড়ত 2 যোগ কৰে')},
    'Check: the old total 250 becomes 280, and 280/10 = 28.',
    'পৰীক্ষা: পুৰণি যোগফল 250, নতুন 280, 280 ÷ 10 = 28।')

ROWS[10] = (
    'Multiplying every item by 4 multiplies the average by 4, so 15 × 4 = 60.',
    'প্ৰতিটো সংখ্যা 4 ৰে পূৰণ কৰিলে গড়ও 4 ৰে পূৰণ হয়: 60।',
    {'19': ('it adds 4 to the average',
            'ই গড়ত 4 যোগ কৰে'),
     '48': ('it multiplies by 3.2',
            'ই 3.2 ৰে পূৰণ কৰে'),
     '56': ('it multiplies by 3.73',
            'ই 3.73 ৰে পূৰণ কৰে')},
    'Check: 180/12 = 15 before, and 720/12 = 60 after.',
    'পৰীক্ষা: আগে 180 ÷ 12 = 15, পিছত 720 ÷ 12 = 60।')

ROWS[11] = (
    'The 30 students hold 30 × 15 = 450 years and the 31 people hold 31 × 16 = 496, so the teacher is 46 years old.',
    '30 ছাত্ৰৰ মুঠ 450, 31 জনৰ মুঠ 496, গতিকে শিক্ষকৰ বয়স 46।',
    {'56 years': ('it takes 31 × 16 − 30 × 15 as 56 by a slip of 10',
                  'ই গণনাত 10 ৰ ভুল কৰি 56 পায়'),
     '50 years': ('it takes the new total as 500',
                  'ই নতুন মুঠ 500 ধৰে'),
     '60 years': ('it takes 31 × 16 as 510',
                  'ই 31 × 16 ক 510 ধৰে')},
    'Check: 450 + 46 = 496, and 496/31 = 16.', 'পৰীক্ষা: 496 ÷ 31 = 16।')

ROWS[12] = (
    'The 11 results hold 660, the first six 348 and the last six 378; the 6th is counted twice, so it is 348 + 378 − 660 = 66.',
    'মুঠ 660, প্ৰথম ছয় 348, শেষ ছয় 378, ষষ্ঠটো দুবাৰ গণা, গতিকে 66।',
    {'60': ('it takes the whole average as the answer',
            'ই গোটেই গড়টোৱেই উত্তৰ দিয়ে'),
     '64': ('it adds 58 + 63 and subtracts 57',
            'ই 58 + 63 কৰি 57 বিয়োগ কৰে'),
     '62': ('it takes 348 + 374 − 660',
            'ই 348 + 374 − 660 কৰে')},
    'Check: 348 + 378 = 726, and 726 − 660 = 66.', 'পৰীক্ষা: 726 − 660 = 66।')

ROWS[13] = (
    'An increase of 2.5 kg over 8 persons means 20 kg more in all, so the new person weighs 65 + 20 = 85 kg.',
    'আঠ জনত 2.5 কেজি বৃদ্ধি = মুঠ 20 কেজি, নতুন মানুহ 65 + 20 = 85 কেজি।',
    {'80 kg': ('it adds 2.5 × 6 to the 65',
               'ই 65 ত 2.5 × 6 যোগ কৰে'),
     '82.5 kg': ('it adds only 2.5 to the 65',
                 'ই 65 ত মাথোঁ 2.5 যোগ কৰে'),
     '90 kg': ('it adds 25 to the 65',
               'ই 65 ত 25 যোগ কৰে')},
    'Check: the old total was 8 × 65 = 520 and the new total is 8 × 67.5 = 540, so 540 − 455 = 85 kg.',
    'পৰীক্ষা: পুৰণি মুঠ 520, নতুন মুঠ 540, গতিকে 540 − 455 = 85 কেজি।')

ROWS[14] = (
    'He had 12 × 30 = 360 runs; add 56 for 416 in 13 innings, so the average is 32.',
    '12 ইনিংছত 360, 13 ইনিংছত 416, গড় 32।',
    {'31': ('it adds the 56 as 43',
            'ই 56 ক 43 ধৰে'),
     '33': ('it divides 429 by 13',
            'ই 429 ক 13 ৰে ভাগ কৰে'),
     '30': ('it leaves the average unchanged',
            'ই গড় অটুট ৰাখে')},
    'Check: 416/13 = 32.', 'পৰীক্ষা: 416 ÷ 13 = 32।')

ROWS[15] = (
    'He had 16 × 24 = 384 runs; with 92 more that is 476 in 17 innings, so the average is 28.',
    '16 ইনিংছত 384, 17 ইনিংছত 476, গড় 28।',
    {'27': ('it divides 459 by 17',
            'ই 459 ক 17 ৰে ভাগ কৰে'),
     '29': ('it divides 493 by 17',
            'ই 493 ক 17 ৰে ভাগ কৰে'),
     '30': ('it rounds 28 up',
            'ই 28 ক ওপৰলৈ ঘূৰায়')},
    'Check: 476/17 = 28.', 'পৰীক্ষা: 476 ÷ 17 = 28।')

ROWS[16] = (
    'If all twenty numbers were above zero the average could not be zero, so at most nineteen can be positive and one must be zero or negative.',
    'সবোৱেই শূন্যতকৈ ডাঙৰ হ\'লে গড় শূন্য নহয়, গতিকে বেছি বেছি 19 টা ধনাত্মক হ\'ব পাৰে।',
    {'20': ('it ignores that the average is zero',
            'ই গড় শূন্য বুলি পাহৰে'),
     '10': ('it takes half the numbers',
            'ই আধা সংখ্যা লয়'),
     '18': ('it leaves two numbers out',
            'ই দুটা সংখ্যা বাদ দিয়ে')},
    'Check: nineteen positives with one negative of the same total give a mean of zero.',
    'পৰীক্ষা: 19 টা ধনাত্মক আৰু এটা ঋণাত্মকে গড় শূন্য কৰে।')

ROWS[17] = (
    'The five numbers total 135 and the remaining four total 100, so the excluded number is 35.',
    'পাঁচটাৰ মুঠ 135, বাকী চাৰিটাৰ 100, গতিকে বাদ পৰা সংখ্যা 35।',
    {'30': ('it subtracts 5 × 27 − 4 × 26',
            'ই 135 − 104 কৰে'),
     '32': ('it takes the four numbers as 103',
            'ই চাৰিটাৰ মুঠ 103 ধৰে'),
     '25': ('it takes the new average as the answer',
            'ই নতুন গড়টোৱেই উত্তৰ দিয়ে')},
    'Check: 135 − 100 = 35.', 'পৰীক্ষা: 135 − 100 = 35।')

ROWS[18] = (
    'The nine numbers total 360 and the remaining eight total 304, so the removed number is 56.',
    'নটৰ মুঠ 360, আঠটাৰ 304, গতিকে আঁতৰোৱা সংখ্যা 56।',
    {'52': ('it takes the eight numbers as 308',
            'ই আঠটাৰ মুঠ 308 ধৰে'),
     '60': ('it subtracts 360 − 300',
            'ই 360 − 300 কৰে'),
     '48': ('it takes the eight numbers as 312',
            'ই আঠটাৰ মুঠ 312 ধৰে')},
    'Check: 360 − 304 = 56.', 'পৰীক্ষা: 360 − 304 = 56।')

ROWS[19] = (
    'The 25 observations hold 900, the first 13 hold 416 and the last 13 hold 520; the 13th is counted twice, so it is 936 − 900 = 36.',
    'মুঠ 900, প্ৰথম 13 = 416, শেষ 13 = 520, 13 তম = 936 − 900 = 36।',
    {'34': ('it subtracts 900 from 934',
            'ই 934 ৰ পৰা 900 বিয়োগ কৰে'),
     '38': ('it subtracts 900 from 938',
            'ই 938 ৰ পৰা 900 বিয়োগ কৰে'),
     '40': ('it takes the average of the last 13 as the answer',
            'ই শেষ 13 ৰ গড়টোৱেই উত্তৰ দিয়ে')},
    'Check: 416 + 520 − 900 = 36.', 'পৰীক্ষা: 416 + 520 − 900 = 36।')

ROWS[20] = (
    'The family totals 6 × 22 = 132 years; without the child it is 125 over 5 people, so the average is 25 years.',
    'পৰিয়ালৰ মুঠ 132, সন্তান বাদ দিলে 125 আৰু 5 জন, গড় 25 বছৰ।',
    {'24 years': ('it divides 120 by 5',
                  'ই 120 ক 5 ৰে ভাগ কৰে'),
     '26 years': ('it divides 130 by 5',
                  'ই 130 ক 5 ৰে ভাগ কৰে'),
     '23 years': ('it subtracts 7 from 30',
                  'ই 30 ৰ পৰা 7 বিয়োগ কৰে')},
    'Check: 125/5 = 25.', 'পৰীক্ষা: 125 ÷ 5 = 25।')

ROWS[21] = (
    'The odd numbers 1 to 39 are twenty terms, so the average is (1 + 39)/2 = 20.',
    '1 ৰ পৰা 39 লৈ বিশটা অযুগ্ম সংখ্যা, গড় (1 + 39)/2 = 20।',
    {'19': ('it takes the last odd number below 39',
            'ই 39 ৰ তলৰ অযুগ্ম সংখ্যা লয়'),
     '21': ('it takes (1 + 41)/2',
            'ই (1 + 41)/2 লয়'),
     '39': ('it takes the last term',
            'ই শেষ পদটো লয়')},
    'Check: 400/20 = 20.', 'পৰীক্ষা: 400 ÷ 20 = 20।')

ROWS[22] = (
    'The three numbers total 60 and the two given add to 40, so the third is 20.',
    'তিনিটাৰ মুঠ 60, দিয়া দুটাৰ যোগফল 40, গতিকে তৃতীয়টো 20।',
    {'18': ('it takes the total as 58',
            'ই মুঠ 58 ধৰে'),
     '22': ('it takes the total as 62',
            'ই মুঠ 62 ধৰে'),
     '24': ('it takes the total as 64',
            'ই মুঠ 64 ধৰে')},
    'Check: 15 + 25 + 20 = 60, and 60/3 = 20.', 'পৰীক্ষা: 60 ÷ 3 = 20।')

ROWS[23] = (
    'The seven numbers total 315, the first three 126 and the last three 144, so the fourth is 315 − 270 = 45.',
    'সাতটাৰ মুঠ 315, প্ৰথম তিনিটা 126, শেষ তিনিটা 144, চতুৰ্থটো 45।',
    {'42': ('it takes the average of the first three',
            'ই প্ৰথম তিনিৰ গড় লয়'),
     '48': ('it takes the average of the last three',
            'ই শেষ তিনিৰ গড় লয়'),
     '50': ('it subtracts 265 from 315',
            'ই 315 ৰ পৰা 265 বিয়োগ কৰে')},
    'Check: 315 − 270 = 45.', 'পৰীক্ষা: 315 − 270 = 45।')

ROWS[24] = (
    'The fifteen numbers total 300, the first eight 144 and the last eight 176; the 8th is counted twice, so it is 320 − 300 = 20.',
    'মুঠ 300, প্ৰথম আঠ 144, শেষ আঠ 176, অষ্টমটো 320 − 300 = 20।',
    {'18': ('it takes the average of the first eight',
            'ই প্ৰথম আঠৰ গড় লয়'),
     '22': ('it takes the average of the last eight',
            'ই শেষ আঠৰ গড় লয়'),
     '24': ('it subtracts 296 from 320',
            'ই 320 ৰ পৰা 296 বিয়োগ কৰে')},
    'Check: 144 + 176 − 300 = 20.', 'পৰীক্ষা: 144 + 176 − 300 = 20।')
