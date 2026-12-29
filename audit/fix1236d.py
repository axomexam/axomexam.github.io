#!/usr/bin/env python3
"""Batch 1236 part D, RRB NTPC coding decoding: rows 49-64.

Row 62 was rebuilt because it asked the PEN to QFO shift a third time, after rows 34 and 40 had already
used it. The key index is unmoved.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/coding-decoding/question-001.json'

REBUILD = {
 62: dict(
   q_en="If in a code LION is written as MJPO, how is TIGER coded",
   q_as="যদি সংকেতত LION ক MJPO লিখা হয়, TIGER ৰ সংকেত কি",
   opts_en=["UJHFR", "UJGFS", "VJHFS", "UJHFS"],
   opts_as=["UJHFR", "UJGFS", "VJHFS", "UJHFS"],
   correct=3),
}

EXPL = {
 49: ("Each letter moves two places back, because R becomes P, O becomes M, S becomes Q and E becomes C, "
      "so ROSE gives PMQC. PMQD would leave the last letter short and PNQC would move the second letter "
      "by one, so neither fits. Check: 'ROSE is coded as PMQC.'",
      "প্ৰতিটো আখৰ দুটা ঠাই পিছলৈ যায়, কাৰণ R এ P হয়, O এ M হয়, S এ Q হয় আৰু E এ C হয়, "
      "সেয়ে ROSE এ PMQC দিয়ে। PMQD য়ে শেষ আখৰ এটা কম নিব আৰু PNQC য়ে দ্বিতীয় আখৰ এটা "
      "ঠাইহে নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'ROSE ৰ সংকেত PMQC।'"),
 50: ("Reading 7, 15 and 4 as alphabet places gives G, O and D, so the code spells GOD. GAD would need "
      "1 for the second letter and GOT would end at 20, so neither matches the three numbers. "
      "Check: '7-15-4 spells GOD.'",
      "7, 15 আৰু 4 ক বৰ্ণমালাৰ স্থান ৰূপে পঢ়িলে G, O আৰু D পোৱা যায়, সেয়ে সংকেতটো GOD। "
      "GAD ৰ দ্বিতীয় আখৰলৈ 1 লাগিব আৰু GOT 20 ত শেষ হ'ব, সেয়ে এটাও তিনি সংখ্যাৰ লগত "
      "নিমিলে। "
      "পৰীক্ষা: '7-15-4 ৰ অৰ্থ GOD।'"),
 51: ("FRIEND to GSJFOE shows one place forward for every letter, because F becomes G and R becomes S, "
      "so FAMILY gives GBNJMZ. GBNJNZ would move the fifth letter twice and GAMJMZ would leave the "
      "second letter unmoved, so neither fits. Check: 'FAMILY is coded as GBNJMZ.'",
      "FRIEND ৰপৰা GSJFOE য়ে প্ৰতিটো আখৰ এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ F এ G হয় আৰু "
      "R এ S হয়, সেয়ে FAMILY এ GBNJMZ দিয়ে। GBNJNZ য়ে পঞ্চম আখৰ দুবাৰ নিব আৰু GAMJMZ য়ে "
      "দ্বিতীয় আখৰ নসৰায়, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'FAMILY ৰ সংকেত GBNJMZ।'"),
 52: ("Each letter takes the fifth letter after it, because B becomes G, O becomes T and K becomes P, so "
      "BOOK gives GTTP. GTTO would stop the last letter short and GUTP would move O by six places, so "
      "neither fits. Check: 'BOOK is coded as GTTP.'",
      "প্ৰতিটো আখৰে তাৰ পিছৰ পঞ্চম আখৰ লয়, কাৰণ B এ G হয়, O এ T হয় আৰু K এ P হয়, সেয়ে "
      "BOOK এ GTTP দিয়ে। GTTO য়ে শেষ আখৰ এটা কম নিব আৰু GUTP য়ে O ক ছয় ঠাই নিব, সেয়ে "
      "এটাও নাখায়। "
      "পৰীক্ষা: 'BOOK ৰ সংকেত GTTP।'"),
 53: ("WATER to XBUFS shows one place forward, because W becomes X and A becomes B, so RIVER gives "
      "SJWFS. SJWFR would leave the last letter short and SIVFS would keep the third letter, so neither "
      "fits. Check: 'RIVER is coded as SJWFS.'",
      "WATER ৰপৰা XBUFS য়ে এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ W এ X হয় আৰু A এ B হয়, সেয়ে "
      "RIVER এ SJWFS দিয়ে। SJWFR য়ে শেষ আখৰ এটা কম নিব আৰু SIVFS য়ে তৃতীয় আখৰ ৰাখিব, "
      "সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'RIVER ৰ সংকেত SJWFS।'"),
 54: ("Every letter moves one place back, because T becomes S, R becomes Q, A becomes Z, I becomes H and "
      "N becomes M, so TRAIN gives SQZHM. SQZHL would leave the last letter short and SRZHM would keep "
      "the second letter, so neither fits. Check: 'TRAIN is coded as SQZHM.'",
      "প্ৰতিটো আখৰ এটা ঠাই পিছলৈ যায়, কাৰণ T এ S হয়, R এ Q হয়, A এ Z হয়, I এ H হয় আৰু "
      "N এ M হয়, সেয়ে TRAIN এ SQZHM দিয়ে। SQZHL য়ে শেষ আখৰ এটা কম নিব আৰু SRZHM য়ে "
      "দ্বিতীয় আখৰ ৰাখিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'TRAIN ৰ সংকেত SQZHM।'"),
 55: ("F, A and N stand at 6, 1 and 14, so the code is 6-1-14. The options 6-2-14 and 6-1-13 misplace A "
      "or N by one place, so neither follows the numbering. Check: 'FAN is coded as 6-1-14.'",
      "F, A আৰু N ক্ৰমে 6, 1 আৰু 14 ত আছে, সেয়ে সংকেত 6-1-14। 6-2-14 আৰু 6-1-13 য়ে A বা "
      "N ক এটা ঠাই সৰায়, সেয়ে এটাও সংখ্যাকৰণ নমানি। "
      "পৰীক্ষা: 'FAN ৰ সংকেত 6-1-14।'"),
 56: ("SUGAR to TVHBS shows one place forward for each letter, because S becomes T and U becomes V, so "
      "SPICE gives TQJDF. TQJDE would leave the last letter short and TQJCF would stop the fourth "
      "letter, so neither fits. Check: 'SPICE is coded as TQJDF.'",
      "SUGAR ৰপৰা TVHBS য়ে প্ৰতিটো আখৰ এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ S এ T হয় আৰু "
      "U এ V হয়, সেয়ে SPICE এ TQJDF দিয়ে। TQJDE য়ে শেষ আখৰ এটা কম নিব আৰু TQJCF য়ে "
      "চতুৰ্থ আখৰ ৰখাই দিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'SPICE ৰ সংকেত TQJDF।'"),
 57: ("The word is first written backward, so MONEY becomes YENOM, and then each letter moves one place "
      "forward, which gives ZFOPN. ZFPNO would stop before the second step and YFOPN would leave the "
      "first letter back, so neither fits. Check: 'MONEY is coded as ZFOPN.'",
      "প্ৰথমে শব্দটো ওলোটাকৈ লিখা হয়, সেয়ে MONEY এ YENOM হয়, তাৰপিছত প্ৰতিটো আখৰ এটা ঠাই "
      "আগবাঢ়ে, যাৰ ফলত ZFOPN পোৱা যায়। ZFPNO য়ে দ্বিতীয় খোজৰ আগতে ৰ'ব আৰু YFOPN য়ে "
      "প্ৰথম আখৰ পিছলৈ এৰি দিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'MONEY ৰ সংকেত ZFOPN।'"),
 58: ("The code replaces each letter with its mirror, so L becomes O, O becomes L, V becomes E and E "
      "becomes V, which gives OLEV. OLEW would leave the last letter unmirrored and PLEV would keep L, "
      "so neither follows the rule. Check: 'LOVE is coded as OLEV.'",
      "সংকেতে প্ৰতিটো আখৰক তাৰ প্ৰতিবিম্বৰেৰে সলনি কৰা হয়, সেয়ে L এ O হয়, O এ L হয়, V এ E "
      "হয় আৰু E এ V হয়, যাৰ ফলত OLEV পোৱা যায়। OLEW য়ে শেষ আখৰৰ প্ৰতিবিম্ব নকৰিব আৰু "
      "PLEV য়ে L ৰাখিব, সেয়ে এটাও নিয়ম নমানি। "
      "পৰীক্ষা: 'LOVE ৰ সংকেত OLEV।'"),
 59: ("NUMBER to OVNCFS shows one place forward, because N becomes O and U becomes V, so PLACE gives "
      "QMBDF. QMBDE would leave the last letter short and PMBDF would keep the first letter, so neither "
      "fits. Check: 'PLACE is coded as QMBDF.'",
      "NUMBER ৰপৰা OVNCFS য়ে এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ N এ O হয় আৰু U এ V হয়, সেয়ে "
      "PLACE এ QMBDF দিয়ে। QMBDE য়ে শেষ আখৰ এটা কম নিব আৰু PMBDF য়ে প্ৰথম আখৰ ৰাখিব, "
      "সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'PLACE ৰ সংকেত QMBDF।'"),
 60: ("C is 3, A is 1 and B is 2, so the three positions add up to 6. Seven would come from counting A "
      "as 2 and five or eight from misreading C or B, so none is the sum of the three positions. "
      "Check: 'The code numbers of CAB add up to 6.'",
      "C 3, A 1 আৰু B 2, সেয়ে তিনি স্থানৰ যোগফল 6। সাত আহিব A ক 2 ধৰিলে, আৰু পাঁচ বা আঠ "
      "আহিব C বা B ভুল পঢ়িলে, সেয়ে এটাও তিনি স্থানৰ যোগফল নহয়। "
      "পৰীক্ষা: 'CAB ৰ সংকেত সংখ্যাৰ যোগফল 6।'"),
 61: ("A shift of four places forward turns R into V, A into E, I into M and N into R, so RAIN gives "
      "VEMR. VEMQ would leave the last letter short and WEMR would move the first letter five places, so "
      "neither fits. Check: 'RAIN is coded as VEMR.'",
      "চাৰি ঠাই আগলৈ সৰকনত R এ V হয়, A এ E হয়, I এ M হয় আৰু N এ R হয়, সেয়ে RAIN এ VEMR "
      "দিয়ে। VEMQ য়ে শেষ আখৰ এটা কম নিব আৰু WEMR য়ে প্ৰথম আখৰ পাঁচ ঠাই নিব, সেয়ে "
      "এটাও নাখায়। "
      "পৰীক্ষা: 'RAIN ৰ সংকেত VEMR।'"),
 62: ("LION to MJPO shows one place forward, because L becomes M and I becomes J, so TIGER gives UJHFS. "
      "UJHFR would leave the last letter short and VJHFS would move the first letter two places, so "
      "neither fits. Check: 'TIGER is coded as UJHFS.'",
      "LION ৰপৰা MJPO য়ে এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ L এ M হয় আৰু I এ J হয়, সেয়ে "
      "TIGER এ UJHFS দিয়ে। UJHFR য়ে শেষ আখৰ এটা কম নিব আৰু VJHFS য়ে প্ৰথম আখৰ দুটা "
      "ঠাই নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'TIGER ৰ সংকেত UJHFS।'"),
 63: ("Reading the numbers as alphabet places gives 20 as T, 1 as A, 2 as B, 12 as L and 5 as E, so the "
      "word is TABLE. TABLF would end at 6 and TABLR would end at 18, so neither matches the last "
      "number. Check: '20-1-2-12-5 spells TABLE.'",
      "সংখ্যাবোৰ স্থান ৰূপে পঢ়িলে 20 হৈছে T, 1 হৈছে A, 2 হৈছে B, 12 হৈছে L আৰু 5 হৈছে E, "
      "সেয়ে শব্দটো TABLE। TABLF 6 ত শেষ হ'ব আৰু TABLR 18 ত শেষ হ'ব, সেয়ে এটাও শেষ "
      "সংখ্যাৰ লগত নিমিলে। "
      "পৰীক্ষা: '20-1-2-12-5 ৰ অৰ্থ TABLE।'"),
 64: ("Each letter moves two places back, because L becomes J, E becomes C, M becomes K, O becomes M and "
      "N becomes L, so LEMON gives JCKML. JCKNL would leave the fourth letter short and KCKML would keep "
      "the first letter, so neither fits. Check: 'LEMON is coded as JCKML.'",
      "প্ৰতিটো আখৰ দুটা ঠাই পিছলৈ যায়, কাৰণ L এ J হয়, E এ C হয়, M এ K হয়, O এ M হয় আৰু "
      "N এ L হয়, সেয়ে LEMON এ JCKML দিয়ে। JCKNL য়ে চতুৰ্থ আখৰ এটা কম নিব আৰু KCKML য়ে "
      "প্ৰথম আখৰ ৰাখিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'LEMON ৰ সংকেত JCKML।'"),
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
    print(f'part D rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
