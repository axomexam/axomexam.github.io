"""Reasoning for rows 0-23 of batch 1259, surds and indices."""

ROWS = {}

ROWS[0] = (
    'An index counts the factors, so 2^5 means 2 × 2 × 2 × 2 × 2 = 32.',
    'ঘাতক গুণনীয়কৰ সংখ্যা গণে: 2^5 = 32।',
    {'25': ('it multiplies 5 by 5',
           'ই 5 ক 5 ৰে পূৰণ কৰে'),
     '64': ('it takes 2^6',
            'ই 2^6 লয়'),
     '16': ('it takes 2^4',
            'ই 2^4 লয়')},
    'Check: 2 × 16 = 32 after five factors.', 'পৰীক্ষা: 2⁵ = 32।')

ROWS[1] = (
    'A surd is an irrational root of a number that is not a perfect power, so it cannot be written as a fraction of two integers.',
    'কৰণী হ\'ল অ-পূৰ্ণঘাত সংখ্যাৰ অপৰিমেয় মূল, ভগ্নাংশ ৰূপত লিখিব নোৱাৰি।',
    {'is always a whole number': ('a surd is exactly what a whole number is not',
                                  'কৰণী পূৰ্ণসংখ্যা নহয়'),
     'is a perfect square': ('a perfect square has a whole-number root, so it is rational',
                             'পূৰ্ণবৰ্গৰ মূল পৰিমেয়'),
     'is always negative': ('the root of a positive non-perfect power is positive',
                            'ধনাত্মক সংখ্যাৰ মূল ধনাত্মক')},
    'Check: √2 = 1.41421... never terminates or repeats.', 'পৰীক্ষা: √2 = 1.41421...।')

ROWS[2] = (
    'In a root the number under the sign is the radicand, so 5 is the radicand of √5.',
    'মূল চিহ্নৰ তলৰ সংখ্যা ৰেডিকেণ্ড, গতিকে 5 হ\'ল ৰেডিকেণ্ড।',
    {'index': ('the index is the small number on the hook of the sign',
               'সূচকাংক চিহ্নৰ ওপৰৰ সৰু সংখ্যা'),
     'base': ('the word base belongs to powers such as 2^5, not to roots',
              'ভিত্তি শব্দ ঘাতৰ ক্ষেত্ৰত, মূলৰ নহয়'),
     'coefficient': ('the coefficient is the number multiplying the root',
                     'সহগ হ\'ল মূলৰ লগত পূৰণ হোৱা সংখ্যা')},
    'Check: in √5 the radicand is 5 and the index is 2.', 'পৰীক্ষা: √5 ত ৰেডিকেণ্ড 5।')

ROWS[3] = (
    'In a power the number being multiplied is the base, so 2 is the base of 2^5.',
    'ঘাতত যি সংখ্যা পূৰণ হয় সেয়া ভিত্তি: 2^5 ত ভিত্তি 2।',
    {'exponent': ('the exponent is the 5, which counts the factors',
                  'ঘাতক 5, যি গুণনীয়ক গণে'),
     'index': ('index is the name used for the order of a surd',
               'সূচকাংক কৰণীৰ ক্ৰমৰ নাম'),
     'power': ('the power is the whole expression 2^5, not the 2',
               'ঘাত হ\'ল গোটেই ৰাশি')},
    'Check: 2 is the base and 5 is the exponent.', 'পৰীক্ষা: ভিত্তি 2, ঘাতক 5।')

ROWS[4] = (
    'A surd must be irrational, and only √2 is not a whole number, since 9, 25 and 36 are perfect squares.',
    'কেৱল √2 অপৰিমেয়; 9, 25, 36 পূৰ্ণবৰ্গ।',
    {'√9': ('it equals 3, a whole number',
            'ই 3, পূৰ্ণসংখ্যা'),
     '√25': ('it equals 5, a whole number',
             'ই 5, পূৰ্ণসংখ্যা'),
     '√36': ('it equals 6, a whole number',
             'ই 6, পূৰ্ণসংখ্যা')},
    'Check: √2 = 1.4142... is irrational.', 'পৰীক্ষা: √2 অপৰিমেয়।')

ROWS[5] = (
    'A whole-number root exists exactly when n is a perfect square, so √n is irrational for every other n.',
    'n পূৰ্ণবৰ্গ হ\'লে মূল পূৰ্ণসংখ্যা, নহ\'লে অপৰিমেয়।',
    {'a perfect square': ('that is the one case where the root is rational',
                          'তেতিয়া মূল পৰিমেয় হয়'),
     'zero': ('the root of zero is zero, which is rational',
              'শূন্যৰ মূল শূন্য, পৰিমেয়'),
     'always even': ('evenness has nothing to do with a root being irrational',
                     'যুগ্মত্বৰ সৈতে সম্পৰ্ক নাই')},
    'Check: √4 = 2 but √3 = 1.732... .', 'পৰীক্ষা: √4 = 2, √3 = 1.732...।')

ROWS[6] = (
    'The order of a surd is the small number on the root sign, which is 3 in ∛8.',
    'কৰণীৰ ক্ৰম মূল চিহ্নৰ সৰু সংখ্যা: ∛8 ত 3।',
    {'8': ('the 8 is the radicand',
           '8 হ\'ল ৰেডিকেণ্ড'),
     '2': ('2 is the order of a square root',
           '2 বৰ্গমূলৰ ক্ৰম'),
     '1': ('a first-order root is the number itself',
           'প্ৰথম ক্ৰমৰ মূল নিজেই সংখ্যা')},
    'Check: ∛8 = 2, and the index telling us to cube-root is 3.', 'পৰীক্ষা: ∛8 = 2, সূচকাংক 3।')

ROWS[7] = (
    'Ten factors of 2 give 2^10 = 1024.',
    '2 ৰ দহটা গুণনীয়ক: 2^10 = 1024।',
    {'512': ('it takes 2^9',
             'ই 2^9 লয়'),
     '2048': ('it takes 2^11',
              'ই 2^11 লয়'),
     '100': ('it takes 10^2',
             'ই 10^2 লয়')},
    'Check: 1024 = 2^10.', 'পৰীক্ষা: 1024 = 2^10।')

ROWS[8] = (
    'Four factors of 3 give 3^4 = 81.',
    '3 ৰ চাৰিটা গুণনীয়ক: 3^4 = 81।',
    {'27': ('it takes 3^3',
            'ই 3^3 লয়'),
     '64': ('it takes 4^3',
            'ই 4^3 লয়'),
     '12': ('it multiplies 3 by 4',
            'ই 3 ক 4 ৰে পূৰণ কৰে')},
    'Check: 81 = 3^4.', 'পৰীক্ষা: 81 = 3^4।')

ROWS[9] = (
    'Three factors of 5 give 5^3 = 125.',
    '5 ৰ তিনি গুণনীয়ক: 5^3 = 125।',
    {'25': ('it stops at the square',
            'ই বৰ্গতে ৰয়'),
     '15': ('it multiplies 5 by 3',
            'ই 5 ক 3 ৰে পূৰণ কৰে'),
     '625': ('it takes 5^4',
             'ই 5^4 লয়')},
    'Check: 125 = 5^3.', 'পৰীক্ষা: 125 = 5^3।')

ROWS[10] = (
    'Seven factors of 2 give 2^7 = 128.',
    '2 ৰ সাতটা গুণনীয়ক: 2^7 = 128।',
    {'64': ('it takes 2^6',
            'ই 2^6 লয়'),
     '256': ('it takes 2^8',
             'ই 2^8 লয়'),
     '14': ('it multiplies 2 by 7',
            'ই 2 ক 7 ৰে পূৰণ কৰে')},
    'Check: 128 = 2^7.', 'পৰীক্ষা: 128 = 2^7।')

ROWS[11] = (
    'An odd power of a negative number stays negative: (−2)^3 = −2 × −2 × −2 = −8.',
    'ঋণাত্মক সংখ্যাৰ অযুগ্ম ঘাত ঋণাত্মক থাকে: (−2)³ = −8।',
    {'8': ('it ignores the sign of the base',
           'ই ভিত্তিৰ চিহ্ন পাহৰে'),
     '−6': ('it multiplies −2 by 3',
            'ই −2 ক 3 ৰে পূৰণ কৰে'),
     '6': ('it multiplies 2 by 3',
           'ই 2 ক 3 ৰে পূৰণ কৰে')},
    'Check: −8 = (−2)^3.', 'পৰীক্ষা: −8 = (−2)³।')

ROWS[12] = (
    'A negative index means the reciprocal: 2^−3 = 1/2^3 = 1/8.',
    'ঋণাত্মক ঘাতক প্ৰতিলোম বোঝায়: 2^−3 = 1/8।',
    {'−8': ('it treats the index as a sign on the power',
            'ই ঘাতকক চিহ্ন হিচাপে লয়'),
     '8': ('it ignores the minus sign in the index',
            'ই ঋণ চিহ্ন পাহৰে'),
     '−1/8': ('it puts the minus on the value as well',
              'ই মানতো ঋণ চিহ্ন দিয়ে')},
    'Check: 2^−3 = 1/8.', 'পৰীক্ষা: 2^−3 = 1/8।')

ROWS[13] = (
    'A negative index inverts the base: (2/3)^−2 = (3/2)^2 = 9/4.',
    'ঋণাত্মক ঘাতকে ভিত্তি ওভোতায়: (3/2)² = 9/4।',
    {'4/9': ('it squares the fraction without inverting it',
             'ই নোওভোতাকৈ বৰ্গ কৰে'),
     '−4/9': ('it leaves the fraction and adds a minus',
              'ই ভগ্নাংশত ঋণ চিহ্ন দিয়ে'),
     '−9/4': ('it inverts but keeps a minus on the value',
              'ই ওভোতাইও ঋণ চিহ্ন ৰাখে')},
    'Check: 9/4 = (3/2)^2.', 'পৰীক্ষা: 9/4 = (3/2)²।')

ROWS[14] = (
    'A power of 1/2 is the square root, and √16 = 4.',
    '1/2 ঘাত = বৰ্গমূল: √16 = 4।',
    {'8': ('it takes 16/2',
           'ই 16 ÷ 2 কৰে'),
     '2': ('it takes the fourth root of 16',
           'ই 16 ৰ চতুৰ্থ মূল লয়'),
     '256': ('it squares 16',
             'ই 16 ৰ বৰ্গ কৰে')},
    'Check: 4² = 16.', 'পৰীক্ষা: 4² = 16।')

ROWS[15] = (
    'A power of 1/3 is the cube root, and 3³ = 27, so 27^(1/3) = 3.',
    '1/3 ঘাত = ঘনমূল: 3³ = 27, গতিকে 3।',
    {'9': ('it takes the square root of 81',
           'ই 81 ৰ বৰ্গমূল লয়'),
     '6': ('it divides 27 by 4.5',
           'ই 27 ক 4.5 ৰে ভাগ কৰে'),
     '81': ('it takes 27 × 3',
            'ই 27 × 3 কৰে')},
    'Check: 3³ = 27.', 'পৰীক্ষা: 3³ = 27।')

ROWS[16] = (
    'A power of 1/5 is the fifth root, and 2^5 = 32, so 32^(1/5) = 2.',
    '1/5 ঘাত = পঞ্চম মূল: 2⁵ = 32, গতিকে 2।',
    {'4': ('it takes the square root of 16',
           'ই 16 ৰ বৰ্গমূল লয়'),
     '8': ('it takes 32/4',
           'ই 32 ÷ 4 কৰে'),
     '16': ('it takes 2^4',
            'ই 2⁴ লয়')},
    'Check: 2^5 = 32.', 'পৰীক্ষা: 2⁵ = 32।')

ROWS[17] = (
    'Split the index: 64^(2/3) means the cube root of 64, which is 4, squared, which is 16.',
    'ঘাতক ভাঙি: 64 ৰ ঘনমূল 4, তাৰ বৰ্গ 16।',
    {'8': ('it takes the square root of 64',
           'ই 64 ৰ বৰ্গমূল লয়'),
     '32': ('it takes 64/2',
            'ই 64 ÷ 2 কৰে'),
     '4': ('it stops at the cube root',
           'ই ঘনমূলতে ৰয়')},
    'Check: 16 = 4² and 4³ = 64.', 'পৰীক্ষা: 4² = 16, 4³ = 64।')

ROWS[18] = (
    'Any non-zero number to the power zero is 1, since x^a ÷ x^a = x^0 = 1.',
    'শূন্য নহোৱা যিকোনো সংখ্যাৰ ঘাত শূন্য = 1।',
    {'0': ('it multiplies the base by the index zero',
           'ই ভিত্তিক শূন্যৰে পূৰণ কৰে'),
     '7': ('it copies the base',
           'ই ভিত্তিটোৱেই দিয়ে'),
     'undefined': ('only 0/0 is undefined, not 7^0',
                   'কেৱল 0/0 অসংজ্ঞায়িত')},
    'Check: 7^0 = 1.', 'পৰীক্ষা: 7⁰ = 1।')

ROWS[19] = (
    'In a product of powers with the same base the indices add: 2^3 × 2^4 = 2^7 = 128.',
    'একেই ভিত্তিৰ ঘাতৰ গুণফলত ঘাতক যোগ হয়: 2⁷ = 128।',
    {'64': ('it takes 2^6',
            'ই 2⁶ লয়'),
     '32': ('it takes 2^5',
            'ই 2⁵ লয়'),
     '256': ('it takes 2^8',
             'ই 2⁸ লয়')},
    'Check: 8 × 16 = 128.', 'পৰীক্ষা: 8 × 16 = 128।')

ROWS[20] = (
    'In a quotient of powers with the same base the indices subtract: 5^6 ÷ 5^4 = 5^2 = 25.',
    'একেই ভিত্তিৰ ভাগফলত ঘাতক বিয়োগ হয়: 5² = 25।',
    {'5': ('it takes 5^(6−4−1)',
           'ই 5^(6−4−1) লয়'),
     '125': ('it takes 5^3',
             'ই 5³ লয়'),
     '625': ('it takes 5^4',
             'ই 5⁴ লয়')},
    'Check: 15625 ÷ 625 = 25.', 'পৰীক্ষা: 15625 ÷ 625 = 25।')

ROWS[21] = (
    'A power of a power multiplies the indices: (3^2)^3 = 3^6 = 729.',
    'ঘাতৰ ঘাতত ঘাতক পূৰণ হয়: 3⁶ = 729।',
    {'81': ('it takes 3^4',
            'ই 3⁴ লয়'),
     '243': ('it takes 3^5',
             'ই 3⁵ লয়'),
     '216': ('it takes 6^3',
             'ই 6³ লয়')},
    'Check: 9 × 9 × 9 = 729.', 'পৰীক্ষা: 9 × 9 × 9 = 729।')

ROWS[22] = (
    'The indices subtract: 3^5 ÷ 3^3 = 3^2 = 9.',
    'ঘাতক বিয়োগ: 3² = 9।',
    {'3': ('it cancels the whole 3^3 and leaves 3',
           'ই 3³ বাদ দি 3 ৰাখে'),
     '27': ('it takes 3^3',
            'ই 3³ লয়'),
     '81': ('it takes 3^4',
            'ই 3⁴ লয়')},
    'Check: 243 ÷ 27 = 9.', 'পৰীক্ষা: 243 ÷ 27 = 9।')

ROWS[23] = (
    'A power of a power multiplies the indices: (2^3)^2 = 2^6 = 64.',
    'ঘাতৰ ঘাতত ঘাতক পূৰণ হয়: 2⁶ = 64।',
    {'32': ('it takes 2^5',
            'ই 2⁵ লয়'),
     '128': ('it takes 2^7',
             'ই 2⁷ লয়'),
     '16': ('it takes 2^4',
            'ই 2⁴ লয়')},
    'Check: 8² = 64.', 'পৰীক্ষা: 8² = 64।')
