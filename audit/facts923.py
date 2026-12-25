"""Per-row facts for batch 923, the adre-grade-4 simple-and-compound-interest bank (52 rows).

Every key was recomputed and every one holds. The sentences give the formula, the substitution and a forward check, in
both languages: simple interest is P x R x T / 100, compound interest compounds the amount each period, and a
half-yearly rate halves while the periods double.
"""

FACTS = {
    0: ("Simple interest is the principal times the rate times the time, divided by 100: 5000 x 10 x 2 / 100 = 1000 "
        "rupees. Check: one year gives 10% of 5000 = 500, and two years give 500 x 2 = 1000.",
        "সৰল সুত = মূলধন x হাৰ x সময় / 100 = 5000 x 10 x 2 / 100 = 1000 টকা। পৰীক্ষা: এবছৰত 5000 ৰ 10% = 500, গতিকে "
        "দুবছৰত 500 x 2 = 1000।"),
    1: ("Simple interest is principal times rate times time over 100: 8000 x 5 x 3 / 100 = 1200 rupees. Check: each "
        "year earns 5% of 8000 = 400, and three years give 400 x 3 = 1200.",
        "সৰল সুত = মূলধন x হাৰ x সময় / 100 = 8000 x 5 x 3 / 100 = 1200 টকা। পৰীক্ষা: প্ৰতি বছৰে 8000 ৰ 5% = 400, আৰু "
        "তিনি বছৰত 400 x 3 = 1200।"),
    2: ("Simple interest = 2400 x 7 x 4 / 100 = 67200/100 = 672 rupees. Check: one year earns 7% of 2400 = 168, and four "
        "years give 168 x 4 = 672, which agrees with the answer.",
        "সৰল সুত = 2400 x 7 x 4 / 100 = 67200/100 = 672 টকা। পৰীক্ষা: এবছৰত 2400 ৰ 7% = 168, আৰু চাৰি বছৰত 168 x 4 = "
        "672, যি উত্তৰৰ লগত মিলে।"),
    3: ("First find the interest, 4000 x 8 x 3 / 100 = 960, then add it to the principal: 4000 + 960 = 4960 rupees. "
        "Check: 960 on 4000 is 24% in all, which is 8% a year for three years.",
        "প্ৰথমে সুত উলিয়াওক, 4000 x 8 x 3 / 100 = 960, তাৰ পিছত মূলধনত যোগ কৰক: 4000 + 960 = 4960 টকা। পৰীক্ষা: 4000 "
        "ত 960 মানে মুঠ 24%, যি তিনি বছৰত বছৰি 8%।"),
    4: ("The principal is interest times 100 divided by rate times time: 300 x 100 / (5 x 2) = 30000/10 = 3000 rupees. "
        "Check: 5% of 3000 is 150 a year, and 150 x 2 = 300, which is the interest given.",
        "মূলধন = সুত x 100 / (হাৰ x সময়) = 300 x 100 / (5 x 2) = 30000/10 = 3000 টকা। পৰীক্ষা: 3000 ৰ 5% বছৰি 150, "
        "আৰু 150 x 2 = 300, যি দিয়া সুত।"),
    5: ("The rate is interest times 100 divided by principal times time: 600 x 100 / (5000 x 3) = 60000/15000 = 4%. "
        "Check: 4% of 5000 is 200 a year, and 200 x 3 = 600, which is the interest given.",
        "হাৰ = সুত x 100 / (মূলধন x সময়) = 600 x 100 / (5000 x 3) = 60000/15000 = 4%। পৰীক্ষা: 5000 ৰ 4% বছৰি 200, "
        "আৰু 200 x 3 = 600, যি দিয়া সুত।"),
    6: ("The time is interest times 100 divided by principal times rate: 500 x 100 / (2000 x 5) = 50000/10000 = 5 "
        "years. Check: 5% of 2000 is 100 a year, and 100 x 5 = 500, which is the interest given.",
        "সময় = সুত x 100 / (মূলধন x হাৰ) = 500 x 100 / (2000 x 5) = 50000/10000 = 5 বছৰ। পৰীক্ষা: 2000 ৰ 5% বছৰি "
        "100, আৰু 100 x 5 = 500, যি দিয়া সুত।"),
    7: ("Eight months is 8/12 of a year, so the time in the formula is 8/12: 3600 x 6 x 8 / (100 x 12) = 144 rupees. "
        "Check: a full year would give 216, and 216 x 8/12 = 144, which agrees.",
        "আঠ মাহ মানে বছৰৰ 8/12, গতিকে সূত্ৰত সময় 8/12: 3600 x 6 x 8 / (100 x 12) = 144 টকা। পৰীক্ষা: সম্পূৰ্ণ বছৰত "
        "216 হয়, আৰু 216 x 8/12 = 144, যি মিলে।"),
    8: ("Six months is half a year, so the time is 6/12: 1500 x 12 x 6 / (100 x 12) = 90 rupees. Check: a full year "
        "would give 180, and half of 180 is 90, which agrees.",
        "ছয় মাহ মানে আধা বছৰ, গতিকে সময় 6/12: 1500 x 12 x 6 / (100 x 12) = 90 টকা। পৰীক্ষা: সম্পূৰ্ণ বছৰত 180 হয়, "
        "আৰু 180 ৰ আধা 90, যি মিলে।"),
    9: ("The interest is 4800 - 4000 = 800 rupees, so the rate is 800 x 100 / (4000 x 2) = 80000/8000 = 10%. Check: "
        "10% of 4000 is 400 a year, and 400 x 2 = 800, which turns 4000 into 4800.",
        "সুত = 4800 - 4000 = 800 টকা, গতিকে হাৰ = 800 x 100 / (4000 x 2) = 80000/8000 = 10%। পৰীক্ষা: 4000 ৰ 10% বছৰি "
        "400, আৰু 400 x 2 = 800, যাৰ পৰা 4000 ৰ পৰা 4800 হয়।"),
    10: ("Compound interest grows the principal each year: 1000 x 1.10 x 1.10 = 1210, so the interest is 210 rupees. "
         "Check: the first year gives 100 and the second 110, and 100 + 110 = 210.",
         "চক্ৰবৃদ্ধি সুতত মূলধন প্ৰতি বছৰে বাঢ়ে: 1000 x 1.10 x 1.10 = 1210, গতিকে সুত 210 টকা। পৰীক্ষা: প্ৰথম বছৰত "
         "100 আৰু দ্বিতীয়ত 110, আৰু 100 + 110 = 210।"),
    11: ("The amount is the principal multiplied by 1.10 twice: 2000 x 1.21 = 2420 rupees. Check: the interest is 420, "
         "while simple interest on the same sum would be only 400, so compounding adds 20.",
         "পৰিমাণ = মূলধন x 1.10 x 1.10 = 2000 x 1.21 = 2420 টকা। পৰীক্ষা: সুত 420, আনহাতে একে মূলধনত সৰল সুত মাথোঁ "
         "400 হ'লহেঁতেন, গতিকে চক্ৰবৃদ্ধিত 20 বেছি।"),
    12: ("The amount is 5000 x 1.1664 = 5832 rupees, so the interest is 5832 - 5000 = 832. Check: the first year gives "
         "400 and the second 432, and 400 + 432 = 832.",
         "পৰিমাণ = 5000 x 1.08 x 1.08 = 5832 টকা, গতিকে সুত = 5832 - 5000 = 832। পৰীক্ষা: প্ৰথম বছৰত 400 আৰু দ্বিতীয়ত "
         "432, আৰু 400 + 432 = 832।"),
    13: ("For two years the gap is the principal times the square of the rate: 1000 x 0.01 = 10 rupees. Check: the "
         "compound interest is 210 and the simple interest 200, and 210 - 200 = 10.",
         "দুবছৰত পাৰ্থক্য = মূলধন x (হাৰ/100)² = 1000 x 0.01 = 10 টকা। পৰীক্ষা: চক্ৰবৃদ্ধি সুত 210 আৰু সৰল সুত 200, আৰু "
         "210 - 200 = 10।"),
    14: ("For two years the sum is the gap times (100/rate)²: 25 x 400 = 10000 rupees. Check: on 10000 the compound "
         "interest is 1025 and the simple interest 1000, a gap of 25 as given.",
         "দুবছৰত মূলধন = পাৰ্থক্য x (100/হাৰ)² = 25 x 400 = 10000 টকা। পৰীক্ষা: 10000 ত চক্ৰবৃদ্ধি সুত 1025 আৰু সৰল সুত "
         "1000, পাৰ্থক্য 25 যি দিয়া আছে।"),
    15: ("The interest is the principal times (1.1025 - 1): 8000 x 0.1025 = 820 rupees. Check: the amount is 8820, and "
         "8820 - 8000 = 820, which agrees with the yearly interests 400 and 420.",
         "সুত = মূলধন x (1.1025 - 1) = 8000 x 0.1025 = 820 টকা। পৰীক্ষা: পৰিমাণ 8820, আৰু 8820 - 8000 = 820, যি বছৰি "
         "400 আৰু 420 ৰ যোগফল।"),
    16: ("The amount is 10000 x 1.21 = 12100 rupees. Check: the interest is 2100, made of 1000 in the first year and "
         "1100 in the second, and 1000 + 1100 = 2100.",
         "পৰিমাণ = 10000 x 1.10 x 1.10 = 12100 টকা। পৰীক্ষা: সুত 2100, যি প্ৰথম বছৰত 1000 আৰু দ্বিতীয়ত 1100, আৰু 1000 "
         "+ 1100 = 2100।"),
    17: ("Half-yearly compounding halves the rate to 5% and doubles the periods to 4: 4000 x (1.05)⁴ = 4862.03, so the "
         "interest is 862.03 rupees. Check: yearly compounding gives only 840, and half-yearly must give more.",
         "ষাণ্মাসিক চক্ৰবৃদ্ধিত হাৰ আধা 5% আৰু সময়ৰ সংখ্যা দুগুণ 4: 4000 x (1.05)⁴ = 4862.03, গতিকে সুত 862.03 টকা। "
         "পৰীক্ষা: বছৰি হ'লে মাথোঁ 840 হয়, ষাণ্মাসিকত তাতোকৈ বেছি হ'ব লাগে।"),
    18: ("Half-yearly compounding halves the rate to 10% and doubles the periods to 2: 10000 x 1.21 = 12100, so the "
         "interest is 2100 rupees. Check: yearly compounding would give 2000, so the extra 100 is interest on the first "
         "half-year's interest.",
         "ষাণ্মাসিক চক্ৰবৃদ্ধিত হাৰ 10% আৰু সময় 2: 10000 x 1.21 = 12100, গতিকে সুত 2100 টকা। পৰীক্ষা: বছৰি হ'লে 2000 "
         "হয়, গতিকে বেছি 100 প্ৰথম ষাণ্মাসিকৰ সুতৰ ওপৰত পোৱা সুত।"),
    19: ("Population grows like compound interest: 10000 x 1.21 = 12100. Check: the first year adds 1000 and the second "
         "1100, and 10000 + 1000 + 1100 = 12100, which agrees.",
         "জনসংখ্যা চক্ৰবৃদ্ধি সুতৰ দৰে বাঢ়ে: 10000 x 1.21 = 12100। পৰীক্ষা: প্ৰথম বছৰত 1000 আৰু দ্বিতীয়ত 1100 যোগ হয়, "
         "আৰু 10000 + 1000 + 1100 = 12100, যি মিলে।"),
    20: ("A depreciation of 10% leaves 90% each year, so the value is 50000 x 0.81 = 40500 rupees. Check: the first "
         "year takes 5000 and the second 4500, and 50000 - 9500 = 40500.",
         "10% অৱক্ষয়ত প্ৰতি বছৰে 90% থাকে, গতিকে মূল্য = 50000 x 0.81 = 40500 টকা। পৰীক্ষা: প্ৰথম বছৰত 5000 আৰু "
         "দ্বিতীয়ত 4500 কমে, আৰু 50000 - 9500 = 40500।"),
    21: ("The amount is 2000 x 1.331 = 2662 rupees, so the interest is 2662 - 2000 = 662. Check: the three years add "
         "200, 220 and 242 in interest, and the total is 662.",
         "পৰিমাণ = 2000 x (1.10)³ = 2662 টকা, গতিকে সুত 662। পৰীক্ষা: তিনি বছৰে 200, 220 আৰু 242 সুত যোগ হয়, মুঠ "
         "662।"),
    22: ("The amount is 5000 x 1.0816 = 5408 rupees. Check: the interest is 408, made of 200 in the first year and 208 "
         "in the second, and 200 + 208 = 408.",
         "পৰিমাণ = 5000 x (1.04)² = 5408 টকা। পৰীক্ষা: সুত 408, যি প্ৰথম বছৰত 200 আৰু দ্বিতীয়ত 208, আৰু 200 + 208 = "
         "408।"),
    23: ("For two years the principal is the interest divided by 0.1025: 205 / 0.1025 = 2000 rupees. Check: on 2000 "
         "the amount is 2205, so the compound interest is 205 as given.",
         "দুবছৰত মূলধন = সুত / ((1.05)² - 1) = 205 / 0.1025 = 2000 টকা। পৰীক্ষা: 2000 ত পৰিমাণ 2205, গতিকে চক্ৰবৃদ্ধি "
         "সুত 205, যি দিয়া আছে।"),
    24: ("The amount factor is 1210/1000 = 1.21, and its square root is 1.10, so the rate is 10% a year. Check: 1000 x "
         "1.10 x 1.10 = 1210, which matches the amount given.",
         "পৰিমাণৰ গুণক 1210/1000 = 1.21, আৰু তাৰ বৰ্গমূল 1.10, গতিকে হাৰ বছৰি 10%। পৰীক্ষা: 1000 x 1.10 x 1.10 = "
         "1210, যি দিয়া পৰিমাণৰ লগত মিলে।"),
    25: ("Two and a half years is 2.5 in the formula: 2500 x 4 x 2.5 / 100 = 250 rupees. Check: one year gives 100, so "
         "two and a half years give 100 x 2.5 = 250.",
         "আঢ়ৈ বছৰ সূত্ৰত 2.5: 2500 x 4 x 2.5 / 100 = 250 টকা। পৰীক্ষা: এবছৰত 100, গতিকে আঢ়ৈ বছৰত 100 x 2.5 = 250।"),
    26: ("The rate is interest times 100 over principal times time: 1080 x 100 / (6000 x 2) = 9%. Check: 9% of 6000 is "
         "540 a year, and 540 x 2 = 1080, which is the interest given.",
         "হাৰ = সুত x 100 / (মূলধন x সময়) = 1080 x 100 / (6000 x 2) = 9%। পৰীক্ষা: 6000 ৰ 9% বছৰি 540, আৰু 540 x 2 = "
         "1080, যি দিয়া সুত।"),
    27: ("Nine months is 0.75 of a year: 7200 x 5 x 0.75 / 100 = 270 rupees. Check: a full year gives 360, and three "
         "quarters of 360 is 270, which agrees.",
         "ন মাহ মানে বছৰৰ 0.75: 7200 x 5 x 0.75 / 100 = 270 টকা। পৰীক্ষা: সম্পূৰ্ণ বছৰত 360, আৰু 360 ৰ তিনিচতুৰ্থাংশ "
         "270, যি মিলে।"),
    28: ("The amount is the principal times 1.10, so 6600 = P x 1.10 and P = 6000 rupees. Check: 5% of 6000 for two "
         "years is 600, and 6000 + 600 = 6600, which agrees.",
         "পৰিমাণ = মূলধন x (1 + হাৰ x সময়/100) = P x 1.10, গতিকে P = 6600/1.10 = 6000 টকা। পৰীক্ষা: 6000 ৰ 5% "
         "দুবছৰত 600, আৰু 6000 + 600 = 6600।"),
    29: ("The interest is 15000 x 0.1664 = 2496 rupees. Check: the amount is 17496, and 17496 - 15000 = 2496, which "
         "agrees with the yearly interests 1200 and 1296.",
         "সুত = 15000 x ((1.08)² - 1) = 15000 x 0.1664 = 2496 টকা। পৰীক্ষা: পৰিমাণ 17496, আৰু 17496 - 15000 = 2496, "
         "যি বছৰি 1200 আৰু 1296 ৰ যোগফল।"),
    30: ("The amount is 10000 x 1.331 = 13310 rupees. Check: the three years add 1000, 1100 and 1210 in interest, and "
         "10000 + 3310 = 13310.",
         "পৰিমাণ = 10000 x (1.10)³ = 13310 টকা। পৰীক্ষা: তিনি বছৰে 1000, 1100 আৰু 1210 সুত যোগ হয়, আৰু 10000 + 3310 "
         "= 13310।"),
    31: ("For two years the sum is the gap times (100/rate)²: 40 x 100 = 4000 rupees. Check: on 4000 the compound "
         "interest is 840 and the simple interest 800, a gap of 40 as given.",
         "দুবছৰত মূলধন = পাৰ্থক্য x (100/হাৰ)² = 40 x 100 = 4000 টকা। পৰীক্ষা: 4000 ত চক্ৰবৃদ্ধি সুত 840 আৰু সৰল সুত "
         "800, পাৰ্থক্য 40 যি দিয়া আছে।"),
    32: ("At simple interest a sum doubles when the interest equals the principal, which needs 100/rate years: 100/10 = "
         "10 years. Check: in 10 years the interest is 5000, so 5000 becomes 10000, twice itself.",
         "সৰল সুতত মূলধন দুগুণ হ'বলৈ সুত মূলধনৰ সমান হ'ব লাগে, যাৰ বাবে 100/হাৰ বছৰ লাগে: 100/10 = 10 বছৰ। পৰীক্ষা: 10 "
         "বছৰত সুত 5000, গতিকে 5000 ৰ পৰা 10000 হয়।"),
    33: ("The amount is 4000 x 1.1025 = 4410, so the interest is 4410 - 4000 = 410 rupees. Check: the first year gives "
         "200 and the second 210, and 200 + 210 = 410.",
         "পৰিমাণ = 4000 x (1.05)² = 4410, গতিকে সুত = 4410 - 4000 = 410 টকা। পৰীক্ষা: প্ৰথম বছৰত 200 আৰু দ্বিতীয়ত 210, "
         "আৰু 200 + 210 = 410।"),
    34: ("The interest is 8000 x 0.1025 = 820 rupees. Check: the amount is 8820, and 8820 - 8000 = 820, which agrees "
         "with the yearly interests 400 and 420.",
         "সুত = 8000 x ((1.05)² - 1) = 820 টকা। পৰীক্ষা: পৰিমাণ 8820, আৰু 8820 - 8000 = 820, যি বছৰি 400 আৰু 420 ৰ "
         "যোগফল।"),
    35: ("The amount is 2000 x 1.157625 = 2315.25 rupees. Check: the three years add 100, 105 and 110.25 in interest, "
         "and 2000 + 315.25 = 2315.25.",
         "পৰিমাণ = 2000 x (1.05)³ = 2315.25 টকা। পৰীক্ষা: তিনি বছৰে 100, 105 আৰু 110.25 সুত যোগ হয়, আৰু 2000 + "
         "315.25 = 2315.25।"),
    36: ("Simple interest is 900 x 10 x 4 / 100 = 360 rupees. Check: one year gives 90, and four years give 90 x 4 = "
         "360, which is the interest asked for.",
         "সৰল সুত = 900 x 10 x 4 / 100 = 360 টকা। পৰীক্ষা: এবছৰত 90, আৰু চাৰি বছৰত 90 x 4 = 360, যি সোধা সুত।"),
    37: ("The rate is 400 x 100 / (2000 x 4) = 5%. Check: 5% of 2000 is 100 a year, and 100 x 4 = 400, which is the "
         "interest given.",
         "হাৰ = 400 x 100 / (2000 x 4) = 5%। পৰীক্ষা: 2000 ৰ 5% বছৰি 100, আৰু 100 x 4 = 400, যি দিয়া সুত।"),
    38: ("The principal is 720 x 100 / (6 x 3) = 4000 rupees. Check: 6% of 4000 is 240 a year, and 240 x 3 = 720, "
         "which is the interest given.",
         "মূলধন = 720 x 100 / (6 x 3) = 4000 টকা। পৰীক্ষা: 4000 ৰ 6% বছৰি 240, আৰু 240 x 3 = 720, যি দিয়া সুত।"),
    39: ("The amount is 500 x 1.21 = 605 rupees. Check: the interest is 105, made of 50 in the first year and 55 in the "
         "second, and 50 + 55 = 105.",
         "পৰিমাণ = 500 x (1.10)² = 605 টকা। পৰীক্ষা: সুত 105, যি প্ৰথম বছৰত 50 আৰু দ্বিতীয়ত 55, আৰু 50 + 55 = 105।"),
    40: ("The first year earns 10% of 10000 = 1000, so the second year starts from 11000 and earns 1100. Check: the "
         "total compound interest is 2100, and 1000 + 1100 = 2100.",
         "প্ৰথম বছৰত 10000 ৰ 10% = 1000, গতিকে দ্বিতীয় বছৰ 11000 ৰ পৰা আৰম্ভ হৈ 1100 আৰ্জে। পৰীক্ষা: মুঠ চক্ৰবৃদ্ধি "
         "সুত 2100, আৰু 1000 + 1100 = 2100।"),
    41: ("Half-yearly compounding uses 5% for 2 periods: 1000 x 1.1025 = 1102.50, so the interest is 102.50 rupees. "
         "Check: yearly compounding gives 100, so the extra 2.50 is interest on the first half-year's interest.",
         "ষাণ্মাসিক চক্ৰবৃদ্ধিত 5% হাৰে 2 সময়: 1000 x 1.1025 = 1102.50, গতিকে সুত 102.50 টকা। পৰীক্ষা: বছৰি হ'লে 100 "
         "হয়, গতিকে বেছি 2.50 প্ৰথম ষাণ্মাসিকৰ সুতৰ ওপৰত পোৱা সুত।"),
    42: ("For two years the gap is 2000 x 0.0025 = 5 rupees. Check: the compound interest is 205 and the simple "
         "interest 200, and 205 - 200 = 5.",
         "দুবছৰত পাৰ্থক্য = 2000 x (0.05)² = 5 টকা। পৰীক্ষা: চক্ৰবৃদ্ধি সুত 205 আৰু সৰল সুত 200, আৰু 205 - 200 = 5।"),
    43: ("A 5% depreciation leaves 95% each year: 40000 x 0.9025 = 36100 rupees. Check: the first year takes 2000 and "
         "the second 1900, and 40000 - 3900 = 36100.",
         "5% অৱক্ষয়ত প্ৰতি বছৰে 95% থাকে: 40000 x 0.9025 = 36100 টকা। পৰীক্ষা: প্ৰথম বছৰত 2000 আৰু দ্বিতীয়ত 1900 "
         "কমে, আৰু 40000 - 3900 = 36100।"),
    44: ("Growth of 5% a year multiplies the population by 1.05 twice: 8000 x 1.1025 = 8820. Check: the first year adds "
         "400 and the second 420, and 8000 + 820 = 8820.",
         "বছৰি 5% বৃদ্ধিত জনসংখ্যা দুবাৰ 1.05 ৰে পূৰণ হয়: 8000 x 1.1025 = 8820। পৰীক্ষা: প্ৰথম বছৰত 400 আৰু দ্বিতীয়ত "
         "420 যোগ হয়, আৰু 8000 + 820 = 8820।"),
    45: ("Six months is half a year: 10000 x 8 x 0.5 / 100 = 400 rupees. Check: a full year gives 800, and half of 800 "
         "is 400, which agrees.",
         "ছয় মাহ মানে আধা বছৰ: 10000 x 8 x 0.5 / 100 = 400 টকা। পৰীক্ষা: সম্পূৰ্ণ বছৰত 800, আৰু 800 ৰ আধা 400, যি "
         "মিলে।"),
    46: ("At simple interest the amount is P x 1.2, so P = 7200/1.2 = 6000 rupees. Check: 10% of 6000 for two years is "
         "1200, and 6000 + 1200 = 7200, which agrees.",
         "সৰল সুতত পৰিমাণ = P x (1 + 10 x 2/100) = P x 1.2, গতিকে P = 7200/1.2 = 6000 টকা। পৰীক্ষা: 6000 ৰ 10% "
         "দুবছৰত 1200, আৰু 6000 + 1200 = 7200।"),
    47: ("The amount is 3200 x 1.1025 = 3528 rupees. Check: the interest is 328, made of 160 in the first year and 168 "
         "in the second, and 160 + 168 = 328.",
         "পৰিমাণ = 3200 x (1.05)² = 3528 টকা। পৰীক্ষা: সুত 328, যি প্ৰথম বছৰত 160 আৰু দ্বিতীয়ত 168, আৰু 160 + 168 = "
         "328।"),
    48: ("Doubling in 8 years means the interest equals the principal in 8 years, and four times needs three times the "
         "principal as interest: 3 x 8 = 24 years. Check: in 24 years the interest is 3P and the amount 4P.",
         "8 বছৰত দুগুণ মানে 8 বছৰত সুত মূলধনৰ সমান হয়, আৰু চাৰিগুণ হ'বলৈ মূলধনৰ তিনি গুণ সুত লাগে: 3 x 8 = 24 বছৰ। "
         "পৰীক্ষা: 24 বছৰত সুত 3P আৰু পৰিমাণ 4P।"),
    49: ("The interest is 6250 x 0.1664 = 1040 rupees. Check: the amount is 7290, and 7290 - 6250 = 1040, which agrees "
         "with the yearly interests 500 and 540.",
         "সুত = 6250 x ((1.08)² - 1) = 1040 টকা। পৰীক্ষা: পৰিমাণ 7290, আৰু 7290 - 6250 = 1040, যি বছৰি 500 আৰু 540 ৰ "
         "যোগফল।"),
    50: ("The principal is 720 x 100 / (4 x 3) = 6000 rupees. Check: 4% of 6000 is 240 a year, and 240 x 3 = 720, "
         "which is the interest given.",
         "মূলধন = 720 x 100 / (4 x 3) = 6000 টকা। পৰীক্ষা: 6000 ৰ 4% বছৰি 240, আৰু 240 x 3 = 720, যি দিয়া সুত।"),
    51: ("The interest is 1000 x (1.44 - 1) = 440 rupees. Check: the first year gives 200 and the second 240, and 200 + "
         "240 = 440, which agrees.",
         "সুত = 1000 x ((1.20)² - 1) = 1000 x (1.44 - 1) = 440 টকা। পৰীক্ষা: প্ৰথম বছৰত 200 আৰু দ্বিতীয়ত 240, আৰু 200 "
         "+ 240 = 440।"),
}
