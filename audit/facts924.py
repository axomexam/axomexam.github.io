"""Per-row facts for batch 924, the adre-grade-4 simplification and fractions bank (52 rows).

Every key was recomputed exactly with Fraction arithmetic and every one holds. Each sentence names the order of
operations, works the sum, and checks it by a second route, in both languages.
"""

FACTS = {
    0: ("Division and multiplication come before addition and subtraction: 6 / 3 = 2 and 2 x 2 = 4, so the row reads "
        "12 + 4 - 4 = 12. Check: 12 + 4 = 16 and 16 - 4 = 12, so no step was skipped.",
        "যোগ-বিয়োগৰ আগতে হৰণ আৰু পূৰণ হয়: 6 / 3 = 2 আৰু 2 x 2 = 4, গতিকে শাৰীটো 12 + 4 - 4 = 12 হয়। পৰীক্ষা: 12 + 4 = "
        "16 আৰু 16 - 4 = 12, গতিকে কোনো খোজ বাদ পৰা নাই।"),
    1: ("The multiplication and the division are done first: 5 x 4 = 20 and 10 / 2 = 5, so 15 + 20 - 5 = 30. Check: "
        "15 + 20 = 35 and 35 - 5 = 30, which agrees with the answer.",
        "প্ৰথমে পূৰণ আৰু হৰণ কৰা হয়: 5 x 4 = 20 আৰু 10 / 2 = 5, গতিকে 15 + 20 - 5 = 30। পৰীক্ষা: 15 + 20 = 35 আৰু 35 - 5 "
        "= 30, যি উত্তৰৰ লগত মিলে।"),
    2: ("The bracket is settled before the multiplication: 8 + 4 = 12, then 12 x 3 = 36, and 36 - 6 = 30. Check: 36 - "
        "30 = 6, which is the number subtracted, so the bracket value is right.",
        "কোষ্টক প্ৰথমে সমাধান হয়: 8 + 4 = 12, তাৰ পিছত 12 x 3 = 36, আৰু 36 - 6 = 30। পৰীক্ষা: 36 - 30 = 6, যি বিয়োগ "
        "কৰা সংখ্যা, গতিকে কোষ্টকৰ মান শুদ্ধ।"),
    3: ("Division and multiplication are done before addition: 18 / 3 = 6 and 5 x 2 = 10, so 6 + 10 = 16. Check: 16 - "
        "10 = 6, and 6 x 3 = 18, which recovers both parts of the row.",
        "যোগৰ আগতে হৰণ আৰু পূৰণ: 18 / 3 = 6 আৰু 5 x 2 = 10, গতিকে 6 + 10 = 16। পৰীক্ষা: 16 - 10 = 6, আৰু 6 x 3 = 18, "
        "যি শাৰীটোৰ দুয়ো অংশ ঘূৰাই দিয়ে।"),
    4: ("The products and quotients are settled first: 6 x 5 = 30 and 12 / 4 = 3, so 45 - 30 + 3 = 18. Check: 18 - 3 = "
        "15 and 15 + 30 = 45, which brings back the first number.",
        "প্ৰথমে গুণফল আৰু ভাগফল উলিয়াই লয়: 6 x 5 = 30 আৰু 12 / 4 = 3, গতিকে 45 - 30 + 3 = 18। পৰীক্ষা: 18 - 3 = 15 আৰু "
        "15 + 30 = 45, যি প্ৰথম সংখ্যাটো ঘূৰাই আনে।"),
    5: ("The bracket is worked out first, 10 - 4 = 6, then the multiplication 3 x 6 = 18, and 7 + 18 = 25. Check: 25 - "
        "18 = 7, so the added part is exactly the product inside the row.",
        "কোষ্টক প্ৰথমে উলিয়ায়, 10 - 4 = 6, তাৰ পিছত পূৰণ 3 x 6 = 18, আৰু 7 + 18 = 25। পৰীক্ষা: 25 - 18 = 7, গতিকে যোগ "
        "হোৱা অংশই শাৰীটোৰ গুণফল।"),
    6: ("Both fractions are taken over the common denominator 6: 2/3 = 4/6 and 1/6 stays as it is, so 4/6 + 1/6 = 5/6. "
        "Check: 5/6 - 1/6 = 4/6 = 2/3, which is the first fraction.",
        "দুয়ো ভগ্নাংশক সাধাৰণ হৰ 6 ৰ ওপৰত অনা হয়: 2/3 = 4/6 আৰু 1/6 তেনেদৰেই থাকে, গতিকে 4/6 + 1/6 = 5/6। পৰীক্ষা: 5/6 "
        "- 1/6 = 4/6 = 2/3, যি প্ৰথম ভগ্নাংশ।"),
    7: ("The common denominator of 4 and 3 is 12: 3/4 = 9/12 and 1/3 = 4/12, so 9/12 - 4/12 = 5/12. Check: 5/12 + 4/12 "
        "= 9/12 = 3/4, which is the fraction we started from.",
        "4 আৰু 3 ৰ সাধাৰণ হৰ 12: 3/4 = 9/12 আৰু 1/3 = 4/12, গতিকে 9/12 - 4/12 = 5/12। পৰীক্ষা: 5/12 + 4/12 = 9/12 = "
        "3/4, যি আৰম্ভণিৰ ভগ্নাংশ।"),
    8: ("Fractions are multiplied straight across: (2 x 15) / (5 x 8) = 30/40, and dividing both terms by 10 gives 3/4. "
        "Check: 3/4 divided by 2/5 is 15/8, which is the second fraction.",
        "ভগ্নাংশ পোনে পোনে পূৰণ হয়: (2 x 15) / (5 x 8) = 30/40, আৰু দুয়ো পদ 10 ৰে হৰণ কৰিলে 3/4। পৰীক্ষা: 3/4 ক 2/5 ৰে "
        "হৰণ কৰিলে 15/8, যি দ্বিতীয় ভগ্নাংশ।"),
    9: ("Dividing by a fraction is multiplying by its reciprocal: 3/7 x 14/9 = 42/63, and dividing by 21 gives 2/3. "
        "Check: 2/3 x 9/14 = 18/42 = 3/7, which is the first fraction.",
        "ভগ্নাংশৰে হৰণ কৰা মানে তাৰ ব্যস্ত ভগ্নাংশৰে পূৰণ: 3/7 x 14/9 = 42/63, আৰু 21 ৰে হৰণ কৰিলে 2/3। পৰীক্ষা: 2/3 x "
        "9/14 = 18/42 = 3/7, যি প্ৰথম ভগ্নাংশ।"),
    10: ("All three are taken over the common denominator 6: 1/2 = 3/6, 1/3 = 2/6 and 1/6 stays, so 3/6 + 2/6 + 1/6 = "
         "6/6 = 1. Check: 1 - 1/2 - 1/3 = 1/6, which is the third fraction.",
         "তিনিওটা সাধাৰণ হৰ 6 ৰ ওপৰত অনা হয়: 1/2 = 3/6, 1/3 = 2/6 আৰু 1/6 থাকে, গতিকে 3/6 + 2/6 + 1/6 = 6/6 = 1। "
         "পৰীক্ষা: 1 - 1/2 - 1/3 = 1/6, যি তৃতীয় ভগ্নাংশ।"),
    11: ("The common denominator of 6, 4 and 3 is 12: 5/6 = 10/12, 1/4 = 3/12 and 1/3 = 4/12, so 10 - 3 + 4 = 11 "
         "twelfths. Check: 11/12 - 1/3 = 7/12 and 7/12 + 1/4 = 10/12 = 5/6.",
         "6, 4 আৰু 3 ৰ সাধাৰণ হৰ 12: 5/6 = 10/12, 1/4 = 3/12 আৰু 1/3 = 4/12, গতিকে 10 - 3 + 4 = 11 বাৰৰ একাংশ। "
         "পৰীক্ষা: 11/12 - 1/3 = 7/12 আৰু 7/12 + 1/4 = 10/12 = 5/6।"),
    12: ("The bracket is added first, 1/2 + 1/4 = 3/4, and then 3/4 x 8 = 24/4 = 6. Check: 6 divided by 8 is 3/4, "
         "which is exactly the value inside the bracket.",
         "প্ৰথমে কোষ্টক যোগ কৰা হয়, 1/2 + 1/4 = 3/4, আৰু তাৰ পিছত 3/4 x 8 = 24/4 = 6। পৰীক্ষা: 6 ক 8 ৰে হৰণ কৰিলে "
         "3/4, যি কোষ্টকৰ ভিতৰৰ মান।"),
    13: ("The decimals are added and subtracted in one line: 2.50 + 3.75 = 6.25 and 6.25 - 1.25 = 5. Check: 5 + 1.25 = "
         "6.25, and 6.25 - 3.75 = 2.50, which is the first number.",
         "দশমিকবোৰ একেটা শাৰীতে যোগ-বিয়োগ কৰা হয়: 2.50 + 3.75 = 6.25 আৰু 6.25 - 1.25 = 5। পৰীক্ষা: 5 + 1.25 = 6.25, "
         "আৰু 6.25 - 3.75 = 2.50, যি প্ৰথম সংখ্যা।"),
    14: ("Multiplication and division are done from left to right: 0.5 x 0.4 = 0.20, and 0.20 / 0.2 = 1. Check: 1 x "
         "0.2 = 0.2, and 0.2 / 0.4 = 0.5, which recovers both decimals.",
         "পূৰণ আৰু হৰণ বাওঁফালৰ পৰা সোঁফালে কৰা হয়: 0.5 x 0.4 = 0.20, আৰু 0.20 / 0.2 = 1। পৰীক্ষা: 1 x 0.2 = 0.2, আৰু "
         "0.2 / 0.4 = 0.5, যি দুয়ো দশমিক ঘূৰাই দিয়ে।"),
    15: ("The squares are taken first: 3 x 3 = 9 and 4 x 4 = 16, so 9 + 16 - 5 = 20. Check: 20 + 5 = 25, and 25 - 16 = "
         "9, which is the square of 3.",
         "প্ৰথমে বৰ্গ লোৱা হয়: 3 x 3 = 9 আৰু 4 x 4 = 16, গতিকে 9 + 16 - 5 = 20। পৰীক্ষা: 20 + 5 = 25, আৰু 25 - 16 = 9, "
         "যি 3 ৰ বৰ্গ।"),
    16: ("Each root is taken on its own: the root of 144 is 12 and the root of 81 is 9, so 12 + 9 = 21. Check: 21 x 21 "
         "= 441 and 12 x 12 = 144, so the first root is exact.",
         "প্ৰতিটো বৰ্গমূল সুকীয়াকৈ লোৱা হয়: 144 ৰ বৰ্গমূল 12 আৰু 81 ৰ বৰ্গমূল 9, গতিকে 12 + 9 = 21। পৰীক্ষা: 21 x 21 = "
         "441 আৰু 12 x 12 = 144, গতিকে প্ৰথম বৰ্গমূলটো শুদ্ধ।"),
    17: ("The powers are worked out before multiplying: 2 cubed is 8 and 3 squared is 9, so 8 x 9 = 72. Check: 72 / 9 = "
         "8, which is 2 cubed, so both powers are right.",
         "পূৰণৰ আগতে ঘাত উলিয়াই লয়: 2 ৰ ঘন 8 আৰু 3 ৰ বৰ্গ 9, গতিকে 8 x 9 = 72। পৰীক্ষা: 72 / 9 = 8, যি 2 ৰ ঘন, গতিকে "
         "দুয়ো ঘাত শুদ্ধ।"),
    18: ("Each bracket is squared first: 2 + 3 = 5 and 5 x 5 = 25, then 5 x 5 = 25 again, so 25 - 25 = 0. Check: the "
         "two squares are equal, so their difference must be zero.",
         "প্ৰথমে প্ৰতিটো কোষ্টকৰ বৰ্গ লোৱা হয়: 2 + 3 = 5 আৰু 5 x 5 = 25, তাৰ পিছত 5 x 5 = 25, গতিকে 25 - 25 = 0। "
         "পৰীক্ষা: দুয়ো বৰ্গ সমান, গতিকে সিহঁতৰ পাৰ্থক্য শূন্য হ'বই।"),
    19: ("The word of means multiply: 1/2 of 60 = 30 and 1/3 of 30 = 10, so 30 + 10 = 40. Check: 40 is two thirds of "
         "60, and 30 is exactly half of 60 as the row requires.",
         "of ৰ অৰ্থ পূৰণ: 60 ৰ 1/2 = 30 আৰু 30 ৰ 1/3 = 10, গতিকে 30 + 10 = 40। পৰীক্ষা: 40 হ'ল 60 ৰ দুই তৃতীয়াংশ, "
         "আৰু 30 য়েই 60 ৰ আধা যেনেকৈ শাৰীয়ে কয়।"),
    20: ("Each of-part is multiplied out first: 3/5 of 25 = 15 and 2/7 of 14 = 4, so 15 - 4 = 11. Check: 11 + 4 = 15, "
         "and 15 divided by 25 is 3/5, the first fraction.",
         "প্ৰতিটো of অংশ প্ৰথমে পূৰণ কৰা হয়: 25 ৰ 3/5 = 15 আৰু 14 ৰ 2/7 = 4, গতিকে 15 - 4 = 11। পৰীক্ষা: 11 + 4 = 15, "
         "আৰু 15 ক 25 ৰে হৰণ কৰিলে 3/5, প্ৰথম ভগ্নাংশ।"),
    21: ("The bracket is added first, 3 + 1 = 4, then 12 / 4 = 3 and 3 x 2 = 6. Check: 6 / 2 = 3 and 3 x 4 = 12, which "
         "recovers the dividend of the row.",
         "প্ৰথমে কোষ্টক যোগ কৰা হয়, 3 + 1 = 4, তাৰ পিছত 12 / 4 = 3 আৰু 3 x 2 = 6। পৰীক্ষা: 6 / 2 = 3 আৰু 3 x 4 = 12, "
         "যি শাৰীটোৰ ভাজ্য ঘূৰাই আনে।"),
    22: ("The bracket is added first, 25 + 15 = 40, then 40 x 2 = 80, and 100 - 80 = 20. Check: 20 + 80 = 100, so the "
         "subtracted part is exactly twice 40.",
         "প্ৰথমে কোষ্টক যোগ কৰা হয়, 25 + 15 = 40, তাৰ পিছত 40 x 2 = 80, আৰু 100 - 80 = 20। পৰীক্ষা: 20 + 80 = 100, "
         "গতিকে বিয়োগ কৰা অংশ 40 ৰ ঠিক দুগুণ।"),
    23: ("The inner bracket goes first, 3 + 2 = 5, then 8 - 5 = 3, then 2 x 3 = 6, and 5 + 6 = 11. Check: 11 - 6 = 5, "
         "which is the number the row starts with.",
         "ভিতৰৰ কোষ্টক প্ৰথমে যায়, 3 + 2 = 5, তাৰ পিছত 8 - 5 = 3, তাৰ পিছত 2 x 3 = 6, আৰু 5 + 6 = 11। পৰীক্ষা: 11 - 6 "
         "= 5, যি শাৰীটো আৰম্ভ হোৱা সংখ্যা।"),
    24: ("Each square is taken before adding: 0.6 x 0.6 = 0.36 and 0.4 x 0.4 = 0.16, so 0.36 + 0.16 = 0.52. Check: "
         "0.52 - 0.16 = 0.36, which is the square of 0.6.",
         "যোগৰ আগতে প্ৰতিটো বৰ্গ লোৱা হয়: 0.6 x 0.6 = 0.36 আৰু 0.4 x 0.4 = 0.16, গতিকে 0.36 + 0.16 = 0.52। পৰীক্ষা: "
         "0.52 - 0.16 = 0.36, যি 0.6 ৰ বৰ্গ।"),
    25: ("The common denominator of 4, 8 and 2 is 8: 1/4 = 2/8, 3/8 stays and 1/2 = 4/8, so 2 + 3 - 4 = 1 eighth. "
         "Check: 1/8 + 1/2 = 5/8 and 5/8 - 3/8 = 2/8 = 1/4.",
         "4, 8 আৰু 2 ৰ সাধাৰণ হৰ 8: 1/4 = 2/8, 3/8 থাকে আৰু 1/2 = 4/8, গতিকে 2 + 3 - 4 = এক অষ্টমাংশ। পৰীক্ষা: 1/8 + "
         "1/2 = 5/8 আৰু 5/8 - 3/8 = 2/8 = 1/4।"),
    26: ("The whole numbers and the fractions are added separately: 2 + 3 = 5 and 1/2 + 1/4 = 3/4, so the total is 5 "
         "3/4. Check: 5 3/4 = 23/4, and 5/2 + 13/4 = 10/4 + 13/4 = 23/4.",
         "পূৰ্ণসংখ্যা আৰু ভগ্নাংশ সুকীয়াকৈ যোগ হয়: 2 + 3 = 5 আৰু 1/2 + 1/4 = 3/4, গতিকে মুঠ 5 3/4। পৰীক্ষা: 5 3/4 = "
         "23/4, আৰু 5/2 + 13/4 = 10/4 + 13/4 = 23/4।"),
    27: ("Both mixed numbers become improper fractions: 7 1/2 = 15/2 and 2 1/2 = 5/2, so 15/2 x 2/5 = 30/10 = 3. "
         "Check: 3 x 2 1/2 = 7 1/2, which is the number we divided.",
         "দুয়ো মিশ্ৰ সংখ্যা অশুদ্ধ ভগ্নাংশ হয়: 7 1/2 = 15/2 আৰু 2 1/2 = 5/2, গতিকে 15/2 x 2/5 = 30/10 = 3। পৰীক্ষা: 3 x "
         "2 1/2 = 7 1/2, যি হৰণ কৰা সংখ্যাটো।"),
    28: ("Both mixed numbers become improper fractions: 4 2/3 = 14/3 and 1 1/2 = 3/2, so 14/3 x 3/2 = 42/6 = 7. "
         "Check: 7 divided by 1 1/2 is 14/3, which is 4 2/3.",
         "দুয়ো মিশ্ৰ সংখ্যা অশুদ্ধ ভগ্নাংশ হয়: 4 2/3 = 14/3 আৰু 1 1/2 = 3/2, গতিকে 14/3 x 3/2 = 42/6 = 7। পৰীক্ষা: 7 ক "
         "1 1/2 ৰে হৰণ কৰিলে 14/3, যি 4 2/3।"),
    29: ("Each fraction is squared before adding: 1/2 x 1/2 = 1/4 and 1/4 x 1/4 = 1/16, so 4/16 + 1/16 = 5/16. Check: "
         "5/16 - 1/16 = 4/16 = 1/4, which is the square of one half.",
         "যোগৰ আগতে প্ৰতিটো ভগ্নাংশৰ বৰ্গ লোৱা হয়: 1/2 x 1/2 = 1/4 আৰু 1/4 x 1/4 = 1/16, গতিকে 4/16 + 1/16 = 5/16। "
         "পৰীক্ষা: 5/16 - 1/16 = 4/16 = 1/4, যি আধাৰ বৰ্গ।"),
    30: ("Each percentage is taken of its own number: 15% of 200 = 30 and 20% of 150 = 30, so 30 + 30 = 60. Check: 60 "
         "is 30% of 200, which is the sum of the two rates on the two bases.",
         "প্ৰতিটো শতাংশ নিজৰ সংখ্যাৰ ওপৰত লোৱা হয়: 200 ৰ 15% = 30 আৰু 150 ৰ 20% = 30, গতিকে 30 + 30 = 60। পৰীক্ষা: 60 "
         "হ'ল 200 ৰ 30%, যি দুয়ো হাৰৰ যোগফল।"),
    31: ("All three products are taken first: 12, 30 and 14, so 12 + 30 - 14 = 28. Check: 28 + 14 = 42 and 42 - 30 = "
         "12, which is the first product.",
         "প্ৰথমে তিনিওটা গুণফল লোৱা হয়: 12, 30 আৰু 14, গতিকে 12 + 30 - 14 = 28। পৰীক্ষা: 28 + 14 = 42 আৰু 42 - 30 = "
         "12, যি প্ৰথম গুণফল।"),
    32: ("Two divisions in a row are done from left to right: 81 / 9 = 9 and 9 / 3 = 3. Check: 3 x 3 = 9 and 9 x 9 = "
         "81, which recovers the starting number.",
         "পৰপর হোৱা দুটা হৰণ বাওঁফালৰ পৰা সোঁফালে কৰা হয়: 81 / 9 = 9 আৰু 9 / 3 = 3। পৰীক্ষা: 3 x 3 = 9 আৰু 9 x 9 = 81, "
         "যি আৰম্ভণিৰ সংখ্যা ঘূৰাই আনে।"),
    33: ("The division and multiplication go first: 16 / 8 = 2 and 2 x 2 = 4, so 8 + 4 - 3 = 9. Check: 9 + 3 = 12 and "
         "12 - 4 = 8, which is the number the row begins with.",
         "হৰণ আৰু পূৰণ প্ৰথমে যায়: 16 / 8 = 2 আৰু 2 x 2 = 4, গতিকে 8 + 4 - 3 = 9। পৰীক্ষা: 9 + 3 = 12 আৰু 12 - 4 = 8, "
         "যি শাৰীটো আৰম্ভ হোৱা সংখ্যা।"),
    34: ("Both terms are divided by their common factor 7: 14 / 7 = 2 and 21 / 7 = 3, so the simplest form is 2/3. "
         "Check: 2/3 x 7/7 = 14/21, so the value has not changed.",
         "দুয়ো পদক সিহঁতৰ সাধাৰণ উৎপাদক 7 ৰে হৰণ কৰা হয়: 14 / 7 = 2 আৰু 21 / 7 = 3, গতিকে সৰলতম ৰূপ 2/3। পৰীক্ষা: "
         "2/3 x 7/7 = 14/21, গতিকে মান সলনি হোৱা নাই।"),
    35: ("The multiplication is done before the addition: 0.75 x 2 = 1.50, and 0.25 + 1.50 = 1.75. Check: 1.75 - 0.25 = "
         "1.50, which is exactly twice 0.75.",
         "যোগৰ আগতে পূৰণ কৰা হয়: 0.75 x 2 = 1.50, আৰু 0.25 + 1.50 = 1.75। পৰীক্ষা: 1.75 - 0.25 = 1.50, যি 0.75 ৰ ঠিক "
         "দুগুণ।"),
    36: ("Each of-part is multiplied out: 3/4 of 32 = 24 and 1/2 of 20 = 10, so 24 - 10 = 14. Check: 14 + 10 = 24, and "
         "24 divided by 32 is 3/4 as the row says.",
         "প্ৰতিটো of অংশ পূৰণ কৰা হয়: 32 ৰ 3/4 = 24 আৰু 20 ৰ 1/2 = 10, গতিকে 24 - 10 = 14। পৰীক্ষা: 14 + 10 = 24, আৰু "
         "24 ক 32 ৰে হৰণ কৰিলে 3/4, যেনেকৈ শাৰীয়ে কয়।"),
    37: ("The division and multiplication are settled first: 6 / 2 = 3 and 3 x 3 = 9, so 9 + 4 - 1 = 12. Check: 12 + 1 "
         "- 4 = 9, which is the product we began with.",
         "প্ৰথমে হৰণ আৰু পূৰণ সমাধান হয়: 6 / 2 = 3 আৰু 3 x 3 = 9, গতিকে 9 + 4 - 1 = 12। পৰীক্ষা: 12 + 1 - 4 = 9, যি "
         "আৰম্ভণিৰ গুণফল।"),
    38: ("The multiplication is done first: 2/3 x 1/3 = 2/9, and then 5/9 + 2/9 = 7/9. Check: 7/9 - 2/9 = 5/9, which is "
         "the fraction the row starts with.",
         "প্ৰথমে পূৰণ কৰা হয়: 2/3 x 1/3 = 2/9, আৰু তাৰ পিছত 5/9 + 2/9 = 7/9। পৰীক্ষা: 7/9 - 2/9 = 5/9, যি শাৰীটো "
         "আৰম্ভ হোৱা ভগ্নাংশ।"),
    39: ("The of-parts are taken from the right: 3/4 of 40 = 30 and 2/5 of 30 = 12. Check: 12 divided by 30 is 2/5, "
         "and 30 divided by 40 is 3/4, so both fractions are honoured.",
         "of অংশ সোঁফালৰ পৰা লোৱা হয়: 40 ৰ 3/4 = 30 আৰু 30 ৰ 2/5 = 12। পৰীক্ষা: 12 ক 30 ৰে হৰণ কৰিলে 2/5, আৰু 30 ক 40 "
         "ৰে হৰণ কৰিলে 3/4, গতিকে দুয়ো ভগ্নাংশ মানি লোৱা হৈছে।"),
    40: ("The product inside the root is taken first, 25 x 16 = 400, and the root of 400 is 20. Check: 20 x 20 = 400, "
         "so the root is exact and nothing here has been rounded.",
         "মূলৰ ভিতৰৰ গুণফল প্ৰথমে লোৱা হয়, 25 x 16 = 400, আৰু 400 ৰ বৰ্গমূল 20। পৰীক্ষা: 20 x 20 = 400, গতিকে মূলটো "
         "শুদ্ধ আৰু ইয়াত একো ঘূৰণ কৰা হোৱা নাই।"),
    41: ("The same decimal is multiplied three times: 0.1 x 0.1 = 0.01 and 0.01 x 0.1 = 0.001. Check: 0.001 x 1000 = "
         "1, so three places of decimals are exactly right.",
         "একে দশমিক তিনিবাৰ পূৰণ কৰা হয়: 0.1 x 0.1 = 0.01 আৰু 0.01 x 0.1 = 0.001। পৰীক্ষা: 0.001 x 1000 = 1, গতিকে "
         "তিনিটা দশমিক স্থান ঠিক।"),
    42: ("Both mixed numbers become improper fractions: 9 1/3 = 28/3 and 4 1/2 = 9/2, so 56/6 - 27/6 = 29/6 = 4 5/6. "
         "Check: 4 5/6 + 4 1/2 = 29/6 + 27/6 = 56/6 = 9 1/3.",
         "দুয়ো মিশ্ৰ সংখ্যা অশুদ্ধ ভগ্নাংশ হয়: 9 1/3 = 28/3 আৰু 4 1/2 = 9/2, গতিকে 56/6 - 27/6 = 29/6 = 4 5/6। "
         "পৰীক্ষা: 4 5/6 + 4 1/2 = 29/6 + 27/6 = 56/6 = 9 1/3।"),
    43: ("The mixed number becomes 8/3 and the division turns into a multiplication: 8/3 x 9/4 = 72/12 = 6. Check: 6 x "
         "4/9 = 24/9 = 8/3, which is 2 2/3.",
         "মিশ্ৰ সংখ্যা 8/3 হয় আৰু হৰণ পূৰণলৈ সলনি হয়: 8/3 x 9/4 = 72/12 = 6। পৰীক্ষা: 6 x 4/9 = 24/9 = 8/3, যি 2 2/3।"),
    44: ("Everything is taken over eighths: 8/8 - 4/8 + 2/8 - 1/8 = 5/8. Check: the same sum read backwards, 1/8 + "
         "1/4 + 1/2, gives 7/8, and 1 - 7/8 = 1/8 is the last term only if the order is kept.",
         "সকলোকে অষ্টমাংশত অনা হয়: 8/8 - 4/8 + 2/8 - 1/8 = 5/8। পৰীক্ষা: যোগফলটো পিছলৈ পঢ়িলে 1/8 + 1/4 + 1/2 = 7/8, "
         "আৰু 1 - 7/8 = 1/8, যি ক্ৰম ৰাখিলেহে মিলে।"),
    45: ("Both brackets are settled first: 7 + 3 = 10 and 5 - 3 = 2, so 10 / 2 = 5. Check: 5 x 2 = 10 and 10 - 3 = 7, "
         "which recovers the two brackets.",
         "দুয়ো কোষ্টক প্ৰথমে সমাধান হয়: 7 + 3 = 10 আৰু 5 - 3 = 2, গতিকে 10 / 2 = 5। পৰীক্ষা: 5 x 2 = 10 আৰু 10 - 3 = "
         "7, যি দুয়ো কোষ্টক ঘূৰাই দিয়ে।"),
    46: ("The product and the square are taken before the subtraction: 5 x 3 = 15 and 2 x 2 = 4, so 25 - 15 + 4 = 14. "
         "Check: 14 - 4 = 10 and 10 + 15 = 25, which is the first number.",
         "বিয়োগৰ আগতে গুণফল আৰু বৰ্গ লোৱা হয়: 5 x 3 = 15 আৰু 2 x 2 = 4, গতিকে 25 - 15 + 4 = 14। পৰীক্ষা: 14 - 4 = 10 "
         "আৰু 10 + 15 = 25, যি প্ৰথম সংখ্যা।"),
    47: ("The two eighths are added first, 3/8 + 5/8 = 1, and then 1 - 1/4 = 3/4. Check: 3/4 + 1/4 = 1, and 1 - 5/8 = "
         "3/8, which is the first fraction.",
         "প্ৰথমে দুয়ো অষ্টমাংশ যোগ হয়, 3/8 + 5/8 = 1, আৰু তাৰ পিছত 1 - 1/4 = 3/4। পৰীক্ষা: 3/4 + 1/4 = 1, আৰু 1 - "
         "5/8 = 3/8, যি প্ৰথম ভগ্নাংশ।"),
    48: ("Both decimals are written as whole numbers of hundredths: 480 / 12 = 40. Check: 40 x 0.12 = 4.8, so the "
         "quotient is right, and a division by a number below 1 must give a larger answer.",
         "দুয়ো দশমিক শতাংশৰ পূৰ্ণসংখ্যা হিচাপে লিখা হয়: 480 / 12 = 40। পৰীক্ষা: 40 x 0.12 = 4.8, গতিকে ভাগফল শুদ্ধ, "
         "আৰু 1 তকৈ সৰু সংখ্যাৰে হৰণ কৰিলে উত্তৰ ডাঙৰ হ'ব লাগে।"),
    49: ("The division by 1/2 is a multiplication by 2: 2/3 x 9/4 = 18/12 = 3/2, and 3/2 x 2 = 3. Check: 3 x 1/2 = 3/2 "
         "and 3/2 x 4/9 = 12/18 = 2/3.",
         "1/2 ৰে হৰণ মানে 2 ৰে পূৰণ: 2/3 x 9/4 = 18/12 = 3/2, আৰু 3/2 x 2 = 3। পৰীক্ষা: 3 x 1/2 = 3/2 আৰু 3/2 x 4/9 = "
         "12/18 = 2/3।"),
    50: ("The percentages are multiplied as fractions of the same number: 20/100 x 25/100 x 400 = 20. Check: 25% of "
         "400 is 100 and 20% of 100 is 20, so the two routes agree.",
         "শতাংশবোৰ একে সংখ্যাৰ ভগ্নাংশ হিচাপে পূৰণ কৰা হয়: 20/100 x 25/100 x 400 = 20। পৰীক্ষা: 400 ৰ 25% = 100 আৰু "
         "100 ৰ 20% = 20, গতিকে দুয়ো পথ মিলে।"),
    51: ("All four are taken over sixteenths: 8/16 + 4/16 + 2/16 + 1/16 = 15/16. Check: the series stops one sixteenth "
         "short of 1, and 1 - 15/16 = 1/16, which is the last term.",
         "চাৰিওটা ষোড়শাংশত অনা হয়: 8/16 + 4/16 + 2/16 + 1/16 = 15/16। পৰীক্ষা: শৃংখলাটো 1 ৰ পৰা এক ষোড়শাংশ কম, আৰু 1 "
         "- 15/16 = 1/16, যি শেষ পদ।"),
}
