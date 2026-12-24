"""Per-row facts for batch 916, the adre-grade-4 basic mensuration bank (49 rows).

Every row is a formula applied to the numbers in the stem, so the fact is the formula, the substitution and the result,
in both languages, with the unit words written out in Assamese (বৰ্গ চেমি, ঘন চেমি, চেমি, বৰ্গ মি, টকা).
"""

FACTS = {
    0: ('The area of a triangle is half the base times the height: ½ x 10 x 6 = 30 square centimetres. Doubling the '
        'answer, 60, would be the area of a rectangle on the same base and height, which is why 60 is the common '
        'distractor.',
        'ত্ৰিভুজৰ কালি = ½ x ভূমি x উচ্চতা = ½ x 10 x 6 = 30 বৰ্গ চেমি। উত্তৰ দুগুণ কৰিলে 60 পোৱা যায়, যি একেই '
        'ভূমি-উচ্চতাৰ আয়তৰ কালি।'),
    1: ('The area of a triangle is half the base times the height: ½ x 12 x 8 = 48 square centimetres. The product 12 '
        'x 8 = 96 is the rectangle on the same base, so 96 and its half 48 must not be confused.',
        'ত্ৰিভুজৰ কালি = ½ x ভূমি x উচ্চতা = ½ x 12 x 8 = 48 বৰ্গ চেমি। 12 x 8 = 96 একেই ভূমিৰ আয়তৰ কালি, গতিকে '
        '96 আৰু তাৰ আধা 48 মিলাই নল\'ব।'),
    2: ('The area of a triangle is half the base times the height: ½ x 15 x 10 = 75 square centimetres. The full '
        'product 150 is the rectangle, so a candidate who forgets the ½ doubles the answer.',
        'ত্ৰিভুজৰ কালি = ½ x ভূমি x উচ্চতা = ½ x 15 x 10 = 75 বৰ্গ চেমি। সম্পূৰ্ণ গুণফল 150 আয়তৰ কালি, গতিকে ½ '
        'পাহৰিলে উত্তৰ দুগুণ হয়।'),
    3: ('In a right triangle the two perpendicular sides are the base and the height, so the area is ½ x 6 x 8 = 24 '
        'square centimetres. The third side 10 is the hypotenuse and is not needed for the area.',
        'সমকোণী ত্ৰিভুজত লম্ব দুটা বাহুৱেই ভূমি আৰু উচ্চতা, গতিকে কালি = ½ x 6 x 8 = 24 বৰ্গ চেমি। তৃতীয় বাহু 10 '
        'কৰ্ণ, কালিৰ বাবে প্ৰয়োজন নাই।'),
    4: ('The area of a rectangle is length x breadth: 12 x 5 = 60 square centimetres. The perimeter would be 2(12 + 5) '
        '= 34 cm, which is a different quantity and a common trap.',
        'আয়তৰ কালি = দীঘ x প্ৰস্থ = 12 x 5 = 60 বৰ্গ চেমি। পৰিসীমা হ\'লে 2(12 + 5) = 34 চেমি হ\'লহেঁতেন, যি বেলেগ '
        'পৰিমাণ।'),
    5: ('The area of a rectangle is length x breadth: 15 x 8 = 120 square centimetres. Adding the sides instead, 15 + '
        '8 = 23, gives neither the area nor the perimeter, so the sum is never the answer.',
        'আয়তৰ কালি = দীঘ x প্ৰস্থ = 15 x 8 = 120 বৰ্গ চেমি। বাহু যোগ কৰিলে 15 + 8 = 23 পোৱা যায়, যি কালিও নহয় '
        'পৰিসীমাও নহয়।'),
    6: ('The area of a rectangle is length x breadth: 20 x 12 = 240 square centimetres. The perimeter is 2(20 + 12) = '
        '64 cm, so the two quantities must be kept apart.',
        'আয়তৰ কালি = দীঘ x প্ৰস্থ = 20 x 12 = 240 বৰ্গ চেমি। পৰিসীমা 2(20 + 12) = 64 চেমি, গতিকে দুয়ো পৰিমাণ '
        'আলাদা ৰাখিব লাগে।'),
    7: ('The area of a square is side x side: 9 x 9 = 81 square centimetres. The perimeter of the same square is 4 x 9 '
        '= 36 cm, which is a quarter of the area here only by coincidence.',
        'বৰ্গৰ কালি = বাহু x বাহু = 9 x 9 = 81 বৰ্গ চেমি। একেই বৰ্গৰ পৰিসীমা 4 x 9 = 36 চেমি।'),
    8: ('The area of a square is side x side: 14 x 14 = 196 square centimetres. Note that doubling the side, 28, is the '
        'perimeter and not the area, so the two must not be confused.',
        'বৰ্গৰ কালি = বাহু x বাহু = 14 x 14 = 196 বৰ্গ চেমি। বাহু দুগুণ কৰিলে 28 পোৱা যায়, যি পৰিসীমা, কালি নহয়।'),
    9: ('The perimeter of a rectangle is twice the sum of its length and breadth: 2 x (12 + 5) = 2 x 17 = 34 cm. The '
        'area of the same rectangle is 60 square centimetres, which is why 60 appears among the choices.',
        'আয়তৰ পৰিসীমা = 2 x (দীঘ + প্ৰস্থ) = 2 x (12 + 5) = 2 x 17 = 34 চেমি। একেই আয়তৰ কালি 60 বৰ্গ চেমি।'),
    10: ('The perimeter of a rectangle is twice the sum of its length and breadth: 2 x (18 + 7) = 2 x 25 = 50 cm. The '
         'area would be 18 x 7 = 126 square centimetres, a different figure altogether.',
         'আয়তৰ পৰিসীমা = 2 x (দীঘ + প্ৰস্থ) = 2 x (18 + 7) = 2 x 25 = 50 চেমি। কালি হ\'লে 18 x 7 = 126 বৰ্গ '
         'চেমি হ\'লহেঁতেন।'),
    11: ('The perimeter of a square is four times its side: 4 x 9 = 36 cm. The area of the same square is 81 square '
         'centimetres, so 81 is the trap for a candidate who multiplies instead of adding the sides.',
         'বৰ্গৰ পৰিসীমা = 4 x বাহু = 4 x 9 = 36 চেমি। একেই বৰ্গৰ কালি 81 বৰ্গ চেমি, গতিকে 81 সেই ফান্দ যিয়ে '
         'যোগ কৰাৰ সলনি পূৰণ কৰে।'),
    12: ('The perimeter of a square is four times its side: 4 x 16 = 64 cm. The area would be 16 x 16 = 256 square '
         'centimetres, four times the perimeter here, so the units tell the two apart.',
         'বৰ্গৰ পৰিসীমা = 4 x বাহু = 4 x 16 = 64 চেমি। কালি হ\'লে 16 x 16 = 256 বৰ্গ চেমি হ\'লহেঁতেন।'),
    13: ('The area of a circle is π r², and with π = 22/7 and r = 7 the r² cancels the denominator: 22/7 x 49 = 22 x 7 '
         '= 154 square centimetres. The circumference of the same circle is 44 cm, not 154.',
         'বৃত্তৰ কালি = π r², আৰু π = 22/7 আৰু r = 7 হ\'লে হৰ কটা যায়: 22/7 x 49 = 22 x 7 = 154 বৰ্গ চেমি।'),
    14: ('The circumference of a circle is 2πr: 2 x 22/7 x 7 = 2 x 22 = 44 cm. The area of the same circle is 154 '
         'square centimetres, so 154 is the trap for a candidate who uses πr².',
         'বৃত্তৰ পৰিধি = 2πr = 2 x 22/7 x 7 = 2 x 22 = 44 চেমি। একেই বৃত্তৰ কালি 154 বৰ্গ চেমি।'),
    15: ('The area of a circle is π r²: 22/7 x 14 x 14 = 22 x 2 x 14 = 616 square centimetres. The circumference would '
         'be 2 x 22/7 x 14 = 88 cm, so the two answers are far apart.',
         'বৃত্তৰ কালি = π r² = 22/7 x 14 x 14 = 22 x 2 x 14 = 616 বৰ্গ চেমি। পৰিধি হ\'লে 2 x 22/7 x 14 = 88 চেমি '
         'হ\'লহেঁতেন।'),
    16: ('The circumference is π times the diameter: 22/7 x 14 = 44 cm. Halving the diameter to get the radius and then '
         'using 2πr gives the same 44 cm, which confirms the answer.',
         'পৰিধি = π x ব্যাস = 22/7 x 14 = 44 চেমি। ব্যাসৰ আধাৰে ব্যাসাৰ্ধ উলিয়াই 2πr ব্যৱহাৰ কৰিলেও 44 চেমি পোৱা '
         'যায়।'),
    17: ('The area of a parallelogram is base x height: 12 x 7 = 84 square centimetres. Unlike a triangle there is no '
         '½, because a parallelogram is exactly the rectangle on the same base and height.',
         'সামান্তৰিকৰ কালি = ভূমি x উচ্চতা = 12 x 7 = 84 বৰ্গ চেমি। ত্ৰিভুজৰ দৰে ½ নাই, কাৰণ সামান্তৰিক একেই '
         'ভূমি-উচ্চতাৰ আয়তেই।'),
    18: ('The area of a parallelogram is base x height: 15 x 6 = 90 square centimetres. Using the slant side instead of '
         'the height would give a larger and wrong figure, so the height must be the perpendicular one.',
         'সামান্তৰিকৰ কালি = ভূমি x উচ্চতা = 15 x 6 = 90 বৰ্গ চেমি। হেলনীয়া বাহু ব্যৱহাৰ কৰিলে ভুল ডাঙৰ সংখ্যা '
         'পোৱা যায়, গতিকে লম্ব উচ্চতাহে ল\'ব লাগে।'),
    19: ('The area of a trapezium is half the sum of the parallel sides times the height: ½ x (8 + 12) x 5 = ½ x 20 x 5 '
         '= 50 square centimetres. Forgetting the ½ would give 100, the rectangle around it.',
         'ট্ৰেপিজিয়ামৰ কালি = ½ x (সমান্তৰাল বাহুৰ যোগফল) x উচ্চতা = ½ x (8 + 12) x 5 = ½ x 20 x 5 = 50 বৰ্গ '
         'চেমি।'),
    20: ('The area of a trapezium is half the sum of the parallel sides times the height: ½ x (10 + 6) x 4 = ½ x 16 x 4 '
         '= 32 square centimetres. The full product 64 is twice the answer, so the ½ decides the row.',
         'ট্ৰেপিজিয়ামৰ কালি = ½ x (10 + 6) x 4 = ½ x 16 x 4 = 32 বৰ্গ চেমি। সম্পূৰ্ণ গুণফল 64 উত্তৰৰ দুগুণ।'),
    21: ('The area of a rhombus is half the product of its diagonals: ½ x 10 x 8 = 40 square centimetres. The full '
         'product 80 is the rectangle around the rhombus, so the ½ is what makes the answer 40.',
         'ৰম্বাছৰ কালি = ½ x কৰ্ণ দুটাৰ গুণফল = ½ x 10 x 8 = 40 বৰ্গ চেমি। সম্পূৰ্ণ গুণফল 80 ৰম্বাছৰ চাৰিওফালৰ '
         'আয়ত।'),
    22: ('The volume of a cube is the cube of its side: 4 x 4 x 4 = 64 cubic centimetres. The surface area of the same '
         'cube is 6 x 16 = 96 square centimetres, so volume and surface are not the same number.',
         'ঘনকৰ আয়তন = বাহু³ = 4 x 4 x 4 = 64 ঘন চেমি। একেই ঘনকৰ পৃষ্ঠকালি 6 x 16 = 96 বৰ্গ চেমি।'),
    23: ('The volume of a cube is the cube of its side: 5 x 5 x 5 = 125 cubic centimetres. Squaring the side instead '
         'gives 25, the area of one face, so the third multiplication is essential.',
         'ঘনকৰ আয়তন = বাহু³ = 5 x 5 x 5 = 125 ঘন চেমি। বাহুৰ বৰ্গ কৰিলে 25 পোৱা যায়, যি এটা পৃষ্ঠৰ কালি।'),
    24: ('The volume of a cuboid is length x breadth x height: 10 x 5 x 4 = 200 cubic centimetres. The total surface '
         'area of the same cuboid is 220 square centimetres, a different quantity.',
         'আয়তঘনৰ আয়তন = দীঘ x প্ৰস্থ x উচ্চতা = 10 x 5 x 4 = 200 ঘন চেমি। একেই আয়তঘনৰ মুঠ পৃষ্ঠকালি 220 বৰ্গ '
         'চেমি।'),
    25: ('The volume of a cuboid is length x breadth x height: 6 x 4 x 3 = 72 cubic centimetres. The surface area would '
         'be 2(24 + 12 + 18) = 108 square centimetres, so the units of the two answers differ.',
         'আয়তঘনৰ আয়তন = দীঘ x প্ৰস্থ x উচ্চতা = 6 x 4 x 3 = 72 ঘন চেমি। পৃষ্ঠকালি হ\'লে 2(24 + 12 + 18) = 108 '
         'বৰ্গ চেমি হ\'লহেঁতেন।'),
    26: ('The total surface area of a cube is six times the area of one face: 6 x 4 x 4 = 6 x 16 = 96 square '
         'centimetres. The volume of the same cube is 64 cubic centimetres, so 64 is the trap.',
         'ঘনকৰ মুঠ পৃষ্ঠকালি = 6 x এটা পৃষ্ঠৰ কালি = 6 x 4 x 4 = 6 x 16 = 96 বৰ্গ চেমি। একেই ঘনকৰ আয়তন 64 ঘন '
         'চেমি।'),
    27: ('The total surface area of a cube is six times the area of one face: 6 x 3 x 3 = 6 x 9 = 54 square centimetres. '
         'The volume of the same cube is 27 cubic centimetres, exactly half of the surface area here.',
         'ঘনকৰ মুঠ পৃষ্ঠকালি = 6 x 3 x 3 = 6 x 9 = 54 বৰ্গ চেমি। একেই ঘনকৰ আয়তন 27 ঘন চেমি।'),
    28: ('The total surface area of a cuboid is 2(lb + bh + hl): 2 x (10x5 + 5x4 + 4x10) = 2 x (50 + 20 + 40) = 2 x '
         '110 = 220 square centimetres. The volume is 200 cubic centimetres, so the two figures are close but different.',
         'আয়তঘনৰ মুঠ পৃষ্ঠকালি = 2(lb + bh + hl) = 2 x (50 + 20 + 40) = 2 x 110 = 220 বৰ্গ চেমি। আয়তন 200 ঘন '
         'চেমি।'),
    29: ('The volume of a cylinder is π r² h: 22/7 x 49 x 10 = 22 x 7 x 10 = 1540 cubic centimetres. The curved surface '
         'area would be 2πrh = 440 square centimetres, a much smaller figure.',
         'চুঙাৰ আয়তন = π r² h = 22/7 x 49 x 10 = 22 x 7 x 10 = 1540 ঘন চেমি। বক্ৰ পৃষ্ঠকালি হ\'লে 2πrh = 440 বৰ্গ '
         'চেমি হ\'লহেঁতেন।'),
    30: ('The volume of a cylinder is π r² h: 22/7 x 49 x 5 = 22 x 7 x 5 = 770 cubic centimetres. Halving the height '
         'halves the volume, so 770 is exactly half of the 1540 obtained with height 10.',
         'চুঙাৰ আয়তন = π r² h = 22/7 x 49 x 5 = 22 x 7 x 5 = 770 ঘন চেমি। উচ্চতা আধা কৰিলে আয়তনো আধা হয়, গতিকে '
         '770 1540 ৰ আধা।'),
    31: ('The volume of a cone is one-third of π r² h: ⅓ x 22/7 x 49 x 12 = ⅓ x 22 x 7 x 12 = ⅓ x 1848 = 616 cubic '
         'centimetres. A cylinder of the same radius and height would hold 1848, three times as much.',
         'শংকুৰ আয়তন = ⅓ π r² h = ⅓ x 22/7 x 49 x 12 = ⅓ x 1848 = 616 ঘন চেমি। একেই ব্যাসাৰ্ধ-উচ্চতাৰ চুঙাত '
         '1848 সোমায়, তিনি গুণ।'),
    32: ('The area of a semicircle is half of π r²: ½ x 22/7 x 14 x 14 = ½ x 616 = 308 square centimetres. The perimeter '
         'of the semicircle would add the diameter, 44 + 28 = 72 cm, which is not the area.',
         'অৰ্ধবৃত্তৰ কালি = ½ π r² = ½ x 22/7 x 14 x 14 = ½ x 616 = 308 বৰ্গ চেমি। অৰ্ধবৃত্তৰ পৰিসীমাত ব্যাস যোগ '
         'হয়, 44 + 28 = 72 চেমি।'),
    33: ('The diagonal of a rectangle is the square root of length² + breadth²: 3² + 4² = 9 + 16 = 25 and the root of '
         '25 is 5 cm. Adding the sides, 3 + 4 = 7, is wrong because the diagonal is the hypotenuse.',
         'আয়তৰ কৰ্ণ = √(দীঘ² + প্ৰস্থ²) = √(9 + 16) = √25 = 5 চেমি। বাহু যোগ কৰিলে 3 + 4 = 7 পোৱা যায়, যি ভুল, '
         'কাৰণ কৰ্ণটো কৰ্ণভুজ।'),
    34: ('The diagonal of a rectangle is the square root of length² + breadth²: 6² + 8² = 36 + 64 = 100 and the root of '
         '100 is 10 cm. The sides 6, 8, 10 form the familiar 3-4-5 triangle doubled.',
         'আয়তৰ কৰ্ণ = √(6² + 8²) = √(36 + 64) = √100 = 10 চেমি। 6, 8, 10 বাহুৱে পৰিচিত 3-4-5 ত্ৰিভুজৰ দুগুণ।'),
    35: ('The perimeter of a triangle is the sum of its three sides: 6 + 8 + 10 = 24 cm. The same numbers give a right '
        'triangle of area ½ x 6 x 8 = 24 square centimetres, so only the unit tells the two apart.',
        'ত্ৰিভুজৰ পৰিসীমা = তিনিওটা বাহুৰ যোগফল = 6 + 8 + 10 = 24 চেমি। একেই সংখ্যাই ½ x 6 x 8 = 24 বৰ্গ চেমি '
        'কালিৰ সমকোণী ত্ৰিভুজো দিয়ে, গতিকে এককেহে পাৰ্থক্য কৰে।'),
    36: ('The side is the perimeter divided by four: 36 / 4 = 9 cm, and the area is 9 x 9 = 81 square centimetres. Using '
        '36 as the side would give 1296, which is why the perimeter must be halved twice.',
        'বাহু = পৰিসীমা / 4 = 36 / 4 = 9 চেমি, আৰু কালি = 9 x 9 = 81 বৰ্গ চেমি। 36 ক বাহু ধৰিলে 1296 পোৱা যায়, '
        'যি ভুল।'),
    37: ('The side is the perimeter divided by four: 40 / 4 = 10 cm, and the area is 10 x 10 = 100 square centimetres. '
        'The perimeter and the area happen to be equal in number here, but their units differ.',
        'বাহু = 40 / 4 = 10 চেমি, আৰু কালি = 10 x 10 = 100 বৰ্গ চেমি। ইয়াত পৰিসীমা আৰু কালিৰ সংখ্যা সমান, কিন্তু '
        'একক বেলেগ।'),
    38: ('The area of a rectangle is length x breadth: 5 x 3 = 15 square metres. The perimeter is 2 x (5 + 3) = 16 m, so '
        '16 is the trap among the choices and the unit is square metres, not metres.',
        'আয়তৰ কালি = 5 x 3 = 15 বৰ্গ মি। পৰিসীমা 2 x (5 + 3) = 16 মি, গতিকে 16 ফান্দ, আৰু একক বৰ্গ মি, মি নহয়।'),
    39: ('The fencing runs round the field, so first find the perimeter: 4 x 20 = 80 m, then multiply by the rate, 80 x '
        '5 = 400 rupees. Using the area 400 square metres would give the same number by coincidence, but the reason is '
        'the perimeter.',
        'বেৰ চাৰিওফালে যায়, গতিকে প্ৰথমে পৰিসীমা: 4 x 20 = 80 মি, তাৰ পিছত হাৰৰে পূৰণ: 80 x 5 = 400 টকা।'),
    40: ('Painting covers the surface, so first find the area: 10 x 5 = 50 square metres, then multiply by the rate, 50 '
        'x 2 = 100 rupees. Using the perimeter 30 m would give 60 rupees, which is why area is the right quantity here.',
        'ৰং পৃষ্ঠত লাগে, গতিকে প্ৰথমে কালি: 10 x 5 = 50 বৰ্গ মি, তাৰ পিছত হাৰৰে পূৰণ: 50 x 2 = 100 টকা।'),
    41: ('The volume of a cube is the cube of its edge: 8 x 8 x 8 = 512 cubic centimetres. The surface area of the same '
        'cube is 6 x 64 = 384 square centimetres, so 384 and 512 must not be mixed up.',
        'ঘনকৰ আয়তন = বাহু³ = 8 x 8 x 8 = 512 ঘন চেমি। একেই ঘনকৰ পৃষ্ঠকালি 6 x 64 = 384 বৰ্গ চেমি।'),
    42: ('The breadth is the area divided by the length: 48 / 8 = 6 cm. Check it, 8 x 6 = 48, and the perimeter would be '
        '2(8 + 6) = 28 cm, which is a different question.',
        'প্ৰস্থ = কালি / দীঘ = 48 / 8 = 6 চেমি। পৰীক্ষা কৰক, 8 x 6 = 48, আৰু পৰিসীমা হ\'লে 2(8 + 6) = 28 চেমি '
        'হ\'লহেঁতেন।'),
    43: ('The side of a square is the square root of its area: the root of 144 is 12 cm, because 12 x 12 = 144. Halving '
        '144 to get 72 is the mistake that gives a wrong side.',
        'বৰ্গৰ বাহু = √কালি = √144 = 12 চেমি, কাৰণ 12 x 12 = 144। 144 ক আধা কৰি 72 কৰাটো ভুল।'),
    44: ('The radius is the circumference divided by 2π: 44 / (2 x 22/7) = 44 x 7 / 44 = 7 cm. The area of that circle '
        'is 154 square centimetres, so the circumference and the area are different quantities.',
        'ব্যাসাৰ্ধ = পৰিধি / 2π = 44 / (2 x 22/7) = 44 x 7 / 44 = 7 চেমি। সেই বৃত্তৰ কালি 154 বৰ্গ চেমি।'),
    45: ('The height is the volume divided by the product of length and breadth: 120 / (5 x 4) = 120 / 20 = 6 cm. Check '
        'it, 5 x 4 x 6 = 120, which confirms the height.',
        'উচ্চতা = আয়তন / (দীঘ x প্ৰস্থ) = 120 / (5 x 4) = 120 / 20 = 6 চেমি। পৰীক্ষা কৰক, 5 x 4 x 6 = 120।'),
    46: ('Half the perimeter is length plus breadth: 40 / 2 = 20, so the breadth is 20 - 12 = 8 cm. Check it, 2(12 + 8) '
        '= 40, which confirms the breadth.',
        'পৰিসীমাৰ আধা = দীঘ + প্ৰস্থ = 40 / 2 = 20, গতিকে প্ৰস্থ = 20 - 12 = 8 চেমি। পৰীক্ষা কৰক, 2(12 + 8) = 40।'),
    47: ('The area of a triangle is half the base times the height: ½ x 20 x 15 = 150 square centimetres. The full '
        'product 300 is the rectangle, so forgetting the ½ doubles the answer.',
        'ত্ৰিভুজৰ কালি = ½ x ভূমি x উচ্চতা = ½ x 20 x 15 = 150 বৰ্গ চেমি। সম্পূৰ্ণ গুণফল 300 আয়তৰ কালি।'),
    48: ('The area of a circle is π r²: 22/7 x 21 x 21 = 22 x 3 x 21 = 1386 square centimetres. The circumference would '
        'be 2 x 22/7 x 21 = 132 cm, so the two figures differ by a factor of the radius.',
        'বৃত্তৰ কালি = π r² = 22/7 x 21 x 21 = 22 x 3 x 21 = 1386 বৰ্গ চেমি। পৰিধি হ\'লে 2 x 22/7 x 21 = 132 চেমি '
        'হ\'লহেতেন।'),
}
