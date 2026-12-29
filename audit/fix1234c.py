#!/usr/bin/env python3
"""Batch 1234 part C, RRB NTPC analogy: rows 33-48 (organ, worker, place and product analogies)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/analogy/question-001.json'

EXPL = {
 33: ("The eye is the organ of sight, so the ear is the organ of hearing, which is the sense it serves. "
      "Smell, taste and touch belong to the nose, the tongue and the skin, so none of them is the work "
      "of the ear. Check: 'Eye : See :: Ear : Hear.'",
      "চকু দৰ্শনৰ অংগ, সেয়ে কাণ শ্ৰৱণৰ অংগ, যি ইয়াৰ ইন্দ্ৰিয়। Smell, taste আৰু touch "
      "ক্ৰমে নাক, জিভা আৰু ছালৰ কাম, সেয়ে এটাও কাণৰ কাম নহয়। "
      "পৰীক্ষা: 'Eye : See :: Ear : Hear।'"),
 34: ("A teacher works in a school, so a farmer works in a field, which is the place of the work. A "
      "market, a village and a house are not where the farmer does the farming, so none of them fits "
      "the relation. Check: 'Teacher : School :: Farmer : Field.'",
      "শিক্ষকে বিদ্যালয়ত কাম কৰে, সেয়ে কৃষকে পথাৰত কাম কৰে, যি কামৰ ঠাই। Market, village "
      "আৰু house কৃষকে খেতি কৰা ঠাই নহয়, সেয়ে এটাও সম্পৰ্কত নাখায়। "
      "পৰীক্ষা: 'Teacher : School :: Farmer : Field।'"),
 35: ("A thermometer measures temperature, so a barometer measures pressure, which is what the "
      "instrument reads. Humidity, rainfall and wind are read by a hygrometer, a rain gauge and an "
      "anemometer, so none of them is the barometer's reading. "
      "Check: 'Thermometer : Temperature :: Barometer : Pressure.'",
      "থাৰ্ম'মিটাৰে উষ্ণতা জোখে, সেয়ে বাৰ'মিটাৰে চাপ জোখে, যি যন্ত্ৰটোৱে পঢ়ে। Humidity, "
      "rainfall আৰু wind ক্ৰমে হাইগ্ৰ'মিটাৰ, ৰেইন গজ আৰু এনিম'মিটাৰে জোখে, সেয়ে এটাও "
      "বাৰ'মিটাৰৰ পাঠ নহয়। "
      "পৰীক্ষা: 'Thermometer : Temperature :: Barometer : Pressure।'"),
 36: ("Delhi is the capital of India, so Tokyo is the capital of Japan, which is the same relation. Osaka "
      "and Kyoto are large Japanese cities but not the capital, and Beijing is the capital of China. "
      "Check: 'India : Delhi :: Japan : Tokyo.'",
      "দিল্লী ভাৰতৰ ৰাজধানী, সেয়ে টকিঅ' জাপানৰ ৰাজধানী, যি একে সম্পৰ্ক। Osaka আৰু Kyoto "
      "জাপানৰ ডাঙৰ চহৰ কিন্তু ৰাজধানী নহয়, আৰু Beijing চীনৰ ৰাজধানী। "
      "পৰীক্ষা: 'India : Delhi :: Japan : Tokyo।'"),
 37: ("Dispur is the capital of Assam, so Shillong is the capital of Meghalaya, which keeps the state and "
      "capital pair. Guwahati, Imphal and Aizawl are cities of Assam, Manipur and Mizoram, so none is "
      "the capital of Meghalaya. Check: 'Assam : Dispur :: Meghalaya : Shillong.'",
      "দিছপুৰ অসমৰ ৰাজধানী, সেয়ে শ্বিলং মেঘালয়ৰ ৰাজধানী, যি ৰাজ্য আৰু ৰাজধানীৰ যোৰ ৰাখে। "
      "Guwahati, Imphal আৰু Aizawl ক্ৰমে অসম, মণিপুৰ আৰু মিজোৰামৰ চহৰ, সেয়ে এটাও "
      "মেঘালয়ৰ ৰাজধানী নহয়। "
      "পৰীক্ষা: 'Assam : Dispur :: Meghalaya : Shillong।'"),
 38: ("A tiger eats flesh, so it is a carnivore, while a cow eats plants, so it is a herbivore, which is "
      "the same feeding class. Omnivore, carnivore and insectivore describe other diets, so none "
      "matches the cow. Check: 'Tiger : Carnivore :: Cow : Herbivore.'",
      "বাঘে মাংস খায়, সেয়ে সি মাংসাহাৰী, আনহাতে গৰুৱে গছ খায়, সেয়ে সি শাকাহাৰী, যি একে "
      "খাদ্য শ্ৰেণী। Omnivore, carnivore আৰু insectivore আন খাদ্যাভ্যাস বুজায়, সেয়ে এটাও "
      "গৰুৰ লগত নিমিলে। "
      "পৰীক্ষা: 'Tiger : Carnivore :: Cow : Herbivore।'"),
 39: ("A man stands on a foot, so a horse stands on a hoof, which is the matching limb for the animal. A "
      "bird, a fish and a snake do not stand on hooves, so none of them pairs with hoof. "
      "Check: 'Foot : Man :: Hoof : Horse.'",
      "মানুহে ভৰিত থিয় হয়, সেয়ে ঘোঁৰাই খুৰাত থিয় হয়, যি প্ৰাণীটোৰ মিল থকা অংগ। Bird, fish "
      "আৰু snake য়ে খুৰাত থিয় নহয়, সেয়ে এটাও খুৰাৰ লগত নিমিলে। "
      "পৰীক্ষা: 'Foot : Man :: Hoof : Horse।'"),
 40: ("A painter works on a canvas, so a sculptor works on stone, which is the material of the work. "
      "Colour, brush and frame belong to painting, so none of them is what the sculptor carves. "
      "Check: 'Painter : Canvas :: Sculptor : Stone.'",
      "চিত্ৰকৰে কেনভাছত কাম কৰে, সেয়ে ভাস্কৰ্যশিল্পীয়ে শিলত কাম কৰে, যি কামৰ সামগ্ৰী। Colour, "
      "brush আৰু frame চিত্ৰকলাৰ, সেয়ে এটাও ভাস্কৰ্যশিল্পীয়ে খোদাই কৰা বস্তু নহয়। "
      "পৰীক্ষা: 'Painter : Canvas :: Sculptor : Stone।'"),
 41: ("A clock shows time, so an odometer shows distance, which is what the instrument records. Speed, "
      "weight and volume are read by a speedometer, a balance and a measuring jar, so none is the "
      "odometer's reading. Check: 'Clock : Time :: Odometer : Distance.'",
      "ঘড়ীয়ে সময় দেখুৱায়, সেয়ে অড'মিটাৰে দুৰত্ব দেখুৱায়, যি যন্ত্ৰটোৱে লিখি ৰাখে। Speed, "
      "weight আৰু volume ক্ৰমে স্পিড'মিটাৰ, তুলাচনী আৰু জোখা পাত্ৰই জোখে, সেয়ে এটাও "
      "অড'মিটাৰৰ পাঠ নহয়। "
      "পৰীক্ষা: 'Clock : Time :: Odometer : Distance।'"),
 42: ("A horse lives in a stable, so a bee lives in a hive, which is the same kind of shelter. A nest, a "
      "den and a web belong to a bird, a lion and a spider, so none of them houses a bee. "
      "Check: 'Horse : Stable :: Bee : Hive.'",
      "ঘোঁৰা আস্তাবলত থাকে, সেয়ে মৌমাখি মৌচাকত থাকে, যি একে ধৰণৰ বাসস্থান। Nest, den আৰু "
      "web ক্ৰমে চৰাই, সিংহ আৰু মকৰাৰ, সেয়ে এটাও মৌমাখিৰ বাসস্থান নহয়। "
      "পৰীক্ষা: 'Horse : Stable :: Bee : Hive।'"),
 43: ("Warm rises to hot on the same scale, so cool rises to cold, which keeps the step on the "
      "temperature ladder. Freezing is beyond cold, while mild and dry belong to other qualities, so "
      "neither follows the pair. Check: 'Warm : Hot :: Cool : Cold.'",
      "উষ্ণতাৰ একে মাপত warm ৰপৰা hot লৈ বাঢ়ে, সেয়ে cool ৰপৰা cold লৈ বাঢ়ে, যি উষ্ণতাৰ "
      "খটখটিত খোজ ৰাখে। Freezing cold ৰ বাহিৰত, আনহাতে mild আৰু dry আন গুণ, সেয়ে দুয়োটাই "
      "যোৰটো নমানি। "
      "পৰীক্ষা: 'Warm : Hot :: Cool : Cold।'"),
 44: ("A book is divided into chapters, so a building is divided into floors, which is the matching "
      "division. A brick, a roof and a wall are parts of a building but not its divisions, so none of "
      "them fits the relation. Check: 'Book : Chapter :: Building : Floor.'",
      "কিতাপ অধ্যায়ত বিভক্ত, সেয়ে ভৱন মহলাত বিভক্ত, যি মিল থকা বিভাজন। Brick, roof আৰু "
      "wall ভৱনৰ অংশ কিন্তু তাৰ বিভাজন নহয়, সেয়ে এটাও সম্পৰ্কত নাখায়। "
      "পৰীক্ষা: 'Book : Chapter :: Building : Floor।'"),
 45: ("Ornithology is the study of birds, so entomology is the study of insects, which is the subject of "
      "that branch. Fish, plants and rocks belong to ichthyology, botany and geology, so none of them is "
      "the subject of entomology. Check: 'Ornithology : Birds :: Entomology : Insects.'",
      "Ornithology চৰাইৰ অধ্যয়ন, সেয়ে entomology পতংগৰ অধ্যয়ন, যি সেই শাখাৰ বিষয়। Fish, "
      "plants আৰু rocks ক্ৰমে ichthyology, botany আৰু geology ৰ, সেয়ে এটাও entomology ৰ "
      "বিষয় নহয়। "
      "পৰীক্ষা: 'Ornithology : Birds :: Entomology : Insects।'"),
 46: ("A sword is the weapon of a warrior, so a pen is the tool of a writer, which is the person who "
      "uses it. A soldier, a poem and ink are a person, a work and a material, so none of them is the "
      "user of the pen. Check: 'Sword : Warrior :: Pen : Writer.'",
      "তৰোৱাল যোদ্ধাৰ অস্ত্ৰ, সেয়ে কলম লেখকৰ সঁজুলি, যি ইয়াক ব্যৱহাৰ কৰা মানুহ। Soldier, poem "
      "আৰু ink ক্ৰমে মানুহ, সৃষ্টি আৰু সামগ্ৰী, সেয়ে এটাও কলম ব্যৱহাৰ কৰা মানুহ নহয়। "
      "পৰীক্ষা: 'Sword : Warrior :: Pen : Writer।'"),
 47: ("The sun brings the day, so the moon brings the night, which is the same pairing of the body and "
      "the time it governs. A star, the sky and light are not the period the moon governs, so none of "
      "them answers the pair. Check: 'Sun : Day :: Moon : Night.'",
      "সূৰ্যই দিন আনে, সেয়ে চন্দ্ৰই ৰাতি আনে, যি জ্যোতিষ্ক আৰু সি চলোৱা সময়ৰ একে যোৰ। Star, "
      "sky আৰু light চন্দ্ৰই চলোৱা সময় নহয়, সেয়ে এটাও যোৰটোৰ উত্তৰ নহয়। "
      "পৰীক্ষা: 'Sun : Day :: Moon : Night।'"),
 48: ("Wheat is spun into bread as its finished product, so cotton is woven into cloth, which is the "
      "finished product of the fibre. Thread is an intermediate stage, and plant and field are where it "
      "grows, so none is the end product. Check: 'Wheat : Bread :: Cotton : Cloth.'",
      "ঘেঁহুৰপৰা চূড়ান্ত উৎপাদ ৰূপে পাউৰুটি হয়, সেয়ে কপাহৰপৰা কাপোৰ বোৱা হয়, যি আঁহৰ "
      "চূড়ান্ত উৎপাদ। Thread মাজৰ অৱস্থা, আৰু plant আৰু field ই য'ত বাঢ়ে, সেয়ে এটাও "
      "চূড়ান্ত উৎপাদ নহয়। "
      "পৰীক্ষা: 'Wheat : Bread :: Cotton : Cloth।'"),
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
