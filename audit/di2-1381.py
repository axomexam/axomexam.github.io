"""Data interpretation, batch 1381, rows 31-62."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[46] = ("Shop A sold 100, 150 and 200 units in three months; shop B sold 120, 140 and 180. Which shop sold more in "
 "total and by how much?",
 "দোকান A য়ে তিনিমাহত 100, 150 আৰু 200 একক বিক্ৰী কৰিলে; দোকান B য়ে 120, 140 আৰু 180। মুঠত কোনে বেছি বিক্ৰী "
 "কৰিলে আৰু কিমান বেছি?",
 [("Shop B by 10", "দোকান B য়ে 10 ৰে"), ("Shop A by 20", "দোকান A য়ে 20 ৰে"), ("Shop A by 10", "দোকান A য়ে 10 ৰে"), ("Both equal", "দুয়ো সমান")], 2)

S[47] = ("A value rises from 200 to 400. Find the percentage increase.",
 "এটা মান 200 ৰ পৰা 400 লৈ বাঢ়ে। শতাংশ বৃদ্ধি নিৰ্ণয় কৰা।",
 [("200.0%", "200.0%"), ("50.0%", "50.0%"), ("150%", "150%"), ("100.0%", "100.0%")], 3)

R[31] = (
 "2015 sold 300 out of the 2100 total, so its share is 300/2100 x 100 = 14.29 per cent. 28.58 per cent is double that, "
 "what 600/2100 would give, 7.14 per cent is half, and 300 per cent is the sales figure itself. "
 "Check: 2015 supplied 14.29 per cent of the five-year book sales.",
 "2015 ত মুঠ 2100 ৰ 300 বিক্ৰী হৈছিল, গতিকে ইয়াৰ ভাগ 300/2100 x 100 = 14.29 শতাংশ। 28.58 শতাংশ ইয়াৰ দুগুণ, যি "
 "600/2100 ৰ পৰা ওলায়, 7.14 শতাংশ আধা, আৰু 300 শতাংশ বিক্ৰীৰ সংখ্যাটো নিজেই। পৰীক্ষা: পাঁচ বছৰৰ কিতাপ বিক্ৰীৰ "
 "14.29 শতাংশ 2015 ৰ।")

R[32] = (
 "A sector's central angle is its share of the whole multiplied by 360°, so Food takes 30/100 x 360 = 108°. 30° repeats "
 "the percentage as degrees, 54° is the angle for 15 per cent, and 216° is the angle left over, 60 per cent of the "
 "circle. Check: a 30 per cent Food sector occupies 108° of the pie chart.",
 "খণ্ডৰ কেন্দ্ৰীয় কোণ হ'ল মুঠৰ ভাগক 360° ৰে পূৰণ কৰা ফল, গতিকে খাদ্যই 30/100 x 360 = 108° লয়। 30° এ শতাংশকেই "
 "ডিগ্ৰী বুলি ধৰে, 54° 15 শতাংশৰ কোণ, আৰু 216° বাকী থকা কোণ, অৰ্থাৎ বৃত্তৰ 60 শতাংশ। পৰীক্ষা: 30 শতাংশ খাদ্য খণ্ডই "
 "পাই চাৰ্টৰ 108° লয়।")

R[33] = (
 "Rent is 25 per cent, a quarter of the circle, and a quarter of 360° is 90°. 25° repeats the percentage as degrees, "
 "45° would be 12.5 per cent, and 180° is half the circle. "
 "Check: the 25 per cent Rent sector has a central angle of 90°.",
 "ভাড়া 25 শতাংশ, অৰ্থাৎ বৃত্তৰ চতুৰ্থাংশ, আৰু 360° ৰ চতুৰ্থাংশ 90°। 25° এ শতাংশকেই ডিগ্ৰী বুলি ধৰে, 45° হ'লে "
 "12.5 শতাংশ, আৰু 180° আধা বৃত্ত। পৰীক্ষা: 25 শতাংশ ভাড়া খণ্ডৰ কেন্দ্ৰীয় কোণ 90°।")

R[34] = (
 "Education is 20 per cent, one fifth of the circle, so its angle is 360/5 = 72°. 20° repeats the percentage, 36° is "
 "the angle for 10 per cent, and 144° is the angle for 40 per cent. "
 "Check: the 20 per cent Education sector spans 72° of the pie chart.",
 "শিক্ষা 20 শতাংশ, বৃত্তৰ এক-পঞ্চমাংশ, গতিকে ইয়াৰ কোণ 360/5 = 72°। 20° এ শতাংশ পুনৰায় কয়, 36° 10 শতাংশৰ কোণ, "
 "আৰু 144° 40 শতাংশৰ কোণ। পৰীক্ষা: 20 শতাংশ শিক্ষা খণ্ডই পাই চাৰ্টৰ 72° লয়।")

R[35] = (
 "Transport takes 15 per cent, so the angle is 15/100 x 360 = 54°. 15° repeats the percentage, 27° is half of that "
 "angle and 108° is the Food sector's angle for 30 per cent. "
 "Check: the 15 per cent Transport sector has a central angle of 54°.",
 "পৰিবহণে 15 শতাংশ লয়, গতিকে কোণ 15/100 x 360 = 54°। 15° এ শতাংশ পুনৰায় কয়, 27° সেই কোণৰ আধা, আৰু 108° 30 "
 "শতাংশৰ খাদ্য খণ্ডৰ কোণ। পৰীক্ষা: 15 শতাংশ পৰিবহণ খণ্ডৰ কেন্দ্ৰীয় কোণ 54°।")

R[36] = (
 "Savings is 10 per cent, a tenth of the circle, and 360/10 = 36°. 10° repeats the percentage as degrees, 18° is half "
 "of that, and 72° is the angle for 20 per cent. "
 "Check: the 10 per cent Savings sector occupies 36° of the pie chart.",
 "সঞ্চয় 10 শতাংশ, বৃত্তৰ দশমাংশ, আৰু 360/10 = 36°। 10° এ শতাংশকেই ডিগ্ৰী বুলি ধৰে, 18° ইয়াৰ আধা, আৰু 72° 20 "
 "শতাংশৰ কোণ। পৰীক্ষা: 10 শতাংশ সঞ্চয় খণ্ডই পাই চাৰ্টৰ 36° লয়।")

R[37] = (
 "Food is 30 per cent of the budget, so the amount is 30/100 x 40000 = ₹12,000. 10000 is a quarter of the budget, "
 "8000 is 20 per cent and 4000 is 10 per cent. "
 "Check: 30 per cent of a ₹40,000 budget is ₹12,000 for Food.",
 "খাদ্য বাজেটৰ 30 শতাংশ, গতিকে ধন 30/100 x 40000 = ₹12,000। 10000 বাজেটৰ চতুৰ্থাংশ, 8000 20 শতাংশ আৰু 4000 10 "
 "শতাংশ। পৰীক্ষা: ₹40,000 বাজেটৰ 30 শতাংশ খাদ্যৰ বাবে ₹12,000।")

R[38] = (
 "Thirty per cent of ₹60,000 is 0.30 x 60000 = ₹18,000. 15000 is 25 per cent, 12000 is 20 per cent and 6000 is 10 per "
 "cent of the same budget. Check: Food takes ₹18,000 from a ₹60,000 monthly budget.",
 "₹60,000 ৰ ত্ৰিশ শতাংশ 0.30 x 60000 = ₹18,000। 15000 25 শতাংশ, 12000 20 শতাংশ আৰু 6000 একেই বাজেটৰ 10 শতাংশ। "
 "পৰীক্ষা: ₹60,000 মাহেকীয়া বাজেটৰ পৰা খাদ্যই ₹18,000 লয়।")

R[39] = (
 "Food is 30 per cent, so 0.30 x 80000 = ₹24,000. 20000 is 25 per cent, 16000 is 20 per cent and 8000 is 10 per cent "
 "of the budget. Check: a ₹80,000 budget sets aside ₹24,000 for Food.",
 "খাদ্য 30 শতাংশ, গতিকে 0.30 x 80000 = ₹24,000। 20000 25 শতাংশ, 16000 20 শতাংশ আৰু 8000 বাজেটৰ 10 শতাংশ। "
 "পৰীক্ষা: ₹80,000 বাজেটত খাদ্যৰ বাবে ₹24,000 ৰখা হয়।")

R[40] = (
 "Rent is 25 per cent and Transport 15 per cent, so together they take 25 + 15 = 40 per cent. 35 per cent would be "
 "Rent and Savings, 45 per cent is Food and Transport, and 25 per cent is Rent alone. "
 "Check: Rent and Transport together take 40 per cent of the family budget.",
 "ভাড়া 25 শতাংশ আৰু পৰিবহণ 15 শতাংশ, গতিকে দুয়ো লগে 25 + 15 = 40 শতাংশ লয়। 35 শতাংশ হ'লে ভাড়া আৰু সঞ্চয়, 45 "
 "শতাংশ খাদ্য আৰু পৰিবহণ, আৰু 25 শতাংশ কেৱল ভাড়া। পৰীক্ষা: ভাড়া আৰু পৰিবহণে লগে পৰিয়ালৰ বাজেটৰ 40 শতাংশ লয়।")

R[41] = (
 "The ratio of two sectors is the ratio of their percentages, so Food to Savings is 30:10, which simplifies to 3:1. "
 "1:3 is the inverse, 2:1 would need 40 against 20, and 3:2 would need 30 against 20. "
 "Check: the Food sector is three times the Savings sector, that is 3:1.",
 "দুটা খণ্ডৰ অনুপাত সিহঁতৰ শতাংশৰ অনুপাত, গতিকে খাদ্যৰ সঞ্চয়লৈ অনুপাত 30:10, যি সৰল হৈ 3:1 হয়। 1:3 ওলোটা, 2:1 ৰ "
 "বাবে 40 ৰ বিপৰীতে 20 লাগিলেহেঁতেন, আৰু 3:2 ৰ বাবে 30 ৰ বিপৰীতে 20। পৰীক্ষা: খাদ্য খণ্ড সঞ্চয় খণ্ডৰ তিনিগুণ, "
 "অৰ্থাৎ 3:1।")

R[42] = (
 "Food is 30 per cent and Education 20 per cent, so the difference is 10 percentage points, that is 10 per cent of the "
 "budget. 5 per cent is the gap between Rent and Food, 15 per cent between Food and Transport, and 20 per cent is the "
 "Education share itself. Check: Food exceeds Education by 10 per cent of the total budget.",
 "খাদ্য 30 শতাংশ আৰু শিক্ষা 20 শতাংশ, গতিকে পাৰ্থক্য 10 শতাংশ বিন্দু, অৰ্থাৎ বাজেটৰ 10 শতাংশ। 5 শতাংশ ভাড়া আৰু "
 "খাদ্যৰ ব্যৱধান, 15 শতাংশ খাদ্য আৰু পৰিবহণৰ, আৰু 20 শতাংশ শিক্ষাৰ ভাগেই। পৰীক্ষা: খাদ্য শিক্ষাতকৈ মুঠ বাজেটৰ 10 "
 "শতাংশ বেছি।")

R[43] = (
 "Rent is 25 per cent of the budget and equals ₹15,000, so the whole budget is 15000/0.25 = ₹60,000. ₹45,000 would "
 "make Rent a third, ₹75,000 would make it a fifth, and ₹50,000 would give Rent 30 per cent. "
 "Check: a Rent bill of ₹15,000 at 25 per cent implies a total budget of ₹60,000.",
 "ভাড়া বাজেটৰ 25 শতাংশ আৰু ₹15,000 ৰ সমান, গতিকে গোটেই বাজেট 15000/0.25 = ₹60,000। ₹45,000 হ'লে ভাড়া এক-তৃতীয়াংশ "
 "হ'লহেঁতেন, ₹75,000 হ'লে এক-পঞ্চমাংশ, আৰু ₹50,000 হ'লে ভাড়া 30 শতাংশ হ'লহেঁতেন। পৰীক্ষা: 25 শতাংশত ₹15,000 ভাড়া "
 "মানে মুঠ বাজেট ₹60,000।")

R[44] = (
 "Shop A's three monthly figures are 100, 150 and 200, so the total is 100 + 150 + 200 = 450 units. 440 is shop B's "
 "total, 430 and 470 are that total shifted by ten, which a single month misread by 10 produces. "
 "Check: shop A sold 450 units across the three months.",
 "দোকান A ৰ তিনিমাহৰ সংখ্যা 100, 150 আৰু 200, গতিকে মুঠ 100 + 150 + 200 = 450 একক। 440 দোকান B ৰ মুঠ, 430 আৰু "
 "470 সেই মুঠৰ পৰা দহকৈ সৰকা, এটা মাহ 10 ৰে ভুল পঢ়িলে যি ওলায়। পৰীক্ষা: দোকান A য়ে তিনিমাহত 450 একক বিক্ৰী "
 "কৰিলে।")

R[45] = (
 "Shop B's figures are 120, 140 and 180, which add to 120 + 140 + 180 = 440 units. 450 is shop A's total, and 460 and "
 "420 are that total shifted by twenty, the result of misreading one month. "
 "Check: shop B sold 440 units across the three months.",
 "দোকান B ৰ সংখ্যা 120, 140 আৰু 180, যাৰ যোগফল 120 + 140 + 180 = 440 একক। 450 দোকান A ৰ মুঠ, আৰু 460 তথা 420 "
 "সেই মুঠৰ পৰা বিশকৈ সৰকা, এটা মাহ ভুল পঢ়াৰ ফল। পৰীক্ষা: দোকান B য়ে তিনিমাহত 440 একক বিক্ৰী কৰিলে।")

R[46] = (
 "Shop A totals 450 and shop B totals 440, so shop A is ahead by 450 - 440 = 10 units. The comparison has to be made "
 "between the two totals, not month by month: shop B leads in the first month and shop A wins the other two. "
 "Check: shop A sold 10 units more than shop B over the three months.",
 "দোকান A ৰ মুঠ 450 আৰু দোকান B ৰ 440, গতিকে দোকান A 450 - 440 = 10 একক আগত। তুলনা দুয়ো মুঠৰ মাজত কৰিব লাগে, "
 "মাহে মাহে নহয়: প্ৰথম মাহত দোকান B আগত আৰু বাকী দুটা মাহত দোকান A জয়ী। পৰীক্ষা: তিনিমাহত দোকান A য়ে দোকান B "
 "তকৈ 10 একক বেছি বিক্ৰী কৰিলে।")

R[47] = (
 "The rise is 400 - 200 = 200 on a base of 200, so 200/200 x 100 = 100 per cent, meaning the value doubled. 50 per "
 "cent would be a rise of 100, 200 per cent would need a rise of 400, and 150 per cent a rise of 300. "
 "Check: a value moving from 200 to 400 has doubled, a 100 per cent increase.",
 "বৃদ্ধি 400 - 200 = 200, ভিত্তি 200, গতিকে 200/200 x 100 = 100 শতাংশ, অৰ্থাৎ মানটো দুগুণ হ'ল। 50 শতাংশ হ'লে "
 "বৃদ্ধি 100 হ'লহেঁতেন, 200 শতাংশৰ বাবে 400 ৰ বৃদ্ধি লাগিলেহেঁতেন, আৰু 150 শতাংশৰ বাবে 300 ৰ। পৰীক্ষা: 200 ৰ পৰা 400 "
 "লৈ যোৱা মান দুগুণ, অৰ্থাৎ 100 শতাংশ বৃদ্ধি।")

R[48] = (
 "The increase is 450 - 150 = 300 on a base of 150, so 300/150 x 100 = 200 per cent, a tripling of the value. 400 per "
 "cent would be a rise of 600, 100 per cent a rise of 150, and 300 per cent repeats the absolute rise. "
 "Check: a value going from 150 to 450 has tripled, a 200 per cent increase.",
 "বৃদ্ধি 450 - 150 = 300, ভিত্তি 150, গতিকে 300/150 x 100 = 200 শতাংশ, অৰ্থাৎ মানটো তিনি গুণ হ'ল। 400 শতাংশ হ'লে "
 "বৃদ্ধি 600 হ'লহেঁতেন, 100 শতাংশত 150, আৰু 300 শতাংশই পূৰ্ণ বৃদ্ধি পুনৰায় কয়। পৰীক্ষা: 150 ৰ পৰা 450 লৈ যোৱা মান "
 "তিনিগুণ, অৰ্থাৎ 200 শতাংশ বৃদ্ধি।")

R[49] = (
 "The value doubles from 250 to 500, a rise of 250 on a base of 250, so the percentage is 250/250 x 100 = 100 per cent. "
 "200 per cent would need a rise of 500, 50 per cent a rise of 125, and 250 per cent repeats the rise. "
 "Check: 250 rising to 500 is a 100 per cent increase.",
 "মান 250 ৰ পৰা 500 লৈ দুগুণ হয়, বৃদ্ধি 250 ভিত্তি 250 ত, গতিকে শতাংশ 250/250 x 100 = 100। 200 শতাংশৰ বাবে 500 ৰ "
 "বৃদ্ধি লাগিলেহেঁতেন, 50 শতাংশৰ বাবে 125 ৰ, আৰু 250 শতাংশই বৃদ্ধিখিনি পুনৰায় কয়। পৰীক্ষা: 250 ৰ পৰা 500 লৈ 100 "
 "শতাংশ বৃদ্ধি।")

R[50] = (
 "The rise is 500 - 400 = 100 on a base of 400, so 100/400 x 100 = 25 per cent. 50 per cent would need a rise of 200, "
 "12.5 per cent comes from dividing by 800, and 100 per cent would mean the value doubled. "
 "Check: a value rising from 400 to 500 is up by 25 per cent.",
 "বৃদ্ধি 500 - 400 = 100, ভিত্তি 400, গতিকে 100/400 x 100 = 25 শতাংশ। 50 শতাংশৰ বাবে 200 ৰ বৃদ্ধি লাগিলেহেঁতেন, "
 "12.5 শতাংশ 800 ৰে হৰণ কৰিলে ওলায়, আৰু 100 শতাংশই মান দুগুণ হোৱা বুজায়। পৰীক্ষা: 400 ৰ পৰা 500 লৈ যোৱা মান 25 "
 "শতাংশ বৃদ্ধি।")

R[51] = (
 "The last three years are 2021, 2022 and 2023, so 300 + 350 + 400 = 1050 thousand rupees. 1500 is all five years, 450 "
 "is the first two years, and 1070 misreads one of the figures. "
 "Check: the last three years of the sales table add up to 1050 thousand rupees.",
 "শেষ তিনিবছৰ 2021, 2022 আৰু 2023, গতিকে 300 + 350 + 400 = 1050 হাজাৰ টকা। 1500 পাঁচো বছৰ, 450 প্ৰথম দুবছৰ, আৰু "
 "1070 এ এটা সংখ্যা ভুল পঢ়ে। পৰীক্ষা: বিক্ৰী তালিকাৰ শেষ তিনিবছৰৰ যোগফল 1050 হাজাৰ টকা।")

R[52] = (
 "The first three years are 2019, 2020 and 2021, so their average is (200 + 250 + 300)/3 = 750/3 = 250 thousand "
 "rupees. 750 is the sum before dividing, 375 is the average of the last two years, and 300 is the middle year alone. "
 "Check: the first three years average 250 thousand rupees.",
 "প্ৰথম তিনিবছৰ 2019, 2020 আৰু 2021, গতিকে সিহঁতৰ গড় (200 + 250 + 300)/3 = 750/3 = 250 হাজাৰ টকা। 750 হৰণৰ আগৰ "
 "যোগফল, 375 শেষ দুবছৰৰ গড়, আৰু 300 কেৱল মধ্যৱৰ্তী বছৰ। পৰীক্ষা: প্ৰথম তিনিবছৰৰ গড় 250 হাজাৰ টকা।")

R[53] = (
 "The last three years are 2020, 2021 and 2022, so 500 + 550 + 600 = 1650 students. 2500 is all five years, 850 is the "
 "first two years, and 1670 misreads one figure by twenty. "
 "Check: the last three years of the student table total 1650.",
 "শেষ তিনিবছৰ 2020, 2021 আৰু 2022, গতিকে 500 + 550 + 600 = 1650 ছাত্ৰ। 2500 পাঁচো বছৰ, 850 প্ৰথম দুবছৰ, আৰু 1670 এ "
 "এটা সংখ্যা বিশেৰে ভুল পঢ়ে। পৰীক্ষা: ছাত্ৰ তালিকাৰ শেষ তিনিবছৰৰ যোগফল 1650।")

R[54] = (
 "The first three years are 2018, 2019 and 2020, and their average is (400 + 450 + 500)/3 = 1350/3 = 450 students. "
 "1350 is the sum, 675 is half of it, and 500 is the last of those three years. "
 "Check: the first three years average 450 students.",
 "প্ৰথম তিনিবছৰ 2018, 2019 আৰু 2020, আৰু সিহঁতৰ গড় (400 + 450 + 500)/3 = 1350/3 = 450 ছাত্ৰ। 1350 যোগফল, 675 "
 "তাৰ আধা, আৰু 500 সেই তিনিবছৰৰ শেষটো। পৰীক্ষা: প্ৰথম তিনিবছৰৰ গড় 450 ছাত্ৰ।")

R[55] = (
 "The last three years are 2019, 2020 and 2021, so 180 + 210 + 240 = 630 units. 900 is all five years, 270 is the "
 "first two years, and 650 misreads one figure by twenty. "
 "Check: the last three years of the production table add up to 630 units.",
 "শেষ তিনিবছৰ 2019, 2020 আৰু 2021, গতিকে 180 + 210 + 240 = 630 একক। 900 পাঁচো বছৰ, 270 প্ৰথম দুবছৰ, আৰু 650 এ এটা "
 "সংখ্যা বিশেৰে ভুল পঢ়ে। পৰীক্ষা: উৎপাদন তালিকাৰ শেষ তিনিবছৰৰ যোগফল 630 একক।")

R[56] = (
 "The first three years are 2017, 2018 and 2019, and their average is (120 + 150 + 180)/3 = 450/3 = 150 units. 450 is "
 "the sum before dividing, 225 is half of that sum, and 180 is the last year of the three. "
 "Check: the first three years average 150 units of production.",
 "প্ৰথম তিনিবছৰ 2017, 2018 আৰু 2019, আৰু সিহঁতৰ গড় (120 + 150 + 180)/3 = 450/3 = 150 একক। 450 হৰণৰ আগৰ যোগফল, "
 "225 সেই যোগফলৰ আধা, আৰু 180 সেই তিনিবছৰৰ শেষটো। পৰীক্ষা: প্ৰথম তিনিবছৰৰ গড় উৎপাদন 150 একক।")

R[57] = (
 "Central angles are proportional to the percentages, so the ratio of the two sectors is 30:50, which is also 3:5. "
 "50:30 reverses the order asked, 60:50 would need sectors of 30 and 25 per cent, and 30:100 would need 30 against 100. "
 "Check: sectors of 30 per cent and 50 per cent have central angles in the ratio 30:50.",
 "কেন্দ্ৰীয় কোণ শতাংশৰ সমানুপাতিক, গতিকে দুয়ো খণ্ডৰ অনুপাত 30:50, অৰ্থাৎ 3:5। 50:30 এ সোধা ক্ৰম ওলোটায়, 60:50 ৰ "
 "বাবে 30 আৰু 25 শতাংশৰ খণ্ড লাগিলেহেঁতেন, আৰু 30:100 ৰ বাবে 30 ৰ বিপৰীতে 100। পৰীক্ষা: 30 আৰু 50 শতাংশৰ খণ্ডৰ "
 "কেন্দ্ৰীয় কোণৰ অনুপাত 30:50।")

R[58] = (
 "The ratio follows the percentages in the order given, 40:60, which simplifies to 2:3. 60:40 is the reverse, 80:60 "
 "would need 40 against 30 per cent, and 40:120 would need 40 against 120 per cent. "
 "Check: sectors of 40 per cent and 60 per cent stand in the ratio 40:60.",
 "অনুপাতে দিয়া ক্ৰমত শতাংশ অনুসৰণ কৰে, 40:60, যি সৰল হৈ 2:3 হয়। 60:40 ওলোটা, 80:60 ৰ বাবে 40 ৰ বিপৰীতে 30 "
 "শতাংশ লাগিলেহেঁতেন, আৰু 40:120 ৰ বাবে 40 ৰ বিপৰীতে 120 শতাংশ। পৰীক্ষা: 40 আৰু 60 শতাংশৰ খণ্ডৰ অনুপাত 40:60।")

R[59] = (
 "Twenty-five per cent and seventy-five per cent are in the ratio 25:75, that is 1:3. 75:25 reverses it, 50:75 would "
 "need 40 against 60 per cent, and 25:150 would need 25 against 150 per cent. "
 "Check: sectors of 25 per cent and 75 per cent have central angles in the ratio 25:75.",
 "পঁচিশ আৰু পঁচহত্তৰ শতাংশৰ অনুপাত 25:75, অৰ্থাৎ 1:3। 75:25 ইয়াক ওলোটায়, 50:75 ৰ বাবে 40 ৰ বিপৰীতে 60 শতাংশ "
 "লাগিলেহেঁতেন, আৰু 25:150 ৰ বাবে 25 ৰ বিপৰীতে 150 শতাংশ। পৰীক্ষা: 25 আৰু 75 শতাংশৰ খণ্ডৰ কেন্দ্ৰীয় কোণৰ অনুপাত "
 "25:75।")

R[60] = (
 "Twenty per cent of ₹50,000 is 0.20 x 50000 = ₹10,000. 40000 is the 80 per cent left over, 5000 is 10 per cent, and "
 "50000 is the whole amount. Check: a 20 per cent sector of a ₹50,000 total is worth ₹10,000.",
 "₹50,000 ৰ বিশ শতাংশ 0.20 x 50000 = ₹10,000। 40000 বাকী থকা 80 শতাংশ, 5000 10 শতাংশ, আৰু 50000 গোটেই ধন। "
 "পৰীক্ষা: ₹50,000 ৰ 20 শতাংশ খণ্ডৰ মূল্য ₹10,000।")

R[61] = (
 "A quarter of ₹72,000 is 0.25 x 72000 = ₹18,000. 54000 is the remaining 75 per cent, 9000 is 12.5 per cent, and "
 "72000 is the total itself. Check: the 25 per cent sector of a ₹72,000 pie chart holds ₹18,000.",
 "₹72,000 ৰ চতুৰ্থাংশ 0.25 x 72000 = ₹18,000। 54000 বাকী 75 শতাংশ, 9000 12.5 শতাংশ, আৰু 72000 মুঠেই। পৰীক্ষা: "
 "₹72,000 ৰ পাই চাৰ্টত 25 শতাংশ খণ্ডত ₹18,000 থাকে।")

R[62] = (
 "Fifteen per cent of ₹90,000 is 0.15 x 90000 = ₹13,500. 76500 is the remaining 85 per cent, 6750 is 7.5 per cent, and "
 "90000 is the total. Check: a 15 per cent sector of ₹90,000 comes to ₹13,500.",
 "₹90,000 ৰ পোন্ধৰ শতাংশ 0.15 x 90000 = ₹13,500। 76500 বাকী 85 শতাংশ, 6750 7.5 শতাংশ, আৰু 90000 মুঠ। পৰীক্ষা: "
 "₹90,000 ৰ 15 শতাংশ খণ্ড ₹13,500 হয়।")

T[33] = ("পাই চাৰ্টত শতাংশ আৰু ডিগ্ৰীৰ সম্পৰ্ক স্থিৰ: এক শতাংশ = 3.6°, গতিকে 25 x 3.6 = 90°।")
T[34] = ("20 x 3.6 = 72°, অৰ্থাৎ শিক্ষাৰ খণ্ডই বৃত্তৰ পাঁচ ভাগৰ এভাগ লয়।")
T[36] = ("10 x 3.6 = 36°, অৰ্থাৎ সঞ্চয় খণ্ডই বৃত্তৰ দহ ভাগৰ এভাগ লয়।")
T[37] = ("ই 40000 ৰ তিনি-দশমাংশ, অৰ্থাৎ 4000 ৰ তিনি গুণ, যি খাদ্যৰ 30 শতাংশৰ সৈতে মিলে।")
T[38] = ("প্ৰতি 10000 টকাত খাদ্যৰ 3000 টকা, গতিকে 60000 ত 18000 টকা হয়।")
T[39] = ("80000 ৰ তিনি-দশমাংশ 24000, অৰ্থাৎ 8000 ৰ তিনি গুণ, যি 30 শতাংশৰ সৈতে মিলে।")
T[60] = ("প্ৰতি 100 টকাত 20 টকা, গতিকে 50000 টকাৰ 500 গুণত 10000 টকা পোৱা যায়।")
T[61] = ("প্ৰতি 100 টকাত 25 টকা, অৰ্থাৎ 72000 ক চাৰিৰে হৰণ কৰিলে 18000 ওলায়।")
T[62] = ("প্ৰতি 100 টকাত 15 টকা, গতিকে 90000 ৰ 15/100 = 13500 টকা হয়।")
