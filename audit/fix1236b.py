#!/usr/bin/env python3
"""Batch 1236 part B, RRB NTPC coding decoding: rows 17-32 (further shifts, reversals and number codes)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/coding-decoding/question-001.json'

EXPL = {
 17: ("Every letter moves five places forward, because R becomes W, A becomes F, I becomes N and N "
      "becomes S, so RAIN gives WFNS. WFNR would stop the last letter short and VGNS would move R by "
      "only four places, so neither fits. Check: 'RAIN is coded as WFNS.'",
      "প্ৰতিটো আখৰ পাঁচ ঠাই আগবাঢ়ে, কাৰণ R এ W হয়, A এ F হয়, I এ N হয় আৰু N এ S হয়, "
      "সেয়ে RAIN এ WFNS দিয়ে। WFNR য়ে শেষ আখৰ এটা কম নিব আৰু VGNS য়ে R ক মাত্ৰ চাৰি "
      "ঠাই নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'RAIN ৰ সংকেত WFNS।'"),
 18: ("Each letter is replaced by the one three places after it, because G becomes J, O becomes R, L "
      "becomes O and D becomes G, so GOLD gives JROG. JRPG would leave the third letter short and JSOG "
      "would move O by four places, so neither fits. Check: 'GOLD is coded as JROG.'",
      "প্ৰতিটো আখৰক তাৰ তিনি ঠাই পিছৰ আখৰেৰে সলনি কৰা হয়, কাৰণ G এ J হয়, O এ R হয়, L এ O "
      "হয় আৰু D এ G হয়, সেয়ে GOLD এ JROG দিয়ে। JRPG য়ে তৃতীয় আখৰ এটা কম নিব আৰু JSOG "
      "য়ে O ক চাৰি ঠাই নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'GOLD ৰ সংকেত JROG।'"),
 19: ("The rule writes the word from the last letter to the first, so SMART gives TRAMS. SRAMS would "
      "keep the first letter and TARMS would swap the last two, so neither is the true reverse. "
      "Check: 'SMART is coded as TRAMS.'",
      "নিয়মে শব্দটো শেষ আখৰৰপৰা প্ৰথমলৈ লিখে, সেয়ে SMART এ TRAMS দিয়ে। SRAMS য়ে প্ৰথম "
      "আখৰ ৰাখিব আৰু TARMS য়ে শেষৰ দুটা সলনি কৰিব, সেয়ে এটাও প্ৰকৃত ওলোটা নহয়। "
      "পৰীক্ষা: 'SMART ৰ সংকেত TRAMS।'"),
 20: ("Reading the word backward turns TIGER into REGIT. REGTI would swap the last two letters and "
      "REGIB would change the final letter, so neither is the reverse of the word. "
      "Check: 'TIGER is coded as REGIT.'",
      "শব্দটো ওলোটাই পঢ়িলে TIGER এ REGIT হয়। REGTI য়ে শেষৰ দুটা আখৰ সলনি কৰিব আৰু REGIB "
      "য়ে শেষ আখৰ সলাব, সেয়ে এটাও শব্দটোৰ ওলোটা নহয়। "
      "পৰীক্ষা: 'TIGER ৰ সংকেত REGIT।'"),
 21: ("The code swaps the first and the last letter and leaves the middle alone, so COLD becomes DOLC. "
      "CLOD would swap only the middle two and DLOC would move three letters, so neither follows the "
      "stated swap. Check: 'COLD is coded as DOLC.'",
      "সংকেতে প্ৰথম আৰু শেষ আখৰ সলনি হয় আৰু মাজৰটো অটুট থাকে, সেয়ে COLD এ DOLC হয়। CLOD য়ে "
      "মাজৰ দুটাহে সলনি কৰিব আৰু DLOC য়ে তিনি আখৰ লৰাব, সেয়ে এটাও কোৱা সলনিটো নমানি। "
      "পৰীক্ষা: 'COLD ৰ সংকেত DOLC।'"),
 22: ("Writing the word from the last letter to the first gives TNALP. TNAPL would swap the middle "
      "letters and SNALP would change the first letter, so neither is the true backward writing. "
      "Check: 'PLANT is coded as TNALP.'",
      "শব্দটো শেষ আখৰৰপৰা প্ৰথমলৈ লিখিলে TNALP পোৱা যায়। TNAPL য়ে মাজৰ আখৰ দুটা সলনি কৰিব "
      "আৰু SNALP য়ে প্ৰথম আখৰ সলাব, সেয়ে এটাও প্ৰকৃত ওলোটা লিখন নহয়। "
      "পৰীক্ষা: 'PLANT ৰ সংকেত TNALP।'"),
 23: ("The code writes the word in reverse, so DRIB reads back as BIRD. BRID would swap the middle two "
      "and BIRB would repeat the second letter at the end, so neither is the reverse of DRIB. "
      "Check: 'DRIB decodes to BIRD.'",
      "সংকেতে শব্দটো ওলোটাকৈ লিখা হয়, সেয়ে DRIB ওলোটাই পঢ়িলে BIRD হয়। BRID য়ে মাজৰ দুটা "
      "সলনি কৰিব আৰু BIRB য়ে দ্বিতীয় আখৰ শেষত পুনৰ দিব, সেয়ে এটাও DRIB ৰ ওলোটা নহয়। "
      "পৰীক্ষা: 'DRIB ৰ অৰ্থ BIRD।'"),
 24: ("Only the two middle letters change place, so ROSE becomes RSOE. RSEO would swap the last two and "
      "RSED would change the final letter, so neither keeps the stated swap. "
      "Check: 'ROSE is coded as RSOE.'",
      "কেৱল মাজৰ দুটা আখৰে ঠাই সলনি কৰে, সেয়ে ROSE এ RSOE হয়। RSEO য়ে শেষৰ দুটা সলনি কৰিব "
      "আৰু RSED য়ে শেষ আখৰ সলাব, সেয়ে এটাও কোৱা সলনিটো ৰখা নাই। "
      "পৰীক্ষা: 'ROSE ৰ সংকেত RSOE।'"),
 25: ("Reading each number as an alphabet place gives 5 as E, 4 as D, 21 as U, 3 as C, 1 as A, 20 as T "
      "and 5 as E, so the word is EDUCATE. EDUCATO would end at 15 and EDUCITE would use 9 for the "
      "fourth letter, so neither matches the numbers. Check: '5-4-21-3-1-20-5 spells EDUCATE.'",
      "প্ৰতিটো সংখ্যাক বৰ্ণমালাৰ স্থান ৰূপে পঢ়িলে 5 হৈছে E, 4 হৈছে D, 21 হৈছে U, 3 হৈছে C, "
      "1 হৈছে A, 20 হৈছে T আৰু 5 হৈছে E, সেয়ে শব্দটো EDUCATE। EDUCATO 15 ত শেষ হ'ব আৰু "
      "EDUCITE য়ে চতুৰ্থ আখৰলৈ 9 ল'ব, সেয়ে এটাও সংখ্যাৰ লগত নিমিলে। "
      "পৰীক্ষা: '5-4-21-3-1-20-5 ৰ অৰ্থ EDUCATE।'"),
 26: ("With A as 1, C is 3, A is 1 and B is 2, so CAB gives 3-1-2. The options 3-2-1 and 2-1-3 put B "
      "or C in the wrong place, so neither follows the numbering. Check: 'CAB is coded as 3-1-2.'",
      "A ক 1 ধৰিলে C 3, A 1 আৰু B 2, সেয়ে CAB এ 3-1-2 দিয়ে। 3-2-1 আৰু 2-1-3 য়ে B বা "
      "C ক ভুল ঠাইত ৰাখে, সেয়ে এটাও সংখ্যাকৰণ নমানি। "
      "পৰীক্ষা: 'CAB ৰ সংকেত 3-1-2।'"),
 27: ("Here A is 2, so each letter takes its place plus one: D is 5, O is 16 and G is 8, which gives "
      "5-16-8. The options 5-15-8 and 5-16-7 use the plain positions, so neither follows the plus one "
      "code. Check: 'DOG is coded as 5-16-8.'",
      "ইয়াত A 2, সেয়ে প্ৰতিটো আখৰে তাৰ স্থান যোগ এক লয়: D 5, O 16 আৰু G 8, যাৰ ফলত "
      "5-16-8 পোৱা যায়। 5-15-8 আৰু 5-16-7 য়ে সাধাৰণ স্থান লয়, সেয়ে এটাও যোগ একৰ সংকেত "
      "নমানি। "
      "পৰীক্ষা: 'DOG ৰ সংকেত 5-16-8।'"),
 28: ("The letters of BAD stand at 2, 1 and 4, and adding them gives 7. Six would come from counting A "
      "as 0 and five or eight from misreading B or D, so none of them is the sum of the three "
      "positions. Check: 'The code numbers of BAD add up to 7.'",
      "BAD ৰ আখৰবোৰ 2, 1 আৰু 4 ত আছে, আৰু সেইবোৰ যোগ কৰিলে 7 পোৱা যায়। ছয় আহিব A ক 0 "
      "ধৰিলে, আৰু পাঁচ বা আঠ আহিব B বা D ভুল পঢ়িলে, সেয়ে এটাও তিনি স্থানৰ যোগফল নহয়। "
      "পৰীক্ষা: 'BAD ৰ সংকেত সংখ্যাৰ যোগফল 7।'"),
 29: ("C is 3, A is 1 and T is 20, so the three positions add up to 24. Twenty-three would come from "
      "counting A as 0 and twenty-five or twenty-six from misreading C or T, so none is the true total. "
      "Check: 'The position total for CAT is 24.'",
      "C 3, A 1 আৰু T 20, সেয়ে তিনি স্থানৰ যোগফল 24। তেইশ আহিব A ক 0 ধৰিলে, আৰু পঁচিশ বা "
      "ছাব্বিশ আহিব C বা T ভুল পঢ়িলে, সেয়ে এটাও প্ৰকৃত যোগফল নহয়। "
      "পৰীক্ষা: 'CAT ৰ স্থান যোগফল 24।'"),
 30: ("Reading the numbers as positions gives 8 as H, 5 as E, 12 as L, 12 as L and 15 as O, so the word "
      "is HELLO. HELLQ would end at 17 and HILLO would use 9 for the second letter, so neither matches "
      "the code. Check: '8-5-12-12-15 spells HELLO.'",
      "সংখ্যাবোৰ স্থান ৰূপে পঢ়িলে 8 হৈছে H, 5 হৈছে E, 12 হৈছে L, 12 হৈছে L আৰু 15 হৈছে O, "
      "সেয়ে শব্দটো HELLO। HELLQ 17 ত শেষ হ'ব আৰু HILLO য়ে দ্বিতীয় আখৰলৈ 9 ল'ব, সেয়ে "
      "এটাও সংকেতত নিমিলে। "
      "পৰীক্ষা: '8-5-12-12-15 ৰ অৰ্থ HELLO।'"),
 31: ("Numbering from 0 makes A 0, B 1 and C 2, so CAB gives 2-0-1. The options 3-1-2 and 2-1-0 use the "
      "numbering from 1 or put B in the wrong place, so neither follows the code. "
      "Check: 'CAB is coded as 2-0-1.'",
      "0 ৰপৰা সংখ্যাকৰণ কৰিলে A 0, B 1 আৰু C 2 হয়, সেয়ে CAB এ 2-0-1 দিয়ে। 3-1-2 আৰু "
      "2-1-0 য়ে 1 ৰপৰা সংখ্যাকৰণ লয় বা B ক ভুল ঠাইত ৰাখে, সেয়ে এটাও সংকেত নমানি। "
      "পৰীক্ষা: 'CAB ৰ সংকেত 2-0-1।'"),
 32: ("The positions of B, E and D are 2, 5 and 4, and multiplying them gives 40. Thirty would come "
      "from adding the three and forty-five from misreading E as 9, so neither is the product of the "
      "positions. Check: 'The product of the code numbers of BED is 40.'",
      "B, E আৰু D ৰ স্থান 2, 5 আৰু 4, আৰু সেইবোৰ পূৰণ কৰিলে 40 পোৱা যায়। ত্ৰিশ আহিব তিনিও "
      "যোগ কৰিলে আৰু পঁয়তাল্লিশ আহিব E ক 9 পঢ়িলে, সেয়ে এটাও স্থানৰ পূৰণফল নহয়। "
      "পৰীক্ষা: 'BED ৰ সংকেত সংখ্যাৰ পূৰণফল 40।'"),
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
