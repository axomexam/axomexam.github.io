"""Quadratic and linear equations, batch 1387, rows 33-64."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[48] = ("If α and β are the roots of x² - 8x + 15 = 0, find α + β.",
 "যদি α আৰু β x² - 8x + 15 = 0 ৰ মূল, তেন্তে α + β নিৰ্ণয় কৰা।",
 [("8", "8"), ("15", "15"), ("-15", "-15"), ("-8", "-8")], 0)
S[50] = ("If α and β are the roots of x² + 4x - 12 = 0, find α + β.",
 "যদি α আৰু β x² + 4x - 12 = 0 ৰ মূল, তেন্তে α + β নিৰ্ণয় কৰা।",
 [("-12", "-12"), ("-4", "-4"), ("12", "12"), ("4", "4")], 1)
S[52] = ("If α and β are the roots of x² - 6x + 8 = 0, find α + β.",
 "যদি α আৰু β x² - 6x + 8 = 0 ৰ মূল, তেন্তে α + β নিৰ্ণয় কৰা।",
 [("8", "8"), ("-8", "-8"), ("6", "6"), ("-6", "-6")], 2)
S[54] = ("Form the quadratic equation whose roots are -3 and 9.",
 "যি দ্বিঘাত সমীকৰণৰ মূল -3 আৰু 9, সেয়া গঠন কৰা।",
 [("x² - 6x - 27 = 0", "x² - 6x - 27 = 0"), ("x² + 6x - 27 = 0", "x² + 6x - 27 = 0"),
  ("x² - 6x + 27 = 0", "x² - 6x + 27 = 0"), ("x² - 27x + 6 = 0", "x² - 27x + 6 = 0")], 0)
S[55] = ("Form the quadratic equation whose roots are 7 and -4.",
 "যি দ্বিঘাত সমীকৰণৰ মূল 7 আৰু -4, সেয়া গঠন কৰা।",
 [("x² - 3x - 28 = 0", "x² - 3x - 28 = 0"), ("x² + 3x - 28 = 0", "x² + 3x - 28 = 0"),
  ("x² - 3x + 28 = 0", "x² - 3x + 28 = 0"), ("x² - 28x + 3 = 0", "x² - 28x + 3 = 0")], 0)
S[56] = ("Form the quadratic equation whose roots are 2 and 2.",
 "যি দ্বিঘাত সমীকৰণৰ মূল 2 আৰু 2, সেয়া গঠন কৰা।",
 [("x² - 4x + 4 = 0", "x² - 4x + 4 = 0"), ("x² + 4x + 4 = 0", "x² + 4x + 4 = 0"),
  ("x² - 4x - 4 = 0", "x² - 4x - 4 = 0"), ("x² + 4x - 4 = 0", "x² + 4x - 4 = 0")], 0)
S[64] = ("Solve the system: 4x + 3y = 18 and 2x - 3y = 0.",
 "সমীকৰণৰ জোৰটো সমাধান কৰা: 4x + 3y = 18 আৰু 2x - 3y = 0।",
 [("x = 2 আৰু y = 3", "x = 2 আৰু y = 3"), ("x = 4 আৰু y = 1", "x = 4 আৰু y = 1"),
  ("x = 3 আৰু y = 2", "x = 3 আৰু y = 2"), ("x = 1 আৰু y = 4", "x = 1 আৰু y = 4")], 2)

R[33] = (
 "Equal roots need k² = 4 x 1 x 25 = 100, so the positive value is 10. 5 is half of it, 20 doubles it, and 25 is the "
 "constant term. Check: x² + 10x + 25 = 0 has equal roots.",
 "সমান মূলৰ বাবে k² = 4 x 1 x 25 = 100 লাগে, গতিকে ধনাত্মক মান 10। 5 তাৰ আধা, 20 তাৰ দুগুণ, আৰু 25 ধ্ৰুৱক পদ। "
 "পৰীক্ষা: x² + 10x + 25 = 0 ৰ মূল সমান।")

R[34] = (
 "Cross multiplying gives x + 1 = 3x - 3, so 4 = 2x and x = 2. 3 is the value of the ratio, 1 makes the denominator "
 "zero, and 4 is twice the answer. Check: (2 + 1)/(2 - 1) = 3.",
 "কাষে কাষে গুণ কৰিলে x + 1 = 3x - 3, গতিকে 4 = 2x আৰু x = 2। 3 হ'ল অনুপাতৰ মান, 1 এ হৰ শূন্য কৰে, আৰু 4 উত্তৰৰ "
 "দুগুণ। পৰীক্ষা: (2 + 1)/(2 - 1) = 3।")

R[35] = (
 "Cross multiplying gives x + 2 = 3x - 3, so 5 = 2x and x = 5/2. 3/2 drops a term, 3 is the ratio itself, and 7/2 "
 "adds a term that is not there. Check: (5/2 + 2)/(5/2 - 1) = 3.",
 "কাষে কাষে গুণ কৰিলে x + 2 = 3x - 3, গতিকে 5 = 2x আৰু x = 5/2। 3/2 এ এটা পদ এৰে, 3 অনুপাত নিজেই, আৰু 7/2 এ নথকা "
 "পদ যোগ কৰে। পৰীক্ষা: (5/2 + 2)/(5/2 - 1) = 3।")

R[36] = (
 "Cross multiplying gives x + 3 = 3x - 6, so 9 = 2x and x = 9/2. 7/2 drops a term, 11/2 adds one, and 5 is a wrong "
 "value. Check: (9/2 + 3)/(9/2 - 2) = 3.",
 "কাষে কাষে গুণ কৰিলে x + 3 = 3x - 6, গতিকে 9 = 2x আৰু x = 9/2। 7/2 এ এটা পদ এৰে, 11/2 এ এটা যোগ কৰে, আৰু 5 ভুল "
 "মান। পৰীক্ষা: (9/2 + 3)/(9/2 - 2) = 3।")

R[37] = (
 "Substituting x = 2 gives 4 - 10 + k = 0, so k = 6. -6 has the wrong sign, 7 and 5 are wrong values. "
 "Check: x = 2 satisfies x² - 5x + 6 = 0.",
 "x = 2 বহলাই দিলে 4 - 10 + k = 0, গতিকে k = 6। -6 ৰ চিহ্ন ভুল, আৰু 7 তথা 5 ভুল মান। পৰীক্ষা: x = 2 এ "
 "x² - 5x + 6 = 0 সিদ্ধ কৰে।")

R[38] = (
 "Substituting x = 3 gives 9 - 21 + k = 0, so k = 12. -12 has the wrong sign, 13 and 11 are wrong values. "
 "Check: x = 3 satisfies x² - 7x + 12 = 0.",
 "x = 3 বহলাই দিলে 9 - 21 + k = 0, গতিকে k = 12। -12 ৰ চিহ্ন ভুল, আৰু 13 তথা 11 ভুল মান। পৰীক্ষা: x = 3 এ "
 "x² - 7x + 12 = 0 সিদ্ধ কৰে।")

R[39] = (
 "Substituting x = 5 gives 25 + 15 + k = 0, so k = -40. 40 has the wrong sign, -39 and -41 are wrong values. "
 "Check: x = 5 satisfies x² + 3x - 40 = 0.",
 "x = 5 বহলাই দিলে 25 + 15 + k = 0, গতিকে k = -40। 40 ৰ চিহ্ন ভুল, আৰু -39 তথা -41 ভুল মান। পৰীক্ষা: x = 5 এ "
 "x² + 3x - 40 = 0 সিদ্ধ কৰে।")

R[40] = (
 "Substituting x = 4 gives 16 - 36 + k = 0, so k = 20. -20 has the wrong sign, 21 and 19 are wrong values. "
 "Check: x = 4 satisfies x² - 9x + 20 = 0.",
 "x = 4 বহলাই দিলে 16 - 36 + k = 0, গতিকে k = 20। -20 ৰ চিহ্ন ভুল, আৰু 21 তথা 19 ভুল মান। পৰীক্ষা: x = 4 এ "
 "x² - 9x + 20 = 0 সিদ্ধ কৰে।")

R[41] = (
 "The larger number is (20 + 4)/2 = 12. 8 is the smaller one, 20 is the sum, and 4 is the difference. "
 "Check: 12 and 8 differ by 4 and add to 20.",
 "ডাঙৰ সংখ্যা (20 + 4)/2 = 12। 8 সৰু সংখ্যাটো, 20 যোগফল, আৰু 4 পাৰ্থক্য। পৰীক্ষা: 12 আৰু 8 ৰ পাৰ্থক্য 4 আৰু "
 "যোগফল 20।")

R[42] = (
 "The larger number is (25 + 5)/2 = 15. 10 is the smaller one, 25 is the sum, and 5 is the difference. "
 "Check: 15 and 10 differ by 5 and add to 25.",
 "ডাঙৰ সংখ্যা (25 + 5)/2 = 15। 10 সৰু সংখ্যাটো, 25 যোগফল, আৰু 5 পাৰ্থক্য। পৰীক্ষা: 15 আৰু 10 ৰ পাৰ্থক্য 5 আৰু "
 "যোগফল 25।")

R[43] = (
 "The larger number is (25 + 15)/2 = 20. 5 is the smaller one, 25 is the sum, and 15 is the difference. "
 "Check: 20 and 5 differ by 15 and add to 25.",
 "ডাঙৰ সংখ্যা (25 + 15)/2 = 20। 5 সৰু সংখ্যাটো, 25 যোগফল, আৰু 15 পাৰ্থক্য। পৰীক্ষা: 20 আৰু 5 ৰ পাৰ্থক্য 15 আৰু "
 "যোগফল 25।")

R[44] = (
 "Multiplying x + 1/x = 3 by x gives x² + 1 = 3x, that is x² - 3x + 1 = 0. The first option has the wrong sign on x, "
 "the second on the constant, and the third on both. "
 "Check: x + 1/x = 3 leads to x² - 3x + 1 = 0.",
 "x + 1/x = 3 ক x ৰে গুণ কৰিলে x² + 1 = 3x, অৰ্থাৎ x² - 3x + 1 = 0। প্ৰথম বিকল্পত x ৰ চিহ্ন ভুল, দ্বিতীয়টোত "
 "ধ্ৰুৱকৰ, আৰু তৃতীয়টোত দুয়োটাৰ। পৰীক্ষা: x + 1/x = 3 ৰ পৰা x² - 3x + 1 = 0।")

R[45] = (
 "Multiplying by x gives x² + 1 = 4x, that is x² - 4x + 1 = 0. The first option has the wrong sign on x, the second on "
 "the constant, and the third on both. Check: x + 1/x = 4 leads to x² - 4x + 1 = 0.",
 "x ৰে গুণ কৰিলে x² + 1 = 4x, অৰ্থাৎ x² - 4x + 1 = 0। প্ৰথম বিকল্পত x ৰ চিহ্ন ভুল, দ্বিতীয়টোত ধ্ৰুৱকৰ, আৰু "
 "তৃতীয়টোত দুয়োটাৰ। পৰীক্ষা: x + 1/x = 4 ৰ পৰা x² - 4x + 1 = 0।")

R[46] = (
 "Multiplying by x gives x² + 1 = 5x, that is x² - 5x + 1 = 0. The first option has the wrong sign on x, the second on "
 "the constant, and the third on both. Check: x + 1/x = 5 leads to x² - 5x + 1 = 0.",
 "x ৰে গুণ কৰিলে x² + 1 = 5x, অৰ্থাৎ x² - 5x + 1 = 0। প্ৰথম বিকল্পত x ৰ চিহ্ন ভুল, দ্বিতীয়টোত ধ্ৰুৱকৰ, আৰু "
 "তৃতীয়টোত দুয়োটাৰ। পৰীক্ষা: x + 1/x = 5 ৰ পৰা x² - 5x + 1 = 0।")

R[47] = (
 "Multiplying by x gives x² + 1 = 6x, that is x² - 6x + 1 = 0. The first option has the wrong sign on x, the second on "
 "the constant, and the third on both. Check: x + 1/x = 6 leads to x² - 6x + 1 = 0.",
 "x ৰে গুণ কৰিলে x² + 1 = 6x, অৰ্থাৎ x² - 6x + 1 = 0। প্ৰথম বিকল্পত x ৰ চিহ্ন ভুল, দ্বিতীয়টোত ধ্ৰুৱকৰ, আৰু "
 "তৃতীয়টোত দুয়োটাৰ। পৰীক্ষা: x + 1/x = 6 ৰ পৰা x² - 6x + 1 = 0।")

R[48] = (
 "The sum of the roots is -b/a = 8. 15 is the product, -15 is its negative, and -8 has the wrong sign. "
 "Check: the roots of x² - 8x + 15 = 0 add up to 8.",
 "মূলৰ যোগফল -b/a = 8। 15 গুণফল, -15 তাৰ ঋণাত্মক, আৰু -8 ৰ চিহ্ন ভুল। পৰীক্ষা: x² - 8x + 15 = 0 ৰ মূলৰ যোগফল 8।")

R[49] = (
 "With a = 2 and b = -11 the sum is 11/2. 11 forgets to divide by 2, 5/2 is the product divided by a, and -5/2 has "
 "the wrong sign. Check: the roots of 2x² - 11x + 5 = 0 add up to 11/2.",
 "a = 2 আৰু b = -11 লৈ যোগফল 11/2। 11 এ 2 ৰে হৰণ পাহৰে, 5/2 হ'ল গুণফল ভাগ a, আৰু -5/2 ৰ চিহ্ন ভুল। পৰীক্ষা: "
 "2x² - 11x + 5 = 0 ৰ মূলৰ যোগফল 11/2।")

R[50] = (
 "The sum is -b/a = -4. -12 is the product, 12 is its negative, and 4 has the wrong sign. "
 "Check: the roots of x² + 4x - 12 = 0 add up to -4.",
 "যোগফল -b/a = -4। -12 গুণফল, 12 তাৰ ঋণাত্মক, আৰু 4 ৰ চিহ্ন ভুল। পৰীক্ষা: x² + 4x - 12 = 0 ৰ মূলৰ যোগফল -4।")

R[51] = (
 "With a = 3 and b = -10 the sum is 10/3. 10 forgets to divide by 3, 1 is the product divided by a, and -1 has the "
 "wrong sign. Check: the roots of 3x² - 10x + 3 = 0 add up to 10/3.",
 "a = 3 আৰু b = -10 লৈ যোগফল 10/3। 10 এ 3 ৰে হৰণ পাহৰে, 1 হ'ল গুণফল ভাগ a, আৰু -1 ৰ চিহ্ন ভুল। পৰীক্ষা: "
 "3x² - 10x + 3 = 0 ৰ মূলৰ যোগফল 10/3।")

R[52] = (
 "The sum is -b/a = 6. 8 is the product, -8 is its negative, and -6 has the wrong sign. "
 "Check: the roots of x² - 6x + 8 = 0 add up to 6.",
 "যোগফল -b/a = 6। 8 গুণফল, -8 তাৰ ঋণাত্মক, আৰু -6 ৰ চিহ্ন ভুল। পৰীক্ষা: x² - 6x + 8 = 0 ৰ মূলৰ যোগফল 6।")

R[53] = (
 "The sum of 6 and 2 is 8 and the product 12, so the equation is x² - 8x + 12 = 0. The first option has the wrong sign "
 "on the constant, the second on x, and the third swaps the numbers. "
 "Check: x² - 8x + 12 = 0 has the roots 6 and 2.",
 "6 আৰু 2 ৰ যোগফল 8 আৰু গুণফল 12, গতিকে সমীকৰণ x² - 8x + 12 = 0। প্ৰথম বিকল্পত ধ্ৰুৱকৰ চিহ্ন ভুল, দ্বিতীয়টোত x ৰ, "
 "আৰু তৃতীয়টোৱে সংখ্যা সলনি কৰে। পৰীক্ষা: x² - 8x + 12 = 0 ৰ মূল 6 আৰু 2।")

R[54] = (
 "The sum of -3 and 9 is 6 and the product is -27, so the equation is x² - 6x - 27 = 0. The second option has the "
 "wrong sign on x, the third on the constant, and the fourth swaps the numbers. "
 "Check: x² - 6x - 27 = 0 has the roots -3 and 9.",
 "-3 আৰু 9 ৰ যোগফল 6 আৰু গুণফল -27, গতিকে সমীকৰণ x² - 6x - 27 = 0। দ্বিতীয় বিকল্পত x ৰ চিহ্ন ভুল, তৃতীয়টোত "
 "ধ্ৰুৱকৰ, আৰু চতুৰ্থটোৱে সংখ্যা সলনি কৰে। পৰীক্ষা: x² - 6x - 27 = 0 ৰ মূল -3 আৰু 9।")

R[55] = (
 "The sum of 7 and -4 is 3 and the product is -28, so the equation is x² - 3x - 28 = 0. The second option has the "
 "wrong sign on x, the third on the constant, and the fourth swaps the numbers. "
 "Check: x² - 3x - 28 = 0 has the roots 7 and -4.",
 "7 আৰু -4 ৰ যোগফল 3 আৰু গুণফল -28, গতিকে সমীকৰণ x² - 3x - 28 = 0। দ্বিতীয় বিকল্পত x ৰ চিহ্ন ভুল, তৃতীয়টোত "
 "ধ্ৰুৱকৰ, আৰু চতুৰ্থটোৱে সংখ্যা সলনি কৰে। পৰীক্ষা: x² - 3x - 28 = 0 ৰ মূল 7 আৰু -4।")

R[56] = (
 "Both roots are 2, so the sum is 4 and the product 4, giving x² - 4x + 4 = 0. The second option has the wrong sign on "
 "x, the third on the constant, and the fourth on both. "
 "Check: x² - 4x + 4 = 0 has the repeated root 2.",
 "দুয়ো মূল 2, গতিকে যোগফল 4 আৰু গুণফল 4, যাৰ পৰা x² - 4x + 4 = 0। দ্বিতীয় বিকল্পত x ৰ চিহ্ন ভুল, তৃতীয়টোত "
 "ধ্ৰুৱকৰ, আৰু চতুৰ্থটোত দুয়োটাৰ। পৰীক্ষা: x² - 4x + 4 = 0 ৰ মূল 2 পুনৰাবৃত্তি হয়।")

R[57] = (
 "Here b² - 4ac = 36 - 36 = 0, so the roots are real and equal. 36 is b² alone, 2 and 1 are wrong values. "
 "Check: the discriminant of x² + 6x + 9 = 0 is 0.",
 "ইয়াত b² - 4ac = 36 - 36 = 0, গতিকে মূল বাস্তৱ আৰু সমান। 36 কেৱল b², আৰু 2 তথা 1 ভুল মান। পৰীক্ষা: x² + 6x + 9 = "
 "0 ৰ প্ৰকাশক 0।")

R[58] = (
 "With a = 2, b = 5 and c = 2, b² - 4ac = 25 - 16 = 9, so the roots are real and unequal. 25 is b² alone, -9 has the "
 "wrong sign, and 11 is a wrong value. Check: the discriminant of 2x² + 5x + 2 = 0 is 9.",
 "a = 2, b = 5 আৰু c = 2 লৈ b² - 4ac = 25 - 16 = 9, গতিকে মূল বাস্তৱ আৰু অসমান। 25 কেৱল b², -9 ৰ চিহ্ন ভুল, আৰু "
 "11 ভুল মান। পৰীক্ষা: 2x² + 5x + 2 = 0 ৰ প্ৰকাশক 9।")

R[59] = (
 "Here b² - 4ac = 4 + 12 = 16, so the roots are real and unequal. 4 is b² alone, -16 has the wrong sign, and 18 is a "
 "wrong value. Check: the discriminant of x² - 2x - 3 = 0 is 16.",
 "ইয়াত b² - 4ac = 4 + 12 = 16, গতিকে মূল বাস্তৱ আৰু অসমান। 4 কেৱল b², -16 ৰ চিহ্ন ভুল, আৰু 18 ভুল মান। পৰীক্ষা: "
 "x² - 2x - 3 = 0 ৰ প্ৰকাশক 16।")

R[60] = (
 "With a = 4, b = -4 and c = 1, b² - 4ac = 16 - 16 = 0, so the roots are real and equal. 16 is b² alone, 2 and 1 are "
 "wrong values. Check: the discriminant of 4x² - 4x + 1 = 0 is 0.",
 "a = 4, b = -4 আৰু c = 1 লৈ b² - 4ac = 16 - 16 = 0, গতিকে মূল বাস্তৱ আৰু সমান। 16 কেৱল b², আৰু 2 তথা 1 ভুল মান। "
 "পৰীক্ষা: 4x² - 4x + 1 = 0 ৰ প্ৰকাশক 0।")

R[61] = (
 "The sum is 9 and the product 20, so the roots are 4 and 5. 4 and 6 have product 24, 3 and 5 have sum 8, and -4 and "
 "-5 have the wrong sign. Check: x² - 9x + 20 = 0 gives x = 4 or x = 5.",
 "যোগফল 9 আৰু গুণফল 20, গতিকে মূল 4 আৰু 5। 4 আৰু 6 ৰ গুণফল 24, 3 আৰু 5 ৰ যোগফল 8, আৰু -4 তথা -5 ৰ চিহ্ন ভুল। "
 "পৰীক্ষা: x² - 9x + 20 = 0 ৰ পৰা x = 4 বা x = 5।")

R[62] = (
 "The equation factors as (x + 5)(x - 3) = 0, so x = -5 or x = 3. 3 and -4 have product -12, 2 and -5 have sum -3, "
 "and -3 and 5 have the wrong signs. Check: x² + 2x - 15 = 0 gives x = -5 or x = 3.",
 "সমীকৰণটো (x + 5)(x - 3) = 0 ৰূপে বিভাজিত হয়, গতিকে x = -5 বা x = 3। 3 আৰু -4 ৰ গুণফল -12, 2 আৰু -5 ৰ যোগফল "
 "-3, আৰু -3 তথা 5 ৰ চিহ্ন ভুল। পৰীক্ষা: x² + 2x - 15 = 0 ৰ পৰা x = -5 বা x = 3।")

R[63] = (
 "The sum is 4 and the product 3, so the roots are 1 and 3. 1 and 4 have product 4, 0 and 3 have sum 3, and -1 and -3 "
 "have the wrong sign. Check: x² - 4x + 3 = 0 gives x = 1 or x = 3.",
 "যোগফল 4 আৰু গুণফল 3, গতিকে মূল 1 আৰু 3। 1 আৰু 4 ৰ গুণফল 4, 0 আৰু 3 ৰ যোগফল 3, আৰু -1 তথা -3 ৰ চিহ্ন ভুল। "
 "পৰীক্ষা: x² - 4x + 3 = 0 ৰ পৰা x = 1 বা x = 3।")

R[64] = (
 "Adding the two equations gives 6x = 18, so x = 3, and then 12 + 3y = 18 gives y = 2. x = 2, y = 3 gives 17 in the "
 "first equation, x = 4, y = 1 gives 19, and x = 1, y = 4 gives 16. "
 "Check: x = 3 and y = 2 satisfy both equations.",
 "দুয়ো সমীকৰণ যোগ কৰিলে 6x = 18, গতিকে x = 3, আৰু তাৰ পিছত 12 + 3y = 18 ৰ পৰা y = 2। x = 2, y = 3 এ প্ৰথমত 17 "
 "দিয়ে, x = 4, y = 1 এ 19, আৰু x = 1, y = 4 এ 16। পৰীক্ষা: x = 3 আৰু y = 2 দুয়ো সমীকৰণ সিদ্ধ কৰে।")

X[41] = ("The two numbers are found by halving the sum plus the difference, then the sum minus the difference.")
X[42] = ("The two numbers are found by halving the sum plus the difference, then the sum minus the difference.")
X[43] = ("The two numbers are found by halving the sum plus the difference, then the sum minus the difference.")
T[41] = ("সংখ্যা দুটা যোগফল আৰু পাৰ্থক্য যোগ কৰি আধা কৰি, তাৰ পিছত বিয়োগ কৰি আধা কৰি পোৱা যায়।")
T[42] = ("সংখ্যা দুটা যোগফল আৰু পাৰ্থক্য যোগ কৰি আধা কৰি, তাৰ পিছত বিয়োগ কৰি আধা কৰি পোৱা যায়।")
T[43] = ("সংখ্যা দুটা যোগফল আৰু পাৰ্থক্য যোগ কৰি আধা কৰি, তাৰ পিছত বিয়োগ কৰি আধা কৰি পোৱা যায়।")
T[48] = ("মূল দুটা 3 আৰু 5, যাৰ যোগফল 8, আৰু সূত্ৰ -b/a এ সেইটোৱেই দিয়ে।")
T[50] = ("মূল দুটা -6 আৰু 2, যাৰ যোগফল -4, আৰু সূত্ৰ -b/a এ সেইটোৱেই দিয়ে।")
T[52] = ("মূল দুটা 2 আৰু 4, যাৰ যোগফল 6, আৰু সূত্ৰ -b/a এ সেইটোৱেই দিয়ে।")
