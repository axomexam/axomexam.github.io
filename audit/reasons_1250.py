"""Reasoning for every row of batch 1250, decimals and fractions.

Each entry is (rule_en, rule_as, {option_en: (why_en, why_as)}, check_en, check_as).
The rule states the method and the working; the per-option sentence says what error would
produce that option; the check line restates the finished result.
"""

ROWS = {}

ROWS[0] = (
    'A fraction becomes a decimal when the numerator is divided by the denominator: 3 ÷ 4 = 0.75.',
    'লৱণক হৰণক ৰেৰে ভাগ কৰিলে ভগ্নাংশ দশমিক হয়: 3 ÷ 4 = 0.75।',
    {'0.43': ('it writes the digits 3 and 4 side by side instead of dividing them',
              'ই 3 আৰু 4 ৰ অংক কাষে কাষে লেখে, ভাগ নকৰে'),
     '0.5': ('it is one half, which is 2/4 and not 3/4',
             'ই আধা, অৰ্থাৎ 2/4, 3/4 নহয়'),
     '0.34': ('it writes the same two digits in reverse order',
              'ই একে দুটা অংক ওভোটাকৈ লেখে')},
    'Check: 3 ÷ 4 = 0.75.', 'পৰীক্ষা: 3 ÷ 4 = 0.75।')

ROWS[1] = (
    'Divide the numerator by the denominator: 7 ÷ 8 = 0.875.',
    'লৱণক হৰণক ৰেৰে ভাগ কৰা: 7 ÷ 8 = 0.875।',
    {'0.78': ('it writes 7 and 8 in order without dividing',
              'ই 7 আৰু 8 ক্ৰমে লেখে, ভাগ নকৰে'),
     '0.87': ('it writes the digits in reverse order',
              'ই অংক দুটা ওভোটাকৈ লেখে'),
     '0.785': ('it drops the final 5 of 0.875 and keeps 8 in its place',
               'ই 0.875 ৰ শেষৰ 5 পেলাই 8 ক তাৰ ঠাইত ৰাখে')},
    'Check: 7 ÷ 8 = 0.875.', 'পৰীক্ষা: 7 ÷ 8 = 0.875।')

ROWS[2] = (
    'Divide 5 by 16: 5 ÷ 16 = 0.3125, and the division ends after four places.',
    '5 ক 16 ৰে ভাগ কৰা: 5 ÷ 16 = 0.3125, চাৰি স্থানৰ পিছত ভাগ শেষ হয়।',
    {'0.325': ('it drops the 1 and keeps 325',
               'ই 1 পেলাই 325 ৰাখে'),
     '0.312': ('it stops one place too early and loses the 5',
               'ই এটা স্থান সোনকালে ৰখে আৰু 5 হেৰুৱায়'),
     '0.35': ('it rounds 0.3125 twice, first to 0.313 and then to 0.35',
              'ই 0.3125 ক দুবাৰ ঘূৰণ কৰে, প্ৰথমে 0.313 তাৰ পিছত 0.35')},
    'Check: 5 ÷ 16 = 0.3125.', 'পৰীক্ষা: 5 ÷ 16 = 0.3125।')

ROWS[3] = (
    'Multiply numerator and denominator so that the denominator becomes 100: 9/20 = 45/100 = 0.45.',
    'হৰণক 100 কৰিবলৈ লৱণক আৰু হৰণক একে সংখ্যাৰে পূৰণ কৰা: 9/20 = 45/100 = 0.45।',
    {'0.49': ('it writes 9 after the 4 instead of dividing',
              'ই ভাগ নকৰি 4 ৰ পিছত 9 লেখে'),
     '0.42': ('it divides 9 by 20 but slips to 42 hundredths',
              'ই 9 ক 20 ৰে ভাগ কৰি 42 শতাংশত ৰয়'),
     '0.405': ('it keeps a zero between 4 and 5 that the division does not produce',
               'ই 4 ৰ আৰু 5 ৰ মাজত এটা শূন্য ৰাখে যিটো ভাগে নিদিয়ে')},
    'Check: 9/20 = 0.45.', 'পৰীক্ষা: 9/20 = 0.45।')

ROWS[4] = (
    'Scale the denominator to 100: 7/25 = 28/100 = 0.28.',
    'হৰণক 100 কৰা: 7/25 = 28/100 = 0.28।',
    {'0.27': ('it is one hundredth short, from rounding 0.28 down',
              'ই এশাংশ কম, 0.28 ক তললৈ ঘূৰণ কৰাৰ পৰা'),
     '0.35': ('it comes from halving 7/10 instead of dividing 7 by 25',
              'ই 7 ক 25 ৰে ভগাৰ সলনি 7/10 ক আধা কৰাৰ পৰা আহে'),
     '0.72': ('it writes 7 and 2 in reverse order',
              'ই 7 আৰু 2 ওভোটাকৈ লেখে')},
    'Check: 7/25 = 0.28.', 'পৰীক্ষা: 7/25 = 0.28।')

ROWS[5] = (
    'An improper fraction still divides the same way: 11 ÷ 8 = 1.375.',
    'অশুদ্ধ ভগ্নাংশও একেদৰে ভাগ হয়: 11 ÷ 8 = 1.375।',
    {'1.38': ('it rounds 1.375 to two places instead of writing it out',
              'ই 1.375 লিখাৰ সলনি দুটা স্থানলৈ ঘূৰণ কৰে'),
     '1.125': ('it divides 9 by 8, as if the numerator were 9',
               'ই লৱণক 9 ধৰি 9 ক 8 ৰে ভাগ কৰে'),
     '1.75': ('it comes from 7/4, not from 11/8',
              'ই 11/8 ৰ পৰা নহয়, 7/4 ৰ পৰা আহে')},
    'Check: 11 ÷ 8 = 1.375.', 'পৰীক্ষা: 11 ÷ 8 = 1.375।')

ROWS[6] = (
    'A decimal is written over its place value and then reduced: 0.25 = 25/100, and both terms divide by 25, so 1/4.',
    'দশমিকক স্থানমূল্যৰ ওপৰত লেখি সৰল কৰা: 0.25 = 25/100, দুয়ো পদ 25 ৰে হৰণ কৰিলে 1/4।',
    {'2/5': ('it equals 0.4, which is 40 hundredths',
             'ই 0.4 ৰ সমান, অৰ্থাৎ 40 শতাংশ'),
     '1/5': ('it equals 0.2, which is 20 hundredths',
             'ই 0.2 ৰ সমান, অৰ্থাৎ 20 শতাংশ'),
     '25/100': ('it has the right value but is not in lowest terms',
                'ই মূল্য সঠিক কিন্তু সৰলতম ৰূপত নাই')},
    'Check: 0.25 = 1/4.', 'পৰীক্ষা: 0.25 = 1/4।')

ROWS[7] = (
    'Write the decimal over ten and reduce: 0.6 = 6/10, and both terms divide by 2, so 3/5.',
    'দশমিকক দহৰ ওপৰত লেখি সৰল কৰা: 0.6 = 6/10, দুয়ো পদ 2 ৰে হৰণ কৰিলে 3/5।',
    {'6/10': ('it is the same value left unreduced',
              'ই একেই মূল্য, সৰল কৰা নাই'),
     '2/3': ('it equals 0.666..., which keeps repeating',
             'ই 0.666... ৰ সমান, যি পুনৰাবৃত্তি হয়'),
     '1/6': ('it equals 0.1666..., not 0.6',
             'ই 0.6 নহয়, 0.1666... ৰ সমান')},
    'Check: 0.6 = 3/5.', 'পৰীক্ষা: 0.6 = 3/5।')

ROWS[8] = (
    '0.125 is 125 thousandths: 125/1000, and both terms divide by 125, so 1/8.',
    '0.125 মানে 125 সহস্ৰাংশ: 125/1000, দুয়ো পদ 125 ৰে হৰণ কৰিলে 1/8।',
    {'1/4': ('it equals 0.25, twice the value asked for',
             'ই 0.25 ৰ সমান, সোধা মূল্যৰ দুগুণ'),
     '125/1000': ('it is the same value left unreduced',
                  'ই একেই মূল্য, সৰল কৰা নাই'),
     '1/16': ('it equals 0.0625, half the value asked for',
              'ই 0.0625 ৰ সমান, সোধা মূল্যৰ আধা')},
    'Check: 0.125 = 1/8.', 'পৰীক্ষা: 0.125 = 1/8।')

ROWS[9] = (
    '0.45 is 45 hundredths: 45/100, and both terms divide by 5, so 9/20.',
    '0.45 মানে 45 শতাংশ: 45/100, দুয়ো পদ 5 ৰে হৰণ কৰিলে 9/20।',
    {'45/100': ('it is the same value left unreduced',
                'ই একেই মূল্য, সৰল কৰা নাই'),
     '4/5': ('it equals 0.8, not 0.45',
             'ই 0.45 নহয়, 0.8 ৰ সমান'),
     '9/10': ('it equals 0.9, twice the value asked for',
              'ই 0.9 ৰ সমান, সোধা মূল্যৰ দুগুণ')},
    'Check: 0.45 = 9/20.', 'পৰীক্ষা: 0.45 = 9/20।')

ROWS[10] = (
    '0.08 is 8 hundredths: 8/100, and both terms divide by 4, so 2/25.',
    '0.08 মানে 8 শতাংশ: 8/100, দুয়ো পদ 4 ৰে হৰণ কৰিলে 2/25।',
    {'8/100': ('it is the same value left unreduced',
               'ই একেই মূল্য, সৰল কৰা নাই'),
     '4/5': ('it equals 0.8, ten times the value asked for',
             'ই 0.8 ৰ সমান, সোধা মূল্যৰ দহগুণ'),
     '2/5': ('it equals 0.4, five times the value asked for',
             'ই 0.4 ৰ সমান, সোধা মূল্যৰ পাঁচগুণ')},
    'Check: 0.08 = 2/25.', 'পৰীক্ষা: 0.08 = 2/25।')

ROWS[11] = (
    'Cross-multiply to compare: 3 × 8 = 24 and 5 × 5 = 25, and the larger product belongs to the larger fraction, so 5/8.',
    'তুলনা কৰিবলৈ ক্ৰছ গুণ কৰা: 3 × 8 = 24 আৰু 5 × 5 = 25, ডাঙৰ গুণফল ডাঙৰ ভগ্নাংশৰ, গতিকে 5/8।',
    {'3/5': ('cross-multiplication gives 24 against 25, so it is the smaller one',
             'ক্ৰছ গুণত 25 ৰ বিৰুদ্ধে 24 হয়, গতিকে ই সৰু'),
     'both equal': ('0.6 and 0.625 are not the same number',
                    '0.6 আৰু 0.625 একে সংখ্যা নহয়'),
     'cannot be compared': ('any two fractions can be compared by cross-multiplication',
                            'যিকোনো দুটা ভগ্নাংশ ক্ৰছ গুণেৰে তুলনা কৰিব পাৰি')},
    'Check: 5/8 = 0.625 is greater than 3/5 = 0.6.', 'পৰীক্ষা: 5/8 = 0.625, 3/5 = 0.6 তকৈ ডাঙৰ।')

ROWS[12] = (
    'Put all three over 30: 2/3 = 20/30, 3/5 = 18/30 and 7/10 = 21/30, so 7/10 is the greatest.',
    'তিনিওটা 30 ৰ ওপৰত লেখা: 2/3 = 20/30, 3/5 = 18/30 আৰু 7/10 = 21/30, গতিকে 7/10 আটাইতকৈ ডাঙৰ।',
    {'2/3': ('it is 20/30, one thirtieth below 7/10',
             'ই 20/30, 7/10 তকৈ এটা ত্ৰিশাংশ কম'),
     '3/5': ('it is 18/30, the smallest of the three',
             'ই 18/30, তিনিওটাৰ ভিতৰত সৰু'),
     'all equal': ('20/30, 18/30 and 21/30 are three different values',
                   '20/30, 18/30 আৰু 21/30 তিনিটা বেলেগ মূল্য')},
    'Check: 7/10 = 0.7 is greater than 2/3 = 0.667 and 3/5 = 0.6.',
    'পৰীক্ষা: 7/10 = 0.7, 2/3 = 0.667 আৰু 3/5 = 0.6 তকৈ ডাঙৰ।')

ROWS[13] = (
    'Put all three over 90: 5/6 = 75/90, 7/9 = 70/90 and 11/15 = 66/90, so 11/15 is the least.',
    'তিনিওটা 90 ৰ ওপৰত লেখা: 5/6 = 75/90, 7/9 = 70/90 আৰু 11/15 = 66/90, গতিকে 11/15 আটাইতকৈ সৰু।',
    {'5/6': ('it is 75/90, the greatest of the three',
             'ই 75/90, তিনিওটাৰ ভিতৰত ডাঙৰ'),
     '7/9': ('it is 70/90, which is above 11/15 = 66/90',
             'ই 70/90, 11/15 = 66/90 তকৈ ওপৰত'),
     'all equal': ('75/90, 70/90 and 66/90 are three different values',
                   '75/90, 70/90 আৰু 66/90 তিনিটা বেলেগ মূল্য')},
    'Check: 11/15 = 0.733 is less than 7/9 = 0.778 and 5/6 = 0.833.',
    'পৰীক্ষা: 11/15 = 0.733, 7/9 = 0.778 আৰু 5/6 = 0.833 তকৈ সৰু।')

ROWS[14] = (
    'Write the fraction as a decimal: 1/3 = 0.333..., which is greater than 0.3.',
    'ভগ্নাংশক দশমিকলৈ লেখা: 1/3 = 0.333..., যি 0.3 তকৈ ডাঙৰ।',
    {'0.3': ('it stops at three tenths, while 1/3 is a third',
             'ই তিনি দশাংশত ৰয়, 1/3 এটা তৃতীয়াংশ'),
     'both equal': ('0.3 is 3/10 and 1/3 is 10/30, so they differ',
                    '0.3 মানে 3/10, 1/3 মানে 10/30, গতিকে বেলেগ'),
     'cannot be compared': ('a decimal and a fraction are compared by writing both as decimals',
                            'দশমিক আৰু ভগ্নাংশ দুয়োকে দশমিকলৈ লেখি তুলনা কৰা হয়')},
    'Check: 1/3 = 0.333... is greater than 0.3.', 'পৰীক্ষা: 1/3 = 0.333..., 0.3 তকৈ ডাঙৰ।')

ROWS[15] = (
    'Compare place by place: 0.7 is seven tenths, 0.77 is seven tenths and seven hundredths, and the other two are below one tenth.',
    'স্থান অনুসৰি তুলনা কৰা: 0.7 মানে সাত দশাংশ, 0.77 মানে সাত দশাংশ সাত শতাংশ, বাকী দুটা এক দশাংশৰ তলত।',
    {'0.7': ('it is 0.70, which is three hundredths below 0.77',
             'ই 0.70, 0.77 তকৈ তিনি শতাংশ কম'),
     '0.077': ('it is 77 thousandths, well below one tenth',
               'ই 77 সহস্ৰাংশ, এক দশাংশৰ বহু তলত'),
     '0.07': ('it is seven hundredths, one tenth of 0.7',
              'ই সাত শতাংশ, 0.7 ৰ এক দশাংশ')},
    'Check: 0.77 > 0.7 > 0.077 > 0.07.', 'পৰীক্ষা: 0.77 > 0.7 > 0.077 > 0.07।')

ROWS[16] = (
    'For a repeating decimal let x = 0.333..., then 10x − x = 3, so 9x = 3 and x = 1/3.',
    'পুনৰাবৃত্তি দশমিকৰ বাবে x = 0.333... ধৰা, তেন্তে 10x − x = 3, গতিকে 9x = 3 আৰু x = 1/3।',
    {'3/10': ('it equals 0.3 exactly, with no repetition',
              'ই ঠিক 0.3, পুনৰাবৃত্তি নাই'),
     '1/33': ('it equals 0.0303..., a hundredth of the value',
              'ই 0.0303..., মূল্যৰ এশাংশ'),
     '3/100': ('it equals 0.03, a tenth of the value',
               'ই 0.03, মূল্যৰ দশাংশ')},
    'Check: 0.333... = 1/3.', 'পৰীক্ষা: 0.333... = 1/3।')

ROWS[17] = (
    'Let x = 0.1666..., then 10x = 1.666... and 10x − x = 1.5, so 9x = 1.5 and x = 1/6.',
    'x = 0.1666... ধৰা, তেন্তে 10x = 1.666... আৰু 10x − x = 1.5, গতিকে 9x = 1.5 আৰু x = 1/6।',
    {'1/16': ('it equals 0.0625, a terminating decimal',
              'ই 0.0625, এটা সমাপ্ত দশমিক'),
     '16/100': ('it equals 0.16 exactly, with no repetition',
                'ই ঠিক 0.16, পুনৰাবৃত্তি নাই'),
     '1/5': ('it equals 0.2, above the value asked for',
             'ই 0.2, সোধা মূল্যৰ ওপৰত')},
    'Check: 0.1666... = 1/6.', 'পৰীক্ষা: 0.1666... = 1/6।')

ROWS[18] = (
    'Let x = 0.444..., then 10x − x = 4, so 9x = 4 and x = 4/9.',
    'x = 0.444... ধৰা, তেন্তে 10x − x = 4, গতিকে 9x = 4 আৰু x = 4/9।',
    {'4/45': ('it equals 0.0888..., a fifth of the value',
              'ই 0.0888..., মূল্যৰ পঞ্চমাংশ'),
     '2/5': ('it equals 0.4 exactly, one digit short of the repetition',
             'ই ঠিক 0.4, পুনৰাবৃত্তিৰ এটা অংক কম'),
     '4/90': ('it equals 0.0444..., a tenth of the value',
              'ই 0.0444..., মূল্যৰ দশমাংশ')},
    'Check: 0.444... = 4/9.', 'পৰীক্ষা: 0.444... = 4/9।')

ROWS[19] = (
    'The repeating block is 27, so x = 27/99, and both terms divide by 9, giving 3/11.',
    'পুনৰাবৃত্তি খণ্ড 27, গতিকে x = 27/99, দুয়ো পদ 9 ৰে হৰণ কৰিলে 3/11।',
    {'27/100': ('it equals 0.27 exactly, which stops instead of repeating',
                'ই ঠিক 0.27, পুনৰাবৃত্তি নহৈ ৰয়'),
     '3/10': ('it equals 0.3, not 0.2727...',
              'ই 0.2727... নহয়, 0.3'),
     '27/1000': ('it equals 0.027, a tenth of the value',
                 'ই 0.027, মূল্যৰ দশমাংশ')},
    'Check: 0.272727... = 3/11.', 'পৰীক্ষা: 0.272727... = 3/11।')

ROWS[20] = (
    'Let x = 0.8333..., then 10x = 8.333... and 10x − x = 7.5, so 9x = 7.5 and x = 5/6.',
    'x = 0.8333... ধৰা, তেন্তে 10x = 8.333... আৰু 10x − x = 7.5, গতিকে 9x = 7.5 আৰু x = 5/6।',
    {'8/10': ('it equals 0.8 exactly, with no repetition',
              'ই ঠিক 0.8, পুনৰাবৃত্তি নাই'),
     '83/100': ('it equals 0.83 exactly, one digit short',
                'ই ঠিক 0.83, এটা অংক কম'),
     '5/8': ('it equals 0.625, below the value asked for',
             'ই 0.625, সোধা মূল্যৰ তলত')},
    'Check: 0.8333... = 5/6.', 'পৰীক্ষা: 0.8333... = 5/6।')

ROWS[21] = (
    'Multiply the digits and count the decimal places: 4 × 5 = 20, and the two factors carry two places, so 0.20 = 0.2.',
    'অংক পূৰণ কৰি দশমিক স্থান গণনা কৰা: 4 × 5 = 20, দুয়ো গুণকত দুটা স্থান, গতিকে 0.20 = 0.2।',
    {'2.0': ('it puts the decimal point in the wrong place',
             'ই দশমিক বিন্দু ভুল ঠাইত ৰাখে'),
     '0.02': ('it moves the point one place too far',
              'ই বিন্দু এটা স্থান বেছি আগবঢ়ায়'),
     '0.25': ('it is 0.5 × 0.5, not 0.4 × 0.5',
              'ই 0.4 × 0.5 নহয়, 0.5 × 0.5')},
    'Check: 0.4 × 0.5 = 0.2.', 'পৰীক্ষা: 0.4 × 0.5 = 0.2।')

ROWS[22] = (
    'Multiply 25 by 4 to get 100, and the two factors carry two decimal places, so 2.5 × 0.4 = 1.00 = 1.',
    '25 × 4 = 100, দুয়ো গুণকত দুটা দশমিক স্থান, গতিকে 2.5 × 0.4 = 1.00 = 1।',
    {'0.1': ('it moves the point one place too far',
             'ই বিন্দু এটা স্থান বেছি আগবঢ়ায়'),
     '10': ('it moves the point one place the other way',
            'ই বিন্দু এটা স্থান ওভোতাকৈ লৈ যায়'),
     '0.01': ('it moves the point two places too far',
              'ই বিন্দু দুটা স্থান বেছি আগবঢ়ায়')},
    'Check: 2.5 × 0.4 = 1.', 'পৰীক্ষা: 2.5 × 0.4 = 1।')

ROWS[23] = (
    'Multiply 25 by 4 to get 100, and the three decimal places of 0.25 and 0.4 give 0.100 = 0.1.',
    '25 × 4 = 100, 0.25 আৰু 0.4 ৰ তিনি দশমিক স্থানে 0.100 = 0.1 দিয়ে।',
    {'1': ('it drops the decimal point altogether',
           'ই দশমিক বিন্দু সম্পূৰ্ণ পেলায়'),
     '0.01': ('it moves the point one place too far',
              'ই বিন্দু এটা স্থান বেছি আগবঢ়ায়'),
     '0.14': ('it comes from 0.35 × 0.4, not 0.25 × 0.4',
              'ই 0.25 × 0.4 নহয়, 0.35 × 0.4 ৰ পৰা আহে')},
    'Check: 0.25 × 0.4 = 0.1.', 'পৰীক্ষা: 0.25 × 0.4 = 0.1।')

ROWS[24] = (
    'Dividing by 0.5 is the same as multiplying by 2, so 1.5 ÷ 0.5 = 3.',
    '0.5 ৰে ভাগ কৰা মানে 2 ৰে পূৰণ কৰা, গতিকে 1.5 ÷ 0.5 = 3।',
    {'0.3': ('it divides by 5 instead of by 0.5',
             'ই 0.5 ৰ সলনি 5 ৰে ভাগ কৰে'),
     '30': ('it moves the point one place too far',
            'ই বিন্দু এটা স্থান বেছি আগবঢ়ায়'),
     '0.75': ('it multiplies 1.5 by 0.5 instead of dividing',
              'ই ভাগ নকৰি 1.5 ক 0.5 ৰে পূৰণ কৰে')},
    'Check: 1.5 ÷ 0.5 = 3.', 'পৰীক্ষা: 1.5 ÷ 0.5 = 3।')

ROWS[25] = (
    'Make the divisor a whole number: 0.36 ÷ 0.6 = 3.6 ÷ 6 = 0.6.',
    'হৰণক পূৰ্ণ সংখ্যা কৰা: 0.36 ÷ 0.6 = 3.6 ÷ 6 = 0.6।',
    {'6': ('it divides 3.6 by 0.6 and then drops the point',
           'ই 3.6 ক 0.6 ৰে ভাগি বিন্দু পেলায়'),
     '0.06': ('it moves the point one place too far',
              'ই বিন্দু এটা স্থান বেছি আগবঢ়ায়'),
     '1.6': ('it comes from 0.96 ÷ 0.6, as if the numbers were added',
             'ই 0.36 আৰু 0.6 যোগ কৰা যেন 0.96 ÷ 0.6 ৰ পৰা আহে')},
    'Check: 0.36 ÷ 0.6 = 0.6.', 'পৰীক্ষা: 0.36 ÷ 0.6 = 0.6।')

ROWS[26] = (
    'Make the divisor a whole number: 0.024 ÷ 0.6 = 0.24 ÷ 6 = 0.04.',
    'হৰণক পূৰ্ণ সংখ্যা কৰা: 0.024 ÷ 0.6 = 0.24 ÷ 6 = 0.04।',
    {'0.4': ('it moves the point one place too far',
             'ই বিন্দু এটা স্থান বেছি আগবঢ়ায়'),
     '4': ('it drops the point and the leading zeros',
           'ই বিন্দু আৰু আগৰ শূন্যসমূহ পেলায়'),
     '0.004': ('it moves the point one place the other way',
               'ই বিন্দু এটা স্থান ওভোতাকৈ লৈ যায়')},
    'Check: 0.024 ÷ 0.6 = 0.04.', 'পৰীক্ষা: 0.024 ÷ 0.6 = 0.04।')

ROWS[27] = (
    'Take the LCM of the denominators, 6, and add the equivalents: 3/6 + 2/6 = 5/6.',
    'হৰণকবোৰৰ ল.সা.গু. 6 লৈ সমতুল্য ভগ্নাংশ যোগ কৰা: 3/6 + 2/6 = 5/6।',
    {'2/5': ('it adds the numerators and the denominators separately',
             'ই লৱণক আৰু হৰণক বেলেগে বেলেগে যোগ কৰে'),
     '1/6': ('it subtracts the second fraction instead of adding',
             'ই যোগ নকৰি দ্বিতীয় ভগ্নাংশ বিয়োগ কৰে'),
     '2/6': ('it adds 2 and 3 but forgets to raise 1/2 to sixths',
             'ই 2 আৰু 3 যোগ কৰে কিন্তু 1/2 ক ষষ্ঠাংশলৈ নানে')},
    'Check: 1/2 + 1/3 = 5/6.', 'পৰীক্ষা: 1/2 + 1/3 = 5/6।')

ROWS[28] = (
    'Take the LCM of 4 and 6, which is 12: 9/12 + 2/12 = 11/12.',
    '4 আৰু 6 ৰ ল.সা.গু. 12: 9/12 + 2/12 = 11/12।',
    {'4/10': ('it adds the numerators and the denominators separately',
              'ই লৱণক আৰু হৰণক বেলেগে বেলেগে যোগ কৰে'),
     '2/3': ('it takes 1/6 as 1/12 and so loses a twelfth',
             'ই 1/6 ক 1/12 ধৰি এটা দ্বাদশাংশ হেৰুৱায়'),
     '7/12': ('it subtracts 2/12 from 9/12 instead of adding',
              'ই যোগ নকৰি 9/12 ৰ পৰা 2/12 বিয়োগ কৰে')},
    'Check: 3/4 + 1/6 = 11/12.', 'পৰীক্ষা: 3/4 + 1/6 = 11/12।')

ROWS[29] = (
    'Take the LCM of 6 and 3, which is 6: 5/6 − 2/6 = 3/6 = 1/2.',
    '6 আৰু 3 ৰ ল.সা.গু. 6: 5/6 − 2/6 = 3/6 = 1/2।',
    {'2/3': ('it subtracts 1/6 instead of 1/3',
             'ই 1/3 ৰ সলনি 1/6 বিয়োগ কৰে'),
     '1/3': ('it takes the second fraction as half of 2/3',
             'ই দ্বিতীয় ভগ্নাংশক 2/3 ৰ আধা ধৰে'),
     '3/5': ('it subtracts the numerators and the denominators separately',
             'ই লৱণক আৰু হৰণক বেলেগে বেলেগে বিয়োগ কৰে')},
    'Check: 5/6 − 1/3 = 1/2.', 'পৰীক্ষা: 5/6 − 1/3 = 1/2।')

ROWS[30] = (
    'Take the LCM of 8 and 4, which is 8: 7/8 − 6/8 = 1/8.',
    '8 আৰু 4 ৰ ল.সা.গু. 8: 7/8 − 6/8 = 1/8।',
    {'1/4': ('it takes 3/4 as 5/8 and subtracts that',
             'ই 3/4 ক 5/8 ধৰি বিয়োগ কৰে'),
     '3/8': ('it comes from 4/8 − 1/8, not 7/8 − 6/8',
             'ই 7/8 − 6/8 নহয়, 4/8 − 1/8 ৰ পৰা আহে'),
     '1/2': ('it subtracts 7 − 3 over 8 without raising 3/4 to eighths',
             'ই 3/4 ক অষ্টাংশলৈ নানি 8 ৰ ওপৰত 7 − 3 বিয়োগ কৰে')},
    'Check: 7/8 − 3/4 = 1/8.', 'পৰীক্ষা: 7/8 − 3/4 = 1/8।')

ROWS[31] = (
    'Take the LCM of 5 and 10, which is 10: 4/10 + 3/10 = 7/10.',
    '5 আৰু 10 ৰ ল.সা.গু. 10: 4/10 + 3/10 = 7/10।',
    {'5/15': ('it adds the numerators and the denominators separately',
              'ই লৱণক আৰু হৰণক বেলেগে বেলেগে যোগ কৰে'),
     '1/2': ('it takes 2/5 as 1/5 and so loses a tenth',
             'ই 2/5 ক 1/5 ধৰি এটা দশাংশ হেৰুৱায়'),
     '5/7': ('it adds 2 and 3 over 5 and 10 read as one number',
             'ই 2 আৰু 3 যোগ কৰি 5 আৰু 10 ক এটা সংখ্যা হিচাপে পঢ়ে')},
    'Check: 2/5 + 3/10 = 7/10.', 'পৰীক্ষা: 2/5 + 3/10 = 7/10।')

ROWS[32] = (
    'Multiply numerator by numerator and denominator by denominator, then reduce: 6/12 = 1/2.',
    'লৱণক লৱণকৰে আৰু হৰণক হৰণকৰে পূৰণ কৰি সৰল কৰা: 6/12 = 1/2।',
    {'1/4': ('it cancels 3 with 3 and 2 with 4 in the wrong places',
             'ই 3 ৰ সৈতে 3 আৰু 2 ৰ সৈতে 4 ভুল ঠাইত কটা কৰে'),
     '6/7': ('it adds the numerators and the denominators',
             'ই লৱণক আৰু হৰণক যোগ কৰে'),
     '3/2': ('it inverts the second fraction before multiplying',
             'ই পূৰণৰ আগতে দ্বিতীয় ভগ্নাংশ ওভোটায়')},
    'Check: 2/3 × 3/4 = 1/2.', 'পৰীক্ষা: 2/3 × 3/4 = 1/2।')

ROWS[33] = (
    'Cancel the common factor 5 before multiplying: 4/5 × 5/8 = 4/8 = 1/2.',
    'পূৰণৰ আগতে সাধাৰণ গুণনীয়ক 5 কটা: 4/5 × 5/8 = 4/8 = 1/2।',
    {'2/5': ('it keeps 4/5 and halves only the 8',
             'ই 4/5 ৰাখি মাথোঁ 8 ক আধা কৰে'),
     '4/5': ('it multiplies by 1 instead of by 5/8',
             'ই 5/8 ৰ সলনি 1 ৰে পূৰণ কৰে'),
     '5/2': ('it inverts the product after multiplying',
             'ই পূৰণৰ পিছত গুণফল ওভোটায়')},
    'Check: 4/5 × 5/8 = 1/2.', 'পৰীক্ষা: 4/5 × 5/8 = 1/2।')

ROWS[34] = (
    'Dividing by a fraction means multiplying by its reciprocal: 3/7 × 14/9 = 2/3.',
    'ভগ্নাংশৰে ভাগ কৰা মানে তাৰ ওলোটা ভগ্নাংশৰে পূৰণ কৰা: 3/7 × 14/9 = 2/3।',
    {'3/2': ('it inverts the first fraction instead of the second',
             'ই দ্বিতীয়ৰ সলনি প্ৰথম ভগ্নাংশ ওভোটায়'),
     '27/98': ('it multiplies the two fractions instead of dividing',
               'ই ভাগ নকৰি দুয়ো ভগ্নাংশ পূৰণ কৰে'),
     '1/2': ('it cancels 3 with 14 and 7 with 9 in the wrong places',
             'ই 3 ৰ সৈতে 14 আৰু 7 ৰ সৈতে 9 ভুল ঠাইত কটা কৰে')},
    'Check: 3/7 ÷ 9/14 = 2/3.', 'পৰীক্ষা: 3/7 ÷ 9/14 = 2/3।')

ROWS[35] = (
    'Multiply by the reciprocal: 5/6 × 3/10 = 15/60 = 1/4.',
    'ওলোটা ভগ্নাংশৰে পূৰণ কৰা: 5/6 × 3/10 = 15/60 = 1/4।',
    {'4': ('it divides the other way round, 10/3 ÷ 5/6',
           'ই ওভোতাকৈ ভাগ কৰে, 10/3 ÷ 5/6'),
     '50/18': ('it multiplies 5/6 by 10/3 instead of by 3/10',
               'ই 3/10 ৰ সলনি 5/6 ক 10/3 ৰে পূৰণ কৰে'),
     '1/2': ('it halves the correct answer',
             'ই শুদ্ধ উত্তৰক আধা কৰে')},
    'Check: 5/6 ÷ 10/3 = 1/4.', 'পৰীক্ষা: 5/6 ÷ 10/3 = 1/4।')

ROWS[36] = (
    'Multiply across and reduce: 2/9 × 3/8 = 6/72 = 1/12.',
    'পোনপটীয়াকৈ পূৰণ কৰি সৰল কৰা: 2/9 × 3/8 = 6/72 = 1/12।',
    {'1/6': ('it cancels 3 with 9 and then forgets the 2',
             'ই 3 ৰ সৈতে 9 কটা কৰি 2 পাহৰি যায়'),
     '1/24': ('it keeps 3/72 instead of 6/72',
              'ই 6/72 ৰ সলনি 3/72 ৰাখে'),
     '2/3': ('it multiplies only the numerators',
             'ই মাথোঁ লৱণকবোৰ পূৰণ কৰে')},
    'Check: 2/9 × 3/8 = 1/12.', 'পৰীক্ষা: 2/9 × 3/8 = 1/12।')

ROWS[37] = (
    'Multiply the whole number by the denominator and add the numerator: 2 × 4 + 3 = 11, over 4.',
    'পূৰ্ণ সংখ্যাক হৰণকৰে পূৰণ কৰি লৱণক যোগ কৰা: 2 × 4 + 3 = 11, হৰণক 4।',
    {'9/4': ('it uses 2 × 4 + 1 instead of 2 × 4 + 3',
             'ই 2 × 4 + 3 ৰ সলনি 2 × 4 + 1 ব্যৱহাৰ কৰে'),
     '23/4': ('it glues the whole number and the numerator together',
              'ই পূৰ্ণ সংখ্যা আৰু লৱণক লগাই দিয়ে'),
     '7/4': ('it adds 4 and 3 without multiplying by 2',
             'ই 2 ৰে পূৰণ নকৰি 4 আৰু 3 যোগ কৰে')},
    'Check: 2 3/4 = 11/4.', 'পৰীক্ষা: 2 3/4 = 11/4।')

ROWS[38] = (
    'Divide 17 by 5: the quotient 3 is the whole number and the remainder 2 goes over 5, giving 3 2/5.',
    '17 ক 5 ৰে ভাগ কৰা: ভাগফল 3 পূৰ্ণ সংখ্যা, ভাগশেষ 2 ওপৰত 5, গতিকে 3 2/5।',
    {'2 3/5': ('it swaps the quotient and the remainder',
               'ই ভাগফল আৰু ভাগশেষৰ ঠাই সলনি কৰে'),
     '3 1/5': ('it takes the remainder as 1',
               'ই ভাগশেষ 1 ধৰে'),
     '5 2/3': ('it inverts the divisor and the remainder',
               'ই হৰণক আৰু ভাগশেষ ওভোটায়')},
    'Check: 17/5 = 3 2/5.', 'পৰীক্ষা: 17/5 = 3 2/5।')

ROWS[39] = (
    'Add the whole numbers and the fractions separately: 3 + 1 = 4 and 1/2 + 3/4 = 5/4 = 1 1/4, so 5 1/4.',
    'পূৰ্ণ সংখ্যা আৰু ভগ্নাংশ বেলেগে বেলেগে যোগ কৰা: 3 + 1 = 4 আৰু 1/2 + 3/4 = 5/4 = 1 1/4, গতিকে 5 1/4।',
    {'4 1/4': ('it adds only the whole numbers and ignores the carry',
               'ই মাথোঁ পূৰ্ণ সংখ্যা যোগ কৰি কেৰী পাহৰে'),
     '5 3/4': ('it adds 1/2 and 3/4 as 1 and keeps 3/4',
               'ই 1/2 আৰু 3/4 ক 1 ধৰি 3/4 ৰাখে'),
     '4 3/4': ('it keeps 3/4 and drops the 1/2',
               'ই 1/2 পেলাই 3/4 ৰাখে')},
    'Check: 3 1/2 + 1 3/4 = 5 1/4.', 'পৰীক্ষা: 3 1/2 + 1 3/4 = 5 1/4।')

ROWS[40] = (
    'Convert to improper fractions: 13/3 − 5/2 = 26/6 − 15/6 = 11/6 = 1 5/6.',
    'অশুদ্ধ ভগ্নাংশলৈ ৰূপান্তৰ কৰা: 13/3 − 5/2 = 26/6 − 15/6 = 11/6 = 1 5/6।',
    {'2 1/6': ('it subtracts the wholes and the fractions separately without borrowing',
               'ই ধাৰ নলৈ পূৰ্ণ সংখ্যা আৰু ভগ্নাংশ বেলেগে বিয়োগ কৰে'),
     '1 1/6': ('it loses a sixth in the conversion',
               'ই ৰূপান্তৰত এটা ষষ্ঠাংশ হেৰুৱায়'),
     '2 5/6': ('it adds instead of subtracting',
               'ই বিয়োগ নকৰি যোগ কৰে')},
    'Check: 4 1/3 − 2 1/2 = 1 5/6.', 'পৰীক্ষা: 4 1/3 − 2 1/2 = 1 5/6।')

ROWS[41] = (
    'Convert both to improper fractions and multiply: 3/2 × 8/3 = 24/6 = 4.',
    'দুয়োকে অশুদ্ধ ভগ্নাংশলৈ ৰূপান্তৰ কৰি পূৰণ কৰা: 3/2 × 8/3 = 24/6 = 4।',
    {'3': ('it adds the two mixed numbers instead of multiplying',
           'ই পূৰণ নকৰি দুয়ো মিশ্ৰ সংখ্যা যোগ কৰে'),
     '6': ('it multiplies 3 by 2 and ignores the fractions',
           'ই 3 ক 2 ৰে পূৰণ কৰি ভগ্নাংশ পাহৰে'),
     '2': ('it multiplies only the whole numbers',
           'ই মাথোঁ পূৰ্ণ সংখ্যা পূৰণ কৰে')},
    'Check: 1 1/2 × 2 2/3 = 4.', 'পৰীক্ষা: 1 1/2 × 2 2/3 = 4।')

ROWS[42] = (
    'Multiply by the reciprocal of 4/9: 2/3 × 9/4 = 18/12 = 3/2.',
    '4/9 ৰ ওলোটা ভগ্নাংশৰে পূৰণ কৰা: 2/3 × 9/4 = 18/12 = 3/2।',
    {'2/3': ('it returns the first fraction unchanged',
             'ই প্ৰথম ভগ্নাংশ অপৰিৱৰ্তিত ঘূৰাই দিয়ে'),
     '8/27': ('it multiplies the two fractions instead of dividing',
              'ই ভাগ নকৰি দুয়ো ভগ্নাংশ পূৰণ কৰে'),
     '1/2': ('it inverts the first fraction instead of the second',
             'ই দ্বিতীয়ৰ সলনি প্ৰথম ভগ্নাংশ ওভোটায়')},
    'Check: (2/3) ÷ (4/9) = 3/2.', 'পৰীক্ষা: (2/3) ÷ (4/9) = 3/2।')

ROWS[43] = (
    'Work the brackets first: 1/2 + 1/3 = 5/6 and 1/2 − 1/3 = 1/6, so the quotient is 5/6 ÷ 1/6 = 5.',
    'প্ৰথমে বন্ধনী কৰা: 1/2 + 1/3 = 5/6 আৰু 1/2 − 1/3 = 1/6, গতিকে ভাগফল 5/6 ÷ 1/6 = 5।',
    {'1/5': ('it inverts the quotient at the end',
             'ই শেষত ভাগফল ওভোটায়'),
     '5/6': ('it stops after the sum and never divides',
             'ই যোগৰ পিছত ৰয়, ভাগ নকৰে'),
     '1': ('it assumes the two brackets are equal',
           'ই দুয়ো বন্ধনী সমান ধৰে')},
    'Check: (1/2 + 1/3) ÷ (1/2 − 1/3) = 5.', 'পৰীক্ষা: (1/2 + 1/3) ÷ (1/2 − 1/3) = 5।')

ROWS[44] = (
    'Work the bracket first: 3/4 × 8/9 = 2/3, and 2/3 ÷ 2/3 = 1.',
    'প্ৰথমে বন্ধনী কৰা: 3/4 × 8/9 = 2/3, আৰু 2/3 ÷ 2/3 = 1।',
    {'2/3': ('it stops at the product and never divides',
             'ই গুণফলত ৰয়, ভাগ নকৰে'),
     '3/2': ('it inverts the divisor instead of multiplying by it',
             'ই হৰণকৰে পূৰণ নকৰি তাক ওভোটায়'),
     '4/9': ('it multiplies by 2/3 instead of dividing by it',
             'ই 2/3 ৰে ভাগ নকৰি তাৰে পূৰণ কৰে')},
    'Check: (3/4 × 8/9) ÷ (2/3) = 1.', 'পৰীক্ষা: (3/4 × 8/9) ÷ (2/3) = 1।')

ROWS[45] = (
    'Simplify each bracket first: 1 − 1/2 = 1/2 and 1 − 1/3 = 2/3, so the product is 1/3.',
    'প্ৰত্যেক বন্ধনী সৰল কৰা: 1 − 1/2 = 1/2 আৰু 1 − 1/3 = 2/3, গতিকে গুণফল 1/3।',
    {'1/2': ('it uses only the first bracket',
             'ই মাথোঁ প্ৰথম বন্ধনী লয়'),
     '2/3': ('it uses only the second bracket',
             'ই মাথোঁ দ্বিতীয় বন্ধনী লয়'),
     '1/6': ('it multiplies the two parts taken away, 1/2 × 1/3, instead of what remains',
             'ই বাকী থকা অংশৰ সলনি আঁতৰোৱা অংশ 1/2 × 1/3 পূৰণ কৰে')},
    'Check: (1 − 1/2)(1 − 1/3) = 1/3.', 'পৰীক্ষা: (1 − 1/2)(1 − 1/3) = 1/3।')

ROWS[46] = (
    'The LCM of two fractions is the LCM of the numerators over the HCF of the denominators: 6 over 1, so 6.',
    'দুটা ভগ্নাংশৰ ল.সা.গু. = লৱণকৰ ল.সা.গু. ÷ হৰণকৰ গ.সা.গু.: 6 ÷ 1, গতিকে 6।',
    {'1/2': ('it divides the HCF of the numerators by the LCM of the denominators',
             'ই লৱণকৰ গ.সা.গু. ক হৰণকৰ ল.সা.গু. ৰে ভাগ কৰে'),
     '1/6': ('it turns the correct answer upside down',
             'ই শুদ্ধ উত্তৰটো ওভোটায়'),
     '12': ('it takes the LCM of the denominators only',
            'ই মাথোঁ হৰণকৰ ল.সা.গু. লয়')},
    'Check: LCM(2/3, 3/4) = 6.', 'পৰীক্ষা: ল.সা.গু.(2/3, 3/4) = 6।')

ROWS[47] = (
    'The HCF of two fractions is the HCF of the numerators over the LCM of the denominators: 2 over 75, so 2/75.',
    'দুটা ভগ্নাংশৰ গ.সা.গু. = লৱণকৰ গ.সা.গু. ÷ হৰণকৰ ল.সা.গু.: 2 ÷ 75, গতিকে 2/75।',
    {'2/5': ('it takes the HCF of the numerators over the HCF of the denominators',
             'ই লৱণকৰ গ.সা.গু. ক হৰণকৰ গ.সা.গু. ৰ ওপৰত ৰাখে'),
     '2/15': ('it uses only the first denominator',
              'ই মাথোঁ প্ৰথম হৰণক ব্যৱহাৰ কৰে'),
     '24/375': ('it multiplies the fractions instead of finding their HCF',
                'ই গ.সা.গু. নিবিচৰি ভগ্নাংশ দুটা পূৰণ কৰে')},
    'Check: HCF(6/15, 4/25) = 2/75.', 'পৰীক্ষা: গ.সা.গু.(6/15, 4/25) = 2/75।')

ROWS[48] = (
    'The LCM of 1/2 and 1/3 is LCM(1,1) over HCF(2,3), which is 1 over 1, so 1.',
    '1/2 আৰু 1/3 ৰ ল.সা.গু. = ল.সা.গু.(1,1) ÷ গ.সা.গু.(2,3) = 1 ÷ 1, গতিকে 1।',
    {'6': ('it takes the LCM of the denominators only',
           'ই মাথোঁ হৰণকৰ ল.সা.গু. লয়'),
     '1/6': ('it divides 1 by the LCM of the denominators',
             'ই 1 ক হৰণকৰ ল.সা.গু. ৰে ভাগ কৰে'),
     '5/6': ('it adds the two fractions instead of finding their LCM',
             'ই ল.সা.গু. নিবিচৰি দুয়ো ভগ্নাংশ যোগ কৰে')},
    'Check: LCM(1/2, 1/3) = 1.', 'পৰীক্ষা: ল.সা.গু.(1/2, 1/3) = 1।')

ROWS[49] = (
    'To round to two places, look at the third digit: 5 or more raises the second place, so 0.375 becomes 0.38.',
    'দুটা স্থানলৈ ঘূৰণ কৰিবলৈ তৃতীয় অংক চোৱা: 5 বা তাতোধিক হলে দ্বিতীয় স্থান বাঢ়ে, গতিকে 0.375 ৰ পৰা 0.38।',
    {'0.37': ('it cuts the digits off instead of rounding up',
              'ই ঘূৰণ নকৰি অংক কাটি পেলায়'),
     '0.4': ('it rounds to one place, not two',
             'ই দুটাৰ সলনি এটা স্থানলৈ ঘূৰণ কৰে'),
     '0.375': ('it leaves three places, which is not rounded',
               'ই তিনি স্থান এৰি দিয়ে, ঘূৰণ কৰা নাই')},
    'Check: 0.375 rounded to two places is 0.38.', 'পৰীক্ষা: 0.375 দুটা স্থানলৈ ঘূৰণ কৰিলে 0.38।')

ROWS[50] = (
    'To round to three places, look at the fourth digit: 6 raises the third place, so 12.3456 becomes 12.346.',
    'তিনিটা স্থানলৈ ঘূৰণ কৰিবলৈ চতুৰ্থ অংক চোৱা: 6 এ তৃতীয় স্থান বঢ়ায়, গতিকে 12.3456 ৰ পৰা 12.346।',
    {'12.345': ('it cuts the digits off instead of rounding up',
                'ই ঘূৰণ নকৰি অংক কাটি পেলায়'),
     '12.35': ('it rounds to two places, not three',
               'ই তিনিৰ সলনি দুটা স্থানলৈ ঘূৰণ কৰে'),
     '12.344': ('it rounds the third place down when the next digit is 6',
                'পৰৱৰ্তী অংক 6 হলে ই তৃতীয় স্থান তললৈ ঘূৰণ কৰে')},
    'Check: 12.3456 rounded to three places is 12.346.',
    'পৰীক্ষা: 12.3456 তিনিটা স্থানলৈ ঘূৰণ কৰিলে 12.346।')

ROWS[51] = (
    'Count the digits after the decimal point: 0.0045 has four, the two zeros included.',
    'দশমিক বিন্দুৰ পিছৰ অংক গণনা কৰা: 0.0045 ত চাৰিটা, দুটা শূন্য ধৰি।',
    {'2': ('it counts only the non-zero digits 4 and 5',
           'ই মাথোঁ অশূন্য অংক 4 আৰু 5 গণে'),
     '3': ('it counts 45 as a single digit',
           'ই 45 ক এটা অংক ধৰে'),
     '5': ('it counts the leading zero twice',
           'ই আগৰ শূন্য দুবাৰ গণে')},
    'Check: 0.0045 has four decimal places.', 'পৰীক্ষা: 0.0045 ত চাৰিটা দশমিক স্থান আছে।')

ROWS[52] = (
    'A half or more rounds up to the next whole number, so 3.5 becomes 4.',
    'আধা বা তাতোধিক হলে পৰৱৰ্তী পূৰ্ণ সংখ্যালৈ বাঢ়ে, গতিকে 3.5 ৰ পৰা 4।',
    {'3': ('it drops the .5 instead of rounding it up',
           'ই .5 ক বঢ়োৱাৰ সলনি পেলায়'),
     '3.5': ('it is not a whole number at all',
             'ই পূৰ্ণ সংখ্যাই নহয়'),
     '5': ('it rounds up two steps',
           'ই দুটা স্তৰ বাঢ়ে')},
    'Check: 3.5 rounded to the nearest whole number is 4.',
    'পৰীক্ষা: 3.5 নিকটতম পূৰ্ণ সংখ্যালৈ ঘূৰণ কৰিলে 4।')

ROWS[53] = (
    'To round to one place, look at the second digit: 9 raises the first place, so 0.099 becomes 0.1.',
    'এটা স্থানলৈ ঘূৰণ কৰিবলৈ দ্বিতীয় অংক চোৱা: 9 এ প্ৰথম স্থান বঢ়ায়, গতিকে 0.099 ৰ পৰা 0.1।',
    {'0.0': ('it cuts the digits off instead of rounding up',
             'ই ঘূৰণ নকৰি অংক কাটি পেলায়'),
     '0.09': ('it rounds to two places, not one',
              'ই এটাৰ সলনি দুটা স্থানলৈ ঘূৰণ কৰে'),
     '0.2': ('it carries the 9 up to 2 instead of 1',
             'ই 9 ক 1 ৰ সলনি 2 লৈ বঢ়ায়')},
    'Check: 0.099 rounded to one place is 0.1.', 'পৰীক্ষা: 0.099 এটা স্থানলৈ ঘূৰণ কৰিলে 0.1।')

ROWS[54] = (
    'The number of pieces is the whole length divided by the piece length: 5/6 ÷ 1/12 = 5/6 × 12 = 10.',
    'টুকুৰাৰ সংখ্যা = মুঠ দীঘ ÷ টুকুৰাৰ দীঘ: 5/6 ÷ 1/12 = 5/6 × 12 = 10।',
    {'12': ('it divides 1 by 1/12 and ignores the 5/6',
            'ই 5/6 পাহৰি 1 ক 1/12 ৰে ভাগ কৰে'),
     '5': ('it divides only the numerators',
           'ই মাথোঁ লৱণকবোৰ ভাগ কৰে'),
     '8': ('it loses two pieces in the division',
           'ই ভাগত দুটা টুকুৰা হেৰুৱায়')},
    'Check: (5/6) ÷ (1/12) = 10 pieces.', 'পৰীক্ষা: (5/6) ÷ (1/12) = 10 টুকুৰা।')

ROWS[55] = (
    'Divide by the fraction to find the whole: 60 ÷ 3/4 = 60 × 4/3 = 80.',
    'সমগ্ৰ বিচাৰিবলৈ ভগ্নাংশৰে ভাগ কৰা: 60 ÷ 3/4 = 60 × 4/3 = 80।',
    {'45': ('it takes 3/4 of 60 instead of dividing by 3/4',
            'ই 3/4 ৰে ভাগ নকৰি 60 ৰ 3/4 লয়'),
     '90': ('it adds half of 60 to 60',
            'ই 60 ৰ আধা 60 ৰ সৈতে যোগ কৰে'),
     '75': ('it divides 60 by 4 and then adds 60',
            'ই 60 ক 4 ৰে ভাগি 60 যোগ কৰে')},
    'Check: 3/4 of 80 is 60.', 'পৰীক্ষা: 80 ৰ 3/4 = 60।')

ROWS[56] = (
    'A fraction of a number multiplies: 250 × 2/5 = 500/5 = 100.',
    'সংখ্যাৰ ভগ্নাংশ পূৰণ কৰি উলিওৱা: 250 × 2/5 = 500/5 = 100।',
    {'50': ('it takes one fifth of 250 instead of two fifths',
            'ই 250 ৰ দুই পঞ্চমাংশৰ সলনি এক পঞ্চমাংশ লয়'),
     '125': ('it takes one half of 250',
             'ই 250 ৰ আধা লয়'),
     '150': ('it takes three fifths of 250',
             'ই 250 ৰ তিনি পঞ্চমাংশ লয়')},
    'Check: 2/5 of 250 = 100.', 'পৰীক্ষা: 250 ৰ 2/5 = 100।')

ROWS[57] = (
    'The amount spent is the fraction times the whole: 3/5 × 1000 = 600 rupees.',
    'খৰচ = ভগ্নাংশ × সমগ্ৰ: 3/5 × 1000 = 600 টকা।',
    {'₹300': ('it takes 3/10 of 1000 instead of 3/5',
              'ই 3/5 ৰ সলনি 1000 ৰ 3/10 লয়'),
     '₹500': ('it takes one half of 1000',
              'ই 1000 ৰ আধা লয়'),
     '₹400': ('it takes 2/5 of 1000',
              'ই 1000 ৰ 2/5 লয়')},
    'Check: 3/5 of 1000 = 600 rupees.', 'পৰীক্ষা: 1000 ৰ 3/5 = 600 টকা।')

ROWS[58] = (
    'Take the two shares in turn: 1/4 of 120 = 30 and 1/3 of 120 = 40, so 120 − 30 − 40 = 50 rupees are left.',
    'দুয়ো অংশ ক্ৰমে লোৱা: 120 ৰ 1/4 = 30 আৰু 120 ৰ 1/3 = 40, গতিকে 120 − 30 − 40 = 50 টকা ৰয়।',
    {'₹60': ('it takes 30 and 30, reading 1/3 as 1/4',
             'ই 1/3 ক 1/4 ধৰি 30 আৰু 30 লয়'),
     '₹70': ('it takes 30 and 20, reading 1/3 as 1/6',
             'ই 1/3 ক 1/6 ধৰি 30 আৰু 20 লয়'),
     '₹40': ('it subtracts the 40 twice',
             'ই 40 ক দুবাৰ বিয়োগ কৰে')},
    'Check: 120 − 30 − 40 = 50.', 'পৰীক্ষা: 120 − 30 − 40 = 50।')

ROWS[59] = (
    'Divide the whole weight by the weight of one packet: 7/8 ÷ 1/8 = 7.',
    'মুঠ ওজনক এটা পেকেটৰ ওজনৰে ভাগ কৰা: 7/8 ÷ 1/8 = 7।',
    {'8': ('it divides 1 by 1/8 and ignores the 7/8',
           'ই 7/8 পাহৰি 1 ক 1/8 ৰে ভাগ কৰে'),
     '14': ('it doubles the correct count',
            'ই শুদ্ধ সংখ্যা দুগুণ কৰে'),
     '1': ('it assumes the whole weight fills one packet',
           'ই মুঠ ওজন এটা পেকেটত ধৰি লয়')},
    'Check: (7/8) ÷ (1/8) = 7 packets.', 'পৰীক্ষা: (7/8) ÷ (1/8) = 7 পেকেট।')

ROWS[60] = (
    'A percentage is a fraction over 100: 25% = 25/100 = 1/4.',
    'শতকৰা মানে 100 ৰ ওপৰত ভগ্নাংশ: 25% = 25/100 = 1/4।',
    {'1/5': ('it equals 20%, not 25%',
             'ই 25% নহয়, 20% ৰ সমান'),
     '2/5': ('it equals 40%, not 25%',
             'ই 25% নহয়, 40% ৰ সমান'),
     '1/25': ('it equals 4%, a quarter of the value',
              'ই 4% ৰ সমান, মূল্যৰ চাৰিভাগৰ এভাগ')},
    'Check: 25% = 1/4.', 'পৰীক্ষা: 25% = 1/4।')

ROWS[61] = (
    '12.5% is 12.5/100, and multiplying both terms by 8 gives 1/8.',
    '12.5% মানে 12.5/100, দুয়ো পদ 8 ৰে পূৰণ কৰিলে 1/8।',
    {'1/12': ('it equals 8.33%, not 12.5%',
              'ই 12.5% নহয়, 8.33% ৰ সমান'),
     '1/6': ('it equals 16.67%, above 12.5%',
             'ই 16.67% ৰ সমান, 12.5% তকৈ ওপৰত'),
     '1/4': ('it equals 25%, twice the value asked for',
             'ই 25% ৰ সমান, সোধা মূল্যৰ দুগুণ')},
    'Check: 12.5% = 1/8.', 'পৰীক্ষা: 12.5% = 1/8।')

ROWS[62] = (
    'Multiply the fraction by 100: 3/5 × 100 = 60, so 60%.',
    'ভগ্নাংশক 100 ৰে পূৰণ কৰা: 3/5 × 100 = 60, গতিকে 60%।',
    {'35%': ('it writes the two digits 3 and 5 side by side',
             'ই 3 আৰু 5 অংক দুটা কাষে কাষে লেখে'),
     '53%': ('it writes the digits in reverse order',
             'ই অংক দুটা ওভোটাকৈ লেখে'),
     '80%': ('it is 4/5, not 3/5',
             'ই 3/5 নহয়, 4/5')},
    'Check: 3/5 = 60%.', 'পৰীক্ষা: 3/5 = 60%।')

ROWS[63] = (
    'A decimal becomes a percentage when multiplied by 100: 0.2 × 100 = 20%.',
    'দশমিকক 100 ৰে পূৰণ কৰিলে শতকৰা হয়: 0.2 × 100 = 20%।',
    {'2%': ('it forgets to multiply by 100',
           'ই 100 ৰে পূৰণ কৰিবলৈ পাহৰে'),
     '200%': ('it multiplies by 100 twice',
              'ই দুবাৰ 100 ৰে পূৰণ কৰে'),
     '0.2%': ('it keeps the decimal and adds only the sign',
              'ই দশমিক ৰাখি মাথোঁ চিহ্ন যোগ কৰে')},
    'Check: 0.2 = 20%.', 'পৰীক্ষা: 0.2 = 20%।')

ROWS[64] = (
    'Multiply by 100: 5/8 × 100 = 500/8 = 62.5, so 62.5%.',
    '100 ৰে পূৰণ কৰা: 5/8 × 100 = 500/8 = 62.5, গতিকে 62.5%।',
    {'58%': ('it writes the digits 5 and 8 side by side',
             'ই 5 আৰু 8 অংক দুটা কাষে কাষে লেখে'),
     '85%': ('it writes the digits in reverse order',
             'ই অংক দুটা ওভোটাকৈ লেখে'),
     '65%': ('it is 13/20, not 5/8',
             'ই 5/8 নহয়, 13/20')},
    'Check: 5/8 = 62.5%.', 'পৰীক্ষা: 5/8 = 62.5%।')

ROWS[65] = (
    'A proper fraction has a numerator smaller than its denominator, so its value is always below 1.',
    'সঠিক ভগ্নাংশৰ লৱণক হৰণকতকৈ সৰু, গতিকে ইয়াৰ মূল্য সদায় 1 তকৈ কম।',
    {'greater than 1': ('that describes an improper fraction, where the numerator is larger',
                        'ই অশুদ্ধ ভগ্নাংশৰ কথা কয়, যত লৱণক ডাঙৰ'),
     'equal to 1': ('that happens only when the numerator equals the denominator',
                    'ই মাথোঁ লৱণক হৰণকৰ সমান হলে হয়'),
     'a whole number': ('a proper fraction lies strictly between two whole numbers',
                        'সঠিক ভগ্নাংশ দুটা পূৰ্ণ সংখ্যাৰ মাজত থাকে')},
    'Check: a proper fraction is always less than 1.',
    'পৰীক্ষা: সঠিক ভগ্নাংশ সদায় 1 তকৈ কম।')

ROWS[66] = (
    'Division by zero has no answer, because no number multiplied by 0 gives 1, so 1/0 is undefined.',
    'শূন্যৰে ভাগ কৰাৰ উত্তৰ নাই, কাৰণ 0 ৰে পূৰণ কৰি 1 নাপায়, গতিকে 1/0 অসংজ্ঞায়িত।',
    {'0': ('it treats the zero as the quotient, but 0 × 0 is not 1',
           'ই শূন্যক ভাগফল ধৰে, কিন্তু 0 × 0 = 1 নহয়'),
     '1': ('it assumes dividing by zero leaves the number unchanged',
           'ই ধৰে শূন্যৰে ভাগ কৰিলে সংখ্যা একে থাকে'),
     'infinity': ('infinity is the limit of 1/x as x shrinks, not the value at zero',
                  'অসীমতা হল x সৰু হলে 1/x ৰ সীমা, শূন্যত ইয়াৰ মূল্য নহয়')},
    'Check: 1/0 is undefined.', 'পৰীক্ষা: 1/0 অসংজ্ঞায়িত।')

ROWS[67] = (
    'Line up the place values and add: 0.100 + 0.010 + 0.001 = 0.111.',
    'স্থানমূল্য সাৰি যোগ কৰা: 0.100 + 0.010 + 0.001 = 0.111।',
    {'0.3': ('it adds the three digits as tenths',
             'ই তিনি অংককে দশাংশ হিচাপে যোগ কৰে'),
     '0.112': ('it carries one into the thousandths',
               'ই সহস্ৰাংশ স্থানলৈ এটা কেৰী নিয়ে'),
     '0.12': ('it drops the thousandths place',
              'ই সহস্ৰাংশ স্থান পেলায়')},
    'Check: 0.1 + 0.01 + 0.001 = 0.111.', 'পৰীক্ষা: 0.1 + 0.01 + 0.001 = 0.111।')

ROWS[68] = (
    'Between any two fractions another can always be placed, for example their average, so the count is infinite.',
    'যিকোনো দুটা ভগ্নাংশৰ মাজত আৰু এটা ৰাখিব পাৰি, যেনে সিহঁতৰ মধ্যম, গতিকে সংখ্যা অসীম।',
    {'finite': ('between 1/2 and 1/3 you can place 5/12, then 9/24, and so on without end',
                '1/2 আৰু 1/3 ৰ মাজত 5/12, তাৰ পিছত 9/24, এনেকৈ অন্ত নোহোৱাকৈ ৰাখিব পাৰি'),
     'one': ('1/2, 1/3, 1/4 and 1/5 all lie between 0 and 1',
             '1/2, 1/3, 1/4 আৰু 1/5 সকলো 0 আৰু 1 ৰ মাজত'),
     'zero': ('1/2 alone shows that at least one exists',
              '1/2 এয়েই দেখুৱায় যে অন্তত এটা আছে')},
    'Check: infinitely many fractions lie between 0 and 1.',
    'পৰীক্ষা: 0 আৰু 1 ৰ মাজত অসীম সংখ্যক ভগ্নাংশ আছে।')

ROWS[69] = (
    'The reciprocal of a fraction swaps numerator and denominator: the reciprocal of 2/3 is 3/2.',
    'ভগ্নাংশৰ ওলোটা লৱণক আৰু হৰণকৰ ঠাই সলনি কৰি পোৱা যায়: 2/3 ৰ ওলোটা 3/2।',
    {'2/3': ('it leaves the fraction unchanged',
             'ই ভগ্নাংশ অপৰিৱৰ্তিত ৰাখে'),
     '1/6': ('it multiplies 2 by 3 and inverts nothing',
             'ই 2 ক 3 ৰে পূৰণ কৰে, ওলোটা নকৰে'),
     '6': ('it multiplies 2 by 3 instead of swapping the terms',
           'ই পদ সলনি নকৰি 2 ক 3 ৰে পূৰণ কৰে')},
    'Check: the reciprocal of 2/3 is 3/2.', 'পৰীক্ষা: 2/3 ৰ ওলোটা 3/2।')

ROWS[70] = (
    'A terminating decimal ends after a fixed number of places, which happens when the reduced denominator has only 2 and 5 as factors, and 0.25 = 1/4 ends at two places.',
    'সমাপ্ত দশমিক নিৰ্দিষ্ট স্থানৰ পিছত শেষ হয়, যি তেতিয়া হয় যেতিয়া সৰল হৰণকত মাথোঁ 2 আৰু 5 গুণনীয়ক থাকে, আৰু 0.25 = 1/4 দুই স্থানত শেষ হয়।',
    {'0.333...': ('the 3 repeats without end, so it never terminates',
                  '3 অন্ত নোহোৱাকৈ পুনৰাবৃত্তি হয়, গতিকে সমাপ্ত নহয়'),
     '0.272727...': ('the block 27 repeats without end',
                     '27 খণ্ড অন্ত নোহোৱাকৈ পুনৰাবৃত্তি হয়'),
     '0.1666...': ('the 6 repeats without end',
                   '6 অন্ত নোহোৱাকৈ পুনৰাবৃত্তি হয়')},
    'Check: 0.25 terminates, and the other three repeat.',
    'পৰীক্ষা: 0.25 সমাপ্ত হয়, বাকী তিনিটা পুনৰাবৃত্তি হয়।')

# Rows 11 to 13 listed their candidates inside the stem, so the key was printed in the stem
# (crosscheck A). The candidates now sit in the options, which is where a choice belongs.
ROWS[11] = (
    'Compare every option with 3/5 = 0.6: 1/2 = 0.5, 1/4 = 0.25 and 9/20 = 0.45 fall below it, while 5/8 = 0.625 rises above it.',
    'প্ৰতিটো বিকল্প 3/5 = 0.6 ৰ সৈতে তুলনা কৰা: 1/2 = 0.5, 1/4 = 0.25 আৰু 9/20 = 0.45 তলত, 5/8 = 0.625 ওপৰত।',
    {'1/2': ('it equals 0.5, one tenth below 3/5',
             'ই 0.5 ৰ সমান, 3/5 তকৈ এক দশাংশ কম'),
     '1/4': ('it equals 0.25, well below 3/5',
             'ই 0.25 ৰ সমান, 3/5 তকৈ বহু কম'),
     '9/20': ('it equals 0.45, below 3/5 = 0.6',
              'ই 0.45 ৰ সমান, 3/5 = 0.6 তকৈ কম')},
    'Check: 5/8 = 0.625 is the only option above 3/5 = 0.6.',
    'পৰীক্ষা: 5/8 = 0.625 এয়েই 3/5 = 0.6 তকৈ ওপৰত থকা একমাত্ৰ বিকল্প।')

ROWS[12] = (
    'Put all four over 30: 2/3 = 20/30, 3/5 = 18/30, 1/2 = 15/30 and 7/10 = 21/30, so 7/10 is the greatest.',
    'চাৰিওটা 30 ৰ ওপৰত লেখা: 2/3 = 20/30, 3/5 = 18/30, 1/2 = 15/30 আৰু 7/10 = 21/30, গতিকে 7/10 আটাইতকৈ ডাঙৰ।',
    {'2/3': ('it is 20/30, one thirtieth below 7/10',
             'ই 20/30, 7/10 তকৈ এটা ত্ৰিশাংশ কম'),
     '3/5': ('it is 18/30, below 2/3 as well',
             'ই 18/30, 2/3 তকৈও কম'),
     '1/2': ('it is 15/30, the smallest of the four',
             'ই 15/30, চাৰিওটাৰ ভিতৰত সৰু')},
    'Check: 7/10 = 0.7 is greater than 2/3 = 0.667, 3/5 = 0.6 and 1/2 = 0.5.',
    'পৰীক্ষা: 7/10 = 0.7, 2/3 = 0.667, 3/5 = 0.6 আৰু 1/2 = 0.5 তকৈ ডাঙৰ।')

ROWS[13] = (
    'Put all four over 180: 5/6 = 150/180, 11/15 = 132/180, 3/4 = 135/180 and 7/9 = 140/180, so 11/15 is the least.',
    'চাৰিওটা 180 ৰ ওপৰত লেখা: 5/6 = 150/180, 11/15 = 132/180, 3/4 = 135/180 আৰু 7/9 = 140/180, গতিকে 11/15 আটাইতকৈ সৰু।',
    {'5/6': ('it is 150/180, the greatest of the four',
             'ই 150/180, চাৰিওটাৰ ভিতৰত ডাঙৰ'),
     '3/4': ('it is 135/180, above 11/15 = 132/180',
             'ই 135/180, 11/15 = 132/180 তকৈ ওপৰত'),
     '7/9': ('it is 140/180, above 11/15 as well',
             'ই 140/180, 11/15 তকৈও ওপৰত')},
    'Check: 11/15 = 0.733 is less than 3/4 = 0.75, 7/9 = 0.778 and 5/6 = 0.833.',
    'পৰীক্ষা: 11/15 = 0.733, 3/4 = 0.75, 7/9 = 0.778 আৰু 5/6 = 0.833 তকৈ সৰু।')
