"""Reasoning for rows 48-70 of batch 1258, square root and cube root."""

ROWS = {}

ROWS[48] = (
    'The root of a fraction is the root of the top over the root of the bottom: √49 / √81 = 7/9.',
    'ভগ্নাংশৰ মূল = √49 ÷ √81 = 7/9।',
    {'9/7': ('it inverts the fraction',
             'ই ভগ্নাংশ ওভোতায়'),
     '49/9': ('it takes the root of the denominator only',
              'ই মাথোঁ হৰৰ মূল লয়'),
     '7/3': ('it takes √81 as 3',
             'ই √81 ক 3 ধৰে')},
    'Check: (7/9)² = 49/81.', 'পৰীক্ষা: (7/9)² = 49/81।')

ROWS[49] = (
    '108 = 2² × 3³, so only the 3 is unpaired and multiplying by 3 gives 324 = 18².',
    '108 = 2² × 3³, কেৱল 3 অযুগ্ম, গতিকে 3 ৰে পূৰণ কৰিলে 324 = 18²।',
    {'2': ('it pairs the 2s that are already paired',
           'ই ইতিমধ্যে যুগ্ম 2 ৰে পূৰণ কৰে'),
     '6': ('it adds an unpaired 2 as well',
           'ই অযুগ্ম 2 ও যোগ কৰে'),
     '9': ('it multiplies by 3² and over-pairs the 3',
           'ই 3² ৰে পূৰণ কৰে')},
    'Check: 108 × 3 = 324 = 18².', 'পৰীক্ষা: 108 × 3 = 324 = 18²।')

ROWS[50] = (
    '75 = 3 × 5², so the unpaired 3 must be supplied and 75 × 3 = 225 = 15².',
    '75 = 3 × 5², অযুগ্ম 3 যোগ কৰিব লাগে, 75 × 3 = 225 = 15²।',
    {'5': ('it pairs the 5s that are already paired',
           'ই ইতিমধ্যে যুগ্ম 5 ৰে পূৰণ কৰে'),
     '15': ('it multiplies by 3 × 5',
            'ই 3 × 5 ৰে পূৰণ কৰে'),
     '2': ('it adds a prime that is not in the number',
           'ই সংখ্যাত নথকা মৌলিক যোগ কৰে')},
    'Check: 75 × 3 = 225 = 15².', 'পৰীক্ষা: 75 × 3 = 225 = 15²।')

ROWS[51] = (
    '252 = 2² × 3² × 7, so dividing by the unpaired 7 leaves 36 = 6².',
    '252 = 2² × 3² × 7, অযুগ্ম 7 ৰে ভাগ কৰিলে 36 = 6²।',
    {'3': ('it removes a factor that is already paired',
           'ই ইতিমধ্যে যুগ্ম গুণক আঁতৰায়'),
     '2': ('it removes a factor that is already paired',
           'ই ইতিমধ্যে যুগ্ম গুণক আঁতৰায়'),
     '9': ('it divides by 3² and leaves 28',
           'ই 3² ৰে ভাগ কৰি 28 ৰাখে')},
    'Check: 252 / 7 = 36 = 6².', 'পৰীক্ষা: 252 ÷ 7 = 36 = 6²।')

ROWS[52] = (
    'The smallest three-digit square is 100 = 10² and the largest is 961 = 31², so every root is a two-digit number.',
    'তিনি অংকৰ আটাইতকৈ সৰু বৰ্গ 100 = 10², ডাঙৰ 961 = 31², গতিকে মূল সদায় দুটা অংকৰ।',
    {'1': ('it takes the root of 9 as 3',
           'ই 9 ৰ মূল 3 ধৰে'),
     '3': ('it copies the digits of the square',
           'ই বৰ্গৰ অংকৰ সংখ্যাই দিয়ে'),
     '4': ('it takes 10000 as a three-digit square',
           'ই 10000 ক তিনি অংকৰ বৰ্গ ধৰে')},
    'Check: √100 = 10 and √961 = 31.', 'পৰীক্ষা: √100 = 10 আৰু √961 = 31।')

ROWS[53] = (
    '31² = 961 and 32² = 1024, so √1000 lies between them, near 31.6.',
    '31² = 961 আৰু 32² = 1024, গতিকে √1000 ≈ 31.6।',
    {'100': ('it halves 1000 and takes a root',
             'ই 1000 আধা কৰি মূল লয়'),
     '10': ('it takes √100',
            'ই √100 লয়'),
     '316': ('it multiplies 31.6 by 10',
             'ই 31.6 ক 10 ৰে পূৰণ কৰে')},
    'Check: 31.6² = 998.56, just under 1000.', 'পৰীক্ষা: 31.6² = 998.56।')

ROWS[54] = (
    'The root of 2 is 1.4142, which is 1.41 to two decimals.',
    '√2 = 1.4142, দুটা দশমিকলৈ 1.41।',
    {'1.14': ('it transposes the digits of 1.41',
              'ই 1.41 ৰ অংক সলনি কৰে'),
     '2.41': ('it takes 2 + √2',
              'ই 2 + √2 লয়'),
     '1.73': ('it gives the root of 3',
              'ই √3 দিয়ে')},
    'Check: 1.41² = 1.9881, close to 2.', 'পৰীক্ষা: 1.41² = 1.9881।')

ROWS[55] = (
    'The root of 3 is 1.7320, which is 1.73 to two decimals.',
    '√3 = 1.7320, দুটা দশমিকলৈ 1.73।',
    {'1.37': ('it transposes the digits of 1.73',
              'ই 1.73 ৰ অংক সলনি কৰে'),
     '3.17': ('it takes 3 + √3 over ten',
              'ই 3 + √3 লয়'),
     '1.41': ('it gives the root of 2',
              'ই √2 দিয়ে')},
    'Check: 1.73² = 2.9929, close to 3.', 'পৰীক্ষা: 1.73² = 2.9929।')

ROWS[56] = (
    'The root of 5 is 2.2360, which is 2.24 to two decimals.',
    '√5 = 2.2360, দুটা দশমিকলৈ 2.24।',
    {'2.42': ('it transposes the digits of 2.24',
              'ই 2.24 ৰ অংক সলনি কৰে'),
     '5.2': ('it takes 5 + √5 over ten',
             'ই 5 + √5 লয়'),
     '2.05': ('it takes √4.2',
              'ই √4.2 লয়')},
    'Check: 2.24² = 5.0176, close to 5.', 'পৰীক্ষা: 2.24² = 5.0176।')

ROWS[57] = (
    'The cube of 2 ends in 8, so a cube ending in 8 has a root ending in 2.',
    '2 ৰ ঘন 8 ত শেষ, গতিকে 8 ত শেষ হোৱা ঘনৰ মূল 2 ত শেষ হয়।',
    {'8': ('it copies the last digit of the cube',
           'ই ঘনৰ শেষ অংকটোৱেই দিয়ে'),
     '4': ('it takes 4³ = 64, which ends in 4',
           'ই 4³ = 64 লয়'),
     '6': ('it takes 6³ = 216, which ends in 6',
           'ই 6³ = 216 লয়')},
    'Check: 2³ = 8 and 12³ = 1728.', 'পৰীক্ষা: 2³ = 8 আৰু 12³ = 1728।')

ROWS[58] = (
    'Only 5 cubed ends in 5, so the root of a cube ending in 5 ends in 5.',
    'কেৱল 5 ৰ ঘন 5 ত শেষ, গতিকে মূলও 5 ত শেষ হয়।',
    {'15': ('it takes a two-digit root for a one-digit ending',
            'ই এক অংকৰ শেষৰ বাবে দুই অংকৰ মূল লয়'),
     '25': ('it takes the square of 5',
            'ই 5 ৰ বৰ্গ লয়'),
     '0': ('it takes 0³ = 0',
           'ই 0³ = 0 লয়')},
    'Check: 5³ = 125 and 15³ = 3375.', 'পৰীক্ষা: 5³ = 125 আৰু 15³ = 3375।')

ROWS[59] = (
    'Take each root first: 12 + 5 − 3 = 14.',
    'প্ৰতিটো মূল: 12 + 5 − 3 = 14।',
    {'20': ('it adds all three roots',
            'ই তিনিওটা মূল যোগ কৰে'),
     '16': ('it subtracts 1 instead of 3',
            'ই 3 ৰ সলনি 1 বিয়োগ কৰে'),
     '8': ('it subtracts 9 instead of 3',
           'ই 3 ৰ সলনি 9 বিয়োগ কৰে')},
    'Check: 12 + 5 − 3 = 14.', 'পৰীক্ষা: 12 + 5 − 3 = 14।')

ROWS[60] = (
    'Squaring both sides of √x = 9 gives x = 81.',
    '√x = 9 ৰ দুয়োপক্ষ বৰ্গ কৰিলে x = 81।',
    {'18': ('it doubles 9',
            'ই 9 দুগুণ কৰে'),
     '3': ('it takes √9',
           'ই √9 লয়'),
     '27': ('it cubes 3',
            'ই 3 ৰ ঘন কৰে')},
    'Check: √81 = 9.', 'পৰীক্ষা: √81 = 9।')

ROWS[61] = (
    'Cubing both sides of ∛x = 6 gives x = 216.',
    '∛x = 6 ৰ দুয়োপক্ষ ঘন কৰিলে x = 216।',
    {'36': ('it squares 6',
            'ই 6 ৰ বৰ্গ কৰে'),
     '18': ('it triples 6',
            'ই 6 তিনি গুণ কৰে'),
     '66': ('it joins two 6s as digits',
            'ই দুটা 6 যোৰায়')},
    'Check: ∛216 = 6.', 'পৰীক্ষা: ∛216 = 6।')

ROWS[62] = (
    'The cubes up to 500 are 1, 8, 27, 64, 125, 216 and 343, seven in all, since 8³ = 512 is too large.',
    '500 লৈকে ঘন 1, 8, 27, 64, 125, 216, 343 — সাতটা, কাৰণ 8³ = 512 ডাঙৰ।',
    {'8': ('it counts 512 as well',
           'ই 512 ধৰে'),
     '6': ('it stops at 216',
           'ই 216 ত ৰয়'),
     '9': ('it counts 512 and 729',
           'ই 512 আৰু 729 ধৰে')},
    'Check: 7³ = 343 and 8³ = 512.', 'পৰীক্ষা: 7³ = 343 আৰু 8³ = 512।')

ROWS[63] = (
    'A number that is both a square and a cube is a sixth power, and 2⁶ = 64 is the smallest above 1.',
    'বৰ্গ আৰু ঘন দুয়ো হোৱা সংখ্যা ষষ্ঠ ঘাত, 2⁶ = 64 আটাইতকৈ সৰু।',
    {'16': ('it is a square but 2 is not a whole cube root',
            'ই বৰ্গ, কিন্তু ঘন নহয়'),
     '36': ('it is a square but not a cube',
            'ই বৰ্গ, ঘন নহয়'),
     '27': ('it is a cube but not a square',
            'ই ঘন, বৰ্গ নহয়')},
    'Check: 64 = 8² = 4³.', 'পৰীক্ষা: 64 = 8² = 4³।')

ROWS[64] = (
    'The root of 15129 is 123, since 123 × 123 = 15129.',
    '15129 ৰ মূল 123, কাৰণ 123² = 15129।',
    {'113': ('it takes 12769 as the square',
             'ই 12769 ক বৰ্গ ধৰে'),
     '133': ('it takes 17689 as the square',
             'ই 17689 ক বৰ্গ ধৰে'),
     '143': ('it takes 20449 as the square',
             'ই 20449 ক বৰ্গ ধৰে')},
    'Check: 123² = 15129.', 'পৰীক্ষা: 123² = 15129।')

ROWS[65] = (
    'The cube root of 17576 is 26, since 26 × 26 × 26 = 17576.',
    '17576 ৰ ঘনমূল 26, কাৰণ 26³ = 17576।',
    {'16': ('it takes 4096 as the cube',
            'ই 4096 ক ঘন ধৰে'),
     '36': ('it takes 46656 as the cube',
            'ই 46656 ক ঘন ধৰে'),
     '24': ('it takes 13824 as the cube',
            'ই 13824 ক ঘন ধৰে')},
    'Check: 26³ = 17576.', 'পৰীক্ষা: 26³ = 17576।')

ROWS[66] = (
    'The smallest four-digit cube is 1000 = 10³ and the largest is 9261 = 21³, so every root is a two-digit number.',
    'চাৰি অংকৰ আটাইতকৈ সৰু ঘন 1000 = 10³, ডাঙৰ 9261 = 21³, গতিকে মূল দুটা অংকৰ।',
    {'1': ('it takes the root of 1 as the model',
           'ই 1 ৰ মূলক আদৰ্শ ধৰে'),
     '3': ('it counts the digits of the cube 1000',
           'ই ঘন 1000 ৰ অংক গণে'),
     '4': ('it counts the digits of 9261',
           'ই 9261 ৰ অংক গণে')},
    'Check: ∛1000 = 10 and ∛9261 = 21.', 'পৰীক্ষা: ∛1000 = 10 আৰু ∛9261 = 21।')

ROWS[67] = (
    'The sum of the first n odd numbers is n², so the sum of the first 15 is 225 and its root is 15.',
    'প্ৰথম n অযুগ্ম সংখ্যাৰ যোগফল n², গতিকে 15² = 225, মূল 15।',
    {'25': ('it takes the sum of the first 5 odd numbers',
            'ই প্ৰথম 5 অযুগ্মৰ যোগফল লয়'),
     '45': ('it takes the sum of the first 9 odd numbers',
            'ই প্ৰথম 9 অযুগ্মৰ যোগফল লয়'),
     '5': ('it takes the root of 25',
           'ই 25 ৰ মূল লয়')},
    'Check: 225 = 15².', 'পৰীক্ষা: 225 = 15²।')

ROWS[68] = (
    'The sum of the first n odd numbers is n², so the first five give 25 and its root is 5.',
    'প্ৰথম পাঁচ অযুগ্মৰ যোগফল 25, মূল 5।',
    {'25': ('it stops at the sum',
            'ই যোগফলতে ৰয়'),
     '3': ('it takes the root of 9',
           'ই 9 ৰ মূল লয়'),
     '15': ('it takes the sum of the first three odd numbers as 15',
            'ই প্ৰথম তিনিৰ যোগফল 15 ধৰে')},
    'Check: 25 = 5².', 'পৰীক্ষা: 25 = 5²।')

ROWS[69] = (
    '44² = 1936 and 45² = 2025, so 2025 − 2000 = 25 must be added.',
    '44² = 1936, 45² = 2025, গতিকে 25 যোগ কৰিব লাগে।',
    {'44': ('it gives the root below 2000 instead of the amount to add',
            'ই 2000 তকৈ তলৰ মূল দিয়ে, যোগ কৰিবলগীয়া মান নহয়'),
     '16': ('it takes 2016 as the next square',
            'ই 2016 ক পৰৱৰ্তী বৰ্গ ধৰে'),
     '36': ('it takes 2036 as the next square',
            'ই 2036 ক পৰৱৰ্তী বৰ্গ ধৰে')},
    'Check: 2000 + 25 = 2025 = 45².', 'পৰীক্ষা: 2000 + 25 = 2025 = 45²।')

ROWS[70] = (
    'The root of 529 is 23, since 23 × 23 = 529.',
    '529 ৰ মূল 23, কাৰণ 23² = 529।',
    {'27': ('it takes 729 as the square',
            'ই 729 ক বৰ্গ ধৰে'),
     '21': ('it takes 441 as the square',
            'ই 441 ক বৰ্গ ধৰে'),
     '29': ('it takes 841 as the square',
            'ই 841 ক বৰ্গ ধৰে')},
    'Check: 23² = 529.', 'পৰীক্ষা: 23² = 529।')
