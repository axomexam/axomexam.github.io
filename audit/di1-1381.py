"""Data interpretation, batch 1381, rows 0-30."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[4] = ("The table shows the sales of a shop (in ₹ thousand) over five years — 2019: 200, 2020: 250, 2021: 300, "
 "2022: 350, 2023: 400. Find the percentage increase from 2019 to 2020.",
 "তালিকাখনে এখন দোকানৰ পাঁচ বছৰৰ বিক্ৰী (₹ হাজাৰত) দেখুৱায় — 2019: 200, 2020: 250, 2021: 300, 2022: 350, "
 "2023: 400. 2019 ৰ পৰা 2020 লৈ শতাংশ বৃদ্ধি নিৰ্ণয় কৰা।",
 [("50.0%", "50.0%"), ("12.5%", "12.5%"), ("30%", "30%"), ("25.0%", "25.0%")], 3)

R[0] = (
 "A percentage increase is always measured against the starting figure, so the base here is 40 lakh and not 50 lakh. "
 "The rise is 50 - 40 = 10 lakh, and 10/40 x 100 = 25 per cent. 20 per cent is the same rise divided by the new value "
 "50, 10 per cent is the rise itself taken as a percentage, and 30 per cent has no basis in the figures. "
 "Check: sales rising from 40 lakh to 50 lakh is a 25 per cent increase.",
 "শতাংশ বৃদ্ধি সদায় আৰম্ভণিৰ সংখ্যাৰ তুলনাত মাপা হয়, গতিকে ইয়াত ভিত্তি 40 লাখ, 50 লাখ নহয়। বৃদ্ধি 50 - 40 = 10 "
 "লাখ, আৰু 10/40 x 100 = 25 শতাংশ। 20 শতাংশ হ'ল একেই বৃদ্ধি নতুন মূল্য 50 ৰে হৰণ কৰা, 10 শতাংশ হ'ল বৃদ্ধিখিনি নিজেই, "
 "আৰু 30 শতাংশৰ কোনো ভিত্তি নাই। পৰীক্ষা: 40 লাখৰ পৰা 50 লাখলৈ বিক্ৰী বৃদ্ধি 25 শতাংশ।")

R[1] = (
 "A full pie chart is 360°, so a sector is the same fraction of the circle as of the total. 72/360 simplifies to 1/5, "
 "which is 20 per cent of the whole. 1/4 would be 90°, 1/6 would be 60° and 1/3 would be 120°. "
 "Check: a 72° sector of a 360° pie chart is one fifth of the total.",
 "সম্পূৰ্ণ পাই চাৰ্ট 360°, গতিকে এটা খণ্ড বৃত্তৰ যিমান অংশ, মুঠৰো সিমানেই অংশ। 72/360 সৰল কৰিলে 1/5 হয়, অৰ্থাৎ "
 "গোটেইখিনিৰ 20 শতাংশ। 1/4 হ'লে 90°, 1/6 হ'লে 60° আৰু 1/3 হ'লে 120° হ'লহেঁতেন। পৰীক্ষা: 360° ৰ পাই চাৰ্টত 72° "
 "খণ্ডই মুঠৰ এক-পঞ্চমাংশ।")

R[2] = (
 "Adding the five yearly figures gives the total: 200 + 250 + 300 + 350 + 400 = 1500 thousand rupees. 1700 would mean "
 "counting 2019 twice, 1100 leaves out the last year, and 300 is the yearly average rather than the total. "
 "Check: the five yearly sales figures add up to 1500 thousand rupees.",
 "পাঁচ বছৰৰ সংখ্যা যোগ কৰিলে মুঠ পোৱা যায়: 200 + 250 + 300 + 350 + 400 = 1500 হাজাৰ টকা। 1700 হ'লে 2019 দুবাৰ "
 "গণা হ'লহেঁতেন, 1100 এ শেষ বছৰটো বাদ পৰে, আৰু 300 মুঠ নহয়, বছৰি গড়হে। পৰীক্ষা: পাঁচ বছৰৰ বিক্ৰীৰ যোগফল 1500 "
 "হাজাৰ টকা।")

R[3] = (
 "The average is the total divided by the number of years, so 1500/5 = 300 thousand rupees. 1500 is the total itself, "
 "and 310 and 290 are that average shifted by ten, which is what a misread year of 50 in either direction produces. "
 "Check: an average of 300 thousand rupees a year comes from a five-year total of 1500.",
 "গড় হ'ল মুঠক বছৰৰ সংখ্যাৰে হৰণ কৰা ফল, গতিকে 1500/5 = 300 হাজাৰ টকা। 1500 নিজেই মুঠ, আৰু 310 আৰু 290 সেই গড়ৰ "
 "পৰা দহকৈ সৰকা ফল, যি এটা বছৰ 50 ৰ পৰিৱৰ্তে ভুল পঢ়িলে ওলায়। পৰীক্ষা: পাঁচ বছৰৰ মুঠ 1500 ৰ পৰা বছৰি গড় 300 "
 "হাজাৰ টকা।")

R[4] = (
 "The base for the 2019 to 2020 change is 2019's figure, 200, so the increase of 50 is 50/200 x 100 = 25 per cent. "
 "50 per cent would be right if the rise were 100, and 12.5 per cent comes from dividing by 400, that is by both "
 "years added. Check: sales moving from 200 to 250 thousand is a 25 per cent rise.",
 "2019 ৰ পৰা 2020 লৈ পৰিৱৰ্তনৰ ভিত্তি 2019 ৰ সংখ্যা 200, গতিকে 50 ৰ বৃদ্ধি 50/200 x 100 = 25 শতাংশ। বৃদ্ধি 100 "
 "হ'লে 50 শতাংশ শুদ্ধ হ'লহেঁতেন, আৰু 12.5 শতাংশ ওলায় 400 ৰে, অৰ্থাৎ দুয়ো বছৰ যোগ কৰি হৰণ কৰিলে। পৰীক্ষা: 200 ৰ "
 "পৰা 250 হাজাৰলৈ বিক্ৰী 25 শতাংশ বৃদ্ধি।")

R[5] = (
 "A ratio of two years is written in the order the question asks, so 2019 comes first: 200:300. 300:200 is the same "
 "pair reversed, 200:250 compares 2019 with 2020, and 250:300 compares 2020 with 2021. "
 "Check: the sales of 2019 and 2021 stand in the ratio 200:300.",
 "দুই বছৰৰ অনুপাত প্ৰশ্নই সোধা ক্ৰমত লিখা হয়, গতিকে 2019 আগে: 200:300। 300:200 একেই যোৰ ওলোটা ক্ৰমত, 200:250 এ "
 "2019 ক 2020 ৰ সৈতে আৰু 250:300 এ 2020 ক 2021 ৰ সৈতে তুলনা কৰে। পৰীক্ষা: 2019 আৰু 2021 ৰ বিক্ৰীৰ অনুপাত 200:300।")

R[6] = (
 "The highest figure is 400 in 2023 and the lowest 200 in 2019, so the range is 400 - 200 = 200 thousand rupees. 400 "
 "and 200 are the two end values themselves, 600 would be their sum, and 210 is not a difference of any two years. "
 "Check: the gap between the best and the worst year in the table is 200 thousand rupees.",
 "সৰ্বোচ্চ সংখ্যা 2023 ৰ 400 আৰু সৰ্বনিম্ন 2019 ৰ 200, গতিকে পৰিসৰ 400 - 200 = 200 হাজাৰ টকা। 400 আৰু 200 নিজেই "
 "দুয়ো মূৰৰ মান, 600 সিহঁতৰ যোগফল, আৰু 210 কোনো দুবছৰৰ পাৰ্থক্য নহয়। পৰীক্ষা: তালিকাৰ সৰ্বোচ্চ আৰু সৰ্বনিম্ন "
 "বছৰৰ ব্যৱধান 200 হাজাৰ টকা।")

R[7] = (
 "A share of the total is the year divided by the five-year total: 200/1500 x 100 = 13.33 per cent. 26.66 per cent is "
 "double that, what 400/1500 would give, 6.67 per cent is half, and 200 per cent is the figure itself, not a share. "
 "Check: 2019 with 200 out of a total of 1500 is 13.33 per cent of the whole.",
 "মুঠৰ ভাগ হ'ল বছৰটো পাঁচ বছৰৰ মুঠেৰে হৰণ কৰি পোৱা ফল: 200/1500 x 100 = 13.33 শতাংশ। 26.66 শতাংশ ইয়াৰ দুগুণ, "
 "যি 400/1500 ৰ পৰা ওলায়, 6.67 শতাংশ আধা, আৰু 200 শতাংশ সংখ্যাটো নিজেই, ভাগ নহয়। পৰীক্ষা: মুঠ 1500 ৰ ভিতৰত "
 "2019 ৰ 200 হ'ল গোটেইখিনিৰ 13.33 শতাংশ।")

R[8] = (
 "The five years add to 400 + 450 + 500 + 550 + 600 = 2500 students. 2900 counts a sixth figure, 1900 drops the largest "
 "year, and 500 is the middle year, which happens to equal the average but is not the total. "
 "Check: the five yearly student counts add up to 2500.",
 "পাঁচ বছৰ যোগ হৈ 400 + 450 + 500 + 550 + 600 = 2500 ছাত্ৰ হয়। 2900 এ ষষ্ঠ সংখ্যা গণে, 1900 এ সৰ্বোচ্চ বছৰ বাদ "
 "পৰে, আৰু 500 মধ্যৱৰ্তী বছৰ, যি গড়ৰ সমান হ'লেও মুঠ নহয়। পৰীক্ষা: পাঁচ বছৰৰ ছাত্ৰসংখ্যাৰ যোগফল 2500।")

R[9] = (
 "Dividing the total by five gives the average: 2500/5 = 500 students. 2500 is the total, and 510 and 490 are that "
 "average shifted by ten, which is what a single year misread by 50 produces. "
 "Check: 2500 students over five years average 500 a year.",
 "মুঠক পাঁচেৰে হৰণ কৰিলে গড় পোৱা যায়: 2500/5 = 500 ছাত্ৰ। 2500 মুঠ, আৰু 510 আৰু 490 সেই গড়ৰ পৰা দহকৈ সৰকা "
 "ফল, যি এটা বছৰ 50 ৰে ভুল পঢ়িলে ওলায়। পৰীক্ষা: পাঁচ বছৰত 2500 ছাত্ৰৰ বছৰি গড় 500।")

R[10] = (
 "The rise from 2018 to 2019 is 50 and the base is 400, so the percentage is 50/400 x 100 = 12.5 per cent. 25 per cent "
 "would need a rise of 100, 6.25 per cent comes from dividing by 800, and 50 per cent treats the rise itself as the "
 "answer. Check: students going from 400 to 450 is a 12.5 per cent rise.",
 "2018 ৰ পৰা 2019 লৈ বৃদ্ধি 50 আৰু ভিত্তি 400, গতিকে শতাংশ 50/400 x 100 = 12.5। 25 শতাংশৰ বাবে 100 ৰ বৃদ্ধি "
 "লাগিলেহেঁতেন, 6.25 শতাংশ 800 ৰে হৰণ কৰিলে ওলায়, আৰু 50 শতাংশই বৃদ্ধিখিনিকেই উত্তৰ বুলি ধৰে। পৰীক্ষা: 400 ৰ পৰা "
 "450 লৈ ছাত্ৰ 12.5 শতাংশ বৃদ্ধি।")

R[11] = (
 "The ratio keeps the order of the years asked, 2018 then 2020: 400:500. 500:400 reverses it, 400:450 compares 2018 "
 "with 2019, and 450:500 compares 2019 with 2020. "
 "Check: the student numbers of 2018 and 2020 are in the ratio 400:500.",
 "অনুপাতে সোধা বছৰৰ ক্ৰম ৰখা হয়, 2018 তাৰ পিছত 2020: 400:500। 500:400 ইয়াক ওলোটায়, 400:450 এ 2018 ক 2019 ৰ "
 "সৈতে আৰু 450:500 এ 2019 ক 2020 ৰ সৈতে তুলনা কৰে। পৰীক্ষা: 2018 আৰু 2020 ৰ ছাত্ৰসংখ্যাৰ অনুপাত 400:500।")

R[12] = (
 "The highest count is 600 in 2022 and the lowest 400 in 2018, so the difference is 200 students. 600 and 400 are the "
 "end values, and 1000 is their sum, not their gap. "
 "Check: the range of the five yearly student counts is 200.",
 "সৰ্বোচ্চ 2022 ৰ 600 আৰু সৰ্বনিম্ন 2018 ৰ 400, গতিকে পাৰ্থক্য 200 ছাত্ৰ। 600 আৰু 400 মূৰৰ মান, আৰু 1000 সিহঁতৰ "
 "যোগফল, ব্যৱধান নহয়। পৰীক্ষা: পাঁচ বছৰৰ ছাত্ৰসংখ্যাৰ পৰিসৰ 200।")

R[13] = (
 "2018 carries 400 out of 2500, so its share is 400/2500 x 100 = 16 per cent. 32 per cent doubles it, 8 per cent "
 "halves it, and 400 per cent is the count itself rather than its share. "
 "Check: 2018 contributes 16 per cent of the five-year student total.",
 "2018 ত 2500 ৰ ভিতৰত 400, গতিকে ইয়াৰ ভাগ 400/2500 x 100 = 16 শতাংশ। 32 শতাংশ ইয়াৰ দুগুণ, 8 শতাংশ আধা, আৰু "
 "400 শতাংশ সংখ্যাটো নিজেই, ভাগ নহয়। পৰীক্ষা: পাঁচ বছৰৰ মুঠ ছাত্ৰৰ 16 শতাংশ 2018 ৰ।")

R[14] = (
 "The five production figures add to 120 + 150 + 180 + 210 + 240 = 900 units. 1020 adds an extra year, 660 leaves out "
 "the last two, and 180 is the middle year and also the average, not the total. "
 "Check: the five yearly production figures total 900 units.",
 "পাঁচ বছৰৰ উৎপাদন যোগ হৈ 120 + 150 + 180 + 210 + 240 = 900 একক হয়। 1020 এ অতিৰিক্ত বছৰ যোগ কৰে, 660 এ শেষ "
 "দুবছৰ বাদ দিয়ে, আৰু 180 মধ্যৱৰ্তী বছৰ তথা গড়, মুঠ নহয়। পৰীক্ষা: পাঁচ বছৰৰ উৎপাদনৰ যোগফল 900 একক।")

R[15] = (
 "The average is 900/5 = 180 units a year. 900 is the total, and 190 and 170 sit ten either side of the true average, "
 "the values a single year misread by 50 would give. "
 "Check: 900 units over five years average 180 a year.",
 "গড় 900/5 = 180 একক প্ৰতি বছৰ। 900 মুঠ, আৰু 190 আৰু 170 প্ৰকৃত গড়ৰ দুয়োকাষে দহকৈ, এটা বছৰ 50 ৰে ভুল পঢ়িলে "
 "যি মান ওলায়। পৰীক্ষা: পাঁচ বছৰত 900 এককৰ বছৰি গড় 180।")

R[16] = (
 "Production rose by 30 units on a base of 120, so the percentage is 30/120 x 100 = 25 per cent. 50 per cent would "
 "need a rise of 60, 12.5 per cent comes from dividing by 240, and 30 per cent confuses the absolute rise with the "
 "percentage. Check: production rising from 120 to 150 is a 25 per cent increase.",
 "উৎপাদন 120 ৰ ভিত্তিত 30 একক বৃদ্ধি হ'ল, গতিকে শতাংশ 30/120 x 100 = 25। 50 শতাংশৰ বাবে 60 ৰ বৃদ্ধি লাগিলেহেঁতেন, "
 "12.5 শতাংশ 240 ৰে হৰণ কৰিলে ওলায়, আৰু 30 শতাংশই পূৰ্ণ বৃদ্ধিকেই শতাংশ বুলি ভুল কৰে। পৰীক্ষা: 120 ৰ পৰা 150 লৈ "
 "উৎপাদন 25 শতাংশ বৃদ্ধি।")

R[17] = (
 "2017 and 2019 are compared in that order, so the ratio is 120:180. 180:120 reverses it, 120:150 compares 2017 with "
 "2018, and 150:180 compares 2018 with 2019. "
 "Check: the production of 2017 and 2019 stands in the ratio 120:180.",
 "2017 আৰু 2019 এই ক্ৰমত তুলনা কৰা হৈছে, গতিকে অনুপাত 120:180। 180:120 ইয়াক ওলোটায়, 120:150 এ 2017 ক 2018 ৰ "
 "সৈতে আৰু 150:180 এ 2018 ক 2019 ৰ সৈতে তুলনা কৰে। পৰীক্ষা: 2017 আৰু 2019 ৰ উৎপাদনৰ অনুপাত 120:180।")

R[18] = (
 "The best year is 2021 with 240 and the worst 2017 with 120, so the difference is 120 units. 240 and 120 are the two "
 "end values, 360 is their sum, and 130 is no difference in the table. "
 "Check: the gap between the highest and lowest production years is 120 units.",
 "শ্ৰেষ্ঠ বছৰ 2021 ৰ 240 আৰু নিকৃষ্ট 2017 ৰ 120, গতিকে পাৰ্থক্য 120 একক। 240 আৰু 120 দুয়ো মূৰৰ মান, 360 সিহঁতৰ "
 "যোগফল, আৰু 130 তালিকাৰ কোনো পাৰ্থক্য নহয়। পৰীক্ষা: সৰ্বোচ্চ আৰু সৰ্বনিম্ন উৎপাদন বছৰৰ ব্যৱধান 120 একক।")

R[19] = (
 "2017 holds 120 of the 900 total, so 120/900 x 100 = 13.33 per cent. 26.66 per cent is double, what 240/900 would "
 "give, 6.67 per cent is half, and 120 per cent is the count itself. "
 "Check: 2017 accounts for 13.33 per cent of the five-year production.",
 "2017 ত মুঠ 900 ৰ 120 আছে, গতিকে 120/900 x 100 = 13.33 শতাংশ। 26.66 শতাংশ দুগুণ, যি 240/900 ৰ পৰা ওলায়, 6.67 "
 "শতাংশ আধা, আৰু 120 শতাংশ সংখ্যাটো নিজেই। পৰীক্ষা: পাঁচ বছৰৰ উৎপাদনৰ 13.33 শতাংশ 2017 ৰ।")

R[20] = (
 "The rainfall figures add to 80 + 100 + 120 + 90 + 110 = 500 mm. 580 adds an extra year, 390 leaves out the last two, "
 "and 100 is the average, not the total. "
 "Check: the five yearly rainfall figures total 500 mm.",
 "বৰষুণৰ সংখ্যা যোগ হৈ 80 + 100 + 120 + 90 + 110 = 500 মি.মি. হয়। 580 এ অতিৰিক্ত বছৰ যোগ কৰে, 390 এ শেষ দুবছৰ "
 "বাদ দিয়ে, আৰু 100 গড়, মুঠ নহয়। পৰীক্ষা: পাঁচ বছৰৰ বৰষুণৰ যোগফল 500 মি.মি.।")

R[21] = (
 "The average is 500/5 = 100 mm a year. 500 is the total, and 110 and 90 are ten either side of the true average, the "
 "values a single year misread by 50 would give. "
 "Check: 500 mm of rain over five years averages 100 mm a year.",
 "গড় 500/5 = 100 মি.মি. প্ৰতি বছৰ। 500 মুঠ, আৰু 110 আৰু 90 প্ৰকৃত গড়ৰ দুয়োকাষে দহকৈ, এটা বছৰ 50 ৰে ভুল পঢ়িলে "
 "যি মান ওলায়। পৰীক্ষা: পাঁচ বছৰত 500 মি.মি. বৰষুণৰ বছৰি গড় 100 মি.মি.।")

R[22] = (
 "Rain rose by 20 mm on a base of 80 mm, so 20/80 x 100 = 25 per cent. 50 per cent would need a rise of 40, 12.5 per "
 "cent comes from dividing by 160, and 20 per cent simply repeats the rise. "
 "Check: rainfall going from 80 mm to 100 mm is a 25 per cent increase.",
 "বৰষুণ 80 মি.মি. ভিত্তিত 20 মি.মি. বৃদ্ধি হ'ল, গতিকে 20/80 x 100 = 25 শতাংশ। 50 শতাংশৰ বাবে 40 ৰ বৃদ্ধি "
 "লাগিলেহেঁতেন, 12.5 শতাংশ 160 ৰে হৰণ কৰিলে ওলায়, আৰু 20 শতাংশই কেৱল বৃদ্ধিখিনি পুনৰায় কয়। পৰীক্ষা: 80 ৰ পৰা 100 "
 "মি.মি.লৈ বৰষুণ 25 শতাংশ বৃদ্ধি।")

R[23] = (
 "The ratio follows the order asked, 2016 then 2018: 80:120. 120:80 reverses it, 80:100 compares 2016 with 2017, and "
 "100:120 compares 2017 with 2018. "
 "Check: the rainfall of 2016 and 2018 is in the ratio 80:120.",
 "অনুপাতে সোধা ক্ৰম ৰখা হয়, 2016 তাৰ পিছত 2018: 80:120। 120:80 ইয়াক ওলোটায়, 80:100 এ 2016 ক 2017 ৰ সৈতে আৰু "
 "100:120 এ 2017 ক 2018 ৰ সৈতে তুলনা কৰে। পৰীক্ষা: 2016 আৰু 2018 ৰ বৰষুণৰ অনুপাত 80:120।")

R[24] = (
 "The wettest year is 2018 with 120 mm and the driest 2016 with 80 mm, so the difference is 40 mm. 120 and 80 are the "
 "end values, and 200 is their sum. "
 "Check: the difference between the wettest and driest years is 40 mm.",
 "সৰ্বাধিক বৰষুণৰ বছৰ 2018 ৰ 120 মি.মি. আৰু সৰ্বনিম্ন 2016 ৰ 80 মি.মি., গতিকে পাৰ্থক্য 40 মি.মি.। 120 আৰু 80 "
 "মূৰৰ মান, আৰু 200 সিহঁতৰ যোগফল। পৰীক্ষা: সৰ্বাধিক আৰু সৰ্বনিম্ন বৰষুণৰ বছৰৰ পাৰ্থক্য 40 মি.মি.।")

R[25] = (
 "2016 recorded 80 of the 500 mm total, so its share is 80/500 x 100 = 16 per cent. 32 per cent is double, 8 per cent "
 "is half, and 80 per cent is the reading itself, not its share. "
 "Check: 2016 supplied 16 per cent of the five-year rainfall total.",
 "2016 ত মুঠ 500 মি.মি. ৰ 80 আছিল, গতিকে ইয়াৰ ভাগ 80/500 x 100 = 16 শতাংশ। 32 শতাংশ দুগুণ, 8 শতাংশ আধা, আৰু "
 "80 শতাংশ পঠনটো নিজেই, ভাগ নহয়। পৰীক্ষা: পাঁচ বছৰৰ মুঠ বৰষুণৰ 16 শতাংশ 2016 ৰ।")

R[26] = (
 "The books sold add to 300 + 360 + 420 + 480 + 540 = 2100. 2400 adds an extra year, 1560 leaves out the last two, "
 "and 420 is the average, not the total. "
 "Check: the five yearly sales of books add up to 2100 copies.",
 "বিক্ৰী হোৱা কিতাপ যোগ হৈ 300 + 360 + 420 + 480 + 540 = 2100 হয়। 2400 এ অতিৰিক্ত বছৰ যোগ কৰে, 1560 এ শেষ দুবছৰ "
 "বাদ দিয়ে, আৰু 420 গড়, মুঠ নহয়। পৰীক্ষা: পাঁচ বছৰত বিক্ৰী হোৱা কিতাপৰ যোগফল 2100 খন।")

R[27] = (
 "The average is 2100/5 = 420 books a year. 2100 is the total, and 430 and 410 lie ten either side of the average, the "
 "values a single year misread by 50 would give. "
 "Check: 2100 books over five years average 420 a year.",
 "গড় 2100/5 = 420 খন কিতাপ প্ৰতি বছৰ। 2100 মুঠ, আৰু 430 আৰু 410 গড়ৰ দুয়োকাষে দহকৈ, এটা বছৰ 50 ৰে ভুল পঢ়িলে "
 "যি মান ওলায়। পৰীক্ষা: পাঁচ বছৰত 2100 কিতাপৰ বছৰি গড় 420।")

R[28] = (
 "Sales rose by 60 copies on a base of 300, so 60/300 x 100 = 20 per cent. 40 per cent would need a rise of 120, 10 "
 "per cent comes from dividing by 600, and 60 per cent repeats the absolute rise. "
 "Check: book sales rising from 300 to 360 is a 20 per cent increase.",
 "বিক্ৰী 300 ৰ ভিত্তিত 60 খন বৃদ্ধি হ'ল, গতিকে 60/300 x 100 = 20 শতাংশ। 40 শতাংশৰ বাবে 120 ৰ বৃদ্ধি লাগিলেহেঁতেন, "
 "10 শতাংশ 600 ৰে হৰণ কৰিলে ওলায়, আৰু 60 শতাংশই পূৰ্ণ বৃদ্ধি পুনৰায় কয়। পৰীক্ষা: 300 ৰ পৰা 360 লৈ কিতাপ বিক্ৰী "
 "20 শতাংশ বৃদ্ধি।")

R[29] = (
 "The ratio is taken in the order asked, 2015 then 2017: 300:420. 420:300 reverses it, 300:360 compares 2015 with "
 "2016, and 360:420 compares 2016 with 2017. "
 "Check: book sales in 2015 and 2017 stand in the ratio 300:420.",
 "অনুপাত সোধা ক্ৰমত লোৱা হয়, 2015 তাৰ পিছত 2017: 300:420। 420:300 ইয়াক ওলোটায়, 300:360 এ 2015 ক 2016 ৰ সৈতে "
 "আৰু 360:420 এ 2016 ক 2017 ৰ সৈতে তুলনা কৰে। পৰীক্ষা: 2015 আৰু 2017 ৰ কিতাপ বিক্ৰীৰ অনুপাত 300:420।")

R[30] = (
 "The highest sale is 540 in 2019 and the lowest 300 in 2015, so the difference is 240 books. 540 and 300 are the end "
 "values, and 840 is their sum. "
 "Check: the spread between the best and worst years for book sales is 240 copies.",
 "সৰ্বোচ্চ বিক্ৰী 2019 ৰ 540 আৰু সৰ্বনিম্ন 2015 ৰ 300, গতিকে পাৰ্থক্য 240 খন কিতাপ। 540 আৰু 300 মূৰৰ মান, আৰু "
 "840 সিহঁতৰ যোগফল। পৰীক্ষা: কিতাপ বিক্ৰীৰ শ্ৰেষ্ঠ আৰু নিকৃষ্ট বছৰৰ ব্যৱধান 240 খন।")

T[12] = ("গতিকে পাঁচ বছৰৰ প্ৰতিটো সংখ্যা একেৰে একে যোগ কৰাটোৱেই ইয়াত একমাত্ৰ শুদ্ধ পদ্ধতি।")
T[15] = ("মুঠ 900 ক বছৰৰ সংখ্যা পাঁচেৰে হৰণ কৰিলে বছৰি একেই 180 একক ওলায়, যি তালিকাৰ মাজৰ বছৰটোৰ সমান।")
T[27] = ("মুঠ 2100 ক পাঁচেৰে হৰণ কৰিলে বছৰি 420 ওলায়, যি তালিকাৰ মাজৰ বছৰটোৰো সমান।")
T[30] = ("তালিকাখনত 2015 ৰ পৰা 2019 লৈ প্ৰতি বছৰে 60 খনকৈ বাঢ়িছে, গতিকে ব্যৱধানটো চাৰি বছৰৰ চাৰিগুণ হয়।")
