"""Reasoning for rows 25-49 of batch 1257, average."""

ROWS = {}

ROWS[25] = (
    'The total is the average times the count: 68 × 5 = 340 marks.',
    'মুঠ = গড় × সংখ্যা = 68 × 5 = 340।',
    {'330': ('it takes 66 × 5',
             'ই 66 × 5 লয়'),
     '350': ('it takes 70 × 5',
             'ই 70 × 5 লয়'),
     '360': ('it takes 72 × 5',
             'ই 72 × 5 লয়')},
    'Check: 340/5 = 68.', 'পৰীক্ষা: 340 ÷ 5 = 68।')

ROWS[26] = (
    'Equal distances need the harmonic mean: total distance 120 km over 2 + 1 = 3 hours gives 40 km/h.',
    'সমান দূৰত্বত সামঞ্জস্যিক গড়: 120 কিমি / 3 ঘণ্টা = 40 কিমি/ঘণ্টা।',
    {'45 km/h': ('it takes the arithmetic mean of 30 and 60',
                 'ই 30 আৰু 60 ৰ সাধাৰণ গড় লয়'),
     '50 km/h': ('it takes 2 × 30 × 60 / 72',
                 'ই 3600 ক 72 ৰে ভাগ কৰে'),
     '35 km/h': ('it takes 120 km over 3.4 hours',
                 'ই 120 কিমি 3.4 ঘণ্টাত ধৰে')},
    'Check: 120/3 = 40 km/h.', 'পৰীক্ষা: 120 ÷ 3 = 40 কিমি/ঘণ্টা।')

ROWS[27] = (
    'For equal distances the average speed is 2uv/(u + v) = 2 × 20 × 30/50 = 24 km/h.',
    'সমান দূৰত্বৰ গড় গতি 2uv/(u + v) = 1200/50 = 24 কিমি/ঘণ্টা।',
    {'25 km/h': ('it takes the arithmetic mean of 20 and 30',
                 'ই 20 আৰু 30 ৰ সাধাৰণ গড় লয়'),
     '26 km/h': ('it takes 2uv/(u + v) as 26',
                 'ই 2uv/(u + v) ক 26 ধৰে'),
     '22 km/h': ('it takes 1200/54',
                 'ই 1200 ক 54 ৰে ভাগ কৰে')},
    'Check: with 60 km each way the time is 3 + 2 = 5 hours, and 120/5 = 24.',
    'পৰীক্ষা: 120 ÷ 5 = 24।')

ROWS[28] = (
    'For three equal distances the average speed is 3/(1/10 + 1/30 + 1/60) = 3/(9/60) = 20 km/h.',
    'তিনিটা সমান দূৰত্বৰ গড় গতি 3 ÷ (9/60) = 20 কিমি/ঘণ্টা।',
    {'25 km/h': ('it divides 180 km by 7.2 hours',
                 'ই 180 কিমি 7.2 ঘণ্টাত ধৰে'),
     '30 km/h': ('it takes the middle speed of the three',
                 'ই তিনিৰ মাজৰ গতিটো লয়'),
     '33.33 km/h': ('it takes the arithmetic mean of the three speeds',
                    'ই তিনিওটা গতিৰ সাধাৰণ গড় লয়')},
    'Check: with 60 km at each speed the time is 6 + 2 + 1 = 9 hours, and 180/9 = 20.',
    'পৰীক্ষা: 180 ÷ 9 = 20।')

ROWS[29] = (
    'The twenty numbers total 300 and the first twelve 168, so the last eight hold 132 and their average is 16.5.',
    'মুঠ 300, প্ৰথম বাৰটা 168, শেষ আঠত 132, গড় 16.5।',
    {'16': ('it drops the half',
            'ই আধাখিনি পেলায়'),
     '17': ('it divides 136 by 8',
            'ই 136 ক 8 ৰে ভাগ কৰে'),
     '15.5': ('it divides 124 by 8',
             'ই 124 ক 8 ৰে ভাগ কৰে')},
    'Check: 132/8 = 16.5.', 'পৰীক্ষা: 132 ÷ 8 = 16.5।')

ROWS[30] = (
    'The nine numbers total 108 and the first five 50, so the last four hold 58 and their average is 14.5.',
    'মুঠ 108, প্ৰথম পাঁচ 50, শেষ চাৰিত 58, গড় 14.5।',
    {'14': ('it drops the half',
            'ই আধাখিনি পেলায়'),
     '15': ('it divides 60 by 4',
            'ই 60 ক 4 ৰে ভাগ কৰে'),
     '13.5': ('it divides 54 by 4',
              'ই 54 ক 4 ৰে ভাগ কৰে')},
    'Check: 58/4 = 14.5.', 'পৰীক্ষা: 58 ÷ 4 = 14.5।')

ROWS[31] = (
    'The class total is 1500 and the boys hold 864, so the twelve girls hold 636 and their average is 53.',
    'শ্ৰেণীৰ মুঠ 1500, ল\'ৰাৰ 864, ছোৱালীৰ 636, গড় 53।',
    {'52': ('it divides 624 by 12',
            'ই 624 ক 12 ৰে ভাগ কৰে'),
     '54': ('it divides 648 by 12',
            'ই 648 ক 12 ৰে ভাগ কৰে'),
     '55': ('it divides 660 by 12',
            'ই 660 ক 12 ৰে ভাগ কৰে')},
    'Check: 864 + 636 = 1500, and 1500/30 = 50.', 'পৰীক্ষা: 1500 ÷ 30 = 50।')

ROWS[32] = (
    'The total falls by 20, from 150 to 130, so the new average is 130/5 = 26.',
    'মুঠ 20 কমি 130 হয়, নতুন গড় 26।',
    {'28': ('it raises the total by 20',
            'ই মুঠ 20 বঢ়ায়'),
     '24': ('it lowers the total by 30',
            'ই মুঠ 30 কমায়'),
     '27': ('it lowers the total by 15',
            'ই মুঠ 15 কমায়')},
    'Check: 130/5 = 26.', 'পৰীক্ষা: 130 ÷ 5 = 26।')

ROWS[33] = (
    'Six numbers hold 120 and seven hold 154, so the new number is 154 − 120 = 34.',
    'ছয়টাৰ মুঠ 120, সাতটাৰ 154, নতুন সংখ্যা 34।',
    {'32': ('it takes the seven-number total as 152',
            'ই সাতটাৰ মুঠ 152 ধৰে'),
     '30': ('it adds the two averages 20 and 22',
            'ই 20 আৰু 22 যোগ কৰে'),
     '36': ('it takes the seven-number total as 156',
            'ই সাতটাৰ মুঠ 156 ধৰে')},
    'Check: 120 + 34 = 154, and 154/7 = 22.', 'পৰীক্ষা: 154 ÷ 7 = 22।')

ROWS[34] = (
    'The eight numbers total 200; taking away 30 and 50 leaves 120 over six numbers, so the average is 20.',
    'মুঠ 200, 30 আৰু 50 বাদ দিলে 120 আৰু ছয়টা, গড় 20।',
    {'22': ('it divides 132 by 6',
            'ই 132 ক 6 ৰে ভাগ কৰে'),
     '18': ('it divides 108 by 6',
            'ই 108 ক 6 ৰে ভাগ কৰে'),
     '21': ('it divides 126 by 6',
            'ই 126 ক 6 ৰে ভাগ কৰে')},
    'Check: 120/6 = 20.', 'পৰীক্ষা: 120 ÷ 6 = 20।')

ROWS[35] = (
    'Let the class have n students: 16n + 10 × 15 = 15.5(n + 10) gives 0.5n = 5, so n = 10.',
    'n ছাত্ৰ ধৰা: 16n + 150 = 15.5(n + 10) → 0.5n = 5 → n = 10।',
    {'12': ('it solves 0.5n = 6',
            'ই 0.5n = 6 সমাধান কৰে'),
     '15': ('it solves 0.5n = 7.5',
            'ই 0.5n = 7.5 সমাধান কৰে'),
     '20': ('it solves 0.5n = 10',
            'ই 0.5n = 10 সমাধান কৰে')},
    'Check: 160 + 150 = 310 over 20 students, and 310/20 = 15.5.',
    'পৰীক্ষা: 310 ÷ 20 = 15.5।')

ROWS[36] = (
    'Five consecutive odd numbers average to their middle term 27, so they run 23 to 31 and the largest is 31.',
    'পাঁচটা ক্ৰমিক অযুগ্ম সংখ্যাৰ মাজৰ পদ 27, সংখ্যা 23 ৰ পৰা 31, ডাঙৰ 31।',
    {'29': ('it adds 2 to the average only',
            'ই গড়ত মাথোঁ 2 যোগ কৰে'),
     '33': ('it adds 6 to the average',
            'ই গড়ত 6 যোগ কৰে'),
     '35': ('it adds 8 to the average',
            'ই গড়ত 8 যোগ কৰে')},
    'Check: 23 + 25 + 27 + 29 + 31 = 135, and 135/5 = 27.',
    'পৰীক্ষা: 135 ÷ 5 = 27।')

ROWS[37] = (
    'Nine consecutive numbers average to the middle term 30, so the list starts at 30 − 4 = 26.',
    'নটা ক্ৰমিক সংখ্যাৰ মাজৰ পদ 30, আৰম্ভণি 30 − 4 = 26।',
    {'25': ('it subtracts 5 from the average',
            'ই গড়ৰ পৰা 5 বিয়োগ কৰে'),
     '27': ('it subtracts 3 from the average',
            'ই গড়ৰ পৰা 3 বিয়োগ কৰে'),
     '24': ('it subtracts 6 from the average',
            'ই গড়ৰ পৰা 6 বিয়োগ কৰে')},
    'Check: 26 to 34 averages to 30.', 'পৰীক্ষা: 26 ৰ পৰা 34 ৰ গড় 30।')

ROWS[38] = (
    'Four consecutive even numbers average to the mean of the middle pair 27, so the list is 24, 26, 28, 30 and the largest is 30.',
    'চাৰিটা ক্ৰমিক যুগ্ম সংখ্যাৰ গড় 27, সংখ্যা 24, 26, 28, 30, ডাঙৰ 30।',
    {'28': ('it takes the third number',
            'ই তৃতীয় সংখ্যাটো লয়'),
     '32': ('it adds 5 to the average',
            'ই গড়ত 5 যোগ কৰে'),
     '26': ('it takes the second number',
            'ই দ্বিতীয় সংখ্যাটো লয়')},
    'Check: 24 + 26 + 28 + 30 = 108, and 108/4 = 27.',
    'পৰীক্ষা: 108 ÷ 4 = 27।')

ROWS[39] = (
    'The wrong total was 4600; replacing 64 by 46 takes off 18, so the correct mean is 4582/100 = 45.82.',
    'ভুল মুঠ 4600, 64 ৰ সলনি 46 দিলে 18 কমে, শুদ্ধ গড় 45.82।',
    {'45.5': ('it takes off 50 from the total',
              'ই মুঠৰ পৰা 50 কমায়'),
     '46.18': ('it adds 18 to the total',
               'ই মুঠত 18 যোগ কৰে'),
     '44.82': ('it takes off 118 from the total',
               'ই মুঠৰ পৰা 118 কমায়')},
    'Check: 4582/100 = 45.82.', 'পৰীক্ষা: 4582 ÷ 100 = 45.82।')

ROWS[40] = (
    'The wrong total was 900; replacing 64 by 46 takes off 18, so the correct average is 882/25 = 35.28.',
    'ভুল মুঠ 900, 18 কমি 882, শুদ্ধ গড় 35.28।',
    {'35.5': ('it takes off 12.5 from the average',
              'ই গড়ৰ পৰা 12.5 কমায়'),
     '36.72': ('it adds 18 to the total',
               'ই মুঠত 18 যোগ কৰে'),
     '34.28': ('it takes off 43 from the total',
               'ই মুঠৰ পৰা 43 কমায়')},
    'Check: 882/25 = 35.28.', 'পৰীক্ষা: 882 ÷ 25 = 35.28।')

ROWS[41] = (
    'The wrong total was 300; the two numbers should be 12 and 18 instead of 21 and 81, which takes off 72, so the correct average is 228/10 = 22.8.',
    'ভুল মুঠ 300, 21 + 81 ৰ সলনি 12 + 18 দিলে 72 কমে, শুদ্ধ গড় 22.8।',
    {'24.8': ('it takes off 52 from the total',
              'ই মুঠৰ পৰা 52 কমায়'),
     '25.8': ('it takes off 42 from the total',
              'ই মুঠৰ পৰা 42 কমায়'),
     '21.8': ('it takes off 82 from the total',
              'ই মুঠৰ পৰা 82 কমায়')},
    'Check: 228/10 = 22.8.', 'পৰীক্ষা: 228 ÷ 10 = 22.8।')

ROWS[42] = (
    'Six days hold 6 × 2200 = 13200 and the first five days 5 × 2000 = 10000, so the sixth day sold 3200.',
    'ছয় দিনৰ মুঠ 13200, প্ৰথম পাঁচ দিনৰ 10000, ষষ্ঠ দিন 3200।',
    {'₹3,000': ('it subtracts 10,200 from 13,200',
                'ই 13,200 ৰ পৰা 10,200 বিয়োগ কৰে'),
     '₹2,800': ('it adds 800 to the daily average',
                'ই দৈনিক গড়ত 800 যোগ কৰে'),
     '₹3,500': ('it subtracts 9,700 from 13,200',
                'ই 13,200 ৰ পৰা 9,700 বিয়োগ কৰে')},
    'Check: 10,000 + 3,200 = 13,200, and 13,200/6 = 2,200.',
    'পৰীক্ষা: 13,200 ÷ 6 = 2,200।')

ROWS[43] = (
    'Mon + Tue + Wed = 120 and Tue + Wed + Thu = 123, so with Thursday 42 the pair Tue + Wed is 81 and Monday is 39.',
    'সোম + মঙ্গল + বুধ = 120, মঙ্গল + বুধ + বৃহ = 123, বৃহ 42 হলে মঙ্গল + বুধ = 81, সোম = 39।',
    {'38°': ('it subtracts 81 from 119',
             'ই 119 ৰ পৰা 81 বিয়োগ কৰে'),
     '40°': ('it takes Monday as the average of the first three',
             'ই সোমবাৰক প্ৰথম তিনিৰ গড় ধৰে'),
     '41°': ('it takes Thursday\'s temperature for Monday',
             'ই বৃহস্পতিবাৰৰ উষ্ণতা সোমবাৰৰ বাবে লয়')},
    'Check: 39 + 81 = 120, and 81 + 42 = 123.', 'পৰীক্ষা: 39 + 81 = 120, 81 + 42 = 123।')

ROWS[44] = (
    'The three numbers total 45 and the first two 24, so the third is 21.',
    'তিনিটাৰ মুঠ 45, প্ৰথম দুটাৰ 24, তৃতীয়টো 21।',
    {'18': ('it takes the total as 42',
            'ই মুঠ 42 ধৰে'),
     '24': ('it gives the sum of the first two',
            'ই প্ৰথম দুটাৰ যোগফল দিয়ে'),
     '15': ('it takes the average as the answer',
            'ই গড়টোৱেই উত্তৰ দিয়ে')},
    'Check: 12 + 12 + 21 = 45, and 45/3 = 15.', 'পৰীক্ষা: 45 ÷ 3 = 15।')

ROWS[45] = (
    'Adding 5 to every number raises the average by 5, so the new average is 25.',
    'প্ৰতিটোত 5 যোগ কৰিলে গড় 5 ৰে বাঢ়ে: 25।',
    {'20': ('it leaves the average unchanged',
            'ই গড় অটুট ৰাখে'),
     '30': ('it adds 10 to the average',
            'ই গড়ত 10 যোগ কৰে'),
     '15': ('it subtracts 5 from the average',
            'ই গড়ৰ পৰা 5 বিয়োগ কৰে')},
    'Check: the total 200 becomes 250, and 250/10 = 25.', 'পৰীক্ষা: 250 ÷ 10 = 25।')

ROWS[46] = (
    'The first ten multiples of 7 run 7 to 70, so the average is (7 + 70)/2 = 38.5.',
    '7 ৰ প্ৰথম দহ গুণিতক 7 ৰ পৰা 70, গড় 38.5।',
    {'35': ('it takes the fifth multiple as the average',
            'ই পঞ্চম গুণিতকটো গড় ধৰে'),
     '40': ('it rounds 38.5 up',
            'ই 38.5 ওপৰলৈ ঘূৰায়'),
     '42': ('it takes the sixth multiple',
            'ই ষষ্ঠ গুণিতকটো লয়')},
    'Check: 385/10 = 38.5.', 'পৰীক্ষা: 385 ÷ 10 = 38.5।')

ROWS[47] = (
    'The primes between 10 and 20 are 11, 13, 17 and 19, and their total 60 over four gives 15.',
    '10 ৰ পৰা 20 ৰ মাজৰ মৌলিক 11, 13, 17, 19, মুঠ 60, গড় 15।',
    {'14': ('it counts 15 as a prime',
            'ই 15 ক মৌলিক ধৰে'),
     '16': ('it counts 11, 13, 15, 19 and drops 17',
            'ই 17 বাদ দি 15 ধৰে'),
     '17': ('it takes the middle prime',
            'ই মাজৰ মৌলিকটো লয়')},
    'Check: 60/4 = 15.', 'পৰীক্ষা: 60 ÷ 4 = 15।')

ROWS[48] = (
    'The two-digit multiples of 10 run 10 to 90, so the average is (10 + 90)/2 = 50.',
    '10 ৰ দুটা অংকৰ গুণিতক 10 ৰ পৰা 90, গড় 50।',
    {'45': ('it takes (0 + 90)/2',
            'ই (0 + 90)/2 লয়'),
     '55': ('it takes (20 + 90)/2',
            'ই (20 + 90)/2 লয়'),
     '54': ('it counts 100 in the list',
            'ই তালিকাত 100 ধৰে')},
    'Check: 450/9 = 50.', 'পৰীক্ষা: 450 ÷ 9 = 50।')

ROWS[49] = (
    'The factors of 24 are 1, 2, 3, 4, 6, 8, 12 and 24; they total 60 over eight, so the average is 7.5.',
    '24 ৰ উৎপাদক 1, 2, 3, 4, 6, 8, 12, 24; মুঠ 60, গড় 7.5।',
    {'8': ('it divides 64 by 8',
           'ই 64 ক 8 ৰে ভাগ কৰে'),
     '7': ('it drops the half',
           'ই আধাখিনি পেলায়'),
     '6.5': ('it leaves the factor 24 out and divides 36 by 8',
             'ই 24 বাদ দি 36 ক 8 ৰে ভাগ কৰে')},
    'Check: 60/8 = 7.5.', 'পৰীক্ষা: 60 ÷ 8 = 7.5।')
