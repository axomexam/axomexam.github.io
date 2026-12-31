"""Trigonometry, batch 1386, rows 32-63."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[49] = ("If sin θ = 3/5, find cosec θ.",
 "যদি sin θ = 3/5, তেন্তে cosec θ নিৰ্ণয় কৰা।",
 [("5/3", "5/3"), ("3/5", "3/5"), ("5/4", "5/4"), ("1", "1")], 0)
S[50] = ("If cos θ = 4/5, find sec θ.",
 "যদি cos θ = 4/5, তেন্তে sec θ নিৰ্ণয় কৰা।",
 [("4/5", "4/5"), ("5/4", "5/4"), ("5/3", "5/3"), ("1", "1")], 1)
S[51] = ("If tan θ = 3/4, find cot θ.",
 "যদি tan θ = 3/4, তেন্তে cot θ নিৰ্ণয় কৰা।",
 [("3/4", "3/4"), ("4/3", "4/3"), ("4/5", "4/5"), ("1", "1")], 1)
S[58] = ("If sin θ = 4/5, find cos θ (θ acute).",
 "যদি sin θ = 4/5, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("4/5", "4/5"), ("5/4", "5/4"), ("3/5", "3/5"), ("1/5", "1/5")], 2)
S[59] = ("If sin θ = 12/13, find cos θ (θ acute).",
 "যদি sin θ = 12/13, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("12/13", "12/13"), ("13/12", "13/12"), ("1/13", "1/13"), ("5/13", "5/13")], 3)
S[60] = ("If sin θ = 15/17, find cos θ (θ acute).",
 "যদি sin θ = 15/17, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("8/17", "8/17"), ("15/17", "15/17"), ("17/15", "17/15"), ("1/17", "1/17")], 0)
S[61] = ("If sin θ = 20/29, find cos θ (θ acute).",
 "যদি sin θ = 20/29, তেন্তে cos θ নিৰ্ণয় কৰা (θ সূক্ষ্মকোণ)।",
 [("21/29", "21/29"), ("20/29", "20/29"), ("29/20", "29/20"), ("1/29", "1/29")], 0)

R[32] = (
 "cosec 30° is 1/sin 30° = 1/(1/2) = 2. 1/2 is sin 30°, √3/2 is sin 60°, and 1 is cosec 90°. "
 "Check: cosec 30° equals 2.",
 "cosec 30° = 1/sin 30° = 1/(1/2) = 2। 1/2 হ'ল sin 30°, √3/2 হ'ল sin 60°, আৰু 1 হ'ল cosec 90°। পৰীক্ষা: cosec 30° "
 "= 2।")

R[33] = (
 "cot 45° is 1/tan 45° = 1/1 = 1. 1/2 is sin 30°, √3/2 is sin 60°, and 2 is cot 30°. "
 "Check: cot 45° equals 1.",
 "cot 45° = 1/tan 45° = 1/1 = 1। 1/2 হ'ল sin 30°, √3/2 হ'ল sin 60°, আৰু 2 হ'ল cot 30°। পৰীক্ষা: cot 45° = 1।")

R[34] = (
 "With tan θ = 3/4 the sides are 3, 4 and 5, so sin θ = 3/5. 4/5 is cos θ, 3/4 repeats the tangent, and 5/3 is cosec θ. "
 "Check: for tan θ = 3/4 the sine is 3/5.",
 "tan θ = 3/4 লৈ বাহুবোৰ 3, 4 আৰু 5, গতিকে sin θ = 3/5। 4/5 হ'ল cos θ, 3/4 এ স্পৰ্শক পুনৰায় কয়, আৰু 5/3 হ'ল "
 "cosec θ। পৰীক্ষা: tan θ = 3/4 ৰ বাবে sin θ = 3/5।")

R[35] = (
 "The 3-4-5 triangle gives cos θ = 4/5. 3/5 is sin θ, 3/4 repeats the tangent, and 5/4 is sec θ. "
 "Check: for tan θ = 3/4 the cosine is 4/5.",
 "3-4-5 ত্ৰিভুজে cos θ = 4/5 দিয়ে। 3/5 হ'ল sin θ, 3/4 এ স্পৰ্শক পুনৰায় কয়, আৰু 5/4 হ'ল sec θ। পৰীক্ষা: tan θ = "
 "3/4 ৰ বাবে cos θ = 4/5।")

R[36] = (
 "The 5-12-13 triangle gives sin θ = 5/13. 12/13 is cos θ, 5/12 repeats the tangent, and 13/5 is cosec θ. "
 "Check: for tan θ = 5/12 the sine is 5/13.",
 "5-12-13 ত্ৰিভুজে sin θ = 5/13 দিয়ে। 12/13 হ'ল cos θ, 5/12 এ স্পৰ্শক পুনৰায় কয়, আৰু 13/5 হ'ল cosec θ। পৰীক্ষা: "
 "tan θ = 5/12 ৰ বাবে sin θ = 5/13।")

R[37] = (
 "The 5-12-13 triangle gives cos θ = 12/13. 5/13 is sin θ, 5/12 repeats the tangent, and 13/12 is sec θ. "
 "Check: for tan θ = 5/12 the cosine is 12/13.",
 "5-12-13 ত্ৰিভুজে cos θ = 12/13 দিয়ে। 5/13 হ'ল sin θ, 5/12 এ স্পৰ্শক পুনৰায় কয়, আৰু 13/12 হ'ল sec θ। পৰীক্ষা: "
 "tan θ = 5/12 ৰ বাবে cos θ = 12/13।")

R[38] = (
 "The 8-15-17 triangle gives sin θ = 8/17. 15/17 is cos θ, 8/15 repeats the tangent, and 17/8 is cosec θ. "
 "Check: for tan θ = 8/15 the sine is 8/17.",
 "8-15-17 ত্ৰিভুজে sin θ = 8/17 দিয়ে। 15/17 হ'ল cos θ, 8/15 এ স্পৰ্শক পুনৰায় কয়, আৰু 17/8 হ'ল cosec θ। পৰীক্ষা: "
 "tan θ = 8/15 ৰ বাবে sin θ = 8/17।")

R[39] = (
 "The 8-15-17 triangle gives cos θ = 15/17. 8/17 is sin θ, 8/15 repeats the tangent, and 17/15 is sec θ. "
 "Check: for tan θ = 8/15 the cosine is 15/17.",
 "8-15-17 ত্ৰিভুজে cos θ = 15/17 দিয়ে। 8/17 হ'ল sin θ, 8/15 এ স্পৰ্শক পুনৰায় কয়, আৰু 17/15 হ'ল sec θ। পৰীক্ষা: "
 "tan θ = 8/15 ৰ বাবে cos θ = 15/17।")

R[40] = (
 "The 7-24-25 triangle gives sin θ = 7/25. 24/25 is cos θ, 7/24 repeats the tangent, and 25/7 is cosec θ. "
 "Check: for tan θ = 7/24 the sine is 7/25.",
 "7-24-25 ত্ৰিভুজে sin θ = 7/25 দিয়ে। 24/25 হ'ল cos θ, 7/24 এ স্পৰ্শক পুনৰায় কয়, আৰু 25/7 হ'ল cosec θ। পৰীক্ষা: "
 "tan θ = 7/24 ৰ বাবে sin θ = 7/25।")

R[41] = (
 "The 7-24-25 triangle gives cos θ = 24/25. 7/25 is sin θ, 7/24 repeats the tangent, and 25/24 is sec θ. "
 "Check: for tan θ = 7/24 the cosine is 24/25.",
 "7-24-25 ত্ৰিভুজে cos θ = 24/25 দিয়ে। 7/25 হ'ল sin θ, 7/24 এ স্পৰ্শক পুনৰায় কয়, আৰু 25/24 হ'ল sec θ। পৰীক্ষা: "
 "tan θ = 7/24 ৰ বাবে cos θ = 24/25।")

R[42] = (
 "sin 30° = 1/2, so θ = 30° in the acute range. 45° has sine 1/√2, 60° has sine √3/2, and 15° has neither value. "
 "Check: sin θ = 1/2 gives θ = 30°.",
 "sin 30° = 1/2, গতিকে সূক্ষ্ম পৰিসৰত θ = 30°। 45° ৰ sine 1/√2, 60° ৰ sine √3/2, আৰু 15° ৰ এনে কোনো মান নাই। "
 "পৰীক্ষা: sin θ = 1/2 ৰ পৰা θ = 30°।")

R[43] = (
 "cos 30° = √3/2, so θ = 30°. 45° has cosine 1/√2, 60° has cosine 1/2, and 15° is not a standard value. "
 "Check: cos θ = √3/2 gives θ = 30°.",
 "cos 30° = √3/2, গতিকে θ = 30°। 45° ৰ cosine 1/√2, 60° ৰ cosine 1/2, আৰু 15° প্ৰামাণিক মান নহয়। পৰীক্ষা: "
 "cos θ = √3/2 ৰ পৰা θ = 30°।")

R[44] = (
 "tan 45° = 1, so θ = 45°. 30° has tangent 1/√3, 60° has tangent √3, and 90° has no tangent at all. "
 "Check: tan θ = 1 gives θ = 45°.",
 "tan 45° = 1, গতিকে θ = 45°। 30° ৰ স্পৰ্শক 1/√3, 60° ৰ স্পৰ্শক √3, আৰু 90° ৰ স্পৰ্শক নাই। পৰীক্ষা: tan θ = 1 ৰ "
 "পৰা θ = 45°।")

R[45] = (
 "sin 60° = √3/2, so θ = 60°. 30° has sine 1/2, 45° has sine 1/√2, and 75° is not a standard angle. "
 "Check: sin θ = √3/2 gives θ = 60°.",
 "sin 60° = √3/2, গতিকে θ = 60°। 30° ৰ sine 1/2, 45° ৰ sine 1/√2, আৰু 75° প্ৰামাণিক কোণ নহয়। পৰীক্ষা: "
 "sin θ = √3/2 ৰ পৰা θ = 60°।")

R[46] = (
 "cos 60° = 1/2, so θ = 60°. 30° has cosine √3/2, 45° has cosine 1/√2, and 75° is not standard. "
 "Check: cos θ = 1/2 gives θ = 60°.",
 "cos 60° = 1/2, গতিকে θ = 60°। 30° ৰ cosine √3/2, 45° ৰ cosine 1/√2, আৰু 75° প্ৰামাণিক নহয়। পৰীক্ষা: cos θ = "
 "1/2 ৰ পৰা θ = 60°।")

R[47] = (
 "2 sin 30° cos 30° is the double angle form of sin 60°, and sin 60° = √3/2. 1 is sin 90°, √3 is twice the answer, and "
 "1/2 is sin 30°. Check: 2 sin 30° cos 30° equals √3/2.",
 "2 sin 30° cos 30° হ'ল sin 60° ৰ দ্বিগুণ কোণৰ ৰূপ, আৰু sin 60° = √3/2। 1 হ'ল sin 90°, √3 উত্তৰৰ দুগুণ, আৰু "
 "1/2 হ'ল sin 30°। পৰীক্ষা: 2 sin 30° cos 30° = √3/2।")

R[48] = (
 "2 sin 45° cos 45° is sin 90°, which equals 1. 1/2 is the product sin 45° x cos 45° without the factor 2, √3/2 is sin "
 "60°, and √3 is tan 60°. Check: 2 sin 45° cos 45° equals 1.",
 "2 sin 45° cos 45° হ'ল sin 90°, যাৰ মান 1। 1/2 হ'ল 2 ৰ অবিহনে sin 45° x cos 45°, √3/2 হ'ল sin 60°, আৰু √3 হ'ল "
 "tan 60°। পৰীক্ষা: 2 sin 45° cos 45° = 1।")

R[49] = (
 "Cosecant is the reciprocal of the sine, so cosec θ = 5/3. 3/5 repeats the sine, 5/4 is sec θ, and 1 would mean sin θ "
 "= 1. Check: for sin θ = 3/5 the cosecant is 5/3.",
 "Cosecant হ'ল sine ৰ বিপৰীত, গতিকে cosec θ = 5/3। 3/5 এ sine পুনৰায় কয়, 5/4 হ'ল sec θ, আৰু 1 ৰ অৰ্থ sin θ = 1। "
 "পৰীক্ষা: sin θ = 3/5 ৰ বাবে cosec θ = 5/3।")

R[50] = (
 "Secant is the reciprocal of the cosine, so sec θ = 5/4. 4/5 repeats the cosine, 5/3 is cosec θ, and 1 would mean "
 "cos θ = 1. Check: for cos θ = 4/5 the secant is 5/4.",
 "Secant হ'ল cosine ৰ বিপৰীত, গতিকে sec θ = 5/4। 4/5 এ cosine পুনৰায় কয়, 5/3 হ'ল cosec θ, আৰু 1 ৰ অৰ্থ cos θ = "
 "1। পৰীক্ষা: cos θ = 4/5 ৰ বাবে sec θ = 5/4।")

R[51] = (
 "Cotangent is the reciprocal of the tangent, so cot θ = 4/3. 3/4 repeats the tangent, 4/5 is cos θ, and 1 would mean "
 "tan θ = 1. Check: for tan θ = 3/4 the cotangent is 4/3.",
 "Cotangent হ'ল tangent ৰ বিপৰীত, গতিকে cot θ = 4/3। 3/4 এ tangent পুনৰায় কয়, 4/5 হ'ল cos θ, আৰু 1 ৰ অৰ্থ tan θ "
 "= 1। পৰীক্ষা: tan θ = 3/4 ৰ বাবে cot θ = 4/3।")

R[52] = (
 "tan θ = 1 in the acute range means θ = 45°, and sin 45° + cos 45° = 1/√2 + 1/√2 = √2. 1 is the tangent, 2 is twice "
 "1/√2 wrongly kept, and 1/√2 is one term alone. "
 "Check: with tan θ = 1 the sum of sine and cosine is √2.",
 "সূক্ষ্ম পৰিসৰত tan θ = 1 মানে θ = 45°, আৰু sin 45° + cos 45° = 1/√2 + 1/√2 = √2। 1 হ'ল স্পৰ্শক, 2 ভুল, আৰু "
 "1/√2 কেৱল এটা পদ। পৰীক্ষা: tan θ = 1 লৈ sine আৰু cosine ৰ যোগফল √2।")

R[53] = (
 "At 90° the opposite side equals the hypotenuse, so sin 90° = 1. 0 is sin 0°, 1/2 is sin 30°, and √3/2 is sin 60°. "
 "Check: sin 90° is 1.",
 "90° ত সম্মুখ বাহু অতিভুজৰ সমান, গতিকে sin 90° = 1। 0 হ'ল sin 0°, 1/2 হ'ল sin 30°, আৰু √3/2 হ'ল sin 60°। "
 "পৰীক্ষা: sin 90° = 1।")

R[54] = (
 "At 0° the adjacent side equals the hypotenuse, so cos 0° = 1. 0 is cos 90°, 1/2 is cos 60°, and √3/2 is cos 30°. "
 "Check: cos 0° is 1.",
 "0° ত সন্নিহিত বাহু অতিভুজৰ সমান, গতিকে cos 0° = 1। 0 হ'ল cos 90°, 1/2 হ'ল cos 60°, আৰু √3/2 হ'ল cos 30°। "
 "পৰীক্ষা: cos 0° = 1।")

R[55] = (
 "At 0° the opposite side is zero, so tan 0° = 0/1 = 0. 1 is tan 45°, 1/2 is sin 30°, and √3/2 is sin 60°. "
 "Check: tan 0° is 0.",
 "0° ত সম্মুখ বাহু শূন্য, গতিকে tan 0° = 0/1 = 0। 1 হ'ল tan 45°, 1/2 হ'ল sin 30°, আৰু √3/2 হ'ল sin 60°। পৰীক্ষা: "
 "tan 0° = 0।")

R[56] = (
 "At 0° there is no opposite side, so sin 0° = 0. 1 is sin 90°, 1/2 is sin 30°, and √3/2 is sin 60°. "
 "Check: sin 0° is 0.",
 "0° ত সম্মুখ বাহু নাই, গতিকে sin 0° = 0। 1 হ'ল sin 90°, 1/2 হ'ল sin 30°, আৰু √3/2 হ'ল sin 60°। পৰীক্ষা: "
 "sin 0° = 0।")

R[57] = (
 "At 90° the adjacent side shrinks to zero, so cos 90° = 0. 1 is cos 0°, 1/2 is cos 60°, and √3/2 is cos 30°. "
 "Check: cos 90° is 0.",
 "90° ত সন্নিহিত বাহু শূন্যলৈ কমে, গতিকে cos 90° = 0। 1 হ'ল cos 0°, 1/2 হ'ল cos 60°, আৰু √3/2 হ'ল cos 30°। "
 "পৰীক্ষা: cos 90° = 0।")

R[58] = (
 "With sin θ = 4/5 the opposite side is 4 and the hypotenuse 5, so the adjacent side is 3 and cos θ = 3/5. 4/5 repeats "
 "the sine, 5/4 is cosec θ, and 1/5 is a wrong ratio. "
 "Check: for sin θ = 4/5 the cosine is 3/5.",
 "sin θ = 4/5 ৰ বাবে সম্মুখ বাহু 4 আৰু অতিভুজ 5, গতিকে সন্নিহিত বাহু 3 আৰু cos θ = 3/5। 4/5 এ sine পুনৰায় কয়, "
 "5/4 হ'ল cosec θ, আৰু 1/5 ভুল অনুপাত। পৰীক্ষা: sin θ = 4/5 ৰ বাবে cos θ = 3/5।")

R[59] = (
 "The opposite side is 12 and the hypotenuse 13, so the adjacent side is the square root of 169 - 144 = 25, that is 5, "
 "and cos θ = 5/13. 12/13 repeats the sine, 13/12 is cosec θ, and 1/13 is a wrong ratio. "
 "Check: for sin θ = 12/13 the cosine is 5/13.",
 "সম্মুখ বাহু 12 আৰু অতিভুজ 13, গতিকে সন্নিহিত বাহু 169 - 144 = 25 ৰ বৰ্গমূল, অৰ্থাৎ 5, আৰু cos θ = 5/13। 12/13 এ "
 "sine পুনৰায় কয়, 13/12 হ'ল cosec θ, আৰু 1/13 ভুল অনুপাত। পৰীক্ষা: sin θ = 12/13 ৰ বাবে cos θ = 5/13।")

R[60] = (
 "The opposite side is 15 and the hypotenuse 17, so the adjacent side is the square root of 289 - 225 = 64, that is 8, "
 "and cos θ = 8/17. 15/17 repeats the sine, 17/15 is cosec θ, and 1/17 is a wrong ratio. "
 "Check: for sin θ = 15/17 the cosine is 8/17.",
 "সম্মুখ বাহু 15 আৰু অতিভুজ 17, গতিকে সন্নিহিত বাহু 289 - 225 = 64 ৰ বৰ্গমূল, অৰ্থাৎ 8, আৰু cos θ = 8/17। 15/17 এ "
 "sine পুনৰায় কয়, 17/15 হ'ল cosec θ, আৰু 1/17 ভুল অনুপাত। পৰীক্ষা: sin θ = 15/17 ৰ বাবে cos θ = 8/17।")

R[61] = (
 "The opposite side is 20 and the hypotenuse 29, so the adjacent side is the square root of 841 - 400 = 441, that is "
 "21, and cos θ = 21/29. 20/29 repeats the sine, 29/20 is cosec θ, and 1/29 is a wrong ratio. "
 "Check: for sin θ = 20/29 the cosine is 21/29.",
 "সম্মুখ বাহু 20 আৰু অতিভুজ 29, গতিকে সন্নিহিত বাহু 841 - 400 = 441 ৰ বৰ্গমূল, অৰ্থাৎ 21, আৰু cos θ = 21/29। 20/29 "
 "এ sine পুনৰায় কয়, 29/20 হ'ল cosec θ, আৰু 1/29 ভুল অনুপাত। পৰীক্ষা: sin θ = 20/29 ৰ বাবে cos θ = 21/29।")

R[62] = (
 "75° and 15° are complementary, so cos 15° = sin 75° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: sin 75° - cos 15° is 0.",
 "75° আৰু 15° পৰিপূৰক, গতিকে cos 15° = sin 75° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: sin 75° - cos 15° = 0।")

R[63] = (
 "65° + 25° = 90°, so cos 25° = sin 65° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: sin 65° - cos 25° is 0.",
 "65° + 25° = 90°, গতিকে cos 25° = sin 65° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: sin 65° - cos 25° = 0।")

X[32] = ("The cosecant is the reciprocal of the sine, so a small sine gives a cosecant above one.")
X[33] = ("The cotangent is the reciprocal of the tangent, and the tangent at 45° is exactly one.")
X[35] = ("The 3-4-5 triangle makes both ratios exact, so the cosine needs no square root.")
X[36] = ("The 5-12-13 triangle makes both ratios exact, so the sine needs no square root.")
X[37] = ("The 5-12-13 triangle makes both ratios exact, so the cosine needs no square root.")
X[38] = ("The 8-15-17 triangle makes both ratios exact, so the sine needs no square root.")
X[39] = ("The 8-15-17 triangle makes both ratios exact, so the cosine needs no square root.")
X[40] = ("The 7-24-25 triangle makes both ratios exact, so the sine needs no square root.")
X[41] = ("The 7-24-25 triangle makes both ratios exact, so the cosine needs no square root.")
X[42] = ("Only 30° has the sine 1/2 among the standard acute angles, so no other option fits.")
X[43] = ("Only 30° has the cosine √3/2 among the standard acute angles, so no other option fits.")
X[44] = ("Only 45° has the tangent 1 among the standard acute angles, so no other option fits.")
X[45] = ("Only 60° has the sine √3/2 among the standard acute angles, so no other option fits.")
X[46] = ("Only 60° has the cosine 1/2 among the standard acute angles, so no other option fits.")
X[53] = ("The sine rises from 0 at 0° to 1 at 90°, and the value at 90° is the largest it reaches.")
X[54] = ("The cosine falls from 1 at 0° to 0 at 90°, and the value at 0° is the largest it reaches.")
X[55] = ("The tangent starts at 0 and rises to infinity as the angle approaches 90°, so 0° gives zero.")
X[56] = ("The sine starts at 0 and rises to 1 at 90°, so the value at 0° is zero.")
X[57] = ("The cosine falls from 1 at 0° to 0 at 90°, so the value at 90° is zero.")
X[62] = ("The complementary rule is cos x = sin(90° - x), and 15° + 75° makes exactly 90°.")
X[63] = ("The complementary rule is cos x = sin(90° - x), and 25° + 65° makes exactly 90°.")
T[32] = ("cosecant হ'ল sine ৰ বিপৰীত, গতিকে সৰু sine এ একতকৈ ডাঙৰ cosecant দিয়ে।")
T[33] = ("cotangent হ'ল tangent ৰ বিপৰীত, আৰু 45° ত tangent ঠিক এক।")
T[35] = ("3-4-5 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[36] = ("5-12-13 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[37] = ("5-12-13 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[38] = ("8-15-17 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[39] = ("8-15-17 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[40] = ("7-24-25 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[41] = ("7-24-25 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[42] = ("প্ৰামাণিক সূক্ষ্ম কোণবোৰৰ ভিতৰত কেৱল 30° ৰ sine 1/2, গতিকে আন কোনো বিকল্প নিমিলে।")
T[43] = ("প্ৰামাণিক সূক্ষ্ম কোণবোৰৰ ভিতৰত কেৱল 30° ৰ cosine √3/2, গতিকে আন কোনো বিকল্প নিমিলে।")
T[44] = ("প্ৰামাণিক সূক্ষ্ম কোণবোৰৰ ভিতৰত কেৱল 45° ৰ tangent 1, গতিকে আন কোনো বিকল্প নিমিলে।")
T[45] = ("প্ৰামাণিক সূক্ষ্ম কোণবোৰৰ ভিতৰত কেৱল 60° ৰ sine √3/2, গতিকে আন কোনো বিকল্প নিমিলে।")
T[46] = ("প্ৰামাণিক সূক্ষ্ম কোণবোৰৰ ভিতৰত কেৱল 60° ৰ cosine 1/2, গতিকে আন কোনো বিকল্প নিমিলে।")
T[53] = ("sine 0° ৰ পৰা 90° লৈ 0 ৰ পৰা 1 লৈ বাঢ়ে, গতিকে 90° ত ইয়াৰ সৰ্বোচ্চ মান 1।")
T[54] = ("cosine 0° ত 1 ৰ পৰা 90° ত 0 লৈ কমে, গতিকে 0° ত ইয়াৰ সৰ্বোচ্চ মান 1।")
T[55] = ("tangent 0 ৰ পৰা আৰম্ভ কৰি 90° ৰ ওচৰত অসীমলৈ বাঢ়ে, গতিকে 0° ত মান শূন্য।")
T[56] = ("sine 0 ৰ পৰা আৰম্ভ কৰি 90° ত 1 হয়, গতিকে 0° ত মান শূন্য।")
T[57] = ("cosine 0° ত 1 ৰ পৰা 90° ত 0 লৈ কমে, গতিকে 90° ত মান শূন্য।")
T[62] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 15° + 75° = 90°।")
T[63] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 25° + 65° = 90°।")
