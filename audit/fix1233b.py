#!/usr/bin/env python3
"""Batch 1233 part B, RRB NTPC alphabet series: rows 17-32 (mixed letter runs and letter groups)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/alphabet-series/question-001.json'

EXPL = {
 17: ("The series takes three steps forward and then one back: C to F is three, F to E is one back, E "
      "to H is three and H to G is one back, so the next step of three from G is J. A step of two would "
      "give I and a step of four would give K, so both break the rhythm. Check: 'C, F, E, H, G, J.'",
      "শৃংখলাই তিনিটা খোজ আগলৈ তাৰপিছত এটা পিছলৈ লয়: C ৰপৰা F তিনি, F ৰপৰা E এটা পিছলৈ, "
      "E ৰপৰা H তিনি আৰু H ৰপৰা G এটা পিছলৈ, সেয়ে G ৰপৰা পৰৱৰ্তী তিনি খোজে J দিয়ে। "
      "দুটা খোজে I আৰু চাৰিৰ খোজে K দিয়ে, সেয়ে দুয়োটাই ছন্দ ভাঙে। "
      "পৰীক্ষা: 'C, F, E, H, G, J.'"),
 18: ("The run climbs four places and then drops three: A to E is four, E to B is three back, B to F "
      "is four and F to C is three back, so the next climb of four from C is G. H would come from a "
      "climb of five and D from a drop of one, so neither fits. Check: 'A, E, B, F, C, G.'",
      "শৃংখলাই চাৰিটা ঠাই উঠি তাৰপিছত তিনিটা নামে: A ৰপৰা E চাৰি, E ৰপৰা B তিনিটা পিছলৈ, "
      "B ৰপৰা F চাৰি আৰু F ৰপৰা C তিনিটা পিছলৈ, সেয়ে C ৰপৰা পৰৱৰ্তী চাৰিৰ উত্থানে G দিয়ে। "
      "H পাঁচৰ উত্থানৰপৰা আৰু D এটাৰ পতনৰপৰা আহিব, সেয়ে দুয়োটাই নাখায়। "
      "পৰীক্ষা: 'A, E, B, F, C, G.'"),
 19: ("Each group is a pair of consecutive letters and each pair starts two places after the last pair "
      "began: AB, then CD, then EF, then GH, so the next pair is IJ. A repeat of HI or a skip to JK "
      "would break the run of pairs, and IK is not a consecutive pair at all. "
      "Check: 'AB, CD, EF, GH, IJ.'",
      "প্ৰতিটো গোট পৰস্পৰ লগা আখৰৰ যোৰ আৰু প্ৰতিটো যোৰ আগৰ যোৰৰ দুটা ঠাই পিছত আৰম্ভ হয়: "
      "AB, তাৰপিছত CD, তাৰপিছত EF, তাৰপিছত GH, সেয়ে পৰৱৰ্তী যোৰ IJ। HI পুনৰ দিয়া বা JK "
      "লৈ জাঁপ দিয়াই যোৰৰ শৃংখলা ভাঙিব, আৰু IK কোনো লগা যোৰ নহয়। "
      "পৰীক্ষা: 'AB, CD, EF, GH, IJ.'"),
 20: ("In each group the first letter moves forward while the second moves backward: A with Z, B with "
      "Y, C with X and D with W, so the next pair is EV. EW would need the backward letter to stand "
      "still and FV would need a jump of two, so both break the pattern. "
      "Check: 'AZ, BY, CX, DW, EV.'",
      "প্ৰতিটো গোটত প্ৰথম আখৰে আগবাঢ়ে আনহাতে দ্বিতীয়টোৱে পিছলৈ যায়: A ৰ লগত Z, B ৰ লগত "
      "Y, C ৰ লগত X আৰু D ৰ লগত W, সেয়ে পৰৱৰ্তী যোৰ EV। EW ৰ বাবে পিছলৈ যোৱা আখৰ স্থিৰ "
      "থাকিব লাগিব আৰু FV ৰ বাবে দুটা জাঁপ লাগিব, সেয়ে দুয়োটাই আৰ্হি ভাঙে। "
      "পৰীক্ষা: 'AZ, BY, CX, DW, EV.'"),
 21: ("Each group holds three letters written in order, and the next group begins at the letter just "
      "after the last group ended: ABC, then DEF, then GHI, so the next group is JKL. IJK would begin "
      "before GHI has finished and KLM would skip J, so neither continues the run. "
      "Check: 'ABC, DEF, GHI, JKL.'",
      "প্ৰতিটো গোটত ক্ৰমত লিখা তিনিটা আখৰ থাকে, আৰু পৰৱৰ্তী গোট আগৰ গোট শেষ হোৱাৰ লগে লগে "
      "আৰম্ভ হয়: ABC, তাৰপিছত DEF, তাৰপিছত GHI, সেয়ে পৰৱৰ্তী গোট JKL। IJK য়ে GHI শেষ "
      "হোৱাৰ আগতে আৰম্ভ কৰিব আৰু KLM এ J এৰি যাব, সেয়ে দুয়োটাই শৃংখলা আগবঢ়াই নিদিয়ে। "
      "পৰীক্ষা: 'ABC, DEF, GHI, JKL.'"),
 22: ("Every group steps two letters forward inside itself and the whole group shifts one place along: "
      "ACE, then BDF, then CEG, so the next group is DFH. DGI would jump the middle letter, EGI would "
      "move two places, and DFI breaks the even spacing. Check: 'ACE, BDF, CEG, DFH.'",
      "প্ৰতিটো গোটৰ ভিতৰত দুটা আখৰৰ ব্যৱধান আৰু গোটটোৱে এটা ঠাই সৰকি যায়: ACE, তাৰপিছত "
      "BDF, তাৰপিছত CEG, সেয়ে পৰৱৰ্তী গোট DFH। DGI য়ে মাজৰ আখৰ জাঁপ দিয়ে, EGI দুটা ঠাই "
      "সৰে, আৰু DFI য়ে সমান ব্যৱধান ভাঙে। "
      "পৰীক্ষা: 'ACE, BDF, CEG, DFH.'"),
 23: ("The groups are three consecutive letters each, and each group starts three places after the "
      "previous one started: BCD, then EFG, then the missing HIJ, then MNO. IJK would repeat a letter "
      "already used and GHI or JKL would leave a gap before MNO. "
      "Check: 'BCD, EFG, HIJ, MNO.'",
      "প্ৰতিটো গোট তিনিটা পৰস্পৰ লগা আখৰ, আৰু প্ৰতিটো গোট আগৰটোৰ তিনিটা ঠাই পিছত আৰম্ভ হয়: "
      "BCD, তাৰপিছত EFG, তাৰপিছত নোহোৱা HIJ, তাৰপিছত MNO। IJK য়ে আগতে ব্যৱহাৰ কৰা আখৰ "
      "পুনৰ দিব আৰু GHI বা JKL এ MNO ৰ আগত খালী ঠাই এৰি যাব। "
      "পৰীক্ষা: 'BCD, EFG, HIJ, MNO.'"),
 24: ("Each group is three letters written backward and the next group starts three places before the "
      "last one ended: ZYX, then WVU, then TSR, so the next group is QPO. PON would skip Q and QPN "
      "breaks the backward order inside the group. Check: 'ZYX, WVU, TSR, QPO.'",
      "প্ৰতিটো গোটত তিনিটা আখৰ ওলোটাকৈ লিখা আৰু পৰৱৰ্তী গোট আগৰটো শেষ হোৱাৰ তিনি ঠাই "
      "আগতে আৰম্ভ হয়: ZYX, তাৰপিছত WVU, তাৰপিছত TSR, সেয়ে পৰৱৰ্তী গোট QPO। PON য়ে Q "
      "এৰি যাব আৰু QPN য়ে গোটৰ ভিতৰৰ ওলোটা ক্ৰম ভাঙে। "
      "পৰীক্ষা: 'ZYX, WVU, TSR, QPO.'"),
 25: ("The three letters of each group keep a gap of two, and the whole group shifts one letter along: "
      "ADG, then BEH, then CFI, so the next group is DGJ. DHJ breaks the middle gap and DGK or EGJ "
      "would move the last letter or the whole group too far. "
      "Check: 'ADG, BEH, CFI, DGJ.'",
      "প্ৰতিটো গোটৰ তিনিটা আখৰৰ মাজত দুটা আখৰৰ ব্যৱধান থাকে, আৰু গোটটোৱে এটা আখৰ সৰকি যায়: "
      "ADG, তাৰপিছত BEH, তাৰপিছত CFI, সেয়ে পৰৱৰ্তী গোট DGJ। DHJ য়ে মাজৰ ব্যৱধান ভাঙে "
      "আৰু DGK বা EGJ য়ে শেষ আখৰ বা গোট বেছি দূৰলৈ নিয়ে। "
      "পৰীক্ষা: 'ADG, BEH, CFI, DGJ.'"),
 26: ("Inside each group the letters keep a gap of two, and each group starts six places after the "
      "last one started: ACE, then GIK, then MOQ, so the next group is SUW. SUV breaks the final gap "
      "and RTU or TUV do not begin six places after M. Check: 'ACE, GIK, MOQ, SUW.'",
      "প্ৰতিটো গোটৰ ভিতৰত আখৰবোৰৰ মাজত দুটা আখৰৰ ব্যৱধান, আৰু প্ৰতিটো গোট আগৰটোৰ ছয় "
      "ঠাই পিছত আৰম্ভ হয়: ACE, তাৰপিছত GIK, তাৰপিছত MOQ, সেয়ে পৰৱৰ্তী গোট SUW। SUV য়ে "
      "শেষৰ ব্যৱধান ভাঙে আৰু RTU বা TUV য়ে M ৰ ছয় ঠাই পিছত আৰম্ভ নকৰে। "
      "পৰীক্ষা: 'ACE, GIK, MOQ, SUW.'"),
 27: ("The letter and the number each move on by two: A1, C3, E5, G7, so the next term is I9. H9 "
      "would come from a letter step of one and I8 from a number step of one, so both fall short. "
      "Check: 'A1, C3, E5, G7, I9.'",
      "আখৰ আৰু সংখ্যা দুয়োটাই দুটাৰে আগবাঢ়ে: A1, C3, E5, G7, সেয়ে পৰৱৰ্তী পদ I9। H9 "
      "আখৰৰ এটা খোজৰপৰা আৰু I8 সংখ্যাৰ এটা খোজৰপৰা আহিব, সেয়ে দুয়োটাই কম। "
      "পৰীক্ষা: 'A1, C3, E5, G7, I9.'"),
 28: ("Here the number leads and both parts rise by two: 2B, 4D, 6F, 8H, so the next term is 10J. 10I "
      "would keep the number but stop the letter and 12J would jump the number by four, so neither "
      "fits. Check: '2B, 4D, 6F, 8H, 10J.'",
      "ইয়াত সংখ্যাই আগত আৰু দুয়ো অংশ দুটাৰে বাঢ়ে: 2B, 4D, 6F, 8H, সেয়ে পৰৱৰ্তী পদ 10J। "
      "10I য়ে সংখ্যা ৰাখি আখৰ ৰখাই দিব আৰু 12J য়ে সংখ্যা চাৰিৰে জাঁপ দিব, সেয়ে দুয়োটাই "
      "নাখায়। "
      "পৰীক্ষা: '2B, 4D, 6F, 8H, 10J.'"),
 29: ("The letter falls by one place while the number rises by one: Z1, Y2, X3, W4, so the next term is "
      "V5. V6 would jump the number by two and U5 would jump the letter by two, so both break the twin "
      "steps. Check: 'Z1, Y2, X3, W4, V5.'",
      "আখৰ এটা ঠাই নামে আনহাতে সংখ্যা এটাৰে বাঢ়ে: Z1, Y2, X3, W4, সেয়ে পৰৱৰ্তী পদ V5। "
      "V6 য়ে সংখ্যা দুটাৰে জাঁপ দিব আৰু U5 য়ে আখৰ দুটাৰে জাঁপ দিব, সেয়ে দুয়োটাই যুগ্ম "
      "খোজ ভাঙে। "
      "পৰীক্ষা: 'Z1, Y2, X3, W4, V5.'"),
 30: ("The letter and the number each rise by three: A2, D5, G8, J11, so the next term is M14. M13 "
      "would stop the number one short and L14 would stop the letter one short, so neither keeps the "
      "three step. Check: 'A2, D5, G8, J11, M14.'",
      "আখৰ আৰু সংখ্যা দুয়োটাই তিনিৰে বাঢ়ে: A2, D5, G8, J11, সেয়ে পৰৱৰ্তী পদ M14। M13 য়ে "
      "সংখ্যা এটা কম ৰাখিব আৰু L14 য়ে আখৰ এটা কম ৰাখিব, সেয়ে দুয়োটাই তিনিৰ খোজ ৰখা নাই। "
      "পৰীক্ষা: 'A2, D5, G8, J11, M14.'"),
 31: ("The missing term keeps the same three place steps as the rest: B3, E6, H9, then K12, then N15. "
      "K11 would leave the number one short and J12 or L12 would move the letter the wrong way, so "
      "neither fits between H9 and N15. Check: 'B3, E6, H9, K12, N15.'",
      "নোহোৱা পদে বাকী শৃংখলাৰ দৰে তিনিটা ঠাইৰ খোজ ৰাখে: B3, E6, H9, তাৰপিছত K12, "
      "তাৰপিছত N15। K11 য়ে সংখ্যা এটা কম এৰি যাব আৰু J12 বা L12 য়ে আখৰ ভুল ফালে নিব, "
      "সেয়ে H9 আৰু N15 ৰ মাজত দুয়োটাই নাখায়। "
      "পৰীক্ষা: 'B3, E6, H9, K12, N15.'"),
 32: ("The letter rises by three while the number rises by four: C4, F8, I12, L16, so the next term is "
      "O20. O18 would add only two to the number and N20 would stop the letter one short, so both "
      "break one of the two steps. Check: 'C4, F8, I12, L16, O20.'",
      "আখৰ তিনিৰে বাঢ়ে আনহাতে সংখ্যা চাৰিৰে বাঢ়ে: C4, F8, I12, L16, সেয়ে পৰৱৰ্তী পদ O20। "
      "O18 য়ে সংখ্যালৈ মাত্ৰ দুই যোগ কৰিব আৰু N20 য়ে আখৰ এটা কম ৰাখিব, সেয়ে দুয়োটাই দুটা "
      "খোজৰ এটা ভাঙে। "
      "পৰীক্ষা: 'C4, F8, I12, L16, O20.'"),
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
