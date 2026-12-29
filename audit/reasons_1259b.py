"""Reasoning for rows 24-47 of batch 1259, surds and indices."""

ROWS = {}

ROWS[24] = (
    'Ten to the fifth power is a 1 followed by five zeros: 100000.',
    '10⁵ = 1 ৰ পিছত পাঁচটা শূন্য: 100000।',
    {'10000': ('it uses four zeros (10^4)',
               'ই চাৰিটা শূন্য লয় (10⁴)'),
     '1000000': ('it uses six zeros (10^6)',
                 'ই ছয়টা শূন্য লয় (10⁶)'),
     '1000': ('it uses three zeros (10^3)',
              'ই তিনিটা শূন্য লয় (10³)')},
    'Check: 10^5 = 100000.', 'পৰীক্ষা: 10⁵ = 100000।')

ROWS[25] = (
    'When powers of x are multiplied the indices add: 5 + (−3) = 2, so the result is x^2.',
    'ঘাতক যোগ হয়: 5 + (−3) = 2, গতিকে x²।',
    {'x^8': ('it adds 5 and 3 and drops the minus',
             'ই 5 আৰু 3 যোগ কৰি ঋণ চিহ্ন পেলায়'),
     'x^−15': ('it multiplies the indices',
               'ই ঘাতক পূৰণ কৰে'),
     'x^−2': ('it subtracts 5 − 3 in the wrong order',
              'ই 5 − 3 ওলোটা ধৰে')},
    'Check: 5 − 3 = 2, so x^2.', 'পৰীক্ষা: 5 − 3 = 2, গতিকে x²।')

ROWS[26] = (
    'Split the radicand into a square factor and the rest: √8 = √4 × √2 = 2√2.',
    'বৰ্গ গুণকত ভাঙি: √8 = √4 × √2 = 2√2।',
    {'4√2': ('it takes the square root of 8 as 4',
             'ই √8 ক 4 ধৰে'),
     '2√4': ('it leaves 4 under the root, which is not simplest',
             'ই 4 মূলৰ তলত ৰাখে'),
     '8√2': ('it keeps 8 outside',
             'ই 8 বাহিৰত ৰাখে')},
    'Check: (2√2)² = 4 × 2 = 8.', 'পৰীক্ষা: (2√2)² = 8।')

ROWS[27] = (
    'The largest square factor of 12 is 4, so √12 = √4 × √3 = 2√3.',
    '12 ৰ ডাঙৰ বৰ্গ গুণক 4, গতিকে 2√3।',
    {'3√2': ('it takes the square factor as 9',
             'ই বৰ্গ গুণক 9 ধৰে'),
     '4√3': ('it takes √4 as 4',
             'ই √4 ক 4 ধৰে'),
     '6√2': ('it takes the factor 6 outside',
             'ই 6 বাহিৰলৈ লয়')},
    'Check: (2√3)² = 4 × 3 = 12.', 'পৰীক্ষা: (2√3)² = 12।')

ROWS[28] = (
    'The largest square factor of 18 is 9, so √18 = 3 × √2 = 3√2.',
    '18 ৰ বৰ্গ গুণক 9, গতিকে 3√2।',
    {'2√3': ('it mixes the factors 4 and 3',
             'ই 4 আৰু 3 ৰ গুণক মিলায়'),
     '6√3': ('it takes the factor 6 outside',
             'ই 6 বাহিৰলৈ লয়'),
     '9√2': ('it keeps 9 outside without taking its root',
             'ই 9 ৰ মূল নলৈ বাহিৰত ৰাখে')},
    'Check: (3√2)² = 9 × 2 = 18.', 'পৰীক্ষা: (3√2)² = 18।')

ROWS[29] = (
    'The largest square factor of 32 is 16, so √32 = 4√2.',
    '32 ৰ বৰ্গ গুণক 16, গতিকে 4√2।',
    {'2√8': ('8 under the root is not simplest',
             '8 মূলৰ তলত সৰল নহয়'),
     '8√2': ('it takes √32 as 8',
             'ই √32 ক 8 ধৰে'),
     '16√2': ('it takes 16 outside without its root',
              'ই 16 ৰ মূল নলয়')},
    'Check: (4√2)² = 16 × 2 = 32.', 'পৰীক্ষা: (4√2)² = 32।')

ROWS[30] = (
    'The largest square factor of 50 is 25, so √50 = 5√2.',
    '50 ৰ বৰ্গ গুণক 25, গতিকে 5√2।',
    {'2√5': ('it puts the 2 outside and the 5 inside the wrong way',
             'ই 2 আৰু 5 ৰ স্থান সলাই দিয়ে'),
     '10√5': ('it takes 10 outside',
              'ই 10 বাহিৰলৈ লয়'),
     '25√2': ('it keeps 25 outside without its root',
              'ই 25 ৰ মূল নলয়')},
    'Check: (5√2)² = 25 × 2 = 50.', 'পৰীক্ষা: (5√2)² = 50।')

ROWS[31] = (
    'The largest square factor of 75 is 25, so √75 = 5√3.',
    '75 ৰ বৰ্গ গুণক 25, গতিকে 5√3।',
    {'3√5': ('it swaps the outside and inside numbers',
             'ই বাহিৰ আৰু ভিতৰৰ সংখ্যা সলনি কৰে'),
     '15√3': ('it takes 15 outside',
              'ই 15 বাহিৰলৈ লয়'),
     '25√3': ('it keeps 25 outside without its root',
              'ই 25 ৰ মূল নলয়')},
    'Check: (5√3)² = 25 × 3 = 75.', 'পৰীক্ষা: (5√3)² = 75।')

ROWS[32] = (
    'Roots of two numbers multiply into the root of their product: √2 × √8 = √16 = 4.',
    'মূলৰ গুণফল = গুণফলৰ মূল: √16 = 4।',
    {'16': ('it stops at the product under the root',
            'ই মূলৰ তলৰ গুণফলতে ৰয়'),
     '6': ('it adds 2 and 8 and takes half',
           'ই 2 আৰু 8 যোগ কৰি আধা কৰে'),
     '8': ('it copies the larger radicand',
           'ই ডাঙৰ ৰেডিকেণ্ডটোৱেই দিয়ে')},
    'Check: 4² = 16 = 2 × 8.', 'পৰীক্ষা: 4² = 16 = 2 × 8।')

ROWS[33] = (
    '√3 × √12 = √36 = 6.',
    '√3 × √12 = √36 = 6।',
    {'36': ('it stops at the product under the root',
            'ই মূলৰ তলৰ গুণফলতে ৰয়'),
     '4': ('it takes √12 as 4√3 and simplifies wrongly',
           'ই √12 ক 4√3 ধৰি ভুল সৰল কৰে'),
     '9': ('it adds 3 and 12 and takes half',
           'ই 3 আৰু 12 যোগ কৰি আধা কৰে')},
    'Check: 6² = 36 = 3 × 12.', 'পৰীক্ষা: 6² = 36 = 3 × 12।')

ROWS[34] = (
    '√5 × √20 = √100 = 10.',
    '√5 × √20 = √100 = 10।',
    {'100': ('it stops at the product under the root',
             'ই মূলৰ তলৰ গুণফলতে ৰয়'),
     '5': ('it copies the smaller radicand',
           'ই সৰু ৰেডিকেণ্ডটোৱেই দিয়ে'),
     '20': ('it copies the larger radicand',
            'ই ডাঙৰ ৰেডিকেণ্ডটোৱেই দিয়ে')},
    'Check: 10² = 100 = 5 × 20.', 'পৰীক্ষা: 10² = 100 = 5 × 20।')

ROWS[35] = (
    'Different radicands simply go under one root: √2 × √3 = √6.',
    'বেলেগ ৰেডিকেণ্ড একে মূলৰ তলত যায়: √6।',
    {'6': ('it drops the root sign',
           'ই মূল চিহ্ন পেলায়'),
     '√5': ('it adds 2 and 3 under the root',
            'ই মূলৰ তলত 2 আৰু 3 যোগ কৰে'),
     '2√3': ('it doubles the second surd',
             'ই দ্বিতীয় কৰণীক দুগুণ কৰে')},
    'Check: (√6)² = 6 = 2 × 3.', 'পৰীক্ষা: (√6)² = 6।')

ROWS[36] = (
    'Simplify first: √18 = 3√2 and √8 = 2√2, so the sum is 5√2.',
    'আগে সৰল কৰা: 3√2 + 2√2 = 5√2।',
    {'√26': ('it adds the radicands and drops the outside numbers',
             'ই ৰেডিকেণ্ড যোগ কৰি বাহিৰৰ সংখ্যা পেলায়'),
     '6√2': ('it adds 3 + 2 and doubles',
             'ই 3 + 2 দুগুণ কৰে'),
     '5√3': ('it simplifies √18 as 3√3',
             'ই √18 ক 3√3 ধৰে')},
    'Check: 5√2 = 7.07 and 3√2 + 2√2 agrees.', 'পৰীক্ষা: 3√2 + 2√2 = 5√2।')

ROWS[37] = (
    'Simplify first: √50 = 5√2 and √18 = 3√2, so the difference is 2√2.',
    'আগে সৰল: 5√2 − 3√2 = 2√2।',
    {'√32': ('it subtracts the radicands and drops the outside numbers',
             'ই ৰেডিকেণ্ড বিয়োগ কৰি বাহিৰৰ সংখ্যা পেলায়'),
     '8√2': ('it adds the outside numbers instead of subtracting',
             'ই বিয়োগ কৰাৰ সলনি যোগ কৰে'),
     '2√3': ('it simplifies √50 as 5√3',
             'ই √50 ক 5√3 ধৰে')},
    'Check: 2√2 = 2.83 and 7.07 − 4.24 agrees.', 'পৰীক্ষা: 5√2 − 3√2 = 2√2।')

ROWS[38] = (
    'Surds with the same radicand add by their coefficients: 2 + 3 = 5, so the sum is 5√3.',
    'একেই ৰেডিকেণ্ডৰ কৰণীত সহগ যোগ হয়: 5√3।',
    {'5√6': ('it multiplies the radicands',
             'ই ৰেডিকেণ্ড পূৰণ কৰে'),
     '6√3': ('it adds the coefficients as 3 + 3',
             'ই সহগ 3 + 3 কৰে'),
     '√15': ('it multiplies the coefficients by the radicand',
             'ই সহগক ৰেডিকেণ্ডৰে পূৰণ কৰে')},
    'Check: 5√3 = 8.66 and 3.46 + 5.20 agrees.', 'পৰীক্ষা: 2√3 + 3√3 = 5√3।')

ROWS[39] = (
    'Surds with the same radicand subtract by their coefficients: 5 − 2 = 3, so the answer is 3√2.',
    'একেই ৰেডিকেণ্ডৰ কৰণীত সহগ বিয়োগ: 3√2।',
    {'3√4': ('it subtracts the radicands as well',
             'ই ৰেডিকেণ্ডও বিয়োগ কৰে'),
     '7√2': ('it adds the coefficients instead of subtracting',
             'ই যোগ কৰে'),
     '√6': ('it multiplies the coefficients by the radicand',
            'ই সহগক ৰেডিকেণ্ডৰে পূৰণ কৰে')},
    'Check: 3√2 = 4.24 and 7.07 − 2.83 agrees.', 'পৰীক্ষা: 5√2 − 2√2 = 3√2।')

ROWS[40] = (
    'The root of a fraction is the root of the top over the root of the bottom: √16 / √25 = 4/5.',
    'ভগ্নাংশৰ মূল = √16 ÷ √25 = 4/5।',
    {'2/5': ('it takes √16 as 2',
             'ই √16 ক 2 ধৰে'),
     '8/5': ('it takes √16 as 8',
             'ই √16 ক 8 ধৰে'),
     '4/25': ('it takes the root of the denominator only',
              'ই মাথোঁ হৰৰ মূল লয়')},
    'Check: (4/5)² = 16/25.', 'পৰীক্ষা: (4/5)² = 16/25।')

ROWS[41] = (
    'Multiply top and bottom by √2: 1/√2 = √2/2, and the denominator is now rational.',
    'ওপৰ-তল √2 ৰে পূৰণ: √2/2, হৰ পৰিমেয় হ\'ল।',
    {'2/√2': ('it puts the 2 above the root and leaves the root below',
              'ই 2 ওপৰত ৰাখি মূল তলত এৰে'),
     '1/2': ('it drops the root from the numerator',
             'ই লৱণকৰ পৰা মূল পেলায়'),
     '√2': ('it drops the denominator altogether',
            'ই হৰ পেলায়')},
    'Check: √2/2 × √2 = 1, so the value is unchanged.', 'পৰীক্ষা: √2/2 = 1/√2।')

ROWS[42] = (
    'Multiply top and bottom by √3: 1/√3 = √3/3.',
    'ওপৰ-তল √3 ৰে পূৰণ: √3/3।',
    {'3/√3': ('it puts the 3 above the root',
              'ই 3 ওপৰত ৰাখে'),
     '1/3': ('it drops the root from the numerator',
             'ই লৱণকৰ পৰা মূল পেলায়'),
     '√3': ('it drops the denominator',
            'ই হৰ পেলায়')},
    'Check: √3/3 = 0.577 and 1/√3 = 0.577.', 'পৰীক্ষা: √3/3 = 0.577 = 1/√3।')

ROWS[43] = (
    'Multiply by the conjugate √2 − 1 over itself: the denominator becomes 2 − 1 = 1, so the answer is √2 − 1.',
    'সংযোজী √2 − 1 ৰে পূৰণ: হৰ 2 − 1 = 1, গতিকে √2 − 1।',
    {'√2+1': ('it multiplies by the same expression instead of the conjugate',
              'ই সংযোজী নহৈ একেই ৰাশিৰে পূৰণ কৰে'),
     '1−√2': ('it reverses the order of the terms',
              'ই পদৰ ক্ৰম ওলোটা কৰে'),
     '2−√2': ('it subtracts √2 from 2',
              'ই 2 ৰ পৰা √2 বিয়োগ কৰে')},
    'Check: (√2 − 1)(√2 + 1) = 2 − 1 = 1.', 'পৰীক্ষা: (√2 − 1)(√2 + 1) = 1।')

ROWS[44] = (
    'Multiply by the conjugate √3 + 1: the denominator becomes 3 − 1 = 2, so the answer is (√3 + 1)/2.',
    'সংযোজী √3 + 1 ৰে পূৰণ: হৰ 2, গতিকে (√3 + 1)/2।',
    {'(√3−1)/2': ('it multiplies by the same expression, not the conjugate',
                  'ই সংযোজী নহৈ একেই ৰাশি লয়'),
     '√3+1': ('it forgets to divide by the 2 the conjugate produces',
              'ই 2 ৰে ভাগ কৰিব পাহৰে'),
     '2(√3+1)': ('it multiplies by 2 instead of dividing',
                 'ই ভাগৰ সলনি 2 ৰে পূৰণ কৰে')},
    'Check: (√3 − 1)(√3 + 1) = 3 − 1 = 2.', 'পৰীক্ষা: (√3 − 1)(√3 + 1) = 2।')

ROWS[45] = (
    'Multiply by the conjugate √5 + √3: the denominator becomes 5 − 3 = 2, which cancels the 2 on top, leaving √5 + √3.',
    'সংযোজী √5 + √3 ৰে পূৰণ: হৰ 2, ওপৰৰ 2 তাক কটা যায়, গতিকে √5 + √3।',
    {'√5−√3': ('it multiplies by the same expression, not the conjugate',
               'ই সংযোজী নহৈ একেই ৰাশি লয়'),
     '2(√5−√3)': ('it multiplies by 2 instead of dividing',
                  'ই ভাগৰ সলনি 2 ৰে পূৰণ কৰে'),
     '(√5+√3)/2': ('it keeps the denominator 2 that the 2 on top cancels',
                   'ই ওপৰৰ 2 ৰে কটা নাযায়')},
    'Check: (√5 − √3)(√5 + √3) = 5 − 3 = 2.', 'পৰীক্ষা: (√5 − √3)(√5 + √3) = 2।')

ROWS[46] = (
    'Multiply by the conjugate √7 − √5: the denominator becomes 7 − 5 = 2, so the answer is (√7 − √5)/2.',
    'সংযোজী √7 − √5 ৰে পূৰণ: হৰ 2, গতিকে (√7 − √5)/2।',
    {'(√7+√5)/2': ('it multiplies by the same expression, not the conjugate',
                   'ই সংযোজী নহৈ একেই ৰাশি লয়'),
     '√7−√5': ('it forgets the 2 the conjugate produces',
               'ই 2 পাহৰে'),
     '2(√7−√5)': ('it multiplies by 2 instead of dividing',
                  'ই ভাগৰ সলনি পূৰণ কৰে')},
    'Check: (√7 + √5)(√7 − √5) = 7 − 5 = 2.', 'পৰীক্ষা: (√7 + √5)(√7 − √5) = 2।')

ROWS[47] = (
    'A conjugate keeps the terms and flips the sign between them, so √3 − √2 is the conjugate of √3 + √2.',
    'সংযোজীত পদ একেই ৰাখি মাজৰ চিহ্ন ওলোটা কৰে: √3 − √2।',
    {'√2−√3': ('it flips the sign and the order of the terms',
               'ই চিহ্ন আৰু ক্ৰম দুয়ো সলায়'),
     '−√3−√2': ('it changes the sign of both terms',
                'ই দুয়ো পদৰ চিহ্ন সলায়'),
     '√3+√2': ('it copies the expression unchanged',
               'ই ৰাশি অটুট ৰাখে')},
    'Check: (√3 + √2)(√3 − √2) = 3 − 2 = 1.', 'পৰীক্ষা: (√3 + √2)(√3 − √2) = 1।')
