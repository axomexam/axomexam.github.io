"""Reasoning for rows 54-70 of batch 1256, simplification and BODMAS."""

ROWS = {}

ROWS[54] = (
    'The inner bracket is worked out first: 6 ÷ 2 = 3, then 18 ÷ 3 = 6, so 6 + 5 = 11.',
    'ভিতৰৰ বন্ধনী আগে: 3, তাৰ পিছত 6, গতিকে 6 + 5 = 11।',
    {'8': ('it divides 18 by 6 first and then by 2',
           'ই প্ৰথমে 18 ক 6 ৰে ভাগি পিছত 2 ৰে ভাগ কৰে'),
     '14': ('it divides 18 by 2 and adds 5',
            'ই 18 ক 2 ৰে ভাগি 5 যোগ কৰে'),
     '6': ('it stops after the division',
           'ই হৰণৰ পিছত ৰয়')},
    'Check: 18 ÷ 3 + 5 = 11.', 'পৰীক্ষা: 18 ÷ 3 + 5 = 11।')

ROWS[55] = (
    'Take each root: √0.25 = 0.5 and √0.16 = 0.4, so the sum is 0.9.',
    'প্ৰতিটো মূল: 0.5 আৰু 0.4, যোগফল 0.9।',
    {'0.09': ('it adds 0.25 + 0.16 as 0.41 and takes a wrong root',
              'ই 0.41 ৰ ভুল মূল লয়'),
     '9': ('it drops the decimal point',
           'ই দশমিক বিন্দু পেলায়'),
     '0.45': ('it adds 0.25 + 0.16 and takes half',
              'ই 0.25 + 0.16 কৰি আধা কৰে')},
    'Check: 0.5 + 0.4 = 0.9.', 'পৰীক্ষা: 0.5 + 0.4 = 0.9।')

ROWS[56] = (
    'Same base: 2² × 2³ = 2⁵ = 32, and 32 ÷ 2⁴ = 32 ÷ 16 = 2.',
    'একে ভিত্তি: 2² × 2³ = 2⁵ = 32, 32 ÷ 16 = 2।',
    {'4': ('it adds the indices as 2 + 3 and ignores the division',
           'ই ঘাত 2 + 3 কৰি হৰণ পাহৰে'),
     '8': ('it subtracts the indices as 5 − 2',
           'ই ঘাত 5 − 2 কৰে'),
     '1': ('it takes the indices as 2 + 3 − 4 = 1 and answers 2⁰',
           'ই ঘাত 1 ধৰি 2⁰ লয়')},
    'Check: 32 ÷ 16 = 2.', 'পৰীক্ষা: 32 ÷ 16 = 2।')

ROWS[57] = (
    'Divide and multiply first, left to right: 5 × 6 ÷ 3 = 30 ÷ 3 = 10 and 2 × 4 = 8, so 10 + 8 = 18.',
    'হৰণ আৰু পূৰণ আগে: 30 ÷ 3 = 10 আৰু 8, গতিকে 18।',
    {'16': ('it takes 5 × 6 ÷ 3 as 5 × 2',
            'ই 5 × 6 ÷ 3 ক 5 × 2 ধৰে'),
     '14': ('it takes 2 × 4 as 4',
            'ই 2 × 4 ক 4 ধৰে'),
     '22': ('it adds 10 + 8 + 4',
            'ই 10 + 8 + 4 যোগ কৰে')},
    'Check: 10 + 8 = 18.', 'পৰীক্ষা: 10 + 8 = 18।')

ROWS[58] = (
    'Divide and multiply first: 7 ÷ 7 = 1 and 7 × 7 = 49, so 7 + 1 + 49 = 57.',
    'হৰণ আৰু পূৰণ আগে: 1 আৰু 49, গতিকে 7 + 1 + 49 = 57।',
    {'56': ('it drops the 7 ÷ 7 term',
            'ই 7 ÷ 7 পদটো পাহৰে'),
     '49': ('it takes 7 + 7 ÷ 7 + 7 as 7 × 7',
            'ই 7 × 7 লয়'),
     '64': ('it adds 7 + 1 + 49 + 7',
            'ই 7 + 1 + 49 + 7 কৰে')},
    'Check: 7 + 1 + 49 = 57.', 'পৰীক্ষা: 7 + 1 + 49 = 57।')

ROWS[59] = (
    'Multiply and divide first: 56 ÷ 8 = 7 and 3 × 2 = 6, so 7 − 6 = 1.',
    'পূৰণ আৰু হৰণ আগে: 7 আৰু 6, গতিকে 7 − 6 = 1।',
    {'8': ('it adds 7 + 1',
           'ই 7 + 1 কৰে'),
     '4': ('it subtracts 8 − 6 and adds 2',
           'ই 8 − 6 কৰি 2 যোগ কৰে'),
     '2': ('it subtracts 56 ÷ 8 from 8',
           'ই 8 ৰ পৰা 56 ÷ 8 বিয়োগ কৰে')},
    'Check: 7 − 6 = 1.', 'পৰীক্ষা: 7 − 6 = 1।')

ROWS[60] = (
    'The word of means multiply: 3/4 of 60 = 45 and 1/2 of 30 = 15, so 45 − 15 = 30.',
    'of = পূৰণ: 45 আৰু 15, গতিকে 45 − 15 = 30।',
    {'45': ('it stops after the first of',
            'ই প্ৰথম of ৰ পিছত ৰয়'),
     '15': ('it gives only the second of',
            'ই মাথোঁ দ্বিতীয় of দিয়ে'),
     '25': ('it takes 3/4 of 60 as 40',
            'ই 60 ৰ 3/4 ক 40 ধৰে')},
    'Check: 45 − 15 = 30.', 'পৰীক্ষা: 45 − 15 = 30।')

ROWS[61] = (
    'Both products are worked out first: 2.4 × 5 = 12 and 1.4 × 5 = 7, so 12 − 7 = 5.',
    'দুয়ো গুণফল আগে: 12 আৰু 7, গতিকে 12 − 7 = 5।',
    {'7': ('it gives the second product only',
           'ই মাথোঁ দ্বিতীয় গুণফল দিয়ে'),
     '19': ('it adds the two products',
            'ই দুয়ো গুণফল যোগ কৰে'),
     '0.5': ('it subtracts 2.4 − 1.4 and divides by 5 the wrong way',
             'ই 2.4 − 1.4 কৰি ভুলকৈ 5 ৰে ভাগ কৰে')},
    'Check: 12 − 7 = 5.', 'পৰীক্ষা: 12 − 7 = 5।')

ROWS[62] = (
    'Divide and multiply go left to right: 1/2 ÷ 1/4 = 2 and 2 × 1/2 = 1.',
    'হৰণ আৰু পূৰণ বাওঁৰ পৰা সোঁলৈ: 1/2 ÷ 1/4 = 2, 2 × 1/2 = 1।',
    {'1/4': ('it multiplies 1/2 × 1/4 first and then divides',
             'ই প্ৰথমে 1/2 × 1/4 কৰি পিছত ভাগে'),
     '1/2': ('it stops after the first product',
             'ই প্ৰথম গুণফলৰ পিছত ৰয়'),
     '2': ('it stops after the division',
           'ই হৰণৰ পিছত ৰয়')},
    'Check: 2 × 1/2 = 1.', 'পৰীক্ষা: 2 × 1/2 = 1।')

ROWS[63] = (
    'Multiply and divide first: 4 × 3 = 12 and 12 ÷ 2 = 6, so 6 + 6 − 1 = 11.',
    'পূৰণ আৰু হৰণ আগে: 12 ÷ 2 = 6, গতিকে 6 + 6 − 1 = 11।',
    {'14': ('it adds 6 + 4 + 3 + 1',
            'ই 6 + 4 + 3 + 1 যোগ কৰে'),
     '17': ('it adds 6 + 12 − 1',
            'ই 6 + 12 − 1 কৰে'),
     '9': ('it subtracts the 1 before adding 6',
           'ই 6 যোগ কৰাৰ আগে 1 বিয়োগ কৰে')},
    'Check: 6 + 6 − 1 = 11.', 'পৰীক্ষা: 6 + 6 − 1 = 11।')

ROWS[64] = (
    'Inner bracket first: 7 − 3 = 4, then 5 + 4 = 9, so 12 − 9 = 3.',
    'ভিতৰৰ বন্ধনী আগে: 4, তাৰ পিছত 9, গতিকে 12 − 9 = 3।',
    {'7': ('it takes 7 − 3 as 3',
           'ই 7 − 3 ক 3 ধৰে'),
     '1': ('it subtracts 12 − 5 − 4 − 3',
           'ই 12 − 5 − 4 − 3 কৰে'),
     '5': ('it subtracts 12 − 7',
           'ই 12 − 7 কৰে')},
    'Check: 12 − 9 = 3.', 'পৰীক্ষা: 12 − 9 = 3।')

ROWS[65] = (
    'Bracket first, then multiply and divide left to right: 5 + 3 = 8, 8 × 8 = 64 and 64 ÷ 16 = 4.',
    'বন্ধনী আগে, তাৰ পিছত বাওঁৰ পৰা সোঁলৈ: 8, 64, 4।',
    {'8': ('it stops after the bracket',
           'ই বন্ধনীৰ পিছত ৰয়'),
     '2': ('it divides 8 by 16 before multiplying',
           'ই পূৰণৰ আগে 8 ক 16 ৰে ভাগ কৰে'),
     '16': ('it multiplies 8 × 8 and takes half',
            'ই 8 × 8 কৰি আধা কৰে')},
    'Check: 64 ÷ 16 = 4.', 'পৰীক্ষা: 64 ÷ 16 = 4।')

ROWS[66] = (
    'Multiplication before addition: 1/2 × 4/5 = 2/5, so 2/5 + 2/5 = 4/5.',
    'যোগৰ আগে পূৰণ: 2/5, গতিকে 2/5 + 2/5 = 4/5।',
    {'3/5': ('it adds 2/5 + 1/2 as 3/5',
             'ই 2/5 + 1/2 ক 3/5 ধৰে'),
     '1': ('it adds 2/5 + 4/5',
           'ই 2/5 + 4/5 কৰে'),
     '2/5': ('it stops after the product',
             'ই গুণফলৰ পিছত ৰয়')},
    'Check: 2/5 + 2/5 = 4/5.', 'পৰীক্ষা: 2/5 + 2/5 = 4/5।')

ROWS[67] = (
    'Multiply and divide before adding or subtracting: 10 × 5 = 50 and 25 ÷ 5 = 5, so 100 − 50 + 5 = 55.',
    'পূৰণ আৰু হৰণ আগে: 50 আৰু 5, গতিকে 100 − 50 + 5 = 55।',
    {'50': ('it stops after the product',
            'ই গুণফলৰ পিছত ৰয়'),
     '75': ('it subtracts 100 − 25',
            'ই 100 − 25 কৰে'),
     '60': ('it subtracts 100 − 50 + 10',
            'ই 100 − 50 + 10 কৰে')},
    'Check: 100 − 50 + 5 = 55.', 'পৰীক্ষা: 100 − 50 + 5 = 55।')

ROWS[68] = (
    'Multiply first: 3/7 × 7/9 = 1/3, then 1/3 ÷ 1/3 = 1.',
    'প্ৰথমে পূৰণ: 1/3, তাৰ পিছত 1/3 ÷ 1/3 = 1।',
    {'3': ('it multiplies 3/7 by 7/9 and then by 3 without dividing',
           'ই হৰণ নকৰি পুনৰ 3 ৰে পূৰণ কৰে'),
     '1/3': ('it stops after the product',
             'ই গুণফলৰ পিছত ৰয়'),
     '7/9': ('it takes the second fraction as the answer',
             'ই দ্বিতীয় ভগ্নাংশটোৱেই উত্তৰ দিয়ে')},
    'Check: 1/3 ÷ 1/3 = 1.', 'পৰীক্ষা: 1/3 ÷ 1/3 = 1।')

ROWS[69] = (
    'Work out the squares first: 25 − 9 + 4 = 20.',
    'প্ৰথমে বৰ্গ: 25 − 9 + 4 = 20।',
    {'18': ('it takes 2² as 2',
            'ই 2² ক 2 ধৰে'),
     '16': ('it subtracts 25 − 9 and forgets the 4',
            'ই 25 − 9 কৰি 4 পাহৰে'),
     '24': ('it adds 25 − 9 + 8',
            'ই 25 − 9 + 8 কৰে')},
    'Check: 25 − 9 + 4 = 20.', 'পৰীক্ষা: 25 − 9 + 4 = 20।')

ROWS[70] = (
    'Make the divisor a whole number: 0.4 ÷ 0.008 = 400 ÷ 8 = 50.',
    'হৰ পূৰ্ণসংখ্যা কৰা: 400 ÷ 8 = 50।',
    {'5': ('it divides 0.4 by 0.08',
          'ই 0.4 ক 0.08 ৰে ভাগ কৰে'),
     '500': ('it moves the point one place too far',
             'ই দশমিক বিন্দু এস্থান বেছি আগবঢ়ায়'),
     '0.5': ('it divides 0.004 by 0.008',
             'ই 0.004 ক 0.008 ৰে ভাগ কৰে')},
    'Check: 50 × 0.008 = 0.4.', 'পৰীক্ষা: 50 × 0.008 = 0.4।')
