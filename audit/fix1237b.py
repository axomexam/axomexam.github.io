#!/usr/bin/env python3
"""Batch 1237 part B, RRB NTPC number series: rows 17-32 (ratio series, squares, cubes and products)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/number-series/question-001.json'

EXPL = {
 17: ("Each term is double the one before it, because 3 doubled is 6 and 6 doubled is 12, so 24 doubled "
      "gives 48. The options 36, 42 and 54 come from a step of twelve, eighteen or thirty, so none keeps "
      "the doubling. Check: '3, 6, 12, 24, 48.'",
      "প্ৰতিটো পদ আগৰটোৰ দুগুণ, কাৰণ 3 ৰ দুগুণ 6 আৰু 6 ৰ দুগুণ 12, সেয়ে 24 ৰ দুগুণে 48 "
      "দিয়ে। 36, 42 আৰু 54 ক্ৰমে বাৰ, আঠৰ ওপৰত আঠ বা ত্ৰিশৰ খোজৰপৰা আহে, সেয়ে এটাও "
      "দুগুণ ৰখা নাই। "
      "পৰীক্ষা: '3, 6, 12, 24, 48।'"),
 18: ("Every term is three times the last, because 2 times 3 is 6 and 6 times 3 is 18, so 54 times 3 "
      "gives 162. The options 108, 144 and 216 come from a factor of two, four or a step of sixty two, "
      "so none keeps the factor of three. Check: '2, 6, 18, 54, 162.'",
      "প্ৰতিটো পদ আগৰটোৰ তিনি গুণ, কাৰণ 2 গুণ 3 সমান 6 আৰু 6 গুণ 3 সমান 18, সেয়ে 54 গুণ 3 য়ে "
      "162 দিয়ে। 108, 144 আৰু 216 ক্ৰমে দুই, চাৰিৰ গুণক বা বাৰষষ্ঠিৰ খোজৰপৰা আহে, সেয়ে "
      "এটাও তিনিৰ গুণক ৰখা নাই। "
      "পৰীক্ষা: '2, 6, 18, 54, 162।'"),
 19: ("The series multiplies by four at each step, because 3 times 4 is 12 and 12 times 4 is 48, so 192 "
      "times 4 gives 768. The options 576, 960 and 384 come from a factor of three or five, so none "
      "keeps the factor of four. Check: '3, 12, 48, 192, 768.'",
      "শৃংখলা প্ৰতিটো খোজত চাৰিৰে পূৰণ হয়, কাৰণ 3 গুণ 4 সমান 12 আৰু 12 গুণ 4 সমান 48, সেয়ে "
      "192 গুণ 4 য়ে 768 দিয়ে। 576, 960 আৰু 384 ক্ৰমে তিনি বা পাঁচৰ গুণকৰপৰা আহে, সেয়ে "
      "এটাও চাৰিৰ গুণক ৰখা নাই। "
      "পৰীক্ষা: '3, 12, 48, 192, 768।'"),
 20: ("Each term is half the one before it, because 96 halved is 48 and 48 halved is 24, so 12 halved "
      "gives 6. The options 4, 8 and 3 come from dividing by three, one and a half or four, so none "
      "keeps the halving. Check: '96, 48, 24, 12, 6.'",
      "প্ৰতিটো পদ আগৰটোৰ আধা, কাৰণ 96 ৰ আধা 48 আৰু 48 ৰ আধা 24, সেয়ে 12 ৰ আধাই 6 দিয়ে। "
      "4, 8 আৰু 3 ক্ৰমে তিনি, দেৰ আৰু চাৰিৰে হৰণ কৰি পোৱা যায়, সেয়ে এটাও আধা কৰা নিয়ম "
      "ৰখা নাই। "
      "পৰীক্ষা: '96, 48, 24, 12, 6।'"),
 21: ("Every term is three times the last, because 5 times 3 is 15 and 15 times 3 is 45, so 135 times 3 "
      "gives 405. The options 270, 360 and 450 come from a factor of two, three and a third or a step of "
      "forty five, so none keeps the factor of three. "
      "Check: '5, 15, 45, 135, 405.'",
      "প্ৰতিটো পদ আগৰটোৰ তিনি গুণ, কাৰণ 5 গুণ 3 সমান 15 আৰু 15 গুণ 3 সমান 45, সেয়ে 135 গুণ 3 "
      "য়ে 405 দিয়ে। 270, 360 আৰু 450 ক্ৰমে দুইৰ গুণক, তিনি আৰু এক তৃতীয়াংশ বা পঞ্চল্লিশৰ "
      "খোজৰপৰা আহে, সেয়ে এটাও তিনিৰ গুণক ৰখা নাই। "
      "পৰীক্ষা: '5, 15, 45, 135, 405।'"),
 22: ("The series multiplies by five each time, because 1 times 5 is 5 and 5 times 5 is 25, so 125 times "
      "5 gives 625. The options 600, 650 and 575 come from a step of four hundred and seventy five or "
      "five hundred, so none keeps the factor of five. "
      "Check: '1, 5, 25, 125, 625.'",
      "শৃংখলা প্ৰতিবাৰে পাঁচেৰে পূৰণ হয়, কাৰণ 1 গুণ 5 সমান 5 আৰু 5 গুণ 5 সমান 25, সেয়ে 125 "
      "গুণ 5 য়ে 625 দিয়ে। 600, 650 আৰু 575 ক্ৰমে চাৰিশ সাতাইশ বা পাঁচশৰ খোজৰপৰা আহে, "
      "সেয়ে এটাও পাঁচৰ গুণক ৰখা নাই। "
      "পৰীক্ষা: '1, 5, 25, 125, 625।'"),
 23: ("Each term is three times the one before it, because 7 times 3 is 21 and 21 times 3 is 63, so 189 "
      "times 3 gives 567. The options 756, 378 and 630 come from a factor of four, two or a step of "
      "sixty three, so none keeps the factor of three. "
      "Check: '7, 21, 63, 189, 567.'",
      "প্ৰতিটো পদ আগৰটোৰ তিনি গুণ, কাৰণ 7 গুণ 3 সমান 21 আৰু 21 গুণ 3 সমান 63, সেয়ে 189 গুণ 3 "
      "য়ে 567 দিয়ে। 756, 378 আৰু 630 ক্ৰমে চাৰি, দুইৰ গুণক বা তেষট্টিৰ খোজৰপৰা আহে, সেয়ে "
      "এটাও তিনিৰ গুণক ৰখা নাই। "
      "পৰীক্ষা: '7, 21, 63, 189, 567।'"),
 24: ("Every term doubles, because 4 doubled is 8 and 8 doubled is 16, so 32 doubled gives 64. The "
      "options 60, 66 and 62 come from a step of twenty eight or thirty, so none keeps the doubling. "
      "Check: '4, 8, 16, 32, 64.'",
      "প্ৰতিটো পদ দুগুণ হয়, কাৰণ 4 ৰ দুগুণ 8 আৰু 8 ৰ দুগুণ 16, সেয়ে 32 ৰ দুগুণে 64 দিয়ে। "
      "60, 66 আৰু 62 ক্ৰমে আঠাইশ বা ত্ৰিশৰ খোজৰপৰা আহে, সেয়ে এটাও দুগুণ ৰখা নাই। "
      "পৰীক্ষা: '4, 8, 16, 32, 64।'"),
 25: ("The terms are the squares of the counting numbers, because 1, 4, 9 and 16 are the squares of 1, "
      "2, 3 and 4, so the next is the square of 5, which is 25. The options 20, 24 and 36 come from "
      "adding 4, 8 or 20, so none is the next square. Check: '1, 4, 9, 16, 25.'",
      "পদবোৰ গণনা সংখ্যাৰ বৰ্গ, কাৰণ 1, 4, 9 আৰু 16 ক্ৰমে 1, 2, 3 আৰু 4 ৰ বৰ্গ, সেয়ে "
      "পৰৱৰ্তীটো 5 ৰ বৰ্গ, অৰ্থাৎ 25। 20, 24 আৰু 36 ক্ৰমে 4, 8 বা 20 যোগ কৰি পোৱা যায়, "
      "সেয়ে এটাও পৰৱৰ্তী বৰ্গ নহয়। "
      "পৰীক্ষা: '1, 4, 9, 16, 25।'"),
 26: ("The gaps are 3, 5 and 7, so the next gap is 9 and 17 plus 9 gives 26. The options 24, 28 and 25 "
      "come from a gap of seven, eleven or eight, so none keeps the odd growth. "
      "Check: '2, 5, 10, 17, 26.'",
      "ব্যৱধান ক্ৰমে 3, 5 আৰু 7, সেয়ে পৰৱৰ্তী ব্যৱধান 9 আৰু 17 যোগ 9 য়ে 26 দিয়ে। 24, 28 "
      "আৰু 25 ক্ৰমে সাত, এঘাৰ বা আঠৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও অযুগ্ম বৃদ্ধি ৰখা নাই। "
      "পৰীক্ষা: '2, 5, 10, 17, 26।'"),
 27: ("Each term is one less than a square, because 0, 3, 8 and 15 are 1, 4, 9 and 16 minus 1, so the "
      "next is 25 minus 1, which is 24. The options 22, 23 and 25 come from a gap of seven, eight or ten, "
      "so none follows the squares. Check: '0, 3, 8, 15, 24.'",
      "প্ৰতিটো পদ বৰ্গতকৈ এক কম, কাৰণ 0, 3, 8 আৰু 15 ক্ৰমে 1, 4, 9 আৰু 16 বিয়োগ 1, সেয়ে "
      "পৰৱৰ্তীটো 25 বিয়োগ 1, অৰ্থাৎ 24। 22, 23 আৰু 25 ক্ৰমে সাত, আঠ বা দহৰ ব্যৱধানৰপৰা "
      "আহে, সেয়ে এটাও বৰ্গ নমানি। "
      "পৰীক্ষা: '0, 3, 8, 15, 24।'"),
 28: ("The terms are the squares of the odd numbers, because 1, 9, 25 and 49 are the squares of 1, 3, 5 "
      "and 7, so the next is the square of 9, which is 81. The options 64, 100 and 72 come from the "
      "square of 8, 10 or another step, so none fits. Check: '1, 9, 25, 49, 81.'",
      "পদবোৰ অযুগ্ম সংখ্যাৰ বৰ্গ, কাৰণ 1, 9, 25 আৰু 49 ক্ৰমে 1, 3, 5 আৰু 7 ৰ বৰ্গ, সেয়ে "
      "পৰৱৰ্তীটো 9 ৰ বৰ্গ, অৰ্থাৎ 81। 64, 100 আৰু 72 ক্ৰমে 8 বা 10 ৰ বৰ্গ বা আন খোজৰপৰা "
      "আহে, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: '1, 9, 25, 49, 81।'"),
 29: ("The terms are the squares of the even numbers, because 4, 16, 36 and 64 are the squares of 2, 4, "
      "6 and 8, so the next is the square of 10, which is 100. The options 81, 121 and 144 come from the "
      "square of 9, 11 or 12, so none fits. Check: '4, 16, 36, 64, 100.'",
      "পদবোৰ যুগ্ম সংখ্যাৰ বৰ্গ, কাৰণ 4, 16, 36 আৰু 64 ক্ৰমে 2, 4, 6 আৰু 8 ৰ বৰ্গ, সেয়ে "
      "পৰৱৰ্তীটো 10 ৰ বৰ্গ, অৰ্থাৎ 100। 81, 121 আৰু 144 ক্ৰমে 9, 11 বা 12 ৰ বৰ্গৰপৰা আহে, "
      "সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: '4, 16, 36, 64, 100।'"),
 30: ("The terms are the cubes of the counting numbers, because 1, 8, 27 and 64 are the cubes of 1, 2, 3 "
      "and 4, so the next is the cube of 5, which is 125. The options 100, 121 and 144 are squares, so "
      "none is the next cube. Check: '1, 8, 27, 64, 125.'",
      "পদবোৰ গণনা সংখ্যাৰ ঘন, কাৰণ 1, 8, 27 আৰু 64 ক্ৰমে 1, 2, 3 আৰু 4 ৰ ঘন, সেয়ে "
      "পৰৱৰ্তীটো 5 ৰ ঘন, অৰ্থাৎ 125। 100, 121 আৰু 144 বৰ্গ, সেয়ে এটাও পৰৱৰ্তী ঘন নহয়। "
      "পৰীক্ষা: '1, 8, 27, 64, 125।'"),
 31: ("Each term is one more than a cube, because 2, 9, 28 and 65 are 1, 8, 27 and 64 plus 1, so the "
      "next is 125 plus 1, which is 126. The options 125, 124 and 127 come from the cube itself or one "
      "step off, so none keeps the plus one. Check: '2, 9, 28, 65, 126.'",
      "প্ৰতিটো পদ ঘনতকৈ এক বেছি, কাৰণ 2, 9, 28 আৰু 65 ক্ৰমে 1, 8, 27 আৰু 64 যোগ 1, সেয়ে "
      "পৰৱৰ্তীটো 125 যোগ 1, অৰ্থাৎ 126। 125, 124 আৰু 127 ক্ৰমে ঘনটোৱে বা এটা খোজৰ "
      "পাৰ্থক্যৰপৰা আহে, সেয়ে এটাও যোগ এক ৰখা নাই। "
      "পৰীক্ষা: '2, 9, 28, 65, 126।'"),
 32: ("Each term is the product of two consecutive numbers, because 6, 12, 20 and 30 are 2 times 3, 3 "
      "times 4, 4 times 5 and 5 times 6, so the next is 6 times 7, which is 42. The options 40, 44 and 38 "
      "come from another product or a step of ten, so none fits. Check: '6, 12, 20, 30, 42.'",
      "প্ৰতিটো পদ দুটা ক্ৰমিক সংখ্যাৰ পূৰণফল, কাৰণ 6, 12, 20 আৰু 30 ক্ৰমে 2 গুণ 3, 3 গুণ 4, 4 "
      "গুণ 5 আৰু 5 গুণ 6, সেয়ে পৰৱৰ্তীটো 6 গুণ 7, অৰ্থাৎ 42। 40, 44 আৰু 38 আন পূৰণফল বা "
      "দহৰ খোজৰপৰা আহে, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: '6, 12, 20, 30, 42।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 65
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part B rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
