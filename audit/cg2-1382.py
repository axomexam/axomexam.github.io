"""Coordinate geometry, batch 1382, rows 32-63."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[32] = ("Find the equation of the line parallel to y = -4x + 1 passing through (2, 1).",
 "(2, 1) ৰ মাজেৰে যোৱা আৰু y = -4x + 1 ৰ সমান্তৰাল ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = 4x + 9", "y = 4x + 9"), ("y = -4x + 11", "y = -4x + 11"), ("y = -4x - 9", "y = -4x - 9"), ("y = -4x + 9", "y = -4x + 9")], 3)
S[60] = ("Find the slope of the line joining (2, 5) and (6, 9).",
 "(2, 5) আৰু (6, 9) সংযোগী ৰেখাৰ ঢাল নিৰ্ণয় কৰা।",
 [("1", "1"), ("-1", "-1"), ("2", "2"), ("1/2", "1/2")], 0)
S[61] = ("Find the slope of the line joining (-1, 2) and (3, 6).",
 "(-1, 2) আৰু (3, 6) সংযোগী ৰেখাৰ ঢাল নিৰ্ণয় কৰা।",
 [("1", "1"), ("-1", "-1"), ("2", "2"), ("-1/2", "-1/2")], 0)
S[63] = ("Find the equation of the line with slope -2 and y-intercept 6.",
 "ঢাল -2 আৰু y-অন্তৰ্ছেদ 6 থকা ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = -2x - 6", "y = -2x - 6"), ("y = 6x - 2", "y = 6x - 2"), ("y = -2x + 6", "y = -2x + 6"), ("y = 2x + 6", "y = 2x + 6")], 2)

R[32] = (
 "A parallel line keeps m = -4, and substituting (2, 1) into y = -4x + c gives 1 = -8 + c, so c = 9: the line is "
 "y = -4x + 9. y = -4x + 11 uses the wrong intercept, y = -4x - 9 drops the sign, and y = 4x + 9 reverses the slope. "
 "Check: the line parallel to y = -4x + 1 through (2, 1) is y = -4x + 9.",
 "সমান্তৰাল ৰেখাৰ m = -4 থাকে, আৰু y = -4x + c ত (2, 1) বহুৱালে 1 = -8 + c, গতিকে c = 9: ৰেখা y = -4x + 9। "
 "y = -4x + 11 এ ভুল অন্তৰ্ছেদ লয়, y = -4x - 9 এ চিহ্ন হেৰুৱায়, আৰু y = 4x + 9 এ ঢালৰ চিহ্ন ওলোটায়। পৰীক্ষা: "
 "(2, 1) ৰ মাজেৰে যোৱা y = -4x + 1 ৰ সমান্তৰাল ৰেখা y = -4x + 9।")

R[33] = (
 "Two lines are perpendicular when the product of their slopes is -1, so the slope here is -1/2. 2 is the given slope "
 "itself, -2 keeps the magnitude and only flips the sign, and 1/2 flips the sign of the reciprocal in the wrong "
 "direction. Check: a line perpendicular to slope 2 has slope -1/2.",
 "দুডাল ৰেখা লম্ব হয় যেতিয়া সিহঁতৰ ঢালৰ গুণফল -1, গতিকে ইয়াত ঢাল -1/2। 2 দিয়া ঢালেই, -2 এ মান ৰাখি কেৱল চিহ্ন "
 "ওলোটায়, আৰু 1/2 এ বিপৰীতৰ চিহ্ন ভুল দিশত ওলোটায়। পৰীক্ষা: ঢাল 2 ৰ লম্ব ৰেখাৰ ঢাল -1/2।")

R[34] = (
 "The perpendicular slope is the negative reciprocal, so -1/3. 3 is the original slope, -3 keeps the size and changes "
 "only the sign, and 1/3 forgets the minus sign. "
 "Check: a line perpendicular to a line of slope 3 has slope -1/3.",
 "লম্ব ঢাল হ'ল ঋণাত্মক বিপৰীত, গতিকে -1/3। 3 মূল ঢাল, -3 এ মান ৰাখি কেৱল চিহ্ন সলনি কৰে, আৰু 1/3 এ ঋণ চিহ্ন পাহৰে। "
 "পৰীক্ষা: ঢাল 3 ৰ ৰেখাৰ লম্ব ৰেখাৰ ঢাল -1/3।")

R[35] = (
 "For a slope of -4 the perpendicular slope is the negative reciprocal: -1/(-4) = 1/4, which is positive. -4 is the "
 "given slope, 4 keeps the magnitude without inverting it, and -1/4 forgets that the product must be -1. "
 "Check: a line perpendicular to slope -4 has slope 1/4.",
 "ঢাল -4 ৰ লম্ব ঢাল হ'ল ঋণাত্মক বিপৰীত: -1/(-4) = 1/4, যি ধনাত্মক। -4 দিয়া ঢাল, 4 এ মান ৰাখে কিন্তু ওলোটায় "
 "নাই, আৰু -1/4 এ পাহৰে যে গুণফল -1 হ'ব লাগে। পৰীক্ষা: ঢাল -4 ৰ লম্ব ৰেখাৰ ঢাল 1/4।")

R[36] = (
 "The negative reciprocal of 5 is -1/5. 5 is the original slope, -5 changes only the sign, and 1/5 drops the minus. "
 "Check: a line perpendicular to a line of slope 5 has slope -1/5.",
 "5 ৰ ঋণাত্মক বিপৰীত -1/5। 5 মূল ঢাল, -5 এ কেৱল চিহ্ন সলনি কৰে, আৰু 1/5 এ ঋণ চিহ্ন বাদ দিয়ে। পৰীক্ষা: ঢাল 5 ৰ "
 "ৰেখাৰ লম্ব ৰেখাৰ ঢাল -1/5।")

R[37] = (
 "Yes: the slope from the first point to the second is (4 - 2)/(2 - 1) = 2 and from the second to the third it is also "
 "(6 - 4)/(3 - 2) = 2, so the three points lie on one straight line y = 2x. A negative answer would need two different "
 "slopes, and the other choices deny that a single line exists. "
 "Check: (1, 2), (2, 4) and (3, 6) are collinear.",
 "হয়: প্ৰথমৰ পৰা দ্বিতীয় বিন্দুলৈ ঢাল (4 - 2)/(2 - 1) = 2 আৰু দ্বিতীয়ৰ পৰা তৃতীয়লৈও (6 - 4)/(3 - 2) = 2, গতিকে "
 "তিনিও বিন্দু এডাল সৰল ৰেখা y = 2x ত পৰে। ঋণাত্মক উত্তৰৰ বাবে দুটা বেলেগ ঢাল লাগিলেহেঁতেন, আৰু বাকী বিকল্পই এডাল ৰেখা "
 "নাই বুলি কয়। পৰীক্ষা: (1, 2), (2, 4) আৰু (3, 6) সমৰেখ।")

R[38] = (
 "The first slope is (3 - 1)/(2 - 1) = 2 and the second is (5 - 3)/(4 - 2) = 1; the slopes differ, so the points do not "
 "lie on one line. Yes would need both slopes equal, and the remaining options avoid the question of the slopes "
 "altogether. Check: (1, 1), (2, 3) and (4, 5) are not collinear.",
 "প্ৰথম ঢাল (3 - 1)/(2 - 1) = 2 আৰু দ্বিতীয় (5 - 3)/(4 - 2) = 1; ঢাল বেলেগ, গতিকে বিন্দু তিনিটা এডাল ৰেখাত নপৰে। "
 "'হয়' ৰ বাবে দুয়ো ঢাল সমান লাগিলেহেঁতেন, আৰু বাকী বিকল্পই ঢালৰ প্ৰশ্ন এৰি যায়। পৰীক্ষা: (1, 1), (2, 3) আৰু "
 "(4, 5) সমৰেখ নহয়।")

R[39] = (
 "Yes: each step gives the same slope: (2 - 0)/(2 - 0) = 1 and (5 - 2)/(5 - 2) = 1, so all three points sit on y = x. A "
 "negative answer would need a change of slope, and the other choices say the line cannot be decided. "
 "Check: (0, 0), (2, 2) and (5, 5) are collinear.",
 "হয়: প্ৰতি পদক্ষেপতে একেই ঢাল: (2 - 0)/(2 - 0) = 1 আৰু (5 - 2)/(5 - 2) = 1, গতিকে তিনিও বিন্দু y = x ত পৰে। ঋণাত্মক "
 "উত্তৰৰ বাবে ঢাল সলনি হ'ব লাগিলেহেঁতেন, আৰু বাকী বিকল্পই ৰেখা নিৰ্ণয় কৰিব নোৱাৰি বুলি কয়। পৰীক্ষা: (0, 0), (2, 2) আৰু "
 "(5, 5) সমৰেখ।")

R[40] = (
 "The x-intercept is where y = 0, so 4x = 12 and x = 3. 4 is the coefficient of x, 12 is the constant on the right, and "
 "7 is the sum of the two coefficients. Check: the line 4x + 3y = 12 cuts the x-axis at 3.",
 "x-অন্তৰ্ছেদ তাত য'ত y = 0, গতিকে 4x = 12 আৰু x = 3। 4 x ৰ সহগ, 12 সোঁফালৰ ধ্ৰুৱক, আৰু 7 দুয়ো সহগৰ যোগফল। "
 "পৰীক্ষা: 4x + 3y = 12 ৰেখাই x-অক্ষ 3 ত কাটে।")

R[41] = (
 "The y-intercept is where x = 0, so 3y = 12 and y = 4. 3 is the coefficient of y, 12 is the constant, and 7 is the sum "
 "of the coefficients. Check: the line 4x + 3y = 12 cuts the y-axis at 4.",
 "y-অন্তৰ্ছেদ তাত য'ত x = 0, গতিকে 3y = 12 আৰু y = 4। 3 y ৰ সহগ, 12 ধ্ৰুৱক, আৰু 7 সহগৰ যোগফল। পৰীক্ষা: 4x + 3y = 12 "
 "ৰেখাই y-অক্ষ 4 ত কাটে।")

R[42] = (
 "Setting y = 0 gives 2x = 10, so x = 5. 2 is the coefficient of x, 10 the constant, and 7 the sum of the coefficients. "
 "Check: the line 2x + 5y = 10 meets the x-axis at 5.",
 "y = 0 বহুৱালে 2x = 10, গতিকে x = 5। 2 x ৰ সহগ, 10 ধ্ৰুৱক, আৰু 7 সহগৰ যোগফল। পৰীক্ষা: 2x + 5y = 10 ৰেখাই x-অক্ষ "
 "5 ত লগ পায়।")

R[43] = (
 "Setting x = 0 gives 5y = 10, so y = 2. 5 is the coefficient of y, 10 the constant, and 7 the sum of the coefficients. "
 "Check: the line 2x + 5y = 10 meets the y-axis at 2.",
 "x = 0 বহুৱালে 5y = 10, গতিকে y = 2। 5 y ৰ সহগ, 10 ধ্ৰুৱক, আৰু 7 সহগৰ যোগফল। পৰীক্ষা: 2x + 5y = 10 ৰেখাই y-অক্ষ "
 "2 ত লগ পায়।")

R[44] = (
 "For the x-intercept put y = 0: 6x = 24, so x = 4. 6 is the coefficient of x, 24 the constant, and 10 the sum of the "
 "coefficients. Check: the line 6x + 4y = 24 cuts the x-axis at 4.",
 "x-অন্তৰ্ছেদৰ বাবে y = 0: 6x = 24, গতিকে x = 4। 6 x ৰ সহগ, 24 ধ্ৰুৱক, আৰু 10 সহগৰ যোগফল। পৰীক্ষা: 6x + 4y = 24 "
 "ৰেখাই x-অক্ষ 4 ত কাটে।")

R[45] = (
 "For the y-intercept put x = 0: 4y = 24, so y = 6. 4 is the coefficient of y, 24 the constant, and 10 the sum of the "
 "coefficients. Check: the line 6x + 4y = 24 cuts the y-axis at 6.",
 "y-অন্তৰ্ছেদৰ বাবে x = 0: 4y = 24, গতিকে y = 6। 4 y ৰ সহগ, 24 ধ্ৰুৱক, আৰু 10 সহগৰ যোগফল। পৰীক্ষা: 6x + 4y = 24 "
 "ৰেখাই y-অক্ষ 6 ত কাটে।")

R[46] = (
 "Complete the squares: x² - 4x becomes (x - 2)² - 4 and y² - 6y becomes (y - 3)² - 9, so the equation is "
 "(x - 2)² + (y - 3)² = 4 and the radius is 2. 3 is the y-coordinate of the centre, 1 is the constant term, and 5 is "
 "the x-coordinate plus the radius. Check: x² + y² - 4x - 6y + 9 = 0 is a circle of radius 2.",
 "বৰ্গ সম্পূৰ্ণ কৰক: x² - 4x ৰ পৰা (x - 2)² - 4 আৰু y² - 6y ৰ পৰা (y - 3)² - 9, গতিকে সমীকৰণ (x - 2)² + (y - 3)² "
 "= 4 আৰু ব্যাসাৰ্ধ 2। 3 কেন্দ্ৰৰ y-স্থানাংক, 1 ধ্ৰুৱক পদ, আৰু 5 x-স্থানাংক যোগ ব্যাসাৰ্ধ। পৰীক্ষা: "
 "x² + y² - 4x - 6y + 9 = 0 ৰ ব্যাসাৰ্ধ 2।")

R[47] = (
 "Here the squares give (x - 1)² - 1 + (y - 2)² - 4 + 4 = 0, so (x - 1)² + (y - 2)² = 1 and the radius is 1. 2 is the "
 "y-coordinate of the centre, 0 would be a circle collapsed to a point, and 3 is the sum of the coordinates. "
 "Check: x² + y² - 2x - 4y + 4 = 0 has radius 1.",
 "ইয়াত বৰ্গে (x - 1)² - 1 + (y - 2)² - 4 + 4 = 0 দিয়ে, গতিকে (x - 1)² + (y - 2)² = 1 আৰু ব্যাসাৰ্ধ 1। 2 কেন্দ্ৰৰ "
 "y-স্থানাংক, 0 হ'লে বৃত্ত এটা বিন্দুত গুটিয়াই যায়, আৰু 3 স্থানাংকৰ যোগফল। পৰীক্ষা: x² + y² - 2x - 4y + 4 = 0 ৰ "
 "ব্যাসাৰ্ধ 1।")

R[48] = (
 "The squares give (x - 3)² - 9 + (y - 4)² - 16 + 21 = 0, so (x - 3)² + (y - 4)² = 4 and the radius is 2. 3 is the "
 "x-coordinate of the centre, 7 is the sum of the coordinates, and 1 would need the constant term to be 24. "
 "Check: x² + y² - 6x - 8y + 21 = 0 is a circle of radius 2.",
 "বৰ্গে (x - 3)² - 9 + (y - 4)² - 16 + 21 = 0 দিয়ে, গতিকে (x - 3)² + (y - 4)² = 4 আৰু ব্যাসাৰ্ধ 2। 3 কেন্দ্ৰৰ "
 "x-স্থানাংক, 7 স্থানাংকৰ যোগফল, আৰু 1 ৰ বাবে ধ্ৰুৱক পদ 24 হ'ব লাগিলেহেঁতেন। পৰীক্ষা: x² + y² - 6x - 8y + 21 = 0 ৰ "
 "ব্যাসাৰ্ধ 2।")

R[49] = (
 "The differences are 5 and 12, so the distance is the square root of 25 + 144 = 169 = 13. 12 is one difference, 14 is "
 "their sum, and 17 is the sum of the coordinates. "
 "Check: (0, 0) and (5, 12) are 13 units apart.",
 "পাৰ্থক্য 5 আৰু 12, গতিকে দূৰত্ব 25 + 144 = 169 ৰ বৰ্গমূল = 13। 12 এটা পাৰ্থক্য, 14 সিহঁতৰ যোগফল, আৰু 17 "
 "স্থানাংকৰ যোগফল। পৰীক্ষা: (0, 0) আৰু (5, 12) বিন্দু 13 একক আঁতৰত।")

R[50] = (
 "The differences are 5 - 2 = 3 and 5 - 1 = 4, so the distance is the square root of 9 + 16 = 25 = 5. 6 is the sum of "
 "the differences, 4 is one of them, and 7 is the sum of the coordinates of the first point. "
 "Check: (2, 1) and (5, 5) are 5 units apart.",
 "পাৰ্থক্য 5 - 2 = 3 আৰু 5 - 1 = 4, গতিকে দূৰত্ব 9 + 16 = 25 ৰ বৰ্গমূল = 5। 6 পাৰ্থক্যৰ যোগফল, 4 তাৰ এটা, আৰু 7 "
 "প্ৰথম বিন্দুৰ স্থানাংকৰ যোগফল। পৰীক্ষা: (2, 1) আৰু (5, 5) বিন্দু 5 একক আঁতৰত।")

R[51] = (
 "The differences are 5 - (-3) = 8 and 8 - 2 = 6, so the distance is the square root of 64 + 36 = 100 = 10. 11 is the "
 "sum of the differences, 9 is a wrong combination, and 14 is the sum of the y-coordinates. "
 "Check: (-3, 2) and (5, 8) are 10 units apart.",
 "পাৰ্থক্য 5 - (-3) = 8 আৰু 8 - 2 = 6, গতিকে দূৰত্ব 64 + 36 = 100 ৰ বৰ্গমূল = 10। 11 পাৰ্থক্যৰ যোগফল, 9 ভুল যোগ, "
 "আৰু 14 y-স্থানাংকৰ যোগফল। পৰীক্ষা: (-3, 2) আৰু (5, 8) বিন্দু 10 একক আঁতৰত।")

R[52] = (
 "The differences are 10 - 4 = 6 and 11 - 3 = 8, so the distance is the square root of 36 + 64 = 100 = 10. 11 is one "
 "coordinate, 9 is the sum of the differences, and 14 is the sum of the x-coordinates. "
 "Check: (4, 3) and (10, 11) are 10 units apart.",
 "পাৰ্থক্য 10 - 4 = 6 আৰু 11 - 3 = 8, গতিকে দূৰত্ব 36 + 64 = 100 ৰ বৰ্গমূল = 10। 11 এটা স্থানাংক, 9 পাৰ্থক্যৰ "
 "যোগফল, আৰু 14 x-স্থানাংকৰ যোগফল। পৰীক্ষা: (4, 3) আৰু (10, 11) বিন্দু 10 একক আঁতৰত।")

R[53] = (
 "The midpoint is ((1 + 5)/2, (2 + 8)/2) = (3, 5). (6, 10) is the sum without dividing, (4, 6) averages the wrong "
 "pairs, and (4, 4) is not the average of either coordinate. "
 "Check: the midpoint of (1, 2) and (5, 8) is (3, 5).",
 "মধ্যবিন্দু ((1 + 5)/2, (2 + 8)/2) = (3, 5)। (6, 10) হৰণ নকৰা যোগফল, (4, 6) এ ভুল যোৰৰ গড় লয়, আৰু (4, 4) "
 "কোনো স্থানাংকৰ গড় নহয়। পৰীক্ষা: (1, 2) আৰু (5, 8) ৰ মধ্যবিন্দু (3, 5)।")

R[54] = (
 "The midpoint is ((-2 + 6)/2, (4 + 10)/2) = (2, 7). (4, 14) is the sum, (8, 6) is the difference of the coordinates, "
 "and (3, 6) is a wrong average. Check: the midpoint of (-2, 4) and (6, 10) is (2, 7).",
 "মধ্যবিন্দু ((-2 + 6)/2, (4 + 10)/2) = (2, 7)। (4, 14) যোগফল, (8, 6) স্থানাংকৰ পাৰ্থক্য, আৰু (3, 6) ভুল গড়। "
 "পৰীক্ষা: (-2, 4) আৰু (6, 10) ৰ মধ্যবিন্দু (2, 7)।")

R[55] = (
 "The midpoint is ((3 + 9)/2, (1 + 7)/2) = (6, 4). (12, 8) is the sum, (6, 6) keeps the x-average but not the "
 "y-average, and (7, 3) is a wrong average. Check: the midpoint of (3, 1) and (9, 7) is (6, 4).",
 "মধ্যবিন্দু ((3 + 9)/2, (1 + 7)/2) = (6, 4)। (12, 8) যোগফল, (6, 6) এ x-গড় ৰাখে কিন্তু y-গড় নহয়, আৰু (7, 3) ভুল "
 "গড়। পৰীক্ষা: (3, 1) আৰু (9, 7) ৰ মধ্যবিন্দু (6, 4)।")

R[56] = (
 "The legs are 5 units along the x-axis and 4 units along the y-axis with the right angle at the origin, so the area "
 "is 5 x 4 / 2 = 10. 20 is the product without the half, 12 and 8 come from wrong legs. "
 "Check: the triangle (0, 0), (5, 0), (0, 4) has an area of 10 square units.",
 "ভুজ 5 একক x-অক্ষৰ লগত আৰু 4 একক y-অক্ষৰ লগত, সমকোণ মূলবিন্দুত, গতিকে কালি 5 x 4 / 2 = 10। 20 আধা নোলোৱা গুণফল, "
 "12 আৰু 8 ভুল ভুজৰ পৰা ওলায়। পৰীক্ষা: (0, 0), (5, 0), (0, 4) ত্ৰিভুজৰ কালি 10 বৰ্গ একক।")

R[57] = (
 "The base on y = 1 runs from 1 to 6, that is 5 units, and the third vertex is 5 - 1 = 4 units above, so the area is "
 "5 x 4 / 2 = 10. 20 is the product without the half, and 12 and 8 use wrong bases. "
 "Check: the triangle (1, 1), (6, 1), (3, 5) has an area of 10 square units.",
 "y = 1 ত ভূমি 1 ৰ পৰা 6 লৈ, অৰ্থাৎ 5 একক, আৰু তৃতীয় বিন্দু 5 - 1 = 4 একক ওপৰত, গতিকে কালি 5 x 4 / 2 = 10। 20 "
 "আধা নোলোৱা গুণফল, আৰু 12 তথা 8 এ ভুল ভূমি লয়। পৰীক্ষা: (1, 1), (6, 1), (3, 5) ত্ৰিভুজৰ কালি 10 বৰ্গ একক।")

R[58] = (
 "The base on y = 2 runs from 2 to 7, that is 5 units, and the third vertex is 8 - 2 = 6 units above, so the area is "
 "5 x 6 / 2 = 15. 34 is the sum of the coordinates, 19 and 17 come from wrong heights. "
 "Check: the triangle (2, 2), (7, 2), (4, 8) has an area of 15 square units.",
 "y = 2 ত ভূমি 2 ৰ পৰা 7 লৈ, অৰ্থাৎ 5 একক, আৰু তৃতীয় বিন্দু 8 - 2 = 6 একক ওপৰত, গতিকে কালি 5 x 6 / 2 = 15। 34 "
 "স্থানাংকৰ যোগফল, 19 আৰু 17 ভুল উচ্চতাৰ পৰা ওলায়। পৰীক্ষা: (2, 2), (7, 2), (4, 8) ত্ৰিভুজৰ কালি 15 বৰ্গ একক।")

R[59] = (
 "The slope is (7 - 1)/(3 - 1) = 6/2 = 3. -3 has the wrong sign, 1/3 inverts the fraction, and 4 is the change in x "
 "plus one. Check: the line joining (1, 1) and (3, 7) has slope 3.",
 "ঢাল (7 - 1)/(3 - 1) = 6/2 = 3। -3 ত চিহ্ন ভুল, 1/3 এ ভগ্নাংশ ওলোটায়, আৰু 4 x ৰ পৰিৱৰ্তনত এক যোগ কৰা। পৰীক্ষা: "
 "(1, 1) আৰু (3, 7) সংযোগী ৰেখাৰ ঢাল 3।")

R[60] = (
 "The slope is (9 - 5)/(6 - 2) = 4/4 = 1. -1 reverses the sign, 2 doubles the true slope, and 1/2 inverts the ratio. "
 "Check: the line joining (2, 5) and (6, 9) has slope 1.",
 "ঢাল (9 - 5)/(6 - 2) = 4/4 = 1। -1 এ চিহ্ন ওলোটায়, 2 এ প্ৰকৃত ঢাল দুগুণ কৰে, আৰু 1/2 এ অনুপাত ওলোটায়। পৰীক্ষা: "
 "(2, 5) আৰু (6, 9) সংযোগী ৰেখাৰ ঢাল 1।")

R[61] = (
 "The slope is (6 - 2)/(3 - (-1)) = 4/4 = 1. -1 reverses the sign, 2 doubles it, and -1/2 both inverts and changes the "
 "sign. Check: the line joining (-1, 2) and (3, 6) has slope 1.",
 "ঢাল (6 - 2)/(3 - (-1)) = 4/4 = 1। -1 এ চিহ্ন ওলোটায়, 2 এ দুগুণ কৰে, আৰু -1/2 এ ওলোটায় তথা চিহ্ন সলনি কৰে। "
 "পৰীক্ষা: (-1, 2) আৰু (3, 6) সংযোগী ৰেখাৰ ঢাল 1।")

R[62] = (
 "In y = mx + c the slope is 3 and the intercept 2, so the line is y = 3x + 2. y = 3x - 2 puts the intercept at -2, "
 "y = 2x + 3 swaps the two numbers, and y = -3x + 2 reverses the slope. "
 "Check: slope 3 with y-intercept 2 gives y = 3x + 2.",
 "y = mx + c ত ঢাল 3 আৰু অন্তৰ্ছেদ 2, গতিকে ৰেখা y = 3x + 2। y = 3x - 2 এ অন্তৰ্ছেদ -2 ত ৰাখে, y = 2x + 3 এ "
 "সংখ্যা দুটা সলনি কৰে, আৰু y = -3x + 2 এ ঢালৰ চিহ্ন ওলোটায়। পৰীক্ষা: ঢাল 3 আৰু y-অন্তৰ্ছেদ 2 থকা ৰেখা y = 3x + 2।")

R[63] = (
 "Slope -2 with y-intercept 6 gives y = -2x + 6. y = -2x - 6 puts the intercept below the axis, y = 6x - 2 swaps the "
 "numbers, and y = 2x + 6 drops the minus sign. "
 "Check: slope -2 with y-intercept 6 gives the line y = -2x + 6.",
 "ঢাল -2 আৰু y-অন্তৰ্ছেদ 6 হ'লে y = -2x + 6। y = -2x - 6 এ অন্তৰ্ছেদ অক্ষৰ তলত ৰাখে, y = 6x - 2 এ সংখ্যা সলনি কৰে, "
 "আৰু y = 2x + 6 এ ঋণ চিহ্ন বাদ দিয়ে। পৰীক্ষা: ঢাল -2 আৰু y-অন্তৰ্ছেদ 6 থকা ৰেখা y = -2x + 6।")

T[34] = ("গতিকে দুডাল ৰেখাৰ ঢালৰ গুণফল -1 হয়, যি লম্বৰ চৰ্ত পূৰণ কৰে।")
T[36] = ("গতিকে ঢাল দুটাৰ গুণফল 5 x (-1/5) = -1, যি লম্ব ৰেখাৰ চৰ্ত।")
T[42] = ("ইয়াত x-অন্তৰ্ছেদ 5 আৰু y-অন্তৰ্ছেদ 2, গতিকে ৰেখাডালে অক্ষ দুটাক (5, 0) আৰু (0, 2) ত কাটে।")
T[43] = ("অৰ্থাৎ ৰেখাডাল y-অক্ষক মূলবিন্দুৰ পৰা 2 একক ওপৰত কাটে, যি ধ্ৰুৱক পদ 10 আৰু y ৰ সহগ 5 ৰ পৰা ওলায়।")
T[44] = ("অৰ্থাৎ ৰেখাডালে x-অক্ষক মূলবিন্দুৰ পৰা 4 একক সোঁফালে কাটে, যি 24 ক 6 ৰে হৰণ কৰি পোৱা যায়।")
T[45] = ("অৰ্থাৎ ৰেখাডালে y-অক্ষক মূলবিন্দুৰ পৰা 6 একক ওপৰত কাটে, যি 24 ক 4 ৰে হৰণ কৰি পোৱা যায়।")
T[54] = ("ইয়াৰ পৰা দেখা যায় বিন্দুটো দুয়ো মূৰৰ ঠিক মাজত, x-অক্ষৰ ফালে 2 আৰু y-অক্ষৰ ফালে 7 ত।")
