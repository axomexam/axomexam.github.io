#!/usr/bin/env python3
"""Batch 1237 part A, RRB NTPC number series: rows 0-16 (constant and growing differences)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/number-series/question-001.json'

EXPL = {
 0: ("The gaps grow by two each time, because 6 minus 2 is 4, 12 minus 6 is 6 and 20 minus 12 is 8, so "
     "the next gap is 10 and 20 plus 10 gives 30. The options 24, 28 and 36 come from a flat gap or a "
     "gap of twelve, so none follows the growing gaps. Check: '2, 6, 12, 20, 30.'",
     "ব্যৱধান প্ৰতিবাৰে দুটাৰে বাঢ়ে, কাৰণ 6 বিয়োগ 2 সমান 4, 12 বিয়োগ 6 সমান 6 আৰু 20 বিয়োগ "
     "12 সমান 8, সেয়ে পৰৱৰ্তী ব্যৱধান 10 আৰু 20 যোগ 10 য়ে 30 দিয়ে। 24, 28 আৰু 36 সমান "
     "ব্যৱধান বা বাৰৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও বাঢ়ি যোৱা ব্যৱধান নমানি। "
     "পৰীক্ষা: '2, 6, 12, 20, 30।'"),
 1: ("Every term is four more than the one before it, because 5 to 9 is 4 and 9 to 13 is 4, so 17 plus "
     "4 gives 21. The options 20, 23 and 19 come from a step of three, six or two, so none keeps the "
     "four step. Check: '5, 9, 13, 17, 21.'",
     "প্ৰতিটো পদ আগৰটোৰপৰা চাৰি বেছি, কাৰণ 5 ৰপৰা 9 লৈ 4 আৰু 9 ৰপৰা 13 লৈ 4, সেয়ে 17 যোগ "
     "4 য়ে 21 দিয়ে। 20, 23 আৰু 19 ক্ৰমে তিনি, ছয় বা দুটা খোজৰপৰা আহে, সেয়ে এটাও চাৰিৰ "
     "খোজ ৰখা নাই। "
     "পৰীক্ষা: '5, 9, 13, 17, 21।'"),
 2: ("Each term is seven more than the last, because 3 to 10 is 7 and 10 to 17 is 7, so 24 plus 7 gives "
     "31. The options 29, 30 and 32 come from a step of five, six or eight, so none matches the seven "
     "step. Check: '3, 10, 17, 24, 31.'",
     "প্ৰতিটো পদ আগৰটোৰপৰা সাত বেছি, কাৰণ 3 ৰপৰা 10 লৈ 7 আৰু 10 ৰপৰা 17 লৈ 7, সেয়ে 24 যোগ "
     "7 য়ে 31 দিয়ে। 29, 30 আৰু 32 ক্ৰমে পাঁচ, ছয় বা আঠৰ খোজৰপৰা আহে, সেয়ে এটাও সাতৰ "
     "খোজত নিমিলে। "
     "পৰীক্ষা: '3, 10, 17, 24, 31।'"),
 3: ("The series falls by six each time, because 40 to 34 is 6 and 34 to 28 is 6, so 22 minus 6 gives "
     "16. The options 18, 15 and 14 come from a fall of four, seven or eight, so none keeps the six "
     "place fall. Check: '40, 34, 28, 22, 16.'",
     "শৃংখলা প্ৰতিবাৰে ছয়কৈ নামে, কাৰণ 40 ৰপৰা 34 লৈ 6 আৰু 34 ৰপৰা 28 লৈ 6, সেয়ে 22 বিয়োগ "
     "6 য়ে 16 দিয়ে। 18, 15 আৰু 14 ক্ৰমে চাৰি, সাত বা আঠৰ পতনৰপৰা আহে, সেয়ে এটাও ছয়ৰ "
     "পতন ৰখা নাই। "
     "পৰীক্ষা: '40, 34, 28, 22, 16।'"),
 4: ("Every term adds eleven to the one before it, because 11 to 22 is 11 and 22 to 33 is 11, so 44 plus "
     "11 gives 55. The options 54, 53 and 56 come from a step of ten, nine or twelve, so none follows "
     "the series. Check: '11, 22, 33, 44, 55.'",
     "প্ৰতিটো পদে আগৰটোত এঘাৰ যোগ কৰে, কাৰণ 11 ৰপৰা 22 লৈ 11 আৰু 22 ৰপৰা 33 লৈ 11, সেয়ে "
     "44 যোগ 11 য়ে 55 দিয়ে। 54, 53 আৰু 56 ক্ৰমে দহ, ন বা বাৰৰ খোজৰপৰা আহে, সেয়ে এটাও "
     "শৃংখলা নমানি। "
     "পৰীক্ষা: '11, 22, 33, 44, 55।'"),
 5: ("The terms are the multiples of seven in order, because 7 to 14 is 7 and 14 to 21 is 7, so 28 plus "
     "7 gives 35. The options 34, 36 and 33 come from a step of six, eight or five, so none keeps the "
     "seven step. Check: '7, 14, 21, 28, 35.'",
     "পদবোৰ ক্ৰমে সাতৰ গুণিতক, কাৰণ 7 ৰপৰা 14 লৈ 7 আৰু 14 ৰপৰা 21 লৈ 7, সেয়ে 28 যোগ 7 য়ে "
     "35 দিয়ে। 34, 36 আৰু 33 ক্ৰমে ছয়, আঠ বা পাঁচৰ খোজৰপৰা আহে, সেয়ে এটাও সাতৰ খোজ ৰখা "
     "নাই। "
     "পৰীক্ষা: '7, 14, 21, 28, 35।'"),
 6: ("The series drops ten at every step, because 100 to 90 is 10 and 90 to 80 is 10, so 70 minus 10 "
     "gives 60. The options 65, 50 and 55 come from a fall of five, twenty or fifteen, so none keeps the "
     "ten place fall. Check: '100, 90, 80, 70, 60.'",
     "শৃংখলা প্ৰতিটো খোজত দহকৈ নামে, কাৰণ 100 ৰপৰা 90 লৈ 10 আৰু 90 ৰপৰা 80 লৈ 10, সেয়ে 70 "
     "বিয়োগ 10 য়ে 60 দিয়ে। 65, 50 আৰু 55 ক্ৰমে পাঁচ, বিশ বা পোন্ধৰৰ পতনৰপৰা আহে, সেয়ে "
     "এটাও দহৰ পতন ৰখা নাই। "
     "পৰীক্ষা: '100, 90, 80, 70, 60।'"),
 7: ("Every term is seven more than the last, because 2 to 9 is 7 and 9 to 16 is 7, so 23 plus 7 gives "
     "30. The options 28, 29 and 31 come from a step of five, six or eight, so none follows the seven "
     "step. Check: '2, 9, 16, 23, 30.'",
     "প্ৰতিটো পদ আগৰটোৰপৰা সাত বেছি, কাৰণ 2 ৰপৰা 9 লৈ 7 আৰু 9 ৰপৰা 16 লৈ 7, সেয়ে 23 যোগ "
     "7 য়ে 30 দিয়ে। 28, 29 আৰু 31 ক্ৰমে পাঁচ, ছয় বা আঠৰ খোজৰপৰা আহে, সেয়ে এটাও সাতৰ "
     "খোজ নমানি। "
     "পৰীক্ষা: '2, 9, 16, 23, 30।'"),
 8: ("The terms fall by five each time, because 55 to 50 is 5 and 50 to 45 is 5, so 40 minus 5 gives "
     "35. The options 30, 36 and 34 come from a fall of ten, four or six, so none keeps the five place "
     "fall. Check: '55, 50, 45, 40, 35.'",
     "পদবোৰ প্ৰতিবাৰে পাঁচকৈ নামে, কাৰণ 55 ৰপৰা 50 লৈ 5 আৰু 50 ৰপৰা 45 লৈ 5, সেয়ে 40 বিয়োগ "
     "5 য়ে 35 দিয়ে। 30, 36 আৰু 34 ক্ৰমে দহ, চাৰি বা ছয়ৰ পতনৰপৰা আহে, সেয়ে এটাও পাঁচৰ "
     "পতন ৰখা নাই। "
     "পৰীক্ষা: '55, 50, 45, 40, 35।'"),
 9: ("The gaps grow by three each time, because 2 to 7 is 5, 7 to 15 is 8 and 15 to 26 is 11, so the "
     "next gap is 14 and 26 plus 14 gives 40. The options 37, 39 and 42 come from a gap of eleven, "
     "thirteen or sixteen, so none follows the growth. Check: '2, 7, 15, 26, 40.'",
     "ব্যৱধান প্ৰতিবাৰে তিনিকৈ বাঢ়ে, কাৰণ 2 ৰপৰা 7 লৈ 5, 7 ৰপৰা 15 লৈ 8 আৰু 15 ৰপৰা 26 লৈ "
     "11, সেয়ে পৰৱৰ্তী ব্যৱধান 14 আৰু 26 যোগ 14 য়ে 40 দিয়ে। 37, 39 আৰু 42 ক্ৰমে এঘাৰ, "
     "তেৰ বা ষোল্লৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও বৃদ্ধি নমানি। "
     "পৰীক্ষা: '2, 7, 15, 26, 40।'"),
 10: ("The gaps are 3, 6 and 9, so the next gap is 12 and 19 plus 12 gives 31. The options 30, 28 and 33 "
      "come from a gap of eleven, nine or fourteen, so none continues the run of three. "
      "Check: '1, 4, 10, 19, 31.'",
      "ব্যৱধান ক্ৰমে 3, 6 আৰু 9, সেয়ে পৰৱৰ্তী ব্যৱধান 12 আৰু 19 যোগ 12 য়ে 31 দিয়ে। 30, 28 "
      "আৰু 33 ক্ৰমে এঘাৰ, ন বা চৈধ্যৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও তিনিৰ শৃংখলা আগবঢ়াই "
      "নিদিয়ে। "
      "পৰীক্ষা: '1, 4, 10, 19, 31।'"),
 11: ("The gaps are 3, 6 and 9, so the next gap is 12 and 21 plus 12 gives 33. The options 35, 34 and 36 "
      "come from a gap of fourteen, thirteen or fifteen, so none keeps the growth of three. "
      "Check: '3, 6, 12, 21, 33.'",
      "ব্যৱধান ক্ৰমে 3, 6 আৰু 9, সেয়ে পৰৱৰ্তী ব্যৱধান 12 আৰু 21 যোগ 12 য়ে 33 দিয়ে। 35, 34 "
      "আৰু 36 ক্ৰমে চৈধ্য, তেৰ বা পোন্ধৰৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও তিনিৰ বৃদ্ধি ৰখা "
      "নাই। "
      "পৰীক্ষা: '3, 6, 12, 21, 33।'"),
 12: ("The gaps are 6, 8 and 10, so the next gap is 12 and 29 plus 12 gives 41. The options 39, 40 and 42 "
      "come from a gap of ten, eleven or thirteen, so none follows the even growth. "
      "Check: '5, 11, 19, 29, 41.'",
      "ব্যৱধান ক্ৰমে 6, 8 আৰু 10, সেয়ে পৰৱৰ্তী ব্যৱধান 12 আৰু 29 যোগ 12 য়ে 41 দিয়ে। 39, 40 "
      "আৰু 42 ক্ৰমে দহ, এঘাৰ বা তেৰৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও যুগ্ম বৃদ্ধি নমানি। "
      "পৰীক্ষা: '5, 11, 19, 29, 41।'"),
 13: ("The gaps are 1, 3 and 5, so the next gap is 7 and 13 plus 7 gives 20. The options 18, 19 and 21 "
      "come from a gap of five, six or eight, so none keeps the odd growth. "
      "Check: '4, 5, 8, 13, 20.'",
      "ব্যৱধান ক্ৰমে 1, 3 আৰু 5, সেয়ে পৰৱৰ্তী ব্যৱধান 7 আৰু 13 যোগ 7 য়ে 20 দিয়ে। 18, 19 আৰু "
      "21 ক্ৰমে পাঁচ, ছয় বা আঠৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও অযুগ্ম বৃদ্ধি ৰখা নাই। "
      "পৰীক্ষা: '4, 5, 8, 13, 20।'"),
 14: ("The gaps are 7, 10 and 13, so the next gap is 16 and 36 plus 16 gives 52. The options 50, 51 and 53 "
      "come from a gap of fourteen, fifteen or seventeen, so none continues the growth of three. "
      "Check: '6, 13, 23, 36, 52.'",
      "ব্যৱধান ক্ৰমে 7, 10 আৰু 13, সেয়ে পৰৱৰ্তী ব্যৱধান 16 আৰু 36 যোগ 16 য়ে 52 দিয়ে। 50, 51 "
      "আৰু 53 ক্ৰমে চৈধ্য, পোন্ধৰ বা সোতৰৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও তিনিৰ বৃদ্ধি আগবঢ়াই "
      "নিদিয়ে। "
      "পৰীক্ষা: '6, 13, 23, 36, 52।'"),
 15: ("The gaps are 7, 10 and 13, so the next gap is 16 and 38 plus 16 gives 54. The options 52, 55 and 53 "
      "come from a gap of fourteen, seventeen or fifteen, so none keeps the growth of three. "
      "Check: '8, 15, 25, 38, 54.'",
      "ব্যৱধান ক্ৰমে 7, 10 আৰু 13, সেয়ে পৰৱৰ্তী ব্যৱধান 16 আৰু 38 যোগ 16 য়ে 54 দিয়ে। 52, 55 "
      "আৰু 53 ক্ৰমে চৈধ্য, সোতৰ বা পোন্ধৰৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও তিনিৰ বৃদ্ধি ৰখা "
      "নাই। "
      "পৰীক্ষা: '8, 15, 25, 38, 54।'"),
 16: ("The gaps are 5, 7 and 9, so the next gap is 11 and 22 plus 11 gives 33. The options 31, 32 and 34 "
      "come from a gap of nine, ten or twelve, so none keeps the odd growth. "
      "Check: '1, 6, 13, 22, 33.'",
      "ব্যৱধান ক্ৰমে 5, 7 আৰু 9, সেয়ে পৰৱৰ্তী ব্যৱধান 11 আৰু 22 যোগ 11 য়ে 33 দিয়ে। 31, 32 "
      "আৰু 34 ক্ৰমে ন, দহ বা বাৰৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও অযুগ্ম বৃদ্ধি ৰখা নাই। "
      "পৰীক্ষা: '1, 6, 13, 22, 33।'"),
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
