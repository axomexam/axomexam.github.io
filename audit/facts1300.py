"""Batch 1300, statistics and data interpretation: working and wrong-choice note per row."""

ROWS = {}

ROWS[0] = ('The sum is 150 and there are 5 values, so the mean is 150 ÷ 5 = 30.',
 'যোগফল 150 আৰু মান 5, সেয়ে গড় 150 ÷ 5 = 30।',
 '35, 40 and 25 are none of them the quotient of 150 by 5, they are single values or wrong sums.',
 '35, 40 আৰু 25 ৰ এটাও 150 ÷ 5 ৰ ভাগফল নহয়।')
ROWS[1] = ('With five values in order the median is the third one, which is 9.',
 'ক্ৰমত পাঁচটা মান থকাৰ বাবে মধ্যমা তৃতীয়টো, অৰ্থাৎ 9।',
 '7 is the second value, 15 the last and 12 the fourth, none of which stands in the middle.',
 '7 দ্বিতীয়, 15 শেষ আৰু 12 চতুৰ্থ মান।')
ROWS[2] = ('The value 6 appears three times and every other value once, so the mode is 6.',
 '6 মান তিনি বাৰ আৰু বাকী প্ৰতিটো এবাৰহে, সেয়ে বহুলক 6।',
 '7, 5 and 8 each appear once only, so none of them is the most frequent value.',
 '7, 5 আৰু 8 প্ৰতিটো এবাৰহে আছে।')
ROWS[3] = ('The range is the largest minus the smallest, 30 − 8 = 22.',
 'পৰিসৰ আটাইতকৈ ডাঙৰৰ পৰা আটাইতকৈ সৰু বিয়োগ, 30 − 8 = 22।',
 '8 is the smallest value, 30 the largest and 18 a middle value, so none of them is the spread.',
 '8 আটাইতকৈ সৰু, 30 আটাইতকৈ ডাঙৰ আৰু 18 মাজৰ মান।')
ROWS[4] = ('The first five odd numbers are 1, 3, 5, 7 and 9, whose sum is 25, so the mean is 5.',
 'প্ৰথম পাঁচটা অযুগ্ম সংখ্যা 1, 3, 5, 7 আৰু 9, যোগফল 25, সেয়ে গড় 5।',
 '4 would need a sum of 20, 6 a sum of 30 and 3 a sum of 15.',
 '4 ৰ বাবে 20, 6 ৰ বাবে 30 আৰু 3 ৰ বাবে 15 যোগফল লাগে।')
ROWS[5] = ('The mean is the sum divided by the count, so the sum is 4 × 15 = 60.',
 'গড় হৈছে যোগফল ÷ সংখ্যা, সেয়ে যোগফল 4 × 15 = 60।',
 '30 would be the sum of two numbers, 19 is close to the mean itself and 45 would be the sum of three.',
 '30 দুটা সংখ্যাৰ, 19 গড়ৰ ওচৰত আৰু 45 তিনিটা সংখ্যাৰ যোগফল।')
ROWS[6] = ('With four values the median is the mean of the two middle ones, (5 + 8) ÷ 2 = 6.5.',
 'চাৰিটা মানত মধ্যমা মাজৰ দুটাৰ গড়, (5 + 8) ÷ 2 = 6.5।',
 '8 and 5 are the middle values themselves rather than their mean, and 7 is not the average of 5 and 8.',
 '8 আৰু 5 মাজৰ মান, আৰু 7, 5 আৰু 8 ৰ গড় নহয়।')
ROWS[7] = ('The total is 40 + 50 + 60 + 70 + 80 = 300 over 5 innings, so the average is 60.',
 'মুঠ 40 + 50 + 60 + 70 + 80 = 300, 5 ইনিংছত, সেয়ে গড় 60।',
 '65 and 55 are neither the mean nor a middle value, and 50 is the second score alone.',
 '65 আৰু 55 গড় নহয়, আৰু 50 দ্বিতীয় স্ক’ৰ।')
ROWS[8] = ('The combined mean is (20 × 60 + 30 × 80) ÷ 50 = (1200 + 2400) ÷ 50 = 72.',
 'সংযুক্ত গড় (20 × 60 + 30 × 80) ÷ 50 = (1200 + 2400) ÷ 50 = 72।',
 '70 would be the plain average of 60 and 80, 75 ignores the weights and 68 undercounts the larger group.',
 '70 হৈছে 60 আৰু 80 ৰ সৰল গড়, 75 ত ভাৰ নাই আৰু 68 ত ডাঙৰ দল কম গণা হয়।')
ROWS[9] = ('The geometric mean of two numbers is their square root of the product, √(9 × 16) = 12.',
 'দুটা সংখ্যাৰ গুণোত্তৰ গড় গুণফলৰ বৰ্গমূল, √(9 × 16) = 12।',
 '13 and 12.5 are near the arithmetic mean of 12.5, and 11 squares to 121 rather than 144.',
 '13 আৰু 12.5 গাণিতিক গড় 12.5 ৰ ওচৰত, আৰু 11 ৰ বৰ্গ 121।')
ROWS[10] = ('The harmonic mean of two numbers is 2ab ÷ (a + b) = 2 × 3 × 6 ÷ 9 = 4.',
 'দুটা সংখ্যাৰ হাৰাত্মক গড় 2ab ÷ (a + b) = 2 × 3 × 6 ÷ 9 = 4।',
 '4.5 is the arithmetic mean, 5 is above both formulas and 3.5 lies below the harmonic mean.',
 '4.5 গাণিতিক গড়, 5 দুয়ো সূত্ৰৰ ওপৰত আৰু 3.5 হাৰাত্মক গড়তকৈ তলত।')
ROWS[11] = ('The weighted average is (40 × 2 + 60 × 3) ÷ 5 = (80 + 180) ÷ 5 = 52.',
 'ভাৰযুক্ত গড় (40 × 2 + 60 × 3) ÷ 5 = (80 + 180) ÷ 5 = 52।',
 '48 and 54 come from the wrong weights, and 50 is the plain average of 40 and 60.',
 '48 আৰু 54 ভুল ভাৰেৰে, আৰু 50 হৈছে 40 আৰু 60 ৰ সৰল গড়।')
ROWS[12] = ('The sum is 50 over 5 values, so the mean is 10.',
 'যোগফল 50 আৰু মান 5, সেয়ে গড় 10।',
 '11, 12 and 8 are none of them 50 divided by 5.',
 '11, 12 আৰু 8 ৰ এটাও 50 ÷ 5 নহয়।')
ROWS[13] = ('Adding the same constant to every observation adds that constant to the mean, so the mean rises by 5.',
 'প্ৰতিটো মানত একেই ধ্ৰুৱক যোগ কৰিলে গড়তো সেয়া যোগ হয়, সেয়ে গড় 5 ৰে বাঢ়ে।',
 'The mean increases by 5, not becomes 5 times, which would need multiplication; decreasing by 5 is the opposite shift and remaining the same would need no change at all.',
 '5 গুণ হবলৈ গুণ লাগে, 5 ৰে কমা ওলোটা আৰু অপৰিৱৰ্তন হলে একো সলনি নহব।')
ROWS[14] = ('The mean is the balance point, so the deviations above and below cancel and their sum is 0.',
 'গড় হৈছে ভাৰসাম্য বিন্দু, সেয়ে ওপৰ-তলৰ বিচ্যুতি বাতিল হৈ যোগফল 0 হয়।',
 'Equal to the mean would make the sum depend on the data, 1 is a fixed number with no reason and positive is impossible once both sides are counted.',
 'গড়ৰ সমান হলে যোগফল তথ্যৰ ওপৰত নিৰ্ভৰ কৰিব, 1 ৰ কোনো কাৰণ নাই আৰু দুয়ো ফাল গণিলে ধনাত্মক অসম্ভৱ।')
ROWS[15] = ('Adding 3 to each of the 15 numbers adds 3 to their total mean, so the new average is 18 + 3 = 21.',
 '15 টা সংখ্যাৰ প্ৰতিটোত 3 যোগ কৰিলে গড়তো 3 যোগ হয়, সেয়ে নতুন গড় 18 + 3 = 21।',
 '15 subtracts instead of adding, 18 is the old mean and 24 adds 6.',
 '15 ত বিয়োগ হয়, 18 পুৰণি গড় আৰু 24 ত 6 যোগ হয়।')
ROWS[16] = ('The mid-value of a class is the average of its limits, (20 + 30) ÷ 2 = 25.',
 'শ্ৰেণীৰ মধ্য মান সীমাৰ গড়, (20 + 30) ÷ 2 = 25।',
 '10 is the class width, 20 is the lower limit and 30 the upper limit, not the middle.',
 '10 শ্ৰেণী প্ৰস্থ, 20 তলৰ সীমা আৰু 30 ওপৰৰ সীমা।')
ROWS[17] = ('The mean uses every value in its sum, so a single extreme value pulls it most.',
 'গড়ে যোগফলত প্ৰতিটো মান লয়, সেয়ে এটা চৰম মানে ইয়াক আটাইতকৈ বেছি টানে।',
 'The median depends only on position, the mode only on frequency and the range is not a measure of central tendency.',
 'মধ্যমা কেৱল স্থানত, বহুলক কেৱল পুনৰাবৃত্তিত নিৰ্ভৰ কৰে আৰু পৰিসৰ কেন্দ্ৰীয় প্ৰবণতাৰ মাপ নহয়।')
ROWS[18] = ('The sum is 35 over 5 values, so the mean is 7.',
 'যোগফল 35 আৰু মান 5, সেয়ে গড় 7।',
 '6 and 5 are below the mean and 9 is the fourth value alone.',
 '6 আৰু 5 গড়তকৈ কম আৰু 9 চতুৰ্থ মান।')
ROWS[19] = ('An average of 60 over four tests needs 240 marks; 45 + 55 + 65 = 165, so the fourth must be 75.',
 'চাৰিটা পৰীক্ষাত 60 গড়ৰ বাবে 240 নম্বৰ লাগে; 45 + 55 + 65 = 165, সেয়ে চতুৰ্থটো 75 হব।',
 '80 would give an average of 61.25, 70 gives 58.75 and 65 gives 57.5.',
 '80 হলে গড় 61.25, 70 হলে 58.75 আৰু 65 হলে 57.5 হয়।')
ROWS[20] = ('The sum is 22.5 over 5 values, so the mean is 4.5.',
 'যোগফল 22.5 আৰু মান 5, সেয়ে গড় 4.5।',
 '5.5 is the fourth value, 5 is the middle value and 4 lies below the true mean.',
 '5.5 চতুৰ্থ মান, 5 মাজৰ মান আৰু 4 সঁচা গড়তকৈ কম।')
ROWS[21] = ('The mean of x, x + 2 and x + 4 is x + 2, so x + 2 = 12 and x = 10.',
 'x, x + 2 আৰু x + 4 ৰ গড় x + 2, সেয়ে x + 2 = 12 আৰু x = 10।',
 '12 is the mean itself rather than x, 14 overshoots and 8 gives a mean of 10.',
 '12 হৈছে গড়, x নহয়, 14 বেছি আৰু 8 লে গড় 10 হয়।')
ROWS[22] = ('The first 9 natural numbers are 1 to 9, whose middle value is 5.',
 'প্ৰথম 9 টা প্ৰাকৃতিক সংখ্যা 1 ৰ পৰা 9, যাৰ মাজৰ মান 5।',
 '4 is the fourth value, 9 is the largest and 6 is the sixth, none of which is the fifth.',
 '4 চতুৰ্থ, 9 আটাইতকৈ ডাঙৰ আৰু 6 ষষ্ঠ মান।')
ROWS[23] = ('A full circle is 360°, so four equal sectors each take 360 ÷ 4 = 90°.',
 'পূৰ্ণ বৃত্ত 360°, সেয়ে চাৰিটা সমান অংশৰ প্ৰতিটো 360 ÷ 4 = 90°।',
 '120° fits three sectors, 45° fits eight and 60° fits six, none of which is four.',
 '120° ত তিনি, 45° ত আঠ আৰু 60° ত ছয় অংশ হয়।')
ROWS[24] = ('The increase is the new value minus the old, 50 − 20 = 30.',
 'বৃদ্ধি নতুন মান বিয়োগ পুৰণি মান, 50 − 20 = 30।',
 '20 is the starting value, 70 adds the two values and 25 halves the sum.',
 '20 আৰম্ভণিৰ মান, 70 ত যোগ কৰা হয় আৰু 25 ত যোগফলৰ আধা।')
ROWS[25] = ('A 30% sector of 600 units is 600 × 30 ÷ 100 = 180 units.',
 '600 এককৰ 30% অংশ 600 × 30 ÷ 100 = 180 একক।',
 '200 would be one third, 150 would be 25% and 120 would be 20%.',
 '200 এক তৃতীয়াংশ, 150 25% আৰু 120 20% হব।')
ROWS[26] = ('With A : B = 3 : 5, B is 5/8 of 160 = 100.',
 'A : B = 3 : 5 হলে B হৈছে 160 ৰ 5/8 = 100।',
 '120 would need a 3 : 6 split, 60 is A and 80 would be half of 160.',
 '120 ৰ বাবে 3 : 6 লাগে, 60 হৈছে A আৰু 80 হৈছে 160 ৰ আধা।')
ROWS[27] = ('If 40% is 200 then 1% is 5, so the total is 500.',
 '40% যদি 200 হয় তেন্তে 1% হৈছে 5, সেয়ে মুঠ 500।',
 '400 would make 40% equal 160, 800 would make it 320 and 600 would make it 240.',
 '400 হলে 40% = 160, 800 হলে 320 আৰু 600 হলে 240 হয়।')
ROWS[28] = ('A sector of 45° is 45/360 of the circle, that is 12.5%.',
 '45° ৰ অংশ বৃত্তৰ 45/360, অৰ্থাৎ 12.5%।',
 '15% would need 54°, 10% needs 36° and 20% needs 72°.',
 '15% ৰ বাবে 54°, 10% ৰ বাবে 36° আৰু 20% ৰ বাবে 72° লাগে।')
ROWS[29] = ('The sum of the bars is 5 + 10 + 15 + 20 = 50.',
 'দণ্ডবোৰৰ যোগফল 5 + 10 + 15 + 20 = 50।',
 '45 misses the 5, 40 keeps only the last two bars and 55 overcounts by 5.',
 '45 ত 5 নাই, 40 ত কেৱল শেষ দুটা দণ্ড আৰু 55 ত 5 বেছি।')
ROWS[30] = ('The total is 10 + 20 + 30 + 40 = 100 lakh over 4 years, so the average is 25 lakh.',
 'মুঠ 10 + 20 + 30 + 40 = 100 লাখ, 4 বছৰত, সেয়ে গড় 25 লাখ।',
 '20 lakh is the second year, 35 lakh is no average of these years and 30 lakh is the third year.',
 '20 লাখ দ্বিতীয় বছৰ, 35 লাখ গড় নহয় আৰু 30 লাখ তৃতীয় বছৰ।')
ROWS[31] = ('A 30% sector takes 30% of 360°, that is 108°.',
 '30% অংশে 360° ৰ 30% লয়, অৰ্থাৎ 108°।',
 '120° is one third, 90° is a quarter and 100° corresponds to no whole percentage.',
 '120° এক তৃতীয়াংশ, 90° এক চতুৰ্থাংশ আৰু 100° কোনো পূৰ্ণ শতাংশৰ নহয়।')
ROWS[32] = ('Three fifths of 200 is 200 × 3 ÷ 5 = 120.',
 '200 ৰ তিনি পঞ্চমাংশ 200 × 3 ÷ 5 = 120।',
 '140 would be seven tenths, 80 is two fifths and 100 is half.',
 '140 সাত দশমাংশ, 80 দুই পঞ্চমাংশ আৰু 100 আধা।')
ROWS[33] = ('The fall is 100 on a base of 500, so the percentage decrease is 100 ÷ 500 × 100 = 20%.',
 'হ্ৰাস 500 ৰ ওপৰত 100, সেয়ে শতকৰা হ্ৰাস 100 ÷ 500 × 100 = 20%।',
 '10% would be a fall of 50, 15% a fall of 75 and 25% a fall of 125.',
 '10% হলে 50, 15% হলে 75 আৰু 25% হলে 125 কমিব।')
ROWS[34] = ('The two sectors take 90° + 60° = 150°, so the rest is 360° − 150° = 210°.',
 'দুটা অংশই 90° + 60° = 150° লয়, সেয়ে বাকী 360° − 150° = 210°।',
 '180° would need the two sectors to take 180°, 200° is a subtraction slip and 150° is their sum.',
 '180° ৰ বাবে দুয়ো অংশই 180° লব লাগিব, 200° ত বিয়োগ ভুল আৰু 150° সিহঁতৰ যোগফল।')
ROWS[35] = ('25% of 400 students is 400 ÷ 4 = 100 girls.',
 '400 ছাত্ৰৰ 25% হৈছে 400 ÷ 4 = 100 গৰাকী ছাত্ৰী।',
 '80 would be 20%, 120 would be 30% and 150 would be 37.5%.',
 '80 হলে 20%, 120 হলে 30% আৰু 150 হলে 37.5%।')
ROWS[36] = ('45 out of 60 is 45 ÷ 60 × 100 = 75%.',
 '60 ৰ 45 হৈছে 45 ÷ 60 × 100 = 75%।',
 '65% would need 39 marks, 70% needs 42 and 80% needs 48.',
 '65% ৰ বাবে 39, 70% ৰ বাবে 42 আৰু 80% ৰ বাবে 48 নম্বৰ লাগে।')
ROWS[37] = ('The total is 100 + 120 + 140 + 160 = 520 over 4 points, so the average is 130.',
 'মুঠ 100 + 120 + 140 + 160 = 520, 4 বিন্দুত, সেয়ে গড় 130।',
 '140 is the third value, 120 the second and 135 is not the mean of these four.',
 '140 তৃতীয়, 120 দ্বিতীয় আৰু 135 এই চাৰিটাৰ গড় নহয়।')
ROWS[38] = ('One quarter of the circle is 360 ÷ 4 = 90°.',
 'বৃত্তৰ এক চতুৰ্থাংশ 360 ÷ 4 = 90°।',
 '120° is one third, 60° one sixth and 45° one eighth.',
 '120° এক তৃতীয়াংশ, 60° এক ষষ্ঠাংশ আৰু 45° এক অষ্টমাংশ।')
ROWS[39] = ('Savings are 2000 − 1500 = 500, so the saving percentage is 500 ÷ 2000 × 100 = 25%.',
 'সঞ্চয় 2000 − 1500 = 500, সেয়ে সঞ্চয়ৰ শতাংশ 500 ÷ 2000 × 100 = 25%।',
 '15% would need savings of 300, 30% of 600 and 20% of 400.',
 '15% ৰ বাবে 300, 30% ৰ বাবে 600 আৰু 20% ৰ বাবে 400 সঞ্চয় লাগে।')
ROWS[40] = ('The parts are 2 + 3 + 5 = 10, so one part is 500 ÷ 10 = 50 and the largest share is 5 × 50 = 250.',
 'অংশ 2 + 3 + 5 = 10, সেয়ে এটা অংশ 500 ÷ 10 = 50 আৰু আটাইতকৈ ডাঙৰ ভাগ 5 × 50 = 250।',
 '100 is the smallest share, 200 is the middle share and 150 is no share of this ratio.',
 '100 আটাইতকৈ সৰু, 200 মাজৰ আৰু 150 এই অনুপাতৰ কোনো ভাগ নহয়।')
ROWS[41] = ('60% of 250 is 250 × 60 ÷ 100 = 150.',
 '250 ৰ 60% হৈছে 250 × 60 ÷ 100 = 150।',
 '120 would be 48%, 180 would be 72% and 130 is no whole percentage of 250.',
 '120 হলে 48%, 180 হলে 72% আৰু 130, 250 ৰ কোনো পূৰ্ণ শতাংশ নহয়।')
ROWS[42] = ('The total production is 300 + 400 + 500 = 1200 units.',
 'মুঠ উৎপাদন 300 + 400 + 500 = 1200 একক।',
 '1100 misses a hundred, 1000 drops the first year and 1300 overcounts by a hundred.',
 '1100 ত এশ কম, 1000 ত প্ৰথম বছৰ নাই আৰু 1300 ত এশ বেছি।')
ROWS[43] = ('72° is 72/360 of the circle, which is 20%.',
 '72° বৃত্তৰ 72/360, অৰ্থাৎ 20%।',
 '18% would need 64.8°, 22% needs 79.2° and 25% needs 90°.',
 '18% ৰ বাবে 64.8°, 22% ৰ বাবে 79.2° আৰু 25% ৰ বাবে 90° লাগে।')
ROWS[44] = ('The total is the mean times the count, 5 × 60 = 300.',
 'মুঠ হৈছে গড় গুণ সংখ্যা, 5 × 60 = 300।',
 '120 and 240 are two and four bars at this mean, and 360 would need six bars.',
 '120 আৰু 240 দুই আৰু চাৰি দণ্ডৰ, আৰু 360 ৰ বাবে ছয় দণ্ড লাগে।')
ROWS[45] = ('15% of 800 is 800 × 15 ÷ 100 = 120 units.',
 '800 ৰ 15% হৈছে 800 × 15 ÷ 100 = 120 একক।',
 '140 would be 17.5%, 80 would be 10% and 100 would be 12.5%.',
 '140 হলে 17.5%, 80 হলে 10% আৰু 100 হলে 12.5%।')
ROWS[46] = ('The original is 360 ÷ 1.2 = 300, since 300 increased by 20% is 360.',
 'মূল সংখ্যা 360 ÷ 1.2 = 300, কাৰণ 300 ক 20% বঢ়ালে 360 হয়।',
 '320 would grow to 384, 340 to 408 and 288 to 345.6.',
 '320 হলে 384, 340 হলে 408 আৰু 288 হলে 345.6 হয়।')
ROWS[47] = ('12 out of 15 is 12 ÷ 15 × 100 = 80%.',
 '15 ৰ 12 হৈছে 12 ÷ 15 × 100 = 80%।',
 '70% would need 10.5, 75% needs 11.25 and 85% needs 12.75.',
 '70% ৰ বাবে 10.5, 75% ৰ বাবে 11.25 আৰু 85% ৰ বাবে 12.75 লাগে।')
ROWS[48] = ('The range is 40 − 10 = 30.',
 'পৰিসৰ 40 − 10 = 30।',
 '15 and 25 are differences of other pairs and 40 is the largest value itself.',
 '15 আৰু 25 আন যোৰৰ পাৰ্থক্য আৰু 40 আটাইতকৈ ডাঙৰ মান।')
ROWS[49] = ('The mean is 6, the squared deviations are 16, 4, 0, 4 and 16, so the variance is 40 ÷ 5 = 8.',
 'গড় 6, বৰ্গ বিচ্যুতি 16, 4, 0, 4 আৰু 16, সেয়ে প্ৰসৰণ 40 ÷ 5 = 8।',
 '6 is the mean, 4 is a single squared deviation and 10 is the range.',
 '6 হৈছে গড়, 4 এটা বৰ্গ বিচ্যুতি আৰু 10 পৰিসৰ।')
ROWS[50] = ('The standard deviation is the square root of the variance, √8.',
 'প্ৰমিতি প্ৰসৰণৰ বৰ্গমূল, √8।',
 '8 is the variance rather than its root, √10 belongs to other data and 4 is a single deviation.',
 '8 প্ৰসৰণ, মূল নহয়, √10 আন তথ্যৰ আৰু 4 এটা বিচ্যুতি।')
ROWS[51] = ('The standard deviation is the square root of the variance, √25 = 5.',
 'প্ৰমিতি প্ৰসৰণৰ বৰ্গমূল, √25 = 5।',
 '25 is the variance itself, 625 is its square and 12.5 is half of the variance.',
 '25 প্ৰসৰণ নিজেই, 625 তাৰ বৰ্গ আৰু 12.5 প্ৰসৰণৰ আধা।')
ROWS[52] = ('The variance is defined as the square of the standard deviation.',
 'প্ৰসৰণক প্ৰমিতিৰ বৰ্গ হিচাপে সংজ্ঞায়িত কৰা হয়।',
 'The range, the mean and the median are not squared to give a variance.',
 'পৰিসৰ, গড় আৰু মধ্যমাক বৰ্গ কৰি প্ৰসৰণ নাপায়।')
ROWS[53] = ('Multiplying every observation by k multiplies the variance by k², so here it becomes 4 times.',
 'প্ৰতিটো মান k ৰে গুণিলে প্ৰসৰণ k² ৰে গুণ হয়, সেয়ে ইয়াত 4 গুণ হয়।',
 'Halving would need division, unchanged would need k = 1 and 2 times forgets to square the factor.',
 'আধা হবলৈ হৰণ লাগে, অপৰিৱৰ্তনৰ বাবে k = 1 লাগে আৰু 2 গুণত বৰ্গ কৰা নহয়।')
ROWS[54] = ('Adding a constant shifts every value equally, so the spread and hence the standard deviation stay the same.',
 'ধ্ৰুৱক যোগ কৰিলে প্ৰতিটো মান সমানে সৰে, সেয়ে বিয়পাটো আৰু প্ৰমিত সলনি নহয়।',
 'The standard deviation remains the same, not becomes 3 times, which would need multiplication; decreasing by 3 confuses the shift with the spread and increasing by 3 is the shift of the mean, not of the spread.',
 '3 গুণ হবলৈ গুণ লাগে, 3 ৰে কমা সৰণ আৰু বিয়পা মিলাই লয় আৰু 3 ৰে বঢ়া গড়ৰ সৰণ।')
ROWS[55] = ('The coefficient of variation is the standard deviation divided by the mean, expressed as a percentage.',
 'ভিন্নতাৰ সহগ হৈছে প্ৰমিত ভাগ গড়, শতাংশত প্ৰকাশ কৰি।',
 'Multiplying the two, dividing the mean by the standard deviation and subtracting one from the other are not the definition.',
 'দুটাক গুণ কৰা, গড়ক প্ৰমিতৰে হৰণ কৰা আৰু এটাৰ পৰা আনটো বাদ দিয়া সংজ্ঞা নহয়।')
ROWS[56] = ('With mean 20 and SD 4 the coefficient of variation is 4 ÷ 20 × 100 = 20%.',
 'গড় 20 আৰু প্ৰমিত 4 হলে ভিন্নতাৰ সহগ 4 ÷ 20 × 100 = 20%।',
 '25% inverts the ratio, 5% is the ratio without the factor of 100 and 10% is half the true value.',
 '25% ত অনুপাত ওলোটা, 5% ত 100 ৰ গুণক নাই আৰু 10% সঁচাৰ আধা।')
ROWS[57] = ('The first quartile leaves one quarter of the data below it and three quarters above.',
 'প্ৰথম চতুৰ্থাংশৰ তলত তথ্যৰ এক চতুৰ্থাংশ আৰু ওপৰত তিনি চতুৰ্থাংশ থাকে।',
 '75% below is the third quartile, 50% below is the median and 10% below is the first decile.',
 '75% তলত তৃতীয় চতুৰ্থাংশ, 50% তলত মধ্যমা আৰু 10% তলত প্ৰথম দশাংশ।')
ROWS[58] = ('The second quartile splits the data in half, which is exactly the median.',
 'দ্বিতীয় চতুৰ্থাংশই তথ্য আধা কৰে, যি মধ্যমাই হয়।',
 'The range is a spread, the mean is an average and the mode is the most frequent value, none of which splits the data in half.',
 'পৰিসৰ বিয়পা, গড় হৈছে গড় আৰু বহুলক সঘন মান।')
ROWS[59] = ('Quartile deviation is half the interquartile range, (Q3 − Q1) ÷ 2.',
 'চতুৰ্থাংশ বিচ্যুতি আন্তঃচতুৰ্থাংশ পৰিসৰৰ আধা, (Q3 − Q1) ÷ 2।',
 'Q3 ÷ Q1 is a ratio, (Q3 + Q1) ÷ 2 is the mid-quartile value and Q3 − Q1 is the interquartile range itself.',
 'Q3 ÷ Q1 অনুপাত, (Q3 + Q1) ÷ 2 মধ্য মান আৰু Q3 − Q1 আন্তঃচতুৰ্থাংশ পৰিসৰ নিজেই।')
ROWS[60] = ('With Q1 = 20 and Q3 = 40 the quartile deviation is (40 − 20) ÷ 2 = 10.',
 'Q1 = 20 আৰু Q3 = 40 হলে চতুৰ্থাংশ বিচ্যুতি (40 − 20) ÷ 2 = 10।',
 '30 is Q3 − Q1, 20 is the difference halved twice and 60 is their sum.',
 '30 হৈছে Q3 − Q1, 20 ত পাৰ্থক্য দুবাৰ আধা আৰু 60 সিহঁতৰ যোগফল।')
ROWS[61] = ('The interquartile range is the distance between the quartiles, Q3 − Q1.',
 'আন্তঃচতুৰ্থাংশ পৰিসৰ চতুৰ্থাংশৰ মাজৰ দূৰত্ব, Q3 − Q1।',
 'Q3 + Q1 is their sum, Q3 ÷ Q1 a ratio and Q2 − Q1 is only half of the interquartile range.',
 'Q3 + Q1 যোগফল, Q3 ÷ Q1 অনুপাত আৰু Q2 − Q1 আন্তঃচতুৰ্থাংশ পৰিসৰৰ আধাহে।')
ROWS[62] = ('The 50th percentile leaves half the data below it, so it is the median.',
 '50 তম শতাংশৰ তলত আধা তথ্য থাকে, সেয়ে ই মধ্যমা।',
 'The mode is the most frequent value, the range is a spread and the mean is the arithmetic average.',
 'বহুলক সঘন মান, পৰিসৰ বিয়পা আৰু গড় গাণিতিক গড়।')
ROWS[63] = ('Standard deviation is in the units of the data, which makes it an absolute measure, while the coefficients are ratios.',
 'প্ৰমিত তথ্যৰ এককত থাকে, সেয়ে ই পূৰ্ণ মাপ, আনহাতে সহগবোৰ অনুপাত।',
 'The coefficient of quartile deviation, of variation and of range are all relative measures with no units.',
 'চতুৰ্থাংশ বিচ্যুতি, ভিন্নতা আৰু পৰিসৰৰ সহগ সকলো এককহীন আপেক্ষিক মাপ।')
ROWS[64] = ('The sum of absolute deviations is least when measured from the median.',
 'পূৰ্ণ বিচ্যুতিৰ যোগফল মধ্যমাৰ পৰা মাপিলে আটাইতকৈ কম হয়।',
 'The mode gives a larger sum, the mean gives a larger sum for absolute deviations and the origin gives the largest of all.',
 'বহুলকত যোগফল বেছি, গড়তো পূৰ্ণ বিচ্যুতিৰ যোগফল বেছি আৰু মূলবিন্দুত আটাইতকৈ বেছি।')
ROWS[65] = ('The mean is 8, the deviations are 4, 2, 0, 2 and 4, so the mean deviation is 12 ÷ 5 = 2.4.',
 'গড় 8, বিচ্যুতি 4, 2, 0, 2 আৰু 4, সেয়ে গড় বিচ্যুতি 12 ÷ 5 = 2.4।',
 '4 is the largest deviation, 8 is the mean and 2 is a single deviation.',
 '4 আটাইতকৈ ডাঙৰ বিচ্যুতি, 8 গড় আৰু 2 এটা বিচ্যুতি।')
ROWS[66] = ('Multiplying by 3 multiplies the standard deviation by 3, and adding 2 does not change it, so the SD is 15.',
 '3 ৰে গুণিলে প্ৰমিত 3 ৰে গুণ হয় আৰু 2 যোগ কৰিলে নসলনি, সেয়ে প্ৰমিত 15।',
 '17 adds the constant to the spread, 5 ignores the multiplication and 7 mixes the two operations.',
 '17 ত ধ্ৰুৱক বিয়পাত যোগ হয়, 5 ত গুণ এৰা যায় আৰু 7 ত দুয়ো কাৰ্য মিলাই লয়।')
ROWS[67] = ('The coefficient of range is (L − S) ÷ (L + S) = (80 − 20) ÷ (80 + 20) = 0.6.',
 'পৰিসৰৰ সহগ (L − S) ÷ (L + S) = (80 − 20) ÷ (80 + 20) = 0.6।',
 '1 would need a zero lower value, 0.75 would need 10 and 70 and 0.5 would need 20 and 60.',
 '1 ৰ বাবে তলৰ মান শূন্য লাগে, 0.75 ৰ বাবে 10 আৰু 70 আৰু 0.5 ৰ বাবে 20 আৰু 60 লাগে।')
ROWS[68] = ('A small coefficient of variation means the spread is small compared with the mean, that is the data are consistent.',
 'সৰু ভিন্নতা সহগ মানে গড়ৰ তুলনাত বিয়পা কম, অৰ্থাৎ তথ্য সুসংগত।',
 'More variability would raise the coefficient, and a lower or higher mean alone does not decide consistency.',
 'বেছি বিয়পাই সহগ বঢ়ায়, আৰু কেৱল সৰু বা ডাঙৰ গড়ে সুসংগতি নিৰ্ধাৰণ নকৰে।')
ROWS[69] = ('Karl Pearson measures skewness as (mean − mode) ÷ standard deviation.',
 'কাৰ্ল পিয়াৰ্ছনে অসমতা (গড় − বহুলক) ÷ প্ৰমিত হিচাপে মাপে।',
 'The formula (mean − mode) ÷ SD is the answer; mean ÷ SD has no mode in it, mode ÷ mean is a ratio of two averages and (median − mean) ÷ SD is a different sign convention.',
 'গড় ÷ প্ৰমিতত বহুলক নাই, বহুলক ÷ গড় দুই গড়ৰ অনুপাত আৰু (মধ্যমা − গড়) ÷ প্ৰমিত বেলেগ চিহ্নৰীতি।')
ROWS[70] = ('In a symmetrical distribution the three averages coincide, so mean, median and mode are equal.',
 'সুষম বিতৰণত তিনি গড় একে ঠাইত পৰে, সেয়ে গড়, মধ্যমা আৰু বহুলক সমান।',
 'Mode > Median > Mean describes a negative skew, the three are not different in a symmetric curve and Mean > Median > Mode describes a positive skew.',
 'বহুলক > মধ্যমা > গড় ঋণাত্মক অসমতা, সুষম বক্ৰত তিনি বেলেগ নহয় আৰু গড় > মধ্যমা > বহুলক ধনাত্মক অসমতা।')
ROWS[71] = ('A positive skew has a long right tail, which pulls the mean above the median and the median above the mode.',
 'ধনাত্মক অসমতাত সোঁফালে দীঘল নেজ থাকে, যি গড়ক মধ্যমাৰ ওপৰত আৰু মধ্যমাক বহুলকৰ ওপৰত টানে।',
 'Mean < Median < Mode is the negative skew, Mode > Mean > Median is no standard order and equality is the symmetric case.',
 'গড় < মধ্যমা < বহুলক ঋণাত্মক অসমতা, বহুলক > গড় > মধ্যমা কোনো প্ৰামাণিক ক্ৰম নহয় আৰু সমতা সুষম ক্ষেত্ৰ।')
ROWS[72] = ('The 10th percentile cuts off the first tenth of the data, which is the first decile.',
 '10 তম শতাংশই তথ্যৰ প্ৰথম দশমাংশ কাটে, যি প্ৰথম দশাংশ।',
 'The mode is the most frequent value, the median is the 50th percentile and the first quartile is the 25th percentile.',
 'বহুলক সঘন মান, মধ্যমা 50 তম শতাংশ আৰু প্ৰথম চতুৰ্থাংশ 25 তম শতাংশ।')
ROWS[73] = ('The class width is the upper limit minus the lower, 20 − 10 = 10.',
 'শ্ৰেণী প্ৰস্থ ওপৰ সীমা বিয়োগ তল সীমা, 20 − 10 = 10।',
 '20 is the upper limit, 15 is the class mark and 8 is the frequency, not the width.',
 '20 ওপৰ সীমা, 15 মধ্য মান আৰু 8 সঘনতা, প্ৰস্থ নহয়।')
ROWS[74] = ('The class mark is the average of the limits, (30 + 40) ÷ 2 = 35.',
 'মধ্য মান সীমাৰ গড়, (30 + 40) ÷ 2 = 35।',
 '40 is the upper limit, 30 the lower limit and 10 the class width.',
 '40 ওপৰ সীমা, 30 তল সীমা আৰু 10 শ্ৰেণী প্ৰস্থ।')
ROWS[75] = ('A histogram shows grouped continuous data, with the bars touching because the classes are continuous.',
 'হিষ্ট’গ্ৰামে শ্ৰেণীবদ্ধ অবিৰত তথ্য দেখুৱায়, শ্ৰেণী অবিৰত হোৱাৰ বাবে দণ্ডবোৰ লগ লাগি থাকে।',
 'Qualitative data need a bar chart of categories, ungrouped data are shown as individual values and a time series needs a line graph.',
 'গুণগত তথ্যৰ বাবে শ্ৰেণীৰ দণ্ডচিত্ৰ, অবিভক্ত তথ্যৰ বাবে ব্যক্তিগত মান আৰু সময় শৃংখলাৰ বাবে ৰেখাচিত্ৰ লাগে।')
ROWS[76] = ('A frequency polygon joins the mid-points of the tops of the histogram bars with straight lines.',
 'সঘনতা বহুভুজে হিষ্ট’গ্ৰাম দণ্ডৰ শীৰ্ষৰ মধ্যবিন্দুবোৰ সৰল ৰেখাৰে জোৰে।',
 'Class widths and class limits are the base of the figure and the frequencies alone are the heights, not the points joined.',
 'শ্ৰেণী প্ৰস্থ আৰু সীমা চিত্ৰৰ ভূমি আৰু কেৱল সঘনতাই উচ্চতা, জোৰা বিন্দু নহয়।')
ROWS[77] = ('An ogive plots the cumulative frequency against the class boundaries.',
 'অজাইভে সঞ্চিত সঘনতা শ্ৰেণী সীমাৰ বিপৰীতে অংকন কৰে।',
 'A graph of class intervals is the base line, simple frequency gives the polygon and relative frequency is a proportion, none of which is cumulative.',
 'শ্ৰেণী অন্তৰালৰ লেখ ভূমি ৰেখা, সৰল সঘনতাই বহুভুজ দিয়ে আৰু আপেক্ষিক সঘনতা অনুপাত, কোনোও সঞ্চিত নহয়।')
ROWS[78] = ('The median of grouped data is read from the ogive, where the cumulative frequency reaches half the total.',
 'শ্ৰেণীবদ্ধ তথ্যৰ মধ্যমা অজাইভৰ পৰা পঢ়া হয়, যত সঞ্চিত সঘনতা মুঠৰ আধাত উপনীত হয়।',
 'A bar diagram compares categories, a histogram shows the distribution but not the median directly and a pie chart shows shares.',
 'দণ্ডচিত্ৰই শ্ৰেণী তুলনা কৰে, হিষ্ট’গ্ৰামে বিতৰণ দেখুৱায় কিন্তু মধ্যমা পোনপটীয়াকৈ নহয় আৰু পাই চাৰ্টে ভাগ দেখুৱায়।')
ROWS[79] = ('In an exclusive interval 10–20 the lower limit 10 is included and the upper limit 20 is excluded.',
 'বহিষ্কাৰী শ্ৰেণীত 10–20 ৰ তল সীমা 10 লোৱা হয় আৰু ওপৰ সীমা 20 এৰা যায়।',
 'Both excluded would leave the interval open, 10 excluded and 20 included is the inclusive style and both included would count 20 twice.',
 'দুয়ো বাদ হলে শ্ৰেণী খোলা থাকিব, 10 বাদ আৰু 20 লোৱা অন্তৰ্ভুক্ত শৈলী আৰু দুয়ো ললে 20 দুবাৰ গণা হব।')
