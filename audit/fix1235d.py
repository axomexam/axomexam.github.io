#!/usr/bin/env python3
"""Batch 1235 part D, RRB NTPC odd one out: rows 48-64."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/classification-odd-one-out/question-001.json'

EXPL = {
 48: ("Every letter except one skips a letter, because A to C, C to E and E to G each leave one out, so G "
      "should be followed by I and not by H. That makes H the letter that breaks the skip. "
      "Check: 'H is the odd one out.'",
      "এটাৰ বাহিৰে প্ৰতিটো আখৰে এটা আখৰ এৰি যায়, কাৰণ A ৰপৰা C, C ৰপৰা E আৰু E ৰপৰা G "
      "লৈ প্ৰতিবাৰে এটা এৰি যায়, সেয়ে G ৰ পিছত I হ'ব লাগে, H নহয়। সেয়ে H এৰি যোৱাৰ নিয়ম "
      "ভাঙে। "
      "পৰীক্ষা: 'H পৃথক আখৰ।'"),
 49: ("Four values are multiples of five, because 5, 10, 15 and 20 divide exactly by 5, while 23 leaves a "
      "remainder of 3. That makes 23 the number that breaks the table of five. "
      "Check: '23 is the odd one out.'",
      "চাৰিটা মান পাঁচৰ গুণিতক, কাৰণ 5, 10, 15 আৰু 20 ক 5 য়ে নিখুঁতভাৱে হৰণ কৰে, আনহাতে "
      "23 ক হৰণ কৰিলে 3 বাকী থাকে। সেয়ে 23 পাঁচৰ পটল ভাঙে। "
      "পৰীক্ষা: '23 পৃথক সংখ্যা।'"),
 50: ("Four values are perfect squares, because 1, 4, 9 and 16 are the squares of 1, 2, 3 and 4, while 20 "
      "lies between 16 and 25. That makes 20 the entry that is not a perfect square. "
      "Check: '20 is the odd one out.'",
      "চাৰিটা মান পূৰ্ণবৰ্গ, কাৰণ 1, 4, 9 আৰু 16 ক্ৰমে 1, 2, 3 আৰু 4 ৰ বৰ্গ, আনহাতে 20, "
      "16 আৰু 25 ৰ মাজত থাকে। সেয়ে 20 পূৰ্ণবৰ্গ নহয়। "
      "পৰীক্ষা: '20 পৃথক সংখ্যা।'"),
 51: ("A kite, a ball and a doll are toys played with, while a book is read. That makes the book the item "
      "that is not a toy. Check: 'Book is the odd one out.'",
      "চিলা, বল আৰু পুতলা খেলাৰ বস্তু, আনহাতে কিতাপ পঢ়া হয়। সেয়ে কিতাপ খেলনা নহয়। "
      "পৰীক্ষা: 'Book পৃথক শব্দ।'"),
 52: ("Grapes, oranges and bananas are fruits, while cabbage is a leafy vegetable. That makes cabbage the "
      "word that is not a fruit. Check: 'Cabbage is the odd one out.'",
      "আঙুৰ, কমলা আৰু কল ফল, আনহাতে বন্ধাকবি পাচলি। সেয়ে বন্ধাকবি ফল নহয়। "
      "পৰীক্ষা: 'Cabbage পৃথক শব্দ।'"),
 53: ("A nurse, a pilot and a driver are jobs, while a hospital is the place where the nurse works. That "
      "makes the hospital the word that names a place rather than a job. "
      "Check: 'Hospital is the odd one out.'",
      "নাৰ্ছ, পাইলট আৰু চালক পেছা, আনহাতে চিকিৎসালয় নাৰ্ছে কাম কৰা ঠাই। সেয়ে চিকিৎসালয় "
      "পেছা নহয়, ঠাই। "
      "পৰীক্ষা: 'Hospital পৃথক শব্দ।'"),
 54: ("Iron, zinc and aluminium are metals that conduct heat and electricity, while plastic is a "
      "non-metal made by industry. That makes plastic the one that is not a metal. "
      "Check: 'Plastic is the odd one out.'",
      "লোহা, জিংক আৰু এলুমিনিয়াম তাপ আৰু বিদ্যুৎ পৰিবাহী ধাতু, আনহাতে প্লাষ্টিক উদ্যোগে বনোৱা "
      "অধাতু। সেয়ে প্লাষ্টিক ধাতু নহয়। "
      "পৰীক্ষা: 'Plastic পৃথক শব্দ।'"),
 55: ("The sun shines by itself and is a star, while Mercury and Venus are planets and the moon is a "
      "satellite. That makes the sun the body that is a star. Check: 'Sun is the odd one out.'",
      "সূৰ্যই নিজে জিলিকে আৰু তৰা, আনহাতে বুধ আৰু শুক্ৰ গ্ৰহ আৰু চন্দ্ৰ উপগ্ৰহ। সেয়ে সূৰ্যই "
      "তৰা। "
      "পৰীক্ষা: 'Sun পৃথক শব্দ।'"),
 56: ("A butterfly, a bee and a mosquito have six legs and three body parts, while a bat has a backbone "
      "and fur. That makes the bat the animal that is not an insect. "
      "Check: 'Bat is the odd one out.'",
      "পখিলা, মৌমাখি আৰু মহৰ ছটা ভৰি আৰু তিনিটা শৰীৰ অংশ, আনহাতে বাদুলিৰ মেৰুদণ্ড আৰু "
      "নোম। সেয়ে বাদুলি পতংগ নহয়। "
      "পৰীক্ষা: 'Bat পৃথক শব্দ।'"),
 57: ("An apple, an orange and a lemon are fruits, while a carrot is a root vegetable. That makes the "
      "carrot the item that is not a fruit. Check: 'Carrot is the odd one out.'",
      "আপেল, কমলা আৰু নেমু ফল, আনহাতে গাজৰ শিপাৰ পাচলি। সেয়ে গাজৰ ফল নহয়। "
      "পৰীক্ষা: 'Carrot পৃথক শব্দ।'"),
 58: ("Four values are prime, because 7, 11, 13 and 17 divide only by themselves and one, while 20 "
      "divides by 2, 4, 5 and 10. That makes 20 the value that is not prime. "
      "Check: '20 is the odd one out.'",
      "চাৰিটা মান মৌলিক, কাৰণ 7, 11, 13 আৰু 17 ক কেৱল নিজে আৰু একে হৰণ কৰে, আনহাতে 20 ক "
      "2, 4, 5 আৰু 10 য়ে হৰণ কৰে। সেয়ে 20 মৌলিক নহয়। "
      "পৰীক্ষা: '20 পৃথক সংখ্যা।'"),
 59: ("An author, a poet and a novelist all write, while a library is the building where their books are "
      "kept. That makes the library the word that is not a writer's role. "
      "Check: 'Library is the odd one out.'",
      "লেখক, কবি আৰু ঔপন্যাসিকসকলে লিখে, আনহাতে পুথিভঁৰাল তেওঁলোকৰ কিতাপ ৰখা ঘৰ। সেয়ে "
      "পুথিভঁৰাল লেখকৰ ভূমিকা নহয়। "
      "পৰীক্ষা: 'Library পৃথক শব্দ।'"),
 60: ("Four values are perfect squares, because 36, 49, 64 and 81 are the squares of 6, 7, 8 and 9, while "
      "90 lies between 81 and 100. That makes 90 the value that is not a perfect square. "
      "Check: '90 is the odd one out.'",
      "চাৰিটা মান পূৰ্ণবৰ্গ, কাৰণ 36, 49, 64 আৰু 81 ক্ৰমে 6, 7, 8 আৰু 9 ৰ বৰ্গ, আনহাতে 90, "
      "81 আৰু 100 ৰ মাজত থাকে। সেয়ে 90 পূৰ্ণবৰ্গ নহয়। "
      "পৰীক্ষা: '90 পৃথক সংখ্যা।'"),
 61: ("January, March and May each have thirty-one days, while June has thirty. That makes June the month "
      "that does not have thirty-one days. Check: 'June is the odd one out.'",
      "জানুৱাৰী, মাৰ্চ আৰু মে' মাহত এত্ৰিশ দিন, আনহাতে জুনত ত্ৰিশ দিন। সেয়ে জুনত এত্ৰিশ "
      "দিন নাই। "
      "পৰীক্ষা: 'June পৃথক শব্দ।'"),
 62: ("A mother, a father and a sister are related by blood, while a friend is joined by choice. That "
      "makes the friend the one that is not a relation by blood. "
      "Check: 'Friend is the odd one out.'",
      "মাক, দেউতাক আৰু ভনী তেজৰ সম্পৰ্ক, আনহাতে বন্ধু পছন্দৰে যোগ হয়। সেয়ে বন্ধু তেজৰ "
      "সম্পৰ্ক নহয়। "
      "পৰীক্ষা: 'Friend পৃথক শব্দ।'"),
 63: ("The ear, the eye and the skin are sense organs, while hair grows from the skin and carries no "
      "sense. That makes hair the one that is not a sense organ. "
      "Check: 'Hair is the odd one out.'",
      "কাণ, চকু আৰু ছাল ইন্দ্ৰিয় অংগ, আনহাতে চুলি ছালৰপৰা বাঢ়ে আৰু কোনো ইন্দ্ৰিয় কঢ়িয়ায় "
      "নাই। সেয়ে চুলি ইন্দ্ৰিয় অংগ নহয়। "
      "পৰীক্ষা: 'Hair পৃথক শব্দ।'"),
 64: ("Copper, iron and gold are metals that conduct and shine, while rubber is an elastic non-metal from "
      "a plant. That makes rubber the one that is not a metal. Check: 'Rubber is the odd one out.'",
      "তাম, লোহা আৰু সোণ পৰিবাহী আৰু চিকমিলীয়া ধাতু, আনহাতে ৰবৰ উদ্ভিদৰপৰা পোৱা স্থিতিস্থাপক "
      "অধাতু। সেয়ে ৰবৰ ধাতু নহয়। "
      "পৰীক্ষা: 'Rubber পৃথক শব্দ।'"),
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
