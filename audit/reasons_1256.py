"""Reasoning for every row of batch 1256, simplification and BODMAS.

Each entry is (rule_en, rule_as, {option_en: (why_en, why_as)}, check_en, check_as).
The rule names the order of operations used (brackets, then of, then divide and multiply left to right,
then add and subtract left to right) and the per-option sentence names the wrong order that produces
that number.
"""

ROWS = {}

ROWS[0] = (
    'Multiplication and division come before addition and subtraction: 4 × 2 = 8 and 6 ÷ 3 = 2, so 8 + 8 − 2 = 14.',
    'পূৰণ আৰু হৰণ আগে: 4 × 2 = 8, 6 ÷ 3 = 2, গতিকে 8 + 8 − 2 = 14।',
    {'16': ('it adds 8 + 4 + 2 + 6 and then takes 6 off wrongly',
            'ই 8 + 4 + 2 + 6 যোগ কৰি 6 বিয়োগ কৰে'),
     '10': ('it subtracts before dividing: 8 + 8 − 6 = 10 with the 3 ignored',
            'ই হৰণৰ আগে বিয়োগ কৰি 3 পাহৰে'),
     '12': ('it works strictly left to right: (8 + 4) × 2 = 24, then 24 − 6 = 18 is not used either',
            'ই কেৱল বাওঁৰ পৰা সোঁলৈ কৰি 8 + 4 = 12 লয়')},
    'Check: 8 + 8 − 2 = 14.', 'পৰীক্ষা: 8 + 8 − 2 = 14।')

ROWS[1] = (
    'Brackets first: 12 − 8 = 4, then 3 × 4 = 12, so 5 + 12 − 6 = 11.',
    'প্ৰথমে বন্ধনী: 12 − 8 = 4, তাৰ পিছত 3 × 4 = 12, গতিকে 5 + 12 − 6 = 11।',
    {'17': ('it takes 12 − 8 as 4 but then adds the 6 instead of subtracting',
            'ই 12 − 8 = 4 লৈ 6 বিয়োগ নকৰি যোগ কৰে'),
     '5': ('it subtracts both the 4 and the 6 from 15',
           'ই 15 ৰ পৰা 4 আৰু 6 দুয়ো বিয়োগ কৰে'),
     '23': ('it adds 3 × 12 first and ignores the bracket',
            'ই বন্ধনী পাহৰি 3 × 12 যোগ কৰে')},
    'Check: 5 + 12 − 6 = 11.', 'পৰীক্ষা: 5 + 12 − 6 = 11।')

ROWS[2] = (
    'Division and multiplication first, left to right: 24 ÷ 6 = 4 and 4 × 3 = 12, so 4 + 12 − 5 = 11.',
    'প্ৰথমে হৰণ আৰু পূৰণ, বাওঁৰ পৰা সোঁলৈ: 4 আৰু 12, গতিকে 4 + 12 − 5 = 11।',
    {'13': ('it adds 24 ÷ 6 as 4 and then counts the 3 twice',
            'ই 3 ক দুবাৰ গণে'),
     '17': ('it adds 4 + 3 × 3 + 4 instead of 4 + 12 − 5',
            'ই 4 + 12 − 5 ৰ সলনি 4 + 9 + 4 কৰে'),
     '9': ('it subtracts the 5 from 4 before adding 12',
           'ই 12 যোগ কৰাৰ আগে 4 ৰ পৰা 5 বিয়োগ কৰে')},
    'Check: 4 + 12 − 5 = 11.', 'পৰীক্ষা: 4 + 12 − 5 = 11।')

ROWS[3] = (
    'Multiply and divide before adding or subtracting: 4 × 3 = 12 and 24 ÷ 8 = 3, so 18 − 12 + 3 = 9.',
    'পূৰণ আৰু হৰণ আগে: 12 আৰু 3, গতিকে 18 − 12 + 3 = 9।',
    {'15': ('it adds 3 instead of subtracting 12 and keeps the sign wrong twice',
            'ই 12 বিয়োগ নকৰি যোগ কৰে'),
     '3': ('it subtracts 18 − 12 − 3',
           'ই 18 − 12 − 3 কৰে'),
     '12': ('it subtracts 24 ÷ 8 from 12',
            'ই 12 ৰ পৰা 24 ÷ 8 বিয়োগ কৰে')},
    'Check: 18 − 12 + 3 = 9.', 'পৰীক্ষা: 18 − 12 + 3 = 9।')

ROWS[4] = (
    'Two divisions in a row go left to right: 50 ÷ 5 = 10 and 10 ÷ 2 = 5.',
    'দুটা হৰণ বাওঁৰ পৰা সোঁলৈ: 50 ÷ 5 = 10, 10 ÷ 2 = 5।',
    {'20': ('it multiplies instead of dividing the second time',
            'ই দ্বিতীয়বাৰ হৰণ নকৰি পূৰণ কৰে'),
     '2': ('it divides 5 by 2 first and then 50 by 2.5',
           'ই প্ৰথমে 5 ক 2 ৰে ভাগ কৰে'),
     '10': ('it stops after the first division',
            'ই প্ৰথম হৰণৰ পিছত ৰয়')},
    'Check: 10 ÷ 2 = 5.', 'পৰীক্ষা: 10 ÷ 2 = 5।')

ROWS[5] = (
    'Division and multiplication have equal rank, so work left to right: 72 ÷ 8 = 9 and 9 × 3 = 27.',
    'হৰণ আৰু পূৰণ সমান, গতিকে বাওঁৰ পৰা সোঁলৈ: 9 × 3 = 27।',
    {'3': ('it multiplies 8 × 3 first and then divides',
           'ই প্ৰথমে 8 × 3 কৰি পিছত হৰণ কৰে'),
     '9': ('it stops after the division',
           'ই হৰণৰ পিছত ৰয়'),
     '192': ('it multiplies 72 by 3 and divides by 8 in the wrong order',
             'ই 72 ক 3 ৰে পূৰণ কৰি ভুল ক্ৰমত 8 ৰে ভাগ কৰে')},
    'Check: 9 × 3 = 27.', 'পৰীক্ষা: 9 × 3 = 27।')

ROWS[6] = (
    'Both products are worked out before the subtraction: 6 × 8 = 48 and 4 × 9 = 36, so 48 − 36 = 12.',
    'দুয়ো গুণফল আগে: 48 আৰু 36, গতিকে 48 − 36 = 12।',
    {'48': ('it stops after the first product',
            'ই প্ৰথম গুণফলৰ পিছত ৰয়'),
     '84': ('it adds the two products',
            'ই দুয়ো গুণফল যোগ কৰে'),
     '6': ('it subtracts 8 − 4 first and then multiplies by 9',
           'ই প্ৰথমে 8 − 4 কৰি 9 ৰে পূৰণ কৰে')},
    'Check: 48 − 36 = 12.', 'পৰীক্ষা: 48 − 36 = 12।')

ROWS[7] = (
    'Each bracket is settled first: 15 − 7 = 8 and 9 − 5 = 4, so 8 × 4 = 32.',
    'প্ৰতিটো বন্ধনী আগে: 8 আৰু 4, গতিকে 8 × 4 = 32।',
    {'28': ('it adds the four numbers of the brackets as 8 + 8 + 8 + 4',
            'ই বন্ধনীৰ সংখ্যাবোৰ যোগ কৰে'),
     '64': ('it takes the second bracket as 8',
            'ই দ্বিতীয় বন্ধনী 8 ধৰে'),
     '24': ('it takes the first bracket as 6',
            'ই প্ৰথম বন্ধনী 6 ধৰে')},
    'Check: 8 × 4 = 32.', 'পৰীক্ষা: 8 × 4 = 32।')

ROWS[8] = (
    'Division and multiplication come first and go left to right: 30 ÷ 6 = 5 and 5 × 2 = 10, so 100 − 10 = 90.',
    'প্ৰথমে হৰণ আৰু পূৰণ বাওঁৰ পৰা সোঁলৈ: 5 × 2 = 10, গতিকে 100 − 10 = 90।',
    {'80': ('it takes 30 ÷ 6 × 2 as 30 ÷ 12',
            'ই 30 ÷ 6 × 2 ক 30 ÷ 12 ধৰে'),
     '70': ('it subtracts 30 and then adds 6 × 2',
            'ই 30 বিয়োগ কৰি 6 × 2 যোগ কৰে'),
     '95': ('it divides 30 by 6 × 2 = 12 and then takes half',
            'ই 30 ক 12 ৰে ভাগ কৰি আধা কৰে')},
    'Check: 100 − 10 = 90.', 'পৰীক্ষা: 100 − 10 = 90।')

ROWS[9] = (
    'Divide and multiply before adding or subtracting: 16 ÷ 4 = 4 and 2 × 3 = 6, so 8 + 4 − 6 = 6.',
    'হৰণ আৰু পূৰণ আগে: 4 আৰু 6, গতিকে 8 + 4 − 6 = 6।',
    {'10': ('it adds the 4 and the 6 instead of subtracting',
            'ই 6 বিয়োগ নকৰি যোগ কৰে'),
     '12': ('it adds 8 + 4 and ignores the 6',
            'ই 8 + 4 কৰি 6 পাহৰে'),
     '18': ('it adds both the 4 and the 6 to 8',
            'ই 8 ত 4 আৰু 6 দুয়ো যোগ কৰে')},
    'Check: 8 + 4 − 6 = 6.', 'পৰীক্ষা: 8 + 4 − 6 = 6।')

ROWS[10] = (
    'Innermost bracket first: 4 + 3 = 7, then the square bracket 10 − 7 = 3, so 7 + 2 × 3 = 13.',
    'আটাইতকৈ ভিতৰৰ বন্ধনী আগে: 4 + 3 = 7, তাৰ পিছত 10 − 7 = 3, গতিকে 7 + 6 = 13।',
    {'19': ('it adds 7 + 2 + 10 and ignores the subtraction inside',
            'ই ভিতৰৰ বিয়োগ পাহৰি যোগ কৰে'),
     '11': ('it takes 10 − 7 as 2',
            'ই 10 − 7 ক 2 ধৰে'),
     '27': ('it multiplies (7 + 2) by the 3',
            'ই (7 + 2) ক 3 ৰে পূৰণ কৰে')},
    'Check: 7 + 6 = 13.', 'পৰীক্ষা: 7 + 6 = 13।')

ROWS[11] = (
    'Round bracket first: 8 − 3 = 5, then 5 × 2 = 10, then 6 + 10 = 16, so 3 + 16 = 19.',
    'সৰু বন্ধনী আগে: 5, তাৰ পিছত 10, 6 + 10 = 16, গতিকে 3 + 16 = 19।',
    {'23': ('it adds 6 + 5 + 2 + 3 before multiplying',
            'ই পূৰণৰ আগে আটাইবোৰ যোগ কৰে'),
     '17': ('it takes 8 − 3 as 5 but multiplies by 1 only',
            'ই 5 ক 1 ৰে পূৰণ কৰে'),
     '13': ('it drops the 6 inside the brace',
            'ই বন্ধনীৰ ভিতৰৰ 6 পাহৰে')},
    'Check: 3 + 16 = 19.', 'পৰীক্ষা: 3 + 16 = 19।')

ROWS[12] = (
    'Work outwards from the round bracket: 5 − 2 = 3, then 10 − 3 = 7, then 20 − 7 = 13, so 45 − 13 = 32.',
    'ভিতৰৰ পৰা বাহিৰলৈ: 3, তাৰ পিছত 7, তাৰ পিছত 13, গতিকে 45 − 13 = 32।',
    {'28': ('it takes the inner bracket as 5 + 2 = 7 and the sign chain breaks',
            'ই ভিতৰৰ বন্ধনী 5 + 2 = 7 ধৰে'),
     '38': ('it subtracts 7 only once',
            'ই 7 ক মাথোঁ এবাৰ বিয়োগ কৰে'),
     '35': ('it takes 20 − 10 = 10 and adds 5 − 2',
            'ই 20 − 10 = 10 লৈ 5 − 2 যোগ কৰে')},
    'Check: 45 − 13 = 32.', 'পৰীক্ষা: 45 − 13 = 32।')

ROWS[13] = (
    'Take the LCM of the denominators, 10: 2/5 = 4/10, so 4/10 + 3/10 = 7/10.',
    'হৰ 10 ৰ ল.সা.গু লোৱা: 2/5 = 4/10, গতিকে 4/10 + 3/10 = 7/10।',
    {'5/15': ('it adds the numerators and the denominators straight across',
              'ই লৱণক আৰু হৰ পোনপটীয়াকৈ যোগ কৰে'),
     '1/2': ('it takes the sum as 5/10 and reduces it wrongly',
             'ই যোগফল 5/10 ধৰি ভুলকৈ সৰল কৰে'),
     '6/10': ('it adds 3/10 twice',
             'ই 3/10 দুবাৰ যোগ কৰে')},
    'Check: 4/10 + 3/10 = 7/10.', 'পৰীক্ষা: 4/10 + 3/10 = 7/10।')

ROWS[14] = (
    'Take the LCM of 4 and 6, which is 12: 3/4 = 9/12 and 1/6 = 2/12, so the sum is 11/12.',
    '4 আৰু 6 ৰ ল.সা.গু 12: 9/12 আৰু 2/12, যোগফল 11/12।',
    {'4/10': ('it adds the numerators and the denominators straight across',
              'ই লৱণক আৰু হৰ পোনপটীয়াকৈ যোগ কৰে'),
     '7/12': ('it takes 1/6 as 3/12',
              'ই 1/6 ক 3/12 ধৰে'),
     '5/6': ('it takes 3/4 as 3/4 and adds 1/12',
             'ই 3/4 ৰ লগত 1/12 যোগ কৰে')},
    'Check: 9/12 + 2/12 = 11/12.', 'পৰীক্ষা: 9/12 + 2/12 = 11/12।')

ROWS[15] = (
    'Write 1/2 as 4/8, so 7/8 − 4/8 = 3/8.',
    '1/2 = 4/8, গতিকে 7/8 − 4/8 = 3/8।',
    {'1/8': ('it subtracts 7 − 1 and 8 − 2 straight across',
             'ই 7 − 1 আৰু 8 − 2 পোনপটীয়াকৈ কৰে'),
     '5/8': ('it subtracts 7 − 2',
             'ই 7 − 2 কৰে'),
     '6/8': ('it takes 1/2 as 1/8',
             'ই 1/2 ক 1/8 ধৰে')},
    'Check: 7/8 − 4/8 = 3/8.', 'পৰীক্ষা: 7/8 − 4/8 = 3/8।')

ROWS[16] = (
    'Multiply across: (2 × 9)/(3 × 4) = 18/12, which reduces to 3/2.',
    'পোনপটীয়াকৈ পূৰণ: 18/12 = 3/2।',
    {'2/3': ('it cancels the 9 with the 3 and leaves 2/3',
             'ই 9 ক 3 ৰ লগত বাতিল কৰি 2/3 ৰখে'),
     '18/12': ('it leaves the product unreduced',
               'ই গুণফল সৰল নকৰে'),
     '3/4': ('it cancels the 2 with the 4 and keeps 9/12 as 3/4',
             'ই 2 ক 4 ৰ লগত বাতিল কৰে')},
    'Check: 18/12 = 3/2.', 'পৰীক্ষা: 18/12 = 3/2।')

ROWS[17] = (
    'Dividing by a fraction multiplies by its reciprocal: 5/6 × 3/10 = 15/60 = 1/4.',
    'ভগ্নাংশৰে হৰণ = ওলোটা ভগ্নাংশৰে পূৰণ: 5/6 × 3/10 = 15/60 = 1/4।',
    {'4': ('it divides the numerators and the denominators straight across and inverts',
           'ই ওলোটা কৰি পোনপটীয়াকৈ ভাগে'),
     '25/18': ('it multiplies by 10/3 without inverting correctly',
               'ই 10/3 ৰে ভুলকৈ পূৰণ কৰে'),
     '1/2': ('it takes 15/60 as 30/60',
             'ই 15/60 ক 30/60 ধৰে')},
    'Check: 15/60 = 1/4.', 'পৰীক্ষা: 15/60 = 1/4।')

ROWS[18] = (
    'Add the whole numbers and the fractions separately: 1 + 2 = 3 and 1/2 + 1/4 = 3/4, so the total is 3 3/4.',
    'পূৰ্ণসংখ্যা আৰু ভগ্নাংশ বেলেগে যোগ: 3 আৰু 3/4, গতিকে 3 3/4।',
    {'3 1/2': ('it adds 1/2 and 1/4 as 1/2',
               'ই 1/2 + 1/4 ক 1/2 ধৰে'),
     '3 1/4': ('it adds 1/2 and 1/4 as 1/4',
               'ই 1/2 + 1/4 ক 1/4 ধৰে'),
     '4': ('it rounds 3 3/4 up to 4',
           'ই 3 3/4 ক 4 লৈ ঘূৰায়')},
    'Check: 3 + 3/4 = 3 3/4.', 'পৰীক্ষা: 3 + 3/4 = 3 3/4।')

ROWS[19] = (
    'Change to improper fractions: 14/3 − 11/6 = 28/6 − 11/6 = 17/6 = 2 5/6.',
    'অশুদ্ধ ভগ্নাংশ: 28/6 − 11/6 = 17/6 = 2 5/6।',
    {'2 1/6': ('it subtracts the fractions as 2/3 − 5/6 and borrows wrongly',
               'ই ভগ্নাংশ 2/3 − 5/6 কৰি ভুলকৈ ধাৰ লয়'),
     '3 5/6': ('it subtracts 4 − 1 and adds the fractions',
               'ই 4 − 1 কৰি ভগ্নাংশ যোগ কৰে'),
     '2 1/2': ('it takes 17/6 as 15/6',
               'ই 17/6 ক 15/6 ধৰে')},
    'Check: 17/6 = 2 5/6.', 'পৰীক্ষা: 17/6 = 2 5/6।')

ROWS[20] = (
    'The word of means multiply: 3/5 of 45 = 27 and 2/7 of 21 = 6, so 27 + 6 = 33.',
    'of ৰ অৰ্থ পূৰণ: 3/5 × 45 = 27, 2/7 × 21 = 6, গতিকে 27 + 6 = 33।',
    {'27': ('it stops after the first of',
            'ই প্ৰথম of ৰ পিছত ৰয়'),
     '39': ('it takes 3/5 of 45 as 33',
            'ই 45 ৰ 3/5 ক 33 ধৰে'),
     '30': ('it takes 2/7 of 21 as 3',
            'ই 21 ৰ 2/7 ক 3 ধৰে')},
    'Check: 27 + 6 = 33.', 'পৰীক্ষা: 27 + 6 = 33।')

ROWS[21] = (
    'Line up the decimal points and add: 0.700 + 0.070 + 0.007 = 0.777.',
    'দশমিক বিন্দু এক শাৰীত ৰাখি যোগ: 0.700 + 0.070 + 0.007 = 0.777।',
    {'0.77': ('it drops the thousandths digit',
              'ই সহস্ৰাংশৰ অংক পেলায়'),
     '7.77': ('it shifts the first number to 7',
              'ই প্ৰথম সংখ্যা 7 কৰি লয়'),
     '0.707': ('it adds 0.7 and 0.007 only',
               'ই মাথোঁ 0.7 আৰু 0.007 যোগ কৰে')},
    'Check: 0.700 + 0.070 + 0.007 = 0.777.', 'পৰীক্ষা: 0.777।')

ROWS[22] = (
    'Multiplication first: 2.5 × 0.4 = 1.0 and 1.5 × 0.2 = 0.3, so the sum is 1.3.',
    'প্ৰথমে পূৰণ: 1.0 আৰু 0.3, গতিকে যোগফল 1.3।',
    {'1.5': ('it adds 2.5 + 0.4 as 2.9 and 1.5 + 0.2 as 1.7',
             'ই 2.5 + 0.4 আৰু 1.5 + 0.2 যোগ কৰে'),
     '0.8': ('it takes 2.5 × 0.4 as 0.5',
             'ই 2.5 × 0.4 ক 0.5 ধৰে'),
     '13': ('it loses the decimal point',
            'ই দশমিক বিন্দু হেৰুৱায়')},
    'Check: 1.0 + 0.3 = 1.3.', 'পৰীক্ষা: 1.0 + 0.3 = 1.3।')

ROWS[23] = (
    'Move both decimal points two places to make the divisor a whole number: 9.6 ÷ 0.12 = 960 ÷ 12 = 80.',
    'দুয়ো দশমিক দুস্থান আগবঢ়োৱা: 960 ÷ 12 = 80।',
    {'8': ('it divides 9.6 by 1.2',
           'ই 9.6 ক 1.2 ৰে ভাগ কৰে'),
     '800': ('it moves the point one place too far',
             'ই দশমিক বিন্দু এস্থান বেছি আগবঢ়ায়'),
     '0.8': ('it divides 0.096 by 0.12',
             'ই 0.096 ক 0.12 ৰে ভাগ কৰে')},
    'Check: 80 × 0.12 = 9.6.', 'পৰীক্ষা: 80 × 0.12 = 9.6।')

ROWS[24] = (
    'Three factors of 5 give 125, and three decimal places give 0.125.',
    'তিনিটা 5 ৰ গুণফল 125, তিনিটা দশমিক স্থান গতিকে 0.125।',
    {'0.15': ('it adds the three 0.5s',
              'ই তিনিটা 0.5 যোগ কৰে'),
     '1.25': ('it puts the point in the wrong place',
              'ই দশমিক বিন্দু ভুল স্থানত ৰাখে'),
     '0.0125': ('it shifts the point one place too far',
                'ই দশমিক বিন্দু এস্থান বেছি আগবঢ়ায়')},
    'Check: 0.125 = 5/40.', 'পৰীক্ষা: 0.125 = 5/40।')

ROWS[25] = (
    'Take each square root: √169 = 13 and √196 = 14, so the sum is 27.',
    'প্ৰতিটো বৰ্গমূল: 13 আৰু 14, যোগফল 27।',
    {'25': ('it adds 169 and 196 as 365 and takes a wrong root',
            'ই 365 ৰ ভুল মূল লয়'),
     '29': ('it takes √196 as 16',
            'ই √196 ক 16 ধৰে'),
     '23': ('it takes √169 as 11',
            'ই √169 ক 11 ধৰে')},
    'Check: 13 + 14 = 27.', 'পৰীক্ষা: 13 + 14 = 27।')

ROWS[26] = (
    'Multiply first and then take the root: 81 × 16 = 1296 and √1296 = 36.',
    'প্ৰথমে পূৰণ, তাৰ পিছত মূল: 1296, √1296 = 36।',
    {'48': ('it adds 81 and 16 and takes half',
            'ই 81 আৰু 16 যোগ কৰি আধা কৰে'),
     '54': ('it takes √81 × 16 as 9 × 6',
            'ই √81 × 16 ক 9 × 6 ধৰে'),
     '18': ('it takes √324',
            'ই √324 লয়')},
    'Check: 36² = 1296.', 'পৰীক্ষা: 36² = 1296।')

ROWS[27] = (
    'Work out the powers first: 3³ = 27 and 2⁴ = 16, so 27 − 16 = 11.',
    'প্ৰথমে ঘাত: 27 আৰু 16, গতিকে 27 − 16 = 11।',
    {'17': ('it takes 3³ as 9 and 2⁴ as 16, then subtracts the wrong way',
            'ই 3³ ক 9 ধৰি ভুল দিশত বিয়োগ কৰে'),
     '13': ('it takes 3³ as 27 and 2⁴ as 14',
            'ই 2⁴ ক 14 ধৰে'),
     '19': ('it takes 3³ as 27 and 2⁴ as 8',
            'ই 2⁴ ক 8 ধৰে')},
    'Check: 27 − 16 = 11.', 'পৰীক্ষা: 27 − 16 = 11।')

ROWS[28] = (
    'Powers with the same base divide by subtracting the indices: 3⁵ ÷ 3³ = 3² = 9.',
    'একে ভিত্তিৰ ঘাত হৰণত ঘাত বিয়োগ হয়: 3² = 9।',
    {'3': ('it subtracts 5 − 3 and leaves the base as the answer',
           'ই ভিত্তিটোৱেই উত্তৰ দিয়ে'),
     '27': ('it takes 3⁵ ÷ 3³ as 3³',
             'ই 3⁵ ÷ 3³ ক 3³ ধৰে'),
     '81': ('it takes the result as 3⁴',
            'ই ফল 3⁴ ধৰে')},
    'Check: 243 ÷ 27 = 9.', 'পৰীক্ষা: 243 ÷ 27 = 9।')

ROWS[29] = (
    'Twenty-five per cent is a quarter, so 240 ÷ 4 = 60.',
    '25% = 1/4, গতিকে 240 ÷ 4 = 60।',
    {'24': ('it takes 10% of 240',
            'ই 240 ৰ 10% লয়'),
     '48': ('it takes 20% of 240',
            'ই 240 ৰ 20% লয়'),
     '120': ('it takes half of 240',
             'ই 240 ৰ আধা লয়')},
    'Check: 60 is one quarter of 240.', 'পৰীক্ষা: 240 ৰ এচতুৰ্থাংশ 60।')

ROWS[30] = (
    'Take each percentage: 20% of 150 = 30 and 10% of 200 = 20, so the total is 50.',
    'প্ৰতিটো শতাংশ: 30 আৰু 20, মুঠ 50।',
    {'35': ('it takes 10% of 150 as 15',
            'ই 150 ৰ 10% ক 15 ধৰে'),
     '45': ('it takes 20% of 200 as 40',
            'ই 200 ৰ 20% ক 40 ধৰে'),
     '55': ('it takes 20% of 150 as 35',
            'ই 150 ৰ 20% ক 35 ধৰে')},
    'Check: 30 + 20 = 50.', 'পৰীক্ষা: 30 + 20 = 50।')

ROWS[31] = (
    'Twelve and a half per cent is one eighth, so 800 ÷ 8 = 100.',
    '12 1/2% = 1/8, গতিকে 800 ÷ 8 = 100।',
    {'96': ('it takes 12% of 800',
            'ই 800 ৰ 12% লয়'),
     '104': ('it takes 13% of 800',
             'ই 800 ৰ 13% লয়'),
     '80': ('it takes 10% of 800',
            'ই 800 ৰ 10% লয়')},
    'Check: 100 is one eighth of 800.', 'পৰীক্ষা: 800 ৰ এক অষ্টমাংশ 100।')

ROWS[32] = (
    'Put the values in: 4² + 3² = 16 + 9 = 25.',
    'মান বহুওৱা: 16 + 9 = 25।',
    {'49': ('it squares the sum 4 + 3',
            'ই যোগফল 4 + 3 ৰ বৰ্গ কৰে'),
     '7': ('it adds 4 and 3 without squaring',
           'ই বৰ্গ নকৰি 4 আৰু 3 যোগ কৰে'),
     '12': ('it takes 4 × 3',
            'ই 4 × 3 লয়')},
    'Check: 16 + 9 = 25.', 'পৰীক্ষা: 16 + 9 = 25।')

ROWS[33] = (
    'Substitute a = 5: 3 × 5 = 15, then 15 − 7 = 8.',
    'a = 5 বহুওৱা: 15 − 7 = 8।',
    {'22': ('it adds the 7 instead of subtracting it',
            'ই 7 বিয়োগ নকৰি যোগ কৰে'),
     '15': ('it stops after multiplying',
            'ই পূৰণৰ পিছত ৰয়'),
     '11': ('it takes 3 × 5 as 18',
            'ই 3 × 5 ক 18 ধৰে')},
    'Check: 15 − 7 = 8.', 'পৰীক্ষা: 15 − 7 = 8।')

ROWS[34] = (
    'The bracket gives 10² = 100 and the squares give 16 + 36 = 52, so 100 − 52 = 48.',
    'বন্ধনী 10² = 100, বৰ্গ 16 + 36 = 52, গতিকে 100 − 52 = 48।',
    {'0': ('it assumes (a + b)² equals a² + b²',
           'ই (a + b)² = a² + b² বুলি ধৰে'),
     '52': ('it gives the sum of the two squares',
            'ই দুয়ো বৰ্গৰ যোগফল দিয়ে'),
     '100': ('it stops after squaring the bracket',
             'ই বন্ধনীৰ বৰ্গৰ পিছত ৰয়')},
    'Check: 100 − 52 = 48.', 'পৰীক্ষা: 100 − 52 = 48।')

ROWS[35] = (
    'Bracket first: 4 − 2 = 2, then 3 × 2 = 6, so 15 − 6 + 5 = 14.',
    'প্ৰথমে বন্ধনী: 2, তাৰ পিছত 6, গতিকে 15 − 6 + 5 = 14।',
    {'20': ('it adds 15 + 5 and ignores the product',
            'ই 15 + 5 কৰি গুণফল পাহৰে'),
     '8': ('it subtracts 15 − 6 − 5',
           'ই 15 − 6 − 5 কৰে'),
     '26': ('it adds 6 instead of subtracting it',
            'ই 6 বিয়োগ নকৰি যোগ কৰে')},
    'Check: 15 − 6 + 5 = 14.', 'পৰীক্ষা: 15 − 6 + 5 = 14।')

ROWS[36] = (
    'Bracket first, then divide and multiply left to right: 2 + 4 = 6, 36 ÷ 6 = 6 and 6 × 3 = 18.',
    'বন্ধনী আগে, তাৰ পিছত বাওঁৰ পৰা সোঁলৈ: 6, 6, 18।',
    {'6': ('it stops after the division',
           'ই হৰণৰ পিছত ৰয়'),
     '54': ('it multiplies 36 by 3 before dividing',
            'ই হৰণৰ আগে 36 ক 3 ৰে পূৰণ কৰে'),
     '2': ('it divides 36 by 6 × 3',
           'ই 36 ক 6 × 3 ৰে ভাগ কৰে')},
    'Check: 36 ÷ 6 × 3 = 18.', 'পৰীক্ষা: 36 ÷ 6 × 3 = 18।')

ROWS[37] = (
    'Both products first: 4 × 5 = 20 and 6 × 2 = 12, so 20 + 12 − 8 = 24.',
    'দুয়ো গুণফল আগে: 20 আৰু 12, গতিকে 20 + 12 − 8 = 24।',
    {'32': ('it adds 20 + 12 and ignores the subtraction',
            'ই 20 + 12 কৰি বিয়োগ পাহৰে'),
     '20': ('it stops after the first product',
            'ই প্ৰথম গুণফলৰ পিছত ৰয়'),
     '28': ('it takes 6 × 2 as 16',
            'ই 6 × 2 ক 16 ধৰে')},
    'Check: 20 + 12 − 8 = 24.', 'পৰীক্ষা: 20 + 12 − 8 = 24।')

ROWS[38] = (
    'Divide and multiply before adding: 3 ÷ 3 = 1 and 3 × 3 = 9, so 3 − 1 + 9 = 11.',
    'হৰণ আৰু পূৰণ আগে: 1 আৰু 9, গতিকে 3 − 1 + 9 = 11।',
    {'9': ('it takes 3 − 1 + 9 as 9',
           'ই 3 − 1 + 9 ক 9 ধৰে'),
     '3': ('it works left to right as (3 − 3) ÷ 3 + 3 × 3 with the signs broken',
           'ই বাওঁৰ পৰা সোঁলৈ কৰি চিহ্ন ভাঙে'),
     '13': ('it adds 3 + 1 + 9',
            'ই 3 + 1 + 9 কৰে')},
    'Check: 3 − 1 + 9 = 11.', 'পৰীক্ষা: 3 − 1 + 9 = 11।')

ROWS[39] = (
    'Two divisions go left to right: 2400 ÷ 60 = 40 and 40 ÷ 8 = 5.',
    'দুটা হৰণ বাওঁৰ পৰা সোঁলৈ: 40, তাৰ পিছত 5।',
    {'40': ('it stops after the first division',
            'ই প্ৰথম হৰণৰ পিছত ৰয়'),
     '8': ('it divides 60 by 8 first',
           'ই প্ৰথমে 60 ক 8 ৰে ভাগ কৰে'),
     '400': ('it moves a decimal place',
             'ই দশমিক স্থান সলনি কৰে')},
    'Check: 40 ÷ 8 = 5.', 'পৰীক্ষা: 40 ÷ 8 = 5।')

ROWS[40] = (
    'The first two fractions share the denominator: 5/8 + 3/8 = 1, so 1 − 1/4 = 3/4.',
    'প্ৰথম দুটা ভগ্নাংশৰ হৰ একে: 5/8 + 3/8 = 1, গতিকে 1 − 1/4 = 3/4।',
    {'1/2': ('it subtracts 1/4 from 3/8',
             'ই 3/8 ৰ পৰা 1/4 বিয়োগ কৰে'),
     '7/8': ('it adds 1/4 instead of subtracting it',
             'ই 1/4 বিয়োগ নকৰি যোগ কৰে'),
     '1': ('it stops after the first addition',
           'ই প্ৰথম যোগৰ পিছত ৰয়')},
    'Check: 1 − 1/4 = 3/4.', 'পৰীক্ষা: 1 − 1/4 = 3/4।')

ROWS[41] = (
    'Take the LCM 24: 8/24 + 4/24 + 2/24 + 1/24 = 15/24 = 5/8.',
    'ল.সা.গু 24: 8/24 + 4/24 + 2/24 + 1/24 = 15/24 = 5/8।',
    {'7/12': ('it adds 1/3 + 1/6 + 1/12 only',
              'ই 1/24 বাদ দি বাকী তিনিটা যোগ কৰে'),
     '2/3': ('it takes the sum as 16/24',
             'ই যোগফল 16/24 ধৰে'),
     '3/4': ('it takes the sum as 18/24',
             'ই যোগফল 18/24 ধৰে')},
    'Check: 15/24 = 5/8.', 'পৰীক্ষা: 15/24 = 5/8।')

ROWS[42] = (
    'Change to an improper fraction: 5/2 × 4/5 = 20/10 = 2.',
    'অশুদ্ধ ভগ্নাংশ: 5/2 × 4/5 = 20/10 = 2।',
    {'1': ('it cancels 5 with 5 and 4 with 2 wrongly',
           'ই 5 আৰু 2 ক ভুলকৈ বাতিল কৰে'),
     '3': ('it takes 5/2 as 3/2',
           'ই 5/2 ক 3/2 ধৰে'),
     '4': ('it multiplies 5 × 4 and divides by 5 only',
           'ই 5 × 4 কৰি মাথোঁ 5 ৰে ভাগ কৰে')},
    'Check: 20/10 = 2.', 'পৰীক্ষা: 20/10 = 2।')

ROWS[43] = (
    'Multiply by the reciprocal: 7/9 × 27/14 = 189/126 = 3/2.',
    'ওলোটাৰে পূৰণ: 7/9 × 27/14 = 189/126 = 3/2।',
    {'2/3': ('it inverts the second fraction the wrong way',
             'ই দ্বিতীয় ভগ্নাংশ ওলোটা কৰি ভুল কৰে'),
     '1': ('it cancels 27 with 9 and 14 with 7 and loses a factor',
           'ই 27 আৰু 14 বাতিল কৰি এটা গুণক হেৰুৱায়'),
     '9/4': ('it multiplies 7/9 by 27/21',
             'ই 7/9 ক 27/21 ৰে পূৰণ কৰে')},
    'Check: 189/126 = 3/2.', 'পৰীক্ষা: 189/126 = 3/2।')

ROWS[44] = (
    'Multiply before adding: 0.5 × 0.4 = 0.2, so 0.25 + 0.2 = 0.45.',
    'যোগৰ আগে পূৰণ: 0.2, গতিকে 0.25 + 0.2 = 0.45।',
    {'0.3': ('it adds 0.25 + 0.5 first and takes 40% of that',
             'ই প্ৰথমে 0.25 + 0.5 কৰি 40% লয়'),
     '0.75': ('it adds 0.25 + 0.5 and ignores the 0.4',
              'ই 0.25 + 0.5 কৰি 0.4 পাহৰে'),
     '0.9': ('it adds 0.25 + 0.5 + 0.4 as decimals of one place',
            'ই 0.25 + 0.5 + 0.4 যোগ কৰে')},
    'Check: 0.25 + 0.2 = 0.45.', 'পৰীক্ষা: 0.25 + 0.2 = 0.45।')

ROWS[45] = (
    'Each division is done first: 3.6 ÷ 0.6 = 6 and 2.4 ÷ 0.4 = 6, so the total is 12.',
    'প্ৰতিটো হৰণ আগে: 6 আৰু 6, মুঠ 12।',
    {'6': ('it stops after the first division',
           'ই প্ৰথম হৰণৰ পিছত ৰয়'),
     '18': ('it takes 3.6 ÷ 0.6 as 12',
           'ই 3.6 ÷ 0.6 ক 12 ধৰে'),
     '24': ('it adds 3.6 + 2.4 and divides by 0.25',
            'ই 3.6 + 2.4 যোগ কৰি 0.25 ৰে ভাগ কৰে')},
    'Check: 6 + 6 = 12.', 'পৰীক্ষা: 6 + 6 = 12।')

ROWS[46] = (
    'Put everything over 16: 16/16 − 8/16 − 4/16 − 1/16 = 3/16.',
    'সবাকে 16 ৰ ওপৰত: 16/16 − 8/16 − 4/16 − 1/16 = 3/16।',
    {'1/16': ('it takes 1 − 1/2 − 1/4 − 1/8',
              'ই 1/16 ৰ সলনি 1/8 বিয়োগ কৰে'),
     '1/4': ('it subtracts only 1/2 and 1/4',
             'ই মাথোঁ 1/2 আৰু 1/4 বিয়োগ কৰে'),
     '5/16': ('it takes 1 − 1/2 − 1/4 − 1/16 as 5/16 with a slip in the last term',
              'ই শেষ পদত ভুল কৰি 5/16 পায়')},
    'Check: 3/16 = 0.1875.', 'পৰীক্ষা: 3/16 = 0.1875।')

ROWS[47] = (
    'Cancel as you multiply: (1/3) × (3/4) × (4/5), the 3s and 4s cancel, leaving 1/5.',
    'পূৰ্ণ কৰোঁতে বাতিল: 3 আৰু 4 বাতিল হৈ 1/5 থাকে।',
    {'1/3': ('it stops after cancelling the 3',
             'ই 3 বাতিল কৰি ৰয়'),
     '3/5': ('it cancels the 4s only',
             'ই মাথোঁ 4 বাতিল কৰে'),
     '4/15': ('it multiplies the first two only',
              'ই মাথোঁ প্ৰথম দুটা পূৰণ কৰে')},
    'Check: 1/5 = 0.2.', 'পৰীক্ষা: 1/5 = 0.2।')

ROWS[48] = (
    'Bracket first, then divide and multiply left to right: 1 + 2 = 3, 6 ÷ 2 = 3 and 3 × 3 = 9.',
    'বন্ধনী আগে, তাৰ পিছত বাওঁৰ পৰা সোঁলৈ: 3, 3, 9।',
    {'1': ('it divides 6 by 2 × 3 = 6',
           'ই 6 ক 2 × 3 ৰে ভাগ কৰে'),
     '3': ('it stops after the division',
           'ই হৰণৰ পিছত ৰয়'),
     '6': ('it takes 6 ÷ 2 × 3 as 6 ÷ 6 × 3 with a slip',
           'ই 6 ÷ 2 × 3 ক 6 ÷ 6 × 3 ধৰে')},
    'Check: 6 ÷ 2 × 3 = 9.', 'পৰীক্ষা: 6 ÷ 2 × 3 = 9।')

ROWS[49] = (
    'Bracket first, then multiply, then add: 8 − 5 = 3, 2 × 3 × 3 = 18, so 10 + 18 = 28.',
    'বন্ধনী আগে, তাৰ পিছত পূৰণ, তাৰ পিছত যোগ: 3, 18, গতিকে 28।',
    {'18': ('it stops after the product',
            'ই গুণফলৰ পিছত ৰয়'),
     '36': ('it multiplies 2 × 3 as 6 and doubles it again',
            'ই 2 × 3 ক 6 ধৰি পুনৰ দুগুণ কৰে'),
     '22': ('it takes 8 − 5 as 2',
           'ই 8 − 5 ক 2 ধৰে')},
    'Check: 10 + 18 = 28.', 'পৰীক্ষা: 10 + 18 = 28।')

ROWS[50] = (
    'Divide and multiply first: 14 ÷ 7 = 2 and 3 × 3 = 9, so 2 + 9 − 4 = 7.',
    'হৰণ আৰু পূৰণ আগে: 2 আৰু 9, গতিকে 2 + 9 − 4 = 7।',
    {'9': ('it adds 2 + 9 and ignores the 4',
           'ই 2 + 9 কৰি 4 পাহৰে'),
     '5': ('it subtracts 9 − 4 before adding 2',
           'ই 2 যোগ কৰাৰ আগে 9 − 4 কৰে'),
     '11': ('it adds the 4 instead of subtracting',
            'ই 4 বিয়োগ নকৰি যোগ কৰে')},
    'Check: 2 + 9 − 4 = 7.', 'পৰীক্ষা: 2 + 9 − 4 = 7।')

ROWS[51] = (
    'Take the LCM 6: 4/6 + 5/6 − 3/6 = 6/6 = 1.',
    'ল.সা.গু 6: 4/6 + 5/6 − 3/6 = 6/6 = 1।',
    {'7/6': ('it adds 4/6 + 5/6 and forgets to subtract',
             'ই 4/6 + 5/6 কৰি বিয়োগ পাহৰে'),
     '5/6': ('it subtracts 3/6 from 4/6 and adds the 5/6 wrongly',
             'ই 4/6 ৰ পৰা 3/6 বিয়োগ কৰি 5/6 ভুলকৈ যোগ কৰে'),
     '2/3': ('it takes the sum as 4/6',
             'ই যোগফল 4/6 ধৰে')},
    'Check: 6/6 = 1.', 'পৰীক্ষা: 6/6 = 1।')

ROWS[52] = (
    'Multiply the digits 9 × 9 = 81 and add the decimal places 1 + 2 = 3, so the answer is 0.081.',
    'অংক 9 × 9 = 81, দশমিক স্থান 1 + 2 = 3, গতিকে 0.081।',
    {'0.81': ('it counts only one decimal place',
              'ই মাথোঁ এটা দশমিক স্থান গণে'),
     '0.0081': ('it counts four decimal places',
                'ই চাৰিটা দশমিক স্থান গণে'),
     '8.1': ('it loses the decimal places altogether',
             'ই দশমিক স্থান সম্পূৰ্ণ হেৰুৱায়')},
    'Check: 0.081 = 81/1000.', 'পৰীক্ষা: 0.081 = 81/1000।')

ROWS[53] = (
    'Multiply and divide before subtracting: 4 × 4 = 16 and 4 ÷ 4 = 1, so 16 − 1 = 15.',
    'পূৰণ আৰু হৰণ আগে: 16 আৰু 1, গতিকে 16 − 1 = 15।',
    {'12': ('it subtracts 4 − 4 inside and multiplies by 4',
            'ই ভিতৰত 4 − 4 কৰি 4 ৰে পূৰণ কৰে'),
     '3': ('it subtracts 16 − 4 and divides by 4',
           'ই 16 − 4 কৰি 4 ৰে ভাগ কৰে'),
     '0': ('it subtracts 4 − 4 = 0 and stops',
           'ই 4 − 4 = 0 কৰি ৰয়')},
    'Check: 16 − 1 = 15.', 'পৰীক্ষা: 16 − 1 = 15।')
