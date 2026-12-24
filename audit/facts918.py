"""Per-row facts for batch 918, the adre-grade-4 number system bank (58 rows).

Each entry carries the test the row turns on — a perfect square, a divisibility rule, a factor list, a place-value
calculation — worked out in both languages, so the key can be checked without a calculator.
"""

FACTS = {
    0: ('√2 is irrational because 2 is not a perfect square: no whole number times itself gives 2, and the decimal '
        '1.41421... never ends and never repeats. The other three choices are exact: 0.25 = 1/4, 3/4 and -5 are all '
        'rational.',
        '√2 অপৰিমেয়, কাৰণ 2 পূৰ্ণবৰ্গ নহয়: কোনো অখণ্ড সংখ্যা নিজেৰে পূৰণ কৰিলে 2 নহয়, আৰু দশমিক 1.41421... অন্ত '
        'নোহোৱাকৈ চলি থাকে।'),
    1: ('√7 is irrational because 7 is not a perfect square: the root lies between 2 and 3 and its decimal 2.64575... '
        'never ends or repeats. The choices 5/7 and 0.75 are fractions and √9 = 3 is exact, so all three are rational.',
        '√7 অপৰিমেয়, কাৰণ 7 পূৰ্ণবৰ্গ নহয়: মূলটো 2 আৰু 3 ৰ মাজত, আৰু দশমিক 2.64575... অন্ত নোহোৱাকৈ চলে। √9 = 3 '
        'শুদ্ধ, গতিকে পৰিমেয়।'),
    2: ('√16 is rational because 16 is a perfect square: 4 x 4 = 16, so √16 = 4, a whole number. The other three are '
        'irrational — √3 and √5 are roots of non-squares, and π = 3.14159... never ends or repeats.',
        '√16 পৰিমেয়, কাৰণ 16 পূৰ্ণবৰ্গ: 4 x 4 = 16, গতিকে √16 = 4, এটা অখণ্ড সংখ্যা। বাকী তিনিটা অপৰিমেয় — √3, '
        '√5 আৰু π।'),
    3: ('√11 is irrational because 11 is not a perfect square: the root lies between 3 and 4 and its decimal 3.31662... '
        'never ends or repeats. √25 = 5 and 2/3 are exact, and 0.333... is the repeating decimal of 1/3, so those are '
        'rational.',
        '√11 অপৰিমেয়, কাৰণ 11 পূৰ্ণবৰ্গ নহয়: মূলটো 3 আৰু 4 ৰ মাজত, দশমিক 3.31662... অন্ত নোহোৱাকৈ চলে। √25 = 5 '
        'আৰু 2/3 শুদ্ধ।'),
    4: ('The natural numbers are the counting numbers 1, 2, 3, 4, ... so the smallest of them is 1. Zero is a whole '
        'number but not a natural number, which is why 0 is not the answer here.',
        'স্বাভাৱিক সংখ্যা গণনাৰ সংখ্যা 1, 2, 3, 4, ... গতিকে আটাইতকৈ সৰু 1। শূন্য অখণ্ড সংখ্যা, কিন্তু স্বাভাৱিক '
        'সংখ্যা নহয়।'),
    5: ('The whole numbers are 0, 1, 2, 3, ... — the natural numbers together with zero — so the smallest whole number '
        'is 0. One is the smallest natural number, but zero comes before it in the whole numbers.',
        'অখণ্ড সংখ্যা 0, 1, 2, 3, ... — স্বাভাৱিক সংখ্যাৰ লগত শূন্য — গতিকে আটাইতকৈ সৰু অখণ্ড সংখ্যা 0।'),
    6: ('0 is not a natural number: the natural numbers begin at 1, and 0 was added later as a separate idea. That is '
        'why 0 belongs to the whole numbers but not to the counting numbers.',
        '0 স্বাভাৱিক সংখ্যা নহয়: স্বাভাৱিক সংখ্যা 1 ৰ পৰা আৰম্ভ হয়, আৰু 0 পিছত বেলেগ ধাৰণা হিচাপে যোগ হৈছে।'),
    7: ('Every natural number is also a whole number, because the whole numbers are the natural numbers together with '
        'zero. The reverse is not true: 0 is a whole number but not a natural number.',
        'প্ৰতিটো স্বাভাৱিক সংখ্যা অখণ্ড সংখ্যাও, কাৰণ অখণ্ড সংখ্যা = স্বাভাৱিক সংখ্যা + শূন্য। ওলোটাটো সঁচা নহয়: 0 '
        'অখণ্ড সংখ্যা, কিন্তু স্বাভাৱিক নহয়।'),
    8: ('17 is prime because its only factors are 1 and 17: no number from 2 to 4 divides it, since 17 is odd, its '
        'digit sum 8 is not a multiple of 3, and 5 does not divide it. A prime has exactly two factors.',
        '17 মৌলিক, কাৰণ ইয়াৰ উৎপাদক কেৱল 1 আৰু 17: 2 ৰ পৰা 4 লৈ কোনো সংখ্যাই ইয়াক হৰণ নকৰে, কাৰণ 17 অযুগ্ম, '
        'অংকসমষ্টি 8 3 ৰ গুণিতক নহয়।'),
    9: ('15 is composite because it has more than two factors: 1, 3, 5 and 15, since 3 x 5 = 15. A prime would have '
        'only 1 and itself, so 15 cannot be prime.',
        '15 যৌগিক, কাৰণ ইয়াৰ দুটাতকৈ বেছি উৎপাদক: 1, 3, 5 আৰু 15, কাৰণ 3 x 5 = 15। মৌলিকৰ উৎপাদক কেৱল 1 আৰু '
        'নিজে হয়।'),
    10: ('The primes between 1 and 20 are 2, 3, 5, 7, 11, 13, 17 and 19, which makes 8 of them. The numbers left out — '
         '1, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18 and 20 — are either 1 or composite.',
         '1 ৰ পৰা 20 ৰ মাজৰ মৌলিক: 2, 3, 5, 7, 11, 13, 17 আৰু 19, মুঠ 8 টা। বাদ পৰা সংখ্যাবোৰ 1 বা যৌগিক।'),
    11: ('The smallest prime number is 2: it has only the factors 1 and 2, and it is the only even prime. 1 is not '
         'prime because a prime needs two different factors, and 0 is not prime at all.',
         'আটাইতকৈ সৰু মৌলিক সংখ্যা 2: ইয়াৰ উৎপাদক কেৱল 1 আৰু 2, আৰু ই একমাত্ৰ যুগ্ম মৌলিক। 1 মৌলিক নহয়।'),
    12: ('The smallest composite number is 4, because 4 = 2 x 2 has the three factors 1, 2 and 4. The numbers 1, 2 and '
         '3 are not composite: 1 is neither, and 2 and 3 are prime.',
         'আটাইতকৈ সৰু যৌগিক সংখ্যা 4, কাৰণ 4 = 2 x 2 ৰ উৎপাদক 1, 2 আৰু 4। 1, 2 আৰু 3 যৌগিক নহয়।'),
    13: ('1 is neither prime nor composite: a prime has exactly two factors and a composite has more than two, while 1 '
         'has only one factor, itself. That is why 1 is kept in a class of its own.',
         '1 মৌলিকও নহয় যৌগিকও নহয়: মৌলিকৰ দুটা উৎপাদক, যৌগিকৰ দুটাতকৈ বেছি, কিন্তু 1 ৰ উৎপাদক কেৱল এটা — নিজেই।'),
    14: ('2 is the only even prime number: every other even number is divisible by 2 and has at least the factors 1, 2 '
         'and itself, so it is composite. That makes 2 the single even prime.',
         '2 একমাত্ৰ যুগ্ম মৌলিক: বাকী প্ৰতিটো যুগ্ম সংখ্যা 2 ৰে বিভাজ্য আৰু ইয়াৰ উৎপাদক 1, 2 আৰু নিজে, গতিকে '
         'যৌগিক।'),
    15: ('21 is odd because its last digit 1 is not 0, 2, 4, 6 or 8, so it is not divisible by 2. An odd number leaves '
         'remainder 1 when divided by 2, and 21 = 2 x 10 + 1.',
         '21 অযুগ্ম, কাৰণ ইয়াৰ শেষ অংক 1 — 0, 2, 4, 6 বা 8 নহয়, গতিকে 2 ৰে বিভাজ্য নহয়। 21 = 2 x 10 + 1।'),
    16: ('The sum of two odd numbers is always even: write them as 2a + 1 and 2b + 1, and their sum is 2a + 2b + 2 = '
         '2(a + b + 1), which is divisible by 2. For example 3 + 5 = 8 and 7 + 9 = 16.',
         'দুটা অযুগ্ম সংখ্যাৰ সমষ্টি সদায় যুগ্ম: 2a + 1 আৰু 2b + 1 ৰ যোগফল 2(a + b + 1), যি 2 ৰে বিভাজ্য। যেনে '
         '3 + 5 = 8, 7 + 9 = 16।'),
    17: ('The product of two numbers that are both divisible by 2 is always even: if the numbers are 2a and 2b, the '
         'product is 4ab, which is divisible by 2. For example 4 x 6 = 24 and 10 x 12 = 120.',
         '2 ৰে বিভাজ্য দুটা সংখ্যাৰ গুণফল সদায় যুগ্ম: সংখ্যা দুটা 2a আৰু 2b হ\'লে গুণফল 4ab, যি 2 ৰে বিভাজ্য। '
         'যেনে 4 x 6 = 24।'),
    18: ('From 1 to 20 the even numbers are 2, 4, 6, 8, 10, 12, 14, 16, 18 and 20, which is 10 of them. Half of the '
         'twenty numbers are even, because the numbers pair up as odd and even.',
         '1 ৰ পৰা 20 লৈ যুগ্ম সংখ্যা 2, 4, 6, 8, 10, 12, 14, 16, 18 আৰু 20, মুঠ 10 টা। কুৰিটাৰ আধা যুগ্ম।'),
    19: ('In 5724 the digit 7 stands in the hundreds place, so its place value is 7 x 100 = 700. The face value would '
         'be 7 itself; the place value depends on the position of the digit.',
         '5724 ত 7 শতক স্থানত আছে, গতিকে স্থানীয় মান = 7 x 100 = 700। অভিহিত মান হ\'লে 7।'),
    20: ('The face value of a digit is the digit itself, whatever its position, so the face value of 8 in 3846 is 8. '
         'Its place value would be 800, because 8 stands in the hundreds place.',
         'অংকৰ অভিহিত মান অংকটোৱেই, স্থান যিয়েই নহওক, গতিকে 3846 ত 8 ৰ অভিহিত মান 8। স্থানীয় মান হ\'লে 800।'),
    21: ('In 1532 the digit 5 stands in the hundreds place, so its place value is 5 x 100 = 500. The digit 1 is in the '
         'thousands place, 3 in the tens and 2 in the units.',
         '1532 ত 5 শতক স্থানত, গতিকে স্থানীয় মান = 5 x 100 = 500। 1 সহস্ৰ, 3 দহক আৰু 2 একক স্থানত।'),
    22: ('In 23456 the digit 3 stands in the thousands place, so its place value is 3 x 1000 = 3000. Reading from the '
         'right, 6 is units, 5 tens, 4 hundreds, 3 thousands and 2 ten-thousands.',
         '23456 ত 3 সহস্ৰ স্থানত, গতিকে স্থানীয় মান = 3 x 1000 = 3000। সোঁফালৰ পৰা 6 একক, 5 দহক, 4 শতক, 3 '
         'সহস্ৰ।'),
    23: ('368 is divisible by 2 because its last digit 8 is even, and 368 = 2 x 184. A number is divisible by 2 when '
         'its units digit is 0, 2, 4, 6 or 8.',
         '368 2 ৰে বিভাজ্য, কাৰণ শেষ অংক 8 যুগ্ম, আৰু 368 = 2 x 184। শেষ অংক 0, 2, 4, 6 বা 8 হ\'লে সংখ্যাটো 2 ৰে '
         'বিভাজ্য।'),
    24: ('234 is divisible by 3 because the sum of its digits is 2 + 3 + 4 = 9, which is a multiple of 3, and 234 = 3 x '
         '78. A number is divisible by 3 exactly when its digit sum is.',
         '234 3 ৰে বিভাজ্য, কাৰণ অংকসমষ্টি 2 + 3 + 4 = 9, যি 3 ৰ গুণিতক, আৰু 234 = 3 x 78।'),
    25: ('235 is divisible by 5 because its last digit is 5, and 235 = 5 x 47. A number is divisible by 5 when its '
         'units digit is 0 or 5, and by 10 only when it is 0.',
         '235 5 ৰে বিভাজ্য, কাৰণ শেষ অংক 5, আৰু 235 = 5 x 47। শেষ অংক 0 বা 5 হ\'লে সংখ্যাটো 5 ৰে বিভাজ্য।'),
    26: ('531 is divisible by 9 because the sum of its digits is 5 + 3 + 1 = 9, and 531 = 9 x 59. A number is '
         'divisible by 9 exactly when its digit sum is a multiple of 9.',
         '531 9 ৰে বিভাজ্য, কাৰণ অংকসমষ্টি 5 + 3 + 1 = 9, আৰু 531 = 9 x 59। অংকসমষ্টি 9 ৰ গুণিতক হ\'লে সংখ্যাটো '
         '9 ৰে বিভাজ্য।'),
    27: ('150 is divisible by 10 because its last digit is 0, and 150 = 10 x 15. A number ends in 0 exactly when it is '
         'divisible by 10, so 235 with its last digit 5 does not qualify.',
         '150 10 ৰে বিভাজ্য, কাৰণ শেষ অংক 0, আৰু 150 = 10 x 15। শেষ অংক 0 হ\'লে সংখ্যাটো 10 ৰে বিভাজ্য।'),
    28: ('144 is divisible by 4 because its last two digits form 44, which is divisible by 4, and 144 = 4 x 36. A '
         'number is divisible by 4 when the number formed by its last two digits is.',
         '144 4 ৰে বিভাজ্য, কাৰণ শেষৰ দুটা অংক 44, যি 4 ৰে বিভাজ্য, আৰু 144 = 4 x 36।'),
    29: ('The factors of 12 are 1, 2, 3, 4, 6 and 12, which is six factors. They come in pairs, 1 x 12, 2 x 6 and 3 x '
         '4, so the count is even because 12 is not a perfect square.',
         '12 ৰ উৎপাদক 1, 2, 3, 4, 6 আৰু 12, মুঠ ছটা। ইহঁত যোৰকৈ আহে: 1 x 12, 2 x 6, 3 x 4।'),
    30: ('The factors of 24 are 1, 2, 3, 4, 6, 8, 12 and 24, which is eight factors. In pairs they are 1 x 24, 2 x 12, '
         '3 x 8 and 4 x 6, four pairs in all.',
         '24 ৰ উৎপাদক 1, 2, 3, 4, 6, 8, 12 আৰু 24, মুঠ আঠটা। যোৰকৈ: 1 x 24, 2 x 12, 3 x 8, 4 x 6।'),
    31: ('The factors of 6 are 1, 2, 3 and 6, and their sum is 1 + 2 + 3 + 6 = 12. Note that a number which equals '
         'the sum of its proper factors, like 6 = 1 + 2 + 3, is called a perfect number.',
         '6 ৰ উৎপাদক 1, 2, 3 আৰু 6, যোগফল 1 + 2 + 3 + 6 = 12। নিজৰ সাঁচা উৎপাদকৰ যোগফলৰ সমান সংখ্যাক পূৰ্ণসংখ্যা '
         'বোলে, যেনে 6 = 1 + 2 + 3।'),
    32: ('9 is a factor of 36 because 36 / 9 = 4 exactly, and 9 x 4 = 36. The full factor list of 36 is 1, 2, 3, 4, 6, '
         '9, 12, 18 and 36.',
         '9, 36 ৰ উৎপাদক, কাৰণ 36 / 9 = 4 শুদ্ধ, আৰু 9 x 4 = 36। 36 ৰ উৎপাদক: 1, 2, 3, 4, 6, 9, 12, 18, 36।'),
    33: ('The sum of the first n natural numbers is n(n + 1)/2, so for n = 10 it is 10 x 11 / 2 = 55. Adding them '
         'directly, 1 + 2 + ... + 10, gives the same 55.',
         'প্ৰথম n স্বাভাৱিক সংখ্যাৰ যোগফল n(n + 1)/2, গতিকে n = 10 ৰ বাবে 10 x 11 / 2 = 55।'),
    34: ('The first five odd numbers are 1, 3, 5, 7 and 9, and their sum is 25. The sum of the first n odd numbers is '
         'always n², and here 5² = 25, which confirms the addition.',
         'প্ৰথম পাঁচটা অযুগ্ম সংখ্যা 1, 3, 5, 7 আৰু 9, যোগফল 25। প্ৰথম n অযুগ্ম সংখ্যাৰ যোগফল n², ইয়াত 5² = 25।'),
    35: ('The first five even numbers are 2, 4, 6, 8 and 10, and their sum is 30. The sum of the first n even numbers '
         'is n(n + 1), and here 5 x 6 = 30, which confirms the addition.',
         'প্ৰথম পাঁচটা যুগ্ম সংখ্যা 2, 4, 6, 8 আৰু 10, যোগফল 30। প্ৰথম n যুগ্ম সংখ্যাৰ যোগফল n(n + 1), ইয়াত '
         '5 x 6 = 30।'),
    36: ('The Roman numeral for 50 is L. The seven basic symbols are I = 1, V = 5, X = 10, L = 50, C = 100, D = 500 and '
         'M = 1000, so 50 needs the single letter L.',
         '50 ৰ ৰোমান অংক L। সাতটা মূল চিহ্ন: I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000।'),
    37: ('XIV represents 14: X is 10 and IV is 4, written as 5 minus 1 because the smaller symbol I comes before the '
         'larger V. So 10 + 4 = 14.',
         'XIV ৰ মান 14: X = 10 আৰু IV = 4, কাৰণ সৰু চিহ্ন I ডাঙৰ V ৰ আগত থাকিলে বিয়োগ হয়। গতিকে 10 + 4 = 14।'),
    38: ('The Roman numeral for 90 is XC: X is 10 and C is 100, and the smaller X placed before C means 100 - 10 = 90. '
         'Writing LXXXX would be the long and incorrect form.',
         '90 ৰ ৰোমান অংক XC: X = 10, C = 100, আৰু সৰু X ডাঙৰ C ৰ আগত থকাৰ অৰ্থ 100 - 10 = 90।'),
    39: ('The successor of a number is the number just after it, so the successor of 999 is 999 + 1 = 1000. Adding 1 '
         'carries through all three nines and gives a four-digit number.',
         'সংখ্যাৰ পৰৱৰ্তী সংখ্যা তাৰ পিছৰটো, গতিকে 999 ৰ পৰৱৰ্তী 999 + 1 = 1000।'),
    40: ('The predecessor of a number is the number just before it, so the predecessor of 1000 is 1000 - 1 = 999. The '
         'number 1000 is the smallest four-digit number, and 999 is the largest three-digit one.',
         'সংখ্যাৰ পূৰ্বৱৰ্তী সংখ্যা তাৰ আগৰটো, গতিকে 1000 ৰ পূৰ্বৱৰ্তী 1000 - 1 = 999।'),
    41: ('√144 = 12 because 12 x 12 = 144. A square root asks which number multiplied by itself gives the number '
         'inside, and 12 is that number here; 11 x 11 = 121 is too small and 13 x 13 = 169 is too large, so no other '
         'choice fits.',
         '√144 = 12, কাৰণ 12 x 12 = 144। বৰ্গমূল সোধে কোন সংখ্যা নিজেৰে পূৰণ কৰিলে ভিতৰৰ সংখ্যাটো হয়।'),
    42: ('√169 = 13 because 13 x 13 = 169. The root lies between 12 and 14, and testing 13 gives exactly 169, so the '
         'root is a whole number; 12 x 12 = 144 is too small and 14 x 14 = 196 is too large.',
         '√169 = 13, কাৰণ 13 x 13 = 169। মূলটো 12 আৰু 14 ৰ মাজত, আৰু 13 পৰীক্ষা কৰিলে 169 পোৱা যায়।'),
    43: ('The cube root of 27 is 3 because 3 x 3 x 3 = 27. A cube root asks which number used three times as a factor '
         'gives the number, and here that number is 3.',
         '27 ৰ ঘনমূল 3, কাৰণ 3 x 3 x 3 = 27। ঘনমূলে সোধে কোন সংখ্যা তিনিবাৰ উৎপাদক হিচাপে ল\'লে সংখ্যাটো হয়।'),
    44: ('√225 = 15 because 15 x 15 = 225. The root lies between 14 and 16, and 15 squared is exactly 225, so the '
         'answer is 15 and not 25.',
         '√225 = 15, কাৰণ 15 x 15 = 225। মূলটো 14 আৰু 16 ৰ মাজত, আৰু 15 ৰ বৰ্গ 225।'),
    45: ('Compare the fractions by giving them a common denominator of 20: 1/2 = 10/20, 4/5 = 16/20, 2/3 is about '
         '13.3/20 and 3/4 = 15/20. The largest numerator is 16, so 4/5 is the largest fraction.',
         'ভগ্নাংশবোৰক 20 ৰ সাধাৰণ হৰলৈ আনক: 1/2 = 10/20, 4/5 = 16/20, 3/4 = 15/20, 2/3 প্ৰায় 13.3/20। আটাইতকৈ '
         'ডাঙৰ লৱ 16, গতিকে 4/5 আটাইতকৈ ডাঙৰ।'),
    46: ('With the same numerator, the fraction with the largest denominator is the smallest: 1/5 is smaller than 1/4, '
         '1/3 and 1/2, because dividing one whole into five parts gives the smallest part. So 1/5 is the smallest.',
         'একে লৱ থকিলে আটাইতকৈ ডাঙৰ হৰৰ ভগ্নাংশ আটাইতকৈ সৰু: 1/5, 1/4, 1/3 আৰু 1/2 তকৈ সৰু। গতিকে 1/5 '
         'আটাইতকৈ সৰু।'),
    47: ('Compare the tenths place: 0.5 has five tenths, while 0.3, 0.25 and 0.15 have three, two and one tenth. The '
         'more tenths, the larger the decimal, so 0.5 is the largest.',
         'দশাংশ স্থান তুলনা কৰক: 0.5 ত পাঁচ দশাংশ, 0.3 ত তিনি, 0.25 ত দুই, 0.15 ত এক। যিমান বেছি দশাংশ সিমান '
         'ডাঙৰ, গতিকে 0.5 আটাইতকৈ ডাঙৰ।'),
    48: ('0.5 means five tenths, that is 5/10, and dividing the top and the bottom by 5 gives 1/2. A decimal with one '
         'place is always a fraction over 10, and 5/10 in its lowest terms is 1/2 because 5 and 10 share the factor 5.',
         '0.5 মানে পাঁচ দশাংশ, অৰ্থাৎ 5/10, আৰু ওপৰ-তল 5 ৰে হৰণ কৰিলে 1/2 পোৱা যায়।'),
    49: ('3/4 as a decimal is 3 ÷ 4 = 0.75, because four goes into three zero times with 30 tenths, and 4 x 7 = 28 '
         'leaves 2 tenths, that is 20 hundredths, and 4 x 5 = 20.',
         '3/4 ৰ দশমিক 3 ÷ 4 = 0.75, কাৰণ 4 য়ে 30 ত সাতবাৰ যায়, 4 x 7 = 28, বাকী 2, অৰ্থাৎ 20, আৰু 4 x 5 = 20।'),
    50: ('The absolute value of a number is its distance from zero, ignoring the sign, so |−7| = 7. Distance is never '
         'negative, which is why the answer is 7 and not −7.',
         'সংখ্যাৰ পৰম মান শূন্যৰ পৰা ইয়াৰ দূৰত্ব, চিহ্ন নগণি, গতিকে |−7| = 7। দূৰত্ব কেতিয়াও ঋণাত্মক নহয়।'),
    51: ('On the number line −3 lies to the right of −5, so −3 is the greater number. For negative numbers the one '
         'closer to zero is larger, so −3 > −5 even though 3 < 5.',
         'সংখ্যাৰেখাত −3, −5 ৰ সোঁফালে, গতিকে −3 ডাঙৰ। ঋণাত্মক সংখ্যাৰ ক্ষেত্ৰত শূন্যৰ ওচৰৰটো ডাঙৰ, গতিকে '
         '−3 > −5।'),
    52: ('The number of digits in 1000 is four: 1, 0, 0 and 0. A power of ten has one more digit than its exponent, so '
         '10³ = 1000 has 3 + 1 = 4 digits.',
         '1000 ত চাৰিটা অংক: 1, 0, 0, 0। দহৰ ঘাতৰ অংক সংখ্যা ঘাততকৈ এটা বেছি, গতিকে 10³ = 1000 ত 3 + 1 = 4 অংক।'),
    53: ('The smallest 3-digit number is 100, because 99 is the largest 2-digit number. A three-digit number needs a '
         'non-zero digit in the hundreds place, and the smallest such digit is 1.',
         'আটাইতকৈ সৰু তিনিঅংকৰ সংখ্যা 100, কাৰণ 99 আটাইতকৈ ডাঙৰ দুইঅংকৰ সংখ্যা। শতক স্থানত অশূন্য অংক লাগে, '
         'আৰু আটাইতকৈ সৰু এনে অংক 1।'),
    54: ('The largest 4-digit number is 9999, because the next number 10000 has five digits. Every place is filled with '
         'the largest digit 9, and 9999 + 1 = 10000 is the first five-digit number.',
         'আটাইতকৈ ডাঙৰ চাৰিঅংকৰ সংখ্যা 9999, কাৰণ পৰৱৰ্তী 10000 পাঁচঅংকৰ। প্ৰতিটো স্থানত আটাইতকৈ ডাঙৰ অংক 9।'),
    55: ('In 462 the digit 6 is in the tens place, so its place value is 60 and its face value is 6. The difference is '
         '60 - 6 = 54, which is the answer.',
         '462 ত 6 দহক স্থানত, গতিকে স্থানীয় মান 60 আৰু অভিহিত মান 6। পাৰ্থক্য 60 - 6 = 54।'),
    56: ('16 is a perfect square because 4 x 4 = 16, so its square root is a whole number. A perfect square is a '
         'number obtained by multiplying a whole number by itself.',
         '16 পূৰ্ণবৰ্গ, কাৰণ 4 x 4 = 16, গতিকে ইয়াৰ বৰ্গমূল অখণ্ড সংখ্যা। পূৰ্ণবৰ্গ মানে অখণ্ড সংখ্যাক নিজেৰে '
         'পূৰণ কৰি পোৱা সংখ্যা।'),
    57: ('27 is a perfect cube because 3 x 3 x 3 = 27, so its cube root is a whole number. A perfect cube is a number '
         'obtained by using a whole number three times as a factor.',
         '27 পূৰ্ণঘন, কাৰণ 3 x 3 x 3 = 27, গতিকে ইয়াৰ ঘনমূল অখণ্ড সংখ্যা। পূৰ্ণঘন মানে অখণ্ড সংখ্যাক তিনিবাৰ '
         'উৎপাদক হিচাপে লৈ পোৱা সংখ্যা।'),
}
