"""Data interpretation, batch 1381, rows 63-93."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[85] = ("Shop C sold 80, 120 and 160 units in three months; shop D sold 100, 110 and 150. Which shop sold more and "
 "by how much?",
 "দোকান C য়ে তিনিমাহত 80, 120 আৰু 160 একক বিক্ৰী কৰিলে; দোকান D য়ে 100, 110 আৰু 150। কোনে বেছি বিক্ৰী কৰিলে আৰু "
 "কিমান বেছি?",
 [("Both equal", "দুয়ো সমান"), ("Shop C by 10", "দোকান C য়ে 10 ৰে"), ("Shop D by 10", "দোকান D য়ে 10 ৰে"), ("Shop D by 20", "দোকান D য়ে 20 ৰে")], 0)

R[63] = (
 "A percentage decrease uses the original value as the base, so the fall of 100 is measured against 500: 100/500 x 100 "
 "= 20 per cent. 40 per cent would need a fall of 200, 10 per cent a fall of 50, and 100 per cent would mean the value "
 "dropped to nothing. Check: a fall from 500 to 400 is a 20 per cent decrease.",
 "শতাংশ হ্ৰাসত মূল মানেই ভিত্তি, গতিকে 100 ৰ পতন 500 ৰ তুলনাত মপা হয়: 100/500 x 100 = 20 শতাংশ। 40 শতাংশৰ বাবে 200 "
 "ৰ পতন লাগিলেহেঁতেন, 10 শতাংশৰ বাবে 50, আৰু 100 শতাংশই মান শূন্যলৈ নামা বুজায়। পৰীক্ষা: 500 ৰ পৰা 400 লৈ পতন 20 "
 "শতাংশ হ্ৰাস।")

R[64] = (
 "The value fell by 200 on a base of 800, so 200/800 x 100 = 25 per cent. 50 per cent would need a fall of 400, 12.5 "
 "per cent a fall of 100, and 200 per cent is impossible as a decrease. "
 "Check: 800 dropping to 600 is a 25 per cent decrease.",
 "মান 800 ৰ ভিত্তিত 200 পৰিল, গতিকে 200/800 x 100 = 25 শতাংশ। 50 শতাংশৰ বাবে 400 ৰ পতন লাগিলেহেঁতেন, 12.5 শতাংশৰ "
 "বাবে 100 ৰ, আৰু 200 শতাংশ হ্ৰাস হিচাপে অসম্ভৱ। পৰীক্ষা: 800 ৰ পৰা 600 লৈ 25 শতাংশ হ্ৰাস।")

R[65] = (
 "The fall is 1200 - 900 = 300 on a base of 1200, so 300/1200 x 100 = 25 per cent. 50 per cent would need a fall of "
 "600, 12.5 per cent a fall of 150, and 300 per cent repeats the absolute fall. "
 "Check: a value falling from 1200 to 900 is down by 25 per cent.",
 "পতন 1200 - 900 = 300, ভিত্তি 1200, গতিকে 300/1200 x 100 = 25 শতাংশ। 50 শতাংশৰ বাবে 600 ৰ পতন লাগিলেহেঁতেন, 12.5 "
 "শতাংশৰ বাবে 150 ৰ, আৰু 300 শতাংশই পূৰ্ণ পতন পুনৰায় কয়। পৰীক্ষা: 1200 ৰ পৰা 900 লৈ যোৱা মান 25 শতাংশ হ্ৰাস।")

R[66] = (
 "The four years add to 50 + 60 + 70 + 80 = 260. 280 counts an extra year, 240 drops the largest, and 130 is the first "
 "two years only. Check: the four yearly values total 260.",
 "চাৰিবছৰ যোগ হৈ 50 + 60 + 70 + 80 = 260 হয়। 280 এ অতিৰিক্ত বছৰ গণে, 240 এ সৰ্বোচ্চ বাদ দিয়ে, আৰু 130 কেৱল প্ৰথম "
 "দুবছৰ। পৰীক্ষা: চাৰিবছৰৰ মানৰ যোগফল 260।")

R[67] = (
 "The average of the four years is 260/4 = 65. 260 is the total, 130 is half of the total, and 86.67 comes from "
 "dividing 260 by three instead of four. Check: four yearly values adding to 260 average 65 a year.",
 "চাৰিবছৰৰ গড় 260/4 = 65। 260 মুঠ, 130 মুঠৰ আধা, আৰু 86.67 ওলায় 260 ক চাৰিৰ পৰিৱৰ্তে তিনিয়ে হৰণ কৰিলে। পৰীক্ষা: "
 "260 ৰ যোগফল থকা চাৰিবছৰৰ বছৰি গড় 65।")

R[68] = (
 "The four figures add to 90 + 120 + 150 + 180 = 540. 560 adds an extra year, 520 drops one figure, and 270 is the "
 "first two years. Check: the four yearly values in this table total 540.",
 "চাৰিটা সংখ্যা যোগ হৈ 90 + 120 + 150 + 180 = 540 হয়। 560 এ অতিৰিক্ত বছৰ যোগ কৰে, 520 এ এটা সংখ্যা বাদ দিয়ে, আৰু "
 "270 প্ৰথম দুবছৰ। পৰীক্ষা: এই তালিকাৰ চাৰিবছৰৰ মানৰ যোগফল 540।")

R[69] = (
 "The average is 540/4 = 135. 540 is the total, 270 is half of it, and 180 is the last year of the table. "
 "Check: a four-year total of 540 gives an average of 135.",
 "গড় 540/4 = 135। 540 মুঠ, 270 তাৰ আধা, আৰু 180 তালিকাৰ শেষ বছৰ। পৰীক্ষা: চাৰিবছৰৰ মুঠ 540 ৰ পৰা গড় 135 ওলায়।")

R[70] = (
 "The rise is 100 on a base of 200, so 100/200 x 100 = 50 per cent. 25 per cent would need a rise of 50, 100 per cent "
 "would need the sales to double, and 33.33 per cent comes from dividing by 300, the new figure. "
 "Check: sales moving from 200 to 300 units are up by 50 per cent.",
 "বৃদ্ধি 100, ভিত্তি 200, গতিকে 100/200 x 100 = 50 শতাংশ। 25 শতাংশৰ বাবে 50 ৰ বৃদ্ধি লাগিলেহেঁতেন, 100 শতাংশত বিক্ৰী "
 "দুগুণ হ'ব লাগিলেহেঁতেন, আৰু 33.33 শতাংশ ওলায় নতুন সংখ্যা 300 ৰে হৰণ কৰিলে। পৰীক্ষা: 200 ৰ পৰা 300 এককলৈ বিক্ৰী "
 "50 শতাংশ বৃদ্ধি।")

R[71] = (
 "The increase is 100 on a base of 150, so 100/150 x 100 = 66.67 per cent. 33.33 per cent divides by the new figure "
 "250, 40 per cent would need a rise of 60, and 100 per cent would mean the sales doubled. "
 "Check: sales rising from 150 to 250 units are up by 66.67 per cent.",
 "বৃদ্ধি 100, ভিত্তি 150, গতিকে 100/150 x 100 = 66.67 শতাংশ। 33.33 শতাংশে নতুন সংখ্যা 250 ৰে হৰণ কৰে, 40 শতাংশৰ বাবে "
 "60 ৰ বৃদ্ধি লাগিলেহেঁতেন, আৰু 100 শতাংশই বিক্ৰী দুগুণ হোৱা বুজায়। পৰীক্ষা: 150 ৰ পৰা 250 এককলৈ বিক্ৰী 66.67 "
 "শতাংশ বৃদ্ধি।")

R[72] = (
 "A rise of 100 on a base of 400 is 100/400 x 100 = 25 per cent. 50 per cent would need a rise of 200, 12.5 per cent "
 "comes from dividing by 800, and 20 per cent is what dividing by the new value 500 gives. "
 "Check: sales going from 400 to 500 units are up by 25 per cent.",
 "400 ৰ ভিত্তিত 100 ৰ বৃদ্ধি 100/400 x 100 = 25 শতাংশ। 50 শতাংশৰ বাবে 200 ৰ বৃদ্ধি লাগিলেহেঁতেন, 12.5 শতাংশ 800 ৰে "
 "হৰণ কৰিলে ওলায়, আৰু 20 শতাংশ ওলায় নতুন মান 500 ৰে হৰণ কৰিলে। পৰীক্ষা: 400 ৰ পৰা 500 এককলৈ বিক্ৰী 25 শতাংশ বৃদ্ধি।")

R[73] = (
 "Rice production adds to 150 + 200 + 250 + 300 + 350 = 1250 tonnes. 1300 counts an extra year, 1200 drops the "
 "smallest, and 250 is the average, not the total. Check: the five yearly rice figures total 1250 tonnes.",
 "ধানৰ উৎপাদন যোগ হৈ 150 + 200 + 250 + 300 + 350 = 1250 টন হয়। 1300 এ অতিৰিক্ত বছৰ গণে, 1200 এ সৰ্বনিম্ন বাদ "
 "দিয়ে, আৰু 250 গড়, মুঠ নহয়। পৰীক্ষা: পাঁচ বছৰৰ ধানৰ যোগফল 1250 টন।")

R[74] = (
 "The average is 1250/5 = 250 tonnes. 1250 is the total, and 260 and 240 lie ten either side of the true average, the "
 "values a single year misread by 50 would give. Check: 1250 tonnes over five years averages 250 tonnes a year.",
 "গড় 1250/5 = 250 টন। 1250 মুঠ, আৰু 260 তথা 240 প্ৰকৃত গড়ৰ দুয়োকাষে দহকৈ, এটা বছৰ 50 ৰে ভুল পঢ়িলে যি মান ওলায়। "
 "পৰীক্ষা: পাঁচ বছৰত 1250 টনৰ বছৰি গড় 250 টন।")

R[75] = (
 "Production rose from 150 to 350, a rise of 200 on a base of 150, so 200/150 x 100 = 133.33 per cent. 66.67 per cent "
 "divides by the new value 350, 200 per cent repeats the rise, and 266.66 per cent doubles that. "
 "Check: rice output growing from 150 to 350 tonnes is up by 133.33 per cent.",
 "উৎপাদন 150 ৰ পৰা 350 লৈ বাঢ়িল, বৃদ্ধি 200 ভিত্তি 150 ত, গতিকে 200/150 x 100 = 133.33 শতাংশ। 66.67 শতাংশে নতুন "
 "মান 350 ৰে হৰণ কৰে, 200 শতাংশই বৃদ্ধিখিনি পুনৰায় কয়, আৰু 266.66 শতাংশ তাৰ দুগুণ। পৰীক্ষা: ধানৰ উৎপাদন 150 ৰ পৰা "
 "350 টনলৈ 133.33 শতাংশ বৃদ্ধি।")

R[76] = (
 "The registered vehicles add to 60 + 75 + 90 + 105 + 120 = 450. 500 counts an extra year, 400 drops the largest, and "
 "90 is the middle year and the average, not the total. "
 "Check: the five yearly vehicle counts total 450.",
 "পঞ্জীয়ন হোৱা বাহন যোগ হৈ 60 + 75 + 90 + 105 + 120 = 450 হয়। 500 এ অতিৰিক্ত বছৰ গণে, 400 এ সৰ্বোচ্চ বাদ দিয়ে, "
 "আৰু 90 মধ্যৱৰ্তী বছৰ তথা গড়, মুঠ নহয়। পৰীক্ষা: পাঁচ বছৰৰ বাহনৰ যোগফল 450।")

R[77] = (
 "The average is 450/5 = 90 vehicles a year. 450 is the total, and 100 and 80 lie ten either side of the average, the "
 "values a single year misread by 50 would give. Check: 450 vehicles over five years average 90 a year.",
 "গড় 450/5 = 90 বাহন প্ৰতি বছৰ। 450 মুঠ, আৰু 100 তথা 80 গড়ৰ দুয়োকাষে দহকৈ, এটা বছৰ 50 ৰে ভুল পঢ়িলে যি মান "
 "ওলায়। পৰীক্ষা: পাঁচ বছৰত 450 বাহনৰ বছৰি গড় 90।")

R[78] = (
 "Registrations rose from 60 to 120, a rise of 60 on a base of 60, so 60/60 x 100 = 100 per cent, that is the number "
 "doubled. 200 per cent would need a rise of 120, 50 per cent a rise of 30, and 60 per cent repeats the rise. "
 "Check: vehicle registrations going from 60 to 120 have doubled.",
 "পঞ্জীয়ন 60 ৰ পৰা 120 লৈ বাঢ়িল, বৃদ্ধি 60 ভিত্তি 60 ত, গতিকে 60/60 x 100 = 100 শতাংশ, অৰ্থাৎ সংখ্যা দুগুণ হ'ল। "
 "200 শতাংশৰ বাবে 120 ৰ বৃদ্ধি লাগিলেহেঁতেন, 50 শতাংশৰ বাবে 30 ৰ, আৰু 60 শতাংশই বৃদ্ধিখিনি পুনৰায় কয়। পৰীক্ষা: "
 "বাহন পঞ্জীয়ন 60 ৰ পৰা 120 লৈ দুগুণ হ'ল।")

R[79] = (
 "Rent and Transport together are 25 + 15 = 40 per cent, and 40/100 x 360 = 144°. 108° is the Food sector alone, 126° "
 "would be 35 per cent, and 150° would be 41.67 per cent. "
 "Check: the Rent and Transport sectors combined take 144° of the pie chart.",
 "ভাড়া আৰু পৰিবহণ লগে 25 + 15 = 40 শতাংশ, আৰু 40/100 x 360 = 144°। 108° কেৱল খাদ্য খণ্ড, 126° হ'লে 35 শতাংশ, আৰু "
 "150° হ'লে 41.67 শতাংশ। পৰীক্ষা: ভাড়া আৰু পৰিবহণ খণ্ড লগে পাই চাৰ্টৰ 144° লয়।")

R[80] = (
 "Education is 20 per cent of ₹50,000, so 0.20 x 50000 = ₹10,000. ₹12,500 is the 25 per cent Rent share, ₹15,000 is "
 "the 30 per cent Food share, and ₹7,500 is the 15 per cent Transport share. "
 "Check: the Education sector of a ₹50,000 budget is ₹10,000.",
 "শিক্ষা ₹50,000 ৰ 20 শতাংশ, গতিকে 0.20 x 50000 = ₹10,000। ₹12,500 25 শতাংশ ভাড়াৰ ভাগ, ₹15,000 30 শতাংশ খাদ্যৰ "
 "ভাগ, আৰু ₹7,500 15 শতাংশ পৰিবহণৰ ভাগ। পৰীক্ষা: ₹50,000 বাজেটৰ শিক্ষা খণ্ড ₹10,000।")

R[81] = (
 "A 72° sector is 72/360 = 1/5, that is 20 per cent of the budget, and Education is the only sector at 20 per cent. "
 "Food is 30 per cent or 108°, Rent 25 per cent or 90°, and Transport 15 per cent or 54°. "
 "Check: the 72° sector in this budget belongs to Education.",
 "72° খণ্ড 72/360 = 1/5, অৰ্থাৎ বাজেটৰ 20 শতাংশ, আৰু একমাত্ৰ শিক্ষাই 20 শতাংশ। খাদ্য 30 শতাংশ বা 108°, ভাড়া 25 "
 "শতাংশ বা 90°, আৰু পৰিবহণ 15 শতাংশ বা 54°। পৰীক্ষা: এই বাজেটত 72° খণ্ড শিক্ষাৰ।")

R[82] = (
 "Food is 30 per cent, that is 108°, and Savings is 10 per cent, that is 36°, so the gap between the two angles is "
 "108 - 36 = 72°. 36° is the Savings angle alone, 54° is the Transport angle, and 90° is the Rent angle. "
 "Check: the central angles of Food and Savings differ by 72°.",
 "খাদ্য 30 শতাংশ, অৰ্থাৎ 108°, আৰু সঞ্চয় 10 শতাংশ, অৰ্থাৎ 36°, গতিকে দুয়ো কোণৰ ব্যৱধান 108 - 36 = 72°। 36° কেৱল "
 "সঞ্চয়ৰ কোণ, 54° পৰিবহণৰ, আৰু 90° ভাড়াৰ। পৰীক্ষা: খাদ্য আৰু সঞ্চয়ৰ কেন্দ্ৰীয় কোণৰ পাৰ্থক্য 72°।")

R[83] = (
 "Shop C's three monthly figures are 80, 120 and 160, so 80 + 120 + 160 = 360 units. 340 and 380 are that total "
 "shifted by twenty, the result of misreading one month, and 180 is the middle month. "
 "Check: shop C sold 360 units over the three months.",
 "দোকান C ৰ তিনিমাহৰ সংখ্যা 80, 120 আৰু 160, গতিকে 80 + 120 + 160 = 360 একক। 340 আৰু 380 সেই মুঠৰ পৰা বিশকৈ "
 "সৰকা, এটা মাহ ভুল পঢ়াৰ ফল, আৰু 180 মধ্যৱৰ্তী মাহ। পৰীক্ষা: দোকান C য়ে তিনিমাহত 360 একক বিক্ৰী কৰিলে।")

R[84] = (
 "Shop D's figures are 100, 110 and 150, which add to 360 units. 380 and 340 are that total shifted by twenty, and "
 "180 is the last month alone. The two shops happen to tie, which is why the next question asks about the comparison. "
 "Check: shop D sold 360 units over the three months.",
 "দোকান D ৰ সংখ্যা 100, 110 আৰু 150, যাৰ যোগফল 360 একক। 380 আৰু 340 সেই মুঠৰ পৰা বিশকৈ সৰকা, আৰু 180 কেৱল শেষ "
 "মাহ। দুয়ো দোকানৰ মুঠ একেই, সেয়ে পৰৱৰ্তী প্ৰশ্নই তুলনাৰ কথা সোধে। পৰীক্ষা: দোকান D য়ে তিনিমাহত 360 একক বিক্ৰী "
 "কৰিলে।")

R[85] = (
 "Shop C totals 360 and shop D also totals 360, so neither is ahead: the two are equal. The month-by-month picture "
 "differs, with shop D leading in the first two months, but the question asks about the total over the three months. "
 "Check: shop C and shop D both sold 360 units, so their totals are equal.",
 "দোকান C ৰ মুঠ 360 আৰু দোকান D ৰো 360, গতিকে কোনেও আগত নহয়: দুয়ো সমান। মাহে মাহে চিত্ৰ বেলেগ, প্ৰথম দুটা মাহত "
 "দোকান D আগত, কিন্তু প্ৰশ্নই তিনিমাহৰ মুঠ সোধে। পৰীক্ষা: দোকান C আৰু D দুয়োৱে 360 একক বিক্ৰী কৰিলে, গতিকে মুঠ "
 "সমান।")

R[86] = (
 "Shop C sold 80 + 120 + 160 = 360 units in three months, so the monthly average is 360/3 = 120 units. 360 is the "
 "total, 180 is the average of the first and last months, and 90 is half of that. "
 "Check: shop C's average monthly sale is 120 units.",
 "দোকান C য়ে তিনিমাহত 80 + 120 + 160 = 360 একক বিক্ৰী কৰিলে, গতিকে মাহেকীয়া গড় 360/3 = 120 একক। 360 মুঠ, 180 "
 "প্ৰথম আৰু শেষ মাহৰ গড়, আৰু 90 তাৰ আধা। পৰীক্ষা: দোকান C ৰ মাহেকীয়া গড় বিক্ৰী 120 একক।")

R[87] = (
 "The value went from 300 to 600, a rise of 300 on a base of 300, so 300/300 x 100 = 100 per cent: it doubled. 200 "
 "per cent would need a rise of 600, 50 per cent a rise of 150, and 300 per cent repeats the rise. "
 "Check: 300 rising to 600 is a 100 per cent increase.",
 "মান 300 ৰ পৰা 600 লৈ গ'ল, বৃদ্ধি 300 ভিত্তি 300 ত, গতিকে 300/300 x 100 = 100 শতাংশ: ই দুগুণ হ'ল। 200 শতাংশৰ বাবে "
 "600 ৰ বৃদ্ধি লাগিলেহেঁতেন, 50 শতাংশৰ বাবে 150 ৰ, আৰু 300 শতাংশই বৃদ্ধিখিনি পুনৰায় কয়। পৰীক্ষা: 300 ৰ পৰা 600 লৈ "
 "100 শতাংশ বৃদ্ধি।")

R[88] = (
 "The rise is 1000 - 250 = 750 on a base of 250, so 750/250 x 100 = 300 per cent, that is a fourfold value. 600 per "
 "cent would need a rise of 1500, 150 per cent a rise of 375, and 750 per cent repeats the absolute rise. "
 "Check: a value rising from 250 to 1000 has increased by 300 per cent.",
 "বৃদ্ধি 1000 - 250 = 750, ভিত্তি 250, গতিকে 750/250 x 100 = 300 শতাংশ, অৰ্থাৎ মান চাৰিগুণ হ'ল। 600 শতাংশৰ বাবে "
 "1500 ৰ বৃদ্ধি লাগিলেহেঁতেন, 150 শতাংশৰ বাবে 375 ৰ, আৰু 750 শতাংশই পূৰ্ণ বৃদ্ধি পুনৰায় কয়। পৰীক্ষা: 250 ৰ পৰা 1000 "
 "লৈ যোৱা মান 300 শতাংশ বৃদ্ধি।")

R[89] = (
 "The rise is 20 on a base of 80, so 20/80 x 100 = 25 per cent. 50 per cent would need a rise of 40, 12.5 per cent "
 "comes from dividing by 160, and 20 per cent repeats the rise as a percentage. "
 "Check: a value moving from 80 to 100 is up by 25 per cent.",
 "বৃদ্ধি 20, ভিত্তি 80, গতিকে 20/80 x 100 = 25 শতাংশ। 50 শতাংশৰ বাবে 40 ৰ বৃদ্ধি লাগিলেহেঁতেন, 12.5 শতাংশ 160 ৰে "
 "হৰণ কৰিলে ওলায়, আৰু 20 শতাংশই বৃদ্ধিখিনিকেই শতাংশ বুলি কয়। পৰীক্ষা: 80 ৰ পৰা 100 লৈ যোৱা মান 25 শতাংশ বৃদ্ধি।")

R[90] = (
 "The three years add to 240 + 300 + 360 = 900. 915 miscounts one year by fifteen, 885 misreads one by fifteen in the "
 "other direction, and 300 is the middle year and the average, not the total. "
 "Check: the three yearly values total 900.",
 "তিনিবছৰ যোগ হৈ 240 + 300 + 360 = 900 হয়। 915 এ এটা বছৰ পোন্ধৰেৰে ভুল গণে, 885 এ এটা বছৰ পোন্ধৰেৰে ওলোটা "
 "দিশত ভুল পঢ়ে, আৰু 300 মধ্যৱৰ্তী বছৰ তথা গড়, মুঠ নহয়। পৰীক্ষা: তিনিবছৰৰ মানৰ যোগফল 900।")

R[91] = (
 "The average of the three years is 900/3 = 300. 900 is the total, 450 is half of it, and 360 is the last year of the "
 "table. Check: three yearly values adding to 900 average 300.",
 "তিনিবছৰৰ গড় 900/3 = 300। 900 মুঠ, 450 তাৰ আধা, আৰু 360 তালিকাৰ শেষ বছৰ। পৰীক্ষা: 900 ৰ যোগফল থকা তিনিবছৰৰ গড় "
 "300।")

R[92] = (
 "The figures add to 75 + 90 + 105 = 270. 285 miscounts a year by fifteen, 255 misreads one by fifteen downwards, and "
 "90 is the middle year, not the total. Check: the three yearly values total 270.",
 "সংখ্যা যোগ হৈ 75 + 90 + 105 = 270 হয়। 285 এ এটা বছৰ পোন্ধৰেৰে ভুল গণে, 255 এ এটা বছৰ পোন্ধৰেৰে তললৈ ভুল পঢ়ে, "
 "আৰু 90 মধ্যৱৰ্তী বছৰ, মুঠ নহয়। পৰীক্ষা: তিনিবছৰৰ মানৰ যোগফল 270।")

R[93] = (
 "The three figures are 75, 90 and 105, a series that rises by 15 each year, and they add to 270. The average is the "
 "total divided by three, 270/3 = 90. 270 is the total itself, 135 is half of it, and 105 is the last year alone. "
 "Check: three yearly values adding to 270 average 90.",
 "তিনিটা সংখ্যা 75, 90 আৰু 105, যি প্ৰতি বছৰে 15 কৈ বাঢ়ে, আৰু সিহঁতৰ যোগফল 270। গড় হ'ল মুঠক তিনিয়ে হৰণ কৰা ফল, "
 "270/3 = 90। 270 নিজেই মুঠ, 135 তাৰ আধা, আৰু 105 কেৱল শেষ বছৰ। পৰীক্ষা: 270 ৰ যোগফল থকা তিনিবছৰৰ গড় 90।")

S[81] = ("A pie chart shows a family's monthly budget: Food 30%, Rent 25%, Education 20%, Transport 15%, Savings 10%. "
 "A sector has a central angle of 72°. Which head of expenditure does it represent?",
 "পাই চাৰ্টে এখন পৰিয়ালৰ মাহেকীয়া বাজেট দেখুৱায়: খাদ্য 30%, ভাড়া 25%, শিক্ষা 20%, পৰিবহণ 15%, সঞ্চয় 10%। এটা "
 "খণ্ডৰ কেন্দ্ৰীয় কোণ 72°। ই কোনটো ব্যয় শিৰোনাম বুজায়?",
 [("Food", "খাদ্য"), ("Education", "শিক্ষা"), ("Rent", "ভাড়া"), ("Transport", "পৰিবহণ")], 1)

T[66] = ("প্ৰতিটো বছৰে দহকৈ বাঢ়িছে, গতিকে মুঠটো চাৰি বছৰৰ মাজৰ মান 65 ৰ পৰা সহজে অনুমান কৰিব পাৰি।")
T[67] = ("মুঠ 260 ক বছৰৰ সংখ্যা চাৰিৰে হৰণ কৰিলে 65 ওলায়, যি তালিকাৰ মাজৰ দুবছৰৰ ঠিক মাজত পৰে।")
T[69] = ("মুঠ 540 ক চাৰিৰে হৰণ কৰিলে 135 ওলায়, যি তালিকাৰ 120 আৰু 150 ৰ ঠিক মাজত পৰে।")
T[74] = ("মুঠ 1250 ক পাঁচেৰে হৰণ কৰিলে 250 ওলায়, যি তালিকাৰ মাজৰ বছৰটোৰ সমান।")
T[77] = ("মুঠ 450 ক পাঁচেৰে হৰণ কৰিলে 90 ওলায়, যি তালিকাৰ মাজৰ বছৰটোৰো সমান।")
T[80] = ("প্ৰতি 10000 টকাত শিক্ষাৰ 2000 টকা, গতিকে 50000 ত 10000 টকা হয়।")
T[91] = ("মুঠ 900 ক তিনিয়ে হৰণ কৰিলে 300 ওলায়, যি তালিকাৰ মাজৰ বছৰটোৰ সমান।")
