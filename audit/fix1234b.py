#!/usr/bin/env python3
"""Batch 1234 part B, RRB NTPC analogy: rows 17-32 (letter steps and the first word analogies)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/analogy/question-001.json'

EXPL = {
 17: ("The coding moves each letter three places forward, because C goes to F, so G goes to J. The "
      "options I, K and H come from steps of two, four and one, so none of them keeps the three place "
      "shift. Check: 'C : F :: G : J.'",
      "সংকেতে প্ৰতিটো আখৰ তিনি ঠাই আগবাঢ়ে, কাৰণ C ৰপৰা F লৈ যায়, সেয়ে G ৰপৰা J লৈ যায়। "
      "I, K আৰু H ক্ৰমে দুই, চাৰি আৰু এটা খোজৰপৰা আহে, সেয়ে এটাও তিনি ঠাইৰ সৰকন ৰখা নাই। "
      "পৰীক্ষা: 'C : F :: G : J।'"),
 18: ("The pattern takes one step ahead only, because the question asks for the letter that naturally "
      "follows M, which is N. The options Q, R and O come from jumps of four, five and two, so they are "
      "not the next letter in the alphabet. Check: 'M : N.'",
      "আৰ্হিয়ে মাত্ৰ এটা খোজ আগবঢ়ে, কাৰণ প্ৰশ্নই M ৰ পিছত স্বাভাৱিকভাৱে অহা আখৰ সুধিছে, যি "
      "N। Q, R আৰু O ক্ৰমে চাৰি, পাঁচ আৰু দুটা ঠাইৰ জাঁপৰপৰা আহে, সেয়ে সেইবোৰ বৰ্ণমালাৰ "
      "পৰৱৰ্তী আখৰ নহয়। "
      "পৰীক্ষা: 'M : N।'"),
 19: ("The letters fall two places at a time, because Z to X skips Y and X to V skips W, so V steps back "
      "to T. The options U, S and W come from steps of one, three and a forward step, so none of them "
      "follows the backward run. Check: 'Z, X, V, T.'",
      "আখৰবোৰ প্ৰতিবাৰে দুটা ঠাই নামে, কাৰণ Z ৰপৰা X লৈ Y এৰি যায় আৰু X ৰপৰা V লৈ W "
      "এৰি যায়, সেয়ে V য়ে পিছলৈ গৈ T লয়। U, S আৰু W ক্ৰমে এটা, তিনি আৰু আগলৈ যোৱা খোজৰপৰা "
      "আহে, সেয়ে এটাও পিছলৈ যোৱা শৃংখলা নমানি। "
      "পৰীক্ষা: 'Z, X, V, T।'"),
 20: ("Each letter of the group moves one place forward, because A becomes B, C becomes D and E becomes "
      "F, so GIK becomes HJL. The options HKM, JLN and IKM move the later letters by two or three, so "
      "they do not keep the single step. Check: 'ACE : BDF :: GIK : HJL.'",
      "গোটৰ প্ৰতিটো আখৰ এটা ঠাই আগবাঢ়ে, কাৰণ A এ B হয়, C এ D হয় আৰু E এ F হয়, সেয়ে GIK "
      "এ HJL হয়। HKM, JLN আৰু IKM য়ে পিছৰ আখৰবোৰ দুটা বা তিনি ঠাই নিয়ে, সেয়ে সেইবোৰে "
      "এটা খোজ ৰখা নাই। "
      "পৰীক্ষা: 'ACE : BDF :: GIK : HJL।'"),
 21: ("Two places ahead of H is J, because counting I as one step and J as two lands on J. The options I, "
      "K and G are one place ahead, three ahead and one behind, so they do not match the asked count. "
      "Check: 'Two places ahead of H is J.'",
      "H ৰ দুটা ঠাই আগত J, কাৰণ I ক এটা খোজ আৰু J ক দুটা খোজ ধৰিলে J তেই উপনীত হওঁ। I, K "
      "আৰু G ক্ৰমে এটা ঠাই আগত, তিনি ঠাই আগত আৰু এটা ঠাই পিছত, সেয়ে সোধা গণনাত নিমিলে। "
      "পৰীক্ষা: 'H ৰ দুটা ঠাই আগত J।'"),
 22: ("The pattern moves three places forward, because D goes to G, so K goes to N. The options M, O and "
      "L come from steps of two, four and one, so none of them keeps the three place shift that turns D "
      "into G. Check: 'D : G :: K : N.'",
      "আৰ্হিয়ে তিনি ঠাই আগবাঢ়ে, কাৰণ D ৰপৰা G লৈ যায়, সেয়ে K ৰপৰা N লৈ যায়। M, O আৰু L "
      "ক্ৰমে দুই, চাৰি আৰু এটা খোজৰপৰা আহে, সেয়ে D ক G কৰা তিনি ঠাইৰ সৰকন এটাও ৰখা নাই। "
      "পৰীক্ষা: 'D : G :: K : N।'"),
 23: ("Two steps behind Q is O, because P is one step back and O is two. The options P, R and N are one "
      "step back, one step forward and three steps back, so none of them is two behind Q. "
      "Check: 'Two steps behind Q is O.'",
      "Q ৰ দুটা খোজ পিছত O, কাৰণ P এটা খোজ পিছত আৰু O দুটা খোজ পিছত। P, R আৰু N ক্ৰমে এটা "
      "খোজ পিছত, এটা খোজ আগত আৰু তিনি খোজ পিছত, সেয়ে এটাও Q ৰ দুটা খোজ পিছত নহয়। "
      "পৰীক্ষা: 'Q ৰ দুটা খোজ পিছত O।'"),
 24: ("The rule moves every letter one place forward, because CAT becomes DBU, so DOG becomes EPH. The "
      "options EOH, EPI and DPH move the middle or last letter wrongly, so they do not follow the same "
      "single step. Check: 'CAT : DBU :: DOG : EPH.'",
      "নিয়মে প্ৰতিটো আখৰ এটা ঠাই আগবঢ়ায়, কাৰণ CAT এ DBU হয়, সেয়ে DOG এ EPH হয়। EOH, EPI "
      "আৰু DPH য়ে মাজৰ বা শেষ আখৰ ভুলকৈ নিয়ে, সেয়ে সেইবোৰে একে এটা খোজ নমানি। "
      "পৰীক্ষা: 'CAT : DBU :: DOG : EPH।'"),
 25: ("A pen is the tool of a writer, so the tool of a painter is the brush, which makes painter the "
      "answer. Paper, colour and wall are the materials or the place of the work, not the person who "
      "wields the brush. Check: 'Pen : Writer :: Brush : Painter.'",
      "কলম লেখকৰ সঁজুলি, সেয়ে চিত্ৰকৰৰ সঁজুলি ব্ৰাছ, যাৰ বাবে painter উত্তৰ। Paper, colour "
      "আৰু wall কামৰ সামগ্ৰী বা ঠাই, ব্ৰাছ চলোৱা মানুহ নহয়। "
      "পৰীক্ষা: 'Pen : Writer :: Brush : Painter।'"),
 26: ("A bird moves through the air by flying, so a fish moves through water by swimming, which is the "
      "matching action. Run, crawl and walk describe land movement, so none of them is how a fish "
      "travels. Check: 'Bird : Fly :: Fish : Swim.'",
      "চৰাইয়ে উৰি বতাহত চলে, সেয়ে মাছে সাঁতুৰি পানীত চলে, যি মিল থকা ক্ৰিয়া। Run, crawl আৰু "
      "walk য়ে স্থলত চলাৰ কথা কয়, সেয়ে এটাও মাছৰ চলাচল নহয়। "
      "পৰীক্ষা: 'Bird : Fly :: Fish : Swim।'"),
 27: ("Books are kept and displayed in a library, so paintings are kept and displayed in a gallery, "
      "which is the place of the same kind. A museum, an artist and a frame are not the display place of "
      "paintings in this relation. Check: 'Book : Library :: Painting : Gallery.'",
      "কিতাপ পুথিভঁৰালত ৰখা আৰু দেখুওৱা হয়, সেয়ে চিত্ৰ কলা-গেলেৰীত ৰখা আৰু দেখুওৱা হয়, "
      "যি একে ধৰণৰ ঠাই। Museum, artist আৰু frame এই সম্পৰ্কত চিত্ৰ ৰখা ঠাই নহয়। "
      "পৰীক্ষা: 'Book : Library :: Painting : Gallery।'"),
 28: ("The young of a cow is a calf, so the young of a sheep is a lamb, which keeps the adult and young "
      "pair. Kid is the young of a goat, cub of a lion and foal of a horse, so none belongs to the "
      "sheep. Check: 'Cow : Calf :: Sheep : Lamb.'",
      "গৰুৰ পোৱালি calf, সেয়ে মেৰৰ পোৱালি lamb, যি প্ৰাপ্তবয়স্ক আৰু পোৱালিৰ যোৰ ৰাখে। "
      "Kid ছাগলীৰ পোৱালি, cub সিংহৰ আৰু foal ঘোঁৰাৰ, সেয়ে এটাও মেৰৰ নহয়। "
      "পৰীক্ষা: 'Cow : Calf :: Sheep : Lamb।'"),
 29: ("A doctor serves a patient, so a lawyer serves a client, which keeps the professional and the "
      "person served. Court, judge and case belong to the setting and the subject of the work, not to "
      "the person served. Check: 'Doctor : Patient :: Lawyer : Client.'",
      "ডাক্তৰে ৰোগীৰ সেৱা কৰে, সেয়ে অধিবক্তাই client ৰ সেৱা কৰে, যি পেছাদাৰী আৰু সেৱা "
      "গ্ৰহণকাৰীৰ যোৰ ৰাখে। Court, judge আৰু case কামৰ পৰিৱেশ আৰু বিষয়, সেৱা গ্ৰহণকাৰী "
      "নহয়। "
      "পৰীক্ষা: 'Doctor : Patient :: Lawyer : Client।'"),
 30: ("An author creates a book, so a composer creates music, which keeps the creator and the work. A "
      "song, a poem and a drama are works of other creators or smaller pieces, so they do not answer the "
      "composer's own creation. Check: 'Author : Book :: Composer : Music.'",
      "লেখকে কিতাপ সৃষ্টি কৰে, সেয়ে সুৰকাৰে সংগীত সৃষ্টি কৰে, যি স্ৰষ্টা আৰু সৃষ্টিৰ যোৰ "
      "ৰাখে। Song, poem আৰু drama আন স্ৰষ্টাৰ সৃষ্টি বা সৰু অংশ, সেয়ে সুৰকাৰৰ নিজৰ সৃষ্টিৰ "
      "উত্তৰ নহয়। "
      "পৰীক্ষা: 'Author : Book :: Composer : Music।'"),
 31: ("A seed grows into a tree, so an egg hatches into a bird, which keeps the beginning and the living "
      "thing it becomes. Nest, feather and wing are parts or the home of a bird, not what the egg "
      "becomes. Check: 'Seed : Tree :: Egg : Bird.'",
      "গুটিয়ে গছলৈ বাঢ়ে, সেয়ে কণীৰপৰা চৰাই ওলায়, যি আৰম্ভণি আৰু তাৰপৰা হোৱা জীৱৰ যোৰ "
      "ৰাখে। Nest, feather আৰু wing চৰাইৰ অংশ বা বাসস্থান, কণীৰপৰা হোৱা জীৱ নহয়। "
      "পৰীক্ষা: 'Seed : Tree :: Egg : Bird।'"),
 32: ("Milk comes from a cow, so wool comes from a sheep, which keeps the product and the animal that "
      "yields it. A goat, silk and cotton are other animals or other fibres, so none is the source of "
      "wool. Check: 'Milk : Cow :: Wool : Sheep.'",
      "গাখীৰ গৰুৰপৰা আহে, সেয়ে ঊণ মেৰৰপৰা আহে, যি উৎপাদ আৰু উৎপাদন কৰা জীৱৰ যোৰ ৰাখে। "
      "Goat, silk আৰু cotton আন জীৱ বা আন আঁহ, সেয়ে এটাও ঊণৰ উৎস নহয়। "
      "পৰীক্ষা: 'Milk : Cow :: Wool : Sheep।'"),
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
