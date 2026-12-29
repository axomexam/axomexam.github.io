"""Reasoning for rows 0-23 of batch 1258, square root and cube root."""

ROWS = {}

ROWS[0] = (
    'A square root asks which number times itself gives 144, and 12 × 12 = 144.',
    '144 ৰ বৰ্গমূল সেই সংখ্যা যিটো নিজেৰে পূৰণ কৰিলে 144 হয়: 12 × 12 = 144।',
    {'16': ('it takes the square of 4 as 16 and reads it as a root',
            'ই 4 ৰ বৰ্গ 16 ক মূল বুলি লয়'),
     '14': ('it takes 196 as the square',
            'ই 196 ক বৰ্গ ধৰে'),
     '11': ('it takes 121 as the square',
            'ই 121 ক বৰ্গ ধৰে')},
    'Check: 12² = 144.', 'পৰীক্ষা: 12² = 144।')

ROWS[1] = (
    'The root of 225 is 15 because 15 × 15 = 225.',
    '225 ৰ মূল 15, কাৰণ 15 × 15 = 225।',
    {'25': ('it divides 225 by 9',
            'ই 225 ক 9 ৰে ভাগ কৰে'),
     '35': ('it takes 1225 as the square',
            'ই 1225 ক বৰ্গ ধৰে'),
     '45': ('it takes 2025 as the square',
            'ই 2025 ক বৰ্গ ধৰে')},
    'Check: 15² = 225.', 'পৰীক্ষা: 15² = 225।')

ROWS[2] = (
    'Pair the digits from the right, 10 | 24, and test: 32 × 32 = 1024.',
    'সোঁফালৰ পৰা অংক যোৰ কৰা, 10 | 24, আৰু পৰীক্ষা: 32 × 32 = 1024।',
    {'24': ('it takes 576 as the square',
            'ই 576 ক বৰ্গ ধৰে'),
     '36': ('it takes 1296 as the square',
            'ই 1296 ক বৰ্গ ধৰে'),
     '28': ('it takes 784 as the square',
            'ই 784 ক বৰ্গ ধৰে')},
    'Check: 32² = 1024.', 'পৰীক্ষা: 32² = 1024।')

ROWS[3] = (
    'The root of 4096 is 64, since 64 × 64 = 4096.',
    '4096 ৰ মূল 64, কাৰণ 64 × 64 = 4096।',
    {'46': ('it takes 2116 as the square',
            'ই 2116 ক বৰ্গ ধৰে'),
     '56': ('it takes 3136 as the square',
            'ই 3136 ক বৰ্গ ধৰে'),
     '66': ('it takes 4356 as the square',
            'ই 4356 ক বৰ্গ ধৰে')},
    'Check: 64² = 4096.', 'পৰীক্ষা: 64² = 4096।')

ROWS[4] = (
    'A decimal square root carries half the decimal places: 0.04 has two places, so the root has one, and 0.2 × 0.2 = 0.04.',
    'দশমিকৰ বৰ্গমূলত আধা দশমিক স্থান: 0.04 ৰ দুটা স্থান, মূলৰ এটা, 0.2 × 0.2 = 0.04।',
    {'0.02': ('it halves the decimal places twice',
              'ই দশমিক স্থান দুবাৰ আধা কৰে'),
     '0.4': ('it takes 0.16 as the square',
             'ই 0.16 ক বৰ্গ ধৰে'),
     '2': ('it drops the decimal point',
           'ই দশমিক বিন্দু পেলায়')},
    'Check: 0.2² = 0.04.', 'পৰীক্ষা: 0.2² = 0.04।')

ROWS[5] = (
    'Two decimal places in 2.25 give one in the root, and 1.5 × 1.5 = 2.25.',
    '2.25 ৰ দুটা দশমিক স্থানে মূলত এটা দিয়ে, 1.5 × 1.5 = 2.25।',
    {'15': ('it drops the decimal point',
            'ই দশমিক বিন্দু পেলায়'),
     '0.15': ('it halves the places twice',
              'ই স্থান দুবাৰ আধা কৰে'),
     '2.5': ('it takes 6.25 as the square',
             'ই 6.25 ক বৰ্গ ধৰে')},
    'Check: 1.5² = 2.25.', 'পৰীক্ষা: 1.5² = 2.25।')

ROWS[6] = (
    'The root of a fraction is the root of the top over the root of the bottom: √1 / √16 = 1/4.',
    'ভগ্নাংশৰ মূল = লৱণকৰ মূল ÷ হৰৰ মূল = 1/4।',
    {'1/8': ('it halves the denominator twice',
             'ই হৰ দুবাৰ আধা কৰে'),
     '1/2': ('it takes √4 as 2 in the denominator',
             'ই হৰত √4 ক 2 ধৰে'),
     '4': ('it inverts the fraction',
           'ই ভগ্নাংশ ওভোতায়')},
    'Check: (1/4)² = 1/16.', 'পৰীক্ষা: (1/4)² = 1/16।')

ROWS[7] = (
    'The square of 16 is 16 × 16 = 256.',
    '16 ৰ বৰ্গ 16 × 16 = 256।',
    {'128': ('it doubles 16 four times',
             'ই 16 ক চাৰিবাৰ দুগুণ কৰে'),
     '196': ('it squares 14',
             'ই 14 ৰ বৰ্গ কৰে'),
     '32': ('it doubles 16',
            'ই 16 দুগুণ কৰে')},
    'Check: 256 = 16².', 'পৰীক্ষা: 256 = 16²।')

ROWS[8] = (
    'The square of 25 is 25 × 25 = 625.',
    '25 ৰ বৰ্গ 25 × 25 = 625।',
    {'125': ('it cubes 5',
             'ই 5 ৰ ঘন কৰে'),
     '525': ('it adds 500 to the 25',
             'ই 25 ত 500 যোগ কৰে'),
     '225': ('it squares 15',
             'ই 15 ৰ বৰ্গ কৰে')},
    'Check: 625 = 25².', 'পৰীক্ষা: 625 = 25²।')

ROWS[9] = (
    'The square of 0.5 is 0.5 × 0.5 = 0.25, with two decimal places.',
    '0.5 ৰ বৰ্গ 0.25, দুটা দশমিক স্থান।',
    {'2.5': ('it multiplies 0.5 by 5',
             'ই 0.5 ক 5 ৰে পূৰণ কৰে'),
     '0.025': ('it counts three decimal places',
               'ই তিনি দশমিক স্থান গণে'),
     '1': ('it adds 0.5 and 0.5',
           'ই 0.5 আৰু 0.5 যোগ কৰে')},
    'Check: 0.25 = 0.5².', 'পৰীক্ষা: 0.25 = 0.5²।')

ROWS[10] = (
    'Take each root first: √81 = 9 and √64 = 8, so the sum is 17.',
    'প্ৰতিটো মূল: 9 আৰু 8, যোগফল 17।',
    {'145': ('it adds 81 and 64 and drops the roots',
             'ই 81 আৰু 64 যোগ কৰি মূল নলয়'),
     '15': ('it takes √64 as 6',
            'ই √64 ক 6 ধৰে'),
     '19': ('it takes √81 as 11',
            'ই √81 ক 11 ধৰে')},
    'Check: 9 + 8 = 17.', 'পৰীক্ষা: 9 + 8 = 17।')

ROWS[11] = (
    'Take each root first: √144 = 12 and √49 = 7, so the difference is 5.',
    'প্ৰতিটো মূল: 12 আৰু 7, পাৰ্থক্য 5।',
    {'7': ('it takes √144 as 14',
           'ই √144 ক 14 ধৰে'),
     '95': ('it subtracts 49 from 144 and drops the roots',
            'ই 144 ৰ পৰা 49 বিয়োগ কৰি মূল নলয়'),
     '12': ('it stops after the first root',
            'ই প্ৰথম মূলৰ পিছত ৰয়')},
    'Check: 12 − 7 = 5.', 'পৰীক্ষা: 12 − 7 = 5।')

ROWS[12] = (
    '√2 × √18 = √36 = 6, because the roots of two numbers multiply into the root of their product.',
    '√2 × √18 = √36 = 6।',
    {'36': ('it stops at the product under the root',
            'ই মূলৰ তলৰ গুণফলতে ৰয়'),
     '9': ('it takes √18 as 3√2 and adds wrongly',
           'ই √18 ক 3√2 ধৰি ভুল যোগ কৰে'),
     '20': ('it adds 2 and 18',
            'ই 2 আৰু 18 যোগ কৰে')},
    'Check: 6² = 36 = 2 × 18.', 'পৰীক্ষা: 6² = 36 = 2 × 18।')

ROWS[13] = (
    'A cube root asks which number cubed gives 729, and 9 × 9 × 9 = 729.',
    'কোন সংখ্যাৰ ঘন 729: 9 × 9 × 9 = 729।',
    {'7': ('it takes 343 as the cube',
           'ই 343 ক ঘন ধৰে'),
     '11': ('it takes 1331 as the cube',
            'ই 1331 ক ঘন ধৰে'),
     '27': ('it divides 729 by 27',
            'ই 729 ক 27 ৰে ভাগ কৰে')},
    'Check: 9³ = 729.', 'পৰীক্ষা: 9³ = 729।')

ROWS[14] = (
    'The cube root of 1331 is 11, since 11 × 11 × 11 = 1331.',
    '1331 ৰ ঘনমূল 11, কাৰণ 11³ = 1331।',
    {'13': ('it takes 2197 as the cube',
            'ই 2197 ক ঘন ধৰে'),
     '21': ('it takes 9261 as the cube',
            'ই 9261 ক ঘন ধৰে'),
     '31': ('it takes 29791 as the cube',
            'ই 29791 ক ঘন ধৰে')},
    'Check: 11³ = 1331.', 'পৰীক্ষা: 11³ = 1331।')

ROWS[15] = (
    'The cube root of 2197 is 13, since 13 × 13 × 13 = 2197.',
    '2197 ৰ ঘনমূল 13, কাৰণ 13³ = 2197।',
    {'17': ('it takes 4913 as the cube',
            'ই 4913 ক ঘন ধৰে'),
     '23': ('it takes 12167 as the cube',
            'ই 12167 ক ঘন ধৰে'),
     '11': ('it takes 1331 as the cube',
            'ই 1331 ক ঘন ধৰে')},
    'Check: 13³ = 2197.', 'পৰীক্ষা: 13³ = 2197।')

ROWS[16] = (
    'The cube root of 9261 is 21, since 21 × 21 × 21 = 9261.',
    '9261 ৰ ঘনমূল 21, কাৰণ 21³ = 9261।',
    {'31': ('it takes 29791 as the cube',
            'ই 29791 ক ঘন ধৰে'),
     '11': ('it takes 1331 as the cube',
            'ই 1331 ক ঘন ধৰে'),
     '41': ('it takes 68921 as the cube',
            'ই 68921 ক ঘন ধৰে')},
    'Check: 21³ = 9261.', 'পৰীক্ষা: 21³ = 9261।')

ROWS[17] = (
    'A decimal cube root keeps one third of the decimal places: 0.008 has three places, so the root has one, and 0.2³ = 0.008.',
    'ঘনমূলত এক তৃতীয়াংশ দশমিক স্থান: 0.008 ৰ তিনি স্থান, মূলত এটা, 0.2³ = 0.008।',
    {'0.02': ('it takes 0.000008 as the cube',
              'ই 0.000008 ক ঘন ধৰে'),
     '0.8': ('it takes 0.512 as the cube',
             'ই 0.512 ক ঘন ধৰে'),
     '0.002': ('it divides the places by three twice',
               'ই স্থান দুবাৰ তিনিৰে ভাগ কৰে')},
    'Check: 0.2³ = 0.008.', 'পৰীক্ষা: 0.2³ = 0.008।')

ROWS[18] = (
    'The cube of 12 is 12 × 12 × 12 = 1728.',
    '12 ৰ ঘন 12 × 12 × 12 = 1728।',
    {'144': ('it stops at the square',
             'ই বৰ্গতে ৰয়'),
     '1440': ('it multiplies the square by 10',
              'ই বৰ্গক 10 ৰে পূৰণ কৰে'),
     '1024': ('it takes the square of 32',
             'ই 32 ৰ বৰ্গ লয়')},
    'Check: 1728 = 12³.', 'পৰীক্ষা: 1728 = 12³।')

ROWS[19] = (
    'The cube of 20 is 20 × 20 × 20 = 8000.',
    '20 ৰ ঘন 20 × 20 × 20 = 8000।',
    {'800': ('it squares 20 and doubles',
             'ই 20 ৰ বৰ্গ দুগুণ কৰে'),
     '4000': ('it halves the true value',
              'ই শুদ্ধ মান আধা কৰে'),
     '6000': ('it multiplies 400 by 15',
              'ই 400 ক 15 ৰে পূৰণ কৰে')},
    'Check: 8000 = 20³.', 'পৰীক্ষা: 8000 = 20³।')

ROWS[20] = (
    'The cube of 0.3 is 0.3 × 0.3 × 0.3 = 0.027, with three decimal places.',
    '0.3 ৰ ঘন 0.027, তিনি দশমিক স্থান।',
    {'0.9': ('it triples 0.3',
             'ই 0.3 তিনি গুণ কৰে'),
     '0.09': ('it stops at the square',
              'ই বৰ্গতে ৰয়'),
     '0.0027': ('it counts four decimal places',
                'ই চাৰি দশমিক স্থান গণে')},
    'Check: 0.027 = 0.3³.', 'পৰীক্ষা: 0.027 = 0.3³।')

ROWS[21] = (
    'The cube root of a fraction is the root of the top over the root of the bottom: ∛8 / ∛27 = 2/3.',
    'ভগ্নাংশৰ ঘনমূল = 2/3।',
    {'4/9': ('it takes the square roots of 8 and 27 as 4 and 9',
             'ই 8 আৰু 27 ৰ বৰ্গমূল 4 আৰু 9 ধৰে'),
     '8/3': ('it takes the cube root of the denominator only',
             'ই মাথোঁ হৰৰ ঘনমূল লয়'),
     '2/9': ('it takes ∛27 as 9',
             'ই ∛27 ক 9 ধৰে')},
    'Check: (2/3)³ = 8/27.', 'পৰীক্ষা: (2/3)³ = 8/27।')

ROWS[22] = (
    'Take each root first: ∛27 = 3 and ∛64 = 4, so the sum is 7.',
    'প্ৰতিটো মূল: 3 আৰু 4, যোগফল 7।',
    {'91': ('it adds 27 and 64 and drops the roots',
            'ই 27 আৰু 64 যোগ কৰি মূল নলয়'),
     '4': ('it takes ∛27 as 1',
           'ই ∛27 ক 1 ধৰে'),
     '10': ('it takes ∛64 as 7',
            'ই ∛64 ক 7 ধৰে')},
    'Check: 3 + 4 = 7.', 'পৰীক্ষা: 3 + 4 = 7।')

ROWS[23] = (
    'Take each root first: ∛125 = 5 and ∛8 = 2, so the difference is 3.',
    'প্ৰতিটো মূল: 5 আৰু 2, পাৰ্থক্য 3।',
    {'5': ('it stops after the first root',
           'ই প্ৰথম মূলৰ পিছত ৰয়'),
     '117': ('it subtracts 8 from 125 and drops the roots',
             'ই 125 ৰ পৰা 8 বিয়োগ কৰি মূল নলয়'),
     '7': ('it adds the two roots',
           'ই দুয়ো মূল যোগ কৰে')},
    'Check: 5 − 2 = 3.', 'পৰীক্ষা: 5 − 2 = 3।')
