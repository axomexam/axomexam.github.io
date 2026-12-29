"""Reasoning for every row of batch 1254, partnership.

Each entry is (rule_en, rule_as, {option_en: (why_en, why_as)}, check_en, check_as).
Profit is shared in the ratio of capital x time; where a partner takes a salary the salary is set
aside first and only the remainder is shared. The per-option sentence says what error would produce
that option, and the check line restates the finished result.
"""

ROWS = {}

ROWS[0] = (
    'With the same period the profit ratio is the capital ratio, so 5000 : 4000 reduces to 5 : 4.',
    'একে সময়ৰ বাবে লাভৰ অনুপাত মূলধনৰ অনুপাত, গতিকে 5000 : 4000 = 5 : 4।',
    {'1 : 1': ('it assumes equal capitals because the periods are equal',
               'সময় সমান বাবে মূলধনো সমান ধৰি লয়'),
     '4 : 5': ('it reverses the order of the two capitals',
               'ই মূলধন দুটাৰ ক্ৰম ওভোতায়'),
     '25 : 16': ('it squares the capitals',
                 'ই মূলধনৰ বৰ্গ কৰে')},
    'Check: ₹5,000 and ₹4,000 give a profit ratio of 5 : 4.',
    'পৰীক্ষা: ₹5,000 আৰু ₹4,000 ৰ লাভ অনুপাত 5 : 4।')

ROWS[1] = (
    'Equal periods mean the profit ratio equals the capital ratio, and 12000 : 8000 reduces to 3 : 2.',
    'সময় সমান, গতিকে লাভ অনুপাত = মূলধন অনুপাত, 12000 : 8000 = 3 : 2।',
    {'2 : 3': ('it reverses the order of the two capitals',
               'ই মূলধন দুটাৰ ক্ৰম ওভোতায়'),
     '6 : 5': ('it takes the capitals as 12 and 10',
               'ই মূলধন 12 আৰু 10 ধৰে'),
     '4 : 3': ('it takes the capitals as 12 and 9',
               'ই মূলধন 12 আৰু 9 ধৰে')},
    'Check: ₹12,000 and ₹8,000 give 3 : 2.', 'পৰীক্ষা: ₹12,000 আৰু ₹8,000 ৰ অনুপাত 3 : 2।')

ROWS[2] = (
    'Compare capital × time: 5000 × 12 = 60000 and 6000 × 8 = 48000, so the ratio is 60 : 48 = 5 : 4.',
    'মূলধন × সময় তুলনা কৰা: 60000 আৰু 48000, গতিকে 60 : 48 = 5 : 4।',
    {'4 : 5': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '6 : 5': ('it compares the capitals alone',
               'ই মাথোঁ মূলধন তুলনা কৰে'),
     '25 : 24': ('it squares the capitals and multiplies by the months',
                 'ই মূলধনৰ বৰ্গ কৰি মাহৰে পূৰণ কৰে')},
    'Check: 60,000 against 48,000 gives 5 : 4.', 'পৰীক্ষা: 60,000 আৰু 48,000 ৰ অনুপাত 5 : 4।')

ROWS[3] = (
    'Compare capital × time: 10000 × 6 = 60000 and 8000 × 12 = 96000, so the ratio is 60 : 96 = 5 : 8.',
    'মূলধন × সময়: 60000 আৰু 96000, গতিকে 60 : 96 = 5 : 8।',
    {'8 : 5': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '5 : 6': ('it compares 10000 × 6 with 8000 × 6',
               'ই 8000 ৰ সৈতে 6 মাহ ধৰে'),
     '10 : 8': ('it compares the capitals alone',
                'ই মাথোঁ মূলধন তুলনা কৰে')},
    'Check: 60,000 against 96,000 gives 5 : 8.', 'পৰীক্ষা: 60,000 আৰু 96,000 ৰ অনুপাত 5 : 8।')

ROWS[4] = (
    'The capitals 20000 : 30000 : 40000 are 2 : 3 : 4, nine parts in all, so A takes 18000 × 2/9 = ₹4,000.',
    'মূলধন 2 : 3 : 4, মুঠ ন খণ্ড, গতিকে A = 18000 × 2/9 = ₹4,000।',
    {'₹6,000': ('it gives A the three parts that belong to B',
                'ই B ৰ তিনিখণ্ড A ক দিয়ে'),
     '₹8,000': ('it gives A the four parts that belong to C',
                'ই C ৰ চাৰিখণ্ড A ক দিয়ে'),
     '₹5,000': ('it splits ₹18,000 equally into three',
                'ই ₹18,000 ক তিনিভাগত সমান কৰে')},
    'Check: ₹4,000 + ₹6,000 + ₹8,000 = ₹18,000.', 'পৰীক্ষা: ₹4,000 + ₹6,000 + ₹8,000 = ₹18,000।')

ROWS[5] = (
    'The capitals are in 2 : 3 : 4, nine parts in all, so B takes 27000 × 3/9 = ₹9,000.',
    'মূলধন 2 : 3 : 4, মুঠ ন খণ্ড, গতিকে B = 27000 × 3/9 = ₹9,000।',
    {'₹6,000': ('it gives B the two parts that belong to A',
                'ই A ৰ দুই খণ্ড B ক দিয়ে'),
     '₹12,000': ('it gives B the four parts that belong to C',
                 'ই C ৰ চাৰি খণ্ড B ক দিয়ে'),
     '₹8,000': ('it splits ₹27,000 roughly into three equal parts',
                'ই ₹27,000 ক প্ৰায় তিনিভাগত সমান কৰে')},
    'Check: ₹6,000 + ₹9,000 + ₹12,000 = ₹27,000.', 'পৰীক্ষা: ₹6,000 + ₹9,000 + ₹12,000 = ₹27,000।')

ROWS[6] = (
    'A stays 12 months and B only 6, so compare 5000 × 12 = 60000 with 6000 × 6 = 36000, which is 5 : 3.',
    'A ৰ 12 মাহ আৰু B ৰ 6 মাহ: 60000 আৰু 36000, গতিকে 5 : 3।',
    {'3 : 5': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '5 : 6': ('it compares the capitals alone and ignores the months',
               'ই মাথোঁ মূলধন তুলনা কৰি মাহ পাহৰে'),
     '10 : 6': ('it leaves the ratio unreduced',
                'ই অনুপাত সৰল নকৰে')},
    'Check: 60,000 against 36,000 gives 5 : 3.', 'পৰীক্ষা: 60,000 আৰু 36,000 ৰ অনুপাত 5 : 3।')

ROWS[7] = (
    'Set the salary aside first: 10% of ₹8,000 is ₹800, and the remaining ₹7,200 is shared 15000 : 25000 = 3 : 5, so A gets ₹2,700 + ₹800 = ₹3,500.',
    'প্ৰথমে দৰমহা: ₹8,000 ৰ 10% = ₹800, বাকী ₹7,200 3 : 5 ত ভাগ, A = ₹2,700 + ₹800 = ₹3,500।',
    {'₹3,000': ('it shares the whole ₹8,000 as 3 : 5 and forgets the salary',
                'ই গোটেই ₹8,000 3 : 5 ত ভাগি দৰমহা পাহৰে'),
     '₹4,000': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹3,200': ('it takes 40% of the profit with no working',
                'ই কোনো হিচাপ নোহোৱাকৈ লাভৰ 40% লয়')},
    'Check: A receives ₹800 as salary and ₹2,700 as profit share, ₹3,500 in all.',
    'পৰীক্ষা: A য়ে ₹800 দৰমহা আৰু ₹2,700 লাভাংশ, মুঠ ₹3,500 পায়।')

ROWS[8] = (
    'The salary is 5% of ₹22,000 = ₹1,100, and the remaining ₹20,900 is split equally, so A gets ₹10,450 + ₹1,100 = ₹11,550.',
    'দৰমহা ₹22,000 ৰ 5% = ₹1,100, বাকী ₹20,900 সমানে ভাগ, A = ₹10,450 + ₹1,100 = ₹11,550।',
    {'₹11,000': ('it splits the profit equally and ignores the salary',
                 'ই লাভ সমানে ভাগি দৰমহা পাহৰে'),
     '₹12,100': ('it adds the salary to a half share that already contains it',
                 'ই দৰমহা ইতিমধ্যে থকা আধা অংশত পুনৰ যোগ কৰে'),
     '₹11,600': ('it rounds ₹11,550 up',
                 'ই ₹11,550 ওপৰলৈ ঘূৰায়')},
    'Check: A gets ₹11,550, half of the balance plus the ₹1,100 salary.',
    'পৰীক্ষা: A য়ে ₹11,550 পায়, অৰ্থাৎ বাকীৰ আধা আৰু ₹1,100 দৰমহা।')

ROWS[9] = (
    'The capitals are 5 : 6 : 7, eighteen parts in all, so C takes 3600 × 7/18 = ₹1,400.',
    'মূলধন 5 : 6 : 7, মুঠ 18 খণ্ড, গতিকে C = 3600 × 7/18 = ₹1,400।',
    {'₹1,200': ('it gives C the six parts that belong to B',
                'ই B ৰ ছয় খণ্ড C ক দিয়ে'),
     '₹1,000': ('it gives C the five parts that belong to A',
                'ই A ৰ পাঁচ খণ্ড C ক দিয়ে'),
     '₹1,500': ('it rounds ₹1,400 up to ₹1,500',
                'ই ₹1,400 ক ₹1,500 লৈ ঘূৰায়')},
    'Check: ₹1,000 + ₹1,200 + ₹1,400 = ₹3,600.', 'পৰীক্ষা: ₹1,000 + ₹1,200 + ₹1,400 = ₹3,600।')

ROWS[10] = (
    'The capitals 4000 : 5000 : 6000 are 4 : 5 : 6, fifteen parts in all, so B takes 3000 × 5/15 = ₹1,000.',
    'মূলধন 4 : 5 : 6, মুঠ 15 খণ্ড, গতিকে B = 3000 × 5/15 = ₹1,000।',
    {'₹1,200': ('it gives B the six parts that belong to C',
                'ই C ৰ ছয় খণ্ড B ক দিয়ে'),
     '₹800': ('it gives B the four parts that belong to A',
              'ই A ৰ চাৰি খণ্ড B ক দিয়ে'),
     '₹900': ('it takes B as 30% of the profit with no ratio',
              'ই অনুপাত নোহোৱাকৈ লাভৰ 30% লয়')},
    'Check: ₹800 + ₹1,000 + ₹1,200 = ₹3,000.', 'পৰীক্ষা: ₹800 + ₹1,000 + ₹1,200 = ₹3,000।')

ROWS[11] = (
    'Profit follows capital × time, so the ratio is (3 × 2) : (4 × 3) = 6 : 12 = 1 : 2.',
    'লাভ = মূলধন × সময়, গতিকে (3 × 2) : (4 × 3) = 6 : 12 = 1 : 2।',
    {'2 : 1': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '3 : 4': ('it uses the capitals and ignores the periods',
               'ই মূলধন ব্যৱহাৰ কৰি সময় পাহৰে'),
     '9 : 8': ('it adds the capital and the period ratios',
               'ই মূলধন আৰু সময়ৰ অনুপাত যোগ কৰে')},
    'Check: 6 against 12 gives 1 : 2.', 'পৰীক্ষা: 6 আৰু 12 ৰ অনুপাত 1 : 2।')

ROWS[12] = (
    'A works 12 months and B only 6, so 8000 × 12 = 96000 against 12000 × 6 = 72000, which is 4 : 3.',
    'A ৰ 12 মাহ, B ৰ 6 মাহ: 96000 আৰু 72000, গতিকে 4 : 3।',
    {'3 : 4': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '2 : 3': ('it compares the capitals alone',
               'ই মাথোঁ মূলধন তুলনা কৰে'),
     '8 : 12': ('it leaves the capital ratio unreduced',
                'ই মূলধনৰ অনুপাত সৰল নকৰে')},
    'Check: 96,000 against 72,000 gives 4 : 3.', 'পৰীক্ষা: 96,000 আৰু 72,000 ৰ অনুপাত 4 : 3।')

ROWS[13] = (
    'Multiply each capital by its months: 5000 × 6 = 30000, 6000 × 12 = 72000 and 7000 × 9 = 63000, so 30 : 72 : 63 = 10 : 24 : 21.',
    'মূলধন × মাহ: 30000, 72000, 63000, গতিকে 30 : 72 : 63 = 10 : 24 : 21।',
    {'5 : 6 : 7': ('it uses the capitals and ignores the months',
                   'ই মূলধন ব্যৱহাৰ কৰি মাহ পাহৰে'),
     '10 : 12 : 21': ('it gives B 6 months instead of 12',
                      'ই B ক 12 ৰ সলনি 6 মাহ দিয়ে'),
     '5 : 12 : 9': ('it leaves the products unreduced',
                    'ই গুণফলবোৰ সৰল নকৰে')},
    'Check: 30,000 : 72,000 : 63,000 reduces to 10 : 24 : 21.',
    'পৰীক্ষা: 30,000 : 72,000 : 63,000 = 10 : 24 : 21।')

ROWS[14] = (
    'A has 2000 for 6 months and 5000 for the next 6, so 12000 + 30000 = 42000 against B\'s 3000 × 12 = 36000, which is 7 : 6.',
    'A: 2000 × 6 + 5000 × 6 = 42000, B: 3000 × 12 = 36000, গতিকে 7 : 6।',
    {'6 : 7': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '5 : 6': ('it takes A as 5000 for the whole year',
               'ই A ক গোটেই বছৰ 5000 ধৰে'),
     '1 : 1': ('it ignores the extra ₹3,000 that A added',
               'ই A য়ে যোগ কৰা ₹3,000 পাহৰে')},
    'Check: 42,000 against 36,000 gives 7 : 6.', 'পৰীক্ষা: 42,000 আৰু 36,000 ৰ অনুপাত 7 : 6।')

ROWS[15] = (
    'Equal profits need equal capital × time: 15000 × 12 = 180000, so 20000 × t = 180000 and t = 9 months.',
    'সমান লাভৰ বাবে মূলধন × সময় সমান: 180000, গতিকে 20000 × t = 180000, t = 9 মাহ।',
    {'12 months': ('it gives both partners the same period although the capitals differ',
                   'মূলধন বেলেগ হ\'লেও দুয়োকে একে সময় দিয়ে'),
     '8 months': ('it divides 180000 by 22500',
                  'ই 180000 ক 22500 ৰে ভাগ কৰে'),
     '10 months': ('it divides 180000 by 18000',
                   'ই 180000 ক 18000 ৰে ভাগ কৰে')},
    'Check: 20,000 × 9 = 1,80,000 = 15,000 × 12.', 'পৰীক্ষা: 20,000 × 9 = 1,80,000 = 15,000 × 12।')

ROWS[16] = (
    'A holds 2 of the 5 parts, so ₹4,000 is 2/5 of the profit and the total is 4000 × 5/2 = ₹10,000.',
    'A ৰ ভাগ 5 ৰ 2, গতিকে ₹4,000 = মুঠৰ 2/5, মুঠ = 4000 × 5/2 = ₹10,000।',
    {'₹6,000': ('it adds 50% to ₹4,000 instead of using the 2 : 3 split',
                'ই 2 : 3 ভাগ নকৰি ₹4,000 ত 50% যোগ কৰে'),
     '₹8,000': ('it doubles ₹4,000',
                'ই ₹4,000 দুগুণ কৰে'),
     '₹12,000': ('it triples ₹4,000',
                 'ই ₹4,000 তিনি গুণ কৰে')},
    'Check: ₹4,000 + ₹6,000 = ₹10,000 in the ratio 2 : 3.',
    'পৰীক্ষা: ₹4,000 + ₹6,000 = ₹10,000, অনুপাত 2 : 3।')

ROWS[17] = (
    'The capitals 7000 : 5000 : 3000 are 7 : 5 : 3, fifteen parts in all, so B takes 3000 × 5/15 = ₹1,000.',
    'মূলধন 7 : 5 : 3, মুঠ 15 খণ্ড, গতিকে B = 3000 × 5/15 = ₹1,000।',
    {'₹1,400': ('it gives B the seven parts that belong to A',
                'ই A ৰ সাত খণ্ড B ক দিয়ে'),
     '₹600': ('it gives B the three parts that belong to C',
              'ই C ৰ তিনি খণ্ড B ক দিয়ে'),
     '₹1,200': ('it gives B 6 parts as if the ratio were 7 : 6 : 2',
                'ই অনুপাত 7 : 6 : 2 ধৰি B ক 6 খণ্ড দিয়ে')},
    'Check: ₹1,400 + ₹1,000 + ₹600 = ₹3,000.', 'পৰীক্ষা: ₹1,400 + ₹1,000 + ₹600 = ₹3,000।')

ROWS[18] = (
    'A has 1/2 and B 1/3, which leaves 1 − 5/6 = 1/6 for C, so C takes 12000 × 1/6 = ₹2,000.',
    'A 1/2, B 1/3, C ৰ বাবে 1/6 থাকে, গতিকে C = 12000 × 1/6 = ₹2,000।',
    {'₹6,000': ('it gives C the half that belongs to A',
                'ই A ৰ আধা অংশ C ক দিয়ে'),
     '₹4,000': ('it gives C the third that belongs to B',
                'ই B ৰ তৃতীয়াংশ C ক দিয়ে'),
     '₹3,000': ('it splits ₹12,000 into four equal parts',
                'ই ₹12,000 ক চাৰিভাগত সমান কৰে')},
    'Check: ₹6,000 + ₹4,000 + ₹2,000 = ₹12,000.', 'পৰীক্ষা: ₹6,000 + ₹4,000 + ₹2,000 = ₹12,000।')

ROWS[19] = (
    'The salary is 20% of ₹10,000 = ₹2,000, and the remaining ₹8,000 is shared 3 : 2, so A gets ₹4,800 + ₹2,000 = ₹6,800.',
    'দৰমহা ₹10,000 ৰ 20% = ₹2,000, বাকী ₹8,000 3 : 2 ত ভাগ, A = ₹4,800 + ₹2,000 = ₹6,800।',
    {'₹6,000': ('it takes 3/5 of the whole profit and forgets the salary',
                'ই গোটেই লাভৰ 3/5 লৈ দৰমহা পাহৰে'),
     '₹7,200': ('it takes 20% of the balance instead of 20% of the profit',
                'ই লাভৰ নহয়, বাকীৰ 20% দৰমহা ধৰে'),
     '₹5,000': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে')},
    'Check: A gets ₹2,000 salary and ₹4,800 share, ₹6,800 in all.',
    'পৰীক্ষা: A য়ে ₹2,000 দৰমহা আৰু ₹4,800 লাভাংশ, মুঠ ₹6,800 পায়।')

ROWS[20] = (
    'Multiply each capital by its months: 10000 × 12 = 120000, 5000 × 12 = 60000 and 5000 × 6 = 30000, so 120 : 60 : 30 = 4 : 2 : 1.',
    'মূলধন × মাহ: 120000, 60000, 30000, গতিকে 4 : 2 : 1।',
    {'2 : 1 : 1': ('it gives C a full year instead of six months',
                   'ই C ক ছমাহৰ সলনি গোটেই বছৰ দিয়ে'),
     '4 : 1 : 2': ('it swaps the shares of B and C',
                   'ই B আৰু C ৰ ভাগ সলনি কৰে'),
     '2 : 2 : 1': ('it halves A\'s product',
                   'ই A ৰ গুণফল আধা কৰে')},
    'Check: 1,20,000 : 60,000 : 30,000 reduces to 4 : 2 : 1.',
    'পৰীক্ষা: 1,20,000 : 60,000 : 30,000 = 4 : 2 : 1।')

ROWS[21] = (
    'Compare capital × time: 5000 × 6 = 30000 and 6000 × 5 = 30000, so the ratio is 1 : 1.',
    'মূলধন × সময়: 30000 আৰু 30000, গতিকে 1 : 1।',
    {'5 : 6': ('it compares the capitals alone',
               'ই মাথোঁ মূলধন তুলনা কৰে'),
     '6 : 5': ('it compares the capitals in reverse order',
               'ই মূলধন ওভোতা ক্ৰমত তুলনা কৰে'),
     '2 : 3': ('it divides the months by three for no reason',
               'ই কাৰণ নোহোৱাকৈ মাহ তিনিৰে ভাগ কৰে')},
    'Check: 30,000 against 30,000 gives 1 : 1.', 'পৰীক্ষা: 30,000 আৰু 30,000 ৰ অনুপাত 1 : 1।')

ROWS[22] = (
    'A works 12 months and B 8, so 20000 × 12 = 240000 and 30000 × 8 = 240000, an equal split; half of ₹21,000 is ₹10,500.',
    'A ৰ 12 মাহ, B ৰ 8 মাহ: 240000 আৰু 240000, সমান ভাগ; ₹21,000 ৰ আধা ₹10,500।',
    {'₹12,000': ('it gives A the larger share as if his product were higher',
                 'ই A ৰ গুণফল বেছি ধৰি ডাঙৰ ভাগ দিয়ে'),
     '₹9,000': ('it gives A 3/7 of the profit',
                'ই A ক লাভৰ 3/7 দিয়ে'),
     '₹14,000': ('it gives A 2/3 of the profit',
                 'ই A ক লাভৰ 2/3 দিয়ে')},
    'Check: A and B both earn 2,40,000, so A takes ₹10,500.',
    'পৰীক্ষা: দুয়োৰে 2,40,000, গতিকে A য়ে ₹10,500 পায়।')

ROWS[23] = (
    'A works 12 months and B 6, so 12000 × 12 = 144000 and 24000 × 6 = 144000, an equal split; half of ₹20,000 is ₹10,000.',
    'A ৰ 12 মাহ, B ৰ 6 মাহ: 144000 আৰু 144000, সমান ভাগ; ₹20,000 ৰ আধা ₹10,000।',
    {'₹6,667': ('it gives A one third of the profit',
                'ই A ক লাভৰ তৃতীয়াংশ দিয়ে'),
     '₹13,333': ('it gives A two thirds of the profit',
                 'ই A ক লাভৰ দুভাগ দিয়ে'),
     '₹8,000': ('it gives A 40% of the profit',
                'ই A ক লাভৰ 40% দিয়ে')},
    'Check: A and B both earn 1,44,000, so A takes ₹10,000.',
    'পৰীক্ষা: দুয়োৰে 1,44,000, গতিকে A য়ে ₹10,000 পায়।')

ROWS[24] = (
    'Multiply capital by months: 4000 × 4 = 16000, 6000 × 6 = 36000 and 8000 × 12 = 96000, so 16 : 36 : 96 = 4 : 9 : 24 and C takes 3700 × 24/37 = ₹2,400.',
    'মূলধন × মাহ: 16000, 36000, 96000 → 4 : 9 : 24, C = 3700 × 24/37 = ₹2,400।',
    {'₹900': ('it gives C the nine parts that belong to B',
              'ই B ৰ ন খণ্ড C ক দিয়ে'),
     '₹400': ('it gives C the four parts that belong to A',
              'ই A ৰ চাৰি খণ্ড C ক দিয়ে'),
     '₹1,800': ('it takes C as half of the profit',
                'ই C ক লাভৰ আধা দিয়ে')},
    'Check: ₹400 + ₹900 + ₹2,400 = ₹3,700.', 'পৰীক্ষা: ₹400 + ₹900 + ₹2,400 = ₹3,700।')

ROWS[25] = (
    'The products are 4 × 5 = 20 and 5 × 4 = 20, so the profit ratio is 1 : 1.',
    'গুণফল 20 আৰু 20, গতিকে লাভৰ অনুপাত 1 : 1।',
    {'4 : 5': ('it uses the capitals and ignores the periods',
               'ই মূলধন ব্যৱহাৰ কৰি সময় পাহৰে'),
     '5 : 4': ('it uses the periods alone',
               'ই মাথোঁ সময় ব্যৱহাৰ কৰে'),
     '16 : 25': ('it squares the capitals',
                 'ই মূলধনৰ বৰ্গ কৰে')},
    'Check: 20 against 20 gives 1 : 1.', 'পৰীক্ষা: 20 আৰু 20 ৰ অনুপাত 1 : 1।')

ROWS[26] = (
    'A keeps ₹6,000 for 8 months and ₹3,000 for 4, so 48000 + 12000 = 60000 against B\'s 4000 × 12 = 48000, which is 5 : 4.',
    'A: 6000 × 8 + 3000 × 4 = 60000, B: 4000 × 12 = 48000, গতিকে 5 : 4।',
    {'4 : 5': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '3 : 2': ('it ignores the withdrawal and uses ₹6,000 for the year',
               'ই টকা উলিওৱা পাহৰি বছৰটো 6000 ধৰে'),
     '6 : 4': ('it leaves the capital ratio unreduced',
               'ই মূলধনৰ অনুপাত সৰল নকৰে')},
    'Check: 60,000 against 48,000 gives 5 : 4.', 'পৰীক্ষা: 60,000 আৰু 48,000 ৰ অনুপাত 5 : 4।')

ROWS[27] = (
    'The ratio 2 : 3 : 3 has eight parts, so C takes 24000 × 3/8 = ₹9,000.',
    '2 : 3 : 3 ৰ মুঠ আঠ খণ্ড, গতিকে C = 24000 × 3/8 = ₹9,000।',
    {'₹6,000': ('it gives C the two parts that belong to A',
                'ই A ৰ দুই খণ্ড C ক দিয়ে'),
     '₹8,000': ('it splits ₹24,000 into three equal parts',
                'ই ₹24,000 ক তিনিভাগত সমান কৰে'),
     '₹12,000': ('it gives C half of the profit',
                 'ই C ক লাভৰ আধা দিয়ে')},
    'Check: ₹6,000 + ₹9,000 + ₹9,000 = ₹24,000.', 'পৰীক্ষা: ₹6,000 + ₹9,000 + ₹9,000 = ₹24,000।')

ROWS[28] = (
    'The capitals 8000 : 12000 are 2 : 3, five parts in all, so A takes 5000 × 2/5 = ₹2,000.',
    'মূলধন 2 : 3, পাঁচ খণ্ড, গতিকে A = 5000 × 2/5 = ₹2,000।',
    {'₹3,000': ('it gives A the three parts that belong to B',
                'ই B ৰ তিনি খণ্ড A ক দিয়ে'),
     '₹2,500': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹1,800': ('it takes A as 36% of the profit',
                'ই A ক লাভৰ 36% ধৰে')},
    'Check: ₹2,000 + ₹3,000 = ₹5,000.', 'পৰীক্ষা: ₹2,000 + ₹3,000 = ₹5,000।')

ROWS[29] = (
    'The commission is 5% of ₹2,500 = ₹125, and the remaining ₹2,375 is shared 3 : 2, so A gets ₹1,425 + ₹125 = ₹1,550.',
    'কমিচন ₹2,500 ৰ 5% = ₹125, বাকী ₹2,375 3 : 2 ত ভাগ, A = ₹1,425 + ₹125 = ₹1,550।',
    {'₹1,500': ('it shares the whole ₹2,500 as 3 : 2 and forgets the commission',
                'ই গোটেই ₹2,500 3 : 2 ত ভাগি কমিচন পাহৰে'),
     '₹1,600': ('it takes 20% of the profit as commission',
                'ই লাভৰ 20% কমিচন ধৰে'),
     '₹1,250': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে')},
    'Check: A gets ₹125 commission and ₹1,425 share, ₹1,550 in all.',
    'পৰীক্ষা: A য়ে ₹125 কমিচন আৰু ₹1,425 লাভাংশ, মুঠ ₹1,550 পায়।')

ROWS[30] = (
    'Multiply each term by its months: 1 × 6 = 6, 2 × 8 = 16 and 3 × 12 = 36, so 6 : 16 : 36 = 3 : 8 : 18.',
    'প্ৰতিটো পদ মাহেৰে পূৰণ কৰা: 6, 16, 36 → 3 : 8 : 18।',
    {'1 : 2 : 3': ('it uses the capital ratio and ignores the months',
                   'ই মূলধনৰ অনুপাত ব্যৱহাৰ কৰি মাহ পাহৰে'),
     '6 : 16 : 36': ('it leaves the products unreduced',
                     'ই গুণফলবোৰ সৰল নকৰে'),
     '3 : 4 : 6': ('it multiplies the capitals by 3, 2 and 2',
                   'ই মূলধন 3, 2 আৰু 2 ৰে পূৰণ কৰে')},
    'Check: 6 : 16 : 36 reduces to 3 : 8 : 18.', 'পৰীক্ষা: 6 : 16 : 36 = 3 : 8 : 18।')

ROWS[31] = (
    'The capitals 5000 : 7000 : 9000 are 5 : 7 : 9, twenty-one parts in all, so C takes 6300 × 9/21 = ₹2,700.',
    'মূলধন 5 : 7 : 9, একৈশ খণ্ড, গতিকে C = 6300 × 9/21 = ₹2,700।',
    {'₹2,100': ('it gives C the seven parts that belong to B',
                'ই B ৰ সাত খণ্ড C ক দিয়ে'),
     '₹1,500': ('it gives C the five parts that belong to A',
                'ই A ৰ পাঁচ খণ্ড C ক দিয়ে'),
     '₹3,000': ('it splits ₹6,300 into three equal parts',
                'ই ₹6,300 ক তিনিভাগত সমান কৰে')},
    'Check: ₹1,500 + ₹2,100 + ₹2,700 = ₹6,300.', 'পৰীক্ষা: ₹1,500 + ₹2,100 + ₹2,700 = ₹6,300।')

ROWS[32] = (
    'The salary is 10% of ₹22,000 = ₹2,200, and the remaining ₹19,800 is shared 5 : 6, so A gets ₹9,000 + ₹2,200 = ₹11,200.',
    'দৰমহা ₹22,000 ৰ 10% = ₹2,200, বাকী ₹19,800 5 : 6 ত ভাগ, A = ₹9,000 + ₹2,200 = ₹11,200।',
    {'₹10,000': ('it takes 5/11 of the whole profit and forgets the salary',
                 'ই গোটেই লাভৰ 5/11 লৈ দৰমহা পাহৰে'),
     '₹12,000': ('it gives A the larger share as if the ratio were 6 : 5',
                 'ই অনুপাত 6 : 5 ধৰি A ক ডাঙৰ ভাগ দিয়ে'),
     '₹11,000': ('it splits the profit equally and adds ₹1,000',
                 'ই লাভ সমানে ভাগি ₹1,000 যোগ কৰে')},
    'Check: A gets ₹2,200 salary and ₹9,000 share, ₹11,200 in all.',
    'পৰীক্ষা: A য়ে ₹2,200 দৰমহা আৰু ₹9,000 লাভাংশ, মুঠ ₹11,200 পায়।')

ROWS[33] = (
    'A has ₹10,000 for 6 months and ₹5,000 for 6, so 60000 + 30000 = 90000 against B\'s 15000 × 12 = 180000, which is 1 : 2.',
    'A: 10000 × 6 + 5000 × 6 = 90000, B: 15000 × 12 = 180000, গতিকে 1 : 2।',
    {'2 : 1': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '2 : 3': ('it ignores the withdrawal and uses ₹10,000 for the year',
               'ই টকা উলিওৱা পাহৰি বছৰটো 10000 ধৰে'),
     '1 : 3': ('it halves A\'s product a second time',
               'ই A ৰ গুণফল পুনৰ আধা কৰে')},
    'Check: 90,000 against 1,80,000 gives 1 : 2.', 'পৰীক্ষা: 90,000 আৰু 1,80,000 ৰ অনুপাত 1 : 2।')

ROWS[34] = (
    'The parts are 2 and 5, seven in all, so the larger share is 14000 × 5/7 = ₹10,000.',
    'খণ্ড 2 আৰু 5, মুঠ সাত, গতিকে ডাঙৰ ভাগ = 14000 × 5/7 = ₹10,000।',
    {'₹4,000': ('it gives the smaller share',
                'ই সৰু ভাগটো দিয়ে'),
     '₹8,000': ('it takes 4/7 of the profit',
                'ই লাভৰ 4/7 লয়'),
     '₹12,000': ('it takes 6/7 of the profit',
                 'ই লাভৰ 6/7 লয়')},
    'Check: ₹4,000 + ₹10,000 = ₹14,000.', 'পৰীক্ষা: ₹4,000 + ₹10,000 = ₹14,000।')

ROWS[35] = (
    'Compare capital × time: 2000 × 6 = 12000 and 3000 × 8 = 24000, so A holds 1 of 3 parts and takes 4500 × 1/3 = ₹1,500.',
    'মূলধন × সময়: 12000 আৰু 24000, গতিকে A ৰ ভাগ 1/3, A = 4500 × 1/3 = ₹1,500।',
    {'₹3,000': ('it gives A the two parts that belong to B',
                'ই B ৰ দুই খণ্ড A ক দিয়ে'),
     '₹2,250': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹1,000': ('it takes A as 2/9 of the profit',
                'ই A ক লাভৰ 2/9 ধৰে')},
    'Check: ₹1,500 + ₹3,000 = ₹4,500.', 'পৰীক্ষা: ₹1,500 + ₹3,000 = ₹4,500।')

ROWS[36] = (
    'Both products are 5000 × 12 = 60000 and 10000 × 6 = 60000, so the profit splits equally and A takes ₹4,000.',
    'দুয়ো গুণফল 60000, গতিকে লাভ সমান ভাগ, A = ₹4,000।',
    {'₹5,000': ('it takes 5/8 of the profit',
                'ই লাভৰ 5/8 লয়'),
     '₹2,667': ('it gives A one third of the profit',
                'ই A ক লাভৰ এতিয়া ভাগ দিয়ে'),
     '₹3,000': ('it takes A as 37.5% of the profit',
                'ই A ক লাভৰ 37.5% ধৰে')},
    'Check: ₹4,000 + ₹4,000 = ₹8,000.', 'পৰীক্ষা: ₹4,000 + ₹4,000 = ₹8,000।')

ROWS[37] = (
    'A works 12 months and B 9, so 25000 × 12 = 300000 and 20000 × 9 = 180000, which is 5 : 3 and gives A 16000 × 5/8 = ₹10,000.',
    'A ৰ 12 মাহ, B ৰ 9 মাহ: 300000 আৰু 180000 → 5 : 3, A = 16000 × 5/8 = ₹10,000।',
    {'₹8,000': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹12,000': ('it gives A 3/4 of the profit',
                 'ই A ক লাভৰ 3/4 দিয়ে'),
     '₹9,000': ('it gives A 9/16 of the profit',
                'ই A ক লাভৰ 9/16 দিয়ে')},
    'Check: ₹10,000 + ₹6,000 = ₹16,000.', 'পৰীক্ষা: ₹10,000 + ₹6,000 = ₹16,000।')

ROWS[38] = (
    'The capitals 10000 : 15000 : 20000 are 2 : 3 : 4, nine parts in all, so C takes 9000 × 4/9 = ₹4,000.',
    'মূলধন 2 : 3 : 4, ন খণ্ড, গতিকে C = 9000 × 4/9 = ₹4,000।',
    {'₹3,000': ('it gives C the three parts that belong to B',
                'ই B ৰ তিনি খণ্ড C ক দিয়ে'),
     '₹2,000': ('it gives C the two parts that belong to A',
                'ই A ৰ দুই খণ্ড C ক দিয়ে'),
     '₹4,500': ('it gives C half of the profit',
                'ই C ক লাভৰ আধা দিয়ে')},
    'Check: ₹2,000 + ₹3,000 + ₹4,000 = ₹9,000.', 'পৰীক্ষা: ₹2,000 + ₹3,000 + ₹4,000 = ₹9,000।')

ROWS[39] = (
    'The capitals 12000 : 8000 : 10000 are 6 : 4 : 5, fifteen parts in all, so A takes 6000 × 6/15 = ₹2,400.',
    'মূলধন 6 : 4 : 5, পোন্ধৰ খণ্ড, গতিকে A = 6000 × 6/15 = ₹2,400।',
    {'₹2,000': ('it takes A as 1/3 of the profit',
                'ই A ক লাভৰ 1/3 ধৰে'),
     '₹1,600': ('it gives A the four parts that belong to B',
                'ই B ৰ চাৰি খণ্ড A ক দিয়ে'),
     '₹3,000': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে')},
    'Check: ₹2,400 + ₹1,600 + ₹2,000 = ₹6,000.', 'পৰীক্ষা: ₹2,400 + ₹1,600 + ₹2,000 = ₹6,000।')

ROWS[40] = (
    'A : B is 3 : 2 and A has ₹45,000, so one part is ₹15,000 and B has 2 × 15000 = ₹30,000.',
    'A : B = 3 : 2, A ৰ ₹45,000, এখণ্ড ₹15,000, B = ₹30,000।',
    {'₹27,000': ('it takes 3/5 of ₹45,000',
                 'ই ₹45,000 ৰ 3/5 লয়'),
     '₹60,000': ('it takes 4/3 of ₹45,000',
                 'ই ₹45,000 ৰ 4/3 লয়'),
     '₹22,500': ('it halves ₹45,000',
                 'ই ₹45,000 আধা কৰে')},
    'Check: ₹45,000 : ₹30,000 = 3 : 2.', 'পৰীক্ষা: ₹45,000 : ₹30,000 = 3 : 2।')

ROWS[41] = (
    'Profit = capital × time, so time = profit ÷ capital, giving (5/5) : (4/4) = 1 : 1.',
    'লাভ = মূলধন × সময়, গতিকে সময় = লাভ ÷ মূলধন = 1 : 1।',
    {'5 : 4': ('it repeats the capital ratio',
               'ই মূলধনৰ অনুপাত পুনৰায় দিয়ে'),
     '4 : 5': ('it reverses the capital ratio',
               'ই মূলধনৰ অনুপাত ওভোতায়'),
     '25 : 16': ('it squares the ratio',
                 'ই অনুপাতৰ বৰ্গ কৰে')},
    'Check: equal profits on a 5 : 4 capital split need equal periods.',
    'পৰীক্ষা: 5 : 4 মূলধনত সমান লাভৰ বাবে সময়ো সমান লাগে।')

ROWS[42] = (
    'A brings 1/3 and B 1/4, leaving 1 − 7/12 = 5/12 for C, so C takes 48000 × 5/12 = ₹20,000.',
    'A 1/3, B 1/4, C ৰ বাবে 5/12, গতিকে C = 48000 × 5/12 = ₹20,000।',
    {'₹16,000': ('it gives C the third that belongs to A',
                 'ই A ৰ এতিয়া অংশ C ক দিয়ে'),
     '₹12,000': ('it gives C the quarter that belongs to B',
                 'ই B ৰ চতুৰ্থাংশ C ক দিয়ে'),
     '₹24,000': ('it gives C half of the profit',
                 'ই C ক লাভৰ আধা দিয়ে')},
    'Check: ₹16,000 + ₹12,000 + ₹20,000 = ₹48,000.', 'পৰীক্ষা: ₹16,000 + ₹12,000 + ₹20,000 = ₹48,000।')

ROWS[43] = (
    'The parts are 2 + 3 + 5 = 10 and C holds 5 of them, so ₹2,500 is half the profit and the total is ₹5,000.',
    'খণ্ড 2 + 3 + 5 = 10, C ৰ 5, গতিকে ₹2,500 = আধা, মুঠ ₹5,000।',
    {'₹4,000': ('it divides ₹2,500 by 0.625',
                'ই ₹2,500 ক 0.625 ৰে ভাগ কৰে'),
     '₹6,000': ('it takes the total as ₹2,500 × 2.4',
                'ই মুঠ ₹2,500 × 2.4 ধৰে'),
     '₹5,500': ('it adds ₹500 to the correct total',
                'ই শুদ্ধ মুঠত ₹500 যোগ কৰে')},
    'Check: ₹1,000 + ₹1,500 + ₹2,500 = ₹5,000.', 'পৰীক্ষা: ₹1,000 + ₹1,500 + ₹2,500 = ₹5,000।')

ROWS[44] = (
    'Multiply capital by months: 6000 × 6 = 36000, 8000 × 12 = 96000 and 10000 × 9 = 90000, so 36 : 96 : 90 = 6 : 16 : 15 and B takes 7400 × 16/37 = ₹3,200.',
    'মূলধন × মাহ: 36000, 96000, 90000 → 6 : 16 : 15, B = 7400 × 16/37 = ₹3,200।',
    {'₹1,800': ('it gives B the six parts that belong to A',
                'ই A ৰ ছয় খণ্ড B ক দিয়ে'),
     '₹2,400': ('it gives B 12 parts instead of 16',
                'ই B ক 16 ৰ সলনি 12 খণ্ড দিয়ে'),
     '₹3,000': ('it takes B as 40% of the profit',
                'ই B ক লাভৰ 40% ধৰে')},
    'Check: ₹1,200 + ₹3,200 + ₹3,000 = ₹7,400.', 'পৰীক্ষা: ₹1,200 + ₹3,200 + ₹3,000 = ₹7,400।')

ROWS[45] = (
    'A has three times the capital but half the time, so the products are 3 × 1 = 3 against 1 × 2 = 2, a ratio of 3 : 2.',
    'A ৰ মূলধন তিনি গুণ কিন্তু সময় আধা: 3 × 1 = 3 আৰু 1 × 2 = 2, অনুপাত 3 : 2।',
    {'2 : 3': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '1 : 1': ('it assumes the larger capital and the longer time cancel out',
               'ই বেছি মূলধন আৰু বেছি সময়ে এটাই আনটো বাতিল কৰে বুলি ধৰে'),
     '3 : 1': ('it counts the capital only',
               'ই মাথোঁ মূলধন গণে')},
    'Check: 3 against 2 gives 3 : 2.', 'পৰীক্ষা: 3 আৰু 2 ৰ অনুপাত 3 : 2।')

ROWS[46] = (
    'A has ₹10,000 for 4 months and ₹20,000 for 8, so 40000 + 160000 = 200000 against B\'s 12000 × 12 = 144000, which is 25 : 18.',
    'A: 10000 × 4 + 20000 × 8 = 200000, B: 12000 × 12 = 144000 → 25 : 18।',
    {'18 : 25': ('it reverses the order of the two products',
                 'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '5 : 6': ('it compares the opening capitals alone',
               'ই মাথোঁ আৰম্ভণিৰ মূলধন তুলনা কৰে'),
     '10 : 12': ('it leaves the capital ratio unreduced',
                 'ই মূলধনৰ অনুপাত সৰল নকৰে')},
    'Check: 2,00,000 against 1,44,000 gives 25 : 18.',
    'পৰীক্ষা: 2,00,000 আৰু 1,44,000 ৰ অনুপাত 25 : 18।')

ROWS[47] = (
    'The capitals 5000 : 6000 : 7000 are 5 : 6 : 7, eighteen parts in all, so B takes 5400 × 6/18 = ₹1,800.',
    'মূলধন 5 : 6 : 7, ওঠৰ খণ্ড, গতিকে B = 5400 × 6/18 = ₹1,800।',
    {'₹1,500': ('it gives B the five parts that belong to A',
                'ই A ৰ পাঁচ খণ্ড B ক দিয়ে'),
     '₹2,100': ('it gives B the seven parts that belong to C',
                'ই C ৰ সাত খণ্ড B ক দিয়ে'),
     '₹2,000': ('it splits ₹5,400 into three unequal parts without the ratio',
                'ই অনুপাত নোহোৱাকৈ ₹5,400 ভাগে')},
    'Check: ₹1,500 + ₹1,800 + ₹2,100 = ₹5,400.', 'পৰীক্ষা: ₹1,500 + ₹1,800 + ₹2,100 = ₹5,400।')

ROWS[48] = (
    'The salary is 15% of ₹8,000 = ₹1,200, and the remaining ₹6,800 is shared 15000 : 10000 = 3 : 2, so A gets ₹4,080 + ₹1,200 = ₹5,280.',
    'দৰমহা ₹8,000 ৰ 15% = ₹1,200, বাকী ₹6,800 3 : 2 ত ভাগ, A = ₹4,080 + ₹1,200 = ₹5,280।',
    {'₹4,800': ('it takes 3/5 of the whole profit and forgets the salary',
                'ই গোটেই লাভৰ 3/5 লৈ দৰমহা পাহৰে'),
     '₹5,600': ('it takes 70% of the profit with no working',
                'ই কোনো হিচাপ নোহোৱাকৈ লাভৰ 70% লয়'),
     '₹5,000': ('it splits the profit equally and adds ₹1,000',
                'ই লাভ সমানে ভাগি ₹1,000 যোগ কৰে')},
    'Check: A gets ₹1,200 salary and ₹4,080 share, ₹5,280 in all.',
    'পৰীক্ষা: A য়ে ₹1,200 দৰমহা আৰু ₹4,080 লাভাংশ, মুঠ ₹5,280 পায়।')

ROWS[49] = (
    'Compare capital × time: 4000 × 9 = 36000 and 6000 × 6 = 36000, so the ratio is 1 : 1.',
    'মূলধন × সময়: 36000 আৰু 36000, গতিকে 1 : 1।',
    {'2 : 3': ('it compares the capitals alone',
               'ই মাথোঁ মূলধন তুলনা কৰে'),
     '3 : 2': ('it compares the capitals in reverse order',
               'ই মূলধন ওভোতা ক্ৰমত তুলনা কৰে'),
     '2 : 1': ('it compares the months alone',
               'ই মাথোঁ মাহ তুলনা কৰে')},
    'Check: 36,000 against 36,000 gives 1 : 1.', 'পৰীক্ষা: 36,000 আৰু 36,000 ৰ অনুপাত 1 : 1।')

ROWS[50] = (
    'Multiply capital by months: 25000 × 12 = 300000, 35000 × 8 = 280000 and 30000 × 10 = 300000, so 30 : 28 : 30 has 88 parts and B takes 8800 × 28/88 = ₹2,800.',
    'মূলধন × মাহ: 300000, 280000, 300000 → 30 : 28 : 30, মুঠ 88 খণ্ড, B = 8800 × 28/88 = ₹2,800।',
    {'₹3,000': ('it gives B the 30 parts of A or C',
                'ই A বা C ৰ 30 খণ্ড B ক দিয়ে'),
     '₹2,200': ('it takes B as a quarter of the profit',
                'ই B ক লাভৰ চতুৰ্থাংশ ধৰে'),
     '₹3,300': ('it takes B as 37.5% of the profit',
                'ই B ক লাভৰ 37.5% ধৰে')},
    'Check: ₹3,000 + ₹2,800 + ₹3,000 = ₹8,800.', 'পৰীক্ষা: ₹3,000 + ₹2,800 + ₹3,000 = ₹8,800।')

ROWS[51] = (
    'Equal capitals leave only the months: 3, 6 and 12, which reduce to 1 : 2 : 4, so C takes 14000 × 4/7 = ₹8,000.',
    'মূলধন সমান, মাহ 3, 6, 12 → 1 : 2 : 4, C = 14000 × 4/7 = ₹8,000।',
    {'₹2,000': ('it gives C the one part that belongs to A',
                'ই A ৰ এটা খণ্ড C ক দিয়ে'),
     '₹4,000': ('it gives C the two parts that belong to B',
                'ই B ৰ দুই খণ্ড C ক দিয়ে'),
     '₹7,000': ('it gives C half of the profit',
                'ই C ক লাভৰ আধা দিয়ে')},
    'Check: ₹2,000 + ₹4,000 + ₹8,000 = ₹14,000.', 'পৰীক্ষা: ₹2,000 + ₹4,000 + ₹8,000 = ₹14,000।')

ROWS[52] = (
    'B holds 5 of the 12 parts, so ₹5,000 is 5/12 of the profit and the total is 5000 × 12/5 = ₹12,000.',
    'B ৰ ভাগ 12 ৰ 5, গতিকে ₹5,000 = মুঠৰ 5/12, মুঠ = ₹12,000।',
    {'₹10,000': ('it adds ₹5,000 to a total of ₹5,000',
                 'ই ₹5,000 ত ₹5,000 যোগ কৰে'),
     '₹14,000': ('it adds 40% to ₹10,000',
                 'ই ₹10,000 ত 40% যোগ কৰে'),
     '₹8,000': ('it takes the total as ₹5,000 × 1.6',
                'ই মুঠ ₹5,000 × 1.6 ধৰে')},
    'Check: ₹7,000 + ₹5,000 = ₹12,000 in the ratio 7 : 5.',
    'পৰীক্ষা: ₹7,000 + ₹5,000 = ₹12,000, অনুপাত 7 : 5।')

ROWS[53] = (
    'The capitals 8000 : 12000 are 2 : 3, five parts in all, so B takes 4000 × 3/5 = ₹2,400.',
    'মূলধন 2 : 3, পাঁচ খণ্ড, গতিকে B = 4000 × 3/5 = ₹2,400।',
    {'₹1,600': ('it gives B the two parts that belong to A',
                'ই A ৰ দুই খণ্ড B ক দিয়ে'),
     '₹2,000': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹2,500': ('it takes B as 5/8 of the profit',
                'ই B ক লাভৰ 5/8 ধৰে')},
    'Check: ₹1,600 + ₹2,400 = ₹4,000.', 'পৰীক্ষা: ₹1,600 + ₹2,400 = ₹4,000।')

ROWS[54] = (
    'The commission is 12% of ₹7,000 = ₹840, and the remaining ₹6,160 is shared 20000 : 15000 = 4 : 3, so A gets ₹3,520 + ₹840 = ₹4,360.',
    'কমিচন ₹7,000 ৰ 12% = ₹840, বাকী ₹6,160 4 : 3 ত ভাগ, A = ₹3,520 + ₹840 = ₹4,360।',
    {'₹4,000': ('it takes 4/7 of the whole profit and forgets the commission',
                'ই গোটেই লাভৰ 4/7 লৈ কমিচন পাহৰে'),
     '₹4,600': ('it adds ₹600 of commission to ₹4,000',
                'ই ₹4,000 ত ₹600 কমিচন যোগ কৰে'),
     '₹4,200': ('it takes the commission as ₹200',
                'ই কমিচন ₹200 ধৰে')},
    'Check: A gets ₹840 commission and ₹3,520 share, ₹4,360 in all.',
    'পৰীক্ষা: A য়ে ₹840 কমিচন আৰু ₹3,520 লাভাংশ, মুঠ ₹4,360 পায়।')

ROWS[55] = (
    'A and B work 12 months while C works 6, so 5000 × 12 = 60000, 4000 × 12 = 48000 and 9000 × 6 = 54000, giving 10 : 8 : 9 and C takes 8100 × 9/27 = ₹2,700.',
    'A, B ৰ 12 মাহ, C ৰ 6 মাহ: 60000, 48000, 54000 → 10 : 8 : 9, C = 8100 × 9/27 = ₹2,700।',
    {'₹3,000': ('it gives C the ten parts that belong to A',
                'ই A ৰ দহ খণ্ড C ক দিয়ে'),
     '₹2,400': ('it gives C the eight parts that belong to B',
                'ই B ৰ আঠ খণ্ড C ক দিয়ে'),
     '₹2,000': ('it splits the profit into four equal parts',
                'ই লাভ চাৰিভাগত সমান কৰে')},
    'Check: ₹3,000 + ₹2,400 + ₹2,700 = ₹8,100.', 'পৰীক্ষা: ₹3,000 + ₹2,400 + ₹2,700 = ₹8,100।')

ROWS[56] = (
    'The ratio 4 : 5 : 6 has fifteen parts, so A takes 7500 × 4/15 = ₹2,000.',
    '4 : 5 : 6 ৰ মুঠ পোন্ধৰ খণ্ড, গতিকে A = 7500 × 4/15 = ₹2,000।',
    {'₹2,500': ('it gives A the five parts that belong to B',
                'ই B ৰ পাঁচ খণ্ড A ক দিয়ে'),
     '₹1,500': ('it takes A as 1/5 of the profit',
                'ই A ক লাভৰ 1/5 ধৰে'),
     '₹3,000': ('it gives A the six parts that belong to C',
                'ই C ৰ ছয় খণ্ড A ক দিয়ে')},
    'Check: ₹2,000 + ₹2,500 + ₹3,000 = ₹7,500.', 'পৰীক্ষা: ₹2,000 + ₹2,500 + ₹3,000 = ₹7,500।')

ROWS[57] = (
    'Multiply capital by months: 3000 × 4 = 12000, 4000 × 6 = 24000 and 5000 × 8 = 40000, so 12 : 24 : 40 = 3 : 6 : 10.',
    'মূলধন × মাহ: 12000, 24000, 40000 → 3 : 6 : 10।',
    {'3 : 4 : 5': ('it uses the capitals and ignores the months',
                   'ই মূলধন ব্যৱহাৰ কৰি মাহ পাহৰে'),
     '12 : 24 : 40': ('it leaves the products unreduced',
                      'ই গুণফলবোৰ সৰল নকৰে'),
     '1 : 2 : 3': ('it divides the products by 12, 12 and 13',
                   'ই গুণফল 12, 12 আৰু 13 ৰে ভাগে')},
    'Check: 12 : 24 : 40 reduces to 3 : 6 : 10.', 'পৰীক্ষা: 12 : 24 : 40 = 3 : 6 : 10।')

ROWS[58] = (
    'A has ₹20,000 for 4 months and ₹15,000 for 8, so 80000 + 120000 = 200000, while B has 30000 × 4 + 20000 × 8 = 120000 + 160000 = 280000, which is 5 : 7.',
    'A: 20000 × 4 + 15000 × 8 = 200000, B: 30000 × 4 + 20000 × 8 = 280000 → 5 : 7।',
    {'7 : 5': ('it reverses the order of the two products',
               'ই দুয়ো গুণফলৰ ক্ৰম ওভোতায়'),
     '2 : 3': ('it compares the opening capitals alone',
               'ই মাথোঁ আৰম্ভণিৰ মূলধন তুলনা কৰে'),
     '20 : 30': ('it leaves the capital ratio unreduced',
                 'ই মূলধনৰ অনুপাত সৰল নকৰে')},
    'Check: 2,00,000 against 2,80,000 gives 5 : 7.',
    'পৰীক্ষা: 2,00,000 আৰু 2,80,000 ৰ অনুপাত 5 : 7।')

ROWS[59] = (
    'The capitals 8000 : 12000 are 2 : 3, so ₹2,400 is 2/5 of the profit and the total is 2400 × 5/2 = ₹6,000.',
    'মূলধন 8000 : 12000 = 2 : 3, গতিকে ₹2,400 = মুঠৰ 2/5, মুঠ = ₹6,000।',
    {'₹5,000': ('it adds ₹2,600 to ₹2,400',
                'ই ₹2,400 ত ₹2,600 যোগ কৰে'),
     '₹7,000': ('it takes the total as ₹2,400 × 2.9',
                'ই মুঠ ₹2,400 × 2.9 ধৰে'),
     '₹4,800': ('it doubles ₹2,400',
                'ই ₹2,400 দুগুণ কৰে')},
    'Check: ₹2,400 + ₹3,600 = ₹6,000 in the ratio 2 : 3.',
    'পৰীক্ষা: ₹2,400 + ₹3,600 = ₹6,000, অনুপাত 2 : 3।')

ROWS[60] = (
    'A works 12 months and B 6 with equal capitals, so 60000 × 12 = 720000 against 60000 × 6 = 360000, a ratio of 2 : 1, and A takes 24000 × 2/3 = ₹16,000.',
    'A ৰ 12 মাহ, B ৰ 6 মাহ: 720000 আৰু 360000 → 2 : 1, A = 24000 × 2/3 = ₹16,000।',
    {'₹12,000': ('it splits the profit equally',
                 'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹8,000': ('it reverses the ratio and gives A one third',
                'ই অনুপাত ওভোতাই A ক এতিয়া ভাগ দিয়ে'),
     '₹18,000': ('it gives A 3/4 of the profit',
                 'ই A ক লাভৰ 3/4 দিয়ে')},
    'Check: ₹16,000 + ₹8,000 = ₹24,000.', 'পৰীক্ষা: ₹16,000 + ₹8,000 = ₹24,000।')

ROWS[61] = (
    'Equal capitals leave the months 4, 6 and 12, which give 2 : 3 : 6 with eleven parts, so the third partner takes 5500 × 6/11 = ₹3,000.',
    'মূলধন সমান, মাহ 4, 6, 12 → 2 : 3 : 6, মুঠ এঘাৰ খণ্ড, তৃতীয় = 5500 × 6/11 = ₹3,000।',
    {'₹1,000': ('it gives the third partner the two parts of the first',
                'ই প্ৰথম জনৰ দুই খণ্ড তৃতীয়ক দিয়ে'),
     '₹1,500': ('it gives the third partner the three parts of the second',
                'ই দ্বিতীয় জনৰ তিনি খণ্ড তৃতীয়ক দিয়ে'),
     '₹2,500': ('it gives the third partner half of the profit',
                'ই তৃতীয়ক লাভৰ আধা দিয়ে')},
    'Check: ₹1,000 + ₹1,500 + ₹3,000 = ₹5,500.', 'পৰীক্ষা: ₹1,000 + ₹1,500 + ₹3,000 = ₹5,500।')

ROWS[62] = (
    'The salary is 1/10 of ₹6,000 = ₹600, and the remaining ₹5,400 is shared 3000 : 4000 : 5000 = 3 : 4 : 5, so A gets ₹1,350 + ₹600 = ₹1,950.',
    'দৰমহা ₹6,000 ৰ 1/10 = ₹600, বাকী ₹5,400 3 : 4 : 5 ত ভাগ, A = ₹1,350 + ₹600 = ₹1,950।',
    {'₹1,500': ('it takes 3/12 of the whole profit and forgets the salary',
                'ই গোটেই লাভৰ 3/12 লৈ দৰমহা পাহৰে'),
     '₹2,000': ('it takes A as one third of the profit',
                'ই A ক লাভৰ 1/3 ধৰে'),
     '₹1,800': ('it adds ₹450 of salary to ₹1,350',
                'ই ₹1,350 ত ₹450 দৰমহা যোগ কৰে')},
    'Check: A gets ₹600 salary and ₹1,350 share, ₹1,950 in all.',
    'পৰীক্ষা: A য়ে ₹600 দৰমহা আৰু ₹1,350 লাভাংশ, মুঠ ₹1,950 পায়।')

ROWS[63] = (
    'The capitals 9000 : 6000 are 3 : 2, five parts in all, so A takes 5000 × 3/5 = ₹3,000.',
    'মূলধন 3 : 2, পাঁচ খণ্ড, গতিকে A = 5000 × 3/5 = ₹3,000।',
    {'₹2,000': ('it gives A the two parts that belong to B',
                'ই B ৰ দুই খণ্ড A ক দিয়ে'),
     '₹2,500': ('it splits the profit equally',
                'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹3,500': ('it takes A as 70% of the profit',
                'ই A ক লাভৰ 70% ধৰে')},
    'Check: ₹3,000 + ₹2,000 = ₹5,000.', 'পৰীক্ষা: ₹3,000 + ₹2,000 = ₹5,000।')

ROWS[64] = (
    'The capitals 10000 : 15000 are 2 : 3, five parts in all, so the second partner takes 7500 × 3/5 = ₹4,500.',
    'মূলধন 2 : 3, পাঁচ খণ্ড, দ্বিতীয়ৰ ভাগ = 7500 × 3/5 = ₹4,500।',
    {'₹3,000': ('it gives the second partner the two parts of the first',
                'ই প্ৰথম জনৰ দুই খণ্ড দ্বিতীয়ক দিয়ে'),
     '₹4,000': ('it takes 8/15 of the profit',
                'ই লাভৰ 8/15 লয়'),
     '₹5,000': ('it takes 2/3 of the profit',
                'ই লাভৰ 2/3 লয়')},
    'Check: ₹3,000 + ₹4,500 = ₹7,500.', 'পৰীক্ষা: ₹3,000 + ₹4,500 = ₹7,500।')

ROWS[65] = (
    'The capitals 20000 : 25000 are 4 : 5, nine parts in all, so ₹8,000 is 4/9 of the profit and the total is 8000 × 9/4 = ₹18,000.',
    'মূলধন 4 : 5, ন খণ্ড, ₹8,000 = মুঠৰ 4/9, মুঠ = 8000 × 9/4 = ₹18,000।',
    {'₹16,000': ('it doubles ₹8,000',
                 'ই ₹8,000 দুগুণ কৰে'),
     '₹20,000': ('it adds 60% to ₹8,000',
                 'ই ₹8,000 ত 60% যোগ কৰে'),
     '₹15,000': ('it takes the total as ₹8,000 × 1.875',
                 'ই মুঠ ₹8,000 × 1.875 ধৰে')},
    'Check: ₹8,000 + ₹10,000 = ₹18,000 in the ratio 4 : 5.',
    'পৰীক্ষা: ₹8,000 + ₹10,000 = ₹18,000, অনুপাত 4 : 5।')

ROWS[66] = (
    'The capitals 5000 : 7000 : 8000 are 5 : 7 : 8, twenty parts in all, so A takes 36000 × 5/20 = ₹9,000.',
    'মূলধন 5 : 7 : 8, বিশ খণ্ড, গতিকে A = 36000 × 5/20 = ₹9,000।',
    {'₹12,600': ('it gives A the seven parts that belong to B',
                 'ই B ৰ সাত খণ্ড A ক দিয়ে'),
     '₹14,400': ('it gives A the eight parts that belong to C',
                 'ই C ৰ আঠ খণ্ড A ক দিয়ে'),
     '₹6,000': ('it takes A as one third of the profit',
                'ই A ক লাভৰ তৃতীয়াংশ ধৰে')},
    'Check: ₹9,000 + ₹12,600 + ₹14,400 = ₹36,000.', 'পৰীক্ষা: ₹9,000 + ₹12,600 + ₹14,400 = ₹36,000।')

ROWS[67] = (
    'The capitals 2000 : 3000 are 2 : 3, five parts in all, so A takes 1000 × 2/5 = ₹400.',
    'মূলধন 2 : 3, পাঁচ খণ্ড, গতিকে A = 1000 × 2/5 = ₹400।',
    {'₹600': ('it gives A the three parts that belong to B',
              'ই B ৰ তিনি খণ্ড A ক দিয়ে'),
     '₹500': ('it splits the profit equally',
              'ই লাভ সমানকৈ ভাগ কৰে'),
     '₹300': ('it takes A as 3/10 of the profit',
              'ই A ক লাভৰ 3/10 ধৰে')},
    'Check: ₹400 + ₹600 = ₹1,000.', 'পৰীক্ষা: ₹400 + ₹600 = ₹1,000।')

ROWS[68] = (
    'The capitals 45000 : 30000 : 60000 are 3 : 2 : 4, nine parts in all, so A takes 27000 × 3/9 = ₹9,000.',
    'মূলধন 3 : 2 : 4, ন খণ্ড, গতিকে A = 27000 × 3/9 = ₹9,000।',
    {'₹6,000': ('it gives A the two parts that belong to B',
                'ই B ৰ দুই খণ্ড A ক দিয়ে'),
     '₹12,000': ('it gives A the four parts that belong to C',
                 'ই C ৰ চাৰি খণ্ড A ক দিয়ে'),
     '₹10,000': ('it splits ₹27,000 into three nearly equal parts',
                 'ই ₹27,000 ক প্ৰায় তিনিভাগত সমান কৰে')},
    'Check: ₹9,000 + ₹6,000 + ₹12,000 = ₹27,000.', 'পৰীক্ষা: ₹9,000 + ₹6,000 + ₹12,000 = ₹27,000।')

ROWS[69] = (
    'Time = profit ÷ capital, so the periods are (8/4) : (3/3) = 2 : 1.',
    'সময় = লাভ ÷ মূলধন, গতিকে (8/4) : (3/3) = 2 : 1।',
    {'1 : 2': ('it reverses the order of the two quotients',
               'ই দুয়ো ভাগফলৰ ক্ৰম ওভোতায়'),
     '8 : 3': ('it repeats the profit ratio',
               'ই লাভৰ অনুপাত পুনৰায় দিয়ে'),
     '4 : 3': ('it repeats the capital ratio',
               'ই মূলধনৰ অনুপাত পুনৰায় দিয়ে')},
    'Check: 4 × 2 = 8 and 3 × 1 = 3, the given profit ratio.',
    'পৰীক্ষা: 4 × 2 = 8 আৰু 3 × 1 = 3, যি দিয়া লাভৰ অনুপাত।')

ROWS[70] = (
    'The capitals 18000 : 12000 are 3 : 2, five parts in all, so ₹6,000 is 3/5 of the profit and the total is 6000 × 5/3 = ₹10,000.',
    'মূলধন 18000 : 12000 = 3 : 2, পাঁচ খণ্ড, ₹6,000 = মুঠৰ 3/5, মুঠ = 6000 × 5/3 = ₹10,000।',
    {'₹12,000': ('it doubles ₹6,000',
                 'ই ₹6,000 দুগুণ কৰে'),
     '₹8,000': ('it adds ₹2,000 to ₹6,000',
                'ই ₹6,000 ত ₹2,000 যোগ কৰে'),
     '₹9,000': ('it takes the total as ₹6,000 × 1.5',
                'ই মুঠ ₹6,000 × 1.5 ধৰে')},
    'Check: ₹6,000 + ₹4,000 = ₹10,000 in the ratio 3 : 2.',
    'পৰীক্ষা: ₹6,000 + ₹4,000 = ₹10,000, অনুপাত 3 : 2।')
