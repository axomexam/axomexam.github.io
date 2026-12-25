"""Per-row facts for batch 921, the adre-grade-4 profit-and-loss bank (52 rows).

Every key was recomputed and every one holds. The sentences give the formula, the substitution and a check, in both
languages: profit and loss are always taken on the cost price, a discount on the marked price, and successive
percentages multiply rather than add.
"""

FACTS = {
    0: ("Profit = 250 - 200 = 50 rupees, and the percentage is taken on the cost price: 50/200 x 100 = 25%. Check: 25% "
        "of 200 is 50, and 200 + 50 = 250.",
        "লাভ = 250 - 200 = 50 টকা, আৰু শতাংশ ক্ৰয়মূল্যৰ ওপৰত লোৱা হয়: 50/200 x 100 = 25%। পৰীক্ষা: 200 ৰ 25% = 50, "
        "আৰু 200 + 50 = 250।"),
    1: ("Loss = 500 - 450 = 50 rupees, and the percentage is taken on the cost price: 50/500 x 100 = 10%. Check: 10% of "
        "500 is 50, and 500 - 50 = 450.",
        "লোকচান = 500 - 450 = 50 টকা, আৰু শতাংশ ক্ৰয়মূল্যৰ ওপৰত: 50/500 x 100 = 10%। পৰীক্ষা: 500 ৰ 10% = 50, আৰু "
        "500 - 50 = 450।"),
    2: ("A 15% profit means the selling price is 115% of the cost price: 1200 x 115/100 = 1380 rupees. Check: the "
        "profit is 180, and 180/1200 x 100 = 15%.",
        "15% লাভ মানে বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 115%: 1200 x 115/100 = 1380 টকা। পৰীক্ষা: লাভ 180, আৰু 180/1200 x 100 "
        "= 15%।"),
    3: ("A 20% loss means the selling price is 80% of the cost price: 250 x 0.80 = 200 rupees. Check: the loss is 50, "
        "and 50/250 x 100 = 20%.",
        "20% লোকচান মানে বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 80%: 250 x 0.80 = 200 টকা। পৰীক্ষা: লোকচান 50, আৰু 50/250 x 100 = "
        "20%।"),
    4: ("At a 15% profit the selling price is 115% of the cost price, so the cost price is 690 / 1.15 = 600 rupees. "
        "Check: 15% of 600 is 90, and 600 + 90 = 690.",
        "15% লাভত বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 115%, গতিকে ক্ৰয়মূল্য = 690 / 1.15 = 600 টকা। পৰীক্ষা: 600 ৰ 15% = 90, "
        "আৰু 600 + 90 = 690।"),
    5: ("A 20% loss leaves 80% of the cost price, so the cost price is 480 / 0.80 = 600 rupees. Check: 20% of 600 is "
        "120, and 600 - 120 = 480.",
        "20% লোকচানত ক্ৰয়মূল্যৰ 80% থাকে, গতিকে ক্ৰয়মূল্য = 480 / 0.80 = 600 টকা। পৰীক্ষা: 600 ৰ 20% = 120, আৰু "
        "600 - 120 = 480।"),
    6: ("Profit = 100 - 80 = 20 rupees, and the percentage is on the cost price: 20/80 x 100 = 25%. Check: 25% of 80 "
        "is 20, and 80 + 20 = 100.",
        "লাভ = 100 - 80 = 20 টকা, আৰু শতাংশ ক্ৰয়মূল্যৰ ওপৰত: 20/80 x 100 = 25%। পৰীক্ষা: 80 ৰ 25% = 20, আৰু 80 + "
        "20 = 100।"),
    7: ("Loss = 400 - 360 = 40 rupees, and the percentage is on the cost price: 40/400 x 100 = 10%. Check: 10% of 400 "
        "is 40, and 400 - 40 = 360.",
        "লোকচান = 400 - 360 = 40 টকা, আৰু শতাংশ ক্ৰয়মূল্যৰ ওপৰত: 40/400 x 100 = 10%। পৰীক্ষা: 400 ৰ 10% = 40, আৰু "
        "400 - 40 = 360।"),
    8: ("The cost price is 250 and the profit is 50, so the percentage is 50/250 x 100 = 20%. Check: 20% of 250 is 50, "
        "which is the profit the question gives.",
        "ক্ৰয়মূল্য 250 আৰু লাভ 50, গতিকে শতাংশ = 50/250 x 100 = 20%। পৰীক্ষা: 250 ৰ 20% = 50, যি প্ৰশ্নত দিয়া লাভ।"),
    9: ("The cost price is 400 and the loss is 60, so the percentage is 60/400 x 100 = 15%. Check: 15% of 400 is 60, "
        "which is the loss the question gives.",
        "ক্ৰয়মূল্য 400 আৰু লোকচান 60, গতিকে শতাংশ = 60/400 x 100 = 15%। পৰীক্ষা: 400 ৰ 15% = 60, যি প্ৰশ্নত দিয়া "
        "লোকচান।"),
    10: ("The cost of 20 articles equals the selling price of 16, so each article sells for 20/16 = 1.25 times its "
         "cost, a profit of 25%. Check: 16 x 1.25 = 20.",
         "20 টা সামগ্ৰীৰ ক্ৰয়মূল্য 16 টাৰ বিক্ৰয়মূল্যৰ সমান, গতিকে প্ৰতিটো 20/16 = 1.25 গুণত বিক্ৰী হয়, অৰ্থাৎ 25% "
         "লাভ। পৰীক্ষা: 16 x 1.25 = 20।"),
    11: ("The selling price of 15 articles equals the cost of 12, so each sells for 12/15 = 0.8 of its cost, a loss of "
         "20%. Check: 15 x 0.8 = 12.",
         "15 টাৰ বিক্ৰয়মূল্য 12 টাৰ ক্ৰয়মূল্যৰ সমান, গতিকে প্ৰতিটো 12/15 = 0.8 গুণত বিক্ৰী হয়, অৰ্থাৎ 20% লোকচান। "
         "পৰীক্ষা: 15 x 0.8 = 12।"),
    12: ("A 20% discount takes off a fifth of the marked price, so the buyer pays 500 x 0.80 = 400 rupees. Check: the "
         "discount is 100 rupees, and 500 - 100 = 400. A discount is always taken on the marked price.",
         "20% ৰেহাইত চিহ্নিত মূল্যৰ এক পঞ্চমাংশ কমে: 500 x 0.80 = 400 টকা। পৰীক্ষা: ৰেহাই 100, আৰু 500 - 100 = "
         "400।"),
    13: ("Discount = 800 - 720 = 80 rupees, and the percentage is on the marked price: 80/800 x 100 = 10%. Check: 10% "
         "of 800 is 80, and 800 - 80 = 720.",
         "ৰেহাই = 800 - 720 = 80 টকা, আৰু শতাংশ চিহ্নিত মূল্যৰ ওপৰত: 80/800 x 100 = 10%। পৰীক্ষা: 800 ৰ 10% = 80, "
         "আৰু 800 - 80 = 720।"),
    14: ("Successive discounts multiply: 1000 x 0.90 x 0.80 = 1000 x 0.72 = 720 rupees. The two together are 28% and "
         "not 30%, because the second is taken on the already reduced price.",
         "ক্ৰমিক ৰেহাই পূৰণ হয়: 1000 x 0.90 x 0.80 = 1000 x 0.72 = 720 টকা। দুয়ো মিলি 28%, 30% নহয়, কাৰণ দ্বিতীয় "
         "ৰেহাই কমা দামৰ ওপৰত লোৱা হয়।"),
    15: ("A 25% discount means the buyer pays three quarters of the marked price: 1200 x 0.75 = 900 rupees. Check: the "
         "discount is 300 rupees, and 1200 - 300 = 900, which agrees with the sale price.",
         "25% ৰেহাইত গ্ৰাহকে চিহ্নিত মূল্যৰ 75% দিয়ে: 1200 x 0.75 = 900 টকা। পৰীক্ষা: ৰেহাই 300, আৰু 1200 - 300 = "
         "900।"),
    16: ("The sale price is 600 x 0.90 = 540 rupees, so the profit is 540 - 450 = 90 on a cost of 450. Profit "
         "percentage = 90/450 x 100 = 20%; check that 450 + 90 = 540.",
         "বিক্ৰয়মূল্য = 600 x 0.90 = 540 টকা, গতিকে 450 ক্ৰয়মূল্যত লাভ = 540 - 450 = 90। শতাংশ = 90/450 x 100 = "
         "20%; পৰীক্ষা: 450 + 90 = 540।"),
    17: ("The sale price is 1400 x 0.80 = 1120 rupees, so the profit is 1120 - 1000 = 120 on a cost of 1000. Profit "
         "percentage = 120/1000 x 100 = 12%; check that 1000 + 120 = 1120.",
         "বিক্ৰয়মূল্য = 1400 x 0.80 = 1120 টকা, গতিকে 1000 ক্ৰয়মূল্যত লাভ = 120। শতাংশ = 120/1000 x 100 = 12%; "
         "পৰীক্ষা: 1000 + 120 = 1120।"),
    18: ("He hands over 900 g but charges for 1000 g, so he gains 100 g on every 900 g he parts with. Gain percentage "
         "= 100/900 x 100 = 11.11%; check: 900 x 1.1111 = 1000.",
         "তেওঁ 900 গ্ৰাম দি 1000 গ্ৰামৰ দাম লয়, গতিকে দিয়া প্ৰতি 900 গ্ৰামত 100 গ্ৰাম লাভ। শতাংশ = 100/900 x 100 = "
         "11.11%; পৰীক্ষা: 900 x 1.1111 = 1000।"),
    19: ("He gives 800 g and charges for 1000 g, so the gain is 200 g on 800 g. Gain percentage = 200/800 x 100 = 25%; "
         "check: 800 x 1.25 = 1000.",
         "তেওঁ 800 গ্ৰাম দি 1000 গ্ৰামৰ দাম লয়, গতিকে 800 গ্ৰামত 200 গ্ৰাম লাভ। শতাংশ = 200/800 x 100 = 25%; "
         "পৰীক্ষা: 800 x 1.25 = 1000।"),
    20: ("The first cost 1000/1.25 = 800 and the second 1000/0.75 = 1333.33, so the total cost is 2133.33 against "
         "sales of 2000. Loss = 133.33, and 133.33/2133.33 = 6.25%, which is (25 x 25)/100.",
         "প্ৰথমটোৰ ক্ৰয়মূল্য 1000/1.25 = 800 আৰু দ্বিতীয়টোৰ 1000/0.75 = 1333.33, মুঠ ক্ৰয়মূল্য 2133.33, বিক্ৰয় "
         "2000। লোকচান 133.33, আৰু 133.33/2133.33 = 6.25%, অৰ্থাৎ (25 x 25)/100।"),
    21: ("The cost prices are 500/1.20 = 416.67 and 500/0.80 = 625, so the total cost is 1041.67 against sales of "
         "1000. Loss = 41.67, and 41.67/1041.67 = 4%, which is (20 x 20)/100.",
         "ক্ৰয়মূল্য 500/1.20 = 416.67 আৰু 500/0.80 = 625, মুঠ 1041.67, বিক্ৰয় 1000। লোকচান 41.67, আৰু "
         "41.67/1041.67 = 4%, অৰ্থাৎ (20 x 20)/100।"),
    22: ("A 30% profit makes the selling price 130% of the cost price, because the gain is added to the full 100%: 500 "
         "x 1.30 = 650 rupees. Check: the profit is 150 rupees, and 150/500 x 100 = 30%.",
         "30% লাভত বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 130%: 500 x 1.30 = 650 টকা। পৰীক্ষা: লাভ 150, আৰু 150/500 x 100 = 30%।"),
    23: ("A 15% loss leaves 85% of the cost price, because the loss is taken off the full 100%: 200 x 0.85 = 170 "
         "rupees. Check: the loss is 30 rupees, and 30/200 x 100 = 15%.",
         "15% লোকচানত বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 85%: 200 x 0.85 = 170 টকা। পৰীক্ষা: লোকচান 30, আৰু 30/200 x 100 = "
         "15%।"),
    24: ("If the profit is 20% of the selling price, the cost price is the other 80% of it, so the profit on cost is "
         "20/80 x 100 = 25%. Check: on a sale price of 100 the profit is 20 and the cost 80.",
         "লাভ যদি বিক্ৰয়মূল্যৰ 20%, তেন্তে ক্ৰয়মূল্য তাৰ বাকী 80%, গতিকে ক্ৰয়মূল্যৰ ওপৰত লাভ = 20/80 x 100 = "
         "25%। পৰীক্ষা: বিক্ৰয়মূল্য 100 হ'লে লাভ 20 আৰু ক্ৰয়মূল্য 80।"),
    25: ("If the loss is 25% of the selling price, the cost price is 125% of it, so the loss on cost is 25/125 x 100 = "
         "20%. Check: on a sale price of 100 the loss is 25 and the cost 125.",
         "লোকচান যদি বিক্ৰয়মূল্যৰ 25%, তেন্তে ক্ৰয়মূল্য তাৰ 125%, গতিকে ক্ৰয়মূল্যৰ ওপৰত লোকচান = 25/125 x 100 = "
         "20%। পৰীক্ষা: বিক্ৰয়মূল্য 100 হ'লে লোকচান 25 আৰু ক্ৰয়মূল্য 125।"),
    26: ("A profit of 12.5% is one eighth of the cost, so the selling price is 640 + 640/8 = 640 + 80 = 720 rupees. "
         "Check: 80/640 x 100 = 12.5%.",
         "12.5% লাভ মানে ক্ৰয়মূল্যৰ এক অষ্টমাংশ, গতিকে বিক্ৰয়মূল্য = 640 + 640/8 = 720 টকা। পৰীক্ষা: 80/640 x 100 "
         "= 12.5%।"),
    27: ("An 8% loss leaves 92% of the cost price, since the loss is subtracted from the full 100%: 1500 x 0.92 = 1380 "
         "rupees. Check: the loss is 120 rupees, and 120/1500 x 100 = 8%.",
         "8% লোকচানত ক্ৰয়মূল্যৰ 92% থাকে: 1500 x 0.92 = 1380 টকা। পৰীক্ষা: লোকচান 120, আৰু 120/1500 x 100 = 8%।"),
    28: ("Ten oranges for 40 rupees means 4 rupees each, and eight for 40 means 5 rupees each, so the gain is 1 rupee "
         "on a cost of 4: 1/4 x 100 = 25%. Check: 4 x 1.25 = 5.",
         "40 টকাত 10 টা কমলা মানে প্ৰতিটো 4 টকা, আৰু 40 টকাত 8 টা মানে প্ৰতিটো 5 টকা, গতিকে 4 টকাৰ ওপৰত 1 টকা "
         "লাভ: 1/4 x 100 = 25%। পৰীক্ষা: 4 x 1.25 = 5।"),
    29: ("Six mangoes for 30 rupees means 5 rupees each, and five for 30 means 6 rupees each, so the gain is 1 rupee on "
         "a cost of 5: 1/5 x 100 = 20%. Check: 5 x 1.20 = 6.",
         "30 টকাত 6 টা আম মানে প্ৰতিটো 5 টকা, আৰু 30 টকাত 5 টা মানে প্ৰতিটো 6 টকা, গতিকে 5 টকাৰ ওপৰত 1 টকা লাভ: "
         "1/5 x 100 = 20%। পৰীক্ষা: 5 x 1.20 = 6।"),
    30: ("At a 14% profit the selling price is 114% of the cost price, so the cost price is 1140 / 1.14 = 1000 rupees. "
         "Check: 14% of 1000 is 140, and 1000 + 140 = 1140.",
         "14% লাভত বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 114%, গতিকে ক্ৰয়মূল্য = 1140 / 1.14 = 1000 টকা। পৰীক্ষা: 1000 ৰ 14% = "
         "140, আৰু 1000 + 140 = 1140।"),
    31: ("At a 12% loss the selling price is 88% of the cost price, so the cost price is 880 / 0.88 = 1000 rupees. "
         "Check: 12% of 1000 is 120, and 1000 - 120 = 880.",
         "12% লোকচানত বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 88%, গতিকে ক্ৰয়মূল্য = 880 / 0.88 = 1000 টকা। পৰীক্ষা: 1000 ৰ 12% = "
         "120, আৰু 1000 - 120 = 880।"),
    32: ("At a 10% profit the selling price is 110% of the cost price, so the cost price is 550 / 1.10 = 500 rupees. "
         "Check: 10% of 500 is 50, and 500 + 50 = 550.",
         "10% লাভত বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 110%, গতিকে ক্ৰয়মূল্য = 550 / 1.10 = 500 টকা। পৰীক্ষা: 500 ৰ 10% = 50, "
         "আৰু 500 + 50 = 550।"),
    33: ("The profit at 720 and the loss at 480 are equal, so the cost price sits exactly halfway: (720 + 480)/2 = 600 "
         "rupees. Check: 720 - 600 = 120 profit and 600 - 480 = 120 loss.",
         "720 ত লাভ আৰু 480 ত লোকচান সমান, গতিকে ক্ৰয়মূল্য ঠিক মাজত: (720 + 480)/2 = 600 টকা। পৰীক্ষা: 720 - 600 = "
         "120 লাভ আৰু 600 - 480 = 120 লোকচান।"),
    34: ("Equal profit and loss make the cost price the midpoint of the two selling prices: (680 + 520)/2 = 600 "
         "rupees. Check: 680 - 600 = 80 and 600 - 520 = 80.",
         "লাভ আৰু লোকচান সমান হ'লে ক্ৰয়মূল্য দুয়ো বিক্ৰয়মূল্যৰ মাজত থাকে: (680 + 520)/2 = 600 টকা। পৰীক্ষা: 680 - "
         "600 = 80 আৰু 600 - 520 = 80।"),
    35: ("A profit of 1 on a cost of 4 is the fraction 1/4, and 1/4 x 100 = 25%. Check: 25% of 4 is 1, which is the "
         "profit the question gives.",
         "4 টকাৰ ক্ৰয়ত 1 টকা লাভ মানে 1/4 ভগ্নাংশ, আৰু 1/4 x 100 = 25%। পৰীক্ষা: 4 ৰ 25% = 1, যি প্ৰশ্নত দিয়া লাভ।"),
    36: ("At a 10% profit the selling price is 110% of the cost price, so the cost price is 1331 / 1.10 = 1210 rupees. "
         "Check: 10% of 1210 is 121, and 1210 + 121 = 1331.",
         "10% লাভত বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ 110%, গতিকে ক্ৰয়মূল্য = 1331 / 1.10 = 1210 টকা। পৰীক্ষা: 1210 ৰ 10% = "
         "121, আৰু 1210 + 121 = 1331।"),
    37: ("Marking 40% above cost gives 1.40 CP, and a 25% discount leaves 0.75 of that: 1.40 x 0.75 = 1.05 CP. The "
         "profit is 5%; check: on a cost of 100 the marked price is 140 and the sale price 105.",
         "ক্ৰয়মূল্যৰ পৰা 40% বেছি চিহ্নিত মূল্য = 1.40, আৰু 25% ৰেহাইত তাৰ 0.75 থাকে: 1.40 x 0.75 = 1.05। লাভ 5%; "
         "পৰীক্ষা: ক্ৰয়মূল্য 100 হ'লে চিহ্নিত 140 আৰু বিক্ৰয় 105।"),
    38: ("Marking 50% above cost gives 1.50 CP, and a 20% discount leaves 0.80 of that: 1.50 x 0.80 = 1.20 CP. The "
         "profit is 20%; check: on a cost of 100 the marked price is 150 and the sale price 120.",
         "ক্ৰয়মূল্যৰ পৰা 50% বেছি = 1.50, আৰু 20% ৰেহাইত তাৰ 0.80 থাকে: 1.50 x 0.80 = 1.20। লাভ 20%; পৰীক্ষা: "
         "ক্ৰয়মূল্য 100 হ'লে চিহ্নিত 150 আৰু বিক্ৰয় 120।"),
    39: ("A 20% profit needs a sale price of 900 x 1.20 = 1080 rupees, so the discount is 1200 - 1080 = 120. That is "
         "120/1200 x 100 = 10%; check: 1200 x 0.90 = 1080.",
         "20% লাভৰ বাবে বিক্ৰয়মূল্য = 900 x 1.20 = 1080 টকা, গতিকে ৰেহাই = 1200 - 1080 = 120। অৰ্থাৎ 120/1200 x 100 "
         "= 10%; পৰীক্ষা: 1200 x 0.90 = 1080।"),
    40: ("A 25% profit means the cost price is 100 and the selling price 125, so CP : SP = 100 : 125 = 4 : 5. Check: "
         "5/4 = 1.25, which is the 25% profit.",
         "25% লাভত ক্ৰয়মূল্য 100 আৰু বিক্ৰয়মূল্য 125, গতিকে ক্ৰয়মূল্য : বিক্ৰয়মূল্য = 100 : 125 = 4 : 5। পৰীক্ষা: "
         "5/4 = 1.25, অৰ্থাৎ 25% লাভ।"),
    41: ("A 20% loss means the cost price is 100 and the selling price 80, so CP : SP = 100 : 80 = 5 : 4. Check: 4/5 = "
         "0.8, which is the 20% loss.",
         "20% লোকচানত ক্ৰয়মূল্য 100 আৰু বিক্ৰয়মূল্য 80, গতিকে 100 : 80 = 5 : 4। পৰীক্ষা: 4/5 = 0.8, অৰ্থাৎ 20% "
         "লোকচান।"),
    42: ("The selling price of 10 equals the cost of 8, so each sells for 8/10 = 0.8 of its cost, a loss of 20%. "
         "Check: 10 x 0.8 = 8.",
         "10 টাৰ বিক্ৰয়মূল্য 8 টাৰ ক্ৰয়মূল্যৰ সমান, গতিকে প্ৰতিটো 8/10 = 0.8 গুণত বিক্ৰী হয়, অৰ্থাৎ 20% লোকচান। "
         "পৰীক্ষা: 10 x 0.8 = 8।"),
    43: ("The selling price of 5 equals the cost of 6, so each sells for 6/5 = 1.2 of its cost, a profit of 20%. "
         "Check: 5 x 1.2 = 6.",
         "5 টাৰ বিক্ৰয়মূল্য 6 টাৰ ক্ৰয়মূল্যৰ সমান, গতিকে প্ৰতিটো 6/5 = 1.2 গুণত বিক্ৰী হয়, অৰ্থাৎ 20% লাভ। "
         "পৰীক্ষা: 5 x 1.2 = 6।"),
    44: ("A 25% gain means he charges 1.25 times the cost of what he gives, so the weight given is 1000/1.25 = 800 g. "
         "Check: 800 x 1.25 = 1000.",
         "25% লাভ মানে তেওঁ দিয়া বস্তুৰ ক্ৰয়মূল্যৰ 1.25 গুণ দাম লয়, গতিকে ওজন = 1000/1.25 = 800 গ্ৰাম। পৰীক্ষা: "
         "800 x 1.25 = 1000।"),
    45: ("He charges for 1000 g with a 5% profit, that is 1050, but gives only 950 g, so the gain is on 950: 1050/950 = "
         "1.1053. That is 10.53%; check: 950 x 1.1053 = 1050.",
         "তেওঁ 1000 গ্ৰামৰ দাম 5% লাভেৰে লয়, অৰ্থাৎ 1050, কিন্তু দিয়ে মাথোঁ 950 গ্ৰাম, গতিকে লাভ 950 ৰ ওপৰত: "
         "1050/950 = 1.1053। অৰ্থাৎ 10.53%; পৰীক্ষা: 950 x 1.1053 = 1050।"),
    46: ("The difference between a 20% and a 10% profit is 10% of the cost price, and that equals 50 rupees, so CP = "
         "50/0.10 = 500. Check: 20% of 500 is 100 and 10% is 50, a difference of 50.",
         "20% আৰু 10% লাভৰ পাৰ্থক্য ক্ৰয়মূল্যৰ 10%, যি 50 টকা, গতিকে ক্ৰয়মূল্য = 50/0.10 = 500। পৰীক্ষা: 500 ৰ "
         "20% = 100 আৰু 10% = 50, পাৰ্থক্য 50।"),
    47: ("The profit rises from 15% to 25%, a difference of 10% of the cost price, and that equals 80 rupees, so CP = "
         "80/0.10 = 800. Check: 25% of 800 is 200 and 15% is 120, a difference of 80.",
         "লাভ 15% ৰ পৰা 25% লৈ বাঢ়ে, অৰ্থাৎ ক্ৰয়মূল্যৰ 10%, যি 80 টকা, গতিকে ক্ৰয়মূল্য = 80/0.10 = 800। পৰীক্ষা: "
         "800 ৰ 25% = 200 আৰু 15% = 120, পাৰ্থক্য 80।"),
    48: ("The cost prices are 9900/1.10 = 9000 and 9900/0.90 = 11000, so the total cost is 20000 against sales of "
         "19800. The loss is 200, and 200/20000 x 100 = 1%, which is (10 x 10)/100.",
         "ক্ৰয়মূল্য 9900/1.10 = 9000 আৰু 9900/0.90 = 11000, মুঠ 20000, বিক্ৰয় 19800। লোকচান 200, আৰু 200/20000 x "
         "100 = 1%, অৰ্থাৎ (10 x 10)/100।"),
    49: ("The profits are 10% of 2000 = 200 and 20% of 3000 = 600, so 800 on a total cost of 5000. Profit percentage = "
         "800/5000 x 100 = 16%; check: 5000 + 800 = 5800.",
         "লাভ 2000 ৰ 10% = 200 আৰু 3000 ৰ 20% = 600, মুঠ 800, ক্ৰয়মূল্য 5000। শতাংশ = 800/5000 x 100 = 16%; "
         "পৰীক্ষা: 5000 + 800 = 5800।"),
    50: ("Discount = 1600 - 1360 = 240 rupees, and the percentage is on the marked price: 240/1600 x 100 = 15%. Check: "
         "15% of 1600 is 240, and 1600 - 240 = 1360.",
         "ৰেহাই = 1600 - 1360 = 240 টকা, আৰু শতাংশ চিহ্নিত মূল্যৰ ওপৰত: 240/1600 x 100 = 15%। পৰীক্ষা: 1600 ৰ 15% "
         "= 240, আৰু 1600 - 240 = 1360।"),
    51: ("Loss = 750 - 720 = 30 rupees, and the percentage is on the cost price: 30/750 x 100 = 4%. Check: 4% of 750 "
         "is 30, and 750 - 30 = 720.",
         "লোকচান = 750 - 720 = 30 টকা, আৰু শতাংশ ক্ৰয়মূল্যৰ ওপৰত: 30/750 x 100 = 4%। পৰীক্ষা: 750 ৰ 4% = 30, আৰু "
         "750 - 30 = 720।"),
}
