"""Permutation and combination, batch 1383, rows 64-94."""
R = {}
T = {}
X = {}
S = {}
N = {}

R[64] = (
 "BALLOON has seven letters with L twice and O twice, so the arrangements are 7!/(2! x 2!) = 5040/4 = 1260. 5040 is 7! "
 "with no division, 2520 divides by only one repeat, and 630 halves the answer again. "
 "Check: BALLOON can be arranged in 1260 distinct ways.",
 "BALLOON শব্দত সাতটা আখৰ, L দুবাৰ আৰু O দুবাৰ, গতিকে বিন্যাস 7!/(2! x 2!) = 5040/4 = 1260। 5040 কোনো হৰণ নকৰা 7!, "
 "2520 এ কেৱল এটা পুনৰাবৃত্তিৰে হৰণ কৰে, আৰু 630 এ উত্তৰক পুনৰ আধা কৰে। পৰীক্ষা: BALLOON 1260 ভিন্ন পদ্ধতিত সজাব "
 "পাৰি।")

R[65] = (
 "The number of pairs is 14C2 = (14 x 13)/2 = 91. 182 is 14P2, which counts each pair twice, 45 is 10C2, and 14 is the "
 "number of people. Check: two members can be chosen from fourteen people in 91 ways.",
 "যোৰৰ সংখ্যা 14C2 = (14 x 13)/2 = 91। 182 হ'ল 14P2, যি প্ৰতিটো যোৰ দুবাৰ গণে, 45 হ'ল 10C2, আৰু 14 মানুহৰ সংখ্যা। "
 "পৰীক্ষা: চৈধ্যজনৰ পৰা দুজন সদস্য 91 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[66] = (
 "The count is 20C3 = (20 x 19 x 18)/6 = 6840/6 = 1140. 6840 is 20P3 before dividing by 3!, 2280 doubles the answer, "
 "and 570 halves it. Check: three members can be chosen from twenty people in 1140 ways.",
 "গণনা 20C3 = (20 x 19 x 18)/6 = 6840/6 = 1140। 6840 হ'ল 3! ৰে হৰণৰ আগৰ 20P3, 2280 উত্তৰৰ দুগুণ, আৰু 570 তাৰ "
 "আধা। পৰীক্ষা: বিশজনৰ পৰা তিনি সদস্য 1140 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[67] = (
 "The count is 11C4 = (11 x 10 x 9 x 8)/24 = 7920/24 = 330. 7920 is 11P4 before dividing by 4!, 660 doubles the "
 "answer, and 165 halves it. Check: four members can be chosen from eleven people in 330 ways.",
 "গণনা 11C4 = (11 x 10 x 9 x 8)/24 = 7920/24 = 330। 7920 হ'ল 4! ৰে হৰণৰ আগৰ 11P4, 660 উত্তৰৰ দুগুণ, আৰু 165 তাৰ "
 "আধা। পৰীক্ষা: এঘাৰজনৰ পৰা চাৰিজন সদস্য 330 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[68] = (
 "The circular count is (9 - 1)! = 8! = 40320. 362880 is 9!, the row arrangement, 80640 doubles the answer, and 20160 "
 "halves it. Check: nine people can sit round a circular table in 40320 ways.",
 "বৃত্তাকাৰ গণনা (9 - 1)! = 8! = 40320। 362880 হ'ল 9!, শাৰীৰ বিন্যাস, 80640 উত্তৰৰ দুগুণ, আৰু 20160 তাৰ আধা। "
 "পৰীক্ষা: নজনে বৃত্তাকাৰ মেজত 40320 পদ্ধতিত বহিব পাৰে।")

R[69] = (
 "The count is (10 - 1)! = 9! = 362880. 3628800 is 10!, which counts the ten rotations as different, 725760 doubles "
 "the answer, and 181440 halves it. Check: ten people can sit round a circular table in 362880 ways.",
 "গণনা (10 - 1)! = 9! = 362880। 3628800 হ'ল 10!, যি দহটা ঘূৰ্ণনক বেলেগ বুলি গণে, 725760 উত্তৰৰ দুগুণ, আৰু 181440 তাৰ "
 "আধা। পৰীক্ষা: দহজনে বৃত্তাকাৰ মেজত 362880 পদ্ধতিত বহিব পাৰে।")

R[70] = (
 "The count is (12 - 1)! = 11! = 39916800. 479001600 is 12!, the row arrangement, 79833600 doubles the answer, and "
 "19958400 halves it. Check: twelve people can sit round a circular table in 39916800 ways.",
 "গণনা (12 - 1)! = 11! = 39916800। 479001600 হ'ল 12!, শাৰীৰ বিন্যাস, 79833600 উত্তৰৰ দুগুণ, আৰু 19958400 তাৰ "
 "আধা। পৰীক্ষা: বাৰজনে বৃত্তাকাৰ মেজত 39916800 পদ্ধতিত বহিব পাৰে।")

R[71] = (
 "The handshakes are the pairs of six people: 6C2 = (6 x 5)/2 = 15. 30 is 6P2, which counts each handshake twice, 36 is "
 "the square of 6, and 7 is one more than the number of people. "
 "Check: six people shake hands 15 times.",
 "হাত মিলোৱা মানে ছজনৰ যোৰ: 6C2 = (6 x 5)/2 = 15। 30 হ'ল 6P2, যি প্ৰতিটো মিলন দুবাৰ গণে, 36 ছৰ বৰ্গ, আৰু 7 "
 "মানুহৰ সংখ্যাতকৈ এটা বেছি। পৰীক্ষা: ছজনে 15 বাৰ হাত মিলায়।")

R[72] = (
 "The count is 9C2 = (9 x 8)/2 = 36. 72 is 9P2 with the double count, 81 is the square of 9, and 10 is one more than "
 "the number of people. Check: nine people shake hands 36 times.",
 "গণনা 9C2 = (9 x 8)/2 = 36। 72 হ'ল দুবাৰ গণা 9P2, 81 নটৰ বৰ্গ, আৰু 10 মানুহৰ সংখ্যাতকৈ এটা বেছি। পৰীক্ষা: নজনে "
 "36 বাৰ হাত মিলায়।")

R[73] = (
 "The count is 11C2 = (11 x 10)/2 = 55. 110 is 11P2, which counts each pair twice, 121 is the square of 11, and 12 is "
 "one more than the number of people. Check: eleven people shake hands 55 times.",
 "গণনা 11C2 = (11 x 10)/2 = 55। 110 হ'ল 11P2, যি প্ৰতিটো যোৰ দুবাৰ গণে, 121 এঘাৰৰ বৰ্গ, আৰু 12 মানুহৰ সংখ্যাতকৈ এটা "
 "বেছি। পৰীক্ষা: এঘাৰজনে 55 বাৰ হাত মিলায়।")

R[74] = (
 "The count is 25C2 = (25 x 24)/2 = 300. 600 is 25P2 with the double count, 625 is the square of 25, and 26 is one more "
 "than the number of people. Check: twenty-five people shake hands 300 times.",
 "গণনা 25C2 = (25 x 24)/2 = 300। 600 হ'ল দুবাৰ গণা 25P2, 625 পঁচিশৰ বৰ্গ, আৰু 26 মানুহৰ সংখ্যাতকৈ এটা বেছি। "
 "পৰীক্ষা: পঁচিশজনে 300 বাৰ হাত মিলায়।")

R[75] = (
 "The tens place takes any of 8 digits and the units any of the 7 left, so the count is 8 x 7 = 56. 64 is 8 squared, "
 "which allows repetition, 28 is 8C2, and 112 doubles the answer. "
 "Check: 8 distinct digits give 56 two-digit numbers without repetition.",
 "দহকৰ ঠাইত 8 টা অংকৰ যিকোনো এটা আৰু এককত বাকী 7 ৰ এটা, গতিকে গণনা 8 x 7 = 56। 64 হ'ল 8 ৰ বৰ্গ, যি পুনৰাবৃত্তি "
 "দিয়ে, 28 হ'ল 8C2, আৰু 112 উত্তৰৰ দুগুণ। পৰীক্ষা: 8 টা ভিন্ন অংকৰ পৰা পুনৰাবৃত্তি নোহোৱাকৈ 56 টা দুঅংকৰ সংখ্যা হয়।")

R[76] = (
 "Seven vertices give 7C2 = 21 segments, and seven are sides, so the diagonals are 21 - 7 = 14. 21 is all segments, 28 "
 "doubles the answer, and 7 is the number of sides. "
 "Check: a seven-sided polygon has 14 diagonals.",
 "সাতটা শীৰ্ষবিন্দুৱে 7C2 = 21 টা ৰেখাখণ্ড দিয়ে, তাৰ সাতটা বাহু, গতিকে কৰ্ণ 21 - 7 = 14। 21 হ'ল আটাইকেইটা "
 "ৰেখাখণ্ড, 28 উত্তৰৰ দুগুণ, আৰু 7 বাহুৰ সংখ্যা। পৰীক্ষা: সাতবাহু বহুভুজৰ 14 টা কৰ্ণ থাকে।")

R[77] = (
 "Nine vertices give 9C2 = 36 segments, and nine are sides, so the diagonals are 36 - 9 = 27. 36 is all segments, 54 "
 "doubles the answer, and 9 is the number of sides. "
 "Check: a nine-sided polygon has 27 diagonals.",
 "নটা শীৰ্ষবিন্দুৱে 9C2 = 36 টা ৰেখাখণ্ড দিয়ে, তাৰ নটা বাহু, গতিকে কৰ্ণ 36 - 9 = 27। 36 হ'ল আটাইকেইটা ৰেখাখণ্ড, 54 "
 "উত্তৰৰ দুগুণ, আৰু 9 বাহুৰ সংখ্যা। পৰীক্ষা: নববাহু বহুভুজৰ 27 টা কৰ্ণ থাকে।")

R[78] = (
 "Eleven vertices give 11C2 = 55 segments, and eleven are sides, so the diagonals are 55 - 11 = 44. 55 is all segments, "
 "88 doubles the answer, and 11 is the number of sides. "
 "Check: an eleven-sided polygon has 44 diagonals.",
 "এঘাৰটা শীৰ্ষবিন্দুৱে 11C2 = 55 টা ৰেখাখণ্ড দিয়ে, তাৰ এঘাৰটা বাহু, গতিকে কৰ্ণ 55 - 11 = 44। 55 হ'ল আটাইকেইটা "
 "ৰেখাখণ্ড, 88 উত্তৰৰ দুগুণ, আৰু 11 বাহুৰ সংখ্যা। পৰীক্ষা: এঘাৰবাহু বহুভুজৰ 44 টা কৰ্ণ থাকে।")

R[79] = (
 "Each of the two balls picks one of three boxes, so the count is 3^2 = 9. 6 is 3!, the arrangements of three objects, "
 "18 doubles the answer, and 0 would mean no distribution is possible. "
 "Check: two distinct balls fall into three boxes in 9 ways.",
 "দুয়োটা বলৰ প্ৰতিটোৱে তিনি বাকচৰ এটা বাছে, গতিকে গণনা 3^2 = 9। 6 হ'ল 3!, তিনিটা বস্তুৰ বিন্যাস, 18 উত্তৰৰ দুগুণ, "
 "আৰু 0 ৰ অৰ্থ কোনো বিতৰণ সম্ভৱ নহয়। পৰীক্ষা: দুটা ভিন্ন বল তিনি বাকচত 9 পদ্ধতিত পৰে।")

R[80] = (
 "Each of the three balls has three choices, so the count is 3^3 = 27. 6 is 3!, 54 doubles the answer, and 1 would mean "
 "every ball is forced into one box. Check: three distinct balls fall into three boxes in 27 ways.",
 "তিনিওটা বলৰ প্ৰতিটোৰ তিনিটা বাছনি, গতিকে গণনা 3^3 = 27। 6 হ'ল 3!, 54 উত্তৰৰ দুগুণ, আৰু 1 ৰ অৰ্থ প্ৰতিটো বল এটা "
 "বাকচলৈ বাধ্য। পৰীক্ষা: তিনিটা ভিন্ন বল তিনি বাকচত 27 পদ্ধতিত পৰে।")

R[81] = (
 "One man is chosen from 4 and two women from 5: 4C1 x 5C2 = 4 x 10 = 40. 84 is 9C3 with the condition dropped, 80 "
 "doubles the answer, and 50 is a wrong product. "
 "Check: exactly one man and two women can be chosen in 40 ways.",
 "এজন মানুহ 4 জনৰ পৰা আৰু দুগৰাকী মহিলা 5 গৰাকীৰ পৰা: 4C1 x 5C2 = 4 x 10 = 40। 84 হ'ল চৰ্ত বাদ দিয়া 9C3, 80 উত্তৰৰ "
 "দুগুণ, আৰু 50 ভুল গুণফল। পৰীক্ষা: ঠিক এজন মানুহ আৰু দুগৰাকী মহিলা 40 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[82] = (
 "One man from 5 and one woman from 5 gives 5C1 x 5C1 = 5 x 5 = 25. 45 is 10C2 without the condition, 50 doubles the "
 "answer, and 35 is a wrong product. Check: the committee can be formed in 25 ways.",
 "5 জনৰ পৰা এজন মানুহ আৰু 5 গৰাকীৰ পৰা এগৰাকী মহিলা: 5C1 x 5C1 = 5 x 5 = 25। 45 হ'ল চৰ্ত নোহোৱা 10C2, 50 উত্তৰৰ "
 "দুগুণ, আৰু 35 ভুল গুণফল। পৰীক্ষা: সমিতিখন 25 পদ্ধতিত গঠন কৰিব পাৰি।")

R[83] = (
 "10P3 = 10 x 9 x 8 = 720. 120 is 10C3, 360 is half the permutation, and 1440 doubles it. "
 "Check: 10P3 equals 720 ordered selections.",
 "10P3 = 10 x 9 x 8 = 720। 120 হ'ল 10C3, 360 বিন্যাসৰ আধা, আৰু 1440 তাৰ দুগুণ। পৰীক্ষা: 10P3 = 720 ক্ৰমযুক্ত "
 "বাছনি।")

R[84] = (
 "9P2 = 9 x 8 = 72. 36 is 9C2, which counts each pair once, 144 doubles the answer, and 362880 is 9!. "
 "Check: 9P2 equals 72 ordered pairs.",
 "9P2 = 9 x 8 = 72। 36 হ'ল 9C2, যি প্ৰতিটো যোৰ এবাৰহে গণে, 144 উত্তৰৰ দুগুণ, আৰু 362880 হ'ল 9!। পৰীক্ষা: 9P2 = 72 "
 "ক্ৰমযুক্ত যোৰ।")

R[85] = (
 "11P3 = 11 x 10 x 9 = 990. 165 is 11C3, 495 is half the permutation, and 1980 doubles it. "
 "Check: 11P3 equals 990 ordered selections.",
 "11P3 = 11 x 10 x 9 = 990। 165 হ'ল 11C3, 495 বিন্যাসৰ আধা, আৰু 1980 তাৰ দুগুণ। পৰীক্ষা: 11P3 = 990 ক্ৰমযুক্ত "
 "বাছনি।")

R[86] = (
 "12C2 = (12 x 11)/2 = 66. 132 is 12P2, which counts each pair twice, 33 halves the answer, and 12 is the number "
 "itself. Check: 12C2, the number of pairs from twelve items, is 66.",
 "12C2 = (12 x 11)/2 = 66। 132 হ'ল 12P2, যি প্ৰতিটো যোৰ দুবাৰ গণে, 33 উত্তৰৰ আধা, আৰু 12 সংখ্যাটো নিজেই। পৰীক্ষা: "
 "বাৰটা বস্তুৰ পৰা যোৰৰ সংখ্যা 12C2 = 66।")

R[87] = (
 "14C3 = (14 x 13 x 12)/6 = 2184/6 = 364. 2184 is 14P3 before dividing by 3!, 728 doubles the answer, and 182 halves "
 "it. Check: 14C3 equals 364.",
 "14C3 = (14 x 13 x 12)/6 = 2184/6 = 364। 2184 হ'ল 3! ৰে হৰণৰ আগৰ 14P3, 728 উত্তৰৰ দুগুণ, আৰু 182 তাৰ আধা। "
 "পৰীক্ষা: 14C3 = 364।")

R[88] = (
 "9C4 = (9 x 8 x 7 x 6)/24 = 3024/24 = 126. 3024 is 9P4 before dividing by 4!, 252 doubles the answer, and 63 halves "
 "it. Check: 9C4 equals 126.",
 "9C4 = (9 x 8 x 7 x 6)/24 = 3024/24 = 126। 3024 হ'ল 4! ৰে হৰণৰ আগৰ 9P4, 252 উত্তৰৰ দুগুণ, আৰু 63 তাৰ আধা। "
 "পৰীক্ষা: 9C4 = 126।")

R[89] = (
 "STATISTICS has ten letters with S three times, T three times and I twice, so the arrangements are "
 "10!/(3! x 3! x 2!) = 3628800/72 = 50400. 3628800 is 10! with no division, 100800 divides by only one 3!, and 25200 "
 "halves the answer. Check: STATISTICS can be arranged in 50400 distinct ways.",
 "STATISTICS শব্দত দহটা আখৰ, S তিনিবাৰ, T তিনিবাৰ আৰু I দুবাৰ, গতিকে বিন্যাস 10!/(3! x 3! x 2!) = 3628800/72 = "
 "50400। 3628800 কোনো হৰণ নকৰা 10!, 100800 এ কেৱল এটা 3! ৰে হৰণ কৰে, আৰু 25200 এ উত্তৰ আধা কৰে। পৰীক্ষা: "
 "STATISTICS 50400 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[90] = (
 "SUCCESS has seven letters with S three times and C twice, so the arrangements are 7!/(3! x 2!) = 5040/12 = 420. 5040 "
 "is 7! with no division, 840 divides by 3! only, and 210 halves the answer. "
 "Check: SUCCESS can be arranged in 420 distinct ways.",
 "SUCCESS শব্দত সাতটা আখৰ, S তিনিবাৰ আৰু C দুবাৰ, গতিকে বিন্যাস 7!/(3! x 2!) = 5040/12 = 420। 5040 কোনো হৰণ নকৰা "
 "7!, 840 এ কেৱল 3! ৰে হৰণ কৰে, আৰু 210 এ উত্তৰ আধা কৰে। পৰীক্ষা: SUCCESS 420 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[91] = (
 "The count is 16C3 = (16 x 15 x 14)/6 = 3360/6 = 560. 3360 is 16P3 before dividing by 3!, 1120 doubles the answer, "
 "and 280 halves it. Check: three members can be chosen from sixteen people in 560 ways.",
 "গণনা 16C3 = (16 x 15 x 14)/6 = 3360/6 = 560। 3360 হ'ল 3! ৰে হৰণৰ আগৰ 16P3, 1120 উত্তৰৰ দুগুণ, আৰু 280 তাৰ আধা। "
 "পৰীক্ষা: ষোল্লজনৰ পৰা তিনি সদস্য 560 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[92] = (
 "The count is 13C4 = (13 x 12 x 11 x 10)/24 = 17160/24 = 715. 17160 is 13P4 before dividing by 4!, 1430 doubles the "
 "answer, and 357 is a wrong division. "
 "Check: four members can be chosen from thirteen people in 715 ways.",
 "গণনা 13C4 = (13 x 12 x 11 x 10)/24 = 17160/24 = 715। 17160 হ'ল 4! ৰে হৰণৰ আগৰ 13P4, 1430 উত্তৰৰ দুগুণ, আৰু 357 "
 "ভুল হৰণ। পৰীক্ষা: তেৰজনৰ পৰা চাৰিজন সদস্য 715 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[93] = (
 "The count is (11 - 1)! = 10! = 3628800. 39916800 is 11!, the row arrangement, 7257600 doubles the answer, and 1814400 "
 "halves it. Check: eleven people can sit round a circular table in 3628800 ways.",
 "গণনা (11 - 1)! = 10! = 3628800। 39916800 হ'ল 11!, শাৰীৰ বিন্যাস, 7257600 উত্তৰৰ দুগুণ, আৰু 1814400 তাৰ আধা। "
 "পৰীক্ষা: এঘাৰজনে বৃত্তাকাৰ মেজত 3628800 পদ্ধতিত বহিব পাৰে।")

R[94] = (
 "Twenty vertices give 20C2 = 190 segments, and twenty are sides, so the diagonals are 190 - 20 = 170. 190 is all "
 "segments, 340 doubles the answer, and 20 is the number of sides. "
 "Check: a twenty-sided polygon has 170 diagonals.",
 "বিশটা শীৰ্ষবিন্দুৱে 20C2 = 190 টা ৰেখাখণ্ড দিয়ে, তাৰ বিশটা বাহু, গতিকে কৰ্ণ 190 - 20 = 170। 190 হ'ল আটাইকেইটা "
 "ৰেখাখণ্ড, 340 উত্তৰৰ দুগুণ, আৰু 20 বাহুৰ সংখ্যা। পৰীক্ষা: বিশবাহু বহুভুজৰ 170 টা কৰ্ণ থাকে।")

X[83] = ("Three factors are used because three of the ten items are taken, counting down from ten.")
X[84] = ("Two factors appear because two items are taken, and the second is one less than the first.")
X[85] = ("Three factors are multiplied because three of the eleven items are taken, one fewer at each step.")
X[87] = ("The numerator is 14P3 and the denominator is 3!, the number of orders of the three chosen items.")
X[88] = ("The numerator is 9P4 and the denominator is 4!, the number of orders of the four chosen items.")
T[65] = ("গতিকে হৰ 2! = 2, যি প্ৰতিটো যোৰৰ দুয়ো ক্ৰমক এটা কৰি দিয়ে।")
T[68] = ("আটাইকেইটা আসন একে, গতিকে এজনক স্থিৰ কৰি বাকী আঠজনক সজালেই হয়।")
T[69] = ("মেজ ঘূৰালে কাৰো স্থান সলনি নহয়, গতিকে দহটা ঘূৰ্ণন বাদ দিব লাগে।")
T[70] = ("এজনক স্থিৰ কৰিলে বাকী এঘাৰজনৰ ক্ৰমহে গণ্য, গতিকে 11! = 39916800।")
T[72] = ("প্ৰতিটো মিলন দুজনৰ মাজত হোৱা বাবে 72 ক আধা কৰিলে 36 হয়।")
T[73] = ("এঘাৰজনে দহজনৰ লগত হাত মিলালে 110 হয়, কিন্তু প্ৰতিটো মিলন দুবাৰ গণা হয়।")
T[74] = ("পঁচিশজনে চৌবিশজনৰ লগত হাত মিলালে 600 হয়, কিন্তু প্ৰতিটো মিলন দুবাৰ গণা হয়।")
T[80] = ("অৰ্থাৎ 27 টা ভিন্ন বিতৰণ সম্ভৱ, য'ত কোনো বাকচ খালী থাকিলেও সমস্যা নাই।")
T[83] = ("তিনিটা উৎপাদক, কাৰণ দহটাৰ পৰা তিনিটা লোৱা হয়, দহৰ পৰা আৰম্ভ কৰি।")
T[84] = ("দুটা উৎপাদক, কাৰণ দুটা বস্তু লোৱা হয়, আৰু দ্বিতীয়টো প্ৰথমটোতকৈ এটা কম।")
T[85] = ("তিনিটা উৎপাদক গুণ কৰা হয়, কাৰণ এঘাৰটাৰ পৰা তিনিটা লোৱা হয়।")
T[86] = ("গতিকে হৰ 2! = 2, যি প্ৰতিটো যোৰৰ দুয়ো ক্ৰমক এটা কৰি দিয়ে।")
T[87] = ("লৱ 14P3 আৰু হৰ 3!, অৰ্থাৎ বাছনি কৰা তিনিটা বস্তুৰ ক্ৰমৰ সংখ্যা।")
T[88] = ("লৱ 9P4 আৰু হৰ 4!, অৰ্থাৎ বাছনি কৰা চাৰিটা বস্তুৰ ক্ৰমৰ সংখ্যা।")
T[93] = ("মেজ ঘূৰালে কাৰো স্থান সলনি নহয়, গতিকে এঘাৰটা ঘূৰ্ণন বাদ দিব লাগে।")
