#!/usr/bin/env python3
"""Batch 1234 part D, RRB NTPC analogy: rows 49-64 (young, synonyms, organ function and Indian pairs)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/analogy/question-001.json'

EXPL = {
 49: ("A calf is the young of a cow, so a puppy is the young of a dog, which keeps the young and adult "
      "pair. A cat, a goat and a fox have kittens, kids and cubs, so none of them is the parent of a "
      "puppy. Check: 'Calf : Cow :: Puppy : Dog.'",
      "Calf গৰুৰ পোৱালি, সেয়ে puppy কুকুৰৰ পোৱালি, যি পোৱালি আৰু প্ৰাপ্তবয়স্কৰ যোৰ ৰাখে। "
      "Cat, goat আৰু fox ৰ পোৱালি ক্ৰমে kitten, kid আৰু cub, সেয়ে এটাও puppy ৰ অভিভাৱক "
      "নহয়। "
      "পৰীক্ষা: 'Calf : Cow :: Puppy : Dog।'"),
 50: ("Astonish and amaze carry the same meaning, so begin pairs with start, which is its synonym. End, "
      "stop and delay are near opposites or different ideas, so none of them means the same as begin. "
      "Check: 'Astonish : Amaze :: Begin : Start.'",
      "Astonish আৰু amaze ৰ অৰ্থ একে, সেয়ে begin ৰ যোৰ start, যি ইয়াৰ সমাৰ্থক। End, stop আৰু "
      "delay ওলোটা বা বেলেগ ধাৰণা, সেয়ে এটাও begin ৰ সমান অৰ্থ নিদিয়ে। "
      "পৰীক্ষা: 'Astonish : Amaze :: Begin : Start।'"),
 51: ("The heart pumps blood, so the lung respires, which is the work the organ does. Digest, filter and "
      "pump belong to the stomach, the kidney and the heart, so none of them is the work of the lung. "
      "Check: 'Heart : Pump :: Lung : Respire.'",
      "হৃদয়ে ৰক্ত পাম্প কৰে, সেয়ে ফুসফুসে শ্বাস লয়, যি অংগটোৰ কাম। Digest, filter আৰু pump "
      "ক্ৰমে পেট, বৃক্ক আৰু হৃদয়ৰ, সেয়ে এটাও ফুসফুসৰ কাম নহয়। "
      "পৰীক্ষা: 'Heart : Pump :: Lung : Respire।'"),
 52: ("Electricity travels through a wire, so water travels through a pipe, which is the channel of the "
      "same kind. A tap, a bucket and a well hold or release water but are not the channel it flows "
      "through. Check: 'Electricity : Wire :: Water : Pipe.'",
      "বিদ্যুৎ তাৰৰ মাজেৰে যায়, সেয়ে পানী নলীৰ মাজেৰে যায়, যি একে ধৰণৰ পথ। Tap, bucket আৰু "
      "well পানী ধৰি ৰাখে বা এৰি দিয়ে, কিন্তু পানী যোৱা পথ নহয়। "
      "পৰীক্ষা: 'Electricity : Wire :: Water : Pipe।'"),
 53: ("A page is one unit of a book, so a brick is one unit of a wall, which keeps the part and the "
      "whole. Cement, a house and sand are a material, a larger whole and a material, so none of them "
      "stands to a brick as a page stands to a book. Check: 'Page : Book :: Brick : Wall.'",
      "পৃষ্ঠা কিতাপৰ এটা একক, সেয়ে ইটা দেৱালৰ এটা একক, যি অংশ আৰু সমগ্ৰৰ যোৰ ৰাখে। Cement, "
      "house আৰু sand ক্ৰমে সামগ্ৰী, ডাঙৰ সমগ্ৰ আৰু সামগ্ৰী, সেয়ে এটাও ইটাৰ লগত পৃষ্ঠা-কিতাপৰ "
      "সম্পৰ্ক ৰখা নাই। "
      "পৰীক্ষা: 'Page : Book :: Brick : Wall।'"),
 54: ("A metre measures length, so a litre measures volume, which is the quantity the unit measures. "
      "Weight, area and density are measured by a kilogram, a square metre and a density unit, so none "
      "of them is what a litre measures. Check: 'Meter : Length :: Litre : Volume.'",
      "মিটাৰে দৈৰ্ঘ্য জোখে, সেয়ে লিটাৰে আয়তন জোখে, যি এককটোৱে জোখা পৰিমাণ। Weight, area আৰু "
      "density ক্ৰমে কিল'গ্ৰাম, বৰ্গমিটাৰ আৰু ঘনত্বৰ এককে জোখে, সেয়ে এটাও লিটাৰে জোখা "
      "বস্তু নহয়। "
      "পৰীক্ষা: 'Meter : Length :: Litre : Volume।'"),
 55: ("Cricket is played with a bat, so hockey is played with a stick, which is the matching equipment. "
      "A ball, a net and a goal belong to the game but are not the implement the player holds, so none "
      "of them answers the pair. Check: 'Cricket : Bat :: Hockey : Stick.'",
      "ক্ৰিকেট বেটেৰে খেলা হয়, সেয়ে হকী ষ্টিকেৰে খেলা হয়, যি মিল থকা সঁজুলি। Ball, net আৰু "
      "goal খেলৰ অংশ কিন্তু খেলুৱৈয়ে ধৰা সঁজুলি নহয়, সেয়ে এটাও যোৰটোৰ উত্তৰ নহয়। "
      "পৰীক্ষা: 'Cricket : Bat :: Hockey : Stick।'"),
 56: ("Early and late are opposites, so always pairs with never, which is its opposite. Often, sometimes "
      "and usually sit between the two extremes, so none of them is the opposite of always. "
      "Check: 'Early : Late :: Always : Never.'",
      "Early আৰু late ওলোটা, সেয়ে always ৰ যোৰ never, যি ইয়াৰ ওলোটা। Often, sometimes আৰু "
      "usually দুয়ো চৰমৰ মাজত থাকে, সেয়ে এটাও always ৰ ওলোটা নহয়। "
      "পৰীক্ষা: 'Early : Late :: Always : Never।'"),
 57: ("Bihu is the festival of Assam, so Pongal is the festival of Tamil Nadu, which keeps the festival "
      "and the state. Kerala, Punjab and Bengal have Onam, Baisakhi and Durga Puja, so none of them is "
      "the home of Pongal. Check: 'Bihu : Assam :: Pongal : Tamil Nadu.'",
      "বিহু অসমৰ উৎসৱ, সেয়ে পংগল তামিলনাডুৰ উৎসৱ, যি উৎসৱ আৰু ৰাজ্যৰ যোৰ ৰাখে। Kerala, "
      "Punjab আৰু Bengal ত ক্ৰমে ওণম, বৈশাখী আৰু দুৰ্গা পূজা হয়, সেয়ে এটাও পংগলৰ "
      "ঘৰ নহয়। "
      "পৰীক্ষা: 'Bihu : Assam :: Pongal : Tamil Nadu।'"),
 58: ("The Brahmaputra is the river of Assam, so the Ganga is the river of Uttar Pradesh among the "
      "choices, which keeps the river and the state. Kerala, Odisha and Gujarat are served by other "
      "rivers, so none of them fits the pair. Check: 'Brahmaputra : Assam :: Ganga : Uttar Pradesh.'",
      "ব্ৰহ্মপুত্ৰ অসমৰ নদী, সেয়ে গংগা উত্তৰ প্ৰদেশৰ নদী, যি নদী আৰু ৰাজ্যৰ যোৰ ৰাখে। "
      "Kerala, Odisha আৰু Gujarat ত আন নদী আছে, সেয়ে এটাও যোৰটোত নাখায়। "
      "পৰীক্ষা: 'Brahmaputra : Assam :: Ganga : Uttar Pradesh।'"),
 59: ("Kaziranga is known for the rhinoceros, so Gir is known for the lion, which keeps the park and the "
      "animal it protects. Tiger, elephant and deer are the animals of other parks, so none of them is "
      "the fame of Gir. Check: 'Kaziranga : Rhinoceros :: Gir : Lion.'",
      "কাজিৰঙা গঁড়ৰ বাবে জনাজাত, সেয়ে গীৰ সিংহৰ বাবে জনাজাত, যি উদ্যান আৰু ইয়াৰ সুৰক্ষিত "
      "প্ৰাণীৰ যোৰ ৰাখে। Tiger, elephant আৰু deer আন উদ্যানৰ প্ৰাণী, সেয়ে এটাও গীৰৰ "
      "পৰিচয় নহয়। "
      "পৰীক্ষা: 'Kaziranga : Rhinoceros :: Gir : Lion।'"),
 60: ("A doctor reaches a diagnosis, so a judge reaches a judgement, which is the decision of the "
      "profession. Crime, police and law are the subject matter and the setting, so none of them is what "
      "the judge delivers. Check: 'Doctor : Diagnosis :: Judge : Judgement.'",
      "ডাক্তৰে ৰোগ নিৰ্ণয়ত উপনীত হয়, সেয়ে বিচাৰকে ৰায়ত উপনীত হয়, যি পেছাৰ সিদ্ধান্ত। "
      "Crime, police আৰু law বিষয়বস্তু আৰু পৰিৱেশ, সেয়ে এটাও বিচাৰকে দিয়া বস্তু নহয়। "
      "পৰীক্ষা: 'Doctor : Diagnosis :: Judge : Judgement।'"),
 61: ("Flour is made from wheat, so sugar is made from sugarcane, which keeps the product and the raw "
      "material. Salt, jaggery and honey are products or sweeteners from other sources, so none of them "
      "is what sugar is made from. Check: 'Flour : Wheat :: Sugar : Sugarcane.'",
      "ঘেঁহুৰপৰা ময়দা হয়, সেয়ে কুঁহিয়াৰৰপৰা চেনি হয়, যি উৎপাদ আৰু কেঁচা সামগ্ৰীৰ যোৰ "
      "ৰাখে। Salt, jaggery আৰু honey আন উৎসৰ উৎপাদ বা মিঠাই, সেয়ে এটাও চেনি বনোৱা "
      "সামগ্ৰী নহয়। "
      "পৰীক্ষা: 'Flour : Wheat :: Sugar : Sugarcane।'"),
 62: ("Famine is the shortage of food, so flood is the excess of water, which keeps the disaster and what "
      "it brings. Shelter, clothes and medicine are the relief needed after a flood, not what a flood "
      "is. Check: 'Famine : Food :: Flood : Water.'",
      "দুৰ্ভিক্ষ খাদ্যৰ অভাৱ, সেয়ে বান পানীৰ আধিক্য, যি দুৰ্যোগ আৰু সি অনা বস্তুৰ যোৰ ৰাখে। "
      "Shelter, clothes আৰু medicine বানৰ পিছত লগা সাহায্য, বান কি তাক নকয়। "
      "পৰীক্ষা: 'Famine : Food :: Flood : Water।'"),
 63: ("Astronomy is the study of stars, so geology is the study of rocks, which is the subject of that "
      "science. Plants, animals and numbers belong to botany, zoology and mathematics, so none of them "
      "is the subject of geology. Check: 'Astronomy : Stars :: Geology : Rocks.'",
      "জ্যোতিৰ্বিজ্ঞান তৰাৰ অধ্যয়ন, সেয়ে ভূতত্ত্ব শিলৰ অধ্যয়ন, যি সেই বিজ্ঞানৰ বিষয়। Plants, "
      "animals আৰু numbers ক্ৰমে উদ্ভিদবিজ্ঞান, প্ৰাণীবিজ্ঞান আৰু গণিতৰ, সেয়ে এটাও ভূতত্ত্বৰ "
      "বিষয় নহয়। "
      "পৰীক্ষা: 'Astronomy : Stars :: Geology : Rocks।'"),
 64: ("A square has four sides, so a triangle has three, which keeps the shape and its number of sides. "
      "A circle, a line and an angle are other figures or a part of one, so none of them answers three. "
      "Check: 'Four : Square :: Three : Triangle.'",
      "বৰ্গৰ চাৰিটা বাহু, সেয়ে ত্ৰিভুজৰ তিনি, যি আকৃতি আৰু তাৰ বাহুসংখ্যাৰ যোৰ ৰাখে। Circle, "
      "line আৰু angle আন আকৃতি বা তাৰ অংশ, সেয়ে এটাও তিনিটাৰ উত্তৰ নহয়। "
      "পৰীক্ষা: 'Four : Square :: Three : Triangle।'"),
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
