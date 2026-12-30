"""Batch 1298, advanced mathematics: the working and a wrong-choice note for each row."""

ROWS = {}

ROWS[0] = ('Squaring x + 1/x = 3 gives x² + 2 + 1/x² = 9, so x² + 1/x² = 9 − 2 = 7.',
 'x + 1/x = 3 ক বৰ্গ কৰিলে x² + 2 + 1/x² = 9, সেয়ে x² + 1/x² = 9 − 2 = 7।',
 '11 would come from adding 2 instead of subtracting it, 5 from subtracting 4, and 9 is the square of 3 with nothing removed.',
 '11 ত 2 যোগ কৰা হয়, 5 ত 4 বিয়োগ কৰা হয় আৰু 9 হৈছে 3 ৰ বৰ্গ।')
ROWS[1] = ('x² − 5x + 6 factors as (x − 2)(x − 3), so the roots are 2 and 3.',
 'x² − 5x + 6 = (x − 2)(x − 3), সেয়ে মূল দুটা 2 আৰু 3।',
 '5 and 1 multiply to 5, −2 and −3 sum to −5, and 1 and 6 multiply to 6 but sum to 7, so none of them fits.',
 '5 আৰু 1 ৰ গুণফল 5, −2 আৰু −3 ৰ যোগফল −5, 1 আৰু 6 ৰ যোগফল 7।')
ROWS[2] = ('When a + b + c = 0 the identity a³ + b³ + c³ = 3abc holds, because c = −(a + b) makes the sum of cubes collapse to that product.',
 'a + b + c = 0 হলে a³ + b³ + c³ = 3abc হয়, কাৰণ c = −(a + b) ৰ পৰা ঘনফলৰ যোগফল 3abc হয়।',
 '0 would need each cube to cancel, abc is too small by a factor of three and 2abc comes from a different identity.',
 '0 ৰ বাবে প্ৰতিটো ঘন বাতিল হব লাগিব, abc তিনি গুণে সৰু আৰু 2abc আন এটা অভেদৰ পৰা আহে।')
ROWS[3] = ('Roots 2 and 5 give sum 7 and product 10, so the equation is x² − 7x + 10 = 0.',
 'মূল 2 আৰু 5 ৰ যোগফল 7 আৰু গুণফল 10, সেয়ে সমীকৰণ x² − 7x + 10 = 0।',
 'x² − 10x + 7 = 0 has sum 10 and product 7, the plus sign in x² + 7x + 10 gives negative roots, and x² − 7x − 10 gives product −10.',
 'x² − 10x + 7 ৰ যোগফল 10, x² + 7x + 10 ৰ মূল ঋণাত্মক আৰু x² − 7x − 10 ৰ গুণফল −10।')
ROWS[4] = ('Adding the two equations gives 5x + 5y = 25, so x + y = 5.',
 'দুয়োটা সমীকৰণ যোগ কৰিলে 5x + 5y = 25, সেয়ে x + y = 5।',
 '4 would come from halving the sum wrongly, 6 from adding an extra unit and 7 from ignoring the factor of five.',
 '4 ভুলে আধা কৰি, 6 এটা বেছি যোগ কৰি আৰু 7 পাঁচৰ গুণক এৰি পোৱা হয়।')
ROWS[5] = ('Expanding both squares gives a² + 2ab + b² − a² + 2ab − b² = 4ab.',
 'দুয়োটা বৰ্গ বিস্তাৰ কৰিলে a² + 2ab + b² − a² + 2ab − b² = 4ab।',
 'a² − b² is a different identity, 0 would need the cross terms to cancel and 2ab keeps only half of them.',
 'a² − b² আন এটা অভেদ, 0 ৰ বাবে ছেদ পদ বাতিল হব লাগিব আৰু 2ab ত আধাহে থাকে।')
ROWS[6] = ('For x² − 7x + 12 = 0 the sum of the roots is −(−7)/1 = 7.',
 'x² − 7x + 12 = 0 ৰ মূলৰ যোগফল −(−7)/1 = 7।',
 '12 is the product of the roots, 5 is neither sum nor product and −7 forgets that the formula carries a minus sign.',
 '12 মূলৰ গুণফল, 5 কোনোও নহয় আৰু −7 ত চিহ্নৰ নিয়ম পাহৰা হয়।')
ROWS[7] = ('By the remainder theorem the remainder is p(1) = 1 − 2 + 3 − 4 = −2.',
 'ভাগশেষ উপপাদ্যৰে ভাগশেষ p(1) = 1 − 2 + 3 − 4 = −2।',
 '2 is the same sum with the wrong sign, 0 would mean x − 1 divides exactly and −1 comes from dropping the constant term.',
 '2 একেই যোগফল ভুল চিহ্নেৰে, 0 মানে x − 1 সম্পূৰ্ণৰূপে হৰণ কৰে আৰু −1 ত ধ্ৰুৱক পদ এৰা যায়।')
ROWS[8] = ('For x = 2 + √3 the reciprocal is 2 − √3, so x + 1/x = 4.',
 'x = 2 + √3 ৰ বাবে প্ৰতিলোম 2 − √3, সেয়ে x + 1/x = 4।',
 '√3 and 2√3 confuse the surd part with the whole sum, and 2 ignores the reciprocal term.',
 '√3 আৰু 2√3 য়ে কৰণী অংশক গোটেই যোগফল বুলি ধৰে আৰু 2 এ প্ৰতিলোম পদ এৰে।')
ROWS[9] = ('The degree is the highest power of x in the polynomial, which here is 3.',
 'বহুপদত x ৰ আটাইতকৈ ওখ ঘাতেই মাত্ৰা, যি ইয়াত 3।',
 '1 and 2 are lower powers that also appear, and 5 is the coefficient of the leading term rather than its degree.',
 '1 আৰু 2 তলৰ ঘাত, আৰু 5 হৈছে আগৰ পদৰ সহগ।')
ROWS[10] = ('The discriminant is b² − 4ac = 16 − 16 = 0, so the two roots are equal.',
 'নিৰ্ণায়ক b² − 4ac = 16 − 16 = 0, সেয়ে দুয়োটা মূল সমান।',
 '4 is b alone, 16 is b² without subtracting 4ac and 2 is the coefficient of x with no working at all.',
 '4 কেৱল b, 16 ত 4ac বাদ নাই আৰু 2 কেৱল x ৰ সহগ।')
ROWS[11] = ('Putting x = 2 into x² − 8x + k = 0 gives 4 − 16 + k = 0, so k = 12.',
 'x = 2 ৰাখিলে x² − 8x + k = 0 ৰ পৰা 4 − 16 + k = 0, সেয়ে k = 12।',
 '8 is the coefficient of x, 10 comes from adding instead of subtracting and 16 keeps the sign of −16 with no repair.',
 '8 হৈছে x ৰ সহগ, 10 বিয়োগৰ সলনি যোগ কৰি আৰু 16 ত −16 ৰ চিহ্ন শুধৰোৱা নাই।')
ROWS[12] = ('32 is 2 to the power 5, so 2ˣ = 32 gives x = 5.',
 '32 হৈছে 2 ৰ পঞ্চম ঘাত, সেয়ে 2ˣ = 32 ৰ পৰা x = 5।',
 '6 gives 64, 4 gives 16 and 8 gives 256, so none of them reaches 32.',
 '6 ৰ পৰা 64, 4 ৰ পৰা 16 আৰু 8 ৰ পৰা 256 হয়।')
ROWS[13] = ('x² + y² = (x + y)² − 2xy = 100 − 42 = 58.',
 'x² + y² = (x + y)² − 2xy = 100 − 42 = 58।',
 '42 is just 2xy, 100 forgets to subtract the cross term and 79 comes from subtracting 21 instead of 42.',
 '42 কেৱল 2xy, 100 ত ছেদ পদ বাদ দিয়া নাই আৰু 79 ত 42 ৰ সলনি 21 বাদ পৰে।')
ROWS[14] = ('x² − 9 is a difference of squares, a² − b² = (a − b)(a + b), so it is (x − 3)(x + 3).',
 'x² − 9 বৰ্গৰ অন্তৰ, a² − b² = (a − b)(a + b), সেয়ে (x − 3)(x + 3)।',
 '(x − 3)² gives x² − 6x + 9, and the other two products give x² − 8x − 9 and x² + 8x − 9.',
 '(x − 3)² ৰ পৰা x² − 6x + 9, আন দুটাৰ পৰা x² − 8x − 9 আৰু x² + 8x − 9 হয়।')
ROWS[15] = ('(a + b)³ = a³ + 3a²b + 3ab² + b³, which is written compactly as a³ + b³ + 3ab(a + b).',
 '(a + b)³ = a³ + 3a²b + 3ab² + b³, যাক চমুকৈ a³ + b³ + 3ab(a + b) লিখা হয়।',
 'The minus version belongs to (a − b)³, and the last two drop the 3ab(a + b) term altogether.',
 'ঋণাত্মক ৰূপ (a − b)³ ৰ, আৰু শেষৰ দুটাত 3ab(a + b) পদ নাই।')
ROWS[16] = ('The product of the roots of x² − 6x + k = 0 is k/1, so k = 8.',
 'x² − 6x + k = 0 ৰ মূলৰ গুণফল k/1, সেয়ে k = 8।',
 '14 comes from mixing sum and product, −8 takes the wrong sign and 6 is the sum of the roots rather than their product.',
 '14 যোগ আৰু গুণফল মিলাই, −8 ত চিহ্ন ভুল আৰু 6 মূলৰ যোগফল।')
ROWS[17] = ('A linear equation in two variables has degree one, so every solution lies on a straight line.',
 'দুই চলকৰ ৰৈখিক সমীকৰণৰ মাত্ৰা এক, সেয়ে প্ৰতিটো সমাধান এডাল সৰল ৰেখাত পৰে।',
 'A circle needs a squared term, a point is one solution rather than the whole set and a parabola needs a square.',
 'বৃত্তৰ বাবে বৰ্গ পদ লাগে, বিন্দু এটা সমাধান আৰু পৰৱলাৰ বাবে বৰ্গ লাগে।')
ROWS[18] = ('x³ − y³ = (x − y)³ + 3xy(x − y) = 27 + 3 × 10 × 3 = 117.',
 'x³ − y³ = (x − y)³ + 3xy(x − y) = 27 + 3 × 10 × 3 = 117।',
 '27 is only (x − y)³, 63 comes from 3xy alone with no cube, and 90 is 3xy(x − y) with the cube left out.',
 '27 কেৱল (x − y)³, 63 ত ঘন নাই আৰু 90 ত ঘন বাদ পৰে।')
ROWS[19] = ('The zero is the x that makes 2x − 8 = 0, that is x = 4.',
 'শূন্য হৈছে 2x − 8 = 0 কৰা x, অৰ্থাৎ x = 4।',
 '−4 flips the sign, 2 is the coefficient and 8 is the constant term before dividing by two.',
 '−4 ত চিহ্ন ওলোটা, 2 সহগ আৰু 8 হৈছে দুইৰে হৰণ কৰাৰ আগৰ ধ্ৰুৱক।')
ROWS[20] = ('With a = 3 and b = 4, (3a + 2b) : (4a + 3b) = (9 + 8) : (12 + 12) = 17 : 24.',
 'a = 3 আৰু b = 4 ধৰিলে (3a + 2b) : (4a + 3b) = (9 + 8) : (12 + 12) = 17 : 24।',
 '5 : 7 and 8 : 9 come from adding the ratio terms wrongly, and 3 : 4 is the ratio we started with, not the new one.',
 '5 : 7 আৰু 8 : 9 ভুল যোগেৰে আৰু 3 : 4 আৰম্ভণিৰ অনুপাত।')
ROWS[21] = ('The discriminant is 16 − 20 = −4, which is negative, so the roots are not real.',
 'নিৰ্ণায়ক 16 − 20 = −4, যি ঋণাত্মক, সেয়ে মূল বাস্তৱ নহয়।',
 'Rational and equal needs a zero discriminant, real and unequal needs a positive one, and real and equal also needs zero.',
 'পৰিমেয় আৰু সমানৰ বাবে শূন্য নিৰ্ণায়ক লাগে, বাস্তৱ আৰু অসমানৰ বাবে ধনাত্মক।')
ROWS[22] = ('81 is 3 to the power 4, so 3ˣ⁺¹ = 3⁴ gives x + 1 = 4 and x = 3.',
 '81 হৈছে 3 ৰ চতুৰ্থ ঘাত, সেয়ে 3ˣ⁺¹ = 3⁴ ৰ পৰা x + 1 = 4 আৰু x = 3।',
 '4 forgets to subtract the one from the exponent, 2 gives 27 and 5 gives 729.',
 '4 এ ঘাতৰ পৰা 1 বাদ নিদিয়ে, 2 ৰ পৰা 27 আৰু 5 ৰ পৰা 729 হয়।')
ROWS[23] = ('(x + 4)(x − 4) is a difference of squares, so it is x² − 16.',
 '(x + 4)(x − 4) বৰ্গৰ অন্তৰ, সেয়ে x² − 16।',
 'x² − 8x + 16 is (x − 4)², x² + 16 adds the squares instead of subtracting them and x² − 8 loses the square of 4.',
 'x² − 8x + 16 হৈছে (x − 4)², x² + 16 ত যোগ হয় আৰু x² − 8 ত 4 ৰ বৰ্গ নাই।')
ROWS[24] = ('With sum 5 and product 6 the equation is x² − 5x + 6 = 0, since x² − (sum)x + product = 0.',
 'যোগফল 5 আৰু গুণফল 6 হলে সমীকৰণ x² − 5x + 6 = 0, কাৰণ x² − (যোগফল)x + গুণফল = 0।',
 'x² + 5x + 6 has sum −5, x² − 5x − 6 has product −6 and x² + 6x + 5 has sum −6 and product 5.',
 'x² + 5x + 6 ৰ যোগফল −5, x² − 5x − 6 ৰ গুণফল −6 আৰু x² + 6x + 5 ৰ যোগফল −6।')
ROWS[25] = ('The distance is √(3² + 4²) = √25 = 5.',
 'দূৰত্ব √(3² + 4²) = √25 = 5।',
 '1 is the difference of the coordinates, 25 forgets the square root and 7 adds the coordinates instead of squaring them.',
 '1 সমানকৰণৰ পাৰ্থক্য, 25 ত বৰ্গমূল নাই আৰু 7 ত বৰ্গ নকৰি যোগ কৰা হয়।')
ROWS[26] = ('The slope is (6 − 2)/(3 − 1) = 4/2 = 2.',
 'ঢাল (6 − 2)/(3 − 1) = 4/2 = 2।',
 '1/2 inverts the fraction, 4 is the rise before dividing and −2 flips the sign.',
 '1/2 ত ভগ্নাংশ ওলোটা, 4 হৈছে হৰণৰ আগৰ উত্থান আৰু −2 ত চিহ্ন ওলোটা।')
ROWS[27] = ('The midpoint is the average of the coordinates, ((2 + 6)/2, (4 + 8)/2) = (4, 6).',
 'মধ্যবিন্দু হৈছে স্থানাংকৰ গড়, ((2 + 6)/2, (4 + 8)/2) = (4, 6)।',
 '(2, 2) and (3, 3) come from subtracting the coordinates, and (8, 12) is the sum with no halving.',
 '(2, 2) আৰু (3, 3) বিয়োগেৰে আৰু (8, 12) ত আধা কৰা নাই।')
ROWS[28] = ('Every point on the x-axis has y = 0, so its equation is y = 0.',
 'x-অক্ষৰ প্ৰতিটো বিন্দুত y = 0, সেয়ে সমীকৰণ y = 0।',
 'y = 1 is a parallel line above the axis, x = 0 is the y-axis and x = y is a sloping line through the origin.',
 'y = 1 অক্ষৰ ওপৰৰ সমান্তৰাল ৰেখা, x = 0 হৈছে y-অক্ষ আৰু x = y হৈছে ঢাল থকা ৰেখা।')
ROWS[29] = ('The distance from the origin is √(3² + 4²) = 5.',
 'মূলবিন্দুৰ পৰা দূৰত্ব √(3² + 4²) = 5।',
 '7 adds the coordinates, 1 takes their difference and 12 multiplies them.',
 '7 ত যোগ, 1 ত পাৰ্থক্য আৰু 12 ত গুণ কৰা হয়।')
ROWS[30] = ('In y = mx + c the number multiplying x is the slope, so here it is 2.',
 'y = mx + c ত x ৰ গুণকেই ঢাল, সেয়ে ইয়াত 2।',
 '3 is the intercept on the y-axis, 1/2 inverts the slope and −2 flips its sign.',
 '3 হৈছে y-অক্ষৰ ছেদ, 1/2 ত ঢাল ওলোটা আৰু −2 ত চিহ্ন ওলোটা।')
ROWS[31] = ('log₁₀ 100 asks for the power of ten that gives 100, and 10² = 100, so the answer is 2.',
 'log₁₀ 100 য়ে 100 দিব পৰা দহৰ ঘাত বিচাৰে, 10² = 100, সেয়ে উত্তৰ 2।',
 '100 is the number itself, 1 would be the log of 10 and 10 is the base rather than the exponent.',
 '100 হৈছে সংখ্যাটো, 1 হৈছে 10 ৰ লগ আৰু 10 হৈছে ভিত্তি।')
ROWS[32] = ('log₂ 8 asks for the power of two that gives 8, and 2³ = 8, so the answer is 3.',
 'log₂ 8 য়ে 8 দিব পৰা দুইৰ ঘাত বিচাৰে, 2³ = 8, সেয়ে উত্তৰ 3।',
 '8 is the number itself, 2 is the base and 4 would be the log of 16.',
 '8 সংখ্যাটো, 2 ভিত্তি আৰু 4 হৈছে 16 ৰ লগ।')
ROWS[33] = ('The derivative of xⁿ is nxⁿ⁻¹, so for x² it is 2x.',
 'xⁿ ৰ অৱকলজ nxⁿ⁻¹, সেয়ে x² ৰ বাবে 2x।',
 '2 drops the x, x² is the function itself and x comes from reducing the power twice.',
 '2 ত x নাই, x² নিজেই ফলন আৰু x ত ঘাত দুবাৰ কমোৱা হয়।')
ROWS[34] = ('The derivative of sin x is cos x, a standard result.',
 'sin x ৰ অৱকলজ cos x, এয়া প্ৰামাণিক ফল।',
 'sin x is the function itself, −sin x is the derivative of cos x and −cos x is the derivative of −sin x.',
 'sin x নিজেই ফলন, −sin x হৈছে cos x ৰ অৱকলজ আৰু −cos x হৈছে −sin x ৰ অৱকলজ।')
ROWS[35] = ('The integral of x is x²/2 + C, since the derivative of x²/2 is x.',
 'x ৰ সমাকলন x²/2 + C, কাৰণ x²/2 ৰ অৱকলজ x।',
 'x² + C differentiates to 2x, 2x + C to 2 and x + C to 1, so none of them gives x.',
 'x² + C ৰ অৱকলজ 2x, 2x + C ৰ 2 আৰু x + C ৰ 1 হয়।')
ROWS[36] = ('The integral of dx, that is of 1, is x + C.',
 'dx ৰ সমাকলন, অৰ্থাৎ 1 ৰ, হৈছে x + C।',
 'x² + C differentiates to 2x, 1 + C to 0 and C to 0, so none of them gives 1.',
 'x² + C ৰ অৱকলজ 2x, 1 + C আৰু C ৰ 0 হয়।')
ROWS[37] = ('(x² − 1)/(x − 1) = x + 1 for x ≠ 1, so the limit as x tends to 1 is 2.',
 '(x² − 1)/(x − 1) = x + 1 (x ≠ 1), সেয়ে x 1 লৈ গলে সীমা 2।',
 '1 ignores the cancelled factor, 0 would need the numerator to vanish and the limit does exist because the factor cancels.',
 '1 ত বাতিল হোৱা উৎপাদক এৰা যায়, 0 ৰ বাবে লৱ শূন্য হব লাগিব আৰু উৎপাদক বাতিল হোৱাৰ বাবে সীমা আছে।')
ROWS[38] = ('The exponential eˣ is its own derivative, so the answer is eˣ.',
 'ঘাতাংক eˣ নিজেই নিজৰ অৱকলজ, সেয়ে উত্তৰ eˣ।',
 'x eˣ comes from the product rule, eˣ/x from dividing by x and 1 would be the derivative of x.',
 'x eˣ গুণন নিয়মৰ পৰা, eˣ/x x ৰে হৰণ কৰি আৰু 1 হৈছে x ৰ অৱকলজ।')
ROWS[39] = ('The product rule of logarithms says log a + log b = log(ab).',
 'লগাৰিদমৰ গুণন নিয়মে কয় log a + log b = log(ab)।',
 'log a × log b is not a valid step, log(a/b) is the difference and log(a + b) is not a logarithm rule at all.',
 'log a × log b বৈধ নহয়, log(a/b) অন্তৰৰ নিয়ম আৰু log(a + b) কোনোও নিয়ম নহয়।')
ROWS[40] = ('Any positive number to the power zero is 1, so log 1 = 0 in every base.',
 'শূন্য ঘাতত যিকোনো ধনাত্মক সংখ্যা 1, সেয়ে প্ৰতিটো ভিত্তিত log 1 = 0।',
 '∞ is wrong because 1 is a fixed value, 1 would need the argument to equal the base and −1 is the log of the reciprocal of the base.',
 '∞ ভুল কাৰণ 1 নিৰ্দিষ্ট, 1 ৰ বাবে লৱ ভিত্তিৰ সমান হব লাগিব আৰু −1 হৈছে প্ৰতিলোমৰ লগ।')
ROWS[41] = ('A constant does not change, so its rate of change, the derivative, is 0.',
 'ধ্ৰুৱক নসলনি, সেয়ে তাৰ পৰিৱৰ্তনৰ হাৰ, অৰ্থাৎ অৱকলজ 0।',
 'Undefined is wrong because the derivative exists, 1 would be the derivative of x and the constant itself is the value, not its rate.',
 'অসংজ্ঞায়িত ভুল কাৰণ অৱকলজ আছে, 1 হৈছে x ৰ অৱকলজ আৰু ধ্ৰুৱক নিজেই মান।')
ROWS[42] = ('∫₁² x dx = [x²/2] from 1 to 2 = 2 − 1/2 = 3/2.',
 '∫₁² x dx = [x²/2] 1 ৰ পৰা 2 লৈ = 2 − 1/2 = 3/2।',
 '1/2 is the value at the lower limit alone, 2 is the value at the upper limit alone and 3 adds the two limits without halving.',
 '1/2 তলৰ সীমাৰ মান, 2 ওপৰৰ সীমাৰ মান আৰু 3 ত আধা কৰা নাই।')
ROWS[43] = ('Rewriting 2x + 3y = 6 as y = (6 − 2x)/3 gives the slope −2/3.',
 '2x + 3y = 6 ক y = (6 − 2x)/3 লিখিলে ঢাল −2/3 পোৱা যায়।',
 '2/3 loses the minus sign, −3/2 inverts the fraction and 3/2 does both mistakes at once.',
 '2/3 ত ঋণ চিহ্ন নাই, −3/2 ত ভগ্নাংশ ওলোটা আৰু 3/2 ত দুয়োটা ভুল।')
ROWS[44] = ('The area is half the product of the legs, 1/2 × 4 × 3 = 6, since the axes are perpendicular.',
 'কালি দুই ভুজৰ গুণফলৰ আধা, 1/2 × 4 × 3 = 6, কাৰণ অক্ষ দুটা লম্ব।',
 '7 adds the legs, 12 forgets the half and 3 is one leg alone.',
 '7 ত যোগ, 12 ত আধা নাই আৰু 3 এটা ভুজ।')
ROWS[45] = ('The derivative of ln x is 1/x, the standard result for the natural logarithm.',
 'ln x ৰ অৱকলজ 1/x, প্ৰাকৃতিক লগাৰিদমৰ প্ৰামাণিক ফল।',
 'ln x is the function itself, x would be the integral of x and 1 is the derivative of x, not of ln x.',
 'ln x নিজেই ফলন, x হৈছে x ৰ সমাকলন আৰু 1 হৈছে x ৰ অৱকলজ।')
ROWS[46] = ('a⁰ = 1 for every allowed base, so logₐ 1 = 0.',
 'প্ৰতিটো অনুমোদিত ভিত্তিৰ বাবে a⁰ = 1, সেয়ে logₐ 1 = 0।',
 'a is the base itself, ∞ would need the argument to grow without bound and 1 would need the argument to equal the base.',
 'a ভিত্তি নিজেই, ∞ ৰ বাবে লৱ অসীমলৈ বাঢ়িব লাগিব আৰু 1 ৰ বাবে লৱ ভিত্তিৰ সমান হব লাগিব।')
ROWS[47] = ('Slope-intercept form y = mx + c with m = 2 and c = 3 gives y = 2x + 3.',
 'ঢাল-ছেদ ৰূপ y = mx + c ত m = 2 আৰু c = 3 ৰাখিলে y = 2x + 3।',
 'y = −2x + 3 flips the slope, y = 2x − 3 flips the intercept and y = 3x + 2 swaps the two numbers.',
 'y = −2x + 3 ত ঢাল ওলোটা, y = 2x − 3 ত ছেদ ওলোটা আৰু y = 3x + 2 ত সংখ্যা সলনি।')
ROWS[48] = ('The integral of cos x is sin x + C, because the derivative of sin x is cos x.',
 'cos x ৰ সমাকলন sin x + C, কাৰণ sin x ৰ অৱকলজ cos x।',
 '−sin x + C differentiates to −cos x, −cos x + C to sin x and cos x + C to −sin x.',
 '−sin x + C ৰ অৱকলজ −cos x, −cos x + C ৰ sin x আৰু cos x + C ৰ −sin x হয়।')
ROWS[49] = ('As x grows without bound 1/x shrinks towards 0, so the limit is 0.',
 'x অসীমলৈ বাঢ়িলে 1/x 0 লৈ কমি যায়, সেয়ে সীমা 0।',
 'Undefined is wrong because the limit exists, 1 would be the limit of a constant and ∞ is the limit of x itself.',
 'অসংজ্ঞায়িত ভুল কাৰণ সীমা আছে, 1 ধ্ৰুৱকৰ সীমা আৰু ∞ হৈছে x ৰ সীমা।')
ROWS[50] = ('The three interior angles of a plane triangle add to 180°, a basic result of Euclidean geometry.',
 'সমতল ত্ৰিভুজৰ তিনি অন্তঃকোণৰ যোগফল 180°, ইউক্লিডীয় জ্যামিতিৰ মূল ফল।',
 '270° belongs to no triangle, 90° is one right angle and 360° is the full turn around a point.',
 '270° কোনো ত্ৰিভুজৰ নহয়, 90° এটা সমকোণ আৰু 360° এটা পূৰ্ণ পাক।')
ROWS[51] = ('The side opposite the right angle is the hypotenuse, the longest side of a right triangle.',
 'সমকোণৰ বিপৰীত ভুজেই কৰ্ণ, সমকোণী ত্ৰিভুজৰ আটাইতকৈ দীঘল ভুজ।',
 'A median joins a vertex to the midpoint, the base is a side we choose and an altitude is a perpendicular dropped to a side.',
 'মধ্যমাই শীৰ্ষবিন্দুক মধ্যবিন্দুলৈ জোৰে, ভূমি বাছি লোৱা ভুজ আৰু উচ্চতা লম্ব।')
ROWS[52] = ('3² + 4² = 9 + 16 = 25 = 5², so the triangle is right-angled, the converse of Pythagoras.',
 '3² + 4² = 9 + 16 = 25 = 5², সেয়ে ত্ৰিভুজ সমকোণী, পাইথাগোৰাছৰ বিপৰীত উপপাদ্য।',
 'An obtuse triangle would need the square of the longest side to exceed the sum, and the sides are all different, so it is neither equilateral nor isosceles.',
 'স্থূলকোণী ত্ৰিভুজত আটাইতকৈ দীঘল বাহুৰ বৰ্গ বেছি হব লাগিব, আৰু বাহুবোৰ বেলেগ বেলেগ।')
ROWS[53] = ('A regular hexagon has six equal sides, as the name hex means six.',
 'সুষম ষড়ভুজৰ ছটা সমান বাহু, কাৰণ hex ৰ অৰ্থ ছয়।',
 '8 belongs to an octagon, 5 to a pentagon and 4 to a square.',
 '8 অষ্টভুজৰ, 5 পঞ্চভুজৰ আৰু 4 বৰ্গৰ।')
ROWS[54] = ('Each interior angle of a regular n-gon is (n − 2)180/n, which for n = 6 gives 4 × 180/6 = 120°.',
 'সুষম n-ভুজৰ প্ৰতিটো অন্তঃকোণ (n − 2)180/n, n = 6 হলে 4 × 180/6 = 120°।',
 '150° is the angle of a regular dodecagon, 108° is the pentagon angle and 135° is the octagon angle.',
 '150° দ্বাদশভুজৰ, 108° পঞ্চভুজৰ আৰু 135° অষ্টভুজৰ।')
ROWS[55] = ('The angle in a semicircle is a right angle, 90°, by the theorem on the angle subtended by a diameter.',
 'অৰ্ধবৃত্তত থকা কোণ সমকোণ, 90°, ব্যাসে ধৰা কোণৰ উপপাদ্যৰে।',
 '180° is the straight angle of the diameter itself, 60° belongs to an equilateral triangle and 45° is half a right angle.',
 '180° ব্যাসৰ সৰল কোণ, 60° সমবাহু ত্ৰিভুজৰ আৰু 45° সমকোণৰ আধা।')
ROWS[56] = ('Complementary angles are the pair whose sum is 90°.',
 'পৰিপূৰক কোণৰ যোৰৰ যোগফল 90°।',
 '360° is a full turn, 270° is three right angles and 180° is the sum of supplementary angles, not complementary ones.',
 '360° পূৰ্ণ পাক, 270° তিনি সমকোণ আৰু 180° পৰিপূৰক (supplementary) কোণৰ যোগফল।')
ROWS[57] = ('The third angle is 180° − 50° − 70° = 60°.',
 'তৃতীয় কোণ 180° − 50° − 70° = 60°।',
 '80° leaves out ten degrees, 70° repeats a given angle and 40° subtracts the wrong sum.',
 '80° ত দহ ডিগ্ৰী বাদ পৰে, 70° দিয়া কোণৰ পুনৰাবৃত্তি আৰু 40° ত ভুল যোগফল বাদ পৰে।')
ROWS[58] = ('The diagonals of a rhombus bisect each other at right angles, which is what separates it from a general parallelogram.',
 'ৰম্বাছৰ কৰ্ণবোৰে পৰস্পৰক সমকোণত দ্বিখণ্ডিত কৰে, যি ইয়াক সাধাৰণ সামান্তৰিকৰ পৰা পৃথক কৰে।',
 'Parallel diagonals are impossible in any quadrilateral, unequal diagonals that do not bisect belong to a general quadrilateral and equal diagonals belong to a rectangle.',
 'সমান্তৰাল কৰ্ণ কোনো চতুৰ্ভুজত সম্ভৱ নহয়, অসমান আৰু নিদ্বিখণ্ডিত কৰ্ণ সাধাৰণ চতুৰ্ভুজৰ আৰু সমান কৰ্ণ আয়তৰ।')
ROWS[59] = ('A radius can be drawn to any point of the circle, and the circle has infinitely many points, so the number of radii is infinite.',
 'বৃত্তৰ যিকোনো বিন্দুলৈ ব্যাসাৰ্ধ আঁকিব পাৰি আৰু বৃত্তত অসীম বিন্দু আছে, সেয়ে ব্যাসাৰ্ধৰ সংখ্যা অসীম।',
 '100 is a finite count, 2 would be the two radii along one diameter and 1 is a single radius.',
 '100 সীমিত গণনা, 2 এটা ব্যাসৰ দুটা ব্যাসাৰ্ধ আৰু 1 এটা ব্যাসাৰ্ধ।')
ROWS[60] = ('A tangent touches the circle at exactly one point and is perpendicular to the radius drawn to that point of contact.',
 'স্পৰ্শকে বৃত্তক এটা বিন্দুতেই স্পৰ্শ কৰে আৰু সেই স্পৰ্শবিন্দুলৈ টনা ব্যাসাৰ্ধৰ লগত লম্ব।',
 'The centre is inside the circle and no tangent passes through it, a diameter is a chord and a chord is a segment inside, none of which is the point of touching.',
 'কেন্দ্ৰ বৃত্তৰ ভিতৰত আৰু তাৰ মাজেৰে স্পৰ্শক নাযায়, ব্যাস এডাল জ্যা আৰু জ্যা ভিতৰৰ ৰেখাখণ্ড।')
ROWS[61] = ('Pythagoras holds only for right-angled triangles, since it relates the two legs and the hypotenuse.',
 'পাইথাগোৰাছ কেৱল সমকোণী ত্ৰিভুজত খাটে, কাৰণ ই দুই ভুজ আৰু কৰ্ণৰ সম্পৰ্ক দিয়ে।',
 'All triangles would need the square relation to hold generally, which it does not, and equilateral and isosceles triangles without a right angle break it.',
 'সকলো ত্ৰিভুজত বৰ্গ সম্পৰ্ক সাধাৰণতে নাখাটে, আৰু সমকোণ নোহোৱা সমবাহু আৰু সমদ্বিবাহু ত্ৰিভুজত ই ভাঙি যায়।')
ROWS[62] = ('The other side is √(13² − 5²) = √(169 − 25) = √144 = 12 cm.',
 'আন ভুজটো √(13² − 5²) = √(169 − 25) = √144 = 12 ছেমি।',
 '8 and 9 come from subtracting the sides instead of their squares, and 10 from guessing at half the hypotenuse.',
 '8 আৰু 9 ত বৰ্গৰ সলনি ভুজ বিয়োগ কৰা হয় আৰু 10 কৰ্ণৰ আধাৰ অনুমান।')
ROWS[63] = ('In a cyclic quadrilateral the opposite angles are supplementary, so their sum is 180°.',
 'চক্ৰীয় চতুৰ্ভুজত বিপৰীত কোণ পৰিপূৰক, সেয়ে যোগফল 180°।',
 '360° is the sum of all four angles, 270° is three right angles and 90° would make both opposite angles right angles, which is only a special case.',
 '360° চাৰিওটা কোণৰ যোগফল, 270° তিনি সমকোণ আৰু 90° কেৱল বিশেষ ক্ষেত্ৰ।')
ROWS[64] = ('The centroid divides each median in the ratio 2 : 1, the longer part towards the vertex.',
 'ভাৰকেন্দ্ৰই প্ৰতিটো মধ্যমাক 2 : 1 অনুপাতত ভাগ কৰে, দীঘল অংশ শীৰ্ষবিন্দুৰ ফালে।',
 '3 : 1 and 3 : 2 are not the median ratio, and 1 : 1 would put the centroid at the midpoint of the median.',
 '3 : 1 আৰু 3 : 2 মধ্যমাৰ অনুপাত নহয়, আৰু 1 : 1 হলে ভাৰকেন্দ্ৰ মধ্যমাৰ মধ্যবিন্দুত থাকিব।')
ROWS[65] = ('In similar triangles the corresponding sides are in the same proportion, and the angles are equal.',
 'সদৃশ ত্ৰিভুজত অনুক্ৰমিক বাহু একেই অনুপাতত থাকে আৰু কোণবোৰ সমান।',
 'Corresponding sides are equal only when the triangles are congruent, perpendicular sides need a right angle and parallel sides would mean the triangles do not meet.',
 'সদৃশ নহয় সৰ্বসম হলে বাহু সমান, লম্ব বাহুৰ বাবে সমকোণ লাগে আৰু সমান্তৰাল বাহু মানে ত্ৰিভুজ নিমিলে।')
ROWS[66] = ('The exterior angle of a triangle equals the sum of the two interior angles that are not adjacent to it.',
 'ত্ৰিভুজৰ বহিঃকোণ তাৰ লগত সংলগ্ন নোহোৱা দুই অন্তঃকোণৰ যোগফলৰ সমান।',
 'The adjacent interior angle is supplementary to it, half of the opposite angle has no such rule and all interior angles sum to 180° rather than to the exterior angle.',
 'সংলগ্ন অন্তঃকোণ ইয়াৰ পৰিপূৰক, বিপৰীত কোণৰ আধাৰ কোনো নিয়ম নাই আৰু সকলো অন্তঃকোণৰ যোগফল 180°।')
ROWS[67] = ('The diameter is the longest chord because it passes through the centre and so spans the greatest distance.',
 'ব্যাস আটাইতকৈ দীঘল জ্যা, কাৰণ ই কেন্দ্ৰৰ মাজেৰে যায় আৰু সেয়ে আটাইতকৈ বেছি দূৰত্ব আৱৰে।',
 'An arc is part of the circle rather than a chord, the radius is half the diameter and a tangent touches only one point.',
 'চাপ বৃত্তৰ অংশ, জ্যা নহয়, ব্যাসাৰ্ধ ব্যাসৰ আধা আৰু স্পৰ্শকে এটা বিন্দুহে স্পৰ্শ কৰে।')
ROWS[68] = ('When two circles touch internally the distance between their centres is the difference of their radii.',
 'দুটা বৃত্ত অন্তঃস্পৰ্শী হলে কেন্দ্ৰৰ মাজৰ দূৰত্ব সিহঁতৰ ব্যাসাৰ্ধৰ অন্তৰ।',
 'The sum of the radii belongs to external touching, zero would mean the centres coincide and the product of radii has no geometric meaning here.',
 'ব্যাসাৰ্ধৰ যোগফল বাহ্যিক স্পৰ্শৰ, শূন্য মানে কেন্দ্ৰ একে আৰু গুণফলৰ ইয়াত অৰ্থ নাই।')
ROWS[69] = ('Choosing 3 of 6 points on a circle gives C(6,3) = 20 triangles, since no three of them are collinear.',
 'বৃত্তৰ 6 বিন্দুৰ পৰা 3 টা বাছিলে C(6,3) = 20 ত্ৰিভুজ পোৱা যায়, কাৰণ তিনি বিন্দু একেৰেখীয় নহয়।',
 '15 is C(6,2), 12 is 6 × 2 and 10 is C(5,3) or C(5,2), none of which counts triples from six points.',
 '15 হৈছে C(6,2), 12 হৈছে 6 × 2 আৰু 10 হৈছে C(5,3)।')
ROWS[70] = ('The height of an equilateral triangle of side a is a√3/2, so for 6 cm it is 3√3 cm.',
 'বাহু a ৰ সমবাহু ত্ৰিভুজৰ উচ্চতা a√3/2, সেয়ে 6 ছেমিৰ বাবে 3√3 ছেমি।',
 '4√3 would need a side of 8 cm, 2√3 a side of 4 cm and 6√3 forgets the factor of one half.',
 '4√3 ৰ বাবে বাহু 8 ছেমি লাগে, 2√3 ৰ বাবে 4 ছেমি আৰু 6√3 ত আধাৰ গুণক নাই।')
ROWS[71] = ('The area of a parallelogram is base × height = 10 × 6 = 60 cm².',
 'সামান্তৰিকৰ কালি ভূমি × উচ্চতা = 10 × 6 = 60 বৰ্গ ছেমি।',
 '30 takes half of the product as if it were a triangle, 16 adds the two lengths and 32 comes from 4 × 8 style guessing.',
 '30 ত ত্ৰিভুজৰ দৰে আধা লোৱা হয়, 16 ত যোগ কৰা হয় আৰু 32 অনুমানৰ পৰা আহে।')
ROWS[72] = ('The area of a rhombus is half the product of its diagonals, 1/2 × 8 × 6 = 24 cm².',
 'ৰম্বাছৰ কালি কৰ্ণৰ গুণফলৰ আধা, 1/2 × 8 × 6 = 24 বৰ্গ ছেমি।',
 '48 forgets the half, 36 comes from squaring the average diagonal and 14 adds the diagonals.',
 '48 ত আধা নাই, 36 ত গড় কৰ্ণৰ বৰ্গ আৰু 14 ত কৰ্ণ যোগ কৰা হয়।')
ROWS[73] = ('Supplementary angles are the pair whose sum is 180°.',
 'পৰিপূৰক (supplementary) কোণৰ যোৰৰ যোগফল 180°।',
 '360° is a full turn, 45° is half a right angle and 90° is the sum of complementary angles.',
 '360° পূৰ্ণ পাক, 45° সমকোণৰ আধা আৰু 90° পৰিপূৰক (complementary) কোণৰ যোগফল।')
ROWS[74] = ('The three altitudes of a triangle meet at the orthocentre.',
 'ত্ৰিভুজৰ তিনি উচ্চতা অৰ্থকেন্দ্ৰত মিলে।',
 'The centroid is where the medians meet, the circumcentre where the perpendicular bisectors meet and the incentre where the angle bisectors meet.',
 'ভাৰকেন্দ্ৰত মধ্যমা, পৰিকেন্দ্ৰত লম্ব দ্বিখণ্ডক আৰু অন্তঃকেন্দ্ৰত কোণ দ্বিখণ্ডক মিলে।')
ROWS[75] = ('sin 90° = 1, the highest value the sine can take.',
 'sin 90° = 1, ছাইনৰ আটাইতকৈ ওখ মান।',
 '1/2 is sin 30°, 0 is sin 0° and √3/2 is sin 60°.',
 '1/2 হৈছে sin 30°, 0 হৈছে sin 0° আৰু √3/2 হৈছে sin 60°।')
ROWS[76] = ('cos 0° = 1, since the adjacent side equals the hypotenuse at zero angle.',
 'cos 0° = 1, কাৰণ শূন্য কোণত সংলগ্ন বাহু কৰ্ণৰ সমান।',
 '1/2 is cos 60°, 0 is cos 90° and √3/2 is cos 30°.',
 '1/2 হৈছে cos 60°, 0 হৈছে cos 90° আৰু √3/2 হৈছে cos 30°।')
ROWS[77] = ('tan 45° = 1, because at 45° the two legs of the right triangle are equal.',
 'tan 45° = 1, কাৰণ 45° ত সমকোণী ত্ৰিভুজৰ দুই ভুজ সমান।',
 '1/√3 is tan 30°, √3 is tan 60° and 0 is tan 0°.',
 '1/√3 হৈছে tan 30°, √3 হৈছে tan 60° আৰু 0 হৈছে tan 0°।')
ROWS[78] = ('sin²θ + cos²θ = 1 is the fundamental identity, coming from Pythagoras on the unit circle.',
 'sin²θ + cos²θ = 1 মূল অভেদ, একক বৃত্তত পাইথাগোৰাছৰ পৰা আহে।',
 '2 would exceed the maximum of either term, sin 2θ is a different quantity and 0 would make the sum vanish.',
 '2 দুয়োটা পদৰ সৰ্বোচ্চতকৈ বেছি, sin 2θ বেলেগ ৰাশি আৰু 0 হলে যোগফল শূন্য হব।')
ROWS[79] = ('sin 30° = 1/2, the standard value for the half angle of an equilateral triangle.',
 'sin 30° = 1/2, সমবাহু ত্ৰিভুজৰ আধা কোণৰ প্ৰামাণিক মান।',
 '1 is sin 90°, √3/2 is sin 60° and 0 is sin 0°.',
 '1 হৈছে sin 90°, √3/2 হৈছে sin 60° আৰু 0 হৈছে sin 0°।')
