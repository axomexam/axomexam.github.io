"""Per-row facts for batch 920, the adre-grade-4 problems-on-ages bank (48 rows).

Six rows were rebuilt because their answer was printed in the stem (rows 13, 18, 19, 30, 31, 47): the numbers were
changed so the answer no longer appears there, and the equations were re-solved to match. OPTIONS carries the new
choice lists for those rows, each keeping the answer at the same position so the A/B/C/D spread is untouched.
"""

STEMS = {
    13: ("The ages of two persons are in the ratio 2 : 3 and their difference is 10 years. What is the age of the "
         "younger person?",
         "দুজন ব্যক্তিৰ বয়সৰ অনুপাত 2 : 3 আৰু পাৰ্থক্য 10 বছৰ। সৰু ব্যক্তিজনৰ বয়স কিমান?"),
    18: ("A is four times as old as B. After 6 years, A will be three times as old as B. What is the present age of "
         "B?",
         "A ৰ বয়স B ৰ চাৰিগুণ। 6 বছৰৰ পিছত A ৰ বয়স B ৰ তিনিগুণ হ'ব। B ৰ বৰ্তমান বয়স কিমান?"),
    19: ("A mother is 4 times as old as her daughter. After 6 years, the mother will be 3 times as old as the "
         "daughter. What is the present age of the daughter?",
         "এগৰাকী মাতৃৰ বয়স জীয়ৰীৰ চাৰিগুণ। 6 বছৰৰ পিছত মাতৃৰ বয়স জীয়ৰীৰ তিনিগুণ হ'ব। জীয়ৰীৰ বৰ্তমান বয়স কিমান?"),
    30: ("A is 42 years old and B is 6 years old. After how many years will A be three times as old as B?",
         "A ৰ বয়স 42 বছৰ আৰু B ৰ বয়স 6 বছৰ। কিমান বছৰৰ পিছত A ৰ বয়স B ৰ তিনিগুণ হ'ব?"),
    31: ("A is 12 years older than B. If B is 20 years old now, what will be the sum of their ages after 5 years?",
         "A, B ৰ পৰা 12 বছৰ ডাঙৰ। যদি B ৰ বৰ্তমান বয়স 20 বছৰ, 5 বছৰৰ পিছত তেওঁলোকৰ বয়সৰ যোগফল কিমান হ'ব?"),
    47: ("A father is 50 years old and his son is 20 years old. After how many years will the father be twice as old "
         "as the son?",
         "এজন পিতাৰ বয়স 50 বছৰ আৰু পুত্ৰৰ বয়স 20 বছৰ। কিমান বছৰৰ পিছত পিতাৰ বয়স পুত্ৰৰ দুগুণ হ'ব?"),
}

OPTIONS = {
    13: (["10 years", "15 years", "30 years", "20 years"], 3),
    18: (["8 years", "16 years", "12 years", "18 years"], 2),
    19: (["12 years", "6 years", "15 years", "18 years"], 0),
    30: (["8 years", "15 years", "18 years", "12 years"], 3),
    31: (["62 years", "57 years", "67 years", "50 years"], 0),
    47: (["10 years", "15 years", "20 years", "25 years"], 0),
}

FACTS = {
    0: ("Let the son be x years and the father 3x. Their sum is x + 3x = 4x = 48, so x = 12. The father is 36, and "
        "12 + 36 = 48 checks the sum; the other choices would not add to 48 with a ratio of three.",
        "পুত্ৰৰ বয়স x আৰু পিতৃৰ 3x ধৰক। যোগফল x + 3x = 4x = 48, গতিকে x = 12। পিতৃ 36 বছৰ, আৰু 12 + 36 = 48 ৰে "
        "যোগফল পৰীক্ষা হয়; আন বিকল্পেৰে অনুপাত তিনি ৰাখি যোগফল 48 নহয়।"),
    1: ("Let the son be x and the father 2x, so x + 2x = 3x = 60 and x = 20. The father is 40, and 20 + 40 = 60 "
        "confirms it; taking half of 60 without the ratio would wrongly give 30.",
        "পুত্ৰ x আৰু পিতৃ 2x ধৰক, গতিকে 3x = 60 আৰু x = 20। পিতৃ 40 বছৰ, আৰু 20 + 40 = 60 ৰে পৰীক্ষা হয়; অনুপাত "
        "নলৈ 60 ক আধা কৰিলে ভুলকৈ 30 পোৱা যায়।"),
    2: ("Write the son as x and the father as 3x, so 4x = 60 and x = 15. The father is 45, and 15 + 45 = 60 checks "
        "the sum; 12 would need a ratio of 4, since 12 + 48 = 60.",
        "পুত্ৰ x আৰু পিতৃ 3x লিখক, গতিকে 4x = 60 আৰু x = 15। পিতৃ 45 বছৰ, আৰু 15 + 45 = 60 ৰে পৰীক্ষা হয়; 12 হ'লে "
        "অনুপাত 4 লাগিব, কাৰণ 12 + 48 = 60।"),
    3: ("Let B be x, so A is 2x and x + 2x = 3x = 45, giving x = 15. B is 15 and A is 30, and 15 + 30 = 45 checks "
        "it; 20 is the elder age here, not B.",
        "B = x ধৰক, তেন্তে A = 2x আৰু 3x = 45, গতিকে x = 15। B 15 বছৰ আৰু A 30 বছৰ, আৰু 15 + 30 = 45 ৰে "
        "পৰীক্ষা হয়; 20 ইয়াত ডাঙৰজনৰ বয়স।"),
    4: ("Let the son be x and the father 4x, so 5x = 50 and x = 10. The father is 40, and 10 + 40 = 50 checks the "
        "sum; the ratio also holds, because 40 : 10 reduces to 4 : 1.",
        "পুত্ৰ x আৰু পিতৃ 4x ধৰক, গতিকে 5x = 50 আৰু x = 10। পিতৃ 40 বছৰ, আৰু 10 + 40 = 50 ৰে পৰীক্ষা হয়; অনুপাতো "
        "মিলে, কাৰণ 40 : 10 = 4 : 1।"),
    5: ("Let the daughter be x and the mother 3x, so 4x = 48 and x = 12. The mother is 36, and 12 + 36 = 48 checks "
        "it; 16 would make the mother 48 and the sum 64, which is too large.",
        "জীয়েক x আৰু মাক 3x ধৰক, গতিকে 4x = 48 আৰু x = 12। মাক 36 বছৰ, আৰু 12 + 36 = 48 ৰে পৰীক্ষা হয়; 16 হ'লে "
        "মাক 48 আৰু যোগফল 64 হয়, যি বেছি।"),
    6: ("Five years from now he will be 25, so his present age is 25 - 5 = 20. The years are subtracted because the "
        "future age is the larger one; check that 20 + 5 = 25.",
        "পাঁচ বছৰ পিছত তেওঁ 25 বছৰ হ'ব, গতিকে বৰ্তমান বয়স 25 - 5 = 20। ভৱিষ্যতৰ বয়স ডাঙৰ, গতিকে বছৰ বিয়োগ "
        "কৰা হয়; 20 + 5 = 25 ৰে পৰীক্ষা কৰক।"),
    7: ("Four years ago he was 12, so his present age is 12 + 4 = 16. The years are added because he has grown since "
        "then; check that 16 - 4 = 12.",
        "চাৰি বছৰ আগতে তেওঁ 12 বছৰ আছিল, গতিকে বৰ্তমান বয়স 12 + 4 = 16। তেতিয়াৰ পৰা বয়স বাঢ়িছে, গতিকে বছৰ যোগ "
        "কৰা হয়; 16 - 4 = 12 ৰে পৰীক্ষা কৰক।"),
    8: ("In ten years he will be 40, so now he is 40 - 10 = 30. Check it forwards: 30 + 10 = 40, which matches the "
        "question, while 35 would give 45 in ten years.",
        "দহ বছৰ পিছত তেওঁ 40 বছৰ হ'ব, গতিকে এতিয়া 40 - 10 = 30। আগলৈ পৰীক্ষা: 30 + 10 = 40, যি প্ৰশ্নৰ লগত মিলে; "
        "35 হ'লে দহ বছৰত 45 হয়।"),
    9: ("Five years ago she was 25, so her present age is 25 + 5 = 30. Check it: 30 - 5 = 25, which matches; "
        "subtracting the 5 instead would wrongly give 20.",
        "পাঁচ বছৰ আগতে তেওঁ 25 বছৰ আছিল, গতিকে বৰ্তমান 25 + 5 = 30। পৰীক্ষা: 30 - 5 = 25, যি মিলে; 5 বিয়োগ "
        "কৰিলে ভুলকৈ 20 হয়।"),
    10: ("Let the parts be 2x and 3x, so 5x = 40 and x = 8. The younger person is 2x = 16 and the elder 3x = 24, and "
         "16 + 24 = 40 checks the sum; the ratio 16 : 24 reduces to 2 : 3.",
         "ভাগ দুটা 2x আৰু 3x ধৰক, গতিকে 5x = 40 আৰু x = 8। সৰুজন 2x = 16 আৰু ডাঙৰজন 3x = 24, আৰু 16 + 24 = 40 ৰে "
         "যোগফল পৰীক্ষা হয়; 16 : 24 = 2 : 3।"),
    11: ("The parts are 3x and 5x, so 8x = 64 and x = 8. The younger is 3x = 24 and the elder 5x = 40, and 24 + 40 = "
         "64 checks the sum; 20 would break the ratio 3 : 5.",
         "ভাগ 3x আৰু 5x, গতিকে 8x = 64 আৰু x = 8। সৰুজন 3x = 24 আৰু ডাঙৰজন 5x = 40, আৰু 24 + 40 = 64 ৰে যোগফল "
         "পৰীক্ষা হয়; 20 ল'লে 3 : 5 অনুপাত নিমিলে।"),
    12: ("The parts are 4x and 5x, so 9x = 45 and x = 5. The younger is 4x = 20 and the elder 5x = 25, and 20 + 25 = "
         "45 checks the sum; 20 : 25 reduces to 4 : 5.",
         "ভাগ 4x আৰু 5x, গতিকে 9x = 45 আৰু x = 5। সৰুজন 4x = 20 আৰু ডাঙৰজন 5x = 25, আৰু 20 + 25 = 45 ৰে যোগফল "
         "পৰীক্ষা হয়; 20 : 25 = 4 : 5।"),
    13: ("The ages are 2 parts and 3 parts, so the difference is 3x - 2x = x, and that difference is 10 years, giving "
         "x = 10. The younger is 2x = 20 and the elder 3x = 30, and 30 - 20 = 10 checks the difference.",
         "বয়স 2 ভাগ আৰু 3 ভাগ, গতিকে পাৰ্থক্য 3x - 2x = x, আৰু পাৰ্থক্য 10 বছৰ, গতিকে x = 10। সৰুজন 2x = 20 আৰু "
         "ডাঙৰজন 3x = 30, আৰু 30 - 20 = 10 ৰে পাৰ্থক্য পৰীক্ষা হয়।"),
    14: ("The parts are 5x and 7x, and the difference is 7x - 5x = 2x = 8, so x = 4. The younger is 5x = 20 and the "
         "elder 7x = 28, and 28 - 20 = 8 checks the difference.",
         "ভাগ 5x আৰু 7x, আৰু পাৰ্থক্য 7x - 5x = 2x = 8, গতিকে x = 4। সৰুজন 5x = 20 আৰু ডাঙৰজন 7x = 28, আৰু 28 - 20 "
         "= 8 ৰে পাৰ্থক্য পৰীক্ষা হয়।"),
    15: ("Their present sum is 66 - 5 - 5 = 56, because both ages grow by 5 years. Then 4x = 56 gives the son 14 and "
         "the father 42, and in five years 47 + 19 = 66.",
         "বৰ্তমান যোগফল 66 - 5 - 5 = 56, কাৰণ দুয়োৰে বয়স 5 বছৰকৈ বাঢ়ে। তাৰ পিছত 4x = 56 ৰে পুত্ৰ 14 আৰু পিতৃ 42 "
         "পোৱা যায়, আৰু পাঁচ বছৰত 47 + 19 = 66।"),
    16: ("A is 2B, and five years ago A was three times B: 2B - 5 = 3(B - 5) = 3B - 15, so B = 10. Check: A is 20, "
         "and five years ago 15 against 5, and 15 = 3 x 5.",
         "A = 2B, আৰু পাঁচ বছৰ আগতে A, B ৰ তিনিগুণ আছিল: 2B - 5 = 3(B - 5) = 3B - 15, গতিকে B = 10। পৰীক্ষা: A "
         "20 বছৰ, পাঁচ বছৰ আগতে 15 আৰু 5, আৰু 15 = 3 x 5।"),
    17: ("Let the son be x and the father 4x. In 10 years 4x + 10 = 2(x + 10) = 2x + 20, so 2x = 10 and x = 5. Check: "
         "in ten years 30 against 15, and 30 = 2 x 15.",
         "পুত্ৰ x আৰু পিতৃ 4x ধৰক। 10 বছৰত 4x + 10 = 2(x + 10) = 2x + 20, গতিকে 2x = 10 আৰু x = 5। পৰীক্ষা: দহ "
         "বছৰত 30 আৰু 15, আৰু 30 = 2 x 15।"),
    18: ("Let B be x, so A is 4x. After 6 years 4x + 6 = 3(x + 6) = 3x + 18, so x = 12. Check: A is 48, and in six "
         "years 54 against 18, and 54 = 3 x 18.",
         "B = x ধৰক, তেন্তে A = 4x। 6 বছৰৰ পিছত 4x + 6 = 3(x + 6) = 3x + 18, গতিকে x = 12। পৰীক্ষা: A 48 বছৰ, ছয় "
         "বছৰত 54 আৰু 18, আৰু 54 = 3 x 18।"),
    19: ("Let the daughter be x and the mother 4x. After 6 years 4x + 6 = 3(x + 6) = 3x + 18, so x = 12. Check: the "
         "mother is 48, and in six years 54 against 18, and 54 = 3 x 18.",
         "জীয়েক x আৰু মাক 4x ধৰক। 6 বছৰৰ পিছত 4x + 6 = 3(x + 6) = 3x + 18, গতিকে x = 12। পৰীক্ষা: মাক 48 বছৰ, ছয় "
         "বছৰত 54 আৰু 18, আৰু 54 = 3 x 18।"),
    20: ("Removing the 4-year gap leaves 40 - 4 = 36 to split equally, so B is 18 and A is 22. Check: 18 + 22 = 40 "
         "and 22 - 18 = 4, which matches the question.",
         "4 বছৰৰ পাৰ্থক্য বাদ দিলে 40 - 4 = 36 সমানে ভগ কৰিবলগীয়া থাকে, গতিকে B 18 আৰু A 22। পৰীক্ষা: 18 + 22 = 40 "
         "আৰু 22 - 18 = 4, যি প্ৰশ্নৰ লগত মিলে।"),
    21: ("Taking the difference away leaves 50 - 10 = 40 to split equally, so the younger is 20 and the elder 30. "
         "Check: 20 + 30 = 50 and 30 - 20 = 10, which matches the question.",
         "পাৰ্থক্য বাদ দিলে 50 - 10 = 40 সমানে ভগ হয়, গতিকে সৰুজন 20 আৰু ডাঙৰজন 30। পৰীক্ষা: 20 + 30 = 50 আৰু 30 - "
         "20 = 10, যি প্ৰশ্নৰ লগত মিলে।"),
    22: ("Let the younger be x and the elder 2x, so 3x = 36 and x = 12. The elder is 24, and 12 + 24 = 36 checks it; "
         "18 is half the sum, which ignores the doubling.",
         "সৰুজন x আৰু ডাঙৰজন 2x ধৰক, গতিকে 3x = 36 আৰু x = 12। ডাঙৰজন 24, আৰু 12 + 24 = 36 ৰে পৰীক্ষা হয়; 18 "
         "যোগফলৰ আধা, যিয়ে দুগুণ সম্পৰ্কক আওকাণ কৰে।"),
    23: ("Taking the 25-year gap away leaves 55 - 25 = 30 to split equally, so the son is 15 and the father 40. "
         "Check: 15 + 40 = 55 and 40 - 15 = 25, which matches the question.",
         "25 বছৰৰ পাৰ্থক্য বাদ দিলে 55 - 25 = 30 সমানে ভগ হয়, গতিকে পুত্ৰ 15 আৰু পিতৃ 40। পৰীক্ষা: 15 + 40 = 55 "
         "আৰু 40 - 15 = 25, যি প্ৰশ্নৰ লগত মিলে।"),
    24: ("A is 5 years older, so B is 20 - 5 = 15. Adding the 5 would wrongly give 25; check it forwards, 15 + 5 = "
         "20, which matches the age of A given in the question.",
         "A 5 বছৰে ডাঙৰ, গতিকে B = 20 - 5 = 15। 5 যোগ কৰিলে ভুলকৈ 25 হয়; আগলৈ পৰীক্ষা কৰক, 15 + 5 = 20, যি প্ৰশ্নত "
         "দিয়া A ৰ বয়সৰ লগত মিলে।"),
    25: ("A is twice B, so B is 24 / 2 = 12. Check it forwards: 12 x 2 = 24, which matches the age of A, while 14 "
         "would need A to be 28.",
         "A, B ৰ দুগুণ, গতিকে B = 24 / 2 = 12। আগলৈ পৰীক্ষা: 12 x 2 = 24, যি A ৰ বয়সৰ লগত মিলে; 14 হ'লে A 28 "
         "হ'ব লাগিব।"),
    26: ("The man is three times his son, so his age is 3 x 12 = 36. Check it backwards: 36 / 3 = 12, which matches "
         "the age of the son, while 48 would need a ratio of four.",
         "মানুহজন পুত্ৰৰ তিনি গুণ, গতিকে বয়স 3 x 12 = 36। উলটাই পৰীক্ষা: 36 / 3 = 12, যি পুত্ৰৰ বয়সৰ লগত মিলে; 48 "
         "হ'লে অনুপাত চাৰি লাগিব।"),
    27: ("Each age grows by 5 years, so the sum grows by 5 + 5 = 10, and 15 + 20 + 10 = 45. Working the ages out "
         "gives 20 and 25, and 20 + 25 = 45, which agrees.",
         "দুয়োৰে বয়স 5 বছৰকৈ বাঢ়ে, গতিকে যোগফল 5 + 5 = 10 ৰে বাঢ়ে, আৰু 15 + 20 + 10 = 45। বয়স উলিয়ালে 20 আৰু "
         "25 পোৱা যায়, আৰু 20 + 25 = 45, যি মিলে।"),
    28: ("Each age falls by 3 years, so the sum falls by 3 + 3 = 6, and 10 + 15 - 6 = 19. Working the ages out gives "
         "7 and 12, and 7 + 12 = 19, which agrees.",
         "দুয়োৰে বয়স 3 বছৰকৈ কমে, গতিকে যোগফল 3 + 3 = 6 ৰে কমে, আৰু 10 + 15 - 6 = 19। বয়স উলিয়ালে 7 আৰু 12 "
         "পোৱা যায়, আৰু 7 + 12 = 19, যি মিলে।"),
    29: ("Let x be the years needed. Then 40 + x = 2(10 + x) = 20 + 2x, so x = 20. Check: in 20 years the father is "
         "60 and the son 30, and 60 = 2 x 30.",
         "প্ৰয়োজনীয় বছৰ x ধৰক। তেন্তে 40 + x = 2(10 + x) = 20 + 2x, গতিকে x = 20। পৰীক্ষা: 20 বছৰত পিতৃ 60 আৰু "
         "পুত্ৰ 30, আৰু 60 = 2 x 30।"),
    30: ("After x years the ages are 42 + x and 6 + x, and 42 + x = 3(6 + x) = 18 + 3x, so 24 = 2x and x = 12. "
         "Check: in 12 years A is 54 and B is 18, and 54 = 3 x 18.",
         "x বছৰৰ পিছত বয়স 42 + x আৰু 6 + x, আৰু 42 + x = 3(6 + x) = 18 + 3x, গতিকে 24 = 2x আৰু x = 12। পৰীক্ষা: "
         "12 বছৰত A 54 আৰু B 18, আৰু 54 = 3 x 18।"),
    31: ("An age difference never changes, because both ages grow by the same number of years, so A stays 12 years "
         "older. B is 20 and A is 32, and after 5 years they are 25 and 37, which add to 62 years.",
         "বয়সৰ পাৰ্থক্য কেতিয়াও সলনি নহয়, কাৰণ দুয়োৰে বয়স একে বছৰে বাঢ়ে, গতিকে A 12 বছৰে ডাঙৰ হৈয়ে থাকে। B 20 "
         "আৰু A 32, আৰু 5 বছৰৰ পিছত 25 আৰু 37, যাৰ যোগফল 62 বছৰ।"),
    32: ("The younger brother is 6 years less than the elder, so 24 - 6 = 18. Check: 18 + 6 = 24, which matches the "
         "age of the elder, while adding 6 would wrongly give 30.",
         "সৰু ভাইটি ডাঙৰতকৈ 6 বছৰ সৰু, গতিকে 24 - 6 = 18। পৰীক্ষা: 18 + 6 = 24, যি ডাঙৰজনৰ বয়সৰ লগত মিলে; 6 যোগ "
         "কৰিলে ভুলকৈ 30 হয়।"),
    33: ("The average is the sum divided by the count, so the sum is the average times the count: 15 x 4 = 60. "
         "Check: 60 / 4 = 15, which is the average given in the question.",
         "গড় মানে যোগফলক সংখ্যাৰে হৰণ, গতিকে যোগফল = গড় x সংখ্যা = 15 x 4 = 60। পৰীক্ষা: 60 / 4 = 15, যি প্ৰশ্নত "
         "দিয়া গড়।"),
    34: ("The sum is the average times the number of members: 30 x 5 = 150. Check: 150 / 5 = 30, which is the average "
         "given, so the five ages add up to 150 years.",
         "যোগফল = গড় x সদস্য সংখ্যা = 30 x 5 = 150। পৰীক্ষা: 150 / 5 = 30, যি প্ৰশ্নত দিয়া গড়, গতিকে পাঁচোজনৰ "
         "বয়সৰ যোগফল 150 বছৰ।"),
    35: ("Let the son be x and the father x + 30. In 2 years x + 32 = 4(x + 2) = 4x + 8, so 3x = 24 and x = 8. Check: "
         "in two years 40 against 10, and 40 = 4 x 10.",
         "পুত্ৰ x আৰু পিতৃ x + 30 ধৰক। 2 বছৰত x + 32 = 4(x + 2) = 4x + 8, গতিকে 3x = 24 আৰু x = 8। পৰীক্ষা: দুবছৰত "
         "40 আৰু 10, আৰু 40 = 4 x 10।"),
    36: ("Let the son be x and the man 3x. Five years ago 3x - 5 = 4(x - 5) = 4x - 20, so x = 15. Check: the man is "
         "45, and five years ago 40 against 10, and 40 = 4 x 10.",
         "পুত্ৰ x আৰু মানুহজন 3x ধৰক। পাঁচ বছৰ আগতে 3x - 5 = 4(x - 5) = 4x - 20, গতিকে x = 15। পৰীক্ষা: মানুহজন 45, "
         "আৰু পাঁচ বছৰ আগতে 40 আৰু 10, আৰু 40 = 4 x 10।"),
    37: ("Let the daughter be x and the man 4x. In 20 years 4x + 20 = 2(x + 20) = 2x + 40, so 2x = 20 and x = 10. "
         "Check: in twenty years 60 against 30, and 60 = 2 x 30.",
         "জীয়েক x আৰু মানুহজন 4x ধৰক। 20 বছৰত 4x + 20 = 2(x + 20) = 2x + 40, গতিকে 2x = 20 আৰু x = 10। পৰীক্ষা: "
         "বিশ বছৰত 60 আৰু 30, আৰু 60 = 2 x 30।"),
    38: ("A is twice B, so the sum is 3B = 30 and B = 10, which makes A = 20. Check: 20 + 10 = 30 and 20 = 2 x 10, "
         "so the ratio and the sum both hold.",
         "A, B ৰ দুগুণ, গতিকে যোগফল 3B = 30 আৰু B = 10, যাৰ পৰা A = 20। পৰীক্ষা: 20 + 10 = 30 আৰু 20 = 2 x 10, "
         "গতিকে অনুপাত আৰু যোগফল দুয়ো মিলে।"),
    39: ("Ram has the extra 5 years, so Ram is (35 + 5) / 2 = 20 and Shyam is 15. Check: 20 + 15 = 35 and 20 - 15 = "
         "5, which matches the question.",
         "ৰামৰ ওচৰত বেছি 5 বছৰ, গতিকে ৰাম = (35 + 5) / 2 = 20 আৰু শ্যাম 15। পৰীক্ষা: 20 + 15 = 35 আৰু 20 - 15 = 5, "
         "যি প্ৰশ্নৰ লগত মিলে।"),
    40: ("Three parts are 18 years, so one part is 18 / 3 = 6, and B is four parts, that is 4 x 6 = 24. Check: 18 : "
         "24 reduces to 3 : 4, which matches the question.",
         "তিনি ভাগ 18 বছৰ, গতিকে এভাগ 18 / 3 = 6, আৰু B চাৰি ভাগ, অৰ্থাৎ 4 x 6 = 24। পৰীক্ষা: 18 : 24 = 3 : 4, যি "
         "প্ৰশ্নৰ লগত মিলে।"),
    41: ("Two parts are 12 years, so one part is 12 / 2 = 6, and the father is seven parts, that is 7 x 6 = 42. "
         "Check: 42 : 12 reduces to 7 : 2, which matches the question.",
         "দুই ভাগ 12 বছৰ, গতিকে এভাগ 12 / 2 = 6, আৰু পিতৃ সাত ভাগ, অৰ্থাৎ 7 x 6 = 42। পৰীক্ষা: 42 : 12 = 7 : 2, "
         "যি প্ৰশ্নৰ লগত মিলে।"),
    42: ("Ten years ago he was 10 years younger, so 25 - 10 = 15. Check it forwards: 15 + 10 = 25, which matches the "
         "present age; 35 would come from adding the years instead.",
         "দহ বছৰ আগতে তেওঁ 10 বছৰ সৰু আছিল, গতিকে 25 - 10 = 15। আগলৈ পৰীক্ষা: 15 + 10 = 25, যি বৰ্তমান বয়সৰ লগত "
         "মিলে; বছৰ যোগ কৰিলে ভুলকৈ 35 হয়।"),
    43: ("One third of her age means dividing by 3: 24 / 3 = 8. Check it forwards: 8 x 3 = 24, which matches the age "
         "of the mother, while 12 would be half of it.",
         "তেওঁৰ বয়সৰ এক তৃতীয়াংশ মানে 3 ৰে হৰণ: 24 / 3 = 8। আগলৈ পৰীক্ষা: 8 x 3 = 24, যি মাকৰ বয়সৰ লগত মিলে; 12 "
         "হ'লে আধা হয়।"),
    44: ("His present age is 20 + 10 = 30, because ten years have passed since he was 20. After 5 more years he will "
         "be 30 + 5 = 35, so two steps are needed: add the 10, then add the 5.",
         "বৰ্তমান বয়স 20 + 10 = 30, কাৰণ 20 বছৰ বয়সৰ পৰা দহ বছৰ পাৰ হৈছে। আৰু 5 বছৰৰ পিছত 30 + 5 = 35 হ'ব, গতিকে "
         "দুই খোজ লাগে: প্ৰথমে 10 যোগ, তাৰ পিছত 5 যোগ।"),
    45: ("Twins have the same age, so the sum is twice one age: 36 / 2 = 18. Check: 18 + 18 = 36, which matches the "
         "sum, and both are 18 years old.",
         "যমজৰ বয়স একেই, গতিকে যোগফল এটা বয়সৰ দুগুণ: 36 / 2 = 18। পৰীক্ষা: 18 + 18 = 36, যি যোগফলৰ লগত মিলে, আৰু "
         "দুয়ো 18 বছৰ।"),
    46: ("Let the grandson be x and the grandfather 5x, so 6x = 72 and x = 12. The grandfather is 60, and 12 + 60 = "
         "72 checks the sum; 60 : 12 reduces to 5 : 1.",
         "নাতি x আৰু ককা 5x ধৰক, গতিকে 6x = 72 আৰু x = 12। ককা 60 বছৰ, আৰু 12 + 60 = 72 ৰে যোগফল পৰীক্ষা হয়; 60 : "
         "12 = 5 : 1।"),
    47: ("After x years the ages are 50 + x and 20 + x, and 50 + x = 2(20 + x) = 40 + 2x, so x = 10. Check: in 10 "
         "years the father is 60 and the son 30, and 60 = 2 x 30.",
         "x বছৰৰ পিছত বয়স 50 + x আৰু 20 + x, আৰু 50 + x = 2(20 + x) = 40 + 2x, গতিকে x = 10। পৰীক্ষা: 10 বছৰত "
         "পিতৃ 60 আৰু পুত্ৰ 30, আৰু 60 = 2 x 30।"),
}
