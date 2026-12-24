"""Per-row facts for batch 915, the adre-grade-4 average bank (52 rows).

Every row is arithmetic, so the fact is the working itself: the sum, the division and the result, with the reason the
other three choices cannot be the answer. The builder (audit/fix915.py) puts it in front of the answer.
"""

FACTS = {
    0: ('Add the five numbers: 18 + 24 + 30 + 36 + 42 = 150, and divide by the count, 150 / 5 = 30. The numbers are '
        'evenly spaced, so the middle value 30 is also the average, and any other choice would not divide 150 by 5 '
        'exactly.',
        'পাঁচটা সংখ্যা যোগ কৰক: 18 + 24 + 30 + 36 + 42 = 150, আৰু সংখ্যাৰে হৰণ কৰক, 150 / 5 = 30। সংখ্যাবোৰ সমান '
        'অন্তৰত আছে, গতিকে মাজৰ মান 30য়েই গড়।'),
    1: ('Add the four numbers: 7 + 14 + 21 + 28 = 70, and divide by 4, 70 / 4 = 17.5. The average of an arithmetic '
        'sequence is the mean of its first and last terms, (7 + 28) / 2 = 17.5, which confirms the division.',
        'চাৰিটা সংখ্যা যোগ কৰক: 7 + 14 + 21 + 28 = 70, আৰু 4 ৰে হৰণ কৰক, 70 / 4 = 17.5। সমান্তৰ প্ৰগতিৰ গড় তাৰ '
        'প্ৰথম আৰু শেষ পদৰ মাজৰ মান, (7 + 28) / 2 = 17.5।'),
    2: ('Add the five numbers: 40 + 45 + 50 + 55 + 60 = 250, and divide by 5, 250 / 5 = 50. The numbers rise by 5 '
        'each time, so the middle number 50 is the average as well.',
        'পাঁচটা সংখ্যা যোগ কৰক: 40 + 45 + 50 + 55 + 60 = 250, আৰু 5 ৰে হৰণ কৰক, 250 / 5 = 50। সংখ্যাবোৰ প্ৰতিবাৰ '
        '5 কৰে বাঢ়ে, গতিকে মাজৰ সংখ্যা 50য়েই গড়।'),
    3: ('The average of the first n natural numbers is (n + 1) / 2, so for n = 25 it is (25 + 1) / 2 = 13. Check by '
        'the sum: 25 x 26 / 2 = 325, and 325 / 25 = 13.',
        'প্ৰথম n স্বাভাৱিক সংখ্যাৰ গড় (n + 1) / 2, গতিকে n = 25 ৰ বাবে (25 + 1) / 2 = 13। যোগফলৰে পৰীক্ষা কৰক: '
        '25 x 26 / 2 = 325, আৰু 325 / 25 = 13।'),
    4: ('The average of the first n natural numbers is (n + 1) / 2, so for n = 15 it is (15 + 1) / 2 = 8. The sum is '
        '15 x 16 / 2 = 120, and 120 / 15 = 8, which confirms the result.',
        'প্ৰথম n স্বাভাৱিক সংখ্যাৰ গড় (n + 1) / 2, গতিকে n = 15 ৰ বাবে (15 + 1) / 2 = 8। যোগফল 15 x 16 / 2 = 120, '
        'আৰু 120 / 15 = 8।'),
    5: ('The average of the first n natural numbers is (n + 1) / 2, so for n = 30 it is (30 + 1) / 2 = 15.5. The sum '
        'is 30 x 31 / 2 = 465, and 465 / 30 = 15.5, so the average need not be a whole number.',
        'প্ৰথম n স্বাভাৱিক সংখ্যাৰ গড় (n + 1) / 2, গতিকে n = 30 ৰ বাবে (30 + 1) / 2 = 15.5। যোগফল 30 x 31 / 2 = '
        '465, আৰু 465 / 30 = 15.5।'),
    6: ('The five consecutive numbers from 11 are 11, 12, 13, 14 and 15, whose sum is 65 and 65 / 5 = 13. In any run of '
        'consecutive numbers the average is the middle number, and here the middle one is 13.',
        '11 ৰ পৰা পাঁচটা ক্ৰমিক সংখ্যা 11, 12, 13, 14 আৰু 15, যাৰ যোগফল 65 আৰু 65 / 5 = 13। ক্ৰমিক সংখ্যাৰ '
        'শাৰীত গড় মাজৰ সংখ্যাটোৱেই, ইয়াত মাজৰটো 13।'),
    7: ('The six consecutive even numbers from 4 are 4, 6, 8, 10, 12 and 14, whose sum is 54 and 54 / 6 = 9. In a run '
        'of consecutive even numbers the average is the mean of the two middle terms, (8 + 10) / 2 = 9.',
        '4 ৰ পৰা ছটা ক্ৰমিক যুগ্ম সংখ্যা 4, 6, 8, 10, 12 আৰু 14, যাৰ যোগফল 54 আৰু 54 / 6 = 9। ক্ৰমিক যুগ্ম '
        'সংখ্যাৰ শাৰীত গড় দুটা মাজৰ পদৰ মাজৰ মান, (8 + 10) / 2 = 9।'),
    8: ('The four consecutive odd numbers from 7 are 7, 9, 11 and 13, whose sum is 40 and 40 / 4 = 10. The average of '
        'an arithmetic sequence is the mean of the first and last terms, (7 + 13) / 2 = 10.',
        '7 ৰ পৰা চাৰিটা ক্ৰমিক অযুগ্ম সংখ্যা 7, 9, 11 আৰু 13, যাৰ যোগফল 40 আৰু 40 / 4 = 10। সমান্তৰ প্ৰগতিৰ গড় '
        'প্ৰথম আৰু শেষ পদৰ মাজৰ মান, (7 + 13) / 2 = 10।'),
    9: ('The sum is the average multiplied by the number of items: 25 x 12 = 300. Check it backwards, 300 / 12 = 25, '
        'so the sum of the twelve numbers is 300 and the other choices give a different average.',
        'যোগফল গড়ক সংখ্যাৰে পূৰণ কৰি পোৱা যায়: 25 x 12 = 300। উলটাই পৰীক্ষা কৰক, 300 / 12 = 25, গতিকে বাৰটা '
        'সংখ্যাৰ যোগফল 300।'),
    10: ('The sum is the average multiplied by the count: 18 x 15 = 270. Check it backwards, 270 / 15 = 18, so the '
         'fifteen numbers add up to 270 and no other choice does.',
         'যোগফল গড়ক সংখ্যাৰে পূৰণ কৰি পোৱা যায়: 18 x 15 = 270। উলটাই পৰীক্ষা কৰক, 270 / 15 = 18, গতিকে পোন্ধৰটা '
         'সংখ্যাৰ যোগফল 270।'),
    11: ('The sum is the average multiplied by the count: 32 x 20 = 640. Check it backwards, 640 / 20 = 32, so the '
         'twenty numbers add up to 640, and a larger or smaller total would give a different average.',
         'যোগফল গড়ক সংখ্যাৰে পূৰণ কৰি পোৱা যায়: 32 x 20 = 640। উলটাই পৰীক্ষা কৰক, 640 / 20 = 32, গতিকে কুৰিটা '
         'সংখ্যাৰ যোগফল 640।'),
    12: ('The count is the sum divided by the average: 240 / 16 = 15, because 16 x 15 = 240. The number of items is '
         'therefore fifteen, and any other choice multiplied by 16 would not give 240.',
         'সংখ্যাৰ সংখ্যা যোগফলক গড়ৰে হৰণ কৰি পোৱা যায়: 240 / 16 = 15, কাৰণ 16 x 15 = 240। গতিকে সংখ্যাৰ সংখ্যা '
         'পোন্ধৰ।'),
    13: ('The count is the sum divided by the average: 480 / 24 = 20, because 24 x 20 = 480. There are therefore '
         'twenty numbers, and the other choices multiplied by 24 give a different total.',
         'সংখ্যাৰ সংখ্যা যোগফলক গড়ৰে হৰণ কৰি পোৱা যায়: 480 / 24 = 20, কাৰণ 24 x 20 = 480। গতিকে কুৰিটা সংখ্যা '
         'আছে।'),
    14: ('The count is the sum divided by the average: 306 / 18 = 17, because 18 x 17 = 306. There are therefore '
         'seventeen numbers, and 306 divided by any other choice does not give 18.',
         'সংখ্যাৰ সংখ্যা যোগফলক গড়ৰে হৰণ কৰি পোৱা যায়: 306 / 18 = 17, কাৰণ 18 x 17 = 306। গতিকে সোতৰটা সংখ্যা '
         'আছে।'),
    15: ('Add the six ages: 8 + 12 + 16 + 20 + 24 + 28 = 108, and divide by 6, 108 / 6 = 18 years. The ages rise by 4 '
        'each time, so the average is also the middle value between 16 and 20, that is 18.',
        'ছটা বয়স যোগ কৰক: 8 + 12 + 16 + 20 + 24 + 28 = 108, আৰু 6 ৰে হৰণ কৰক, 108 / 6 = 18 বছৰ। বয়সবোৰ প্ৰতিবাৰ '
        '4 কৰে বাঢ়ে, গতিকে গড় 16 আৰু 20 ৰ মাজৰ মান 18।'),
    16: ('Add the four ages: 45 + 40 + 15 + 10 = 110, and divide by 4, 110 / 4 = 27.5 years. The total is 110, which '
        'is not divisible by 4 exactly, so the average is the decimal 27.5 and not a whole number.',
        'চাৰিটা বয়স যোগ কৰক: 45 + 40 + 15 + 10 = 110, আৰু 4 ৰে হৰণ কৰক, 110 / 4 = 27.5 বছৰ। যোগফল 110, যি 4 ৰে '
        'সম্পূৰ্ণ বিভাজ্য নহয়, গতিকে গড় 27.5।'),
    17: ('The sum is the average multiplied by the number of boys: 14 x 5 = 70 years. Check it backwards, 70 / 5 = 14, '
        'so the five boys together are 70 years old, and the other choices do not divide to 14.',
        'যোগফল গড়ক ল\'ৰা সংখ্যাৰে পূৰণ কৰি পোৱা যায়: 14 x 5 = 70 বছৰ। উলটাই পৰীক্ষা কৰক, 70 / 5 = 14, গতিকে '
        'পাঁচজন ল\'ৰাৰ মুঠ বয়স 70 বছৰ।'),
    18: ('Add the four scores: 40 + 60 + 80 + 100 = 280, and divide by 4, 280 / 4 = 70 runs. The scores rise by 20 '
        'each innings, so the average is the mean of 60 and 80, that is 70.',
        'চাৰিটা ৰান যোগ কৰক: 40 + 60 + 80 + 100 = 280, আৰু 4 ৰে হৰণ কৰক, 280 / 4 = 70 ৰান। ৰানবোৰ প্ৰতি ইনিংছত '
        '20 কৰে বাঢ়ে, গতিকে গড় 60 আৰু 80 ৰ মাজৰ মান 70।'),
    19: ('The total runs are the average multiplied by the number of innings: 45 x 10 = 450 runs. Check it backwards, '
        '450 / 10 = 45, so the batsman had scored 450 runs in his ten innings.',
        'মুঠ ৰান গড়ক ইনিংছৰ সংখ্যাৰে পূৰণ কৰি পোৱা যায়: 45 x 10 = 450 ৰান। উলটাই পৰীক্ষা কৰক, 450 / 10 = 45, '
        'গতিকে দহ ইনিংছত বেটছমেনে 450 ৰান কৰিছিল।'),
    20: ('Add the five scores: 30 + 45 + 60 + 25 + 40 = 200, and divide by 5, 200 / 5 = 40 runs. A single match with '
        '60 runs does not make the average 60, because the low scores of 25 and 30 pull it down.',
        'পাঁচটা ৰান যোগ কৰক: 30 + 45 + 60 + 25 + 40 = 200, আৰু 5 ৰে হৰণ কৰক, 200 / 5 = 40 ৰান। এখন মাত্ৰত 60 '
        'ৰান হ\'লেও গড় 60 নহয়, কাৰণ 25 আৰু 30 ৰ কম ৰানে তাক তললৈ টানে।'),
    21: ('When the same distance is covered at two speeds, the average speed is 2xy / (x + y), so here 2 x 30 x 60 / '
        '(30 + 60) = 3600 / 90 = 40 km/h. The plain mean 45 km/h would be right only if the car spent equal time at '
        'each speed, not equal distance.',
        'একে দূৰত্ব দুটা গতিত অতিক্ৰম কৰিলে গড় গতি 2xy / (x + y), গতিকে ইয়াত 2 x 30 x 60 / (30 + 60) = 3600 / 90 '
        '= 40 কিমি/ঘণ্টা।'),
    22: ('The total distance is 120 + 180 = 300 km and the total time is 2 + 3 = 5 hours, so the average speed is '
        '300 / 5 = 60 km/h. Averaging the two speeds, (60 + 60) / 2, is unnecessary here because both parts were run '
        'at the same speed.',
        'মুঠ দূৰত্ব 120 + 180 = 300 কিমি আৰু মুঠ সময় 2 + 3 = 5 ঘণ্টা, গতিকে গড় গতি 300 / 5 = 60 কিমি/ঘণ্টা।'),
    23: ('The old total is 4 x 15 = 60; adding 25 gives 60 + 25 = 85 over 5 numbers, and 85 / 5 = 17. The new average '
        'is higher than 15 because 25 is above the old average, and the other choices are not 85 divided by 5.',
        'পুৰণি যোগফল 4 x 15 = 60; 25 যোগ কৰিলে 5 টা সংখ্যাৰ ওপৰত 60 + 25 = 85, আৰু 85 / 5 = 17। নতুন গড় 15 '
        'তকৈ বেছি, কাৰণ 25 পুৰণি গড়তকৈ ডাঙৰ।'),
    24: ('The old total is 6 x 12 = 72; adding 26 gives 72 + 26 = 98 over 7 numbers, and 98 / 7 = 14. The new average '
        'rises because 26 is far above 12, and 98 divided by 7 is exactly 14.',
        'পুৰণি যোগফল 6 x 12 = 72; 26 যোগ কৰিলে 7 টা সংখ্যাৰ ওপৰত 72 + 26 = 98, আৰু 98 / 7 = 14। নতুন গড় বাঢ়ে, '
        'কাৰণ 26 এ 12 তকৈ বহুত ডাঙৰ।'),
    25: ('The old total is 3 x 10 = 30; adding 18 gives 30 + 18 = 48 over 4 numbers, and 48 / 4 = 12. The new average '
        'is 12, between the old average 10 and the added number 18, which is what the rule predicts.',
        'পুৰণি যোগফল 3 x 10 = 30; 18 যোগ কৰিলে 4 টা সংখ্যাৰ ওপৰত 30 + 18 = 48, আৰু 48 / 4 = 12। নতুন গড় 12, '
        'পুৰণি গড় 10 আৰু যোগ কৰা সংখ্যা 18 ৰ মাজত।'),
    26: ('The total of the five numbers is 5 x 18 = 90, and the total of the four that remain is 4 x 16 = 64, so the '
        'removed number is 90 - 64 = 26. A number larger than 26 would leave a smaller average, and a smaller one a '
        'larger average.',
        'পাঁচটা সংখ্যাৰ যোগফল 5 x 18 = 90, আৰু বাকী থকা চাৰিটাৰ যোগফল 4 x 16 = 64, গতিকে আঁতৰোৱা সংখ্যাটো '
        '90 - 64 = 26।'),
    27: ('The total of the eight numbers is 8 x 15 = 120, and the total of the seven that remain is 7 x 14 = 98, so '
        'the removed number is 120 - 98 = 22. That number is above the old average, which is why the average fell '
        'after its removal.',
        'আঠটা সংখ্যাৰ যোগফল 8 x 15 = 120, আৰু বাকী থকা সাতটাৰ যোগফল 7 x 14 = 98, গতিকে আঁতৰোৱা সংখ্যাটো '
        '120 - 98 = 22।'),
    28: ('The wrong total is 20 x 15 = 300. The observation 30 was read as 50, so the total was overstated by 20, and '
        'the correct total is 300 - 20 = 280, which gives 280 / 20 = 14. The average falls because the true value was '
        'smaller than the recorded one.',
        'ভুল যোগফল 20 x 15 = 300। 30 ক 50 বুলি পঢ়া হৈছিল, গতিকে যোগফল 20 ৰে বেছি হৈছিল, আৰু শুদ্ধ যোগফল '
        '300 - 20 = 280, যাৰ পৰা 280 / 20 = 14।'),
    29: ('The wrong total is 10 x 25 = 250. The number 42 was read as 24, so the total was understated by 18, and the '
        'correct total is 250 + 18 = 268, which gives 268 / 10 = 26.8. The average rises because the true value was '
        'larger than the recorded one.',
        'ভুল যোগফল 10 x 25 = 250। 42 ক 24 বুলি পঢ়া হৈছিল, গতিকে যোগফল 18 ৰে কম হৈছিল, আৰু শুদ্ধ যোগফল '
        '250 + 18 = 268, যাৰ পৰা 268 / 10 = 26.8।'),
    30: ('The squares of the first four natural numbers are 1, 4, 9 and 16, whose sum is 30, and 30 / 4 = 7.5. Note '
        'that the average of the squares is not the square of the average: the square of 2.5 is 6.25, not 7.5.',
        'প্ৰথম চাৰিটা স্বাভাৱিক সংখ্যাৰ বৰ্গ 1, 4, 9 আৰু 16, যাৰ যোগফল 30, আৰু 30 / 4 = 7.5। মন কৰক, বৰ্গৰ গড় '
        'গড়ৰ বৰ্গ নহয়।'),
    31: ('Group A contributes 10 x 60 = 600 marks and group B contributes 20 x 75 = 1500 marks, so the total is 2100 '
        'over 30 students, and 2100 / 30 = 70. The combined average lies between 60 and 75 and nearer 75, because the '
        'larger group has the higher average.',
        'A গোটে 10 x 60 = 600 নম্বৰ আৰু B গোটে 20 x 75 = 1500 নম্বৰ যোগায়, গতিকে 30 জন শিক্ষাৰ্থীৰ ওপৰত মুঠ 2100, '
        'আৰু 2100 / 30 = 70।'),
    32: ('The boys contribute 15 x 70 = 1050 marks and the girls 10 x 80 = 800 marks, so the total is 1850 over 25 '
        'students, and 1850 / 25 = 74. The combined average is nearer 70 than 80 because there are more boys than '
        'girls.',
        'ল\'ৰাসকলে 15 x 70 = 1050 আৰু ছোৱালীবোৰে 10 x 80 = 800 নম্বৰ যোগায়, গতিকে 25 জনৰ ওপৰত মুঠ 1850, আৰু '
        '1850 / 25 = 74।'),
    33: ('The total of the five numbers is 5 x 24 = 120, and the four known numbers add up to 20 + 25 + 30 + 15 = 90, '
        'so the fifth number is 120 - 90 = 30. Any other choice would make the five numbers add up to something other '
        'than 120.',
        'পাঁচটা সংখ্যাৰ যোগফল 5 x 24 = 120, আৰু জনা চাৰিটাৰ যোগফল 20 + 25 + 30 + 15 = 90, গতিকে পঞ্চম সংখ্যাটো '
        '120 - 90 = 30।'),
    34: ('The total of the four numbers is 4 x 16 = 64, and the three known numbers add up to 12 + 18 + 20 = 50, so '
        'the fourth number is 64 - 50 = 14. The fourth number is below the average, which is why the other three can '
        'be above it.',
        'চাৰিটা সংখ্যাৰ যোগফল 4 x 16 = 64, আৰু জনা তিনিটাৰ যোগফল 12 + 18 + 20 = 50, গতিকে চতুৰ্থ সংখ্যাটো '
        '64 - 50 = 14।'),
    35: ('Adding the same number to every item adds that number to the average: 20 + 3 = 23. The sum rises from 200 to '
        '230 while the count stays 10, and 230 / 10 = 23, which confirms the shortcut.',
        'প্ৰতিটো সংখ্যালৈ একেই সংখ্যা যোগ কৰিলে গড়লৈও সেই সংখ্যা যোগ হয়: 20 + 3 = 23। যোগফল 200 ৰ পৰা 230 লৈ '
        'বাঢ়ে, আৰু 230 / 10 = 23।'),
    36: ('Subtracting the same number from every item subtracts it from the average: 25 - 5 = 20. The sum falls from '
        '200 to 160 while the count stays 8, and 160 / 8 = 20, which confirms the shortcut.',
        'প্ৰতিটো সংখ্যাৰ পৰা একেই সংখ্যা বিয়োগ কৰিলে গড়ৰ পৰাও বিয়োগ হয়: 25 - 5 = 20। যোগফল 200 ৰ পৰা 160 লৈ '
        'কমে, আৰু 160 / 8 = 20।'),
    37: ('Multiplying every item by the same number multiplies the average by it: 15 x 2 = 30. The sum rises from 180 '
        'to 360 while the count stays 12, and 360 / 12 = 30, which confirms the shortcut.',
        'প্ৰতিটো সংখ্যাক একেই সংখ্যাৰে পূৰণ কৰিলে গড়ো সেই সংখ্যাৰে পূৰণ হয়: 15 x 2 = 30। যোগফল 180 ৰ পৰা 360 লৈ '
        'বাঢ়ে, আৰু 360 / 12 = 30।'),
    38: ('Add the four decimals: 2.5 + 3.5 + 4.5 + 5.5 = 16, and divide by 4, 16 / 4 = 4. The numbers rise by 1 each '
        'time, so the average is the mean of 3.5 and 4.5, that is 4.',
        'চাৰিটা দশমিক যোগ কৰক: 2.5 + 3.5 + 4.5 + 5.5 = 16, আৰু 4 ৰে হৰণ কৰক, 16 / 4 = 4। সংখ্যাবোৰ প্ৰতিবাৰ 1 কৰে '
        'বাঢ়ে, গতিকে গড় 3.5 আৰু 4.5 ৰ মাজৰ মান 4।'),
    39: ('Add the five decimals: 0.5 + 1.5 + 2.5 + 3.5 + 4.5 = 12.5, and divide by 5, 12.5 / 5 = 2.5. The middle '
        'number of the run is 2.5, which agrees with the division.',
        'পাঁচটা দশমিক যোগ কৰক: 0.5 + 1.5 + 2.5 + 3.5 + 4.5 = 12.5, আৰু 5 ৰে হৰণ কৰক, 12.5 / 5 = 2.5। শাৰীৰ মাজৰ '
        'সংখ্যাটো 2.5, যি হৰণৰ ফলৰ লগত মিলে।'),
    40: ('The first five multiples of 7 are 7, 14, 21, 28 and 35, whose sum is 105, and 105 / 5 = 21. For multiples of '
        'a number, the average of the first n is n times that number plus that number, halved, here 7 x (1 + 5) / 2 = '
        '21.',
        '7 ৰ প্ৰথম পাঁচটা গুণিতক 7, 14, 21, 28 আৰু 35, যাৰ যোগফল 105, আৰু 105 / 5 = 21। গুণিতকৰ বাবে গড় '
        '7 x (1 + 5) / 2 = 21।'),
    41: ('The first four multiples of 12 are 12, 24, 36 and 48, whose sum is 120, and 120 / 4 = 30. The average is the '
        'mean of the first and last, (12 + 48) / 2 = 30, which confirms the division.',
        '12 ৰ প্ৰথম চাৰিটা গুণিতক 12, 24, 36 আৰু 48, যাৰ যোগফল 120, আৰু 120 / 4 = 30। গড় প্ৰথম আৰু শেষৰ মাজৰ '
        'মান, (12 + 48) / 2 = 30।'),
    42: ('The average of all the whole numbers from 10 to 20 is the mean of the two ends: (10 + 20) / 2 = 15. The sum '
        'is 11 x 15 = 165 over 11 numbers, and 165 / 11 = 15, which confirms it.',
        '10 ৰ পৰা 20 লৈ সকলো অখণ্ড সংখ্যাৰ গড় দুয়ো মূৰৰ মাজৰ মান: (10 + 20) / 2 = 15। যোগফল 11 x 15 = 165, আৰু '
        '165 / 11 = 15।'),
    43: ('The even numbers from 2 to 20 are 2, 4, 6, 8, 10, 12, 14, 16, 18 and 20, ten numbers in all, so the average '
        'is (2 + 20) / 2 = 11. The sum is 110 and 110 / 10 = 11.',
        '2 ৰ পৰা 20 লৈ যুগ্ম সংখ্যা 2, 4, 6, 8, 10, 12, 14, 16, 18 আৰু 20, মুঠ দহটা, গতিকে গড় (2 + 20) / 2 = 11। '
        'যোগফল 110 আৰু 110 / 10 = 11।'),
    44: ('The two numbers add up to 2 x 30 = 60. If one is twice the other, then x + 2x = 60, so 3x = 60 and x = 20, '
        'which means the numbers are 20 and 40. The smaller one is 20, and 40 alone is the larger number.',
        'দুটা সংখ্যাৰ যোগফল 2 x 30 = 60। এটা আনটোৰ দুগুণ হ\'লে x + 2x = 60, গতিকে 3x = 60 আৰু x = 20, অৰ্থাৎ '
        'সংখ্যা দুটা 20 আৰু 40। সৰুটো 20।'),
    45: ('Add the seven temperatures: 30 + 32 + 28 + 31 + 29 + 33 + 27 = 210, and divide by 7, 210 / 7 = 30. The '
        'deviations from 30 cancel out, +2 and -2, +1 and -1, +3 and -3, so the average is exactly 30.',
        'সাতটা উষ্ণতা যোগ কৰক: 30 + 32 + 28 + 31 + 29 + 33 + 27 = 210, আৰু 7 ৰে হৰণ কৰক, 210 / 7 = 30। 30 ৰ পৰা '
        'বিচ্যুতিবোৰ কটাকটি যায়, +2 আৰু -2, +1 আৰু -1, +3 আৰু -3।'),
    46: ('The total of the three numbers is 3 x 45 = 135, and the two known numbers add up to 40 + 50 = 90, so the '
        'third number is 135 - 90 = 45. It happens to equal the average, which is possible when the other two are 5 '
        'below and 5 above it.',
        'তিনিটা সংখ্যাৰ যোগফল 3 x 45 = 135, আৰু জনা দুটাৰ যোগফল 40 + 50 = 90, গতিকে তৃতীয় সংখ্যাটো '
        '135 - 90 = 45।'),
    47: ('The three numbers add up to 3 x 40 = 120, and 50 + 30 = 80 is already known, so x = 120 - 80 = 40. With x = '
        '40 the three numbers 50, 40 and 30 add to 120 and average 40, which checks the answer.',
        'তিনিটা সংখ্যাৰ যোগফল 3 x 40 = 120, আৰু 50 + 30 = 80 জনা আছে, গতিকে x = 120 - 80 = 40। x = 40 হ\'লে '
        '50, 40 আৰু 30 ৰ যোগফল 120 আৰু গড় 40।'),
    48: ('Four consecutive numbers whose average is 15.5 are 14, 15, 16 and 17, because the average of the two middle '
        'ones is (15 + 16) / 2 = 15.5. The largest of them is 17, and their sum is 62, and 62 / 4 = 15.5.',
        'গড় 15.5 থকা চাৰিটা ক্ৰমিক সংখ্যা 14, 15, 16 আৰু 17, কাৰণ মাজৰ দুটাৰ গড় (15 + 16) / 2 = 15.5। তাৰ '
        'আটাইতকৈ ডাঙৰটো 17।'),
    49: ('The total of the five numbers is 5 x 27 = 135, and the total of the four that remain is 4 x 25 = 100, so the '
        'excluded number is 135 - 100 = 35. It is above the old average, which is why the average fell to 25.',
        'পাঁচটা সংখ্যাৰ যোগফল 5 x 27 = 135, আৰু বাকী থকা চাৰিটাৰ যোগফল 4 x 25 = 100, গতিকে বাদ দিয়া সংখ্যাটো '
        '135 - 100 = 35।'),
    50: ('After eleven innings the batsman needs 11 x 34 = 374 runs in all, and he already has 10 x 32 = 320, so the '
        'eleventh innings must bring 374 - 320 = 54 runs. A score of 54 is above the new average, which is what is '
        'needed to lift an average.',
        'এঘাৰ ইনিংছৰ পিছত বেটছমেনৰ মুঠ 11 x 34 = 374 ৰান লাগে, আৰু তেওঁৰ হাতত ইতিমধ্যে 10 x 32 = 320 আছে, গতিকে '
        'এঘাৰতম ইনিংছত 374 - 320 = 54 ৰান লাগে।'),
    51: ('The total of the six numbers is 6 x 18 = 108, and the first three contribute 3 x 15 = 45, so the last three '
        'add up to 108 - 45 = 63 and their average is 63 / 3 = 21. The second half must be higher because the first '
        'half is below the overall average.',
        'ছটা সংখ্যাৰ যোগফল 6 x 18 = 108, আৰু প্ৰথম তিনিটাৰ যোগফল 3 x 15 = 45, গতিকে শেষৰ তিনিটাৰ যোগফল '
        '108 - 45 = 63 আৰু সিহঁতৰ গড় 63 / 3 = 21।'),
}
