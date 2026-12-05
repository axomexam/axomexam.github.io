#!/usr/bin/env node
"use strict";

/* ============================================================
   axomexam — tools/dhs-dme-technical.numerical.js

   Question bank for the Numerical Aptitude section of the
   "DHS & DME Technical Grade III" book. build-dhs-dme-technical.js
   reads this through LEGACY_BANKS and files each item into its
   leaf with RULES["numerical-aptitude"].

   Every item carries a bilingual stem, four bilingual options and
   a bilingual explanation that shows the working, because the
   technical cadre is examined on method rather than recall.

   Assamese numerals (0-9) are used inside Assamese text, matching
   the rest of the book.
   ============================================================ */

const Q = [];

function add(id, en, as, opts, correct, expEn, expAs) {
  Q.push({
    id,
    q: { en, as },
    options: opts.map(([oen, oas]) => ({ en: oen, as: oas })),
    correct,
    explanation: { en: expEn, as: expAs },
  });
}

/* ---- number-system ---- */
add("numerical-001",
  "The least number that must be added to 2497 to make it divisible by 5, 6 and 4 is",
  "2497 ৰ লগত যোগ কৰিবলগীয়া আটাইতকৈ সৰু সংখ্যাটো কিমান হ'লে সংখ্যাটো 5, 6 আৰু 4 ৰে বিভাজ্য হ'ব",
  [["43", "43"], ["23", "23"], ["47", "47"], ["53", "53"]], 1,
  "LCM of 5, 6 and 4 is 60. Dividing 2497 by 60 leaves remainder 37, so the next multiple is 2497 + (60 - 37) = 2520, which needs 23 added.",
  "5, 6 আৰু 4 ৰ ল.সা.গু. 60। 2497 ক 60 ৰে ভাগ কৰিলে ভাগশেষ 37 থাকে, সেয়ে পৰৱৰ্তী গুণিতক 2497 + (60 - 37) = 2520, অৰ্থাৎ 23 যোগ কৰিব লাগে।");

add("numerical-002",
  "The largest three-digit number that leaves a remainder of 4 when divided by 9 is",
  "9 ৰে ভাগ কৰিলে ভাগশেষ 4 ৰখা আটাইতকৈ ডাঙৰ তিনি অংকৰ সংখ্যাটো কি",
  [["994", "994"], ["998", "998"], ["985", "985"], ["976", "976"]], 0,
  "999 divided by 9 leaves 0, so 999 - 9 + 4 = 994. Check: 994 = 9 × 110 + 4.",
  "999 ক 9 ৰে ভাগ কৰিলে ভাগশেষ 0, সেয়ে 999 - 9 + 4 = 994। পৰীক্ষা: 994 = 9 × 110 + 4।");

/* ---- simplification-bodmas ---- */
add("numerical-003",
  "The value of 12 ÷ 3 × 2 + 8 - 4 × 3 is",
  "12 ÷ 3 × 2 + 8 - 4 × 3 ৰ মান কিমান",
  [["4", "4"], ["8", "8"], ["12", "12"], ["20", "20"]], 0,
  "Division and multiplication run left to right: 12 ÷ 3 = 4, 4 × 2 = 8. Then 4 × 3 = 12. So 8 + 8 - 12 = 4.",
  "ভাগ আৰু পূৰণ বাওঁফালৰপৰা সোঁফাললৈ: 12 ÷ 3 = 4, 4 × 2 = 8। তাৰ পিছত 4 × 3 = 12। সেয়ে 8 + 8 - 12 = 4।");

add("numerical-004",
  "Simplify: 5 + 3 × (8 - 6) ÷ 2 - 1",
  "সৰল কৰক: 5 + 3 × (8 - 6) ÷ 2 - 1",
  [["7", "7"], ["9", "9"], ["11", "11"], ["13", "13"]], 0,
  "Bracket first: 8 - 6 = 2. Then 3 × 2 ÷ 2 = 3. So 5 + 3 - 1 = 7.",
  "প্ৰথমে বন্ধনী: 8 - 6 = 2। তাৰ পিছত 3 × 2 ÷ 2 = 3। সেয়ে 5 + 3 - 1 = 7।");

/* ---- decimals-fractions ---- */
add("numerical-005",
  "The value of 0.6 × 0.6 + 0.4 × 0.4 - 2 × 0.6 × 0.4 is",
  "0.6 × 0.6 + 0.4 × 0.4 - 2 × 0.6 × 0.4 ৰ মান কিমান",
  [["0.04", "0.04"], ["0.4", "0.4"], ["0.16", "0.16"], ["1", "1"]], 0,
  "The expression is a² + b² - 2ab = (a - b)² with a = 0.6 and b = 0.4. So (0.6 - 0.4)² = 0.2² = 0.04.",
  "ৰাশিটো a² + b² - 2ab = (a - b)², য'ত a = 0.6 আৰু b = 0.4। সেয়ে (0.6 - 0.4)² = 0.2² = 0.04।");

add("numerical-006",
  "Which fraction is the largest: 3/5, 5/8, 7/12, 9/16?",
  "কোনটো ভগ্নাংশ আটাইতকৈ ডাঙৰ: 3/5, 5/8, 7/12, 9/16?",
  [["3/5", "3/5"], ["5/8", "5/8"], ["7/12", "7/12"], ["9/16", "9/16"]], 1,
  "Convert to decimals: 0.600, 0.625, 0.583, 0.5625. The largest is 5/8 = 0.625.",
  "দশমিকলৈ ৰূপান্তৰ কৰক: 0.600, 0.625, 0.583, 0.5625। আটাইতকৈ ডাঙৰ 5/8 = 0.625।");

/* ---- lcm-hcf ---- */
add("numerical-007",
  "The HCF of two numbers is 12 and their LCM is 336. If one number is 48, the other is",
  "দুটা সংখ্যাৰ গ.সা.গু. 12 আৰু ল.সা.গু. 336। এটা সংখ্যা 48 হ'লে আনটো কিমান",
  [["72", "72"], ["84", "84"], ["96", "96"], ["108", "108"]], 1,
  "For two numbers, HCF × LCM = product of the numbers. So the other number is (12 × 336) ÷ 48 = 4032 ÷ 48 = 84.",
  "দুটা সংখ্যাৰ ক্ষেত্ৰত গ.সা.গু. × ল.সা.গু. = সংখ্যা দুটাৰ গুণফল। সেয়ে আনটো সংখ্যা = (12 × 336) ÷ 48 = 4032 ÷ 48 = 84।");

add("numerical-008",
  "The least number which when divided by 12, 15 and 18 leaves a remainder of 5 in each case is",
  "12, 15 আৰু 18 ৰে ভাগ কৰিলে প্ৰতিটো ক্ষেত্ৰতে ভাগশেষ 5 ৰখা আটাইতকৈ সৰু সংখ্যাটো কি",
  [["185", "185"], ["175", "175"], ["365", "365"], ["545", "545"]], 0,
  "LCM of 12, 15, 18 is 180. The required number is 180 + 5 = 185.",
  "12, 15, 18 ৰ ল.সা.গু. 180। প্ৰয়োজনীয় সংখ্যা 180 + 5 = 185।");

/* ---- percentage ---- */
add("numerical-009",
  "A number is increased by 20% and then decreased by 20%. The net change is",
  "এটা সংখ্যা 20% বঢ়াই তাৰ পিছত 20% কমোৱা হ'ল। মুঠ পৰিৱৰ্তন কিমান",
  [["No change", "কোনো পৰিৱৰ্তন নাই"], ["4% decrease", "4% হ্ৰাস"], ["4% increase", "4% বৃদ্ধি"], ["2% decrease", "2% হ্ৰাস"]], 1,
  "Take 100. A 20% rise gives 120; a 20% fall on 120 gives 120 × 0.8 = 96. The net change is a 4% decrease.",
  "100 ধৰক। 20% বৃদ্ধিত 120 হয়; 120 ৰ ওপৰত 20% হ্ৰাসত 120 × 0.8 = 96। মুঠ পৰিৱৰ্তন 4% হ্ৰাস।");

add("numerical-010",
  "In an examination 35% failed in Mathematics and 25% failed in English, while 10% failed in both. The percentage that passed in both subjects is",
  "এটা পৰীক্ষাত 35% গণিতত অনুত্তীৰ্ণ আৰু 25% ইংৰাজীত অনুত্তীৰ্ণ, আৰু 10% দুয়োটাতে অনুত্তীৰ্ণ। দুয়ো বিষয়তে উত্তীৰ্ণৰ শতকৰা হাৰ কিমান",
  [["40%", "40%"], ["50%", "50%"], ["60%", "60%"], ["70%", "70%"]], 1,
  "Failed in at least one subject = 35 + 25 - 10 = 50%. So those who passed in both = 100 - 50 = 50%.",
  "অন্তত এটা বিষয়ত অনুত্তীৰ্ণ = 35 + 25 - 10 = 50%। সেয়ে দুয়ো বিষয়তে উত্তীৰ্ণ = 100 - 50 = 50%।");

/* ---- ratio-proportion ---- */
add("numerical-011",
  "If a : b = 3 : 4 and b : c = 8 : 9, then a : c is",
  "যদি a : b = 3 : 4 আৰু b : c = 8 : 9, তেন্তে a : c কিমান",
  [["2 : 3", "2 : 3"], ["3 : 4", "3 : 4"], ["8 : 9", "8 : 9"], ["1 : 2", "1 : 2"]], 0,
  "Make b common. a : b = 6 : 8 and b : c = 8 : 9, so a : b : c = 6 : 8 : 9 and a : c = 6 : 9 = 2 : 3.",
  "b ৰ মান একে কৰক। a : b = 6 : 8 আৰু b : c = 8 : 9, সেয়ে a : b : c = 6 : 8 : 9 আৰু a : c = 6 : 9 = 2 : 3।");

add("numerical-012",
  "₹4,200 is divided among A, B and C in the ratio 3 : 4 : 7. The share of C exceeds that of A by",
  "4,200 টকা A, B আৰু C ৰ মাজত 3 : 4 : 7 অনুপাতত ভগোৱা হ'ল। C ৰ অংশই A ৰ অংশতকৈ কিমান বেছি",
  [["₹840", "840 টকা"], ["₹1,200", "1,200 টকা"], ["₹1,260", "1,260 টকা"], ["₹1,400", "1,400 টকা"]], 0,
  "Total parts = 3 + 4 + 7 = 14, so one part = 4200 ÷ 14 = ₹300. C - A = 7 - 3 = 4 parts = 4 × 300 = ₹1,200.",
  "মুঠ অংশ = 3 + 4 + 7 = 14, সেয়ে এভাগ = 4200 ÷ 14 = 300 টকা। C - A = 7 - 3 = 4 ভাগ = 4 × 300 = 1,200 টকা।");

/* ---- average ---- */
add("numerical-013",
  "The average of 11 numbers is 60. If the average of the first six is 58 and of the last six is 63, the sixth number is",
  "11 টা সংখ্যাৰ গড় 60। প্ৰথম ছয়টাৰ গড় 58 আৰু শেষ ছয়টাৰ গড় 63 হ'লে ষষ্ঠ সংখ্যাটো কিমান",
  [["66", "66"], ["63", "63"], ["60", "60"], ["72", "72"]], 0,
  "Sum of all 11 = 660. First six plus last six = 348 + 378 = 726, which counts the sixth number twice. So the sixth = 726 - 660 = 66.",
  "11 টাৰ মুঠ যোগফল = 660। প্ৰথম ছয় আৰু শেষ ছয় = 348 + 378 = 726, য'ত ষষ্ঠ সংখ্যাটো দুবাৰ গণনা হয়। সেয়ে ষষ্ঠ = 726 - 660 = 66।");

add("numerical-014",
  "The average age of a class of 30 students is 15 years. When the teacher joins, the average becomes 16 years. The teacher's age is",
  "30 জন ছাত্ৰৰ শ্ৰেণীৰ গড় বয়স 15 বছৰ। শিক্ষক যোগ দিলে গড় 16 বছৰ হয়। শিক্ষকৰ বয়স কিমান",
  [["46 years", "46 বছৰ"], ["45 years", "45 বছৰ"], ["31 years", "31 বছৰ"], ["48 years", "48 বছৰ"]], 0,
  "Total age of students = 30 × 15 = 450. With the teacher, total = 31 × 16 = 496. Teacher's age = 496 - 450 = 46.",
  "ছাত্ৰৰ মুঠ বয়স = 30 × 15 = 450। শিক্ষকসহ মুঠ = 31 × 16 = 496। শিক্ষকৰ বয়স = 496 - 450 = 46।");

/* ---- profit-loss-discount ---- */
add("numerical-015",
  "A shopkeeper marks an article 40% above cost and allows a discount of 25%. His profit percentage is",
  "এজন দোকানীয়ে এটা সামগ্ৰীৰ মূল্য ক্ৰয়মূল্যতকৈ 40% বেছি লিখি 25% ৰেহাই দিয়ে। তেওঁৰ লাভৰ শতকৰা হাৰ কিমান",
  [["5%", "5%"], ["10%", "10%"], ["15%", "15%"], ["20%", "20%"]], 0,
  "Take cost ₹100. Marked price = ₹140. After a 25% discount the selling price is 140 × 0.75 = ₹105, so profit = 5%.",
  "ক্ৰয়মূল্য 100 টকা ধৰক। লিখিত মূল্য = 140 টকা। 25% ৰেহাইৰ পিছত বিক্ৰয়মূল্য = 140 × 0.75 = 105 টকা, সেয়ে লাভ 5%।");

add("numerical-016",
  "By selling an article for ₹720 a man loses 10%. To gain 15% he must sell it for",
  "এটা সামগ্ৰী 720 টকাত বিক্ৰী কৰি এজন লোকে 10% লোকচান হয়। 15% লাভ কৰিবলৈ তেওঁ কিমানত বিক্ৰী কৰিব লাগিব",
  [["₹920", "920 টকা"], ["₹900", "900 টকা"], ["₹880", "880 টকা"], ["₹960", "960 টকা"]], 0,
  "Cost = 720 ÷ 0.90 = ₹800. For a 15% gain the selling price is 800 × 1.15 = ₹920.",
  "ক্ৰয়মূল্য = 720 ÷ 0.90 = 800 টকা। 15% লাভৰ বাবে বিক্ৰয়মূল্য = 800 × 1.15 = 920 টকা।");

/* ---- simple-interest ---- */
add("numerical-017",
  "A sum doubles itself in 8 years at simple interest. The rate of interest per annum is",
  "সৰল সুতত এটা ধন 8 বছৰত দুগুণ হয়। বছৰি সুতৰ হাৰ কিমান",
  [["10%", "10%"], ["12.5%", "12.5%"], ["15%", "15%"], ["8%", "8%"]], 1,
  "Doubling means the interest equals the principal, so SI = P over 8 years. Using SI = PRT/100: P = P × R × 8 / 100, giving R = 100 ÷ 8 = 12.5%.",
  "দুগুণ হোৱাৰ অৰ্থ সুত = মূলধন, সেয়ে 8 বছৰত সৰল সুত = P। সূত্ৰ SI = PRT/100 ৰপৰা P = P × R × 8 / 100, সেয়ে R = 100 ÷ 8 = 12.5%।");

add("numerical-018",
  "The simple interest on ₹6,000 for 2 years 6 months at 8% per annum is",
  "বছৰি 8% হাৰত 6,000 টকাৰ 2 বছৰ 6 মাহৰ সৰল সুত কিমান",
  [["₹1,200", "1,200 টকা"], ["₹1,000", "1,000 টকা"], ["₹1,440", "1,440 টকা"], ["₹1,250", "1,250 টকা"]], 0,
  "2 years 6 months is 2.5 years. SI = 6000 × 8 × 2.5 / 100 = ₹1,200.",
  "2 বছৰ 6 মাহ = 2.5 বছৰ। SI = 6000 × 8 × 2.5 / 100 = 1,200 টকা।");

/* ---- compound-interest ---- */
add("numerical-019",
  "The difference between compound interest and simple interest on ₹10,000 for 2 years at 10% per annum is",
  "বছৰি 10% হাৰত 10,000 টকাৰ 2 বছৰৰ চক্ৰবৃদ্ধি সুত আৰু সৰল সুতৰ পাৰ্থক্য কিমান",
  [["₹100", "100 টকা"], ["₹50", "50 টকা"], ["₹200", "200 টকা"], ["₹110", "110 টকা"]], 0,
  "For 2 years the difference is P(R/100)² = 10000 × (0.10)² = ₹100. Directly: CI = ₹2,100 and SI = ₹2,000.",
  "2 বছৰৰ বাবে পাৰ্থক্য = P(R/100)² = 10000 × (0.10)² = 100 টকা। পোনপটীয়াকৈ: CI = 2,100 টকা আৰু SI = 2,000 টকা।");

add("numerical-020",
  "At what rate per annum will ₹5,000 amount to ₹6,050 in 2 years if interest is compounded annually?",
  "বছৰি কিমান হাৰত 5,000 টকা 2 বছৰত 6,050 টকা হ'ব যদি সুত বছৰি চক্ৰবৃদ্ধি হয়",
  [["10%", "10%"], ["12%", "12%"], ["8%", "8%"], ["15%", "15%"]], 0,
  "A/P = 6050/5000 = 1.21. Since (1 + R/100)² = 1.21, 1 + R/100 = 1.10 and R = 10%.",
  "A/P = 6050/5000 = 1.21। যিহেতু (1 + R/100)² = 1.21, 1 + R/100 = 1.10 আৰু R = 10%।");

/* ---- partnership ---- */
add("numerical-021",
  "A invests ₹20,000 and B ₹30,000 in a business. After 6 months A withdraws half his capital. In what ratio should the year's profit be shared?",
  "এজন লোকে 20,000 টকা আৰু B এ 30,000 টকা বিনিয়োগ কৰে। 6 মাহৰ পিছত A এ নিজৰ মূলধনৰ আধা উলিয়াই লয়। বছৰটোৰ লাভ কোন অনুপাতত ভগাব লাগে",
  [["1 : 2", "1 : 2"], ["2 : 3", "2 : 3"], ["5 : 6", "5 : 6"], ["3 : 4", "3 : 4"]], 0,
  "A's capital-months = 20000 × 6 + 10000 × 6 = 180000. B's = 30000 × 12 = 360000. Ratio 180000 : 360000 = 1 : 2.",
  "A ৰ মূলধন-মাহ = 20000 × 6 + 10000 × 6 = 180000। B ৰ = 30000 × 12 = 360000। অনুপাত 180000 : 360000 = 1 : 2।");

add("numerical-022",
  "Three partners share profit in the ratio 5 : 3 : 2. If the third partner receives ₹4,000, the total profit is",
  "তিনিজন অংশীদাৰে 5 : 3 : 2 অনুপাতত লাভ ভগায়। তৃতীয়জনে 4,000 টকা পাইলে মুঠ লাভ কিমান",
  [["₹20,000", "20,000 টকা"], ["₹16,000", "16,000 টকা"], ["₹24,000", "24,000 টকা"], ["₹18,000", "18,000 টকা"]], 0,
  "Total parts = 10 and the third partner holds 2 parts = ₹4,000, so one part = ₹2,000. Total = 10 × 2000 = ₹20,000.",
  "মুঠ অংশ = 10 আৰু তৃতীয়জনে 2 অংশ = 4,000 টকা, সেয়ে এভাগ = 2,000 টকা। মুঠ = 10 × 2000 = 20,000 টকা।");

/* ---- mixture-alligation ---- */
add("numerical-023",
  "In what ratio must tea at ₹240 per kg be mixed with tea at ₹300 per kg to get a mixture worth ₹270 per kg?",
  "প্ৰতি কিলো 240 টকাৰ চাহৰ লগত প্ৰতি কিলো 300 টকাৰ চাহ কোন অনুপাতত মিহলাব লাগে যাতে মিশ্ৰণৰ মূল্য প্ৰতি কিলো 270 টকা হয়",
  [["1 : 1", "1 : 1"], ["2 : 1", "2 : 1"], ["1 : 2", "1 : 2"], ["3 : 2", "3 : 2"]], 0,
  "By alligation the cheaper is 270 - 240 = 30 above, and the dearer is 300 - 270 = 30 below. Ratio = 30 : 30 = 1 : 1.",
  "মিশ্ৰণ নিয়মে সস্তাটো 270 - 240 = 30 ওপৰত, আৰু দামটো 300 - 270 = 30 তলত। অনুপাত = 30 : 30 = 1 : 1।");

add("numerical-024",
  "A vessel holds 40 litres of milk. 4 litres are drawn out and replaced with water. This is done twice. The milk left is",
  "এটা পাত্ৰত 40 লিটাৰ গাখীৰ আছে। 4 লিটাৰ উলিয়াই পানীৰে সলনি কৰা হয়। এই কাম দুবাৰ কৰা হ'ল। বাকী থকা গাখীৰ কিমান",
  [["32.4 litres", "32.4 লিটাৰ"], ["36 litres", "36 লিটাৰ"], ["30 litres", "30 লিটাৰ"], ["34 litres", "34 লিটাৰ"]], 0,
  "Each operation leaves (1 - 4/40) = 0.9 of the milk. After two operations the milk is 40 × 0.9² = 40 × 0.81 = 32.4 litres.",
  "প্ৰতিবাৰ কাৰ্যৰ পিছত গাখীৰ (1 - 4/40) = 0.9 অংশ থাকে। দুবাৰৰ পিছত গাখীৰ = 40 × 0.9² = 40 × 0.81 = 32.4 লিটাৰ।");

/* ---- time-work ---- */
add("numerical-025",
  "A can do a work in 12 days and B in 18 days. Working together they finish it in",
  "A এ এটা কাম 12 দিনত আৰু B এ 18 দিনত কৰিব পাৰে। একেলগে কাম কৰিলে তেওঁলোকে কিমান দিনত শেষ কৰিব",
  [["7.2 days", "7.2 দিন"], ["6 days", "6 দিন"], ["8 days", "8 দিন"], ["7 days", "7 দিন"]], 0,
  "One day's work = 1/12 + 1/18 = 3/36 + 2/36 = 5/36. Time = 36/5 = 7.2 days.",
  "এদিনৰ কাম = 1/12 + 1/18 = 3/36 + 2/36 = 5/36। সময় = 36/5 = 7.2 দিন।");

add("numerical-026",
  "A is twice as efficient as B and together they finish a work in 8 days. A alone would take",
  "A ৰ কাৰ্যক্ষমতা B ৰ দুগুণ আৰু একেলগে তেওঁলোকে 8 দিনত কামটো শেষ কৰে। A অকলে কিমান দিন ল'ব",
  [["12 days", "12 দিন"], ["16 days", "16 দিন"], ["24 days", "24 দিন"], ["10 days", "10 দিন"]], 0,
  "Let B do 1 unit a day, then A does 2. Together 3 units a day finish the work in 8 days, so the work is 24 units. A alone takes 24 ÷ 2 = 12 days.",
  "B এ দিনে 1 একক কৰে ধৰক, তেন্তে A এ 2 একক। একেলগে দিনে 3 একক, 8 দিনত কাম শেষ, সেয়ে কাম = 24 একক। A অকলে 24 ÷ 2 = 12 দিন।");

/* ---- pipes-cisterns ---- */
add("numerical-027",
  "Pipe A fills a tank in 6 hours and pipe B empties it in 9 hours. If both are opened together, the tank fills in",
  "পাইপ A এ এটা টেংকি 6 ঘণ্টাত ভৰায় আৰু পাইপ B এ 9 ঘণ্টাত খালী কৰে। দুয়ো একেলগে খুলিলে টেংকি কিমান সময়ত ভৰিব",
  [["18 hours", "18 ঘণ্টা"], ["15 hours", "15 ঘণ্টা"], ["12 hours", "12 ঘণ্টা"], ["20 hours", "20 ঘণ্টা"]], 0,
  "Net filling in one hour = 1/6 - 1/9 = 3/18 - 2/18 = 1/18. So the tank fills in 18 hours.",
  "এঘণ্টাত মুঠ ভৰা = 1/6 - 1/9 = 3/18 - 2/18 = 1/18। সেয়ে টেংকি 18 ঘণ্টাত ভৰিব।");

add("numerical-028",
  "Two pipes A and B can fill a tank in 20 and 30 minutes. Both are opened, but A is closed after 8 minutes. The total time to fill the tank is",
  "দুটা পাইপ A আৰু B এ এটা টেংকি 20 আৰু 30 মিনিটত ভৰাব পাৰে। দুয়ো খোলা হ'ল, কিন্তু 8 মিনিটৰ পিছত A বন্ধ কৰা হ'ল। টেংকি ভৰিবলৈ মুঠ সময় কিমান",
  [["18 minutes", "18 মিনিট"], ["16 minutes", "16 মিনিট"], ["20 minutes", "20 মিনিট"], ["22 minutes", "22 মিনিট"]], 0,
  "In 8 minutes both fill 8(1/20 + 1/30) = 8 × 5/60 = 2/3. The remaining 1/3 is filled by B alone at 1/30 a minute, taking 10 minutes. Total = 18 minutes.",
  "8 মিনিটত দুয়োৱে ভৰায় 8(1/20 + 1/30) = 8 × 5/60 = 2/3। বাকী 1/3 B এ অকলে 1/30 হাৰত ভৰায়, 10 মিনিট লাগে। মুঠ = 18 মিনিট।");

/* ---- time-speed-distance ---- */
add("numerical-029",
  "A car covers a distance in 5 hours at 60 km/h. To cover the same distance in 4 hours its speed must be",
  "এখন গাড়ীয়ে 60 কিমি/ঘণ্টা বেগেৰে এটা দূৰত্ব 5 ঘণ্টাত অতিক্ৰম কৰে। একেই দূৰত্ব 4 ঘণ্টাত অতিক্ৰম কৰিবলৈ বেগ কিমান হ'ব লাগিব",
  [["75 km/h", "75 কিমি/ঘণ্টা"], ["72 km/h", "72 কিমি/ঘণ্টা"], ["80 km/h", "80 কিমি/ঘণ্টা"], ["70 km/h", "70 কিমি/ঘণ্টা"]], 0,
  "Distance = 60 × 5 = 300 km. Speed for 4 hours = 300 ÷ 4 = 75 km/h.",
  "দূৰত্ব = 60 × 5 = 300 কিমি। 4 ঘণ্টাৰ বাবে বেগ = 300 ÷ 4 = 75 কিমি/ঘণ্টা।");

add("numerical-030",
  "A man walks at 5 km/h and reaches office 10 minutes late. At 6 km/h he reaches 5 minutes early. The distance to the office is",
  "এজন লোকে 5 কিমি/ঘণ্টা বেগেৰে খোজ কাঢ়ি অফিচত 10 মিনিট দেৰিকৈ পায়। 6 কিমি/ঘণ্টা বেগেৰে 5 মিনিট আগতীয়াকৈ পায়। অফিচলৈ দূৰত্ব কিমান",
  [["7.5 km", "7.5 কিমি"], ["6 km", "6 কিমি"], ["8 km", "8 কিমি"], ["9 km", "9 কিমি"]], 0,
  "The time difference is 15 minutes = 1/4 hour. With distance d, d/5 - d/6 = 1/4, so d/30 = 1/4 and d = 7.5 km.",
  "সময়ৰ পাৰ্থক্য 15 মিনিট = 1/4 ঘণ্টা। দূৰত্ব d হ'লে d/5 - d/6 = 1/4, সেয়ে d/30 = 1/4 আৰু d = 7.5 কিমি।");

/* ---- problems-on-trains ---- */
add("numerical-031",
  "A train 150 m long running at 54 km/h crosses a platform 250 m long in",
  "150 মিটাৰ দীঘল এখন ৰে'লগাড়ীয়ে 54 কিমি/ঘণ্টা বেগেৰে 250 মিটাৰ দীঘল প্লেটফৰ্ম অতিক্ৰম কৰিবলৈ কিমান সময় ল'ব",
  [["26.67 seconds", "26.67 ছেকেণ্ড"], ["24 seconds", "24 ছেকেণ্ড"], ["30 seconds", "30 ছেকেণ্ড"], ["20 seconds", "20 ছেকেণ্ড"]], 0,
  "Speed = 54 × 5/18 = 15 m/s. Total distance = 150 + 250 = 400 m. Time = 400 ÷ 15 = 26.67 seconds.",
  "বেগ = 54 × 5/18 = 15 মি/ছেকেণ্ড। মুঠ দূৰত্ব = 150 + 250 = 400 মি। সময় = 400 ÷ 15 = 26.67 ছেকেণ্ড।");

add("numerical-032",
  "Two trains of equal length 120 m run in opposite directions at 42 km/h and 30 km/h. They cross each other in",
  "সমান 120 মিটাৰ দীঘল দুখন ৰে'লগাড়ীয়ে বিপৰীত দিশত 42 কিমি/ঘণ্টা আৰু 30 কিমি/ঘণ্টা বেগেৰে গৈ থাকে। তেওঁলোকে ইটোৱে সিটোক কিমান সময়ত অতিক্ৰম কৰিব",
  [["12 seconds", "12 ছেকেণ্ড"], ["10 seconds", "10 ছেকেণ্ড"], ["14 seconds", "14 ছেকেণ্ড"], ["16 seconds", "16 ছেকেণ্ড"]], 0,
  "Relative speed = 42 + 30 = 72 km/h = 20 m/s. Total length = 240 m. Time = 240 ÷ 20 = 12 seconds.",
  "আপেক্ষিক বেগ = 42 + 30 = 72 কিমি/ঘণ্টা = 20 মি/ছেকেণ্ড। মুঠ দীঘ = 240 মি। সময় = 240 ÷ 20 = 12 ছেকেণ্ড।");

/* ---- boats-streams ---- */
add("numerical-033",
  "A boat goes 24 km downstream and returns in 5 hours. If the speed of the stream is 2 km/h, the speed of the boat in still water is",
  "এখন নাওৱে 24 কিমি সোঁতৰ দিশত গৈ 5 ঘণ্টাত ঘূৰি আহে। সোঁতৰ বেগ 2 কিমি/ঘণ্টা হ'লে স্থিৰ পানীত নাওখনৰ বেগ কিমান",
  [["10 km/h", "10 কিমি/ঘণ্টা"], ["8 km/h", "8 কিমি/ঘণ্টা"], ["12 km/h", "12 কিমি/ঘণ্টা"], ["6 km/h", "6 কিমি/ঘণ্টা"]], 0,
  "Let the still-water speed be b. Then 24/(b+2) + 24/(b-2) = 5, which simplifies to 5b² - 48b - 20 = 0. The positive root is b = 10 km/h.",
  "স্থিৰ পানীৰ বেগ b ধৰক। তেন্তে 24/(b+2) + 24/(b-2) = 5, যি 5b² - 48b - 20 = 0 লৈ সৰল হয়। ধনাত্মক মূল b = 10 কিমি/ঘণ্টা।");

add("numerical-034",
  "The speed of a boat downstream is 15 km/h and upstream 9 km/h. The speed of the stream is",
  "সোঁতৰ দিশত নাওৰ বেগ 15 কিমি/ঘণ্টা আৰু সোঁতৰ বিপৰীত দিশত 9 কিমি/ঘণ্টা। সোঁতৰ বেগ কিমান",
  [["3 km/h", "3 কিমি/ঘণ্টা"], ["6 km/h", "6 কিমি/ঘণ্টা"], ["12 km/h", "12 কিমি/ঘণ্টা"], ["4 km/h", "4 কিমি/ঘণ্টা"]], 0,
  "Stream speed = (downstream - upstream) ÷ 2 = (15 - 9) ÷ 2 = 3 km/h.",
  "সোঁতৰ বেগ = (সোঁতৰ দিশ - বিপৰীত দিশ) ÷ 2 = (15 - 9) ÷ 2 = 3 কিমি/ঘণ্টা।");

/* ---- problems-on-ages ---- */
add("numerical-035",
  "The present age of a father is three times his son's. After 12 years it will be twice. The son's present age is",
  "পিতৃৰ বৰ্তমান বয়স পুত্ৰৰ তিনিগুণ। 12 বছৰৰ পিছত দুগুণ হ'ব। পুত্ৰৰ বৰ্তমান বয়স কিমান",
  [["12 years", "12 বছৰ"], ["10 years", "10 বছৰ"], ["14 years", "14 বছৰ"], ["16 years", "16 বছৰ"]], 0,
  "Let the son be x and the father 3x. Then 3x + 12 = 2(x + 12), giving x = 12.",
  "পুত্ৰৰ বয়স x আৰু পিতৃৰ 3x ধৰক। তেন্তে 3x + 12 = 2(x + 12), সেয়ে x = 12।");

add("numerical-036",
  "A mother is 24 years older than her daughter. In 4 years she will be three times as old as the daughter. The daughter's present age is",
  "মাক এগৰাকী জীয়েকতকৈ 24 বছৰ ডাঙৰ। 4 বছৰৰ পিছত তেওঁ জীয়েকৰ তিনিগুণ হ'ব। জীয়েকৰ বৰ্তমান বয়স কিমান",
  [["8 years", "8 বছৰ"], ["10 years", "10 বছৰ"], ["12 years", "12 বছৰ"], ["6 years", "6 বছৰ"]], 0,
  "Let the daughter be x, the mother x + 24. Then x + 24 + 4 = 3(x + 4), so x + 28 = 3x + 12 and x = 8.",
  "জীয়েকৰ বয়স x, মাকৰ x + 24 ধৰক। তেন্তে x + 24 + 4 = 3(x + 4), সেয়ে x + 28 = 3x + 12 আৰু x = 8।");

/* ---- elementary-algebra ---- */
add("numerical-037",
  "If x + 1/x = 3, the value of x² + 1/x² is",
  "যদি x + 1/x = 3, তেন্তে x² + 1/x² ৰ মান কিমান",
  [["7", "7"], ["9", "9"], ["11", "11"], ["6", "6"]], 0,
  "Squaring both sides: (x + 1/x)² = x² + 2 + 1/x² = 9, so x² + 1/x² = 9 - 2 = 7.",
  "দুয়োপক্ষে বৰ্গ কৰক: (x + 1/x)² = x² + 2 + 1/x² = 9, সেয়ে x² + 1/x² = 9 - 2 = 7।");

add("numerical-038",
  "If a + b = 10 and ab = 21, then a² + b² equals",
  "যদি a + b = 10 আৰু ab = 21, তেন্তে a² + b² ৰ মান কিমান",
  [["58", "58"], ["79", "79"], ["100", "100"], ["42", "42"]], 0,
  "a² + b² = (a + b)² - 2ab = 100 - 42 = 58.",
  "a² + b² = (a + b)² - 2ab = 100 - 42 = 58।");

/* ---- quadratic-linear-equations ---- */
add("numerical-039",
  "The roots of x² - 7x + 12 = 0 are",
  "x² - 7x + 12 = 0 ৰ মূলবোৰ কি",
  [["3 and 4", "3 আৰু 4"], ["-3 and -4", "-3 আৰু -4"], ["2 and 6", "2 আৰু 6"], ["1 and 12", "1 আৰু 12"]], 0,
  "Factorising, x² - 7x + 12 = (x - 3)(x - 4) = 0, so x = 3 or x = 4. The sum 7 and product 12 both check.",
  "উৎপাদক বিশ্লেষণ কৰিলে x² - 7x + 12 = (x - 3)(x - 4) = 0, সেয়ে x = 3 বা x = 4। যোগফল 7 আৰু গুণফল 12 দুয়োটাই মিলে।");

add("numerical-040",
  "The solution of 2x + 3y = 12 and 3x + 2y = 13 is",
  "2x + 3y = 12 আৰু 3x + 2y = 13 ৰ সমাধান কি",
  [["x = 3, y = 2", "x = 3, y = 2"], ["x = 2, y = 3", "x = 2, y = 3"], ["x = 4, y = 1", "x = 4, y = 1"], ["x = 1, y = 4", "x = 1, y = 4"]], 0,
  "Adding both equations gives 5x + 5y = 25, so x + y = 5. Subtracting gives y - x = 1. Solving, x = 3 and y = 2. Check: 6 + 6 = 12 and 9 + 4 = 13.",
  "দুয়ো সমীকৰণ যোগ কৰিলে 5x + 5y = 25, সেয়ে x + y = 5। বিয়োগ কৰিলে y - x = 1। সমাধান কৰিলে x = 3 আৰু y = 2। পৰীক্ষা: 6 + 6 = 12 আৰু 9 + 4 = 13।");

/* ---- geometry ---- */
add("numerical-041",
  "The angles of a triangle are in the ratio 2 : 3 : 4. The largest angle is",
  "এটা ত্ৰিভুজৰ কোণবোৰ 2 : 3 : 4 অনুপাতত আছে। আটাইতকৈ ডাঙৰ কোণটো কিমান",
  [["80°", "80°"], ["60°", "60°"], ["90°", "90°"], ["72°", "72°"]], 0,
  "The sum is 180°, and the parts total 9, so one part is 20°. The largest is 4 × 20 = 80°.",
  "মুঠ 180°, আৰু অংশৰ যোগফল 9, সেয়ে এভাগ 20°। আটাইতকৈ ডাঙৰ 4 × 20 = 80°।");

add("numerical-042",
  "The sum of the interior angles of a regular hexagon is",
  "এটা সুষম ষড়ভুজৰ অন্তঃকোণবোৰৰ যোগফল কিমান",
  [["720°", "720°"], ["540°", "540°"], ["900°", "900°"], ["360°", "360°"]], 0,
  "For an n-sided polygon the interior angles sum to (n - 2) × 180°. For a hexagon, (6 - 2) × 180 = 720°.",
  "n বাহুৰ বহুভুজৰ অন্তঃকোণৰ যোগফল (n - 2) × 180°। ষড়ভুজৰ বাবে (6 - 2) × 180 = 720°।");

/* ---- mensuration-2d ---- */
add("numerical-043",
  "The area of a circle of radius 7 cm is (take π = 22/7)",
  "7 ছে.মি. ব্যাসাৰ্ধৰ বৃত্তৰ কালি কিমান (π = 22/7 ল'ব)",
  [["154 cm²", "154 বৰ্গ ছে.মি."], ["144 cm²", "144 বৰ্গ ছে.মি."], ["176 cm²", "176 বৰ্গ ছে.মি."], ["132 cm²", "132 বৰ্গ ছে.মি."]], 0,
  "Area = πr² = (22/7) × 7 × 7 = 22 × 7 = 154 cm².",
  "কালি = πr² = (22/7) × 7 × 7 = 22 × 7 = 154 বৰ্গ ছে.মি.।");

add("numerical-044",
  "The perimeter of a rectangle is 46 m and its length is 15 m. Its area is",
  "এটা আয়তৰ পৰিসীমা 46 মি. আৰু দীঘ 15 মি.। ইয়াৰ কালি কিমান",
  [["120 m²", "120 বৰ্গ মি."], ["150 m²", "150 বৰ্গ মি."], ["105 m²", "105 বৰ্গ মি."], ["135 m²", "135 বৰ্গ মি."]], 0,
  "Perimeter = 2(l + b) = 46, so l + b = 23 and b = 23 - 15 = 8 m. Area = 15 × 8 = 120 m².",
  "পৰিসীমা = 2(l + b) = 46, সেয়ে l + b = 23 আৰু b = 23 - 15 = 8 মি.। কালি = 15 × 8 = 120 বৰ্গ মি.।");

/* ---- mensuration-3d ---- */
add("numerical-045",
  "The volume of a cylinder of radius 7 cm and height 10 cm is (take π = 22/7)",
  "7 ছে.মি. ব্যাসাৰ্ধ আৰু 10 ছে.মি. উচ্চতাৰ চুঙাৰ আয়তন কিমান (π = 22/7 ল'ব)",
  [["1540 cm³", "1540 ঘন ছে.মি."], ["1540 cm²", "1540 বৰ্গ ছে.মি."], ["440 cm³", "440 ঘন ছে.মি."], ["770 cm³", "770 ঘন ছে.মি."]], 0,
  "Volume = πr²h = (22/7) × 49 × 10 = 22 × 7 × 10 = 1540 cm³.",
  "আয়তন = πr²h = (22/7) × 49 × 10 = 22 × 7 × 10 = 1540 ঘন ছে.মি.।");

add("numerical-046",
  "The total surface area of a cube of side 5 cm is",
  "5 ছে.মি. বাহুৰ ঘনকৰ মুঠ পৃষ্ঠকালি কিমান",
  [["150 cm²", "150 বৰ্গ ছে.মি."], ["125 cm²", "125 বৰ্গ ছে.মি."], ["100 cm²", "100 বৰ্গ ছে.মি."], ["25 cm²", "25 বৰ্গ ছে.মি."]], 0,
  "A cube has six equal square faces, so total surface area = 6a² = 6 × 25 = 150 cm². Note 125 cm³ is its volume, not its area.",
  "ঘনকৰ ছয়োটা সমান বৰ্গমুখ থাকে, সেয়ে মুঠ পৃষ্ঠকালি = 6a² = 6 × 25 = 150 বৰ্গ ছে.মি.। মন কৰক 125 ঘন ছে.মি. হ'ল আয়তন, কালি নহয়।");

/* ---- trigonometry ---- */
add("numerical-047",
  "The value of sin 30° + cos 60° is",
  "sin 30° + cos 60° ৰ মান কিমান",
  [["1", "1"], ["1/2", "1/2"], ["√3/2", "√3/2"], ["0", "0"]], 0,
  "sin 30° = 1/2 and cos 60° = 1/2, so the sum is 1.",
  "sin 30° = 1/2 আৰু cos 60° = 1/2, সেয়ে যোগফল 1।");

add("numerical-048",
  "If tan θ = 3/4 and θ is acute, then sin θ is",
  "যদি tan θ = 3/4 আৰু θ সূক্ষ্মকোণ, তেন্তে sin θ কিমান",
  [["3/5", "3/5"], ["4/5", "4/5"], ["3/4", "3/4"], ["5/3", "5/3"]], 0,
  "With tan θ = opposite/adjacent = 3/4, the hypotenuse is √(9 + 16) = 5. So sin θ = 3/5.",
  "tan θ = বিপৰীত/সংলগ্ন = 3/4 ৰে অতিভুজ = √(9 + 16) = 5। সেয়ে sin θ = 3/5।");

/* ---- height-distance ---- */
add("numerical-049",
  "The angle of elevation of the top of a tower from a point 20 m away on level ground is 45°. The height of the tower is",
  "সমতল মাটিত 20 মি. দূৰৰ এটা বিন্দুৰপৰা এটা টাৱাৰৰ শীৰ্ষৰ উন্নতি কোণ 45°। টাৱাৰটোৰ উচ্চতা কিমান",
  [["20 m", "20 মি."], ["10 m", "10 মি."], ["20√3 m", "20√3 মি."], ["40 m", "40 মি."]], 0,
  "tan 45° = height / base = h / 20, and tan 45° = 1, so h = 20 m.",
  "tan 45° = উচ্চতা / ভূমি = h / 20, আৰু tan 45° = 1, সেয়ে h = 20 মি.।");

add("numerical-050",
  "From a point 60 m from the foot of a tower, the angle of elevation of its top is 30°. The height of the tower is",
  "টাৱাৰৰ পাদদেশৰপৰা 60 মি. দূৰৰ এটা বিন্দুৰপৰা শীৰ্ষৰ উন্নতি কোণ 30°। টাৱাৰটোৰ উচ্চতা কিমান",
  [["20√3 m", "20√3 মি."], ["60√3 m", "60√3 মি."], ["30 m", "30 মি."], ["60 m", "60 মি."]], 0,
  "tan 30° = h / 60 = 1/√3, so h = 60/√3 = 20√3 ≈ 34.6 m.",
  "tan 30° = h / 60 = 1/√3, সেয়ে h = 60/√3 = 20√3 ≈ 34.6 মি.।");

/* ---- coordinate-geometry ---- */
add("numerical-051",
  "The distance between the points (0, 0) and (3, 4) is",
  "বিন্দু (0, 0) আৰু (3, 4) ৰ মাজৰ দূৰত্ব কিমান",
  [["5 units", "5 একক"], ["7 units", "7 একক"], ["25 units", "25 একক"], ["√7 units", "√7 একক"]], 0,
  "Distance = √((3 - 0)² + (4 - 0)²) = √(9 + 16) = √25 = 5 units.",
  "দূৰত্ব = √((3 - 0)² + (4 - 0)²) = √(9 + 16) = √25 = 5 একক।");

add("numerical-052",
  "The midpoint of the line joining (2, 6) and (8, 4) is",
  "(2, 6) আৰু (8, 4) সংযোগী ৰেখাৰ মধ্যবিন্দু কি",
  [["(5, 5)", "(5, 5)"], ["(10, 10)", "(10, 10)"], ["(6, 2)", "(6, 2)"], ["(3, 1)", "(3, 1)"]], 0,
  "Midpoint = ((2 + 8)/2, (6 + 4)/2) = (5, 5).",
  "মধ্যবিন্দু = ((2 + 8)/2, (6 + 4)/2) = (5, 5)।");

/* ---- statistics ---- */
add("numerical-053",
  "The median of 3, 7, 9, 12, 15 is",
  "3, 7, 9, 12, 15 ৰ মধ্যমা কিমান",
  [["9", "9"], ["12", "12"], ["7", "7"], ["10.5", "10.5"]], 0,
  "There are five values already in order, so the median is the third one, which is 9.",
  "পাঁচটা মান ইতিমধ্যে ক্ৰমত আছে, সেয়ে মধ্যমা তৃতীয়টো, অৰ্থাৎ 9।");

add("numerical-054",
  "The mode of the data 2, 3, 3, 4, 5, 3, 6 is",
  "তথ্য 2, 3, 3, 4, 5, 3, 6 ৰ বহুলক কিমান",
  [["3", "3"], ["4", "4"], ["5", "5"], ["6", "6"]], 0,
  "The mode is the most frequent value. The value 3 occurs three times, more than any other, so the mode is 3.",
  "বহুলক হ'ল আটাইতকৈ বেছি বাৰ ঘটা মান। 3 তিনিবাৰ আছে, আনটোতকৈ বেছি, সেয়ে বহুলক 3।");

/* ---- data-interpretation ---- */
add("numerical-055",
  "A company's sales rose from ₹40 lakh to ₹50 lakh. The percentage increase is",
  "এটা কোম্পানীৰ বিক্ৰী 40 লাখ টকাৰপৰা 50 লাখ টকালৈ বাঢ়িল। শতকৰা বৃদ্ধি কিমান",
  [["25%", "25%"], ["20%", "20%"], ["10%", "10%"], ["30%", "30%"]], 0,
  "Increase = 10 lakh on a base of 40 lakh, so the percentage is (10/40) × 100 = 25%.",
  "বৃদ্ধি = 40 লাখৰ ভিত্তিত 10 লাখ, সেয়ে শতকৰা = (10/40) × 100 = 25%।");

add("numerical-056",
  "In a pie chart of 360°, a sector of 72° represents what fraction of the total?",
  "360° ৰ পাই চাৰ্টত 72° ৰ এটা খণ্ডই মুঠৰ কিমান ভগ্নাংশ বুজায়",
  [["1/5", "1/5"], ["1/4", "1/4"], ["1/6", "1/6"], ["1/3", "1/3"]], 0,
  "The fraction is 72/360 = 1/5, which is 20% of the whole.",
  "ভগ্নাংশ = 72/360 = 1/5, যি গোটেইখিনিৰ 20%।");

/* ---- permutation-combination ---- */
add("numerical-057",
  "The number of ways of selecting 3 persons out of 8 is",
  "8 জনৰপৰা 3 জন বাছনি কৰাৰ উপায়ৰ সংখ্যা কিমান",
  [["56", "56"], ["336", "336"], ["24", "24"], ["120", "120"]], 0,
  "Selection ignores order, so use 8C3 = (8 × 7 × 6)/(3 × 2 × 1) = 56. The value 336 would be 8P3, which counts arrangements.",
  "বাছনিত ক্ৰম নধৰা হয়, সেয়ে 8C3 = (8 × 7 × 6)/(3 × 2 × 1) = 56। 336 হ'ল 8P3, যি বিন্যাস গণনা কৰে।");

add("numerical-058",
  "The number of distinct arrangements of the letters of the word APPLE is",
  "APPLE শব্দটোৰ আখৰবোৰৰ পাৰ্থক্যপূৰ্ণ বিন্যাসৰ সংখ্যা কিমান",
  [["60", "60"], ["120", "120"], ["24", "24"], ["30", "30"]], 0,
  "There are five letters with P repeated twice, so the count is 5!/2! = 120/2 = 60.",
  "পাঁচটা আখৰৰ ভিতৰত P দুবাৰ আছে, সেয়ে গণনা 5!/2! = 120/2 = 60।");

/* ---- probability ---- */
add("numerical-059",
  "Two dice are thrown together. The probability of getting a sum of 9 is",
  "দুটাকৈ পাশা একেলগে পেলোৱা হ'ল। যোগফল 9 হোৱাৰ সম্ভাৱিতা কিমান",
  [["1/9", "1/9"], ["1/6", "1/6"], ["1/12", "1/12"], ["5/36", "5/36"]], 0,
  "Sums of 9 come from (3,6), (4,5), (5,4) and (6,3), which is 4 outcomes out of 36. So the probability is 4/36 = 1/9.",
  "9 ৰ যোগফল (3,6), (4,5), (5,4) আৰু (6,3) ৰপৰা হয়, অৰ্থাৎ 36 ৰ ভিতৰত 4 টা ফল। সেয়ে সম্ভাৱিতা 4/36 = 1/9।");

add("numerical-060",
  "A card is drawn at random from a well-shuffled pack of 52 cards. The probability that it is a king is",
  "52 খন তাচৰ ভালদৰে মিহলোৱা পেকৰপৰা যাদৃচ্ছিকভাৱে এখন তাচ টনা হ'ল। সেয়া ৰজা হোৱাৰ সম্ভাৱিতা কিমান",
  [["1/13", "1/13"], ["1/4", "1/4"], ["4/13", "4/13"], ["1/52", "1/52"]], 0,
  "There are 4 kings in 52 cards, so the probability is 4/52 = 1/13.",
  "52 খন তাচত 4 জন ৰজা আছে, সেয়ে সম্ভাৱিতা 4/52 = 1/13।");

module.exports = { questions: Q };
