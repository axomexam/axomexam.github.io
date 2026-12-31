"""Coordinate geometry, batch 1382, rows 0-31."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[2] = ("Find the distance between the points (0, 0) and (8, 6).",
 "বিন্দু (0, 0) আৰু (8, 6) ৰ মাজৰ দূৰত্ব নিৰ্ণয় কৰা।",
 [("10", "10"), ("6", "6"), ("14", "14"), ("8", "8")], 0)
S[5] = ("Find the distance between the points (-4, 1) and (5, 1).",
 "বিন্দু (-4, 1) আৰু (5, 1) ৰ মাজৰ দূৰত্ব নিৰ্ণয় কৰা।",
 [("10", "10"), ("8", "8"), ("9", "9"), ("13", "13")], 2)
S[7] = ("Find the midpoint of the line segment joining (2, 4) and (8, 10).",
 "(2, 4) আৰু (8, 10) সংযোগী ৰেখাখণ্ডৰ মধ্যবিন্দু নিৰ্ণয় কৰা।",
 [("(5, 7)", "(5, 7)"), ("(10, 14)", "(10, 14)"), ("(6, 6)", "(6, 6)"), ("(7, 5)", "(7, 5)")], 0)
S[9] = ("Find the midpoint of the line segment joining (0, 0) and (6, 8).",
 "(0, 0) আৰু (6, 8) সংযোগী ৰেখাখণ্ডৰ মধ্যবিন্দু নিৰ্ণয় কৰা।",
 [("(6, 8)", "(6, 8)"), ("(3, 4)", "(3, 4)"), ("(4, 3)", "(4, 3)"), ("(4, 6)", "(4, 6)")], 1)
S[12] = ("Find the point dividing the line segment joining (2, 3) and (8, 9) internally in the ratio 1 : 2.",
 "(2, 3) আৰু (8, 9) সংযোগী ৰেখাখণ্ডক 1 : 2 অনুপাতত অন্তৰ্ভাগত বিভক্ত কৰা বিন্দু নিৰ্ণয় কৰা।",
 [("(4, 5)", "(4, 5)"), ("(5, 4)", "(5, 4)"), ("(10, 12)", "(10, 12)"), ("(6, 7)", "(6, 7)")], 0)
S[23] = ("Find the slope of the line joining (-1, 4) and (3, 8).",
 "(-1, 4) আৰু (3, 8) সংযোগী ৰেখাৰ ঢাল নিৰ্ণয় কৰা।",
 [("-1", "-1"), ("2", "2"), ("1/2", "1/2"), ("1", "1")], 3)
S[27] = ("Find the equation of the line with slope -3 and y-intercept 5.",
 "ঢাল -3 আৰু y-অন্তৰ্ছেদ 5 থকা ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = -3x - 5", "y = -3x - 5"), ("y = 5x - 3", "y = 5x - 3"), ("y = -3x + 5", "y = -3x + 5"), ("y = 3x + 5", "y = 3x + 5")], 2)
S[29] = ("Find the equation of the line with slope -1 and y-intercept 7.",
 "ঢাল -1 আৰু y-অন্তৰ্ছেদ 7 থকা ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = -x - 7", "y = -x - 7"), ("y = 7x - 1", "y = 7x - 1"), ("y = -x + 7", "y = -x + 7"), ("y = -7x + 1", "y = -7x + 1")], 2)
S[30] = ("Find the equation of the line parallel to y = 3x + 4 passing through (1, 2).",
 "(1, 2) ৰ মাজেৰে যোৱা আৰু y = 3x + 4 ৰ সমান্তৰাল ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = -3x - 1", "y = -3x - 1"), ("y = 3x - 1", "y = 3x - 1"), ("y = 3x + 1", "y = 3x + 1"), ("y = 3x - 2", "y = 3x - 2")], 1)
S[31] = ("Find the equation of the line parallel to y = 2x + 4 passing through (3, 5).",
 "(3, 5) ৰ মাজেৰে যোৱা আৰু y = 2x + 4 ৰ সমান্তৰাল ৰেখাৰ সমীকৰণ নিৰ্ণয় কৰা।",
 [("y = 2x - 1", "y = 2x - 1"), ("y = -2x - 1", "y = -2x - 1"), ("y = 2x + 1", "y = 2x + 1"), ("y = 2x - 2", "y = 2x - 2")], 0)

R[0] = (
 "The distance between two points is found with the square root of the sum of the squared differences: here the "
 "differences are 3 - 0 = 3 and 4 - 0 = 4, so the distance is the square root of 9 + 16 = 25, which is 5 units. "
 "7 would be the sum of the differences, 25 is the square before the root is taken, and √7 has no basis. "
 "Check: the points (0, 0) and (3, 4) are 5 units apart.",
 "দুটা বিন্দুৰ দূৰত্ব পোৱা যায় পাৰ্থক্যৰ বৰ্গৰ যোগফলৰ বৰ্গমূলৰ পৰা: ইয়াত পাৰ্থক্য 3 - 0 = 3 আৰু 4 - 0 = 4, গতিকে "
 "দূৰত্ব 9 + 16 = 25 ৰ বৰ্গমূল, অৰ্থাৎ 5 একক। 7 হ'ল পাৰ্থক্যৰ যোগফল, 25 বৰ্গমূলৰ আগৰ সংখ্যা, আৰু √7 ৰ কোনো ভিত্তি "
 "নাই। পৰীক্ষা: (0, 0) আৰু (3, 4) বিন্দু 5 একক আঁতৰত।")

R[1] = (
 "The midpoint of two points is the average of their x-coordinates and the average of their y-coordinates: (2 + 8)/2 = "
 "5 and (6 + 4)/2 = 5, so the midpoint is (5, 5). (10, 10) is the sum without dividing, (6, 2) mixes the coordinates "
 "and (3, 1) is half of the differences. "
 "Check: the midpoint of (2, 6) and (8, 4) is (5, 5).",
 "দুটা বিন্দুৰ মধ্যবিন্দু হ'ল x-স্থানাংকৰ গড় আৰু y-স্থানাংকৰ গড়: (2 + 8)/2 = 5 আৰু (6 + 4)/2 = 5, গতিকে "
 "মধ্যবিন্দু (5, 5)। (10, 10) হৰণ নকৰা যোগফল, (6, 2) এ স্থানাংক সলনি কৰে, আৰু (3, 1) পাৰ্থক্যৰ আধা। পৰীক্ষা: (2, 6) "
 "আৰু (8, 4) ৰ মধ্যবিন্দু (5, 5)।")

R[2] = (
 "The differences are 8 - 0 = 8 and 6 - 0 = 6, so the distance is the square root of 64 + 36 = 100, that is 10 units. "
 "6 is one of the differences, 14 is their sum, and 8 is the other difference. "
 "Check: the points (0, 0) and (8, 6) are 10 units apart.",
 "পাৰ্থক্য 8 - 0 = 8 আৰু 6 - 0 = 6, গতিকে দূৰত্ব 64 + 36 = 100 ৰ বৰ্গমূল, অৰ্থাৎ 10 একক। 6 এটা পাৰ্থক্য, 14 "
 "সিহঁতৰ যোগফল, আৰু 8 আনটো পাৰ্থক্য। পৰীক্ষা: (0, 0) আৰু (8, 6) বিন্দু 10 একক আঁতৰত।")

R[3] = (
 "The differences are 4 - 1 = 3 and 6 - 2 = 4, so the distance is the square root of 9 + 16 = 25 = 5. 6 is the sum of "
 "the differences, 4 is one difference, and 7 is the sum of the coordinates of the second point. "
 "Check: the points (1, 2) and (4, 6) are 5 units apart.",
 "পাৰ্থক্য 4 - 1 = 3 আৰু 6 - 2 = 4, গতিকে দূৰত্ব 9 + 16 = 25 ৰ বৰ্গমূল = 5। 6 পাৰ্থক্যৰ যোগফল, 4 এটা পাৰ্থক্য, "
 "আৰু 7 দ্বিতীয় বিন্দুৰ স্থানাংকৰ যোগফল। পৰীক্ষা: (1, 2) আৰু (4, 6) বিন্দু 5 একক আঁতৰত।")

R[4] = (
 "The differences are 4 - (-2) = 6 and 11 - 3 = 8, so the distance is the square root of 36 + 64 = 100 = 10. 11 is one "
 "coordinate, 9 is the sum of the two differences, and 14 is the sum of the y-coordinates. "
 "Check: (-2, 3) and (4, 11) are 10 units apart.",
 "পাৰ্থক্য 4 - (-2) = 6 আৰু 11 - 3 = 8, গতিকে দূৰত্ব 36 + 64 = 100 ৰ বৰ্গমূল = 10। 11 এটা স্থানাংক, 9 দুয়ো "
 "পাৰ্থক্যৰ যোগফল, আৰু 14 y-স্থানাংকৰ যোগফল। পৰীক্ষা: (-2, 3) আৰু (4, 11) বিন্দু 10 একক আঁতৰত।")

R[5] = (
 "Both points sit on the line y = 1, so the distance is simply the gap between the x-coordinates: 5 - (-4) = 9 units. "
 "10 would need a vertical offset as well, 8 is the gap between the two numbers without the sign, and 13 is the sum of "
 "the coordinates 4 and 9. Check: the points (-4, 1) and (5, 1) are 9 units apart.",
 "দুয়ো বিন্দু y = 1 ৰেখাত আছে, গতিকে দূৰত্ব কেৱল x-স্থানাংকৰ ব্যৱধান: 5 - (-4) = 9 একক। 10 ৰ বাবে উলম্ব পাৰ্থক্যও "
 "লাগিলেহেঁতেন, 8 চিহ্ন বাদ দি সংখ্যা দুটাৰ ব্যৱধান, আৰু 13 হ'ল 4 আৰু 9 ৰ যোগফল। পৰীক্ষা: (-4, 1) আৰু (5, 1) বিন্দু "
 "9 একক আঁতৰত।")

R[6] = (
 "The differences are 8 - 2 = 6 and 11 - 3 = 8, so the distance is the square root of 36 + 64 = 100 = 10. 11 is one "
 "coordinate, 9 is the sum of the differences, and 14 is the sum of the x-coordinates. "
 "Check: the points (2, 3) and (8, 11) are 10 units apart.",
 "পাৰ্থক্য 8 - 2 = 6 আৰু 11 - 3 = 8, গতিকে দূৰত্ব 36 + 64 = 100 ৰ বৰ্গমূল = 10। 11 এটা স্থানাংক, 9 পাৰ্থক্যৰ "
 "যোগফল, আৰু 14 x-স্থানাংকৰ যোগফল। পৰীক্ষা: (2, 3) আৰু (8, 11) বিন্দু 10 একক আঁতৰত।")

R[7] = (
 "A midpoint averages each coordinate separately: (2 + 8)/2 = 5 and (4 + 10)/2 = 7, so the answer is (5, 7). (10, 14) "
 "is the sum without dividing, (6, 6) treats both coordinates alike, and (7, 5) has the two numbers swapped. "
 "Check: the midpoint of (2, 4) and (8, 10) is (5, 7).",
 "মধ্যবিন্দুৱে প্ৰতিটো স্থানাংক সুকীয়াকৈ গড় কৰে: (2 + 8)/2 = 5 আৰু (4 + 10)/2 = 7, গতিকে উত্তৰ (5, 7)। (10, 14) "
 "হৰণ নকৰা যোগফল, (6, 6) এ দুয়ো স্থানাংক একে ধৰে, আৰু (7, 5) ত সংখ্যা দুটা সলনি হৈছে। পৰীক্ষা: (2, 4) আৰু "
 "(8, 10) ৰ মধ্যবিন্দু (5, 7)।")

R[8] = (
 "Averaging the coordinates gives ((-3 + 7)/2, (5 + (-1))/2) = (4/2, 4/2) = (2, 2). (4, 4) is the sum without "
 "dividing, (10, -6) mixes the coordinates, and (3, 1) halves the differences instead of the sums. "
 "Check: the midpoint of (-3, 5) and (7, -1) is (2, 2).",
 "স্থানাংকৰ গড় ল'লে ((-3 + 7)/2, (5 + (-1))/2) = (4/2, 4/2) = (2, 2) পোৱা যায়। (4, 4) হৰণ নকৰা যোগফল, "
 "(10, -6) এ স্থানাংক সলনি কৰে, আৰু (3, 1) যোগফলৰ পৰিৱৰ্তে পাৰ্থক্যৰ আধা। পৰীক্ষা: (-3, 5) আৰু (7, -1) ৰ "
 "মধ্যবিন্দু (2, 2)।")

R[9] = (
 "The midpoints are (0 + 6)/2 = 3 and (0 + 8)/2 = 4, so the point is (3, 4). (6, 8) is the end point itself, (4, 3) has "
 "the coordinates swapped, and (4, 6) halves the wrong pair. "
 "Check: the midpoint of (0, 0) and (6, 8) is (3, 4).",
 "মধ্যবিন্দু (0 + 6)/2 = 3 আৰু (0 + 8)/2 = 4, গতিকে বিন্দুটো (3, 4)। (6, 8) নিজেই শেষ বিন্দু, (4, 3) ত স্থানাংক "
 "সলনি, আৰু (4, 6) এ ভুল যোৰৰ আধা লয়। পৰীক্ষা: (0, 0) আৰু (6, 8) ৰ মধ্যবিন্দু (3, 4)।")

R[10] = (
 "The averages are (4 + 10)/2 = 7 and (-2 + 6)/2 = 2, so the midpoint is (7, 2). (14, 4) is the sum of the coordinates "
 "without dividing, (6, 8) is the difference of the coordinates, and (8, 1) halves the wrong pair. "
 "Check: the midpoint of (4, -2) and (10, 6) is (7, 2).",
 "গড় (4 + 10)/2 = 7 আৰু (-2 + 6)/2 = 2, গতিকে মধ্যবিন্দু (7, 2)। (14, 4) হৰণ নকৰা স্থানাংকৰ যোগফল, (6, 8) "
 "স্থানাংকৰ পাৰ্থক্য, আৰু (8, 1) এ ভুল যোৰৰ আধা লয়। পৰীক্ষা: (4, -2) আৰু (10, 6) ৰ মধ্যবিন্দু (7, 2)।")

R[11] = (
 "The midpoint averages the coordinates: (1 + 9)/2 = 5 and (3 + 11)/2 = 7, giving (5, 7). (10, 14) is the sum, (8, 8) "
 "is the difference of the coordinates, and (6, 6) is a wrong average. "
 "Check: the midpoint of (1, 3) and (9, 11) is (5, 7).",
 "মধ্যবিন্দুৱে স্থানাংকৰ গড় লয়: (1 + 9)/2 = 5 আৰু (3 + 11)/2 = 7, যাৰ পৰা (5, 7) ওলায়। (10, 14) যোগফল, (8, 8) "
 "স্থানাংকৰ পাৰ্থক্য, আৰু (6, 6) ভুল গড়। পৰীক্ষা: (1, 3) আৰু (9, 11) ৰ মধ্যবিন্দু (5, 7)।")

R[12] = (
 "The section formula weights each end by the opposite ratio: x = (1 x 8 + 2 x 2)/3 = 12/3 = 4 and y = (1 x 9 + 2 x "
 "3)/3 = 15/3 = 5, so the point is (4, 5). (5, 4) swaps the two answers, (10, 12) is the sum of the coordinates, and "
 "(6, 7) weights the ends the wrong way round. "
 "Check: (4, 5) divides the join of (2, 3) and (8, 9) in the ratio 1 : 2.",
 "খণ্ড সূত্ৰই প্ৰতিটো মূৰক বিপৰীত অনুপাতেৰে গুণে: x = (1 x 8 + 2 x 2)/3 = 12/3 = 4 আৰু y = (1 x 9 + 2 x 3)/3 = "
 "15/3 = 5, গতিকে বিন্দু (4, 5)। (5, 4) এ উত্তৰ দুটা সলনি কৰে, (10, 12) স্থানাংকৰ যোগফল, আৰু (6, 7) এ মূৰ দুটাক "
 "ওলোটা অনুপাতেৰে গুণে। পৰীক্ষা: (4, 5) এ (2, 3) আৰু (8, 9) ৰ সংযোগ 1 : 2 অনুপাতত বিভক্ত কৰে।")

R[13] = (
 "With the ratio 2 : 1 the weights are 2 and 1: x = (2 x 7 + 1 x 1)/3 = 15/3 = 5 and y = (2 x 13 + 1 x 1)/3 = 27/3 = 9, "
 "so the point is (5, 9). (9, 5) swaps them, (8, 14) is the sum, and (6, 8) uses a wrong ratio. "
 "Check: (5, 9) divides the join of (1, 1) and (7, 13) in the ratio 2 : 1.",
 "2 : 1 অনুপাতত ওজন 2 আৰু 1: x = (2 x 7 + 1 x 1)/3 = 15/3 = 5 আৰু y = (2 x 13 + 1 x 1)/3 = 27/3 = 9, গতিকে বিন্দু "
 "(5, 9)। (9, 5) এ সলনি কৰে, (8, 14) যোগফল, আৰু (6, 8) এ ভুল অনুপাত ব্যৱহাৰ কৰে। পৰীক্ষা: (5, 9) এ (1, 1) আৰু "
 "(7, 13) ৰ সংযোগ 2 : 1 অনুপাতত বিভক্ত কৰে।")

R[14] = (
 "The ratio 1 : 1 means the point is the midpoint: x = (0 + 6)/2 = 3 and y = (2 + 8)/2 = 5, so (3, 5). (5, 3) swaps "
 "the coordinates, (6, 10) is the sum, and (4, 4) is a wrong average. "
 "Check: the point dividing the join of (0, 2) and (6, 8) in the ratio 1 : 1 is (3, 5).",
 "1 : 1 অনুপাত মানে বিন্দুটো মধ্যবিন্দু: x = (0 + 6)/2 = 3 আৰু y = (2 + 8)/2 = 5, গতিকে (3, 5)। (5, 3) এ স্থানাংক "
 "সলনি কৰে, (6, 10) যোগফল, আৰু (4, 4) ভুল গড়। পৰীক্ষা: (0, 2) আৰু (6, 8) ৰ সংযোগ 1 : 1 অনুপাতত বিভক্ত কৰা বিন্দু "
 "(3, 5)।")

R[15] = (
 "For the ratio 2 : 3 the weights are 2 and 3: x = (2 x 10 + 3 x 4)/5 = 32/5 and y = (2 x 7 + 3 x 1)/5 = 17/5, so the "
 "point is (32/5, 17/5). (17/5, 32/5) swaps them, (14, 8) is the sum, and (37/5, 12/5) uses the weights the other way. "
 "Check: (32/5, 17/5) divides the join of (4, 1) and (10, 7) in the ratio 2 : 3.",
 "2 : 3 অনুপাতত ওজন 2 আৰু 3: x = (2 x 10 + 3 x 4)/5 = 32/5 আৰু y = (2 x 7 + 3 x 1)/5 = 17/5, গতিকে বিন্দু "
 "(32/5, 17/5)। (17/5, 32/5) এ সলনি কৰে, (14, 8) যোগফল, আৰু (37/5, 12/5) এ ওজন ওলোটা দিশত লয়। পৰীক্ষা: "
 "(32/5, 17/5) এ (4, 1) আৰু (10, 7) ৰ সংযোগ 2 : 3 অনুপাতত বিভক্ত কৰে।")

R[16] = (
 "This is a right triangle with the right angle at the origin: the base is 4 units along the x-axis and the height 3 "
 "units along the y-axis, so the area is half of 4 x 3 = 6. 12 is the product without the half, 8 is the perimeter of "
 "half the figure, and 4 is the base alone. "
 "Check: the triangle (0, 0), (4, 0), (0, 3) has an area of 6 square units.",
 "এইটো সমকোণী ত্ৰিভুজ, সমকোণ মূলবিন্দুত: ভূমি x-অক্ষৰ লগত 4 একক আৰু উচ্চতা y-অক্ষৰ লগত 3 একক, গতিকে কালি 4 x 3 ৰ "
 "আধা = 6। 12 আধা নোলোৱা গুণফল, 8 আধা পৰিসীমা, আৰু 4 কেৱল ভূমি। পৰীক্ষা: (0, 0), (4, 0), (0, 3) ত্ৰিভুজৰ কালি 6 "
 "বৰ্গ একক।")

R[17] = (
 "The first two vertices lie on y = 2, so the base is 5 - 1 = 4 units, and the third vertex is 7 - 2 = 5 units above that "
 "line, so the area is 4 x 5 / 2 = 10. 20 is the product without the half, 12 and 8 are wrong bases times the height. "
 "Check: the triangle (1, 2), (5, 2), (3, 7) has an area of 10 square units.",
 "প্ৰথম দুটা শীৰ্ষবিন্দু y = 2 ত, গতিকে ভূমি 5 - 1 = 4 একক, আৰু তৃতীয় বিন্দু সেই ৰেখাৰ পৰা 7 - 2 = 5 একক ওপৰত, "
 "গতিকে কালি 4 x 5 / 2 = 10। 20 আধা নোলোৱা গুণফল, 12 আৰু 8 ভুল ভূমি গুণ উচ্চতা। পৰীক্ষা: (1, 2), (5, 2), (3, 7) "
 "ত্ৰিভুজৰ কালি 10 বৰ্গ একক।")

R[18] = (
 "The first two vertices lie on y = 1, so the base is 4 - (-2) = 6 units, and the third vertex is 5 - 1 = 4 units above "
 "that line, so the area is 6 x 4 / 2 = 12. 24 is the product without the half, 14 and 10 are wrong combinations of the "
 "differences. Check: the triangle (-2, 1), (4, 1), (1, 5) has an area of 12 square units.",
 "প্ৰথম দুটা শীৰ্ষবিন্দু y = 1 ত, গতিকে ভূমি 4 - (-2) = 6 একক, আৰু তৃতীয় বিন্দু সেই ৰেখাৰ পৰা 5 - 1 = 4 একক ওপৰত, "
 "গতিকে কালি 6 x 4 / 2 = 12। 24 আধা নোলোৱা গুণফল, 14 আৰু 10 পাৰ্থক্যৰ ভুল যোগ। পৰীক্ষা: (-2, 1), (4, 1), (1, 5) "
 "ত্ৰিভুজৰ কালি 12 বৰ্গ একক।")

R[19] = (
 "The legs run 6 units along the x-axis and 8 units along the y-axis with the right angle at the origin, so the area is "
 "6 x 8 / 2 = 24. 48 is the product without the half, 26 is the sum of the legs, and 22 is their sum minus two. "
 "Check: the triangle (0, 0), (6, 0), (0, 8) has an area of 24 square units.",
 "ভুজ দুডাল x-অক্ষৰ লগত 6 একক আৰু y-অক্ষৰ লগত 8 একক, সমকোণ মূলবিন্দুত, গতিকে কালি 6 x 8 / 2 = 24। 48 আধা নোলোৱা "
 "গুণফল, 26 ভুজৰ যোগফল, আৰু 22 তাৰ পৰা দুই বাদ। পৰীক্ষা: (0, 0), (6, 0), (0, 8) ত্ৰিভুজৰ কালি 24 বৰ্গ একক।")

R[20] = (
 "The first two vertices lie on y = 3, so the base is 8 - 2 = 6 units, and the third vertex is 9 - 3 = 6 units above, so "
 "the area is 6 x 6 / 2 = 18. 36 is the product without the half, 20 and 16 come from wrong bases. "
 "Check: the triangle (2, 3), (8, 3), (5, 9) has an area of 18 square units.",
 "প্ৰথম দুটা বিন্দু y = 3 ত, গতিকে ভূমি 8 - 2 = 6 একক, আৰু তৃতীয় বিন্দু 9 - 3 = 6 একক ওপৰত, গতিকে কালি 6 x 6 / 2 = "
 "18। 36 আধা নোলোৱা গুণফল, 20 আৰু 16 ভুল ভূমিৰ পৰা ওলায়। পৰীক্ষা: (2, 3), (8, 3), (5, 9) ত্ৰিভুজৰ কালি 18 বৰ্গ "
 "একক।")

R[21] = (
 "Slope is the change in y over the change in x: (10 - 2)/(5 - 1) = 8/4 = 2. -2 has the sign reversed, 1/2 inverts the "
 "ratio, and 3 uses the wrong difference. Check: the line through (1, 2) and (5, 10) has slope 2.",
 "ঢাল হ'ল y ৰ পৰিৱৰ্তন x ৰ পৰিৱৰ্তনৰ ওপৰত: (10 - 2)/(5 - 1) = 8/4 = 2। -2 ত চিহ্ন ওলোটা, 1/2 এ অনুপাত ওলোটায়, "
 "আৰু 3 এ ভুল পাৰ্থক্য ব্যৱহাৰ কৰে। পৰীক্ষা: (1, 2) আৰু (5, 10) ৰ মাজেৰে যোৱা ৰেখাৰ ঢাল 2।")

R[22] = (
 "The slope is (11 - 3)/(6 - 2) = 8/4 = 2. -2 reverses the sign, 1/2 turns the fraction upside down, and 3 is a wrong "
 "difference. Check: the line joining (2, 3) and (6, 11) has slope 2.",
 "ঢাল (11 - 3)/(6 - 2) = 8/4 = 2। -2 এ চিহ্ন ওলোটায়, 1/2 এ ভগ্নাংশ ওলোটায়, আৰু 3 ভুল পাৰ্থক্য। পৰীক্ষা: (2, 3) আৰু "
 "(6, 11) সংযোগী ৰেখাৰ ঢাল 2।")

R[23] = (
 "The slope is (8 - 4)/(3 - (-1)) = 4/4 = 1, a line rising at 45 degrees. -1 reverses the sign, 2 doubles the true "
 "slope, and 1/2 inverts the ratio. Check: the line joining (-1, 4) and (3, 8) has slope 1.",
 "ঢাল (8 - 4)/(3 - (-1)) = 4/4 = 1, ৰেখাডালে 45 ডিগ্ৰীত উঠে। -1 এ চিহ্ন ওলোটায়, 2 এ প্ৰকৃত ঢাল দুগুণ কৰে, আৰু 1/2 "
 "এ অনুপাত ওলোটায়। পৰীক্ষা: (-1, 4) আৰু (3, 8) সংযোগী ৰেখাৰ ঢাল 1।")

R[24] = (
 "The change in y is 2 - 5 = -3 and the change in x is 7 - 3 = 4, so the slope is -3/4: the line falls as it moves "
 "right. 3/4 drops the sign, -4/3 inverts the fraction, and 1/4 uses the wrong difference. "
 "Check: the line through (3, 5) and (7, 2) has slope -3/4.",
 "y ৰ পৰিৱৰ্তন 2 - 5 = -3 আৰু x ৰ পৰিৱৰ্তন 7 - 3 = 4, গতিকে ঢাল -3/4: ৰেখাডাল সোঁফালে গলে তললৈ নামে। 3/4 ত চিহ্ন "
 "নাই, -4/3 এ ভগ্নাংশ ওলোটায়, আৰু 1/4 এ ভুল পাৰ্থক্য লয়। পৰীক্ষা: (3, 5) আৰু (7, 2) ৰ মাজেৰে যোৱা ৰেখাৰ ঢাল -3/4।")

R[25] = (
 "From the origin the slope is simply y/x: (6 - 0)/(4 - 0) = 6/4 = 3/2. -3/2 has the wrong sign, 2/3 inverts the "
 "fraction, and 5/2 uses a wrong difference. Check: the line from (0, 0) to (4, 6) has slope 3/2.",
 "মূলবিন্দুৰ পৰা ঢাল সৰলভাৱে y/x: (6 - 0)/(4 - 0) = 6/4 = 3/2। -3/2 ত চিহ্ন ভুল, 2/3 এ ভগ্নাংশ ওলোটায়, আৰু 5/2 এ "
 "ভুল পাৰ্থক্য লয়। পৰীক্ষা: (0, 0) ৰ পৰা (4, 6) লৈ ৰেখাৰ ঢাল 3/2।")

R[26] = (
 "The slope-intercept form is y = mx + c, so with m = 2 and c = 3 the line is y = 2x + 3. y = 2x - 3 puts the intercept "
 "below the axis, y = 3x + 2 swaps slope and intercept, and y = -2x + 3 reverses the slope. "
 "Check: slope 2 with y-intercept 3 gives the line y = 2x + 3.",
 "ঢাল-অন্তৰ্ছেদ ৰূপ y = mx + c, গতিকে m = 2 আৰু c = 3 হ'লে ৰেখা y = 2x + 3। y = 2x - 3 এ অন্তৰ্ছেদ অক্ষৰ তলত ৰাখে, "
 "y = 3x + 2 এ ঢাল আৰু অন্তৰ্ছেদ সলনি কৰে, আৰু y = -2x + 3 এ ঢালৰ চিহ্ন ওলোটায়। পৰীক্ষা: ঢাল 2 আৰু y-অন্তৰ্ছেদ 3 "
 "থকা ৰেখা y = 2x + 3।")

R[27] = (
 "With slope -3 and y-intercept 5 the form y = mx + c gives y = -3x + 5. y = -3x - 5 puts the intercept at -5, "
 "y = 5x - 3 swaps the two numbers, and y = 3x + 5 drops the minus sign on the slope. "
 "Check: slope -3 with y-intercept 5 gives the line y = -3x + 5.",
 "ঢাল -3 আৰু y-অন্তৰ্ছেদ 5 হ'লে y = mx + c ৰ পৰা y = -3x + 5 পোৱা যায়। y = -3x - 5 এ অন্তৰ্ছেদ -5 ত ৰাখে, "
 "y = 5x - 3 এ সংখ্যা দুটা সলনি কৰে, আৰু y = 3x + 5 এ ঢালৰ ঋণাত্মক চিহ্ন হেৰুৱায়। পৰীক্ষা: ঢাল -3 আৰু y-অন্তৰ্ছেদ 5 "
 "থকা ৰেখা y = -3x + 5।")

R[28] = (
 "The form y = mx + c with m = 4 and c = -2 gives y = 4x - 2. y = 4x + 2 puts the intercept at +2, y = -2x + 4 swaps "
 "slope and intercept, and y = -4x - 2 reverses the slope. "
 "Check: slope 4 with y-intercept -2 gives the line y = 4x - 2.",
 "m = 4 আৰু c = -2 হ'লে y = mx + c ৰ পৰা y = 4x - 2 ওলায়। y = 4x + 2 এ অন্তৰ্ছেদ +2 ত ৰাখে, y = -2x + 4 এ ঢাল আৰু "
 "অন্তৰ্ছেদ সলনি কৰে, আৰু y = -4x - 2 এ ঢালৰ চিহ্ন ওলোটায়। পৰীক্ষা: ঢাল 4 আৰু y-অন্তৰ্ছেদ -2 থকা ৰেখা y = 4x - 2।")

R[29] = (
 "Slope -1 and y-intercept 7 give y = -x + 7, since m = -1 is written simply as -x. y = -x - 7 puts the intercept "
 "below the axis, y = 7x - 1 swaps the numbers, and y = -7x + 1 uses 7 as the slope. "
 "Check: slope -1 with y-intercept 7 gives the line y = -x + 7.",
 "ঢাল -1 আৰু y-অন্তৰ্ছেদ 7 হ'লে y = -x + 7, কাৰণ m = -1 কেৱল -x বুলি লিখা হয়। y = -x - 7 এ অন্তৰ্ছেদ অক্ষৰ তলত "
 "ৰাখে, y = 7x - 1 এ সংখ্যা সলনি কৰে, আৰু y = -7x + 1 এ 7 ক ঢাল বনায়। পৰীক্ষা: ঢাল -1 আৰু y-অন্তৰ্ছেদ 7 থকা ৰেখা "
 "y = -x + 7।")

R[30] = (
 "Parallel lines share the slope, so the new line has m = 3. Putting (1, 2) into y = 3x + c gives 2 = 3 + c, so c = -1 "
 "and the line is y = 3x - 1. y = 3x + 4 is the original line itself, y = -3x - 1 reverses the slope, and y = 3x - 2 "
 "uses a wrong intercept. Check: the line parallel to y = 3x + 4 through (1, 2) is y = 3x - 1.",
 "সমান্তৰাল ৰেখাৰ ঢাল একেই, গতিকে নতুন ৰেখাৰ m = 3। y = 3x + c ত (1, 2) বহুৱালে 2 = 3 + c, গতিকে c = -1 আৰু ৰেখা "
 "y = 3x - 1। y = 3x + 4 নিজেই মূল ৰেখা, y = -3x - 1 এ ঢালৰ চিহ্ন ওলোটায়, আৰু y = 3x - 2 এ ভুল অন্তৰ্ছেদ লয়। "
 "পৰীক্ষা: (1, 2) ৰ মাজেৰে যোৱা y = 3x + 4 ৰ সমান্তৰাল ৰেখা y = 3x - 1।")

R[31] = (
 "A parallel line keeps the slope 2, and substituting (3, 5) into y = 2x + c gives 5 = 6 + c, so c = -1: the line is "
 "y = 2x - 1. y = 2x + 4 is the given line, y = -2x - 1 flips the slope, and y = 2x - 2 uses the wrong intercept. "
 "Check: the line parallel to y = 2x + 4 through (3, 5) is y = 2x - 1.",
 "সমান্তৰাল ৰেখাৰ ঢাল 2 থাকেই, আৰু y = 2x + c ত (3, 5) বহুৱালে 5 = 6 + c, গতিকে c = -1: ৰেখা y = 2x - 1। "
 "y = 2x + 4 দিয়া ৰেখা, y = -2x - 1 এ ঢাল ওলোটায়, আৰু y = 2x - 2 এ ভুল অন্তৰ্ছেদ লয়। পৰীক্ষা: (3, 5) ৰ মাজেৰে "
 "যোৱা y = 2x + 4 ৰ সমান্তৰাল ৰেখা y = 2x - 1।")

T[22] = ("ইয়াৰ পৰা দেখা যায় ৰেখাডাল ওপৰলৈ যোৱাৰ লগে লগে সমান হাৰত উঠিছে, গতিকে ঢাল ধনাত্মক।")
