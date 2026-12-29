#!/usr/bin/env python3
"""Batch 1233 part A, RRB NTPC verbal reasoning alphabet series: rows 0-16 (steady forward, backward and
alternating letter runs)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/alphabet-series/question-001.json'

EXPL = {
 0: ("Each term is two places ahead of the one before it: A to C skips B, C to E skips D, and E to G "
     "skips F, so the run continues with I. A step of one would land on H and a step of four would land "
     "on K, so those choices do not fit the gaps. Check: 'A, C, E, G, I.'",
     "প্ৰতিটো পদ আগৰটোৰপৰা দুটা ঠাই আগত: A ৰপৰা C লৈ B এৰি যায়, C ৰপৰা E লৈ D এৰি যায়, "
     "আৰু E ৰপৰা G লৈ F এৰি যায়, সেয়ে শৃংখলা I ৰে আগবাঢ়ে। এটা ঠাইৰ জাঁপ দিলে H আৰু "
     "চাৰিটা ঠাইৰ জাঁপ দিলে K পোৱা যায়, সেয়ে সেই বাছনিবোৰ খাপ নাখায়। "
     "পৰীক্ষা: 'A, C, E, G, I.'"),
 1: ("From B the series moves two letters on each time: B to D skips C, D to F skips E, and F to H "
     "skips G, so the next term is J. A step of one would give I and a step of three would give K, so "
     "neither matches the gap. Check: 'B, D, F, H, J.'",
     "B ৰপৰা শৃংখলাই প্ৰতিবাৰে দুটা আখৰ আগবাঢ়ে: B ৰপৰা D লৈ C এৰি যায়, D ৰপৰা F লৈ E "
     "এৰি যায়, আৰু F ৰপৰা H লৈ G এৰি যায়, সেয়ে পৰৱৰ্তী পদ J। এটা আখৰৰ জাঁপে I আৰু "
     "তিনিটা আখৰৰ জাঁপে K দিয়ে, সেয়ে দুয়োটাই খাপ নাখায়। "
     "পৰীক্ষা: 'B, D, F, H, J.'"),
 2: ("The series walks backward two letters at a time: Z to X skips Y, X to V skips W, and V to T "
     "skips U, so the next term is R. A step of one would give S and a step of three would give Q, so "
     "both break the backward run. Check: 'Z, X, V, T, R.'",
     "শৃংখলাই প্ৰতিবাৰে দুটা আখৰ পিছলৈ যায়: Z ৰপৰা X লৈ Y এৰি যায়, X ৰপৰা V লৈ W এৰি "
     "যায়, আৰু V ৰপৰা T লৈ U এৰি যায়, সেয়ে পৰৱৰ্তী পদ R। এটা আখৰৰ জাঁপে S আৰু তিনিটাৰ "
     "জাঁপে Q দিয়ে, সেয়ে দুয়োটাই পিছলৈ যোৱা শৃংখলা ভাঙে। "
     "পৰীক্ষা: 'Z, X, V, T, R.'"),
 3: ("Each term is three letters ahead: A to D, D to G and G to J each cover three places, so the next "
     "term is M. A step of two would give L and a step of four would give N, so those two choices do not "
     "keep the spacing. Check: 'A, D, G, J, M.'",
     "প্ৰতিটো পদ তিনিটা আখৰ আগত: A ৰপৰা D, D ৰপৰা G আৰু G ৰপৰা J লৈ প্ৰতিবাৰে তিনিটা "
     "ঠাই যায়, সেয়ে পৰৱৰ্তী পদ M। দুই আখৰৰ জাঁপে L আৰু চাৰিৰ জাঁপে N দিয়ে, সেয়ে সেই "
     "বাছনিয়ে ব্যৱধান ৰখা নাই। "
     "পৰীক্ষা: 'A, D, G, J, M.'"),
 4: ("The letters move four places forward each time: C to G, G to K and K to O all cover four places, "
     "so the next term is S. A step of three would give R and a step of five would give T, so neither "
     "fits the four place gap. Check: 'C, G, K, O, S.'",
     "আখৰবোৰ প্ৰতিবাৰে চাৰিটা ঠাই আগবাঢ়ে: C ৰপৰা G, G ৰপৰা K আৰু K ৰপৰা O লৈ প্ৰতিবাৰে "
     "চাৰিটা ঠাই যায়, সেয়ে পৰৱৰ্তী পদ S। তিনি আখৰৰ জাঁপে R আৰু পাঁচৰ জাঁপে T দিয়ে, সেয়ে "
     "দুয়োটাই চাৰি ঠাইৰ ব্যৱধানত নাখায়। "
     "পৰীক্ষা: 'C, G, K, O, S.'"),
 5: ("Every term stands two places after the previous one, because M to O, O to Q and Q to S each skip "
     "a single letter, so the next term is U. A step of one would give T and a step of three would give "
     "V, so both miss the pattern. Check: 'M, O, Q, S, U.'",
     "প্ৰতিটো পদ আগৰটোৰ দুটা ঠাই পিছত, কাৰণ M ৰপৰা O, O ৰপৰা Q আৰু Q ৰপৰা S লৈ "
     "প্ৰতিবাৰে এটা আখৰ এৰি যায়, সেয়ে পৰৱৰ্তী পদ U। এটা আখৰৰ জাঁপে T আৰু তিনিটাৰ "
     "জাঁপে V দিয়ে, সেয়ে দুয়োটাই আৰ্হি হেৰুৱায়। "
     "পৰীক্ষা: 'M, O, Q, S, U.'"),
 6: ("The gap in the middle follows the same two letter step as the rest: K to M skips L and M to O "
     "skips N, so the missing term before S is Q. P would come from a step of one and R from a step of "
     "three, so neither fits between O and S. Check: 'K, M, O, Q, S.'",
     "মাজৰ খালী ঠাইয়েও বাকী শৃংখলাৰ দৰে দুটা আখৰৰ জাঁপ লয়: K ৰপৰা M লৈ L এৰি যায় আৰু "
     "M ৰপৰা O লৈ N এৰি যায়, সেয়ে S ৰ আগৰ পদ Q। এটা আখৰৰ জাঁপে P আৰু তিনিটাৰ জাঁপে R "
     "দিয়ে, সেয়ে O আৰু S ৰ মাজত দুয়োটাই নাখায়। "
     "পৰীক্ষা: 'K, M, O, Q, S.'"),
 7: ("The series advances four letters at every step: D to H, H to L and L to P each cover four places, "
     "so the next term is T. A step of three would give S and a step of five would give U, so those "
     "choices are off by one place. Check: 'D, H, L, P, T.'",
     "শৃংখলাই প্ৰতিটো খোজত চাৰিটা আখৰ আগবাঢ়ে: D ৰপৰা H, H ৰপৰা L আৰু L ৰপৰা P লৈ "
     "প্ৰতিবাৰে চাৰিটা ঠাই যায়, সেয়ে পৰৱৰ্তী পদ T। তিনি আখৰৰ জাঁপে S আৰু পাঁচৰ জাঁপে U "
     "দিয়ে, সেয়ে সেই বাছনিবোৰ এটা ঠাই আঁতৰত। "
     "পৰীক্ষা: 'D, H, L, P, T.'"),
 8: ("Each term jumps five letters forward: E to J, J to O and O to T each cover five places, so the "
     "next term is Y. A step of four would give X and a step of six would give Z, so both break the five "
     "place gap. Check: 'E, J, O, T, Y.'",
     "প্ৰতিটো পদ পাঁচটা আখৰ আগলৈ জাঁপ দিয়ে: E ৰপৰা J, J ৰপৰা O আৰু O ৰপৰা T লৈ "
     "প্ৰতিবাৰে পাঁচটা ঠাই যায়, সেয়ে পৰৱৰ্তী পদ Y। চাৰি আখৰৰ জাঁপে X আৰু ছয়ৰ জাঁপে Z "
     "দিয়ে, সেয়ে দুয়োটাই পাঁচ ঠাইৰ ব্যৱধান ভাঙে। "
     "পৰীক্ষা: 'E, J, O, T, Y.'"),
 9: ("The run moves three letters backward each time: P to M, M to J and J to G each go back three "
     "places, so the next term is D. A step of two would give E and a step of four would give C, so "
     "neither keeps the spacing. Check: 'P, M, J, G, D.'",
     "শৃংখলা প্ৰতিবাৰে তিনিটা আখৰ পিছলৈ যায়: P ৰপৰা M, M ৰপৰা J আৰু J ৰপৰা G লৈ "
     "প্ৰতিবাৰে তিনিটা ঠাই পিছলৈ যায়, সেয়ে পৰৱৰ্তী পদ D। দুই আখৰৰ জাঁপে E আৰু চাৰিৰ "
     "জাঁপে C দিয়ে, সেয়ে দুয়োটাই ব্যৱধান ৰখা নাই। "
     "পৰীক্ষা: 'P, M, J, G, D.'"),
 10: ("The letters fall three places at every step: W to T, T to Q and Q to N each go back three, so "
      "the next term is K. A step of two would give L and a step of four would give J, so those choices "
      "are one place out. Check: 'W, T, Q, N, K.'",
      "আখৰবোৰ প্ৰতিটো খোজত তিনিটা ঠাই নামে: W ৰপৰা T, T ৰপৰা Q আৰু Q ৰপৰা N লৈ "
      "প্ৰতিবাৰে তিনিটা পিছলৈ যায়, সেয়ে পৰৱৰ্তী পদ K। দুই আখৰৰ জাঁপে L আৰু চাৰিৰ জাঁপে "
      "J দিয়ে, সেয়ে সেই বাছনিবোৰ এটা ঠাই আঁতৰত। "
      "পৰীক্ষা: 'W, T, Q, N, K.'"),
 11: ("Two runs are woven together: the odd places A, B, C climb one letter at a time, while the even "
      "places C, D move two letters on, so the sixth term takes the next small step to E. A step of two "
      "from C would give D and a jump of four would give G, so neither follows the weaving. "
      "Check: 'A, C, B, D, C, E.'",
      "দুটা শৃংখলা বোৱা হৈছে: অযুগ্ম স্থান A, B, C এটা এটা আখৰকৈ বাঢ়ে, আনহাতে যুগ্ম স্থান "
      "C, D দুটা আখৰকৈ আগবাঢ়ে, সেয়ে ষষ্ঠ পদে সৰু খোজ লৈ E লয়। C ৰপৰা দুটা খোজে D আৰু "
      "চাৰিৰ জাঁপে G দিয়ে, সেয়ে দুয়োটাই বোৱা আৰ্হি নমানি। "
      "পৰীক্ষা: 'A, C, B, D, C, E.'"),
 12: ("The series alternates a step of one and a step of two: A to B is one, B to D is two, D to E is "
      "one and E to G is two, so the next step of one gives H. A step of two would give I and a step of "
      "three would give J, so both break the alternation. Check: 'A, B, D, E, G, H.'",
      "শৃংখলাই এটা আৰু দুটা খোজৰ মাজত সালসলনি কৰে: A ৰপৰা B এটা, B ৰপৰা D দুটা, D ৰপৰা E "
      "এটা আৰু E ৰপৰা G দুটা, সেয়ে পৰৱৰ্তী এটা খোজে H দিয়ে। দুটা খোজে I আৰু তিনিটা "
      "খোজে J দিয়ে, সেয়ে দুয়োটাই সালসলনি ভাঙে। "
      "পৰীক্ষা: 'A, B, D, E, G, H.'"),
 13: ("The letters march straight back one place at a time: Z to Y, Y to X, X to W and W to V, so the "
      "next term is U. A step of two would give T and a step of three would give S, so neither follows "
      "the single place run. Check: 'Z, Y, X, W, V, U.'",
      "আখৰবোৰ পোনে এটা এটা ঠাই পিছলৈ যায়: Z ৰপৰা Y, Y ৰপৰা X, X ৰপৰা W আৰু W ৰপৰা "
      "V, সেয়ে পৰৱৰ্তী পদ U। দুটা খোজে T আৰু তিনিটা খোজে S দিয়ে, সেয়ে দুয়োটাই এটা "
      "ঠাইৰ শৃংখলা নমানি। "
      "পৰীক্ষা: 'Z, Y, X, W, V, U.'"),
 14: ("Every term stands three letters after the last: B to E, E to H, H to K and K to N each cover "
      "three places, so the next term is Q. A step of two would give P and a step of four would give R, "
      "so those choices do not keep the three place gap. Check: 'B, E, H, K, N, Q.'",
      "প্ৰতিটো পদ আগৰটোৰ তিনিটা আখৰ পিছত: B ৰপৰা E, E ৰপৰা H, H ৰপৰা K আৰু K ৰপৰা N "
      "লৈ প্ৰতিবাৰে তিনিটা ঠাই যায়, সেয়ে পৰৱৰ্তী পদ Q। দুই আখৰৰ জাঁপে P আৰু চাৰিৰ জাঁপে "
      "R দিয়ে, সেয়ে সেই বাছনিয়ে তিনি ঠাইৰ ব্যৱধান ৰখা নাই। "
      "পৰীক্ষা: 'B, E, H, K, N, Q.'"),
 15: ("Two runs alternate: A, B, C climb forward one letter at a time, while Z, Y, X fall backward one "
      "at a time, so the sixth term takes the next backward step to W. D would continue the forward run "
      "and Y would repeat a letter already used, so neither fits the weave. "
      "Check: 'A, Z, B, Y, C, X.'",
      "দুটা শৃংখলাৰ সালসলনি: A, B, C এটা এটা আখৰকৈ আগবাঢ়ে, আনহাতে Z, Y, X এটা এটা "
      "আখৰকৈ পিছলৈ নামে, সেয়ে ষষ্ঠ পদে পৰৱৰ্তী পিছলৈ যোৱা খোজে W লয়। D য়ে আগবাঢ়া "
      "শৃংখলা চলাই দিব আৰু Y য়ে আগতে ব্যৱহাৰ কৰা আখৰ পুনৰ দিব, সেয়ে দুয়োটাই বোৱাত নাখায়। "
      "পৰীক্ষা: 'A, Z, B, Y, C, X.'"),
 16: ("The pattern is three forward then one back: E to H is three, H to G is one back, G to J is "
      "three and J to I is one back, so the next step of three from I gives L. A step of two would give "
      "K and a step of four would give M, so both break the rhythm. Check: 'E, H, G, J, I, L.'",
      "আৰ্হিটো তিনি আগলৈ তাৰপিছত এটা পিছলৈ: E ৰপৰা H তিনি, H ৰপৰা G এটা পিছলৈ, G ৰপৰা J "
      "তিনি আৰু J ৰপৰা I এটা পিছলৈ, সেয়ে I ৰপৰা পৰৱৰ্তী তিনি খোজে L দিয়ে। দুটা খোজে K "
      "আৰু চাৰিৰ খোজে M দিয়ে, সেয়ে দুয়োটাই ছন্দ ভাঙে। "
      "পৰীক্ষা: 'E, H, G, J, I, L.'"),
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
