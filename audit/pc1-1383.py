"""Permutation and combination, batch 1383, rows 0-31."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[63] = ("Find the number of distinct arrangements of the letters of the word HAPPY.",
 "HAPPY শব্দটোৰ আখৰবোৰেৰে গঠন কৰিব পৰা ভিন্ন বিন্যাসৰ সংখ্যা নিৰ্ণয় কৰা।",
 [("120", "120"), ("30", "30"), ("60", "60"), ("24", "24")], 2)

R[0] = (
 "Choosing a group without caring about the order is a combination, so the count is 8C3 = (8 x 7 x 6)/(3 x 2 x 1) = 56. "
 "336 is 8P3, which treats the same three people in a different order as a different group, 24 is 4! and has no role "
 "here, and 120 is 5!, the arrangements of five people. "
 "Check: three persons can be chosen from eight in 56 ways.",
 "ক্রম নধৰাকৈ দল বাছনি কৰাটো সংযোগ, গতিকে গণনা 8C3 = (8 x 7 x 6)/(3 x 2 x 1) = 56। 336 হ'ল 8P3, যি একেই তিনিজন মানুহৰ "
 "বেলেগ ক্ৰমক বেলেগ দল বুলি ধৰে, 24 হ'ল 4! যাৰ ইয়াত ভূমিকা নাই, আৰু 120 হ'ল 5!, পাঁচজনৰ বিন্যাস। পৰীক্ষা: আঠজনৰ "
 "পৰা তিনিজন 56 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[1] = (
 "The word APPLE has five letters with P repeated twice, so the arrangements are 5!/2! = 120/2 = 60. 120 is 5! without "
 "dividing by the repeated P, 24 is 4!, and 30 would halve the answer once more as if a second letter repeated. "
 "Check: APPLE can be arranged in 60 distinct ways.",
 "APPLE শব্দত পাঁচটা আখৰ আৰু P দুবাৰ, গতিকে বিন্যাস 5!/2! = 120/2 = 60। 120 হ'ল P ৰ পুনৰাবৃত্তিৰে হৰণ নকৰা 5!, 24 হ'ল "
 "4!, আৰু 30 এ উত্তৰক পুনৰ আধা কৰে যেন আন এটা আখৰো দুবাৰ আছে। পৰীক্ষা: APPLE 60 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[2] = (
 "A permutation counts ordered selections, so 7P3 = 7 x 6 x 5 = 210. 35 is 7C3, the unordered count, 105 is half of the "
 "permutation, and 420 is twice it. "
 "Check: 7P3, the ordered selections of three from seven, equals 210.",
 "বিন্যাসত ক্ৰম গণ্য হয়, গতিকে 7P3 = 7 x 6 x 5 = 210। 35 হ'ল 7C3, ক্ৰম নধৰা গণনা, 105 বিন্যাসৰ আধা, আৰু 420 তাৰ "
 "দুগুণ। পৰীক্ষা: সাতটাৰ পৰা তিনিটাৰ ক্ৰমযুক্ত বাছনি 7P3 = 210।")

R[3] = (
 "8P2 = 8 x 7 = 56. 28 is 8C2, which forgets that the two chosen items can swap places, 112 is twice the answer, and "
 "40320 is 8!, the arrangement of all eight. "
 "Check: 8P2 equals 56 ordered pairs.",
 "8P2 = 8 x 7 = 56। 28 হ'ল 8C2, যি বাছনি কৰা দুটাৰ স্থান সলনি হ'ব পৰা কথা পাহৰে, 112 উত্তৰৰ দুগুণ, আৰু 40320 হ'ল "
 "8!, আটাইকেইটাৰ বিন্যাস। পৰীক্ষা: 8P2 = 56 ক্ৰমযুক্ত যোৰ।")

R[4] = (
 "9P4 = 9 x 8 x 7 x 6 = 3024. 126 is 9C4, 6048 is twice the permutation, and 1512 is half of it. "
 "Check: 9P4, four items taken in order from nine, is 3024.",
 "9P4 = 9 x 8 x 7 x 6 = 3024। 126 হ'ল 9C4, 6048 বিন্যাসৰ দুগুণ, আৰু 1512 তাৰ আধা। পৰীক্ষা: নটাৰ পৰা চাৰিটা ক্ৰমত "
 "ল'লে 9P4 = 3024।")

R[5] = (
 "6P3 = 6 x 5 x 4 = 120. 20 is 6C3, 60 is half the permutation, and 240 is twice it. "
 "Check: 6P3, the ordered selections of three from six, equals 120.",
 "6P3 = 6 x 5 x 4 = 120। 20 হ'ল 6C3, 60 বিন্যাসৰ আধা, আৰু 240 তাৰ দুগুণ। পৰীক্ষা: ছটাৰ পৰা তিনিটাৰ ক্ৰমযুক্ত বাছনি "
 "6P3 = 120।")

R[6] = (
 "10P2 = 10 x 9 = 90. 45 is 10C2, 180 is twice the answer, and 3628800 is 10!, the arrangement of all ten. "
 "Check: 10P2 equals 90 ordered pairs.",
 "10P2 = 10 x 9 = 90। 45 হ'ল 10C2, 180 উত্তৰৰ দুগুণ, আৰু 3628800 হ'ল 10!, দহোটাৰ বিন্যাস। পৰীক্ষা: 10P2 = 90 "
 "ক্ৰমযুক্ত যোৰ।")

R[7] = (
 "10C3 = (10 x 9 x 8)/(3 x 2 x 1) = 720/6 = 120. 720 is the numerator 10P3 before dividing by 3!, 240 is twice the "
 "combination, and 60 is half of it. "
 "Check: 10C3, choosing three from ten without order, is 120.",
 "10C3 = (10 x 9 x 8)/(3 x 2 x 1) = 720/6 = 120। 720 হ'ল 3! ৰে হৰণৰ আগৰ লৱ 10P3, 240 সংযোগৰ দুগুণ, আৰু 60 তাৰ "
 "আধা। পৰীক্ষা: দহটাৰ পৰা তিনিটা ক্ৰম নধৰাকৈ বাছনি 10C3 = 120।")

R[8] = (
 "12C4 = (12 x 11 x 10 x 9)/(4 x 3 x 2 x 1) = 11880/24 = 495. 11880 is 12P4 before dividing by 4!, 990 is twice the "
 "combination, and 247 is a wrong division. "
 "Check: 12C4 equals 495.",
 "12C4 = (12 x 11 x 10 x 9)/(4 x 3 x 2 x 1) = 11880/24 = 495। 11880 হ'ল 4! ৰে হৰণৰ আগৰ 12P4, 990 সংযোগৰ দুগুণ, আৰু "
 "247 ভুল হৰণ। পৰীক্ষা: 12C4 = 495।")

R[9] = (
 "9C2 = (9 x 8)/(2 x 1) = 72/2 = 36. 72 is 9P2, which counts each pair twice, 18 is half the combination, and 9 is the "
 "number itself. Check: 9C2, the number of pairs from nine items, is 36.",
 "9C2 = (9 x 8)/(2 x 1) = 72/2 = 36। 72 হ'ল 9P2, যি প্ৰতিটো যোৰ দুবাৰ গণে, 18 সংযোগৰ আধা, আৰু 9 সংখ্যাটো নিজেই। "
 "পৰীক্ষা: নটা বস্তুৰ পৰা যোৰৰ সংখ্যা 9C2 = 36।")

R[10] = (
 "15C3 = (15 x 14 x 13)/(3 x 2 x 1) = 2730/6 = 455. 2730 is 15P3 before dividing by 3!, 910 is twice the combination, "
 "and 227 is a wrong division. "
 "Check: 15C3 equals 455.",
 "15C3 = (15 x 14 x 13)/(3 x 2 x 1) = 2730/6 = 455। 2730 হ'ল 3! ৰে হৰণৰ আগৰ 15P3, 910 সংযোগৰ দুগুণ, আৰু 227 ভুল "
 "হৰণ। পৰীক্ষা: 15C3 = 455।")

R[11] = (
 "8C5 is the same as 8C3, because choosing five to take is choosing three to leave: (8 x 7 x 6)/6 = 56. 6720 is 8P5, "
 "112 is twice the answer, and 28 is 8C2. "
 "Check: 8C5, which equals 8C3, is 56.",
 "8C5 = 8C3, কাৰণ পাঁচটা লোৱাটো তিনিটা এৰাটোৱেই: (8 x 7 x 6)/6 = 56। 6720 হ'ল 8P5, 112 উত্তৰৰ দুগুণ, আৰু 28 হ'ল "
 "8C2। পৰীক্ষা: 8C5, অৰ্থাৎ 8C3, = 56।")

R[12] = (
 "LEVEL has five letters with L twice and E twice, so the arrangements are 5!/(2! x 2!) = 120/4 = 30. 120 is 5! without "
 "any division, 60 divides by only one of the repeats, and 15 halves the answer once too often. "
 "Check: LEVEL can be arranged in 30 distinct ways.",
 "LEVEL শব্দত পাঁচটা আখৰ, L দুবাৰ আৰু E দুবাৰ, গতিকে বিন্যাস 5!/(2! x 2!) = 120/4 = 30। 120 কোনো হৰণ নকৰা 5!, 60 এ "
 "কেৱল এটা পুনৰাবৃত্তিৰে হৰণ কৰে, আৰু 15 এ উত্তৰক এটা বেছিকৈ আধা কৰে। পৰীক্ষা: LEVEL 30 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[13] = (
 "BANANA has six letters: B once, A three times and N twice, so the arrangements are 6!/(3! x 2!) = 720/12 = 60. 720 is "
 "6! with no division, 120 divides by 3! only, and 30 halves the answer once more. "
 "Check: BANANA can be arranged in 60 distinct ways.",
 "BANANA শব্দত ছটা আখৰ: B এবাৰ, A তিনিবাৰ আৰু N দুবাৰ, গতিকে বিন্যাস 6!/(3! x 2!) = 720/12 = 60। 720 কোনো হৰণ নকৰা "
 "6!, 120 এ কেৱল 3! ৰে হৰণ কৰে, আৰু 30 এ উত্তৰক পুনৰ আধা কৰে। পৰীক্ষা: BANANA 60 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[14] = (
 "ASSAM has five letters with A twice and S twice, so the arrangements are 5!/(2! x 2!) = 120/4 = 30. 120 is 5! with no "
 "division, 60 divides by only one repeat, and 15 halves the answer again. "
 "Check: ASSAM can be arranged in 30 distinct ways.",
 "ASSAM শব্দত পাঁচটা আখৰ, A দুবাৰ আৰু S দুবাৰ, গতিকে বিন্যাস 5!/(2! x 2!) = 120/4 = 30। 120 কোনো হৰণ নকৰা 5!, 60 এ "
 "কেৱল এটা পুনৰাবৃত্তিৰে হৰণ কৰে, আৰু 15 এ উত্তৰক পুনৰ আধা কৰে। পৰীক্ষা: ASSAM 30 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[15] = (
 "INDIA has five letters with I twice, so the arrangements are 5!/2! = 120/2 = 60. 120 is 5! with no division, 30 "
 "divides by 2! twice, and 24 is 4!. "
 "Check: INDIA can be arranged in 60 distinct ways.",
 "INDIA শব্দত পাঁচটা আখৰ, I দুবাৰ, গতিকে বিন্যাস 5!/2! = 120/2 = 60। 120 কোনো হৰণ নকৰা 5!, 30 এ 2! ৰে দুবাৰ হৰণ "
 "কৰে, আৰু 24 হ'ল 4!। পৰীক্ষা: INDIA 60 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[16] = (
 "COMMITTEE has nine letters with M, T and E each repeated twice, so the arrangements are 9!/(2! x 2! x 2!) = "
 "362880/8 = 45360. 362880 is 9! with no division, 90720 divides by only one repeat, and 22680 divides by the repeats "
 "twice over. Check: COMMITTEE can be arranged in 45360 distinct ways.",
 "COMMITTEE শব্দত নটা আখৰ, M, T আৰু E প্ৰতিটো দুবাৰ, গতিকে বিন্যাস 9!/(2! x 2! x 2!) = 362880/8 = 45360। 362880 "
 "কোনো হৰণ নকৰা 9!, 90720 এ কেৱল এটা পুনৰাবৃত্তিৰে হৰণ কৰে, আৰু 22680 এ পুনৰাবৃত্তিবোৰ দুবাৰ হৰণ কৰে। পৰীক্ষা: "
 "COMMITTEE 45360 ভিন্ন পদ্ধতিত সজাব পাৰি।")

R[17] = (
 "A committee is a set, so the order of the three members does not matter: 10C3 = (10 x 9 x 8)/6 = 120. 720 is 10P3, "
 "which seats the three in order, 240 is twice the answer, and 60 is half of it. "
 "Check: a committee of three can be chosen from ten people in 120 ways.",
 "সমিতি এটা সংহতি, গতিকে তিনি সদস্যৰ ক্ৰমত নিমিলে: 10C3 = (10 x 9 x 8)/6 = 120। 720 হ'ল 10P3, যি তিনি জনক ক্ৰমত "
 "বহুৱায়, 240 উত্তৰৰ দুগুণ, আৰু 60 তাৰ আধা। পৰীক্ষা: দহজনৰ পৰা তিনি সদস্যৰ সমিতি 120 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[18] = (
 "The number of committees is 12C5 = 12C7 = (12 x 11 x 10 x 9 x 8)/(5 x 4 x 3 x 2 x 1) = 95040/120 = 792. 95040 is "
 "12P5 before dividing by 5!, 1584 is twice the answer, and 396 is half of it. "
 "Check: five members can be chosen from twelve people in 792 ways.",
 "সমিতিৰ সংখ্যা 12C5 = 12C7 = (12 x 11 x 10 x 9 x 8)/(5 x 4 x 3 x 2 x 1) = 95040/120 = 792। 95040 হ'ল 5! ৰে হৰণৰ "
 "আগৰ 12P5, 1584 উত্তৰৰ দুগুণ, আৰু 396 তাৰ আধা। পৰীক্ষা: বাৰজনৰ পৰা পাঁচজনৰ সমিতি 792 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[19] = (
 "The count is 8C4 = (8 x 7 x 6 x 5)/(4 x 3 x 2 x 1) = 1680/24 = 70. 1680 is 8P4 before dividing by 4!, 140 is twice "
 "the answer, and 35 is half of it. "
 "Check: a committee of four can be chosen from eight people in 70 ways.",
 "গণনা 8C4 = (8 x 7 x 6 x 5)/(4 x 3 x 2 x 1) = 1680/24 = 70। 1680 হ'ল 4! ৰে হৰণৰ আগৰ 8P4, 140 উত্তৰৰ দুগুণ, আৰু "
 "35 তাৰ আধা। পৰীক্ষা: আঠজনৰ পৰা চাৰিজনৰ সমিতি 70 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[20] = (
 "The number of pairs is 15C2 = (15 x 14)/2 = 105. 210 is 15P2, which counts each pair in both orders, 52 is a wrong "
 "division, and 15 is the number of people. "
 "Check: two members can be chosen from fifteen people in 105 ways.",
 "যোৰৰ সংখ্যা 15C2 = (15 x 14)/2 = 105। 210 হ'ল 15P2, যি প্ৰতিটো যোৰ দুয়ো ক্ৰমত গণে, 52 ভুল হৰণ, আৰু 15 মানুহৰ "
 "সংখ্যা। পৰীক্ষা: পোন্ধৰজনৰ পৰা দুজন সদস্য 105 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[21] = (
 "The count is 9C3 = (9 x 8 x 7)/6 = 84. 504 is 9P3, which orders the three members, 168 is twice the answer, and 42 is "
 "half of it. Check: a committee of three can be chosen from nine people in 84 ways.",
 "গণনা 9C3 = (9 x 8 x 7)/6 = 84। 504 হ'ল 9P3, যি তিনি সদস্যক ক্ৰমত ৰাখে, 168 উত্তৰৰ দুগুণ, আৰু 42 তাৰ আধা। "
 "পৰীক্ষা: নজনৰ পৰা তিনি সদস্যৰ সমিতি 84 পদ্ধতিত বাছনি কৰিব পাৰি।")

R[22] = (
 "In a circle only the order round the table matters, so one person is fixed and the rest are arranged: (5 - 1)! = "
 "4! = 24. 120 is 5!, the count if the seats were in a row, 48 is twice the answer, and 12 is half of it. "
 "Check: five people can sit round a circular table in 24 ways.",
 "বৃত্তত কেৱল মেজৰ চাৰিওফালে ক্ৰমটো গণ্য, গতিকে এজনক স্থিৰ কৰি বাকীসকলক সজোৱা হয়: (5 - 1)! = 4! = 24। 120 হ'ল 5!, "
 "শাৰীত বহিলে যি গণনা হয়, 48 উত্তৰৰ দুগুণ, আৰু 12 তাৰ আধা। পৰীক্ষা: পাঁচজনে বৃত্তাকাৰ মেজত 24 পদ্ধতিত বহিব পাৰে।")

R[23] = (
 "Fixing one person leaves five to arrange round the table, so the count is (6 - 1)! = 5! = 120. 720 is 6!, the "
 "straight-line count, 240 is twice the answer, and 60 is half of it. "
 "Check: six people can sit round a circular table in 120 ways.",
 "এজনক স্থিৰ কৰিলে পাঁচজন সজাব লাগে, গতিকে গণনা (6 - 1)! = 5! = 120। 720 হ'ল 6!, শাৰীৰ গণনা, 240 উত্তৰৰ দুগুণ, "
 "আৰু 60 তাৰ আধা। পৰীক্ষা: ছজনে বৃত্তাকাৰ মেজত 120 পদ্ধতিত বহিব পাৰে।")

R[24] = (
 "The circular count is (7 - 1)! = 6! = 720. 5040 is 7!, which treats rotations as different, 1440 is twice the answer, "
 "and 360 is half of it. Check: seven people can sit round a circular table in 720 ways.",
 "বৃত্তাকাৰ গণনা (7 - 1)! = 6! = 720। 5040 হ'ল 7!, যি ঘূৰ্ণনক বেলেগ বুলি ধৰে, 1440 উত্তৰৰ দুগুণ, আৰু 360 তাৰ আধা। "
 "পৰীক্ষা: সাতজনে বৃত্তাকাৰ মেজত 720 পদ্ধতিত বহিব পাৰে।")

R[25] = (
 "The count is (8 - 1)! = 7! = 5040. 40320 is 8!, the row arrangement, 10080 is twice the answer, and 2520 is half of "
 "it. Check: eight people can sit round a circular table in 5040 ways.",
 "গণনা (8 - 1)! = 7! = 5040। 40320 হ'ল 8!, শাৰীৰ বিন্যাস, 10080 উত্তৰৰ দুগুণ, আৰু 2520 তাৰ আধা। পৰীক্ষা: আঠজনে "
 "বৃত্তাকাৰ মেজত 5040 পদ্ধতিত বহিব পাৰে।")

R[26] = (
 "Each handshake joins two people, so the count is the number of pairs: 10C2 = (10 x 9)/2 = 45. 90 is 10P2, which counts "
 "every handshake twice, 100 is the square of 10, and 11 is one more than the number of people. "
 "Check: ten people shake hands 45 times in all.",
 "প্ৰতিটো হাত মিলোৱাই দুজনক জোৰে, গতিকে গণনা যোৰৰ সংখ্যা: 10C2 = (10 x 9)/2 = 45। 90 হ'ল 10P2, যি প্ৰতিটো হাত মিলোৱা "
 "দুবাৰ গণে, 100 দহৰ বৰ্গ, আৰু 11 মানুহৰ সংখ্যাতকৈ এটা বেছি। পৰীক্ষা: দহজনে মুঠতে 45 বাৰ হাত মিলায়।")

R[27] = (
 "The handshakes are the pairs of twelve people: 12C2 = (12 x 11)/2 = 66. 132 is 12P2, which double counts, 144 is the "
 "square of 12, and 13 is one more than the number of people. "
 "Check: twelve people shake hands 66 times.",
 "হাত মিলোৱা মানে বাৰজনৰ যোৰ: 12C2 = (12 x 11)/2 = 66। 132 হ'ল 12P2, যি দুবাৰ গণে, 144 বাৰৰ বৰ্গ, আৰু 13 মানুহৰ "
 "সংখ্যাতকৈ এটা বেছি। পৰীক্ষা: বাৰজনে 66 বাৰ হাত মিলায়।")

R[28] = (
 "The count is 15C2 = (15 x 14)/2 = 105. 210 is 15P2 with the double count, 225 is the square of 15, and 16 is one more "
 "than the number of people. "
 "Check: fifteen people shake hands 105 times.",
 "গণনা 15C2 = (15 x 14)/2 = 105। 210 হ'ল দুবাৰ গণা 15P2, 225 পোন্ধৰৰ বৰ্গ, আৰু 16 মানুহৰ সংখ্যাতকৈ এটা বেছি। "
 "পৰীক্ষা: পোন্ধৰজনে 105 বাৰ হাত মিলায়।")

R[29] = (
 "The count is 20C2 = (20 x 19)/2 = 190. 380 is 20P2, which counts each pair twice, 400 is the square of 20, and 21 is "
 "one more than the number of people. "
 "Check: twenty people shake hands 190 times.",
 "গণনা 20C2 = (20 x 19)/2 = 190। 380 হ'ল 20P2, যি প্ৰতিটো যোৰ দুবাৰ গণে, 400 বিশৰ বৰ্গ, আৰু 21 মানুহৰ সংখ্যাতকৈ এটা "
 "বেছি। পৰীক্ষা: বিশজনে 190 বাৰ হাত মিলায়।")

R[30] = (
 "The count is 8C2 = (8 x 7)/2 = 28. 56 is 8P2, which counts both orders of each pair, 64 is the square of 8, and 9 is "
 "one more than the number of people. "
 "Check: eight people shake hands 28 times.",
 "গণনা 8C2 = (8 x 7)/2 = 28। 56 হ'ল 8P2, যি প্ৰতিটো যোৰৰ দুয়ো ক্ৰম গণে, 64 আঠৰ বৰ্গ, আৰু 9 মানুহৰ সংখ্যাতকৈ এটা "
 "বেছি। পৰীক্ষা: আঠজনে 28 বাৰ হাত মিলায়।")

R[31] = (
 "The hundreds place can take any of 5 digits, then the tens any of the 4 left, then the units any of the 3 left: "
 "5 x 4 x 3 = 60. 125 is 5 cubed, which allows repetition, 10 is 5 + 5 and 120 is 5!, the arrangement of five digits. "
 "Check: 5 distinct digits give 60 three-digit numbers without repetition.",
 "শতকৰ ঠাইত 5 টা অংকৰ যিকোনো এটা, তাৰ পিছত দহকত বাকী 4 ৰ এটা, তাৰ পিছত এককত বাকী 3 ৰ এটা: 5 x 4 x 3 = 60। 125 হ'ল "
 "5 ৰ ঘন, যি পুনৰাবৃত্তি অনুমতি দিয়ে, 10 হ'ল 5 + 5, আৰু 120 হ'ল 5!, পাঁচটা অংকৰ বিন্যাস। পৰীক্ষা: 5 টা ভিন্ন "
 "অংকৰ পৰা পুনৰাবৃত্তি নোহোৱাকৈ 60 টা তিনিঅংকৰ সংখ্যা হয়।")

X[5] = ("The product stops after three factors because only three of the six items are chosen, each step using one fewer.")
X[6] = ("Only two factors are needed because two items are chosen, and the second factor is one less than the first.")
T[4] = ("গতিকে লৱত চাৰিটা ক্ৰমিক সংখ্যা আৰু হৰত 4! থাকে, যি প্ৰতিটো বাছনিক 24 টা ক্ৰমৰ পৰা এটা কৰি দিয়ে।")
T[5] = ("গুণফল তিনিটা উৎপাদকত ৰয়, কাৰণ ছটাৰ পৰা কেৱল তিনিটা বাছনি কৰা হয়, প্ৰতি পদক্ষেপতে এটা কমি যায়।")
T[6] = ("কেৱল দুটা উৎপাদক লাগে, কাৰণ দুটা বস্তু বাছনি কৰা হয়, আৰু দ্বিতীয় উৎপাদক প্ৰথমটোতকৈ এটা কম।")
T[10] = ("গতিকে 3! = 6 ৰে হৰণ কৰিলে ক্ৰম বাদ পৰে আৰু কেৱল বাছনিখিনি থাকে।")
T[11] = ("এই সমতা সূত্ৰ nCr = nC(n-r) ৰ পৰা পোৱা যায়, যি গণনাটো সৰল কৰি তোলে।")
T[24] = ("ইয়াত ঘূৰ্ণনক একেই বিন্যাস ধৰা হয়, কাৰণ মেজ ঘূৰালে কাৰো স্থান সলনি নহয়।")
T[25] = ("আটাইকেইটা আসন একে, গতিকে এজনক স্থিৰ কৰিলে বাকী সাতজনৰ ক্ৰমেই গণ্য হয়।")
T[27] = ("প্ৰতিজন মানুহে বাকী এঘাৰজনৰ লগত হাত মিলায়, কিন্তু প্ৰতিটো মিলন দুজনৰ মাজত হোৱা বাবে আধা কৰিব লাগে।")
T[28] = ("পোন্ধৰজনে চৈধ্যজনৰ লগত হাত মিলালে মুঠ 210 হয়, কিন্তু প্ৰতিটো মিলন দুবাৰ গণা হয়।")
T[29] = ("বিশজনে উনৈশজনৰ লগত হাত মিলালে 380 হয়, কিন্তু প্ৰতিটো মিলন দুজনৰ মাজত, গতিকে আধা কৰিলে 190।")
T[30] = ("আঠজনে সাতজনৰ লগত হাত মিলালে 56 হয়, কিন্তু প্ৰতিটো মিলন দুবাৰ গণা হয়, গতিকে 28।")
