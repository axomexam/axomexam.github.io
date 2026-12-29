#!/usr/bin/env python3
"""Batch 1237 part D, RRB NTPC number series: rows 49-64 (wrong terms and missing terms)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/number-series/question-001.json'

EXPL = {
 49: ("The gaps should be 3, 5, 7, 9 and 11, because 2 to 5 is 3 and 5 to 10 is 5, so the run should read "
      "17, 26 and 37, which makes 27 the incorrect term. The options 37, 10 and 17 all fit the odd gaps, "
      "so none of them is wrong. Check: '2, 5, 10, 17, 26, 37.'",
      "ব্যৱধান 3, 5, 7, 9 আৰু 11 হ'ব লাগে, কাৰণ 2 ৰপৰা 5 লৈ 3 আৰু 5 ৰপৰা 10 লৈ 5, সেয়ে "
      "শৃংখলা 17, 26 আৰু 37 হ'ব লাগে, যাৰ বাবে 27 ভুল পদ। 37, 10 আৰু 17 অযুগ্ম ব্যৱধানত "
      "খাপ খায়, সেয়ে এটাও ভুল নহয়। "
      "পৰীক্ষা: '2, 5, 10, 17, 26, 37।'"),
 50: ("The terms are the squares of the counting numbers, because 1, 4, 9 and 16 are the squares of 1, "
      "2, 3 and 4, so the next should be 25 and then 36, which makes 24 the misfit. The options 36, 16 "
      "and 9 are all true squares, so none of them is wrong. Check: '1, 4, 9, 16, 25, 36.'",
      "পদবোৰ গণনা সংখ্যাৰ বৰ্গ, কাৰণ 1, 4, 9 আৰু 16 ক্ৰমে 1, 2, 3 আৰু 4 ৰ বৰ্গ, সেয়ে "
      "পৰৱৰ্তীটো 25 আৰু তাৰপিছত 36 হ'ব লাগে, যাৰ বাবে 24 ভুল পদ। 36, 16 আৰু 9 প্ৰকৃত "
      "বৰ্গ, সেয়ে এটাও ভুল নহয়। "
      "পৰীক্ষা: '1, 4, 9, 16, 25, 36।'"),
 51: ("The series doubles at every step, because 5 doubled is 10, 10 doubled is 20 and 20 doubled is "
      "40, so the next should be 80 and then 160, which makes 75 the wrong member. The options 160, 40 "
      "and 20 are true doubles, so none of them is the misfit. Check: '5, 10, 20, 40, 80, 160.'",
      "শৃংখলা প্ৰতিটো খোজত দুগুণ হয়, কাৰণ 5 ৰ দুগুণ 10, 10 ৰ দুগুণ 20 আৰু 20 ৰ দুগুণ 40, "
      "সেয়ে পৰৱৰ্তীটো 80 আৰু তাৰপিছত 160 হ'ব লাগে, যাৰ বাবে 75 ভুল পদ। 160, 40 আৰু 20 "
      "শুদ্ধ দুগুণ, সেয়ে এটাও ভুল পদ নহয়। "
      "পৰীক্ষা: '5, 10, 20, 40, 80, 160।'"),
 52: ("All the terms are prime except the last, because 11, 13, 17, 19 and 23 divide only by themselves "
      "and one, while 26 divides by 2 and 13. The next prime after 23 is 29, so 26 is the incorrect "
      "term. Check: '11, 13, 17, 19, 23, 29.'",
      "শেষটোৰ বাহিৰে সকলো পদ মৌলিক, কাৰণ 11, 13, 17, 19 আৰু 23 ক কেৱল নিজে আৰু একে হৰণ "
      "কৰে, আনহাতে 26 ক 2 আৰু 13 য়ে হৰণ কৰে। 23 ৰ পিছৰ মৌলিক সংখ্যা 29, সেয়ে 26 ভুল "
      "পদ। "
      "পৰীক্ষা: '11, 13, 17, 19, 23, 29।'"),
 53: ("The series doubles each time, because 4 doubled is 8, 8 doubled is 16 and 16 doubled is 32, so "
      "the next should be 64 and then 128, which makes 60 the odd term. The options 128, 32 and 16 are "
      "true doubles, so none of them is the misfit. Check: '4, 8, 16, 32, 64, 128.'",
      "শৃংখলা প্ৰতিবাৰে দুগুণ হয়, কাৰণ 4 ৰ দুগুণ 8, 8 ৰ দুগুণ 16 আৰু 16 ৰ দুগুণ 32, সেয়ে "
      "পৰৱৰ্তীটো 64 আৰু তাৰপিছত 128 হ'ব লাগে, যাৰ বাবে 60 পৃথক পদ। 128, 32 আৰু 16 "
      "শুদ্ধ দুগুণ, সেয়ে এটাও ভুল পদ নহয়। "
      "পৰীক্ষা: '4, 8, 16, 32, 64, 128।'"),
 54: ("The terms double at every step, because 7 doubled is 14, 14 doubled is 28 and 28 doubled is 56, "
      "so the next should be 112 and then 224, which makes 110 the value that does not fit. The options "
      "224, 56 and 28 are true doubles, so none of them is wrong. "
      "Check: '7, 14, 28, 56, 112, 224.'",
      "পদবোৰ প্ৰতিটো খোজত দুগুণ হয়, কাৰণ 7 ৰ দুগুণ 14, 14 ৰ দুগুণ 28 আৰু 28 ৰ দুগুণ 56, "
      "সেয়ে পৰৱৰ্তীটো 112 আৰু তাৰপিছত 224 হ'ব লাগে, যাৰ বাবে 110 নিমিলে। 224, 56 আৰু 28 "
      "শুদ্ধ দুগুণ, সেয়ে এটাও ভুল নহয়। "
      "পৰীক্ষা: '7, 14, 28, 56, 112, 224।'"),
 55: ("Each term is the product of two consecutive numbers, because 2, 6, 12, 20 and 30 are 1 times 2 up "
      "to 5 times 6, so the last should be 6 times 7, which is 42 and not 44. The options 30, 20 and 12 "
      "all fit their products, so none is wrong. Check: '2, 6, 12, 20, 30, 42.'",
      "প্ৰতিটো পদ দুটা ক্ৰমিক সংখ্যাৰ পূৰণফল, কাৰণ 2, 6, 12, 20 আৰু 30 ক্ৰমে 1 গুণ 2 ৰপৰা 5 "
      "গুণ 6 লৈ, সেয়ে শেষটো 6 গুণ 7, অৰ্থাৎ 42, 44 নহয়। 30, 20 আৰু 12 নিজৰ পূৰণফলত "
      "খাপ খায়, সেয়ে এটাও ভুল নহয়। "
      "পৰীক্ষা: '2, 6, 12, 20, 30, 42।'"),
 56: ("The terms are the squares of 2, 3, 4, 5 and 6, because 4, 9, 25 and 36 are the squares of 2, 3, "
      "5 and 6, so the missing middle term is the square of 4, which is 16. The options 15, 18 and 20 are "
      "not squares, so none fits the run. Check: '4, 9, 16, 25, 36.'",
      "পদবোৰ 2, 3, 4, 5 আৰু 6 ৰ বৰ্গ, কাৰণ 4, 9, 25 আৰু 36 ক্ৰমে 2, 3, 5 আৰু 6 ৰ বৰ্গ, "
      "সেয়ে মাজৰ নোহোৱা পদ 4 ৰ বৰ্গ, অৰ্থাৎ 16। 15, 18 আৰু 20 বৰ্গ নহয়, সেয়ে এটাও "
      "শৃংখলাত নাখায়। "
      "পৰীক্ষা: '4, 9, 16, 25, 36।'"),
 57: ("Each term is double the one before it, because 3 doubled is 6 and 24 doubled is 48, so the "
      "missing middle term is 6 doubled, which is 12. The options 18, 10 and 14 break the doubling, so "
      "none fits between 6 and 24. Check: '3, 6, 12, 24, 48.'",
      "প্ৰতিটো পদ আগৰটোৰ দুগুণ, কাৰণ 3 ৰ দুগুণ 6 আৰু 24 ৰ দুগুণ 48, সেয়ে মাজৰ নোহোৱা পদ "
      "6 ৰ দুগুণ, অৰ্থাৎ 12। 18, 10 আৰু 14 দুগুণ ভাঙে, সেয়ে এটাও 6 আৰু 24 ৰ মাজত "
      "নাখায়। "
      "পৰীক্ষা: '3, 6, 12, 24, 48।'"),
 58: ("The terms are the squares of 1, 2, 3, 4 and 5, because 1, 4, 16 and 25 are the squares of 1, 2, "
      "4 and 5, so the missing middle term is the square of 3, which is 9. The options 8, 12 and 10 are "
      "not squares, so none fits the run. Check: '1, 4, 9, 16, 25.'",
      "পদবোৰ 1, 2, 3, 4 আৰু 5 ৰ বৰ্গ, কাৰণ 1, 4, 16 আৰু 25 ক্ৰমে 1, 2, 4 আৰু 5 ৰ বৰ্গ, "
      "সেয়ে মাজৰ নোহোৱা পদ 3 ৰ বৰ্গ, অৰ্থাৎ 9। 8, 12 আৰু 10 বৰ্গ নহয়, সেয়ে এটাও "
      "শৃংখলাত নাখায়। "
      "পৰীক্ষা: '1, 4, 9, 16, 25।'"),
 59: ("Every term doubles, because 5 doubled is 10 and 40 doubled is 80, so the missing middle term is "
      "10 doubled, which is 20. The options 25, 30 and 15 break the doubling, so none fits between 10 and "
      "40. Check: '5, 10, 20, 40, 80.'",
      "প্ৰতিটো পদ দুগুণ হয়, কাৰণ 5 ৰ দুগুণ 10 আৰু 40 ৰ দুগুণ 80, সেয়ে মাজৰ নোহোৱা পদ "
      "10 ৰ দুগুণ, অৰ্থাৎ 20। 25, 30 আৰু 15 দুগুণ ভাঙে, সেয়ে এটাও 10 আৰু 40 ৰ মাজত "
      "নাখায়। "
      "পৰীক্ষা: '5, 10, 20, 40, 80।'"),
 60: ("The series rises by three at every step, because 8 to 11 is 3 and 17 to 20 is 3, so the missing "
      "middle term is 11 plus 3, which is 14. The options 13, 15 and 16 break the step of three, so none "
      "fits between 11 and 17. Check: '8, 11, 14, 17, 20.'",
      "শৃংখলা প্ৰতিটো খোজত তিনিকৈ বাঢ়ে, কাৰণ 8 ৰপৰা 11 লৈ 3 আৰু 17 ৰপৰা 20 লৈ 3, সেয়ে "
      "মাজৰ নোহোৱা পদ 11 যোগ 3, অৰ্থাৎ 14। 13, 15 আৰু 16 তিনিৰ খোজ ভাঙে, সেয়ে এটাও 11 "
      "আৰু 17 ৰ মাজত নাখায়। "
      "পৰীক্ষা: '8, 11, 14, 17, 20।'"),
 61: ("Each term is seven more than the last, because 6 to 13 is 7 and 27 to 34 is 7, so the missing "
      "middle term is 13 plus 7, which is 20. The options 21, 19 and 22 break the step of seven, so none "
      "fits between 13 and 27. Check: '6, 13, 20, 27, 34.'",
      "প্ৰতিটো পদ আগৰটোৰপৰা সাত বেছি, কাৰণ 6 ৰপৰা 13 লৈ 7 আৰু 27 ৰপৰা 34 লৈ 7, সেয়ে মাজৰ "
      "নোহোৱা পদ 13 যোগ 7, অৰ্থাৎ 20। 21, 19 আৰু 22 সাতৰ খোজ ভাঙে, সেয়ে এটাও 13 আৰু 27 ৰ "
      "মাজত নাখায়। "
      "পৰীক্ষা: '6, 13, 20, 27, 34।'"),
 62: ("Each term is double the one before plus one, because 1 doubled plus 1 is 3, 3 doubled plus 1 is 7 "
      "and 7 doubled plus 1 is 15, so 15 doubled plus 1 gives 31. The options 30, 32 and 29 break the "
      "rule, so none follows. Check: '1, 3, 7, 15, 31.'",
      "প্ৰতিটো পদ আগৰটোৰ দুগুণ যোগ এক, কাৰণ 1 ৰ দুগুণ যোগ 1 সমান 3, 3 ৰ দুগুণ যোগ 1 সমান 7 "
      "আৰু 7 ৰ দুগুণ যোগ 1 সমান 15, সেয়ে 15 ৰ দুগুণ যোগ 1 য়ে 31 দিয়ে। 30, 32 আৰু 29 "
      "নিয়ম ভাঙে, সেয়ে এটাও নমানি। "
      "পৰীক্ষা: '1, 3, 7, 15, 31।'"),
 63: ("Each gap is double the one before, because 2 to 3 is 1, 3 to 5 is 2, 5 to 9 is 4 and 9 to 17 is "
      "8, so the next gap is 16 and 17 plus 16 gives 33. The options 31, 34 and 35 come from a gap of "
      "fourteen or seventeen, so none fits. Check: '2, 3, 5, 9, 17, 33.'",
      "প্ৰতিটো ব্যৱধান আগৰটোৰ দুগুণ, কাৰণ 2 ৰপৰা 3 লৈ 1, 3 ৰপৰা 5 লৈ 2, 5 ৰপৰা 9 লৈ 4 "
      "আৰু 9 ৰপৰা 17 লৈ 8, সেয়ে পৰৱৰ্তী ব্যৱধান 16 আৰু 17 যোগ 16 য়ে 33 দিয়ে। 31, 34 "
      "আৰু 35 চৈধ্য বা সোতৰৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: '2, 3, 5, 9, 17, 33।'"),
 64: ("Each term is three times the one before plus one, because 1 times 3 plus 1 is 4, 4 times 3 plus 1 "
      "is 13 and 13 times 3 plus 1 is 40, so 40 times 3 plus 1 gives 121. The options 120, 122 and 123 "
      "break the rule, so none follows. Check: '1, 4, 13, 40, 121.'",
      "প্ৰতিটো পদ আগৰটোৰ তিনি গুণ যোগ এক, কাৰণ 1 গুণ 3 যোগ 1 সমান 4, 4 গুণ 3 যোগ 1 সমান 13 "
      "আৰু 13 গুণ 3 যোগ 1 সমান 40, সেয়ে 40 গুণ 3 যোগ 1 য়ে 121 দিয়ে। 120, 122 আৰু 123 "
      "নিয়ম ভাঙে, সেয়ে এটাও নমানি। "
      "পৰীক্ষা: '1, 4, 13, 40, 121।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 65
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part D rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
