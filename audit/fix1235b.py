#!/usr/bin/env python3
"""Batch 1235 part B, RRB NTPC odd one out: rows 15-30.

Row 19 was rebuilt: the old list KL, MN, OP, QR, ST, UV, WX held no outsider, because ST is also a pair
of consecutive letters, so the key ST was wrong. The new list puts SU in the same place, and the key stays
at option A.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/classification-odd-one-out/question-001.json'

REBUILD = {
 19: dict(
   q_en="Which pair is not made of consecutive letters: KL, MN, OP, QR, SU, UV, WX",
   q_as="কোনটো যোৰ পৰস্পৰ লগা আখৰৰ নহয়: KL, MN, OP, QR, SU, UV, WX",
   opts_en=["SU", "KL", "OP", "UV"],
   opts_as=["SU", "KL", "OP", "UV"],
   correct=0),
}

EXPL = {
 15: ("Five letters are vowels, because A, E, I, O and U all sound without a consonant, while B is a "
      "consonant. That makes B the letter that does not match the group. "
      "Check: 'B is the odd one out.'",
      "পাঁচটা আখৰ স্বৰবৰ্ণ, কাৰণ A, E, I, O আৰু U ব্যাঞ্জনৰ সহায় নোহোৱাকৈ উচ্চাৰিত হয়, "
      "আনহাতে B ব্যঞ্জন। সেয়ে B গোটত নিমিলে। "
      "পৰীক্ষা: 'B পৃথক আখৰ।'"),
 16: ("Four groups step two letters between members, because ACE, BDF, GIK and MOQ each skip one letter, "
      "while XYZ holds three letters in a row. That makes XYZ unlike the others. "
      "Check: 'XYZ is the odd one out.'",
      "চাৰিটা গোটৰ আখৰবোৰৰ মাজত দুটা আখৰৰ ব্যৱধান, কাৰণ ACE, BDF, GIK আৰু MOQ ৰ "
      "প্ৰতিটোৱে এটা আখৰ এৰি যায়, আনহাতে XYZ ত তিনি আখৰ একে লানি। সেয়ে XYZ পৃথক। "
      "পৰীক্ষা: 'XYZ পৃথক গোট।'"),
 17: ("Every letter except one is three places after the letter before it, because C to F, F to I, I to L "
      "and L to O each cover three places, so O should be followed by R and not S. That makes S the "
      "breaker. Check: 'S is the odd one out.'",
      "এটাৰ বাহিৰে প্ৰতিটো আখৰ আগৰটোৰ তিনি ঠাই পিছত, কাৰণ C ৰপৰা F, F ৰপৰা I, I ৰপৰা L "
      "আৰু L ৰপৰা O লৈ প্ৰতিবাৰে তিনিটা ঠাই, সেয়ে O ৰ পিছত R হ'ব লাগে, S নহয়। সেয়ে S "
      "আৰ্হি ভাঙে। "
      "পৰীক্ষা: 'S পৃথক আখৰ।'"),
 18: ("The gaps double each time, because A to B is one, B to D is two, D to H is four and H to P is "
      "eight, so P should be followed by E after a gap of sixteen and not by Z. That makes Z the "
      "outsider. Check: 'Z is the odd one out.'",
      "ব্যৱধান প্ৰতিবাৰে দুগুণ হয়, কাৰণ A ৰপৰা B এটা, B ৰপৰা D দুটা, D ৰপৰা H চাৰিটা আৰু "
      "H ৰপৰা P আঠটা, সেয়ে P ৰ পিছত ষোল্লৰ ব্যৱধানত E হ'ব লাগে, Z নহয়। সেয়ে Z পৃথক। "
      "পৰীক্ষা: 'Z পৃথক আখৰ।'"),
 19: ("Every pair holds two consecutive letters, because KL, MN, OP, QR, UV and WX each step by one, while "
      "SU skips T. That leaves SU as the pair that is not a mirror of the rest. "
      "Check: 'SU is the odd one out.'",
      "প্ৰতিটো যোৰত দুটা পৰস্পৰ লগা আখৰ, কাৰণ KL, MN, OP, QR, UV আৰু WX ৰ প্ৰতিটোৱে "
      "এটা খোজ লয়, আনহাতে SU য়ে T এৰি যায়। সেয়ে SU বাকীবোৰৰ দৰে নহয়। "
      "পৰীক্ষা: 'SU পৃথক যোৰ।'"),
 20: ("Five letters stand at odd places in the alphabet, because E, G, I, K and M are the fifth, seventh, "
      "ninth, eleventh and thirteenth letters, while N is the fourteenth. That makes N the outsider. "
      "Check: 'N is the odd one out.'",
      "পাঁচটা আখৰ বৰ্ণমালাৰ অযুগ্ম স্থানত, কাৰণ E, G, I, K আৰু M ক্ৰমে পঞ্চম, সপ্তম, নৱম, "
      "একাদশ আৰু ত্ৰয়োদশ আখৰ, আনহাতে N চতুৰ্দশ। সেয়ে N পৃথক। "
      "পৰীক্ষা: 'N পৃথক আখৰ।'"),
 21: ("Three words name animals, because the dog, the cat and the cow are animals, while the rose is a "
      "plant. That makes the rose the outsider of the family. "
      "Check: 'Rose is the odd one out.'",
      "তিনিটা শব্দই প্ৰাণী বুজায়, কাৰণ কুকুৰ, মেকুৰী আৰু গৰু প্ৰাণী, আনহাতে গোলাপ এটা উদ্ভিদ। "
      "সেয়ে গোলাপ পৰিয়ালৰ বাহিৰত। "
      "পৰীক্ষা: 'Rose পৃথক শব্দ।'"),
 22: ("An apple, a banana and a mango are fruits that come from a flower and hold seed, while a potato is "
      "an underground stem. That makes the potato the item that is not a fruit. "
      "Check: 'Potato is the odd one out.'",
      "আপেল, কল আৰু আম ফুলৰপৰা হোৱা আৰু গুটি থকা ফল, আনহাতে আলু মাটিৰ তলৰ কাণ্ড। সেয়ে আলু "
      "ফল নহয়। "
      "পৰীক্ষা: 'Potato পৃথক শব্দ।'"),
 23: ("A crow, a sparrow and a parrot are birds with feathers and wings, while a lion is a mammal. That "
      "makes the lion the word that does not belong. Check: 'Lion is the odd one out.'",
      "কাউৰী, চৰাই আৰু ভাটৌ পাখি আৰু ডেউকা থকা চৰাই, আনহাতে সিংহ এটা স্তন্যপায়ী। সেয়ে সিংহ "
      "নিমিলে। "
      "পৰীক্ষা: 'Lion পৃথক শব্দ।'"),
 24: ("A rose, a lotus and a lily are flowers, while a mango is the fruit of a tree. That makes the mango "
      "the name that is not a flower. Check: 'Mango is the odd one out.'",
      "গোলাপ, পদুম আৰু বিলি ফুল, আনহাতে আম গছৰ ফল। সেয়ে আম ফুল নহয়। "
      "পৰীক্ষা: 'Mango পৃথক শব্দ।'"),
 25: ("Red, blue and green are colours of the spectrum, while a chair is a piece of furniture. That makes "
      "the chair the word that is not a colour. Check: 'Chair is the odd one out.'",
      "ৰঙা, নীলা আৰু সেউজীয়া বৰ্ণালীৰ ৰং, আনহাতে চকী এটা আচবাব। সেয়ে চকী ৰং নহয়। "
      "পৰীক্ষা: 'Chair পৃথক শব্দ।'"),
 26: ("Monday, Tuesday and Friday are days of the week, while January is a month. That makes January the "
      "name that does not belong with the days. Check: 'January is the odd one out.'",
      "সোমবাৰ, মঙ্গলবাৰ আৰু শুক্ৰবাৰ সপ্তাহৰ দিন, আনহাতে জানুৱাৰী এটা মাহ। সেয়ে জানুৱাৰী "
      "দিনৰ লগত নিমিলে। "
      "পৰীক্ষা: 'January পৃথক শব্দ।'"),
 27: ("March, April and June are months of the year, while Sunday is a day of the week. That makes Sunday "
      "the name that is not a month. Check: 'Sunday is the odd one out.'",
      "মাৰ্চ, এপ্ৰিল আৰু জুন বছৰৰ মাহ, আনহাতে দেওবাৰ সপ্তাহৰ দিন। সেয়ে দেওবাৰ মাহ নহয়। "
      "পৰীক্ষা: 'Sunday পৃথক শব্দ।'"),
 28: ("A square, a rectangle and a rhombus are quadrilaterals with four straight sides, while a circle has "
      "a curved edge and no straight side. That makes the circle the odd shape. "
      "Check: 'Circle is the odd one out.'",
      "বৰ্গ, আয়ত আৰু ৰম্বাছ চাৰিটা পোন বাহু থকা চতুৰ্ভুজ, আনহাতে বৃত্তৰ বাহু বক্ৰ আৰু "
      "পোন বাহু নাই। সেয়ে বৃত্ত পৃথক। "
      "পৰীক্ষা: 'Circle পৃথক শব্দ।'"),
 29: ("Gold, silver and copper are metals that conduct and shine, while wood is a plant material. That "
      "makes wood the material that is not a metal. Check: 'Wood is the odd one out.'",
      "সোণ, ৰূপ আৰু তাম পৰিবাহী আৰু চিকমিলীয়া ধাতু, আনহাতে কাঠ উদ্ভিদৰ সামগ্ৰী। সেয়ে কাঠ "
      "ধাতু নহয়। "
      "পৰীক্ষা: 'Wood পৃথক শব্দ।'"),
 30: ("The eye, the ear and the nose are sense organs that carry a message to the brain, while the lung "
      "exchanges gases and is not a sense organ. That makes the lung the outsider. "
      "Check: 'Lung is the odd one out.'",
      "চকু, কাণ আৰু নাক মগজুলৈ বাৰ্তা নিয়া ইন্দ্ৰিয় অংগ, আনহাতে ফুসফুসে গেছ বিনিময় কৰে আৰু "
      "ইন্দ্ৰিয় অংগ নহয়। সেয়ে ফুসফুস পৃথক। "
      "পৰীক্ষা: 'Lung পৃথক শব্দ।'"),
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
    print(f'part B rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
