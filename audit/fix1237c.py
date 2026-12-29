#!/usr/bin/env python3
"""Batch 1237 part C, RRB NTPC number series: rows 33-48 (primes, Fibonacci, factorials and mixed runs)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/number-series/question-001.json'

EXPL = {
 33: ("The terms are the primes in order, because 2, 3, 5 and 7 divide only by themselves and one, so the "
      "next prime is 11. The options 9, 13 and 10 are composite or skip a prime, so none follows the "
      "prime run. Check: '2, 3, 5, 7, 11.'",
      "পদবোৰ ক্ৰমে মৌলিক সংখ্যা, কাৰণ 2, 3, 5 আৰু 7 ক কেৱল নিজে আৰু একে হৰণ কৰে, সেয়ে "
      "পৰৱৰ্তী মৌলিক সংখ্যা 11। 9, 13 আৰু 10 যৌগিক বা এটা মৌলিক এৰি দিয়ে, সেয়ে এটাও "
      "মৌলিক শৃংখলা নমানি। "
      "পৰীক্ষা: '2, 3, 5, 7, 11।'"),
 34: ("These are the primes from 11 onwards, because 11, 13, 17 and 19 divide only by themselves and "
      "one, so the next prime is 23. The options 21, 25 and 22 are composite, so none continues the "
      "prime run. Check: '11, 13, 17, 19, 23.'",
      "এইবোৰ 11 ৰপৰা আৰম্ভ হোৱা মৌলিক সংখ্যা, কাৰণ 11, 13, 17 আৰু 19 ক কেৱল নিজে আৰু একে "
      "হৰণ কৰে, সেয়ে পৰৱৰ্তী মৌলিক সংখ্যা 23। 21, 25 আৰু 22 যৌগিক, সেয়ে এটাও মৌলিক "
      "শৃংখলা আগবঢ়াই নিদিয়ে। "
      "পৰীক্ষা: '11, 13, 17, 19, 23।'"),
 35: ("Each term is the sum of the two before it, because 1 plus 1 is 2, 1 plus 2 is 3 and 2 plus 3 is "
      "5, so 3 plus 5 gives 8. The options 7, 6 and 9 come from another step, so none follows the sum "
      "rule. Check: '1, 1, 2, 3, 5, 8.'",
      "প্ৰতিটো পদ তাৰ আগৰ দুটাৰ যোগফল, কাৰণ 1 যোগ 1 সমান 2, 1 যোগ 2 সমান 3 আৰু 2 যোগ 3 "
      "সমান 5, সেয়ে 3 যোগ 5 য়ে 8 দিয়ে। 7, 6 আৰু 9 আন খোজৰপৰা আহে, সেয়ে এটাও যোগৰ নিয়ম "
      "নমানি। "
      "পৰীক্ষা: '1, 1, 2, 3, 5, 8।'"),
 36: ("Every term is the sum of the two before it, because 2 plus 3 is 5, 3 plus 5 is 8 and 5 plus 8 is "
      "13, so 8 plus 13 gives 21. The options 20, 19 and 22 come from another step, so none follows the "
      "sum rule. Check: '2, 3, 5, 8, 13, 21.'",
      "প্ৰতিটো পদ তাৰ আগৰ দুটাৰ যোগফল, কাৰণ 2 যোগ 3 সমান 5, 3 যোগ 5 সমান 8 আৰু 5 যোগ 8 "
      "সমান 13, সেয়ে 8 যোগ 13 য়ে 21 দিয়ে। 20, 19 আৰু 22 আন খোজৰপৰা আহে, সেয়ে এটাও "
      "যোগৰ নিয়ম নমানি। "
      "পৰীক্ষা: '2, 3, 5, 8, 13, 21।'"),
 37: ("The multipliers grow by one each time, because 1 times 2 is 2, 2 times 3 is 6 and 6 times 4 is 24, "
      "so 24 times 5 gives 120. The options 100, 110 and 144 come from a flat multiplier or a square, so "
      "none follows the growing multiplier. Check: '1, 2, 6, 24, 120.'",
      "পূৰক প্ৰতিবাৰে এটাৰে বাঢ়ে, কাৰণ 1 গুণ 2 সমান 2, 2 গুণ 3 সমান 6 আৰু 6 গুণ 4 সমান "
      "24, সেয়ে 24 গুণ 5 য়ে 120 দিয়ে। 100, 110 আৰু 144 সমান পূৰক বা বৰ্গৰপৰা আহে, সেয়ে "
      "এটাও বাঢ়ি যোৱা পূৰক নমানি। "
      "পৰীক্ষা: '1, 2, 6, 24, 120।'"),
 38: ("Each term is a cube minus the number itself, because 0, 6, 24 and 60 are 1, 8, 27 and 64 minus 1, "
      "2, 3 and 4, so the next is 125 minus 5, which is 120. The options 110, 130 and 100 come from a gap "
      "of forty or fifty, so none follows the rule. Check: '0, 6, 24, 60, 120.'",
      "প্ৰতিটো পদ ঘন বিয়োগ সংখ্যাটো নিজেই, কাৰণ 0, 6, 24 আৰু 60 ক্ৰমে 1, 8, 27 আৰু 64 ৰপৰা "
      "1, 2, 3 আৰু 4 বিয়োগ কৰি পোৱা যায়, সেয়ে পৰৱৰ্তীটো 125 বিয়োগ 5, অৰ্থাৎ 120। 110, "
      "130 আৰু 100 চল্লিশ বা পঞ্চাশৰ ব্যৱধানৰপৰা আহে, সেয়ে এটাও নিয়ম নমানি। "
      "পৰীক্ষা: '0, 6, 24, 60, 120।'"),
 39: ("Each term is one less than a square, because 3, 8, 15 and 24 are 4, 9, 16 and 25 minus 1, so the "
      "next is 36 minus 1, which is 35. The options 36, 33 and 34 come from the square itself or a gap of "
      "nine, so none keeps the minus one. Check: '3, 8, 15, 24, 35.'",
      "প্ৰতিটো পদ বৰ্গতকৈ এক কম, কাৰণ 3, 8, 15 আৰু 24 ক্ৰমে 4, 9, 16 আৰু 25 বিয়োগ 1, সেয়ে "
      "পৰৱৰ্তীটো 36 বিয়োগ 1, অৰ্থাৎ 35। 36, 33 আৰু 34 ক্ৰমে বৰ্গটোৱে বা নৰ ব্যৱধানৰপৰা "
      "আহে, সেয়ে এটাও বিয়োগ এক ৰখা নাই। "
      "পৰীক্ষা: '3, 8, 15, 24, 35।'"),
 40: ("Two runs are woven together: 1, 2, 3 climb one at a time while 10, 20 continue by ten, so the "
      "sixth term takes the next step of the second run, which is 30. The options 40, 13 and 23 break one "
      "of the two runs, so none fits the weave. Check: '1, 10, 2, 20, 3, 30.'",
      "দুটা শৃংখলা বোৱা হৈছে: 1, 2, 3 এটা এটাকৈ বাঢ়ে আনহাতে 10, 20 দহকৈ বাঢ়ে, সেয়ে ষষ্ঠ "
      "পদে দ্বিতীয় শৃংখলাৰ পৰৱৰ্তী খোজ লয়, অৰ্থাৎ 30। 40, 13 আৰু 23 য়ে দুটা শৃংখলাৰ এটা "
      "ভাঙে, সেয়ে এটাও বোৱাত নাখায়। "
      "পৰীক্ষা: '1, 10, 2, 20, 3, 30।'"),
 41: ("The series alternates a step of three with a step of minus one, because 2 to 5 is 3, 5 to 4 is "
      "one back, 4 to 7 is 3 and 7 to 6 is one back, so the next step of three gives 9. The options 8, 10 "
      "and 11 break the alternation. Check: '2, 5, 4, 7, 6, 9.'",
      "শৃংখলাই তিনিৰ খোজ আৰু বিয়োগ একৰ খোজৰ মাজত সালসলনি কৰে, কাৰণ 2 ৰপৰা 5 লৈ 3, 5 ৰপৰা "
      "4 লৈ এটা পিছলৈ, 4 ৰপৰা 7 লৈ 3 আৰু 7 ৰপৰা 6 লৈ এটা পিছলৈ, সেয়ে পৰৱৰ্তী তিনিটা "
      "খোজে 9 দিয়ে। 8, 10 আৰু 11 য়ে সালসলনি ভাঙে। "
      "পৰীক্ষা: '2, 5, 4, 7, 6, 9।'"),
 42: ("The series multiplies by four and then halves, because 5 times 4 is 20, 20 halved is 10 and 10 "
      "times 4 is 40, so 40 halved is 20 and 20 times 4 gives 80. The options 60, 70 and 100 break the "
      "alternation. Check: '5, 20, 10, 40, 20, 80.'",
      "শৃংখলাই চাৰিৰে পূৰণ কৰি তাৰপিছত আধা কৰে, কাৰণ 5 গুণ 4 সমান 20, 20 ৰ আধা 10 আৰু 10 "
      "গুণ 4 সমান 40, সেয়ে 40 ৰ আধা 20 আৰু 20 গুণ 4 য়ে 80 দিয়ে। 60, 70 আৰু 100 য়ে "
      "সালসলনি ভাঙে। "
      "পৰীক্ষা: '5, 20, 10, 40, 20, 80।'"),
 43: ("Two runs alternate: 100, 90, 80 fall by ten while 1, 2 climb by one, so the sixth term is the "
      "next of the counting run, which is 3. The options 70, 60 and 4 belong to the falling run or skip a "
      "step. Check: '100, 1, 90, 2, 80, 3.'",
      "দুটা শৃংখলাৰ সালসলনি: 100, 90, 80 দহকৈ নামে আনহাতে 1, 2 এটাকৈ বাঢ়ে, সেয়ে ষষ্ঠ পদ "
      "গণনা শৃংখলাৰ পৰৱৰ্তীটো, অৰ্থাৎ 3। 70, 60 আৰু 4 পতনশীল শৃংখলাৰ বা এটা খোজ এৰি দিয়াৰ। "
      "পৰীক্ষা: '100, 1, 90, 2, 80, 3।'"),
 44: ("The series doubles and then drops three, because 6 doubled is 12, 12 minus 3 is 9 and 9 doubled "
      "is 18, so 18 minus 3 is 15 and 15 doubled gives 30. The options 27, 24 and 21 break the "
      "alternation. Check: '6, 12, 9, 18, 15, 30.'",
      "শৃংখলাই দুগুণ কৰি তাৰপিছত তিনি নামে, কাৰণ 6 ৰ দুগুণ 12, 12 বিয়োগ 3 সমান 9 আৰু 9 ৰ "
      "দুগুণ 18, সেয়ে 18 বিয়োগ 3 সমান 15 আৰু 15 ৰ দুগুণে 30 দিয়ে। 27, 24 আৰু 21 য়ে "
      "সালসলনি ভাঙে। "
      "পৰীক্ষা: '6, 12, 9, 18, 15, 30।'"),
 45: ("The series triples and then drops one, because 1 tripled is 3, 3 minus 1 is 2 and 2 tripled is 6, "
      "so 6 minus 1 is 5 and 5 tripled gives 15. The options 10, 12 and 7 break the alternation. "
      "Check: '1, 3, 2, 6, 5, 15.'",
      "শৃংখলাই তিনি গুণ কৰি তাৰপিছত এক নামে, কাৰণ 1 ৰ তিনি গুণ 3, 3 বিয়োগ 1 সমান 2 আৰু 2 ৰ "
      "তিনি গুণ 6, সেয়ে 6 বিয়োগ 1 সমান 5 আৰু 5 ৰ তিনি গুণে 15 দিয়ে। 10, 12 আৰু 7 য়ে "
      "সালসলনি ভাঙে। "
      "পৰীক্ষা: '1, 3, 2, 6, 5, 15।'"),
 46: ("The series adds five and then takes away three, because 4 to 9 is 5, 9 to 6 is three back, 6 to "
      "11 is 5 and 11 to 8 is three back, so the next step of five gives 13. The options 12, 14 and 10 "
      "break the alternation. Check: '4, 9, 6, 11, 8, 13.'",
      "শৃংখলাই পাঁচ যোগ কৰি তাৰপিছত তিনি নামে, কাৰণ 4 ৰপৰা 9 লৈ 5, 9 ৰপৰা 6 লৈ তিনি "
      "পিছলৈ, 6 ৰপৰা 11 লৈ 5 আৰু 11 ৰপৰা 8 লৈ তিনি পিছলৈ, সেয়ে পৰৱৰ্তী পাঁচৰ খোজে 13 "
      "দিয়ে। 12, 14 আৰু 10 য়ে সালসলনি ভাঙে। "
      "পৰীক্ষা: '4, 9, 6, 11, 8, 13।'"),
 47: ("The series doubles and then adds two, because 3 doubled is 6, 6 plus 2 is 8 and 8 doubled is 16, "
      "so 16 plus 2 is 18 and 18 doubled gives 36. The options 20, 34 and 38 break the alternation. "
      "Check: '3, 6, 8, 16, 18, 36.'",
      "শৃংখলাই দুগুণ কৰি তাৰপিছত দুই যোগ কৰে, কাৰণ 3 ৰ দুগুণ 6, 6 যোগ 2 সমান 8 আৰু 8 ৰ "
      "দুগুণ 16, সেয়ে 16 যোগ 2 সমান 18 আৰু 18 ৰ দুগুণে 36 দিয়ে। 20, 34 আৰু 38 য়ে "
      "সালসলনি ভাঙে। "
      "পৰীক্ষা: '3, 6, 8, 16, 18, 36।'"),
 48: ("The series doubles at every step, because 3 doubled is 6, 6 doubled is 12 and 12 doubled is 24, "
      "so the next term should be 48 and then 96, which makes 50 the wrong member. The options 24, 96 and "
      "12 are all correct doubles, so none of them is the misfit. Check: '3, 6, 12, 24, 48, 96.'",
      "শৃংখলা প্ৰতিটো খোজত দুগুণ হয়, কাৰণ 3 ৰ দুগুণ 6, 6 ৰ দুগুণ 12 আৰু 12 ৰ দুগুণ 24, "
      "সেয়ে পৰৱৰ্তী পদ 48 আৰু তাৰপিছত 96 হ'ব লাগে, যাৰ বাবে 50 ভুল পদ। 24, 96 আৰু 12 "
      "শুদ্ধ দুগুণ, সেয়ে এটাও ভুল পদ নহয়। "
      "পৰীক্ষা: '3, 6, 12, 24, 48, 96।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 65
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part C rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
