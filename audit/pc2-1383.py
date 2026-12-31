"""Permutation and combination, batch 1383, rows 32-63."""
R = {}
T = {}
X = {}
S = {}
N = {}

R[32] = (
 "Each of the three places can take any of the six digits, and no digit repeats, so the count is 6 x 5 x 4 = 120. 216 is "
 "6 cubed, which allows repetition, 20 is 6 + 6 + 6 plus two, and 240 doubles the answer. "
 "Check: 6 distinct digits give 120 three-digit numbers without repetition.",
 "তিনিও ঠাইত ছটা অংকৰ যিকোনো এটা বহিব পাৰে, আৰু কোনো অংকৰ পুনৰাবৃত্তি নহয়, গতিকে গণনা 6 x 5 x 4 = 120। 216 হ'ল 6 ৰ "
 "ঘন, যি পুনৰাবৃত্তি অনুমতি দিয়ে, 20 ভুল যোগ, আৰু 240 উত্তৰৰ দুগুণ। পৰীক্ষা: 6 টা ভিন্ন অংকৰ পৰা পুনৰাবৃত্তি "
 "নোহোৱাকৈ 120 টা তিনিঅংকৰ সংখ্যা হয়।")

R[33] = (
 "The tens place takes any of 4 digits and the units any of the remaining 3, so the count is 4 x 3 = 12. 16 is 4 "
 "squared, which allows the same digit twice, 6 is 3! and 24 is 4!. "
 "Check: 4 distinct digits give 12 two-digit numbers without repetition.",
 "দহকৰ ঠাইত 4 টা অংকৰ যিকোনো এটা আৰু এককত বাকী 3 ৰ এটা, গতিকে গণনা 4 x 3 = 12। 16 হ'ল 4 ৰ বৰ্গ, যি একেই অংক "
 "দুবাৰ ল'ব দিয়ে, 6 হ'ল 3! আৰু 24 হ'ল 4!। পৰীক্ষা: 4 টা ভিন্ন অংকৰ পৰা পুনৰাবৃত্তি নোহোৱাকৈ 12 টা দুঅংকৰ সংখ্যা হয়।")

R[34] = (
 "The places take 7, then 6, then 5 digits: 7 x 6 x 5 = 210. 343 is 7 cubed, which allows repetition, 35 is 7C3 and 420 "
 "doubles the answer. Check: 7 distinct digits give 210 three-digit numbers without repetition.",
 "ঠাইবোৰে 7, তাৰ পিছত 6, তাৰ পিছত 5 টা অংক লয়: 7 x 6 x 5 = 210। 343 হ'ল 7 ৰ ঘন, যি পুনৰাবৃত্তি দিয়ে, 35 হ'ল "
 "7C3, আৰু 420 উত্তৰৰ দুগুণ। পৰীক্ষা: 7 টা ভিন্ন অংকৰ পৰা পুনৰাবৃত্তি নোহোৱাকৈ 210 টা তিনিঅংকৰ সংখ্যা হয়।")

R[35] = (
 "When repetition is allowed each of the three places can take any of the four digits, so the count is 4 x 4 x 4 = 64. "
 "24 is 4!, the count without repetition, 128 doubles it, and 4 is the number of digits. "
 "Check: 4 digits with repetition allowed give 64 three-digit numbers.",
 "পুনৰাবৃত্তি অনুমতি থাকিলে তিনিও ঠাইত চাৰিটা অংকৰ যিকোনো এটা বহিব পাৰে, গতিকে গণনা 4 x 4 x 4 = 64। 24 হ'ল 4!, "
 "পুনৰাবৃত্তি নোহোৱা গণনা, 128 তাৰ দুগুণ, আৰু 4 অংকৰ সংখ্যা। পৰীক্ষা: পুনৰাবৃত্তিৰে 4 টা অংকৰ পৰা 64 টা "
 "তিনিঅংকৰ সংখ্যা হয়।")

R[36] = (
 "With repetition allowed both places take any of the three digits, so the count is 3 x 3 = 9. 6 is 3!, the count "
 "without repetition, 18 doubles it, and 3 is the number of digits. "
 "Check: 3 digits with repetition allowed give 9 two-digit numbers.",
 "পুনৰাবৃত্তি অনুমতি থাকিলে দুয়ো ঠাইত তিনিটা অংকৰ যিকোনো এটা বহে, গতিকে গণনা 3 x 3 = 9। 6 হ'ল 3!, পুনৰাবৃত্তি "
 "নোহোৱা গণনা, 18 তাৰ দুগুণ, আৰু 3 অংকৰ সংখ্যা। পৰীক্ষা: পুনৰাবৃত্তিৰে 3 টা অংকৰ পৰা 9 টা দুঅংকৰ সংখ্যা হয়।")

R[37] = (
 "Each place can take any of the five digits, so the count is 5 x 5 = 25. 20 is 5 x 4, the count without repetition, 10 "
 "is 5 + 5, and 50 doubles the answer. "
 "Check: 5 digits with repetition allowed give 25 two-digit numbers.",
 "প্ৰতিটো ঠাইত পাঁচটা অংকৰ যিকোনো এটা বহে, গতিকে গণনা 5 x 5 = 25। 20 হ'ল 5 x 4, পুনৰাবৃত্তি নোহোৱা গণনা, 10 হ'ল "
 "5 + 5, আৰু 50 উত্তৰৰ দুগুণ। পৰীক্ষা: পুনৰাবৃত্তিৰে 5 টা অংকৰ পৰা 25 টা দুঅংকৰ সংখ্যা হয়।")

R[38] = (
 "The single man is chosen from 5 men and the two women from 4 women: 5C1 x 4C2 = 5 x 6 = 30. 84 is 9C3, the count if "
 "the gender condition were dropped, 60 is 5 x 12 and 20 is 5 x 4. "
 "Check: exactly one man and two women can be chosen in 30 ways.",
 "এজন মানুহ 5 জনৰ পৰা আৰু দুগৰাকী মহিলা 4 গৰাকীৰ পৰা বাছনি কৰা হয়: 5C1 x 4C2 = 5 x 6 = 30। 84 হ'ল 9C3, লিংগৰ চৰ্ত "
 "বাদ দিলে যি গণনা হয়, 60 হ'ল 5 x 12, আৰু 20 হ'ল 5 x 4। পৰীক্ষা: ঠিক এজন মানুহ আৰু দুগৰাকী মহিলা 30 পদ্ধতিত "
 "বাছনি কৰিব পাৰি।")

R[39] = (
 "One man comes from 6 and one woman from 3: 6C1 x 3C1 = 6 x 3 = 18. 36 is 9C2 with the condition dropped, 28 is 8C2, "
 "and 19 is a wrong sum. Check: exactly one man and one woman can be chosen in 18 ways.",
 "এজন মানুহ 6 জনৰ পৰা আৰু এগৰাকী মহিলা 3 গৰাকীৰ পৰা: 6C1 x 3C1 = 6 x 3 = 18। 36 হ'ল 9C2, চৰ্ত বাদ দিলে যি হয়, 28 "
 "হ'ল 8C2, আৰু 19 ভুল যোগ। পৰীক্ষা: ঠিক এজন মানুহ আৰু এগৰাকী মহিলা 18 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[40] = (
 "One man from 4 and one woman from 4 gives 4C1 x 4C1 = 4 x 4 = 16. 28 is 8C2 without the condition, 32 doubles the "
 "answer, and 24 is 4 x 6. Check: the committee can be formed in 16 ways.",
 "4 জনৰ পৰা এজন মানুহ আৰু 4 গৰাকীৰ পৰা এগৰাকী মহিলা: 4C1 x 4C1 = 4 x 4 = 16। 28 হ'ল চৰ্ত নোহোৱা 8C2, 32 উত্তৰৰ "
 "দুগুণ, আৰু 24 হ'ল 4 x 6। পৰীক্ষা: সমিতিখন 16 পদ্ধতিত গঠন কৰিব পাৰি।")

R[41] = (
 "It is quicker to subtract the all-men committees from the total: 10C3 - 6C3 = 120 - 20 = 100. 120 is every committee "
 "of three, 20 is the all-men count that must be removed, and 140 adds the two instead of subtracting. "
 "Check: of the 120 committees of three, 100 contain at least one woman.",
 "মুঠৰ পৰা অকল মানুহৰ সমিতি বাদ দিলে সহজ: 10C3 - 6C3 = 120 - 20 = 100। 120 হ'ল তিনিৰ প্ৰতিখন সমিতি, 20 হ'ল বাদ "
 "দিবলগীয়া অকল মানুহৰ গণনা, আৰু 140 এ বিয়োগৰ পৰিৱৰ্তে যোগ কৰে। পৰীক্ষা: 120 খন সমিতিৰ 100 খনত অন্ততঃ এগৰাকী "
 "মহিলা আছে।")

R[42] = (
 "Total committees minus all-men committees: 12C3 - 7C3 = 220 - 35 = 185. 220 is all committees, 35 is the all-men "
 "count, and 255 adds them. Check: 185 of the 220 committees contain at least one woman.",
 "মুঠ সমিতিৰ পৰা অকল মানুহৰ সমিতি বাদ: 12C3 - 7C3 = 220 - 35 = 185। 220 হ'ল আটাইকেইখন সমিতি, 35 অকল মানুহৰ গণনা, "
 "আৰু 255 এ সিহঁত যোগ কৰে। পৰীক্ষা: 220 খনৰ 185 খনত অন্ততঃ এগৰাকী মহিলা আছে।")

R[43] = (
 "Subtracting the all-men committees: 9C3 - 5C3 = 84 - 10 = 74. 84 is all committees, 10 is the all-men count, and 94 "
 "adds them. Check: 74 of the 84 committees contain at least one woman.",
 "অকল মানুহৰ সমিতি বাদ দি: 9C3 - 5C3 = 84 - 10 = 74। 84 হ'ল আটাইকেইখন সমিতি, 10 অকল মানুহৰ গণনা, আৰু 94 এ যোগ "
 "কৰে। পৰীক্ষা: 84 খনৰ 74 খনত অন্ততঃ এগৰাকী মহিলা আছে।")

R[44] = (
 "A hexagon has six vertices, and the segments joining them number 6C2 = 15; six of those are the sides, so the "
 "diagonals are 15 - 6 = 9. 15 is every joining segment, 18 is twice the answer, and 6 is the number of sides. "
 "Check: a six-sided polygon has 9 diagonals.",
 "ষড়ভুজত ছটা শীৰ্ষবিন্দু, আৰু সিহঁতক জোৰা ৰেখাখণ্ড 6C2 = 15; তাৰ ছটা বাহু, গতিকে কৰ্ণ 15 - 6 = 9। 15 হ'ল "
 "আটাইকেইটা জোৰা ৰেখাখণ্ড, 18 উত্তৰৰ দুগুণ, আৰু 6 বাহুৰ সংখ্যা। পৰীক্ষা: ছয়বাহু বহুভুজৰ 9 টা কৰ্ণ থাকে।")

R[45] = (
 "The vertices give 8C2 = 28 joining segments, and eight of them are sides, so the diagonals are 28 - 8 = 20. 28 is all "
 "segments, 40 doubles the answer, and 8 is the number of sides. "
 "Check: an eight-sided polygon has 20 diagonals.",
 "শীৰ্ষবিন্দুৱে 8C2 = 28 টা জোৰা ৰেখাখণ্ড দিয়ে, তাৰ আঠটা বাহু, গতিকে কৰ্ণ 28 - 8 = 20। 28 হ'ল আটাইকেইটা ৰেখাখণ্ড, "
 "40 উত্তৰৰ দুগুণ, আৰু 8 বাহুৰ সংখ্যা। পৰীক্ষা: আঠবাহু বহুভুজৰ 20 টা কৰ্ণ থাকে।")

R[46] = (
 "Ten vertices give 10C2 = 45 segments, and ten are sides, so the diagonals are 45 - 10 = 35. 45 is all segments, 70 "
 "doubles the answer, and 10 is the number of sides. "
 "Check: a ten-sided polygon has 35 diagonals.",
 "দহটা শীৰ্ষবিন্দুৱে 10C2 = 45 টা ৰেখাখণ্ড দিয়ে, তাৰ দহটা বাহু, গতিকে কৰ্ণ 45 - 10 = 35। 45 হ'ল আটাইকেইটা "
 "ৰেখাখণ্ড, 70 উত্তৰৰ দুগুণ, আৰু 10 বাহুৰ সংখ্যা। পৰীক্ষা: দহবাহু বহুভুজৰ 35 টা কৰ্ণ থাকে।")

R[47] = (
 "Twelve vertices give 12C2 = 66 segments, and twelve are sides, so the diagonals are 66 - 12 = 54. 66 is all segments, "
 "108 doubles the answer, and 12 is the number of sides. "
 "Check: a twelve-sided polygon has 54 diagonals.",
 "বাৰটা শীৰ্ষবিন্দুৱে 12C2 = 66 টা ৰেখাখণ্ড দিয়ে, তাৰ বাৰটা বাহু, গতিকে কৰ্ণ 66 - 12 = 54। 66 হ'ল আটাইকেইটা "
 "ৰেখাখণ্ড, 108 উত্তৰৰ দুগুণ, আৰু 12 বাহুৰ সংখ্যা। পৰীক্ষা: বাৰবাহু বহুভুজৰ 54 টা কৰ্ণ থাকে।")

R[48] = (
 "Fifteen vertices give 15C2 = 105 segments, and fifteen are sides, so the diagonals are 105 - 15 = 90. 105 is all "
 "segments, 180 doubles the answer, and 15 is the number of sides. "
 "Check: a fifteen-sided polygon has 90 diagonals.",
 "পোন্ধৰটা শীৰ্ষবিন্দুৱে 15C2 = 105 টা ৰেখাখণ্ড দিয়ে, তাৰ পোন্ধৰটা বাহু, গতিকে কৰ্ণ 105 - 15 = 90। 105 হ'ল "
 "আটাইকেইটা ৰেখাখণ্ড, 180 উত্তৰৰ দুগুণ, আৰু 15 বাহুৰ সংখ্যা। পৰীক্ষা: পোন্ধৰবাহু বহুভুজৰ 90 টা কৰ্ণ থাকে।")

R[49] = (
 "Each ball independently goes to one of two boxes, so the count is 2^3 = 8. 16 is 2^4, the count for four balls, 3 is "
 "the number of balls, and 0 would mean no distribution is possible. "
 "Check: three distinct balls fall into two boxes in 8 ways.",
 "প্ৰতিটো বল স্বতন্ত্ৰভাৱে দুটা বাকচৰ এটালৈ যায়, গতিকে গণনা 2^3 = 8। 16 হ'ল 2^4, চাৰিটা বলৰ গণনা, 3 বলৰ সংখ্যা, "
 "আৰু 0 ৰ অৰ্থ কোনো বিতৰণ সম্ভৱ নহয়। পৰীক্ষা: তিনিটা ভিন্ন বল দুটা বাকচত 8 পদ্ধতিত পৰে।")

R[50] = (
 "Every ball has three choices, so the count is 3^4 = 81. 162 doubles the answer, 4 is the number of balls, and 0 would "
 "mean no distribution exists. Check: four distinct balls fall into three boxes in 81 ways.",
 "প্ৰতিটো বলৰ তিনিটা বাছনি, গতিকে গণনা 3^4 = 81। 162 উত্তৰৰ দুগুণ, 4 বলৰ সংখ্যা, আৰু 0 ৰ অৰ্থ কোনো বিতৰণ নাই। "
 "পৰীক্ষা: চাৰিটা ভিন্ন বল তিনি বাকচত 81 পদ্ধতিত পৰে।")

R[51] = (
 "Each of the five balls picks one of two boxes, so the count is 2^5 = 32. 64 is 2^6, the count for six balls, 10 is "
 "5 x 2, and 0 would mean no distribution. Check: five distinct balls fall into two boxes in 32 ways.",
 "পাঁচোটা বলৰ প্ৰতিটোৱে দুটা বাকচৰ এটা বাছে, গতিকে গণনা 2^5 = 32। 64 হ'ল 2^6, ছটা বলৰ গণনা, 10 হ'ল 5 x 2, আৰু 0 ৰ "
 "অৰ্থ কোনো বিতৰণ নাই। পৰীক্ষা: পাঁচটা ভিন্ন বল দুটা বাকচত 32 পদ্ধতিত পৰে।")

R[52] = (
 "6P2 = 6 x 5 = 30. 15 is 6C2, which counts each pair once instead of twice, 60 doubles the answer, and 720 is 6!. "
 "Check: 6P2 equals 30 ordered pairs.",
 "6P2 = 6 x 5 = 30। 15 হ'ল 6C2, যি প্ৰতিটো যোৰ এবাৰহে গণে, 60 উত্তৰৰ দুগুণ, আৰু 720 হ'ল 6!। পৰীক্ষা: 6P2 = 30 "
 "ক্ৰমযুক্ত যোৰ।")

R[53] = (
 "7P4 = 7 x 6 x 5 x 4 = 840. 35 is 7C4, 420 is half the permutation, and 1680 doubles it. "
 "Check: 7P4, four items in order from seven, is 840.",
 "7P4 = 7 x 6 x 5 x 4 = 840। 35 হ'ল 7C4, 420 বিন্যাসৰ আধা, আৰু 1680 তাৰ দুগুণ। পৰীক্ষা: সাতটাৰ পৰা চাৰিটা ক্ৰমত "
 "ল'লে 7P4 = 840।")

R[54] = (
 "8P3 = 8 x 7 x 6 = 336. 56 is 8C3, 168 is half the permutation, and 672 doubles it. "
 "Check: 8P3 equals 336 ordered selections.",
 "8P3 = 8 x 7 x 6 = 336। 56 হ'ল 8C3, 168 বিন্যাসৰ আধা, আৰু 672 তাৰ দুগুণ। পৰীক্ষা: 8P3 = 336 ক্ৰমযুক্ত বাছনি।")

R[55] = (
 "9P3 = 9 x 8 x 7 = 504. 84 is 9C3, 252 is half the permutation, and 1008 doubles it. "
 "Check: 9P3 equals 504 ordered selections.",
 "9P3 = 9 x 8 x 7 = 504। 84 হ'ল 9C3, 252 বিন্যাসৰ আধা, আৰু 1008 তাৰ দুগুণ। পৰীক্ষা: 9P3 = 504 ক্ৰমযুক্ত বাছনি।")

R[56] = (
 "11C2 = (11 x 10)/2 = 55. 110 is 11P2, which counts each pair twice, 27 is a wrong division, and 11 is the number "
 "itself. Check: 11C2, the number of pairs from eleven items, is 55.",
 "11C2 = (11 x 10)/2 = 55। 110 হ'ল 11P2, যি প্ৰতিটো যোৰ দুবাৰ গণে, 27 ভুল হৰণ, আৰু 11 সংখ্যাটো নিজেই। পৰীক্ষা: "
 "এঘাৰটা বস্তুৰ পৰা যোৰৰ সংখ্যা 11C2 = 55।")

R[57] = (
 "13C3 = (13 x 12 x 11)/6 = 1716/6 = 286. 1716 is 13P3 before dividing by 3!, 572 doubles the answer, and 143 halves "
 "it. Check: 13C3 equals 286.",
 "13C3 = (13 x 12 x 11)/6 = 1716/6 = 286। 1716 হ'ল 3! ৰে হৰণৰ আগৰ 13P3, 572 উত্তৰৰ দুগুণ, আৰু 143 তাৰ আধা। "
 "পৰীক্ষা: 13C3 = 286।")

R[58] = (
 "7C3 = (7 x 6 x 5)/6 = 35. 210 is 7P3, which orders the three items, 70 doubles the answer, and 17 is a wrong "
 "division. Check: 7C3, choosing three from seven without order, is 35.",
 "7C3 = (7 x 6 x 5)/6 = 35। 210 হ'ল 7P3, যি তিনিটা বস্তুক ক্ৰমত ৰাখে, 70 উত্তৰৰ দুগুণ, আৰু 17 ভুল হৰণ। পৰীক্ষা: "
 "সাতটাৰ পৰা তিনিটা ক্ৰম নধৰাকৈ বাছনি 7C3 = 35।")

R[59] = (
 "10C4 = (10 x 9 x 8 x 7)/(4 x 3 x 2 x 1) = 5040/24 = 210. 5040 is 10P4 before dividing by 4!, 420 doubles the answer, "
 "and 105 halves it. Check: 10C4 equals 210.",
 "10C4 = (10 x 9 x 8 x 7)/(4 x 3 x 2 x 1) = 5040/24 = 210। 5040 হ'ল 4! ৰে হৰণৰ আগৰ 10P4, 420 উত্তৰৰ দুগুণ, আৰু "
 "105 তাৰ আধা। পৰীক্ষা: 10C4 = 210।")

R[60] = (
 "6C2 = (6 x 5)/2 = 15. 30 is 6P2, which counts each pair in both orders, 7 is one more than the number itself, and 6 "
 "is the number itself. Check: 6C2, the number of pairs from six items, is 15.",
 "6C2 = (6 x 5)/2 = 15। 30 হ'ল 6P2, যি প্ৰতিটো যোৰ দুয়ো ক্ৰমত গণে, 7 সংখ্যাটোতকৈ এটা বেছি, আৰু 6 সংখ্যাটো নিজেই। "
 "পৰীক্ষা: ছটা বস্তুৰ পৰা যোৰৰ সংখ্যা 6C2 = 15।")

R[61] = (
 "MISSISSIPPI has eleven letters: M once, I four times, S four times and P twice, so the arrangements are "
 "11!/(4! x 4! x 2!) = 39916800/1152 = 34650. 39916800 is 11! with no division, 69300 divides by 4! only once, and "
 "17325 halves the answer. Check: MISSISSIPPI can be arranged in 34650 distinct ways.",
 "MISSISSIPPI শব্দত এঘাৰটা আখৰ: M এবাৰ, I চাৰিবাৰ, S চাৰিবাৰ আৰু P দুবাৰ, গতিকে বিন্যাস 11!/(4! x 4! x 2!) = "
 "39916800/1152 = 34650। 39916800 কোনো হৰণ নকৰা 11!, 69300 এ কেৱল এবাৰ 4! ৰে হৰণ কৰে, আৰু 17325 এ উত্তৰ আধা কৰে। "
 "পৰীক্ষা: MISSISSIPPI 34650 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[62] = (
 "LETTER has six letters with T twice and E twice, so the arrangements are 6!/(2! x 2!) = 720/4 = 180. 720 is 6! with "
 "no division, 360 divides by only one repeat, and 90 halves the answer again. "
 "Check: LETTER can be arranged in 180 distinct ways.",
 "LETTER শব্দত ছটা আখৰ, T দুবাৰ আৰু E দুবাৰ, গতিকে বিন্যাস 6!/(2! x 2!) = 720/4 = 180। 720 কোনো হৰণ নকৰা 6!, 360 এ "
 "কেৱল এটা পুনৰাবৃত্তিৰে হৰণ কৰে, আৰু 90 এ উত্তৰক পুনৰ আধা কৰে। পৰীক্ষা: LETTER 180 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[63] = (
 "HAPPY has five letters with P twice, so the arrangements are 5!/2! = 120/2 = 60. 120 is 5! with no division, 30 "
 "divides by 2! twice, and 24 is 4!. Check: HAPPY can be arranged in 60 distinct ways.",
 "HAPPY শব্দত পাঁচটা আখৰ, P দুবাৰ, গতিকে বিন্যাস 5!/2! = 120/2 = 60। 120 কোনো হৰণ নকৰা 5!, 30 এ 2! ৰে দুবাৰ হৰণ "
 "কৰে, আৰু 24 হ'ল 4!। পৰীক্ষা: HAPPY 60 ভিন্ন পদ্ধতিত সজাব পাৰি।")

X[52] = ("The product has two factors because two items are taken, and each factor is one less than the one before.")
X[53] = ("Four factors are multiplied because four of the seven items are taken, one fewer at each step.")
X[54] = ("Three factors appear because three of the eight items are taken, each one lower than the last.")
X[55] = ("Three factors appear because three of the nine items are taken, counting down from nine.")
X[57] = ("The numerator is 13P3 and the denominator is 3!, the number of orders in which three chosen items can appear.")
T[50] = ("অৰ্থাৎ 81 টা ভিন্ন বিতৰণ সম্ভৱ, য'ত কোনো বাকচ খালী থাকিলেও সমস্যা নাই।")
T[52] = ("দুটা উৎপাদক আছে কাৰণ দুটা বস্তু লোৱা হয়, আৰু প্ৰতিটো উৎপাদক আগৰটোতকৈ এটা কম।")
T[53] = ("চাৰিটা উৎপাদক গুণ কৰা হয়, কাৰণ সাতটাৰ পৰা চাৰিটা লোৱা হয়, প্ৰতি পদক্ষেপতে এটা কমি যায়।")
T[54] = ("তিনিটা উৎপাদক, কাৰণ আঠটাৰ পৰা তিনিটা লোৱা হয়, নাই নাই কমি যায়।")
T[55] = ("তিনিটা উৎপাদক, কাৰণ নটাৰ পৰা তিনিটা লোৱা হয়, নটৰ পৰা আৰম্ভ কৰি।")
T[56] = ("গতিকে হৰ 2! = 2, যি প্ৰতিটো যোৰৰ দুয়ো ক্ৰমক এটা কৰি দিয়ে।")
T[57] = ("লৱ 13P3 আৰু হৰ 3!, অৰ্থাৎ বাছনি কৰা তিনিটা বস্তুৰ ক্ৰমৰ সংখ্যা।")
T[58] = ("গতিকে 3! = 6 ৰে হৰণ কৰিলে ক্ৰম বাদ পৰে আৰু কেৱল বাছনিখিনি থাকে।")
T[60] = ("গতিকে 2! = 2 ৰে হৰণ কৰিলে যোৰৰ ক্ৰম বাদ পৰে, কাৰণ AB আৰু BA একেই যোৰ।")
