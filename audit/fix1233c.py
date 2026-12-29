#!/usr/bin/env python3
"""Batch 1233 part C, RRB NTPC alphabet series: rows 33-48 (number letter terms and alphabet position
questions)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/alphabet-series/question-001.json'

EXPL = {
 33: ("The number rises by five while the letter rises by two: 5A, 10C, 15E, 20G, so the next term is "
      "25I. 25H would stop the letter one short, 24I would stop the number one short, and 30I would "
      "jump the number by ten. Check: '5A, 10C, 15E, 20G, 25I.'",
      "সংখ্যা পাঁচেৰে বাঢ়ে আনহাতে আখৰ দুটাৰে বাঢ়ে: 5A, 10C, 15E, 20G, সেয়ে পৰৱৰ্তী পদ 25I। "
      "25H য়ে আখৰ এটা কম ৰাখিব, 24I য়ে সংখ্যা এটা কম ৰাখিব, আৰু 30I য়ে সংখ্যা দহেৰে "
      "জাঁপ দিব। "
      "পৰীক্ষা: '5A, 10C, 15E, 20G, 25I.'"),
 34: ("The letter moves one place forward each time while the number is the square of its position: A "
      "with 1, B with 4, C with 9, D with 16, so the fifth term is E25. E24 would stop the square one "
      "short and D25 or F25 would move the letter wrongly. Check: 'A1, B4, C9, D16, E25.'",
      "আখৰ প্ৰতিবাৰে এটা ঠাই আগবাঢ়ে আনহাতে সংখ্যা তাৰ স্থানৰ বৰ্গ: A ৰ লগত 1, B ৰ লগত 4, "
      "C ৰ লগত 9, D ৰ লগত 16, সেয়ে পঞ্চম পদ E25। E24 য়ে বৰ্গ এটা কম ৰাখিব আৰু D25 বা "
      "F25 য়ে আখৰ ভুলকৈ নিব। "
      "পৰীক্ষা: 'A1, B4, C9, D16, E25.'"),
 35: ("The number rises by two while the letter falls by two: 1Z, 3X, 5V, 7T, so the next term is 9R. "
      "9S would stop the letter one short, 8R would stop the number one short, and 11R would jump the "
      "number by four. Check: '1Z, 3X, 5V, 7T, 9R.'",
      "সংখ্যা দুটাৰে বাঢ়ে আনহাতে আখৰ দুটাৰে নামে: 1Z, 3X, 5V, 7T, সেয়ে পৰৱৰ্তী পদ 9R। "
      "9S য়ে আখৰ এটা কম ৰাখিব, 8R য়ে সংখ্যা এটা কম ৰাখিব, আৰু 11R য়ে সংখ্যা চাৰিৰে "
      "জাঁপ দিব। "
      "পৰীক্ষা: '1Z, 3X, 5V, 7T, 9R.'"),
 36: ("The number rises by two and the letter by three, so the term between 6I and 10O is 8L. 8K would "
      "keep the number but lose the letter step, 7L or 9L would leave the number one out, so none of "
      "them fits the gap. Check: '2C, 4F, 6I, 8L, 10O.'",
      "সংখ্যা দুটাৰে আৰু আখৰ তিনিৰে বাঢ়ে, সেয়ে 6I আৰু 10O ৰ মাজৰ পদ 8L। 8K য়ে সংখ্যা "
      "ৰাখি আখৰৰ খোজ হেৰুৱাব, 7L বা 9L য়ে সংখ্যা এটা এৰি যাব, সেয়ে এটাও খালী ঠাইত নাখায়। "
      "পৰীক্ষা: '2C, 4F, 6I, 8L, 10O.'"),
 37: ("C is the third letter, so five places to its right means counting three plus five, which is the "
      "eighth letter of the alphabet, H. G would be only four places along and I would be six, so both "
      "choices miscount the steps. Check: 'Fifth to the right of C is H.'",
      "C তৃতীয় আখৰ, সেয়ে ইয়াৰ পৰা পাঁচ ঠাই সোঁফালে যোৱা মানে তিনি যোগ পাঁচ, যি বৰ্ণমালাৰ "
      "অষ্টম আখৰ H। G মাত্ৰ চাৰি ঠাই আৰু I ছয় ঠাই হ'ব, সেয়ে দুয়োটা বাছনিয়ে খোজ ভুল "
      "গণে। "
      "পৰীক্ষা: 'C ৰ পৰা পাঁচ ঠাই সোঁফালে H।'"),
 38: ("Counting from A as the first letter, the seventh place is filled by G, because A B C D E F take "
      "the first six places. H is the eighth letter and F the sixth, so both are one place away from "
      "the asked position. Check: 'The seventh letter from the left is G.'",
      "A ক প্ৰথম আখৰ ধৰি গণিলে সপ্তম স্থান G য়ে লয়, কাৰণ A B C D E F এ প্ৰথম ছয় ঠাই লয়। "
      "H অষ্টম আখৰ আৰু F ষষ্ঠ, সেয়ে দুয়োটাই সোধা স্থানৰপৰা এটা ঠাই আঁতৰত। "
      "পৰীক্ষা: 'বাওঁফালৰপৰা সপ্তম আখৰ G।'"),
 39: ("D is the fourth letter and N the fourteenth, so the halfway value is nine, which is the letter I. "
      "H would be eight and J ten, so both sit one place away from the true middle of D and N. "
      "Check: 'The letter midway between D and N is I.'",
      "D চতুৰ্থ আখৰ আৰু N চতুৰ্দশ, সেয়ে মাজৰ মান ন, যি আখৰ I। H আঠ আৰু J দহ হ'ব, সেয়ে "
      "দুয়োটাই D আৰু N ৰ প্ৰকৃত মাজৰপৰা এটা ঠাই আঁতৰত। "
      "পৰীক্ষা: 'D আৰু N ৰ মাজৰ আখৰ I।'"),
 40: ("J is the tenth letter, so three places to its left is ten minus three, which is seven, the letter "
      "G. H would be two places left and F would be four, so both miscount the steps to the left. "
      "Check: 'Third to the left of J is G.'",
      "J দশম আখৰ, সেয়ে ইয়াৰ পৰা তিনি ঠাই বাওঁফালে যোৱা মানে দহ বিয়োগ তিনি, যি সাত, অৰ্থাৎ "
      "আখৰ G। H দুটা ঠাই বাওঁফালে আৰু F চাৰি ঠাই হ'ব, সেয়ে দুয়োটাই বাওঁফালৰ খোজ ভুল "
      "গণে। "
      "পৰীক্ষা: 'J ৰ পৰা তিনি ঠাই বাওঁফালে G।'"),
 41: ("Written in reverse the alphabet opens Z, Y, X, W, so the fourth letter from the start of that "
      "reversed run is W. X would be the third and V the fifth, so both choices sit one place away "
      "from the asked position. Check: 'The fourth letter of the reversed alphabet is W.'",
      "ওলোটাকৈ লিখিলে বৰ্ণমালা Z, Y, X, W ৰে আৰম্ভ হয়, সেয়ে সেই ওলোটা শৃংখলাৰ আৰম্ভণিৰপৰা "
      "চতুৰ্থ আখৰ W। X তৃতীয় আৰু V পঞ্চম হ'ব, সেয়ে দুয়োটা বাছনি সোধা স্থানৰপৰা এটা "
      "ঠাই আঁতৰত। "
      "পৰীক্ষা: 'ওলোটা বৰ্ণমালাৰ চতুৰ্থ আখৰ W।'"),
 42: ("The letters strictly between F and L are G, H, I, J and K, which comes to five letters. Six "
      "would count L as well and four would drop K, so both choices are one out from the true count. "
      "Check: 'Five letters lie between F and L.'",
      "F আৰু L ৰ মাজত থকা আখৰবোৰ G, H, I, J আৰু K, সেয়ে মুঠ পাঁচটা আখৰ। ছয়ে L ক ধৰি "
      "ল'ব আৰু চাৰিয়ে K এৰি দিব, সেয়ে দুয়োটা বাছনি প্ৰকৃত গণনাৰপৰা এটা আঁতৰত। "
      "পৰীক্ষা: 'F আৰু L ৰ মাজত পাঁচটা আখৰ।'"),
 43: ("A is the first letter and M the thirteenth, so the value equidistant from both is seven, which is "
      "G. H would be eight and F six, so neither stands the same distance from A as from M. "
      "Check: 'The letter as far from A as from M is G.'",
      "A প্ৰথম আখৰ আৰু M ত্ৰয়োদশ, সেয়ে দুয়োৰপৰা সমান দূৰত থকা মান সাত, অৰ্থাৎ G। H আঠ "
      "আৰু F ছয় হ'ব, সেয়ে এটাও A ৰপৰা M ৰ সমান দূৰত নাথাকে। "
      "পৰীক্ষা: 'A ৰপৰা M ৰ সমান দূৰত থকা আখৰ G।'"),
 44: ("Counting back from Z as the first letter, the fourteenth place is M, because Z to N fills "
      "thirteen places. N is the thirteenth from the right and L the fifteenth, so both are one place "
      "away. Check: 'The fourteenth letter from the right is M.'",
      "Z ক প্ৰথম ধৰি পিছলৈ গণিলে চতুৰ্দশ স্থান M য়ে লয়, কাৰণ Z ৰপৰা N লৈ তেৰটা ঠাই "
      "পূৰ হয়। N সোঁফালৰপৰা ত্ৰয়োদশ আৰু L পঞ্চদশ, সেয়ে দুয়োটাই এটা ঠাই আঁতৰত। "
      "পৰীক্ষা: 'সোঁফালৰপৰা চতুৰ্দশ আখৰ M।'"),
 45: ("The alphabet holds twenty-six letters, and taking away the two end letters A and Z leaves "
      "twenty-four in between. Twenty-five would leave one end letter in the count and twenty-three "
      "would drop a middle letter. Check: 'Twenty-four letters lie between A and Z.'",
      "বৰ্ণমালাত ছাব্বিশটা আখৰ, আৰু দুই মূৰৰ A আৰু Z বাদ দিলে মাজত চৌবিশটা থাকে। পঁচিশে "
      "এটা মূৰৰ আখৰ গণনাত ৰাখিব আৰু তেইশে এটা মাজৰ আখৰ এৰি দিব। "
      "পৰীক্ষা: 'A আৰু Z ৰ মাজত চৌবিশটা আখৰ।'"),
 46: ("C is third and K eleventh, so their midpoint is seven, the letter G, and two places right of G is "
      "I. H would be only one place right of the midpoint and J would be three, so both miss the second "
      "step. Check: 'Second to the right of the midpoint of C and K is I.'",
      "C তৃতীয় আৰু K একাদশ, সেয়ে সিহঁতৰ মধ্যস্থান সাত, অৰ্থাৎ G, আৰু G ৰ দুটা ঠাই সোঁফালে "
      "I। H মধ্যস্থানৰ মাত্ৰ এটা ঠাই সোঁফালে আৰু J তিনি ঠাই, সেয়ে দুয়োটাই দ্বিতীয় খোজ "
      "হেৰুৱায়। "
      "পৰীক্ষা: 'C আৰু K ৰ মধ্যস্থানৰ দুটা ঠাই সোঁফালে I।'"),
 47: ("Each letter of CAT moves one place forward: C becomes D, A becomes B and T becomes U, which "
      "gives DBU. DBS would keep the last letter and EBU would move the first letter two places, so "
      "both break the single step. Check: 'CAT shifted one place forward is DBU.'",
      "CAT ৰ প্ৰতিটো আখৰ এটা ঠাই আগবাঢ়ে: C এ D হয়, A এ B হয় আৰু T এ U হয়, যাৰ ফলত DBU "
      "পোৱা যায়। DBS য়ে শেষ আখৰ ৰাখিব আৰু EBU য়ে প্ৰথম আখৰ দুটা ঠাই নিব, সেয়ে দুয়োটাই "
      "এটা খোজ ভাঙে। "
      "পৰীক্ষা: 'CAT এটা ঠাই আগবঢ়ালে DBU।'"),
 48: ("Each letter of DOG moves two places back: D becomes B, O becomes M and G becomes E, which gives "
      "BME. BNE would move the middle letter only one place and CME would move the first letter "
      "forward, so both are wrong. Check: 'DOG shifted two places back is BME.'",
      "DOG ৰ প্ৰতিটো আখৰ দুটা ঠাই পিছলৈ যায়: D এ B হয়, O এ M হয় আৰু G এ E হয়, যাৰ ফলত "
      "BME পোৱা যায়। BNE য়ে মাজৰ আখৰ মাত্ৰ এটা ঠাই নিব আৰু CME য়ে প্ৰথম আখৰ আগলৈ নিব, "
      "সেয়ে দুয়োটাই ভুল। "
      "পৰীক্ষা: 'DOG দুটা ঠাই পিছলৈ নিলে BME।'"),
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
