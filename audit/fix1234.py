#!/usr/bin/env python3
"""Batch 1234 part A, RRB NTPC analogy: rows 0-16 (number proportions and short letter analogies)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/analogy/question-001.json'

EXPL = {
 0: ("Each pair squares the left number: 6 squared is 36, so 9 squared gives 81. The options 72, 64 and "
     "90 come from adding 12, squaring 8 and multiplying by 10, and none of those rules holds for both "
     "pairs. Check: '6 : 36 :: 9 : 81.'",
     "প্ৰতিটো যোৰে বাওঁ সংখ্যাক বৰ্গ কৰে: 6 ৰ বৰ্গ 36, সেয়ে 9 ৰ বৰ্গই 81 দিয়ে। 72, 64 আৰু "
     "90 ক্ৰমে 12 যোগ কৰি, 8 ৰ বৰ্গ লৈ আৰু 10 ৰে পূৰণ কৰি পোৱা যায়, আৰু সেই নিয়মৰ এটাও "
     "দুয়ো যোৰত খাপ নাখায়। "
     "পৰীক্ষা: '6 : 36 :: 9 : 81।'"),
 1: ("The right number is the left multiplied by 5, because 4 times 5 is 20, so 7 times 5 gives 35. The "
     "options 28, 21 and 14 come from multiplying by 4, 3 and 2, and none of them turns 4 into 20. "
     "Check: '4 : 20 :: 7 : 35.'",
     "সোঁ সংখ্যা বাওঁ সংখ্যাক 5 ৰে পূৰণ কৰি পোৱা যায়, কাৰণ 4 গুণ 5 সমান 20, সেয়ে 7 গুণ 5 য়ে "
     "35 দিয়ে। 28, 21 আৰু 14 ক্ৰমে 4, 3 আৰু 2 ৰে পূৰণ কৰি পোৱা যায়, আৰু এটাও 4 ক 20 "
     "নকৰে। "
     "পৰীক্ষা: '4 : 20 :: 7 : 35।'"),
 2: ("The second number is double the first: 12 doubled is 24, so 15 doubled gives 30. The options 20, "
     "45 and 25 come from adding 8, tripling and adding 10, and none of those steps doubles 12. "
     "Check: '12 : 24 :: 15 : 30.'",
     "দ্বিতীয় সংখ্যা প্ৰথমৰ দুগুণ: 12 ৰ দুগুণ 24, সেয়ে 15 ৰ দুগুণে 30 দিয়ে। 20, 45 আৰু "
     "25 ক্ৰমে 8 যোগ, তিনিৰে পূৰণ আৰু 10 যোগ কৰি পোৱা যায়, আৰু সেই খোজৰ এটাও 12 ৰ দুগুণ "
     "নহয়। "
     "পৰীক্ষা: '12 : 24 :: 15 : 30।'"),
 3: ("The right number is the cube of the left: 8 cubed is 512, so 3 cubed gives 27. The options 9, 81 "
     "and 6 come from squaring 3, taking 3 to the fourth power and doubling it, so none of them cubes "
     "the number. Check: '8 : 512 :: 3 : 27.'",
     "সোঁ সংখ্যা বাওঁ সংখ্যাৰ ঘন: 8 ৰ ঘন 512, সেয়ে 3 ৰ ঘনে 27 দিয়ে। 9, 81 আৰু 6 ক্ৰমে "
     "3 ৰ বৰ্গ, 3 ৰ চতুৰ্থ ঘাত আৰু দুগুণ কৰি পোৱা যায়, সেয়ে এটাও সংখ্যাটোৰ ঘন নহয়। "
     "পৰীক্ষা: '8 : 512 :: 3 : 27।'"),
 4: ("The left term is divided by 5 to give the right, because 15 divided by 5 is 3, so 40 divided by 5 "
     "gives 8. The options 5, 10 and 4 come from dividing by 8, by 4 and by 10, and none of those "
     "divisors turns 15 into 3. Check: '15 : 3 :: 40 : 8.'",
     "বাওঁ পদক 5 ৰে হৰণ কৰি সোঁ পদ পোৱা যায়, কাৰণ 15 ক 5 ৰে হৰণ কৰিলে 3, সেয়ে 40 ক 5 ৰে "
     "হৰণ কৰিলে 8 পোৱা যায়। 5, 10 আৰু 4 ক্ৰমে 8, 4 আৰু 10 ৰে হৰণ কৰি পোৱা যায়, আৰু সেই "
     "হৰণৰ এটাও 15 ক 3 নকৰে। "
     "পৰীক্ষা: '15 : 3 :: 40 : 8।'"),
 6: ("The right number is the square of the left: 11 squared is 121, so 13 squared gives 169. The "
     "options 144, 156 and 196 are the squares of 12 and 14 or a near miss, so they do not follow from "
     "13. Check: '11 : 121 :: 13 : 169.'",
     "সোঁ সংখ্যা বাওঁ সংখ্যাৰ বৰ্গ: 11 ৰ বৰ্গ 121, সেয়ে 13 ৰ বৰ্গই 169 দিয়ে। 144, 156 আৰু "
     "196 ক্ৰমে 12 আৰু 14 ৰ বৰ্গ বা ওচৰা-উচৰি মান, সেয়ে সেইবোৰ 13 ৰপৰা নাহে। "
     "পৰীক্ষা: '11 : 121 :: 13 : 169।'"),
 7: ("The right number is half the left: 100 halved is 50, so 60 halved gives 30. The options 20, 25 "
     "and 40 come from dividing by 5, by 4 and by 1.5, and none of those turns 100 into 50. "
     "Check: '100 : 50 :: 60 : 30.'",
     "সোঁ সংখ্যা বাওঁ সংখ্যাৰ আধা: 100 ৰ আধা 50, সেয়ে 60 ৰ আধাই 30 দিয়ে। 20, 25 আৰু 40 "
     "ক্ৰমে 5, 4 আৰু 1.5 ৰে হৰণ কৰি পোৱা যায়, আৰু সেইবোৰৰ এটাও 100 ক 50 নকৰে। "
     "পৰীক্ষা: '100 : 50 :: 60 : 30।'"),
 9: ("The right number is three times the left: 2 tripled is 6, so 5 tripled gives 15. The options 10, "
     "20 and 25 come from multiplying by 2, 4 and 5, and none of those turns 2 into 6. "
     "Check: '2 : 6 :: 5 : 15.'",
     "সোঁ সংখ্যা বাওঁ সংখ্যাৰ তিনি গুণ: 2 ৰ তিনি গুণ 6, সেয়ে 5 ৰ তিনি গুণে 15 দিয়ে। 10, 20 "
     "আৰু 25 ক্ৰমে 2, 4 আৰু 5 ৰে পূৰণ কৰি পোৱা যায়, আৰু এটাও 2 ক 6 নকৰে। "
     "পৰীক্ষা: '2 : 6 :: 5 : 15।'"),
 10: ("The right number is ten times the left: 9 times 10 is 90, so 7 times 10 gives 70. The options 63, "
      "77 and 49 come from multiplying by 9, 11 and 7, and none of those turns 9 into 90. "
      "Check: '9 : 90 :: 7 : 70.'",
      "সোঁ সংখ্যা বাওঁ সংখ্যাৰ দহ গুণ: 9 গুণ 10 সমান 90, সেয়ে 7 গুণ 10 য়ে 70 দিয়ে। 63, 77 "
      "আৰু 49 ক্ৰমে 9, 11 আৰু 7 ৰে পূৰণ কৰি পোৱা যায়, আৰু এটাও 9 ক 90 নকৰে। "
      "পৰীক্ষা: '9 : 90 :: 7 : 70।'"),
 11: ("Both sides of the pair are squares: 1 squared is 1, so 4 squared gives 16. The options 8, 12 and "
      "20 come from doubling, tripling and multiplying by 5, and none of those squares the left number. "
      "Check: '1 : 1 :: 4 : 16.'",
      "যোৰৰ দুয়ো ফালে বৰ্গ: 1 ৰ বৰ্গ 1, সেয়ে 4 ৰ বৰ্গই 16 দিয়ে। 8, 12 আৰু 20 ক্ৰমে "
      "দুগুণ, তিনি গুণ আৰু 5 ৰে পূৰণ কৰি পোৱা যায়, আৰু এটাও বাওঁ সংখ্যাৰ বৰ্গ নহয়। "
      "পৰীক্ষা: '1 : 1 :: 4 : 16।'"),
 12: ("The partner of a number here is its square: 7 squared is 49, so 12 squared gives 144. The options "
      "124, 132 and 24 come from adding 112, adding 120 and doubling, so none of them squares 12. "
      "Check: '7 : 49 :: 12 : 144.'",
      "ইয়াত সংখ্যাৰ সংগী তাৰ বৰ্গ: 7 ৰ বৰ্গ 49, সেয়ে 12 ৰ বৰ্গই 144 দিয়ে। 124, 132 আৰু "
      "24 ক্ৰমে 112 যোগ, 120 যোগ আৰু দুগুণ কৰি পোৱা যায়, সেয়ে এটাও 12 ৰ বৰ্গ নহয়। "
      "পৰীক্ষা: '7 : 49 :: 12 : 144।'"),
 13: ("Here the pair runs backward, so the second number's square root is the first: the square root of "
      "25 is 5, and the square root of 64 is 8. The options 4, 16 and 32 come from halving, squaring "
      "and halving again, so none of them is the root of 64. Check: '5 : 25 :: 8 : 64.'",
      "ইয়াত যোৰ ওলোটাকৈ চলে, সেয়ে দ্বিতীয় সংখ্যাৰ বৰ্গমূলেই প্ৰথম: 25 ৰ বৰ্গমূল 5, আৰু "
      "64 ৰ বৰ্গমূল 8। 4, 16 আৰু 32 ক্ৰমে আধা, বৰ্গ আৰু পুনৰ আধা কৰি পোৱা যায়, সেয়ে "
      "এটাও 64 ৰ বৰ্গমূল নহয়। "
      "পৰীক্ষা: '5 : 25 :: 8 : 64।'"),
 15: ("The second letter stands two places after the first, because A to C is a jump of two, so B moves "
      "two places to D. The options E, F and C come from a jump of three, four and one, so none of them "
      "keeps the same step. Check: 'A : C :: B : D.'",
      "দ্বিতীয় আখৰ প্ৰথমৰ দুটা ঠাই পিছত, কাৰণ A ৰপৰা C লৈ দুটা ঠাইৰ জাঁপ, সেয়ে B য়ে দুটা "
      "ঠাই গৈ D লয়। E, F আৰু C ক্ৰমে তিনি, চাৰি আৰু এটা ঠাইৰ জাঁপৰপৰা আহে, সেয়ে এটাও "
      "একে খোজ ৰখা নাই। "
      "পৰীক্ষা: 'A : C :: B : D।'"),
 16: ("Each group is a pair of consecutive letters and the second pair starts two places after the first, "
      "because AB goes to CD, so EF goes to GH. The options HI, FG and IJ shift by one, minus one and "
      "three, so none of them matches the step. Check: 'AB : CD :: EF : GH.'",
      "প্ৰতিটো গোট পৰস্পৰ লগা আখৰৰ যোৰ আৰু দ্বিতীয় যোৰ প্ৰথমৰ দুটা ঠাই পিছত আৰম্ভ হয়, কাৰণ "
      "AB ৰপৰা CD লৈ যায়, সেয়ে EF ৰপৰা GH লৈ যায়। HI, FG আৰু IJ ক্ৰমে এটা, ঋণাত্মক এটা "
      "আৰু তিনি ঠাই সৰে, সেয়ে এটাও খোজৰ লগত নিমিলে। "
      "পৰীক্ষা: 'AB : CD :: EF : GH।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 65
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part A rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
