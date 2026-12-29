#!/usr/bin/env python3
"""Batch 1236 part C, RRB NTPC coding decoding: rows 33-48.

Rows 40 and 48 were rebuilt because they repeated a fact already used earlier in the file: row 40 was the
decode of the same PEN to QFO pair that row 34 encodes, and row 48 was the CHAIR and TABLE pair of row 39
the other way round. The key index is unmoved in both.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/coding-decoding/question-001.json'

REBUILD = {
 40: dict(
   q_en="If in a code MOON is written as NPPO, how is STAR decoded if it is written as TUBS",
   q_as="যদি সংকেতত MOON ক NPPO লিখা হয়, তেন্তে TUBS লিখা থাকিলে STAR ৰ অৰ্থ কি",
   opts_en=["STAR", "TUBS", "STAB", "STOR"],
   opts_as=["STAR", "TUBS", "STAB", "STOR"],
   correct=0),
 48: dict(
   q_en=("If a word is reversed and then each letter moved one place back, how is STAR coded"),
   q_as=("যদি শব্দ এটা ওলোটাই তাৰপিছত প্ৰতিটো আখৰ এটা ঠাই পিছলৈ নিয়া হয়, STAR ৰ সংকেত কি"),
   opts_en=["QZSR", "RATS", "QZRR", "PZSR"],
   opts_as=["QZSR", "RATS", "QZRR", "PZSR"],
   correct=0),
}

EXPL = {
 33: ("Every letter moves one place forward, because R becomes S, A becomes B and M becomes N, so SITA "
      "gives TJUB. TITB would leave the third letter unshifted and TJUA would move the last letter "
      "backward, so neither keeps the step. Check: 'SITA is coded as TJUB.'",
      "প্ৰতিটো আখৰ এটা ঠাই আগবাঢ়ে, কাৰণ R এ S হয়, A এ B হয় আৰু M এ N হয়, সেয়ে SITA এ "
      "TJUB দিয়ে। TITB য়ে তৃতীয় আখৰ নসৰুৱাকৈ এৰি দিব আৰু TJUA য়ে শেষ আখৰ পিছলৈ নিব, "
      "সেয়ে এটাও খোজ ৰখা নাই। "
      "পৰীক্ষা: 'SITA ৰ সংকেত TJUB।'"),
 34: ("BOOK to CPPL shows a shift of one place forward, because B becomes C and O becomes P, so PEN "
      "gives QFO. QFP would overshoot the last letter and PFO would leave the first letter unmoved, so "
      "neither fits the code. Check: 'PEN is coded as QFO.'",
      "BOOK ৰপৰা CPPL য়ে এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ B এ C হয় আৰু O এ P হয়, সেয়ে PEN "
      "এ QFO দিয়ে। QFP য়ে শেষ আখৰ পাৰ হৈ যাব আৰু PFO য়ে প্ৰথম আখৰ নসৰুৱাকৈ এৰি দিব, "
      "সেয়ে এটাও সংকেতত নাখায়। "
      "পৰীক্ষা: 'PEN ৰ সংকেত QFO।'"),
 35: ("TREE to USFF shows one place forward for every letter, because T becomes U and R becomes S, so "
      "FLOWER gives GMPXFS. GMPXFR would leave the last letter short and GMOXFS would stop the third "
      "letter, so neither keeps the shift. Check: 'FLOWER is coded as GMPXFS.'",
      "TREE ৰপৰা USFF য়ে প্ৰতিটো আখৰ এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ T এ U হয় আৰু R এ S "
      "হয়, সেয়ে FLOWER এ GMPXFS দিয়ে। GMPXFR য়ে শেষ আখৰ এটা কম নিব আৰু GMOXFS য়ে তৃতীয় "
      "আখৰ ৰখাই দিব, সেয়ে এটাও সৰকন ৰখা নাই। "
      "পৰীক্ষা: 'FLOWER ৰ সংকেত GMPXFS।'"),
 36: ("MOUSE to NPVTF moves each letter one place forward, because M becomes N and O becomes P, so RAT "
      "gives SBU. SBT would stop the last letter short and SAU would leave the second letter unmoved, "
      "so neither follows the code. Check: 'RAT is coded as SBU.'",
      "MOUSE ৰপৰা NPVTF য়ে প্ৰতিটো আখৰ এটা ঠাই আগবঢ়ায়, কাৰণ M এ N হয় আৰু O এ P হয়, সেয়ে "
      "RAT এ SBU দিয়ে। SBT য়ে শেষ আখৰ এটা কম নিব আৰু SAU য়ে দ্বিতীয় আখৰ নসৰায়, সেয়ে "
      "এটাও সংকেত নমানি। "
      "পৰীক্ষা: 'RAT ৰ সংকেত SBU।'"),
 37: ("EARTH to FBSUI shows one place forward, because E becomes F and A becomes B, so WATER gives "
      "XBUFS. XBUFR would leave the last letter short and XBVFS would move the third letter twice, so "
      "neither fits. Check: 'WATER is coded as XBUFS.'",
      "EARTH ৰপৰা FBSUI য়ে এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ E এ F হয় আৰু A এ B হয়, সেয়ে "
      "WATER এ XBUFS দিয়ে। XBUFR য়ে শেষ আখৰ এটা কম নিব আৰু XBVFS য়ে তৃতীয় আখৰ দুবাৰ "
      "নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'WATER ৰ সংকেত XBUFS।'"),
 38: ("LAMP to MBNQ shows each letter one place forward, because L becomes M and A becomes B, so ROSE "
      "gives SPTF. SPTE would leave the last letter short and SOTF would keep the second letter, so "
      "neither keeps the step. Check: 'ROSE is coded as SPTF.'",
      "LAMP ৰপৰা MBNQ য়ে প্ৰতিটো আখৰ এটা ঠাই আগবঢ়ায়, কাৰণ L এ M হয় আৰু A এ B হয়, সেয়ে "
      "ROSE এ SPTF দিয়ে। SPTE য়ে শেষ আখৰ এটা কম নিব আৰু SOTF য়ে দ্বিতীয় আখৰ ৰাখিব, "
      "সেয়ে এটাও খোজ ৰখা নাই। "
      "পৰীক্ষা: 'ROSE ৰ সংকেত SPTF।'"),
 39: ("CHAIR to DIBJS shows one place forward, because C becomes D and H becomes I, so TABLE gives "
      "UBCMF. UBCNF would move the fourth letter twice and VBCMF would move the first letter two places, "
      "so neither fits. Check: 'TABLE is coded as UBCMF.'",
      "CHAIR ৰপৰা DIBJS য়ে এটা ঠাই আগলৈ সৰকন দেখুৱায়, কাৰণ C এ D হয় আৰু H এ I হয়, সেয়ে "
      "TABLE এ UBCMF দিয়ে। UBCNF য়ে চতুৰ্থ আখৰ দুবাৰ নিব আৰু VBCMF য়ে প্ৰথম আখৰ দুটা "
      "ঠাই নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'TABLE ৰ সংকেত UBCMF।'"),
 40: ("MOON to NPPO shows the code adds one place, so decoding takes one place back: T becomes S, U "
      "becomes T, B becomes A and S becomes R, which gives STAR. TUBS is the coded form itself and STAB "
      "would keep the third letter, so neither is the decoded word. "
      "Check: 'TUBS decodes to STAR.'",
      "MOON ৰপৰা NPPO য়ে সংকেতে এটা ঠাই যোগ কৰে, সেয়ে ওলোটাই এটা ঠাই পিছলৈ গ'লে T এ S হয়, "
      "U এ T হয়, B এ A হয় আৰু S এ R হয়, যাৰ ফলত STAR পোৱা যায়। TUBS নিজেই সংকেত আৰু "
      "STAB য়ে তৃতীয় আখৰ ৰাখিব, সেয়ে এটাও ওলোটা শব্দ নহয়। "
      "পৰীক্ষা: 'TUBS ৰ অৰ্থ STAR।'"),
 41: ("Every letter takes the second letter after it, because M becomes O, I becomes K, L becomes N and "
      "K becomes M, so MILK gives OKNM. OKNN would stop the last letter short and OKMM would move the "
      "third letter by one, so neither fits. Check: 'MILK is coded as OKNM.'",
      "প্ৰতিটো আখৰে তাৰ পিছৰ দ্বিতীয় আখৰ লয়, কাৰণ M এ O হয়, I এ K হয়, L এ N হয় আৰু K এ M "
      "হয়, সেয়ে MILK এ OKNM দিয়ে। OKNN য়ে শেষ আখৰ এটা কম নিব আৰু OKMM য়ে তৃতীয় আখৰ "
      "এক ঠাইহে নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'MILK ৰ সংকেত OKNM।'"),
 42: ("Each letter is replaced by the third letter before it, because T becomes Q, I becomes F, G "
      "becomes D, E becomes B and R becomes O, so TIGER gives QFDBO. QFDBP would leave the last letter "
      "short and QFECO would stop the third letter, so neither fits. "
      "Check: 'TIGER is coded as QFDBO.'",
      "প্ৰতিটো আখৰক তাৰ আগৰ তৃতীয় আখৰেৰে সলনি কৰা হয়, কাৰণ T এ Q হয়, I এ F হয়, G এ D হয়, "
      "E এ B হয় আৰু R এ O হয়, সেয়ে TIGER এ QFDBO দিয়ে। QFDBP য়ে শেষ আখৰ এটা কম নিব "
      "আৰু QFECO য়ে তৃতীয় আখৰ ৰখাই দিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'TIGER ৰ সংকেত QFDBO।'"),
 43: ("The code pairs each letter with its mirror in the alphabet, so A becomes Z and C becomes X, which "
      "turns CAT into XZG. XZH would leave the last letter unmirrored and YZG would keep the first "
      "letter, so neither follows the mirror rule. Check: 'CAT is coded as XZG.'",
      "সংকেতে প্ৰতিটো আখৰক বৰ্ণমালাৰ তাৰ প্ৰতিবিম্বৰ লগত যোৰা দিয়া হয়, সেয়ে A এ Z হয় আৰু C "
      "এ X হয়, যাৰ ফলত CAT এ XZG হয়। XZH য়ে শেষ আখৰৰ প্ৰতিবিম্ব নকৰিব আৰু YZG য়ে প্ৰথম "
      "আখৰ ৰাখিব, সেয়ে এটাও প্ৰতিবিম্ব নিয়ম নমানি। "
      "পৰীক্ষা: 'CAT ৰ সংকেত XZG।'"),
 44: ("The mirror pairs A with Z, so D becomes W, O becomes L and G becomes T, which gives WLT. WMT "
      "would leave O unmirrored and VLT would keep D, so neither follows the code. "
      "Check: 'DOG is coded as WLT.'",
      "প্ৰতিবিম্বত A ৰ যোৰ Z, সেয়ে D এ W হয়, O এ L হয় আৰু G এ T হয়, যাৰ ফলত WLT পোৱা যায়। "
      "WMT য়ে O ৰ প্ৰতিবিম্ব নকৰিব আৰু VLT য়ে D ৰাখিব, সেয়ে এটাও সংকেত নমানি। "
      "পৰীক্ষা: 'DOG ৰ সংকেত WLT।'"),
 45: ("Each letter is replaced by the one as far from Z as it stands from A, which is the mirror pair, "
      "so S becomes H, U becomes F and N becomes M, giving HFM. HFN would leave the last letter "
      "unmirrored and IFM would keep S, so neither fits. Check: 'SUN is coded as HFM.'",
      "প্ৰতিটো আখৰক A ৰপৰা যিমান দূৰ, Z ৰপৰা সিমান দূৰত থকা আখৰেৰে সলনি কৰা হয়, যি প্ৰতিবিম্ব "
      "যোৰ, সেয়ে S এ H হয়, U এ F হয় আৰু N এ M হয়, যাৰ ফলত HFM পোৱা যায়। HFN য়ে শেষ "
      "আখৰৰ প্ৰতিবিম্ব নকৰিব আৰু IFM য়ে S ৰাখিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'SUN ৰ সংকেত HFM।'"),
 46: ("Each letter moves forward by its position in the word, so B moves one place to C, A moves two "
      "places to C and D moves three places to G, which gives CCG. CCF would leave the last letter short "
      "and DCG would move the first letter twice, so neither fits. "
      "Check: 'BAD is coded as CCG.'",
      "প্ৰতিটো আখৰ শব্দত তাৰ স্থানৰ সমান আগবাঢ়ে, সেয়ে B এ এটা ঠাই গৈ C হয়, A এ দুটা ঠাই গৈ "
      "C হয় আৰু D এ তিনি ঠাই গৈ G হয়, যাৰ ফলত CCG পোৱা যায়। CCF য়ে শেষ আখৰ এটা কম "
      "নিব আৰু DCG য়ে প্ৰথম আখৰ দুবাৰ নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'BAD ৰ সংকেত CCG।'"),
 47: ("Only the two ends move here, so C steps forward to D and T steps back to S while A stays, which "
      "gives DAS. DBS would leave the last letter unmoved and DAT would move it forward, so neither "
      "follows the stated rule. Check: 'CAT is coded as DAS.'",
      "ইয়াত কেৱল দুয়ো মূৰৰ আখৰ লৰে, সেয়ে C এ আগবাঢ়ি D হয় আৰু T এ পিছলৈ গৈ S হয়, "
      "আনহাতে A অটুট থাকে, যাৰ ফলত DAS পোৱা যায়। DBS য়ে শেষ আখৰ নসৰুৱাকৈ এৰি দিব "
      "আৰু DAT য়ে তাক আগলৈ নিব, সেয়ে এটাও কোৱা নিয়ম নমানি। "
      "পৰীক্ষা: 'CAT ৰ সংকেত DAS।'"),
 48: ("The word is first written backward, so STAR becomes RATS, and then each letter moves one place "
      "back, which gives QZSR. RATS would stop before the second step and QZRR would leave the last "
      "letter short, so neither fits. Check: 'STAR is coded as QZSR.'",
      "প্ৰথমে শব্দটো ওলোটাকৈ লিখা হয়, সেয়ে STAR এ RATS হয়, তাৰপিছত প্ৰতিটো আখৰ এটা ঠাই "
      "পিছলৈ যায়, যাৰ ফলত QZSR পোৱা যায়। RATS য়ে দ্বিতীয় খোজৰ আগতে ৰ'ব আৰু QZRR য়ে "
      "শেষ আখৰ এটা কম নিব, সেয়ে এটাও নাখায়। "
      "পৰীক্ষা: 'STAR ৰ সংকেত QZSR।'"),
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
    print(f'part C rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
