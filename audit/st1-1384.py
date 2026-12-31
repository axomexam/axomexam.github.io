"""Statistics, batch 1384, rows 0-31."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[33] = ("The mean of 4 observations is 25. Three of them are 20, 30 and 25. Find the missing observation.",
 "4 টা পৰ্যবেক্ষণৰ গড় 25। ইয়াৰে তিনিটা 20, 30 আৰু 25। নোহোৱা পৰ্যবেক্ষণটো নিৰ্ণয় কৰা।",
 [("27", "27"), ("25", "25"), ("23", "23"), ("75", "75")], 1)

R[0] = (
 "The data 3, 7, 9, 12, 15 is already in order and has five values, so the median is the third one, 9. 12 and 7 are "
 "neighbouring values, and 10.5 is the mean, not the median. "
 "Check: the median of 3, 7, 9, 12, 15 is 9.",
 "3, 7, 9, 12, 15 তথ্য ইতিমধ্যে ক্ৰমত আৰু পাঁচটা মান আছে, গতিকে মধ্যক তৃতীয়টো, অৰ্থাৎ 9। 12 আৰু 7 কাষৰীয়া মান, আৰু "
 "10.5 গড়, মধ্যক নহয়। পৰীক্ষা: 3, 7, 9, 12, 15 ৰ মধ্যক 9।")

R[1] = (
 "The mode is the value that appears most often: 3 occurs three times while 2, 4, 5 and 6 occur once each, so the mode "
 "is 3. 4, 5 and 6 are single values, and none of them repeats. "
 "Check: the mode of 2, 3, 3, 4, 5, 3, 6 is 3.",
 "বহুলক হ'ল সৰ্বাধিক বাৰ পোৱা মান: 3 তিনিবাৰ আছে, আনহাতে 2, 4, 5 আৰু 6 এটা এটাকৈ, গতিকে বহুলক 3। 4, 5 আৰু 6 "
 "একক মান, সিহঁতৰ কোনোৱে পুনৰাবৃত্তি নকৰে। পৰীক্ষা: 2, 3, 3, 4, 5, 3, 6 ৰ বহুলক 3।")

R[2] = (
 "The mean is the total divided by the count: 4 + 6 + 8 + 10 + 12 = 40 and 40/5 = 8. 40 is the sum before dividing, 6.67 "
 "comes from dividing 40 by six, and 10 is the largest value. "
 "Check: the mean of 4, 6, 8, 10, 12 is 8.",
 "গড় হ'ল মুঠক সংখ্যাৰে হৰণ কৰা ফল: 4 + 6 + 8 + 10 + 12 = 40 আৰু 40/5 = 8। 40 হৰণৰ আগৰ যোগফল, 6.67 ওলায় 40 ক ছয়েৰে "
 "হৰণ কৰিলে, আৰু 10 সৰ্বোচ্চ মান। পৰীক্ষা: 4, 6, 8, 10, 12 ৰ গড় 8।")

R[3] = (
 "The total is 5 + 9 + 11 + 15 = 40 over four values, so the mean is 40/4 = 10. 40 is the sum, 8 would divide by five, "
 "and 12 is a value above the mean. "
 "Check: the mean of 5, 9, 11, 15 is 10.",
 "মুঠ 5 + 9 + 11 + 15 = 40, চাৰিটা মানৰ ওপৰত, গতিকে গড় 40/4 = 10। 40 যোগফল, 8 হ'লে পাঁচেৰে হৰণ কৰা হ'লহেঁতেন, আৰু "
 "12 গড়তকৈ ওপৰৰ মান। পৰীক্ষা: 5, 9, 11, 15 ৰ গড় 10।")

R[4] = (
 "The sum is 12 + 18 + 24 + 30 + 36 = 120 and there are five values, so the mean is 120/5 = 24. 120 is the sum itself, "
 "20 comes from dividing by six, and 26 is a wrong average. "
 "Check: the mean of 12, 18, 24, 30, 36 is 24.",
 "যোগফল 12 + 18 + 24 + 30 + 36 = 120 আৰু পাঁচটা মান, গতিকে গড় 120/5 = 24। 120 যোগফলেই, 20 ওলায় ছয়েৰে হৰণ কৰিলে, "
 "আৰু 26 ভুল গড়। পৰীক্ষা: 12, 18, 24, 30, 36 ৰ গড় 24।")

R[5] = (
 "The total is 7 + 14 + 21 + 28 = 70 and there are four values, so the mean is 70/4 = 17.5. 70 is the sum, 14 is the "
 "second value, and 19.5 is a wrong average. "
 "Check: the mean of 7, 14, 21, 28 is 17.5.",
 "মুঠ 7 + 14 + 21 + 28 = 70 আৰু চাৰিটা মান, গতিকে গড় 70/4 = 17.5। 70 যোগফল, 14 দ্বিতীয় মান, আৰু 19.5 ভুল গড়। "
 "পৰীক্ষা: 7, 14, 21, 28 ৰ গড় 17.5।")

R[6] = (
 "The sum is 3 + 7 + 9 + 11 + 15 = 45 over five values, so the mean is 45/5 = 9. 45 is the sum, 7.5 divides by six, and "
 "11 is one of the values. Check: the mean of 3, 7, 9, 11, 15 is 9.",
 "যোগফল 3 + 7 + 9 + 11 + 15 = 45, পাঁচটা মানৰ ওপৰত, গতিকে গড় 45/5 = 9। 45 যোগফল, 7.5 এ ছয়েৰে হৰণ কৰে, আৰু 11 "
 "মানবোৰৰ এটা। পৰীক্ষা: 3, 7, 9, 11, 15 ৰ গড় 9।")

R[7] = (
 "With five values in order the median is the middle one, here 7. 3 and 11 are the smallest and largest, and 8 is the "
 "mean of the middle pair, which is not needed for an odd count. "
 "Check: the median of 3, 5, 7, 9, 11 is 7.",
 "পাঁচটা ক্ৰমিক মানৰ মাজৰটোৱেই মধ্যক, ইয়াত 7। 3 আৰু 11 সৰ্বনিম্ন তথা সৰ্বোচ্চ, আৰু 8 মাজৰ যোৰৰ গড়, যি অযুগ্ম "
 "সংখ্যাত নালাগে। পৰীক্ষা: 3, 5, 7, 9, 11 ৰ মধ্যক 7।")

R[8] = (
 "Six values in order give an even count, so the median is the average of the third and fourth: (10 + 12)/2 = 11. 11.17 "
 "is the mean of all six, 4 and 18 are the end values. "
 "Check: the median of 4, 8, 10, 12, 15, 18 is 11.",
 "ছটা ক্ৰমিক মান যুগ্ম সংখ্যা দিয়ে, গতিকে মধ্যক তৃতীয় আৰু চতুৰ্থৰ গড়: (10 + 12)/2 = 11। 11.17 ছয়োটাকে ধৰি গড়, 4 "
 "আৰু 18 মূৰৰ মান। পৰীক্ষা: 4, 8, 10, 12, 15, 18 ৰ মধ্যক 11।")

R[9] = (
 "The five values are in order, so the median is the third, 9. 9.4 is the mean of the data, 2 is the smallest and 17 "
 "the largest. Check: the median of 2, 6, 9, 13, 17 is 9.",
 "পাঁচটা মান ক্ৰমত, গতিকে মধ্যক তৃতীয়টো, 9। 9.4 তথ্যৰ গড়, 2 সৰ্বনিম্ন আৰু 17 সৰ্বোচ্চ। পৰীক্ষা: 2, 6, 9, 13, 17 ৰ "
 "মধ্যক 9।")

R[10] = (
 "Six values give an even count, so the median is the average of the third and fourth: (15 + 20)/2 = 17.5. 18.5 comes "
 "from averaging the wrong pair, 5 and 30 are the end values. "
 "Check: the median of 5, 10, 15, 20, 25, 30 is 17.5.",
 "ছটা মান যুগ্ম সংখ্যা, গতিকে মধ্যক তৃতীয় আৰু চতুৰ্থৰ গড়: (15 + 20)/2 = 17.5। 18.5 ভুল যোৰৰ গড়, 5 আৰু 30 মূৰৰ "
 "মান। পৰীক্ষা: 5, 10, 15, 20, 25, 30 ৰ মধ্যক 17.5।")

R[11] = (
 "The value 3 appears three times and every other value once, so the mode is 3. 3.33 is the mean of the data, 5 is the "
 "largest value, and 4 is a single occurrence. "
 "Check: the mode of 2, 3, 3, 4, 5, 3 is 3.",
 "3 মানটো তিনিবাৰ আছে আৰু বাকী প্ৰতিটো এবাৰ, গতিকে বহুলক 3। 3.33 তথ্যৰ গড়, 5 সৰ্বোচ্চ মান, আৰু 4 এবাৰহে আছে। "
 "পৰীক্ষা: 2, 3, 3, 4, 5, 3 ৰ বহুলক 3।")

R[12] = (
 "Eight appears three times, more often than any other value, so the mode is 8. 8.71 is the mean, 11 is the largest "
 "value, and 9 occurs once. Check: the mode of 7, 8, 8, 9, 10, 8, 11 is 8.",
 "আঠ তিনিবাৰ আছে, আন যিকোনো মানতকৈ বেছি, গতিকে বহুলক 8। 8.71 গড়, 11 সৰ্বোচ্চ মান, আৰু 9 এবাৰহে আছে। পৰীক্ষা: "
 "7, 8, 8, 9, 10, 8, 11 ৰ বহুলক 8।")

R[13] = (
 "Seven occurs three times while 6 occurs twice, so the mode is 7. 6.57 is the mean, 8 is the largest value, and 9 "
 "does not appear at all. Check: the mode of 5, 6, 6, 7, 7, 7, 8 is 7.",
 "সাত তিনিবাৰ আছে, আনহাতে 6 দুবাৰ, গতিকে বহুলক 7। 6.57 গড়, 8 সৰ্বোচ্চ মান, আৰু 9 তথ্যত নাই। পৰীক্ষা: 5, 6, 6, 7, "
 "7, 7, 8 ৰ বহুলক 7।")

R[14] = (
 "Two appears three times and the other values once each, so the mode is 2. 2.33 is the mean, 4 is the largest value, "
 "and 3 occurs only once. Check: the mode of 1, 2, 2, 3, 4, 2 is 2.",
 "দুই তিনিবাৰ আছে আৰু বাকী মানবোৰ এবাৰ এটা, গতিকে বহুলক 2। 2.33 গড়, 4 সৰ্বোচ্চ মান, আৰু 3 কেৱল এবাৰ আছে। পৰীক্ষা: "
 "1, 2, 2, 3, 4, 2 ৰ বহুলক 2।")

R[15] = (
 "The range is the largest value minus the smallest: 25 - 5 = 20. 25 and 5 are those two values themselves, and 30 is "
 "their sum. Check: the range of 12, 5, 18, 7, 25 is 20.",
 "পৰিসৰ হ'ল সৰ্বোচ্চ মান বিয়োগ সৰ্বনিম্ন: 25 - 5 = 20। 25 আৰু 5 সেই দুটা মানেই, আৰু 30 সিহঁতৰ যোগফল। পৰীক্ষা: "
 "12, 5, 18, 7, 25 ৰ পৰিসৰ 20।")

R[16] = (
 "The largest value is 60 and the smallest 15, so the range is 60 - 15 = 45. 60 and 15 are the end values and 75 is "
 "their sum. Check: the range of 40, 15, 60, 22 is 45.",
 "সৰ্বোচ্চ মান 60 আৰু সৰ্বনিম্ন 15, গতিকে পৰিসৰ 60 - 15 = 45। 60 আৰু 15 মূৰৰ মান, আৰু 75 সিহঁতৰ যোগফল। পৰীক্ষা: "
 "40, 15, 60, 22 ৰ পৰিসৰ 45।")

R[17] = (
 "The largest is 17 and the smallest 3, so the range is 17 - 3 = 14. 17 and 3 are the end values, and 20 is their sum. "
 "Check: the range of 9, 3, 17, 11, 6 is 14.",
 "সৰ্বোচ্চ 17 আৰু সৰ্বনিম্ন 3, গতিকে পৰিসৰ 17 - 3 = 14। 17 আৰু 3 মূৰৰ মান, আৰু 20 সিহঁতৰ যোগফল। পৰীক্ষা: 9, 3, 17, "
 "11, 6 ৰ পৰিসৰ 14।")

R[18] = (
 "The mean of a frequency table is the total of value times frequency divided by the total frequency: "
 "(10x2 + 20x3 + 30x5)/(2 + 3 + 5) = (20 + 60 + 150)/10 = 230/10 = 23. 230 is the numerator before dividing, 20.91 "
 "divides by 11, and 28 is a wrong average. "
 "Check: the distribution 10, 20, 30 with frequencies 2, 3, 5 has mean 23.",
 "কম্পাঙ্ক তালিকাৰ গড় হ'ল মান গুণ কম্পাঙ্কৰ যোগফলক মুঠ কম্পাঙ্কৰে হৰণ: (10x2 + 20x3 + 30x5)/(2 + 3 + 5) = "
 "(20 + 60 + 150)/10 = 230/10 = 23। 230 হৰণৰ আগৰ লৱ, 20.91 এ এঘাৰেৰে হৰণ কৰে, আৰু 28 ভুল গড়। পৰীক্ষা: 10, 20, 30 "
 "মান আৰু 2, 3, 5 কম্পাঙ্কৰ বিতৰণৰ গড় 23।")

R[19] = (
 "The weighted total is 5x4 + 10x6 + 15x8 + 20x2 = 20 + 60 + 120 + 40 = 240 over 4 + 6 + 8 + 2 = 20 observations, so "
 "the mean is 240/20 = 12. 240 is the numerator, 11.43 divides by 21, and 17 is a wrong average. "
 "Check: the mean of this distribution is 12.",
 "ওজনযুক্ত মুঠ 5x4 + 10x6 + 15x8 + 20x2 = 20 + 60 + 120 + 40 = 240, 4 + 6 + 8 + 2 = 20 টা পৰ্যবেক্ষণৰ ওপৰত, গতিকে "
 "গড় 240/20 = 12। 240 লৱ, 11.43 এ একৈশেৰে হৰণ কৰে, আৰু 17 ভুল গড়। পৰীক্ষা: এই বিতৰণৰ গড় 12।")

R[20] = (
 "The weighted total is 2x5 + 4x3 + 6x2 = 10 + 12 + 12 = 34 over 5 + 3 + 2 = 10 observations, so the mean is 34/10 = "
 "3.4. 34 is the numerator, 3.09 divides by 11, and 8.4 is a wrong average. "
 "Check: values 2, 4, 6 with frequencies 5, 3, 2 have mean 3.4.",
 "ওজনযুক্ত মুঠ 2x5 + 4x3 + 6x2 = 10 + 12 + 12 = 34, 5 + 3 + 2 = 10 টা পৰ্যবেক্ষণৰ ওপৰত, গতিকে গড় 34/10 = 3.4। 34 "
 "লৱ, 3.09 এ এঘাৰেৰে হৰণ কৰে, আৰু 8.4 ভুল গড়। পৰীক্ষা: 2, 4, 6 মান আৰু 5, 3, 2 কম্পাঙ্কৰ গড় 3.4।")

R[21] = (
 "The weighted total is 100x3 + 200x4 + 300x3 = 300 + 800 + 900 = 2000 over 3 + 4 + 3 = 10 observations, so the mean "
 "is 2000/10 = 200. 2000 is the numerator, 181.82 divides by 11, and 205 is a wrong average. "
 "Check: the distribution has mean 200.",
 "ওজনযুক্ত মুঠ 100x3 + 200x4 + 300x3 = 300 + 800 + 900 = 2000, 3 + 4 + 3 = 10 টা পৰ্যবেক্ষণৰ ওপৰত, গতিকে গড় "
 "2000/10 = 200। 2000 লৱ, 181.82 এ এঘাৰেৰে হৰণ কৰে, আৰু 205 ভুল গড়। পৰীক্ষা: বিতৰণটোৰ গড় 200।")

R[22] = (
 "The total frequency is 4 + 6 + 10 + 8 + 2 = 30, so the median lies at the 15th observation. The running totals reach "
 "10 after 10-20 and 20 after 20-30, so the median class is 20-30, and 20 + (15 - 10)/10 x 10 = 25. 27 and 23 come from "
 "wrong cumulative counts, and 15 is the half-way frequency. "
 "Check: the median of this grouped data is 25.",
 "মুঠ কম্পাঙ্ক 4 + 6 + 10 + 8 + 2 = 30, গতিকে মধ্যক 15 তম পৰ্যবেক্ষণত পৰে। 10-20 ৰ পিছত সঞ্চিত 10 আৰু 20-30 ৰ পিছত "
 "20, গতিকে মধ্যক শ্ৰেণী 20-30, আৰু 20 + (15 - 10)/10 x 10 = 25। 27 আৰু 23 ভুল সঞ্চিত গণনাৰ পৰা, আৰু 15 আধা কম্পাঙ্ক। "
 "পৰীক্ষা: এই শ্ৰেণীবদ্ধ তথ্যৰ মধ্যক 25।")

R[23] = (
 "The total frequency is 5 + 10 + 15 + 10 = 40, so the median is at the 20th observation. The running totals are 5, 15 "
 "and 30, so the median class is 20-30 and the median is 20 + (20 - 15)/15 x 10 = 20 + 3.33 = 23.33. 25.33 comes from a "
 "wrong cumulative count, 20 is the lower limit and 21.33 from a wrong class width. "
 "Check: the median of this grouped data is 23.33.",
 "মুঠ কম্পাঙ্ক 5 + 10 + 15 + 10 = 40, গতিকে মধ্যক 20 তম পৰ্যবেক্ষণত। সঞ্চিত 5, 15 আৰু 30, গতিকে মধ্যক শ্ৰেণী 20-30 "
 "আৰু মধ্যক 20 + (20 - 15)/15 x 10 = 20 + 3.33 = 23.33। 25.33 ভুল সঞ্চিত গণনাৰ পৰা, 20 নিম্ন সীমা, আৰু 21.33 ভুল "
 "শ্ৰেণী প্ৰস্থৰ পৰা। পৰীক্ষা: এই শ্ৰেণীবদ্ধ তথ্যৰ মধ্যক 23.33।")

R[24] = (
 "The grouped mode is L + (f1 - f0)/(2f1 - f0 - f2) x h with L = 20, f1 = 10, f0 = 6, f2 = 8 and h = 10: "
 "20 + (10 - 6)/(20 - 6 - 8) x 10 = 20 + 4/6 x 10 = 26.67. 24.67 uses the wrong pair of differences, 28.67 comes from "
 "a wrong denominator, and 20 is the lower limit alone. "
 "Check: the mode of this grouped data is 26.67.",
 "শ্ৰেণীবদ্ধ বহুলক L + (f1 - f0)/(2f1 - f0 - f2) x h, য'ত L = 20, f1 = 10, f0 = 6, f2 = 8 আৰু h = 10: "
 "20 + (10 - 6)/(20 - 6 - 8) x 10 = 20 + 4/6 x 10 = 26.67। 24.67 এ ভুল পাৰ্থক্যৰ যোৰ লয়, 28.67 ভুল হৰৰ পৰা, আৰু 20 "
 "কেৱল নিম্ন সীমা। পৰীক্ষা: এই শ্ৰেণীবদ্ধ তথ্যৰ বহুলক 26.67।")

R[25] = (
 "With L = 10, f1 = 12, f0 = 4, f2 = 6 and h = 10 the mode is 10 + (12 - 4)/(24 - 4 - 6) x 10 = 10 + 8/14 x 10 = "
 "15.71. 13.71 uses a wrong denominator, 17.71 a wrong difference, and 10 is the lower limit. "
 "Check: the mode of this grouped data is 15.71.",
 "L = 10, f1 = 12, f0 = 4, f2 = 6 আৰু h = 10 লৈ বহুলক 10 + (12 - 4)/(24 - 4 - 6) x 10 = 10 + 8/14 x 10 = 15.71। "
 "13.71 ভুল হৰ, 17.71 ভুল পাৰ্থক্য, আৰু 10 নিম্ন সীমা। পৰীক্ষা: এই শ্ৰেণীবদ্ধ তথ্যৰ বহুলক 15.71।")

R[26] = (
 "With L = 30, f1 = 15, f0 = 5, f2 = 10 and h = 10 the mode is 30 + (15 - 5)/(30 - 5 - 10) x 10 = 30 + 10/15 x 10 = "
 "36.67. 34.67 comes from a wrong denominator, 38.67 from a wrong difference, and 30 is the lower limit. "
 "Check: the mode of this grouped data is 36.67.",
 "L = 30, f1 = 15, f0 = 5, f2 = 10 আৰু h = 10 লৈ বহুলক 30 + (15 - 5)/(30 - 5 - 10) x 10 = 30 + 10/15 x 10 = 36.67। "
 "34.67 ভুল হৰৰ পৰা, 38.67 ভুল পাৰ্থক্যৰ পৰা, আৰু 30 নিম্ন সীমা। পৰীক্ষা: এই শ্ৰেণীবদ্ধ তথ্যৰ বহুলক 36.67।")

R[27] = (
 "The combined mean weights each class by its strength: (20 x 60 + 30 x 70)/50 = (1200 + 2100)/50 = 3300/50 = 66. 65 "
 "is the plain average of 60 and 70, 130 is their sum, and 71 is above both means. "
 "Check: the combined mean of the two classes is 66.",
 "সংযুক্ত গড়ে প্ৰতিটো শ্ৰেণীক সদস্য সংখ্যাৰে ওজন দিয়ে: (20 x 60 + 30 x 70)/50 = (1200 + 2100)/50 = 3300/50 = 66। "
 "65 হ'ল 60 আৰু 70 ৰ সৰল গড়, 130 সিহঁতৰ যোগফল, আৰু 71 দুয়ো গড়তকৈ ওপৰত। পৰীক্ষা: দুয়ো শ্ৰেণীৰ সংযুক্ত গড় 66।")

R[28] = (
 "The combined mean is (15 x 40 + 25 x 60)/40 = (600 + 1500)/40 = 2100/40 = 52.5. 50 is the plain average of the two "
 "means, 100 is their sum, and 57.5 would need the classes to be the other way round. "
 "Check: the combined mean of the two classes is 52.5.",
 "সংযুক্ত গড় (15 x 40 + 25 x 60)/40 = (600 + 1500)/40 = 2100/40 = 52.5। 50 হ'ল দুয়ো গড়ৰ সৰল গড়, 100 সিহঁতৰ "
 "যোগফল, আৰু 57.5 ৰ বাবে শ্ৰেণী দুটা ওলোটা হ'ব লাগিলেহেঁতেন। পৰীক্ষা: দুয়ো শ্ৰেণীৰ সংযুক্ত গড় 52.5।")

R[29] = (
 "The combined mean is (10 x 50 + 40 x 75)/50 = (500 + 3000)/50 = 3500/50 = 70. 62.5 is the plain average, 125 is the "
 "sum of the means, and 75 is class B's own mean. "
 "Check: the combined mean of the two classes is 70.",
 "সংযুক্ত গড় (10 x 50 + 40 x 75)/50 = (500 + 3000)/50 = 3500/50 = 70। 62.5 সৰল গড়, 125 গড় দুটাৰ যোগফল, আৰু 75 "
 "শ্ৰেণী B ৰ নিজৰ গড়। পৰীক্ষা: দুয়ো শ্ৰেণীৰ সংযুক্ত গড় 70।")

R[30] = (
 "The combined mean is (12 x 30 + 18 x 45)/30 = (360 + 810)/30 = 1170/30 = 39. 37.5 is the plain average, 75 is the "
 "sum of the means, and 44 is above both. "
 "Check: the combined mean of the two classes is 39.",
 "সংযুক্ত গড় (12 x 30 + 18 x 45)/30 = (360 + 810)/30 = 1170/30 = 39। 37.5 সৰল গড়, 75 গড় দুটাৰ যোগফল, আৰু 44 "
 "দুয়োটাতকৈ ওপৰত। পৰীক্ষা: দুয়ো শ্ৰেণীৰ সংযুক্ত গড় 39।")

R[31] = (
 "A mean of 20 over five observations means the total is 5 x 20 = 100. The four known values add to 18 + 22 + 19 + 21 = "
 "80, so the missing value is 100 - 80 = 20. 80 is the sum of the known values and 22 is the largest of them. "
 "Check: with 18, 22, 19, 21 and 20 the mean is 20.",
 "পাঁচটা পৰ্যবেক্ষণৰ গড় 20 মানে মুঠ 5 x 20 = 100। জনা চাৰিটা মানৰ যোগফল 18 + 22 + 19 + 21 = 80, গতিকে নোহোৱা মান "
 "100 - 80 = 20। 80 জনা মানৰ যোগফল আৰু 22 তাৰ ভিতৰত সৰ্বোচ্চ। পৰীক্ষা: 18, 22, 19, 21 আৰু 20 লৈ গড় 20 হয়।")

T[7] = ("মধ্যক নিৰ্ণয়ৰ বাবে তথ্য প্ৰথমে সৰুৰ পৰা ডাঙৰলৈ সজাই লোৱা হয়, যি ইয়াত ইতিমধ্যে কৰা আছে।")
T[9] = ("মধ্যক কেৱল ক্ৰমৰ ওপৰত নিৰ্ভৰ কৰে, মানবোৰৰ পাৰ্থক্যৰ ওপৰত নহয়।")
T[10] = ("যুগ্ম সংখ্যক মানৰ ক্ষেত্ৰত মাজৰ দুটাৰ গড় লোৱাটোৱেই নিয়ম, গতিকে 17.5 ওলায়।")
T[11] = ("বহুলক নিৰ্ণয় কৰিবলৈ প্ৰতিটো মান কিমান বাৰ আছে গণি ল'ব লাগে, যোগফলৰ প্ৰয়োজন নাই।")
T[12] = ("বহুলকৰ বাবে মানবোৰ ক্ৰমত থকা নালাগে, কেৱল কম্পাঙ্ক চাব লাগে।")
T[13] = ("ইয়াত 6 ৰ কম্পাঙ্ক 2 আৰু 7 ৰ কম্পাঙ্ক 3, গতিকে 7 বেছি বাৰ পোৱা মান।")
T[14] = ("তিনিবাৰ পোৱা মানটোৱেই বহুলক, গতিকে 2 শুদ্ধ উত্তৰ।")
T[15] = ("পৰিসৰে তথ্য কিমান বিস্তৃত তাক দেখুৱায়, গতিকে সৰ্বোচ্চ আৰু সৰ্বনিম্নৰ পাৰ্থক্যই ইয়াৰ মান।")
T[16] = ("পৰিসৰ নিৰ্ণয়ত মাজৰ মানবোৰৰ কোনো ভূমিকা নাই, কেৱল দুয়ো মূৰৰ মান লাগে।")
T[17] = ("গতিকে তথ্যখন 3 ৰ পৰা 17 লৈ বিস্তৃত, আৰু পৰিসৰ 14।")
T[30] = ("শ্ৰেণী দুটাৰ সদস্য সংখ্যা বেলেগ বেলেগ, গতিকে সৰল গড়ে শুদ্ধ উত্তৰ নিদিয়ে।")
