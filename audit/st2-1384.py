"""Statistics, batch 1384, rows 32-63."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[43] = ("Find the standard deviation of the data: 5, 5, 5, 5.",
 "তথ্য 5, 5, 5, 5 ৰ প্ৰমাণ বিচ্যুতি নিৰ্ণয় কৰা।",
 [("0.0", "0.0"), ("1.0", "1.0"), ("2.0", "2.0"), ("5.0", "5.0")], 0)
S[59] = ("Find the mean of the following distribution: values 1, 2, 3, 4 with frequencies 2, 3, 4, 1.",
 "তলৰ বিতৰণৰ গড় নিৰ্ণয় কৰা: মান 1, 2, 3, 4 আৰু কম্পাঙ্ক 2, 3, 4, 1।",
 [("24", "24"), ("6.4", "6.4"), ("4.0", "4.0"), ("2.4", "2.4")], 3)

T[9] = ("মধ্যক কেৱল ক্ৰমৰ ওপৰত নিৰ্ভৰ কৰে, মানবোৰৰ পাৰ্থক্যৰ ওপৰত নহয়। ইয়াত পাঁচটা মান থকা বাবে তৃতীয়টোৱেই "
 "মধ্যক, আৰু সেয়া 9।")

R[32] = (
 "A mean of 15 over six observations means the total is 6 x 15 = 90. The five known values add to 12 + 18 + 14 + 16 + 13 "
 "= 73, so the missing value is 90 - 73 = 17. 73 is the sum of the known values, 15 is the mean, and 19 would overshoot "
 "the total. Check: with the five values and 17 the mean is 15.",
 "ছটা পৰ্যবেক্ষণৰ গড় 15 মানে মুঠ 6 x 15 = 90। জনা পাঁচটা মানৰ যোগফল 12 + 18 + 14 + 16 + 13 = 73, গতিকে নোহোৱা মান "
 "90 - 73 = 17। 73 জনা মানৰ যোগফল, 15 গড়, আৰু 19 হ'লে মুঠ বাঢ়ি যাব। পৰীক্ষা: পাঁচটা মান আৰু 17 লৈ গড় 15 হয়।")

R[33] = (
 "A mean of 25 over four observations means the total is 4 x 25 = 100. The three known values add to 20 + 30 + 25 = 75, "
 "so the missing value is 100 - 75 = 25. 75 is the sum of the known values, 27 overshoots the total, and 23 falls short. "
 "Check: with 20, 30, 25 and 25 the mean is 25.",
 "চাৰিটা পৰ্যবেক্ষণৰ গড় 25 মানে মুঠ 4 x 25 = 100। জনা তিনিটা মানৰ যোগফল 20 + 30 + 25 = 75, গতিকে নোহোৱা মান "
 "100 - 75 = 25। 75 জনা মানৰ যোগফল, 27 এ মুঠ বঢ়ায়, আৰু 23 এ কমায়। পৰীক্ষা: 20, 30, 25 আৰু 25 লৈ গড় 25 হয়।")

R[34] = (
 "Adding 5 to every observation adds 5 to the total, and dividing by the same number of observations leaves the mean 5 "
 "higher. 0 would mean no change, 10 doubles the shift, and 2.5 wrongly halves it. "
 "Check: adding 5 to every value raises the mean by 5.",
 "প্ৰতিটো পৰ্যবেক্ষণত 5 যোগ কৰিলে মুঠত 5 যোগ হয়, আৰু একেই সংখ্যাৰে হৰণ কৰিলে গড় 5 বাঢ়ে। 0 মানে কোনো পৰিৱৰ্তন নাই, "
 "10 এ পৰিৱৰ্তন দুগুণ কৰে, আৰু 2.5 এ ভুলকৈ আধা কৰে। পৰীক্ষা: প্ৰতিটো মানত 5 যোগ কৰিলে গড় 5 বাঢ়ে।")

R[35] = (
 "The mean moves by exactly the amount added to each observation, so it rises by 10. 0 would mean the mean is unchanged, "
 "20 doubles the shift, and 5.0 halves it. "
 "Check: adding 10 to every value raises the mean by 10.",
 "প্ৰতিটো পৰ্যবেক্ষণত যিমান যোগ কৰা হয়, গড়ো সিমানেই সৰে, গতিকে 10 বাঢ়ে। 0 মানে গড় অপৰিৱৰ্তিত, 20 এ পৰিৱৰ্তন "
 "দুগুণ কৰে, আৰু 5.0 এ আধা কৰে। পৰীক্ষা: প্ৰতিটো মানত 10 যোগ কৰিলে গড় 10 বাঢ়ে।")

R[36] = (
 "A constant added to every observation passes straight into the mean, so the increase is 7. 0 would deny any change, 14 "
 "doubles it, and 3.5 halves it. "
 "Check: adding 7 to every value raises the mean by 7.",
 "প্ৰতিটো পৰ্যবেক্ষণত যোগ কৰা ধ্ৰুৱকটো পোনপটীয়াকৈ গড়ত সোমায়, গতিকে বৃদ্ধি 7। 0 এ কোনো পৰিৱৰ্তন নাই বুলি কয়, 14 এ "
 "দুগুণ কৰে, আৰু 3.5 এ আধা কৰে। পৰীক্ষা: প্ৰতিটো মানত 7 যোগ কৰিলে গড় 7 বাঢ়ে।")

R[37] = (
 "The shift in the mean equals the constant added, so the mean rises by 12. 0 leaves the mean alone, 24 doubles the "
 "shift, and 6.0 halves it. Check: adding 12 to every value raises the mean by 12.",
 "গড়ৰ সৰণ যোগ কৰা ধ্ৰুৱকটোৰ সমান, গতিকে গড় 12 বাঢ়ে। 0 এ গড় অচল ৰাখে, 24 এ সৰণ দুগুণ কৰে, আৰু 6.0 এ আধা কৰে। "
 "পৰীক্ষা: প্ৰতিটো মানত 12 যোগ কৰিলে গড় 12 বাঢ়ে।")

R[38] = (
 "The first ten natural numbers are 1 to 10, whose total is 55, so the mean is 55/10 = 5.5. 5.0 is the median of the "
 "list, 10 is the largest number, and 10.5 would be the mean of the first twenty. "
 "Check: the mean of the first ten natural numbers is 5.5.",
 "প্ৰথম দহটা স্বাভাৱিক সংখ্যা 1 ৰ পৰা 10, যাৰ যোগফল 55, গতিকে গড় 55/10 = 5.5। 5.0 তালিকাৰ মধ্যক, 10 সৰ্বোচ্চ "
 "সংখ্যা, আৰু 10.5 প্ৰথম বিশটাৰ গড় হ'লহেঁতেন। পৰীক্ষা: প্ৰথম দহটা স্বাভাৱিক সংখ্যাৰ গড় 5.5।")

R[39] = (
 "The first twenty natural numbers add to 20 x 21/2 = 210, so the mean is 210/20 = 10.5. 10.0 is the median, 20 is the "
 "largest number, and 15.5 is a wrong average. "
 "Check: the mean of the first twenty natural numbers is 10.5.",
 "প্ৰথম বিশটা স্বাভাৱিক সংখ্যাৰ যোগফল 20 x 21/2 = 210, গতিকে গড় 210/20 = 10.5। 10.0 মধ্যক, 20 সৰ্বোচ্চ সংখ্যা, আৰু "
 "15.5 ভুল গড়। পৰীক্ষা: প্ৰথম বিশটা স্বাভাৱিক সংখ্যাৰ গড় 10.5।")

R[40] = (
 "The first fifty natural numbers add to 50 x 51/2 = 1275, so the mean is 1275/50 = 25.5. 25.0 is the median, 50 is the "
 "largest number, and 30.5 is a wrong average. "
 "Check: the mean of the first fifty natural numbers is 25.5.",
 "প্ৰথম পঞ্চাশটা স্বাভাৱিক সংখ্যাৰ যোগফল 50 x 51/2 = 1275, গতিকে গড় 1275/50 = 25.5। 25.0 মধ্যক, 50 সৰ্বোচ্চ "
 "সংখ্যা, আৰু 30.5 ভুল গড়। পৰীক্ষা: প্ৰথম পঞ্চাশটা স্বাভাৱিক সংখ্যাৰ গড় 25.5।")

R[41] = (
 "The first hundred natural numbers add to 100 x 101/2 = 5050, so the mean is 5050/100 = 50.5. 50.0 is the median, 100 "
 "is the largest number, and 55.5 is a wrong average. "
 "Check: the mean of the first hundred natural numbers is 50.5.",
 "প্ৰথম এশটা স্বাভাৱিক সংখ্যাৰ যোগফল 100 x 101/2 = 5050, গতিকে গড় 5050/100 = 50.5। 50.0 মধ্যক, 100 সৰ্বোচ্চ "
 "সংখ্যা, আৰু 55.5 ভুল গড়। পৰীক্ষা: প্ৰথম এশটা স্বাভাৱিক সংখ্যাৰ গড় 50.5।")

R[42] = (
 "The mean of 2, 4, 6, 8 is 5, so the deviations are -3, -1, 1 and 3. Their squares are 9, 1, 1 and 9, which average "
 "20/4 = 5, and the square root of 5 is 2.24. 5.0 is the variance before the square root, 3.24 and 1.24 are wrong roots. "
 "Check: the standard deviation of 2, 4, 6, 8 is 2.24.",
 "2, 4, 6, 8 ৰ গড় 5, গতিকে বিচ্যুতি -3, -1, 1 আৰু 3। সিহঁতৰ বৰ্গ 9, 1, 1 আৰু 9, যাৰ গড় 20/4 = 5, আৰু 5 ৰ বৰ্গমূল "
 "2.24। 5.0 বৰ্গমূলৰ আগৰ প্ৰসৰণ, 3.24 আৰু 1.24 ভুল মূল। পৰীক্ষা: 2, 4, 6, 8 ৰ প্ৰমাণ বিচ্যুতি 2.24।")

R[43] = (
 "Every value is 5, so the mean is 5 and every deviation is 0; the variance and the standard deviation are both 0. 1.0 "
 "and 2.0 assume some spread that the data does not have, and 5.0 is the value itself. "
 "Check: a data set with no variation has a standard deviation of 0.",
 "প্ৰতিটো মান 5, গতিকে গড় 5 আৰু প্ৰতিটো বিচ্যুতি 0; প্ৰসৰণ আৰু প্ৰমাণ বিচ্যুতি দুয়ো 0। 1.0 আৰু 2.0 এ এনে বিস্তাৰ "
 "ধৰে যি তথ্যত নাই, আৰু 5.0 মানটো নিজেই। পৰীক্ষা: ভিন্নতা নথকা তথ্যৰ প্ৰমাণ বিচ্যুতি 0।")

R[44] = (
 "The mean of 1, 3, 5, 7 is 4, so the deviations are -3, -1, 1 and 3, whose squares average 20/4 = 5; the square root of "
 "5 is 2.24. 5.0 is the variance, 3.24 and 1.24 are wrong roots. "
 "Check: the standard deviation of 1, 3, 5, 7 is 2.24.",
 "1, 3, 5, 7 ৰ গড় 4, গতিকে বিচ্যুতি -3, -1, 1 আৰু 3, যাৰ বৰ্গৰ গড় 20/4 = 5; 5 ৰ বৰ্গমূল 2.24। 5.0 প্ৰসৰণ, 3.24 আৰু "
 "1.24 ভুল মূল। পৰীক্ষা: 1, 3, 5, 7 ৰ প্ৰমাণ বিচ্যুতি 2.24।")

R[45] = (
 "The total is 6 + 8 + 10 + 12 + 14 = 50 over five values, so the mean is 50/5 = 10. 50 is the sum, 11 and 9 are "
 "wrong averages that ignore the symmetry about 10. "
 "Check: the mean of 6, 8, 10, 12, 14 is 10.",
 "মুঠ 6 + 8 + 10 + 12 + 14 = 50, পাঁচটা মানৰ ওপৰত, গতিকে গড় 50/5 = 10। 50 যোগফল, 11 আৰু 9 ভুল গড় যি 10 ৰ চাৰিওফালৰ "
 "সমতা আওকাণ কৰে। পৰীক্ষা: 6, 8, 10, 12, 14 ৰ গড় 10।")

R[46] = (
 "The total is 9 + 12 + 15 + 18 = 54 over four values, so the mean is 54/4 = 13.5. 54 is the sum, 14.5 and 12.5 are "
 "wrong averages. Check: the mean of 9, 12, 15, 18 is 13.5.",
 "মুঠ 9 + 12 + 15 + 18 = 54, চাৰিটা মানৰ ওপৰত, গতিকে গড় 54/4 = 13.5। 54 যোগফল, 14.5 আৰু 12.5 ভুল গড়। পৰীক্ষা: "
 "9, 12, 15, 18 ৰ গড় 13.5।")

R[47] = (
 "The five values add to 11 + 13 + 15 + 17 + 19 = 75, so the mean is 75/5 = 15. 75 is the sum, 16 and 14 are wrong "
 "averages. Check: the mean of 11, 13, 15, 17, 19 is 15.",
 "পাঁচটা মান যোগ হৈ 11 + 13 + 15 + 17 + 19 = 75, গতিকে গড় 75/5 = 15। 75 যোগফল, 16 আৰু 14 ভুল গড়। পৰীক্ষা: "
 "11, 13, 15, 17, 19 ৰ গড় 15।")

R[48] = (
 "Five values in order put the median at the third, 12. 6 and 18 are the end values, and 14 is the average of the last "
 "two. Check: the median of 6, 9, 12, 15, 18 is 12.",
 "পাঁচটা ক্ৰমিক মানৰ মধ্যক তৃতীয়টো, 12। 6 আৰু 18 মূৰৰ মান, আৰু 14 শেষ দুটাৰ গড়। পৰীক্ষা: 6, 9, 12, 15, 18 ৰ "
 "মধ্যক 12।")

R[49] = (
 "Four values give an even count, so the median is the average of the middle two: (20 + 30)/2 = 25. 10 and 40 are the "
 "end values, and 27 is a wrong average. "
 "Check: the median of 10, 20, 30, 40 is 25.",
 "চাৰিটা মান যুগ্ম সংখ্যা, গতিকে মধ্যক মাজৰ দুটাৰ গড়: (20 + 30)/2 = 25। 10 আৰু 40 মূৰৰ মান, আৰু 27 ভুল গড়। "
 "পৰীক্ষা: 10, 20, 30, 40 ৰ মধ্যক 25।")

R[50] = (
 "Six values give an even count, so the median is the average of the third and fourth: (15 + 19)/2 = 17. 7 and 27 are "
 "the end values, and 19 is one of the middle pair. "
 "Check: the median of 7, 11, 15, 19, 23, 27 is 17.",
 "ছটা মান যুগ্ম সংখ্যা, গতিকে মধ্যক তৃতীয় আৰু চতুৰ্থৰ গড়: (15 + 19)/2 = 17। 7 আৰু 27 মূৰৰ মান, আৰু 19 মাজৰ যোৰৰ "
 "এটা। পৰীক্ষা: 7, 11, 15, 19, 23, 27 ৰ মধ্যক 17।")

R[51] = (
 "The value 5 appears twice and the others once, so the mode is 5. 5.4 is the mean, 7 is the largest value, and 6 "
 "occurs once. Check: the mode of 4, 5, 5, 6, 7 is 5.",
 "5 মানটো দুবাৰ আছে আৰু বাকীবোৰ এবাৰ, গতিকে বহুলক 5। 5.4 গড়, 7 সৰ্বোচ্চ মান, আৰু 6 এবাৰহে আছে। পৰীক্ষা: 4, 5, 5, 6, "
 "7 ৰ বহুলক 5।")

R[52] = (
 "Two appears twice and every other value once, so the mode is 2. 3.2 is the mean, 5 is the largest value, and 3 "
 "occurs once. Check: the mode of 2, 2, 3, 4, 5 is 2.",
 "দুই দুবাৰ আছে আৰু বাকী প্ৰতিটো এবাৰ, গতিকে বহুলক 2। 3.2 গড়, 5 সৰ্বোচ্চ মান, আৰু 3 এবাৰহে আছে। পৰীক্ষা: 2, 2, 3, 4, "
 "5 ৰ বহুলক 2।")

R[53] = (
 "Ten appears twice while the other values appear once, so the mode is 10. 10.4 is the mean, 12 is the largest value, "
 "and 11 occurs once. Check: the mode of 9, 10, 10, 11, 12 is 10.",
 "দহ দুবাৰ আছে, আন মানবোৰ এবাৰ, গতিকে বহুলক 10। 10.4 গড়, 12 সৰ্বোচ্চ মান, আৰু 11 এবাৰহে আছে। পৰীক্ষা: 9, 10, 10, "
 "11, 12 ৰ বহুলক 10।")

R[54] = (
 "The largest value is 30 and the smallest 4, so the range is 30 - 4 = 26. 30 and 4 are the end values, and 34 is their "
 "sum. Check: the range of 15, 4, 22, 9, 30 is 26.",
 "সৰ্বোচ্চ মান 30 আৰু সৰ্বনিম্ন 4, গতিকে পৰিসৰ 30 - 4 = 26। 30 আৰু 4 মূৰৰ মান, আৰু 34 সিহঁতৰ যোগফল। পৰীক্ষা: 15, 4, "
 "22, 9, 30 ৰ পৰিসৰ 26।")

R[55] = (
 "The largest is 70 and the smallest 12, so the range is 70 - 12 = 58. 70 and 12 are the end values, and 82 is their "
 "sum. Check: the range of 50, 12, 70, 33 is 58.",
 "সৰ্বোচ্চ 70 আৰু সৰ্বনিম্ন 12, গতিকে পৰিসৰ 70 - 12 = 58। 70 আৰু 12 মূৰৰ মান, আৰু 82 সিহঁতৰ যোগফল। পৰীক্ষা: 50, 12, "
 "70, 33 ৰ পৰিসৰ 58।")

R[56] = (
 "The largest is 19 and the smallest 2, so the range is 19 - 2 = 17. 19 and 2 are the end values, and 21 is their sum. "
 "Check: the range of 8, 2, 19, 14 is 17.",
 "সৰ্বোচ্চ 19 আৰু সৰ্বনিম্ন 2, গতিকে পৰিসৰ 19 - 2 = 17। 19 আৰু 2 মূৰৰ মান, আৰু 21 সিহঁতৰ যোগফল। পৰীক্ষা: 8, 2, 19, "
 "14 ৰ পৰিসৰ 17।")

R[57] = (
 "The weighted total is 10x3 + 30x4 + 50x3 = 30 + 120 + 150 = 300 over 3 + 4 + 3 = 10 observations, so the mean is "
 "300/10 = 30. 300 is the numerator, 34 and 26 are wrong averages. "
 "Check: values 10, 30, 50 with frequencies 3, 4, 3 have mean 30.",
 "ওজনযুক্ত মুঠ 10x3 + 30x4 + 50x3 = 30 + 120 + 150 = 300, 3 + 4 + 3 = 10 টা পৰ্যবেক্ষণৰ ওপৰত, গতিকে গড় 300/10 = "
 "30। 300 লৱ, 34 আৰু 26 ভুল গড়। পৰীক্ষা: 10, 30, 50 মান আৰু 3, 4, 3 কম্পাঙ্কৰ গড় 30।")

R[58] = (
 "The weighted total is 20x5 + 40x2 + 60x3 = 100 + 80 + 180 = 360 over 5 + 2 + 3 = 10 observations, so the mean is "
 "360/10 = 36. 360 is the numerator, 40 is the middle value, and 32 is a wrong average. "
 "Check: the distribution has mean 36.",
 "ওজনযুক্ত মুঠ 20x5 + 40x2 + 60x3 = 100 + 80 + 180 = 360, 5 + 2 + 3 = 10 টা পৰ্যবেক্ষণৰ ওপৰত, গতিকে গড় 360/10 = "
 "36। 360 লৱ, 40 মাজৰ মান, আৰু 32 ভুল গড়। পৰীক্ষা: বিতৰণটোৰ গড় 36।")

R[59] = (
 "The weighted total is 1x2 + 2x3 + 3x4 + 4x1 = 2 + 6 + 12 + 4 = 24 over 2 + 3 + 4 + 1 = 10 observations, so the mean "
 "is 24/10 = 2.4. 24 is the numerator, 6.4 divides by the wrong total, and 4.0 is the largest value. "
 "Check: the distribution has mean 2.4.",
 "ওজনযুক্ত মুঠ 1x2 + 2x3 + 3x4 + 4x1 = 2 + 6 + 12 + 4 = 24, 2 + 3 + 4 + 1 = 10 টা পৰ্যবেক্ষণৰ ওপৰত, গতিকে গড় "
 "24/10 = 2.4। 24 লৱ, 6.4 এ ভুল মুঠেৰে হৰণ কৰে, আৰু 4.0 সৰ্বোচ্চ মান। পৰীক্ষা: বিতৰণটোৰ গড় 2.4।")

R[60] = (
 "The combined mean is (30 x 55 + 20 x 45)/50 = (1650 + 900)/50 = 2550/50 = 51. 50 is the plain average of 55 and 45, "
 "100 is their sum, and 56 is above both means. "
 "Check: the combined mean of the two classes is 51.",
 "সংযুক্ত গড় (30 x 55 + 20 x 45)/50 = (1650 + 900)/50 = 2550/50 = 51। 50 হ'ল 55 আৰু 45 ৰ সৰল গড়, 100 সিহঁতৰ "
 "যোগফল, আৰু 56 দুয়ো গড়তকৈ ওপৰত। পৰীক্ষা: দুয়ো শ্ৰেণীৰ সংযুক্ত গড় 51।")

R[61] = (
 "The combined mean is (25 x 70 + 35 x 50)/60 = (1750 + 1750)/60 = 3500/60 = 58.33. 60 is the plain average, 120 is the "
 "sum of the means, and 63.33 weights the classes the wrong way. "
 "Check: the combined mean of the two classes is 58.33.",
 "সংযুক্ত গড় (25 x 70 + 35 x 50)/60 = (1750 + 1750)/60 = 3500/60 = 58.33। 60 সৰল গড়, 120 গড় দুটাৰ যোগফল, আৰু "
 "63.33 এ শ্ৰেণীত ভুল ওজন দিয়ে। পৰীক্ষা: দুয়ো শ্ৰেণীৰ সংযুক্ত গড় 58.33।")

R[62] = (
 "The combined mean is (40 x 65 + 10 x 85)/50 = (2600 + 850)/50 = 3450/50 = 69. 75 is the plain average, 150 is the sum "
 "of the means, and 74 is above both. "
 "Check: the combined mean of the two classes is 69.",
 "সংযুক্ত গড় (40 x 65 + 10 x 85)/50 = (2600 + 850)/50 = 3450/50 = 69। 75 সৰল গড়, 150 গড় দুটাৰ যোগফল, আৰু 74 "
 "দুয়োটাতকৈ ওপৰত। পৰীক্ষা: দুয়ো শ্ৰেণীৰ সংযুক্ত গড় 69।")

R[63] = (
 "The first eight natural numbers add to 8 x 9/2 = 36, so the mean is 36/8 = 4.5. 4.0 is the median, 8 is the largest "
 "number, and 9.5 is a wrong average. "
 "Check: the mean of the first eight natural numbers is 4.5.",
 "প্ৰথম আঠটা স্বাভাৱিক সংখ্যাৰ যোগফল 8 x 9/2 = 36, গতিকে গড় 36/8 = 4.5। 4.0 মধ্যক, 8 সৰ্বোচ্চ সংখ্যা, আৰু 9.5 ভুল "
 "গড়। পৰীক্ষা: প্ৰথম আঠটা স্বাভাৱিক সংখ্যাৰ গড় 4.5।")

T[37] = ("গড়ৰ এই ধৰ্ম প্ৰতিটো পৰ্যবেক্ষণত একেই ধ্ৰুৱক যোগ কৰিলে সদায় খাটে, তথ্যৰ আকাৰ যিয়েই নহওক।")
T[39] = ("গতিকে যোগফল 210 আৰু পৰ্যবেক্ষণ 20, যাৰ পৰা গড় 10.5 ওলায়।")
T[40] = ("গতিকে যোগফল 1275 আৰু পৰ্যবেক্ষণ 50, যাৰ পৰা গড় 25.5 ওলায়।")
T[41] = ("গতিকে যোগফল 5050 আৰু পৰ্যবেক্ষণ 100, যাৰ পৰা গড় 50.5 ওলায়।")
T[46] = ("চাৰিটা মান সুষমভাৱে বাঢ়িছে, গতিকে গড়টো 12 আৰু 15 ৰ ঠিক মাজত পৰে।")
T[48] = ("তথ্য ইতিমধ্যে ক্ৰমত আছে, গতিকে সজোৱাৰ প্ৰয়োজন নাই।")
T[49] = ("যুগ্ম সংখ্যক মানত মাজৰ দুটাৰ গড় লোৱাটোৱেই নিয়ম।")
T[51] = ("দুবাৰ পোৱা মানটোৱেই বহুলক, গতিকে 5 শুদ্ধ উত্তৰ।")
T[52] = ("ইয়াত 2 ৰ কম্পাঙ্ক 2 আৰু বাকীবোৰৰ 1, গতিকে 2 বহুলক।")
T[53] = ("10 ৰ কম্পাঙ্ক 2, গতিকে সেইটোৱেই সৰ্বাধিক বাৰ পোৱা মান।")
T[54] = ("মাজৰ মানবোৰে পৰিসৰত কোনো ভূমিকা নাখায়, কেৱল দুয়ো মূৰৰ মান লাগে।")
T[55] = ("গতিকে তথ্যখন 12 ৰ পৰা 70 লৈ বিস্তৃত, আৰু পৰিসৰ 58।")
T[56] = ("গতিকে তথ্যখন 2 ৰ পৰা 19 লৈ বিস্তৃত, আৰু পৰিসৰ 17।")
T[62] = ("শ্ৰেণী A ত 40 জন আৰু B ত 10 জন, গতিকে গড় A ৰ ফালে বেছি হালি থাকিব।")
T[63] = ("গতিকে যোগফল 36 আৰু পৰ্যবেক্ষণ 8, যাৰ পৰা গড় 4.5 ওলায়।")
