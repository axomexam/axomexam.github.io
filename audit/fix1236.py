#!/usr/bin/env python3
"""Batch 1236 part A, RRB NTPC coding decoding: rows 0-16 (alphabet position codes and shifts)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/coding-decoding/question-001.json'

EXPL = {
 0: ("Each letter is replaced by its place in the alphabet, because C is 3, A is 1 and T is 20, so D, O "
     "and G give 4, 15 and 7. The options 3-15-7 and 4-14-7 misread D as 3 or O as 14, so neither "
     "follows the position code. Check: 'DOG is coded as 4-15-7.'",
     "প্ৰতিটো আখৰক বৰ্ণমালাৰ স্থানেৰে সলনি কৰা হয়, কাৰণ C 3, A 1 আৰু T 20, সেয়ে D, O আৰু "
     "G য়ে 4, 15 আৰু 7 দিয়ে। 3-15-7 আৰু 4-14-7 য়ে D ক 3 বা O ক 14 বুলি ভুল পঢ়ে, সেয়ে "
     "এটাও স্থান সংকেত নমানি। "
     "পৰীক্ষা: 'DOG ৰ সংকেত 4-15-7।'"),
 1: ("Each letter carries its alphabet position, because F is 6, A is 1, C is 3 and E is 5, so B, E, A "
     "and D give 2, 5, 1 and 4. The options 2-4-1-4 and 3-5-1-4 misplace E as 4 or B as 3, so neither "
     "matches the code. Check: 'BEAD is coded as 2-5-1-4.'",
     "প্ৰতিটো আখৰে বৰ্ণমালাৰ স্থান বহন কৰে, কাৰণ F 6, A 1, C 3 আৰু E 5, সেয়ে B, E, A আৰু "
     "D য়ে 2, 5, 1 আৰু 4 দিয়ে। 2-4-1-4 আৰু 3-5-1-4 য়ে E ক 4 বা B ক 3 ভুলকৈ ধৰে, সেয়ে "
     "এটাও সংকেতত নিমিলে। "
     "পৰীক্ষা: 'BEAD ৰ সংকেত 2-5-1-4।'"),
 2: ("Reading each number as its alphabet place, 3 is C, 1 is A and 20 is T, so the code spells CAT. "
     "BAT would need 2 first, CAP would end at 16 and COT would use 15 for the middle letter, so none of "
     "them matches the three numbers. Check: '3-1-20 decodes to CAT.'",
     "প্ৰতিটো সংখ্যাক বৰ্ণমালাৰ স্থান ৰূপে পঢ়িলে 3 হৈছে C, 1 হৈছে A আৰু 20 হৈছে T, সেয়ে "
     "সংকেতটো CAT। BAT ৰ বাবে আৰম্ভণিত 2 লাগিব, CAP 16 ত শেষ হ'ব আৰু COT য়ে মাজৰ আখৰলৈ "
     "15 ল'ব, সেয়ে এটাও তিনি সংখ্যাৰ লগত নিমিলে। "
     "পৰীক্ষা: '3-1-20 ৰ অৰ্থ CAT।'"),
 3: ("Every letter is written as its alphabet position, because D is 4 and O is 15, so D, O, O and R "
     "give 4, 15, 15 and 18. The options 4-14-15-18 and 4-15-16-18 shift O or R by one place, so neither "
     "is the correct code. Check: 'DOOR is coded as 4-15-15-18.'",
     "প্ৰতিটো আখৰ বৰ্ণমালাৰ স্থান ৰূপে লিখা হয়, কাৰণ D 4 আৰু O 15, সেয়ে D, O, O আৰু R য়ে "
     "4, 15, 15 আৰু 18 দিয়ে। 4-14-15-18 আৰু 4-15-16-18 য়ে O বা R ক এটা ঠাই সৰায়, সেয়ে "
     "এটাও শুদ্ধ সংকেত নহয়। "
     "পৰীক্ষা: 'DOOR ৰ সংকেত 4-15-15-18।'"),
 4: ("The numbers stand for alphabet places, because 8 is H, 1 is A, 14 is N and 4 is D, so the code "
     "reads HAND. HANG would end at 7, LAND would begin at 12 and HARD would use 18 for the third "
     "letter, so none of them fits. Check: '8-1-14-4 decodes to HAND.'",
     "সংখ্যাবোৰে বৰ্ণমালাৰ স্থান বুজায়, কাৰণ 8 হৈছে H, 1 হৈছে A, 14 হৈছে N আৰু 4 হৈছে D, "
     "সেয়ে সংকেতটো HAND। HANG 7 ত শেষ হ'ব, LAND 12 ৰে আৰম্ভ হ'ব আৰু HARD য়ে তৃতীয় "
     "আখৰলৈ 18 ল'ব, সেয়ে এটাও নাখায়। "
     "পৰীক্ষা: '8-1-14-4 ৰ অৰ্থ HAND।'"),
 5: ("Each letter becomes its position number, because Z is 26, E is 5, B is 2, R is 18 and A is 1, so "
     "the code is 26-5-2-18-1. The options 26-5-2-17-1 and 25-5-2-18-1 shift R or Z by one place, so "
     "neither is right. Check: 'ZEBRA is coded as 26-5-2-18-1.'",
     "প্ৰতিটো আখৰ তাৰ স্থান সংখ্যা হয়, কাৰণ Z 26, E 5, B 2, R 18 আৰু A 1, সেয়ে সংকেত "
     "26-5-2-18-1। 26-5-2-17-1 আৰু 25-5-2-18-1 য়ে R বা Z ক এটা ঠাই সৰায়, সেয়ে এটাও "
     "শুদ্ধ নহয়। "
     "পৰীক্ষা: 'ZEBRA ৰ সংকেত 26-5-2-18-1।'"),
 6: ("The numbers are alphabet places, because 20 is T, 9 is I, 13 is M and 5 is E, so the code spells "
     "TIME. TIDE would need 4 for the third letter, TIRE would need 18 and TILE would need 12, so none "
     "of them matches 13. Check: '20-9-13-5 decodes to TIME.'",
     "সংখ্যাবোৰ বৰ্ণমালাৰ স্থান, কাৰণ 20 হৈছে T, 9 হৈছে I, 13 হৈছে M আৰু 5 হৈছে E, সেয়ে "
     "সংকেতটো TIME। TIDE ৰ তৃতীয় আখৰলৈ 4 লাগিব, TIRE লৈ 18 আৰু TILE লৈ 12 লাগিব, সেয়ে "
     "এটাও 13 ৰ লগত নিমিলে। "
     "পৰীক্ষা: '20-9-13-5 ৰ অৰ্থ TIME।'"),
 7: ("Each letter is written as its position, because M is 13, O is 15 and N is 14, so S, T, A and R "
     "give 19, 20, 1 and 18. The options 18-20-1-18 and 19-20-2-18 shift S or A by one place, so neither "
     "follows the code. Check: 'STAR is coded as 19-20-1-18.'",
     "প্ৰতিটো আখৰ তাৰ স্থান ৰূপে লিখা হয়, কাৰণ M 13, O 15 আৰু N 14, সেয়ে S, T, A আৰু R য়ে "
     "19, 20, 1 আৰু 18 দিয়ে। 18-20-1-18 আৰু 19-20-2-18 য়ে S বা A ক এটা ঠাই সৰায়, সেয়ে "
     "এটাও সংকেত নমানি। "
     "পৰীক্ষা: 'STAR ৰ সংকেত 19-20-1-18।'"),
 8: ("The position numbers of K, I, N and G are 11, 9, 14 and 7, so the code is 11-9-14-7. The options "
     "11-8-14-7 and 11-9-13-7 misplace I as 8 or N as 13, so neither matches the alphabet. "
     "Check: 'KING is coded as 11-9-14-7.'",
     "K, I, N আৰু G ৰ স্থান সংখ্যা ক্ৰমে 11, 9, 14 আৰু 7, সেয়ে সংকেত 11-9-14-7। "
     "11-8-14-7 আৰু 11-9-13-7 য়ে I ক 8 বা N ক 13 ভুলকৈ ধৰে, সেয়ে এটাও বৰ্ণমালাৰ লগত "
     "নিমিলে। "
     "পৰীক্ষা: 'KING ৰ সংকেত 11-9-14-7।'"),
 9: ("Each letter moves one place forward, because C becomes D, A becomes B and T becomes U, so CAT "
     "gives DBU. DBS would keep the last letter, EBU would move the first letter two places and DBV "
     "would overshoot the last, so none of them fits. Check: 'CAT is coded as DBU.'",
     "প্ৰতিটো আখৰ এটা ঠাই আগবাঢ়ে, কাৰণ C এ D হয়, A এ B হয় আৰু T এ U হয়, সেয়ে CAT এ "
     "DBU দিয়ে। DBS য়ে শেষ আখৰ ৰাখিব, EBU য়ে প্ৰথম আখৰ দুটা ঠাই নিব আৰু DBV য়ে শেষ "
     "আখৰ পাৰ হৈ যাব, সেয়ে এটাও নাখায়। "
     "পৰীক্ষা: 'CAT ৰ সংকেত DBU।'"),
 10: ("The rule moves every letter two places forward, because P becomes R, E becomes G and N becomes P, "
      "so PEN gives RGP. RGQ would stop the last letter short and QGP would move the first letter only "
      "one place, so neither follows the rule. Check: 'PEN is coded as RGP.'",
      "নিয়মে প্ৰতিটো আখৰ দুটা ঠাই আগবঢ়ায়, কাৰণ P এ R হয়, E এ G হয় আৰু N এ P হয়, সেয়ে "
      "PEN এ RGP দিয়ে। RGQ য়ে শেষ আখৰ এটা কম নিব আৰু QGP য়ে প্ৰথম আখৰ মাত্ৰ এটা ঠাই নিব, "
      "সেয়ে এটাও নিয়ম নমানি। "
      "পৰীক্ষা: 'PEN ৰ সংকেত RGP।'"),
 11: ("Each letter moves three places back, because F becomes C, I becomes F, S becomes P and H becomes "
      "E, so FISH gives CFPE. CFPF and CFOE would leave the last or third letter unshifted, so neither "
      "keeps the three place fall. Check: 'FISH is coded as CFPE.'",
      "প্ৰতিটো আখৰ তিনি ঠাই পিছলৈ যায়, কাৰণ F এ C হয়, I এ F হয়, S এ P হয় আৰু H এ E হয়, "
      "সেয়ে FISH এ CFPE দিয়ে। CFPF আৰু CFOE য়ে শেষ বা তৃতীয় আখৰ নসৰোৱাকৈ এৰি দিব, সেয়ে "
      "এটাও তিনি ঠাইৰ পতন ৰখা নাই। "
      "পৰীক্ষা: 'FISH ৰ সংকেত CFPE।'"),
 12: ("The code moves each letter one place forward, because D becomes E and R becomes S, so decoding "
      "runs one place back and GMWF becomes FLVE. FLUF would shift the third letter twice and GLVE would "
      "leave the first letter forward, so neither is the decoded word. Check: 'GMWF decodes to FLVE.'",
      "সংকেতে প্ৰতিটো আখৰ এটা ঠাই আগবঢ়ায়, কাৰণ D এ E হয় আৰু R এ S হয়, সেয়ে ওলোটাই এটা "
      "ঠাই পিছলৈ গ'লে GMWF এ FLVE দিয়ে। FLUF য়ে তৃতীয় আখৰ দুবাৰ সৰায় আৰু GLVE য়ে "
      "প্ৰথম আখৰ আগলৈ এৰি দিব, সেয়ে এটাও শুদ্ধ শব্দ নহয়। "
      "পৰীক্ষা: 'GMWF ৰ অৰ্থ FLVE।'"),
 13: ("Every letter advances two places, because L becomes N, A becomes C, M becomes O and P becomes R, "
      "so LAMP gives NCOR. NCPR would stop the last letter short and MCOR would leave the first letter "
      "unmoved, so neither matches. Check: 'LAMP is coded as NCOR.'",
      "প্ৰতিটো আখৰ দুটা ঠাই আগবাঢ়ে, কাৰণ L এ N হয়, A এ C হয়, M এ O হয় আৰু P এ R হয়, "
      "সেয়ে LAMP এ NCOR দিয়ে। NCPR য়ে শেষ আখৰ এটা কম নিব আৰু MCOR য়ে প্ৰথম আখৰ নসৰুৱাকৈ "
      "এৰি দিব, সেয়ে এটাও নিমিলে। "
      "পৰীক্ষা: 'LAMP ৰ সংকেত NCOR।'"),
 14: ("A shift of four places forward turns H into L, O into S, M into Q and E into I, so HOME gives "
      "LSQI. LSQJ would overshoot the last letter and LRQI would move O by only three places, so neither "
      "keeps the four place shift. Check: 'HOME is coded as LSQI.'",
      "চাৰি ঠাই আগলৈ সৰকনত H এ L হয়, O এ S হয়, M এ Q হয় আৰু E এ I হয়, সেয়ে HOME এ LSQI "
      "দিয়ে। LSQJ য়ে শেষ আখৰ পাৰ হৈ যাব আৰু LRQI য়ে O ক মাত্ৰ তিনি ঠাই নিব, সেয়ে এটাও "
      "চাৰি ঠাইৰ সৰকন ৰখা নাই। "
      "পৰীক্ষা: 'HOME ৰ সংকেত LSQI।'"),
 15: ("ROAD to URDG shows a shift of three places forward, because R becomes U and O becomes R, so MILK "
      "gives PLON. PLOM would stop the last letter short and QLON would move the first letter four "
      "places, so neither fits. Check: 'MILK is coded as PLON.'",
      "ROAD ৰপৰা URDG য়ে তিনি ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ R এ U হয় আৰু O এ R হয়, সেয়ে "
      "MILK এ PLON দিয়ে। PLOM য়ে শেষ আখৰ এটা কম নিব আৰু QLON য়ে প্ৰথম আখৰ চাৰি ঠাই নিব, "
      "সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'MILK ৰ সংকেত PLON।'"),
 16: ("Moving one place back turns A into Z, P into O and E into D, so APPLE gives ZOOKD. ZPPKD would "
      "leave the second letter unshifted and ZOOKE would leave the last letter unmoved, so neither keeps "
      "the backward step. Check: 'APPLE is coded as ZOOKD.'",
      "এটা ঠাই পিছলৈ গ'লে A এ Z হয়, P এ O হয় আৰু E এ D হয়, সেয়ে APPLE এ ZOOKD দিয়ে। "
      "ZPPKD য়ে দ্বিতীয় আখৰ নসৰুৱাকৈ এৰি দিব আৰু ZOOKE য়ে শেষ আখৰ নসৰায়, সেয়ে এটাও "
      "পিছলৈ যোৱা খোজ ৰখা নাই। "
      "পৰীক্ষা: 'APPLE ৰ সংকেত ZOOKD।'"),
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
