"""Trigonometry, batch 1386, rows 0-31."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[11] = ("If sin θ = 3/5, find cos θ (θ acute).",
 "যদি sin θ = 3/5, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("3/5", "3/5"), ("5/3", "5/3"), ("1/5", "1/5"), ("4/5", "4/5")], 3)
S[12] = ("If sin θ = 5/13, find cos θ (θ acute).",
 "যদি sin θ = 5/13, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("12/13", "12/13"), ("5/13", "5/13"), ("13/5", "13/5"), ("1/13", "1/13")], 0)
S[13] = ("If sin θ = 8/17, find cos θ (θ acute).",
 "যদি sin θ = 8/17, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("15/17", "15/17"), ("8/17", "8/17"), ("17/8", "17/8"), ("1/17", "1/17")], 0)
S[14] = ("If sin θ = 7/25, find cos θ (θ acute).",
 "যদি sin θ = 7/25, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("7/25", "7/25"), ("24/25", "24/25"), ("25/7", "25/7"), ("1/25", "1/25")], 1)
S[15] = ("If sin θ = 9/41, find cos θ (θ acute).",
 "যদি sin θ = 9/41, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("9/41", "9/41"), ("41/9", "41/9"), ("40/41", "40/41"), ("1/41", "1/41")], 2)
S[23] = ("If sin θ = 3/5 and cos θ = 4/5, find tan θ.",
 "যদি sin θ = 3/5 আৰু cos θ = 4/5, তেন্তে tan θ নিৰ্ণয় কৰা।",
 [("5/3", "5/3"), ("4/5", "4/5"), ("3/5", "3/5"), ("3/4", "3/4")], 3)
S[24] = ("If sin θ = 5/13 and cos θ = 12/13, find tan θ.",
 "যদি sin θ = 5/13 আৰু cos θ = 12/13, তেন্তে tan θ নিৰ্ণয় কৰা।",
 [("5/12", "5/12"), ("13/5", "13/5"), ("12/13", "12/13"), ("5/13", "5/13")], 0)
S[25] = ("If sin θ = 8/17 and cos θ = 15/17, find tan θ.",
 "যদি sin θ = 8/17 আৰু cos θ = 15/17, তেন্তে tan θ নিৰ্ণয় কৰা।",
 [("8/15", "8/15"), ("17/8", "17/8"), ("15/17", "15/17"), ("8/17", "8/17")], 0)
S[26] = ("Evaluate: sec 30° x cos 30°.",
 "মান নিৰ্ণয় কৰা: sec 30° x cos 30°।",
 [("1/2", "1/2"), ("1", "1"), ("√3/2", "√3/2"), ("2", "2")], 1)
S[28] = ("Evaluate: tan 45° - cos 60°.",
 "মান নিৰ্ণয় কৰা: tan 45° - cos 60°।",
 [("1/2", "1/2"), ("√3/2", "√3/2"), ("2", "2"), ("1", "1")], 0)

R[0] = (
 "sin 30° is 1/2 and cos 60° is also 1/2, so the sum is 1. 1/2 is one of the two terms alone, √3/2 is cos 30°, and 0 "
 "would need the two terms to cancel. "
 "Check: sin 30° + cos 60° equals 1.",
 "sin 30° = 1/2 আৰু cos 60°ও 1/2, গতিকে যোগফল 1। 1/2 দুয়ো পদৰ এটা, √3/2 হ'ল cos 30°, আৰু 0 ৰ বাবে দুয়ো পদ "
 "কাটি যাব লাগিলেহেঁতেন। পৰীক্ষা: sin 30° + cos 60° = 1।")

R[1] = (
 "With tan θ = 3/4 the opposite side is 3, the adjacent side 4 and the hypotenuse 5, so sin θ = 3/5. 4/5 is cos θ, 3/4 "
 "repeats tan θ, and 5/3 is cosec θ. "
 "Check: for tan θ = 3/4 the sine is 3/5.",
 "tan θ = 3/4 ৰ বাবে সম্মুখ বাহু 3, সন্নিহিত বাহু 4 আৰু অতিভুজ 5, গতিকে sin θ = 3/5। 4/5 হ'ল cos θ, 3/4 এ tan θ "
 "পুনৰায় কয়, আৰু 5/3 হ'ল cosec θ। পৰীক্ষা: tan θ = 3/4 ৰ বাবে sin θ = 3/5।")

R[2] = (
 "In the 30-60-90 triangle the side opposite 30° is half the hypotenuse, so sin 30° = 1/2. √3/2 is sin 60°, 1 is sin "
 "90°, and 1/√3 is tan 30°. Check: sin 30° is 1/2.",
 "30-60-90 ত্ৰিভুজত 30° ৰ সম্মুখ বাহু অতিভুজৰ আধা, গতিকে sin 30° = 1/2। √3/2 হ'ল sin 60°, 1 হ'ল sin 90°, আৰু "
 "1/√3 হ'ল tan 30°। পৰীক্ষা: sin 30° = 1/2।")

R[3] = (
 "cos 60° is the side adjacent to 60°, which is half the hypotenuse, so the value is 1/2. √3/2 is cos 30°, 1 is cos "
 "0°, and 1/√3 is tan 30°. Check: cos 60° is 1/2.",
 "cos 60° হ'ল 60° ৰ সন্নিহিত বাহু, যি অতিভুজৰ আধা, গতিকে মান 1/2। √3/2 হ'ল cos 30°, 1 হ'ল cos 0°, আৰু 1/√3 হ'ল "
 "tan 30°। পৰীক্ষা: cos 60° = 1/2।")

R[4] = (
 "At 45° the opposite and adjacent sides are equal, so tan 45° = 1. 1/2 is sin 30°, √3/2 is sin 60°, and 1/√3 is tan "
 "30°. Check: tan 45° is 1.",
 "45° ত সম্মুখ আৰু সন্নিহিত বাহু সমান, গতিকে tan 45° = 1। 1/2 হ'ল sin 30°, √3/2 হ'ল sin 60°, আৰু 1/√3 হ'ল tan "
 "30°। পৰীক্ষা: tan 45° = 1।")

R[5] = (
 "The 45-45-90 triangle has equal legs and hypotenuse √2 times a leg, so sin 45° = 1/√2. 1/2 is sin 30°, √3/2 is sin "
 "60°, and 1 is sin 90°. Check: sin 45° is 1/√2.",
 "45-45-90 ত্ৰিভুজত দুয়ো ভুজ সমান আৰু অতিভুজ এটা ভুজৰ √2 গুণ, গতিকে sin 45° = 1/√2। 1/2 হ'ল sin 30°, √3/2 হ'ল "
 "sin 60°, আৰু 1 হ'ল sin 90°। পৰীক্ষা: sin 45° = 1/√2।")

R[6] = (
 "cos 30° is the adjacent side over the hypotenuse in the 30-60-90 triangle, that is √3/2. 1/2 is cos 60°, 1 is cos 0°, "
 "and 1/√3 is tan 30°. Check: cos 30° is √3/2.",
 "30-60-90 ত্ৰিভুজত cos 30° হ'ল সন্নিহিত বাহু ভাগ অতিভুজ, অৰ্থাৎ √3/2। 1/2 হ'ল cos 60°, 1 হ'ল cos 0°, আৰু 1/√3 "
 "হ'ল tan 30°। পৰীক্ষা: cos 30° = √3/2।")

R[7] = (
 "tan 60° is the opposite side over the adjacent side, and in the 30-60-90 triangle that ratio is √3. 1/2 is sin 30°, "
 "√3/2 is sin 60°, and 1 is tan 45°. Check: tan 60° is √3.",
 "tan 60° হ'ল সম্মুখ বাহু ভাগ সন্নিহিত বাহু, আৰু 30-60-90 ত্ৰিভুজত সেই অনুপাত √3। 1/2 হ'ল sin 30°, √3/2 হ'ল sin "
 "60°, আৰু 1 হ'ল tan 45°। পৰীক্ষা: tan 60° = √3।")

R[8] = (
 "sin 60° is the side opposite 60°, which is √3/2 of the hypotenuse. 1/2 is sin 30°, 1 is sin 90°, and 1/√3 is tan 30°. "
 "Check: sin 60° is √3/2.",
 "sin 60° হ'ল 60° ৰ সম্মুখ বাহু, যি অতিভুজৰ √3/2। 1/2 হ'ল sin 30°, 1 হ'ল sin 90°, আৰু 1/√3 হ'ল tan 30°। পৰীক্ষা: "
 "sin 60° = √3/2।")

R[9] = (
 "cos 45° equals sin 45° because the two legs of the 45-45-90 triangle are equal, so both are 1/√2. 1/2 is cos 60°, "
 "√3/2 is cos 30°, and 1 is cos 0°. Check: cos 45° is 1/√2.",
 "45-45-90 ত্ৰিভুজৰ দুয়ো ভুজ সমান হোৱা বাবে cos 45° = sin 45°, গতিকে দুয়ো 1/√2। 1/2 হ'ল cos 60°, √3/2 হ'ল cos "
 "30°, আৰু 1 হ'ল cos 0°। পৰীক্ষা: cos 45° = 1/√2।")

R[10] = (
 "tan 30° is sin 30° divided by cos 30°, that is (1/2)/(√3/2) = 1/√3. 1/2 is sin 30°, √3/2 is cos 30°, and 1 is tan "
 "45°. Check: tan 30° is 1/√3.",
 "tan 30° হ'ল sin 30° ভাগ cos 30°, অৰ্থাৎ (1/2)/(√3/2) = 1/√3। 1/2 হ'ল sin 30°, √3/2 হ'ল cos 30°, আৰু 1 হ'ল tan "
 "45°। পৰীক্ষা: tan 30° = 1/√3।")

R[11] = (
 "With sin θ = 3/5 the opposite side is 3 and the hypotenuse 5, so the adjacent side is the square root of 25 - 9 = 16, "
 "that is 4, and cos θ = 4/5. 3/5 repeats the sine, 5/3 is cosec θ, and 1/5 is a wrong ratio. "
 "Check: for sin θ = 3/5 the cosine is 4/5.",
 "sin θ = 3/5 ৰ বাবে সম্মুখ বাহু 3 আৰু অতিভুজ 5, গতিকে সন্নিহিত বাহু 25 - 9 = 16 ৰ বৰ্গমূল, অৰ্থাৎ 4, আৰু "
 "cos θ = 4/5। 3/5 এ sin θ পুনৰায় কয়, 5/3 হ'ল cosec θ, আৰু 1/5 ভুল অনুপাত। পৰীক্ষা: sin θ = 3/5 ৰ বাবে "
 "cos θ = 4/5।")

R[12] = (
 "Here the opposite side is 5 and the hypotenuse 13, so the adjacent side is the square root of 169 - 25 = 144, that is "
 "12, and cos θ = 12/13. 5/13 repeats the sine, 13/5 is cosec θ, and 1/13 is a wrong ratio. "
 "Check: for sin θ = 5/13 the cosine is 12/13.",
 "ইয়াত সম্মুখ বাহু 5 আৰু অতিভুজ 13, গতিকে সন্নিহিত বাহু 169 - 25 = 144 ৰ বৰ্গমূল, অৰ্থাৎ 12, আৰু cos θ = 12/13। "
 "5/13 এ sin θ পুনৰায় কয়, 13/5 হ'ল cosec θ, আৰু 1/13 ভুল অনুপাত। পৰীক্ষা: sin θ = 5/13 ৰ বাবে cos θ = 12/13।")

R[13] = (
 "The opposite side is 8 and the hypotenuse 17, so the adjacent side is the square root of 289 - 64 = 225, that is 15, "
 "and cos θ = 15/17. 8/17 repeats the sine, 17/8 is cosec θ, and 1/17 is a wrong ratio. "
 "Check: for sin θ = 8/17 the cosine is 15/17.",
 "সম্মুখ বাহু 8 আৰু অতিভুজ 17, গতিকে সন্নিহিত বাহু 289 - 64 = 225 ৰ বৰ্গমূল, অৰ্থাৎ 15, আৰু cos θ = 15/17। 8/17 এ "
 "sin θ পুনৰায় কয়, 17/8 হ'ল cosec θ, আৰু 1/17 ভুল অনুপাত। পৰীক্ষা: sin θ = 8/17 ৰ বাবে cos θ = 15/17।")

R[14] = (
 "The opposite side is 7 and the hypotenuse 25, so the adjacent side is the square root of 625 - 49 = 576, that is 24, "
 "and cos θ = 24/25. 7/25 repeats the sine, 25/7 is cosec θ, and 1/25 is a wrong ratio. "
 "Check: for sin θ = 7/25 the cosine is 24/25.",
 "সম্মুখ বাহু 7 আৰু অতিভুজ 25, গতিকে সন্নিহিত বাহু 625 - 49 = 576 ৰ বৰ্গমূল, অৰ্থাৎ 24, আৰু cos θ = 24/25। 7/25 এ "
 "sin θ পুনৰায় কয়, 25/7 হ'ল cosec θ, আৰু 1/25 ভুল অনুপাত। পৰীক্ষা: sin θ = 7/25 ৰ বাবে cos θ = 24/25।")

R[15] = (
 "The opposite side is 9 and the hypotenuse 41, so the adjacent side is the square root of 1681 - 81 = 1600, that is "
 "40, and cos θ = 40/41. 9/41 repeats the sine, 41/9 is cosec θ, and 1/41 is a wrong ratio. "
 "Check: for sin θ = 9/41 the cosine is 40/41.",
 "সম্মুখ বাহু 9 আৰু অতিভুজ 41, গতিকে সন্নিহিত বাহু 1681 - 81 = 1600 ৰ বৰ্গমূল, অৰ্থাৎ 40, আৰু cos θ = 40/41। 9/41 "
 "এ sin θ পুনৰায় কয়, 41/9 হ'ল cosec θ, আৰু 1/41 ভুল অনুপাত। পৰীক্ষা: sin θ = 9/41 ৰ বাবে cos θ = 40/41।")

R[16] = (
 "Dividing sin²θ + cos²θ = 1 by cos²θ gives tan²θ + 1 = sec²θ, so sec²θ - tan²θ = 1 for every angle where the secant "
 "exists. 0 would contradict the identity, 2 and -1 are wrong constants. "
 "Check: sec²θ - tan²θ equals 1.",
 "sin²θ + cos²θ = 1 ক cos²θ ৰে হৰণ কৰিলে tan²θ + 1 = sec²θ, গতিকে sec²θ - tan²θ = 1, য'ত secant আছে তাত। 0 এ "
 "অভেদক খণ্ডন কৰে, 2 আৰু -1 ভুল ধ্ৰুৱক। পৰীক্ষা: sec²θ - tan²θ = 1।")

R[17] = (
 "Dividing sin²θ + cos²θ = 1 by sin²θ gives 1 + cot²θ = cosec²θ, so cosec²θ - cot²θ = 1. 0 would contradict the "
 "identity, and 2 and -1 are wrong constants. "
 "Check: cosec²θ - cot²θ equals 1.",
 "sin²θ + cos²θ = 1 ক sin²θ ৰে হৰণ কৰিলে 1 + cot²θ = cosec²θ, গতিকে cosec²θ - cot²θ = 1। 0 এ অভেদক খণ্ডন কৰে, "
 "আৰু 2 তথা -1 ভুল ধ্ৰুৱক। পৰীক্ষা: cosec²θ - cot²θ = 1।")

R[18] = (
 "70° and 20° are complementary, and cos 20° = sin 70°, so the difference is 0. 1 and 2 are wrong values, and -1 would "
 "need the second term to be larger. Check: sin 70° - cos 20° is 0.",
 "70° আৰু 20° পৰিপূৰক, আৰু cos 20° = sin 70°, গতিকে পাৰ্থক্য 0। 1 আৰু 2 ভুল মান, আৰু -1 ৰ বাবে দ্বিতীয় পদ "
 "ডাঙৰ হ'ব লাগিলেহেঁতেন। পৰীক্ষা: sin 70° - cos 20° = 0।")

R[19] = (
 "Since 55° + 35° = 90°, cos 35° = sin 55° and the difference is 0. 1 and 2 are wrong values, and -1 would need a "
 "larger second term. Check: sin 55° - cos 35° is 0.",
 "55° + 35° = 90° হোৱা বাবে cos 35° = sin 55° আৰু পাৰ্থক্য 0। 1 আৰু 2 ভুল মান, আৰু -1 ৰ বাবে দ্বিতীয় পদ ডাঙৰ "
 "হ'ব লাগিলেহেঁতেন। পৰীক্ষা: sin 55° - cos 35° = 0।")

R[20] = (
 "The angles add to 90°, so cos 42° = sin 48° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: sin 48° - cos 42° is 0.",
 "কোণ দুটাৰ যোগফল 90°, গতিকে cos 42° = sin 48° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: sin 48° - cos 42° = 0।")

R[21] = (
 "35° and 55° are complementary, so cos 55° = sin 35° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: sin 35° - cos 55° is 0.",
 "35° আৰু 55° পৰিপূৰক, গতিকে cos 55° = sin 35° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: sin 35° - cos 55° = 0।")

R[22] = (
 "22° + 68° = 90°, so cos 68° = sin 22° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: sin 22° - cos 68° is 0.",
 "22° + 68° = 90°, গতিকে cos 68° = sin 22° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: sin 22° - cos 68° = 0।")

R[23] = (
 "Tangent is sine over cosine, so tan θ = (3/5)/(4/5) = 3/4. 5/3 is cot θ, 4/5 is cos θ and 3/5 is sin θ. "
 "Check: with sin θ = 3/5 and cos θ = 4/5 the tangent is 3/4.",
 "স্পৰ্শক হ'ল sine ভাগ cosine, গতিকে tan θ = (3/5)/(4/5) = 3/4। 5/3 হ'ল cot θ, 4/5 হ'ল cos θ আৰু 3/5 হ'ল "
 "sin θ। পৰীক্ষা: sin θ = 3/5 আৰু cos θ = 4/5 লৈ tan θ = 3/4।")

R[24] = (
 "tan θ = sin θ/cos θ = (5/13)/(12/13) = 5/12. 13/5 is cot θ, 12/13 is cos θ and 5/13 is sin θ. "
 "Check: with sin θ = 5/13 and cos θ = 12/13 the tangent is 5/12.",
 "tan θ = sin θ/cos θ = (5/13)/(12/13) = 5/12। 13/5 হ'ল cot θ, 12/13 হ'ল cos θ আৰু 5/13 হ'ল sin θ। পৰীক্ষা: "
 "sin θ = 5/13 আৰু cos θ = 12/13 লৈ tan θ = 5/12।")

R[25] = (
 "tan θ = (8/17)/(15/17) = 8/15. 17/8 is cot θ, 15/17 is cos θ and 8/17 is sin θ. "
 "Check: with sin θ = 8/17 and cos θ = 15/17 the tangent is 8/15.",
 "tan θ = (8/17)/(15/17) = 8/15। 17/8 হ'ল cot θ, 15/17 হ'ল cos θ আৰু 8/17 হ'ল sin θ। পৰীক্ষা: sin θ = 8/17 আৰু "
 "cos θ = 15/17 লৈ tan θ = 8/15।")

R[26] = (
 "The secant is the reciprocal of the cosine, so sec 30° x cos 30° = 1 for any angle. 1/2 and √3/2 are the sine and "
 "cosine values, and 2 is sec 60°. Check: sec 30° multiplied by cos 30° is 1.",
 "secant হ'ল cosine ৰ বিপৰীত, গতিকে sec 30° x cos 30° = 1, যিকোনো কোণৰ বাবে। 1/2 আৰু √3/2 হ'ল sine আৰু cosine "
 "ৰ মান, আৰু 2 হ'ল sec 60°। পৰীক্ষা: sec 30° ক cos 30° ৰে গুণিলে 1।")

R[27] = (
 "tan 45° is 1 and sin 30° is 1/2, so the sum is 3/2. 1 is tan 45° alone, 1/2 is sin 30° alone, and √3/2 is sin 60°. "
 "Check: tan 45° + sin 30° equals 3/2.",
 "tan 45° = 1 আৰু sin 30° = 1/2, গতিকে যোগফল 3/2। 1 কেৱল tan 45°, 1/2 কেৱল sin 30°, আৰু √3/2 হ'ল sin 60°। "
 "পৰীক্ষা: tan 45° + sin 30° = 3/2।")

R[28] = (
 "tan 45° is 1 and cos 60° is 1/2, so the difference is 1/2. 1 is tan 45° alone, √3/2 is sin 60°, and 2 is sec 60°. "
 "Check: tan 45° - cos 60° equals 1/2.",
 "tan 45° = 1 আৰু cos 60° = 1/2, গতিকে পাৰ্থক্য 1/2। 1 কেৱল tan 45°, √3/2 হ'ল sin 60°, আৰু 2 হ'ল sec 60°। "
 "পৰীক্ষা: tan 45° - cos 60° = 1/2।")

R[29] = (
 "tan 60° is √3 and tan 30° is 1/√3, so the product is 1. 2 is sec 60°, 1/2 is sin 30° and √3/2 is sin 60°. "
 "Check: tan 60° x tan 30° equals 1.",
 "tan 60° = √3 আৰু tan 30° = 1/√3, গতিকে গুণফল 1। 2 হ'ল sec 60°, 1/2 হ'ল sin 30° আৰু √3/2 হ'ল sin 60°। পৰীক্ষা: "
 "tan 60° x tan 30° = 1।")

R[30] = (
 "Both factors are 1/√2, so the product is 1/2. 1 would need the product of two 1s, √3/2 is sin 60°, and 2 is sec 60°. "
 "Check: sin 45° x cos 45° equals 1/2.",
 "দুয়ো উৎপাদক 1/√2, গতিকে গুণফল 1/2। 1 ৰ বাবে দুয়ো 1 হ'ব লাগিলেহেঁতেন, √3/2 হ'ল sin 60°, আৰু 2 হ'ল sec 60°। "
 "পৰীক্ষা: sin 45° x cos 45° = 1/2।")

R[31] = (
 "sec 60° is 1/cos 60° = 1/(1/2) = 2. 1/2 is cos 60°, √3/2 is cos 30°, and 1 is sec 0°. "
 "Check: sec 60° equals 2.",
 "sec 60° = 1/cos 60° = 1/(1/2) = 2। 1/2 হ'ল cos 60°, √3/2 হ'ল cos 30°, আৰু 1 হ'ল sec 0°। পৰীক্ষা: sec 60° = 2।")

X[4] = ("The tangent is the opposite side over the adjacent side, and at 45° those two sides are the same length.")
X[8] = ("The ratio is fixed by the angle alone, so it does not depend on how large the triangle is drawn.")
X[10] = ("Tangent is sine divided by cosine, so the two table values give the answer directly.")
X[20] = ("The complementary rule is cos x = sin(90° - x), and 42° + 48° makes exactly 90°.")
X[21] = ("The complementary rule is cos x = sin(90° - x), and 35° + 55° makes exactly 90°.")
X[22] = ("The complementary rule is cos x = sin(90° - x), and 22° + 68° makes exactly 90°.")
X[31] = ("The secant is the reciprocal of the cosine, so a small cosine gives a secant greater than one.")
T[2] = ("এই অনুপাত কেৱল কোণৰ ওপৰত নিৰ্ভৰ কৰে, ত্ৰিভুজৰ আকাৰৰ ওপৰত নহয়।")
T[3] = ("60° ৰ সন্নিহিত বাহু অতিভুজৰ আধা, গতিকে 1/2 ওলায়।")
T[4] = ("স্পৰ্শক হ'ল সম্মুখ বাহু ভাগ সন্নিহিত বাহু, আৰু 45° ত সেই দুয়ো বাহুৰ দীঘ সমান।")
T[5] = ("45° ত দুয়ো ভুজ সমান, গতিকে sine আৰু cosine দুয়ো 1/√2 হয়।")
T[6] = ("30° ৰ সন্নিহিত বাহু অতিভুজৰ √3/2 গুণ, গতিকে মান √3/2।")
T[7] = ("60° ত সম্মুখ বাহু সন্নিহিত বাহুতকৈ √3 গুণ ডাঙৰ, গতিকে tan 60° = √3।")
T[8] = ("এই অনুপাত কেৱল কোণে নিৰ্ণয় কৰে, ত্ৰিভুজ কিমান ডাঙৰ তাৰ ওপৰত নিৰ্ভৰ নকৰে।")
T[9] = ("45° ত দুয়ো ভুজ সমান হোৱা বাবে sine আৰু cosine ৰ মান একেই, অৰ্থাৎ 1/√2।")
T[10] = ("স্পৰ্শক হ'ল sine ভাগ cosine, গতিকে তালিকাৰ দুয়ো মানৰ পৰা পোনপটীয়াকৈ উত্তৰ ওলায়।")
T[20] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 42° + 48° = 90°।")
T[21] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 35° + 55° = 90°।")
T[22] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 22° + 68° = 90°।")
T[25] = ("গতিকে স্পৰ্শক 8/15, যি 15/17 আৰু 8/17 ৰ অনুপাত।")
T[27] = ("গতিকে 1 ৰ লগত 1/2 যোগ কৰিলে 3/2 ওলায়, যি 1.5 ৰ সমান।")
T[28] = ("গতিকে 1 ৰ পৰা 1/2 বাদ দিলে 1/2 ওলায়, যি 0.5 ৰ সমান।")
T[29] = ("√3 আৰু 1/√3 পৰস্পৰ বিপৰীত, গতিকে গুণফল 1 হয়।")
T[30] = ("দুয়ো মান 1/√2, গতিকে বৰ্গ কৰি যোগ কৰিলে 1/2 + 1/2 = 1, কিন্তু ইয়াত গুণফলহে সোধা হৈছে।")
T[31] = ("secant হ'ল cosine ৰ বিপৰীত, গতিকে সৰু cosine এ একতকৈ ডাঙৰ secant দিয়ে।")

X[6] = ("The 30-60-90 triangle has sides in the ratio 1 to √3 to 2, so the cosine of 30° is √3 over 2.")
X[25] = ("The 8-15-17 triple makes both ratios exact, so no square root is left in the answer.")
X[30] = ("The product of the two equal values is a half, not one, because each factor is under one.")
