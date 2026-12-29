#!/usr/bin/env python3
"""Batch 1235 part A, RRB NTPC odd one out: rows 0-14.

Row 14 was rebuilt: the old set B, D, F, H, I, K left two outsiders, because I is the ninth letter and
K the eleventh, so both break the even place rule. The new set keeps only I outside. Row 19 is rebuilt in
part B for the same reason.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/classification-odd-one-out/question-001.json'

REBUILD = {
 14: dict(
   q_en="Which letter is the odd one: B, D, F, H, I, L",
   q_as="কোনটো আখৰ পৃথক: B, D, F, H, I, L",
   opts_en=["B", "F", "H", "I"],
   opts_as=["B", "F", "H", "I"],
   correct=3),
}

EXPL = {
 0: ("Four of the numbers are perfect squares, because 4, 9, 16 and 25 are the squares of 2, 3, 4 and 5, "
     "while 30 lies between the squares 25 and 36. That leaves 30 as the outsider. "
     "Check: '30 is the odd one out.'",
     "চাৰিটা সংখ্যা পূৰ্ণবৰ্গ, কাৰণ 4, 9, 16 আৰু 25 ক্ৰমে 2, 3, 4 আৰু 5 ৰ বৰ্গ, আনহাতে 30 "
     "বৰ্গ 25 আৰু 36 ৰ মাজত থাকে। সেয়ে 30 পৃথক। "
     "পৰীক্ষা: '30 পৃথক সংখ্যা।'"),
 1: ("All the numbers are prime except 9, because 2, 3, 5, 7 and 11 have no divisor but themselves and "
     "one, while 9 divides by 3. That makes 9 the misfit. Check: '9 is the odd one out.'",
     "9 ৰ বাহিৰে বাকীবোৰ মৌলিক সংখ্যা, কাৰণ 2, 3, 5, 7 আৰু 11 ক নিজৰ আৰু একৰ বাহিৰে "
     "আন কোনোৱে হৰণ কৰিব নোৱাৰে, আনহাতে 9 ক 3 য়ে হৰণ কৰে। সেয়ে 9 পৃথক। "
     "পৰীক্ষা: '9 পৃথক সংখ্যা।'"),
 2: ("Four values are perfect cubes, because 8, 27, 64 and 125 are the cubes of 2, 3, 4 and 5, while 144 "
     "is the square of 12. That leaves 144 outside the cube family. Check: '144 is the odd one out.'",
     "চাৰিটা মান পূৰ্ণঘন, কাৰণ 8, 27, 64 আৰু 125 ক্ৰমে 2, 3, 4 আৰু 5 ৰ ঘন, আনহাতে 144 "
     "12 ৰ বৰ্গ। সেয়ে 144 ঘনৰ পৰিয়ালৰ বাহিৰত। "
     "পৰীক্ষা: '144 পৃথক সংখ্যা।'"),
 3: ("Four numbers are multiples of three, because 15, 21, 27 and 33 divide exactly by 3, while 32 leaves "
     "a remainder of 2. That makes 32 the number that does not belong. "
     "Check: '32 is the odd one out.'",
     "চাৰিটা সংখ্যা তিনিৰ গুণিতক, কাৰণ 15, 21, 27 আৰু 33 ক 3 য়ে নিখুঁতভাৱে হৰণ কৰে, "
     "আনহাতে 32 ক হৰণ কৰিলে 2 বাকী থাকে। সেয়ে 32 নিমিলে। "
     "পৰীক্ষা: '32 পৃথক সংখ্যা।'"),
 4: ("Four numbers are prime, because 11, 13, 17 and 19 divide only by themselves and one, while 21 "
     "divides by 3 and 7. That leaves 21 as the value that stands apart. "
     "Check: '21 is the odd one out.'",
     "চাৰিটা সংখ্যা মৌলিক, কাৰণ 11, 13, 17 আৰু 19 ক কেৱল নিজে আৰু একে হৰণ কৰে, আনহাতে 21 "
     "ক 3 আৰু 7 য়ে হৰণ কৰে। সেয়ে 21 পৃথক। "
     "পৰীক্ষা: '21 পৃথক সংখ্যা।'"),
 5: ("Five of the values are multiples of six, because 6, 12, 18, 24 and 30 all divide by 6, while 35 "
     "divides by 5 and 7 only. That makes 35 the different value. "
     "Check: '35 is the odd one out.'",
     "পাঁচটা মান ছয়ৰ গুণিতক, কাৰণ 6, 12, 18, 24 আৰু 30 ক 6 য়ে হৰণ কৰে, আনহাতে 35 ক "
     "কেৱল 5 আৰু 7 য়ে হৰণ কৰে। সেয়ে 35 পৃথক। "
     "পৰীক্ষা: '35 পৃথক সংখ্যা।'"),
 6: ("Four numbers are perfect squares, because 121, 144, 169 and 196 are the squares of 11, 12, 13 and "
     "14, while 180 lies between 169 and 196. That leaves 180 as the odd value. "
     "Check: '180 is the odd one out.'",
     "চাৰিটা সংখ্যা পূৰ্ণবৰ্গ, কাৰণ 121, 144, 169 আৰু 196 ক্ৰমে 11, 12, 13 আৰু 14 ৰ বৰ্গ, "
     "আনহাতে 180, 169 আৰু 196 ৰ মাজত থাকে। সেয়ে 180 পৃথক। "
     "পৰীক্ষা: '180 পৃথক সংখ্যা।'"),
 7: ("Four values are prime, because 3, 5, 7 and 11 have no divisor except themselves and one, while 14 "
     "divides by 2 and 7. That makes 14 the one unlike the rest. "
     "Check: '14 is the odd one out.'",
     "চাৰিটা মান মৌলিক, কাৰণ 3, 5, 7 আৰু 11 ক নিজৰ আৰু একৰ বাহিৰে কোনোৱে হৰণ নকৰে, "
     "আনহাতে 14 ক 2 আৰু 7 য়ে হৰণ কৰে। সেয়ে 14 পৃথক। "
     "পৰীক্ষা: '14 পৃথক সংখ্যা।'"),
 8: ("Four values are squares of consecutive numbers, because 25, 36, 49 and 81 are the squares of 5, 6, "
     "7 and 9, while 60 falls between 49 and 64. That makes 60 the misfit. "
     "Check: '60 is the odd one out.'",
     "চাৰিটা মান ক্ৰমিক সংখ্যাৰ বৰ্গ, কাৰণ 25, 36, 49 আৰু 81 ক্ৰমে 5, 6, 7 আৰু 9 ৰ বৰ্গ, "
     "আনহাতে 60, 49 আৰু 64 ৰ মাজত পৰে। সেয়ে 60 পৃথক। "
     "পৰীক্ষা: '60 পৃথক সংখ্যা।'"),
 9: ("Four values are exact hundreds, because 100, 200, 300 and 400 each end in two zeros, while 505 ends "
     "in five. That leaves 505 as the exception. Check: '505 is the odd one out.'",
     "চাৰিটা মান নিখুঁত শত, কাৰণ 100, 200, 300 আৰু 400 ৰ প্ৰতিটোৰ শেষত দুটা শূন্য, আনহাতে "
     "505 ৰ শেষত পাঁচ। সেয়ে 505 ব্যতিক্ৰম। "
     "পৰীক্ষা: '505 পৃথক সংখ্যা।'"),
 10: ("Four numbers are multiples of seven, because 7, 14, 21 and 28 divide exactly by 7, while 33 leaves "
      "a remainder of 5. That makes 33 the value that breaks the pattern. "
      "Check: '33 is the odd one out.'",
      "চাৰিটা সংখ্যা সাতৰ গুণিতক, কাৰণ 7, 14, 21 আৰু 28 ক 7 য়ে নিখুঁতভাৱে হৰণ কৰে, "
      "আনহাতে 33 ক হৰণ কৰিলে 5 বাকী থাকে। সেয়ে 33 আৰ্হি ভাঙে। "
      "পৰীক্ষা: '33 পৃথক সংখ্যা।'"),
 11: ("The series doubles at every step, because 2 becomes 4, 4 becomes 8 and 8 becomes 16, so the next "
      "term should be 32 and not 30. That leaves 30 as the term that does not continue the doubling. "
      "Check: '30 is the odd one out.'",
      "শৃংখলাই প্ৰতিটো খোজত দুগুণ হয়, কাৰণ 2 ৰপৰা 4, 4 ৰপৰা 8 আৰু 8 ৰপৰা 16 হয়, সেয়ে "
      "পৰৱৰ্তী পদ 32 হ'ব লাগে, 30 নহয়। সেয়ে 30 দুগুণৰ শৃংখলা আগবঢ়াই নিদিয়ে। "
      "পৰীক্ষা: '30 পৃথক সংখ্যা।'"),
 12: ("Four numbers are prime, because 13, 17, 19 and 23 divide only by themselves and one, while 27 "
      "divides by 3 and 9. That makes 27 the number that does not fit the group. "
      "Check: '27 is the odd one out.'",
      "চাৰিটা সংখ্যা মৌলিক, কাৰণ 13, 17, 19 আৰু 23 ক কেৱল নিজে আৰু একে হৰণ কৰে, আনহাতে 27 "
      "ক 3 আৰু 9 য়ে হৰণ কৰে। সেয়ে 27 গোটত নিমিলে। "
      "পৰীক্ষা: '27 পৃথক সংখ্যা।'"),
 13: ("Every pair holds two consecutive letters, because AB, CD, EF, GH, IJ, KL, MN, OP and QR each step "
      "by one, while SU skips T. That leaves SU as the pair that is not consecutive. "
      "Check: 'SU is the odd one out.'",
      "প্ৰতিটো যোৰত দুটা পৰস্পৰ লগা আখৰ, কাৰণ AB, CD, EF, GH, IJ, KL, MN, OP আৰু QR ৰ "
      "প্ৰতিটোৱে এটা খোজ লয়, আনহাতে SU য়ে T এৰি যায়। সেয়ে SU পৰস্পৰ লগা নহয়। "
      "পৰীক্ষা: 'SU পৃথক যোৰ।'"),
 14: ("Every letter except one stands at an even place in the alphabet, because B, D, F, H and L are the "
      "second, fourth, sixth, eighth and twelfth letters, while I is the ninth. That makes I the odd "
      "letter. Check: 'I is the odd one out.'",
      "এটাৰ বাহিৰে প্ৰতিটো আখৰ বৰ্ণমালাৰ যুগ্ম স্থানত, কাৰণ B, D, F, H আৰু L ক্ৰমে দ্বিতীয়, "
      "চতুৰ্থ, ষষ্ঠ, অষ্টম আৰু দ্বাদশ আখৰ, আনহাতে I নৱম। সেয়ে I পৃথক। "
      "পৰীক্ষা: 'I পৃথক আখৰ।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 65
    for row, spec in REBUILD.items():
        assert qs[row]['correct'] == spec['correct']
        qs[row]['q'] = {'en': spec['q_en'], 'as': spec['q_as']}
        qs[row]['options'] = [{'en': e, 'as': a} for e, a in zip(spec['opts_en'], spec['opts_as'])]
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part A rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
