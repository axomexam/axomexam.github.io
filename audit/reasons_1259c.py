"""Reasoning for rows 48-70 of batch 1259, surds and indices."""

ROWS = {}

ROWS[48] = (
    'A product of conjugates is the difference of squares: (√2 + 1)(√2 − 1) = 2 − 1 = 1.',
    'সংযোজীৰ গুণফল = বৰ্গৰ পাৰ্থক্য: 2 − 1 = 1।',
    {'3': ('it adds the squares 2 + 1',
           'ই 2 + 1 যোগ কৰে'),
     '2': ('it leaves the 2 and drops the 1',
           'ই 1 পেলাই 2 ৰাখে'),
     '−1': ('it subtracts in the order 1 − 2',
            'ই 1 − 2 ওলোটা ধৰে')},
    'Check: 2 − 1 = 1.', 'পৰীক্ষা: 2 − 1 = 1।')

ROWS[49] = (
    'A product of conjugates is the difference of squares: (√5 + √2)(√5 − √2) = 5 − 2 = 3.',
    'সংযোজীৰ গুণফল = 5 − 2 = 3।',
    {'7': ('it adds the radicands 5 + 2',
           'ই 5 + 2 যোগ কৰে'),
     '5': ('it drops the 2',
           'ই 2 পেলায়'),
     '√10': ('it multiplies the radicands and keeps a root',
             'ই ৰেডিকেণ্ড পূৰণ কৰি মূল ৰাখে')},
    'Check: 5 − 2 = 3.', 'পৰীক্ষা: 5 − 2 = 3।')

ROWS[50] = (
    'Write 3 as √3 × √3, so 3/√3 = √3.',
    '3 = √3 × √3, গতিকে 3/√3 = √3।',
    {'3√3': ('it multiplies by √3 instead of dividing',
             'ই ভাগৰ সলনি √3 ৰে পূৰণ কৰে'),
     '1/√3': ('it divides by 3 instead of √3',
              'ই √3 ৰ সলনি 3 ৰে ভাগ কৰে'),
     '9': ('it squares the result',
           'ই ফলাফলৰ বৰ্গ কৰে')},
    'Check: √3 × √3 = 3.', 'পৰীক্ষা: √3 × √3 = 3।')

ROWS[51] = (
    'Multiply by the conjugate √5 + 2: the denominator becomes 5 − 4 = 1, so the answer is √5 + 2.',
    'সংযোজী √5 + 2 ৰে পূৰণ: হৰ 5 − 4 = 1, গতিকে √5 + 2।',
    {'√5−2': ('it multiplies by the same expression, not the conjugate',
              'ই সংযোজী নহৈ একেই ৰাশি লয়'),
     '2−√5': ('it reverses the terms',
              'ই পদ ওলোটা কৰে'),
     '(√5+2)/9': ('it takes the denominator as 5 + 4',
                  'ই হৰ 5 + 4 ধৰে')},
    'Check: (√5 − 2)(√5 + 2) = 5 − 4 = 1.', 'পৰীক্ষা: (√5 − 2)(√5 + 2) = 1।')

ROWS[52] = (
    'Both are roots of the same kind, so the larger radicand gives the larger root: √3 > √2.',
    'একে ধৰণৰ মূল, ডাঙৰ ৰেডিকেণ্ড = ডাঙৰ মূল: √3 > √2।',
    {'√2': ('1.414 is smaller than 1.732',
            '1.414 < 1.732'),
     'both equal': ('two different radicands cannot give the same root',
                    'বেলেগ ৰেডিকেণ্ডৰ মূল সমান নহয়'),
     'cannot say': ('both values are known exactly',
                    'দুয়ো মান জনা আছে')},
    'Check: √2 = 1.414 and √3 = 1.732.', 'পৰীক্ষা: √2 = 1.414, √3 = 1.732।')

ROWS[53] = (
    'Square both: 5 is more than 2² = 4, so √5 is more than 2.',
    'দুয়োৰ বৰ্গ: 5 > 4, গতিকে √5 > 2।',
    {'2': ('2² = 4 is smaller than 5',
           '2² = 4 < 5'),
     'both equal': ('5 and 4 are different',
                    '5 আৰু 4 বেলেগ'),
     'cannot say': ('squaring both sides settles it',
                    'বৰ্গ কৰিলে নিৰ্ণয় হয়')},
    'Check: 2.236 > 2.', 'পৰীক্ষা: 2.236 > 2।')

ROWS[54] = (
    'Square both: 3² = 9 is more than 7, so 3 is more than √7.',
    'দুয়োৰ বৰ্গ: 9 > 7, গতিকে 3 > √7।',
    {'√7': ('7 is less than 9',
            '7 < 9'),
     'both equal': ('7 and 9 are different',
                    '7 আৰু 9 বেলেগ'),
     'cannot say': ('squaring both sides settles it',
                    'বৰ্গ কৰিলে নিৰ্ণয় হয়')},
    'Check: √7 = 2.645, less than 3.', 'পৰীক্ষা: √7 = 2.645 < 3।')

ROWS[55] = (
    'Put both under the root: 2√3 = √12 and 3√2 = √18, and 18 is bigger, so 3√2 is greater.',
    'মূলৰ তলত: √12 আৰু √18, গতিকে 3√2 ডাঙৰ।',
    {'2√3': ('12 is less than 18',
             '12 < 18'),
     'both equal': ('12 and 18 are different',
                    '12 আৰু 18 বেলেগ'),
     'cannot say': ('moving the coefficients inside settles it',
                    'সহগ ভিতৰলৈ নিলে নিৰ্ণয় হয়')},
    'Check: 3.46 and 4.24.', 'পৰীক্ষা: 3.46 আৰু 4.24।')

ROWS[56] = (
    'Simplify √8 to 2√2, which is exactly the other expression, so the two are equal.',
    '√8 = 2√2, গতিকে দুয়ো সমান।',
    {'√8 is greater': ('√8 = 2√2, so nothing is left over',
                       '√8 = 2√2, বেছি কিছু নাই'),
     '2√2 is greater': ('the two are the same number',
                        'দুয়ো একেই সংখ্যা'),
     'cannot say': ('simplifying settles it at once',
                    'সৰল কৰিলেই নিৰ্ণয় হয়')},
    'Check: 2√2 = 2.828 = √8.', 'পৰীক্ষা: 2√2 = 2.828 = √8।')

ROWS[57] = (
    'Square both: 50 is more than 7² = 49, so √50 is greater than 7.',
    'দুয়োৰ বৰ্গ: 50 > 49, গতিকে √50 > 7।',
    {'7': ('7² = 49 is smaller than 50',
           '7² = 49 < 50'),
     'both equal': ('50 and 49 are different',
                    '50 আৰু 49 বেলেগ'),
     'cannot say': ('squaring settles it',
                    'বৰ্গ কৰিলে নিৰ্ণয় হয়')},
    'Check: √50 = 7.07.', 'পৰীক্ষা: √50 = 7.07।')

ROWS[58] = (
    'Square both: 2 is less than 1.5² = 2.25, so 1.5 is greater.',
    'দুয়োৰ বৰ্গ: 2 < 2.25, গতিকে 1.5 ডাঙৰ।',
    {'√2': ('2 is less than 2.25',
            '2 < 2.25'),
     'both equal': ('2 and 2.25 are different',
                    '2 আৰু 2.25 বেলেগ'),
     'cannot say': ('squaring settles it',
                    'বৰ্গ কৰিলে নিৰ্ণয় হয়')},
    'Check: √2 = 1.414, less than 1.5.', 'পৰীক্ষা: √2 = 1.414 < 1.5।')

ROWS[59] = (
    'Square both: 10 is more than 3² = 9, so √10 is greater than 3.',
    'দুয়োৰ বৰ্গ: 10 > 9, গতিকে √10 > 3।',
    {'3': ('3² = 9 is smaller than 10',
           '3² = 9 < 10'),
     'both equal': ('10 and 9 are different',
                    '10 আৰু 9 বেলেগ'),
     'cannot say': ('squaring settles it',
                    'বৰ্গ কৰিলে নিৰ্ণয় হয়')},
    'Check: √10 = 3.162.', 'পৰীক্ষা: √10 = 3.162।')

ROWS[60] = (
    'With the same index the larger radicand gives the larger surd: 6 > 5, so √6 is greater.',
    'একেই সূচকাংকত ডাঙৰ ৰেডিকেণ্ড ডাঙৰ: √6 > √5।',
    {'√5': ('5 is the smaller radicand',
            '5 সৰু ৰেডিকেণ্ড'),
     'both equal': ('different radicands give different roots',
                    'বেলেগ ৰেডিকেণ্ডৰ মূল বেলেগ'),
     'cannot say': ('both square roots are known',
                    'দুয়ো মূল জনা আছে')},
    'Check: 2.449 > 2.236.', 'পৰীক্ষা: 2.449 > 2.236।')

ROWS[61] = (
    'All three are square roots, so the largest radicand wins: 5 is the largest, giving √5.',
    'তিনিও বৰ্গমূল, ডাঙৰ ৰেডিকেণ্ড = √5।',
    {'√3': ('3 is smaller than 5',
            '3 < 5'),
     '√2': ('2 is the smallest radicand',
            '2 আটাইতকৈ সৰু'),
     'all equal': ('the radicands differ',
                   'ৰেডিকেণ্ডবোৰ বেলেগ')},
    'Check: 1.414, 1.732 and 2.236.', 'পৰীক্ষা: 1.414, 1.732, 2.236।')

ROWS[62] = (
    'Simplify √20 to 2√5, which is exactly the other expression, so the two are equal.',
    '√20 = 2√5, গতিকে দুয়ো সমান।',
    {'√20 is greater': ('√20 = 2√5, so nothing is left over',
                        '√20 = 2√5, বেছি কিছু নাই'),
     '2√5 is greater': ('they are the same number',
                        'দুয়ো একেই সংখ্যা'),
     'cannot say': ('simplifying settles it',
                    'সৰল কৰিলেই নিৰ্ণয় হয়')},
    'Check: 2√5 = 4.472 = √20.', 'পৰীক্ষা: 2√5 = 4.472 = √20।')

ROWS[63] = (
    'Write 32 as a power of 2: 32 = 2^5, so matching the indices gives x = 5.',
    '32 = 2⁵, গতিকে ঘাতক মিলাই x = 5।',
    {'4': ('it takes 2^4 = 16',
           'ই 2⁴ = 16 লয়'),
     '6': ('it takes 2^6 = 64',
           'ই 2⁶ = 64 লয়'),
     '3': ('it takes 2^3 = 8',
           'ই 2³ = 8 লয়')},
    'Check: 2^5 = 32.', 'পৰীক্ষা: 2⁵ = 32।')

ROWS[64] = (
    'Write 81 as a power of 3: 81 = 3^4, so x = 4.',
    '81 = 3⁴, গতিকে x = 4।',
    {'3': ('it takes 3^3 = 27',
           'ই 3³ = 27 লয়'),
     '5': ('it takes 3^5 = 243',
           'ই 3⁵ = 243 লয়'),
     '27': ('it takes the cube of 3',
            'ই 3 ৰ ঘন লয়')},
    'Check: 3^4 = 81.', 'পৰীক্ষা: 3⁴ = 81।')

ROWS[65] = (
    'Write 125 as a power of 5: 125 = 5^3, so x = 3.',
    '125 = 5³, গতিকে x = 3।',
    {'2': ('it takes 5^2 = 25',
           'ই 5² = 25 লয়'),
     '4': ('it takes 5^4 = 625',
           'ই 5⁴ = 625 লয়'),
     '25': ('it takes the square of 5',
            'ই 5 ৰ বৰ্গ লয়')},
    'Check: 5^3 = 125.', 'পৰীক্ষা: 5³ = 125।')

ROWS[66] = (
    'Write 16 as 2^4, so x + 1 = 4 and x = 3.',
    '16 = 2⁴, গতিকে x + 1 = 4, x = 3।',
    {'4': ('it forgets to subtract the 1',
           'ই 1 বিয়োগ কৰিব পাহৰে'),
     '2': ('it solves x + 1 = 3',
           'ই x + 1 = 3 সমাধান কৰে'),
     '5': ('it solves x + 1 = 6',
           'ই x + 1 = 6 সমাধান কৰে')},
    'Check: 2^(3+1) = 2^4 = 16.', 'পৰীক্ষা: 2^(3+1) = 2⁴ = 16।')

ROWS[67] = (
    'Write 1000 as 10^3, so x = 3.',
    '1000 = 10³, গতিকে x = 3।',
    {'2': ('it takes 10^2 = 100',
           'ই 10² = 100 লয়'),
     '4': ('it takes 10^4 = 10000',
           'ই 10⁴ = 10000 লয়'),
     '10': ('it counts the zeros as 10',
            'ই শূন্যক 10 ধৰে')},
    'Check: 10^3 = 1000.', 'পৰীক্ষা: 10³ = 1000।')

ROWS[68] = (
    'Any non-zero base to the power zero is 1, so 7^0 = 1 and x = 0.',
    'শূন্য ঘাতত যিকোনো অশূন্য সংখ্যা 1, গতিকে x = 0।',
    {'1': ('it takes 7^1 = 7',
           'ই 7¹ = 7 লয়'),
     '7': ('it copies the base',
           'ই ভিত্তি দিয়ে'),
     'undefined': ('a zero exponent is defined; only 0^0 is not',
                   'শূন্য ঘাত সংজ্ঞায়িত')},
    'Check: 7^0 = 1.', 'পৰীক্ষা: 7⁰ = 1।')

ROWS[69] = (
    'Write 1/8 as (1/2)^3, so matching the indices gives x = 3.',
    '1/8 = (1/2)³, গতিকে x = 3।',
    {'2': ('it takes (1/2)^2 = 1/4',
           'ই (1/2)² = 1/4 লয়'),
     '4': ('it takes (1/2)^4 = 1/16',
           'ই (1/2)⁴ = 1/16 লয়'),
     '−3': ('it puts the minus on the exponent',
            'ই ঘাতকত ঋণ চিহ্ন দিয়ে')},
    'Check: (1/2)^3 = 1/8.', 'পৰীক্ষা: (1/2)³ = 1/8।')

ROWS[70] = (
    'Write both sides with base 3: 9^x = (3²)^x = 3^(2x) and 3 = 3^1, so 2x = 1 and x = 1/2.',
    'দুয়োপক্ষ ভিত্তি 3 ত: 3^(2x) = 3¹, গতিকে x = 1/2।',
    {'2': ('it solves 2x = 4',
           'ই 2x = 4 সমাধান কৰে'),
     '1/3': ('it solves 3x = 1',
             'ই 3x = 1 সমাধান কৰে'),
     '3': ('it takes 9 as 3^3',
           'ই 9 ক 3³ ধৰে')},
    'Check: 9^(1/2) = 3.', 'পৰীক্ষা: 9^(1/2) = 3।')
