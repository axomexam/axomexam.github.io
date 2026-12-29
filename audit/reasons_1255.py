"""Reasoning for every row of batch 1255, ratio and proportion.

Each entry is (rule_en, rule_as, {option_en: (why_en, why_as)}, check_en, check_as).
The rule names the operation (chaining ratios, fourth and third proportionals, mean proportional,
compounding, share of a total, or solving for the common multiplier) and the check line restates the
finished value.
"""

ROWS = {}

ROWS[0] = (
    'Chain the two ratios by multiplying: a/c = (a/b) × (b/c) = (2/3) × (4/5) = 8/15, so a : c is 8 : 15.',
    'দুয়ো অনুপাত পূৰণ কৰা: a/c = (2/3) × (4/5) = 8/15, গতিকে a : c = 8 : 15।',
    {'3 : 5': ('it pairs the second term of a : b with the second term of b : c',
               'ই a : b ৰ দ্বিতীয় পদ b : c ৰ দ্বিতীয় পদৰ লগত যোৰায়'),
     '2 : 5': ('it pairs the first term of a : b with the second term of b : c',
               'ই a : b ৰ প্ৰথম পদ b : c ৰ দ্বিতীয় পদৰ লগত যোৰায়'),
     '6 : 5': ('it multiplies the two first terms but takes 5 as the denominator',
               'ই দুয়ো প্ৰথম পদ পূৰণ কৰি 5 ক হৰ ধৰে')},
    'Check: a/c = 2/3 × 4/5 = 8/15.', 'পৰীক্ষা: a/c = 2/3 × 4/5 = 8/15।')

ROWS[1] = (
    'Chain the ratios: a/c = (3/4) × (6/7) = 18/28 = 9/14, so a : c is 9 : 14.',
    'অনুপাত শৃংখলাবদ্ধ কৰা: (3/4) × (6/7) = 18/28 = 9/14।',
    {'18 : 28': ('it leaves the product unreduced',
                 'ই গুণফল সৰল নকৰে'),
     '3 : 7': ('it cancels the two 4s and the two 3s wrongly',
               'ই চাৰি আৰু তিনি ভুলকৈ বাতিল কৰে'),
     '2 : 3': ('it has no basis in 18/28',
               '18/28 ৰ লগত সম্পৰ্ক নাই')},
    'Check: 3/4 × 6/7 = 9/14.', 'পৰীক্ষা: 3/4 × 6/7 = 9/14।')

ROWS[2] = (
    'Multiply all three links: a/d = (2/3) × (4/5) × (6/7) = 48/105 = 16/35.',
    'তিনিওটো যোগ পূৰণ কৰা: (2/3) × (4/5) × (6/7) = 48/105 = 16/35।',
    {'8 : 35': ('it drops the first link and multiplies only 4/5 by 6/7',
                'ই প্ৰথম যোগ পাহৰি মাথোঁ 4/5 × 6/7 কৰে'),
     '16 : 21': ('it multiplies 2/3 by 8/7',
                 'ই 2/3 ক 8/7 ৰে পূৰণ কৰে'),
     '12 : 35': ('it multiplies 2/5 by 6/7',
                 'ই 2/5 ক 6/7 ৰে পূৰণ কৰে')},
    'Check: 2/3 × 4/5 × 6/7 = 16/35.', 'পৰীক্ষা: 2/3 × 4/5 × 6/7 = 16/35।')

ROWS[3] = (
    'The ratio 2 : 3 : 4 has nine parts, so one part is 735 ÷ 9 = ₹81.67 and B takes 3 × 81.67 = ₹245.',
    '2 : 3 : 4 ৰ মুঠ ন খণ্ড, এখণ্ড 735 ÷ 9 = ₹81.67, B = 3 × 81.67 = ₹245।',
    {'₹210': ('it gives B the two parts that belong to A',
              'ই A ৰ দুই খণ্ড B ক দিয়ে'),
     '₹280': ('it gives B the four parts that belong to C',
              'ই C ৰ চাৰি খণ্ড B ক দিয়ে'),
     '₹315': ('it takes 3/7 of ₹735',
              'ই ₹735 ৰ 3/7 লয়')},
    'Check: ₹163.33 + ₹245 + ₹326.67 = ₹735.', 'পৰীক্ষা: ₹163.33 + ₹245 + ₹326.67 = ₹735।')

ROWS[4] = (
    'The ratio 5 : 4 : 3 has twelve parts, so one part is 4500 ÷ 12 = ₹375 and the largest share is 5 × 375 = ₹1,875.',
    '5 : 4 : 3 ৰ মুঠ বাৰ খণ্ড, এখণ্ড ₹375, ডাঙৰ ভাগ 5 × 375 = ₹1,875।',
    {'₹1,500': ('it takes 1/3 of the sum as if the shares were equal',
                'ই ভাগ সমান ধৰি মুঠৰ 1/3 লয়'),
     '₹1,125': ('it gives the smallest share',
                'ই আটাইতকৈ সৰু ভাগ দিয়ে'),
     '₹1,800': ('it takes 12% off ₹2,000 with no ratio',
                'ই অনুপাত নোহোৱাকৈ ₹2,000 ৰ পৰা 12% কমায়')},
    'Check: ₹1,875 + ₹1,500 + ₹1,125 = ₹4,500.', 'পৰীক্ষা: ₹1,875 + ₹1,500 + ₹1,125 = ₹4,500।')

ROWS[5] = (
    'The ratio 5 : 7 has twelve parts, so one part is 144 ÷ 12 = 12 and the larger number is 7 × 12 = 84.',
    '5 : 7 ৰ মুঠ বাৰ খণ্ড, এখণ্ড 12, ডাঙৰ সংখ্যা 7 × 12 = 84।',
    {'60': ('it gives the smaller number',
            'ই সৰু সংখ্যাটো দিয়ে'),
     '72': ('it splits 144 into two equal halves',
            'ই 144 ক দুভাগত সমান কৰে'),
     '90': ('it takes 5/8 of 144',
            'ই 144 ৰ 5/8 লয়')},
    'Check: 60 + 84 = 144 in the ratio 5 : 7.', 'পৰীক্ষা: 60 + 84 = 144, অনুপাত 5 : 7।')

ROWS[6] = (
    'The difference is 8 − 3 = 5 parts and it equals 125, so one part is 25 and the smaller number is 3 × 25 = 75.',
    'পাৰ্থক্য 5 খণ্ড = 125, এখণ্ড 25, সৰু সংখ্যা 3 × 25 = 75।',
    {'200': ('it gives the larger number',
             'ই ডাঙৰ সংখ্যাটো দিয়ে'),
     '50': ('it divides 125 by 2.5',
            'ই 125 ক 2.5 ৰে ভাগ কৰে'),
     '100': ('it takes 4 parts of 25',
             'ই 25 ৰ চাৰি খণ্ড লয়')},
    'Check: 200 − 75 = 125.', 'পৰীক্ষা: 200 − 75 = 125।')

ROWS[7] = (
    'The fourth proportional x satisfies 4 : 6 = 10 : x, so 4x = 60 and x = 15.',
    'চতুৰ্থ সমানুপাতী x: 4 : 6 = 10 : x, গতিকে 4x = 60, x = 15।',
    {'12': ('it sets 4 : 6 = x : 10',
            'ই 4 : 6 = x : 10 ধৰে'),
     '18': ('it solves 4x = 72',
            'ই 4x = 72 সমাধান কৰে'),
     '20': ('it doubles the 10',
            'ই 10 ক দুগুণ কৰে')},
    'Check: 4 : 6 = 10 : 15.', 'পৰীক্ষা: 4 : 6 = 10 : 15।')

ROWS[8] = (
    'The fourth proportional x satisfies 5 : 8 = 15 : x, so 5x = 120 and x = 24.',
    'চতুৰ্থ সমানুপাতী x: 5 : 8 = 15 : x, 5x = 120, x = 24।',
    {'20': ('it sets 5 : 8 = x : 15',
            'ই 5 : 8 = x : 15 ধৰে'),
     '30': ('it doubles the 15',
            'ই 15 ক দুগুণ কৰে'),
     '18': ('it solves 5x = 90',
            'ই 5x = 90 সমাধান কৰে')},
    'Check: 5 : 8 = 15 : 24.', 'পৰীক্ষা: 5 : 8 = 15 : 24।')

ROWS[9] = (
    'The mean proportional is the square root of the product: √(9 × 25) = √225 = 15.',
    'মধ্যসমানুপাতী = √(9 × 25) = √225 = 15।',
    {'17': ('it takes the average 34/2 as the answer',
            'ই 34/2 গড়টোৱেই উত্তৰ দিয়ে'),
     '12': ('it takes √144',
            'ই √144 লয়'),
     '20': ('it takes √400',
            'ই √400 লয়')},
    'Check: 9 : 15 = 15 : 25.', 'পৰীক্ষা: 9 : 15 = 15 : 25।')

ROWS[10] = (
    'The mean proportional is √(25 × 49) = √1225 = 35.',
    'মধ্যসমানুপাতী = √(25 × 49) = √1225 = 35।',
    {'30': ('it takes √900',
            'ই √900 লয়'),
     '40': ('it takes √1600',
            'ই √1600 লয়'),
     '25': ('it copies the first number',
            'ই প্ৰথম সংখ্যাটোৱেই দিয়ে')},
    'Check: 25 : 35 = 35 : 49.', 'পৰীক্ষা: 25 : 35 = 35 : 49।')

ROWS[11] = (
    'The third proportional x satisfies 4 : 6 = 6 : x, so 4x = 36 and x = 9.',
    'তৃতীয় সমানুপাতী x: 4 : 6 = 6 : x, 4x = 36, x = 9।',
    {'8': ('it adds the 4 to the 6 and subtracts 2',
           'ই 6 ৰ লগত 4 যোগ কৰি 2 বিয়োগ কৰে'),
     '12': ('it doubles the 6',
            'ই 6 ক দুগুণ কৰে'),
     '6': ('it copies the middle term',
           'ই মধ্যপদটোৱেই দিয়ে')},
    'Check: 4 : 6 = 6 : 9.', 'পৰীক্ষা: 4 : 6 = 6 : 9।')

ROWS[12] = (
    'Cross-multiply 15 : 25 = 21 : x to get 15x = 525, so x = 35.',
    'বজ্ৰগুণন: 15x = 25 × 21 = 525, x = 35।',
    {'30': ('it solves 15x = 450',
            'ই 15x = 450 সমাধান কৰে'),
     '40': ('it solves 15x = 600',
            'ই 15x = 600 সমাধান কৰে'),
     '28': ('it takes the ratio as 3 : 4 and solves 3x = 84',
            'ই অনুপাত 3 : 4 ধৰি 3x = 84 সমাধান কৰে')},
    'Check: 15 : 25 = 21 : 35.', 'পৰীক্ষা: 15 : 25 = 21 : 35।')

ROWS[13] = (
    'A compound ratio multiplies the corresponding terms: (2 × 4) : (3 × 5) = 8 : 15.',
    'যৌগিক অনুপাতত পদবোৰ পূৰণ কৰা: (2 × 4) : (3 × 5) = 8 : 15।',
    {'6 : 20': ('it multiplies 2 by 3 and 4 by 5',
                'ই 2 × 3 আৰু 4 × 5 কৰে'),
     '2 : 5': ('it cancels the 3 and the 4 away',
               'ই 3 আৰু 4 বাতিল কৰে'),
     '4 : 15': ('it squares the first term only',
                'ই মাথোঁ প্ৰথম পদৰ বৰ্গ কৰে')},
    'Check: 8 : 15.', 'পৰীক্ষা: 8 : 15।')

ROWS[14] = (
    'The duplicate ratio squares each term: 4² : 5² = 16 : 25.',
    'দ্বিগুণ অনুপাতত প্ৰতিটো পদৰ বৰ্গ: 16 : 25।',
    {'8 : 10': ('it doubles the terms instead of squaring them',
                'ই বৰ্গ নকৰি দুগুণ কৰে'),
     '2 : 5': ('it takes the square root of the first term only',
               'ই মাথোঁ প্ৰথম পদৰ বৰ্গমূল লয়'),
     '64 : 125': ('it cubes the terms',
                  'ই পদবোৰৰ ঘন কৰে')},
    'Check: 16 : 25.', 'পৰীক্ষা: 16 : 25।')

ROWS[15] = (
    'The sub-duplicate ratio takes the square root of each term: √81 : √49 = 9 : 7.',
    'উপ-দ্বিগুণ অনুপাতত প্ৰতিটো পদৰ বৰ্গমূল: 9 : 7।',
    {'81 : 49': ('it repeats the given ratio',
                 'ই দিয়া অনুপাতটোৱেই পুনৰায় দিয়ে'),
     '3 : 7': ('it takes the square root of the first term only',
               'ই মাথোঁ প্ৰথম পদৰ বৰ্গমূল লয়'),
     '9 : 49': ('it takes the square root of the first term only and leaves the second',
                'ই প্ৰথম পদৰ বৰ্গমূল লৈ দ্বিতীয়টো ৰাখে')},
    'Check: 9 : 7.', 'পৰীক্ষা: 9 : 7।')

ROWS[16] = (
    'The triplicate ratio cubes each term: 2³ : 3³ = 8 : 27.',
    'ত্ৰিগুণ অনুপাতত প্ৰতিটো পদৰ ঘন: 8 : 27।',
    {'6 : 9': ('it triples the terms instead of cubing them',
               'ই ঘন নকৰি তিনি গুণ কৰে'),
     '4 : 9': ('it squares the terms',
               'ই পদবোৰৰ বৰ্গ কৰে'),
     '8 : 9': ('it cubes the first term only',
               'ই মাথোঁ প্ৰথম পদৰ ঘন কৰে')},
    'Check: 8 : 27.', 'পৰীক্ষা: 8 : 27।')

ROWS[17] = (
    'Put a = 2k and b = 3k: 5a + 3b = 10k + 9k = 19k and 5a − 3b = 10k − 9k = k, so the ratio is 19 : 1.',
    'a = 2k, b = 3k ধৰা: 19k আৰু k, গতিকে 19 : 1।',
    {'1 : 19': ('it reverses the order of the two results',
                'ই দুয়ো ফলৰ ক্ৰম ওভোতায়'),
     '19 : 11': ('it takes the difference as 11k',
                 'ই পাৰ্থক্য 11k ধৰে'),
     '11 : 19': ('it adds the coefficients 5 and 6',
                 'ই 5 আৰু 6 সহগ যোগ কৰে')},
    'Check: 19k : k = 19 : 1.', 'পৰীক্ষা: 19k : k = 19 : 1।')

ROWS[18] = (
    'Put a = 3k and b = 4k: 4a + 5b = 12k + 20k = 32k and 4a − 5b = 12k − 20k = −8k, so the ratio has the size 32 : 8 = 4 : 1.',
    'a = 3k, b = 4k ধৰা: 32k আৰু −8k, গতিকে অনুপাতৰ মান 4 : 1।',
    {'8 : 1': ('it takes the difference as 4k instead of 8k',
               'ই পাৰ্থক্য 8k ৰ সলনি 4k ধৰে'),
     '1 : 4': ('it reverses the order of the two results',
               'ই দুয়ো ফলৰ ক্ৰম ওভোতায়'),
     '3 : 4': ('it repeats the given ratio',
               'ই দিয়া অনুপাতটোৱেই দিয়ে')},
    'Check: 32k against 8k gives 4 : 1.', 'পৰীক্ষা: 32k আৰু 8k ৰ অনুপাত 4 : 1।')

ROWS[19] = (
    'The ratio 7 : 8 has fifteen parts, so one part is 1050 ÷ 15 = ₹70 and the difference of one part is ₹70.',
    '7 : 8 ৰ পোন্ধৰ খণ্ড, এখণ্ড ₹70, পাৰ্থক্য এখণ্ড = ₹70।',
    {'₹140': ('it takes the difference as two parts',
              'ই পাৰ্থক্য দুই খণ্ড ধৰে'),
     '₹50': ('it divides ₹1,050 by 21',
             'ই ₹1,050 ক 21 ৰে ভাগ কৰে'),
     '₹80': ('it takes 8% of ₹1,000',
             'ই ₹1,000 ৰ 8% লয়')},
    'Check: ₹490 and ₹560 differ by ₹70.', 'পৰীক্ষা: ₹490 আৰু ₹560 ৰ পাৰ্থক্য ₹70।')

ROWS[20] = (
    'Four parts of the ratio stand for 20 years, so one part is 5 years and B is 5 × 5 = 25 years.',
    'অনুপাতৰ চাৰি খণ্ড = 20 বছৰ, এখণ্ড 5 বছৰ, B = 25 বছৰ।',
    {'24 years': ('it adds 4 years to the 20',
                  'ই 20 ত 4 বছৰ যোগ কৰে'),
     '30 years': ('it adds 10 years to the 20',
                  'ই 20 ত 10 বছৰ যোগ কৰে'),
     '28 years': ('it adds 8 years to the 20',
                  'ই 20 ত 8 বছৰ যোগ কৰে')},
    'Check: 20 : 25 = 4 : 5.', 'পৰীক্ষা: 20 : 25 = 4 : 5।')

ROWS[21] = (
    'Write the ages as 3k and 2k; then (3k + 8)/(2k + 8) = 5/4 gives 12k + 32 = 10k + 40, so k = 4 and A is 12 years.',
    'বয়স 3k আৰু 2k; (3k + 8)/(2k + 8) = 5/4 → 12k + 32 = 10k + 40 → k = 4, A = 12 বছৰ।',
    {'16 years': ('it solves 12k + 32 = 10k + 48',
                  'ই 12k + 32 = 10k + 48 সমাধান কৰে'),
     '20 years': ('it takes 5 parts of 4 years',
                  'ই 4 বছৰৰ পাঁচ খণ্ড লয়'),
     '8 years': ('it takes 2 parts of 4 years',
                 'ই 4 বছৰৰ দুই খণ্ড লয়')},
    'Check: 12 + 8 = 20 and 8 + 8 = 16, a ratio of 5 : 4.',
    'পৰীক্ষা: 20 আৰু 16 ৰ অনুপাত 5 : 4।')

ROWS[22] = (
    'Write the numbers as 7k and 9k; then (7k + 12)/(9k + 12) = 5/6 gives 42k + 72 = 45k + 60, so k = 4 and the smaller number is 28.',
    'সংখ্যা 7k, 9k; (7k + 12)/(9k + 12) = 5/6 → 42k + 72 = 45k + 60 → k = 4, সৰু সংখ্যা 28।',
    {'36': ('it gives the larger number',
            'ই ডাঙৰ সংখ্যাটো দিয়ে'),
     '63': ('it takes 9 parts of 7',
            'ই 7 ৰ ন খণ্ড লয়'),
     '84': ('it takes 7 parts of 12',
            'ই 12 ৰ সাত খণ্ড লয়')},
    'Check: 28 + 12 = 40 and 36 + 12 = 48, a ratio of 5 : 6.',
    'পৰীক্ষা: 40 আৰু 48 ৰ অনুপাত 5 : 6।')

ROWS[23] = (
    'Write the numbers as 4k and 5k; then (4k − 8)/(5k − 8) = 3/4 gives 16k − 32 = 15k − 24, so k = 8 and the numbers are 32 and 40.',
    'সংখ্যা 4k, 5k; (4k − 8)/(5k − 8) = 3/4 → 16k − 32 = 15k − 24 → k = 8, সংখ্যা 32 আৰু 40।',
    {'24 and 30': ('it takes k = 6',
                   'ই k = 6 ধৰে'),
     '40 and 50': ('it takes k = 10',
                   'ই k = 10 ধৰে'),
     '16 and 20': ('it takes k = 4',
                   'ই k = 4 ধৰে')},
    'Check: 24 : 32 = 3 : 4 after subtracting 8 from 32 and 40.',
    'পৰীক্ষা: 32 আৰু 40 ৰ পৰা 8 বিয়োগ কৰিলে 24 : 32 = 3 : 4।')

ROWS[24] = (
    'The value ratio is 5 × 100 : 6 × 50 : 8 × 25 = 500 : 300 : 200, that is 10 units of ₹63, so the ₹1 coins number 5 × 63 = 315.',
    'মূল্যৰ অনুপাত 500 : 300 : 200 = 10 একক; 630/10 = 63, ₹1 মুদ্ৰা 5 × 63 = 315।',
    {'240': ('it takes the number of 50-paise coins as 6 × 40',
             'ই 6 × 40 য়ে 50 পইচাৰ মুদ্ৰা ধৰে'),
     '360': ('it takes 8 × 45 of the 25-paise coins as the answer',
             'ই 25 পইচাৰ 8 × 45 মুদ্ৰা উত্তৰ দিয়ে'),
     '180': ('it counts 3 units of 60',
             'ই 60 ৰ তিনি একক গণে')},
    'Check: 315 + 378 + 504 coins of 50 and 25 paise give ₹630.',
    'পৰীক্ষা: 315, 378 আৰু 504 মুদ্ৰাৰে মুঠ ₹630 হয়।')

ROWS[25] = (
    'C is 4B and A is 2B/3, so A : B : C = 2 : 3 : 12, seventeen parts in all, and C takes 680 × 12/17 = ₹480.',
    'C = 4B, A = 2B/3, গতিকে A : B : C = 2 : 3 : 12, মুঠ 17 খণ্ড, C = 680 × 12/17 = ₹480।',
    {'₹360': ('it takes C as 3 parts of 40 with B',
              'ই B ৰ সৈতে C ক 3 খণ্ড ধৰে'),
     '₹120': ('it gives C 3 parts of 40',
              'ই C ক 40 ৰ তিনি খণ্ড দিয়ে'),
     '₹240': ('it takes C as 6 parts of 40',
              'ই C ক 40 ৰ ছয় খণ্ড ধৰে')},
    'Check: ₹80 + ₹120 + ₹480 = ₹680.', 'পৰীক্ষা: ₹80 + ₹120 + ₹480 = ₹680।')

ROWS[26] = (
    'Take the common value as the LCM 60: A = 60/3 = 20, B = 60/4 = 15 and C = 60/5 = 12, so A : B : C is 20 : 15 : 12.',
    'সাধাৰণ মান 60 ধৰা: A = 20, B = 15, C = 12, গতিকে 20 : 15 : 12।',
    {'3 : 4 : 5': ('it copies the coefficients instead of their reciprocals',
                   'ই সহগবোৰৰ ওলোটা নলৈ সহগবোৰেই দিয়ে'),
     '5 : 4 : 3': ('it reverses the coefficients',
                   'ই সহগবোৰ ওভোতায়'),
     '12 : 15 : 20': ('it takes the reciprocals in the wrong order',
                      'ই ওলোটা মান ভুল ক্ৰমত লয়')},
    'Check: 3 × 20 = 4 × 15 = 5 × 12 = 60.', 'পৰীক্ষা: 3 × 20 = 4 × 15 = 5 × 12 = 60।')

ROWS[27] = (
    'Chain the three links: a/d = (1/2) × (3/4) × (5/6) = 15/48 = 5/16.',
    'তিনিওটো যোগ: (1/2) × (3/4) × (5/6) = 15/48 = 5/16।',
    {'1 : 6': ('it multiplies the two last terms and ignores the middle link',
               'ই শেষৰ দুটা পদ পূৰণ কৰি মাজৰ যোগ পাহৰে'),
     '5 : 12': ('it drops the b : c link',
                'ই b : c যোগটো পাহৰে'),
     '3 : 16': ('it multiplies 3/4 by 5/6 only',
                'ই মাথোঁ 3/4 × 5/6 কৰে')},
    'Check: 1/2 × 3/4 × 5/6 = 5/16.', 'পৰীক্ষা: 1/2 × 3/4 × 5/6 = 5/16।')

ROWS[28] = (
    'Five parts of the ratio stand for 300 girls, so one part is 60 and the boys are 7 × 60 = 420.',
    'অনুপাতৰ পাঁচ খণ্ড = 300, এখণ্ড 60, ল\'ৰা 7 × 60 = 420।',
    {'360': ('it takes the boys as 6 parts of 60',
             'ই ল\'ৰাক 60 ৰ ছয় খণ্ড ধৰে'),
     '400': ('it adds 100 to the 300',
             'ই 300 ত 100 যোগ কৰে'),
     '350': ('it adds 50 to the 300',
             'ই 300 ত 50 যোগ কৰে')},
    'Check: 420 : 300 = 7 : 5.', 'পৰীক্ষা: 420 : 300 = 7 : 5।')

ROWS[29] = (
    'Write the numbers as 3k and 5k; their LCM is 15k = 150, so k = 10 and the smaller number is 3 × 10 = 30.',
    'সংখ্যা 3k, 5k; LCM = 15k = 150, k = 10, সৰু সংখ্যা 30।',
    {'45': ('it takes the LCM as 10k',
            'ই LCM = 10k ধৰে'),
     '60': ('it gives the larger number',
            'ই ডাঙৰ সংখ্যাটো দিয়ে'),
     '15': ('it takes k as the answer',
            'ই k ৰ মানটোৱেই উত্তৰ দিয়ে')},
    'Check: LCM of 30 and 50 is 150.', 'পৰীক্ষা: 30 আৰু 50 ৰ LCM = 150।')

ROWS[30] = (
    'Write the incomes as 5k and 4k and the expenditures as 2m and m; then 5k − 2m = 1200 and 4k − m = 1200 give k = 400, so A earns 5 × 400 = ₹2,000.',
    'আয় 5k, 4k আৰু খৰচ 2m, m; 5k − 2m = 1200, 4k − m = 1200 → k = 400, A = ₹2,000।',
    {'₹2,400': ('it takes k = 480',
                'ই k = 480 ধৰে'),
     '₹1,600': ('it gives B\'s income',
                'ই B ৰ আয় দিয়ে'),
     '₹1,800': ('it takes k = 360',
                'ই k = 360 ধৰে')},
    'Check: ₹2,000 − ₹800 = ₹1,200 saved by A.', 'পৰীক্ষা: A ৰ সাঁচ ₹2,000 − ₹800 = ₹1,200।')

ROWS[31] = (
    'Write the incomes as 4k and 3k and the expenditures as 3m and 2m; then 4k − 3m = 600 and 3k − 2m = 600 give k = 600, so A earns 4 × 600 = ₹2,400.',
    'আয় 4k, 3k আৰু খৰচ 3m, 2m; 4k − 3m = 600, 3k − 2m = 600 → k = 600, A = ₹2,400।',
    {'₹1,800': ('it takes k = 450',
                'ই k = 450 ধৰে'),
     '₹3,000': ('it takes k = 750',
                'ই k = 750 ধৰে'),
     '₹2,000': ('it takes k = 500',
                'ই k = 500 ধৰে')},
    'Check: ₹2,400 − ₹1,800 = ₹600 saved by A.', 'পৰীক্ষা: A ৰ সাঁচ ₹2,400 − ₹1,800 = ₹600।')

ROWS[32] = (
    'The second train runs 450 km in 5 hours, so its speed is 90 km/h; the first is 7/9 of that, 70 km/h.',
    'দ্বিতীয় ৰে\'লগাড়ীৰ গতি 450/5 = 90 km/h; প্ৰথমৰ গতি 7/9 × 90 = 70 km/h।',
    {'63 km/h': ('it takes 7/10 of 90',
                 'ই 90 ৰ 7/10 লয়'),
     '81 km/h': ('it takes 9/10 of 90',
                 'ই 90 ৰ 9/10 লয়'),
     '75 km/h': ('it takes 5/6 of 90',
                 'ই 90 ৰ 5/6 লয়')},
    'Check: 70 : 90 = 7 : 9.', 'পৰীক্ষা: 70 : 90 = 7 : 9।')

ROWS[33] = (
    'The ratio 2 : 3 : 4 has nine parts, so one part is 9300 ÷ 9 = ₹1,033.33 and C takes 4 × 1,033.33 = ₹4,133.33.',
    '2 : 3 : 4 ৰ ন খণ্ড, এখণ্ড ₹1,033.33, C = 4 × 1,033.33 = ₹4,133.33।',
    {'₹3,100': ('it gives C the three parts that belong to B',
                'ই B ৰ তিনি খণ্ড C ক দিয়ে'),
     '₹4,650': ('it takes C as half of ₹9,300',
                'ই C ক ₹9,300 ৰ আধা দিয়ে'),
     '₹2,325': ('it takes C as a quarter of ₹9,300',
                'ই C ক ₹9,300 ৰ চতুৰ্থাংশ দিয়ে')},
    'Check: ₹2,066.67 + ₹3,100 + ₹4,133.33 = ₹9,300.',
    'পৰীক্ষা: ₹2,066.67 + ₹3,100 + ₹4,133.33 = ₹9,300।')

ROWS[34] = (
    'Chain the ratios: x/z = (5/6) × (8/9) = 40/54 = 20/27.',
    'শৃংখল: (5/6) × (8/9) = 40/54 = 20/27।',
    {'5 : 9': ('it cancels the two 8s and keeps 5 over 9',
               'ই 8 বাতিল কৰি 5/9 ধৰে'),
     '40 : 54': ('it leaves the product unreduced',
                 'ই গুণফল সৰল নকৰে'),
     '15 : 16': ('it adds the two ratios',
                 'ই দুয়ো অনুপাত যোগ কৰে')},
    'Check: 5/6 × 8/9 = 20/27.', 'পৰীক্ষা: 5/6 × 8/9 = 20/27।')

ROWS[35] = (
    'Write the ages as 6k and 7k; four years ago (6k − 4)/(7k − 4) = 5/6 gives 36k − 24 = 35k − 20, so k = 4 and A is 24 years.',
    'বয়স 6k, 7k; (6k − 4)/(7k − 4) = 5/6 → 36k − 24 = 35k − 20 → k = 4, A = 24 বছৰ।',
    {'18 years': ('it takes k = 3',
                  'ই k = 3 ধৰে'),
     '28 years': ('it gives B\'s age',
                  'ই B ৰ বয়স দিয়ে'),
     '30 years': ('it takes k = 5',
                  'ই k = 5 ধৰে')},
    'Check: 20 : 24 = 5 : 6 four years ago.', 'পৰীক্ষা: চাৰি বছৰ আগে 20 : 24 = 5 : 6।')

ROWS[36] = (
    'A is half of B and B is half of C, so A : B : C = 1 : 2 : 4, seven parts in all, and B takes 1750 × 2/7 = ₹500.',
    'A = B/2, B = C/2 → 1 : 2 : 4, সাত খণ্ড, B = 1750 × 2/7 = ₹500।',
    {'₹250': ('it gives A\'s share',
              'ই A ৰ ভাগ দিয়ে'),
     '₹1,000': ('it gives C\'s share',
                'ই C ৰ ভাগ দিয়ে'),
     '₹450': ('it takes 18% of ₹1,750',
              'ই ₹1,750 ৰ 18% লয়')},
    'Check: ₹250 + ₹500 + ₹1,000 = ₹1,750.', 'পৰীক্ষা: ₹250 + ₹500 + ₹1,000 = ₹1,750।')

ROWS[37] = (
    'Clear the fractions: (3/4) : (5/6) = 18 : 20 = 9 : 10.',
    'ভগ্নাংশ আঁতৰোৱা: (3/4) : (5/6) = 18 : 20 = 9 : 10।',
    {'5 : 6': ('it keeps only the second fraction',
               'ই মাথোঁ দ্বিতীয় ভগ্নাংশটো ৰাখে'),
     '3 : 5': ('it cancels the 4 and the 6 and pairs the numerators',
               'ই 4 আৰু 6 বাতিল কৰি লৱণকবোৰ যোৰায়'),
     '10 : 9': ('it inverts the true ratio',
                'ই শুদ্ধ অনুপাতটো ওভোতায়')},
    'Check: 9/10 = 0.9 = 0.75/0.8333.', 'পৰীক্ষা: 9/10 = 0.9, যি 0.75 : 0.8333 ৰ সমান।')

ROWS[38] = (
    'Multiply both terms by 10 to get 6 : 8, then divide by 2 for 3 : 4.',
    'দুয়ো পদ 10 ৰে পূৰণ কৰি 6 : 8, তাৰ পিছত 2 ৰে ভাগ কৰি 3 : 4।',
    {'6 : 8': ('it stops before reducing the ratio',
               'ই অনুপাত সৰল নকৰাকৈ ৰখে'),
     '2 : 3': ('it inverts the ratio',
               'ই অনুপাত ওভোতায়'),
     '4 : 5': ('it rounds 0.6 and 0.8 upwards',
               'ই 0.6 আৰু 0.8 ওপৰলৈ ঘূৰায়')},
    'Check: 0.6 : 0.8 = 3 : 4.', 'পৰীক্ষা: 0.6 : 0.8 = 3 : 4।')

ROWS[39] = (
    'Write the ages as 4k and 3k; after 8 years (4k + 8)/(3k + 8) = 6/5 gives 20k + 40 = 18k + 48, so k = 4 and B is 12 years.',
    'বয়স 4k, 3k; (4k + 8)/(3k + 8) = 6/5 → 20k + 40 = 18k + 48 → k = 4, B = 12 বছৰ।',
    {'16 years': ('it gives A\'s age',
                  'ই A ৰ বয়স দিয়ে'),
     '20 years': ('it takes k = 5',
                  'ই k = 5 ধৰে'),
     '15 years': ('it takes k = 3.75',
                  'ই k = 3.75 ধৰে')},
    'Check: 24 : 20 = 6 : 5 after eight years.', 'পৰীক্ষা: আঠ বছৰৰ পিছত 24 : 20 = 6 : 5।')

ROWS[40] = (
    'Three parts stand for ₹600, so one part is ₹200 and the whole of twelve parts is 12 × 200 = ₹2,400.',
    'তিনি খণ্ড = ₹600, এখণ্ড ₹200, মুঠ বাৰ খণ্ড = ₹2,400।',
    {'₹1,800': ('it takes nine parts of 200',
                'ই 200 ৰ ন খণ্ড লয়'),
     '₹2,000': ('it takes ten parts of 200',
                'ই 200 ৰ দহ খণ্ড লয়'),
     '₹2,200': ('it takes eleven parts of 200',
                'ই 200 ৰ এঘাৰ খণ্ড লয়')},
    'Check: ₹600 + ₹800 + ₹1,000 = ₹2,400.', 'পৰীক্ষা: ₹600 + ₹800 + ₹1,000 = ₹2,400।')

ROWS[41] = (
    'Write the numbers as 3k and 4k; their LCM is 12k = 84, so k = 7 and the HCF, which is k, is 7.',
    'সংখ্যা 3k, 4k; LCM = 12k = 84, k = 7, HCF = k = 7।',
    {'12': ('it takes k as 12',
            'ই k = 12 ধৰে'),
     '14': ('it takes 2k',
            'ই 2k ধৰে'),
     '21': ('it takes 3k',
            'ই 3k ধৰে')},
    'Check: 21 and 28 have LCM 84 and HCF 7.', 'পৰীক্ষা: 21 আৰু 28 ৰ LCM 84 আৰু HCF 7।')

ROWS[42] = (
    'Make b the same in both ratios: a : b = 3 : 4 = 6 : 8 and b : c = 8 : 9, so a : b : c is 6 : 8 : 9.',
    'b সমান কৰা: 3 : 4 = 6 : 8 আৰু b : c = 8 : 9, গতিকে 6 : 8 : 9।',
    {'3 : 8 : 9': ('it takes the first term of a : b with the terms of b : c',
                   'ই a : b ৰ প্ৰথম পদ b : c ৰ পদৰ লগত লয়'),
     '24 : 32 : 27': ('it multiplies the b-terms to 32',
                      'ই b ৰ পদ 32 লৈ বঢ়ায়'),
     '3 : 4 : 9': ('it ignores the 8 that b already has',
                   'ই b ৰ 8 পাহৰে')},
    'Check: 6/8 = 3/4 and 8/9 stay as given.', 'পৰীক্ষা: 6/8 = 3/4 আৰু 8/9 অটুট।')

ROWS[43] = (
    'Four 50-paise coins are worth ₹2 and three ₹1 coins ₹3, so five units of value equal ₹50, one unit is ₹10 and the 50-paise coins number 4 × 10 = 40.',
    'চাৰি 50 পইচা = ₹2, তিনি ₹1 = ₹3, গতিকে 5 একক = ₹50, একক ₹10, 50 পইচাৰ মুদ্ৰা 4 × 10 = 40।',
    {'30': ('it takes the number of ₹1 coins',
            'ই ₹1 ৰ মুদ্ৰাৰ সংখ্যা লয়'),
     '20': ('it takes 2 units of 10',
            'ই 10 ৰ দুই একক লয়'),
     '50': ('it takes 5 units of 10',
            'ই 10 ৰ পাঁচ একক লয়')},
    'Check: 40 coins of 50 paise and 30 of ₹1 make ₹50.',
    'পৰীক্ষা: 40 টা 50 পইচা আৰু 30 টা ₹1 ৰে মুঠ ₹50।')

ROWS[44] = (
    'The ratio 5 : 4 has nine parts, so one part is 3600 ÷ 9 = ₹400 and A takes 5 × 400 = ₹2,000.',
    '5 : 4 ৰ ন খণ্ড, এখণ্ড ₹400, A = ₹2,000।',
    {'₹1,600': ('it gives B\'s share',
                'ই B ৰ ভাগ দিয়ে'),
     '₹1,800': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹2,200': ('it takes 11 parts of 200',
                'ই 200 ৰ 11 খণ্ড লয়')},
    'Check: ₹2,000 + ₹1,600 = ₹3,600.', 'পৰীক্ষা: ₹2,000 + ₹1,600 = ₹3,600।')

ROWS[45] = (
    'Cross-multiply x : 4 = 15 : 20 to get 20x = 60, so x = 3.',
    'বজ্ৰগুণন: 20x = 60, x = 3।',
    {'5': ('it solves 20x = 100',
           'ই 20x = 100 সমাধান কৰে'),
     '12': ('it solves 20x = 240',
            'ই 20x = 240 সমাধান কৰে'),
     '9': ('it solves 20x = 180',
           'ই 20x = 180 সমাধান কৰে')},
    'Check: 3 : 4 = 15 : 20.', 'পৰীক্ষা: 3 : 4 = 15 : 20।')

ROWS[46] = (
    'Write the ages as 5k and 6k; five years hence (5k + 5)/(6k + 5) = 6/7 gives 35k + 35 = 36k + 30, so k = 5 and B is 30 years.',
    'বয়স 5k, 6k; (5k + 5)/(6k + 5) = 6/7 → 35k + 35 = 36k + 30 → k = 5, B = 30 বছৰ।',
    {'24 years': ('it takes k = 4',
                  'ই k = 4 ধৰে'),
     '36 years': ('it takes k = 6',
                  'ই k = 6 ধৰে'),
     '25 years': ('it gives A\'s age',
                  'ই A ৰ বয়স দিয়ে')},
    'Check: 30 : 35 = 6 : 7 after five years.', 'পৰীক্ষা: পাঁচ বছৰৰ পিছত 30 : 35 = 6 : 7।')

ROWS[47] = (
    'Write the numbers as 2k, 3k and 4k; then (2k + 12)/(3k + 12) = 3/4 gives 8k + 48 = 9k + 36, so k = 12 and the first class had 24.',
    'সংখ্যা 2k, 3k, 4k; (2k + 12)/(3k + 12) = 3/4 → 8k + 48 = 9k + 36 → k = 12, প্ৰথম শ্ৰেণী 24।',
    {'18': ('it takes k = 9',
            'ই k = 9 ধৰে'),
     '36': ('it takes k = 18',
            'ই k = 18 ধৰে'),
     '30': ('it takes k = 15',
            'ই k = 15 ধৰে')},
    'Check: 36 : 48 : 60 = 3 : 4 : 5 after adding 12 to each.',
    'পৰীক্ষা: 12 যোগ কৰিলে 36 : 48 : 60 = 3 : 4 : 5।')

ROWS[48] = (
    'The ratio 5 : 3 has eight parts, so one part is 72 ÷ 8 = 9 litres and the milk is 5 × 9 = 45 litres.',
    '5 : 3 ৰ আঠ খণ্ড, এখণ্ড 9 লিটাৰ, গাখীৰ 45 লিটাৰ।',
    {'27 litres': ('it gives the water',
                   'ই পানীৰ পৰিমাণ দিয়ে'),
     '40 litres': ('it takes 5/9 of 72',
                   'ই 72 ৰ 5/9 লয়'),
     '36 litres': ('it splits the mixture equally',
                   'ই মিশ্ৰণ সমানকৈ ভাগ কৰে')},
    'Check: 45 + 27 = 72 litres.', 'পৰীক্ষা: 45 + 27 = 72 লিটাৰ।')

ROWS[49] = (
    'The ratio 4 : 1 has five parts, so one part is 45 ÷ 5 = 9 litres and the water is 1 × 9 = 9 litres.',
    '4 : 1 ৰ পাঁচ খণ্ড, এখণ্ড 9 লিটাৰ, পানী 9 লিটাৰ।',
    {'12 litres': ('it takes 4/15 of 45',
                   'ই 45 ৰ 4/15 লয়'),
     '15 litres': ('it takes 1/3 of 45',
                   'ই 45 ৰ 1/3 লয়'),
     '18 litres': ('it takes 2/5 of 45',
                   'ই 45 ৰ 2/5 লয়')},
    'Check: 36 + 9 = 45 litres.', 'পৰীক্ষা: 36 + 9 = 45 লিটাৰ।')

ROWS[50] = (
    'From 0.3A = 0.4B we get A/B = 0.4/0.3 = 4/3, so A : B is 4 : 3.',
    '0.3A = 0.4B → A/B = 4/3, গতিকে 4 : 3।',
    {'3 : 4': ('it inverts the ratio',
               'ই অনুপাত ওভোতায়'),
     '2 : 3': ('it takes the percentages as 30 and 45',
               'ই শতাংশ 30 আৰু 45 ধৰে'),
     '3 : 2': ('it inverts 2 : 3',
               'ই 2 : 3 ওভোতায়')},
    'Check: 30% of 4 equals 40% of 3.', 'পৰীক্ষা: 4 ৰ 30% = 3 ৰ 40%।')

ROWS[51] = (
    'The ratio 5 : 9 has fourteen parts, so one part is 98 ÷ 14 = 7 and the difference of four parts is 4 × 7 = 28.',
    '5 : 9 ৰ চৈধ্য খণ্ড, এখণ্ড 7, পাৰ্থক্য 4 × 7 = 28।',
    {'35': ('it gives the smaller number',
            'ই সৰু সংখ্যাটো দিয়ে'),
     '21': ('it takes three parts of 7',
            'ই 7 ৰ তিনি খণ্ড লয়'),
     '42': ('it takes six parts of 7',
            'ই 7 ৰ ছয় খণ্ড লয়')},
    'Check: 63 − 35 = 28.', 'পৰীক্ষা: 63 − 35 = 28।')

ROWS[52] = (
    'Make b the same: a : b = 2 : 3 = 8 : 12 and b : c = 4 : 5 = 12 : 15, so a : b : c is 8 : 12 : 15.',
    'b সমান কৰা: 2 : 3 = 8 : 12 আৰু 4 : 5 = 12 : 15, গতিকে 8 : 12 : 15।',
    {'2 : 3 : 5': ('it joins the first terms of both ratios',
                   'ই দুয়ো অনুপাতৰ প্ৰথম পদ যোৰায়'),
     '8 : 12 : 20': ('it multiplies c by 4 instead of 3',
                     'ই c ক 3 ৰ সলনি 4 ৰে পূৰণ কৰে'),
     '4 : 6 : 5': ('it doubles the first ratio only',
                   'ই মাথোঁ প্ৰথম অনুপাত দুগুণ কৰে')},
    'Check: 8/12 = 2/3 and 12/15 = 4/5.', 'পৰীক্ষা: 8/12 = 2/3 আৰু 12/15 = 4/5।')

ROWS[53] = (
    'Write the ages as 3k and 4k; six years ago (3k − 6)/(4k − 6) = 2/3 gives 9k − 18 = 8k − 12, so k = 6 and A is 18 years.',
    'বয়স 3k, 4k; (3k − 6)/(4k − 6) = 2/3 → 9k − 18 = 8k − 12 → k = 6, A = 18 বছৰ।',
    {'24 years': ('it gives B\'s age',
                  'ই B ৰ বয়স দিয়ে'),
     '12 years': ('it takes k = 4',
                  'ই k = 4 ধৰে'),
     '30 years': ('it takes k = 10',
                  'ই k = 10 ধৰে')},
    'Check: 12 : 18 = 2 : 3 six years ago.', 'পৰীক্ষা: ছয় বছৰ আগে 12 : 18 = 2 : 3।')

ROWS[54] = (
    'Clear the fractions: 1/2 : 1/3 : 1/4 = 6 : 4 : 3, thirteen parts in all, so A takes 5200 × 6/13 = ₹2,400.',
    'ভগ্নাংশ আঁতৰোৱা: 6 : 4 : 3, মুঠ 13 খণ্ড, A = 5200 × 6/13 = ₹2,400।',
    {'₹1,600': ('it gives B\'s share',
                'ই B ৰ ভাগ দিয়ে'),
     '₹1,200': ('it gives C\'s share',
                'ই C ৰ ভাগ দিয়ে'),
     '₹2,000': ('it splits the sum into 2.6 equal parts',
                'ই ধন 2.6 ভাগত সমান কৰে')},
    'Check: ₹2,400 + ₹1,600 + ₹1,200 = ₹5,200.', 'পৰীক্ষা: ₹2,400 + ₹1,600 + ₹1,200 = ₹5,200।')

ROWS[55] = (
    'Three parts stand for 24 boys, so one part is 8 and the whole class of five parts is 5 × 8 = 40.',
    'তিনি খণ্ড = 24, এখণ্ড 8, মুঠ পাঁচ খণ্ড = 40।',
    {'36': ('it takes 4.5 parts of 8',
            'ই 8 ৰ 4.5 খণ্ড লয়'),
     '48': ('it takes six parts of 8',
            'ই 8 ৰ ছয় খণ্ড লয়'),
     '30': ('it takes 3.75 parts of 8',
            'ই 8 ৰ 3.75 খণ্ড লয়')},
    'Check: 24 boys and 16 girls make 40 students.',
    'পৰীক্ষা: 24 ল\'ৰা আৰু 16 ছোৱালী, মুঠ 40 ছাত্ৰ।')

ROWS[56] = (
    'Make b the same: a : b = 3 : 5 = 6 : 10 and b : c = 10 : 13, so a : c is 6 : 13.',
    'b সমান কৰা: 3 : 5 = 6 : 10 আৰু b : c = 10 : 13, গতিকে a : c = 6 : 13।',
    {'3 : 13': ('it joins the first term of a : b with the last term of b : c',
                'ই a : b ৰ প্ৰথম পদ b : c ৰ শেষ পদৰ লগত যোৰায়'),
     '30 : 65': ('it leaves the product unreduced',
                 'ই গুণফল সৰল নকৰে'),
     '5 : 13': ('it cancels the 10 and keeps 5',
                'ই 10 বাতিল কৰি 5 ধৰে')},
    'Check: 6/10 = 3/5 and 10/13 stay as given.', 'পৰীক্ষা: 6/10 = 3/5 আৰু 10/13 অটুট।')

ROWS[57] = (
    'The difference is one part and it equals ₹240, so one part is ₹240 and the whole of eleven parts is 11 × 240 = ₹2,640.',
    'পাৰ্থক্য এখণ্ড = ₹240, মুঠ 11 খণ্ড = ₹2,640।',
    {'₹2,400': ('it takes ten parts of 240',
                'ই 240 ৰ দহ খণ্ড লয়'),
     '₹2,880': ('it takes twelve parts of 240',
                'ই 240 ৰ বাৰ খণ্ড লয়'),
     '₹3,000': ('it adds ₹360 to ₹2,640',
                'ই ₹2,640 ত ₹360 যোগ কৰে')},
    'Check: ₹1,200 and ₹1,440 differ by ₹240.', 'পৰীক্ষা: ₹1,200 আৰু ₹1,440 ৰ পাৰ্থক্য ₹240।')

ROWS[58] = (
    'The first car runs 240 km in 4 hours, so its speed is 60 km/h; the second is 5/4 of that, 75 km/h.',
    'প্ৰথম গাড়ীৰ গতি 240/4 = 60 km/h; দ্বিতীয়ৰ গতি 5/4 × 60 = 75 km/h।',
    {'60 km/h': ('it gives the speed of the first car',
                 'ই প্ৰথম গাড়ীৰ গতি দিয়ে'),
     '80 km/h': ('it takes 4/3 of 60',
                 'ই 60 ৰ 4/3 লয়'),
     '72 km/h': ('it takes 6/5 of 60',
                 'ই 60 ৰ 6/5 লয়')},
    'Check: 60 : 75 = 4 : 5.', 'পৰীক্ষা: 60 : 75 = 4 : 5।')

ROWS[59] = (
    'Put x = 7k and y = 5k: x² − y² = 49k² − 25k² = 24k² and x² + y² = 49k² + 25k² = 74k², so the ratio is 24 : 74 = 12 : 37.',
    'x = 7k, y = 5k: 24k² আৰু 74k², গতিকে 12 : 37।',
    {'12 : 25': ('it divides 24 by 2 but leaves 25',
                 'ই 24 ক 2 ৰে ভাগি 25 ৰখে'),
     '7 : 5': ('it repeats the given ratio',
               'ই দিয়া অনুপাতটোৱেই দিয়ে'),
     '24 : 37': ('it halves only the numerator',
                 'ই মাথোঁ লৱণক আধা কৰে')},
    'Check: 24/74 = 12/37.', 'পৰীক্ষা: 24/74 = 12/37।')

ROWS[60] = (
    'Write the numbers as 2k and 5k; their product is 10k² = 360, so k = 6 and the larger number is 5 × 6 = 30.',
    'সংখ্যা 2k, 5k; গুণফল 10k² = 360, k = 6, ডাঙৰ সংখ্যা 30।',
    {'12': ('it gives the smaller number',
            'ই সৰু সংখ্যাটো দিয়ে'),
     '24': ('it takes k = 12 for the smaller number',
            'ই সৰু সংখ্যাৰ বাবে k = 12 ধৰে'),
     '36': ('it takes 6k',
            'ই 6k ধৰে')},
    'Check: 12 × 30 = 360.', 'পৰীক্ষা: 12 × 30 = 360।')

ROWS[61] = (
    'Areas of similar squares go as the square of the side, so the side ratio is the square root of 16 : 25, that is 4 : 5.',
    'বৰ্গৰ কালি বাহুৰ বৰ্গৰ অনুপাতত, গতিকে বাহুৰ অনুপাত √16 : √25 = 4 : 5।',
    {'16 : 25': ('it repeats the area ratio as the side ratio',
                 'ই কালিৰ অনুপাতটোৱেই বাহুৰ অনুপাত দিয়ে'),
     '2 : 5': ('it takes the square root of the first term only',
               'ই মাথোঁ প্ৰথম পদৰ বৰ্গমূল লয়'),
     '8 : 25': ('it halves only the first term',
                'ই মাথোঁ প্ৰথম পদ আধা কৰে')},
    'Check: 4² : 5² = 16 : 25.', 'পৰীক্ষা: 4² : 5² = 16 : 25।')

ROWS[62] = (
    'Chain all three links: a/d = (2/3) × (4/5) × (6/7) = 48/105 = 16/35.',
    'তিনিওটো যোগ: (2/3) × (4/5) × (6/7) = 48/105 = 16/35।',
    {'2 : 7': ('it cancels the 3 with the 6 and the 5 with nothing',
               'ই 3 ক 6 ৰ লগত ভুলকৈ বাতিল কৰে'),
     '48 : 105': ('it leaves the product unreduced',
                  'ই গুণফল সৰল নকৰে'),
     '8 : 35': ('it drops the first link',
                'ই প্ৰথম যোগটো পাহৰে')},
    'Check: 2/3 × 4/5 × 6/7 = 16/35.', 'পৰীক্ষা: 2/3 × 4/5 × 6/7 = 16/35।')

ROWS[63] = (
    'The ratio 3 : 2 has five parts, so one part is 1000 ÷ 5 = ₹200 and the excess of one part is ₹200.',
    '3 : 2 ৰ পাঁচ খণ্ড, এখণ্ড ₹200, বেছি এখণ্ড = ₹200।',
    {'₹400': ('it takes the excess as two parts',
              'ই বেছি অংশ দুই খণ্ড ধৰে'),
     '₹600': ('it gives A\'s whole share',
              'ই A ৰ গোটেই ভাগ দিয়ে'),
     '₹300': ('it takes the excess as 1.5 parts',
              'ই বেছি অংশ 1.5 খণ্ড ধৰে')},
    'Check: ₹600 − ₹400 = ₹200.', 'পৰীক্ষা: ₹600 − ₹400 = ₹200।')

ROWS[64] = (
    'Eight parts stand for 40 years, so one part is 5 years and the son is 3 × 5 = 15 years.',
    'আঠ খণ্ড = 40 বছৰ, এখণ্ড 5 বছৰ, পুত্ৰ 3 × 5 = 15 বছৰ।',
    {'12 years': ('it takes 3/10 of 40',
                  'ই 40 ৰ 3/10 লয়'),
     '18 years': ('it takes 3/8 of 48',
                  'ই 48 ৰ 3/8 লয়'),
     '10 years': ('it takes a quarter of 40',
                  'ই 40 ৰ চতুৰ্থাংশ লয়')},
    'Check: 40 : 15 = 8 : 3.', 'পৰীক্ষা: 40 : 15 = 8 : 3।')

ROWS[65] = (
    'Cross-multiply 4 : 5 = 20 : x to get 4x = 100, so x = 25.',
    'বজ্ৰগুণন: 4x = 100, x = 25।',
    {'16': ('it solves 5x = 80',
            'ই 5x = 80 সমাধান কৰে'),
     '24': ('it solves 4x = 96',
            'ই 4x = 96 সমাধান কৰে'),
     '30': ('it adds 10 to the 20',
            'ই 20 ত 10 যোগ কৰে')},
    'Check: 4 : 5 = 20 : 25.', 'পৰীক্ষা: 4 : 5 = 20 : 25।')

ROWS[66] = (
    'The ratio 5 : 4 has nine parts, so one part is 36 ÷ 9 = 4 and the women are 4 × 4 = 16.',
    '5 : 4 ৰ ন খণ্ড, এখণ্ড 4, মহিলা 4 × 4 = 16।',
    {'20': ('it gives the number of men',
            'ই পুৰুষৰ সংখ্যা দিয়ে'),
     '18': ('it splits the committee equally',
            'ই সমিতি সমানকৈ ভাগ কৰে'),
     '24': ('it takes six parts of 4',
            'ই 4 ৰ ছয় খণ্ড লয়')},
    'Check: 20 + 16 = 36 members.', 'পৰীক্ষা: 20 + 16 = 36 সদস্য।')

ROWS[67] = (
    'Nine parts stand for ₹18,000, so one part is ₹2,000 and C\'s twelve parts are 12 × 2,000 = ₹24,000.',
    'ন খণ্ড = ₹18,000, এখণ্ড ₹2,000, C = 12 × 2,000 = ₹24,000।',
    {'₹21,000': ('it takes 10.5 parts of 2,000',
                 'ই 2,000 ৰ 10.5 খণ্ড লয়'),
     '₹27,000': ('it takes 13.5 parts of 2,000',
                 'ই 2,000 ৰ 13.5 খণ্ড লয়'),
     '₹20,000': ('it takes ten parts of 2,000',
                 'ই 2,000 ৰ দহ খণ্ড লয়')},
    'Check: ₹14,000 + ₹18,000 + ₹24,000 = ₹56,000 in 7 : 9 : 12.',
    'পৰীক্ষা: ₹14,000 + ₹18,000 + ₹24,000 = ₹56,000, অনুপাত 7 : 9 : 12।')

ROWS[68] = (
    'When they finish together the times are equal, so the distances are in the ratio of the speeds, 5 : 4, and B starts 1/5 of the course ahead.',
    'একে সময়ত শেষ হ\'লে দূৰত্ব গতিৰ অনুপাতত, 5 : 4, আৰু B য়ে পথৰ 1/5 আগত আৰম্ভ কৰে।',
    {'4 : 5': ('it reverses the order of the speeds',
               'ই গতিৰ ক্ৰম ওভোতায়'),
     '25 : 16': ('it squares the speeds',
                 'ই গতিৰ বৰ্গ কৰে'),
     '1 : 1': ('it assumes equal distances because the times are equal',
               'সময় সমান বাবে দূৰত্বও সমান ধৰে')},
    'Check: 5 : 4 is the ratio of the distances run.', 'পৰীক্ষা: দূৰত্বৰ অনুপাত 5 : 4।')

ROWS[69] = (
    'The ratio 5 : 6 has eleven parts, so one part is 1320 ÷ 11 = 120 and the boys are 5 × 120 = 600.',
    '5 : 6 ৰ এঘাৰ খণ্ড, এখণ্ড 120, ল\'ৰা 5 × 120 = 600।',
    {'720': ('it gives the number of girls',
             'ই ছোৱালীৰ সংখ্যা দিয়ে'),
     '660': ('it splits the school equally',
             'ই বিদ্যালয় সমানকৈ ভাগ কৰে'),
     '540': ('it takes 4.5 parts of 120',
             'ই 120 ৰ 4.5 খণ্ড লয়')},
    'Check: 600 + 720 = 1,320 students.', 'পৰীক্ষা: 600 + 720 = 1,320 ছাত্ৰ।')

ROWS[70] = (
    'Clear the fractions: 1/2 : 1/3 : 1/4 = 6 : 4 : 3, thirteen parts in all, so C takes 2600 × 3/13 = ₹600.',
    'ভগ্নাংশ আঁতৰোৱা: 6 : 4 : 3, মুঠ 13 খণ্ড, C = 2600 × 3/13 = ₹600।',
    {'₹1,200': ('it gives A\'s share',
                'ই A ৰ ভাগ দিয়ে'),
     '₹800': ('it gives B\'s share',
              'ই B ৰ ভাগ দিয়ে'),
     '₹900': ('it takes C as 4.5 parts of 200',
              'ই C ক 200 ৰ 4.5 খণ্ড ধৰে')},
    'Check: ₹1,200 + ₹800 + ₹600 = ₹2,600.', 'পৰীক্ষা: ₹1,200 + ₹800 + ₹600 = ₹2,600।')
