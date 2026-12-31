"""Trigonometry, batch 1386, rows 64-95."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[73] = ("If sin θ = 5/13, find cosec θ.",
 "যদি sin θ = 5/13, তেন্তে cosec θ নিৰ্ণয় কৰা।",
 [("13/5", "13/5"), ("5/13", "5/13"), ("13/12", "13/12"), ("1", "1")], 0)
S[74] = ("If cos θ = 8/17, find sec θ.",
 "যদি cos θ = 8/17, তেন্তে sec θ নিৰ্ণয় কৰা।",
 [("8/17", "8/17"), ("17/8", "17/8"), ("17/15", "17/15"), ("1", "1")], 1)
S[75] = ("If tan θ = 5/12, find cot θ.",
 "যদি tan θ = 5/12, তেন্তে cot θ নিৰ্ণয় কৰা।",
 [("5/12", "5/12"), ("12/13", "12/13"), ("12/5", "12/5"), ("1", "1")], 2)
S[94] = ("If sin θ = 7/25, find cosec θ.",
 "যদি sin θ = 7/25, তেন্তে cosec θ নিৰ্ণয় কৰা।",
 [("7/25", "7/25"), ("25/24", "25/24"), ("25/7", "25/7"), ("1", "1")], 2)
S[95] = ("If cos θ = 15/17, find sec θ.",
 "যদি cos θ = 15/17, তেন্তে sec θ নিৰ্ণয় কৰা।",
 [("15/17", "15/17"), ("17/15", "17/15"), ("17/8", "17/8"), ("1", "1")], 1)

R[64] = (
 "42° + 48° = 90°, so cos 48° = sin 42° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: sin 42° - cos 48° is 0.",
 "42° + 48° = 90°, গতিকে cos 48° = sin 42° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: sin 42° - cos 48° = 0।")

R[65] = (
 "28° and 62° are complementary, so cos 62° = sin 28° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: sin 28° - cos 62° is 0.",
 "28° আৰু 62° পৰিপূৰক, গতিকে cos 62° = sin 28° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: sin 28° - cos 62° = 0।")

R[66] = (
 "The 9-40-41 triangle gives sin θ = 9/41. 40/41 is cos θ, 9/40 repeats the tangent, and 41/9 is cosec θ. "
 "Check: for tan θ = 9/40 the sine is 9/41.",
 "9-40-41 ত্ৰিভুজে sin θ = 9/41 দিয়ে। 40/41 হ'ল cos θ, 9/40 এ স্পৰ্শক পুনৰায় কয, আৰু 41/9 হ'ল cosec θ। পৰীক্ষা: "
 "tan θ = 9/40 ৰ বাবে sin θ = 9/41।")

R[67] = (
 "The 9-40-41 triangle gives cos θ = 40/41. 9/41 is sin θ, 9/40 repeats the tangent, and 41/40 is sec θ. "
 "Check: for tan θ = 9/40 the cosine is 40/41.",
 "9-40-41 ত্ৰিভুজে cos θ = 40/41 দিয়ে। 9/41 হ'ল sin θ, 9/40 এ স্পৰ্শক পুনৰায় কয়, আৰু 41/40 হ'ল sec θ। পৰীক্ষা: "
 "tan θ = 9/40 ৰ বাবে cos θ = 40/41।")

R[68] = (
 "The 11-60-61 triangle gives sin θ = 11/61. 60/61 is cos θ, 11/60 repeats the tangent, and 61/11 is cosec θ. "
 "Check: for tan θ = 11/60 the sine is 11/61.",
 "11-60-61 ত্ৰিভুজে sin θ = 11/61 দিয়ে। 60/61 হ'ল cos θ, 11/60 এ স্পৰ্শক পুনৰায় কয, আৰু 61/11 হ'ল cosec θ। পৰীক্ষা: "
 "tan θ = 11/60 ৰ বাবে sin θ = 11/61।")

R[69] = (
 "The 11-60-61 triangle gives cos θ = 60/61. 11/61 is sin θ, 11/60 repeats the tangent, and 61/60 is sec θ. "
 "Check: for tan θ = 11/60 the cosine is 60/61.",
 "11-60-61 ত্ৰিভুজে cos θ = 60/61 দিয়ে। 11/61 হ'ল sin θ, 11/60 এ স্পৰ্শক পুনৰায় কয়, আৰু 61/60 হ'ল sec θ। পৰীক্ষা: "
 "tan θ = 11/60 ৰ বাবে cos θ = 60/61।")

R[70] = (
 "The 12-35-37 triangle gives sin θ = 12/37. 35/37 is cos θ, 12/35 repeats the tangent, and 37/12 is cosec θ. "
 "Check: for tan θ = 12/35 the sine is 12/37.",
 "12-35-37 ত্ৰিভুজে sin θ = 12/37 দিয়ে। 35/37 হ'ল cos θ, 12/35 এ স্পৰ্শক পুনৰায় কয়, আৰু 37/12 হ'ল cosec θ। "
 "পৰীক্ষা: tan θ = 12/35 ৰ বাবে sin θ = 12/37।")

R[71] = (
 "The 12-35-37 triangle gives cos θ = 35/37. 12/37 is sin θ, 12/35 repeats the tangent, and 37/35 is sec θ. "
 "Check: for tan θ = 12/35 the cosine is 35/37.",
 "12-35-37 ত্ৰিভুজে cos θ = 35/37 দিয়ে। 12/37 হ'ল sin θ, 12/35 এ স্পৰ্শক পুনৰায় কয়, আৰু 37/35 হ'ল sec θ। "
 "পৰীক্ষা: tan θ = 12/35 ৰ বাবে cos θ = 35/37।")

R[72] = (
 "tan 60° = √3, so θ = 60°. 30° has tangent 1/√3, 45° has tangent 1, and 75° is not a standard angle. "
 "Check: tan θ = √3 gives θ = 60°.",
 "tan 60° = √3, গতিকে θ = 60°। 30° ৰ স্পৰ্শক 1/√3, 45° ৰ স্পৰ্শক 1, আৰু 75° প্ৰামাণিক কোণ নহয। পৰীক্ষা: tan θ = "
 "√3 ৰ পৰা θ = 60°।")

R[73] = (
 "Cosecant is the reciprocal of the sine, so cosec θ = 13/5. 5/13 repeats the sine, 13/12 is sec θ, and 1 would mean "
 "sin θ = 1. Check: for sin θ = 5/13 the cosecant is 13/5.",
 "Cosecant হ'ল sine ৰ বিপৰীত, গতিকে cosec θ = 13/5। 5/13 এ sine পুনৰায় কয়, 13/12 হ'ল sec θ, আৰু 1 ৰ অৰ্থ "
 "sin θ = 1। পৰীক্ষা: sin θ = 5/13 ৰ বাবে cosec θ = 13/5।")

R[74] = (
 "Secant is the reciprocal of the cosine, so sec θ = 17/8. 8/17 repeats the cosine, 17/15 is cosec θ, and 1 would mean "
 "cos θ = 1. Check: for cos θ = 8/17 the secant is 17/8.",
 "Secant হ'ল cosine ৰ বিপৰীত, গতিকে sec θ = 17/8। 8/17 এ cosine পুনৰায় কয়, 17/15 হ'ল cosec θ, আৰু 1 ৰ অৰ্থ "
 "cos θ = 1। পৰীক্ষা: cos θ = 8/17 ৰ বাবে sec θ = 17/8।")

R[75] = (
 "Cotangent is the reciprocal of the tangent, so cot θ = 12/5. 5/12 repeats the tangent, 12/13 is cos θ, and 1 would "
 "mean tan θ = 1. Check: for tan θ = 5/12 the cotangent is 12/5.",
 "Cotangent হ'ল tangent ৰ বিপৰীত, গতিকে cot θ = 12/5। 5/12 এ tangent পুনৰায় কয়, 12/13 হ'ল cos θ, আৰু 1 ৰ অৰ্থ "
 "tan θ = 1। পৰীক্ষা: tan θ = 5/12 ৰ বাবে cot θ = 12/5।")

R[76] = (
 "sin²θ + cos²θ = 1 is the fundamental identity, true for every angle. 0, sin θ and cos θ are single values or wrong "
 "constants. Check: sin²θ + cos²θ simplifies to 1.",
 "sin²θ + cos²θ = 1 হ'ল মূল অভেদ, প্ৰতিটো কোণৰ বাবে সতয। 0, sin θ আৰু cos θ একক মান বা ভুল ধ্ৰুবক। পৰীক্ষা: "
 "sin²θ + cos²θ = 1।")

R[77] = (
 "Dividing sin²θ + cos²θ = 1 by cos²θ gives tan²θ + 1 = sec²θ, so the expression is sec²θ. 1 would be the identity "
 "without the tangent term, and 0 and sin θ are wrong. "
 "Check: 1 + tan²θ simplifies to sec²θ.",
 "sin²θ + cos²θ = 1 ক cos²θ ৰে হৰণ কৰিলে tan²θ + 1 = sec²θ, গতিকে ৰাশিটো sec²θ। 1 হ'ল tangent পদ অবিহনে অভেদ, "
 "আৰু 0 তথা sin θ ভুল। পৰীক্ষা: 1 + tan²θ = sec²θ।")

R[78] = (
 "Cotangent is the reciprocal of the tangent, so the product is 1 for every angle where both exist. 0 would need one "
 "factor to be zero, and sin θ and cos θ are single values. "
 "Check: tan θ x cot θ simplifies to 1.",
 "Cotangent হ'ল tangent ৰ বিপৰীত, গতিকে গুণফল 1, য'ত দুয়ো আছে তাত। 0 ৰ বাবে এটা উৎপাদক শূন্য হ'ব লাগে, আৰু "
 "sin θ তথা cos θ একক মান। পৰীক্ষা: tan θ x cot θ = 1।")

R[79] = (
 "sin(90° - θ) = cos θ, so the ratio is cos θ/cos θ = 1. 0 would need the numerator to vanish, and sin θ and cos θ are "
 "the terms themselves. Check: sin(90° - θ)/cos θ simplifies to 1.",
 "sin(90° - θ) = cos θ, গতিকে অনুপাত cos θ/cos θ = 1। 0 ৰ বাবে লৱ শূন্য হ'ব লাগে, আৰু sin θ তথা cos θ হ'ল পদবোৰ "
 "নিজেই। পৰীক্ষা: sin(90° - θ)/cos θ = 1।")

R[80] = (
 "cos(90° - θ) = sin θ, so the ratio is sin θ/sin θ = 1. 0 would need the numerator to vanish, and sin θ and cos θ are "
 "the terms themselves. Check: cos(90° - θ)/sin θ simplifies to 1.",
 "cos(90° - θ) = sin θ, গতিকে অনুপাত sin θ/sin θ = 1। 0 ৰ বাবে লৱ শূন্য হ'ব লাগে, আৰু sin θ তথা cos θ হ'ল পদবোৰ "
 "নিজেই। পৰীক্ষা: cos(90° - θ)/sin θ = 1।")

R[81] = (
 "80° + 10° = 90°, so cos 80° = sin 10° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: cos 80° - sin 10° is 0.",
 "80° + 10° = 90°, গতিকে cos 80° = sin 10° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: cos 80° - sin 10° = 0।")

R[82] = (
 "cos 60° = 1/2 and sin 30° = 1/2, so the difference is 0. 1 and -1 are wrong values, and 2 is their sum. "
 "Check: cos 60° - sin 30° is 0.",
 "cos 60° = 1/2 আৰু sin 30° = 1/2, গতিকে পাৰ্থক্য 0। 1 আৰু -1 ভুল মান, আৰু 2 সিহঁতৰ যোগফল। পৰীক্ষা: cos 60° - "
 "sin 30° = 0।")

R[83] = (
 "50° and 40° are complementary, so cos 50° = sin 40° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: cos 50° - sin 40° is 0.",
 "50° আৰু 40° পৰিপূৰক, গতিকে cos 50° = sin 40° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: cos 50° - sin 40° = 0।")

R[84] = (
 "25° + 65° = 90°, so cos 25° = sin 65° and the difference is 0. 1, -1 and 2 are wrong values. "
 "Check: cos 25° - sin 65° is 0.",
 "25° + 65° = 90°, গতিকে cos 25° = sin 65° আৰু পাৰ্থক্য 0। 1, -1 আৰু 2 ভুল মান। পৰীক্ষা: cos 25° - sin 65° = 0।")

R[85] = (
 "cot 45° is 1/tan 45° = 1, so the product is 1. 1/2 is sin 30°, 2 is cot 30°, and √3 is tan 60°. "
 "Check: tan 45° x cot 45° equals 1.",
 "cot 45° = 1/tan 45° = 1, গতিকে গুণফল 1। 1/2 হ'ল sin 30°, 2 হ'ল cot 30°, আৰু √3 হ'ল tan 60°। পৰীক্ষা: tan 45° x "
 "cot 45° = 1।")

R[86] = (
 "sec 30° is 1/cos 30° = 1/(√3/2) = 2/√3. 1/2 is cos 60°, 2 is sec 60°, and 1 is sec 0°. "
 "Check: sec 30° equals 2/√3.",
 "sec 30° = 1/cos 30° = 1/(√3/2) = 2/√3। 1/2 হ'ল cos 60°, 2 হ'ল sec 60°, আৰু 1 হ'ল sec 0°। পৰীক্ষা: sec 30° = 2/√3।")

R[87] = (
 "cosec 45° is 1/sin 45° = 1/(1/√2) = √2. 1/2 is sin 30°, 1 is sin 90°, and 2 is cosec 30°. "
 "Check: cosec 45° equals √2.",
 "cosec 45° = 1/sin 45° = 1/(1/√2) = √2। 1/2 হ'ল sin 30°, 1 হ'ল sin 90°, আৰু 2 হ'ল cosec 30°। পৰীক্ষা: cosec 45° = "
 "√2।")

R[88] = (
 "cot 60° is 1/tan 60° = 1/√3. 1/2 is sin 30°, 1 is cot 45°, and 2 is cot 30°. "
 "Check: cot 60° equals 1/√3.",
 "cot 60° = 1/tan 60° = 1/√3। 1/2 হ'ল sin 30°, 1 হ'ল cot 45°, আৰু 2 হ'ল cot 30°। পৰীক্ষা: cot 60° = 1/√3।")

R[89] = (
 "The 20-21-29 triangle gives sin θ = 20/29. 21/29 is cos θ, 20/21 repeats the tangent, and 29/20 is cosec θ. "
 "Check: for tan θ = 20/21 the sine is 20/29.",
 "20-21-29 ত্ৰিভুজে sin θ = 20/29 দিয়ে। 21/29 হ'ল cos θ, 20/21 এ স্পৰ্শক পুনৰায় কয়, আৰু 29/20 হ'ল cosec θ। "
 "পৰীক্ষা: tan θ = 20/21 ৰ বাবে sin θ = 20/29।")

R[90] = (
 "The 20-21-29 triangle gives cos θ = 21/29. 20/29 is sin θ, 20/21 repeats the tangent, and 29/21 is sec θ. "
 "Check: for tan θ = 20/21 the cosine is 21/29.",
 "20-21-29 ত্ৰিভুজে cos θ = 21/29 দিয়ে। 20/29 হ'ল sin θ, 20/21 এ স্পৰ্শক পুনৰায় কয়, আৰু 29/21 হ'ল sec θ। "
 "পৰীক্ষা: tan θ = 20/21 ৰ বাবে cos θ = 21/29।")

R[91] = (
 "The 28-45-53 triangle gives sin θ = 28/53. 45/53 is cos θ, 28/45 repeats the tangent, and 53/28 is cosec θ. "
 "Check: for tan θ = 28/45 the sine is 28/53.",
 "28-45-53 ত্ৰিভুজে sin θ = 28/53 দিয়ে। 45/53 হ'ল cos θ, 28/45 এ স্পৰ্শক পুনৰায় কয়, আৰু 53/28 হ'ল cosec θ। "
 "পৰীক্ষা: tan θ = 28/45 ৰ বাবে sin θ = 28/53।")

R[92] = (
 "The 28-45-53 triangle gives cos θ = 45/53. 28/53 is sin θ, 28/45 repeats the tangent, and 53/45 is sec θ. "
 "Check: for tan θ = 28/45 the cosine is 45/53.",
 "28-45-53 ত্ৰিভুজে cos θ = 45/53 দিয়ে। 28/53 হ'ল sin θ, 28/45 এ স্পৰ্শক পুনৰায় কয, আৰু 53/45 হ'ল sec θ। "
 "পৰীক্ষা: tan θ = 28/45 ৰ বাবে cos θ = 45/53।")

R[93] = (
 "tan 30° = 1/√3, so θ = 30°. 45° has tangent 1, 60° has tangent √3, and 15° is not a standard angle. "
 "Check: tan θ = 1/√3 gives θ = 30°.",
 "tan 30° = 1/√3, গতিকে θ = 30°। 45° ৰ স্পৰ্শক 1, 60° ৰ স্পৰ্শক √3, আৰু 15° প্ৰামাণিক কোণ নহয। পৰীক্ষা: "
 "tan θ = 1/√3 ৰ পৰা θ = 30°।")

R[94] = (
 "Cosecant is the reciprocal of the sine, so cosec θ = 25/7. 7/25 repeats the sine, 25/24 is sec θ, and 1 would mean "
 "sin θ = 1. Check: for sin θ = 7/25 the cosecant is 25/7.",
 "Cosecant হ'ল sine ৰ বিপৰীত, গতিকে cosec θ = 25/7। 7/25 এ sine পুনৰায় কয়, 25/24 হ'ল sec θ, আৰু 1 ৰ অৰ্থ "
 "sin θ = 1। পৰীক্ষা: sin θ = 7/25 ৰ বাবে cosec θ = 25/7।")

R[95] = (
 "Secant is the reciprocal of the cosine, so sec θ = 17/15. 15/17 repeats the cosine, 17/8 is cosec θ, and 1 would "
 "mean cos θ = 1. Check: for cos θ = 15/17 the secant is 17/15.",
 "Secant হ'ল cosine ৰ বিপৰীত, গতিকে sec θ = 17/15। 15/17 এ cosine পুনৰায় কয, 17/8 হ'ল cosec θ, আৰু 1 ৰ অৰ্থ "
 "cos θ = 1। পৰীক্ষা: cos θ = 15/17 ৰ বাবে sec θ = 17/15।")

S[76] = ("Simplify: sin²θ + cos²θ.",
 "সৰল কৰা: sin²θ + cos²θ।",
 [("0", "0"), ("sin θ", "sin θ (sine θ)"), ("cos θ", "cos θ (cosine θ)"), ("1", "1")], 3)
S[77] = ("Simplify: 1 + tan²θ.",
 "সৰল কৰা: 1 + tan²θ।",
 [("0", "0"), ("1", "1"), ("sec²θ", "sec θ ৰ বৰ্গ"), ("sin θ", "sin θ (sine θ)")], 2)
S[78] = ("Simplify: tan θ x cot θ.",
 "সৰল কৰা: tan θ x cot θ।",
 [("0", "0"), ("1", "1"), ("sin θ", "sin θ (sine θ)"), ("cos θ", "cos θ (cosine θ)")], 1)
S[79] = ("Simplify: sin(90° - θ) / cos θ.",
 "সৰল কৰা: sin(90° - θ) / cos θ।",
 [("1", "1"), ("0", "0"), ("sin θ", "sin θ (sine θ)"), ("cos θ", "cos θ (cosine θ)")], 0)
S[80] = ("Simplify: cos(90° - θ) / sin θ.",
 "সৰল কৰা: cos(90° - θ) / sin θ।",
 [("0", "0"), ("sin θ", "sin θ (sine θ)"), ("cos θ", "cos θ (cosine θ)"), ("1", "1")], 3)

X[64] = ("The complementary rule is cos x = sin(90° - x), and 48° + 42° makes exactly 90°.")
X[65] = ("The complementary rule is cos x = sin(90° - x), and 62° + 28° makes exactly 90°.")
X[66] = ("The 9-40-41 triple makes both ratios exact, so the sine needs no square root.")
X[67] = ("The 9-40-41 triple makes both ratios exact, so the cosine needs no square root.")
X[68] = ("The 11-60-61 triple makes both ratios exact, so the sine needs no square root.")
X[69] = ("The 11-60-61 triple makes both ratios exact, so the cosine needs no square root.")
X[70] = ("The 12-35-37 triple makes both ratios exact, so the sine needs no square root.")
X[71] = ("The 12-35-37 triple makes both ratios exact, so the cosine needs no square root.")
X[72] = ("Only 60° has the tangent √3 among the standard acute angles, so no other option fits.")
X[76] = ("The identity holds for every angle, not only for the standard ones.")
X[81] = ("The complementary rule is cos x = sin(90° - x), and 80° + 10° makes exactly 90°.")
X[82] = ("Both standard values are a half, so the subtraction leaves nothing behind.")
X[83] = ("The complementary rule is cos x = sin(90° - x), and 50° + 40° makes exactly 90°.")
X[84] = ("The complementary rule is cos x = sin(90° - x), and 25° + 65° makes exactly 90°.")
X[85] = ("The tangent and its reciprocal multiply to one at every angle where both are defined.")
X[86] = ("The cosine of 30° is √3/2, and its reciprocal is 2/√3, which is greater than one.")
X[87] = ("The sine of 45° is 1/√2, and its reciprocal is √2, which is greater than one.")
X[88] = ("The tangent of 60° is √3, and its reciprocal is 1/√3, which is less than one.")
X[89] = ("The 20-21-29 triple makes both ratios exact, so the sine needs no square root.")
X[90] = ("The 20-21-29 triple makes both ratios exact, so the cosine needs no square root.")
X[91] = ("The 28-45-53 triple makes both ratios exact, so the sine needs no square root.")
X[92] = ("The 28-45-53 triple makes both ratios exact, so the cosine needs no square root.")
X[93] = ("Only 30° has the tangent 1/√3 among the standard acute angles, so no other option fits.")
T[64] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 48° + 42° = 90°।")
T[65] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 62° + 28° = 90°।")
T[66] = ("9-40-41 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[67] = ("9-40-41 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[68] = ("11-60-61 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[69] = ("11-60-61 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[70] = ("12-35-37 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[71] = ("12-35-37 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[72] = ("প্ৰামাণিক সূক্ষ্ম কোণবোৰৰ ভিতৰত কেৱল 60° ৰ tangent √3, গতিকে আন কোনো বিকল্প নিমিলে।")
T[76] = ("এই অভেদ প্ৰতিটো কোণৰ বাবে সত্য, কেৱল প্ৰামাণিক কোণৰ বাবে নহয়।")
T[81] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 80° + 10° = 90°।")
T[82] = ("দুয়ো প্ৰামাণিক মান 1/2, গতিকে বিয়োগ কৰিলে একো নাথাকে।")
T[83] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 50° + 40° = 90°।")
T[84] = ("পৰিপূৰক নিয়ম cos x = sin(90° - x), আৰু 25° + 65° = 90°।")
T[85] = ("স্পৰ্শক আৰু তাৰ বিপৰীতৰ গুণফল 1, য'ত দুয়ো সংজ্ঞাত তাত।")
T[86] = ("30° ৰ cosine √3/2, আৰু তাৰ বিপৰীত 2/√3, যি একতকৈ ডাঙৰ।")
T[87] = ("45° ৰ sine 1/√2, আৰু তাৰ বিপৰীত √2, যি একতকৈ ডাঙৰ।")
T[88] = ("60° ৰ tangent √3, আৰু তাৰ বিপৰীত 1/√3, যি একতকৈ সৰু।")
T[89] = ("20-21-29 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[90] = ("20-21-29 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[91] = ("28-45-53 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে sine ত বৰ্গমূল নালাগে।")
T[92] = ("28-45-53 ত্ৰিভুজে দুয়ো অনুপাত নিখুঁত কৰি দিয়ে, গতিকে cosine ত বৰ্গমূল নালাগে।")
T[93] = ("প্ৰামাণিক সূক্ষ্ম কোণবোৰৰ ভিতৰত কেৱল 30° ৰ tangent 1/√3, গতিকে আন কোনো বিকল্প নিমিলে।")
