"""Quadratic and linear equations, batch 1387, rows 0-32."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[1] = ("The solution of 2x + 3y = 12 and 3x + 2y = 13 is",
 "2x + 3y = 12 আৰু 3x + 2y = 13 ৰ সমাধান",
 [("x = 3 আৰু y = 2", "x = 3 আৰু y = 2"), ("x = 2 আৰু y = 3", "x = 2 আৰু y = 3"),
  ("x = 4 আৰু y = 1", "x = 4 আৰু y = 1"), ("x = 1 আৰু y = 4", "x = 1 আৰু y = 4")], 0)
S[2] = ("If α and β are the roots of x² - 7x + 12 = 0, find α + β.",
 "যদি α আৰু β x² - 7x + 12 = 0 ৰ মূল, তেন্তে α + β নিৰ্ণয় কৰা।",
 [("12", "12"), ("7", "7"), ("-12", "-12"), ("-7", "-7")], 1)
S[5] = ("If α and β are the roots of x² + 3x - 10 = 0, find α + β.",
 "যদি α আৰু β x² + 3x - 10 = 0 ৰ মূল, তেন্তে α + β নিৰ্ণয় কৰা।",
 [("-10", "-10"), ("10", "10"), ("-3", "-3"), ("3", "3")], 2)
S[9] = ("Form the quadratic equation whose roots are -2 and 7.",
 "যি দ্বিঘাত সমীকৰণৰ মূল -2 আৰু 7, সেয়া গঠন কৰা।",
 [("x² - 5x - 14 = 0", "x² - 5x - 14 = 0"), ("x² + 5x - 14 = 0", "x² + 5x - 14 = 0"),
  ("x² - 5x + 14 = 0", "x² - 5x + 14 = 0"), ("x² - 14x + 5 = 0", "x² - 14x + 5 = 0")], 0)
S[10] = ("Form the quadratic equation whose roots are 4 and -6.",
 "যি দ্বিঘাত সমীকৰণৰ মূল 4 আৰু -6, সেয়া গঠন কৰা।",
 [("x² + 2x - 24 = 0", "x² + 2x - 24 = 0"), ("x² - 2x - 24 = 0", "x² - 2x - 24 = 0"),
  ("x² + 2x + 24 = 0", "x² + 2x + 24 = 0"), ("x² - 24x - 2 = 0", "x² - 24x - 2 = 0")], 0)
S[11] = ("Form the quadratic equation whose roots are 1 and -8.",
 "যি দ্বিঘাত সমীকৰণৰ মূল 1 আৰু -8, সেয়া গঠন কৰা।",
 [("x² + 7x - 8 = 0", "x² + 7x - 8 = 0"), ("x² - 7x - 8 = 0", "x² - 7x - 8 = 0"),
  ("x² + 8x - 7 = 0", "x² + 8x - 7 = 0"), ("x² + 7x + 8 = 0", "x² + 7x + 8 = 0")], 0)
S[21] = ("Solve the equation 2x² - 7x + 3 = 0.",
 "2x² - 7x + 3 = 0 সমীকৰণটো সমাধান কৰা।",
 [("1/2, 3", "1/2, 3"), ("3, 2", "3, 2"), ("2, 1", "2, 1"), ("-3, -1", "-3, -1")], 0)
S[22] = ("Solve the system: 2x + 3y = 12 and 3x - 2y = 5.",
 "সমীকৰণৰ জোৰটো সমাধান কৰা: 2x + 3y = 12 আৰু 3x - 2y = 5।",
 [("x = 2 আৰু y = 3", "x = 2 আৰু y = 3"), ("x = 4 আৰু y = 1", "x = 4 আৰু y = 1"),
  ("x = 3 আৰু y = 2", "x = 3 আৰু y = 2"), ("x = 1 আৰু y = 4", "x = 1 আৰু y = 4")], 2)
S[23] = ("Solve the system: 3x + 2y = 16 and 2x - 3y = -11.",
 "সমীকৰণৰ জোৰটো সমাধান কৰা: 3x + 2y = 16 আৰু 2x - 3y = -11।",
 [("x = 5 আৰু y = 2", "x = 5 আৰু y = 2"), ("x = 3 আৰু y = 4", "x = 3 আৰু y = 4"),
  ("x = 1 আৰু y = 6", "x = 1 আৰু y = 6"), ("x = 2 আৰু y = 5", "x = 2 আৰু y = 5")], 3)
S[24] = ("Solve the system: 5x + 4y = 22 and 3x - 2y = 0.",
 "সমীকৰণৰ জোৰটো সমাধান কৰা: 5x + 4y = 22 আৰু 3x - 2y = 0।",
 [("x = 2 আৰু y = 3", "x = 2 আৰু y = 3"), ("x = 3 আৰু y = 2", "x = 3 আৰু y = 2"),
  ("x = 1 আৰু y = 4", "x = 1 আৰু y = 4"), ("x = 4 আৰু y = 1", "x = 4 আৰু y = 1")], 0)

R[0] = (
 "The product is 12 and the sum is 7, and 3 and 4 satisfy both, so the roots are 3 and 4. -3 and -4 have sum -7, 2 and "
 "6 have product 12 but sum 8, and 1 and 12 have sum 13. "
 "Check: x² - 7x + 12 = 0 has the roots 3 and 4.",
 "গুণফল 12 আৰু যোগফল 7, আৰু 3 আৰু 4 দুয়োটা সিদ্ধ কৰে, গতিকে মূল 3 আৰু 4। -3 আৰু -4 ৰ যোগফল -7, 2 আৰু 6 ৰ গুণফল "
 "12 কিন্তু যোগফল 8, আৰু 1 আৰু 12 ৰ যোগফল 13। পৰীক্ষা: x² - 7x + 12 = 0 ৰ মূল 3 আৰু 4।")

R[1] = (
 "Adding the two equations gives 5x + 5y = 25, so x + y = 5; with 2x + 3y = 12 this yields y = 2 and x = 3. "
 "x = 2, y = 3 fails the first equation (4 + 9 = 13), x = 4, y = 1 gives 11, and x = 1, y = 4 gives 14. "
 "Check: x = 3 and y = 2 satisfy both equations.",
 "দুয়ো সমীকৰণ যোগ কৰিলে 5x + 5y = 25, গতিকে x + y = 5; 2x + 3y = 12 ৰ সৈতে ইয়াৰ পৰা y = 2 আৰু x = 3 ওলায়। "
 "x = 2, y = 3 এ প্ৰথম সমীকৰণত 4 + 9 = 13 দিয়ে, x = 4, y = 1 এ 11, আৰু x = 1, y = 4 এ 14 দিয়ে। পৰীক্ষা: x = 3 আৰু "
 "y = 2 দুয়ো সমীকৰণ সিদ্ধ কৰে।")

R[2] = (
 "For ax² + bx + c = 0 the sum of the roots is -b/a, here -(-7)/1 = 7. 12 is the product of the roots, -12 is the "
 "negative product, and -7 has the wrong sign. "
 "Check: the roots of x² - 7x + 12 = 0 add up to 7.",
 "ax² + bx + c = 0 ৰ বাবে মূলৰ যোগফল -b/a, ইয়াত -(-7)/1 = 7। 12 হ'ল মূলৰ গুণফল, -12 ঋণাত্মক গুণফল, আৰু -7 ৰ চিহ্ন "
 "ভুল। পৰীক্ষা: x² - 7x + 12 = 0 ৰ মূলৰ যোগফল 7।")

R[3] = (
 "Here a = 2 and b = -9, so the sum of the roots is -b/a = 9/2. 9 forgets to divide by a, 2 is a itself, and -2 has "
 "the wrong sign. Check: the roots of 2x² - 9x + 4 = 0 add up to 9/2.",
 "ইয়াত a = 2 আৰু b = -9, গতিকে মূলৰ যোগফল -b/a = 9/2। 9 এ a ৰে হৰণ পাহৰে, 2 হ'ল a নিজেই, আৰু -2 ৰ চিহ্ন ভুল। "
 "পৰীক্ষা: 2x² - 9x + 4 = 0 ৰ মূলৰ যোগফল 9/2।")

R[4] = (
 "With a = 3 and b = 5 the sum of the roots is -5/3. -5 forgets to divide by 3, 2/3 uses the wrong sign, and -2/3 is "
 "the product divided by a. Check: the roots of 3x² + 5x - 2 = 0 add up to -5/3.",
 "a = 3 আৰু b = 5 লৈ মূলৰ যোগফল -5/3। -5 এ 3 ৰে হৰণ পাহৰে, 2/3 এ ভুল চিহ্ন লয়, আৰু -2/3 হ'ল গুণফল ভাগ a। পৰীক্ষা: "
 "3x² + 5x - 2 = 0 ৰ মূলৰ যোগফল -5/3।")

R[5] = (
 "The sum of the roots is -b/a = -3/1 = -3. -10 is the product of the roots, 10 is its negative, and 3 has the wrong "
 "sign. Check: the roots of x² + 3x - 10 = 0 add up to -3.",
 "মূলৰ যোগফল -b/a = -3/1 = -3। -10 হ'ল মূলৰ গুণফল, 10 তাৰ ঋণাত্মক, আৰু 3 ৰ চিহ্ন ভুল। পৰীক্ষা: x² + 3x - 10 = 0 ৰ "
 "মূলৰ যোগফল -3।")

R[6] = (
 "With a = 2 and b = 7 the sum of the roots is -7/2. -7 forgets to divide by 2, 3/2 is the product divided by a, and "
 "-3/2 uses the wrong sign. Check: the roots of 2x² + 7x + 3 = 0 add up to -7/2.",
 "a = 2 আৰু b = 7 লৈ মূলৰ যোগফল -7/2। -7 এ 2 ৰে হৰণ পাহৰে, 3/2 হ'ল গুণফল ভাগ a, আৰু -3/2 এ ভুল চিহ্ন লয়। "
 "পৰীক্ষা: 2x² + 7x + 3 = 0 ৰ মূলৰ যোগফল -7/2।")

R[7] = (
 "With a = 5 and b = -11 the sum of the roots is 11/5. 11 forgets to divide by 5, 2/5 is the product divided by a, and "
 "-2/5 uses the wrong sign. Check: the roots of 5x² - 11x + 2 = 0 add up to 11/5.",
 "a = 5 আৰু b = -11 লৈ মূলৰ যোগফল 11/5। 11 এ 5 ৰে হৰণ পাহৰে, 2/5 হ'ল গুণফল ভাগ a, আৰু -2/5 এ ভুল চিহ্ন লয়। "
 "পৰীক্ষা: 5x² - 11x + 2 = 0 ৰ মূলৰ যোগফল 11/5।")

R[8] = (
 "The sum of the roots is 8 and their product 15, so the equation is x² - 8x + 15 = 0. The second option has the wrong "
 "sign on the constant, the third swaps sum and product, and the fourth has the wrong sign on x. "
 "Check: x² - 8x + 15 = 0 has the roots 3 and 5.",
 "মূলৰ যোগফল 8 আৰু গুণফল 15, গতিকে সমীকৰণ x² - 8x + 15 = 0। দ্বিতীয় বিকল্পত ধ্ৰুৱকৰ চিহ্ন ভুল, তৃতীয়টোৱে যোগফল "
 "আৰু গুণফল সলনি কৰে, আৰু চতুৰ্থটোত x ৰ চিহ্ন ভুল। পৰীক্ষা: x² - 8x + 15 = 0 ৰ মূল 3 আৰু 5।")

R[9] = (
 "The sum of -2 and 7 is 5 and the product is -14, so the equation is x² - 5x - 14 = 0. The second option has the wrong "
 "sign on x, the third has the wrong sign on the constant, and the fourth swaps the two numbers. "
 "Check: x² - 5x - 14 = 0 has the roots -2 and 7.",
 "-2 আৰু 7 ৰ যোগফল 5 আৰু গুণফল -14, গতিকে সমীকৰণ x² - 5x - 14 = 0। দ্বিতীয় বিকল্পত x ৰ চিহ্ন ভুল, তৃতীয়টোত "
 "ধ্ৰুৱকৰ চিহ্ন ভুল, আৰু চতুৰ্থটোৱে সংখ্যা দুটা সলনি কৰে। পৰীক্ষা: x² - 5x - 14 = 0 ৰ মূল -2 আৰু 7।")

R[10] = (
 "The sum of 4 and -6 is -2 and the product is -24, so the equation is x² + 2x - 24 = 0. The second option has the "
 "wrong sign on x, the third on the constant, and the fourth swaps the numbers. "
 "Check: x² + 2x - 24 = 0 has the roots 4 and -6.",
 "4 আৰু -6 ৰ যোগফল -2 আৰু গুণফল -24, গতিকে সমীকৰণ x² + 2x - 24 = 0। দ্বিতীয় বিকল্পত x ৰ চিহ্ন ভুল, তৃতীয়টোত "
 "ধ্ৰুৱকৰ, আৰু চতুৰ্থটোৱে সংখ্যা সলনি কৰে। পৰীক্ষা: x² + 2x - 24 = 0 ৰ মূল 4 আৰু -6।")

R[11] = (
 "The sum of 1 and -8 is -7 and the product is -8, so the equation is x² + 7x - 8 = 0. The second option has the wrong "
 "sign on x, the third swaps the numbers, and the fourth has the wrong sign on the constant. "
 "Check: x² + 7x - 8 = 0 has the roots 1 and -8.",
 "1 আৰু -8 ৰ যোগফল -7 আৰু গুণফল -8, গতিকে সমীকৰণ x² + 7x - 8 = 0। দ্বিতীয় বিকল্পত x ৰ চিহ্ন ভুল, তৃতীয়টোৱে "
 "সংখ্যা সলনি কৰে, আৰু চতুৰ্থটোত ধ্ৰুৱকৰ চিহ্ন ভুল। পৰীক্ষা: x² + 7x - 8 = 0 ৰ মূল 1 আৰু -8।")

R[12] = (
 "Both roots are 5, so the sum is 10 and the product 25, giving x² - 10x + 25 = 0. The second option has the wrong sign "
 "on x, the third on the constant, and the fourth swaps the numbers. "
 "Check: x² - 10x + 25 = 0 has the repeated root 5.",
 "দুয়ো মূল 5, গতিকে যোগফল 10 আৰু গুণফল 25, যাৰ পৰা x² - 10x + 25 = 0। দ্বিতীয় বিকল্পত x ৰ চিহ্ন ভুল, তৃতীয়টোত "
 "ধ্ৰুৱকৰ, আৰু চতুৰ্থটোৱে সংখ্যা সলনি কৰে। পৰীক্ষা: x² - 10x + 25 = 0 ৰ মূল 5 পুনৰাবৃত্তি হয়।")

R[13] = (
 "The discriminant is b² - 4ac = 25 - 24 = 1, which is positive, so the roots are real and unequal. 25 is b² alone, -1 "
 "has the wrong sign, and 3 is a wrong value. "
 "Check: the discriminant of x² - 5x + 6 = 0 is 1.",
 "প্ৰকাশক b² - 4ac = 25 - 24 = 1, যি ধনাত্মক, গতিকে মূল বাস্তৱ আৰু অসমান। 25 কেৱল b², -1 ৰ চিহ্ন ভুল, আৰু 3 ভুল মান। "
 "পৰীক্ষা: x² - 5x + 6 = 0 ৰ প্ৰকাশক 1।")

R[14] = (
 "Here a = 2, b = 3 and c = 1, so b² - 4ac = 9 - 8 = 1, positive and unequal roots. 9 is b² alone, -1 has the wrong "
 "sign, and 3 is b itself. Check: the discriminant of 2x² + 3x + 1 = 0 is 1.",
 "ইয়াত a = 2, b = 3 আৰু c = 1, গতিকে b² - 4ac = 9 - 8 = 1, ধনাত্মক আৰু মূল অসমান। 9 কেৱল b², -1 ৰ চিহ্ন ভুল, আৰু "
 "3 হ'ল b নিজেই। পৰীক্ষা: 2x² + 3x + 1 = 0 ৰ প্ৰকাশক 1।")

R[15] = (
 "Here b² - 4ac = 4 - 20 = -16, which is negative, so the roots are not real. 4 is b² alone, 16 has the wrong sign, and "
 "-14 is a wrong value. Check: the discriminant of x² + 2x + 5 = 0 is -16.",
 "ইয়াত b² - 4ac = 4 - 20 = -16, যি ঋণাত্মক, গতিকে মূল বাস্তৱ নহয়। 4 কেৱল b², 16 ৰ চিহ্ন ভুল, আৰু -14 ভুল মান। "
 "পৰীক্ষা: x² + 2x + 5 = 0 ৰ প্ৰকাশক -16।")

R[16] = (
 "With a = 3, b = -4 and c = 2, b² - 4ac = 16 - 24 = -8, so the roots are not real. 16 is b² alone, 8 has the wrong "
 "sign, and -6 is a wrong value. Check: the discriminant of 3x² - 4x + 2 = 0 is -8.",
 "a = 3, b = -4 আৰু c = 2 লৈ b² - 4ac = 16 - 24 = -8, গতিকে মূল বাস্তৱ নহয়। 16 কেৱল b², 8 ৰ চিহ্ন ভুল, আৰু -6 ভুল "
 "মান। পৰীক্ষা: 3x² - 4x + 2 = 0 ৰ প্ৰকাশক -8।")

R[17] = (
 "Here b² - 4ac = 16 - 16 = 0, so the two roots are real and equal. 16 is b² alone, 2 and 1 are wrong values. "
 "Check: the discriminant of x² - 4x + 4 = 0 is 0.",
 "ইয়াত b² - 4ac = 16 - 16 = 0, গতিকে দুয়ো মূল বাস্তৱ আৰু সমান। 16 কেৱল b², আৰু 2 তথা 1 ভুল মান। পৰীক্ষা: "
 "x² - 4x + 4 = 0 ৰ প্ৰকাশক 0।")

R[18] = (
 "The product 12 and the sum 7 are met by 3 and 4, so the roots are 3 and 4. 3 and 5 have sum 8, 2 and 4 have product "
 "8, and -3 and -4 have sum -7. Check: x² - 7x + 12 = 0 gives x = 3 or x = 4.",
 "গুণফল 12 আৰু যোগফল 7 ক 3 আৰু 4 এ পূৰণ কৰে, গতিকে মূল 3 আৰু 4। 3 আৰু 5 ৰ যোগফল 8, 2 আৰু 4 ৰ গুণফল 8, আৰু -3 "
 "আৰু -4 ৰ যোগফল -7। পৰীক্ষা: x² - 7x + 12 = 0 ৰ পৰা x = 3 বা x = 4।")

R[19] = (
 "The sum is -5 and the product 6, so the roots are -3 and -2. -2 and -2 have product 4, -3 and -3 have sum -6, and 2 "
 "and 3 have the wrong sign. Check: x² + 5x + 6 = 0 gives x = -3 or x = -2.",
 "যোগফল -5 আৰু গুণফল 6, গতিকে মূল -3 আৰু -2। -2 আৰু -2 ৰ গুণফল 4, -3 আৰু -3 ৰ যোগফল -6, আৰু 2 তথা 3 ৰ চিহ্ন "
 "ভুল। পৰীক্ষা: x² + 5x + 6 = 0 ৰ পৰা x = -3 বা x = -2।")

R[20] = (
 "The equation factors as (x - 5)(x + 2) = 0, so x = 5 or x = -2. 5 and -1 have product -5, 4 and -2 have product -8, "
 "and -5 and 2 have the wrong signs. Check: x² - 3x - 10 = 0 gives x = -2 or x = 5.",
 "সমীকৰণটো (x - 5)(x + 2) = 0 ৰূপে উৎপাদক বিভাজন হয়, গতিকে x = 5 বা x = -2। 5 আৰু -1 ৰ গুণফল -5, 4 আৰু -2 ৰ "
 "গুণফল -8, আৰু -5 তথা 2 ৰ চিহ্ন ভুল। পৰীক্ষা: x² - 3x - 10 = 0 ৰ পৰা x = -2 বা x = 5।")

R[21] = (
 "The equation factors as (2x - 1)(x - 3) = 0, so x = 1/2 or x = 3. 3 and 2 give 2x² - 7x + 6 with the wrong constant, "
 "2 and 1 give the wrong sum, and -3 and -1 have the wrong sign. "
 "Check: 2x² - 7x + 3 = 0 gives x = 1/2 or x = 3.",
 "সমীকৰণটো (2x - 1)(x - 3) = 0 ৰূপে বিভাজিত হয়, গতিকে x = 1/2 বা x = 3। 3 আৰু 2 এ 2x² - 7x + 6 দিয়ে, ধ্ৰুৱক ভুল; "
 "2 আৰু 1 ৰ যোগফল ভুল; আৰু -3 তথা -1 ৰ চিহ্ন ভুল। পৰীক্ষা: 2x² - 7x + 3 = 0 ৰ পৰা x = 1/2 বা x = 3।")

R[22] = (
 "Eliminating y: multiply the first by 2 and the second by 3 to get 4x + 6y = 24 and 9x - 6y = 15, so 13x = 39 and "
 "x = 3, then y = 2. x = 2, y = 3 gives 13 in the first equation, x = 4, y = 1 gives 11, and x = 1, y = 4 gives 14. "
 "Check: x = 3 and y = 2 satisfy both equations.",
 "y বাদ দি: প্ৰথমটোক 2 ৰে আৰু দ্বিতীয়টোক 3 ৰে গুণ কৰিলে 4x + 6y = 24 আৰু 9x - 6y = 15, গতিকে 13x = 39 আৰু x = 3, "
 "তাৰ পিছত y = 2। x = 2, y = 3 এ প্ৰথম সমীকৰণত 13 দিয়ে, x = 4, y = 1 এ 11, আৰু x = 1, y = 4 এ 14। পৰীক্ষা: x = 3 "
 "আৰু y = 2 দুয়ো সমীকৰণ সিদ্ধ কৰে।")

R[23] = (
 "Multiply the first equation by 3 and the second by 2 to get 9x + 6y = 48 and 4x - 6y = -22, so 13x = 26 and x = 2, "
 "then y = 5. x = 5, y = 2 gives 19 in the first equation, x = 3, y = 4 gives 17, and x = 1, y = 6 gives 15. "
 "Check: x = 2 and y = 5 satisfy both equations.",
 "প্ৰথম সমীকৰণ 3 ৰে আৰু দ্বিতীয়টো 2 ৰে গুণ কৰিলে 9x + 6y = 48 আৰু 4x - 6y = -22, গতিকে 13x = 26 আৰু x = 2, তাৰ "
 "পিছত y = 5। x = 5, y = 2 এ প্ৰথমত 19 দিয়ে, x = 3, y = 4 এ 17, আৰু x = 1, y = 6 এ 15। পৰীক্ষা: x = 2 আৰু y = 5 "
 "দুয়ো সমীকৰণ সিদ্ধ কৰে।")

R[24] = (
 "From the second equation x = 2y/3, and substituting gives 10y/3 + 4y = 22, so 22y/3 = 22 and y = 3, then x = 2. "
 "x = 3, y = 2 breaks the first equation, x = 1, y = 4 breaks both, and x = 4, y = 1 breaks the second. "
 "Check: x = 2 and y = 3 satisfy both equations.",
 "দ্বিতীয় সমীকৰণৰ পৰা x = 2y/3, আৰু বহলাই দিলে 10y/3 + 4y = 22, গতিকে 22y/3 = 22 আৰু y = 3, তাৰ পিছত x = 2। "
 "x = 3, y = 2 এ প্ৰথম সমীকৰণ ভাঙে, x = 1, y = 4 এ দুয়োটা, আৰু x = 4, y = 1 এ দ্বিতীয়টো। পৰীক্ষা: x = 2 আৰু y = 3 "
 "দুয়ো সমীকৰণ সিদ্ধ কৰে।")

R[25] = (
 "Adding the sum and the difference gives 2x = 30, so x = 15 and y = 10. 16 and 9 have difference 7, 25 and 5 have "
 "difference 20, and 14 and 11 have difference 3. "
 "Check: 15 and 10 add to 25 and differ by 5.",
 "যোগফল আৰু পাৰ্থক্য যোগ কৰিলে 2x = 30, গতিকে x = 15 আৰু y = 10। 16 আৰু 9 ৰ পাৰ্থক্য 7, 25 আৰু 5 ৰ পাৰ্থক্য 20, "
 "আৰু 14 আৰু 11 ৰ পাৰ্থক্য 3। পৰীক্ষা: 15 আৰু 10 ৰ যোগফল 25 আৰু পাৰ্থক্য 5।")

R[26] = (
 "The larger number is (30 + 6)/2 = 18 and the smaller (30 - 6)/2 = 12. 19 and 11 differ by 8, 30 and 6 differ by 24, "
 "and 17 and 13 differ by 4. Check: 18 and 12 add to 30 and differ by 6.",
 "ডাঙৰ সংখ্যা (30 + 6)/2 = 18 আৰু সৰু (30 - 6)/2 = 12। 19 আৰু 11 ৰ পাৰ্থক্য 8, 30 আৰু 6 ৰ পাৰ্থক্য 24, আৰু 17 "
 "আৰু 13 ৰ পাৰ্থক্য 4। পৰীক্ষা: 18 আৰু 12 ৰ যোগফল 30 আৰু পাৰ্থক্য 6।")

R[27] = (
 "The numbers are (40 + 8)/2 = 24 and (40 - 8)/2 = 16. 25 and 15 differ by 10, 40 and 8 differ by 32, and 23 and 17 "
 "differ by 6. Check: 24 and 16 add to 40 and differ by 8.",
 "সংখ্যা দুটা (40 + 8)/2 = 24 আৰু (40 - 8)/2 = 16। 25 আৰু 15 ৰ পাৰ্থক্য 10, 40 আৰু 8 ৰ পাৰ্থক্য 32, আৰু 23 আৰু 17 "
 "ৰ পাৰ্থক্য 6। পৰীক্ষা: 24 আৰু 16 ৰ যোগফল 40 আৰু পাৰ্থক্য 8।")

R[28] = (
 "The numbers are (35 + 7)/2 = 21 and (35 - 7)/2 = 14. 22 and 13 differ by 9, 35 and 7 differ by 28, and 20 and 15 "
 "differ by 5. Check: 21 and 14 add to 35 and differ by 7.",
 "সংখ্যা দুটা (35 + 7)/2 = 21 আৰু (35 - 7)/2 = 14। 22 আৰু 13 ৰ পাৰ্থক্য 9, 35 আৰু 7 ৰ পাৰ্থক্য 28, আৰু 20 আৰু 15 ৰ "
 "পাৰ্থক্য 5। পৰীক্ষা: 21 আৰু 14 ৰ যোগফল 35 আৰু পাৰ্থক্য 7।")

R[29] = (
 "Equal roots need b² - 4ac = 0, so k² = 36 and the positive value is 6. 3 is half of it, 12 doubles it, and 9 is the "
 "constant term. Check: x² + 6x + 9 = 0 has equal roots.",
 "সমান মূলৰ বাবে b² - 4ac = 0 লাগে, গতিকে k² = 36 আৰু ধনাত্মক মান 6। 3 তাৰ আধা, 12 তাৰ দুগুণ, আৰু 9 ধ্ৰুৱক পদ। "
 "পৰীক্ষা: x² + 6x + 9 = 0 ৰ মূল সমান।")

R[30] = (
 "Equal roots need k² = 4 x 1 x 16 = 64, so the positive value is 8. 4 is half of it, 16 is the constant, and 17 is "
 "one more than the constant. Check: x² + 8x + 16 = 0 has equal roots.",
 "সমান মূলৰ বাবে k² = 4 x 1 x 16 = 64 লাগে, গতিকে ধনাত্মক মান 8। 4 তাৰ আধা, 16 ধ্ৰুৱক, আৰু 17 ধ্ৰুৱকতকৈ এটা বেছি। "
 "পৰীক্ষা: x² + 8x + 16 = 0 ৰ মূল সমান।")

R[31] = (
 "Here k² = 4 x 4 x 9 = 144, so k = 12. 6 is half of it, 24 doubles it, and 9 is the constant term. "
 "Check: 4x² + 12x + 9 = 0 has equal roots.",
 "ইয়াত k² = 4 x 4 x 9 = 144, গতিকে k = 12। 6 তাৰ আধা, 24 তাৰ দুগুণ, আৰু 9 ধ্ৰুৱক পদ। পৰীক্ষা: 4x² + 12x + 9 = 0 ৰ "
 "মূল সমান।")

R[32] = (
 "Here k² = 4 x 9 x 16 = 576, so k = 24. 12 is half of it, 48 doubles it, and 16 is the constant term. "
 "Check: 9x² + 24x + 16 = 0 has equal roots.",
 "ইয়াত k² = 4 x 9 x 16 = 576, গতিকে k = 24। 12 তাৰ আধা, 48 তাৰ দুগুণ, আৰু 16 ধ্ৰুৱক পদ। পৰীক্ষা: 9x² + 24x + 16 = "
 "0 ৰ মূল সমান।")

T[5] = ("মূল দুটা -5 আৰু 2, যাৰ যোগফল -3, আৰু সূত্ৰ -b/a এ সেইটোৱেই দিয়ে।")
