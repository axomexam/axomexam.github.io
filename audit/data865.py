"""Batch 865: worked explanations for the percentage bank (28 questions).

Each entry gives the working in English and in Assamese. The keys of this bank were already correct, so the batch
rewrites the explanations, which were one-line tautologies, and spreads the key positions.
"""

EXPL = [
    # 0
    ("A percentage is a fraction with 100 in the denominator, so multiply the fraction by 100: 3/5 = 0.6, and "
     "0.6 × 100 = 60. So 3/5 is 60 per cent.",
     "শতাংশ মানে হৰ ১০০ থকা ভগ্নাংশ, গতিকে ভগ্নাংশটোক ১০০ৰে পূৰণ কৰা হয়: 3/5 = 0.6, আৰু 0.6 × 100 = 60। গতিকে "
     "3/5 = 60%।"),
    # 1
    ("A decimal is turned into a percentage by multiplying it by 100: 0.45 × 100 = 45. The decimal point moves "
     "two places to the right, so 0.45 is 45 per cent, not 4.5 per cent.",
     "দশমিক সংখ্যাক শতাংশলৈ নিবলৈ ১০০ৰে পূৰণ কৰা হয়: 0.45 × 100 = 45। দশমিক বিন্দু দুঠাই সোঁফালে যায়, গতিকে 0.45 "
     "= 45%, 4.5% নহয়।"),
    # 2
    ("Twenty-five per cent is one quarter, because 25/100 = 1/4. So take a quarter of 240: 240 ÷ 4 = 60. The "
     "same answer comes from 240 × 25/100 = 60.",
     "পঁচিশ শতাংশ মানে এচতুৰ্থাংশ, কাৰণ 25/100 = 1/4। গতিকে 240ৰ চতুৰ্থাংশ লোৱা হয়: 240 ÷ 4 = 60। 240 × 25/100 = "
     "60 ৰ পৰাও একেই উত্তৰ পোৱা যায়।"),
    # 3
    ("Fifteen per cent of 500 means 500 × 15/100. Take 500 × 15 = 7500 and divide by 100, which gives 75. So 15 "
     "per cent of 500 is 75.",
     "500ৰ পোন্ধৰ শতাংশ মানে 500 × 15/100। 500 × 15 = 7500, আৰু ১০০ৰে হৰণ কৰিলে 75 পোৱা যায়। গতিকে 500ৰ 15% = 75।"),
    # 4
    ("The question asks what part 20 is of 80, expressed per hundred: (20/80) × 100. The fraction 20/80 is 0.25, "
     "and 0.25 × 100 = 25. So 20 is 25 per cent of 80.",
     "প্ৰশ্নটোৱে 80ৰ ভিতৰত 20 কিমান, সেয়া শতাংশত সুধিছে: (20/80) × 100। 20/80 = 0.25, আৰু 0.25 × 100 = 25। গতিকে "
     "20 হ'ল 80ৰ 25%।"),
    # 5
    ("The increase is 50 - 40 = 10, and a percentage increase is always measured on the starting value: (10/40) × "
     "100. That is 0.25 × 100 = 25. So the number rose by 25 per cent, not by 10 per cent.",
     "বৃদ্ধি = 50 - 40 = 10, আৰু শতাংশ বৃদ্ধি সদায় আৰম্ভণিৰ মানৰ ওপৰত জোখা হয়: (10/40) × 100। সেয়া 0.25 × 100 = "
     "25। গতিকে সংখ্যাটো 25% বাঢ়িছে, 10% নহয়।"),
    # 6
    ("The fall is 80 - 60 = 20, and the base is the value before the fall, which is 80: (20/80) × 100 = 25. So the "
     "decrease is 25 per cent of the original number.",
     "হ্ৰাস = 80 - 60 = 20, আৰু ভিত্তি হ'ল হ্ৰাসৰ আগৰ মান 80: (20/80) × 100 = 25। গতিকে মূল সংখ্যাৰ 25% হ্ৰাস হৈছে।"),
    # 7
    ("Two successive changes multiply, they do not add. The factor is (110/100) × (120/100) = 1.1 × 1.2 = 1.32, "
     "which is 32 per cent above the start. Adding 10 and 20 would wrongly give 30 per cent.",
     "দুটা ক্ৰমিক পৰিৱৰ্তন পূৰণ হয়, যোগ নহয়। গুণক = (110/100) × (120/100) = 1.1 × 1.2 = 1.32, অৰ্থাৎ আৰম্ভণিৰ পৰা "
     "32% বেছি। 10 আৰু 20 যোগ কৰিলে ভুলকৈ 30% হ'লহেঁতেন।"),
    # 8
    ("Successive discounts also multiply. Paying 80 per cent and then 75 per cent of that leaves 0.8 × 0.75 = 0.6 "
     "of the marked price, so the customer pays 60 per cent and the discount is 100 - 60 = 40 per cent.",
     "ক্ৰমিক ৰেহাইও পূৰণ হয়। প্ৰথমে 80% তাৰ পিছত তাৰ 75% দিলে 0.8 × 0.75 = 0.6 অংশ থাকে, অৰ্থাৎ গ্ৰাহকে 60% দিয়ে আৰু "
     "ৰেহাই = 100 - 60 = 40%।"),
    # 9
    ("A rise of 10 per cent means the new figure is 110 per cent of the old one. So multiply by 110/100: 5000 × "
     "1.1 = 5500. Adding 10 per cent of 5000, which is 500, gives the same 5500.",
     "10% বৃদ্ধি মানে নতুন মান পুৰণিৰ 110%। গতিকে 110/100 ৰে পূৰণ কৰা হয়: 5000 × 1.1 = 5500। 5000ৰ 10% = 500 যোগ "
     "কৰিলেও একেই 5500 পোৱা যায়।"),
    # 10
    ("Marks obtained as a percentage is (60/75) × 100. The fraction 60/75 reduces to 4/5, which is 0.8, and 0.8 × "
     "100 = 80. So the student scored 80 per cent.",
     "পোৱা নম্বৰৰ শতাংশ = (60/75) × 100। 60/75 = 4/5 = 0.8, আৰু 0.8 × 100 = 80। গতিকে শিক্ষাৰ্থীয়ে 80% নম্বৰ পাইছে।"),
    # 11
    ("If 60 per cent is spent, the saving is the remaining 100 - 60 = 40 per cent. Forty per cent of 20000 is "
     "20000 × 40/100 = 8000. So the monthly saving is 8000.",
     "60% খৰচ হ'লে সঞ্চয় বাকী 100 - 60 = 40%। 20000ৰ 40% = 20000 × 40/100 = 8000। গতিকে মাহিলী সঞ্চয় 8000।"),
    # 12
    ("Let the total number of students be n. Forty per cent of n is 300, so 0.4 × n = 300 and n = 300/0.4 = 750. "
     "Checking: 40 per cent of 750 is 300, which matches the girls counted.",
     "মুঠ শিক্ষাৰ্থী n ধৰা হ'ল। nৰ 40% = 300, গতিকে 0.4 × n = 300 আৰু n = 300/0.4 = 750। পৰীক্ষা: 750ৰ 40% = 300, "
     "যি ছোৱালীৰ সংখ্যাৰ লগত মিলে।"),
    # 13
    ("Thirty per cent of the number is 90, so 30/100 × n = 90. Multiplying both sides by 100/30 gives n = 90 × "
     "100/30 = 300. Checking: 30 per cent of 300 is 90.",
     "সংখ্যাটোৰ 30% = 90, গতিকে 30/100 × n = 90। দুয়োফালে 100/30 ৰে পূৰণ কৰিলে n = 90 × 100/30 = 300। পৰীক্ষা: 300ৰ "
     "30% = 90।"),
    # 14
    ("A rise of 25 per cent makes the new price 125 per cent of the old one, so multiply by 125/100: 400 × 1.25 = "
     "500. The increase itself is 100, and 400 + 100 = 500.",
     "25% বৃদ্ধিয়ে নতুন দাম পুৰণিৰ 125% কৰে, গতিকে 125/100 ৰে পূৰণ: 400 × 1.25 = 500। বৃদ্ধি নিজেই 100, আৰু 400 + 100 "
     "= 500।"),
    # 15
    ("One quarter as a percentage is (1/4) × 100. Since 1/4 = 0.25, multiplying by 100 gives 25. So 1/4 is 25 per "
     "cent, which is the same as 25 out of every hundred.",
     "এচতুৰ্থাংশক শতাংশলৈ নিলে (1/4) × 100। 1/4 = 0.25, গতিকে 100 ৰে পূৰণ কৰিলে 25। গতিকে 1/4 = 25%, অৰ্থাৎ প্ৰতি "
     "এশত 25।"),
    # 16
    ("Twelve and a half per cent is the fraction 12.5/100, which equals 1/8. So take one eighth of 800: 800 ÷ 8 = "
     "100. Multiplying 800 by 12.5/100 gives the same 100.",
     "বাৰ আৰু ডেৰ শতাংশ = 12.5/100 = 1/8। গতিকে 800ৰ অষ্টমাংশ লোৱা হয়: 800 ÷ 8 = 100। 800 × 12.5/100 ৰ পৰাও একেই "
     "100 পোৱা যায়।"),
    # 17
    ("A discount of 10 per cent means the customer pays 90 per cent of the marked price. So the selling price is "
     "1200 × 90/100 = 1200 × 0.9 = 1080. The discount given is 120, and 1200 - 120 = 1080.",
     "10% ৰেহাই মানে গ্ৰাহকে চিহ্নিত দামৰ 90% দিয়ে। গতিকে বিক্ৰী মূল্য = 1200 × 90/100 = 1200 × 0.9 = 1080। ৰেহাই "
     "120, আৰু 1200 - 120 = 1080।"),
    # 18
    ("The two changes multiply: 1.2 × 0.8 = 0.96. That is 96 per cent of the starting value, so the number ends 4 "
     "per cent lower. An increase and a decrease of the same rate never cancel out.",
     "দুয়োটা পৰিৱৰ্তন পূৰণ হয়: 1.2 × 0.8 = 0.96। সেয়া আৰম্ভণিৰ 96%, গতিকে শেষত 4% কম হয়। একেই হাৰৰ বৃদ্ধি আৰু হ্ৰাসে "
     "কেতিয়াও কটাকটি নকৰে।"),
    # 19
    ("Sixty per cent of 250 means 250 × 60/100. Take 250 × 60 = 15000 and divide by 100, which gives 150. So 60 per "
     "cent of 250 is 150.",
     "250ৰ ষাঠি শতাংশ মানে 250 × 60/100। 250 × 60 = 15000, আৰু ১০০ৰে হৰণ কৰিলে 150। গতিকে 250ৰ 60% = 150।"),
    # 20
    ("Take B's income as 100, so A's income is 120. B is short of A by 20, and the base for the question is A's "
     "income: (20/120) × 100 = 16.67. So B's income is 16.67 per cent less, not 20 per cent.",
     "B ৰ আয় 100 ধৰা হ'ল, গতিকে A ৰ আয় 120। A তকৈ B 20 কম, আৰু প্ৰশ্নৰ ভিত্তি A ৰ আয়: (20/120) × 100 = 16.67। "
     "গতিকে B ৰ আয় 16.67% কম, 20% নহয়।"),
    # 21
    ("The student scored 180 and failed by 60, so the pass mark is 180 + 60 = 240. That 240 is 40 per cent of the "
     "maximum, so the maximum is 240 × 100/40 = 600. Checking: 40 per cent of 600 is 240.",
     "শিক্ষাৰ্থীয়ে 180 পাই 60 নম্বৰৰ ব্যৱধানত অনুত্তীৰ্ণ হ'ল, গতিকে উত্তীৰ্ণ নম্বৰ = 180 + 60 = 240। সেই 240 হ'ল "
     "সৰ্বোচ্চৰ 40%, গতিকে সৰ্বোচ্চ = 240 × 100/40 = 600। পৰীক্ষা: 600ৰ 40% = 240।"),
    # 22
    ("A reduction of 25 per cent leaves 75 per cent of the number, so 0.75 × n = 150. Dividing both sides by 0.75 "
     "gives n = 150/0.75 = 200. Checking: 25 per cent of 200 is 50, and 200 - 50 = 150.",
     "25% হ্ৰাসৰ পিছত সংখ্যাটোৰ 75% থাকে, গতিকে 0.75 × n = 150। দুয়োফালে 0.75 ৰে হৰণ কৰিলে n = 150/0.75 = 200। "
     "পৰীক্ষা: 200ৰ 25% = 50, আৰু 200 - 50 = 150।"),
    # 23
    ("Work from the inside out. Five per cent of 1000 is 1000 × 5/100 = 50, and then five per cent of that 50 is "
     "50 × 5/100 = 2.5. So the value is 2.5, not 25.",
     "ভিতৰৰ পৰা বাহিৰলৈ কৰা হয়। 1000ৰ 5% = 1000 × 5/100 = 50, আৰু তাৰ পিছত 50ৰ 5% = 50 × 5/100 = 2.5। গতিকে মান "
     "2.5, 25 নহয়।"),
    # 24
    ("The student fell short of the pass mark by 40 - 25 = 15 per cent, and that gap is 30 marks. So 15 per cent "
     "of the total is 30, and the total is 30 × 100/15 = 200. Checking: 40 per cent of 200 is 80, and 25 per cent "
     "is 50, a gap of 30.",
     "শিক্ষাৰ্থী উত্তীৰ্ণ নম্বৰৰ পৰা 40 - 25 = 15% কম পাইছে, আৰু সেই ব্যৱধান 30 নম্বৰ। গতিকে মুঠৰ 15% = 30, আৰু মুঠ "
     "= 30 × 100/15 = 200। পৰীক্ষা: 200ৰ 40% = 80, 25% = 50, ব্যৱধান 30।"),
    # 25
    ("After a 25 per cent rise the new price is 125 per cent of the old one. To keep the same expenditure the "
     "consumption must be scaled by 100/125, so the cut is (25/125) × 100 = 20 per cent, not 25 per cent.",
     "25% বৃদ্ধিৰ পিছত নতুন দাম পুৰণিৰ 125%। একেই খৰচ ৰাখিবলৈ ব্যৱহাৰ 100/125 অনুপাতত কমাব লাগে, গতিকে হ্ৰাস = "
     "(25/125) × 100 = 20%, 25% নহয়।"),
    # 26
    ("Multiplying by 100 moves the decimal point two places to the right: 0.06 × 100 = 6. So 0.06 is 6 per cent. "
     "The answers 0.6 per cent and 0.06 per cent come from moving the point only one place or none.",
     "১০০ ৰে পূৰণ কৰিলে দশমিক বিন্দু দুঠাই সোঁফালে যায়: 0.06 × 100 = 6। গতিকে 0.06 = 6%। 0.6% আৰু 0.06% উত্তৰ "
     "বিন্দু এঠাই বা একোঠাই নসৰকাকৈ পোৱা ভুল।"),
    # 27
    ("Thirty-three and one third per cent is exactly the fraction 1/3, because 100/3 divided by 100 is 1/3. So "
     "take one third of 300: 300 ÷ 3 = 100. The value is 100, not 90.",
     "তেৰে এশ শতাংশ = 33 1/3% = ঠিক 1/3, কাৰণ (100/3)/100 = 1/3। গতিকে 300ৰ এটা তৃতীয়াংশ লোৱা হয়: 300 ÷ 3 = 100। "
     "মান 100, 90 নহয়।"),
]
