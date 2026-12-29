"""Reasoning for rows 50-74 of batch 1257, average."""

ROWS = {}

ROWS[50] = (
    'The factors of 28 are 1, 2, 4, 7, 14 and 28; they total 56 over six, so the average is 9.33.',
    '28 ৰ উৎপাদক 1, 2, 4, 7, 14, 28; মুঠ 56, ছয়টাৰ গড় 9.33।',
    {'7': ('it takes the middle factor',
           'ই মাজৰ উৎপাদকটো লয়'),
     '9': ('it rounds 9.33 down',
           'ই 9.33 তললৈ ঘূৰায়'),
     '10': ('it divides 60 by 6',
            'ই 60 ক 6 ৰে ভাগ কৰে')},
    'Check: 56/6 = 9.33.', 'পৰীক্ষা: 56 ÷ 6 = 9.33।')

ROWS[51] = (
    'The two-digit multiples of 9 run 18 to 99, ten terms, so the average is (18 + 99)/2 = 58.5.',
    '9 ৰ দুটা অংকৰ গুণিতক 18 ৰ পৰা 99, দহটা, গড় 58.5।',
    {'54': ('it takes (9 + 99)/2',
            'ই (9 + 99)/2 লয়'),
     '63': ('it takes the middle term as 63',
            'ই মাজৰ পদ 63 ধৰে'),
     '55.5': ('it takes (12 + 99)/2',
              'ই (12 + 99)/2 লয়')},
    'Check: 585/10 = 58.5.', 'পৰীক্ষা: 585 ÷ 10 = 58.5।')

ROWS[52] = (
    'The weighted average is (40 × 60 + 60 × 70)/100 = (2400 + 4200)/100 = 66.',
    'ভাৰযুক্ত গড় (2400 + 4200) ÷ 100 = 66।',
    {'65': ('it takes the plain mean of 60 and 70',
            'ই 60 আৰু 70 ৰ সাধাৰণ গড় লয়'),
     '67': ('it takes the total as 6,700',
            'ই মুঠ 6,700 ধৰে'),
     '64': ('it takes the total as 6,400',
            'ই মুঠ 6,400 ধৰে')},
    'Check: 6600/100 = 66.', 'পৰীক্ষা: 6600 ÷ 100 = 66।')

ROWS[53] = (
    'With m men, 27m + 22(100 − m) = 2500 gives 5m = 300, so there are 60 men.',
    'm পুৰুষ ধৰা: 27m + 22(100 − m) = 2500 → 5m = 300 → m = 60।',
    {'50': ('it takes the average as the plain mean of 27 and 22',
            'ই 27 আৰু 22 ৰ সাধাৰণ গড় লয়'),
     '40': ('it solves 5m = 200',
            'ই 5m = 200 সমাধান কৰে'),
     '70': ('it solves 5m = 350',
            'ই 5m = 350 সমাধান কৰে')},
    'Check: 60 × 27 + 40 × 22 = 2500, and 2500/100 = 25.',
    'পৰীক্ষা: 60 × 27 + 40 × 22 = 2500।')

ROWS[54] = (
    'He had 8 × 42 = 336 runs; four innings of 60 add 240 for 576 in 12 innings, so the average is 48.',
    '8 ইনিংছত 336, চাৰি ইনিংছত 240 যোগে 576, 12 ইনিংছৰ গড় 48।',
    {'46': ('it adds 216 instead of 240',
            'ই 240 ৰ সলনি 216 যোগ কৰে'),
     '50': ('it divides 600 by 12',
            'ই 600 ক 12 ৰে ভাগ কৰে'),
     '45': ('it adds the 60 to the average once',
            'ই 60 ক গড়ত এবাৰ যোগ কৰে')},
    'Check: 576/12 = 48.', 'পৰীক্ষা: 576 ÷ 12 = 48।')

ROWS[55] = (
    'The twelve numbers total 180 and the first six 72, so the last six hold 108 and their average is 18.',
    'মুঠ 180, প্ৰথম ছয় 72, শেষ ছয়ত 108, গড় 18।',
    {'16': ('it divides 96 by 6',
            'ই 96 ক 6 ৰে ভাগ কৰে'),
     '20': ('it divides 120 by 6',
            'ই 120 ক 6 ৰে ভাগ কৰে'),
     '17': ('it divides 102 by 6',
            'ই 102 ক 6 ৰে ভাগ কৰে')},
    'Check: 108/6 = 18.', 'পৰীক্ষা: 108 ÷ 6 = 18।')

ROWS[56] = (
    'The eight men gain 8 × 3 = 24 years in all, so the two newcomers hold 24 + 54 = 78 years together, an average of 39 years.',
    'আঠ জনত 24 বছৰ বৃদ্ধি, নতুন দুজনৰ মুঠ 78, গড় 39 বছৰ।',
    {'36 years': ('it adds 18 to the 54',
                  'ই 54 ত 18 যোগ কৰে'),
     '42 years': ('it adds 30 to the 54',
                  'ই 54 ত 30 যোগ কৰে'),
     '33 years': ('it adds 12 to the 54',
                  'ই 54 ত 12 যোগ কৰে')},
    'Check: 78/2 = 39 years.', 'পৰীক্ষা: 78 ÷ 2 = 39 বছৰ।')

ROWS[57] = (
    'The five numbers total 90 and the remaining four 64, so the excluded number is 26.',
    'পাঁচটাৰ মুঠ 90, বাকী চাৰিটাৰ 64, বাদ পৰা সংখ্যা 26।',
    {'24': ('it subtracts 90 − 66',
            'ই 90 − 66 কৰে'),
     '28': ('it subtracts 90 − 62',
            'ই 90 − 62 কৰে'),
     '22': ('it subtracts 90 − 68',
            'ই 90 − 68 কৰে')},
    'Check: 90 − 64 = 26.', 'পৰীক্ষা: 90 − 64 = 26।')

ROWS[58] = (
    'Six observations hold 150; for seven to average 25 they must hold 175, so the seventh is 25.',
    'ছয়টাৰ মুঠ 150, সাতটাৰ 175 হ\'ব লাগে, গতিকে সপ্তমটো 25।',
    {'30': ('it adds the average to the total twice',
            'ই গড় দুবাৰ যোগ কৰে'),
     '20': ('it takes the total as 170',
            'ই মুঠ 170 ধৰে'),
     '35': ('it takes the total as 185',
            'ই মুঠ 185 ধৰে')},
    'Check: 150 + 25 = 175, and 175/7 = 25.', 'পৰীক্ষা: 175 ÷ 7 = 25।')

ROWS[59] = (
    'A 30-day month starting on Sunday has five Sundays and twenty-five other days: (5 × 510 + 25 × 240)/30 = 8550/30 = 285.',
    'ৰবিবাৰে আৰম্ভ হোৱা 30 দিনৰ মাহত 5 টা ৰবিবাৰ, 25 টা অন্য দিন: 8550 ÷ 30 = 285।',
    {'270': ('it takes four Sundays',
             'ই চাৰিটা ৰবিবাৰ ধৰে'),
     '300': ('it takes the plain mean of 510 and 240',
             'ই 510 আৰু 240 ৰ সাধাৰণ গড় লয়'),
     '250': ('it takes six Sundays',
             'ই ছয়টা ৰবিবাৰ ধৰে')},
    'Check: 2550 + 6000 = 8550, and 8550/30 = 285.', 'পৰীক্ষা: 8550 ÷ 30 = 285।')

ROWS[60] = (
    'The nine numbers total 180 and the first five 110, so the last four hold 70 and their average is 17.5.',
    'মুঠ 180, প্ৰথম পাঁচ 110, শেষ চাৰিত 70, গড় 17.5।',
    {'17': ('it drops the half',
            'ই আধাখিনি পেলায়'),
     '18': ('it divides 72 by 4',
            'ই 72 ক 4 ৰে ভাগ কৰে'),
     '16.5': ('it divides 66 by 4',
              'ই 66 ক 4 ৰে ভাগ কৰে')},
    'Check: 70/4 = 17.5.', 'পৰীক্ষা: 70 ÷ 4 = 17.5।')

ROWS[61] = (
    'Put the three fractions over six: 4/6 + 5/6 + 3/6 = 12/6 = 2, and the average is 2 ÷ 3 = 2/3.',
    'তিনিওটা 6 ৰ ওপৰত: 12/6 = 2, গড় 2 ÷ 3 = 2/3।',
    {'3/4': ('it divides 9/4 by 3',
             'ই 9/4 ক 3 ৰে ভাগ কৰে'),
     '5/6': ('it takes the middle fraction',
             'ই মাজৰ ভগ্নাংশটো লয়'),
     '1/2': ('it takes 3/6',
             'ই 3/6 লয়')},
    'Check: 2/3 × 3 = 2.', 'পৰীক্ষা: 2/3 × 3 = 2।')

ROWS[62] = (
    'The three numbers total 14.4, so the average is 14.4 ÷ 3 = 4.8.',
    'তিনিটাৰ মুঠ 14.4, গড় 4.8।',
    {'4.6': ('it divides 13.8 by 3',
             'ই 13.8 ক 3 ৰে ভাগ কৰে'),
     '5.0': ('it divides 15.0 by 3',
             'ই 15.0 ক 3 ৰে ভাগ কৰে'),
     '4.4': ('it divides 13.2 by 3',
             'ই 13.2 ক 3 ৰে ভাগ কৰে')},
    'Check: 4.8 × 3 = 14.4.', 'পৰীক্ষা: 4.8 × 3 = 14.4।')

ROWS[63] = (
    'The first n natural numbers average (n + 1)/2, so (100 + 1)/2 = 50.5.',
    'প্ৰথম n স্বাভাৱিক সংখ্যাৰ গড় (n + 1)/2 = 101/2 = 50.5।',
    {'50': ('it drops the half',
            'ই আধাখিনি পেলায়'),
     '51': ('it rounds 50.5 up',
            'ই 50.5 ওপৰলৈ ঘূৰায়'),
     '49.5': ('it takes (100 − 1)/2',
              'ই (100 − 1)/2 লয়')},
    'Check: 5050/100 = 50.5.', 'পৰীক্ষা: 5050 ÷ 100 = 50.5।')

ROWS[64] = (
    'The even numbers 2 to 100 are fifty terms, so the average is (2 + 100)/2 = 51.',
    '2 ৰ পৰা 100 লৈ পঞ্চাশটা যুগ্ম সংখ্যা, গড় (2 + 100)/2 = 51।',
    {'50': ('it takes (1 + 99)/2',
            'ই (1 + 99)/2 লয়'),
     '52': ('it takes (4 + 100)/2',
            'ই (4 + 100)/2 লয়'),
     '49': ('it takes (0 + 98)/2',
            'ই (0 + 98)/2 লয়')},
    'Check: 2550/50 = 51.', 'পৰীক্ষা: 2550 ÷ 50 = 51।')

ROWS[65] = (
    'The eleven players hold 330 runs; adding the captain\'s 90 gives 420 over twelve, an average of 35.',
    'এঘাৰজনৰ মুঠ 330, অধিনায়কৰ 90 যোগে 420, বাৰ জনৰ গড় 35।',
    {'34': ('it divides 408 by 12',
            'ই 408 ক 12 ৰে ভাগ কৰে'),
     '36': ('it divides 432 by 12',
            'ই 432 ক 12 ৰে ভাগ কৰে'),
     '33': ('it adds 66 instead of 90',
            'ই 90 ৰ সলনি 66 যোগ কৰে')},
    'Check: 420/12 = 35.', 'পৰীক্ষা: 420 ÷ 12 = 35।')

ROWS[66] = (
    'The two families earn 4 × 2500 + 6 × 3000 = 28000 over ten members, so the average is ₹2,800.',
    'দুয়ো পৰিয়ালৰ আয় 28000, দহ জনৰ গড় ₹2,800।',
    {'₹2,750': ('it takes the plain mean of 2,500 and 3,000',
                'ই 2,500 আৰু 3,000 ৰ সাধাৰণ গড় লয়'),
     '₹2,900': ('it takes the total as 29,000',
                'ই মুঠ 29,000 ধৰে'),
     '₹2,700': ('it takes the total as 27,000',
                'ই মুঠ 27,000 ধৰে')},
    'Check: 28000/10 = ₹2,800.', 'পৰীক্ষা: 28000 ÷ 10 = ₹2,800।')

ROWS[67] = (
    'The class weighed 30 × 30 = 900 kg and now weighs 29 × 29.8 = 864.2 kg, so the student who left weighs 35.8 kg.',
    'আগে 900 কেজি, এতিয়া 864.2 কেজি, গতিকে যোৱা ছাত্ৰৰ ওজন 35.8 কেজি।',
    {'34 kg': ('it subtracts 866 from 900',
               'ই 900 ৰ পৰা 866 বিয়োগ কৰে'),
     '36 kg': ('it subtracts 864 from 900',
               'ই 900 ৰ পৰা 864 বিয়োগ কৰে'),
     '35 kg': ('it takes 30 − 29.8 as a whole kilogram',
               'ই 30 − 29.8 ক এক কেজি ধৰে')},
    'Check: 864.2 + 35.8 = 900.', 'পৰীক্ষা: 864.2 + 35.8 = 900।')

ROWS[68] = (
    'The wrong total was 360; replacing 4 by 40 adds 36, so the correct average is 396/9 = 44.',
    'ভুল মুঠ 360, 4 ৰ সলনি 40 দিলে 36 বাঢ়ে, শুদ্ধ গড় 44।',
    {'42': ('it adds 18 to the total',
            'ই মুঠত 18 যোগ কৰে'),
     '46': ('it adds 54 to the total',
            'ই মুঠত 54 যোগ কৰে'),
     '40': ('it takes the corrected observation as the answer',
            'ই শুদ্ধ observation টোৱেই উত্তৰ দিয়ে')},
    'Check: 396/9 = 44.', 'পৰীক্ষা: 396 ÷ 9 = 44।')

ROWS[69] = (
    'The five numbers total 140 and the remaining four 96, so the excluded number is 44.',
    'পাঁচটাৰ মুঠ 140, বাকী চাৰিটাৰ 96, বাদ পৰা সংখ্যা 44।',
    {'40': ('it subtracts 140 − 100',
            'ই 140 − 100 কৰে'),
     '48': ('it subtracts 140 − 92',
            'ই 140 − 92 কৰে'),
     '36': ('it subtracts 140 − 104',
            'ই 140 − 104 কৰে')},
    'Check: 140 − 96 = 44.', 'পৰীক্ষা: 140 − 96 = 44।')

ROWS[70] = (
    'The five quantities total 30 and the three of them 12, so the remaining two hold 18 and their average is 9.',
    'পাঁচটাৰ মুঠ 30, তিনিটাৰ 12, বাকী দুটাত 18, গড় 9।',
    {'8': ('it divides 16 by 2',
           'ই 16 ক 2 ৰে ভাগ কৰে'),
     '10': ('it divides 20 by 2',
            'ই 20 ক 2 ৰে ভাগ কৰে'),
     '7': ('it divides 14 by 2',
           'ই 14 ক 2 ৰে ভাগ কৰে')},
    'Check: 18/2 = 9.', 'পৰীক্ষা: 18 ÷ 2 = 9।')

ROWS[71] = (
    'The class total is 28 × 50 = 1400 and the remaining 26 hold 26 × 48 = 1248, so the two extremes add to 152 and average 76.',
    'শ্ৰেণীৰ মুঠ 1400, 26 জনৰ 1248, দুয়ো প্ৰান্তৰ যোগফল 152, গড় 76।',
    {'74': ('it divides 148 by 2',
            'ই 148 ক 2 ৰে ভাগ কৰে'),
     '78': ('it divides 156 by 2',
            'ই 156 ক 2 ৰে ভাগ কৰে'),
     '80': ('it divides 160 by 2',
            'ই 160 ক 2 ৰে ভাগ কৰে')},
    'Check: 152/2 = 76.', 'পৰীক্ষা: 152 ÷ 2 = 76।')

ROWS[72] = (
    'The couple were 46 years old in all; five years on they are 56, and the family of three totals 60, so the child is 4 years old.',
    'যুগলৰ মুঠ 46, পাঁচ বছৰ পিছত 56, পৰিয়ালৰ মুঠ 60, সন্তান 4 বছৰ।',
    {'3 years': ('it adds five years to one parent only',
                 'ই এজন অভিভাৱকৰহে পাঁচ বছৰ যোগ কৰে'),
     '5 years': ('it takes the five years as the child\'s age',
                 'ই পাঁচ বছৰক সন্তানৰ বয়স ধৰে'),
     '2 years': ('it takes the family total as 58',
                 'ই পৰিয়ালৰ মুঠ 58 ধৰে')},
    'Check: 56 + 4 = 60, and 60/3 = 20.', 'পৰীক্ষা: 56 + 4 = 60, আৰু 60 ÷ 3 = 20।')

ROWS[73] = (
    'The condition (x + x²)/2 = 5x gives x² − 9x = 0, and since the number is not zero, x = 9.',
    '(x + x²)/2 = 5x → x² − 9x = 0, সংখ্যা অশূন্য গতিকে x = 9।',
    {'5': ('it takes the multiplier 5 as the answer',
           'ই গুণক 5 ক উত্তৰ ধৰে'),
     '10': ('it solves x² − 10x = 0',
            'ই x² − 10x = 0 সমাধান কৰে'),
     '8': ('it solves x² − 8x = 0',
           'ই x² − 8x = 0 সমাধান কৰে')},
    'Check: (9 + 81)/2 = 45 = 5 × 9.', 'পৰীক্ষা: (9 + 81) ÷ 2 = 45 = 5 × 9।')

ROWS[74] = (
    'The eleven listed numbers total 137; for twelve numbers to average 12 the total must be 144, so x = 7.',
    'এঘাৰটা সংখ্যাৰ মুঠ 137, বাৰটাৰ 144 হ\'ব লাগে, গতিকে x = 7।',
    {'6': ('it takes the total as 143',
           'ই মুঠ 143 ধৰে'),
     '8': ('it takes the total as 145',
           'ই মুঠ 145 ধৰে'),
     '9': ('it takes the total as 146',
           'ই মুঠ 146 ধৰে')},
    'Check: 137 + 7 = 144, and 144/12 = 12.', 'পৰীক্ষা: 144 ÷ 12 = 12।')
