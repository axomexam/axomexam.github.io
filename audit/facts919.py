"""Per-row facts for batch 919, the adre-grade-4 percentage bank (54 rows).

Each entry gives the calculation the row turns on — the fraction of 100, the base on which the percentage is taken, the
successive-change product — worked out in both languages.
"""

FACTS = {
    0: ('If the price rises by 25%, one rupee now buys 100/125 of the old quantity, so consumption must fall by 25/125 = '
        '1/5 = 20%. The formula is rise/(100 + rise) x 100, and 25/125 gives 20%, not 25%.',
        'দাম 25% বাঢ়িলে এটকাত এতিয়া পুৰণি পৰিমাণৰ 100/125 অংশ পোৱা যায়, গতিকে ব্যৱহাৰ 25/125 = 1/5 = 20% কমাব '
        'লাগিব। সূত্ৰ: বৃদ্ধি/(100 + বৃদ্ধি) x 100।'),
    1: ('A percentage is the fraction multiplied by 100: 1/4 x 100 = 100/4 = 25%. Dividing one whole into four equal '
        'parts and taking one of them is 25 parts out of 100.',
        'শতাংশ = ভগ্নাংশ x 100 = 1/4 x 100 = 100/4 = 25%। এটা সম্পূৰ্ণক চাৰিটা সমান ভাগ কৰি এটা লোৱা মানে 100 ৰ '
        '25 ভাগ।'),
    2: ('A percentage is the fraction multiplied by 100: 3/5 x 100 = 300/5 = 60%. Check it backwards, 60/100 = 3/5, '
        'which confirms the answer.',
        'শতাংশ = 3/5 x 100 = 300/5 = 60%। উলটাই পৰীক্ষা: 60/100 = 3/5।'),
    3: ('To turn a decimal into a percentage, multiply by 100 and add the sign: 0.75 x 100 = 75%. The decimal 0.75 '
        'means 75 hundredths, that is 75 out of 100.',
        'দশমিকক শতাংশলৈ নিবলৈ 100 ৰে পূৰণ কৰক: 0.75 x 100 = 75%। 0.75 মানে 75 শতাংশ, অৰ্থাৎ 100 ৰ 75।'),
    4: ('40% means 40 out of 100, that is 40/100, and dividing both by 20 gives 2/5. A percentage is always a fraction '
        'with denominator 100 before it is simplified.',
        '40% মানে 100 ৰ 40, অৰ্থাৎ 40/100, আৰু দুয়োকে 20 ৰে হৰণ কৰিলে 2/5 পোৱা যায়।'),
    5: ('25% of 200 is 200 x 25/100 = 200/4 = 50. Taking a quarter of the number is the quickest way, since 25% is one '
        'quarter.',
        '200 ৰ 25% = 200 x 25/100 = 200/4 = 50। 25% এ এক চতুৰ্থাংশ, গতিকে চাৰিৰে হৰণ কৰাই সৰল উপায়।'),
    6: ('10% of 250 is 250 x 10/100 = 250/10 = 25. Ten per cent is one tenth, so the decimal point moves one place to '
        'the left.',
        '250 ৰ 10% = 250 x 10/100 = 250/10 = 25। 10% এ এক দশমাংশ, গতিকে দশমিক বিন্দু এঘৰ বাওঁফালে যায়।'),
    7: ('50% of 80 is 80 x 50/100 = 80/2 = 40. Fifty per cent is one half, so 40 is half of 80.',
        '80 ৰ 50% = 80 x 50/100 = 80/2 = 40। 50% এ আধা, গতিকে 40 হৈছে 80 ৰ আধা।'),
    8: ('20% of 150 is 150 x 20/100 = 150/5 = 30. Twenty per cent is one fifth, so dividing by 5 gives the answer '
        'directly.',
        '150 ৰ 20% = 150 x 20/100 = 150/5 = 30। 20% এ এক পঞ্চমাংশ, গতিকে 5 ৰে হৰণ কৰিলেই হয়।'),
    9: ('15% of 400 is 400 x 15/100 = 4 x 15 = 60. First take 10%, which is 40, then add 5%, which is 20, and 40 + 20 = '
        '60.',
        '400 ৰ 15% = 400 x 15/100 = 4 x 15 = 60। প্ৰথমে 10% = 40, তাৰ পিছত 5% = 20, আৰু 40 + 20 = 60।'),
    10: ('30% of 500 is 500 x 30/100 = 5 x 30 = 150. Taking 3% of 500 as 15 and multiplying by 10 gives the same 150, '
         'which checks the answer.',
         '500 ৰ 30% = 500 x 30/100 = 5 x 30 = 150। 500 ৰ 3% = 15, তাক 10 ৰে পূৰণ কৰিলেও 150।'),
    11: ('12% of 800 is 800 x 12/100 = 8 x 12 = 96. Taking 10% as 80 and 2% as 16 and adding them gives 80 + 16 = 96, '
         'which confirms the answer.',
         '800 ৰ 12% = 800 x 12/100 = 8 x 12 = 96। 10% = 80 আৰু 2% = 16, যোগফল 96।'),
    12: ('5% of 600 is 600 x 5/100 = 600/20 = 30. Five per cent is one twentieth, so dividing by 20 gives the answer.',
         '600 ৰ 5% = 600 x 5/100 = 600/20 = 30। 5% এ এক বিংশতাংশ, গতিকে 20 ৰে হৰণ কৰক।'),
    13: ('45% of 200 is 200 x 45/100 = 2 x 45 = 90. Taking 50% as 100 and subtracting 5%, which is 10, gives 100 - 10 '
         '= 90.',
         '200 ৰ 45% = 200 x 45/100 = 2 x 45 = 90। 50% = 100 ৰ পৰা 5% = 10 বিয়োগ কৰিলে 90।'),
    14: ('If 25% of the number is 50, then 1% of it is 50/25 = 2, and the whole number is 100 x 2 = 200. Equivalently, '
         'the number is 50 / 0.25 = 200.',
         'সংখ্যাটোৰ 25% যদি 50, তেন্তে 1% = 50/25 = 2, আৰু সম্পূৰ্ণ সংখ্যা = 100 x 2 = 200। অৰ্থাৎ 50 / 0.25 = '
         '200।'),
    15: ('If 20% of the number is 80, then 1% is 80/20 = 4, and the whole is 100 x 4 = 400. Equivalently, 80 / 0.20 = '
         '400.',
         'সংখ্যাটোৰ 20% যদি 80, তেন্তে 1% = 80/20 = 4, আৰু সম্পূৰ্ণ = 100 x 4 = 400। অৰ্থাৎ 80 / 0.20 = 400।'),
    16: ('If 60% of the number is 120, then 1% is 120/60 = 2, and the whole is 100 x 2 = 200. Equivalently, 120 / 0.6 '
         '= 200.',
         'সংখ্যাটোৰ 60% যদি 120, তেন্তে 1% = 120/60 = 2, আৰু সম্পূৰ্ণ = 200। অৰ্থাৎ 120 / 0.6 = 200।'),
    17: ('If 15% of the number is 45, then 1% is 45/15 = 3, and the whole is 100 x 3 = 300. Equivalently, 45 / 0.15 = '
         '300.',
         'সংখ্যাটোৰ 15% যদি 45, তেন্তে 1% = 45/15 = 3, আৰু সম্পূৰ্ণ = 300। অৰ্থাৎ 45 / 0.15 = 300।'),
    18: ('The increase is 60 - 50 = 10, and a percentage change is always taken on the original value: 10/50 x 100 = '
         '20%. Dividing by 60 instead would be wrong, because 60 is the new value.',
         'বৃদ্ধি = 60 - 50 = 10, আৰু শতাংশ পৰিৱৰ্তন সদায় মূল মানৰ ওপৰত: 10/50 x 100 = 20%।'),
    19: ('The decrease is 80 - 60 = 20, and the percentage is taken on the original 80: 20/80 x 100 = 25%. Taking it '
         'on the new value 60 would give 33⅓%, which is the wrong base.',
         'হ্ৰাস = 80 - 60 = 20, আৰু শতাংশ মূল 80 ৰ ওপৰত: 20/80 x 100 = 25%।'),
    20: ('The rise is 250 - 200 = 50 on an original price of 200, so the percentage increase is 50/200 x 100 = 25%. '
         'The base is the old price, not the new one.',
         'বৃদ্ধি = 250 - 200 = 50, মূল দাম 200, গতিকে শতাংশ বৃদ্ধি = 50/200 x 100 = 25%।'),
    21: ('The marks rise by 50 - 40 = 10 from a base of 40, so the percentage increase is 10/40 x 100 = 25%. Ten marks '
         'out of forty is one quarter.',
         'নম্বৰ বৃদ্ধি = 50 - 40 = 10, মূল 40, গতিকে শতাংশ বৃদ্ধি = 10/40 x 100 = 25%।'),
    22: ('When the price rises by r%, consumption must fall by r/(100 + r) x 100: here 20/120 x 100 = 16⅔%. The '
         'reduction comes to less than 20% because it is taken on the larger new price.',
         'দাম r% বাঢ়িলে ব্যৱহাৰ r/(100 + r) x 100 কমিব: ইয়াত 20/120 x 100 = 16⅔%। উত্তৰ 20% তকৈ কম, কাৰণ হ্ৰাস '
         'নতুন বেছি দামৰ ওপৰত গণনা হয়।'),
    23: ('The price rises by 50%, so consumption must fall by 50/150 x 100 = 33⅓%. Check it: 1.5 x 2/3 = 1, so the '
         'expenditure is unchanged.',
         'দাম 50% বাঢ়িলে ব্যৱহাৰ 50/150 x 100 = 33⅓% কমিব। পৰীক্ষা: 1.5 x 2/3 = 1, গতিকে খৰচ একেই থাকে।'),
    24: ('When the price falls by r%, consumption can rise by r/(100 - r) x 100: here 20/80 x 100 = 25%. Check it: 0.8 '
         'x 1.25 = 1, so the expenditure is unchanged.',
         'দাম r% কমিলে ব্যৱহাৰ r/(100 - r) x 100 বাঢ়িব পাৰে: ইয়াত 20/80 x 100 = 25%। পৰীক্ষা: 0.8 x 1.25 = 1।'),
    25: ('The price doubles with a 100% rise, so consumption must be halved: 100/200 x 100 = 50%. Check it: 2 x 0.5 = '
         '1, so the expenditure stays the same.',
         '100% বৃদ্ধিত দাম দুগুণ হয়, গতিকে ব্যৱহাৰ আধা কৰিব লাগিব: 100/200 x 100 = 50%। পৰীক্ষা: 2 x 0.5 = 1।'),
    26: ('Profit is 120 - 100 = 20 on a cost price of 100, so the profit percentage is 20/100 x 100 = 20%. Profit '
         'percentage is always taken on the cost price.',
         'লাভ = 120 - 100 = 20, ক্ৰয়মূল্য 100, গতিকে লাভৰ শতাংশ = 20/100 x 100 = 20%। লাভৰ শতাংশ সদায় ক্ৰয়মূল্যৰ '
         'ওপৰত।'),
    27: ('Profit is 250 - 200 = 50 on a cost of 200, so the profit percentage is 50/200 x 100 = 25%. Taking it on the '
         'selling price would wrongly give 20%.',
         'লাভ = 250 - 200 = 50, ক্ৰয়মূল্য 200, গতিকে লাভৰ শতাংশ = 50/200 x 100 = 25%।'),
    28: ('Loss is 500 - 400 = 100 on a cost of 500, so the loss percentage is 100/500 x 100 = 20%. The loss is taken on '
         'the cost price, which is the larger figure here.',
         'লোকচান = 500 - 400 = 100, ক্ৰয়মূল্য 500, গতিকে লোকচানৰ শতাংশ = 100/500 x 100 = 20%।'),
    29: ('Profit is 100 - 80 = 20 on a cost of 80, so the profit percentage is 20/80 x 100 = 25%. A small profit on a '
         'small cost can be a large percentage.',
         'লাভ = 100 - 80 = 20, ক্ৰয়মূল্য 80, গতিকে শতাংশ = 20/80 x 100 = 25%।'),
    30: ('The percentage is marks obtained over total marks: 45/60 x 100 = 3/4 x 100 = 75%. Simplifying 45/60 to 3/4 '
         'makes the multiplication easy.',
         'শতাংশ = পোৱা নম্বৰ / মুঠ নম্বৰ x 100 = 45/60 x 100 = 3/4 x 100 = 75%।'),
    31: ('The percentage is 30/50 x 100 = 3/5 x 100 = 60%. Thirty out of fifty is the same as sixty out of a hundred.',
         'শতাংশ = 30/50 x 100 = 3/5 x 100 = 60%। পঞ্চাশত ত্ৰিশ মানে এশত ষাঠি।'),
    32: ('The percentage is 36/40 x 100 = 9/10 x 100 = 90%. Simplifying the fraction first keeps the numbers small.',
         'শতাংশ = 36/40 x 100 = 9/10 x 100 = 90%।'),
    33: ('A 10% increase adds 10% of 5000, that is 500, so the new population is 5000 + 500 = 5500. Multiplying by 1.1 '
         'gives the same answer directly.',
         '10% বৃদ্ধি মানে 5000 ৰ 10% = 500 যোগ, গতিকে নতুন জনসংখ্যা = 5000 + 500 = 5500। 1.1 ৰে পূৰণ কৰিলেও একেই '
         'পোৱা যায়।'),
    34: ('A 5% decrease subtracts 5% of 8000, that is 400, so the new population is 8000 - 400 = 7600. Multiplying by '
         '0.95 gives the same answer.',
         '5% হ্ৰাস মানে 8000 ৰ 5% = 400 বিয়োগ, গতিকে নতুন জনসংখ্যা = 8000 - 400 = 7600। 0.95 ৰে পূৰণ কৰিলেও একেই।'),
    35: ('The discount is 10% of the marked price: 500 x 10/100 = 50 rupees. The selling price would then be 500 - 50 = '
         '450, but the question asks only for the discount.',
         'ৰেহাই = চিহ্নিত মূল্যৰ 10% = 500 x 10/100 = 50 টকা। বিক্ৰয়মূল্য হ\'লে 500 - 50 = 450 টকা হ\'লহেঁতেন।'),
    36: ('The discount is 25% of the marked price: 800 x 25/100 = 800/4 = 200 rupees. Twenty-five per cent is a '
         'quarter, so dividing by 4 gives the answer.',
         'ৰেহাই = 800 ৰ 25% = 800/4 = 200 টকা। 25% এ এক চতুৰ্থাংশ, গতিকে 4 ৰে হৰণ কৰক।'),
    37: ('After a 20% discount the customer pays 80% of the marked price, so the marked price is 400/0.8 = 500 rupees. '
         'Check it: 20% of 500 is 100 and 500 - 100 = 400.',
         '20% ৰেহাইৰ পিছত গ্ৰাহকে চিহ্নিত মূল্যৰ 80% দিয়ে, গতিকে চিহ্নিত মূল্য = 400/0.8 = 500 টকা। পৰীক্ষা: 500 ৰ '
         '20% = 100, আৰু 500 - 100 = 400।'),
    38: ('The number of girls is 40% of 50: 50 x 40/100 = 20. The remaining 60%, that is 30 students, are boys.',
         'ছোৱালীৰ সংখ্যা = 50 ৰ 40% = 50 x 40/100 = 20। বাকী 60%, অৰ্থাৎ 30 জন ল\'ৰা।'),
    39: ('The number who passed is 60% of 300: 300 x 60/100 = 3 x 60 = 180. The remaining 120 students, 40%, did not '
         'pass.',
         'উত্তীৰ্ণৰ সংখ্যা = 300 ৰ 60% = 3 x 60 = 180। বাকী 120 জন, অৰ্থাৎ 40%, উত্তীৰ্ণ নহয়।'),
    40: ('Savings are the part not spent: 100% - 70% = 30% of the salary, and 30% of 5000 is 5000 x 30/100 = 1500 '
         'rupees. The spending itself is 3500 rupees.',
         'সঞ্চয় = খৰচ নোহোৱা অংশ = 100% - 70% = 30%, আৰু 5000 ৰ 30% = 1500 টকা। খৰচ 3500 টকা।'),
    41: ('If 25% of the students are boys and there are 30 boys, then 1% is 30/25 = 1.2 and the total is 100 x 1.2 = '
         '120. Equivalently, 30 / 0.25 = 120 students.',
         '25% ল\'ৰা আৰু ল\'ৰাৰ সংখ্যা 30 হ\'লে 1% = 30/25 = 1.2, আৰু মুঠ = 100 x 1.2 = 120। অৰ্থাৎ 30 / 0.25 = '
         '120।'),
    42: ('Successive increases multiply: 1.10 x 1.20 = 1.32, a net increase of 32% and not 30%. The second 20% is taken '
         'on the already increased amount, so it adds 20% of 110 = 22.',
         'ক্ৰমিক বৃদ্ধি পূৰণ হয়: 1.10 x 1.20 = 1.32, অৰ্থাৎ মুঠ 32% বৃদ্ধি, 30% নহয়। দ্বিতীয় 20% ইতিমধ্যে বঢ়া '
         'মানৰ ওপৰত, গতিকে 110 ৰ 20% = 22 যোগ হয়।'),
    43: ('Successive changes multiply: 1.20 x 0.80 = 0.96, which is 4% below the original, so the net change is a 4% '
         'decrease and not "no change". The 20% fall is taken on the larger amount.',
         'ক্ৰমিক পৰিৱৰ্তন পূৰণ হয়: 1.20 x 0.80 = 0.96, যি মূলৰ পৰা 4% কম, গতিকে মুঠ 4% হ্ৰাস, "কোনো পৰিৱৰ্তন '
         'নহয়" নহয়।'),
    44: ('The percentage is the part over the whole times 100: 20/80 x 100 = 1/4 x 100 = 25%. Twenty is one quarter of '
         'eighty.',
         'শতাংশ = অংশ / সম্পূৰ্ণ x 100 = 20/80 x 100 = 1/4 x 100 = 25%। বিশ, আশীৰ এক চতুৰ্থাংশ।'),
    45: ('The percentage is 50/200 x 100 = 1/4 x 100 = 25%. Fifty is one quarter of two hundred.',
         'শতাংশ = 50/200 x 100 = 1/4 x 100 = 25%।'),
    46: ('The percentage is 60/150 x 100 = 2/5 x 100 = 40%. Simplifying 60/150 by 30 gives 2/5.',
         'শতাংশ = 60/150 x 100 = 2/5 x 100 = 40%। 60/150 ক 30 ৰে হৰণ কৰিলে 2/5 পোৱা যায়।'),
    47: ('The percentage is 25/100 x 100 = 25%. A number out of 100 is already its own percentage.',
         'শতাংশ = 25/100 x 100 = 25%। 100 ৰ ওপৰত থকা সংখ্যাই নিজেই শতাংশ।'),
    48: ('To change a decimal to a percentage, multiply by 100: 0.08 x 100 = 8%. The decimal 0.08 means 8 hundredths, '
         'that is 8 out of 100.',
         'দশমিকক শতাংশলৈ নিবলৈ 100 ৰে পূৰণ কৰক: 0.08 x 100 = 8%। 0.08 মানে 8 শতাংশ।'),
    49: ('To change a percentage to a decimal, divide by 100: 75/100 = 0.75. Seventy-five per cent means 75 hundredths.',
         'শতাংশক দশমিকলৈ নিবলৈ 100 ৰে হৰণ কৰক: 75/100 = 0.75।'),
    50: ('The percentage is 480/600 x 100 = 48/60 x 100 = 4/5 x 100 = 80%. Simplifying in two steps keeps the '
         'arithmetic simple.',
         'শতাংশ = 480/600 x 100 = 48/60 x 100 = 4/5 x 100 = 80%।'),
    51: ('A percentage is the fraction times 100: 1/8 x 100 = 100/8 = 12.5%. An eighth is half of a quarter, and half '
         'of 25% is 12.5%.',
         'শতাংশ = 1/8 x 100 = 100/8 = 12.5%। অষ্টমাংশ চতুৰ্থাংশৰ আধা, আৰু 25% ৰ আধা 12.5%।'),
    52: ('The number who passed is 75% of 200 = 150, so the number who failed is 200 - 150 = 50. The failed share is '
         'the remaining 25%, and 25% of 200 is 50.',
         'উত্তীৰ্ণ = 200 ৰ 75% = 150, গতিকে অনুত্তীৰ্ণ = 200 - 150 = 50। অনুত্তীৰ্ণ অংশ 25%, আৰু 200 ৰ 25% = 50।'),
    53: ('A 10% decrease subtracts 10% of 400, that is 40, so the new price is 400 - 40 = 360 rupees. Multiplying by '
         '0.90 gives the same answer.',
         '10% হ্ৰাস মানে 400 ৰ 10% = 40 বিয়োগ, গতিকে নতুন দাম = 400 - 40 = 360 টকা। 0.90 ৰে পূৰণ কৰিলেও একেই।'),
}
