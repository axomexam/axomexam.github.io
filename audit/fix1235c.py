#!/usr/bin/env python3
"""Batch 1235 part C, RRB NTPC odd one out: rows 31-47 (category words and the closing number sets)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/classification-odd-one-out/question-001.json'

EXPL = {
 31: ("The rupee, the dollar and the yen are currencies, while India is a country that issues the rupee. "
      "That makes India the name that is not a currency. Check: 'India is the odd one out.'",
      "ৰুপি, ডলাৰ আৰু য়েন মুদ্ৰা, আনহাতে ভাৰত এটা দেশ যি ৰুপি চলায়। সেয়ে ভাৰত মুদ্ৰা নহয়। "
      "পৰীক্ষা: 'India পৃথক শব্দ।'"),
 32: ("Cricket, hockey and football are played on an open ground, while chess is played indoors on a "
      "board. That makes chess the game that is not played outdoors. "
      "Check: 'Chess is the odd one out.'",
      "ক্ৰিকেট, হকী আৰু ফুটবল মুকলি পথাৰত খেলা হয়, আনহাতে দবা ঘৰৰ ভিতৰত বৰ্ডত খেলা হয়। "
      "সেয়ে দবা বাহিৰত খেলা নহয়। "
      "পৰীক্ষা: 'Chess পৃথক শব্দ।'"),
 33: ("A teacher, a doctor and an engineer are professions, while a farm is a place where the work is "
      "done. That makes the farm the word that names a place rather than a profession. "
      "Check: 'Farm is the odd one out.'",
      "শিক্ষক, ডাক্তৰ আৰু অভিযন্তা পেছা, আনহাতে খেতি-পথাৰ কাম কৰা ঠাই। সেয়ে পথাৰ পেছা নহয়, "
      "ঠাই। "
      "পৰীক্ষা: 'Farm পৃথক শব্দ।'"),
 34: ("Assam, Kerala and Nagaland are states, while Dispur is the capital city of Assam. That makes "
      "Dispur the name that is not a state. Check: 'Dispur is the odd one out.'",
      "অসম, কেৰালা আৰু নাগালেণ্ড ৰাজ্য, আনহাতে দিছপুৰ অসমৰ ৰাজধানী চহৰ। সেয়ে দিছপুৰ ৰাজ্য "
      "নহয়। "
      "পৰীক্ষা: 'Dispur পৃথক শব্দ।'"),
 35: ("Milk, curd and butter come from milk and are dairy products, while rice is a cereal grain. That "
      "makes rice the item that is not a dairy product. Check: 'Rice is the odd one out.'",
      "গাখীৰ, দৈ আৰু মাখন গাখীৰৰপৰা হোৱা দুগ্ধজাত সামগ্ৰী, আনহাতে চাউল এটা ধান্য। সেয়ে চাউল "
      "দুগ্ধজাত নহয়। "
      "পৰীক্ষা: 'Rice পৃথক শব্দ।'"),
 36: ("A chair, a table and a bed are pieces of furniture, while a shirt is an article of clothing. That "
      "makes the shirt the word that is not furniture. Check: 'Shirt is the odd one out.'",
      "চকী, মেজ আৰু বিছনা আচবাব, আনহাতে চোলা পৰিধানৰ বস্তু। সেয়ে চোলা আচবাব নহয়। "
      "পৰীক্ষা: 'Shirt পৃথক শব্দ।'"),
 37: ("The neem, the banyan and the peepal are grown mainly for shade, while the mango is grown mainly for "
      "its fruit. That makes the mango the exception in this list. "
      "Check: 'Mango is the odd one out.'",
      "নিম, বৰগছ আৰু আঁহত মূলতঃ ছাঁৰ বাবে ৰোৱা হয়, আনহাতে আম গছ মূলতঃ ফলৰ বাবে। সেয়ে এই "
      "তালিকাত আম ব্যতিক্ৰম। "
      "পৰীক্ষা: 'Mango পৃথক শব্দ।'"),
 38: ("The kidney, the liver and the heart sit inside the body, while the tongue lies in the mouth and is "
      "an external structure. That makes the tongue the one that is not an internal organ. "
      "Check: 'Tongue is the odd one out.'",
      "বৃক্ক, যকৃত আৰু হৃদয় শৰীৰৰ ভিতৰত থাকে, আনহাতে জিভা মুখত থাকে আৰু বাহিৰা গঠন। সেয়ে "
      "জিভা ভিতৰৰ অংগ নহয়। "
      "পৰীক্ষা: 'Tongue পৃথক শব্দ।'"),
 39: ("The sun, the moon and the earth are single bodies, while a star is a whole class of bodies that "
      "shine by themselves. That makes the star the name that refers to a class. "
      "Check: 'Star is the odd one out.'",
      "সূৰ্য, চন্দ্ৰ আৰু পৃথিৱী এটা এটা নিৰ্দিষ্ট জ্যোতিষ্ক, আনহাতে তৰা নিজে জিলিকা জ্যোতিষ্কৰ "
      "সমগ্ৰ শ্ৰেণী। সেয়ে তৰা শ্ৰেণী বুজায়। "
      "পৰীক্ষা: 'Star পৃথক শব্দ।'"),
 40: ("A pen, a pencil and an eraser are tools used for writing or correcting, while paper is the surface "
      "written on. That makes paper the item that is not a writing tool. "
      "Check: 'Paper is the odd one out.'",
      "কলম, পেঞ্চিল আৰু ৰবৰ লিখা বা শুধৰণিৰ সঁজুলি, আনহাতে কাগজ লিখা পৃষ্ঠ। সেয়ে কাগজ লিখাৰ "
      "সঁজুলি নহয়। "
      "পৰীক্ষা: 'Paper পৃথক শব্দ।'"),
 41: ("Wheat, rice and maize are cereal grains, while an apple is a fruit. That makes the apple the item "
      "that is not a cereal. Check: 'Apple is the odd one out.'",
      "ঘেঁহু, চাউল আৰু মাকৈ ধান্য, আনহাতে আপেল এটা ফল। সেয়ে আপেল ধান্য নহয়। "
      "পৰীক্ষা: 'Apple পৃথক শব্দ।'"),
 42: ("The lion, the tiger and the leopard eat flesh, while the cow eats grass and is a herbivore. That "
      "makes the cow the animal that does not eat flesh. Check: 'Cow is the odd one out.'",
      "সিংহ, বাঘ আৰু নাহৰফুটুকীয়ে মাংস খায়, আনহাতে গৰুৱে ঘাঁহ খায় আৰু শাকাহাৰী। সেয়ে গৰু "
      "মাংস নাখায়। "
      "পৰীক্ষা: 'Cow পৃথক শব্দ।'"),
 43: ("A bus, a car and a train run on land, while an aeroplane flies through the air. That makes the "
      "aeroplane the vehicle that does not run on land. Check: 'Aeroplane is the odd one out.'",
      "বাছ, গাড়ী আৰু ৰে'ল স্থলত চলে, আনহাতে বিমান বতাহত উৰে। সেয়ে বিমান স্থলত নচলে। "
      "পৰীক্ষা: 'Aeroplane পৃথক শব্দ।'"),
 44: ("Kolkata, Chennai and Mumbai are cities, while Bengal is a region that holds cities and states. "
      "That makes Bengal the name that is not a city. Check: 'Bengal is the odd one out.'",
      "কলকাতা, চেন্নাই আৰু মুম্বাই চহৰ, আনহাতে বংগ এটা অঞ্চল য'ত চহৰ আৰু ৰাজ্য থাকে। সেয়ে "
      "বংগ চহৰ নহয়। "
      "পৰীক্ষা: 'Bengal পৃথক শব্দ।'"),
 45: ("The parrot, the pigeon and the peacock are birds with feathers, while a bat is a mammal with fur. "
      "That makes the bat the animal that is not a bird. Check: 'Bat is the odd one out.'",
      "ভাটৌ, পাৰ আৰু ময়ূৰ পাখি থকা চৰাই, আনহাতে বাদুলি নোম থকা স্তন্যপায়ী। সেয়ে বাদুলি "
      "চৰাই নহয়। "
      "পৰীক্ষা: 'Bat পৃথক শব্দ।'"),
 46: ("A guitar, a flute and a drum make music, while a brush is a tool for painting. That makes the brush "
      "the item that is not a musical instrument. Check: 'Brush is the odd one out.'",
      "গীটাৰ, বাঁহী আৰু ঢোল সংগীত তোলে, আনহাতে ব্ৰাছ চিত্ৰ আঁকাৰ সঁজুলি। সেয়ে ব্ৰাশ বাদ্যযন্ত্ৰ "
      "নহয়। "
      "পৰীক্ষা: 'Brush পৃথক শব্দ।'"),
 47: ("Four values are even, because 2, 4, 6 and 8 divide by 2, while 9 is odd. That makes 9 the value "
      "that does not match the others. Check: '9 is the odd one out.'",
      "চাৰিটা মান যুগ্ম, কাৰণ 2, 4, 6 আৰু 8 ক 2 য়ে হৰণ কৰে, আনহাতে 9 অযুগ্ম। সেয়ে 9 "
      "বাকীবোৰৰ লগত নিমিলে। "
      "পৰীক্ষা: '9 পৃথক সংখ্যা।'"),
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
