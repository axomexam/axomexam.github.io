"""Per-row facts for batch 917, the adre-grade-4 LCM and HCF bank (56 rows).

Each entry gives the method — prime factorisation or the relation LCM x HCF = product of the two numbers — with the
numbers worked out, in both languages, so the row can be checked without a calculator.
"""

FACTS = {
    0: ('Factorise both numbers: 12 = 2 x 2 x 3 and 18 = 2 x 3 x 3, so the LCM takes the highest power of each prime, '
        '2 x 2 x 3 x 3 = 36. The product 12 x 18 = 216 is not the LCM but LCM x HCF, since the HCF here is 6.',
        'দুটো সংখ্যা উৎপাদকত ভাঙক: 12 = 2 x 2 x 3 আৰু 18 = 2 x 3 x 3, গতিকে ল.সা.গু.ত প্ৰতিটো মৌলিকৰ সৰ্বোচ্চ ঘাত '
        'লোৱা হয়, 2 x 2 x 3 x 3 = 36।'),
    1: ('Factorise both numbers: 4 = 2 x 2 and 6 = 2 x 3, so the LCM is 2 x 2 x 3 = 12. The product 4 x 6 = 24 is '
        'twice the LCM because the HCF is 2, so the product is not the answer.',
        '4 = 2 x 2 আৰু 6 = 2 x 3, গতিকে ল.সা.গু. = 2 x 2 x 3 = 12। 4 x 6 = 24 ল.সা.গু.ৰ দুগুণ, কাৰণ গ.সা.গু. 2।'),
    2: ('Factorise both numbers: 8 = 2³ and 12 = 2² x 3, so the LCM takes 2³ and 3, giving 8 x 3 = 24. The HCF is 4, '
        'so the product 96 is four times the LCM.',
        '8 = 2³ আৰু 12 = 2² x 3, গতিকে ল.সা.গু.ত 2³ আৰু 3 লোৱা হয়, 8 x 3 = 24। গ.সা.গু. 4, গতিকে গুণফল 96 '
        'ল.সা.গু.ৰ চাৰিগুণ।'),
    3: ('Factorise both numbers: 9 = 3² and 12 = 2² x 3, so the LCM is 2² x 3² = 4 x 9 = 36. The HCF is 3, so the '
        'product 108 is three times the LCM and not the LCM itself.',
        '9 = 3² আৰু 12 = 2² x 3, গতিকে ল.সা.গু. = 2² x 3² = 4 x 9 = 36। গ.সা.গু. 3, গতিকে গুণফল 108 ল.সা.গু.ৰ '
        'তিনিগুণ।'),
    4: ('Factorise both numbers: 10 = 2 x 5 and 15 = 3 x 5, so the LCM is 2 x 3 x 5 = 30. The HCF is 5, and the '
        'product 150 is five times the LCM, which is why 150 is not the answer.',
        '10 = 2 x 5 আৰু 15 = 3 x 5, গতিকে ল.সা.গু. = 2 x 3 x 5 = 30। গ.সা.গু. 5, আৰু গুণফল 150 ল.সা.গু.ৰ পাঁচগুণ।'),
    5: ('Factorise both numbers: 6 = 2 x 3 and 8 = 2³, so the LCM is 2³ x 3 = 24. The HCF is 2, so the product 48 is '
        'twice the LCM and the common wrong choice.',
        '6 = 2 x 3 আৰু 8 = 2³, গতিকে ল.সা.গু. = 2³ x 3 = 24। গ.সা.গু. 2, গতিকে গুণফল 48 ল.সা.গু.ৰ দুগুণ।'),
    6: ('Factorise both numbers: 15 = 3 x 5 and 20 = 2² x 5, so the LCM is 2² x 3 x 5 = 4 x 15 = 60. The HCF is 5, so '
        'the product 300 is five times the LCM.',
        '15 = 3 x 5 আৰু 20 = 2² x 5, গতিকে ল.সা.গু. = 2² x 3 x 5 = 60। গ.সা.গু. 5, গতিকে গুণফল 300 ল.সা.গু.ৰ '
        'পাঁচগুণ।'),
    7: ('Factorise both numbers: 16 = 2⁴ and 24 = 2³ x 3, so the LCM is 2⁴ x 3 = 16 x 3 = 48. The HCF is 8, so the '
        'product 384 is eight times the LCM.',
        '16 = 2⁴ আৰু 24 = 2³ x 3, গতিকে ল.সা.গু. = 2⁴ x 3 = 48। গ.সা.গু. 8, গতিকে গুণফল 384 ল.সা.গু.ৰ আঠগুণ।'),
    8: ('Factorise both numbers: 25 = 5² and 30 = 2 x 3 x 5, so the LCM is 2 x 3 x 5² = 6 x 25 = 150. The HCF is 5, '
        'so the product 750 is five times the LCM.',
        '25 = 5² আৰু 30 = 2 x 3 x 5, গতিকে ল.সা.গু. = 2 x 3 x 5² = 150। গ.সা.গু. 5, গতিকে গুণফল 750 ল.সা.গু.ৰ '
        'পাঁচগুণ।'),
    9: ('Factorise both numbers: 36 = 2² x 3² and 48 = 2⁴ x 3, so the LCM is 2⁴ x 3² = 16 x 9 = 144. The HCF is 12, so '
        'the product 1728 is twelve times the LCM.',
        '36 = 2² x 3² আৰু 48 = 2⁴ x 3, গতিকে ল.সা.গু. = 2⁴ x 3² = 144। গ.সা.গু. 12, গতিকে গুণফল 1728 ল.সা.গু.ৰ '
        'বাৰগুণ।'),
    10: ('7 and 11 are co-prime, having no common factor but 1, so their LCM is simply their product, 7 x 11 = 77. '
         'Their HCF is 1, which is why the product and the LCM are the same number here.',
         '7 আৰু 11 সহ-মৌলিক, 1 ৰ বাহিৰে কোনো সাধাৰণ উৎপাদক নাই, গতিকে ল.সা.গু. = 7 x 11 = 77। গ.সা.গু. 1, সেই '
         'কাৰণেই ইয়াত গুণফল আৰু ল.সা.গু. একেই।'),
    11: ('Factorise both numbers: 20 = 2² x 5 and 30 = 2 x 3 x 5, so the LCM is 2² x 3 x 5 = 60. The HCF is 10, so the '
         'product 600 is ten times the LCM and not the answer.',
         '20 = 2² x 5 আৰু 30 = 2 x 3 x 5, গতিকে ল.সা.গু. = 2² x 3 x 5 = 60। গ.সা.গু. 10, গতিকে গুণফল 600 '
         'ল.সা.গু.ৰ দহগুণ।'),
    12: ('Factorise both numbers: 12 = 2² x 3 and 18 = 2 x 3², so the HCF takes the lowest power of each common prime, '
         '2 x 3 = 6. The LCM of the same pair is 36, which is six times the HCF.',
         '12 = 2² x 3 আৰু 18 = 2 x 3², গতিকে গ.সা.গু.ত সাধাৰণ মৌলিকৰ নিম্ন ঘাত লোৱা হয়, 2 x 3 = 6। একেই যোৰৰ '
         'ল.সা.গু. 36।'),
    13: ('Factorise both numbers: 24 = 2³ x 3 and 36 = 2² x 3², so the HCF is 2² x 3 = 12. The LCM of the same pair is '
         '72, so 72 is the common wrong choice for a candidate who confuses the two.',
         '24 = 2³ x 3 আৰু 36 = 2² x 3², গতিকে গ.সা.গু. = 2² x 3 = 12। একেই যোৰৰ ল.সা.গু. 72।'),
    14: ('Factorise both numbers: 16 = 2⁴ and 40 = 2³ x 5, so the HCF is 2³ = 8. The LCM of the same pair is 80, which '
         'is ten times the HCF, so the two must not be swapped.',
         '16 = 2⁴ আৰু 40 = 2³ x 5, গতিকে গ.সা.গু. = 2³ = 8। একেই যোৰৰ ল.সা.গু. 80।'),
    15: ('Factorise both numbers: 45 = 3² x 5 and 60 = 2² x 3 x 5, so the HCF is 3 x 5 = 15. The LCM of the same pair '
         'is 180, so 180 is the trap for a candidate who answers with the LCM.',
         '45 = 3² x 5 আৰু 60 = 2² x 3 x 5, গতিকে গ.সা.গু. = 3 x 5 = 15। একেই যোৰৰ ল.সা.গু. 180।'),
    16: ('Factorise both numbers: 21 = 3 x 7 and 28 = 2² x 7, so the HCF is 7, the only common prime. The LCM of the '
         'same pair is 84, four times the HCF.',
         '21 = 3 x 7 আৰু 28 = 2² x 7, গতিকে গ.সা.গু. = 7, একমাত্ৰ সাধাৰণ মৌলিক। একেই যোৰৰ ল.সা.গু. 84।'),
    17: ('Factorise both numbers: 18 = 2 x 3² and 27 = 3³, so the HCF is 3² = 9. The LCM of the same pair is 54, so '
         'the LCM is six times the HCF and the two answers are easy to mix up.',
         '18 = 2 x 3² আৰু 27 = 3³, গতিকে গ.সা.গু. = 3² = 9। একেই যোৰৰ ল.সা.গু. 54।'),
    18: ('Factorise both numbers: 16 = 2⁴ and 24 = 2³ x 3, so the HCF is 2³ = 8. The LCM of the same pair is 48, six '
         'times the HCF, so 48 belongs to a different question.',
         '16 = 2⁴ আৰু 24 = 2³ x 3, গতিকে গ.সা.গু. = 2³ = 8। একেই যোৰৰ ল.সা.গু. 48।'),
    19: ('Factorise both numbers: 25 = 5² and 30 = 2 x 3 x 5, so the HCF is 5, the only common prime. The LCM of the '
         'same pair is 150, thirty times the HCF.',
         '25 = 5² আৰু 30 = 2 x 3 x 5, গতিকে গ.সা.গু. = 5। একেই যোৰৰ ল.সা.গু. 150।'),
    20: ('7 and 11 are both prime and different, so they share no factor except 1, and their HCF is 1. Such numbers are '
         'called co-prime, and their LCM is the product 77.',
         '7 আৰু 11 দুয়োটা বেলেগ মৌলিক সংখ্যা, গতিকে 1 ৰ বাহিৰে সাধাৰণ উৎপাদক নাই, আৰু গ.সা.গু. = 1। এনে '
         'সংখ্যাক সহ-মৌলিক বোলে।'),
    21: ('Factorise both numbers: 36 = 2² x 3² and 48 = 2⁴ x 3, so the HCF is 2² x 3 = 12. The LCM of the same pair is '
         '144, twelve times the HCF.',
         '36 = 2² x 3² আৰু 48 = 2⁴ x 3, গতিকে গ.সা.গু. = 2² x 3 = 12। একেই যোৰৰ ল.সা.গু. 144।'),
    22: ('Factorise all three: 4 = 2², 6 = 2 x 3 and 8 = 2³, so the LCM takes 2³ and 3, giving 8 x 3 = 24. For three '
         'numbers the LCM is the product of the highest powers, not the product of the numbers.',
         'তিনিওটা ভাঙক: 4 = 2², 6 = 2 x 3 আৰু 8 = 2³, গতিকে ল.সা.গু.ত 2³ আৰু 3 লোৱা হয়, 8 x 3 = 24।'),
    23: ('Factorise all three: 6 = 2 x 3, 9 = 3² and 12 = 2² x 3, so the LCM takes 2² and 3², giving 4 x 9 = 36. The '
         'product of the three numbers, 648, is far larger than the LCM.',
         '6 = 2 x 3, 9 = 3² আৰু 12 = 2² x 3, গতিকে ল.সা.গু.ত 2² আৰু 3² লোৱা হয়, 4 x 9 = 36।'),
    24: ('Factorise all three: 3 = 3, 5 = 5 and 10 = 2 x 5, so the LCM takes 2, 3 and 5, giving 2 x 3 x 5 = 30. The '
         'largest of the numbers is 10, but the LCM must be a multiple of 15 as well, so 10 cannot be the answer.',
         '3 = 3, 5 = 5 আৰু 10 = 2 x 5, গতিকে ল.সা.গু. = 2 x 3 x 5 = 30। ডাঙৰ সংখ্যা 10 হ\'লেও ল.সা.গু. 15 ৰো '
         'গুণিতক হ\'ব লাগে।'),
    25: ('Factorise all three: 12 = 2² x 3, 18 = 2 x 3² and 24 = 2³ x 3, so the HCF takes 2 x 3 = 6. Every one of the '
         'three numbers is divisible by 6, and no larger number divides all three.',
         '12 = 2² x 3, 18 = 2 x 3² আৰু 24 = 2³ x 3, গতিকে গ.সা.গু. = 2 x 3 = 6। তিনিওটা সংখ্যা 6 ৰে বিভাজ্য।'),
    26: ('Factorise all three: 16 = 2⁴, 24 = 2³ x 3 and 40 = 2³ x 5, so the HCF is 2³ = 8. The common prime is only 2, '
         'and its lowest power among the three is 2³.',
         '16 = 2⁴, 24 = 2³ x 3 আৰু 40 = 2³ x 5, গতিকে গ.সা.গু. = 2³ = 8। সাধাৰণ মৌলিক কেৱল 2, আৰু তাৰ নিম্ন '
         'ঘাত 2³।'),
    27: ('Factorise all three: 15 = 3 x 5, 30 = 2 x 3 x 5 and 45 = 3² x 5, so the HCF is 3 x 5 = 15. All three are '
         'multiples of 15, and 30 does not divide 45, so nothing larger works.',
         '15 = 3 x 5, 30 = 2 x 3 x 5 আৰু 45 = 3² x 5, গতিকে গ.সা.গু. = 3 x 5 = 15। তিনিওটা 15 ৰ গুণিতক।'),
    28: ('For any two numbers the product of the LCM and the HCF equals the product of the numbers, so the other number '
         'is (36 x 6) / 12 = 216 / 12 = 18. Check it: the HCF of 12 and 18 is 6 and the LCM is 36.',
         'দুটা সংখ্যাৰ ল.সা.গু. x গ.সা.গু. = সংখ্যা দুটাৰ গুণফল, গতিকে অন্য সংখ্যাটো (36 x 6) / 12 = 216 / 12 = '
         '18। পৰীক্ষা: 12 আৰু 18 ৰ গ.সা.গু. 6, ল.সা.গু. 36।'),
    29: ('The product of the numbers equals LCM x HCF, so the other number is (60 x 5) / 20 = 300 / 20 = 15. Check it: '
         'the HCF of 20 and 15 is 5 and their LCM is 60, which agrees with the question.',
         'সংখ্যাৰ গুণফল = ল.সা.গু. x গ.সা.গু., গতিকে অন্য সংখ্যা = (60 x 5) / 20 = 300 / 20 = 15। পৰীক্ষা: 20 আৰু '
         '15 ৰ গ.সা.গু. 5, ল.সা.গু. 60।'),
    30: ('The LCM is the product of the numbers divided by their HCF: 180 / 3 = 60. The product is 3 x 60, so the two '
         'numbers could be 3 and 60 or 12 and 15, and in each case the LCM is 60.',
         'ল.সা.গু. = সংখ্যাৰ গুণফল / গ.সা.গু. = 180 / 3 = 60। গুণফল 3 x 60, গতিকে সংখ্যা দুটা 3 আৰু 60 বা 12 আৰু '
         '15 হ\'ব পাৰে, আৰু দুয়ো ক্ষেত্ৰত ল.সা.গু. 60।'),
    31: ('The other number is the product of LCM and HCF divided by the known number: (6 x 72) / 24 = 432 / 24 = 18. '
         'Check it: the HCF of 24 and 18 is 6 and the LCM is 72.',
         'অন্য সংখ্যা = (ল.সা.গু. x গ.সা.গু.) / জনা সংখ্যা = (6 x 72) / 24 = 432 / 24 = 18। পৰীক্ষা: 24 আৰু 18 ৰ '
         'গ.সা.গু. 6, ল.সা.গু. 72।'),
    32: ('The HCF is the product of the numbers divided by their LCM: 288 / 72 = 4. Check it: 4 divides both numbers '
         'whose product is 288, and the LCM 72 is 18 times the HCF.',
         'গ.সা.গু. = সংখ্যাৰ গুণফল / ল.সা.গু. = 288 / 72 = 4। পৰীক্ষা: 4 য়ে গুণফল 288 থকা দুয়ো সংখ্যাক হৰণ কৰে।'),
    33: ('The smallest number divisible by 12, 15 and 20 is their LCM. Factorising, 12 = 2² x 3, 15 = 3 x 5 and 20 = 2² '
         'x 5, so the LCM is 2² x 3 x 5 = 60.',
         '12, 15 আৰু 20 ৰে বিভাজ্য আটাইতকৈ সৰু সংখ্যা তেওঁলোকৰ ল.সা.গু.। 12 = 2² x 3, 15 = 3 x 5 আৰু 20 = 2² x '
         '5, গতিকে ল.সা.গু. = 2² x 3 x 5 = 60।'),
    34: ('The smallest number divisible by 6, 8 and 12 is their LCM. Factorising, 6 = 2 x 3, 8 = 2³ and 12 = 2² x 3, so '
         'the LCM is 2³ x 3 = 24.',
         '6, 8 আৰু 12 ৰে বিভাজ্য আটাইতকৈ সৰু সংখ্যা তেওঁলোকৰ ল.সা.গু.। 6 = 2 x 3, 8 = 2³ আৰু 12 = 2² x 3, গতিকে '
         'ল.সা.গু. = 2³ x 3 = 24।'),
    35: ('The least number divisible by 4, 6, 10 and 12 is their LCM. Factorising, 4 = 2², 6 = 2 x 3, 10 = 2 x 5 and 12 '
         '= 2² x 3, so the LCM is 2² x 3 x 5 = 60.',
         '4, 6, 10 আৰু 12 ৰে বিভাজ্য আটাইতকৈ সৰু সংখ্যা তেওঁলোকৰ ল.সা.গু.। 4 = 2², 6 = 2 x 3, 10 = 2 x 5 আৰু 12 '
         '= 2² x 3, গতিকে ল.সা.গু. = 2² x 3 x 5 = 60।'),
    36: ('The greatest number that divides 24 and 36 exactly is their HCF. Factorising, 24 = 2³ x 3 and 36 = 2² x 3², so '
         'the HCF is 2² x 3 = 12.',
         '24 আৰু 36 ক সম্পূৰ্ণৰূপে হৰণ কৰা আটাইতকৈ ডাঙৰ সংখ্যা তেওঁলোকৰ গ.সা.গু.। 24 = 2³ x 3 আৰু 36 = 2² x 3², '
         'গতিকে গ.সা.গু. = 2² x 3 = 12।'),
    37: ('The largest number dividing 48 and 60 exactly is their HCF. Factorising, 48 = 2⁴ x 3 and 60 = 2² x 3 x 5, so '
         'the HCF is 2² x 3 = 12. The LCM, 240, would be the smallest common multiple instead.',
         '48 আৰু 60 ক সম্পূৰ্ণৰূপে হৰণ কৰা আটাইতকৈ ডাঙৰ সংখ্যা তেওঁলোকৰ গ.সা.গু.। 48 = 2⁴ x 3 আৰু 60 = 2² x 3 x '
         '5, গতিকে গ.সা.গু. = 12।'),
    38: ('The greatest number dividing 18, 24 and 30 exactly is their HCF. Factorising, 18 = 2 x 3², 24 = 2³ x 3 and 30 '
         '= 2 x 3 x 5, so the HCF is 2 x 3 = 6.',
         '18, 24 আৰু 30 ক সম্পূৰ্ণৰূপে হৰণ কৰা আটাইতকৈ ডাঙৰ সংখ্যা তেওঁলোকৰ গ.সা.গু.। 18 = 2 x 3², 24 = 2³ x 3 '
         'আৰু 30 = 2 x 3 x 5, গতিকে গ.সা.গু. = 6।'),
    39: ('When the same remainder is left, the required number is the HCF of the differences: 132 - 62 = 70, 237 - 132 = '
         '105, and 237 - 62 = 175. The HCF of 70 and 105 is 35, and 35 divides 175 as well, so the answer is 35.',
         'একেৰে ভাগশেষ থাকিলে নিৰ্ণেয় সংখ্যা অন্তৰসমূহৰ গ.সা.গু.: 132 - 62 = 70, 237 - 132 = 105। 70 আৰু 105 ৰ '
         'গ.সা.গু. 35, আৰু 35 য়ে 175 কো হৰণ কৰে, গতিকে উত্তৰ 35।'),
    40: ('A number leaving remainder 5 in each case is the LCM of the divisors plus 5. The LCM of 12, 15 and 20 is 60, so '
         'the number is 60 + 5 = 65, and 65 = 12 x 5 + 5 = 15 x 4 + 5 = 20 x 3 + 5.',
         'প্ৰতিটো ক্ষেত্ৰত 5 ভাগশেষ ৰখা সংখ্যা = হৰণকৰ্তাসমূহৰ ল.সা.গু. + 5। 12, 15 আৰু 20 ৰ ল.সা.গু. 60, গতিকে '
         'সংখ্যাটো 60 + 5 = 65।'),
    41: ('A number leaving remainder 3 in each case is the LCM of the divisors plus 3. The LCM of 6, 8 and 12 is 24, so '
         'the number is 24 + 3 = 27, and 27 = 6 x 4 + 3 = 8 x 3 + 3 = 12 x 2 + 3.',
         'প্ৰতিটো ক্ষেত্ৰত 3 ভাগশেষ ৰখা সংখ্যা = হৰণকৰ্তাসমূহৰ ল.সা.গু. + 3। 6, 8 আৰু 12 ৰ ল.সা.গু. 24, গতিকে '
         'সংখ্যাটো 24 + 3 = 27।'),
    42: ('A number leaving remainder 4 in each case is the LCM of the divisors plus 4. The LCM of 10, 15 and 20 is 60, '
         'so the number is 60 + 4 = 64, which leaves 4 when divided by each of the three.',
         'প্ৰতিটো ক্ষেত্ৰত 4 ভাগশেষ ৰখা সংখ্যা = হৰণকৰ্তাসমূহৰ ল.সা.গু. + 4। 10, 15 আৰু 20 ৰ ল.সা.গু. 60, গতিকে '
         'সংখ্যাটো 60 + 4 = 64।'),
    43: ('The bells toll together again after the LCM of the intervals. The LCM of 6, 8 and 12 is 24, because 6 = 2 x 3, '
         '8 = 2³ and 12 = 2² x 3, so 2³ x 3 = 24 minutes.',
         'ঘণ্টাবোৰ পুনৰ একেলগে বাজিব অন্তৰালসমূহৰ ল.সা.গু.ৰ পিছত। 6, 8 আৰু 12 ৰ ল.সা.গু. 24, কাৰণ 6 = 2 x 3, '
         '8 = 2³ আৰু 12 = 2² x 3, গতিকে 2³ x 3 = 24 মিনিট।'),
    44: ('The bells ring together after the LCM of 9, 12 and 15 minutes, which is 180 minutes. Since 180 minutes is 3 '
         'hours, they ring together again at 8 a.m. plus 3 hours, that is 11 a.m.',
         'ঘণ্টাবোৰ 9, 12 আৰু 15 মিনিটৰ ল.সা.গু. 180 মিনিটৰ পিছত একেলগে বাজে। 180 মিনিট = 3 ঘণ্টা, গতিকে পুৱা 8 '
         'বজাৰ পৰা 3 ঘণ্টা পিছত, অৰ্থাৎ 11 বজাত।'),
    45: ('The lamps blink together after the LCM of 4 and 6 seconds. Factorising, 4 = 2² and 6 = 2 x 3, so the LCM is 2² '
         'x 3 = 12 seconds, and the product 24 is twice that.',
         'লেম্প দুটা 4 আৰু 6 ছেকেণ্ডৰ ল.সা.গু.ৰ পিছত একেলগে জিলিকিব। 4 = 2² আৰু 6 = 2 x 3, গতিকে ল.সা.গু. = 2² '
         'x 3 = 12 ছেকেণ্ড।'),
    46: ('Two consecutive natural numbers such as 4 and 5 have no common factor except 1, so their HCF is always 1. Any '
         'common divisor would have to divide their difference, which is 1.',
         '4 আৰু 5 ৰ দৰে দুটা ক্ৰমিক স্বাভাৱিক সংখ্যাৰ 1 ৰ বাহিৰে সাধাৰণ উৎপাদক নাই, গতিকে গ.সা.গু. সদায় 1।'),
    47: ('Two co-prime numbers have no common factor except 1, so their LCM is simply their product: the LCM of 8 and 9 '
         'is 72, which is 8 x 9. That is why the LCM of co-primes is always their product.',
         'দুটা সহ-মৌলিক সংখ্যাৰ 1 ৰ বাহিৰে সাধাৰণ উৎপাদক নাই, গতিকে ল.সা.গু. তেওঁলোকৰ গুণফলেই: 8 আৰু 9 ৰ '
         'ল.সা.গু. 72 = 8 x 9।'),
    48: ('For fractions, the HCF is the HCF of the numerators over the LCM of the denominators: HCF(2, 4, 8) = 2 and '
         'LCM(3, 9, 15) = 45, so the HCF is 2/45.',
         'ভগ্নাংশৰ বাবে গ.সা.গু. = লৱসমূহৰ গ.সা.গু. / হৰসমূহৰ ল.সা.গু. = গ.সা.গু.(2, 4, 8) / ল.সা.গু.(3, 9, 15) '
         '= 2 / 45।'),
    49: ('For fractions, the LCM is the LCM of the numerators over the HCF of the denominators: LCM(2, 4) = 4 and '
         'HCF(3, 5) = 1, so the LCM is 4/1 = 4, a whole number, because the two denominators 3 and 5 are co-prime.',
         'ভগ্নাংশৰ বাবে ল.সা.গু. = লৱসমূহৰ ল.সা.গু. / হৰসমূহৰ গ.সা.গু. = ল.সা.গু.(2, 4) / গ.সা.গু.(3, 5) = 4 / 1 '
         '= 4।'),
    50: ('Write the decimals as fractions over the same denominator: 0.9 = 9/10 and 0.6 = 6/10, so the HCF is HCF(9, 6) '
         '/ 10 = 3/10 = 0.3. The HCF must be smaller than both numbers, which rules out 0.9 and 1.8.',
         'দশমিকবোৰ একেই হৰৰ ভগ্নাংশ কৰক: 0.9 = 9/10 আৰু 0.6 = 6/10, গতিকে গ.সা.গু. = গ.সা.গু.(9, 6) / 10 = '
         '3/10 = 0.3।'),
    51: ('The greatest number of students is the HCF of 48 and 60. Factorising, 48 = 2⁴ x 3 and 60 = 2² x 3 x 5, so the '
         'HCF is 2² x 3 = 12, and each student gets 4 pencils and 5 erasers.',
         'সৰ্বোচ্চ ছাত্ৰ সংখ্যা 48 আৰু 60 ৰ গ.সা.গু.। 48 = 2⁴ x 3 আৰু 60 = 2² x 3 x 5, গতিকে গ.সা.গু. = 12, '
         'আৰু প্ৰত্যেকে 4 টা পেঞ্চিল আৰু 5 টা ৰবৰ পায়।'),
    52: ('The least number of sweets is the LCM of 6, 8 and 9. Factorising, 6 = 2 x 3, 8 = 2³ and 9 = 3², so the LCM is '
         '2³ x 3² = 8 x 9 = 72.',
         'আটাইতকৈ কম মিঠাই = 6, 8 আৰু 9 ৰ ল.সা.গু.। 6 = 2 x 3, 8 = 2³ আৰু 9 = 3², গতিকে ল.সা.গু. = 2³ x 3² = '
         '72।'),
    53: ('The least number of oranges that can be arranged in groups of 8, 10 or 15 is the LCM of those numbers. 8 = '
         '2³, 10 = 2 x 5 and 15 = 3 x 5, so the LCM is 2³ x 3 x 5 = 120.',
         '8, 10 বা 15 ৰ দলত সজাব পৰা আটাইতকৈ কম কমলা = সেই সংখ্যাবোৰৰ ল.সা.গু.। 8 = 2³, 10 = 2 x 5 আৰু 15 = 3 '
         'x 5, গতিকে ল.সা.গু. = 2³ x 3 x 5 = 120।'),
    54: ('The maximum equal length is the HCF of 12, 16, 20 and 24. All four are even and divisible by 4, and 16 is not '
         'divisible by 8 while 20 is not either, so the HCF is 4 cm.',
         'সৰ্বোচ্চ সমান দীঘ = 12, 16, 20 আৰু 24 ৰ গ.সা.গু.। চাৰিওটা 4 ৰে বিভাজ্য, কিন্তু 16 আৰু 20 8 ৰে বিভাজ্য '
         'নহয়, গতিকে গ.সা.গু. = 4 চেমি।'),
    55: ('The capacity of the largest container is the HCF of 24, 36 and 48 litres. Factorising, 24 = 2³ x 3, 36 = 2² x '
         '3² and 48 = 2⁴ x 3, so the HCF is 2² x 3 = 12 litres.',
         'সৰ্বোচ্চ ধাৰণক্ষম পাত্ৰৰ ধাৰণক্ষমতা = 24, 36 আৰু 48 লিটাৰৰ গ.সা.গু.। 24 = 2³ x 3, 36 = 2² x 3² আৰু 48 '
         '= 2⁴ x 3, গতিকে গ.সা.গু. = 2² x 3 = 12 লিটাৰ।'),
}
