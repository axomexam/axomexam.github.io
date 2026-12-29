"""Reasoning for every row of batch 1253, percentage.

Each entry is (rule_en, rule_as, {option_en: (why_en, why_as)}, check_en, check_as).
The rule states the method and works it; the per-option sentence says what error would produce
that option; the check line restates the finished result.
"""

ROWS = {}

ROWS[0] = (
    'With expenditure fixed, price × consumption is constant, so consumption must become 1/1.25 = 0.8 of its old value, a fall of 20%.',
    'ব্যয় স্থিৰ থাকিলে মূল্য × ভোগ স্থিৰ, গতিকে ভোগ 1/1.25 = 0.8 গুণ হ\'ব লাগে, অৰ্থাৎ 20% কম।',
    {'25%': ('it copies the rise and assumes the fall is equal to it',
             'ই বৃদ্ধিৰ সমান হ্ৰাস ধৰি লয়'),
     '15%': ('it has no basis in the ratio 1/1.25',
             '1/1.25 অনুপাতৰ লগত ইয়াৰ সম্পৰ্ক নাই'),
     '30%': ('it overshoots the 20% that the ratio gives',
             'ই অনুপাতে দিয়া 20% তকৈ বেছি')},
    'Check: consumption must fall by 20% when the price rises by 25%.',
    'পৰীক্ষা: মূল্য 25% বঢ়া হ\'লে ভোগ 20% কমিব লাগে।')

ROWS[1] = (
    '37.5% is 3/8, and 480 × 3/8 = 180.',
    '37.5% = 3/8, আৰু 480 × 3/8 = 180।',
    {'160': ('it takes the fraction as 1/3',
             'ই ভগ্নাংশ 1/3 ধৰে'),
     '200': ('it takes the fraction as 5/12',
             'ই ভগ্নাংশ 5/12 ধৰে'),
     '175': ('it rounds 180 down to the nearest 25',
             'ই 180 ক 25 ৰ নিকটতমলৈ তললৈ ঘূৰায়')},
    'Check: 37.5% of 480 = 180.', 'পৰীক্ষা: 480 ৰ 37.5% = 180।')

ROWS[2] = (
    'Multiply by 100 and divide: 5/16 × 100 = 500/16 = 31.25%.',
    '100 ৰে পূৰণ কৰি ভাগ কৰা: 5/16 × 100 = 31.25%।',
    {'30%': ('it divides 4.8 by 16 instead of 5 by 16',
             'ই 5 ৰ সলনি 4.8 ক 16 ৰে ভাগ কৰে'),
     '32.5%': ('it rounds 31.25 up by 1.25',
               'ই 31.25 ক 1.25 বঢ়াই ঘূৰায়'),
     '35%': ('it takes the fraction as about 7/20',
             'ই ভগ্নাংশ প্ৰায় 7/20 ধৰে')},
    'Check: 5/16 = 31.25%.', 'পৰীক্ষা: 5/16 = 31.25%।')

ROWS[3] = (
    'Let the number be x; then 1.2x = 480, so x = 480 ÷ 1.2 = 400.',
    'সংখ্যা x ধৰা; 1.2x = 480, গতিকে x = 400।',
    {'384': ('it takes 20% of the answer 480 instead of of the original',
             'ই মূল সংখ্যাৰ নহয়, 480 ৰ 20% বিয়োগ কৰে'),
     '420': ('it subtracts 60 without any ratio',
             'ই কোনো অনুপাত নোহোৱাকৈ 60 বিয়োগ কৰে'),
     '360': ('it subtracts 25% instead of dividing by 1.2',
             'ই 1.2 ৰে হৰণ নকৰি 25% বিয়োগ কৰে')},
    'Check: 400 increased by 20% is 480.', 'পৰীক্ষা: 400 ৰ 20% বৃদ্ধি = 480।')

ROWS[4] = (
    'Let the number be x; then 0.85x = 340, so x = 340 ÷ 0.85 = 400.',
    'সংখ্যা x ধৰা; 0.85x = 340, গতিকে x = 400।',
    {'391': ('it adds 15% of 340 to 340',
             'ই 340 ৰ 15% যোগ কৰে'),
     '380': ('it subtracts 20 from 400 without any ratio',
             'ই অনুপাত নোহোৱাকৈ 400 ৰ পৰা 20 বিয়োগ কৰে'),
     '410': ('it adds 70 without any ratio',
             'ই অনুপাত নোহোৱাকৈ 70 যোগ কৰে')},
    'Check: 400 decreased by 15% is 340.', 'পৰীক্ষা: 400 ৰ 15% হ্ৰাস = 340।')

ROWS[5] = (
    'Successive changes multiply: 1.2 × 1.25 = 1.5, so the single increase is 50%.',
    'ক্ৰমিক পৰিৱৰ্তন পূৰণ হয়: 1.2 × 1.25 = 1.5, গতিকে একক বৃদ্ধি 50%।',
    {'45%': ('it adds 20 and 25 instead of multiplying the factors',
             'ই গুণ নকৰি 20 আৰু 25 যোগ কৰে'),
     '55%': ('it adds 5 to the correct 50%',
             'ই শুদ্ধ 50% ত 5 যোগ কৰে'),
     '40%': ('it loses the cross term 20% of 25%',
             'ই 20% ৰ 25% মধ্যম পদ হেৰুৱায়')},
    'Check: 20% then 25% is a single increase of 50%.',
    'পৰীক্ষা: 20% তাৰ পিছত 25% = একক 50% বৃদ্ধি।')

ROWS[6] = (
    'With expenditure fixed the consumption ratio is 1/1.2, so consumption must fall by 1 − 1/1.2 = 20/120 = 16 2/3%.',
    'ব্যয় স্থিৰ থাকিলে ভোগ 1/1.2 গুণ হ\'ব লাগে, অৰ্থাৎ 20/120 = 16 2/3% কম।',
    {'20%': ('it copies the rise instead of taking 20 out of 120',
             'ই 120 ৰ পৰা 20 নলৈ বৃদ্ধিৰ সমান ধৰে'),
     '15%': ('it has no basis in the ratio 1/1.2',
             '1/1.2 অনুপাতৰ লগত সম্পৰ্ক নাই'),
     '25%': ('it divides 20 by 80, which belongs to the fall-to-rise case',
             'ই 20 ক 80 ৰে ভাগে, যি হ্ৰাস-পৰা-বৃদ্ধিৰ ক্ষেত্ৰ')},
    'Check: consumption must fall by 16 2/3% when the price rises by 20%.',
    'পৰীক্ষা: মূল্য 20% বঢ়া হ\'লে ভোগ 16 2/3% কমিব লাগে।')

ROWS[7] = (
    'A fall to 0.8 of the price needs consumption to rise to 1/0.8 = 1.25, so consumption can rise by 25%.',
    'মূল্য 0.8 গুণ হ\'লে ভোগ 1/0.8 = 1.25 গুণ হ\'ব লাগে, অৰ্থাৎ 25% বাঢ়িব পাৰে।',
    {'20%': ('it copies the fall instead of taking 20 out of 80',
             'ই 80 ৰ পৰা 20 নলৈ হ্ৰাসৰ সমান ধৰে'),
     '16 2/3%': ('it divides 20 by 120, which belongs to the rise-to-fall case',
                 'ই 20 ক 120 ৰে ভাগে, যি বৃদ্ধি-পৰা-হ্ৰাসৰ ক্ষেত্ৰ'),
     '30%': ('it overshoots the 25% that 1/0.8 gives',
             'ই 1/0.8 ৰে পোৱা 25% তকৈ বেছি')},
    'Check: consumption can rise by 25% when the price falls by 20%.',
    'পৰীক্ষা: মূল্য 20% কমিলে ভোগ 25% বাঢ়িব পাৰে।')

ROWS[8] = (
    'Take B as 100, so A is 125; then B is 125 − 100 = 25 less than A, which is 25/125 = 20% of A.',
    'B = 100 ধৰা, A = 125; B, A তকৈ 25 কম, অৰ্থাৎ 25/125 = 20%।',
    {'25%': ('it repeats the given figure without changing the base to A',
             'ই ভিত্তি A নকৰি দিয়া সংখ্যাটোৱেই পুনৰায় দিয়ে'),
     '16 2/3%': ('it divides 25 by 150 instead of by 125',
                 'ই 125 ৰ সলনি 25 ক 150 ৰে ভাগে'),
     '22.5%': ('it has no basis in the ratio 25/125',
               '25/125 অনুপাতৰ লগত সম্পৰ্ক নাই')},
    'Check: B is 20% less than A when A is 25% more than B.',
    'পৰীক্ষা: A, B তকৈ 25% বেছি হ\'লে B, A তকৈ 20% কম।')

ROWS[9] = (
    'Take B as 100, so A is 80; then B is 20 more than A, which is 20/80 = 25% of A.',
    'B = 100 ধৰা, A = 80; B, A তকৈ 20 বেছি, অৰ্থাৎ 20/80 = 25%।',
    {'20%': ('it repeats the given figure without changing the base to A',
             'ই ভিত্তি A নকৰি দিয়া সংখ্যাটোৱেই পুনৰায় দিয়ে'),
     '24%': ('it divides 20 by 83 instead of by 80',
             'ই 80 ৰ সলনি 20 ক 83 ৰে ভাগে'),
     '30%': ('it overshoots the 25% that 20/80 gives',
             'ই 20/80 ৰে পোৱা 25% তকৈ বেছি')},
    'Check: B is 25% more than A when A is 20% less than B.',
    'পৰীক্ষা: A, B তকৈ 20% কম হ\'লে B, A তকৈ 25% বেছি।')

ROWS[10] = (
    'Area scales as the square of the side, so the new area is 1.1² = 1.21 of the old, an increase of 21%.',
    'কালি বাহুৰ বৰ্গৰ অনুপাতত বাঢ়ে, নতুন কালি 1.1² = 1.21 গুণ, অৰ্থাৎ 21% বৃদ্ধি।',
    {'20%': ('it doubles the 10% instead of squaring the factor',
             'ই 1.1 ৰ বৰ্গ নকৰি 10% দুগুণ কৰে'),
     '10%': ('it assumes the area grows at the same rate as the side',
             'ই কালিও বাহুৰ দৰেই বাঢ়ে বুলি ধৰে'),
     '11%': ('it adds the side and the area rates',
             'ই বাহু আৰু কালিৰ হাৰ যোগ কৰে')},
    'Check: a 10% longer side gives 21% more area.', 'পৰীক্ষা: 10% দীঘল বাহুৱে 21% বেছি কালি দিয়ে।')

ROWS[11] = (
    'Area scales as the square of the radius, so the new area is 1.2² = 1.44 of the old, an increase of 44%.',
    'কালি ব্যাসাৰ্ধৰ বৰ্গৰ অনুপাতত বাঢ়ে, নতুন কালি 1.44 গুণ, অৰ্থাৎ 44% বৃদ্ধি।',
    {'40%': ('it doubles the 20% instead of squaring the factor',
             'ই 1.2 ৰ বৰ্গ নকৰি 20% দুগুণ কৰে'),
     '20%': ('it assumes the area grows at the same rate as the radius',
             'ই কালিও ব্যাসাৰ্ধৰ দৰেই বাঢ়ে বুলি ধৰে'),
     '48%': ('it adds 8% to the correct 44%',
             'ই শুদ্ধ 44% ত 8% যোগ কৰে')},
    'Check: a 20% longer radius gives 44% more area.', 'পৰীক্ষা: 20% দীঘল ব্যাসাৰ্ধই 44% বেছি কালি দিয়ে।')

ROWS[12] = (
    'Area is length × breadth, so the factor is 1.25 × 0.8 = 1, and the area remains unchanged.',
    'কালি = দীঘ × প্ৰস্থ, গুণক 1.25 × 0.8 = 1, গতিকে কালি অপৰিৱৰ্তিত।',
    {'increases by 5%': ('it subtracts the rates 25 − 20 instead of multiplying the factors',
                         'ই গুণ নকৰি 25 − 20 কৰে'),
     'decreases by 5%': ('it reverses the sign of that subtraction',
                         'ই সেই বিয়োগৰ চিহ্ন ওভোতায়'),
     'increases by 10%': ('it takes 1.25 + 0.8 − 1 instead of 1.25 × 0.8',
                          'ই 1.25 × 0.8 ৰ সলনি 1.25 + 0.8 − 1 লয়')},
    'Check: a 25% longer and 20% narrower rectangle keeps its area.',
    'পৰীক্ষা: 25% দীঘল আৰু 20% চুটি আয়তৰ কালি একেই থাকে।')

ROWS[13] = (
    'Apply the growth year by year: 8000 × 1.1 = 8800 and 8800 × 1.05 = 9240.',
    'বছৰে বছৰে বৃদ্ধি কৰা: 8000 × 1.1 = 8800, 8800 × 1.05 = 9240।',
    {'9200': ('it adds 15% of 8000 once instead of compounding',
              'ই একেলগে 8000 ৰ 15% যোগ কৰে, চক্ৰবৃদ্ধি নকৰে'),
     '9100': ('it loses 140 in the second year',
             'ই দ্বিতীয় বছৰত 140 হেৰুৱায়'),
     '9400': ('it adds 17.5% instead of 15.5% over two years',
             'ই দুবছৰত 15.5% ৰ সলনি 17.5% যোগ কৰে')},
    'Check: 8000 grows to 9240 in two years at 10% then 5%.',
    'পৰীক্ষা: 10% তাৰ পিছত 5% ত 8000 ৰ পৰা 9240 হয়।')

ROWS[14] = (
    'Each year the value keeps 90%, so after two years 50,000 × 0.9 × 0.9 = 40,500.',
    'প্ৰতি বছৰে 90% থাকে, গতিকে দুবছৰৰ পিছত 50,000 × 0.9 × 0.9 = 40,500।',
    {'₹40,000': ('it subtracts 20% of the original once instead of compounding 10% twice',
                 'ই দুবাৰ 10% নকৰি এবাৰত 20% বিয়োগ কৰে'),
     '₹45,000': ('it applies only the first year of depreciation',
                 'ই মাথোঁ প্ৰথম বছৰৰ অৱক্ষয় ধৰে'),
     '₹39,500': ('it overstates the loss by ₹1,000',
                 'ই ₹1,000 বেছি ক্ষতি ধৰে')},
    'Check: the machine is worth ₹40,500 after two years.',
    'পৰীক্ষা: দুবছৰৰ পিছত মেচিনৰ মূল্য ₹40,500।')

ROWS[15] = (
    'Students failing at least one subject are 35 + 45 − 20 = 60%, so 100 − 60 = 40% passed in both.',
    'অন্তত এটা বিষয়ত ফেইল 35 + 45 − 20 = 60%, গতিকে 100 − 60 = 40% দুয়োটাতে পাছ।',
    {'20%': ('it is the figure for failing both, not for passing both',
             'ই দুয়োটাতে ফেইলৰ সংখ্যা, পাছৰ নহয়'),
     '35%': ('it copies the Mathematics failure figure',
             'ই গণিতৰ ফেইলৰ সংখ্যাটো দিয়ে'),
     '45%': ('it copies the English failure figure',
             'ই ইংৰাজীৰ ফেইলৰ সংখ্যাটো দিয়ে')},
    'Check: 40% of the students passed in both subjects.',
    'পৰীক্ষা: 40% ছাত্ৰই দুয়ো বিষয়তে পাছ কৰিছে।')

ROWS[16] = (
    'If 40% of the number is 144, the number is 144 ÷ 0.4 = 360.',
    'সংখ্যাৰ 40% = 144 হ\'লে সংখ্যা = 144 ÷ 0.4 = 360।',
    {'320': ('it divides 144 by 0.45',
             'ই 144 ক 0.45 ৰে ভাগ কৰে'),
     '300': ('it divides 144 by 0.48',
             'ই 144 ক 0.48 ৰে ভাগ কৰে'),
     '380': ('it adds 20 to 360 without any ratio',
             'ই অনুপাত নোহোৱাকৈ 360 ত 20 যোগ কৰে')},
    'Check: 40% of 360 is 144.', 'পৰীক্ষা: 360 ৰ 40% = 144।')

ROWS[17] = (
    'Divide the part by the whole: (1/4) ÷ (2/5) = 5/8, and 5/8 × 100 = 62.5%.',
    'অংশক সমষ্টিৰে ভাগ কৰা: (1/4) ÷ (2/5) = 5/8 = 62.5%।',
    {'60%': ('it takes the ratio as 3/5',
             'ই অনুপাত 3/5 ধৰে'),
     '55%': ('it has no basis in the ratio 5/8',
             '5/8 অনুপাতৰ লগত সম্পৰ্ক নাই'),
     '66 2/3%': ('it takes the ratio as 2/3',
                 'ই অনুপাত 2/3 ধৰে')},
    'Check: 1/4 is 62.5% of 2/5.', 'পৰীক্ষা: 2/5 ৰ 62.5% = 1/4।')

ROWS[18] = (
    'If 15% of x is 45, then x = 45 ÷ 0.15 = 300.',
    'x ৰ 15% = 45 হ\'লে x = 45 ÷ 0.15 = 300।',
    {'270': ('it subtracts 10% of 300 instead of dividing',
             'ই হৰণ নকৰি 300 ৰ 10% বিয়োগ কৰে'),
     '360': ('it adds 20% to 300 without any ratio',
             'ই অনুপাত নোহোৱাকৈ 300 ত 20% যোগ কৰে'),
     '315': ('it adds 15 to 300 as if the 45 were a percentage',
             'ই 45 ক শতাংশ ধৰি 300 ত 15 যোগ কৰে')},
    'Check: 15% of 300 is 45.', 'পৰীক্ষা: 300 ৰ 15% = 45।')

ROWS[19] = (
    'With expenditure fixed, consumption becomes 1/1.5 of its old value, a fall of 1 − 2/3 = 1/3, that is 33 1/3%.',
    'ব্যয় স্থিৰ থাকিলে ভোগ 1/1.5 = 2/3 গুণ হয়, অৰ্থাৎ 1/3 = 33 1/3% কম।',
    {'50%': ('it copies the rise instead of taking 50 out of 150',
             'ই 150 ৰ পৰা 50 নলৈ বৃদ্ধিৰ সমান ধৰে'),
     '25%': ('it divides 50 by 200',
             'ই 50 ক 200 ৰে ভাগে'),
     '40%': ('it overshoots the 33 1/3% that 50/150 gives',
             'ই 50/150 ৰে পোৱা 33 1/3% তকৈ বেছি')},
    'Check: consumption must fall by 33 1/3% when the price rises by 50%.',
    'পৰীক্ষা: মূল্য 50% বঢ়া হ\'লে ভোগ 33 1/3% কমিব লাগে।')

ROWS[20] = (
    'The two results differ by 45% − 35% = 10% of the maximum, and in marks by 40 + 20 = 60, so the maximum is 60 ÷ 0.1 = 600.',
    'দুয়ো ফলৰ পাৰ্থক্য 10% = 40 + 20 = 60 নম্বৰ, গতিকে সৰ্বোচ্চ নম্বৰ 60 ÷ 0.1 = 600।',
    {'500': ('it divides 60 by 0.12',
             'ই 60 ক 0.12 ৰে ভাগ কৰে'),
     '700': ('it divides 70 by 0.1',
             'ই 70 ক 0.1 ৰে ভাগ কৰে'),
     '550': ('it divides 55 by 0.1',
             'ই 55 ক 0.1 ৰে ভাগ কৰে')},
    'Check: with 600 marks, 35% is 210 and the pass mark 250 is 40 more.',
    'পৰীক্ষা: 600 নম্বৰত 35% = 210, পাছৰ নম্বৰ 250, অৰ্থাৎ 40 কম।')

ROWS[21] = (
    'The winner got 60% and the loser 40%, so the 2000-vote margin is 20% of the valid votes, which gives 2000 ÷ 0.2 = 10000.',
    'বিজয়ীয়ে 60%, পৰাজিতে 40%, 2000 ভোটৰ ব্যৱধান 20%, গতিকে মুঠ = 2000 ÷ 0.2 = 10000।',
    {'8000': ('it divides 2000 by 0.25',
              'ই 2000 ক 0.25 ৰে ভাগ কৰে'),
     '12000': ('it divides 2400 by 0.2',
               'ই 2400 ক 0.2 ৰে ভাগ কৰে'),
     '9000': ('it divides 1800 by 0.2',
              'ই 1800 ক 0.2 ৰে ভাগ কৰে')},
    'Check: 60% of 10000 is 6000 and 40% is 4000, a margin of 2000.',
    'পৰীক্ষা: 10000 ৰ 60% = 6000, 40% = 4000, ব্যৱধান 2000।')

ROWS[22] = (
    'Votes polled are 90% of 8000 = 7200, and the winner took 60% of these, so 7200 × 0.6 = 4320.',
    'ভোট পৰিছে 8000 ৰ 90% = 7200, বিজয়ীয়ে ইয়াৰ 60% = 4320 পায়।',
    {'4800': ('it takes 60% of all 8000 voters and ignores the 10% who did not vote',
              'ই 8000 ৰ 60% লয় আৰু 10% ভোট নিদিয়া পাহৰে'),
     '4000': ('it takes 50% of the 8000 voters',
              'ই 8000 ৰ 50% লয়'),
     '4500': ('it takes 62.5% of the votes polled',
              'ই পৰা ভোটৰ 62.5% লয়')},
    'Check: the winner got 4320 of the 7200 votes polled.',
    'পৰীক্ষা: পৰা 7200 ভোটৰ পৰা বিজয়ীয়ে 4320 পালে।')

ROWS[23] = (
    'Successive discounts multiply: 0.85 × 0.8 = 0.68, so the single discount is 100 − 68 = 32%.',
    'ক্ৰমিক বট্টা পূৰণ হয়: 0.85 × 0.8 = 0.68, গতিকে একক বট্টা 32%।',
    {'35%': ('it adds 15 and 20 instead of multiplying the factors',
             'ই গুণ নকৰি 15 আৰু 20 যোগ কৰে'),
     '30%': ('it loses the cross term 15% of 20%',
             'ই 15% ৰ 20% মধ্যম পদ হেৰুৱায়'),
     '28%': ('it subtracts 4 from the correct 32%',
             'ই শুদ্ধ 32% ৰ পৰা 4 বিয়োগ কৰে')},
    'Check: 15% then 20% is a single discount of 32%.',
    'পৰীক্ষা: 15% তাৰ পিছত 20% = একক 32% বট্টা।')

ROWS[24] = (
    'Successive discounts multiply: 0.8 × 0.75 = 0.6, so the single discount is 40%.',
    'ক্ৰমিক বট্টা পূৰণ হয়: 0.8 × 0.75 = 0.6, গতিকে একক বট্টা 40%।',
    {'45%': ('it adds 20 and 25 instead of multiplying the factors',
             'ই গুণ নকৰি 20 আৰু 25 যোগ কৰে'),
     '35%': ('it loses the cross term 20% of 25%',
             'ই 20% ৰ 25% মধ্যম পদ হেৰুৱায়'),
     '42%': ('it subtracts 2 from the correct 40%',
             'ই শুদ্ধ 40% ৰ পৰা 2 বিয়োগ কৰে')},
    'Check: 20% then 25% is a single discount of 40%.',
    'পৰীক্ষা: 20% তাৰ পিছত 25% = একক 40% বট্টা।')

ROWS[25] = (
    'Expenditure is price × consumption, so consumption is 1.10 ÷ 1.25 = 0.88 of its old value, a decrease of 12%.',
    'ব্যয় = মূল্য × ভোগ, গতিকে ভোগ = 1.10 ÷ 1.25 = 0.88 গুণ, অৰ্থাৎ 12% কম।',
    {'an increase of 12%': ('it divides the other way and loses the direction of the change',
                            'ই ওভোতাকৈ ভাগ কৰি পৰিৱৰ্তনৰ দিশ হেৰুৱায়'),
     'a decrease of 15%': ('it subtracts 25 − 10 instead of dividing the factors',
                           'ই ভাগ নকৰি 25 − 10 কৰে'),
     'no change': ('it assumes a 25% rise and a 10% rise cancel out',
                   'ই 25% আৰু 10% বৃদ্ধি এটাই আনটো বাতিল কৰে বুলি ধৰে')},
    'Check: consumption falls by 12% when the price rises by 25% and the bill by 10%.',
    'পৰীক্ষা: মূল্য 25% আৰু ব্যয় 10% বঢ়া হ\'লে ভোগ 12% কমে।')

ROWS[26] = (
    'Work from the inside out: 30% of 400 = 120, and 20% of 120 = 24.',
    'ভিতৰৰ পৰা বাহিৰলৈ: 400 ৰ 30% = 120, 120 ৰ 20% = 24।',
    {'30': ('it takes 20% of 400 as 80 and then adds 30 wrongly',
            'ই ভুলকৈ 30 ধৰে'),
     '20': ('it copies the inner percentage as the answer',
            'ই ভিতৰৰ শতাংশটোৱেই উত্তৰ দিয়ে'),
     '26': ('it adds 2 to the correct 24',
            'ই শুদ্ধ 24 ত 2 যোগ কৰে')},
    'Check: 20% of 30% of 400 = 24.', 'পৰীক্ষা: 400 ৰ 30% ৰ 20% = 24।')

ROWS[27] = (
    'He saves 100% − 75% = 25% of his income, so the income is 600 ÷ 0.25 = 2400.',
    'তেওঁ আয়ৰ 100% − 75% = 25% সাঁচে, গতিকে আয় = 600 ÷ 0.25 = 2400।',
    {'₹2000': ('it takes the saving rate as 30%',
               'ই সাঁচৰ হাৰ 30% ধৰে'),
     '₹1800': ('it takes the saving rate as 33 1/3%',
               'ই সাঁচৰ হাৰ 33 1/3% ধৰে'),
     '₹3000': ('it takes the saving rate as 20%',
               'ই সাঁচৰ হাৰ 20% ধৰে')},
    'Check: 25% of ₹2400 is ₹600.', 'পৰীক্ষা: ₹2400 ৰ 25% = ₹600।')

ROWS[28] = (
    'He saves 100% − 65% = 35% of ₹12,000, which is 12000 × 0.35 = ₹4200.',
    'তেওঁ ₹12,000 ৰ 100% − 65% = 35% সাঁচে, অৰ্থাৎ ₹4200।',
    {'₹4000': ('it takes the saving rate as 33 1/3%',
               'ই সাঁচৰ হাৰ 33 1/3% ধৰে'),
     '₹4500': ('it takes the spending rate 65% as about 62.5%',
               'ই খৰচৰ হাৰ প্ৰায় 62.5% ধৰে'),
     '₹3800': ('it takes the saving rate as about 31.7%',
               'ই সাঁচৰ হাৰ প্ৰায় 31.7% ধৰে')},
    'Check: 35% of ₹12,000 is ₹4200.', 'পৰীক্ষা: ₹12,000 ৰ 35% = ₹4200।')

ROWS[29] = (
    'Girls are 100% − 60% = 40% of the school, so the total is 400 ÷ 0.4 = 1000.',
    'ছোৱালী 100% − 60% = 40%, গতিকে মুঠ = 400 ÷ 0.4 = 1000।',
    {'900': ('it divides 400 by 0.44',
             'ই 400 ক 0.44 ৰে ভাগ কৰে'),
     '1200': ('it divides 400 by 0.33',
              'ই 400 ক 0.33 ৰে ভাগ কৰে'),
     '800': ('it divides 400 by 0.5',
             'ই 400 ক 0.5 ৰে ভাগ কৰে')},
    'Check: 40% of 1000 is 400 girls.', 'পৰীক্ষা: 1000 ৰ 40% = 400 ছোৱালী।')

ROWS[30] = (
    'Take the third number as 100; then the two numbers are 80 and 75, and 80 : 75 reduces to 16 : 15.',
    'তৃতীয় সংখ্যা 100 ধৰা; তেন্তে সংখ্যা দুটা 80 আৰু 75, 80 : 75 = 16 : 15।',
    {'15 : 16': ('it reverses the order of the two numbers',
                 'ই সংখ্যা দুটাৰ ক্ৰম ওভোতায়'),
     '4 : 5': ('it uses 20 and 25 themselves instead of 80 and 75',
               'ই 80 আৰু 75 ৰ সলনি 20 আৰু 25 ব্যৱহাৰ কৰে'),
     '5 : 4': ('it reverses 4 : 5 as well',
               'ই 4 : 5 ও ওভোতায়')},
    'Check: the numbers 80 and 75 are in the ratio 16 : 15.',
    'পৰীক্ষা: 80 আৰু 75 ৰ অনুপাত 16 : 15।')

ROWS[31] = (
    'Multiply the factors: 1.25 × 0.75 = 0.9375, so the net change is a decrease of 6.25%.',
    'গুণক পূৰণ কৰা: 1.25 × 0.75 = 0.9375, গতিকে 6.25% হ্ৰাস।',
    {'no change': ('it assumes a 25% rise and a 25% fall cancel out',
                   'ই 25% বৃদ্ধি আৰু 25% হ্ৰাস এটাই আনটো বাতিল কৰে বুলি ধৰে'),
     'an increase of 6.25%': ('it gets the size right but the direction wrong',
                             'ই মান শুদ্ধ কিন্তু দিশ ভুল'),
     'a decrease of 5%': ('it subtracts 25 − 20 instead of multiplying the factors',
                          'ই গুণ নকৰি 25 − 20 কৰে')},
    'Check: a 25% rise then a 25% fall leaves 93.75%, a fall of 6.25%.',
    'পৰীক্ষা: 25% বৃদ্ধি তাৰ পিছত 25% হ্ৰাসত 93.75% থাকে, অৰ্থাৎ 6.25% কম।')

ROWS[32] = (
    'Those passing at least one subject are 70 + 80 − 65 = 85%, so 100 − 85 = 15% failed in both.',
    'অন্তত এটা বিষয়ত পাছ 70 + 80 − 65 = 85%, গতিকে 100 − 85 = 15% দুয়োটাতে ফেইল।',
    {'10%': ('it subtracts 80 − 70 instead of using the inclusion–exclusion sum',
             'ই অন্তৰ্ভুক্তি-বৰ্জন যোগ নকৰি 80 − 70 কৰে'),
     '20%': ('it subtracts 80 − 65',
             'ই 80 − 65 কৰে'),
     '5%': ('it subtracts 70 − 65',
            'ই 70 − 65 কৰে')},
    'Check: 15% of the students failed in both subjects.',
    'পৰীক্ষা: 15% ছাত্ৰই দুয়ো বিষয়তে ফেইল কৰিছে।')

ROWS[33] = (
    'If 8% of the number is 40, the number is 40 ÷ 0.08 = 500.',
    'সংখ্যাৰ 8% = 40 হ\'লে সংখ্যা = 40 ÷ 0.08 = 500।',
    {'480': ('it adds 440 to 40 without any ratio',
             'ই অনুপাত নোহোৱাকৈ 40 ত 440 যোগ কৰে'),
     '400': ('it divides 40 by 0.1',
             'ই 40 ক 0.1 ৰে ভাগ কৰে'),
     '520': ('it adds 20 to 500 without any ratio',
             'ই অনুপাত নোহোৱাকৈ 500 ত 20 যোগ কৰে')},
    'Check: 8% of 500 is 40.', 'পৰীক্ষা: 500 ৰ 8% = 40।')

ROWS[34] = (
    'Marked price is 1.4 times cost and the sale price is 0.75 of that, so 1.4 × 0.75 = 1.05 times cost, a profit of 5%.',
    'চিহ্নিত মূল্য 1.4 গুণ, বিক্ৰী মূল্য তাৰ 0.75, গতিকে 1.4 × 0.75 = 1.05 গুণ, লাভ 5%।',
    {'10%': ('it adds 15 to 40 and takes 25 off the wrong base',
             'ই ভুল ভিত্তিত 40 ত 15 যোগ কৰি 25 বিয়োগ কৰে'),
     '15%': ('it subtracts the discount from the mark-up, 40 − 25',
             'ই 40 − 25 কৰি বট্টা বিয়োগ কৰে'),
     'no profit': ('it assumes 1.4 × 0.75 equals 1',
                   'ই 1.4 × 0.75 = 1 বুলি ধৰে')},
    'Check: a 40% mark-up with a 25% discount gives 5% profit.',
    'পৰীক্ষা: 40% বঢ়োৱা মূল্যত 25% বট্টা দিলে 5% লাভ।')

ROWS[35] = (
    'Marked price is 1.5 times cost and the sale price is 0.8 of that, so 1.5 × 0.8 = 1.2 times cost, a profit of 20%.',
    'চিহ্নিত মূল্য 1.5 গুণ, বিক্ৰী মূল্য তাৰ 0.8, গতিকে 1.2 গুণ, লাভ 20%।',
    {'30%': ('it subtracts 50 − 20 instead of multiplying the factors',
             'ই গুণ নকৰি 50 − 20 কৰে'),
     '25%': ('it loses the cross term 50% of 20%',
             'ই 50% ৰ 20% মধ্যম পদ হেৰুৱায়'),
     '10%': ('it divides 50 by 5 without any reason',
             'ই কাৰণ নোহোৱাকৈ 50 ক 5 ৰে ভাগ কৰে')},
    'Check: a 50% mark-up with a 20% discount gives 20% profit.',
    'পৰীক্ষা: 50% বঢ়োৱা মূল্যত 20% বট্টা দিলে 20% লাভ।')

ROWS[36] = (
    'Apply the discounts one after the other: 500 × 0.8 = 400 and 400 × 0.9 = 360.',
    'বট্টা ক্ৰমে প্ৰয়োগ কৰা: 500 × 0.8 = 400, 400 × 0.9 = 360।',
    {'₹350': ('it subtracts 30% of ₹500 once instead of compounding',
              'ই একেলগে 30% বিয়োগ কৰে, ক্ৰমে নকৰে'),
     '₹375': ('it applies a single 25% discount',
              'ই একক 25% বট্টা দিয়ে'),
     '₹400': ('it applies only the first discount',
              'ই মাথোঁ প্ৰথম বট্টা দিয়ে')},
    'Check: ₹500 with 20% then 10% off sells at ₹360.',
    'পৰীক্ষা: ₹500 ত 20% তাৰ পিছত 10% বট্টাত বিক্ৰী মূল্য ₹360।')

ROWS[37] = (
    'Take B as 100, so A is 60; then B is 40 more than A, which is 40/60 = 66 2/3% of A.',
    'B = 100 ধৰা, A = 60; B, A তকৈ 40 বেছি, অৰ্থাৎ 40/60 = 66 2/3%।',
    {'40%': ('it repeats the given figure without changing the base to A',
             'ই ভিত্তি A নকৰি দিয়া সংখ্যাটোৱেই পুনৰায় দিয়ে'),
     '60%': ('it divides 60 by 100 instead of 40 by 60',
             'ই 40 ক 60 ৰে ভাগ নকৰি 60 ক 100 ৰে ভাগ কৰে'),
     '50%': ('it divides 40 by 80',
             'ই 40 ক 80 ৰে ভাগ কৰে')},
    'Check: B is 66 2/3% more than A when A is 40% less than B.',
    'পৰীক্ষা: A, B তকৈ 40% কম হ\'লে B, A তকৈ 66 2/3% বেছি।')

ROWS[38] = (
    'The rise is 1500 − 1200 = 300, and 300/1200 × 100 = 25%.',
    'বৃদ্ধি 1500 − 1200 = 300, আৰু 300/1200 × 100 = 25%।',
    {'20%': ('it divides 300 by the new figure 1500',
             'ই 300 ক নতুন সংখ্যা 1500 ৰে ভাগ কৰে'),
     '30%': ('it divides 300 by 1000',
             'ই 300 ক 1000 ৰে ভাগ কৰে'),
     '24%': ('it divides 300 by 1250',
             'ই 300 ক 1250 ৰে ভাগ কৰে')},
    'Check: 1200 to 1500 is a rise of 25%.', 'পৰীক্ষা: 1200 ৰ পৰা 1500 = 25% বৃদ্ধি।')

ROWS[39] = (
    'Expenditure changes by 1.1 × 0.9 = 0.99, so it falls by 1%.',
    'ব্যয় 1.1 × 0.9 = 0.99 গুণ হয়, গতিকে 1% কমে।',
    {'remains the same': ('it assumes a 10% rise and a 10% fall cancel out',
                          'ই 10% বৃদ্ধি আৰু 10% হ্ৰাস এটাই আনটো বাতিল কৰে বুলি ধৰে'),
     'rises by 1%': ('it gets the size right but the direction wrong',
                     'ই মান শুদ্ধ কিন্তু দিশ ভুল'),
     'rises by 10%': ('it takes the price rise alone and ignores the fall in consumption',
                      'ই মূল্যৰ বৃদ্ধি লৈ ভোগৰ হ্ৰাস পাহৰে')},
    'Check: a 10% price rise with 10% less consumption cuts the bill by 1%.',
    'পৰীক্ষা: মূল্য 10% বাঢ়ি ভোগ 10% কমিলে ব্যয় 1% কমে।')

ROWS[40] = (
    'The new fraction is 1.2/0.8 = 1.5 times the old one.',
    'নতুন ভগ্নাংশ = 1.2/0.8 = 1.5 গুণ।',
    {'1.4 times': ('it adds 1.2 and 0.2 instead of dividing',
                   'ই ভাগ নকৰি 1.2 আৰু 0.2 যোগ কৰে'),
     '1.2 times': ('it counts the numerator change only',
                   'ই মাথোঁ লৱণকৰ পৰিৱৰ্তন গণে'),
     '1.6 times': ('it adds 1.2 and 0.4',
                   'ই 1.2 আৰু 0.4 যোগ কৰে')},
    'Check: the fraction becomes 1.5 times as large.', 'পৰীক্ষা: ভগ্নাংশ 1.5 গুণ হয়।')

ROWS[41] = (
    'From 0.15A = 0.20B we get A/B = 0.20/0.15 = 4/3, so A : B is 4 : 3.',
    '0.15A = 0.20B ৰ পৰা A/B = 4/3, গতিকে A : B = 4 : 3।',
    {'3 : 4': ('it inverts the ratio',
               'ই অনুপাত ওভোতায়'),
     '5 : 4': ('it swaps the percentages as 20 : 16',
               'ই শতাংশ 20 : 16 ধৰি লয়'),
     '4 : 5': ('it mixes the inverted ratio with the wrong pair',
               'ই ওভোতা অনুপাত ভুল যোৰৰ লগত মিহলায়')},
    'Check: 15% of 4 equals 20% of 3.', 'পৰীক্ষা: 4 ৰ 15% = 3 ৰ 20%।')

ROWS[42] = (
    'Girls are 40% of 60, which is 24, so the boys are 60 − 24 = 36.',
    'ছোৱালী 60 ৰ 40% = 24, গতিকে ল\'ৰা 60 − 24 = 36।',
    {'24': ('it gives the number of girls',
            'ই ছোৱালীৰ সংখ্যা দিয়ে'),
     '30': ('it splits the class into two equal halves',
            'ই শ্ৰেণী দুভাগত সমানকৈ ভাগ কৰে'),
     '40': ('it copies the percentage 40 as a count',
            'ই 40 শতাংশক সংখ্যা হিচাপে লয়')},
    'Check: 36 boys are 60% of the class of 60.', 'পৰীক্ষা: 36 ল\'ৰা 60 ৰ 60%।')

ROWS[43] = (
    'Savings are a fixed 30% of income, so a 20% higher income gives 30% × 1.2 of the old income, which is 20% more savings.',
    'সাঁচ আয়ৰ 30%, আয় 1.2 গুণ হ\'লে সাঁচো 1.2 গুণ, অৰ্থাৎ 20% বাঢ়ে।',
    {'30%': ('it copies the saving rate instead of the income change',
             'ই আয়ৰ পৰিৱৰ্তনৰ সলনি সাঁচৰ হাৰ দিয়ে'),
     '24%': ('it takes 30% of the 20% rise',
             'ই 20% বৃদ্ধিৰ 30% লয়'),
     '6%': ('it subtracts 24 from 30',
            'ই 30 ৰ পৰা 24 বিয়োগ কৰে')},
    'Check: savings rise by 20% when income rises by 20% at a fixed rate.',
    'পৰীক্ষা: হাৰ স্থিৰ থাকিলে আয় 20% বঢ়া হ\'লে সাঁচো 20% বাঢ়ে।')

ROWS[44] = (
    'The margin is 55% − 45% = 10% of 8000, which is 800 votes.',
    'ব্যৱধান 55% − 45% = 8000 ৰ 10% = 800 ভোট।',
    {'1000': ('it takes the margin as 12.5%',
              'ই ব্যৱধান 12.5% ধৰে'),
     '600': ('it takes the margin as 7.5%',
             'ই ব্যৱধান 7.5% ধৰে'),
     '400': ('it takes the margin as 5%',
             'ই ব্যৱধান 5% ধৰে')},
    'Check: 4400 − 3600 = 800 votes of margin.', 'পৰীক্ষা: 4400 − 3600 = 800 ভোটৰ ব্যৱধান।')

ROWS[45] = (
    'The new price is 0.75 of the old, so the raise must be 0.25/0.75 = 1/3, that is 33 1/3%.',
    'নতুন মূল্য 0.75 গুণ, গতিকে 0.25/0.75 = 1/3 = 33 1/3% বঢ়াব লাগে।',
    {'25%': ('it copies the fall instead of taking 25 out of 75',
             'ই 75 ৰ পৰা 25 নলৈ হ্ৰাসৰ সমান ধৰে'),
     '30%': ('it has no basis in the ratio 25/75',
             '25/75 অনুপাতৰ লগত সম্পৰ্ক নাই'),
     '20%': ('it divides 25 by 125',
             'ই 25 ক 125 ৰে ভাগ কৰে')},
    'Check: ₹100 cut to ₹75 must rise by 33 1/3% to return to ₹100.',
    'পৰীক্ষা: ₹100 ৰ পৰা ₹75 হ\'লে পুনৰ ₹100 লৈ 33 1/3% বঢ়াব লাগে।')

ROWS[46] = (
    'The percentage is 480/600 × 100 = 80%.',
    'শতাংশ = 480/600 × 100 = 80%।',
    {'75%': ('it takes 450 out of 600',
             'ই 600 ৰ পৰা 450 ধৰে'),
     '85%': ('it takes 510 out of 600',
             'ই 600 ৰ পৰা 510 ধৰে'),
     '78%': ('it rounds 80 down to 78',
             'ই 80 ক 78 লৈ তললৈ ঘূৰায়')},
    'Check: 480 out of 600 is 80%.', 'পৰীক্ষা: 600 ৰ 480 = 80%।')

ROWS[47] = (
    'Multiply the factors: 20000 × 1.05 × 0.95 = 19950, because the 5% fall is taken on the larger figure.',
    'গুণক পূৰণ কৰা: 20000 × 1.05 × 0.95 = 19950, কাৰণ 5% হ্ৰাস ডাঙৰ সংখ্যাৰ ওপৰত হয়।',
    {'20000': ('it assumes a 5% rise and a 5% fall cancel out',
               'ই 5% বৃদ্ধি আৰু 5% হ্ৰাস এটাই আনটো বাতিল কৰে বুলি ধৰে'),
     '20100': ('it adds 100 to the starting figure',
               'ই আৰম্ভণি সংখ্যাত 100 যোগ কৰে'),
     '19800': ('it subtracts 200 from the starting figure',
               'ই আৰম্ভণি সংখ্যাৰ পৰা 200 বিয়োগ কৰে')},
    'Check: 20000 becomes 19950 after a 5% rise and a 5% fall.',
    'পৰীক্ষা: 5% বৃদ্ধি আৰু 5% হ্ৰাসৰ পিছত 20000 ৰ পৰা 19950 হয়।')

ROWS[48] = (
    'Those failing at least one subject are 25 + 30 − 10 = 45%, so 100 − 45 = 55% passed in both.',
    'অন্তত এটা বিষয়ত ফেইল 25 + 30 − 10 = 45%, গতিকে 100 − 45 = 55% দুয়োটাতে পাছ।',
    {'45%': ('it is the figure for failing at least one subject',
             'ই অন্তত এটা বিষয়ত ফেইলৰ সংখ্যা'),
     '50%': ('it subtracts 10 from 60 instead of the correct sum',
             'ই শুদ্ধ যোগৰ সলনি 60 ৰ পৰা 10 বিয়োগ কৰে'),
     '60%': ('it adds 25 and 30 and ignores the overlap',
             'ই 25 আৰু 30 যোগ কৰি ওপৰত পৰা অংশ পাহৰে')},
    'Check: 55% of the candidates passed in both subjects.',
    'পৰীক্ষা: 55% প্ৰাৰ্থীয়ে দুয়ো বিষয়তে পাছ কৰিছে।')

ROWS[49] = (
    'Write the smaller number as 0.125 of the larger; then 1.125 of the larger is 81, so the larger is 72 and the smaller is 9.',
    'সৰুটো ডাঙৰটোৰ 0.125; 1.125 গুণ = 81, গতিকে ডাঙৰ 72 আৰু সৰু 9।',
    {'8 and 73': ('8/73 is about 11%, not 12.5%',
                  '8/73 প্ৰায় 11%, 12.5% নহয়'),
     '10 and 71': ('10/71 is about 14%, not 12.5%',
                   '10/71 প্ৰায় 14%, 12.5% নহয়'),
     '12 and 69': ('12/69 is about 17%, not 12.5%',
                   '12/69 প্ৰায় 17%, 12.5% নহয়')},
    'Check: 9 is 12.5% of 72 and 9 + 72 = 81.', 'পৰীক্ষা: 72 ৰ 12.5% = 9 আৰু 9 + 72 = 81।')

ROWS[50] = (
    'Defective articles are 5% of 500 = 25, so the good ones are 500 − 25 = 475.',
    'ত্ৰুটিপূৰ্ণ 500 ৰ 5% = 25, গতিকে ভাল = 500 − 25 = 475।',
    {'450': ('it takes 10% as defective',
             'ই 10% ত্ৰুটিপূৰ্ণ ধৰে'),
     '480': ('it takes 4% as defective',
             'ই 4% ত্ৰুটিপূৰ্ণ ধৰে'),
     '425': ('it takes 15% as defective',
             'ই 15% ত্ৰুটিপূৰ্ণ ধৰে')},
    'Check: 25 of 500 are defective, leaving 475 good.',
    'পৰীক্ষা: 500 ৰ 25 ত্ৰুটিপূৰ্ণ, গতিকে 475 ভাল।')

ROWS[51] = (
    'One year of 12.5% depreciation keeps 87.5%, so 24,000 × 0.875 = ₹21,000.',
    'এবছৰত 12.5% অৱক্ষয়ত 87.5% থাকে, গতিকে 24,000 × 0.875 = ₹21,000।',
    {'₹21,500': ('it subtracts ₹2,500 instead of ₹3,000',
                 'ই ₹3,000 ৰ সলনি ₹2,500 বিয়োগ কৰে'),
     '₹20,000': ('it subtracts about 16.7%',
                 'ই প্ৰায় 16.7% বিয়োগ কৰে'),
     '₹22,000': ('it subtracts ₹2,000, about 8.3%',
                 'ই ₹2,000, অৰ্থাৎ প্ৰায় 8.3% বিয়োগ কৰে')},
    'Check: ₹24,000 loses 12.5% to become ₹21,000.',
    'পৰীক্ষা: ₹24,000 ৰ 12.5% কমি ₹21,000 হয়।')

ROWS[52] = (
    'Take C as 100; then B is 125 and A is 1.2 × 125 = 150, so A is 50% more than C.',
    'C = 100 ধৰা; B = 125, A = 1.2 × 125 = 150, গতিকে A, C তকৈ 50% বেছি।',
    {'45%': ('it adds 20 and 25 instead of compounding',
             'ই চক্ৰবৃদ্ধি নকৰি 20 আৰু 25 যোগ কৰে'),
     '40%': ('it loses the cross term 20% of 25%',
             'ই 20% ৰ 25% মধ্যম পদ হেৰুৱায়'),
     '55%': ('it adds 5 to the correct 50%',
             'ই শুদ্ধ 50% ত 5 যোগ কৰে')},
    'Check: 20% then 25% above C makes A 50% above C.',
    'পৰীক্ষা: C তকৈ 20% তাৰ পিছত 25% = A, C তকৈ 50% বেছি।')

ROWS[53] = (
    'He needed 40% and fell short by 50, so the pass mark is 190 + 50 = 240; then 0.4 × maximum = 240 gives 600.',
    '40% লাগিছিল, 50 কম হ\'ল, গতিকে পাছৰ নম্বৰ 240; 0.4 × সৰ্বোচ্চ = 240 → 600।',
    {'500': ('it divides 240 by 0.48',
             'ই 240 ক 0.48 ৰে ভাগ কৰে'),
     '550': ('it divides 240 by 0.44',
             'ই 240 ক 0.44 ৰে ভাগ কৰে'),
     '650': ('it divides 260 by 0.4',
             'ই 260 ক 0.4 ৰে ভাগ কৰে')},
    'Check: 40% of 600 is 240 and 190 is 50 short of it.',
    'পৰীক্ষা: 600 ৰ 40% = 240, 190 তাৰ পৰা 50 কম।')

ROWS[54] = (
    'Men are 60% of the staff, so the total is 480 ÷ 0.6 = 800.',
    'পুৰুষ 60%, গতিকে মুঠ = 480 ÷ 0.6 = 800।',
    {'750': ('it divides 480 by 0.64',
             'ই 480 ক 0.64 ৰে ভাগ কৰে'),
     '900': ('it divides 480 by 0.53',
             'ই 480 ক 0.53 ৰে ভাগ কৰে'),
     '720': ('it divides 480 by 0.667',
             'ই 480 ক 0.667 ৰে ভাগ কৰে')},
    'Check: 60% of 800 employees is 480 men.', 'পৰীক্ষা: 800 কৰ্মচাৰীৰ 60% = 480 পুৰুষ।')

ROWS[55] = (
    'Milk is 40% of 60 litres, which is 60 × 0.4 = 24 litres.',
    'গাখীৰ 60 লিটাৰৰ 40% = 24 লিটাৰ।',
    {'36 litres': ('it gives the rest of the mixture, not the milk',
                   'ই গাখীৰ নহয়, বাকী মিশ্ৰণটো দিয়ে'),
     '20 litres': ('it takes 1/3 of the mixture',
                   'ই মিশ্ৰণৰ 1/3 লয়'),
     '25 litres': ('it takes 5/12 of the mixture',
                   'ই মিশ্ৰণৰ 5/12 লয়')},
    'Check: 40% of 60 litres is 24 litres of milk.',
    'পৰীক্ষা: 60 লিটাৰৰ 40% = 24 লিটাৰ গাখীৰ।')

ROWS[56] = (
    'From x/100 × 75 = 45 we get 75x = 4500, so x = 60.',
    'x/100 × 75 = 45 → 75x = 4500 → x = 60।',
    {'50': ('it divides 45 by 0.9',
            'ই 45 ক 0.9 ৰে ভাগ কৰে'),
     '55': ('it divides 45 by 0.82',
            'ই 45 ক 0.82 ৰে ভাগ কৰে'),
     '65': ('it adds 5 to the correct 60',
            'ই শুদ্ধ 60 ত 5 যোগ কৰে')},
    'Check: 60% of 75 is 45.', 'পৰীক্ষা: 75 ৰ 60% = 45।')

ROWS[57] = (
    'The two results differ by 45% − 30% = 15% of the maximum, and in marks by 60 + 30 = 90, so the maximum is 90 ÷ 0.15 = 600.',
    'পাৰ্থক্য 15% = 60 + 30 = 90 নম্বৰ, গতিকে সৰ্বোচ্চ = 90 ÷ 0.15 = 600।',
    {'500': ('it divides 90 by 0.18',
             'ই 90 ক 0.18 ৰে ভাগ কৰে'),
     '700': ('it divides 105 by 0.15',
             'ই 105 ক 0.15 ৰে ভাগ কৰে'),
     '550': ('it divides 82.5 by 0.15',
             'ই 82.5 ক 0.15 ৰে ভাগ কৰে')},
    'Check: with 600 marks, 30% is 180 and the pass mark 240 is 60 more.',
    'পৰীক্ষা: 600 নম্বৰত 30% = 180, পাছৰ নম্বৰ 240, অৰ্থাৎ 60 বেছি।')

ROWS[58] = (
    'The percentage is 7/35 × 100 = 20%.',
    'শতাংশ = 7/35 × 100 = 20%।',
    {'25%': ('it divides 7 by 28',
             'ই 7 ক 28 ৰে ভাগ কৰে'),
     '15%': ('it divides 7 by about 47',
             'ই 7 ক প্ৰায় 47 ৰে ভাগ কৰে'),
     '18%': ('it rounds 20 down to 18',
             'ই 20 ক 18 লৈ তললৈ ঘূৰায়')},
    'Check: 7 is 20% of 35.', 'পৰীক্ষা: 35 ৰ 20% = 7।')

ROWS[59] = (
    'Consumption must become 1.08 ÷ 1.20 = 0.9 of its old value, so it must fall by 10%.',
    'ভোগ 1.08 ÷ 1.20 = 0.9 গুণ হ\'ব লাগে, গতিকে 10% কমিব লাগে।',
    {'12%': ('it subtracts 20 − 8 instead of dividing the factors',
             'ই ভাগ নকৰি 20 − 8 কৰে'),
     '8%': ('it copies the rise in expenditure as the cut',
           'ই ব্যয়ৰ বৃদ্ধিৰ সমান কৰ্তন ধৰে'),
     '15%': ('it divides 0.18 by 1.2',
             'ই 0.18 ক 1.2 ৰে ভাগ কৰে')},
    'Check: a 20% price rise with 10% less consumption raises the bill by 8%.',
    'পৰীক্ষা: মূল্য 20% বাঢ়ি ভোগ 10% কমিলে ব্যয় 8% বাঢ়ে।')

ROWS[60] = (
    'Multiply the factors: 1.25 × 0.8 = 1, so the price returns exactly to its old level and there is no change.',
    'গুণক পূৰণ কৰা: 1.25 × 0.8 = 1, গতিকে মূল্য পূৰ্বৰ পৰ্যায়লৈ ঘূৰি আহে, একো সলনি নহয়।',
    {'an increase of 5%': ('it subtracts 25 − 20 instead of multiplying the factors',
                           'ই গুণ নকৰি 25 − 20 কৰে'),
     'a decrease of 5%': ('it reverses the sign of that subtraction',
                          'ই সেই বিয়োগৰ চিহ্ন ওভোতায়'),
     'an increase of 2.5%': ('it halves the wrong 5%',
                             'ই ভুল 5% ক আধা কৰে')},
    'Check: a 25% rise then a 20% fall leaves the price unchanged.',
    'পৰীক্ষা: 25% বৃদ্ধি তাৰ পিছত 20% হ্ৰাসত মূল্য অপৰিৱৰ্তিত।')

ROWS[61] = (
    'Subtract 25 first: 75 − 25 = 50, so 25% of the number is 50 and the number is 200.',
    'প্ৰথমে 25 বিয়োগ কৰা: 75 − 25 = 50, গতিকে সংখ্যাৰ 25% = 50, সংখ্যা = 200।',
    {'150': ('it takes 25% of 150 as 37.5, which does not reach 75',
             'ই 150 ৰ 25% = 37.5 লয়, যি 75 নাপায়'),
     '250': ('it adds 50 to 200 without any ratio',
             'ই অনুপাত নোহোৱাকৈ 200 ত 50 যোগ কৰে'),
     '180': ('it takes 25% of 180 as 45, ten short of 50',
             'ই 180 ৰ 25% = 45 লয়, 50 তকৈ দহ কম')},
    'Check: 25% of 200 is 50 and 50 + 25 = 75.', 'পৰীক্ষা: 200 ৰ 25% = 50 আৰু 50 + 25 = 75।')

ROWS[62] = (
    'Men and women take 55% + 40% = 95%, so the children are 5% of the village; 200 ÷ 0.05 = 4000.',
    'পুৰুষ আৰু মহিলা 95%, গতিকে ল\'ৰা-ছোৱালী 5%; 200 ÷ 0.05 = 4000।',
    {'3000': ('it divides 200 by 0.0667',
              'ই 200 ক 0.0667 ৰে ভাগ কৰে'),
     '5000': ('it divides 200 by 0.04',
              'ই 200 ক 0.04 ৰে ভাগ কৰে'),
     '3600': ('it divides 200 by 0.0556',
              'ই 200 ক 0.0556 ৰে ভাগ কৰে')},
    'Check: 5% of 4000 is 200 children.', 'পৰীক্ষা: 4000 ৰ 5% = 200 ল\'ৰা-ছোৱালী।')

ROWS[63] = (
    'The original sum grew by 25% to 2500, so it was 2500 ÷ 1.25 = ₹2000.',
    'মূল ধন 25% বাঢ়ি 2500 হ\'ল, গতিকে মূল = 2500 ÷ 1.25 = ₹2000।',
    {'₹1875': ('it takes 25% of the answer 2500 instead of of the original',
               'ই মূল ধনৰ নহয়, 2500 ৰ 25% বিয়োগ কৰে'),
     '₹2100': ('it subtracts ₹400 without any ratio',
               'ই অনুপাত নোহোৱাকৈ ₹400 বিয়োগ কৰে'),
     '₹2250': ('it subtracts ₹250 without any ratio',
               'ই অনুপাত নোহোৱাকৈ ₹250 বিয়োগ কৰে')},
    'Check: ₹2000 increased by 25% is ₹2500.', 'পৰীক্ষা: ₹2000 ৰ 25% বৃদ্ধি = ₹2500।')

ROWS[64] = (
    'Both terms are multiplied by 1.2, so the factor cancels and the value of the fraction is unchanged.',
    'দুয়ো পদ 1.2 ৰে পূৰণ হয়, গতিকে গুণক বাতিল হৈ ভগ্নাংশৰ মূল্য অপৰিৱৰ্তিত থাকে।',
    {'increases by 20%': ('it looks at the numerator alone',
                          'ই মাথোঁ লৱণক চায়'),
     'decreases by 20%': ('it looks at the denominator alone and reverses the sign',
                          'ই মাথোঁ হৰণক চাই চিহ্ন ওভোতায়'),
     'increases by 44%': ('it squares the 20% as if the fraction were a product of two factors',
                          'ই ভগ্নাংশক দুটা গুণকৰ গুণফল ধৰি 20% ৰ বৰ্গ কৰে')},
    'Check: a 20% rise in both terms leaves the fraction unchanged.',
    'পৰীক্ষা: দুয়ো পদ 20% বঢ়া হ\'লে ভগ্নাংশ অপৰিৱৰ্তিত।')

ROWS[65] = (
    'The rate is 24,000/4,00,000 × 100 = 6%.',
    'হাৰ = 24,000/4,00,000 × 100 = 6%।',
    {'5%': ('it takes the tax as ₹20,000',
            'ই কৰ ₹20,000 ধৰে'),
     '8%': ('it takes the tax as ₹32,000',
            'ই কৰ ₹32,000 ধৰে'),
     '4%': ('it takes the tax as ₹16,000',
            'ই কৰ ₹16,000 ধৰে')},
    'Check: 6% of ₹4,00,000 is ₹24,000.', 'পৰীক্ষা: ₹4,00,000 ৰ 6% = ₹24,000।')

ROWS[66] = (
    'The percentage is 20/25 × 100 = 80%.',
    'শতাংশ = 20/25 × 100 = 80%।',
    {'75%': ('it takes 18.75 out of 25',
             'ই 25 ৰ পৰা 18.75 ধৰে'),
     '85%': ('it takes 21.25 out of 25',
             'ই 25 ৰ পৰা 21.25 ধৰে'),
     '78%': ('it rounds 80 down to 78',
             'ই 80 ক 78 লৈ তললৈ ঘূৰায়')},
    'Check: 20 correct out of 25 is 80%.', 'পৰীক্ষা: 25 ৰ 20 শুদ্ধ = 80%।')

ROWS[67] = (
    'Simple interest is P × R × T ÷ 100 = 8000 × 12 × 2 ÷ 100 = ₹1,920.',
    'সৰল সুত = P × R × T ÷ 100 = 8000 × 12 × 2 ÷ 100 = ₹1,920।',
    {'₹1,600': ('it takes the rate as 10%',
                'ই হাৰ 10% ধৰে'),
     '₹2,000': ('it takes the rate as 12.5%',
                'ই হাৰ 12.5% ধৰে'),
     '₹1,800': ('it takes the rate as 11.25%',
                'ই হাৰ 11.25% ধৰে')},
    'Check: 12% of ₹8,000 for two years is ₹1,920.', 'পৰীক্ষা: ₹8,000 ৰ 12% দুবছৰত ₹1,920।')

ROWS[68] = (
    'Successive rises multiply: 1.1 × 1.2 = 1.32, so the total increase is 32%.',
    'ক্ৰমিক বৃদ্ধি পূৰণ হয়: 1.1 × 1.2 = 1.32, গতিকে মুঠ বৃদ্ধি 32%।',
    {'30%': ('it adds 10 and 20 instead of multiplying the factors',
             'ই গুণ নকৰি 10 আৰু 20 যোগ কৰে'),
     '28%': ('it loses the cross term 10% of 20%',
             'ই 10% ৰ 20% মধ্যম পদ হেৰুৱায়'),
     '34%': ('it adds 4 to the correct 32%',
             'ই শুদ্ধ 32% ত 4 যোগ কৰে')},
    'Check: a 10% then a 20% rise is a single rise of 32%.',
    'পৰীক্ষা: 10% তাৰ পিছত 20% বৃদ্ধি = একক 32% বৃদ্ধি।')

ROWS[69] = (
    'The 200 failures are 20% of the candidates, so the number who appeared is 200 ÷ 0.2 = 1000.',
    '200 ফেইল = 20%, গতিকে পৰীক্ষা দিয়াৰ সংখ্যা = 200 ÷ 0.2 = 1000।',
    {'800': ('it divides 200 by 0.25',
             'ই 200 ক 0.25 ৰে ভাগ কৰে'),
     '1200': ('it divides 200 by 0.1667',
              'ই 200 ক 0.1667 ৰে ভাগ কৰে'),
     '900': ('it divides 200 by 0.222',
             'ই 200 ক 0.222 ৰে ভাগ কৰে')},
    'Check: 20% of 1000 candidates is 200 failures.',
    'পৰীক্ষা: 1000 প্ৰাৰ্থীৰ 20% = 200 ফেইল।')

ROWS[70] = (
    'The discount is ₹800 − ₹680 = ₹120, and 120/800 × 100 = 15%.',
    'বট্টা ₹800 − ₹680 = ₹120, আৰু 120/800 × 100 = 15%।',
    {'20%': ('it divides 160 by 800',
             'ই 160 ক 800 ৰে ভাগ কৰে'),
     '12%': ('it divides 96 by 800',
             'ই 96 ক 800 ৰে ভাগ কৰে'),
     '18%': ('it divides 144 by 800',
             'ই 144 ক 800 ৰে ভাগ কৰে')},
    'Check: a ₹120 cut on ₹800 is 15%.', 'পৰীক্ষা: ₹800 ত ₹120 কৰ্তন = 15%।')
