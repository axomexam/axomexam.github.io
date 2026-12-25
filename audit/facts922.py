"""Per-row facts for batch 922, the adre-grade-4 ratio-and-proportion bank (52 rows).

Every key was recomputed and every one holds. The sentences give the rule, the substitution and a check, in both
languages: a proportion is solved by equal cross products, a joined ratio by matching the middle term, and a share by
the number of parts.
"""

FACTS = {
    0: ("The two ratios are joined through b: a : c = (2 x 4) : (3 x 5) = 8 : 15. Check: b is 3 in the first ratio and "
        "4 in the second, so with b = 12 the values are a = 8 and c = 15.",
        "দুয়ো অনুপাত b ৰ মাজেৰে যোৰা লগে: a : c = (2 x 4) : (3 x 5) = 8 : 15। পৰীক্ষা: প্ৰথম অনুপাতত b = 3 আৰু "
        "দ্বিতীয়ত b = 4, গতিকে b = 12 ধৰিলে a = 8 আৰু c = 15।"),
    1: ("Join the ratios through y: x : z = (3 x 10) : (5 x 7) = 30 : 35, which reduces to 6 : 7. Check: with y = 10 "
        "the values are x = 6 and z = 7, and 6 : 10 = 3 : 5 while 10 : 7 stands as given.",
        "y ৰ মাজেৰে যোৰা লগাওক: x : z = (3 x 10) : (5 x 7) = 30 : 35, যি 6 : 7 হয়। পৰীক্ষা: y = 10 ধৰিলে x = 6 আৰু "
        "z = 7, আৰু 6 : 10 = 3 : 5, 10 : 7 অটুট থাকে।"),
    2: ("The middle term b is 3 in both ratios, so it already matches and the three terms can be written straight "
        "down: a : b : c = 2 : 3 : 4. Check: a : b = 2 : 3 and b : c = 3 : 4, the two ratios given.",
        "দুয়ো অনুপাতত মাজৰ পদ b = 3, গতিকে সি আগতেৱেই মিলি আছে আৰু তিনি পদ পোনে পোনে লিখিব পাৰি: a : b : c = 2 : 3 : "
        "4। পৰীক্ষা: a : b = 2 : 3 আৰু b : c = 3 : 4, যি দুয়ো দিয়া অনুপাত।"),
    3: ("There are 2 + 3 = 5 parts and B takes 3 of them, so B gets 3/5 x 1200 = 720 rupees. Check: A gets 480, and 480 "
        "+ 720 = 1200 with 480 : 720 = 2 : 3.",
        "মুঠ 2 + 3 = 5 ভাগ, আৰু B য়ে 3 ভাগ লয়, গতিকে B ৰ অংশ = 3/5 x 1200 = 720 টকা। পৰীক্ষা: A য়ে 480 পায়, আৰু "
        "480 + 720 = 1200, লগতে 480 : 720 = 2 : 3।"),
    4: ("There are 3 + 4 = 7 parts and the smaller share is 3 of them: 3/7 x 560 = 240 rupees. Check: the larger share "
        "is 320, and 240 + 320 = 560 with 240 : 320 = 3 : 4.",
        "মুঠ 3 + 4 = 7 ভাগ, সৰু অংশ 3 ভাগ: 3/7 x 560 = 240 টকা। পৰীক্ষা: ডাঙৰ অংশ 320, আৰু 240 + 320 = 560, লগতে "
        "240 : 320 = 3 : 4।"),
    5: ("In a proportion the product of the means equals the product of the extremes: 4 x 14 = 8x, so x = 56/8 = 7. "
        "Check: 4 : 7 and 8 : 14 both equal 4/7, so the proportion holds.",
        "অনুপাতত মধ্যপদৰ গুণফল প্ৰান্তপদৰ গুণফলৰ সমান: 4 x 14 = 8x, গতিকে x = 56/8 = 7। পৰীক্ষা: 4 : 7 আৰু 8 : 14 "
        "দুয়োৰে মান 4/7, গতিকে সমানুপাত মিলে।"),
    6: ("The fourth proportional x to 3, 6 and 9 satisfies 3 : 6 = 9 : x, so 3x = 54 and x = 18. Check: 6 x 9 = 3 x 18 "
        "= 54, which is the cross-product rule.",
        "3, 6, 9 ৰ চতুৰ্থ সমানুপাতিক x ৰ বাবে 3 : 6 = 9 : x, গতিকে 3x = 54 আৰু x = 18। পৰীক্ষা: 6 x 9 = 3 x 18 = "
        "54, যি ক্ৰছ-গুণফলৰ নিয়ম।"),
    7: ("The third proportional x to 4 and 12 satisfies 4 : 12 = 12 : x, so 4x = 144 and x = 36. Check: 12 x 12 = 4 x "
        "36 = 144, so the repeated middle term is the mean proportional.",
        "4 আৰু 12 ৰ তৃতীয় সমানুপাতিক x ৰ বাবে 4 : 12 = 12 : x, গতিকে 4x = 144 আৰু x = 36। পৰীক্ষা: 12 x 12 = 4 x "
        "36 = 144, গতিকে পুনৰোৱা মাজৰ পদটোৱেই মধ্যম সমানুপাতিক।"),
    8: ("The mean proportional between 4 and 25 is the square root of their product: the root of 4 x 25 = 100 is 10. "
        "Check: 4 : 10 = 10 : 25, since both sides equal 0.4.",
        "4 আৰু 25 ৰ মধ্যম সমানুপাতিক তেওঁলোকৰ গুণফলৰ বৰ্গমূল: 4 x 25 = 100 ৰ বৰ্গমূল 10। পৰীক্ষা: 4 : 10 = 10 : "
        "25, কাৰণ দুয়োফালে 0.4।"),
    9: ("A duplicate ratio squares both terms: 3 x 3 : 5 x 5 = 9 : 25. Check: 9 : 25 is the product of 3 : 5 with "
        "itself, and 9/25 = (3/5) x (3/5).",
        "দ্বিগুণ অনুপাতত দুয়ো পদৰ বৰ্গ লোৱা হয়: 3 x 3 : 5 x 5 = 9 : 25। পৰীক্ষা: 9 : 25, 3 : 5 ক নিজৰ লগত পূৰণ "
        "কৰা ফল, আৰু 9/25 = (3/5) x (3/5)।"),
    10: ("A sub-duplicate ratio takes the square root of both terms: the root of 16 : 25 is 4 : 5. Check: 4 x 4 : 5 x "
         "5 = 16 : 25, which is the ratio we started from.",
         "উপ-দ্বিগুণ অনুপাতত দুয়ো পদৰ বৰ্গমূল লোৱা হয়: 16 : 25 ৰ বৰ্গমূল 4 : 5। পৰীক্ষা: 4 x 4 : 5 x 5 = 16 : 25, "
         "যি আৰম্ভণিৰ অনুপাত।"),
    11: ("A compound ratio multiplies the matching terms: (2 x 4) : (3 x 5) = 8 : 15. Check: 8/15 = (2/3) x (4/5), so "
         "the result comes from multiplying the two ratios.",
         "সংযুক্ত অনুপাতত সংশ্লিষ্ট পদবোৰ পূৰণ হয়: (2 x 4) : (3 x 5) = 8 : 15। পৰীক্ষা: 8/15 = (2/3) x (4/5), গতিকে "
         "উত্তৰটো দুয়ো অনুপাতৰ গুণফল।"),
    12: ("The parts are 3 + 5 = 8, so one part is 64/8 = 8 and the smaller number is 3 x 8 = 24. Check: the larger is "
         "40, and 24 + 40 = 64 with 24 : 40 = 3 : 5.",
         "ভাগ 3 + 5 = 8, গতিকে এভাগ = 64/8 = 8 আৰু সৰু সংখ্যা = 3 x 8 = 24। পৰীক্ষা: ডাঙৰ 40, আৰু 24 + 40 = 64, "
         "লগতে 24 : 40 = 3 : 5।"),
    13: ("The difference of the parts is 7 - 4 = 3, and that equals 27, so one part is 9. The larger number is 7 x 9 = "
         "63. Check: the smaller is 36, and 63 - 36 = 27 with 36 : 63 = 4 : 7.",
         "ভাগৰ পাৰ্থক্য 7 - 4 = 3, যি 27 ৰ সমান, গতিকে এভাগ = 9। ডাঙৰ সংখ্যা = 7 x 9 = 63। পৰীক্ষা: সৰু 36, আৰু 63 "
         "- 36 = 27, লগতে 36 : 63 = 4 : 7।"),
    14: ("From a : b = 5 : 8 the value of b is 8/5 of a, so b = (8/5) x 25 = 40. Check: 25 : 40 reduces to 5 : 8, "
         "which is the ratio given.",
         "a : b = 5 : 8 ৰ পৰা b = (8/5) x a, গতিকে b = (8/5) x 25 = 40। পৰীক্ষা: 25 : 40 = 5 : 8, যি দিয়া অনুপাত।"),
    15: ("There are 2 + 3 + 4 = 9 parts and C takes 4 of them: 4/9 x 900 = 400 rupees. Check: A gets 200 and B 300, and "
         "200 + 300 + 400 = 900 with the ratio 2 : 3 : 4.",
         "মুঠ 2 + 3 + 4 = 9 ভাগ, C য়ে 4 ভাগ লয়: 4/9 x 900 = 400 টকা। পৰীক্ষা: A য়ে 200 আৰু B য়ে 300 পায়, আৰু 200 "
         "+ 300 + 400 = 900, অনুপাত 2 : 3 : 4।"),
    16: ("The ratio 5 : 4 makes the girls 4/5 of the boys, so girls = (4/5) x 60 = 48. Check: 60 : 48 reduces to 5 : "
         "4, which is the ratio given.",
         "5 : 4 অনুপাতত ছোৱালী লৰাৰ 4/5, গতিকে ছোৱালী = (4/5) x 60 = 48। পৰীক্ষা: 60 : 48 = 5 : 4, যি দিয়া অনুপাত।"),
    17: ("In 15 : 25 = 3 : x the cross products are equal: 15x = 25 x 3 = 75, so x = 5. Check: 15 : 25 = 3 : 5, since "
         "both sides reduce by the factor 5.",
         "15 : 25 = 3 : x ত ক্ৰছ-গুণফল সমান: 15x = 25 x 3 = 75, গতিকে x = 5। পৰীক্ষা: 15 : 25 = 3 : 5, কাৰণ দুয়ো "
         "5 ৰে হৰণ হয়।"),
    18: ("In x : 12 = 5 : 6 the cross products give 6x = 60, so x = 10. Check: 10 : 12 reduces to 5 : 6, which is the "
         "ratio given.",
         "x : 12 = 5 : 6 ত ক্ৰছ-গুণফলৰ পৰা 6x = 60, গতিকে x = 10। পৰীক্ষা: 10 : 12 = 5 : 6, যি দিয়া অনুপাত।"),
    19: ("The age of A is 3/4 of the age of B, so A = (3/4) x 20 = 15 years. Check: 15 : 20 reduces to 3 : 4, which is "
         "the ratio given.",
         "A ৰ বয়স B ৰ 3/4, গতিকে A = (3/4) x 20 = 15 বছৰ। পৰীক্ষা: 15 : 20 = 3 : 4, যি দিয়া অনুপাত।"),
    20: ("The parts are 7 + 9 = 16, so one part is 160/16 = 10 and the larger number is 9 x 10 = 90. Check: the "
         "smaller is 70, and 70 + 90 = 160 with 70 : 90 = 7 : 9.",
         "ভাগ 7 + 9 = 16, গতিকে এভাগ = 160/16 = 10 আৰু ডাঙৰ সংখ্যা = 9 x 10 = 90। পৰীক্ষা: সৰু 70, আৰু 70 + 90 = "
         "160, লগতে 70 : 90 = 7 : 9।"),
    21: ("Both terms are divided by their common factor 15: 45/15 = 3 and 60/15 = 4, so 45 : 60 = 3 : 4. Check: 3 x 15 "
         "= 45 and 4 x 15 = 60.",
         "দুয়ো পদক সিহঁতৰ সাধাৰণ উৎপাদক 15 ৰে হৰণ কৰক: 45/15 = 3 আৰু 60/15 = 4, গতিকে 45 : 60 = 3 : 4। পৰীক্ষা: 3 "
         "x 15 = 45 আৰু 4 x 15 = 60।"),
    22: ("Multiplying both terms by 10 clears the decimals: 1.5 : 2.5 = 15 : 25, and dividing by 5 gives 3 : 5. Check: "
         "3/5 = 0.6 and 1.5/2.5 = 0.6, so the two are the same ratio.",
         "দুয়ো পদক 10 ৰে পূৰণ কৰিলে দশমিক আঁতৰে: 1.5 : 2.5 = 15 : 25, আৰু 5 ৰে হৰণ কৰিলে 3 : 5। পৰীক্ষা: 3/5 = 0.6 "
         "আৰু 1.5/2.5 = 0.6, গতিকে দুয়ো একেই অনুপাত।"),
    23: ("The second quantity is 7/5 of the first, so it is (7/5) x 45 = 63. Check: 45 : 63 reduces to 5 : 7, which is "
         "the ratio given.",
         "দ্বিতীয় ৰাশি প্ৰথমৰ 7/5, গতিকে (7/5) x 45 = 63। পৰীক্ষা: 45 : 63 = 5 : 7, যি দিয়া অনুপাত।"),
    24: ("Let x be added: (3 + x)/(5 + x) = 5/7, so 21 + 7x = 25 + 5x and 2x = 4, giving x = 2. Check: 5 : 7 is "
         "exactly 5 : 7, and the original ratio 3 : 5 has been raised by 2 in both terms.",
         "x যোগ কৰক: (3 + x)/(5 + x) = 5/7, গতিকে 21 + 7x = 25 + 5x আৰু 2x = 4, অৰ্থাৎ x = 2। পৰীক্ষা: 5 : 7 য়ে 5 : "
         "7 হয়েই থাকে, আৰু আগৰ 3 : 5 অনুপাতৰ দুয়ো পদ 2 ৰে বাঢ়িছে।"),
    25: ("Put a = 3 and b = 2, which is allowed because only the ratio matters: (9 + 4) : (9 - 4) = 13 : 5. Check: a = "
         "6 and b = 4 give (18 + 8) : (18 - 8) = 26 : 10, the same 13 : 5.",
         "a = 3 আৰু b = 2 ধৰক, কাৰণ মাথোঁ অনুপাতেই গুৰুত্বপূৰ্ণ: (9 + 4) : (9 - 4) = 13 : 5। পৰীক্ষা: a = 6, b = 4 "
         "ধৰিলেও (18 + 8) : (18 - 8) = 26 : 10, একেই 13 : 5।"),
    26: ("Put x = 4 and y = 5: (8 + 5) : (4 + 10) = 13 : 14. Check: x = 8 and y = 10 give (16 + 10) : (8 + 20) = 26 : "
         "28, which reduces to the same 13 : 14.",
         "x = 4 আৰু y = 5 ধৰক: (8 + 5) : (4 + 10) = 13 : 14। পৰীক্ষা: x = 8, y = 10 ধৰিলে (16 + 10) : (8 + 20) = 26 "
         ": 28, যি 13 : 14 হয়।"),
    27: ("The parts are 4 + 7 = 11 and the larger share is 7 of them: 7/11 x 770 = 490 rupees. Check: the smaller is "
         "280, and 280 + 490 = 770 with 280 : 490 = 4 : 7.",
         "ভাগ 4 + 7 = 11, ডাঙৰ অংশ 7 ভাগ: 7/11 x 770 = 490 টকা। পৰীক্ষা: সৰু 280, আৰু 280 + 490 = 770, লগতে 280 : "
         "490 = 4 : 7।"),
    28: ("The parts are 2 + 3 + 5 = 10 and Q takes 3 of them: 3/10 x 1300 = 390 rupees. Check: P gets 260 and R 650, "
         "and 260 + 390 + 650 = 1300.",
         "ভাগ 2 + 3 + 5 = 10, Q য়ে 3 ভাগ লয়: 3/10 x 1300 = 390 টকা। পৰীক্ষা: P য়ে 260 আৰু R য়ে 650 পায়, আৰু 260 + "
         "390 + 650 = 1300।"),
    29: ("Join the ratios through B by taking B = 12, so A : B = 9 : 12 and B : C = 12 : 14, which gives A : C = 9 : "
         "14. Check: (3 x 6) : (4 x 7) = 18 : 28 = 9 : 14.",
         "B = 12 ধৰি যোৰা লগাওক: A : B = 9 : 12 আৰু B : C = 12 : 14, গতিকে A : C = 9 : 14। পৰীক্ষা: (3 x 6) : (4 x "
         "7) = 18 : 28 = 9 : 14।"),
    30: ("In continued proportion the middle term is the mean proportional: x x x = 3 x 12 = 36, so x = 6. Check: 3 : "
         "6 = 6 : 12, since both sides equal 0.5.",
         "ক্ৰমিক সমানুপাতত মাজৰ পদটো মধ্যম সমানুপাতিক: x x x = 3 x 12 = 36, গতিকে x = 6। পৰীক্ষা: 3 : 6 = 6 : 12, "
         "কাৰণ দুয়োফালে 0.5।"),
    31: ("A ratio becomes a percentage when it is multiplied by 100: (2/5) x 100 = 40%. Check: 40% written as a "
         "fraction is 40/100 = 2/5, which is the ratio given.",
         "অনুপাতক 100 ৰে পূৰণ কৰিলে শতাংশ পোৱা যায়: (2/5) x 100 = 40%। পৰীক্ষা: 40% = 40/100 = 2/5, যি দিয়া "
         "অনুপাত।"),
    32: ("In 8 : x = 4 : 9 the cross products give 4x = 72, so x = 18. Check: 8 : 18 reduces to 4 : 9, which is the "
         "ratio given.",
         "8 : x = 4 : 9 ত ক্ৰছ-গুণফলৰ পৰা 4x = 72, গতিকে x = 18। পৰীক্ষা: 8 : 18 = 4 : 9, যি দিয়া অনুপাত।"),
    33: ("The parts are 4 + 5 = 9, so one part is 45/9 = 5 and the younger is 4 x 5 = 20 years. Check: the elder is "
         "25, and 20 + 25 = 45 with 20 : 25 = 4 : 5.",
         "ভাগ 4 + 5 = 9, গতিকে এভাগ = 45/9 = 5 আৰু সৰুজনাৰ বয়স = 4 x 5 = 20 বছৰ। পৰীক্ষা: ডাঙৰজন 25, আৰু 20 + 25 = "
         "45, লগতে 20 : 25 = 4 : 5।"),
    34: ("The larger number is 8/3 of the smaller, so it is (8/3) x 24 = 64. Check: 24 : 64 reduces to 3 : 8, which is "
         "the ratio given.",
         "ডাঙৰ সংখ্যা সৰুৰ 8/3, গতিকে (8/3) x 24 = 64। পৰীক্ষা: 24 : 64 = 3 : 8, যি দিয়া অনুপাত।"),
    35: ("In a proportion the product of the extremes equals the product of the means: 5 x 45 = 15x, so x = 225/15 = "
         "15. Check: 5 : 15 = 15 : 45, since both sides equal one third.",
         "সমানুপাতত প্ৰান্তপদৰ গুণফল মধ্যপদৰ গুণফলৰ সমান: 5 x 45 = 15x, গতিকে x = 225/15 = 15। পৰীক্ষা: 5 : 15 = 15 "
         ": 45, কাৰণ দুয়ো এক তৃতীয়াংশ।"),
    36: ("A reciprocal ratio inverts both terms: 3 : 7 becomes (1/3) : (1/7), which is 7 : 3 once the fractions are "
         "cleared. Check: 3/7 x 7/3 = 1, so the two ratios are exact reciprocals.",
         "ব্যস্ত অনুপাতত দুয়ো পদ ওলোটাই লোৱা হয়: 3 : 7 ৰ পৰা (1/3) : (1/7), যি ভগ্নাংশ আঁতৰালে 7 : 3। পৰীক্ষা: 3/7 x "
         "7/3 = 1, গতিকে দুয়ো অনুপাত পৰস্পৰ ব্যস্ত।"),
    37: ("The parts are 1 + 3 = 4 and the larger part is 3 of them: 3/4 x 1000 = 750 rupees. Check: the smaller is "
         "250, and 250 + 750 = 1000 with 250 : 750 = 1 : 3.",
         "ভাগ 1 + 3 = 4, ডাঙৰ অংশ 3 ভাগ: 3/4 x 1000 = 750 টকা। পৰীক্ষা: সৰু 250, আৰু 250 + 750 = 1000, লগতে 250 : "
         "750 = 1 : 3।"),
    38: ("Join through b by taking b = 6, so a : b = 3 : 6 and b : c = 6 : 8, which gives a : c = 3 : 8. Check: (1 x "
         "3) : (2 x 4) = 3 : 8.",
         "b = 6 ধৰি যোৰা লগাওক: a : b = 3 : 6 আৰু b : c = 6 : 8, গতিকে a : c = 3 : 8। পৰীক্ষা: (1 x 3) : (2 x 4) = "
         "3 : 8।"),
    39: ("Write the numbers as 5k and 6k; their LCM is 30k, so 30k = 150 and k = 5. The smaller number is 5 x 5 = 25. "
         "Check: the numbers are 25 and 30, whose LCM is 150.",
         "সংখ্যা দুটা 5k আৰু 6k ধৰক; সিহঁতৰ ল.সা.গু 30k, গতিকে 30k = 150 আৰু k = 5। সৰু সংখ্যা = 5 x 5 = 25। "
         "পৰীক্ষা: সংখ্যা 25 আৰু 30, যাৰ ল.সা.গু 150।"),
    40: ("In x : 5 = 8 : 20 the cross products give 20x = 40, so x = 2. Check: 2 : 5 and 8 : 20 both equal 0.4, so the "
         "proportion holds.",
         "x : 5 = 8 : 20 ত ক্ৰছ-গুণফলৰ পৰা 20x = 40, গতিকে x = 2। পৰীক্ষা: 2 : 5 আৰু 8 : 20 দুয়োৰে মান 0.4, গতিকে "
         "সমানুপাত মিলে।"),
    41: ("The boys are 7/5 of the girls, so boys = (7/5) x 240 = 336. Check: 336 : 240 reduces to 7 : 5, which is the "
         "ratio given.",
         "লৰা ছোৱালীৰ 7/5, গতিকে লৰা = (7/5) x 240 = 336। পৰীক্ষা: 336 : 240 = 7 : 5, যি দিয়া অনুপাত।"),
    42: ("The parts are 2 + 3 = 5, so one part is 95/5 = 19 and the larger number is 3 x 19 = 57. Check: the smaller "
         "is 38, and 38 + 57 = 95 with 38 : 57 = 2 : 3.",
         "ভাগ 2 + 3 = 5, গতিকে এভাগ = 95/5 = 19 আৰু ডাঙৰ সংখ্যা = 3 x 19 = 57। পৰীক্ষা: সৰু 38, আৰু 38 + 57 = 95, "
         "লগতে 38 : 57 = 2 : 3।"),
    43: ("In 6 : 10 = 15 : x the cross products give 6x = 150, so x = 25. Check: 6 : 10 = 0.6 and 15 : 25 = 0.6, so "
         "the two ratios agree.",
         "6 : 10 = 15 : x ত ক্ৰছ-গুণফলৰ পৰা 6x = 150, গতিকে x = 25। পৰীক্ষা: 6 : 10 = 0.6 আৰু 15 : 25 = 0.6, গতিকে "
         "দুয়ো মিলে।"),
    44: ("Multiply all the first terms and all the second terms: (3 x 4 x 5) : (4 x 5 x 6) = 60 : 120 = 1 : 2. Check: "
         "the middle factors 4 and 5 cancel, leaving 3 : 6 = 1 : 2.",
         "সকলো প্ৰথম পদ আৰু সকলো দ্বিতীয় পদ পূৰণ কৰক: (3 x 4 x 5) : (4 x 5 x 6) = 60 : 120 = 1 : 2। পৰীক্ষা: মাজৰ "
         "উৎপাদক 4 আৰু 5 কটা যায়, 3 : 6 = 1 : 2 থাকে।"),
    45: ("One part is 250/5 = 50 rupees and C takes 7 parts, so C gets 7 x 50 = 350 rupees. Check: A : B : C = 250 : "
         "300 : 350 = 5 : 6 : 7, the ratio given.",
         "এভাগ = 250/5 = 50 টকা, আৰু C য়ে 7 ভাগ লয়, গতিকে C = 7 x 50 = 350 টকা। পৰীক্ষা: A : B : C = 250 : 300 : "
         "350 = 5 : 6 : 7, যি দিয়া অনুপাত।"),
    46: ("In a : 3 = 4 : 6 the cross products give 6a = 12, so a = 2. Check: 2 : 3 and 4 : 6 both equal two thirds, so "
         "the proportion holds.",
         "a : 3 = 4 : 6 ত ক্ৰছ-গুণফলৰ পৰা 6a = 12, গতিকে a = 2। পৰীক্ষা: 2 : 3 আৰু 4 : 6 দুয়োৰে মান দুই তৃতীয়াংশ, "
         "গতিকে সমানুপাত মিলে।"),
    47: ("Multiply the ratio by 100: (3/4) x 100 = 75%. Check: 75% is 75/100 = 3/4, which is the ratio given.",
         "অনুপাতক 100 ৰে পূৰণ কৰক: (3/4) x 100 = 75%। পৰীক্ষা: 75% = 75/100 = 3/4, যি দিয়া অনুপাত।"),
    48: ("The difference of the parts is 5 - 3 = 2, and that equals 200 rupees, so one part is 100. A has 3 x 100 = 300 "
         "rupees. Check: B has 500, and 500 - 300 = 200.",
         "ভাগৰ পাৰ্থক্য 5 - 3 = 2, যি 200 টকা, গতিকে এভাগ = 100। A ৰ টকা = 3 x 100 = 300। পৰীক্ষা: B ৰ 500, আৰু 500 "
         "- 300 = 200।"),
    49: ("In a proportion the product of the extremes equals the product of the means: 12x = 8 x 9 = 72, so x = 6. "
         "Check: 6 : 8 = 9 : 12, since both sides equal 0.75.",
         "সমানুপাতত প্ৰান্তপদৰ গুণফল মধ্যপদৰ গুণফলৰ সমান: 12x = 8 x 9 = 72, গতিকে x = 6। পৰীক্ষা: 6 : 8 = 9 : 12, "
         "কাৰণ দুয়োফালে 0.75।"),
    50: ("The parts are 5 + 3 = 8 and those who failed are 3 of them: 3/8 x 120 = 45. Check: 75 passed, and 75 + 45 = "
         "120 with 75 : 45 = 5 : 3.",
         "ভাগ 5 + 3 = 8, অনুত্তীৰ্ণ 3 ভাগ: 3/8 x 120 = 45। পৰীক্ষা: 75 উত্তীৰ্ণ, আৰু 75 + 45 = 120, লগতে 75 : 45 = "
         "5 : 3।"),
    51: ("The parts are 11 + 13 = 24, so one part is 240/24 = 10 and the smaller number is 11 x 10 = 110. Check: the "
         "larger is 130, and 110 + 130 = 240 with 110 : 130 = 11 : 13.",
         "ভাগ 11 + 13 = 24, গতিকে এভাগ = 240/24 = 10 আৰু সৰু সংখ্যা = 11 x 10 = 110। পৰীক্ষা: ডাঙৰ 130, আৰু 110 + "
         "130 = 240, লগতে 110 : 130 = 11 : 13।"),
}
