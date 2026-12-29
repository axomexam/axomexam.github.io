"""Reasoning for the non-trip rows of batch 1262, direction and distance."""

SPECIAL = {}

SPECIAL[18] = (
    'A right turn from north swings him to the east, and walking forward does not change the facing, so he faces '
    'east.',
    'উত্তৰৰ পৰা সোঁফালে ঘূৰিলে পূৱ দিশ হয়; খোজ কঢ়াত দিশ নসলায়, গতিকে তেওঁ পূৱ মুখী।',
    {'West': ('west would be the facing after a left turn from north', 'পশ্চিম হ\'ল বাওঁফালৰ ঘূৰণৰ ফল'),
     'North': ('the turn has already taken him off north', 'ঘূৰণে তেওঁক উত্তৰৰ পৰা আঁতৰাইছে'),
     'South': ('south is two right turns from north, not one', 'দক্ষিণ দুবাৰ সোঁফালে ঘূৰিলে হয়')},
    'Check: north turned right is east.', 'পৰীক্ষা: উত্তৰৰ পৰা সোঁফালে = পূৱ।')

SPECIAL[19] = (
    'A left turn from south gives east, and a second left turn gives north.',
    'দক্ষিণৰ পৰা বাওঁফালে পূৱ, দ্বিতীয় বাৰ বাওঁফালে উত্তৰ।',
    {'South': ('two left turns are half a circle, which cannot leave him where he began', 'দুবাৰ বাওঁফালে আধা ঘূৰণ, একে ঠাইতে নাথাকে'),
     'East': ('east is the facing after only the first left turn', 'পূৱ কেৱল প্ৰথম ঘূৰণৰ পিছৰ দিশ'),
     'West': ('west is a right turn from south, not a left one', 'পশ্চিম সোঁফালৰ ঘূৰণত হয়')},
    'Check: south, left east, left north.', 'পৰীক্ষা: দক্ষিণ → পূৱ → উত্তৰ।')

SPECIAL[20] = (
    'Three right turns are 270 degrees clockwise, which is a quarter turn anticlockwise, so from east he faces '
    'north.',
    'তিনিবাৰ সোঁফালে ঘূৰা মানে 270 ডিগ্ৰী ঘড়ীৰ দিশত, অৰ্থাৎ 90 ডিগ্ৰী ওলোটা; পূৱৰ পৰা তেওঁ উত্তৰ মুখী হয়।',
    {'East': ('three right turns are not a full circle', 'তিনি ঘূৰণ পূৰ্ণ বৃত্ত নহয়'),
     'South': ('south is only one right turn from east', 'দক্ষিণ এবাৰৰ ঘূৰণত হয়'),
     'West': ('west is two right turns from east', 'পশ্চিম দুবাৰৰ ঘূৰণত হয়')},
    'Check: east, south, west, north after three turns.',
    'পৰীক্ষা: পূৱ → দক্ষিণ → পশ্চিম → উত্তৰ।')

SPECIAL[24] = (
    'The sun rises in the east, so a man facing it faces east and his shadow is thrown the opposite way, to the '
    'west.',
    'সূৰ্য পূৱত উদয় হয়; তেওঁ পূৱ মুখী, ছাঁ বিপৰীত ফালে অৰ্থাৎ পশ্চিমে পৰে।',
    {'East': ('east is where the sun is, not where the shadow goes', 'পূৱ সূৰ্যৰ দিশ, ছাঁৰ নহয়'),
     'North': ('a shadow falls directly opposite the sun, not at a right angle to it', 'ছাঁ সূৰ্যৰ ঠিক বিপৰীতে পৰে'),
     'South': ('a shadow falls directly opposite the sun, not at a right angle to it', 'ছাঁ সূৰ্যৰ ঠিক বিপৰীতে পৰে')},
    'Check: sun east, shadow west.', 'পৰীক্ষা: সূৰ্য পূৱত, ছাঁ পশ্চিমে।')

SPECIAL[25] = (
    'The sun sets in the west, so a man facing it faces west and his shadow falls to the east.',
    'সূৰ্য পশ্চিমত মাৰ যায়; তেওঁ পশ্চিম মুখী, ছাঁ পূৱে পৰে।',
    {'West': ('west is where the sun is, not where the shadow goes', 'পশ্চিম সূৰ্যৰ দিশ'),
     'North': ('the shadow lies on the line of the sun, not across it', 'ছাঁ সূৰ্যৰ ৰেখাত পৰে'),
     'South': ('the shadow lies on the line of the sun, not across it', 'ছাঁ সূৰ্যৰ ৰেখাত পৰে')},
    'Check: sun west, shadow east.', 'পৰীক্ষা: সূৰ্য পশ্চিমত, ছাঁ পূৱে।')

SPECIAL[26] = (
    'At sunrise the shadow points west; if that shadow is on his left, west is a quarter turn to his left, which '
    'makes him face north.',
    'সূৰ্যোদয়ত ছাঁ পশ্চিমে পৰে; সেই ছাঁ তেওঁৰ বাওঁফালে থাকিলে তেওঁ উত্তৰ মুখী।',
    {'South': ('facing south, a western shadow falls on his right, not his left', 'দক্ষিণ মুখী হ\'লে পশ্চিমৰ ছাঁ সোঁফালে পৰে'),
     'East': ('facing east he looks straight at the sun and the shadow falls behind him', 'পূৱ মুখী হ\'লে ছাঁ পিছফালে পৰে'),
     'West': ('facing west he turns his back on the sun and the shadow falls in front of him', 'পশ্চিম মুখী হ\'লে ছাঁ আগফালে পৰে')},
    'Check: north facing puts west on the left.', 'পৰীক্ষা: উত্তৰ মুখী হ\'লে পশ্চিম বাওঁফালে।')

SPECIAL[27] = (
    'At sunset the shadow points east; if that shadow is on his right, east is a quarter turn to his right, which '
    'makes him face north.',
    'সূৰ্যাস্তত ছাঁ পূৱে পৰে; সেই ছাঁ সোঁফালে থাকিলে তেওঁ উত্তৰ মুখী।',
    {'South': ('facing south, an eastern shadow falls on his left', 'দক্ষিণ মুখী হ\'লে পূৱৰ ছাঁ বাওঁফালে পৰে'),
     'East': ('facing east at sunset puts the sun behind him', 'পূৱ মুখী হ\'লে সূৰ্য পিছফালে'),
     'West': ('facing west he looks at the setting sun and the shadow falls behind him', 'পশ্চিম মুখী হ\'লে ছাঁ পিছফালে')},
    'Check: north facing puts east on the right.', 'পৰীক্ষা: উত্তৰ মুখী হ\'লে পূৱ সোঁফালে।')

SPECIAL[28] = (
    'The morning sun stands in the east, so a boy facing it and walking forward walks east.',
    'ৰাতিপুৱা সূৰ্য পূৱত থাকে; সূৰ্য মুখী হৈ আগবাঢ়িলে তেওঁ পূৱলৈ যায়।',
    {'West': ('west is where the sun sets, not where it rises', 'পশ্চিম সূৰ্যাস্তৰ দিশ'),
     'North': ('north lies a quarter turn left of the morning sun', 'উত্তৰ সূৰ্যৰ পৰা বাওঁফালে'),
     'South': ('south lies a quarter turn right of the morning sun', 'দক্ষিণ সূৰ্যৰ পৰা সোঁফালে')},
    'Check: sunrise points east.', 'পৰীক্ষা: সূৰ্যোদয় পূৱত।')

SPECIAL[29] = (
    'At noon in the northern hemisphere the sun stands due south, so a man facing it faces south.',
    'উত্তৰ গোলাৰ্ধত দুপৰীয়া সূৰ্য ঠিক দক্ষিণত থাকে, গতিকে সূৰ্যমুখী মানুহ দক্ষিণ মুখী।',
    {'North': ('the noon sun is due south, so facing it is facing south', 'দুপৰীয়াৰ সূৰ্য দক্ষিণত'),
     'East': ('east is where the sun rises, not where it stands at noon', 'পূৱ সূৰ্যোদয়ৰ দিশ'),
     'West': ('west is where the sun sets, not where it stands at noon', 'পশ্চিম সূৰ্যাস্তৰ দিশ')},
    'Check: noon sun due south in the northern hemisphere.',
    'পৰীক্ষা: উত্তৰ গোলাৰ্ধত দুপৰীয়াৰ সূৰ্য দক্ষিণত।')

SPECIAL[54] = (
    'Put B at the centre: A is due north of B and C is due east of B, so from C the point A lies one step north '
    'and one step west, that is north-west.',
    'B কেন্দ্ৰত ৰাখি: A, B ৰ উত্তৰত আৰু C, B ৰ পূৱত, গতিকে C ৰ পৰা A উত্তৰ-পশ্চিমত।',
    {'North-east': ('from C the point A is on the left, not the right', 'C ৰ পৰা A বাওঁফালে'),
     'South-west': ('A is above C, not below it', 'A, C ৰ ওপৰত'),
     'West': ('A is above C as well as to its left, so it is not due west', 'A, C ৰ ওপৰতো আছে')},
    'Check: north and west together give north-west.', 'পৰীক্ষা: উত্তৰ + পশ্চিম = উত্তৰ-পশ্চিম।')

SPECIAL[55] = (
    'Put B at the centre: A is due south of B and C is due west of B, so from C the point A lies one step south '
    'and one step east, that is south-east.',
    'B কেন্দ্ৰত ৰাখি: A, B ৰ দক্ষিণত, C, B ৰ পশ্চিমত; C ৰ পৰা A দক্ষিণ-পূৱত।',
    {'South-west': ('from C the point A is on the right, not the left', 'C ৰ পৰা A সোঁফালে'),
     'North-east': ('A is below C, not above it', 'A, C ৰ তলত'),
     'East': ('A is below C as well as to its right', 'A, C ৰ তলতো আছে')},
    'Check: south and east together give south-east.', 'পৰীক্ষা: দক্ষিণ + পূৰ্ব = দক্ষিণ-পূৱ।')

SPECIAL[56] = (
    'Both steps lie on the same north-south line, so C, being 3 km north of A, is 6 km north of B.',
    'দুয়ো খোজ একেই উত্তৰ-দক্ষিণ ৰেখাত, গতিকে C, A ৰ 3 কিমি উত্তৰত, অৰ্থাৎ B ৰ 6 কিমি উত্তৰত।',
    {'South': ('both steps go north, so the point moves further north each time', 'দুয়ো খোজ উত্তৰলৈ'),
     'East': ('no step goes east', 'কোনো খোজ পূৱলৈ নাই'),
     'West': ('no step goes west', 'কোনো খোজ পশ্চিমলৈ নাই')},
    'Check: 3 + 3 = 6 km north of B.', 'পৰীক্ষা: 3 + 3 = 6 কিমি উত্তৰ।')

SPECIAL[57] = (
    'Both steps are on the east-west line, so C sits 6 km east of A and therefore 12 km east of B.',
    'দুয়ো খোজ পূৱ-পশ্চিম ৰেখাত; C, A ৰ 6 কিমি পূৱত, অৰ্থাৎ B ৰ 12 কিমি পূৱত।',
    {'6 km': ('that is only the step from A to C', 'সেয়া কেৱল A ৰ পৰা C লৈ'),
     '0 km': ('both steps go the same way, so they add', 'দুয়ো খোজ একে দিশলৈ, যোগ হয়'),
     '18 km': ('18 would need a third step', '18 ৰ বাবে তৃতীয় খোজ লাগে')},
    'Check: 6 + 6 = 12 km.', 'পৰীক্ষা: 6 + 6 = 12 কিমি।')

SPECIAL[58] = (
    'A is 4 km north of B and 3 km west of C, so from B the point C lies 4 km north and 3 km east; the distance is '
    '√(4² + 3²) = 5 km.',
    'A, B ৰ 4 কিমি উত্তৰত আৰু C ৰ 3 কিমি পশ্চিমত; B ৰ পৰা C 4 কিমি উত্তৰ আৰু 3 কিমি পূৱত, দূৰত্ব '
    '√(4² + 3²) = 5 কিমি।',
    {'7 km': ('that adds the two legs instead of using the right angle', 'দুয়ো দূৰত্ব যোগ কৰিছে'),
     '1 km': ('that subtracts them, and they are at right angles', 'বিয়োগ কৰিছে, কিন্তু সমকোণত'),
     '4 km': ('that is the north leg alone', 'সেয়া কেৱল উত্তৰৰ দূৰত্ব')},
    'Check: 16 + 9 = 25.', 'পৰীক্ষা: 16 + 9 = 25।')

SPECIAL[59] = (
    'From R the point P is 10 km north and 10 km east, so the distance is √(10² + 10²) = 10√2 km.',
    'R ৰ পৰা P 10 কিমি উত্তৰ আৰু 10 কিমি পূৱত; দূৰত্ব √(10² + 10²) = 10√2 কিমি।',
    {'20 km': ('that adds the legs, which are at right angles', 'সমকোণত থকা দূৰত্ব যোগ কৰিছে'),
     '10 km': ('that takes one leg only', 'কেৱল এটা দূৰত্ব লৈছে'),
     '0 km': ('the steps are perpendicular, not opposite', 'খোজবোৰ সমকোণত, বিপৰীত নহয়')},
    'Check: 100 + 100 = 200, whose root is 10√2.', 'পৰীক্ষা: 100 + 100 = 200, মূল 10√2।')

SPECIAL[60] = (
    'From B the point C is 9 km north and 12 km east, so the distance is √(81 + 144) = 15 km.',
    'B ৰ পৰা C 9 কিমি উত্তৰ আৰু 12 কিমি পূৱত; দূৰত্ব √(81 + 144) = 15 কিমি।',
    {'21 km': ('that adds the legs instead of squaring them', 'দূৰত্ব যোগ কৰিছে'),
     '3 km': ('that subtracts them', 'বিয়োগ কৰিছে'),
     '18 km': ('that doubles the 9 and ignores the right angle', '9 ক দুগুণ কৰিছে')},
    'Check: 81 + 144 = 225.', 'পৰীক্ষা: 81 + 144 = 225।')

SPECIAL[61] = (
    'From B the point C is 5 km west and 12 km north, so the distance is √(25 + 144) = 13 km.',
    'B ৰ পৰা C 5 কিমি পশ্চিম আৰু 12 কিমি উত্তৰত; দূৰত্ব √(25 + 144) = 13 কিমি।',
    {'17 km': ('that adds 12 and 5', '12 আৰু 5 যোগ কৰিছে'),
     '7 km': ('that subtracts them', 'বিয়োগ কৰিছে'),
     '15 km': ('that would need legs of 12 and 9', '12 আৰু 9 দূৰত্ব লাগিলহেঁতেন')},
    'Check: 25 + 144 = 169.', 'পৰীক্ষা: 25 + 144 = 169।')

SPECIAL[62] = (
    'From B the point C is 20 km north and 21 km east, so the distance is √(400 + 441) = 29 km.',
    'B ৰ পৰা C 20 কিমি উত্তৰ আৰু 21 কিমি পূৱত; দূৰত্ব √(400 + 441) = 29 কিমি।',
    {'41 km': ('that adds the legs', 'দূৰত্ব যোগ কৰিছে'),
     '1 km': ('that subtracts them', 'বিয়োগ কৰিছে'),
     '25 km': ('that would need legs of 20 and 15', '20 আৰু 15 দূৰত্ব লাগিলহেঁতেন')},
    'Check: 400 + 441 = 841.', 'পৰীক্ষা: 400 + 441 = 841।')

SPECIAL[63] = (
    'A is above B and C is below B, so A is above C; A is also east of C, so from C the point A is north-east.',
    'A, B ৰ ওপৰত; C, B ৰ তলত; গতিকে A, C ৰ ওপৰত; A, C ৰ পূৱতো, গতিকে উত্তৰ-পূৱ।',
    {'North-west': ('A is east of C, so it lies to the right, not the left', 'A, C ৰ পূৱত'),
     'South-east': ('A is above C, not below', 'A, C ৰ ওপৰত'),
     'East': ('A is above C as well as to its right', 'A, C ৰ ওপৰতো')},
    'Check: north and east together give north-east.', 'পৰীক্ষা: উত্তৰ + পূৰ্ব = উত্তৰ-পূৱ।')

SPECIAL[64] = (
    'C is 4 km east of B and 3 km north of A, and A is the same as B here, so C is 4 km east and 3 km north of B: '
    '√(16 + 9) = 5 km.',
    'C, B ৰ 4 কিমি পূৱত আৰু A ৰ 3 কিমি উত্তৰত; A ৰ পৰা B একেই বিন্দু, গতিকে দূৰত্ব √(16 + 9) = 5 কিমি।',
    {'7 km': ('that adds the two legs', 'দুয়ো দূৰত্ব যোগ কৰিছে'),
     '1 km': ('that subtracts them', 'বিয়োগ কৰিছে'),
     '12 km': ('that multiplies 4 by 3', '4 x 3 কৰিছে')},
    'Check: 16 + 9 = 25.', 'পৰীক্ষা: 16 + 9 = 25।')

SPECIAL[65] = (
    'B is 15 km north of A and C is 8 km east of A, so from B the point C is 15 km south and 8 km east: '
    '√(225 + 64) = 17 km.',
    'B, A ৰ 15 কিমি উত্তৰত আৰু C, A ৰ 8 কিমি পূৱত; B ৰ পৰা C 15 কিমি দক্ষিণ আৰু 8 কিমি পূৱত: '
    '√(225 + 64) = 17 কিমি।',
    {'23 km': ('that adds 15 and 8', '15 আৰু 8 যোগ কৰিছে'),
     '7 km': ('that subtracts them', 'বিয়োগ কৰিছে'),
     '20 km': ('that would need legs of 15 and 15', '15 আৰু 15 লাগিলহেঁতেন')},
    'Check: 225 + 64 = 289.', 'পৰীক্ষা: 225 + 64 = 289।')

SPECIAL[66] = (
    'The rule turns every direction one quarter clockwise (north to east, east to south), so west becomes north.',
    'নিয়মে প্ৰতি দিশ এক চুক ঘড়ীৰ দিশত ঘূৰায় (উত্তৰ → পূৱ, পূৱ → দক্ষিণ), গতিকে পশ্চিম → উত্তৰ।',
    {'South': ('the shift is clockwise, and west moves to north, not to south', 'ঘূৰণ ঘড়ীৰ দিশত, পশ্চিম → উত্তৰ'),
     'East': ('east becomes south under this rule', 'পূৱ → দক্ষিণ হয়'),
     'West': ('every direction moves one quarter, so west cannot stay put', 'প্ৰতি দিশ এক চুক ঘূৰে')},
    'Check: west is one quarter anticlockwise behind north.', 'পৰীক্ষা: পশ্চিমৰ পৰা এক চুক ঘূৰিলে উত্তৰ।')

SPECIAL[67] = (
    'South-east becoming north-west is a half turn, and a half turn sends north-east to south-west.',
    'দক্ষিণ-পূৱ → উত্তৰ-পশ্চিম মানে আধা ঘূৰণ; উত্তৰ-পূৱ → দক্ষিণ-পশ্চিম।',
    {'North-east': ('a half turn cannot leave a direction unchanged', 'আধা ঘূৰণত দিশ নসলাকৈ নাথাকে'),
     'North-west': ('that is the new name of south-east itself', 'সেয়া দক্ষিণ-পূৱৰ নতুন নাম'),
     'South-east': ('both parts flip, so neither can stay', 'দুয়ো অংশ ওলোটা হয়')},
    'Check: north-east reversed is south-west.', 'পৰীক্ষা: উত্তৰ-পূৱৰ বিপৰীত দক্ষিণ-পশ্চিম।')

SPECIAL[68] = (
    'Clockwise from north: 45 degrees is north-east, 90 is east and 135 is south-east.',
    'উত্তৰৰ পৰা ঘড়ীৰ দিশত: 45° উত্তৰ-পূৱ, 90° পূৱ, 135° দক্ষিণ-পূৱ।',
    {'South-west': ('south-west is 225 degrees clockwise from north', 'দক্ষিণ-পশ্চিম হ\'ল 225°'),
     'East': ('east is only 90 degrees', 'পূৱ কেৱল 90°'),
     'South': ('south is 180 degrees', 'দক্ষিণ 180°')},
    'Check: 135 degrees clockwise from north is south-east.',
    'পৰীক্ষা: উত্তৰৰ পৰা 135° ঘড়ীৰ দিশত = দক্ষিণ-পূৱ।')

SPECIAL[69] = (
    'Anticlockwise from west: 45 degrees is south-west and 90 degrees is south.',
    'পশ্চিমৰ পৰা ওলোটা দিশত: 45° দক্ষিণ-পশ্চিম, 90° দক্ষিণ।',
    {'North': ('north would be a clockwise turn from west', 'উত্তৰ ঘড়ীৰ দিশত ঘূৰিলে হয়'),
     'East': ('east is 180 degrees away from west', 'পূৱ 180° আঁতৰত'),
     'West': ('the quarter turn moves him off west', 'ঘূৰণে তেওঁক পশ্চিমৰ পৰা আঁতৰায়')},
    'Check: west turned anticlockwise is south.', 'পৰীক্ষা: পশ্চিমৰ পৰা ওলোটা ঘূৰণ = দক্ষিণ।')

SPECIAL[70] = (
    'A quarter turn clockwise from south-east is south-west, because the clockwise order runs north, east, south, '
    'west.',
    'দক্ষিণ-পূৱৰ পৰা এক চুক ঘড়ীৰ দিশত দক্ষিণ-পশ্চিম, কাৰণ ঘড়ীৰ ক্ৰম: উত্তৰ, পূৱ, দক্ষিণ, পশ্চিম।',
    {'North-east': ('a clockwise quarter turn from south-east never returns to north-east', 'দক্ষিণ-পূৱৰ পৰা উত্তৰ-পূৱলৈ নাহে'),
     'South-east': ('the turn moves him off south-east', 'ঘূৰণে দিশ সলায়'),
     'North-west': ('north-west is a half turn from south-east', 'উত্তৰ-পশ্চিম আধা ঘূৰণত হয়')},
    'Check: south-east, clockwise, south-west.', 'পৰীক্ষা: দক্ষিণ-পূৱ → দক্ষিণ-পশ্চিম।')

SPECIAL[71] = (
    'Half a turn reverses both parts of the name, so north-east becomes south-west.',
    'আধা ঘূৰণত দুয়ো অংশ ওলোটা হয়, গতিকে উত্তৰ-পূৱ → দক্ষিণ-পশ্চিম।',
    {'North-west': ('that reverses only the east-west part', 'কেৱল পূৱ-পশ্চিম ওলোটে'),
     'South-east': ('that reverses only the north-south part', 'কেৱল উত্তৰ-দক্ষিণ ওলোটে'),
     'North-east': ('a half turn cannot leave him facing the same way', 'আধা ঘূৰণত দিশ নসলাকৈ নাথাকে')},
    'Check: north-east is the opposite of south-west.',
    'পৰীক্ষা: উত্তৰ-পূৱৰ বিপৰীত দক্ষিণ-পশ্চিম।')

SPECIAL[32] = (
    'Six kilometres north and six south cancel, and six east and six west cancel, so the four legs bring him back '
    'to the starting point.',
    'ছয় কিমি উত্তৰ আৰু ছয় কিমি দক্ষিণ কটাকটি যায়, ছয় কিমি পূৱ আৰু ছয় কিমি পশ্চিমো যায়, গতিকে তেওঁ '
    'আৰম্ভণি বিন্দুতেই ঘূৰি আহে।',
    {'6 km north': ('the six southward kilometres cancel the northward ones, so he is not north of the start',
                    'দক্ষিণৰ ছয় কিমিয়ে উত্তৰৰ ছয় কিমি কাটি দিয়ে'),
     '6 km east': ('the six westward kilometres cancel the eastward ones', 'পশ্চিমৰ ছয় কিমিয়ে পূৱৰ ছয় কিমি কাটি দিয়ে'),
     '6 km west': ('the six eastward kilometres cancel the westward ones', 'পূৱৰ ছয় কিমিয়ে পশ্চিমৰ ছয় কিমি কাটি দিয়ে')},
    'Check: 6 - 6 = 0 on both axes.', 'পৰীক্ষা: দুয়ো অক্ষত 6 - 6 = 0।')
