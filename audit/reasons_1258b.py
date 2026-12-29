"""Reasoning for rows 24-47 of batch 1258, square root and cube root."""

ROWS = {}

ROWS[24] = (
    'A perfect square is a whole number times itself, and 13 × 13 = 169.',
    'পূৰ্ণবৰ্গ = পূৰ্ণসংখ্যাৰ নিজেৰে পূৰণ; 13 × 13 = 169।',
    {'168': ('it is one less than 169 and not a square',
             'ই 169 ৰ এটা কম, বৰ্গ নহয়'),
     '170': ('it is one more than 169 and not a square',
             'ই 169 ৰ এটা বেছি, বৰ্গ নহয়'),
     '171': ('it lies between 13² and 14²',
             'ই 13² আৰু 14² ৰ মাজত')},
    'Check: 169 = 13².', 'পৰীক্ষা: 169 = 13²।')

ROWS[25] = (
    'The square of 21 is 441, so 441 is the perfect square in the list.',
    '21 ৰ বৰ্গ 441, গতিকে 441 পূৰ্ণবৰ্গ।',
    {'440': ('it is one less than 441',
             'ই 441 ৰ এটা কম'),
     '442': ('it is one more than 441',
             'ই 441 ৰ এটা বেছি'),
     '443': ('it lies between 21² and 22²',
             'ই 21² আৰু 22² ৰ মাজত')},
    'Check: 441 = 21².', 'পৰীক্ষা: 441 = 21²।')

ROWS[26] = (
    'A perfect cube is a whole number cubed, and 7 × 7 × 7 = 343.',
    'পূৰ্ণঘন = পূৰ্ণসংখ্যাৰ ঘন; 7³ = 343।',
    {'342': ('it is one less than 343',
             'ই 343 ৰ এটা কম'),
     '344': ('it is one more than 343',
             'ই 343 ৰ এটা বেছি'),
     '345': ('it lies between 7³ and 8³',
             'ই 7³ আৰু 8³ ৰ মাজত')},
    'Check: 343 = 7³.', 'পৰীক্ষা: 343 = 7³।')

ROWS[27] = (
    'The cube of 8 is 512, so 512 is the perfect cube here.',
    '8 ৰ ঘন 512, গতিকে 512 পূৰ্ণঘন।',
    {'511': ('it is one less than 512',
             'ই 512 ৰ এটা কম'),
     '513': ('it is one more than 512',
             'ই 512 ৰ এটা বেছি'),
     '514': ('it lies between 8³ and 9³',
             'ই 8³ আৰু 9³ ৰ মাজত')},
    'Check: 512 = 8³.', 'পৰীক্ষা: 512 = 8³।')

ROWS[28] = (
    'Zero is 0 × 0 and also 0 × 0 × 0, so it is both a perfect square and a perfect cube.',
    'শূন্য = 0 × 0 আৰু 0 × 0 × 0, গতিকে ই পূৰ্ণবৰ্গ আৰু পূৰ্ণঘন দুয়ো।',
    {'only a perfect square': ('it forgets that 0 cubed is also 0',
                               'ই 0 ৰ ঘনও 0 বুলি পাহৰে'),
     'only a perfect cube': ('it forgets that 0 squared is also 0',
                             'ই 0 ৰ বৰ্গও 0 বুলি পাহৰে'),
     'neither': ('it applies the rule "a square is positive" too widely',
                 'ই "বৰ্গ ধনাত্মক" নিয়ম অতিৰিক্তভাৱে প্ৰয়োগ কৰে')},
    'Check: 0² = 0 and 0³ = 0.', 'পৰীক্ষা: 0² = 0 আৰু 0³ = 0।')

ROWS[29] = (
    'The squares up to 100 are 1, 4, 9, 16, 25, 36, 49, 64, 81 and 100, ten in all.',
    '100 লৈকে পূৰ্ণবৰ্গ 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 — মুঠ দহটা।',
    {'9': ('it leaves out 100',
           'ই 100 বাদ দিয়ে'),
     '11': ('it counts 121 as well',
            'ই 121 ধৰে'),
     '8': ('it counts only up to 81',
           'ই 81 লৈকে গণে')},
    'Check: 10² = 100, so ten squares lie in the range.', 'পৰীক্ষা: 10² = 100, গতিকে দহটা।')

ROWS[30] = (
    'The squares near 50 are 49 = 7² and 64 = 8², so the smallest above 50 is 64.',
    '50 ৰ ওচৰৰ বৰ্গ 49 আৰু 64, গতিকে 50 ৰ ওপৰৰ আটাইতকৈ সৰু 64।',
    {'49': ('it is below 50',
            'ই 50 তকৈ সৰু'),
     '81': ('it is the next square after 64',
            'ই 64 ৰ পিছৰ বৰ্গ'),
     '36': ('it is far below 50',
            'ই 50 তকৈ বহুত সৰু')},
    'Check: 8² = 64 and 7² = 49.', 'পৰীক্ষা: 8² = 64 আৰু 7² = 49।')

ROWS[31] = (
    'Only the unit digit matters: 7 × 7 = 49, so 27² ends in 9.',
    'কেৱল একক অংক: 7 × 7 = 49, গতিকে 27² ৰ শেষ অংক 9।',
    {'7': ('it copies the unit digit of the base',
           'ই ভিত্তিৰ একক অংকটোৱেই দিয়ে'),
     '3': ('it takes 7 × 7 as 23',
           'ই 7 × 7 ক 23 ধৰে'),
     '1': ('it takes 7 × 7 as 21',
           'ই 7 × 7 ক 21 ধৰে')},
    'Check: 27² = 729.', 'পৰীক্ষা: 27² = 729।')

ROWS[32] = (
    'Only the unit digit matters: 4 × 4 = 16, so 34² ends in 6.',
    'কেৱল একক অংক: 4 × 4 = 16, গতিকে 34² ৰ শেষ অংক 6।',
    {'4': ('it copies the unit digit of the base',
           'ই ভিত্তিৰ একক অংকটোৱেই দিয়ে'),
     '8': ('it doubles the 4',
           'ই 4 দুগুণ কৰে'),
     '2': ('it takes 4 × 4 as 12',
           'ই 4 × 4 ক 12 ধৰে')},
    'Check: 34² = 1156.', 'পৰীক্ষা: 34² = 1156।')

ROWS[33] = (
    'The unit digit of a cube is the cube of the unit digit: 3 × 3 × 3 = 27, so 13³ ends in 7.',
    'ঘনৰ একক অংক = একক অংকৰ ঘন: 27, গতিকে 13³ ৰ শেষ অংক 7।',
    {'3': ('it copies the unit digit of the base',
           'ই ভিত্তিৰ একক অংকটোৱেই দিয়ে'),
     '9': ('it stops at the square 3 × 3',
           'ই 3 × 3 বৰ্গতে ৰয়'),
     '1': ('it takes 27 as 21',
           'ই 27 ক 21 ধৰে')},
    'Check: 13³ = 2197.', 'পৰীক্ষা: 13³ = 2197।')

ROWS[34] = (
    'The squares 0 to 9 end in 0, 1, 4, 9, 6, 5, 6, 9, 4 and 1, so 8 never appears as the last digit of a square.',
    '0 ৰ পৰা 9 লৈ বৰ্গৰ শেষ অংক 0, 1, 4, 9, 6, 5, 6, 9, 4, 1, গতিকে 8 কেতিয়াও নাহে।',
    {'4': ('it is the square of 2 and 8',
           'ই 2 আৰু 8 ৰ বৰ্গৰ শেষ অংক'),
     '9': ('it is the square of 3 and 7',
           'ই 3 আৰু 7 ৰ বৰ্গৰ শেষ অংক'),
     '6': ('it is the square of 4 and 6',
           'ই 4 আৰু 6 ৰ বৰ্গৰ শেষ অংক')},
    'Check: no digit squared ends in 8.', 'পৰীক্ষা: কোনো অংকৰ বৰ্গ 8 ত শেষ নহয়।')

ROWS[35] = (
    'Only the unit digit matters: 6 × 6 = 36, so a number ending in 6 squares to a number ending in 6.',
    'কেৱল একক অংক: 6 × 6 = 36, গতিকে শেষ অংক 6 থাকে।',
    {'4': ('it takes 6 × 6 as 24',
           'ই 6 × 6 ক 24 ধৰে'),
     '2': ('it doubles the 6',
           'ই 6 দুগুণ কৰে'),
     '8': ('it takes 6 × 6 as 28',
           'ই 6 × 6 ক 28 ধৰে')},
    'Check: 16² = 256 and 36² = 1296 both end in 6.', 'পৰীক্ষা: 16² = 256, 36² = 1296।')

ROWS[36] = (
    '200² = 40000, so the square of 200 ends in four zeros, twice the two zeros of 200.',
    '200² = 40000, গতিকে চাৰিটা শূন্য।',
    {'2': ('it copies the zeros of 200',
           'ই 200 ৰ শূন্যৰ সংখ্যাই দিয়ে'),
     '3': ('it adds only one zero',
           'ই মাথোঁ এটা শূন্য যোগ কৰে'),
     '6': ('it triples the zeros',
           'ই শূন্য তিনি গুণ কৰে')},
    'Check: 40000 has four zeros.', 'পৰীক্ষা: 40000 ত চাৰিটা শূন্য।')

ROWS[37] = (
    'Four decimal places in 0.0009 give two in the root, and 0.03 × 0.03 = 0.0009.',
    '0.0009 ৰ চাৰি স্থানে মূলত দুটা দিয়ে, 0.03² = 0.0009।',
    {'0.3': ('it takes 0.09 as the square',
             'ই 0.09 ক বৰ্গ ধৰে'),
     '0.003': ('it halves the places twice',
               'ই স্থান দুবাৰ আধা কৰে'),
     '0.09': ('it takes 0.0081 as the square',
              'ই 0.0081 ক বৰ্গ ধৰে')},
    'Check: 0.03² = 0.0009.', 'পৰীক্ষা: 0.03² = 0.0009।')

ROWS[38] = (
    'The root of 1764 is 42, since 42 × 42 = 1764.',
    '1764 ৰ মূল 42, কাৰণ 42² = 1764।',
    {'44': ('it takes 1936 as the square',
            'ই 1936 ক বৰ্গ ধৰে'),
     '38': ('it takes 1444 as the square',
            'ই 1444 ক বৰ্গ ধৰে'),
     '48': ('it takes 2304 as the square',
            'ই 2304 ক বৰ্গ ধৰে')},
    'Check: 42² = 1764.', 'পৰীক্ষা: 42² = 1764।')

ROWS[39] = (
    'The root of 2025 is 45, since 45 × 45 = 2025.',
    '2025 ৰ মূল 45, কাৰণ 45² = 2025।',
    {'35': ('it takes 1225 as the square',
            'ই 1225 ক বৰ্গ ধৰে'),
     '55': ('it takes 3025 as the square',
            'ই 3025 ক বৰ্গ ধৰে'),
     '25': ('it takes 625 as the square',
            'ই 625 ক বৰ্গ ধৰে')},
    'Check: 45² = 2025.', 'পৰীক্ষা: 45² = 2025।')

ROWS[40] = (
    'The root of 9801 is 99, since 99 × 99 = 9801.',
    '9801 ৰ মূল 99, কাৰণ 99² = 9801।',
    {'89': ('it takes 7921 as the square',
            'ই 7921 ক বৰ্গ ধৰে'),
     '101': ('it takes 10201 as the square',
             'ই 10201 ক বৰ্গ ধৰে'),
     '91': ('it takes 8281 as the square',
            'ই 8281 ক বৰ্গ ধৰে')},
    'Check: 99² = 9801.', 'পৰীক্ষা: 99² = 9801।')

ROWS[41] = (
    'The root of 3481 is 59, since 59 × 59 = 3481.',
    '3481 ৰ মূল 59, কাৰণ 59² = 3481।',
    {'61': ('it takes 3721 as the square',
            'ই 3721 ক বৰ্গ ধৰে'),
     '49': ('it takes 2401 as the square',
            'ই 2401 ক বৰ্গ ধৰে'),
     '69': ('it takes 4761 as the square',
            'ই 4761 ক বৰ্গ ধৰে')},
    'Check: 59² = 3481.', 'পৰীক্ষা: 59² = 3481।')

ROWS[42] = (
    'The root of 11025 is 105, since 105 × 105 = 11025.',
    '11025 ৰ মূল 105, কাৰণ 105² = 11025।',
    {'115': ('it takes 13225 as the square',
             'ই 13225 ক বৰ্গ ধৰে'),
     '95': ('it takes 9025 as the square',
            'ই 9025 ক বৰ্গ ধৰে'),
     '125': ('it takes 15625 as the square',
             'ই 15625 ক বৰ্গ ধৰে')},
    'Check: 105² = 11025.', 'পৰীক্ষা: 105² = 11025।')

ROWS[43] = (
    'The root of 1296 is 36, since 36 × 36 = 1296.',
    '1296 ৰ মূল 36, কাৰণ 36² = 1296।',
    {'46': ('it takes 2116 as the square',
            'ই 2116 ক বৰ্গ ধৰে'),
     '26': ('it takes 676 as the square',
            'ই 676 ক বৰ্গ ধৰে'),
     '56': ('it takes 3136 as the square',
            'ই 3136 ক বৰ্গ ধৰে')},
    'Check: 36² = 1296.', 'পৰীক্ষা: 36² = 1296।')

ROWS[44] = (
    'The root of 6561 is 81, since 81 × 81 = 6561.',
    '6561 ৰ মূল 81, কাৰণ 81² = 6561।',
    {'71': ('it takes 5041 as the square',
            'ই 5041 ক বৰ্গ ধৰে'),
     '91': ('it takes 8281 as the square',
            'ই 8281 ক বৰ্গ ধৰে'),
     '61': ('it takes 3721 as the square',
            'ই 3721 ক বৰ্গ ধৰে')},
    'Check: 81² = 6561.', 'পৰীক্ষা: 81² = 6561।')

ROWS[45] = (
    'Take each root first: √625 = 25 and √16 = 4, so the product is 100.',
    'প্ৰতিটো মূল: 25 আৰু 4, গুণফল 100।',
    {'80': ('it takes √625 as 20',
            'ই √625 ক 20 ধৰে'),
     '50': ('it adds the two roots as 25 + 25',
            'ই 25 + 25 কৰে'),
     '120': ('it takes √625 as 30',
             'ই √625 ক 30 ধৰে')},
    'Check: 25 × 4 = 100.', 'পৰীক্ষা: 25 × 4 = 100।')

ROWS[46] = (
    'Four decimal places in 0.0081 give two in the root, and 0.09 × 0.09 = 0.0081.',
    '0.0081 ৰ চাৰি স্থানে মূলত দুটা দিয়ে, 0.09² = 0.0081।',
    {'0.9': ('it takes 0.81 as the square',
             'ই 0.81 ক বৰ্গ ধৰে'),
     '0.009': ('it halves the places twice',
               'ই স্থান দুবাৰ আধা কৰে'),
     '0.3': ('it takes 0.09 as the square',
             'ই 0.09 ক বৰ্গ ধৰে')},
    'Check: 0.09² = 0.0081.', 'পৰীক্ষা: 0.09² = 0.0081।')

ROWS[47] = (
    'Two decimal places in 6.25 give one in the root, and 2.5 × 2.5 = 6.25.',
    '6.25 ৰ দুটা স্থানে মূলত এটা দিয়ে, 2.5² = 6.25।',
    {'25': ('it drops the decimal point',
            'ই দশমিক বিন্দু পেলায়'),
     '0.25': ('it halves the places twice',
              'ই স্থান দুবাৰ আধা কৰে'),
     '3.5': ('it takes 12.25 as the square',
             'ই 12.25 ক বৰ্গ ধৰে')},
    'Check: 2.5² = 6.25.', 'পৰীক্ষা: 2.5² = 6.25।')
