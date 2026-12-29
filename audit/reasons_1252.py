"""Reasoning for every row of batch 1252, number system.

Each entry is (rule_en, rule_as, {option_en: (why_en, why_as)}, check_en, check_as).
The rule states the fact or method and works it; the per-option sentence says what error
would produce that option; the check line restates the finished result.
"""

ROWS = {}

ROWS[0] = (
    'A prime has exactly two divisors, 1 and itself, so 1 is not prime (one divisor) and 0 is not prime; the smallest prime is 2.',
    'মৌলিক সংখ্যাৰ ঠিক দুটা হৰণক, 1 আৰু নিজে; 1 মৌলিক নহয় (এটা হৰণক), 0 ও নহয়; আটাইতকৈ সৰু মৌলিক 2।',
    {'3': ('it is prime but larger than 2',
           'ই মৌলিক কিন্তু 2 তকৈ ডাঙৰ'),
     '1': ('it has only one divisor, itself, so it is neither prime nor composite',
           'ইয়াৰ মাথোঁ এটা হৰণক, নিজে, গতিকে মৌলিকও নহয় যৌগিকও নহয়'),
     '0': ('0 is divisible by every number, so it has no fixed pair of divisors',
           '0 প্ৰতিটো সংখ্যাৰে বিভাজ্য, গতিকে ইয়াৰ নিৰ্দিষ্ট দুটা হৰণক নাই')},
    'Check: 2 is the smallest prime number.', 'পৰীক্ষা: 2 আটাইতকৈ সৰু মৌলিক সংখ্যা।')

ROWS[1] = (
    'List the numbers 31 to 39: 33 = 3 × 11, 35 = 5 × 7 and 39 = 3 × 13 are composite, so only 31 and 37 are prime, two in all.',
    '31 ৰ পৰা 39 লৈ চোৱা: 33, 35, 39 যৌগিক, গতিকে মাথোঁ 31 আৰু 37 মৌলিক, দুটা।',
    {'3': ('33, 35 and 39 are composite, so no third prime exists in that range',
           '33, 35 আৰু 39 যৌগিক, গতিকে তৃতীয় মৌলিক নাই'),
     '4': ('it counts 33 or 35 as prime, but both have factors',
           'ই 33 বা 35 ক মৌলিক ধৰে, কিন্তু দুয়োৰে গুণনীয়ক আছে'),
     '1': ('31 and 37 are both prime, so there are two',
           '31 আৰু 37 দুয়োটাই মৌলিক, গতিকে দুটা')},
    'Check: two primes, 31 and 37, lie between 30 and 40.',
    'পৰীক্ষা: 30 আৰু 40 ৰ মাজত 31 আৰু 37, দুটা মৌলিক আছে।')

ROWS[2] = (
    'Twin primes differ by 2 and both are prime, and 7 − 5 = 2 with both prime, so 5 and 7 is the pair.',
    'যমজ মৌলিকৰ অন্তৰ 2 আৰু দুয়োটাই মৌলিক; 7 − 5 = 2, গতিকে 5 আৰু 7।',
    {'11 and 15': ('15 = 3 × 5 is not prime',
                   '15 = 3 × 5 মৌলিক নহয়'),
     '9 and 11': ('9 = 3 × 3 is not prime',
                  '9 = 3 × 3 মৌলিক নহয়'),
     '13 and 17': ('they are both prime but differ by 4, not 2',
                   'দুয়োটাই মৌলিক কিন্তু অন্তৰ 4, 2 নহয়')},
    'Check: 5 and 7 are both prime and differ by 2.', 'পৰীক্ষা: 5 আৰু 7 দুয়োটাই মৌলিক আৰু অন্তৰ 2।')

ROWS[3] = (
    'The smallest two-digit number is 10, and 10 = 2 × 5, so it is composite.',
    'আটাইতকৈ সৰু দুটা অংকৰ সংখ্যা 10, আৰু 10 = 2 × 5, গতিকে যৌগিক।',
    {'12': ('it is composite but larger than 10',
            'ই যৌগিক কিন্তু 10 তকৈ ডাঙৰ'),
     '14': ('it is composite but larger still',
            'ই যৌগিক কিন্তু আৰু ডাঙৰ'),
     '9': ('it is composite but has only one digit',
           'ই যৌগিক কিন্তু এটা অংকৰ')},
    'Check: 10 is the smallest two-digit composite number.',
    'পৰীক্ষা: 10 আটাইতকৈ সৰু দুটা অংকৰ যৌগিক সংখ্যা।')

ROWS[4] = (
    'Counting from 0 to 50 both included gives 50 − 0 + 1 = 51 numbers.',
    '0 ৰ পৰা 50 লৈ দুয়োটাকে ধৰি গণনা কৰিলে 50 − 0 + 1 = 51।',
    {'50': ('it leaves out the 0',
            'ই 0 এৰি দিয়ে'),
     '49': ('it drops both the 0 and the 50',
            'ই 0 আৰু 50 দুয়োটাই এৰি দিয়ে'),
     '52': ('it counts one number twice',
            'ই এটা সংখ্যা দুবাৰ গণে')},
    'Check: 0 to 50 inclusive holds 51 whole numbers.',
    'পৰীক্ষা: 0 ৰ পৰা 50 লৈ 51 টা পূৰ্ণ সংখ্যা আছে।')

ROWS[5] = (
    'Read the places from the right: 0 is units, 2 tens, 3 hundreds, 7 thousands and 4 ten-thousands, so the 4 stands for 40,000.',
    'সোঁফালৰ পৰা স্থান পঢ়া: 4 দশ হাজাৰ স্থানত, গতিকে ইয়াৰ স্থানমূল্য 40,000।',
    {'4,000': ('it puts the 4 in the thousands place',
               'ই 4 ক হাজাৰ স্থানত ৰাখে'),
     '400': ('it puts the 4 in the hundreds place',
             'ই 4 ক শত স্থানত ৰাখে'),
     '4': ('it gives the face value of the digit, not its place value',
           'ই অংকটোৰ স্থানমূল্য নহয়, অভিহিত মূল্য দিয়ে')},
    'Check: the 4 in 5,47,320 has place value 40,000.',
    'পৰীক্ষা: 5,47,320 ত 4 ৰ স্থানমূল্য 40,000।')

ROWS[6] = (
    'The 5 in 2,573 stands in the hundreds place, so its place value is 500 and its face value is 5, and 500 − 5 = 495.',
    '2,573 ত 5 শতিক স্থানত, স্থানমূল্য 500 আৰু অভিহিত মূল্য 5, গতিকে 500 − 5 = 495।',
    {'505': ('it adds the face value instead of subtracting it',
             'ই বিয়োগ নকৰি অভিহিত মূল্য যোগ কৰে'),
     '500': ('it gives the place value alone and forgets the face value',
             'ই মাথোঁ স্থানমূল্য দিয়ে, অভিহিত মূল্য পাহৰে'),
     '450': ('it takes the face value as 50',
            'ই অভিহিত মূল্য 50 ধৰে')},
    'Check: 500 − 5 = 495.', 'পৰীক্ষা: 500 − 5 = 495।')

ROWS[7] = (
    'Since 6 = 2 × 3 and 2 and 3 are co-prime, a number is divisible by 6 exactly when it is divisible by both 2 and 3.',
    '6 = 2 × 3 আৰু 2, 3 সহ-মৌলিক, গতিকে 2 আৰু 3 ৰে বিভাজ্য হ\'লে সংখ্যাটো 6 ৰে বিভাজ্য।',
    {'3 and 4': ('4 does not divide 6, so this tests divisibility by 12',
                 '4 এ 6 নাভাগে, গতিকে ই 12 ৰে বিভাজ্যতা পৰীক্ষা কৰে'),
     '2 and 5': ('5 does not divide 6, so this tests divisibility by 10',
                 '5 এ 6 নাভাগে, গতিকে ই 10 ৰে বিভাজ্যতা পৰীক্ষা কৰে'),
     '5 and 6': ('5 does not divide 6 at all',
                 '5 এ 6 নাভাগেই')},
    'Check: a number divisible by 2 and 3 is divisible by 6.',
    'পৰীক্ষা: 2 আৰু 3 ৰে বিভাজ্য সংখ্যা 6 ৰে বিভাজ্য।')

ROWS[8] = (
    'The test for 8 looks at the last three digits, because 1000 is divisible by 8 and only the last three digits can affect the remainder.',
    '8 ৰ পৰীক্ষাই শেষৰ তিনি অংক চায়, কাৰণ 1000, 8 ৰে বিভাজ্য।',
    {'two': ('two digits are the test for 4, not for 8',
             'দুটা অংক 8 ৰ নহয়, 4 ৰ পৰীক্ষা'),
     'four': ('no standard test uses four digits for 8',
              '8 ৰ বাবে চাৰি অংকৰ পৰীক্ষা নাই'),
     'one': ('the last digit alone tests divisibility by 2 or by 5',
             'শেষৰ এটা অংকই 2 বা 5 ৰ বিভাজ্যতা পৰীক্ষা কৰে')},
    'Check: the last three digits decide divisibility by 8.',
    'পৰীক্ষা: শেষৰ তিনি অংকে 8 ৰে বিভাজ্যতা নিৰ্ণয় কৰে।')

ROWS[9] = (
    'Divide 999 by 7: 7 × 142 = 994 and 7 × 143 = 1001, which is four digits, so the largest three-digit multiple is 994.',
    '999 ক 7 ৰে ভাগ কৰা: 7 × 142 = 994, 7 × 143 = 1001 যি চাৰি অংকৰ, গতিকে 994।',
    {'996': ('996 ÷ 7 = 142.28, not a whole number',
             '996 ÷ 7 = 142.28, পূৰ্ণ সংখ্যা নহয়'),
     '999': ('999 ÷ 7 leaves remainder 5',
             '999 ÷ 7 ত ভাগশেষ 5'),
     '989': ('989 ÷ 7 = 141.28, not a whole number',
             '989 ÷ 7 = 141.28, পূৰ্ণ সংখ্যা নহয়')},
    'Check: 994 = 7 × 142 is the largest three-digit multiple of 7.',
    'পৰীক্ষা: 994 = 7 × 142, 7 ৰ আটাইতকৈ ডাঙৰ তিনি অংকৰ গুণিতক।')

ROWS[10] = (
    'The smallest four-digit number is 1000, and 1000 ÷ 8 = 125 exactly, so it is already divisible by 8.',
    'আটাইতকৈ সৰু চাৰি অংকৰ সংখ্যা 1000, আৰু 1000 ÷ 8 = 125, গতিকে ই ইতিমধ্যে 8 ৰে বিভাজ্য।',
    {'1008': ('it is divisible by 8 but larger than 1000',
              'ই 8 ৰে বিভাজ্য কিন্তু 1000 তকৈ ডাঙৰ'),
     '1004': ('1004 ÷ 8 = 125.5, not a whole number',
              '1004 ÷ 8 = 125.5, পূৰ্ণ সংখ্যা নহয়'),
     '1002': ('1002 ÷ 8 = 125.25, not a whole number',
              '1002 ÷ 8 = 125.25, পূৰ্ণ সংখ্যা নহয়')},
    'Check: 1000 = 8 × 125.', 'পৰীক্ষা: 1000 = 8 × 125।')

ROWS[11] = (
    'Factorise: 60 = 2² × 3 × 5, and the number of factors is the product of one more than each exponent, so 3 × 2 × 2 = 12.',
    'উৎপাদক বিশ্লেষণ: 60 = 2² × 3 × 5, প্ৰতিটো ঘাততকৈ এক বেছিৰ গুণফল: 3 × 2 × 2 = 12।',
    {'10': ('it misses two of the divisors',
            'ই দুটা হৰণক পাহৰে'),
     '8': ('it counts only the divisors below 10',
            'ই মাথোঁ 10 তকৈ সৰু হৰণকবোৰ গণে'),
     '16': ('it overcounts by treating 4 and 6 as separate primes',
            'ই 4 আৰু 6 ক বেলেগ মৌলিক ধৰি বেছি গণে')},
    'Check: 60 has 12 factors.', 'পৰীক্ষা: 60 ৰ 12 টা উৎপাদক আছে।')

ROWS[12] = (
    'Factorise: 72 = 2³ × 3², so the number of factors is (3 + 1)(2 + 1) = 12.',
    'উৎপাদক বিশ্লেষণ: 72 = 2³ × 3², গতিকে উৎপাদকৰ সংখ্যা (3 + 1)(2 + 1) = 12।',
    {'10': ('it misses the divisor 72 itself and one more',
            'ই 72 আৰু আৰু এটা হৰণক পাহৰে'),
     '9': ('it counts only 3 × 3 and drops a factor 2',
            'ই 3 × 3 গণি এটা 2 ৰ গুণনীয়ক পেলায়'),
     '15': ('it takes (3 + 1)(2 + 2) and adds one too many',
            'ই (3 + 1)(2 + 2) লৈ এটা বেছি যোগ কৰে')},
    'Check: 72 has 12 factors.', 'পৰীক্ষা: 72 ৰ 12 টা উৎপাদক আছে।')

ROWS[13] = (
    'The factors of 28 are 1, 2, 4, 7, 14 and 28, and their sum is 56.',
    '28 ৰ উৎপাদক 1, 2, 4, 7, 14 আৰু 28, যোগফল 56।',
    {'28': ('it counts the number itself and drops the proper factors',
            'ই নিজেই সংখ্যাটো ধৰি বাকী উৎপাদক পেলায়'),
     '42': ('it adds only 28 and 14',
            'ই মাথোঁ 28 আৰু 14 যোগ কৰে'),
     '48': ('it drops the factor 4 and one more',
            'ই 4 আৰু এটা উৎপাদক পেলায়')},
    'Check: 1 + 2 + 4 + 7 + 14 + 28 = 56.', 'পৰীক্ষা: 1 + 2 + 4 + 7 + 14 + 28 = 56।')

ROWS[14] = (
    'For any two numbers the product of their HCF and LCM equals the product of the numbers themselves, as 4 and 6 show: 2 × 12 = 24 = 4 × 6.',
    'দুটা সংখ্যাৰ গ.সা.গু. × ল.সা.গু. = সংখ্যাৰ গুণফল, যেনে 4 আৰু 6: 2 × 12 = 24 = 4 × 6।',
    {'the sum of the two numbers': ('a sum has no such relation with the HCF and LCM',
                                    'যোগফলৰ গ.সা.গু. আৰু ল.সা.গু. ৰে এনে সম্পৰ্ক নাই'),
     'the difference of the two numbers': ('a difference is smaller than the larger number and cannot match the product',
                                          'অন্তৰ গুণফলৰ সমান হ\'ব নোৱাৰে'),
     'the ratio of the two numbers': ('a ratio is a quotient, not a product',
                                     'অনুপাত এটা ভাগফল, গুণফল নহয়')},
    'Check: HCF × LCM equals the product of the two numbers.',
    'পৰীক্ষা: গ.সা.গু. × ল.সা.গু. = দুয়ো সংখ্যাৰ গুণফল।')

ROWS[15] = (
    '15 = 3 × 5 and 20 = 2² × 5, so the LCM takes 2² × 3 × 5 = 60.',
    '15 = 3 × 5 আৰু 20 = 2² × 5, ল.সা.গু. = 2² × 3 × 5 = 60।',
    {'300': ('it is the product 15 × 20, a common multiple but not the least',
             'ই 15 × 20 ৰ গুণফল, সাধাৰণ গুণিতক কিন্তু লঘিষ্ঠ নহয়'),
     '45': ('it is not a multiple of 20',
            'ই 20 ৰ গুণিতক নহয়'),
     '120': ('it is twice the least common multiple',
             'ই লঘিষ্ঠ সাধাৰণ গুণিতকৰ দুগুণ')},
    'Check: LCM(15, 20) = 60.', 'পৰীক্ষা: ল.সা.গু.(15, 20) = 60।')

ROWS[16] = (
    '36 = 2² × 3² and 84 = 2² × 3 × 7, so the HCF keeps 2² × 3 = 12.',
    '36 = 2² × 3² আৰু 84 = 2² × 3 × 7, গ.সা.গু. = 2² × 3 = 12।',
    {'6': ('it divides both but is smaller than the greatest',
           'ই দুয়োটাকে ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰটোতকৈ সৰু'),
     '18': ('84 ÷ 18 is not a whole number',
            '84 ÷ 18 পূৰ্ণ সংখ্যা নহয়'),
     '24': ('84 ÷ 24 = 3.5, so 24 does not divide 84',
            '84 ÷ 24 = 3.5, গতিকে 24 এ 84 নাভাগে')},
    'Check: HCF(36, 84) = 12.', 'পৰীক্ষা: গ.সা.গু.(36, 84) = 12।')

ROWS[17] = (
    'The other number is HCF × LCM ÷ known number = 9 × 90 ÷ 18 = 45.',
    'অন্য সংখ্যা = গ.সা.গু. × ল.সা.গু. ÷ জনা সংখ্যা = 9 × 90 ÷ 18 = 45।',
    {'30': ('18 × 30 = 540, not 9 × 90 = 810',
            '18 × 30 = 540, 9 × 90 = 810 নহয়'),
     '54': ('18 × 54 = 972, above the required product',
            '18 × 54 = 972, প্ৰয়োজনীয় গুণফলতকৈ বেছি'),
     '36': ('18 × 36 = 648, below the required product',
            '18 × 36 = 648, প্ৰয়োজনীয় গুণফলতকৈ কম')},
    'Check: the other number is 45, since 18 × 45 = 9 × 90.',
    'পৰীক্ষা: অন্য সংখ্যা 45, কাৰণ 18 × 45 = 9 × 90।')

ROWS[18] = (
    'A number leaving remainder 7 is LCM(10, 15, 20) + 7; the LCM is 60, so the number is 67.',
    'ভাগশেষ 7 ৰাখা সংখ্যা = ল.সা.গু.(10, 15, 20) + 7; ল.সা.গু. 60, গতিকে 67।',
    {'60': ('it is the LCM itself and leaves remainder 0',
            'ই নিজেই ল.সা.গু. আৰু ভাগশেষ 0 ৰাখে'),
     '53': ('it subtracts 7 from the LCM instead of adding',
            'ই যোগ নকৰি ল.সা.গু. ৰ পৰা 7 বিয়োগ কৰে'),
     '127': ('it is 120 + 7, twice the LCM and not the least',
             'ই 120 + 7, ল.সা.গু. ৰ দুগুণ, লঘিষ্ঠ নহয়')},
    'Check: 67 ÷ 10, ÷ 15 and ÷ 20 each leave 7.',
    'পৰীক্ষা: 67 ÷ 10, ÷ 15 আৰু ÷ 20 ত প্ৰত্যেকতে ভাগশেষ 7।')

ROWS[19] = (
    'With the same remainder the divisor divides the differences: 79 − 43 = 36, 115 − 79 = 36 and 115 − 43 = 72, and HCF(36, 36, 72) = 36.',
    'একে ভাগশেষ হ\'লে হৰণকে অন্তৰবোৰ ভাগ কৰে: 36, 36 আৰু 72, গ.সা.গু. = 36।',
    {'18': ('it divides all three differences but is not the greatest',
            'ই তিনিওটা অন্তৰ ভাগ কৰে কিন্তু আটাইতকৈ ডাঙৰ নহয়'),
     '12': ('it is a common divisor but smaller still',
            'ই সাধাৰণ হৰণক কিন্তু আৰু সৰু'),
     '9': ('it is a common divisor but much smaller',
           'ই সাধাৰণ হৰণক কিন্তু বহু সৰু')},
    'Check: 43, 79 and 115 each leave remainder 7 with 36.',
    'পৰীক্ষা: 36 ৰে ভাগ কৰিলে 43, 79 আৰু 115 ৰ প্ৰত্যেকতে ভাগশেষ 7।')

ROWS[20] = (
    'The unit digits of powers of 2 repeat 2, 4, 8, 6 in a cycle of four; 50 ÷ 4 leaves 2, so the second digit of the cycle, 4.',
    '2 ৰ ঘাতৰ একক অংক 2, 4, 8, 6 চক্ৰত ঘূৰে; 50 ÷ 4 ত ভাগশেষ 2, গতিকে চক্ৰৰ দ্বিতীয় অংক 4।',
    {'2': ('it takes the first digit of the cycle, as if 50 ÷ 4 left 1',
           'ই 50 ÷ 4 ত 1 ভাগশেষ ধৰি চক্ৰৰ প্ৰথম অংক লয়'),
     '8': ('it takes the third digit of the cycle',
           'ই চক্ৰৰ তৃতীয় অংক লয়'),
     '6': ('it takes the fourth digit, as if 50 were a multiple of 4',
           'ই 50 ক 4 ৰ গুণিতক ধৰি চতুৰ্থ অংক লয়')},
    'Check: the unit digit of 2^50 is 4.', 'পৰীক্ষা: 2^50 ৰ একক অংক 4।')

ROWS[21] = (
    'Powers of 4 end in 4 for odd exponents and 6 for even ones, and 37 is odd, so the unit digit is 4.',
    '4 ৰ ঘাতৰ একক অংক বিজোড় ঘাতত 4, যুগ্ম ঘাতত 6; 37 বিজোড়, গতিকে 4।',
    {'6': ('it is the unit digit for an even exponent',
           'ই যুগ্ম ঘাতৰ একক অংক'),
     '2': ('2 belongs to the cycle of 2, not of 4',
           '2, 4 ৰ চক্ৰৰ নহয়, 2 ৰ চক্ৰৰ'),
     '8': ('8 never appears as a unit digit of a power of 4',
           '4 ৰ ঘাতৰ একক অংকত 8 কেতিয়াও নাহে')},
    'Check: the unit digit of 4^37 is 4.', 'পৰীক্ষা: 4^37 ৰ একক অংক 4।')

ROWS[22] = (
    'Powers of 9 end in 9 for odd exponents and 1 for even ones, and 63 is odd, so the unit digit is 9.',
    '9 ৰ ঘাতৰ একক অংক বিজোড় ঘাতত 9, যুগ্ম ঘাতত 1; 63 বিজোড়, গতিকে 9।',
    {'1': ('it is the unit digit for an even exponent',
           'ই যুগ্ম ঘাতৰ একক অংক'),
     '3': ('3 never appears as a unit digit of a power of 9',
           '9 ৰ ঘাতৰ একক অংকত 3 নাহে'),
     '7': ('7 belongs to the cycle of 7, not of 9',
           '7, 9 ৰ নহয়, 7 ৰ চক্ৰৰ')},
    'Check: the unit digit of 9^63 is 9.', 'পৰীক্ষা: 9^63 ৰ একক অংক 9।')

ROWS[23] = (
    'Multiply the unit digits only: 2 × 3 = 6, 6 × 4 = 24 so the digit is 4, and 4 × 5 = 20, which ends in 0, so the product ends in 0.',
    'মাথোঁ একক অংক পূৰণ কৰা: 2 × 3 = 6, 6 × 4 = 24 (একক 4), 4 × 5 = 20, গতিকে গুণফল 0 ত শেষ হয়।',
    {'5': ('it looks at the 55 alone and ignores the even numbers before it',
           'ই মাথোঁ 55 চাই আগৰ যুগ্ম সংখ্যাবোৰ পাহৰে'),
     '4': ('it stops before multiplying by 55',
           'ই 55 ৰে পূৰণ কৰাৰ আগতে ৰয়'),
     '6': ('it multiplies only 22 and 33',
           'ই মাথোঁ 22 আৰু 33 পূৰণ কৰে')},
    'Check: the product 22 × 33 × 44 × 55 ends in 0.',
    'পৰীক্ষা: 22 × 33 × 44 × 55 ৰ গুণফল 0 ত শেষ হয়।')

ROWS[24] = (
    'By Fermat, 3⁴ = 81 leaves remainder 1 on division by 5, and 40 = 4 × 10, so 3⁴⁰ = (3⁴)¹⁰ leaves 1.',
    'ফাৰ্মাৰ অনুসৰি 3⁴ = 81, 5 ৰে ভাগ কৰিলে ভাগশেষ 1, আৰু 40 = 4 × 10, গতিকে 3⁴⁰ ৰ ভাগশেষ 1।',
    {'3': ('it is the remainder of 3¹, not of 3⁴⁰',
           'ই 3⁴⁰ ৰ নহয়, 3¹ ৰ ভাগশেষ'),
     '4': ('it is the remainder of 3² = 9',
           'ই 3² = 9 ৰ ভাগশেষ'),
     '2': ('it is the remainder of 3³ = 27',
           'ই 3³ = 27 ৰ ভাগশেষ')},
    'Check: 3⁴⁰ leaves remainder 1 on division by 5.',
    'পৰীক্ষা: 5 ৰে ভাগ কৰিলে 3⁴⁰ ত ভাগশেষ 1।')

ROWS[25] = (
    'A trailing zero needs a factor 5 and a factor 2, and 20! has more 2s than 5s, so count the 5s: 20 ÷ 5 = 4.',
    'শেষৰ শূন্যৰ বাবে 5 আৰু 2 লাগে, 20! ত 2 বেছি, গতিকে 5 গণা: 20 ÷ 5 = 4।',
    {'5': ('it divides 20 by 4 instead of by 5',
           'ই 5 ৰ সলনি 4 ৰে ভাগ কৰে'),
     '3': ('it drops the factor 5 of 15',
           'ই 15 ৰ 5 পেলায়'),
     '6': ('it counts the multiples of 5 up to 25',
           'ই 25 লৈকে 5 ৰ গুণিতক গণে')},
    'Check: 20! ends in 4 zeros.', 'পৰীক্ষা: 20! ৰ শেষত 4 টা শূন্য।')

ROWS[26] = (
    'Count the 5s in 100!: 100 ÷ 5 = 20 and 100 ÷ 25 = 4, so there are 24 factors of 5 and the number ends in 24 zeros.',
    '100! ত 5 গণা: 100 ÷ 5 = 20, 100 ÷ 25 = 4, মুঠ 24, গতিকে 24 টা শূন্য।',
    {'20': ('it counts only the multiples of 5 and forgets the multiples of 25',
            'ই মাথোঁ 5 ৰ গুণিতক গণি 25 ৰ গুণিতক পাহৰে'),
     '25': ('it counts 100 ÷ 4 instead of the factors of 5',
            'ই 5 ৰ গুণনীয়কৰ সলনি 100 ÷ 4 গণে'),
     '23': ('it drops one of the four extra 5s from the multiples of 25',
            'ই 25 ৰ গুণিতকৰ পৰা অহা চাৰি 5 ৰ এটা পেলায়')},
    'Check: 100! ends in 24 zeros.', 'পৰীক্ষা: 100! ৰ শেষত 24 টা শূন্য।')

ROWS[27] = (
    'In Roman numerals a smaller symbol before a larger one is subtracted: C before D means 500 − 100 = 400, so CD.',
    'ৰোমান অংকত সৰু চিহ্ন ডাঙৰৰ আগত হ\'লে বিয়োগ হয়: D ৰ আগত C মানে 500 − 100 = 400, গতিকে CD।',
    {'C': ('it stands for 100',
           'ই 100 বুজায়'),
     'D': ('it stands for 500',
           'ই 500 বুজায়'),
     'CC': ('two hundreds make 200',
            'দুটা শত মানে 200')},
    'Check: 400 is written CD in Roman numerals.', 'পৰীক্ষা: ৰোমানত 400 = CD।')

ROWS[28] = (
    'X is 10 and L is 50, and X before L is subtracted, so XL = 50 − 10 = 40.',
    'X = 10, L = 50, L ৰ আগত X বিয়োগ হয়, গতিকে XL = 40।',
    {'60': ('that is LX, with the larger symbol first',
            'সেইটো LX, ডাঙৰ চিহ্ন আগত'),
     '90': ('that is XC',
            'সেইটো XC'),
     '14': ('that is XIV',
            'সেইটো XIV')},
    'Check: XL stands for 40.', 'পৰীক্ষা: XL মানে 40।')

ROWS[29] = (
    'The sum of the first n natural numbers is n(n + 1)/2, so for n = 15 it is 15 × 16 ÷ 2 = 120.',
    'প্ৰথম n স্বাভাৱিক সংখ্যাৰ যোগফল n(n + 1)/2, n = 15 ৰ বাবে 15 × 16 ÷ 2 = 120।',
    {'105': ('it sums only the first 14 numbers',
             'ই মাথোঁ প্ৰথম 14 সংখ্যা যোগ কৰে'),
     '115': ('it loses 5 in the multiplication',
             'ই পূৰণত 5 হেৰুৱায়'),
     '125': ('it adds 5 to the correct total',
             'ই শুদ্ধ যোগফলত 5 যোগ কৰে')},
    'Check: 1 + 2 + ... + 15 = 120.', 'পৰীক্ষা: 1 + 2 + ... + 15 = 120।')

ROWS[30] = (
    'The sum of the first n odd numbers is n², so for n = 12 it is 144.',
    'প্ৰথম n অযুগ্ম সংখ্যাৰ যোগফল n², n = 12 ৰ বাবে 144।',
    {'132': ('it is 12 × 11, the sum of the first 11 even numbers',
             'ই 12 × 11, প্ৰথম 11 যুগ্ম সংখ্যাৰ যোগফল'),
     '156': ('it is the sum of the first 12 even numbers',
             'ই প্ৰথম 12 যুগ্ম সংখ্যাৰ যোগফল'),
     '169': ('it is 13², the sum of the first 13 odd numbers',
             'ই 13², প্ৰথম 13 অযুগ্ম সংখ্যাৰ যোগফল')},
    'Check: 1 + 3 + ... + 23 = 144.', 'পৰীক্ষা: 1 + 3 + ... + 23 = 144।')

ROWS[31] = (
    'The sum of the first n even numbers is n(n + 1), so for n = 12 it is 12 × 13 = 156.',
    'প্ৰথম n যুগ্ম সংখ্যাৰ যোগফল n(n + 1), n = 12 ৰ বাবে 12 × 13 = 156।',
    {'144': ('it is 12², the sum of the first 12 odd numbers',
             'ই 12², প্ৰথম 12 অযুগ্ম সংখ্যাৰ যোগফল'),
     '132': ('it is 12 × 11, the sum of the first 11 even numbers',
             'ই 12 × 11, প্ৰথম 11 যুগ্ম সংখ্যাৰ যোগফল'),
     '168': ('it is 12 × 14 and counts one term too many',
             'ই 12 × 14, এটা পদ বেছি গণে')},
    'Check: 2 + 4 + ... + 24 = 156.', 'পৰীক্ষা: 2 + 4 + ... + 24 = 156।')

ROWS[32] = (
    'The sum of the squares of the first n natural numbers is n(n + 1)(2n + 1)/6, so for n = 12 it is 12 × 13 × 25 ÷ 6 = 650.',
    'প্ৰথম n স্বাভাৱিক সংখ্যাৰ বৰ্গৰ যোগফল n(n + 1)(2n + 1)/6, n = 12 ৰ বাবে 12 × 13 × 25 ÷ 6 = 650।',
    {'506': ('it is the sum up to 11',
            'ই 11 লৈকে যোগফল'),
     '620': ('it loses 30 in the multiplication',
             'ই পূৰণত 30 হেৰুৱায়'),
     '660': ('it adds 10 to the correct total',
             'ই শুদ্ধ যোগফলত 10 যোগ কৰে')},
    'Check: 1² + 2² + ... + 12² = 650.', 'পৰীক্ষা: 1² + 2² + ... + 12² = 650।')

ROWS[33] = (
    'The sum of the cubes of the first n natural numbers is the square of n(n + 1)/2, so for n = 4 it is 10² = 100.',
    'প্ৰথম n স্বাভাৱিক সংখ্যাৰ ঘনৰ যোগফল [n(n + 1)/2]², n = 4 ৰ বাবে 10² = 100।',
    {'90': ('it drops the 10 of 2³ and 4³',
            'ই 2³ আৰু 4³ ৰ 10 পেলায়'),
     '110': ('it adds 10 to the correct total',
             'ই শুদ্ধ যোগফলত 10 যোগ কৰে'),
     '64': ('it is only 4³',
            'ই মাথোঁ 4³')},
    'Check: 1 + 8 + 27 + 64 = 100.', 'পৰীক্ষা: 1 + 8 + 27 + 64 = 100।')

ROWS[34] = (
    '35² = 35 × 35, and using (30 + 5)² = 900 + 300 + 25 = 1225.',
    '35² = 35 × 35, (30 + 5)² = 900 + 300 + 25 = 1225।',
    {'1125': ('it loses 100 in the middle term',
              'ই মধ্যম পদত 100 হেৰুৱায়'),
     '1325': ('it adds 100 to the correct square',
              'ই শুদ্ধ বৰ্গত 100 যোগ কৰে'),
     '925': ('it adds 30² and 5² but drops the cross term',
            'ই 30² আৰু 5² যোগ কৰি মধ্যম পদ পেলায়')},
    'Check: 35² = 1225.', 'পৰীক্ষা: 35² = 1225।')

ROWS[35] = (
    'Since 44 × 44 = 1936, the square root of 1936 is 44.',
    '44 × 44 = 1936, গতিকে √1936 = 44।',
    {'46': ('46² = 2116, above 1936',
            '46² = 2116, 1936 তকৈ বেছি'),
     '42': ('42² = 1764, below 1936',
            '42² = 1764, 1936 তকৈ কম'),
     '48': ('48² = 2304, well above 1936',
            '48² = 2304, 1936 তকৈ বহু বেছি')},
    'Check: √1936 = 44.', 'পৰীক্ষা: √1936 = 44।')

ROWS[36] = (
    '15³ = 15 × 15 × 15 = 225 × 15 = 3375.',
    '15³ = 15 × 15 × 15 = 225 × 15 = 3375।',
    {'3250': ('it loses 125 in the last multiplication',
              'ই শেষ পূৰণত 125 হেৰুৱায়'),
     '3125': ('it is 5⁵, not 15³',
              'ই 15³ নহয়, 5⁵'),
     '3475': ('it adds 100 to the correct cube',
              'ই শুদ্ধ ঘনত 100 যোগ কৰে')},
    'Check: 15³ = 3375.', 'পৰীক্ষা: 15³ = 3375।')

ROWS[37] = (
    'Since 12 × 12 × 12 = 1728, the cube root of 1728 is 12.',
    '12 × 12 × 12 = 1728, গতিকে ∛1728 = 12।',
    {'14': ('14³ = 2744, above 1728',
            '14³ = 2744, 1728 তকৈ বেছি'),
     '16': ('16³ = 4096, far above 1728',
            '16³ = 4096, 1728 তকৈ বহু বেছি'),
     '18': ('18³ = 5832, far above 1728',
            '18³ = 5832, 1728 তকৈ বহু বেছি')},
    'Check: ∛1728 = 12.', 'পৰীক্ষা: ∛1728 = 12।')

ROWS[38] = (
    '0.375 is 375 thousandths, so 375/1000, and dividing both terms by 125 gives 3/8.',
    '0.375 মানে 375 সহস্ৰাংশ, গতিকে 375/1000, দুয়ো পদ 125 ৰে হৰণ কৰিলে 3/8।',
    {'375/1000': ('it is the same value left unreduced',
                  'ই একেই মূল্য, সৰল কৰা নাই'),
     '15/32': ('it equals about 0.469, not 0.375',
               'ই প্ৰায় 0.469, 0.375 নহয়'),
     '1/3': ('it equals 0.333..., below 0.375',
             'ই 0.333..., 0.375 তকৈ কম')},
    'Check: 0.375 = 3/8.', 'পৰীক্ষা: 0.375 = 3/8।')

ROWS[39] = (
    'Divide 5 by 8: 5 ÷ 8 = 0.625.',
    '5 ক 8 ৰে ভাগ কৰা: 5 ÷ 8 = 0.625।',
    {'0.58': ('it writes the digits 5 and 8 in order instead of dividing',
              'ই ভাগ নকৰি 5 আৰু 8 ক্ৰমে লেখে'),
     '0.65': ('it writes the digits in reverse order',
              'ই অংক দুটা ওভোটাকৈ লেখে'),
     '0.685': ('it adds a digit that the division does not give',
               'ই ভাগে নিদিয়া এটা অংক যোগ কৰে')},
    'Check: 5/8 = 0.625.', 'পৰীক্ষা: 5/8 = 0.625।')

ROWS[40] = (
    'For the repeating decimal let x = 0.666..., then 10x − x = 6, so 9x = 6 and x = 2/3.',
    'পুনৰাবৃত্তি দশমিকৰ বাবে x = 0.666... ধৰা, 10x − x = 6, গতিকে 9x = 6 আৰু x = 2/3।',
    {'3/5': ('it equals 0.6 exactly, with no repetition',
             'ই ঠিক 0.6, পুনৰাবৃত্তি নাই'),
     '1/6': ('it equals 0.1666..., a quarter of the value',
             'ই 0.1666..., মূল্যৰ চাৰিভাগৰ এভাগ'),
     '6/11': ('it equals 0.5454..., not 0.666...',
              'ই 0.5454..., 0.666... নহয়')},
    'Check: 0.666... = 2/3.', 'পৰীক্ষা: 0.666... = 2/3।')

ROWS[41] = (
    'Write each as a decimal: 7/12 = 0.583, 5/8 = 0.625, 2/3 = 0.667 and 3/5 = 0.6, so 2/3 is the greatest.',
    'প্ৰতিটো দশমিকলৈ লেখা: 7/12 = 0.583, 5/8 = 0.625, 2/3 = 0.667, 3/5 = 0.6, গতিকে 2/3 আটাইতকৈ ডাঙৰ।',
    {'7/12': ('it equals 0.583, the smallest of the four',
              'ই 0.583, চাৰিওটাৰ ভিতৰত সৰু'),
     '5/8': ('it equals 0.625, below 0.667',
             'ই 0.625, 0.667 তকৈ কম'),
     '3/5': ('it equals 0.6, below 0.667',
             'ই 0.6, 0.667 তকৈ কম')},
    'Check: 2/3 = 0.667 is the greatest of the four.',
    'পৰীক্ষা: 2/3 = 0.667, চাৰিওটাৰ ভিতৰত ডাঙৰ।')

ROWS[42] = (
    'Write each as a decimal: 3/4 = 0.75, 5/7 = 0.714, 7/9 = 0.778 and 2/3 = 0.667, so 2/3 is the least.',
    'প্ৰতিটো দশমিকলৈ লেখা: 3/4 = 0.75, 5/7 = 0.714, 7/9 = 0.778, 2/3 = 0.667, গতিকে 2/3 আটাইতকৈ সৰু।',
    {'3/4': ('it equals 0.75, above 0.667',
             'ই 0.75, 0.667 তকৈ ওপৰত'),
     '5/7': ('it equals 0.714, above 0.667',
             'ই 0.714, 0.667 তকৈ ওপৰত'),
     '7/9': ('it equals 0.778, the greatest of the four',
             'ই 0.778, চাৰিওটাৰ ভিতৰত ডাঙৰ')},
    'Check: 2/3 = 0.667 is the least of the four.', 'পৰীক্ষা: 2/3 = 0.667, চাৰিওটাৰ ভিতৰত সৰু।')

ROWS[43] = (
    'Multiply 3 by 3 to get 9, and the two factors carry two decimal places in all, so 0.3 × 0.03 = 0.009.',
    '3 × 3 = 9, দুয়ো গুণকত মুঠ দুটা দশমিক স্থান, গতিকে 0.3 × 0.03 = 0.009।',
    {'0.09': ('it counts one decimal place instead of two',
              'ই দুটাৰ সলনি এটা দশমিক স্থান গণে'),
     '0.0009': ('it counts three decimal places',
                'ই তিনি দশমিক স্থান গণে'),
     '0.9': ('it drops both decimal places',
             'ই দুয়ো দশমিক স্থান পেলায়')},
    'Check: 0.3 × 0.03 = 0.009.', 'পৰীক্ষা: 0.3 × 0.03 = 0.009।')

ROWS[44] = (
    'Make the divisor a whole number: 1.2 ÷ 0.04 = 120 ÷ 4 = 30.',
    'হৰণক পূৰ্ণ সংখ্যা কৰা: 1.2 ÷ 0.04 = 120 ÷ 4 = 30।',
    {'3': ('it divides 1.2 by 0.4, not by 0.04',
           'ই 0.04 ৰ সলনি 1.2 ক 0.4 ৰে ভাগ কৰে'),
     '300': ('it moves the point one place too far',
             'ই বিন্দু এটা স্থান বেছি আগবঢ়ায়'),
     '0.3': ('it moves the point two places the wrong way',
             'ই বিন্দু দুটা স্থান ওভোতাকৈ লৈ যায়')},
    'Check: 1.2 ÷ 0.04 = 30.', 'পৰীক্ষা: 1.2 ÷ 0.04 = 30।')

ROWS[45] = (
    '180 = 2² × 3² × 5, so the unpaired 5 must be supplied and the smallest multiplier is 5.',
    '180 = 2² × 3² × 5, একমাত্ৰ অযুগ্ম 5 যোগ কৰিব লাগে, গতিকে আটাইতকৈ সৰু গুণক 5।',
    {'3': ('it leaves the 5 unpaired, so 540 is still not a square',
           'ই 5 অযুগ্ম এৰি দিয়ে, 540 এতিয়াও বৰ্গ নহয়'),
     '2': ('it leaves the 5 unpaired as well',
           'ইও 5 অযুগ্ম এৰি দিয়ে'),
     '10': ('it pairs the 5 but adds an unpaired 2, so 1800 is not a square',
            'ই 5 ৰ যোৰ কৰে কিন্তু অযুগ্ম 2 যোগ কৰে, 1800 বৰ্গ নহয়')},
    'Check: 180 × 5 = 900 = 30².', 'পৰীক্ষা: 180 × 5 = 900 = 30²।')

ROWS[46] = (
    '392 = 2³ × 7², so one 2 is unpaired and dividing by 2 gives 196 = 14², the smallest such divisor.',
    '392 = 2³ × 7², এটা 2 অযুগ্ম, 2 ৰে হৰণ কৰিলে 196 = 14², যি আটাইতকৈ সৰু।',
    {'7': ('392 ÷ 7 = 56, which is not a perfect square',
           '392 ÷ 7 = 56, যি বৰ্গ নহয়'),
     '4': ('392 ÷ 4 = 98, which is not a perfect square',
           '392 ÷ 4 = 98, যি বৰ্গ নহয়'),
     '8': ('392 ÷ 8 = 49 is a square, but 8 is not the smallest divisor that works',
           '392 ÷ 8 = 49 বৰ্গ হয়, কিন্তু 8 আটাইতকৈ সৰু নহয়')},
    'Check: 392 ÷ 2 = 196 = 14².', 'পৰীক্ষা: 392 ÷ 2 = 196 = 14²।')

ROWS[47] = (
    'For the greatest number put the digits in descending order: 9, 6, 4, 2, 0, giving 96420.',
    'আটাইতকৈ ডাঙৰ সংখ্যাৰ বাবে অংকবোৰ অৱৰোহী ক্ৰমত ৰাখা: 9, 6, 4, 2, 0 → 96420।',
    {'96240': ('it puts 2 before 4 and so is smaller',
               'ই 4 ৰ আগত 2 ৰাখি সৰু হয়'),
     '96402': ('it puts 0 before 2 and so is smaller',
               'ই 2 ৰ আগত 0 ৰাখি সৰু হয়'),
     '94260': ('it puts 2 before 4 as well',
               'ইও 4 ৰ আগত 2 ৰাখে')},
    'Check: 96420 is the greatest arrangement of 4, 0, 9, 2, 6.',
    'পৰীক্ষা: 4, 0, 9, 2, 6 ৰে গঠিত আটাইতকৈ ডাঙৰ সংখ্যা 96420।')

ROWS[48] = (
    'For the smallest number put the digits in ascending order but keep 0 off the front: 2, 0, 4, 6, 9, giving 20469.',
    'আটাইতকৈ সৰু সংখ্যাৰ বাবে অংকবোৰ আৰোহী ক্ৰমত ৰাখা কিন্তু আগত 0 নিদিব: 2, 0, 4, 6, 9 → 20469।',
    {'02469': ('a leading zero makes it the four-digit number 2469',
               'আগত 0 থাকিলে ই চাৰি অংকৰ 2469 হয়'),
     '24690': ('it puts the 0 at the end and so is larger',
               'ই 0 ক শেষত ৰাখি ডাঙৰ হয়'),
     '20496': ('it puts 9 before 6 and so is larger',
               'ই 6 ৰ আগত 9 ৰাখি ডাঙৰ হয়')},
    'Check: 20469 is the smallest five-digit arrangement.',
    'পৰীক্ষা: 20469 আটাইতকৈ সৰু পাঁচ অংকৰ বিন্যাস।')

ROWS[49] = (
    'The two-digit multiples of 9 run from 18 to 99, and (99 − 18) ÷ 9 + 1 = 10 of them.',
    '9 ৰ দুটা অংকৰ গুণিতক 18 ৰ পৰা 99 লৈ, (99 − 18) ÷ 9 + 1 = 10।',
    {'9': ('it leaves out 99',
           'ই 99 এৰি দিয়ে'),
     '11': ('it counts 9 itself, which has one digit',
            'ই এটা অংকৰ 9 ক ধৰি লয়'),
     '12': ('it counts 108, which has three digits',
            'ই তিনি অংকৰ 108 ধৰি লয়')},
    'Check: ten two-digit numbers are divisible by 9.', 'পৰীক্ষা: 9 ৰে বিভাজ্য দুটা অংকৰ সংখ্যা দহটা।')

ROWS[50] = (
    'Divide 200 by 7: 200 ÷ 7 = 28 remainder 4, so 28 numbers from 1 to 200 are divisible by 7.',
    '200 ক 7 ৰে ভাগ কৰা: 200 ÷ 7 = 28 ভাগশেষ 4, গতিকে 28 টা।',
    {'29': ('29 × 7 = 203, which is above 200',
            '29 × 7 = 203, 200 তকৈ বেছি'),
     '27': ('27 × 7 = 189, so it drops the multiple 196',
            '27 × 7 = 189, ই 196 পেলায়'),
     '30': ('30 × 7 = 210, well above 200',
            '30 × 7 = 210, 200 তকৈ বহু বেছি')},
    'Check: 28 multiples of 7 lie from 1 to 200.', 'পৰীক্ষা: 1 ৰ পৰা 200 লৈ 7 ৰ 28 টা গুণিতক আছে।')

ROWS[51] = (
    'The three-digit multiples of 4 run from 100 to 996, and (996 − 100) ÷ 4 + 1 = 225 of them.',
    '4 ৰ তিনি অংকৰ গুণিতক 100 ৰ পৰা 996 লৈ, (996 − 100) ÷ 4 + 1 = 225।',
    {'224': ('it drops the last multiple 996',
             'ই শেষৰ গুণিতক 996 পেলায়'),
     '226': ('it counts one multiple twice',
             'ই এটা গুণিতক দুবাৰ গণে'),
     '250': ('it divides 1000 by 4 and ignores the three-digit limit',
             'ই 1000 ক 4 ৰে ভাগি তিনি অংকৰ সীমা পাহৰে')},
    'Check: 225 three-digit numbers are divisible by 4.', 'পৰীক্ষা: 4 ৰে বিভাজ্য তিনি অংকৰ সংখ্যা 225 টা।')

ROWS[52] = (
    'Absolute value is the distance from zero, so the sign is dropped: |-23| = 23.',
    'পৰম মান শূন্যৰ পৰা দূৰত্ব, গতিকে চিহ্ন পেলোৱা হয়: |-23| = 23।',
    {'-23': ('an absolute value is never negative',
             'পৰম মান কেতিয়াও ঋণাত্মক নহয়'),
     '0': ('only the absolute value of 0 is 0',
           'মাথোঁ 0 ৰ পৰম মান 0'),
     '1': ('1 has nothing to do with the distance of -23 from zero',
           '1 ৰ -23 ৰ দূৰত্বৰ লগত সম্পৰ্ক নাই')},
    'Check: |-23| = 23.', 'পৰীক্ষা: |-23| = 23।')

ROWS[53] = (
    'The integers strictly between -4 and 4 are -3, -2, -1, 0, 1, 2 and 3, seven in all.',
    '-4 আৰু 4 ৰ মাজৰ পূৰ্ণ সংখ্যা -3, -2, -1, 0, 1, 2, 3, মুঠ সাত।',
    {'8': ('it counts -4 and 4 as well',
           'ই -4 আৰু 4 দুয়োটাকে ধৰি লয়'),
     '9': ('it counts both ends and adds one more',
           'ই দুয়ো মূৰ ধৰি এটা বেছি যোগ কৰে'),
     '6': ('it drops the 0',
           'ই 0 পেলায়')},
    'Check: seven integers lie between -4 and 4.', 'পৰীক্ষা: -4 আৰু 4 ৰ মাজত সাতটা পূৰ্ণ সংখ্যা আছে।')

ROWS[54] = (
    'The successor is one more than the number, so 10,099 + 1 = 10,100.',
    'উত্তৰসূৰী সংখ্যাতকৈ এক বেছি, গতিকে 10,099 + 1 = 10,100।',
    {'10,098': ('it is the predecessor, one less',
                'ই পূৰ্বসূৰী, এক কম'),
     '10,101': ('it adds 2 instead of 1',
                'ই 1 ৰ সলনি 2 যোগ কৰে'),
     '10,099': ('it is the number itself',
                'ই নিজেই সংখ্যাটো')},
    'Check: the successor of 10,099 is 10,100.', 'পৰীক্ষা: 10,099 ৰ উত্তৰসূৰী 10,100।')

ROWS[55] = (
    'The predecessor is one less than the number, so 8,000 − 1 = 7,999.',
    'পূৰ্বসূৰী সংখ্যাতকৈ এক কম, গতিকে 8,000 − 1 = 7,999।',
    {'8,001': ('it is the successor, one more',
               'ই উত্তৰসূৰী, এক বেছি'),
     '7,998': ('it subtracts 2 instead of 1',
               'ই 1 ৰ সলনি 2 বিয়োগ কৰে'),
     '8,000': ('it is the number itself',
               'ই নিজেই সংখ্যাটো')},
    'Check: the predecessor of 8,000 is 7,999.', 'পৰীক্ষা: 8,000 ৰ পূৰ্বসূৰী 7,999।')

ROWS[56] = (
    'Adding two negative numbers adds their values and keeps the minus sign: 8 + 5 = 13, so the sum is -13.',
    'দুটা ঋণাত্মক সংখ্যা যোগ কৰিলে মান যোগ হৈ ঋণচিহ্ন থাকে: 8 + 5 = 13, গতিকে -13।',
    {'13': ('it drops the minus sign of both numbers',
            'ই দুয়ো সংখ্যাৰ ঋণচিহ্ন পেলায়'),
     '-3': ('it subtracts 5 from 8 instead of adding',
            'ই যোগ নকৰি 8 ৰ পৰা 5 বিয়োগ কৰে'),
     '3': ('it subtracts and also drops the sign',
           'ই বিয়োগ কৰি চিহ্নও পেলায়')},
    'Check: (-8) + (-5) = -13.', 'পৰীক্ষা: (-8) + (-5) = -13।')

ROWS[57] = (
    'The product of two negative numbers is positive: 6 × 7 = 42, so (-6) × (-7) = 42.',
    'দুটা ঋণাত্মক সংখ্যাৰ গুণফল ধনাত্মক: 6 × 7 = 42, গতিকে (-6) × (-7) = 42।',
    {'-42': ('it keeps one minus sign after multiplying two negatives',
             'ই দুটা ঋণাত্মক পূৰণ কৰি এটা ঋণচিহ্ন ৰাখে'),
     '-13': ('it adds the numbers and keeps the sign',
             'ই সংখ্যা যোগ কৰি চিহ্ন ৰাখে'),
     '13': ('it adds the numbers',
            'ই সংখ্যা যোগ কৰে')},
    'Check: (-6) × (-7) = 42.', 'পৰীক্ষা: (-6) × (-7) = 42।')

ROWS[58] = (
    '10⁶ is 1 followed by six zeros, which is 1,000,000, so it has 7 digits.',
    '10⁶ মানে 1 ৰ পিছত ছটা শূন্য, অৰ্থাৎ 1,000,000, গতিকে 7 টা অংক।',
    {'6': ('it counts the zeros instead of the digits',
           'ই অংকৰ সলনি শূন্যসমূহ গণে'),
     '5': ('that is the digit count of 10⁵',
           'সেইটো 10⁵ ৰ অংকৰ সংখ্যা'),
     '8': ('that is the digit count of 10⁷',
           'সেইটো 10⁷ ৰ অংকৰ সংখ্যা')},
    'Check: 10⁶ = 1,000,000 has 7 digits.', 'পৰীক্ষা: 10⁶ = 1,000,000 ত 7 টা অংক আছে।')

ROWS[59] = (
    'The smallest six-digit number is 1 followed by five zeros, which is 100000.',
    'আটাইতকৈ সৰু ছঅংকৰ সংখ্যা 1 ৰ পিছত পাঁচ শূন্য, অৰ্থাৎ 100000।',
    {'111111': ('it is larger than 100000',
                'ই 100000 তকৈ ডাঙৰ'),
     '999999': ('it is the largest six-digit number',
                'ই আটাইতকৈ ডাঙৰ ছঅংকৰ সংখ্যা'),
     '100001': ('it is one more than the smallest',
                'ই আটাইতকৈ সৰুটোতকৈ এক বেছি')},
    'Check: 100000 is the smallest six-digit number.',
    'পৰীক্ষা: 100000 আটাইতকৈ সৰু ছঅংকৰ সংখ্যা।')

ROWS[60] = (
    'The largest five-digit number is made of five nines, which is 99999.',
    'আটাইতকৈ ডাঙৰ পাঁচঅংকৰ সংখ্যা পাঁচটা নৱৰে গঠিত, অৰ্থাৎ 99999।',
    {'100000': ('it has six digits',
                'ই ছঅংকৰ'),
     '99990': ('it is smaller than 99999',
               'ই 99999 তকৈ সৰু'),
     '98765': ('it uses different digits and is smaller',
               'ই বেলেগ অংক ব্যৱহাৰ কৰি সৰু হয়')},
    'Check: 99999 is the largest five-digit number.',
    'পৰীক্ষা: 99999 আটাইতকৈ ডাঙৰ পাঁচঅংকৰ সংখ্যা।')

ROWS[61] = (
    'Check the squares: 14 × 14 = 196, so 196 is a perfect square and the others lie between squares.',
    'বৰ্গ চোৱা: 14 × 14 = 196, গতিকে 196 বৰ্গ, বাকীবোৰ বৰ্গৰ মাজত।',
    {'180': ('it lies between 13² = 169 and 14² = 196',
             'ই 13² = 169 আৰু 14² = 196 ৰ মাজত'),
     '200': ('it lies between 14² = 196 and 15² = 225',
             'ই 14² = 196 আৰু 15² = 225 ৰ মাজত'),
     '215': ('it lies between 14² = 196 and 15² = 225 as well',
             'ইও 196 আৰু 225 ৰ মাজত')},
    'Check: 196 = 14².', 'পৰীক্ষা: 196 = 14²।')

ROWS[62] = (
    'Check the cubes: 6 × 6 × 6 = 216, so 216 is a perfect cube.',
    'ঘন চোৱা: 6 × 6 × 6 = 216, গতিকে 216 ঘন।',
    {'100': ('it is 10², a square but not a cube',
             'ই 10², বৰ্গ কিন্তু ঘন নহয়'),
     '144': ('it is 12², a square but not a cube',
             'ই 12², বৰ্গ কিন্তু ঘন নহয়'),
     '225': ('it is 15², a square but not a cube',
             'ই 15², বৰ্গ কিন্তু ঘন নহয়')},
    'Check: 216 = 6³.', 'পৰীক্ষা: 216 = 6³।')

ROWS[63] = (
    'The integers are the whole numbers with their negatives, and 0 belongs to them, while natural numbers start at 1.',
    'পূৰ্ণ সংখ্যাৰ লগত ঋণাত্মক সংখ্যা থাকে, 0 তেওঁলোকৰ ভিতৰত, কিন্তু স্বাভাৱিক সংখ্যা 1 ৰ পৰা আৰম্ভ হয়।',
    {'a natural number': ('natural numbers begin at 1, so 0 is outside them',
                          'স্বাভাৱিক সংখ্যা 1 ৰ পৰা আৰম্ভ, গতিকে 0 তাৰ বাহিৰত'),
     'a prime number': ('a prime needs exactly two divisors and 0 has none',
                        'মৌলিকৰ দুটা হৰণক লাগে, 0 ৰ এটাও নাই'),
     'an irrational number': ('0 can be written as 0/1, so it is rational',
                              '0 ক 0/1 হিচাপে লেখিব পাৰি, গতিকে ই পৰিমেয়')},
    'Check: 0 is an integer.', 'পৰীক্ষা: 0 এটা পূৰ্ণ সংখ্যা।')

ROWS[64] = (
    'Zero is the absorbing element of multiplication: any number times 0 is 0.',
    'শূন্য পূৰণৰ শোষক উপাদান: যিকোনো সংখ্যা × 0 = 0।',
    {'1': ('1 is the result of multiplying by 1, not by 0',
           '1, 1 ৰে পূৰণৰ ফল, 0 ৰে নহয়'),
     'the number itself': ('that is the result of multiplying by 1',
                           'সেইটো 1 ৰে পূৰণৰ ফল'),
     'undefined': ('only division by zero is undefined',
                   'মাথোঁ শূন্যৰে হৰণ অসংজ্ঞায়িত')},
    'Check: any number multiplied by 0 gives 0.', 'পৰীক্ষা: যিকোনো সংখ্যা × 0 = 0।')

ROWS[65] = (
    'Zero is the additive identity, so adding it changes nothing: 5 + 0 = 5.',
    'শূন্য যোগৰ অভেদক, গতিকে যোগ কৰিলে একো নসলনি: 5 + 0 = 5।',
    {'zero': ('that is the result of multiplying by zero',
              'সেইটো শূন্যৰে পূৰণৰ ফল'),
     'one': ('adding 1 changes the number',
             '1 যোগ কৰিলে সংখ্যা সলনি হয়'),
     'twice the number': ('that is the result of adding the number to itself',
                          'সেইটো সংখ্যাটো নিজেৰে যোগ কৰাৰ ফল')},
    'Check: any number plus 0 is the number itself.', 'পৰীক্ষা: যিকোনো সংখ্যা + 0 = সংখ্যাটোৱেই।')

ROWS[66] = (
    'The only even prime is 2, because every other even number has 2 as a divisor and so has more than two divisors.',
    'একমাত্ৰ যুগ্ম মৌলিক 2, কাৰণ বাকী যুগ্ম সংখ্যাৰ 2 এটা হৰণক, গতিকে দুটাতকৈ বেছি হৰণক থাকে।',
    {'3': ('it is prime but odd',
           'ই মৌলিক কিন্তু অযুগ্ম'),
     '5': ('it is prime but odd',
           'ই মৌলিক কিন্তু অযুগ্ম'),
     '7': ('it is prime but odd',
           'ই মৌলিক কিন্তু অযুগ্ম')},
    'Check: 2 is the only even prime number.', 'পৰীক্ষা: 2 এয়েই একমাত্ৰ যুগ্ম মৌলিক।')

ROWS[67] = (
    'Two consecutive numbers differ by 1, so any common divisor divides 1, and the HCF is 1.',
    'দুটা ক্ৰমিক সংখ্যাৰ অন্তৰ 1, গতিকে সাধাৰণ হৰণকে 1 ক ভাগ কৰে, গ.সা.গু. 1।',
    {'2': ('one of two consecutive numbers is odd, so 2 cannot divide both',
           'দুটা ক্ৰমিক সংখ্যাৰ এটা অযুগ্ম, গতিকে 2 এ দুয়োটাকে নাভাগে'),
     '0': ('no HCF is 0, because 0 divides nothing',
           'কোনো গ.সা.গু. 0 নহয়, কাৰণ 0 এ একোকে নাভাগে'),
     'equal to the smaller number': ('that happens only when the smaller divides the larger',
                                     'ই তেতিয়া হয় যেতিয়া সৰুটোৱে ডাঙৰটো ভাগ কৰে')},
    'Check: HCF(9, 10) = 1 and HCF(20, 21) = 1.',
    'পৰীক্ষা: গ.সা.গু.(9, 10) = 1 আৰু গ.সা.গু.(20, 21) = 1।')

ROWS[68] = (
    '91 = 7 × 13, so it has divisors other than 1 and itself and is composite.',
    '91 = 7 × 13, গতিকে 1 আৰু নিজৰ বাহিৰেও হৰণক আছে, ই যৌগিক।',
    {'a prime number': ('it has the factors 7 and 13',
                        'ইয়াৰ 7 আৰু 13 গুণনীয়ক আছে'),
     'neither prime nor composite': ('that describes only 1',
                                     'সেইটো মাথোঁ 1 ৰ ক্ষেত্ৰত'),
     'a perfect square': ('the square root of 91 is between 9 and 10, not a whole number',
                          '91 ৰ বৰ্গমূল 9 আৰু 10 ৰ মাজত, পূৰ্ণ সংখ্যা নহয়')},
    'Check: 91 = 7 × 13 is composite.', 'পৰীক্ষা: 91 = 7 × 13, যৌগিক।')

ROWS[69] = (
    'The perfect squares below 100 are 1, 4, 9, 16, 25, 36, 49, 64 and 81, so the largest two-digit one is 81.',
    '100 তকৈ সৰু বৰ্গ 1, 4, 9, 16, 25, 36, 49, 64, 81, গতিকে আটাইতকৈ ডাঙৰ দুটা অংকৰ 81।',
    {'64': ('it is a perfect square but smaller than 81',
            'ই বৰ্গ কিন্তু 81 তকৈ সৰু'),
     '99': ('it lies between 9² = 81 and 10² = 100',
            'ই 81 আৰু 100 ৰ মাজত'),
     '90': ('it lies between 81 and 100 as well',
            'ইও 81 আৰু 100 ৰ মাজত')},
    'Check: 81 = 9² is the largest two-digit perfect square.',
    'পৰীক্ষা: 81 = 9², আটাইতকৈ ডাঙৰ দুটা অংকৰ বৰ্গ।')

ROWS[70] = (
    'Square each term and add: 7² = 49 and 8² = 64, so 49 + 64 = 113.',
    'প্ৰতিটো পদৰ বৰ্গ কৰি যোগ কৰা: 49 + 64 = 113।',
    {'105': ('it takes 8² as 56',
             'ই 8² ক 56 ধৰে'),
     '115': ('it adds 2 to the correct sum',
             'ই শুদ্ধ যোগফলত 2 যোগ কৰে'),
     '121': ('it is 11², not the sum of the two squares',
             'ই 11², দুয়ো বৰ্গৰ যোগফল নহয়')},
    'Check: 7² + 8² = 49 + 64 = 113.', 'পৰীক্ষা: 7² + 8² = 49 + 64 = 113।')
