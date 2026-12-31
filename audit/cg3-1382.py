"""Coordinate geometry, batch 1382, rows 64-94."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[77] = ("Find the point dividing the line segment joining (0, 0) and (6, 9) internally in the ratio 1 : 2.",
 "(0, 0) আৰু (6, 9) সংযোগী ৰেখাখণ্ডক 1 : 2 অনুপাতত অন্তৰ্ভাগত বিভক্ত কৰা বিন্দু নিৰ্ণয় কৰা।",
 [("(3, 2)", "(3, 2)"), ("(6, 9)", "(6, 9)"), ("(2, 3)", "(2, 3)"), ("(3, 3)", "(3, 3)")], 2)
S[87] = ("Find the equation of the line with slope -3 and y-intercept 4.",
 "ঢাল -3 আৰু y-অন্তৰ্ছেদ 4 থকা ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = -3x - 4", "y = -3x - 4"), ("y = 4x - 3", "y = 4x - 3"), ("y = -3x + 4", "y = -3x + 4"), ("y = 3x + 4", "y = 3x + 4")], 2)
S[88] = ("Find the equation of the line with slope 6 and y-intercept -2.",
 "ঢাল 6 আৰু y-অন্তৰ্ছেদ -2 থকা ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = 6x + 2", "y = 6x + 2"), ("y = -2x + 6", "y = -2x + 6"), ("y = -6x - 2", "y = -6x - 2"), ("y = 6x - 2", "y = 6x - 2")], 3)

R[64] = (
 "Slope 5 with y-intercept -1 gives y = 5x - 1. y = 5x + 1 puts the intercept above the axis, y = -1x + 5 swaps the "
 "two numbers, and y = -5x - 1 reverses the slope. "
 "Check: slope 5 with y-intercept -1 gives the line y = 5x - 1.",
 "ঢাল 5 আৰু y-অন্তৰ্ছেদ -1 হ'লে y = 5x - 1। y = 5x + 1 এ অন্তৰ্ছেদ অক্ষৰ ওপৰত ৰাখে, y = -1x + 5 এ সংখ্যা দুটা "
 "সলনি কৰে, আৰু y = -5x - 1 এ ঢালৰ চিহ্ন ওলোটায়। পৰীক্ষা: ঢাল 5 আৰু y-অন্তৰ্ছেদ -1 থকা ৰেখা y = 5x - 1।")

R[65] = (
 "The perpendicular slope is the negative reciprocal of 6, that is -1/6. 6 is the given slope, -6 changes only the "
 "sign, and 1/6 forgets the minus. Check: a line perpendicular to slope 6 has slope -1/6.",
 "লম্ব ঢাল 6 ৰ ঋণাত্মক বিপৰীত, অৰ্থাৎ -1/6। 6 দিয়া ঢাল, -6 এ কেৱল চিহ্ন সলনি কৰে, আৰু 1/6 এ ঋণ চিহ্ন পাহৰে। "
 "পৰীক্ষা: ঢাল 6 ৰ লম্ব ৰেখাৰ ঢাল -1/6।")

R[66] = (
 "Completing the squares gives (x - 1)² - 1 + (y - 1)² - 1 + 1 = 0, so (x - 1)² + (y - 1)² = 1 and the radius is 1. 2 is "
 "the sum of the coordinates of the centre, 3 would need a constant of -1, and 4 is twice the centre. "
 "Check: x² + y² - 2x - 2y + 1 = 0 has radius 1.",
 "বৰ্গ সম্পূৰ্ণ কৰিলে (x - 1)² - 1 + (y - 1)² - 1 + 1 = 0, গতিকে (x - 1)² + (y - 1)² = 1 আৰু ব্যাসাৰ্ধ 1। 2 কেন্দ্ৰৰ "
 "স্থানাংকৰ যোগফল, 3 ৰ বাবে ধ্ৰুৱক -1 হ'ব লাগিলেহেঁতেন, আৰু 4 কেন্দ্ৰৰ দুগুণ। পৰীক্ষা: x² + y² - 2x - 2y + 1 = 0 ৰ "
 "ব্যাসাৰ্ধ 1।")

R[67] = (
 "The squares give (x - 2)² - 4 + (y - 2)² - 4 + 8 = 0, so (x - 2)² + (y - 2)² = 0: the radius is 0 and the circle has "
 "shrunk to the single point (2, 2). 1 would need a constant of 7, 2 would need 4, and 4 would need -4. "
 "Check: x² + y² - 4x - 4y + 8 = 0 represents a circle of radius 0.",
 "বৰ্গে (x - 2)² - 4 + (y - 2)² - 4 + 8 = 0 দিয়ে, গতিকে (x - 2)² + (y - 2)² = 0: ব্যাসাৰ্ধ 0 আৰু বৃত্তটো (2, 2) "
 "বিন্দুত গুটিয়াই গৈছে। 1 ৰ বাবে ধ্ৰুৱক 7 লাগিলেহেঁতেন, 2 ৰ বাবে 4, আৰু 4 ৰ বাবে -4। পৰীক্ষা: "
 "x² + y² - 4x - 4y + 8 = 0 এ ব্যাসাৰ্ধ 0 ৰ বৃত্ত বুজায়।")

R[68] = (
 "Put y = 0 in 5x + 2y = 10: 5x = 10, so x = 2. 5 is the coefficient of x, 10 the constant, and 7 the sum of the two "
 "coefficients. Check: the line 5x + 2y = 10 cuts the x-axis at 2.",
 "5x + 2y = 10 ত y = 0 বহুৱাওক: 5x = 10, গতিকে x = 2। 5 x ৰ সহগ, 10 ধ্ৰুৱক, আৰু 7 দুয়ো সহগৰ যোগফল। পৰীক্ষা: "
 "5x + 2y = 10 ৰেখাই x-অক্ষ 2 ত কাটে।")

R[69] = (
 "Put y = 0 in 3x + 6y = 18: 3x = 18, so x = 6. 3 is the coefficient of x, 18 the constant, and 9 is the sum of the "
 "coefficients. Check: the line 3x + 6y = 18 cuts the x-axis at 6.",
 "3x + 6y = 18 ত y = 0 বহুৱাওক: 3x = 18, গতিকে x = 6। 3 x ৰ সহগ, 18 ধ্ৰুৱক, আৰু 9 সহগৰ যোগফল। পৰীক্ষা: 3x + 6y = 18 "
 "ৰেখাই x-অক্ষ 6 ত কাটে।")

R[70] = (
 "The differences are 6 and 8, so the distance is the square root of 36 + 64 = 100 = 10. 11 is the sum of the "
 "coordinates of the second point, 9 is the sum of the differences, and 14 is the sum of all four coordinates. "
 "Check: (0, 0) and (6, 8) are 10 units apart.",
 "পাৰ্থক্য 6 আৰু 8, গতিকে দূৰত্ব 36 + 64 = 100 ৰ বৰ্গমূল = 10। 11 দ্বিতীয় বিন্দুৰ স্থানাংকৰ যোগফল, 9 পাৰ্থক্যৰ "
 "যোগফল, আৰু 14 চাৰিও স্থানাংকৰ যোগফল। পৰীক্ষা: (0, 0) আৰু (6, 8) বিন্দু 10 একক আঁতৰত।")

R[71] = (
 "The differences are 4 - 1 = 3 and 7 - 3 = 4, so the distance is the square root of 9 + 16 = 25 = 5. 6 is the sum of "
 "the differences, 4 is one of them, and 7 is the sum of the coordinates of the first point. "
 "Check: (1, 3) and (4, 7) are 5 units apart.",
 "পাৰ্থক্য 4 - 1 = 3 আৰু 7 - 3 = 4, গতিকে দূৰত্ব 9 + 16 = 25 ৰ বৰ্গমূল = 5। 6 পাৰ্থক্যৰ যোগফল, 4 তাৰ এটা, আৰু 7 "
 "প্ৰথম বিন্দুৰ স্থানাংকৰ যোগফল। পৰীক্ষা: (1, 3) আৰু (4, 7) বিন্দু 5 একক আঁতৰত।")

R[72] = (
 "The differences are 4 - (-2) = 6 and 5 - (-3) = 8, so the distance is the square root of 36 + 64 = 100 = 10. 11 is the "
 "sum of the differences, 9 is a wrong combination, and 14 is the sum of the x-coordinates. "
 "Check: (-2, -3) and (4, 5) are 10 units apart.",
 "পাৰ্থক্য 4 - (-2) = 6 আৰু 5 - (-3) = 8, গতিকে দূৰত্ব 36 + 64 = 100 ৰ বৰ্গমূল = 10। 11 পাৰ্থক্যৰ যোগফল, 9 ভুল "
 "যোগ, আৰু 14 x-স্থানাংকৰ যোগফল। পৰীক্ষা: (-2, -3) আৰু (4, 5) বিন্দু 10 একক আঁতৰত।")

R[73] = (
 "The differences are 13 - 7 = 6 and 9 - 1 = 8, so the distance is the square root of 36 + 64 = 100 = 10. 11 is the sum "
 "of the differences, 9 is a wrong combination, and 14 is the sum of the y-coordinates. "
 "Check: (7, 1) and (13, 9) are 10 units apart.",
 "পাৰ্থক্য 13 - 7 = 6 আৰু 9 - 1 = 8, গতিকে দূৰত্ব 36 + 64 = 100 ৰ বৰ্গমূল = 10। 11 পাৰ্থক্যৰ যোগফল, 9 ভুল যোগ, "
 "আৰু 14 y-স্থানাংকৰ যোগফল। পৰীক্ষা: (7, 1) আৰু (13, 9) বিন্দু 10 একক আঁতৰত।")

R[74] = (
 "The midpoint is ((1 + 7)/2, (5 + 9)/2) = (4, 7). (8, 14) is the sum, (6, 4) averages the wrong pairs, and (5, 6) is "
 "not the average of either coordinate. Check: the midpoint of (1, 5) and (7, 9) is (4, 7).",
 "মধ্যবিন্দু ((1 + 7)/2, (5 + 9)/2) = (4, 7)। (8, 14) যোগফল, (6, 4) এ ভুল যোৰৰ গড় লয়, আৰু (5, 6) কোনো স্থানাংকৰ "
 "গড় নহয়। পৰীক্ষা: (1, 5) আৰু (7, 9) ৰ মধ্যবিন্দু (4, 7)।")

R[75] = (
 "The midpoint is ((-2 + 4)/2, (6 + (-2))/2) = (1, 2). (2, 4) is the sum, (6, -8) is the difference of the coordinates, "
 "and (2, 1) has the two answers swapped. Check: the midpoint of (-2, 6) and (4, -2) is (1, 2).",
 "মধ্যবিন্দু ((-2 + 4)/2, (6 + (-2))/2) = (1, 2)। (2, 4) যোগফল, (6, -8) স্থানাংকৰ পাৰ্থক্য, আৰু (2, 1) ত উত্তৰ "
 "দুটা সলনি হৈছে। পৰীক্ষা: (-2, 6) আৰু (4, -2) ৰ মধ্যবিন্দু (1, 2)।")

R[76] = (
 "The midpoint is ((3 + 9)/2, (3 + 11)/2) = (6, 7). (12, 14) is the sum, (6, 8) keeps the x-average but not the "
 "y-average, and (7, 6) swaps the two answers. Check: the midpoint of (3, 3) and (9, 11) is (6, 7).",
 "মধ্যবিন্দু ((3 + 9)/2, (3 + 11)/2) = (6, 7)। (12, 14) যোগফল, (6, 8) এ x-গড় ৰাখে কিন্তু y-গড় নহয়, আৰু (7, 6) ত "
 "উত্তৰ দুটা সলনি হৈছে। পৰীক্ষা: (3, 3) আৰু (9, 11) ৰ মধ্যবিন্দু (6, 7)।")

R[77] = (
 "With the ratio 1 : 2 the weights are 1 and 2: x = (1 x 6 + 2 x 0)/3 = 2 and y = (1 x 9 + 2 x 0)/3 = 3, so the point is "
 "(2, 3). (3, 2) swaps the answers, (6, 9) is the far end itself, and (3, 3) weights the ends the wrong way. "
 "Check: (2, 3) divides the join of (0, 0) and (6, 9) in the ratio 1 : 2.",
 "1 : 2 অনুপাতত ওজন 1 আৰু 2: x = (1 x 6 + 2 x 0)/3 = 2 আৰু y = (1 x 9 + 2 x 0)/3 = 3, গতিকে বিন্দু (2, 3)। (3, 2) এ "
 "উত্তৰ সলনি কৰে, (6, 9) নিজেই দূৰৰ মূৰ, আৰু (3, 3) এ ওজন ওলোটা দিশত লয়। পৰীক্ষা: (2, 3) এ (0, 0) আৰু (6, 9) ৰ "
 "সংযোগ 1 : 2 অনুপাতত বিভক্ত কৰে।")

R[78] = (
 "For the ratio 1 : 2 the weights are 1 and 2: x = (1 x 8 + 2 x 2)/3 = 4 and y = (1 x 10 + 2 x 4)/3 = 6, so the point is "
 "(4, 6). (6, 4) swaps them, (10, 14) is the sum, and (5, 5) is a plain midpoint. "
 "Check: (4, 6) divides the join of (2, 4) and (8, 10) in the ratio 1 : 2.",
 "1 : 2 অনুপাতত ওজন 1 আৰু 2: x = (1 x 8 + 2 x 2)/3 = 4 আৰু y = (1 x 10 + 2 x 4)/3 = 6, গতিকে বিন্দু (4, 6)। (6, 4) এ "
 "সলনি কৰে, (10, 14) যোগফল, আৰু (5, 5) সাধাৰণ মধ্যবিন্দু। পৰীক্ষা: (4, 6) এ (2, 4) আৰু (8, 10) ৰ সংযোগ 1 : 2 "
 "অনুপাতত বিভক্ত কৰে।")

R[79] = (
 "The weights are 1 and 2: x = (1 x 7 + 2 x 1)/3 = 3 and y = (1 x 10 + 2 x 2)/3 = 14/3, so the point is (3, 14/3). "
 "(14/3, 3) swaps them, (8, 12) is the sum, and (4, 11/3) uses the weights the other way round. "
 "Check: (3, 14/3) divides the join of (1, 2) and (7, 10) in the ratio 1 : 2.",
 "ওজন 1 আৰু 2: x = (1 x 7 + 2 x 1)/3 = 3 আৰু y = (1 x 10 + 2 x 2)/3 = 14/3, গতিকে বিন্দু (3, 14/3)। (14/3, 3) এ "
 "সলনি কৰে, (8, 12) যোগফল, আৰু (4, 11/3) এ ওজন ওলোটা দিশত লয়। পৰীক্ষা: (3, 14/3) এ (1, 2) আৰু (7, 10) ৰ সংযোগ "
 "1 : 2 অনুপাতত বিভক্ত কৰে।")

R[80] = (
 "The legs are 4 units on the x-axis and 5 units on the y-axis with the right angle at the origin, so the area is "
 "4 x 5 / 2 = 10. 20 is the product without the half, and 12 and 8 come from wrong legs. "
 "Check: the triangle (0, 0), (4, 0), (0, 5) has an area of 10 square units.",
 "ভুজ 4 একক x-অক্ষত আৰু 5 একক y-অক্ষত, সমকোণ মূলবিন্দুত, গতিকে কালি 4 x 5 / 2 = 10। 20 আধা নোলোৱা গুণফল, আৰু 12 "
 "তথা 8 ভুল ভুজৰ পৰা ওলায়। পৰীক্ষা: (0, 0), (4, 0), (0, 5) ত্ৰিভুজৰ কালি 10 বৰ্গ একক।")

R[81] = (
 "The base on y = 1 runs from 1 to 5, that is 4 units, and the third vertex is 6 - 1 = 5 units above, so the area is "
 "4 x 5 / 2 = 10. 20 is the product without the half, and 12 and 8 use wrong bases. "
 "Check: the triangle (1, 1), (5, 1), (3, 6) has an area of 10 square units.",
 "y = 1 ত ভূমি 1 ৰ পৰা 5 লৈ, অৰ্থাৎ 4 একক, আৰু তৃতীয় বিন্দু 6 - 1 = 5 একক ওপৰত, গতিকে কালি 4 x 5 / 2 = 10। 20 "
 "আধা নোলোৱা গুণফল, আৰু 12 তথা 8 এ ভুল ভূমি লয়। পৰীক্ষা: (1, 1), (5, 1), (3, 6) ত্ৰিভুজৰ কালি 10 বৰ্গ একক।")

R[82] = (
 "The base on y = 2 runs from 2 to 8, that is 6 units, and the third vertex is 8 - 2 = 6 units above, so the area is "
 "6 x 6 / 2 = 18. 36 is the product without the half, and 20 and 16 come from wrong heights. "
 "Check: the triangle (2, 2), (8, 2), (5, 8) has an area of 18 square units.",
 "y = 2 ত ভূমি 2 ৰ পৰা 8 লৈ, অৰ্থাৎ 6 একক, আৰু তৃতীয় বিন্দু 8 - 2 = 6 একক ওপৰত, গতিকে কালি 6 x 6 / 2 = 18। 36 "
 "আধা নোলোৱা গুণফল, আৰু 20 তথা 16 ভুল উচ্চতাৰ পৰা ওলায়। পৰীক্ষা: (2, 2), (8, 2), (5, 8) ত্ৰিভুজৰ কালি 18 বৰ্গ "
 "একক।")

R[83] = (
 "The slope is (8 - 2)/(3 - 1) = 6/2 = 3. -3 has the wrong sign, 1/3 inverts the fraction, and 4 is a wrong "
 "difference. Check: the line joining (1, 2) and (3, 8) has slope 3.",
 "ঢাল (8 - 2)/(3 - 1) = 6/2 = 3। -3 ত চিহ্ন ভুল, 1/3 এ ভগ্নাংশ ওলোটায়, আৰু 4 ভুল পাৰ্থক্য। পৰীক্ষা: (1, 2) আৰু "
 "(3, 8) সংযোগী ৰেখাৰ ঢাল 3।")

R[84] = (
 "The slope is (9 - 1)/(6 - 2) = 8/4 = 2. -2 reverses the sign, 1/2 inverts the ratio, and 3 uses the wrong "
 "difference. Check: the line joining (2, 1) and (6, 9) has slope 2.",
 "ঢাল (9 - 1)/(6 - 2) = 8/4 = 2। -2 এ চিহ্ন ওলোটায়, 1/2 এ অনুপাত ওলোটায়, আৰু 3 এ ভুল পাৰ্থক্য লয়। পৰীক্ষা: "
 "(2, 1) আৰু (6, 9) সংযোগী ৰেখাৰ ঢাল 2।")

R[85] = (
 "The slope is (11 - 3)/(4 - 0) = 8/4 = 2. -2 reverses the sign, 1/2 inverts the ratio, and 3 is a wrong difference. "
 "Check: the line joining (0, 3) and (4, 11) has slope 2.",
 "ঢাল (11 - 3)/(4 - 0) = 8/4 = 2। -2 এ চিহ্ন ওলোটায়, 1/2 এ অনুপাত ওলোটায়, আৰু 3 ভুল পাৰ্থক্য। পৰীক্ষা: (0, 3) আৰু "
 "(4, 11) সংযোগী ৰেখাৰ ঢাল 2।")

R[86] = (
 "Slope 2 with y-intercept 5 gives y = 2x + 5. y = 2x - 5 puts the intercept below the axis, y = 5x + 2 swaps the two "
 "numbers, and y = -2x + 5 reverses the slope. Check: slope 2 with y-intercept 5 gives y = 2x + 5.",
 "ঢাল 2 আৰু y-অন্তৰ্ছেদ 5 হ'লে y = 2x + 5। y = 2x - 5 এ অন্তৰ্ছেদ অক্ষৰ তলত ৰাখে, y = 5x + 2 এ সংখ্যা সলনি কৰে, "
 "আৰু y = -2x + 5 এ ঢালৰ চিহ্ন ওলোটায়। পৰীক্ষা: ঢাল 2 আৰু y-অন্তৰ্ছেদ 5 থকা ৰেখা y = 2x + 5।")

R[87] = (
 "Slope -3 with y-intercept 4 gives y = -3x + 4. y = -3x - 4 puts the intercept at -4, y = 4x - 3 swaps the numbers, "
 "and y = 3x + 4 drops the minus sign. "
 "Check: slope -3 with y-intercept 4 gives the line y = -3x + 4.",
 "ঢাল -3 আৰু y-অন্তৰ্ছেদ 4 হ'লে y = -3x + 4। y = -3x - 4 এ অন্তৰ্ছেদ -4 ত ৰাখে, y = 4x - 3 এ সংখ্যা সলনি কৰে, আৰু "
 "y = 3x + 4 এ ঋণ চিহ্ন বাদ দিয়ে। পৰীক্ষা: ঢাল -3 আৰু y-অন্তৰ্ছেদ 4 থকা ৰেখা y = -3x + 4।")

R[88] = (
 "Slope 6 with y-intercept -2 gives y = 6x - 2. y = 6x + 2 puts the intercept above the axis, y = -2x + 6 swaps the "
 "numbers, and y = -6x - 2 reverses the slope. "
 "Check: slope 6 with y-intercept -2 gives the line y = 6x - 2.",
 "ঢাল 6 আৰু y-অন্তৰ্ছেদ -2 হ'লে y = 6x - 2। y = 6x + 2 এ অন্তৰ্ছেদ অক্ষৰ ওপৰত ৰাখে, y = -2x + 6 এ সংখ্যা সলনি "
 "কৰে, আৰু y = -6x - 2 এ ঢালৰ চিহ্ন ওলোটায়। পৰীক্ষা: ঢাল 6 আৰু y-অন্তৰ্ছেদ -2 থকা ৰেখা y = 6x - 2।")

R[89] = (
 "The negative reciprocal of 7 is -1/7. 7 is the given slope, -7 changes only the sign, and 1/7 drops the minus. "
 "Check: a line perpendicular to slope 7 has slope -1/7.",
 "7 ৰ ঋণাত্মক বিপৰীত -1/7। 7 দিয়া ঢাল, -7 এ কেৱল চিহ্ন সলনি কৰে, আৰু 1/7 এ ঋণ চিহ্ন বাদ দিয়ে। পৰীক্ষা: ঢাল 7 ৰ "
 "লম্ব ৰেখাৰ ঢাল -1/7।")

R[90] = (
 "For a slope of -8 the negative reciprocal is -1/(-8) = 1/8, a positive slope. -8 is the given slope, 8 keeps the size "
 "without inverting it, and -1/8 forgets that the product must be -1. "
 "Check: a line perpendicular to slope -8 has slope 1/8.",
 "ঢাল -8 ৰ ঋণাত্মক বিপৰীত -1/(-8) = 1/8, ধনাত্মক ঢাল। -8 দিয়া ঢাল, 8 এ মান ৰাখে কিন্তু ওলোটায় নাই, আৰু -1/8 এ "
 "পাহৰে যে গুণফল -1 হ'ব লাগে। পৰীক্ষা: ঢাল -8 ৰ লম্ব ৰেখাৰ ঢাল 1/8।")

R[91] = (
 "Completing the squares gives (x - 2)² - 4 + (y - 1)² - 1 + 4 = 0, so (x - 2)² + (y - 1)² = 1 and the radius is 1. 2 is "
 "the x-coordinate of the centre, 3 is the sum of the coordinates, and 4 is the constant term. "
 "Check: x² + y² - 4x - 2y + 4 = 0 is a circle of radius 1.",
 "বৰ্গ সম্পূৰ্ণ কৰিলে (x - 2)² - 4 + (y - 1)² - 1 + 4 = 0, গতিকে (x - 2)² + (y - 1)² = 1 আৰু ব্যাসাৰ্ধ 1। 2 কেন্দ্ৰৰ "
 "x-স্থানাংক, 3 স্থানাংকৰ যোগফল, আৰু 4 ধ্ৰুৱক পদ। পৰীক্ষা: x² + y² - 4x - 2y + 4 = 0 ৰ ব্যাসাৰ্ধ 1।")

R[92] = (
 "The squares give (x - 4)² - 16 + (y - 3)² - 9 + 24 = 0, so (x - 4)² + (y - 3)² = 1 and the radius is 1. 2 would need "
 "a constant of 21, 3 is the y-coordinate of the centre, and 7 is the sum of the coordinates. "
 "Check: x² + y² - 8x - 6y + 24 = 0 has radius 1.",
 "বৰ্গে (x - 4)² - 16 + (y - 3)² - 9 + 24 = 0 দিয়ে, গতিকে (x - 4)² + (y - 3)² = 1 আৰু ব্যাসাৰ্ধ 1। 2 ৰ বাবে ধ্ৰুৱক "
 "21 লাগিলেহেঁতেন, 3 কেন্দ্ৰৰ y-স্থানাংক, আৰু 7 স্থানাংকৰ যোগফল। পৰীক্ষা: x² + y² - 8x - 6y + 24 = 0 ৰ ব্যাসাৰ্ধ 1।")

R[93] = (
 "Putting y = 0 in 3x + 4y = 12 gives 3x = 12, so x = 4. 3 is the coefficient of x, 12 the constant, and 7 the sum of "
 "the coefficients. Check: the line 3x + 4y = 12 cuts the x-axis at 4.",
 "3x + 4y = 12 ত y = 0 বহুৱালে 3x = 12, গতিকে x = 4। 3 x ৰ সহগ, 12 ধ্ৰুৱক, আৰু 7 সহগৰ যোগফল। পৰীক্ষা: 3x + 4y = 12 "
 "ৰেখাই x-অক্ষ 4 ত কাটে।")

R[94] = (
 "Putting y = 0 in 6x + 5y = 30 gives 6x = 30, so x = 5. 6 is the coefficient of x, 30 the constant, and 11 the sum of "
 "the coefficients. Check: the line 6x + 5y = 30 cuts the x-axis at 5.",
 "6x + 5y = 30 ত y = 0 বহুৱালে 6x = 30, গতিকে x = 5। 6 x ৰ সহগ, 30 ধ্ৰুৱক, আৰু 11 সহগৰ যোগফল। পৰীক্ষা: 6x + 5y = 30 "
 "ৰেখাই x-অক্ষ 5 ত কাটে।")

T[65] = ("গতিকে দুডাল ৰেখাৰ ঢালৰ গুণফল 6 x (-1/6) = -1 হয়, যি লম্বৰ চৰ্ত পূৰণ কৰে।")
T[83] = ("ইয়াৰ পৰা দেখা যায় ৰেখাডাল সোঁফালে যোৱাৰ লগে লগে তিনিগুণ হাৰত উঠিছে, গতিকে ঢাল ধনাত্মক।")
T[84] = ("প্ৰতি দুটা একক x ৰ বাবে y  চাৰি একক বাঢ়ে, অৰ্থাৎ ঢাল 2, যি ধনাত্মক আৰু একে থাকে।")
T[85] = ("ৰেখাডাল (0, 3) ৰ পৰা আৰম্ভ হৈ (4, 11) লৈ যায়, গতিকে প্ৰতি চাৰি এককত আঠ একক ওপৰলৈ উঠে।")
T[89] = ("গতিকে ঢাল দুটাৰ গুণফল 7 x (-1/7) = -1, যি লম্ব ৰেখাৰ চৰ্ত পূৰণ কৰে।")

X[89] = ("A steeper line therefore turns into a shallower one at right angles, and the sign always flips.")
