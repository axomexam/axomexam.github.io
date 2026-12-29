"""Reasoning for every row of batch 1251, LCM and HCF.

Each entry is (rule_en, rule_as, {option_en: (why_en, why_as)}, check_en, check_as).
The rule states the method and the working; the per-option sentence says what error would
produce that option; the check line restates the finished result.
"""

ROWS = {}

ROWS[0] = (
    'Factorise both numbers: 12 = 2² × 3 and 18 = 2 × 3², and the LCM takes the highest power of each prime, so 2² × 3² = 36.',
    'দুয়ো সংখ্যা উৎপাদক বিশ্লেষণ কৰা: 12 = 2² × 3 আৰু 18 = 2 × 3², ল.সা.গু. ত প্ৰতিটো মৌলিকৰ সৰ্বোচ্চ ঘাত লোৱা হয়, গতিকে 2² × 3² = 36।',
    {'72': ('it doubles the 2² of the LCM and is not the least',
            'ই ল.সা.গু. ৰ 2² দুগুণ কৰে, আৰু লঘিষ্ঠ নহয়'),
     '6': ('it is the HCF of 12 and 18, not their LCM',
           'ই 12 আৰু 18 ৰ গ.সা.গু., ল.সা.গু. নহয়'),
     '216': ('it is the product 12 × 18, a common multiple but not the least',
             'ই 12 × 18 ৰ গুণফল, সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠ নহয়')},
    'Check: LCM(12, 18) = 36.', 'পৰীক্ষা: ল.সা.গু.(12, 18) = 36।')

ROWS[1] = (
    'Factorise both: 24 = 2³ × 3 and 36 = 2² × 3², and the LCM takes the highest power of each prime, so 2³ × 3² = 72.',
    'দুয়োৰে উৎপাদক: 24 = 2³ × 3 আৰু 36 = 2² × 3², সৰ্বোচ্চ ঘাত লোৱা হয়, গতিকে 2³ × 3² = 72।',
    {'108': ('it raises 3 to the third power, which neither number has',
             'ই 3 ক তৃতীয় ঘাতলৈ নিয়ে, যি কোনো সংখ্যাত নাই'),
     '144': ('it is a common multiple but twice the least',
             'ই সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠৰ দুগুণ'),
     '216': ('it raises both 2 and 3 beyond the powers present',
             'ই 2 আৰু 3 দুয়োটাকে থকা ঘাততকৈ বেছি নিয়ে')},
    'Check: LCM(24, 36) = 72.', 'পৰীক্ষা: ল.সা.গু.(24, 36) = 72।')

ROWS[2] = (
    '16 = 2⁴, 20 = 2² × 5 and 30 = 2 × 3 × 5, so the LCM takes 2⁴ × 3 × 5 = 240.',
    '16 = 2⁴, 20 = 2² × 5 আৰু 30 = 2 × 3 × 5, গতিকে ল.সা.গু. = 2⁴ × 3 × 5 = 240।',
    {'120': ('it keeps only 2³, so 16 does not divide it',
             'ই মাথোঁ 2³ ৰাখে, গতিকে 16 ইয়াক ভাগ কৰিব নোৱাৰে'),
     '480': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '60': ('it is the LCM of 20 and 30 only and is not divisible by 16',
            'ই মাথোঁ 20 আৰু 30 ৰ ল.সা.গু., 16 ৰে বিভাজ্য নহয়')},
    'Check: LCM(16, 20, 30) = 240.', 'পৰীক্ষা: ল.সা.গু.(16, 20, 30) = 240।')

ROWS[3] = (
    'Factorise both: 96 = 2⁵ × 3 and 144 = 2⁴ × 3², and the HCF takes the lowest power of each prime, so 2⁴ × 3 = 48.',
    'দুয়োৰে উৎপাদক: 96 = 2⁵ × 3 আৰু 144 = 2⁴ × 3², নিম্নতম ঘাত লোৱা হয়, গতিকে 2⁴ × 3 = 48।',
    {'24': ('it keeps only 2³, one power of 2 too few',
            'ই মাথোঁ 2³ ৰাখে, এটা ঘাত কম'),
     '12': ('it drops a factor 2 and is smaller than the HCF',
            'ই এটা 2 ৰ গুণনীয়ক পেলায়, গ.সা.গু. তকৈ সৰু'),
     '72': ('it takes 2³ × 3², and 72 does not divide 96',
            'ই 2³ × 3² লয়, আৰু 72 এ 96 নাভাগে')},
    'Check: HCF(96, 144) = 48.', 'পৰীক্ষা: গ.সা.গু.(96, 144) = 48।')

ROWS[4] = (
    '84 = 2² × 3 × 7, 126 = 2 × 3² × 7 and 210 = 2 × 3 × 5 × 7, so the HCF keeps the lowest power of each common prime: 2 × 3 × 7 = 42.',
    '84 = 2² × 3 × 7, 126 = 2 × 3² × 7 আৰু 210 = 2 × 3 × 5 × 7, সাধাৰণ মৌলিকৰ নিম্নতম ঘাত লোৱা হয়: 2 × 3 × 7 = 42।',
    {'21': ('it divides all three but drops a factor 2',
            'ই তিনিওটাকে ভাগ কৰে কিন্তু এটা 2 পেলায়'),
     '14': ('it drops the factor 3',
            'ই 3 ৰ গুণনীয়ক পেলায়'),
     '7': ('it keeps only the 7 that all three share',
           'ই মাথোঁ তিনিওৰে সাধাৰণ 7 ৰাখে')},
    'Check: HCF(84, 126, 210) = 42.', 'পৰীক্ষা: গ.সা.গু.(84, 126, 210) = 42।')

ROWS[5] = (
    'For any two numbers the product equals HCF × LCM, so 36 × other = 12 × 180 = 2160 and the other number is 60.',
    'দুটা সংখ্যাৰ গুণফল = গ.সা.গু. × ল.সা.গু., গতিকে 36 × অন্য সংখ্যা = 12 × 180 = 2160, অন্য সংখ্যা 60।',
    {'48': ('36 × 48 = 1728, not 2160',
            '36 × 48 = 1728, 2160 নহয়'),
     '72': ('36 × 72 = 2592, which is above the required product',
            '36 × 72 = 2592, প্ৰয়োজনীয় গুণফলতকৈ বেছি'),
     '90': ('36 × 90 = 3240, and the HCF of 36 and 90 is 18, not 12',
            '36 × 90 = 3240, আৰু 36 আৰু 90 ৰ গ.সা.গু. 18, 12 নহয়')},
    'Check: the other number is 60, since 36 × 60 = 12 × 180.',
    'পৰীক্ষা: অন্য সংখ্যা 60, কাৰণ 36 × 60 = 12 × 180।')

ROWS[6] = (
    'Use HCF × LCM = product of the numbers: 24 × other = 8 × 96 = 768, so the other number is 32.',
    'গ.সা.গু. × ল.সা.গু. = সংখ্যাৰ গুণফল: 24 × অন্য সংখ্যা = 8 × 96 = 768, গতিকে অন্য সংখ্যা 32।',
    {'16': ('24 × 16 = 384, half the required product',
            '24 × 16 = 384, প্ৰয়োজনীয় গুণফলৰ আধা'),
     '48': ('24 × 48 = 1152, above the required product',
            '24 × 48 = 1152, প্ৰয়োজনীয় গুণফলতকৈ বেছি'),
     '8': ('it is the HCF itself, and 8 divides 24 instead of pairing with it',
           'ই নিজেই গ.সা.গু., আৰু 8 এ 24 ক ভাগ কৰে, তাৰ লগত যোৰ নহয়')},
    'Check: the other number is 32, since 24 × 32 = 8 × 96.',
    'পৰীক্ষা: অন্য সংখ্যা 32, কাৰণ 24 × 32 = 8 × 96।')

ROWS[7] = (
    'The product of two numbers equals HCF × LCM, so LCM = 2520 ÷ 14 = 180.',
    'দুটা সংখ্যাৰ গুণফল = গ.সা.গু. × ল.সা.গু., গতিকে ল.সা.গু. = 2520 ÷ 14 = 180।',
    {'140': ('14 × 140 = 1960, not 2520',
             '14 × 140 = 1960, 2520 নহয়'),
     '126': ('14 × 126 = 1764, well below 2520',
             '14 × 126 = 1764, 2520 তকৈ বহু কম'),
     '210': ('14 × 210 = 2940, above 2520',
             '14 × 210 = 2940, 2520 তকৈ বেছি')},
    'Check: LCM = 180, since 14 × 180 = 2520.', 'পৰীক্ষা: ল.সা.গু. = 180, কাৰণ 14 × 180 = 2520।')

ROWS[8] = (
    'The LCM of fractions is the LCM of the numerators over the HCF of the denominators: LCM(2, 4, 8) = 8 over HCF(3, 9, 15) = 3, so 8/3.',
    'ভগ্নাংশৰ ল.সা.গু. = লৱণকৰ ল.সা.গু. ÷ হৰণকৰ গ.সা.গু.: 8 ÷ 3, গতিকে 8/3।',
    {'8/45': ('it divides by the LCM of the denominators instead of their HCF',
              'ই হৰণকৰ গ.সা.গু. ৰ সলনি ল.সা.গু. ৰে ভাগ কৰে'),
     '16/3': ('it doubles the numerator 8',
              'ই লৱণক 8 দুগুণ কৰে'),
     '8/15': ('it copies the last fraction instead of combining the three',
              'ই তিনিওটা একত্ৰ নকৰি শেষৰ ভগ্নাংশটোকে লেখে')},
    'Check: LCM(2/3, 4/9, 8/15) = 8/3.', 'পৰীক্ষা: ল.সা.গু.(2/3, 4/9, 8/15) = 8/3।')

ROWS[9] = (
    'The HCF of fractions is the HCF of the numerators over the LCM of the denominators: HCF(6, 12) = 6 over LCM(7, 35) = 35, so 6/35.',
    'ভগ্নাংশৰ গ.সা.গু. = লৱণকৰ গ.সা.গু. ÷ হৰণকৰ ল.সা.গু.: 6 ÷ 35, গতিকে 6/35।',
    {'3/35': ('it halves the numerator and takes HCF 3',
              'ই লৱণক আধা কৰি 3 ধৰে'),
     '12/35': ('it takes the larger numerator instead of the common one',
               'ই সাধাৰণ লৱণকৰ সলনি ডাঙৰ লৱণক লয়'),
     '6/7': ('it copies the first fraction unchanged',
             'ই প্ৰথম ভগ্নাংশ অপৰিৱৰ্তিত লেখে')},
    'Check: HCF(6/7, 12/35) = 6/35.', 'পৰীক্ষা: গ.সা.গু.(6/7, 12/35) = 6/35।')

ROWS[10] = (
    'Clear the decimal by writing 0.6 = 6/10 and 0.9 = 9/10; the LCM of 6 and 9 is 18, so the answer is 18/10 = 1.8.',
    'দশমিক আঁতৰাবলৈ 0.6 = 6/10 আৰু 0.9 = 9/10 লেখা; 6 আৰু 9 ৰ ল.সা.গু. 18, গতিকে 18/10 = 1.8।',
    {'0.18': ('it divides by ten instead of by the common denominator',
              'ই সাধাৰণ হৰণকৰ সলনি দহেৰে ভাগ কৰে'),
     '3.6': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '5.4': ('it multiplies 0.6 by 0.9 and then by 10',
             'ই 0.6 আৰু 0.9 পূৰণ কৰি পিছত 10 ৰে পূৰণ কৰে')},
    'Check: LCM(0.6, 0.9) = 1.8.', 'পৰীক্ষা: ল.সা.গু.(0.6, 0.9) = 1.8।')

ROWS[11] = (
    'A number leaving the same remainder 7 is LCM(16, 24, 36) + 7, and the LCM is 144, so the number is 151.',
    'একে ভাগশেষ 7 ৰাখা সংখ্যা = ল.সা.গু.(16, 24, 36) + 7, ল.সা.গু. 144, গতিকে সংখ্যা 151।',
    {'144': ('it is the LCM alone, which leaves remainder 0, not 7',
             'ই মাথোঁ ল.সা.গু., যি ভাগশেষ 0 ৰাখে, 7 নহয়'),
     '158': ('it adds 14, twice the remainder',
             'ই 14 যোগ কৰে, ভাগশেষৰ দুগুণ'),
     '288': ('it doubles the LCM and still adds nothing',
             'ই ল.সা.গু. দুগুণ কৰে আৰু একো যোগ নকৰে')},
    'Check: 151 ÷ 16, ÷ 24 and ÷ 36 each leave 7.', 'পৰীক্ষা: 151 ÷ 16, ÷ 24 আৰু ÷ 36 ত ভাগশেষ 7।')

ROWS[12] = (
    'When the same remainder is left, the divisor divides the differences: 132 − 62 = 70, 237 − 132 = 105 and 237 − 62 = 175, and HCF(70, 105, 175) = 35.',
    'একে ভাগশেষ থাকিলে হৰণকে অন্তৰবোৰ ভাগ কৰে: 132 − 62 = 70, 237 − 132 = 105 আৰু 237 − 62 = 175, গ.সা.গু.(70, 105, 175) = 35।',
    {'5': ('it divides all three differences but is not the greatest such divisor',
           'ই তিনিওটা অন্তৰ ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰ নহয়'),
     '70': ('62 leaves 62 and 237 leaves 27, so the remainders differ',
            '62 ত ভাগশেষ 62 আৰু 237 ত 27, গতিকে ভাগশেষ বেলেগ'),
     '25': ('62 leaves 12 but 132 leaves 7, so the remainders differ',
            '62 ত ভাগশেষ 12 কিন্তু 132 ত 7, গতিকে ভাগশেষ বেলেগ')},
    'Check: 62, 132 and 237 each leave remainder 27 when divided by 35.',
    'পৰীক্ষা: 35 ৰে ভাগ কৰিলে 62, 132 আৰু 237 ৰ প্ৰত্যেকতে ভাগশেষ 27।')

ROWS[13] = (
    'Subtract the remainder first: 245 − 5 = 240 and 1029 − 5 = 1024, and HCF(240, 1024) = 16.',
    'প্ৰথমে ভাগশেষ বিয়োগ কৰা: 245 − 5 = 240 আৰু 1029 − 5 = 1024, গ.সা.গু.(240, 1024) = 16।',
    {'8': ('it divides both numbers but is smaller than the greatest divisor',
           'ই দুয়ো সংখ্যা ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰটোতকৈ সৰু'),
     '32': ('240 ÷ 32 = 7.5, so 32 does not divide 240',
            '240 ÷ 32 = 7.5, গতিকে 32 এ 240 নাভাগে'),
     '4': ('it divides both but leaves a larger remainder',
           'ই দুয়োটাকে ভাগ কৰে কিন্তু ডাঙৰ ভাগশেষ ৰাখে')},
    'Check: 245 and 1029 both leave remainder 5 when divided by 16.',
    'পৰীক্ষা: 16 ৰে ভাগ কৰিলে 245 আৰু 1029 ৰ দুয়োতে ভাগশেষ 5।')

ROWS[14] = (
    'A number leaving remainder 5 is LCM(15, 25, 35, 45) + 5; the LCM is 1575, so the number is 1580.',
    'ভাগশেষ 5 ৰাখা সংখ্যা = ল.সা.গু.(15, 25, 35, 45) + 5; ল.সা.গু. 1575, গতিকে সংখ্যা 1580।',
    {'1575': ('it is the LCM itself, which leaves remainder 0',
              'ই নিজেই ল.সা.গু., যি ভাগশেষ 0 ৰাখে'),
     '1500': ('it is not a multiple of 45, so it cannot leave remainder 5',
              'ই 45 ৰ গুণিতক নহয়, গতিকে ভাগশেষ 5 ৰাখিব নোৱাৰে'),
     '3150': ('it doubles the LCM and adds nothing',
              'ই ল.সা.গু. দুগুণ কৰি একো নযোগে')},
    'Check: 1580 leaves remainder 5 with 15, 25, 35 and 45.',
    'পৰীক্ষা: 15, 25, 35 আৰু 45 ৰে ভাগ কৰিলে 1580 ত ভাগশেষ 5।')

ROWS[15] = (
    'Subtract each remainder: 189 − 5 = 184, 223 − 11 = 212 and 347 − 15 = 332, and HCF(184, 212, 332) = 4.',
    'প্ৰত্যেক ভাগশেষ বিয়োগ কৰা: 184, 212 আৰু 332, গ.সা.গু.(184, 212, 332) = 4।',
    {'8': ('212 ÷ 8 = 26.5, so 8 does not divide 212',
           '212 ÷ 8 = 26.5, গতিকে 8 এ 212 নাভাগে'),
     '12': ('184 ÷ 12 is not a whole number',
            '184 ÷ 12 পূৰ্ণ সংখ্যা নহয়'),
     '16': ('184 ÷ 16 = 11.5, so 16 does not divide 184',
            '184 ÷ 16 = 11.5, গতিকে 16 এ 184 নাভাগে')},
    'Check: 4 divides 184, 212 and 332 exactly.', 'পৰীক্ষা: 4 এ 184, 212 আৰু 332 ক ঠিকভাৱে ভাগ কৰে।')

ROWS[16] = (
    'The bells ring together after the LCM of the intervals: 8 = 2³, 12 = 2² × 3, 18 = 2 × 3² and 24 = 2³ × 3, so the LCM is 2³ × 3² = 72 minutes.',
    'ঘণ্টাবোৰ একেলগে বাজে অন্তৰালবোৰৰ ল.সা.গু. ৰ পিছত: 8 = 2³, 12 = 2² × 3, 18 = 2 × 3², 24 = 2³ × 3, ল.সা.গু. = 2³ × 3² = 72 মিনিট।',
    {'60': ('it is not a multiple of 8 or of 18',
            'ই 8 বা 18 ৰ গুণিতক নহয়'),
     '144': ('it is a common multiple but twice the least',
             'ই সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠৰ দুগুণ'),
     '36': ('it is not a multiple of 8 or of 24',
            'ই 8 বা 24 ৰ গুণিতক নহয়')},
    'Check: the bells ring together every 72 minutes.',
    'পৰীক্ষা: ঘণ্টাবোৰ প্ৰতি 72 মিনিটত একেলগে বাজে।')

ROWS[17] = (
    'All three change together after the LCM of 24, 36 and 48, which is 2⁴ × 3² = 144 seconds.',
    'তিনিও একেলগে সলনি হয় 24, 36 আৰু 48 ৰ ল.সা.গু. ৰ পিছত, যি 2⁴ × 3² = 144 ছেকেণ্ড।',
    {'96': ('96 is not a multiple of 36',
            '96 এ 36 নাভাগে'),
     '72': ('72 is not a multiple of 48',
            '72 এ 48 নাভাগে'),
     '288': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ')},
    'Check: the lights change together after 144 seconds.',
    'পৰীক্ষা: লাইটবোৰ 144 ছেকেণ্ডৰ পিছত একেলগে সলনি হয়।')

ROWS[18] = (
    'The smallest number divisible by all of them is their LCM: 6 = 2 × 3, 8 = 2³, 12 = 2² × 3 and 15 = 3 × 5, so the LCM is 2³ × 3 × 5 = 120.',
    'সকলোৰে বিভাজ্য আটাইতকৈ সৰু সংখ্যা ল.সা.গু.: 6, 8, 12, 15 ৰ ল.সা.গু. = 2³ × 3 × 5 = 120।',
    {'60': ('it is not divisible by 8',
            'ই 8 ৰে বিভাজ্য নহয়'),
     '240': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '90': ('it is not divisible by 12',
            'ই 12 ৰে বিভাজ্য নহয়')},
    'Check: 120 is divisible by 6, 8, 12 and 15.', 'পৰীক্ষা: 120, 6, 8, 12 আৰু 15 ৰে বিভাজ্য।')

ROWS[19] = (
    'The LCM of 12, 15, 18 and 27 is 2² × 3³ × 5 = 540, and the greatest four-digit multiple is 540 × 18 = 9720.',
    '12, 15, 18 আৰু 27 ৰ ল.সা.গু. = 2² × 3³ × 5 = 540, আটাইতকৈ ডাঙৰ চাৰি অংকৰ গুণিতক 540 × 18 = 9720।',
    {'9900': ('9900 ÷ 27 = 366.67, so 27 does not divide it',
              '9900 ÷ 27 = 366.67, গতিকে 27 এ ইয়াক নাভাগে'),
     '9990': ('9990 ÷ 12 is not a whole number',
              '9990 ÷ 12 পূৰ্ণ সংখ্যা নহয়'),
     '9840': ('9840 ÷ 27 is not a whole number',
              '9840 ÷ 27 পূৰ্ণ সংখ্যা নহয়')},
    'Check: 9720 = 540 × 18 is the greatest four-digit multiple of 540.',
    'পৰীক্ষা: 9720 = 540 × 18, 540 ৰ আটাইতকৈ ডাঙৰ চাৰি অংকৰ গুণিতক।')

ROWS[20] = (
    'Subtract the remainder: 90 − 6 = 84 and 198 − 6 = 192, and HCF(84, 192) = 12.',
    'ভাগশেষ বিয়োগ কৰা: 84 আৰু 192, গ.সা.গু.(84, 192) = 12।',
    {'6': ('it divides both numbers but is smaller than the greatest divisor',
           'ই দুয়োটাকে ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰটোতকৈ সৰু'),
     '24': ('84 ÷ 24 = 3.5, so 24 does not divide 84',
            '84 ÷ 24 = 3.5, গতিকে 24 এ 84 নাভাগে'),
     '18': ('84 ÷ 18 is not a whole number',
            '84 ÷ 18 পূৰ্ণ সংখ্যা নহয়')},
    'Check: 90 and 198 both leave remainder 6 when divided by 12.',
    'পৰীক্ষা: 12 ৰে ভাগ কৰিলে 90 আৰু 198 ৰ দুয়োতে ভাগশেষ 6।')

ROWS[21] = (
    'Each divisor is one more than its remainder (6 − 5 = 1, 15 − 14 = 1, 18 − 17 = 1), so the number is LCM(6, 15, 18) − 1 = 90 − 1 = 89.',
    'প্ৰতিটো হৰণক তাৰ ভাগশেষতকৈ একেৰে ডাঙৰ (6 − 5 = 1, 15 − 14 = 1, 18 − 17 = 1), গতিকে সংখ্যা = ল.সা.গু.(6, 15, 18) − 1 = 90 − 1 = 89।',
    {'90': ('it is the LCM itself, which leaves remainder 0 with each divisor',
            'ই নিজেই ল.সা.গু., যি প্ৰতিটোৰে সৈতে ভাগশেষ 0 ৰাখে'),
     '85': ('it subtracts 5 instead of 1 from the LCM',
            'ই ল.সা.গু. ৰ পৰা 1 ৰ সলনি 5 বিয়োগ কৰে'),
     '95': ('it adds 5 to the LCM instead of subtracting 1',
            'ই 1 বিয়োগ নকৰি ল.সা.গু. ত 5 যোগ কৰে')},
    'Check: 89 leaves 5, 14 and 17 with 6, 15 and 18.',
    'পৰীক্ষা: 6, 15 আৰু 18 ৰে ভাগ কৰিলে 89 ত ভাগশেষ 5, 14 আৰু 17।')

ROWS[22] = (
    'The men can stand in rows of 8, 12 or 16 when their number is a common multiple, and the least such number is LCM(8, 12, 16) = 48.',
    '8, 12 বা 16 ৰ শাৰীত থিয় হ\'বলৈ সংখ্যাটো সাধাৰণ গুণিতক হ\'ব লাগে, আটাইতকৈ সৰু = ল.সা.গু.(8, 12, 16) = 48।',
    {'24': ('it is not a multiple of 16',
            'ই 16 ৰ গুণিতক নহয়'),
     '96': ('it is a common multiple but twice the least',
            'ই সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠৰ দুগুণ'),
     '144': ('it is three times the least, not the smallest',
             'ই লঘিষ্ঠৰ তিনি গুণ, আটাইতকৈ সৰু নহয়')},
    'Check: 48 men form exact rows of 8, 12 and 16.', 'পৰীক্ষা: 48 জনে 8, 12 আৰু 16 ৰ শাৰী ঠিকভাৱে গঠন কৰে।')

ROWS[23] = (
    'The side of the smallest square must be a common multiple of 12 and 18, and the least is LCM(12, 18) = 36 cm.',
    'আটাইতকৈ সৰু বৰ্গৰ বাহু 12 আৰু 18 ৰ সাধাৰণ গুণিতক হ\'ব লাগে, লঘিষ্ঠ = ল.সা.গু.(12, 18) = 36 ছেমি।',
    {'24': ('it is not a multiple of 18',
            'ই 18 ৰ গুণিতক নহয়'),
     '72': ('it is a common multiple but twice the least',
            'ই সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠৰ দুগুণ'),
     '30': ('it is not a multiple of 12',
            'ই 12 ৰ গুণিতক নহয়')},
    'Check: a 36 cm square holds 3 tiles along one side and 2 along the other.',
    'পৰীক্ষা: 36 ছেমি বৰ্গত এফালে 3 আৰু আনফালে 2 টাইলচ খাপ খায়।')

ROWS[24] = (
    'A ratio 3 : 4 with HCF 15 gives the numbers 45 and 60, and their LCM is 3 × 4 × 15 = 180.',
    '3 : 4 অনুপাত আৰু গ.সা.গু. 15 ৰে সংখ্যা 45 আৰু 60, ল.সা.গু. = 3 × 4 × 15 = 180।',
    {'60': ('it is the larger of the two numbers, not their LCM',
            'ই দুয়ো সংখ্যাৰ ডাঙৰটো, ল.সা.গু. নহয়'),
     '240': ('it is 4 × 60 and counts the factor 4 twice',
             'ই 4 × 60, 4 ৰ গুণনীয়ক দুবাৰ গণে'),
     '900': ('it is 15 × 60 and counts the HCF twice',
             'ই 15 × 60, গ.সা.গু. দুবাৰ গণে')},
    'Check: LCM(45, 60) = 180.', 'পৰীক্ষা: ল.সা.গু.(45, 60) = 180।')

ROWS[25] = (
    'Numbers in the ratio 5 : 6 are 5k and 6k, so their LCM is 30k = 300, giving k = 10 and HCF = 10.',
    '5 : 6 অনুপাতৰ সংখ্যা 5k আৰু 6k, ল.সা.গু. = 30k = 300, গতিকে k = 10 আৰু গ.সা.গু. = 10।',
    {'5': ('it would make the LCM 150, not 300',
           'ই ল.সা.গু. 300 ৰ সলনি 150 কৰিব'),
     '15': ('it would make the LCM 450',
            'ই ল.সা.গু. 450 কৰিব'),
     '12': ('12 does not divide both 50 and 60',
            '12 এ 50 আৰু 60 দুয়োটাকে নাভাগে')},
    'Check: with HCF 10 the numbers are 50 and 60, whose LCM is 300.',
    'পৰীক্ষা: গ.সা.গু. 10 হ\'লে সংখ্যা 50 আৰু 60, ল.সা.গু. 300।')

ROWS[26] = (
    'Numbers in the ratio 2 : 3 : 4 with HCF 12 are 24, 36 and 48, and their LCM is 144.',
    '2 : 3 : 4 অনুপাত আৰু গ.সা.গু. 12 ৰে সংখ্যা 24, 36 আৰু 48, ল.সা.গু. 144।',
    {'72': ('it is the LCM of 24 and 36 only and is not a multiple of 48',
            'ই মাথোঁ 24 আৰু 36 ৰ ল.সা.গু., 48 ৰ গুণিতক নহয়'),
     '288': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '96': ('it is 2 × 48 and is not a multiple of 36',
            'ই 2 × 48, 36 ৰ গুণিতক নহয়')},
    'Check: LCM(24, 36, 48) = 144.', 'পৰীক্ষা: ল.সা.গু.(24, 36, 48) = 144।')

ROWS[27] = (
    'For the HCF take the lowest power of each prime that appears in both: 2² from the first and 2² from the second, and 3² against 3³, so 2² × 3² = 36.',
    'গ.সা.গু. ৰ বাবে দুয়োত থকা প্ৰতিটো মৌলিকৰ নিম্নতম ঘাত লোৱা: 2² আৰু 3², গতিকে 2² × 3² = 36।',
    {'72': ('it takes 2³, which the second number does not have',
            'ই 2³ লয়, যি দ্বিতীয় সংখ্যাত নাই'),
     '12': ('it takes 3¹ instead of 3²',
            'ই 3² ৰ সলনি 3¹ লয়'),
     '6': ('it drops both a 2 and a 3',
           'ই এটা 2 আৰু এটা 3 পেলায়')},
    'Check: HCF = 2² × 3² = 36.', 'পৰীক্ষা: গ.সা.গু. = 2² × 3² = 36।')

ROWS[28] = (
    'For the LCM take the highest power of every prime present: 2³, 3³, 5 and 7, so 8 × 27 × 5 × 7 = 7560.',
    'ল.সা.গু. ৰ বাবে থকা প্ৰতিটো মৌলিকৰ সৰ্বোচ্চ ঘাত লোৱা: 2³, 3³, 5, 7, গতিকে 8 × 27 × 5 × 7 = 7560।',
    {'2520': ('it keeps 3² and loses the third power of 3',
              'ই 3² ৰাখি 3 ৰ তৃতীয় ঘাত হেৰুৱায়'),
     '15120': ('it is twice the least common multiple',
               'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '1080': ('it loses the prime 7 altogether',
              'ই 7 মৌলিকটো সম্পূৰ্ণ হেৰুৱায়')},
    'Check: LCM = 2³ × 3³ × 5 × 7 = 7560.', 'পৰীক্ষা: ল.সা.গু. = 2³ × 3³ × 5 × 7 = 7560।')

ROWS[29] = (
    'With the same remainder the divisor divides the differences: 137 − 85 = 52, 189 − 137 = 52 and 189 − 85 = 104, and HCF(52, 52, 104) = 52.',
    'একে ভাগশেষ হ\'লে হৰণকে অন্তৰবোৰ ভাগ কৰে: 52, 52 আৰু 104, গ.সা.গু.(52, 52, 104) = 52।',
    {'26': ('it divides all three differences but is not the greatest',
            'ই তিনিওটা অন্তৰ ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰ নহয়'),
     '13': ('it is a common divisor but smaller still',
            'ই সাধাৰণ হৰণক কিন্তু আৰু সৰু'),
     '104': ('it is larger than 85, so it cannot divide 85 at all',
             'ই 85 তকৈ ডাঙৰ, গতিকে 85 ক ভাগ কৰিবই নোৱাৰে')},
    'Check: 85, 137 and 189 each leave remainder 33 with 52.',
    'পৰীক্ষা: 52 ৰে ভাগ কৰিলে 85, 137 আৰু 189 ৰ প্ৰত্যেকতে ভাগশেষ 33।')

ROWS[30] = (
    '513 = 3³ × 19, 1134 = 2 × 3⁴ × 7 and 1215 = 3⁵ × 5, so the HCF is the lowest power of the only common prime: 3³ = 27.',
    '513 = 3³ × 19, 1134 = 2 × 3⁴ × 7 আৰু 1215 = 3⁵ × 5, একমাত্ৰ সাধাৰণ মৌলিকৰ নিম্নতম ঘাত: 3³ = 27।',
    {'9': ('it takes 3² and is smaller than the HCF',
           'ই 3² লয়, গ.সা.গু. তকৈ সৰু'),
     '81': ('1134 ÷ 81 = 14 but 513 ÷ 81 is not a whole number',
            '1134 ÷ 81 = 14 কিন্তু 513 ÷ 81 পূৰ্ণ সংখ্যা নহয়'),
     '3': ('it takes only one power of 3',
           'ই 3 ৰ মাথোঁ এটা ঘাত লয়')},
    'Check: HCF(513, 1134, 1215) = 27.', 'পৰীক্ষা: গ.সা.গু.(513, 1134, 1215) = 27।')

ROWS[31] = (
    '15 = 3 × 5, 20 = 2² × 5, 24 = 2³ × 3, 32 = 2⁵ and 36 = 2² × 3², so the LCM is 2⁵ × 3² × 5 = 1440.',
    '15, 20, 24, 32, 36 ৰ উৎপাদক লৈ ল.সা.গু. = 2⁵ × 3² × 5 = 1440।',
    {'720': ('it keeps only 2⁴, so 32 does not divide it',
             'ই মাথোঁ 2⁴ ৰাখে, গতিকে 32 এ ইয়াক নাভাগে'),
     '2880': ('it is twice the least common multiple',
              'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '960': ('960 ÷ 36 is not a whole number',
             '960 ÷ 36 পূৰ্ণ সংখ্যা নহয়')},
    'Check: LCM(15, 20, 24, 32, 36) = 1440.', 'পৰীক্ষা: ল.সা.গু.(15, 20, 24, 32, 36) = 1440।')

ROWS[32] = (
    'A number leaving remainder 9 is LCM(20, 30, 40) + 9; the LCM is 120, so the number is 129.',
    'ভাগশেষ 9 ৰাখা সংখ্যা = ল.সা.গু.(20, 30, 40) + 9; ল.সা.গু. 120, গতিকে 129।',
    {'120': ('it is the LCM itself and leaves remainder 0',
             'ই নিজেই ল.সা.গু. আৰু ভাগশেষ 0 ৰাখে'),
     '109': ('it is 120 − 11, subtracting instead of adding the remainder',
             'ই 120 − 11, ভাগশেষ যোগ নকৰি বিয়োগ কৰে'),
     '249': ('it is 240 + 9, twice the LCM and not the least',
             'ই 240 + 9, ল.সা.গু. ৰ দুগুণ, লঘিষ্ঠ নহয়')},
    'Check: 129 ÷ 20, ÷ 30 and ÷ 40 each leave 9.',
    'পৰীক্ষা: 129 ÷ 20, ÷ 30 আৰু ÷ 40 ত প্ৰত্যেকতে ভাগশেষ 9।')

ROWS[33] = (
    'They meet again at the start after the LCM of 60, 90 and 120 seconds, which is 360 seconds.',
    'তেওঁলোক পুনৰ আৰম্ভণিতে লগ হয় 60, 90 আৰু 120 ছেকেণ্ডৰ ল.সা.গু. ৰ পিছত, যি 360 ছেকেণ্ড।',
    {'180': ('it is not a multiple of 120',
             'ই 120 ৰ গুণিতক নহয়'),
     '240': ('it is not a multiple of 90',
             'ই 90 ৰ গুণিতক নহয়'),
     '720': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ')},
    'Check: the three runners meet after 360 seconds.',
    'পৰীক্ষা: তিনিও দৌৰবিদ 360 ছেকেণ্ডৰ পিছত লগ হয়।')

ROWS[34] = (
    'Co-prime numbers share no prime factor, so the only common divisor is 1 and the HCF is 1.',
    'সহ-মৌলিক সংখ্যাৰ সাধাৰণ মৌলিক গুণনীয়ক নাই, একমাত্ৰ সাধাৰণ হৰণক 1, গতিকে গ.সা.গু. 1।',
    {'0': ('no number has HCF 0, since 0 divides nothing',
           'কোনো সংখ্যাৰ গ.সা.গু. 0 নহয়, কাৰণ 0 এ একোকে নাভাগে'),
     'the smaller number': ('that happens only when one number divides the other, as 3 and 9',
                            'ই তেতিয়া হয় যেতিয়া এটাই আনটো ভাগ কৰে, যেনে 3 আৰু 9'),
     'the larger number': ('the HCF can never exceed the smaller number',
                           'গ.সা.গু. সৰু সংখ্যাতকৈ ডাঙৰ হ\'বই নোৱাৰে')},
    'Check: the HCF of co-prime numbers is 1.', 'পৰীক্ষা: সহ-মৌলিক সংখ্যাৰ গ.সা.গু. 1।')

ROWS[35] = (
    'For co-prime numbers the HCF is 1, and since HCF × LCM equals the product, the LCM equals the product of the two numbers.',
    'সহ-মৌলিক সংখ্যাৰ গ.সা.গু. 1, আৰু গ.সা.গু. × ল.সা.গু. = গুণফল, গতিকে ল.সা.গু. = দুয়ো সংখ্যাৰ গুণফল।',
    {'their sum': ('a sum is generally not a multiple of both numbers',
                   'যোগফল সাধাৰণতে দুয়ো সংখ্যাৰ গুণিতক নহয়'),
     'their difference': ('a difference is smaller than the larger number and cannot be a multiple of it',
                          'অন্তৰ ডাঙৰ সংখ্যাতকৈ সৰু, গতিকে তাৰ গুণিতক হ\'ব নোৱাৰে'),
     'their HCF': ('the HCF is 1 here, which is not a multiple of either number',
                   'ইয়াত গ.সা.গু. 1, যি কোনো সংখ্যাৰে গুণিতক নহয়')},
    'Check: for 8 and 9, which are co-prime, the LCM is 72, their product.',
    'পৰীক্ষা: সহ-মৌলিক 8 আৰু 9 ৰ ল.সা.গু. 72, তেওঁলোকৰ গুণফল।')

ROWS[36] = (
    'Two consecutive even numbers are both divisible by 2, and one of them is not divisible by 4, so the HCF is 2.',
    'দুটা ক্ৰমিক যুগ্ম সংখ্যা দুয়োটাই 2 ৰে বিভাজ্য, আৰু সিহঁতৰ এটা 4 ৰে বিভাজ্য নহয়, গতিকে গ.সা.গু. 2।',
    {'1': ('consecutive even numbers always share the factor 2',
           'ক্ৰমিক যুগ্ম সংখ্যাৰ সদায় 2 গুণনীয়ক থাকে'),
     '4': ('one of two consecutive even numbers is not a multiple of 4',
           'দুটা ক্ৰমিক যুগ্ম সংখ্যাৰ এটা 4 ৰ গুণিতক নহয়'),
     '0': ('no HCF is 0, because 0 divides nothing',
           'কোনো গ.সা.গু. 0 নহয়, কাৰণ 0 এ একোকে নাভাগে')},
    'Check: HCF(8, 10) = 2 and HCF(14, 16) = 2.', 'পৰীক্ষা: গ.সা.গু.(8, 10) = 2 আৰু গ.সা.গু.(14, 16) = 2।')

ROWS[37] = (
    '3, 5, 7 and 9 have no factor in common beyond 1, and 9 = 3², so the LCM is 5 × 7 × 9 = 315.',
    '3, 5, 7, 9 ৰ সাধাৰণ গুণনীয়ক 1 ৰ বাহিৰে নাই, 9 = 3², গতিকে ল.সা.গু. = 5 × 7 × 9 = 315।',
    {'945': ('it is 3 × 315, a common multiple but not the least',
             'ই 3 × 315, সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠ নহয়'),
     '105': ('it is not divisible by 9',
             'ই 9 ৰে বিভাজ্য নহয়'),
     '630': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ')},
    'Check: LCM(3, 5, 7, 9) = 315.', 'পৰীক্ষা: ল.সা.গু.(3, 5, 7, 9) = 315।')

ROWS[38] = (
    '39 divides 78 exactly twice and 195 exactly five times, so the HCF is 39 itself.',
    '39 এ 78 ক ঠিক দুবাৰ আৰু 195 ক ঠিক পাঁচবাৰ ভাগ কৰে, গতিকে গ.সা.গু. নিজেই 39।',
    {'13': ('it divides all three but is smaller than the greatest',
            'ই তিনিওটাকে ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰটোতকৈ সৰু'),
     '3': ('it is a common divisor but much smaller',
           'ই সাধাৰণ হৰণক কিন্তু বহু সৰু'),
     '1': ('it is a common divisor but the smallest possible',
           'ই সাধাৰণ হৰণক কিন্তু আটাইতকৈ সৰু')},
    'Check: HCF(39, 78, 195) = 39.', 'পৰীক্ষা: গ.সা.গু.(39, 78, 195) = 39।')

ROWS[39] = (
    '4 = 2², 6 = 2 × 3, 8 = 2³, 10 = 2 × 5 and 12 = 2² × 3, so the LCM is 2³ × 3 × 5 = 120.',
    '4 = 2², 6 = 2 × 3, 8 = 2³, 10 = 2 × 5, 12 = 2² × 3, গতিকে ল.সা.গু. = 2³ × 3 × 5 = 120।',
    {'240': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '60': ('it is not divisible by 8',
            'ই 8 ৰে বিভাজ্য নহয়'),
     '360': ('it is three times the least, not the smallest',
             'ই লঘিষ্ঠৰ তিনি গুণ, আটাইতকৈ সৰু নহয়')},
    'Check: LCM(4, 6, 8, 10, 12) = 120.', 'পৰীক্ষা: ল.সা.গু.(4, 6, 8, 10, 12) = 120।')

ROWS[40] = (
    'The LCM of 15, 20, 25 and 30 is 300, and the greatest four-digit multiple is 300 × 33 = 9900.',
    '15, 20, 25 আৰু 30 ৰ ল.সা.গু. 300, আটাইতকৈ ডাঙৰ চাৰি অংকৰ গুণিতক 300 × 33 = 9900।',
    {'9600': ('it is 300 × 32, divisible but not the greatest',
              'ই 300 × 32, বিভাজ্য কিন্তু আটাইতকৈ ডাঙৰ নহয়'),
     '9750': ('9750 ÷ 20 = 487.5, so 20 does not divide it',
              '9750 ÷ 20 = 487.5, গতিকে 20 এ ইয়াক নাভাগে'),
     '9990': ('9990 ÷ 20 is not a whole number',
              '9990 ÷ 20 পূৰ্ণ সংখ্যা নহয়')},
    'Check: 9900 = 300 × 33 is the greatest four-digit multiple of 300.',
    'পৰীক্ষা: 9900 = 300 × 33, 300 ৰ আটাইতকৈ ডাঙৰ চাৰি অংকৰ গুণিতক।')

ROWS[41] = (
    'The LCM of 16, 18, 24 and 30 is 2⁴ × 3² × 5 = 720, and the least five-digit multiple is 720 × 14 = 10080.',
    '16, 18, 24 আৰু 30 ৰ ল.সা.গু. = 2⁴ × 3² × 5 = 720, আটাইতকৈ সৰু পাঁচ অংকৰ গুণিতক 720 × 14 = 10080।',
    {'10800': ('it is 720 × 15, divisible but larger than the least',
               'ই 720 × 15, বিভাজ্য কিন্তু লঘিষ্ঠতকৈ ডাঙৰ'),
     '10000': ('10000 ÷ 720 is not a whole number',
               '10000 ÷ 720 পূৰ্ণ সংখ্যা নহয়'),
     '11520': ('it is 720 × 16, divisible but much larger than the least',
               'ই 720 × 16, বিভাজ্য কিন্তু লঘিষ্ঠতকৈ বহু ডাঙৰ')},
    'Check: 10080 = 720 × 14 is the least five-digit multiple of 720.',
    'পৰীক্ষা: 10080 = 720 × 14, 720 ৰ আটাইতকৈ সৰু পাঁচ অংকৰ গুণিতক।')

ROWS[42] = (
    'Same remainder means the divisor divides the differences: 145 − 97 = 48, 193 − 145 = 48 and 193 − 97 = 96, so the HCF is 48.',
    'একে ভাগশেষ মানে হৰণকে অন্তৰবোৰ ভাগ কৰে: 48, 48 আৰু 96, গতিকে গ.সা.গু. 48।',
    {'24': ('it divides all three differences but is not the greatest',
            'ই তিনিওটা অন্তৰ ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰ নহয়'),
     '12': ('it is a common divisor but smaller still',
            'ই সাধাৰণ হৰণক কিন্তু আৰু সৰু'),
     '96': ('97 ÷ 96 leaves 1 but 145 ÷ 96 leaves 49, so the remainders differ',
            '97 ÷ 96 ত ভাগশেষ 1 কিন্তু 145 ÷ 96 ত 49, গতিকে বেলেগ')},
    'Check: 97, 145 and 193 each leave remainder 1 with 48.',
    'পৰীক্ষা: 48 ৰে ভাগ কৰিলে 97, 145 আৰু 193 ৰ প্ৰত্যেকতে ভাগশেষ 1।')

ROWS[43] = (
    'A number leaving remainder 3 is LCM(9, 12, 15, 18) + 3; the LCM is 180, so the number is 183.',
    'ভাগশেষ 3 ৰাখা সংখ্যা = ল.সা.গু.(9, 12, 15, 18) + 3; ল.সা.গু. 180, গতিকে 183।',
    {'180': ('it is the LCM itself, which leaves remainder 0',
             'ই নিজেই ল.সা.গু., যি ভাগশেষ 0 ৰাখে'),
     '177': ('it subtracts 3 from the LCM instead of adding',
             'ই যোগ নকৰি ল.সা.গু. ৰ পৰা 3 বিয়োগ কৰে'),
     '363': ('it is 360 + 3, twice the LCM and not the least',
             'ই 360 + 3, ল.সা.গু. ৰ দুগুণ, লঘিষ্ঠ নহয়')},
    'Check: 183 ÷ 9, ÷ 12, ÷ 15 and ÷ 18 each leave 3.',
    'পৰীক্ষা: 183 ÷ 9, ÷ 12, ÷ 15 আৰু ÷ 18 ত প্ৰত্যেকতে ভাগশেষ 3।')

ROWS[44] = (
    'Write the numbers as 12a and 12b with a + b = 15 and a, b co-prime: the pairs are (1,14), (2,13), (4,11) and (7,8), so four pairs.',
    'সংখ্যা 12a আৰু 12b ধৰা, a + b = 15 আৰু a, b সহ-মৌলিক: (1,14), (2,13), (4,11), (7,8) — চাৰি যোৰ।',
    {'2': ('it misses pairs such as (4,11)',
           'ই (4,11) দৰে যোৰ পাহৰে'),
     '3': ('it misses one of the four co-prime pairs',
           'ই চাৰি সহ-মৌলিক যোৰৰ এটা পাহৰে'),
     '6': ('it counts each pair twice, as (a,b) and (b,a)',
           'ই প্ৰতিটো যোৰ (a,b) আৰু (b,a) হিচাপে দুবাৰ গণে')},
    'Check: four pairs have HCF 12 and sum 180.', 'পৰীক্ষা: চাৰিটা যোৰৰ গ.সা.গু. 12 আৰু যোগফল 180।')

ROWS[45] = (
    'Let the HCF be H; then the LCM is 45H and H + 45H = 46H = 1150, so H = 25.',
    'গ.সা.গু. H ধৰা; তেন্তে ল.সা.গু. 45H আৰু H + 45H = 46H = 1150, গতিকে H = 25।',
    {'45': ('it is the multiplier of the HCF, not the HCF',
            'ই গ.সা.গু. ৰ গুণক, গ.সা.গু. নহয়'),
     '50': ('46 × 50 = 2300, twice the given sum',
            '46 × 50 = 2300, দিয়া যোগফলৰ দুগুণ'),
     '75': ('46 × 75 = 3450, three times the given sum',
            '46 × 75 = 3450, দিয়া যোগফলৰ তিনি গুণ')},
    'Check: with HCF 25 the LCM is 1125 and 25 + 1125 = 1150.',
    'পৰীক্ষা: গ.সা.গু. 25 হ\'লে ল.সা.গু. 1125, আৰু 25 + 1125 = 1150।')

ROWS[46] = (
    'The numbers are 23 × 13 = 299 and 23 × 14 = 322, so the larger number is 322.',
    'সংখ্যা 23 × 13 = 299 আৰু 23 × 14 = 322, গতিকে ডাঙৰ সংখ্যা 322।',
    {'299': ('it is the smaller of the two numbers',
             'ই দুয়ো সংখ্যাৰ সৰুটো'),
     '276': ('it is 23 × 12, but 12 is not one of the two factors given',
             'ই 23 × 12, কিন্তু 12 দিয়া দুটা গুণনীয়কৰ এটা নহয়'),
     '345': ('it is 23 × 15, and 15 is not one of the two factors given',
             'ই 23 × 15, আৰু 15 দিয়া গুণনীয়কৰ এটা নহয়')},
    'Check: the larger number is 322 = 23 × 14.', 'পৰীক্ষা: ডাঙৰ সংখ্যা 322 = 23 × 14।')

ROWS[47] = (
    'Write the numbers as 37a and 37b; then 37a × 37b = 4107, so ab = 3 and the numbers are 37 and 111, whose sum is 148.',
    'সংখ্যা 37a আৰু 37b ধৰা; 37a × 37b = 4107, গতিকে ab = 3, সংখ্যা 37 আৰু 111, যোগফল 148।',
    {'111': ('it is the larger number alone, not the sum',
             'ই মাথোঁ ডাঙৰ সংখ্যা, যোগফল নহয়'),
     '74': ('it is 37 + 37, as if both numbers were 37',
            'ই 37 + 37, যেন দুয়ো সংখ্যা 37'),
     '185': ('it is 5 × 37, and that pair has product 5476, not 4107',
             'ই 5 × 37, সেই যোৰৰ গুণফল 5476, 4107 নহয়')},
    'Check: 37 × 111 = 4107 and 37 + 111 = 148.', 'পৰীক্ষা: 37 × 111 = 4107 আৰু 37 + 111 = 148।')

ROWS[48] = (
    '22 = 2 × 11, 54 = 2 × 3³, 108 = 2² × 3³, 135 = 3³ × 5 and 198 = 2 × 3² × 11, so the LCM is 2² × 3³ × 5 × 11 = 5940.',
    '22 = 2 × 11, 54 = 2 × 3³, 108 = 2² × 3³, 135 = 3³ × 5, 198 = 2 × 3² × 11, ল.সা.গু. = 2² × 3³ × 5 × 11 = 5940।',
    {'2970': ('it keeps only 2¹, so 108 does not divide it',
              'ই মাথোঁ 2¹ ৰাখে, গতিকে 108 এ ইয়াক নাভাগে'),
     '11880': ('it is twice the least common multiple',
               'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '8910': ('8910 ÷ 108 is not a whole number',
              '8910 ÷ 108 পূৰ্ণ সংখ্যা নহয়')},
    'Check: LCM(22, 54, 108, 135, 198) = 5940.', 'পৰীক্ষা: ল.সা.গু.(22, 54, 108, 135, 198) = 5940।')

ROWS[49] = (
    'Numbers leaving remainder 3 are 840k + 3 for LCM(5, 6, 7, 8) = 840; 843 is not divisible by 9 but 840 × 2 + 3 = 1683 is, since 1 + 6 + 8 + 3 = 18.',
    'ভাগশেষ 3 ৰাখা সংখ্যা 840k + 3, কাৰণ ল.সা.গু.(5, 6, 7, 8) = 840; 843 এ 9 নাভাগে, কিন্তু 840 × 2 + 3 = 1683 এ ভাগে, কাৰণ 1 + 6 + 8 + 3 = 18।',
    {'843': ('its digits add to 15, so 9 does not divide it',
             'ইয়াৰ অংকৰ যোগফল 15, গতিকে 9 এ নাভাগে'),
     '2523': ('its digits add to 12, so 9 does not divide it',
              'ইয়াৰ অংকৰ যোগফল 12, গতিকে 9 এ নাভাগে'),
     '1263': ('its digits add to 12, so 9 does not divide it',
              'ইয়াৰ অংকৰ যোগফল 12, গতিকে 9 এ নাভাগে')},
    'Check: 1683 = 840 × 2 + 3 and 1683 ÷ 9 = 187.',
    'পৰীক্ষা: 1683 = 840 × 2 + 3 আৰু 1683 ÷ 9 = 187।')

ROWS[50] = (
    'The HCF of fractions is HCF(numerators) over LCM(denominators): HCF(9, 12, 18, 21) = 3 and LCM(10, 25, 35, 40) = 1400, so 3/1400.',
    'ভগ্নাংশৰ গ.সা.গু. = লৱণকৰ গ.সা.গু. ÷ হৰণকৰ ল.সা.গু.: 3 ÷ 1400, গতিকে 3/1400।',
    {'3/700': ('it takes 700, which is not the LCM of the denominators',
               'ই 700 লয়, যি হৰণকৰ ল.সা.গু. নহয়'),
     '1/1400': ('it takes the HCF of the numerators as 1',
                'ই লৱণকৰ গ.সা.গু. 1 ধৰে'),
     '3/2800': ('it doubles the denominator and so halves the value',
                'ই হৰণক দুগুণ কৰি মূল্য আধা কৰে')},
    'Check: HCF(9/10, 12/25, 18/35, 21/40) = 3/1400.',
    'পৰীক্ষা: গ.সা.গু.(9/10, 12/25, 18/35, 21/40) = 3/1400।')

ROWS[51] = (
    'The LCM of fractions is LCM(numerators) over HCF(denominators): LCM(1, 5, 5, 10) = 10 and HCF(3, 6, 4, 7) = 1, so 10.',
    'ভগ্নাংশৰ ল.সা.গু. = লৱণকৰ ল.সা.গু. ÷ হৰণকৰ গ.সা.গু.: 10 ÷ 1, গতিকে 10।',
    {'5': ('5 ÷ (10/7) is not a whole number, so 5 is not a multiple of 10/7',
           '5 ÷ (10/7) পূৰ্ণ সংখ্যা নহয়, গতিকে 5 এ 10/7 ৰ গুণিতক নহয়'),
     '20': ('it is twice the least common multiple',
            'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '15': ('15 ÷ (10/7) = 10.5, so 15 is not a multiple of 10/7',
            '15 ÷ (10/7) = 10.5, গতিকে 15 এ 10/7 ৰ গুণিতক নহয়')},
    'Check: LCM(1/3, 5/6, 5/4, 10/7) = 10.', 'পৰীক্ষা: ল.সা.গু.(1/3, 5/6, 5/4, 10/7) = 10।')

ROWS[52] = (
    'LCM(2, 3, 4, 9) = 36 and HCF(3, 5, 7, 13) = 1, so the LCM of the fractions is 36.',
    'ল.সা.গু.(2, 3, 4, 9) = 36 আৰু গ.সা.গু.(3, 5, 7, 13) = 1, গতিকে ভগ্নাংশৰ ল.সা.গু. 36।',
    {'18': ('18 ÷ (4/7) = 31.5, so it is not a multiple of 4/7',
            '18 ÷ (4/7) = 31.5, গতিকে ই 4/7 ৰ গুণিতক নহয়'),
     '12': ('12 ÷ (9/13) is not a whole number',
            '12 ÷ (9/13) পূৰ্ণ সংখ্যা নহয়'),
     '72': ('it is twice the least common multiple',
            'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ')},
    'Check: LCM(2/3, 3/5, 4/7, 9/13) = 36.', 'পৰীক্ষা: ল.সা.গু.(2/3, 3/5, 4/7, 9/13) = 36।')

ROWS[53] = (
    'Numbers in the ratio 15 : 11 with HCF 13 are 195 and 143, and their LCM is 15 × 11 × 13 = 2145.',
    '15 : 11 অনুপাত আৰু গ.সা.গু. 13 ৰে সংখ্যা 195 আৰু 143, ল.সা.গু. = 15 × 11 × 13 = 2145।',
    {'195': ('it is the larger number, not the LCM',
             'ই ডাঙৰ সংখ্যা, ল.সা.গু. নহয়'),
     '4290': ('it is twice the least common multiple',
              'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '1072.5': ('it is half the LCM and is not a whole number',
                'ই ল.সা.গু. ৰ আধা, পূৰ্ণ সংখ্যাও নহয়')},
    'Check: LCM(195, 143) = 2145.', 'পৰীক্ষা: ল.সা.গু.(195, 143) = 2145।')

ROWS[54] = (
    'Numbers in the ratio 1 : 2 : 3 with HCF 12 are 12, 24 and 36, and their LCM is 72.',
    '1 : 2 : 3 অনুপাত আৰু গ.সা.গু. 12 ৰে সংখ্যা 12, 24 আৰু 36, ল.সা.গু. 72।',
    {'36': ('it is the largest of the three numbers, not their LCM',
            'ই তিনিও সংখ্যাৰ ডাঙৰটো, ল.সা.গু. নহয়'),
     '144': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '216': ('it is three times the least, not the smallest',
             'ই লঘিষ্ঠৰ তিনি গুণ, আটাইতকৈ সৰু নহয়')},
    'Check: LCM(12, 24, 36) = 72.', 'পৰীক্ষা: ল.সা.গু.(12, 24, 36) = 72।')

ROWS[55] = (
    'Write the numbers as 27a and 27b with a + b = 8 and a, b co-prime: only (1,7) and (3,5) qualify, so two pairs.',
    'সংখ্যা 27a আৰু 27b ধৰা, a + b = 8 আৰু a, b সহ-মৌলিক: মাথোঁ (1,7) আৰু (3,5), গতিকে দুটা যোৰ।',
    {'3': ('(2,6) is not co-prime, since both are even',
           '(2,6) সহ-মৌলিক নহয়, দুয়োটাই যুগ্ম'),
     '4': ('it counts (5,3) again as a separate pair',
           'ই (5,3) ক পুনৰ বেলেগ যোৰ হিচাপে গণে'),
     '1': ('it misses the pair (3,5)',
           'ই (3,5) যোৰটো পাহৰে')},
    'Check: two pairs have HCF 27 and sum 216.', 'পৰীক্ষা: দুটা যোৰৰ গ.সা.গু. 27 আৰু যোগফল 216।')

ROWS[56] = (
    'The other number is HCF × LCM ÷ known number = 11 × 7700 ÷ 275 = 308.',
    'অন্য সংখ্যা = গ.সা.গু. × ল.সা.গু. ÷ জনা সংখ্যা = 11 × 7700 ÷ 275 = 308।',
    {'280': ('275 × 280 = 77000, not 11 × 7700 = 84700',
             '275 × 280 = 77000, 11 × 7700 = 84700 নহয়'),
     '330': ('275 × 330 = 90750, above the required product',
             '275 × 330 = 90750, প্ৰয়োজনীয় গুণফলতকৈ বেছি'),
     '350': ('275 × 350 = 96250, far above the required product',
             '275 × 350 = 96250, প্ৰয়োজনীয় গুণফলতকৈ বহু বেছি')},
    'Check: 275 × 308 = 11 × 7700.', 'পৰীক্ষা: 275 × 308 = 11 × 7700।')

ROWS[57] = (
    'Subtract the remainders: 1657 − 6 = 1651 and 2037 − 5 = 2032, and HCF(1651, 2032) = 127.',
    'ভাগশেষ বিয়োগ কৰা: 1651 আৰু 2032, গ.সা.গু.(1651, 2032) = 127।',
    {'13': ('13 divides 1651 but 2032 ÷ 13 is not a whole number',
            '13 এ 1651 ক ভাগ কৰে কিন্তু 2032 ÷ 13 পূৰ্ণ সংখ্যা নহয়'),
     '254': ('1651 ÷ 254 is not a whole number',
             '1651 ÷ 254 পূৰ্ণ সংখ্যা নহয়'),
     '1': ('it is a common divisor but the smallest possible',
           'ই সাধাৰণ হৰণক কিন্তু আটাইতকৈ সৰু')},
    'Check: 1657 and 2037 leave 6 and 5 when divided by 127.',
    'পৰীক্ষা: 127 ৰে ভাগ কৰিলে 1657 আৰু 2037 ত ভাগশেষ 6 আৰু 5।')

ROWS[58] = (
    'Numbers in the ratio 2 : 3 are 2k and 3k, so their LCM is 6k = 48, giving k = 8 and HCF = 8.',
    '2 : 3 অনুপাতৰ সংখ্যা 2k আৰু 3k, ল.সা.গু. = 6k = 48, গতিকে k = 8 আৰু গ.সা.গু. = 8।',
    {'4': ('it would make the LCM 24, not 48',
           'ই ল.সা.গু. 48 ৰ সলনি 24 কৰিব'),
     '16': ('it would make the LCM 96',
            'ই ল.সা.গু. 96 কৰিব'),
     '24': ('it would make the LCM 144',
            'ই ল.সা.গু. 144 কৰিব')},
    'Check: with HCF 8 the numbers are 16 and 24, whose LCM is 48.',
    'পৰীক্ষা: গ.সা.গু. 8 হ\'লে সংখ্যা 16 আৰু 24, ল.সা.গু. 48।')

ROWS[59] = (
    'A number leaving remainder 1 is LCM(2, 3, 4, 5, 6) + 1; the LCM is 60, so the number is 61.',
    'ভাগশেষ 1 ৰাখা সংখ্যা = ল.সা.গু.(2, 3, 4, 5, 6) + 1; ল.সা.গু. 60, গতিকে 61।',
    {'59': ('59 ÷ 3 leaves 2, not 1',
            '59 ÷ 3 ত ভাগশেষ 2, 1 নহয়'),
     '121': ('it is 120 + 1, twice the LCM and not the least',
             'ই 120 + 1, ল.সা.গু. ৰ দুগুণ, লঘিষ্ঠ নহয়'),
     '31': ('31 is not a multiple of 60, so it cannot be LCM + 1',
            '31, 60 ৰ গুণিতক নহয়, গতিকে ল.সা.গু. + 1 হ\'ব নোৱাৰে')},
    'Check: 61 ÷ 2, ÷ 3, ÷ 4, ÷ 5 and ÷ 6 each leave 1.',
    'পৰীক্ষা: 61 ÷ 2, ÷ 3, ÷ 4, ÷ 5 আৰু ÷ 6 ত প্ৰত্যেকতে ভাগশেষ 1।')

ROWS[60] = (
    'Write the decimals as whole numbers over 100: HCF(120, 36, 24) = 12, so the HCF is 12/100 = 0.12.',
    'দশমিকক 100 ৰ ওপৰত পূৰ্ণ সংখ্যা হিচাপে লেখা: গ.সা.গু.(120, 36, 24) = 12, গতিকে গ.সা.গু. = 12/100 = 0.12।',
    {'0.06': ('it divides all three but is smaller than the greatest',
              'ই তিনিওটাকে ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰটোতকৈ সৰু'),
     '0.24': ('1.20 ÷ 0.24 = 5 but 0.36 ÷ 0.24 = 1.5, so 0.24 is not a divisor of 0.36',
              '1.20 ÷ 0.24 = 5 কিন্তু 0.36 ÷ 0.24 = 1.5, গতিকে 0.24 এ 0.36 নাভাগে'),
     '0.36': ('1.20 ÷ 0.36 is not a whole number',
              '1.20 ÷ 0.36 পূৰ্ণ সংখ্যা নহয়')},
    'Check: HCF(1.20, 0.36, 0.24) = 0.12.', 'পৰীক্ষা: গ.সা.গু.(1.20, 0.36, 0.24) = 0.12।')

ROWS[61] = (
    'Write the decimals as fractions: 0.25 = 1/4, 0.5 = 1/2 and 0.75 = 3/4, so the LCM is LCM(1, 1, 3) over HCF(4, 2, 4) = 3/2 = 1.5.',
    'দশমিকক ভগ্নাংশলৈ লেখা: 0.25 = 1/4, 0.5 = 1/2, 0.75 = 3/4, ল.সা.গু. = 3 ÷ 2 = 1.5।',
    {'0.25': ('it is smaller than 0.5 and cannot be a multiple of it',
              'ই 0.5 তকৈ সৰু, তাৰ গুণিতক হ\'ব নোৱাৰে'),
     '3': ('it is a common multiple but not the least',
           'ই সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠ নহয়'),
     '0.75': ('0.75 ÷ 0.5 = 1.5, so 0.75 is not a multiple of 0.5',
              '0.75 ÷ 0.5 = 1.5, গতিকে 0.75 এ 0.5 ৰ গুণিতক নহয়')},
    'Check: LCM(0.25, 0.5, 0.75) = 1.5.', 'পৰীক্ষা: ল.সা.গু.(0.25, 0.5, 0.75) = 1.5।')

ROWS[62] = (
    'Subtract the remainder 3 first: 128, 194 and 260, and HCF(128, 194, 260) = 2.',
    'প্ৰথমে ভাগশেষ 3 বিয়োগ কৰা: 128, 194, 260, গ.সা.গু.(128, 194, 260) = 2।',
    {'4': ('194 ÷ 4 = 48.5, so 4 does not divide 194',
           '194 ÷ 4 = 48.5, গতিকে 4 এ 194 নাভাগে'),
     '6': ('128 ÷ 6 is not a whole number',
           '128 ÷ 6 পূৰ্ণ সংখ্যা নহয়'),
     '8': ('194 ÷ 8 = 24.25, so 8 does not divide 194',
           '194 ÷ 8 = 24.25, গতিকে 8 এ 194 নাভাগে')},
    'Check: 131, 197 and 263 each leave remainder 3 with 2.',
    'পৰীক্ষা: 2 ৰে ভাগ কৰিলে 131, 197 আৰু 263 ৰ প্ৰত্যেকতে ভাগশেষ 3।')

ROWS[63] = (
    'A number leaving remainder 5 is LCM(8, 9, 12, 15) + 5; the LCM is 360, so the number is 365.',
    'ভাগশেষ 5 ৰাখা সংখ্যা = ল.সা.গু.(8, 9, 12, 15) + 5; ল.সা.গু. 360, গতিকে 365।',
    {'360': ('it is the LCM itself, which leaves remainder 0',
             'ই নিজেই ল.সা.গু., যি ভাগশেষ 0 ৰাখে'),
     '355': ('it subtracts 5 from the LCM instead of adding',
             'ই যোগ নকৰি ল.সা.গু. ৰ পৰা 5 বিয়োগ কৰে'),
     '725': ('it is 720 + 5, twice the LCM and not the least',
             'ই 720 + 5, ল.সা.গু. ৰ দুগুণ, লঘিষ্ঠ নহয়')},
    'Check: 365 ÷ 8, ÷ 9, ÷ 12 and ÷ 15 each leave 5.',
    'পৰীক্ষা: 365 ÷ 8, ÷ 9, ÷ 12 আৰু ÷ 15 ত প্ৰত্যেকতে ভাগশেষ 5।')

ROWS[64] = (
    'Subtract the remainders: 70 − 5 = 65 and 125 − 8 = 117, and HCF(65, 117) = 13.',
    'ভাগশেষ বিয়োগ কৰা: 65 আৰু 117, গ.সা.গু.(65, 117) = 13।',
    {'5': ('65 ÷ 5 = 13 but 117 ÷ 5 is not a whole number',
           '65 ÷ 5 = 13 কিন্তু 117 ÷ 5 পূৰ্ণ সংখ্যা নহয়'),
     '65': ('117 ÷ 65 is not a whole number',
            '117 ÷ 65 পূৰ্ণ সংখ্যা নহয়'),
     '15': ('65 ÷ 15 is not a whole number',
            '65 ÷ 15 পূৰ্ণ সংখ্যা নহয়')},
    'Check: 70 leaves 5 and 125 leaves 8 when divided by 13.',
    'পৰীক্ষা: 13 ৰে ভাগ কৰিলে 70 ত ভাগশেষ 5 আৰু 125 ত 8।')

ROWS[65] = (
    'Euclid gives HCF(65, 117) = 13, so 65m − 117 = 13 and 65m = 130, giving m = 2.',
    'ইউক্লিডৰ পদ্ধতিত গ.সা.গু.(65, 117) = 13, গতিকে 65m − 117 = 13 আৰু 65m = 130, m = 2।',
    {'1': ('65 − 117 is negative and cannot equal the HCF',
           '65 − 117 ঋণাত্মক, গ.সা.গু. ৰ সমান হ\'ব নোৱাৰে'),
     '3': ('65 × 3 − 117 = 78, not 13',
           '65 × 3 − 117 = 78, 13 নহয়'),
     '4': ('65 × 4 − 117 = 143, not 13',
           '65 × 4 − 117 = 143, 13 নহয়')},
    'Check: 65 × 2 − 117 = 13, the HCF of 65 and 117.',
    'পৰীক্ষা: 65 × 2 − 117 = 13, 65 আৰু 117 ৰ গ.সা.গু.।')

ROWS[66] = (
    'The LCM takes the highest power of each prime: 2³ from the second number and 3² from the first, so 2³ × 3² = 72.',
    'ল.সা.গু. ত প্ৰতিটো মৌলিকৰ সৰ্বোচ্চ ঘাত: 2³ আৰু 3², গতিকে 2³ × 3² = 72।',
    {'36': ('it is the HCF, 2² × 3²',
            'ই গ.সা.গু., 2² × 3²'),
     '108': ('it takes 2² × 3³, raising 3 beyond both numbers',
             'ই 2² × 3³ লয়, 3 ক দুয়ো সংখ্যাৰ বাহিৰলৈ নিয়ে'),
     '216': ('it takes 2³ × 3³, raising 3 beyond both numbers',
             'ই 2³ × 3³ লয়, 3 ক দুয়ো সংখ্যাৰ বাহিৰলৈ নিয়ে')},
    'Check: LCM(2² × 3², 2³ × 3) = 2³ × 3² = 72.',
    'পৰীক্ষা: ল.সা.গু.(2² × 3², 2³ × 3) = 2³ × 3² = 72।')

ROWS[67] = (
    'The HCF keeps the lowest power of each prime common to all three: 2² from the second number and 3 from the third, so 2² × 3 = 12.',
    'গ.সা.গু. ত তিনিওত থকা প্ৰতিটো মৌলিকৰ নিম্নতম ঘাত: 2² আৰু 3, গতিকে 2² × 3 = 12।',
    {'6': ('it takes 2¹ and drops a power of 2',
           'ই 2¹ লয়, এটা ঘাত পেলায়'),
     '24': ('it takes 2³, which the second number does not have',
            'ই 2³ লয়, যি দ্বিতীয় সংখ্যাত নাই'),
     '36': ('it takes 3², which the third number does not have',
            'ই 3² লয়, যি তৃতীয় সংখ্যাত নাই')},
    'Check: HCF = 2² × 3 = 12.', 'পৰীক্ষা: গ.সা.গু. = 2² × 3 = 12।')

ROWS[68] = (
    'The LCM of fractions is LCM(numerators) over HCF(denominators): LCM(5, 3, 1) = 15 and HCF(6, 8, 4) = 2, so 15/2.',
    'ভগ্নাংশৰ ল.সা.গু. = লৱণকৰ ল.সা.গু. ÷ হৰণকৰ গ.সা.গু.: 15 ÷ 2, গতিকে 15/2।',
    {'15/4': ('it divides by the LCM of the denominators instead of their HCF',
              'ই হৰণকৰ গ.সা.গু. ৰ সলনি ল.সা.গু. ৰে ভাগ কৰে'),
     '5/2': ('it drops the 3 from the numerator',
             'ই লৱণকৰ পৰা 3 পেলায়'),
     '15/8': ('it takes 8, the largest denominator, instead of the HCF 2',
              'ই গ.সা.গু. 2 ৰ সলনি ডাঙৰ হৰণক 8 লয়')},
    'Check: LCM(5/6, 3/8, 1/4) = 15/2.', 'পৰীক্ষা: ল.সা.গু.(5/6, 3/8, 1/4) = 15/2।')

ROWS[69] = (
    'The least common distance is LCM(63, 70, 77); with 63 = 3² × 7, 70 = 2 × 5 × 7 and 77 = 7 × 11 the LCM is 2 × 3² × 5 × 7 × 11 = 6930 cm.',
    'আটাইতকৈ সৰু সাধাৰণ দূৰত্ব = ল.সা.গু.(63, 70, 77) = 2 × 3² × 5 × 7 × 11 = 6930 ছেমি।',
    {'2310': ('it is the LCM of 70 and 77 only and is not a multiple of 63',
              'ই মাথোঁ 70 আৰু 77 ৰ ল.সা.গু., 63 ৰ গুণিতক নহয়'),
     '3465': ('it is half of 6930 and is not a multiple of 70',
              'ই 6930 ৰ আধা, 70 ৰ গুণিতক নহয়'),
     '4410': ('4410 ÷ 77 is not a whole number',
              '4410 ÷ 77 পূৰ্ণ সংখ্যা নহয়')},
    'Check: 6930 ÷ 63 = 110, ÷ 70 = 99 and ÷ 77 = 90 steps.',
    'পৰীক্ষা: 6930 ÷ 63 = 110, ÷ 70 = 99 আৰু ÷ 77 = 90 খোজ।')

ROWS[70] = (
    'The LCM of 12, 15, 20 and 24 is 120; 5000 leaves remainder 80 on division by 120, so 40 more is needed to reach 5040.',
    '12, 15, 20 আৰু 24 ৰ ল.সা.গু. 120; 120 ৰে ভাগ কৰিলে 5000 ত ভাগশেষ 80, গতিকে 5040 লৈ আৰু 40 লাগে।',
    {'20': ('5020 ÷ 12 is not a whole number',
            '5020 ÷ 12 পূৰ্ণ সংখ্যা নহয়'),
     '60': ('5060 ÷ 12 is not a whole number',
            '5060 ÷ 12 পূৰ্ণ সংখ্যা নহয়'),
     '80': ('5080 ÷ 12 is not a whole number',
            '5080 ÷ 12 পূৰ্ণ সংখ্যা নহয়')},
    'Check: 5000 + 40 = 5040 = 120 × 42.', 'পৰীক্ষা: 5000 + 40 = 5040 = 120 × 42।')

# crosscheck G read "18/10 = 1" as the answer, so the rule avoids the slash form.
ROWS[10] = (
    'Clear the decimal by writing 0.6 = 6/10 and 0.9 = 9/10; the LCM of 6 and 9 is 18, and eighteen tenths is 1.8.',
    'দশমিক আঁতৰাবলৈ 0.6 = 6/10 আৰু 0.9 = 9/10 লেখা; 6 আৰু 9 ৰ ল.সা.গু. 18, আৰু 18 দশাংশ মানে 1.8।',
    {'0.18': ('it divides by ten instead of by the common denominator',
              'ই সাধাৰণ হৰণকৰ সলনি দহেৰে ভাগ কৰে'),
     '3.6': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ'),
     '5.4': ('it multiplies 0.6 by 0.9 and then by 10',
             'ই 0.6 আৰু 0.9 পূৰণ কৰি পিছত 10 ৰে পূৰণ কৰে')},
    'Check: LCM(0.6, 0.9) = 1.8.', 'পৰীক্ষা: ল.সা.গু.(0.6, 0.9) = 1.8।')
