"""Batch 1299, arithmetic: the working and a wrong-choice note for each row."""

ROWS = {}

ROWS[0] = ('36 = 2² × 3² and 84 = 2² × 3 × 7, so the common factors give an HCF of 2² × 3 = 12.',
 '36 = 2² × 3² আৰু 84 = 2² × 3 × 7, সেয়ে সাধাৰণ উৎপাদকে HCF 2² × 3 = 12 দিয়ে।',
 '6 keeps only one 2, 24 takes a factor that 36 does not have and 18 leaves out the second 2 entirely.',
 '6 ত এটা 2 থাকে, 24 ত 36 নথকা উৎপাদক লোৱা হয় আৰু 18 ত দ্বিতীয় 2 নাই।')
ROWS[1] = ('12 = 2² × 3, 18 = 2 × 3² and 24 = 2³ × 3, so the LCM takes 2³ × 3² = 72.',
 '12 = 2² × 3, 18 = 2 × 3² আৰু 24 = 2³ × 3, সেয়ে LCM 2³ × 3² = 72।',
 '36 is only twice 18 and misses the factor of two from 24, 48 misses a factor of three and 96 is not a multiple of 18.',
 '36 হৈছে কেৱল 18 ৰ দুগুণ, 48 ত তিনিৰ উৎপাদক নাই আৰু 96, 18 ৰ গুণিতক নহয়।')
ROWS[2] = ('0.75 means 75/100, and dividing both by 25 gives 3/4.',
 '0.75 ৰ অৰ্থ 75/100, দুয়োটাক 25 ৰে হৰণ কৰিলে 3/4 পোৱা যায়।',
 '4/5 is 0.8, 2/3 is 0.666 and 5/8 is 0.625, none of which equals 0.75.',
 '4/5 = 0.8, 2/3 = 0.666 আৰু 5/8 = 0.625।')
ROWS[3] = ('25 × 25 = 625, found as 25 × 20 + 25 × 5 = 500 + 125.',
 '25 × 25 = 625, অৰ্থাৎ 25 × 20 + 25 × 5 = 500 + 125।',
 '575 and 525 fall short of the true product and 650 overshoots it.',
 '575 আৰু 525 কম আৰু 650 বেছি।')
ROWS[4] = ('7 × 7 × 7 = 343, so the cube root of 343 is 7.',
 '7 × 7 × 7 = 343, সেয়ে 343 ৰ ঘনমূল 7।',
 '6³ is 216, 8³ is 512 and 9³ is 729, so none of them gives 343.',
 '6³ = 216, 8³ = 512 আৰু 9³ = 729।')
ROWS[5] = ('In 57032 the 7 stands in the thousands place, so its place value is 7 × 1000 = 7000.',
 '57032 ত 7 হাজাৰৰ স্থানত, সেয়ে স্থানীয় মান 7 × 1000 = 7000।',
 '70 would be the tens place, 700 the hundreds place and 7 is the face value with no place attached.',
 '70 দহৰ স্থান, 700 শতৰ স্থান আৰু 7 হৈছে স্থানহীন অভিহিত মান।')
ROWS[6] = ('Multiplication is done before addition, so 3 × 4 = 12 and 15 + 12 = 27.',
 'যোগৰ আগতে গুণ কৰা হয়, সেয়ে 3 × 4 = 12 আৰু 15 + 12 = 27।',
 '63 comes from adding 15 and 3 first, 72 from a further slip and 19 from treating the sum as 15 + 4.',
 '63 ত আগে 15 আৰু 3 যোগ কৰা হয়, 72 ত আৰু ভুল আৰু 19 ত 15 + 4 ধৰা হয়।')
ROWS[7] = ('2/5 of 250 is 250 ÷ 5 × 2 = 50 × 2 = 100.',
 '250 ৰ 2/5 হৈছে 250 ÷ 5 × 2 = 50 × 2 = 100।',
 '125 is half of 250, 75 is three fifths and 50 is one fifth, so none of them is two fifths.',
 '125 আধা, 75 তিনি পঞ্চমাংশ আৰু 50 এক পঞ্চমাংশ।')
ROWS[8] = ('The number is 5 more than the LCM of 12, 15 and 20, which is 60, so it is 65.',
 'সংখ্যাটো 12, 15 আৰু 20 ৰ LCM 60 তকৈ 5 বেছি, সেয়ে 65।',
 '80 leaves remainder 20 when divided by 15, 60 leaves no remainder at all and 125 leaves 5 only for 20.',
 '80 ক 15 ৰে হৰণ কৰিলে ভাগশেষ 20, 60 ত ভাগশেষ নাই আৰু 125 ত কেৱল 20 ৰ বাবে 5 হয়।')
ROWS[9] = ('For two numbers HCF × LCM = product, so LCM = 2160 ÷ 12 = 180.',
 'দুটা সংখ্যাৰ HCF × LCM = গুণফল, সেয়ে LCM = 2160 ÷ 12 = 180।',
 '144 is 12², 216 is 2160 ÷ 10 and 160 is 2160 ÷ 13.5, none of which is the quotient by 12.',
 '144 হৈছে 12², 216 হৈছে 2160 ÷ 10 আৰু 160 হৈছে 2160 ÷ 13.5।')
ROWS[10] = ('Dividing 999 by 13 leaves 11, so the largest multiple is 999 − 11 = 988.',
 '999 ক 13 ৰে হৰণ কৰিলে 11 বাকী থাকে, সেয়ে আটাইতকৈ ডাঙৰ গুণিতক 999 − 11 = 988।',
 '975 is 13 × 75 and so not the largest, 999 itself is not divisible by 13 and 991 is not a multiple of 13.',
 '975 হৈছে 13 × 75, 999 নিজেই 13 ৰে বিভাজ্য নহয় আৰু 991 13 ৰ গুণিতক নহয়।')
ROWS[11] = ('91 = 7 × 13, so it is composite and not prime.',
 '91 = 7 × 13, সেয়ে ই যৌগিক আৰু মৌলিক নহয়।',
 '89, 97 and 83 have no factor other than 1 and themselves, so all three are prime.',
 '89, 97 আৰু 83 ৰ 1 আৰু নিজৰ বাহিৰে উৎপাদক নাই।')
ROWS[12] = ('Changing 3/4 to eighths gives 6/8, and 6/8 + 5/8 = 11/8.',
 '3/4 ক অষ্টাংশলৈ সলালে 6/8 হয়, আৰু 6/8 + 5/8 = 11/8।',
 '3/8 comes from adding the numerators only, 15/32 from multiplying the fractions and 2/3 is not the sum at all.',
 '3/8 ত কেৱল লৱ যোগ কৰা হয়, 15/32 ত ভগ্নাংশ গুণ কৰা হয় আৰু 2/3 যোগফল নহয়।')
ROWS[13] = ('0.2 × 0.2 = 0.04 and 0.04 × 0.2 = 0.008, three decimal places in all.',
 '0.2 × 0.2 = 0.04 আৰু 0.04 × 0.2 = 0.008, মুঠ তিনি দশমিক স্থান।',
 '0.08 has one place too few, 0.8 is a hundred times too big and 0.0008 has one place too many.',
 '0.08 ত এটা স্থান কম, 0.8 এশ গুণ বেছি আৰু 0.0008 ত এটা স্থান বেছি।')
ROWS[14] = ('The smallest four-digit number is 1000, since 999 has only three digits.',
 'আটাইতকৈ সৰু চাৰি অংকৰ সংখ্যা 1000, কাৰণ 999 ত তিনি অংকহে।',
 '9999 is the largest four-digit number, 1111 is larger than 1000 and 1001 is one more than the smallest.',
 '9999 আটাইতকৈ ডাঙৰ, 1111, 1000 তকৈ ডাঙৰ আৰু 1001, 1000 তকৈ এটা বেছি।')
ROWS[15] = ('3/8 = 3 ÷ 8 = 0.375.',
 '3/8 = 3 ÷ 8 = 0.375।',
 '0.35 truncates too early, 0.4 rounds to one place and 0.38 is not 3 divided by 8.',
 '0.35 ত সোনকালে কটা হয়, 0.4 এটা স্থানলৈ ঘূৰাইছে আৰু 0.38, 3 ÷ 8 নহয়।')
ROWS[16] = ('12² − 8² = (12 − 8)(12 + 8) = 4 × 20 = 80.',
 '12² − 8² = (12 − 8)(12 + 8) = 4 × 20 = 80।',
 '64 is 8², 96 comes from adding the squares wrongly and 144 is 12² alone.',
 '64 হৈছে 8², 96 ভুল যোগেৰে আৰু 144 হৈছে 12²।')
ROWS[17] = ('The unit digits of powers of 7 repeat 7, 9, 3, 1, so the fifth power ends in 7.',
 '7 ৰ ঘাতৰ একক অংক 7, 9, 3, 1 ক্ৰমে ঘূৰে, সেয়ে পঞ্চম ঘাতৰ শেষ অংক 7।',
 '3 belongs to the third power, 1 to the fourth and 9 to the second.',
 '3 তৃতীয় ঘাতৰ, 1 চতুৰ্থৰ আৰু 9 দ্বিতীয়ৰ।')
ROWS[18] = ('A number divisible by 3 and by 4 is divisible by their LCM, which is 12.',
 '3 আৰু 4 ৰে বিভাজ্য সংখ্যা সিহঁতৰ LCM 12 ৰেও বিভাজ্য।',
 '8 needs a factor of 8, 6 divides 12 but is smaller than 4 × 3 and 7 is coprime with both 3 and 4.',
 '8 ৰ বাবে 8 ৰ উৎপাদক লাগে, 6, 12 ৰ ভাজক কিন্তু 4 × 3 তকৈ সৰু আৰু 7, 3 আৰু 4 ৰ সহমৌলিক।')
ROWS[19] = ('Division and multiplication go left to right, so 48 ÷ 12 = 4, then 4 × 4 = 16, then 16 + 6 = 22.',
 'হৰণ আৰু গুণ বাওঁৰ পৰা সোঁলৈ, সেয়ে 48 ÷ 12 = 4, তাৰ পিছত 4 × 4 = 16, তাৰ পিছত 16 + 6 = 22।',
 '16 stops before adding the 6, 1 comes from dividing by 48 and 7 from a wrong order of operations.',
 '16 ত 6 যোগ কৰা নাই, 1 ত 48 ৰে হৰণ কৰা হয় আৰু 7 ত ক্ৰম ভুল।')
ROWS[20] = ('The reciprocal of 5/7 is 7/5, found by turning the fraction upside down.',
 '5/7 ৰ প্ৰতিলোম 7/5, ভগ্নাংশটো ওলোটাই পোৱা যায়।',
 '7 is only the denominator, 5/7 is the number itself and −5/7 is its negative rather than its reciprocal.',
 '7 কেৱল হৰ, 5/7 সংখ্যাটো নিজেই আৰু −5/7 ঋণাত্মক ৰূপ।')
ROWS[21] = ('36 = 2² × 3², so the number of factors is (2 + 1)(2 + 1) = 9.',
 '36 = 2² × 3², সেয়ে উৎপাদকৰ সংখ্যা (2 + 1)(2 + 1) = 9।',
 '8 would be the count for 24, 6 is too small and 10 belongs to no divisor count of 36.',
 '8 হৈছে 24 ৰ গণনা, 6 কম আৰু 10, 36 ৰ কোনো গণনা নহয়।')
ROWS[22] = ('The smallest five-digit number is 10000 and the largest four-digit number is 9999, so the difference is 1.',
 'আটাইতকৈ সৰু পাঁচ অংকৰ সংখ্যা 10000 আৰু আটাইতকৈ ডাঙৰ চাৰি অংকৰ 9999, সেয়ে পাৰ্থক্য 1।',
 '100 and 10 are far larger than the gap, and 9 is the difference between 1000 and 991.',
 '100 আৰু 10 বহুত বেছি, আৰু 9 হৈছে 1000 আৰু 991 ৰ পাৰ্থক্য।')
ROWS[23] = ('Simple interest = PRT/100 = 1000 × 5 × 2 ÷ 100 = 100.',
 'সৰল সুত = PRT/100 = 1000 × 5 × 2 ÷ 100 = 100।',
 '200 forgets to divide by 100, 50 is the interest for one year and 150 is the interest for three years.',
 '200 ত 100 ৰে হৰণ নাই, 50 এটা বছৰৰ আৰু 150 তিনি বছৰৰ সুত।')
ROWS[24] = ('Simple interest = 500 × 10 × 3 ÷ 100 = 150.',
 'সৰল সুত = 500 × 10 × 3 ÷ 100 = 150।',
 '100 is the interest for two years, 200 is four years and 50 is one year at this rate.',
 '100 দুই বছৰৰ, 200 চাৰি বছৰৰ আৰু 50 এটা বছৰৰ সুত।')
ROWS[25] = ('Amount = principal + interest = 2000 + 400 = 2400.',
 'মূলধন = মূল + সুত = 2000 + 400 = 2400।',
 '2200 adds only half the interest, 2000 is the principal alone and 1600 subtracts the interest instead of adding it.',
 '2200 ত আধা সুত যোগ হয়, 2000 কেৱল মূল আৰু 1600 ত সুত বাদ পৰে।')
ROWS[26] = ('1000 at 10% for 2 years grows to 1000 × 1.21 = 1210, so the compound interest is 210.',
 '10% ত 2 বছৰত 1000 ৰ পৰা 1000 × 1.21 = 1210 হয়, সেয়ে চক্ৰবৃদ্ধি সুত 210।',
 '200 is the simple interest, 100 is one year of simple interest and 121 is the interest on 100, not on 1000.',
 '200 সৰল সুত, 100 এটা বছৰৰ সৰল সুত আৰু 121 হৈছে 100 ৰ সুত।')
ROWS[27] = ('From SI = PRT/100, 100 = 1000 × R × 2 ÷ 100 gives R = 5%.',
 'SI = PRT/100 ৰ পৰা 100 = 1000 × R × 2 ÷ 100 ৰে R = 5% পোৱা যায়।',
 '10% would give 200 of interest, 2% would give 40 and 4% would give 80.',
 '10% হলে 200, 2% হলে 40 আৰু 4% হলে 80 সুত হব।')
ROWS[28] = ('Compound interest on 100 at 10% for one year equals the simple interest, 100 × 10 ÷ 100 = 10.',
 '10% ত এটা বছৰত 100 ৰ চক্ৰবৃদ্ধি সুত সৰল সুতৰ সমান, 100 × 10 ÷ 100 = 10।',
 '20 is two years of interest, 11 comes from compounding a second period and 1 is the interest on 10.',
 '20 দুই বছৰৰ, 11 ত দ্বিতীয় বাৰ চক্ৰবৃদ্ধি আৰু 1 হৈছে 10 ৰ সুত।')
ROWS[29] = ('Doubling means the interest equals the principal, so 100 = R × 10 and R = 10%.',
 'দুগুণ মানে সুত মূলধনৰ সমান, সেয়ে 100 = R × 10 আৰু R = 10%।',
 '5% would take 20 years to double, 12% would double in about eight years and 20% in five years.',
 '5% লে 20 বছৰ লাগে, 12% লে প্ৰায় আঠ বছৰ আৰু 20% লে পাঁচ বছৰ।')
ROWS[30] = ('Simple interest is 200 and compound interest is 210, so the difference is 10.',
 'সৰল সুত 200 আৰু চক্ৰবৃদ্ধি সুত 210, সেয়ে পাৰ্থক্য 10।',
 '20 doubles the true gap, 0 would mean the two interests are equal and 100 is half of the simple interest.',
 '20 ত পাৰ্থক্য দুগুণ, 0 হলে দুয়ো সুত সমান আৰু 100 সৰল সুতৰ আধা।')
ROWS[31] = ('With milk to water 2 : 3 the milk is 2/5 of 40 L = 16 L.',
 'দুধ আৰু পানী 2 : 3 হলে দুধ 40 লিটাৰৰ 2/5 = 16 লিটাৰ।',
 '12 L would fit a 3 : 7 split, 20 L would be half and 24 L would fit 3 : 2.',
 '12 লিটাৰ 3 : 7 ত, 20 লিটাৰ আধা আৰু 24 লিটাৰ 3 : 2 ত হব।')
ROWS[32] = ('With milk to water 3 : 1 the water is 1/4 of 40 L = 10 L.',
 'দুধ আৰু পানী 3 : 1 হলে পানী 40 লিটাৰৰ 1/4 = 10 লিটাৰ।',
 '20 L would be half the mixture, 30 L is the milk and 13 L fits no ratio here.',
 '20 লিটাৰ আধা, 30 লিটাৰ দুধ আৰু 13 লিটাৰ কোনো অনুপাতত নিমিলে।')
ROWS[33] = ('25% water leaves 75% milk, and 75 : 25 simplifies to 3 : 1.',
 '25% পানী থাকিলে 75% দুধ থাকে, আৰু 75 : 25 = 3 : 1।',
 '4 : 1 would be 20% water, 1 : 3 inverts the ratio and 2 : 1 would be one third water.',
 '4 : 1 হলে 20% পানী, 1 : 3 ত অনুপাত ওলোটা আৰু 2 : 1 হলে এক তৃতীয়াংশ পানী।')
ROWS[34] = ('Six months is half a year, so the interest is 1200 × 12 × 0.5 ÷ 100 = 72.',
 'ছমাহ আধা বছৰ, সেয়ে সুত 1200 × 12 × 0.5 ÷ 100 = 72।',
 '144 charges for a full year, 60 uses a wrong rate and 36 charges for a quarter year.',
 '144 ত পূৰ্ণ বছৰ ধৰা হয়, 60 ত ভুল হাৰ আৰু 36 ত তিনি মাহ।')
ROWS[35] = ('Tripling means the interest is twice the principal, so 200 = R × 20 and R = 10%.',
 'তিনিগুণ মানে সুত মূলধনৰ দুগুণ, সেয়ে 200 = R × 20 আৰু R = 10%।',
 '15% would take about 13 years, 5% would need 40 years and 20% only 10 years.',
 '15% লে প্ৰায় 13 বছৰ, 5% লে 40 বছৰ আৰু 20% লে 10 বছৰ লাগে।')
ROWS[36] = ('The sum is 20 and there are 5 numbers, so the average is 20 ÷ 5 = 4.',
 'যোগফল 20 আৰু সংখ্যা 5, সেয়ে গড় 20 ÷ 5 = 4।',
 '3 is the average of the first three only, 4.5 is the average of 3 to 6 and 5 is the middle number alone.',
 '3 কেৱল প্ৰথম তিনিৰ গড়, 4.5 হৈছে 3 ৰ পৰা 6 ৰ গড় আৰু 5 মাজৰ সংখ্যা।')
ROWS[37] = ('5000 × 1.21 = 6050, so the compound interest is 1050.',
 '5000 × 1.21 = 6050, সেয়ে চক্ৰবৃদ্ধি সুত 1050।',
 '500 is one year of simple interest, 1100 comes from a wrong second step and 1000 is the simple interest for two years.',
 '500 এটা বছৰৰ সৰল সুত, 1100 ত দ্বিতীয় পদক্ষেপ ভুল আৰু 1000 দুই বছৰৰ সৰল সুত।')
ROWS[38] = ('The rate is 250 ÷ 5 = 50 per kg, so 8 kg costs 8 × 50 = 400.',
 'হাৰ 250 ÷ 5 = 50 প্ৰতি কিলো, সেয়ে 8 কিলোৰ দাম 8 × 50 = 400।',
 '350 would be 7 kg, 450 would be 9 kg and 320 would be 8 kg at 40 per kg.',
 '350 সাত কিলো, 450 ন কিলো আৰু 320 হৈছে 40 প্ৰতি কিলোত।')
ROWS[39] = ('The 60 L has 40 L milk and 20 L water; adding 12 L of water gives 40 : 32 = 5 : 4.',
 '60 লিটাৰত 40 লিটাৰ দুধ আৰু 20 লিটাৰ পানী; 12 লিটাৰ পানী যোগ দিলে 40 : 32 = 5 : 4।',
 '3 : 2 would need 12 L more water than that, 2 : 1 is the old ratio and 4 : 5 inverts the answer.',
 '3 : 2 ৰ বাবে তাতকৈ 12 লিটাৰ বেছি পানী লাগে, 2 : 1 পুৰণি অনুপাত আৰু 4 : 5 ত ওলোটা।')
ROWS[40] = ('Simple interest = 200 × 5 × 4 ÷ 100 = 40.',
 'সৰল সুত = 200 × 5 × 4 ÷ 100 = 40।',
 '10 is one year of interest, 50 is five years and 20 is two years.',
 '10 এটা বছৰৰ, 50 পাঁচ বছৰৰ আৰু 20 দুই বছৰৰ সুত।')
ROWS[41] = ('1000 × 1.331 = 1331, so the compound interest for three years is 331.',
 '1000 × 1.331 = 1331, সেয়ে তিনি বছৰৰ চক্ৰবৃদ্ধি সুত 331।',
 '300 is the simple interest, 321 is the two-year compound figure and 310 comes from a wrong third step.',
 '300 সৰল সুত, 321 দুই বছৰৰ চক্ৰবৃদ্ধি আৰু 310 ত তৃতীয় পদক্ষেপ ভুল।')
ROWS[42] = ('1.5 times means the interest is half the principal, so 50 = R × 5 and R = 10%.',
 '1.5 গুণ মানে সুত মূলধনৰ আধা, সেয়ে 50 = R × 5 আৰু R = 10%।',
 '5% would give 1.25 times, 20% would double the sum and 15% would give 1.75 times.',
 '5% লে 1.25 গুণ, 20% লে দুগুণ আৰু 15% লে 1.75 গুণ হয়।')
ROWS[43] = ('Milk to water 4 : 1 makes the milk 4/5 of 30 L = 24 L.',
 'দুধ আৰু পানী 4 : 1 হলে দুধ 30 লিটাৰৰ 4/5 = 24 লিটাৰ।',
 '20 L would be two thirds, 25 L fits no whole ratio here and 6 L is the water.',
 '20 লিটাৰ দুই তৃতীয়াংশ, 25 লিটাৰ কোনো অনুপাতত নিমিলে আৰু 6 লিটাৰ পানী।')
ROWS[44] = ('Under compound interest the amount is A = P(1 + R/100)ⁿ, with the rate compounded each year.',
 'চক্ৰবৃদ্ধি সুতত মূলধন A = P(1 + R/100)ⁿ, যত হাৰ প্ৰতি বছৰে চক্ৰবৃদ্ধি হয়।',
 'A = PRT/100 is only the interest, A = P + PRT adds rupees to rupees wrongly and the minus version would shrink the sum.',
 'A = PRT/100 কেৱল সুত, A = P + PRT ত একক নিমিলে আৰু ঋণাত্মক ৰূপে ধন কমায়।')
ROWS[45] = ('Simple interest = 1500 × 8 × 2 ÷ 100 = 240.',
 'সৰল সুত = 1500 × 8 × 2 ÷ 100 = 240।',
 '120 is one year, 300 comes from a 10% rate and 180 is one and a half years.',
 '120 এটা বছৰৰ, 300 ত 10% হাৰ আৰু 180 দেৰ বছৰৰ।')
ROWS[46] = ('10% of 200 g is 200 × 10 ÷ 100 = 20 g.',
 '200 গ্ৰামৰ 10% হৈছে 200 × 10 ÷ 100 = 20 গ্ৰাম।',
 '10 g would be 5%, 2 g would be 1% and 180 g is the rest of the mixture, not the salt.',
 '10 গ্ৰাম 5%, 2 গ্ৰাম 1% আৰু 180 গ্ৰাম বাকী মিশ্ৰণ।')
ROWS[47] = ('From 60 = P × 5 × 3 ÷ 100 we get P = 6000 ÷ 15 = 400.',
 '60 = P × 5 × 3 ÷ 100 ৰ পৰা P = 6000 ÷ 15 = 400 পোৱা যায়।',
 '300 gives only 45 of interest, 600 gives 90 and 500 gives 75.',
 '300 লে 45, 600 লে 90 আৰু 500 লে 75 সুত হয়।')
ROWS[48] = ('25% of 480 is 480 ÷ 4 = 120.',
 '480 ৰ 25% হৈছে 480 ÷ 4 = 120।',
 '140 is more than a quarter, 100 is a fifth and 80 is a sixth.',
 '140 এক চতুৰ্থাংশতকৈ বেছি, 100 এক পঞ্চমাংশ আৰু 80 এক ষষ্ঠাংশ।')
ROWS[49] = ('If 40% is 80 then 1% is 2, so the number is 200.',
 '40% যদি 80 হয় তেন্তে 1% হৈছে 2, সেয়ে সংখ্যাটো 200।',
 '240 would make 40% equal 96, 180 would give 72 and 160 would give 64.',
 '240 হলে 40% = 96, 180 হলে 72 আৰু 160 হলে 64 হয়।')
ROWS[50] = ('The increase is 15 on a base of 60, so the percentage increase is 15 ÷ 60 × 100 = 25%.',
 'বৃদ্ধি 60 ৰ ওপৰত 15, সেয়ে শতকৰা বৃদ্ধি 15 ÷ 60 × 100 = 25%।',
 '15% divides by 100 instead of 60, 20% takes the base as 75 and 30% overshoots the ratio.',
 '15% ত 60 ৰ সলনি 100 ৰে হৰণ হয়, 20% ত ভিত্তি 75 আৰু 30% ত অনুপাত বেছি।')
ROWS[51] = ('Dividing 36 and 84 by their HCF 12 gives 3 : 7.',
 '36 আৰু 84 ক HCF 12 ৰে হৰণ কৰিলে 3 : 7 পোৱা যায়।',
 '2 : 5 does not match either number, 4 : 7 keeps the wrong scale and 6 : 14 is not in lowest terms.',
 '2 : 5 কোনো সংখ্যাৰ লগত নিমিলে, 4 : 7 ত ভুল মাপ আৰু 6 : 14 লঘুতম ৰূপ নহয়।')
ROWS[52] = ('Making B common as 12, A : B = 8 : 12 and B : C = 12 : 15, so A : C = 8 : 15.',
 'B ক 12 কৰিলে A : B = 8 : 12 আৰু B : C = 12 : 15, সেয়ে A : C = 8 : 15।',
 '8 : 12 is A : B, 6 : 5 comes from inverting the second ratio and 2 : 5 drops B entirely.',
 '8 : 12 হৈছে A : B, 6 : 5 ত দ্বিতীয় অনুপাত ওলোটা আৰু 2 : 5 ত B নাই।')
ROWS[53] = ('The parts are 2 + 3 + 4 = 9, so one part is 720 ÷ 9 = 80 and the largest share is 4 × 80 = 320.',
 'অংশ 2 + 3 + 4 = 9, সেয়ে এটা অংশ 720 ÷ 9 = 80 আৰু আটাইতকৈ ডাঙৰ ভাগ 4 × 80 = 320।',
 '240 is the middle share, 160 is the smallest and 360 is half of 720 with no ratio used.',
 '240 মাজৰ ভাগ, 160 আটাইতকৈ সৰু আৰু 360 ত অনুপাত ব্যৱহাৰ হোৱা নাই।')
ROWS[54] = ('The sum is 150 over 5 numbers, so the average is 30.',
 'যোগফল 150 আৰু সংখ্যা 5, সেয়ে গড় 30।',
 '40 is the second largest number, 25 is the average of 10 and 40 and 35 is not the mean.',
 '40 দ্বিতীয় ডাঙৰ সংখ্যা, 25 হৈছে 10 আৰু 40 ৰ গড় আৰু 35 গড় নহয়।')
ROWS[55] = ('The sum of the first 10 natural numbers is 55, so the average is 55 ÷ 10 = 5.5.',
 'প্ৰথম 10 টা প্ৰাকৃতিক সংখ্যাৰ যোগফল 55, সেয়ে গড় 55 ÷ 10 = 5.5।',
 '4.5 is the average of the first nine, 6 is the average of 1 to 11 and 5 is the middle of 1 to 9.',
 '4.5 প্ৰথম নটাৰ গড়, 6 হৈছে 1 ৰ পৰা 11 ৰ গড় আৰু 5 হৈছে 1 ৰ পৰা 9 ৰ মাজ।')
ROWS[56] = ('The total is 5 × 20 = 100; removing 30 leaves 70 over 4 numbers, so the average is 17.5.',
 'মুঠ 5 × 20 = 100; 30 বাদ দিলে 4 টা সংখ্যাৰ ওপৰত 70 থাকে, সেয়ে গড় 17.5।',
 '15 would need the total to be 60, 18 would need 72 and 16 would need 64.',
 '15 ৰ বাবে মুঠ 60 লাগে, 18 ৰ বাবে 72 আৰু 16 ৰ বাবে 64 লাগে।')
ROWS[57] = ('With A = B + 4 and A : B = 5 : 4, 4A = 5B gives B = 16 and the age of A is 20 years.',
 'A = B + 4 আৰু A : B = 5 : 4 ৰ পৰা 4A = 5B ৰে B = 16 আৰু A ৰ বয়স 20 বছৰ পোৱা যায়।',
 '24 would make the difference 4 with a ratio of 6 : 5, 16 is B and 18 fits no ratio with a difference of 4.',
 '24 হলে অনুপাত 6 : 5 হব, 16 হৈছে B আৰু 18 কোনো অনুপাতত নিমিলে।')
ROWS[58] = ('After t years, 40 + t = 3(10 + t) gives 40 + t = 30 + 3t, so t = 5.',
 't বছৰৰ পিছত 40 + t = 3(10 + t) ৰে 40 + t = 30 + 3t, সেয়ে t = 5।',
 '4 years gives 44 against 42, 6 years gives 46 against 48 and 8 years gives 48 against 54.',
 '4 বছৰত 44 আৰু 42, 6 বছৰত 46 আৰু 48 আৰু 8 বছৰত 48 আৰু 54 হয়।')
ROWS[59] = ('If 20% of x is 50, then x = 50 × 100 ÷ 20 = 250.',
 'x ৰ 20% যদি 50 হয়, তেন্তে x = 50 × 100 ÷ 20 = 250।',
 '100 would give 20, 200 would give 40 and 150 would give 30.',
 '100 লে 20, 200 লে 40 আৰু 150 লে 30 হয়।')
ROWS[60] = ('Multiplying by 1.2 and then by 0.8 gives 0.96, so the net change is a 4% decrease.',
 '1.2 ৰে গুণি পিছত 0.8 ৰে গুণিলে 0.96 হয়, সেয়ে মুঠ পৰিৱৰ্তন 4% হ্ৰাস।',
 'A 4% increase would need the result above 1, a 2% decrease halves the effect and no change would need 1.2 × 0.8 to be 1.',
 '4% বৃদ্ধিৰ বাবে ফল 1 তকৈ বেছি লাগে, 2% ত প্ৰভাৱ আধা আৰু অপৰিৱৰ্তনৰ বাবে 1.2 × 0.8 = 1 লাগে।')
ROWS[61] = ('The third proportional x to 9 and 12 satisfies 9 : 12 = 12 : x, so x = 144 ÷ 9 = 16.',
 '9 আৰু 12 ৰ তৃতীয় সমানুপাতী x য়ে 9 : 12 = 12 : x মানে, সেয়ে x = 144 ÷ 9 = 16।',
 '15 gives 9 : 12 ≠ 12 : 15, 14 gives 9 : 12 ≠ 12 : 14 and 18 overshoots the proportion.',
 '15 লে 9 : 12 ≠ 12 : 15, 14 লেও নিমিলে আৰু 18 অনুপাততকৈ বেছি।')
ROWS[62] = ('3 : 5 = x : 20 gives 5x = 60, so x = 12.',
 '3 : 5 = x : 20 ৰ পৰা 5x = 60, সেয়ে x = 12।',
 '10 gives 50 instead of 60, 8 gives 40 and 15 gives 75.',
 '10 লে 50, 8 লে 40 আৰু 15 লে 75 হয়।')
ROWS[63] = ('The total must be 5 × 16 = 80, and 8 + 12 + 16 + 20 = 56, so x = 24.',
 'মুঠ 5 × 16 = 80 হব লাগে, আৰু 8 + 12 + 16 + 20 = 56, সেয়ে x = 24।',
 '22 would make the total 78, 18 would make 74 and 20 would make 76, none of which averages 16.',
 '22 হলে মুঠ 78, 18 হলে 74 আৰু 20 হলে 76, কোনোৱে 16 গড় নিদিয়ে।')
ROWS[64] = ('Savings are the unspent 20% of 15000, that is 15000 × 20 ÷ 100 = 3000.',
 'সঞ্চয় হৈছে 15000 ৰ ব্যয় নোহোৱা 20%, অৰ্থাৎ 15000 × 20 ÷ 100 = 3000।',
 '2000 would be 13.3% saved, 4000 would need 26.7% and 2500 would need 16.7%.',
 '2000 হলে 13.3%, 4000 হলে 26.7% আৰু 2500 হলে 16.7% সঞ্চয় হব।')
ROWS[65] = ('The mean proportional between 4 and 16 is their geometric mean, √(4 × 16) = √64 = 8.',
 '4 আৰু 16 ৰ মধ্যসমানুপাতী সিহঁতৰ গুণোত্তৰ গড়, √(4 × 16) = √64 = 8।',
 '10 squares to 100 rather than 64, 12 squares to 144 and 6 squares to 36.',
 '10 ৰ বৰ্গ 100, 12 ৰ 144 আৰু 6 ৰ 36 হয়।')
ROWS[66] = ('15% of 40 is 6, and 20% of x = 6 gives x = 6 × 100 ÷ 20 = 30.',
 '40 ৰ 15% হৈছে 6, আৰু x ৰ 20% = 6 ৰ পৰা x = 6 × 100 ÷ 20 = 30।',
 '25 would give 5, 35 would give 7 and 40 would give 8, none of which equals 6.',
 '25 লে 5, 35 লে 7 আৰু 40 লে 8 হয়।')
ROWS[67] = ('With ages 7k and 5k, (7k + 6)/(5k + 6) = 4/3 gives 21k + 18 = 20k + 24, so k = 6 and the present age of A is 42 years.',
 'বয়স 7k আৰু 5k ধৰিলে (7k + 6)/(5k + 6) = 4/3 ৰে 21k + 18 = 20k + 24, সেয়ে k = 6 আৰু A ৰ বৰ্তমান বয়স 42 বছৰ।',
 '28 would be k = 4, 21 would be k = 3 and 35 would be k = 5, none of which satisfies the new ratio.',
 '28 ৰ বাবে k = 4, 21 ৰ বাবে k = 3 আৰু 35 ৰ বাবে k = 5 লাগে, কোনেও নতুন অনুপাত নপূৰে।')
ROWS[68] = ('If 35% failed then 65% passed, and 65% of the total is 455, so the total is 455 × 100 ÷ 65 = 700.',
 '35% অনুত্তীৰ্ণ হলে 65% উত্তীৰ্ণ, আৰু মুঠৰ 65% = 455, সেয়ে মুঠ 455 × 100 ÷ 65 = 700।',
 '750 would give 487 passed, 600 would give 390 and 650 would give 422.',
 '750 হলে 487, 600 হলে 390 আৰু 650 হলে 422 উত্তীৰ্ণ হব।')
ROWS[69] = ('The total weight becomes 8 × 45 + 54 = 414 kg over 9 students, so the average is 46 kg.',
 'মুঠ ওজন 8 × 45 + 54 = 414 কিলো, 9 জন ছাত্ৰৰ ওপৰত, সেয়ে গড় 46 কিলো।',
 '47 would need 423 kg, 48 would need 432 and 45.5 would need 409.5.',
 '47 ৰ বাবে 423, 48 ৰ বাবে 432 আৰু 45.5 ৰ বাবে 409.5 লাগে।')
ROWS[70] = ('From 2A = 3B = 4C take the common value 12, then A = 6, B = 4 and C = 3, so the ratio is 6 : 4 : 3.',
 '2A = 3B = 4C ৰ সাধাৰণ মান 12 ধৰিলে A = 6, B = 4 আৰু C = 3, সেয়ে অনুপাত 6 : 4 : 3।',
 '2 : 3 : 4 simply copies the coefficients, 4 : 3 : 2 reverses them and 3 : 4 : 6 uses the reciprocals in the wrong order.',
 '2 : 3 : 4 ত সহগেই অনুপাত ধৰা হয়, 4 : 3 : 2 ত ওলোটা আৰু 3 : 4 : 6 ত প্ৰতিলোম ভুল ক্ৰমত।')
ROWS[71] = ('The shares are 2, 3 and 5 parts, so C − A is 3 parts = 600, one part is 200 and the total is 10 parts = 2000.',
 'ভাগ 2, 3 আৰু 5 অংশ, সেয়ে C − A = 3 অংশ = 600, এটা অংশ 200 আৰু মুঠ 10 অংশ = 2000।',
 '2500 would need one part to be 250, 1666.67 ignores that the difference is three parts and 1500 would make C − A only 450.',
 '2500 ৰ বাবে এটা অংশ 250 লাগে, 1666.67 ত পাৰ্থক্য তিনি অংশ বুলি ধৰা নাই আৰু 1500 ত C − A = 450 হব।')
ROWS[72] = ('Each year multiplies the population by 1.1, so after two years it is 20000 × 1.21 = 24200.',
 'প্ৰতি বছৰে জনসংখ্যা 1.1 ৰে গুণ হয়, সেয়ে দুই বছৰৰ পিছত 20000 × 1.21 = 24200।',
 '22000 adds only one year of growth, 24400 compounds a third time and 24000 uses simple growth of 2000 a year.',
 '22000 ত এটা বছৰৰহে বৃদ্ধি, 24400 ত তৃতীয় বাৰ আৰু 24000 ত সৰল বৃদ্ধি।')
ROWS[73] = ('Profit is 300 − 250 = 50 on a cost of 250, so the profit percent is 50 ÷ 250 × 100 = 20%.',
 'লাভ 300 − 250 = 250 ৰ ওপৰত 50, সেয়ে লাভৰ শতাংশ 50 ÷ 250 × 100 = 20%।',
 '25% divides by the profit instead of the cost, 15% is too small and 30% divides by 200.',
 '25% ত লাভৰ ওপৰত হৰণ হয়, 15% কম আৰু 30% ত 200 ৰ ওপৰত হৰণ হয়।')
ROWS[74] = ('A 10% loss takes away 50 from 500, so the selling price is 450.',
 '10% লোকচানে 500 ৰ পৰা 50 আঁতৰায়, সেয়ে বিক্ৰী মূল্য 450।',
 '475 is only a 5% loss, 550 is a 10% profit and 400 is a 20% loss.',
 '475 ত 5% লোকচান, 550 ত 10% লাভ আৰু 400 ত 20% লোকচান।')
ROWS[75] = ('Selling 10 articles for the cost of 12 means each sale brings 12/10 of the cost, so the profit is 20%.',
 '12 ৰ দামত 10 টা বেচা মানে প্ৰতিটো বিক্ৰীত মূল্যৰ 12/10 পোৱা যায়, সেয়ে লাভ 20%।',
 '15% would need a 11.5 to 10 relation, 25% would need 12.5 to 10 and 12% confuses the article count with the profit.',
 '15% ৰ বাবে 11.5 : 10, 25% ৰ বাবে 12.5 : 10 লাগে আৰু 12% ত বস্তুৰ সংখ্যাক লাভ ধৰা হয়।')
ROWS[76] = ('Simple interest = 2000 × 5 × 3 ÷ 100 = 300.',
 'সৰল সুত = 2000 × 5 × 3 ÷ 100 = 300।',
 '200 is two years, 250 is two and a half years and 350 is three and a half years at this rate.',
 '200 দুই বছৰৰ, 250 আঢ়ৈ বছৰৰ আৰু 350 সাড়ে তিনি বছৰৰ।')
ROWS[77] = ('From 640 = P × 8 × 4 ÷ 100 we get P = 64000 ÷ 32 = 2000.',
 '640 = P × 8 × 4 ÷ 100 ৰ পৰা P = 64000 ÷ 32 = 2000 পোৱা যায়।',
 '1600 would give only 512, 2500 would give 800 and 1800 would give 576.',
 '1600 লে 512, 2500 লে 800 আৰু 1800 লে 576 সুত হয়।')
ROWS[78] = ('1000 × 1.21 = 1210, so the compound interest is 210.',
 '1000 × 1.21 = 1210, সেয়ে চক্ৰবৃদ্ধি সুত 210।',
 '190 and 200 are below the true figure, 200 being the simple interest, and 220 is above it.',
 '190 আৰু 200 কম, 200 সৰল সুত, আৰু 220 বেছি।')
ROWS[79] = ('A 10% discount takes 80 off 800, so the selling price is 720.',
 '10% ৰেহাইত 800 ৰ পৰা 80 কমে, সেয়ে বিক্ৰী মূল্য 720।',
 '750 is only a 6.25% discount, 700 is 12.5% and 680 is 15%.',
 '750 ত 6.25% ৰেহাই, 700 ত 12.5% আৰু 680 ত 15%।')
