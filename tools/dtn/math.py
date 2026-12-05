"""Section: Elementary Mathematics - 110 fresh bilingual questions."""
from .common import R


def rows():
    r = []
    A = r.append

    # ---- Arithmetic: percentages ----
    A(R("A shopkeeper marks an article at Rs 800 and gives a discount of 15 per cent. What is the selling price?",
        "এজন দোকানীয়ে এটা সামগ্ৰীৰ মূল্য 800 টকা লিখি 15 শতাংশ ৰেহাই দিয়ে। বিক্ৰী মূল্য কিমান?",
        [("Rs 680", "680 টকা"), ("Rs 700", "700 টকা"), ("Rs 720", "720 টকা"), ("Rs 660", "660 টকা")], 0,
        "15 per cent of 800 is 120, so the selling price is 800 - 120 = Rs 680.",
        "800 ৰ 15 শতাংশ = 120, সেয়ে বিক্ৰী মূল্য = 800 - 120 = 680 টকা।"))
    A(R("If the price of sugar rises by 25 per cent, by what per cent must a family reduce consumption to keep expenditure unchanged?",
        "চেনিৰ মূল্য 25 শতাংশ বৃদ্ধি হ'লে ব্যয় অপৰিৱৰ্তিত ৰাখিবলৈ এটা পৰিয়ালে খৰচ কিমান শতাংশ কমাব লাগিব?",
        [("20 per cent", "20 শতাংশ"), ("25 per cent", "25 শতাংশ"), ("15 per cent", "15 শতাংশ"), ("30 per cent", "30 শতাংশ")], 0,
        "Required reduction = 25/(100+25) x 100 = 20 per cent.",
        "প্ৰয়োজনীয় হ্ৰাস = 25/(100+25) x 100 = 20 শতাংশ।"))
    A(R("The population of a town increases by 10 per cent in the first year and 20 per cent in the second year. If the initial population was 5000, what is it after two years?",
        "এখন নগৰৰ জনসংখ্যা প্ৰথম বছৰত 10 শতাংশ আৰু দ্বিতীয় বছৰত 20 শতাংশ বৃদ্ধি পায়। আৰম্ভণিৰ জনসংখ্যা 5000 হ'লে দুবছৰৰ পিছত কিমান হব?",
        [("6600", "6600"), ("6500", "6500"), ("6000", "6000"), ("7200", "7200")], 0,
        "5000 x 1.10 x 1.20 = 6600.",
        "5000 x 1.10 x 1.20 = 6600।"))
    A(R("What is 37.5 per cent of 480?",
        "480 ৰ 37.5 শতাংশ কিমান?",
        [("180", "180"), ("160", "160"), ("200", "200"), ("240", "240")], 0,
        "37.5 per cent = 3/8, and 3/8 of 480 = 180.",
        "37.5 শতাংশ = 3/8, আৰু 480 ৰ 3/8 = 180।"))
    A(R("A student scored 450 marks out of 600. What is the percentage of marks obtained?",
        "এজন ছাত্ৰই 600 ৰ ভিতৰত 450 নম্বৰ পাইছে। পোৱা নম্বৰৰ শতকৰা হাৰ কিমান?",
        [("75 per cent", "75 শতাংশ"), ("70 per cent", "70 শতাংশ"), ("80 per cent", "80 শতাংশ"), ("72 per cent", "72 শতাংশ")], 0,
        "450/600 x 100 = 75 per cent.",
        "450/600 x 100 = 75 শতাংশ।"))
    A(R("An article bought for Rs 500 is sold for Rs 625. What is the profit percentage?",
        "500 টকাত কিনা এটা সামগ্ৰী 625 টকাত বিক্ৰী কৰা হয়। লাভৰ শতকৰা হাৰ কিমান?",
        [("25 per cent", "25 শতাংশ"), ("20 per cent", "20 শতাংশ"), ("30 per cent", "30 শতাংশ"), ("15 per cent", "15 শতাংশ")], 0,
        "Profit = 125, so profit percentage = 125/500 x 100 = 25 per cent.",
        "লাভ = 125, সেয়ে লাভৰ শতকৰা হাৰ = 125/500 x 100 = 25 শতাংশ।"))
    A(R("If a number is increased by 20 per cent and the result is 360, what was the original number?",
        "এটা সংখ্যা 20 শতাংশ বৃদ্ধি কৰিলে ফল 360 হয়। মূল সংখ্যাটো কিমান আছিল?",
        [("300", "300"), ("320", "320"), ("280", "280"), ("340", "340")], 0,
        "360/1.20 = 300.",
        "360/1.20 = 300।"))
    A(R("The price of an item falls from Rs 1200 to Rs 900. What is the percentage decrease?",
        "এটা সামগ্ৰীৰ মূল্য 1200 টকাৰ পৰা 900 টকালৈ কমে। শতকৰা হ্ৰাস কিমান?",
        [("25 per cent", "25 শতাংশ"), ("20 per cent", "20 শতাংশ"), ("30 per cent", "30 শতাংশ"), ("33 per cent", "33 শতাংশ")], 0,
        "Decrease = 300, so percentage decrease = 300/1200 x 100 = 25 per cent.",
        "হ্ৰাস = 300, সেয়ে শতকৰা হ্ৰাস = 300/1200 x 100 = 25 শতাংশ।"))
    A(R("In an examination, 35 per cent of candidates failed and 650 passed. How many candidates appeared?",
        "এখন পৰীক্ষাত 35 শতাংশ প্ৰাৰ্থী অনুত্তীৰ্ণ হ'ল আৰু 650 জন উত্তীৰ্ণ হ'ল। মুঠ কিমান প্ৰাৰ্থীয়ে পৰীক্ষা দিছিল?",
        [("1000", "1000"), ("950", "950"), ("1100", "1100"), ("1200", "1200")], 0,
        "Pass percentage is 65, and 650/0.65 = 1000.",
        "উত্তীৰ্ণৰ শতকৰা হাৰ 65, আৰু 650/0.65 = 1000।"))
    A(R("Two numbers are 20 per cent and 50 per cent more than a third number. What is the ratio of the first to the second?",
        "দুটা সংখ্যা তৃতীয় এটা সংখ্যাতকৈ ক্ৰমে 20 শতাংশ আৰু 50 শতাংশ বেছি। প্ৰথম আৰু দ্বিতীয়ৰ অনুপাত কিমান?",
        [("4 : 5", "4 : 5"), ("2 : 5", "2 : 5"), ("5 : 4", "5 : 4"), ("3 : 5", "3 : 5")], 0,
        "The numbers are 1.20x and 1.50x, so the ratio is 120 : 150 = 4 : 5.",
        "সংখ্যাদুটা 1.20x আৰু 1.50x, সেয়ে অনুপাত 120 : 150 = 4 : 5।"))

    # ---- Arithmetic: ratio & proportion ----
    A(R("Rs 1200 is divided among three friends in the ratio 2 : 3 : 5. What is the largest share?",
        "1200 টকা তিনিজন বন্ধুৰ মাজত 2 : 3 : 5 অনুপাতত ভাগ কৰা হয়। আটাইতকৈ ডাঙৰ অংশ কিমান?",
        [("Rs 600", "600 টকা"), ("Rs 500", "500 টকা"), ("Rs 400", "400 টকা"), ("Rs 360", "360 টকা")], 0,
        "Total parts = 10, so the largest share is 5/10 x 1200 = Rs 600.",
        "মুঠ অংশ = 10, সেয়ে ডাঙৰ অংশ = 5/10 x 1200 = 600 টকা।"))
    A(R("If 8 workers can complete a job in 12 days, how many days will 6 workers take to do the same job?",
        "8 জন শ্ৰমিকে এটা কাম 12 দিনত সম্পূৰ্ণ কৰিব পাৰে। একে কাম 6 জন শ্ৰমিকে কিমান দিনত কৰিব?",
        [("16", "16"), ("14", "14"), ("18", "18"), ("20", "20")], 0,
        "8 x 12 = 6 x d, so d = 96/6 = 16 days.",
        "8 x 12 = 6 x d, সেয়ে d = 96/6 = 16 দিন।"))
    A(R("The ratio of the ages of a father and son is 7 : 2. If the son is 12 years old, how old is the father?",
        "এজন পিতৃ আৰু পুত্ৰৰ বয়সৰ অনুপাত 7 : 2। পুত্ৰৰ বয়স 12 বছৰ হ'লে পিতৃৰ বয়স কিমান?",
        [("42 years", "42 বছৰ"), ("40 years", "40 বছৰ"), ("35 years", "35 বছৰ"), ("45 years", "45 বছৰ")], 0,
        "12/2 = 6, so the father is 7 x 6 = 42 years old.",
        "12/2 = 6, সেয়ে পিতৃৰ বয়স 7 x 6 = 42 বছৰ।"))
    A(R("A sum of money is divided between A and B in the ratio 3 : 7. If B gets Rs 280 more than A, what is the total sum?",
        "এখন ধন A আৰু B ৰ মাজত 3 : 7 অনুপাতত ভাগ কৰা হয়। B য়ে A তকৈ 280 টকা বেছি পায়। মুঠ ধন কিমান?",
        [("Rs 700", "700 টকা"), ("Rs 600", "600 টকা"), ("Rs 800", "800 টকা"), ("Rs 560", "560 টকা")], 0,
        "The difference of 4 parts is Rs 280, so 1 part is Rs 70 and the total is 10 x 70 = Rs 700.",
        "4 অংশৰ পাৰ্থক্য 280 টকা, সেয়ে 1 অংশ 70 টকা আৰু মুঠ 10 x 70 = 700 টকা।"))
    A(R("If 5 men earn Rs 1500 in 6 days, how much will 8 men earn in 10 days at the same rate?",
        "5 জন মানুহে 6 দিনত 1500 টকা উপাৰ্জন কৰে। একে হাৰত 8 জনে 10 দিনত কিমান উপাৰ্জন কৰিব?",
        [("Rs 4000", "4000 টকা"), ("Rs 3600", "3600 টকা"), ("Rs 4200", "4200 টকা"), ("Rs 4500", "4500 টকা")], 0,
        "Per man per day = 1500/(5x6) = 50, so 8x10x50 = Rs 4000.",
        "জন-দিন প্ৰতি = 1500/(5x6) = 50, সেয়ে 8x10x50 = 4000 টকা।"))
    A(R("A map has a scale of 1 cm to 5 km. Two towns are 7 cm apart on the map. What is the actual distance?",
        "এখন মেপৰ মাপ 1 ছেমি = 5 কিমি। মেপত দুখন নগৰৰ দূৰত্ব 7 ছেমি। প্ৰকৃত দূৰত্ব কিমান?",
        [("35 km", "35 কিমি"), ("30 km", "30 কিমি"), ("40 km", "40 কিমি"), ("25 km", "25 কিমি")], 0,
        "7 x 5 = 35 km.",
        "7 x 5 = 35 কিমি।"))
    A(R("What number must be added to each term of 3 : 5 to make it 5 : 7?",
        "3 : 5 ৰ প্ৰতিটো পদত কিমান যোগ কৰিলে অনুপাত 5 : 7 হব?",
        [("1", "1"), ("2", "2"), ("3", "3"), ("4", "4")], 0,
        "(3+x)/(5+x) = 5/7 gives x = 1.",
        "(3+x)/(5+x) = 5/7 ৰ পৰা x = 1।"))
    A(R("A and B share profits in the ratio 4 : 5. If the total profit is Rs 2700, what is A's share?",
        "A আৰু B য়ে 4 : 5 অনুপাতত লাভ ভাগ কৰে। মুঠ লাভ 2700 টকা হ'লে A ৰ অংশ কিমান?",
        [("Rs 1200", "1200 টকা"), ("Rs 1500", "1500 টকা"), ("Rs 1000", "1000 টকা"), ("Rs 1350", "1350 টকা")], 0,
        "A's share = 4/9 x 2700 = Rs 1200.",
        "A ৰ অংশ = 4/9 x 2700 = 1200 টকা।"))
    A(R("The present ages of two persons are in the ratio 5 : 4. After 6 years the ratio becomes 3 : 2. What is the present age of the elder?",
        "দুজন ব্যক্তিৰ বৰ্তমান বয়সৰ অনুপাত 5 : 4। 6 বছৰৰ পিছত অনুপাত 3 : 2 হয়। ডাঙৰজনৰ বৰ্তমান বয়স কিমান?",
        [("30 years", "30 বছৰ"), ("25 years", "25 বছৰ"), ("35 years", "35 বছৰ"), ("40 years", "40 বছৰ")], 0,
        "Solving (5x+6)/(4x+6) = 3/2 gives x = 6, so the elder is 30.",
        "(5x+6)/(4x+6) = 3/2 ৰ পৰা x = 6, সেয়ে ডাঙৰজন 30।"))

    # ---- Arithmetic: averages ----
    A(R("The average of five numbers is 24. If four of them are 20, 22, 26 and 28, what is the fifth number?",
        "পাঁচটা সংখ্যাৰ গড় 24। চাৰিটা 20, 22, 26 আৰু 28 হ'লে পঞ্চমটো কিমান?",
        [("24", "24"), ("22", "22"), ("26", "26"), ("30", "30")], 0,
        "Sum = 5 x 24 = 120; the four add to 96, so the fifth is 24.",
        "যোগফল = 5 x 24 = 120; চাৰিটাৰ যোগফল 96, সেয়ে পঞ্চমটো 24।"))
    A(R("The average age of 12 students is 15 years. When the teacher's age is included, the average becomes 16 years. What is the teacher's age?",
        "12 জন ছাত্ৰৰ গড় বয়স 15 বছৰ। শিক্ষকৰ বয়স ধৰিলে গড় 16 বছৰ হয়। শিক্ষকৰ বয়স কিমান?",
        [("28 years", "28 বছৰ"), ("27 years", "27 বছৰ"), ("30 years", "30 বছৰ"), ("32 years", "32 বছৰ")], 0,
        "New sum = 13 x 16 = 208, old sum = 12 x 15 = 180, so the teacher is 28.",
        "নতুন যোগফল = 13 x 16 = 208, পুৰণি যোগফল = 12 x 15 = 180, সেয়ে শিক্ষক 28 বছৰ।"))
    A(R("What is the average of the first ten natural numbers?",
        "প্ৰথম দহটা স্বাভাৱিক সংখ্যাৰ গড় কিমান?",
        [("5.5", "5.5"), ("5", "5"), ("6", "6"), ("6.5", "6.5")], 0,
        "Average = (1+10)/2 = 5.5.",
        "গড় = (1+10)/2 = 5.5।"))
    A(R("The average of 6 observations is 18. A seventh observation of 32 is added. What is the new average?",
        "6 টা পৰ্যবেক্ষণৰ গড় 18। 32 মানৰ সপ্তম এটা পৰ্যবেক্ষণ যোগ কৰা হয়। নতুন গড় কিমান?",
        [("20", "20"), ("19", "19"), ("21", "21"), ("22", "22")], 0,
        "New sum = 108 + 32 = 140 over 7, giving 20.",
        "নতুন যোগফল = 108 + 32 = 140, 7 ৰ ওপৰত, সেয়ে 20।"))
    A(R("A batsman scores 45, 60, 30 and 65 in four innings. What is his average score?",
        "এজন বেটছমেনে চাৰিটা ইনিংছত 45, 60, 30 আৰু 65 ৰান কৰে। তেওঁৰ গড় ৰান কিমান?",
        [("50", "50"), ("48", "48"), ("52", "52"), ("55", "55")], 0,
        "Sum = 200, and 200/4 = 50.",
        "যোগফল = 200, আৰু 200/4 = 50।"))
    A(R("The average weight of 10 boys is 40 kg. If one boy of 55 kg leaves the group, what is the new average?",
        "10 জন ল'ৰাৰ গড় ওজন 40 কেজি। 55 কেজি ওজনৰ এজন ল'ৰা গোট এৰি গ'লে নতুন গড় কিমান?",
        [("38.33 kg", "38.33 কেজি"), ("38 kg", "38 কেজি"), ("39 kg", "39 কেজি"), ("37.5 kg", "37.5 কেজি")], 0,
        "New sum = 400 - 55 = 345 over 9, giving 38.33 kg.",
        "নতুন যোগফল = 400 - 55 = 345, 9 ৰ ওপৰত, সেয়ে 38.33 কেজি।"))
    A(R("The average of 3 numbers is 20. If two of them are 15 and 25, what is the third?",
        "3 টা সংখ্যাৰ গড় 20। দুটা 15 আৰু 25 হ'লে তৃতীয়টো কিমান?",
        [("20", "20"), ("18", "18"), ("22", "22"), ("24", "24")], 0,
        "Sum = 60; 60 - 40 = 20.",
        "যোগফল = 60; 60 - 40 = 20।"))
    A(R("The average of 11 results is 50. The average of the first six is 49 and of the last six is 52. What is the sixth result?",
        "11 টা ফলাফলৰ গড় 50। প্ৰথম ছটাৰ গড় 49 আৰু শেষৰ ছটাৰ গড় 52। ষষ্ঠ ফলাফলটো কিমান?",
        [("56", "56"), ("55", "55"), ("58", "58"), ("60", "60")], 0,
        "6x49 + 6x52 - 11x50 = 294 + 312 - 550 = 56.",
        "6x49 + 6x52 - 11x50 = 294 + 312 - 550 = 56।"))
    A(R("Find the average of all even numbers between 1 and 21.",
        "1 আৰু 21 ৰ মাজৰ আটাইবোৰ যুগ্ম সংখ্যাৰ গড় নিৰ্ণয় কৰক।",
        [("11", "11"), ("10", "10"), ("12", "12"), ("13", "13")], 0,
        "The even numbers 2 to 20 have an average of 11.",
        "2 ৰ পৰা 20 লৈকে যুগ্ম সংখ্যাৰ গড় 11।"))

    # ---- Arithmetic: profit & loss, SI/CI ----
    A(R("What is the simple interest on Rs 5000 at 8 per cent per annum for 3 years?",
        "5000 টকাৰ ওপৰত বছৰি 8 শতাংশ হাৰত 3 বছৰৰ সৰল সুত কিমান?",
        [("Rs 1200", "1200 টকা"), ("Rs 1000", "1000 টকা"), ("Rs 1500", "1500 টকা"), ("Rs 1300", "1300 টকা")], 0,
        "SI = 5000 x 8 x 3 / 100 = Rs 1200.",
        "সৰল সুত = 5000 x 8 x 3 / 100 = 1200 টকা।"))
    A(R("A sum becomes Rs 6600 in 2 years at 10 per cent simple interest per annum. What was the principal?",
        "এখন ধন বছৰি 10 শতাংশ সৰল সুতত 2 বছৰত 6600 টকা হয়। মূলধন কিমান আছিল?",
        [("Rs 5500", "5500 টকা"), ("Rs 6000", "6000 টকা"), ("Rs 5000", "5000 টকা"), ("Rs 5200", "5200 টকা")], 0,
        "Principal x 1.20 = 6600, so the principal is Rs 5500.",
        "মূলধন x 1.20 = 6600, সেয়ে মূলধন 5500 টকা।"))
    A(R("At what rate per cent per annum will Rs 4000 yield Rs 800 as simple interest in 4 years?",
        "বছৰি কিমান শতাংশ হাৰত 4000 টকাই 4 বছৰত 800 টকা সৰল সুত দিব?",
        [("5 per cent", "5 শতাংশ"), ("4 per cent", "4 শতাংশ"), ("6 per cent", "6 শতাংশ"), ("8 per cent", "8 শতাংশ")], 0,
        "Rate = 800 x 100 / (4000 x 4) = 5 per cent.",
        "হাৰ = 800 x 100 / (4000 x 4) = 5 শতাংশ।"))
    A(R("What is the compound interest on Rs 2000 at 10 per cent per annum for 2 years?",
        "2000 টকাৰ ওপৰত বছৰি 10 শতাংশ হাৰত 2 বছৰৰ চক্ৰবৃদ্ধি সুত কিমান?",
        [("Rs 420", "420 টকা"), ("Rs 400", "400 টকা"), ("Rs 440", "440 টকা"), ("Rs 380", "380 টকা")], 0,
        "Amount = 2000 x 1.21 = 2420, so CI = Rs 420.",
        "পৰিমাণ = 2000 x 1.21 = 2420, সেয়ে চক্ৰবৃদ্ধি সুত = 420 টকা।"))
    A(R("A man sells two articles at Rs 500 each, one at a gain of 25 per cent and the other at a loss of 25 per cent. What is his overall result?",
        "এজনে দুটা সামগ্ৰী প্ৰতিটো 500 টকাত বিক্ৰী কৰে, এটাত 25 শতাংশ লাভ আৰু আনটোত 25 শতাংশ লোকচান হয়। মুঠ ফলাফল কি?",
        [("A loss of 6.25 per cent", "6.25 শতাংশ লোকচান"), ("No profit no loss", "লাভ-লোকচান নাই"), ("A profit of 6.25 per cent", "6.25 শতাংশ লাভ"), ("A loss of 5 per cent", "5 শতাংশ লোকচান")], 0,
        "Equal selling prices with equal gain and loss per cent always give a net loss of (25^2/100) = 6.25 per cent.",
        "সমান বিক্ৰী মূল্য আৰু সমান লাভ-লোকচান শতাংশত সদায় (25^2/100) = 6.25 শতাংশ নিট লোকচান হয়।"))
    A(R("The cost price of 20 articles equals the selling price of 16 articles. What is the profit percentage?",
        "20 টা সামগ্ৰীৰ ক্ৰয় মূল্য 16 টা সামগ্ৰীৰ বিক্ৰী মূল্যৰ সমান। লাভৰ শতকৰা হাৰ কিমান?",
        [("25 per cent", "25 শতাংশ"), ("20 per cent", "20 শতাংশ"), ("16 per cent", "16 শতাংশ"), ("30 per cent", "30 শতাংশ")], 0,
        "Profit = 4/16 x 100 = 25 per cent.",
        "লাভ = 4/16 x 100 = 25 শতাংশ।"))
    A(R("By selling a watch for Rs 1140 a man loses 5 per cent. What was the cost price?",
        "এটা ঘড়ী 1140 টকাত বিক্ৰী কৰি এজনে 5 শতাংশ লোকচান কৰে। ক্ৰয় মূল্য কিমান আছিল?",
        [("Rs 1200", "1200 টকা"), ("Rs 1250", "1250 টকা"), ("Rs 1150", "1150 টকা"), ("Rs 1300", "1300 টকা")], 0,
        "Cost = 1140/0.95 = Rs 1200.",
        "ক্ৰয় মূল্য = 1140/0.95 = 1200 টকা।"))
    A(R("What sum of money will amount to Rs 1210 in 2 years at 10 per cent compound interest?",
        "বছৰি 10 শতাংশ চক্ৰবৃদ্ধি সুতত কিমান ধনে 2 বছৰত 1210 টকা হব?",
        [("Rs 1000", "1000 টকা"), ("Rs 1100", "1100 টকা"), ("Rs 1050", "1050 টকা"), ("Rs 1150", "1150 টকা")], 0,
        "Principal = 1210/1.21 = Rs 1000.",
        "মূলধন = 1210/1.21 = 1000 টকা।"))
    A(R("A shopkeeper allows a discount of 10 per cent and still makes a profit of 20 per cent. If the marked price is Rs 400, what is the cost price?",
        "এজন দোকানীয়ে 10 শতাংশ ৰেহাই দিয়েও 20 শতাংশ লাভ কৰে। চিহ্নিত মূল্য 400 টকা হ'লে ক্ৰয় মূল্য কিমান?",
        [("Rs 300", "300 টকা"), ("Rs 320", "320 টকা"), ("Rs 350", "350 টকা"), ("Rs 360", "360 টকা")], 0,
        "Selling price = 360, and cost = 360/1.20 = Rs 300.",
        "বিক্ৰী মূল্য = 360, আৰু ক্ৰয় মূল্য = 360/1.20 = 300 টকা।"))
    A(R("The difference between compound interest and simple interest on a sum for 2 years at 5 per cent is Rs 25. What is the sum?",
        "এখন ধনৰ 2 বছৰত 5 শতাংশ হাৰত চক্ৰবৃদ্ধি আৰু সৰল সুতৰ পাৰ্থক্য 25 টকা। ধনখন কিমান?",
        [("Rs 10000", "10000 টকা"), ("Rs 5000", "5000 টকা"), ("Rs 8000", "8000 টকা"), ("Rs 12000", "12000 টকা")], 0,
        "Difference = P(5/100)^2 = 25, so P = Rs 10000.",
        "পাৰ্থক্য = P(5/100)^2 = 25, সেয়ে P = 10000 টকা।"))

    # ---- Arithmetic: time, speed & work ----
    A(R("A train covers 360 km in 4 hours. What is its speed in metres per second?",
        "এখন ৰেলগাড়ীয়ে 4 ঘণ্টাত 360 কিমি অতিক্ৰম কৰে। ইয়াৰ গতি প্ৰতি ছেকেণ্ডত কিমান মিটাৰ?",
        [("25 m/s", "25 মি/ছে"), ("20 m/s", "20 মি/ছে"), ("30 m/s", "30 মি/ছে"), ("15 m/s", "15 মি/ছে")], 0,
        "90 km/h x 5/18 = 25 m/s.",
        "90 কিমি/ঘণ্টা x 5/18 = 25 মি/ছে।"))
    A(R("A can do a piece of work in 10 days and B in 15 days. Working together, in how many days will they finish it?",
        "A এ এটা কাম 10 দিনত আৰু B এ 15 দিনত কৰিব পাৰে। একেলগে কাম কৰিলে কিমান দিনত শেষ কৰিব?",
        [("6 days", "6 দিন"), ("5 days", "5 দিন"), ("7 days", "7 দিন"), ("8 days", "8 দিন")], 0,
        "Combined rate = 1/10 + 1/15 = 1/6, so 6 days.",
        "সংযুক্ত হাৰ = 1/10 + 1/15 = 1/6, সেয়ে 6 দিন।"))
    A(R("A car travels at 60 km/h for 2 hours and then at 80 km/h for 3 hours. What is the average speed for the whole journey?",
        "এখন গাড়ীয়ে 2 ঘণ্টা 60 কিমি/ঘণ্টা আৰু তাৰপিছত 3 ঘণ্টা 80 কিমি/ঘণ্টা গতিত চলে। গোটেই যাত্ৰাৰ গড় গতি কিমান?",
        [("72 km/h", "72 কিমি/ঘণ্টা"), ("70 km/h", "70 কিমি/ঘণ্টা"), ("75 km/h", "75 কিমি/ঘণ্টা"), ("68 km/h", "68 কিমি/ঘণ্টা")], 0,
        "Distance = 120 + 240 = 360 over 5 hours = 72 km/h.",
        "দূৰত্ব = 120 + 240 = 360, 5 ঘণ্টাত = 72 কিমি/ঘণ্টা।"))
    A(R("If 6 men and 8 boys together can do a job in 10 days, and 26 men and 48 boys can do it in 2 days, in how many days can 15 men and 20 boys do it?",
        "6 জন মানুহ আৰু 8 জন ল'ৰাই একেলগে এটা কাম 10 দিনত কৰে, আৰু 26 জন মানুহ আৰু 48 জন ল'ৰাই 2 দিনত কৰে। 15 জন মানুহ আৰু 20 জন ল'ৰাই কিমান দিনত কৰিব?",
        [("4 days", "4 দিন"), ("5 days", "5 দিন"), ("3 days", "3 দিন"), ("6 days", "6 দিন")], 0,
        "Solving the equations gives 1 man = 2 boys, and the work takes 4 days.",
        "সমীকৰণ সমাধান কৰিলে 1 মানুহ = 2 ল'ৰা পোৱা যায়, আৰু কামটো 4 দিনত হয়।"))
    A(R("A train 150 metres long crosses a pole in 15 seconds. What is its speed?",
        "150 মিটাৰ দীঘল এখন ৰেলগাড়ীয়ে এটা খুঁটা 15 ছেকেণ্ডত অতিক্ৰম কৰে। ইয়াৰ গতি কিমান?",
        [("36 km/h", "36 কিমি/ঘণ্টা"), ("30 km/h", "30 কিমি/ঘণ্টা"), ("40 km/h", "40 কিমি/ঘণ্টা"), ("45 km/h", "45 কিমি/ঘণ্টা")], 0,
        "Speed = 150/15 = 10 m/s = 36 km/h.",
        "গতি = 150/15 = 10 মি/ছে = 36 কিমি/ঘণ্টা।"))
    A(R("Pipe A fills a tank in 12 hours and pipe B in 18 hours. If both are opened together, in how many hours will the tank be full?",
        "পাইপ A এ এটা টেংকি 12 ঘণ্টাত আৰু পাইপ B এ 18 ঘণ্টাত ভৰ্তি কৰে। দুয়ো একেলগে খুলিলে কিমান ঘণ্টাত টেংকি ভৰ্তি হব?",
        [("7.2 hours", "7.2 ঘণ্টা"), ("7 hours", "7 ঘণ্টা"), ("8 hours", "8 ঘণ্টা"), ("6.5 hours", "6.5 ঘণ্টা")], 0,
        "Combined rate = 1/12 + 1/18 = 5/36, giving 36/5 = 7.2 hours.",
        "সংযুক্ত হাৰ = 1/12 + 1/18 = 5/36, সেয়ে 36/5 = 7.2 ঘণ্টা।"))
    A(R("A man walking at 5 km/h covers a distance in 3 hours. How long will he take at 6 km/h?",
        "5 কিমি/ঘণ্টা গতিত খোজ কাঢ়ি এজনে 3 ঘণ্টাত এটা দূৰত্ব অতিক্ৰম কৰে। 6 কিমি/ঘণ্টা গতিত কিমান সময় লাগিব?",
        [("2.5 hours", "2.5 ঘণ্টা"), ("2 hours", "2 ঘণ্টা"), ("3 hours", "3 ঘণ্টা"), ("2.75 hours", "2.75 ঘণ্টা")], 0,
        "Distance = 15 km, and 15/6 = 2.5 hours.",
        "দূৰত্ব = 15 কিমি, আৰু 15/6 = 2.5 ঘণ্টা।"))
    A(R("A and B together can complete a work in 8 days. A alone can do it in 12 days. In how many days can B alone do it?",
        "A আৰু B একেলগে এটা কাম 8 দিনত কৰে। A অকলে 12 দিনত কৰে। B অকলে কিমান দিনত কৰিব?",
        [("24 days", "24 দিন"), ("20 days", "20 দিন"), ("18 days", "18 দিন"), ("16 days", "16 দিন")], 0,
        "B's rate = 1/8 - 1/12 = 1/24, so 24 days.",
        "B ৰ হাৰ = 1/8 - 1/12 = 1/24, সেয়ে 24 দিন।"))
    A(R("A boat covers 24 km downstream in 3 hours and the same distance upstream in 4 hours. What is the speed of the stream?",
        "এখন নাওৱে 3 ঘণ্টাত 24 কিমি সোঁতেৰে আৰু 4 ঘণ্টাত একে দূৰত্ব বাটেৰে যায়। সুঁতিৰ গতি কিমান?",
        [("1 km/h", "1 কিমি/ঘণ্টা"), ("2 km/h", "2 কিমি/ঘণ্টা"), ("3 km/h", "3 কিমি/ঘণ্টা"), ("1.5 km/h", "1.5 কিমি/ঘণ্টা")], 0,
        "Downstream 8, upstream 6, so the stream speed is (8-6)/2 = 1 km/h.",
        "সোঁতেৰে 8, বাটেৰে 6, সেয়ে সুঁতিৰ গতি (8-6)/2 = 1 কিমি/ঘণ্টা।"))
    A(R("Two trains 120 m and 180 m long run in the same direction at 50 km/h and 32 km/h. How long do they take to cross each other?",
        "120 মি আৰু 180 মি দীঘল দুখন ৰেলগাড়ী একে দিশত 50 কিমি/ঘণ্টা আৰু 32 কিমি/ঘণ্টা গতিত যায়। ইটোৱে সিটো অতিক্ৰম কৰিবলৈ কিমান সময় লয়?",
        [("60 seconds", "60 ছেকেণ্ড"), ("50 seconds", "50 ছেকেণ্ড"), ("72 seconds", "72 ছেকেণ্ড"), ("45 seconds", "45 ছেকেণ্ড")], 0,
        "Relative speed 18 km/h = 5 m/s, and 300/5 = 60 seconds.",
        "আপেক্ষিক গতি 18 কিমি/ঘণ্টা = 5 মি/ছে, আৰু 300/5 = 60 ছেকেণ্ড।"))

    # ---- Arithmetic: numbers ----
    A(R("What is the least number that must be added to 2500 to make it divisible by 17?",
        "2500 ত কিমান ন্যূনতম সংখ্যা যোগ কৰিলে ই 17 ৰে বিভাজ্য হব?",
        [("16", "16"), ("15", "15"), ("14", "14"), ("13", "13")], 0,
        "2500 = 17 x 147 + 1, so 16 must be added.",
        "2500 = 17 x 147 + 1, সেয়ে 16 যোগ কৰিব লাগিব।"))
    A(R("The sum of the squares of the first five natural numbers is what?",
        "প্ৰথম পাঁচটা স্বাভাৱিক সংখ্যাৰ বৰ্গৰ যোগফল কিমান?",
        [("55", "55"), ("50", "50"), ("60", "60"), ("45", "45")], 0,
        "1 + 4 + 9 + 16 + 25 = 55.",
        "1 + 4 + 9 + 16 + 25 = 55।"))
    A(R("What is the greatest number that divides 36 and 60 exactly?",
        "36 আৰু 60 ক নিখুঁতভাৱে বিভাজন কৰা আটাইতকৈ ডাঙৰ সংখ্যা কোনটো?",
        [("12", "12"), ("6", "6"), ("18", "18"), ("24", "24")], 0,
        "The HCF of 36 and 60 is 12.",
        "36 আৰু 60 ৰ গ.সা.গু. 12।"))
    A(R("What is the smallest number divisible by 4, 6 and 8?",
        "4, 6 আৰু 8 ৰে বিভাজ্য আটাইতকৈ সৰু সংখ্যা কোনটো?",
        [("24", "24"), ("48", "48"), ("12", "12"), ("36", "36")], 0,
        "The LCM of 4, 6 and 8 is 24.",
        "4, 6 আৰু 8 ৰ ল.সা.গু. 24।"))
    A(R("Among 97, 91, 87 and 93, which one is a prime number?",
        "97, 91, 87 আৰু 93 ৰ ভিতৰত কোনটো মৌলিক সংখ্যা?",
        [("97", "97"), ("91", "91"), ("87", "87"), ("93", "93")], 0,
        "97 has no factor other than 1 and itself, so it is prime.",
        "97 ৰ 1 আৰু নিজৰ বাহিৰে আন কোনো উৎপাদক নাই, সেয়ে ই মৌলিক।"))
    A(R("The sum of three consecutive even numbers is 84. What is the largest of them?",
        "তিনিটা ক্ৰমিক যুগ্ম সংখ্যাৰ যোগফল 84। আটাইতকৈ ডাঙৰটো কিমান?",
        [("30", "30"), ("28", "28"), ("32", "32"), ("26", "26")], 0,
        "The numbers are 26, 28 and 30, so the largest is 30.",
        "সংখ্যাকেইটা 26, 28 আৰু 30, সেয়ে ডাঙৰটো 30।"))
    A(R("What is the value of 15 per cent of 15 per cent of 1500?",
        "1500 ৰ 15 শতাংশৰ 15 শতাংশ কিমান?",
        [("33.75", "33.75"), ("30", "30"), ("37.5", "37.5"), ("22.5", "22.5")], 0,
        "0.15 x 0.15 x 1500 = 33.75.",
        "0.15 x 0.15 x 1500 = 33.75।"))
    A(R("A number when divided by 7 leaves a remainder of 5. What is the remainder when three times the number is divided by 7?",
        "এটা সংখ্যাক 7 ৰে হৰণ কৰিলে ভাগশেষ 5 থাকে। সংখ্যাটোৰ তিনিগুণক 7 ৰে হৰণ কৰিলে ভাগশেষ কিমান হব?",
        [("1", "1"), ("2", "2"), ("5", "5"), ("3", "3")], 0,
        "3 x 5 = 15, and 15 mod 7 = 1.",
        "3 x 5 = 15, আৰু 15 mod 7 = 1।"))
    A(R("The product of two numbers is 1200 and their HCF is 10. What is their LCM?",
        "দুটা সংখ্যাৰ গুণফল 1200 আৰু গ.সা.গু. 10। ল.সা.গু. কিমান?",
        [("120", "120"), ("100", "100"), ("140", "140"), ("60", "60")], 0,
        "LCM = product/HCF = 1200/10 = 120.",
        "ল.সা.গু. = গুণফল/গ.সা.গু. = 1200/10 = 120।"))
    A(R("How many prime numbers are there between 20 and 40?",
        "20 আৰু 40 ৰ মাজত কিমানটা মৌলিক সংখ্যা আছে?",
        [("Four", "চাৰিটা"), ("Three", "তিনিটা"), ("Five", "পাঁচটা"), ("Six", "ছটা")], 0,
        "They are 23, 29, 31 and 37, that is four.",
        "সেইবোৰ হ'ল 23, 29, 31 আৰু 37, অৰ্থাৎ চাৰিটা।"))

    # ---- Algebra & geometry ----
    A(R("If x + 5 = 12, what is the value of 2x - 3?",
        "x + 5 = 12 হ'লে 2x - 3 ৰ মান কিমান?",
        [("11", "11"), ("9", "9"), ("13", "13"), ("15", "15")], 0,
        "x = 7, so 2x - 3 = 11.",
        "x = 7, সেয়ে 2x - 3 = 11।"))
    A(R("What is the area of a rectangle 12 cm long and 7 cm wide?",
        "12 ছেমি দীঘল আৰু 7 ছেমি বহল এটা আয়তৰ কালি কিমান?",
        [("84 square cm", "84 বৰ্গ ছেমি"), ("72 square cm", "72 বৰ্গ ছেমি"), ("96 square cm", "96 বৰ্গ ছেমি"), ("78 square cm", "78 বৰ্গ ছেমি")], 0,
        "Area = 12 x 7 = 84 square cm.",
        "কালি = 12 x 7 = 84 বৰ্গ ছেমি।"))
    A(R("The perimeter of a square is 48 cm. What is its area?",
        "এটা বৰ্গৰ পৰিসীমা 48 ছেমি। ইয়াৰ কালি কিমান?",
        [("144 square cm", "144 বৰ্গ ছেমি"), ("128 square cm", "128 বৰ্গ ছেমি"), ("156 square cm", "156 বৰ্গ ছেমি"), ("196 square cm", "196 বৰ্গ ছেমি")], 0,
        "Side = 12 cm, so area = 144 square cm.",
        "বাহু = 12 ছেমি, সেয়ে কালি = 144 বৰ্গ ছেমি।"))
    A(R("The angles of a triangle are in the ratio 1 : 2 : 3. What is the largest angle?",
        "এটা ত্ৰিভুজৰ কোণবোৰ 1 : 2 : 3 অনুপাতত আছে। আটাইতকৈ ডাঙৰ কোণটো কিমান?",
        [("90 degrees", "90 ডিগ্ৰী"), ("60 degrees", "60 ডিগ্ৰী"), ("80 degrees", "80 ডিগ্ৰী"), ("120 degrees", "120 ডিগ্ৰী")], 0,
        "The angles are 30, 60 and 90 degrees.",
        "কোণবোৰ 30, 60 আৰু 90 ডিগ্ৰী।"))
    A(R("What is the circumference of a circle of radius 7 cm, taking pi as 22/7?",
        "ব্যাসাৰ্ধ 7 ছেমি হোৱা এটা বৃত্তৰ পৰিধি কিমান, pi = 22/7 ধৰি?",
        [("44 cm", "44 ছেমি"), ("22 cm", "22 ছেমি"), ("154 cm", "154 ছেমি"), ("49 cm", "49 ছেমি")], 0,
        "Circumference = 2 x 22/7 x 7 = 44 cm.",
        "পৰিধি = 2 x 22/7 x 7 = 44 ছেমি।"))
    A(R("If 3x - 7 = 14, what is the value of x?",
        "3x - 7 = 14 হ'লে x ৰ মান কিমান?",
        [("7", "7"), ("5", "5"), ("6", "6"), ("8", "8")], 0,
        "3x = 21, so x = 7.",
        "3x = 21, সেয়ে x = 7।"))
    A(R("The sum of the interior angles of a quadrilateral is what?",
        "চতুৰ্ভুজৰ অন্তঃকোণবোৰৰ যোগফল কিমান?",
        [("360 degrees", "360 ডিগ্ৰী"), ("180 degrees", "180 ডিগ্ৰী"), ("540 degrees", "540 ডিগ্ৰী"), ("270 degrees", "270 ডিগ্ৰী")], 0,
        "The interior angles of a quadrilateral add up to 360 degrees.",
        "চতুৰ্ভুজৰ অন্তঃকোণবোৰৰ যোগফল 360 ডিগ্ৰী।"))
    A(R("What is the volume of a cube of side 5 cm?",
        "5 ছেমি বাহুৰ এটা ঘনকৰ আয়তন কিমান?",
        [("125 cubic cm", "125 ঘন ছেমি"), ("25 cubic cm", "25 ঘন ছেমি"), ("150 cubic cm", "150 ঘন ছেমি"), ("100 cubic cm", "100 ঘন ছেমি")], 0,
        "Volume = 5^3 = 125 cubic cm.",
        "আয়তন = 5^3 = 125 ঘন ছেমি।"))
    A(R("If a : b = 2 : 3 and b : c = 4 : 5, what is a : c?",
        "a : b = 2 : 3 আৰু b : c = 4 : 5 হ'লে a : c কিমান?",
        [("8 : 15", "8 : 15"), ("2 : 5", "2 : 5"), ("3 : 5", "3 : 5"), ("6 : 15", "6 : 15")], 0,
        "a : c = (2x4) : (3x5) = 8 : 15.",
        "a : c = (2x4) : (3x5) = 8 : 15।"))
    A(R("The average of a number and its reciprocal is 1 for which number?",
        "এটা সংখ্যা আৰু ইয়াৰ প্ৰতিক্ৰমৰ গড় 1 হ'লে সংখ্যাটো কিমান?",
        [("1", "1"), ("2", "2"), ("0", "0"), ("3", "3")], 0,
        "For x = 1, the average of 1 and 1 is 1.",
        "x = 1 হ'লে 1 আৰু 1 ৰ গড় 1।"))
    A(R("What is the total surface area of a cube of edge 4 cm?",
        "4 ছেমি কাষৰ এটা ঘনকৰ মুঠ পৃষ্ঠকালি কিমান?",
        [("96 square cm", "96 বৰ্গ ছেমি"), ("64 square cm", "64 বৰ্গ ছেমি"), ("48 square cm", "48 বৰ্গ ছেমি"), ("80 square cm", "80 বৰ্গ ছেমি")], 0,
        "Surface area = 6 x 4^2 = 96 square cm.",
        "পৃষ্ঠকালি = 6 x 4^2 = 96 বৰ্গ ছেমি।"))

    # ---- Statistics & data interpretation ----
    A(R("What is the median of the data 3, 7, 9, 11, 15, 18?",
        "3, 7, 9, 11, 15, 18 তথ্যৰ মধ্যমা কিমান?",
        [("10", "10"), ("9", "9"), ("11", "11"), ("12", "12")], 0,
        "The median of an even set is the mean of the two middle terms, (9+11)/2 = 10.",
        "যুগ্ম সংহতিৰ মধ্যমা দুটা মধ্য পদৰ গড়, (9+11)/2 = 10।"))
    A(R("What is the mode of the data 4, 6, 6, 7, 8, 6, 9?",
        "4, 6, 6, 7, 8, 6, 9 তথ্যৰ বহুলক কিমান?",
        [("6", "6"), ("7", "7"), ("8", "8"), ("4", "4")], 0,
        "6 occurs three times, more than any other value.",
        "6 তিনিবাৰ আছে, আন যিকোনো মানতকৈ বেছি।"))
    A(R("The mean of 5 numbers is 20. If one number is removed, the mean of the rest becomes 18. What number was removed?",
        "5 টা সংখ্যাৰ গড় 20। এটা সংখ্যা আঁতৰালে বাকীবোৰৰ গড় 18 হয়। কোনটো সংখ্যা আঁতৰোৱা হৈছিল?",
        [("28", "28"), ("24", "24"), ("30", "30"), ("26", "26")], 0,
        "Removed = 100 - 72 = 28.",
        "আঁতৰোৱা = 100 - 72 = 28।"))
    A(R("In a pie chart representing Rs 3600, what is the central angle for a component worth Rs 900?",
        "3600 টকা প্ৰতিনিধিত্ব কৰা এটা পাই চাৰ্টত 900 টকা মূল্যৰ অংশৰ কেন্দ্ৰীয় কোণ কিমান?",
        [("90 degrees", "90 ডিগ্ৰী"), ("60 degrees", "60 ডিগ্ৰী"), ("120 degrees", "120 ডিগ্ৰী"), ("45 degrees", "45 ডিগ্ৰী")], 0,
        "900/3600 x 360 = 90 degrees.",
        "900/3600 x 360 = 90 ডিগ্ৰী।"))
    A(R("The range of the data 12, 5, 18, 9, 25, 3 is what?",
        "12, 5, 18, 9, 25, 3 তথ্যৰ পৰিসৰ কিমান?",
        [("22", "22"), ("25", "25"), ("20", "20"), ("18", "18")], 0,
        "Range = 25 - 3 = 22.",
        "পৰিসৰ = 25 - 3 = 22।"))
    A(R("What is the arithmetic mean of the first 20 natural numbers?",
        "প্ৰথম 20 টা স্বাভাৱিক সংখ্যাৰ সমান্তৰ প্ৰগতি গড় কিমান?",
        [("10.5", "10.5"), ("10", "10"), ("11", "11"), ("12", "12")], 0,
        "Mean = (1+20)/2 = 10.5.",
        "গড় = (1+20)/2 = 10.5।"))
    A(R("The median of the data 2, 4, 6, 8, 10, 12, 14 is what?",
        "2, 4, 6, 8, 10, 12, 14 তথ্যৰ মধ্যমা কিমান?",
        [("8", "8"), ("6", "6"), ("10", "10"), ("7", "7")], 0,
        "The middle term of seven ordered values is the fourth, 8.",
        "সাতটা ক্ৰমবদ্ধ মানৰ মধ্যম পদটো চতুৰ্থটো, 8।"))
    A(R("If the mean of 8 observations is 25 and a ninth observation of 34 is added, what is the new mean?",
        "8 টা পৰ্যবেক্ষণৰ গড় 25 আৰু 34 মানৰ নৱম এটা পৰ্যবেক্ষণ যোগ কৰিলে নতুন গড় কিমান?",
        [("26", "26"), ("27", "27"), ("25.5", "25.5"), ("28", "28")], 0,
        "New mean = (200+34)/9 = 26.",
        "নতুন গড় = (200+34)/9 = 26।"))
    A(R("The average of three numbers is 40 and that of the first two is 35. What is the third number?",
        "তিনিটা সংখ্যাৰ গড় 40 আৰু প্ৰথম দুটাৰ গড় 35। তৃতীয়টো কিমান?",
        [("50", "50"), ("45", "45"), ("55", "55"), ("60", "60")], 0,
        "Third = 120 - 70 = 50.",
        "তৃতীয় = 120 - 70 = 50।"))
    A(R("In a class of 40 students, 25 passed. What percentage failed?",
        "40 জন ছাত্ৰৰ এটা শ্ৰেণীত 25 জন উত্তীৰ্ণ হ'ল। কিমান শতাংশ অনুত্তীৰ্ণ হ'ল?",
        [("37.5 per cent", "37.5 শতাংশ"), ("35 per cent", "35 শতাংশ"), ("40 per cent", "40 শতাংশ"), ("42.5 per cent", "42.5 শতাংশ")], 0,
        "15 failed out of 40, so 15/40 x 100 = 37.5 per cent.",
        "40 ৰ ভিতৰত 15 জন অনুত্তীৰ্ণ, সেয়ে 15/40 x 100 = 37.5 শতাংশ।"))
    A(R("What is the sum of the first 10 odd natural numbers?",
        "প্ৰথম 10 টা অযুগ্ম স্বাভাৱিক সংখ্যাৰ যোগফল কিমান?",
        [("100", "100"), ("90", "90"), ("110", "110"), ("121", "121")], 0,
        "The sum of the first n odd numbers is n^2 = 100.",
        "প্ৰথম n অযুগ্ম সংখ্যাৰ যোগফল n^2 = 100।"))
    A(R("The mean of 7 numbers is 13. What is their total?",
        "7 টা সংখ্যাৰ গড় 13। মুঠ যোগফল কিমান?",
        [("91", "91"), ("84", "84"), ("98", "98"), ("78", "78")], 0,
        "Total = 7 x 13 = 91.",
        "মুঠ = 7 x 13 = 91।"))

    # ---- Arithmetic: more practice ----
    A(R("A man spends 60 per cent of his income and saves Rs 4000. What is his income?",
        "এজনে তেওঁৰ আয়ৰ 60 শতাংশ খৰচ কৰি 4000 টকা সাঁচে। তেওঁৰ আয় কিমান?",
        [("Rs 10000", "10000 টকা"), ("Rs 8000", "8000 টকা"), ("Rs 12000", "12000 টকা"), ("Rs 9000", "9000 টকা")], 0,
        "Savings are 40 per cent, so income = 4000/0.40 = Rs 10000.",
        "সাঁচ 40 শতাংশ, সেয়ে আয় = 4000/0.40 = 10000 টকা।"))
    A(R("What is the difference between the compound interest and simple interest on Rs 8000 for 2 years at 10 per cent per annum?",
        "8000 টকাৰ 2 বছৰত বছৰি 10 শতাংশ হাৰত চক্ৰবৃদ্ধি আৰু সৰল সুতৰ পাৰ্থক্য কিমান?",
        [("Rs 80", "80 টকা"), ("Rs 100", "100 টকা"), ("Rs 60", "60 টকা"), ("Rs 120", "120 টকা")], 0,
        "Difference = 8000 x (10/100)^2 = Rs 80.",
        "পাৰ্থক্য = 8000 x (10/100)^2 = 80 টকা।"))
    A(R("If a train runs at 72 km/h, how many metres does it cover in 20 seconds?",
        "এখন ৰেলগাড়ী 72 কিমি/ঘণ্টা গতিত চলিলে 20 ছেকেণ্ডত কিমান মিটাৰ অতিক্ৰম কৰে?",
        [("400 m", "400 মি"), ("360 m", "360 মি"), ("480 m", "480 মি"), ("420 m", "420 মি")], 0,
        "72 km/h = 20 m/s, so in 20 seconds it covers 400 m.",
        "72 কিমি/ঘণ্টা = 20 মি/ছে, সেয়ে 20 ছেকেণ্ডত 400 মি অতিক্ৰম কৰে।"))
    A(R("The marked price of a shirt is Rs 900 and it is sold at a discount of 20 per cent. What is the selling price?",
        "এটা চাৰ্টৰ চিহ্নিত মূল্য 900 টকা আৰু 20 শতাংশ ৰেহাইত বিক্ৰী কৰা হয়। বিক্ৰী মূল্য কিমান?",
        [("Rs 720", "720 টকা"), ("Rs 700", "700 টকা"), ("Rs 750", "750 টকা"), ("Rs 780", "780 টকা")], 0,
        "Selling price = 900 x 0.80 = Rs 720.",
        "বিক্ৰী মূল্য = 900 x 0.80 = 720 টকা।"))
    A(R("The sum of two numbers is 45 and their difference is 9. What is the larger number?",
        "দুটা সংখ্যাৰ যোগফল 45 আৰু পাৰ্থক্য 9। ডাঙৰ সংখ্যাটো কিমান?",
        [("27", "27"), ("24", "24"), ("30", "30"), ("36", "36")], 0,
        "Larger = (45+9)/2 = 27.",
        "ডাঙৰ = (45+9)/2 = 27।"))
    A(R("A tank is filled by a pipe in 20 minutes and emptied by a leak in 30 minutes. If both are open, in how many minutes will the tank be full?",
        "এটা টেংকি এটা পাইপে 20 মিনিটত ভৰ্তি কৰে আৰু এটা চিদ্ৰই 30 মিনিটত খালী কৰে। দুয়ো খোলা থাকিলে কিমান মিনিটত টেংকি ভৰ্তি হব?",
        [("60 minutes", "60 মিনিট"), ("50 minutes", "50 মিনিট"), ("45 minutes", "45 মিনিট"), ("40 minutes", "40 মিনিট")], 0,
        "Net rate = 1/20 - 1/30 = 1/60, so 60 minutes.",
        "নিট হাৰ = 1/20 - 1/30 = 1/60, সেয়ে 60 মিনিট।"))
    A(R("What is 2/5 of 3/4 of 200?",
        "200 ৰ 3/4 ৰ 2/5 কিমান?",
        [("60", "60"), ("50", "50"), ("70", "70"), ("80", "80")], 0,
        "3/4 of 200 is 150, and 2/5 of 150 is 60.",
        "200 ৰ 3/4 = 150, আৰু 150 ৰ 2/5 = 60।"))
    A(R("If the simple interest on a sum for 5 years at 6 per cent is Rs 900, what is the sum?",
        "5 বছৰত 6 শতাংশ হাৰত এখন ধনৰ সৰল সুত 900 টকা হ'লে ধনখন কিমান?",
        [("Rs 3000", "3000 টকা"), ("Rs 2500", "2500 টকা"), ("Rs 3500", "3500 টকা"), ("Rs 2000", "2000 টকা")], 0,
        "Principal = 900 x 100/(6 x 5) = Rs 3000.",
        "মূলধন = 900 x 100/(6 x 5) = 3000 টকা।"))
    A(R("A clock shows 3 o'clock. What is the angle between the hour and minute hands?",
        "এটা ঘড়ীত 3 বাজিছে। ঘণ্টা আৰু মিনিট কাঁটাৰ মাজৰ কোণ কিমান?",
        [("90 degrees", "90 ডিগ্ৰী"), ("60 degrees", "60 ডিগ্ৰী"), ("120 degrees", "120 ডিগ্ৰী"), ("45 degrees", "45 ডিগ্ৰী")], 0,
        "Each hour mark is 30 degrees, so 3 x 30 = 90 degrees.",
        "প্ৰতি ঘণ্টা চিহ্ন 30 ডিগ্ৰী, সেয়ে 3 x 30 = 90 ডিগ্ৰী।"))
    A(R("The average of 15, 25, 35 and 45 is what?",
        "15, 25, 35 আৰু 45 ৰ গড় কিমান?",
        [("30", "30"), ("28", "28"), ("32", "32"), ("35", "35")], 0,
        "Sum = 120, and 120/4 = 30.",
        "যোগফল = 120, আৰু 120/4 = 30।"))
    A(R("If 12 pencils cost Rs 96, what will 20 pencils cost?",
        "12 টা পেঞ্চিলৰ মূল্য 96 টকা হ'লে 20 টা পেঞ্চিলৰ মূল্য কিমান?",
        [("Rs 160", "160 টকা"), ("Rs 150", "150 টকা"), ("Rs 170", "170 টকা"), ("Rs 180", "180 টকা")], 0,
        "Each pencil is Rs 8, so 20 cost Rs 160.",
        "প্ৰতিটো পেঞ্চিল 8 টকা, সেয়ে 20 টাৰ মূল্য 160 টকা।"))
    A(R("The area of a triangle with base 16 cm and height 9 cm is what?",
        "ভূমি 16 ছেমি আৰু উচ্চতা 9 ছেমি হোৱা এটা ত্ৰিভুজৰ কালি কিমান?",
        [("72 square cm", "72 বৰ্গ ছেমি"), ("144 square cm", "144 বৰ্গ ছেমি"), ("80 square cm", "80 বৰ্গ ছেমি"), ("64 square cm", "64 বৰ্গ ছেমি")], 0,
        "Area = 1/2 x 16 x 9 = 72 square cm.",
        "কালি = 1/2 x 16 x 9 = 72 বৰ্গ ছেমি।"))
    A(R("A number increased by 15 gives 55. What is the number?",
        "এটা সংখ্যা 15 বঢ়ালে 55 হয়। সংখ্যাটো কিমান?",
        [("40", "40"), ("35", "35"), ("45", "45"), ("30", "30")], 0,
        "The number is 55 - 15 = 40.",
        "সংখ্যাটো 55 - 15 = 40।"))
    A(R("If 2x + 3y = 12 and y = 2, what is the value of x?",
        "2x + 3y = 12 আৰু y = 2 হ'লে x ৰ মান কিমান?",
        [("3", "3"), ("2", "2"), ("4", "4"), ("5", "5")], 0,
        "2x = 12 - 6 = 6, so x = 3.",
        "2x = 12 - 6 = 6, সেয়ে x = 3।"))
    A(R("What is the simple interest on Rs 2500 at 12 per cent per annum for 2 years?",
        "2500 টকাৰ ওপৰত বছৰি 12 শতাংশ হাৰত 2 বছৰৰ সৰল সুত কিমান?",
        [("Rs 600", "600 টকা"), ("Rs 500", "500 টকা"), ("Rs 700", "700 টকা"), ("Rs 650", "650 টকা")], 0,
        "SI = 2500 x 12 x 2/100 = Rs 600.",
        "সৰল সুত = 2500 x 12 x 2/100 = 600 টকা।"))
    A(R("A shopkeeper buys 25 kg of rice at Rs 40 per kg. What is the total cost?",
        "এজন দোকানীয়ে 40 টকা প্ৰতি কেজি দৰে 25 কেজি চাউল কিনে। মুঠ খৰচ কিমান?",
        [("Rs 1000", "1000 টকা"), ("Rs 900", "900 টকা"), ("Rs 1100", "1100 টকা"), ("Rs 1200", "1200 টকা")], 0,
        "Total = 25 x 40 = Rs 1000.",
        "মুঠ = 25 x 40 = 1000 টকা।"))
    A(R("The perimeter of a rectangle is 60 cm and its length is 20 cm. What is its breadth?",
        "এটা আয়তৰ পৰিসীমা 60 ছেমি আৰু দীঘ 20 ছেমি। ইয়াৰ প্ৰস্থ কিমান?",
        [("10 cm", "10 ছেমি"), ("15 cm", "15 ছেমি"), ("12 cm", "12 ছেমি"), ("8 cm", "8 ছেমি")], 0,
        "Length + breadth = 30, so breadth = 10 cm.",
        "দীঘ + প্ৰস্থ = 30, সেয়ে প্ৰস্থ = 10 ছেমি।"))
    A(R("What is the value of 0.25 x 0.4?",
        "0.25 x 0.4 ৰ মান কিমান?",
        [("0.1", "0.1"), ("0.01", "0.01"), ("1", "1"), ("0.5", "0.5")], 0,
        "0.25 x 0.4 = 0.1.",
        "0.25 x 0.4 = 0.1।"))
    A(R("If a sum doubles itself in 8 years at simple interest, what is the rate per cent per annum?",
        "এখন ধন সৰল সুতত 8 বছৰত দুগুণ হয়। বছৰি শতকৰা হাৰ কিমান?",
        [("12.5 per cent", "12.5 শতাংশ"), ("10 per cent", "10 শতাংশ"), ("15 per cent", "15 শতাংশ"), ("8 per cent", "8 শতাংশ")], 0,
        "Interest equals principal in 8 years, so rate = 100/8 = 12.5 per cent.",
        "8 বছৰত সুত মূলধনৰ সমান হয়, সেয়ে হাৰ = 100/8 = 12.5 শতাংশ।"))
    A(R("The average of the numbers 5, 10, 15, 20 and 25 is what?",
        "5, 10, 15, 20 আৰু 25 সংখ্যাৰ গড় কিমান?",
        [("15", "15"), ("12.5", "12.5"), ("17.5", "17.5"), ("20", "20")], 0,
        "Sum = 75, and 75/5 = 15.",
        "যোগফল = 75, আৰু 75/5 = 15।"))
    A(R("How many minutes are there in 2.5 hours?",
        "2.5 ঘণ্টাত কিমান মিনিট থাকে?",
        [("150", "150"), ("120", "120"), ("140", "140"), ("160", "160")], 0,
        "2.5 x 60 = 150 minutes.",
        "2.5 x 60 = 150 মিনিট।"))
    A(R("A person covers 3 km in 30 minutes. What is his speed in km/h?",
        "এজনে 30 মিনিটত 3 কিমি অতিক্ৰম কৰে। তেওঁৰ গতি কিমি/ঘণ্টাত কিমান?",
        [("6 km/h", "6 কিমি/ঘণ্টা"), ("5 km/h", "5 কিমি/ঘণ্টা"), ("8 km/h", "8 কিমি/ঘণ্টা"), ("9 km/h", "9 কিমি/ঘণ্টা")], 0,
        "30 minutes is half an hour, so speed = 3 x 2 = 6 km/h.",
        "30 মিনিট আধা ঘণ্টা, সেয়ে গতি = 3 x 2 = 6 কিমি/ঘণ্টা।"))
    A(R("What is the least common multiple of 12 and 18?",
        "12 আৰু 18 ৰ লঘিষ্ঠ সাধাৰণ গুণিতক কিমান?",
        [("36", "36"), ("24", "24"), ("48", "48"), ("54", "54")], 0,
        "The LCM of 12 and 18 is 36.",
        "12 আৰু 18 ৰ ল.সা.গু. 36।"))
    A(R("A sum of Rs 6000 is lent at 5 per cent per annum. What is the simple interest for 4 years?",
        "6000 টকা বছৰি 5 শতাংশ হাৰত ঋণ দিয়া হয়। 4 বছৰৰ সৰল সুত কিমান?",
        [("Rs 1200", "1200 টকা"), ("Rs 1000", "1000 টকা"), ("Rs 1400", "1400 টকা"), ("Rs 1500", "1500 টকা")], 0,
        "SI = 6000 x 5 x 4/100 = Rs 1200.",
        "সৰল সুত = 6000 x 5 x 4/100 = 1200 টকা।"))
    A(R("If 20 per cent of a number is 75, what is the number?",
        "এটা সংখ্যাৰ 20 শতাংশ 75 হ'লে সংখ্যাটো কিমান?",
        [("375", "375"), ("350", "350"), ("400", "400"), ("325", "325")], 0,
        "The number is 75/0.20 = 375.",
        "সংখ্যাটো 75/0.20 = 375।"))
    A(R("A trader marks his goods 40 per cent above cost and gives a discount of 25 per cent. What is his profit per cent?",
        "এজন ব্যৱসায়ীয়ে ক্ৰয় মূল্যৰ পৰা 40 শতাংশ বেছি চিহ্নিত কৰি 25 শতাংশ ৰেহাই দিয়ে। তেওঁৰ লাভৰ শতকৰা হাৰ কিমান?",
        [("5 per cent", "5 শতাংশ"), ("10 per cent", "10 শতাংশ"), ("15 per cent", "15 শতাংশ"), ("No profit", "লাভ নাই")], 0,
        "Selling price = 1.40 x 0.75 = 1.05 of cost, so profit is 5 per cent.",
        "বিক্ৰী মূল্য = ক্ৰয়ৰ 1.40 x 0.75 = 1.05 গুণ, সেয়ে লাভ 5 শতাংশ।"))
    A(R("What is the sum of the angles of a pentagon?",
        "এটা পঞ্চভুজৰ কোণবোৰৰ যোগফল কিমান?",
        [("540 degrees", "540 ডিগ্ৰী"), ("360 degrees", "360 ডিগ্ৰী"), ("720 degrees", "720 ডিগ্ৰী"), ("450 degrees", "450 ডিগ্ৰী")], 0,
        "The sum of the interior angles of a pentagon is 540 degrees.",
        "পঞ্চভুজৰ অন্তঃকোণবোৰৰ যোগফল 540 ডিগ্ৰী।"))
    A(R("A car covers a distance of 210 km in 3.5 hours. What is its average speed?",
        "এখন গাড়ীয়ে 3.5 ঘণ্টাত 210 কিমি দূৰত্ব অতিক্ৰম কৰে। ইয়াৰ গড় গতি কিমান?",
        [("60 km/h", "60 কিমি/ঘণ্টা"), ("55 km/h", "55 কিমি/ঘণ্টা"), ("70 km/h", "70 কিমি/ঘণ্টা"), ("65 km/h", "65 কিমি/ঘণ্টা")], 0,
        "210/3.5 = 60 km/h.",
        "210/3.5 = 60 কিমি/ঘণ্টা।"))
    A(R("If the cost of 5 kg of rice is Rs 225, what is the cost of 8 kg at the same rate?",
        "5 কেজি চাউলৰ মূল্য 225 টকা হ'লে একে হাৰত 8 কেজিৰ মূল্য কিমান?",
        [("Rs 360", "360 টকা"), ("Rs 340", "340 টকা"), ("Rs 380", "380 টকা"), ("Rs 400", "400 টকা")], 0,
        "Each kg is Rs 45, so 8 kg cost Rs 360.",
        "প্ৰতি কেজি 45 টকা, সেয়ে 8 কেজিৰ মূল্য 360 টকা।"))

    return r
