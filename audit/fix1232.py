#!/usr/bin/env python3
"""Batch 1232 part A, DHS/DME biology human-physiology: rows 0-19."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/technical-science/biology/human-physiology/question-001.json'

EXPL = {
 0: ("The liver is the largest gland in the body, and it secretes bile, stores glycogen, makes plasma "
     "proteins and detoxifies substances. The thyroid, pituitary and pancreas are glands too, but each of "
     "them is far smaller. "
     "Check: 'The liver is the largest gland in the human body.'",
     "যকৃত শৰীৰৰ আটাইতকৈ ডাঙৰ গ্ৰন্থি, আৰু ই পিত্ত নিঃসৰণ কৰে, গ্লাইক'জেন জমা ৰাখে, "
     "প্লাজমাৰ প্ৰ'টিন বনায় আৰু বিষাক্ত পদাৰ্থ নিষ্ক্ৰিয় কৰে। থাইৰয়ড, পিটিউটাৰী আৰু "
     "অগ্ন্যাশয়ো গ্ৰন্থি, কিন্তু প্ৰতিটোৱে বহু সৰু। "
     "পৰীক্ষা: 'যকৃত মানৱ শৰীৰৰ আটাইতকৈ ডাঙৰ গ্ৰন্থি।'"),
 1: ("The kidneys filter the blood through about a million nephrons each, removing urea, excess salt and "
     "water as urine, so they purify the blood. The spleen clears old cells, while the heart and stomach "
     "do not filter blood at all. "
     "Check: 'The kidney purifies the blood.'",
     "বৃক্কই প্ৰতিটোত প্ৰায় দহ লাখ নেফ্ৰ'নৰ জৰিয়তে ৰক্ত ছাঁনি, ইউৰিয়া, অতিৰিক্ত লুণ আৰু "
     "পানী প্ৰস্ৰাৱ ৰূপে আঁতৰাই ৰক্ত শুদ্ধ কৰে। প্লীহাই পুৰণি কোষ আঁতৰায়, আনহাতে হৃদয় আৰু "
     "পেটে ৰক্ত ছাঁনি নকৰে। "
     "পৰীক্ষা: 'বৃক্কই ৰক্ত শুদ্ধ কৰে।'"),
 2: ("Haemoglobin is the iron containing pigment that carries oxygen, and it sits inside the red blood "
     "cells, which give blood its colour. It is not dissolved in the liquid part of blood and it is "
     "not found in the cells that defend or clot. "
     "Check: 'Haemoglobin is present in red blood cells.'",
     "হিম'গ্লবিন লোহাযুক্ত ৰঞ্জক যি অক্সিজেন কঢ়িয়ায়, আৰু ই ৰক্তৰ ৰঙা কোষৰ ভিতৰত থাকে, "
     "যি ৰক্তক ৰঙ দিয়ে। প্লাজমাত ই নাথাকে, শ্বেত কোষে ৰক্ষা কৰে আৰু প্লেটলেটে ৰক্ত জমায়। "
     "পৰীক্ষা: 'হিম'গ্লবিন ৰঙা ৰক্ত কোষত থাকে।'"),
 3: ("The human heart has four chambers, two atria that receive blood and two ventricles that pump it "
     "out, which keeps oxygenated and deoxygenated blood apart. Five, two and three chambers describe "
     "other animals or no heart at all. "
     "Check: 'The human heart has four chambers.'",
     "মানৱ হৃদয়ত চাৰিটা কোঠা, দুটা অলিন্দ যি ৰক্ত গ্ৰহণ কৰে আৰু দুটা নিলয় যি ৰক্ত পাম্প কৰে, "
     "যি অক্সিজেনযুক্ত আৰু অক্সিজেনবিহীন ৰক্ত পৃথক ৰাখে। পাঁচ, দুই আৰু তিনিটা কোঠাই "
     "আন প্ৰাণীৰ হৃদয় বুজায়। "
     "পৰীক্ষা: 'মানৱ হৃদয়ত চাৰিটা কোঠা থাকে।'"),
 4: ("The nephron is the functional unit of the kidney, and each kidney holds about a million of them, "
     "filtering, reabsorbing and secreting to make urine. An alveolus belongs to the lung, an osteocyte "
     "to bone and a neuron to nerve. "
     "Check: 'The nephron is the functional unit of the kidney.'",
     "নেফ্ৰ'ন বৃক্কৰ কাৰ্যকৰী একক, আৰু প্ৰতিটো বৃক্কত প্ৰায় দহ লাখ নেফ্ৰ'ন থাকে, যি "
     "ছাঁনি, পুনৰ শোষণ আৰু নিঃসৰণেৰে প্ৰস্ৰাৱ বনায়। এলভিঅ'লাছ ফুসফুসৰ, অষ্টিঅ'চাইট "
     "হাড়ৰ আৰু নিউৰ'ন স্নায়ুৰ। "
     "পৰীক্ষা: 'নেফ্ৰ'ন বৃক্কৰ কাৰ্যকৰী একক।'"),
 5: ("The neuron is the functional unit of the nervous system, carrying impulses from the cell body "
     "along the axon to the next cell. A nephron belongs to the kidney, an alveolus to the lung and an "
     "osteocyte to bone. "
     "Check: 'The neuron is the functional unit of the nervous system.'",
     "নিউৰ'ন স্নায়ু তন্ত্ৰৰ কাৰ্যকৰী একক, যি কোষ দেহৰপৰা এক্সনৰ দৰে ইম্পালছ পৰৱৰ্তী "
     "কোষলৈ কঢ়িয়ায়। নেফ্ৰ'ন বৃক্কৰ, এলভিঅ'লাছ ফুসফুসৰ আৰু অষ্টিঅ'চাইট হাড়ৰ। "
     "পৰীক্ষা: 'নিউৰ'ন স্নায়ু তন্ত্ৰৰ কাৰ্যকৰী একক।'"),
 6: ("The cerebrum is the largest part of the brain, and it carries thought, memory, voluntary movement "
     "and the senses. The cerebellum controls balance, while the medulla and pons run vital reflexes "
     "such as breathing. "
     "Check: 'The cerebrum is the largest part of the brain.'",
     "চেৰিব্ৰাম মগজুৰ আটাইতকৈ ডাঙৰ অংশ, আৰু ই চিন্তা, স্মৃতি, ইচ্ছাকৃত লৰচৰ আৰু ইন্দ্ৰিয় "
     "কঢ়িয়ায়। চেৰিবেলামে ভাৰসাম্য নিয়ন্ত্ৰণ কৰে, আনহাতে মেডুলা আৰু পনছে উশাহৰ দৰে "
     "জীৱনী শক্তিৰ প্ৰতিবিম্ব চলায়। "
     "পৰীক্ষা: 'চেৰিব্ৰাম মগজুৰ আটাইতকৈ ডাঙৰ অংশ।'"),
 7: ("Insulin is made by the beta cells of the islets of Langerhans in the pancreas, and it lowers blood "
     "glucose. The kidney, liver and thyroid make other substances and do not secrete insulin. "
     "Check: 'Insulin is produced by the pancreas.'",
     "ইনচুলিন অগ্ন্যাশয়ৰ লেংগাৰহেন্সৰ আইলেটৰ বিটা কোষে বনায়, আৰু ই ৰক্ত শৰ্কৰা কমায়। "
     "বৃক্ক, যকৃত আৰু থাইৰয়ডে আন পদাৰ্থ বনায় আৰু ইনচুলিন নিঃসৰণ নকৰে। "
     "পৰীক্ষা: 'ইনচুলিন অগ্ন্যাশয়ে উৎপাদন কৰে।'"),
 8: ("Plasma is the straw coloured fluid part of blood, about half its volume, carrying proteins, "
     "salts, glucose and hormones. Lymph is a different fluid, serum is plasma without clotting "
     "factors, and haemoglobin sits inside cells. "
     "Check: 'The fluid part of blood is plasma.'",
     "প্লাজমা ৰক্তৰ পোহৰীয়া ৰঙৰ তৰল অংশ, প্ৰায় আধা আয়তন, যি প্ৰ'টিন, লুণ, গ্লুক'জ আৰু "
     "হৰম'ন কঢ়িয়ায়। লিম্ফ বেলেগ তৰল, ছিৰাম ৰক্ত জমা উপাদান নোহোৱা প্লাজমা, আৰু "
     "হিম'গ্লবিন কোষৰ ভিতৰত থাকে। "
     "পৰীক্ষা: 'ৰক্তৰ তৰল অংশ প্লাজমা।'"),
 9: ("Group O red cells carry no A or B antigen, so they can be given to any recipient, which makes O "
     "the universal donor. Groups A, B and AB carry antigens that the antibodies of other groups may "
     "attack. "
     "Check: 'Group O is the universal donor.'",
     "O গ্ৰুপৰ ৰঙা কোষত A বা B এণ্টিজেন নাথাকে, সেয়ে যিকোনো গ্ৰাহকলৈ দিব পাৰি, যাৰ বাবে "
     "O বিশ্বজনীন দাতা। A, B আৰু AB গ্ৰুপত এণ্টিজেন থাকে যাক আন গ্ৰুপৰ এণ্টিবডিয়ে আক্ৰমণ "
     "কৰিব পাৰে। "
     "পৰীক্ষা: 'O গ্ৰুপ বিশ্বজনীন দাতা।'"),
 10: ("Group AB blood carries both A and B antigens on its cells and no antibodies in the plasma, so it "
      "can receive any group, which makes AB the universal recipient. Groups A, B and O all carry "
      "antibodies against other antigens. "
      "Check: 'Group AB is the universal recipient.'",
      "AB গ্ৰুপৰ ৰক্তৰ কোষত A আৰু B দুয়োটা এণ্টিজেন থাকে আৰু প্লাজমাত এণ্টিবডি নাথাকে, "
      "সেয়ে যিকোনো গ্ৰুপৰ ৰক্ত ল'ব পাৰে, যাৰ বাবে AB বিশ্বজনীন গ্ৰাহক। A, B আৰু O গ্ৰুপত "
      "আন এণ্টিজেনৰ বিৰুদ্ধে এণ্টিবডি থাকে। "
      "পৰীক্ষা: 'AB গ্ৰুপ বিশ্বজনীন গ্ৰাহক।'"),
 11: ("The pituitary sits at the base of the brain and controls the thyroid, the adrenal cortex, the "
      "gonads and growth, so it is called the master gland. The pancreas, thyroid and adrenal are its "
      "targets rather than its master. "
      "Check: 'The pituitary is the master gland.'",
      "পিটিউটাৰী মগজুৰ তলত থাকে আৰু থাইৰয়ড, এড্ৰিনেল কৰ্টেক্স, জনন গ্ৰন্থি আৰু বৃদ্ধি "
      "নিয়ন্ত্ৰণ কৰে, সেয়ে ইয়াক প্ৰধান গ্ৰন্থি বোলে। অগ্ন্যাশয়, থাইৰয়ড আৰু এড্ৰিনেল "
      "ইয়াৰ লক্ষ্য, প্ৰধান নহয়। "
      "পৰীক্ষা: 'পিটিউটাৰী প্ৰধান গ্ৰন্থি।'"),
 12: ("Thyroxine is secreted by the thyroid gland, and it sets the metabolic rate, growth and heat "
      "production, so a low level brings weight gain, cold intolerance and sluggishness while a high "
      "level brings weight loss and tremor. The other glands in the list secrete different hormones. "
      "Check: 'Thyroxine is secreted by the thyroid.'",
      "থাইৰক্সিন থাইৰয়ড গ্ৰন্থিয়ে নিঃসৰণ কৰে, আৰু ই বিপাকৰ হাৰ, বৃদ্ধি আৰু তাপ উৎপাদন "
      "নিৰ্ধাৰণ কৰে। এড্ৰিনেল, পিটিউটাৰী আৰু অগ্ন্যাশয়ে আন হৰম'ন নিঃসৰণ কৰে। "
      "পৰীক্ষা: 'থাইৰক্সিন থাইৰয়ডে নিঃসৰণ কৰে।'"),
 13: ("Adrenaline comes from the medulla of the adrenal gland and prepares the body for fight or flight "
      "by raising heart rate, blood pressure and blood sugar. The thyroid, pituitary and pancreas make "
      "other hormones. "
      "Check: 'Adrenaline is secreted by the adrenal gland.'",
      "এড্ৰিনেলিন এড্ৰিনেল গ্ৰন্থিৰ মেডুলাৰপৰা আহে আৰু হৃদয়ৰ গতি, ৰক্তচাপ আৰু ৰক্ত শৰ্কৰা "
      "বঢ়াই শৰীৰক যুঁজ বা পলায়নৰ বাবে সাজু কৰে। থাইৰয়ড, পিটিউটাৰী আৰু অগ্ন্যাশয়ে "
      "আন হৰম'ন বনায়। "
      "পৰীক্ষা: 'এড্ৰিনেলিন এড্ৰিনেল গ্ৰন্থিয়ে নিঃসৰণ কৰে।'"),
 14: ("A sphygmomanometer measures blood pressure, with an inflatable cuff around the arm and a mercury "
      "column or a gauge that reads the systolic and diastolic values. A barometer measures air "
      "pressure, a thermometer temperature and a stethoscope listens. "
      "Check: 'Blood pressure is measured with a sphygmomanometer.'",
      "স্ফিগম'মেন'মিটাৰে ৰক্তচাপ জোখে, বাহুত ফুলাব পৰা কাফ আৰু পাৰা বা গজৰ স্তম্ভৰে "
      "সিষ্ট'লিক আৰু ডায়াষ্ট'লিক মান পঢ়া হয়। বাৰ'মিটাৰে বতাহৰ চাপ, থাৰ্ম'মিটাৰে উষ্ণতা "
      "আৰু ষ্টেথ'স্ক'পে শুনে। "
      "পৰীক্ষা: 'ৰক্তচাপ স্ফিগম'মেন'মিটাৰেৰে জোখা হয়।'"),
 15: ("An earthworm has neither lungs nor gills; it takes in oxygen through the thin, moist skin, which "
      "is why it comes to the surface when the soil is waterlogged. Gills, spiracles and lungs belong to "
      "other animals. "
      "Check: 'An earthworm breathes through moist skin.'",
      "কেৰেংগেলীয়া (earthworm) ৰ ফুসফুস বা ফুল নাই; ই পাতল, তিতি থকা ছালেদি অক্সিজেন লয়, "
      "সেয়ে মাটি পানীৰে ভৰি গ'লে ই ওপৰলৈ ওলাই আহে। ফুল, স্পাইৰেকল আৰু ফুসফুস আন "
      "প্ৰাণীৰ। "
      "পৰীক্ষা: 'কেৰেংগেলীয়াই তিতি থকা ছালেদি উশাহ লয়।'"),
 16: ("Insects breathe through spiracles, small openings on the sides of the body that lead into a "
      "network of tracheae, which carry air directly to the tissues. Gills, skin and lungs are not "
      "their breathing organs. "
      "Check: 'Insects breathe through tracheae and spiracles.'",
      "পতংগই স্পাইৰেকলেদি উশাহ লয়, শৰীৰৰ কাষত সৰু ছিদ্ৰ যি ট্ৰেকিয়াৰ জাললৈ যায়, আৰু "
      "বতাহ পোনে কলালৈ কঢ়িয়ায়। ফুল, ছাল আৰু ফুসফুস ইয়াৰ শ্বাস অংগ নহয়। "
      "পৰীক্ষা: 'পতংগই ট্ৰেকিয়া আৰু স্পাইৰেকলেদি উশাহ লয়।'"),
 17: ("Gas exchange in the lungs takes place in the alveoli, tiny air sacs with a thin wall and a rich "
      "capillary net, where oxygen enters the blood and carbon dioxide leaves it. The bronchi and "
      "trachea only conduct air, and the diaphragm is a muscle. "
      "Check: 'Gas exchange in the lungs occurs in the alveoli.'",
      "ফুসফুসত গেছৰ বিনিময় এলভিঅ'লাছত হয়, পাতল বেৰ আৰু বেছি কেপিলাৰীযুক্ত সৰু বায়ু "
      "থলী, য'ত অক্সিজেন ৰক্তত সোমায় আৰু কাৰ্বন ডাইঅক্সাইড ওলাই যায়। ব্ৰংকাই আৰু "
      "ট্ৰেকিয়া কেৱল বতাহ কঢ়িয়ায়, আৰু ডায়াফ্ৰাম এটা পেশী। "
      "পৰীক্ষা: 'ফুসফুসত গেছৰ বিনিময় এলভিঅ'লাছত হয়।'"),
 18: ("Saliva contains ptyalin, also called salivary amylase, which begins the digestion of starch into "
      "maltose in the mouth, so a starchy food tastes sweet if it is chewed long enough. Pepsin and "
      "trypsin digest protein, and lipase digests fat. "
      "Check: 'Ptyalin in saliva digests starch.'",
      "লেলাত প্টায়ালিন থাকে, যাক ছেলিভাৰী এমাইলেজো বোলে, আৰু ই মুখত শ্বেতসাৰ পচন আৰম্ভ "
      "কৰি মল্ট'জ বনায়। পেপচিন আৰু ট্ৰিপচিনে প্ৰ'টিন আৰু লাইপেজে চৰ্বি পচন কৰে। "
      "পৰীক্ষা: 'লেলাৰ প্টায়ালিনে শ্বেতসাৰ পচন কৰে।'"),
 19: ("Pepsin is secreted by the gastric glands of the stomach as inactive pepsinogen, which the acid "
      "converts into pepsin, and it digests protein. The mouth, liver and pancreas do not secrete it. "
      "Check: 'Pepsin is secreted in the stomach.'",
      "পেপচিন পেটৰ গেষ্ট্ৰিক গ্ৰন্থিয়ে নিষ্ক্ৰিয় পেপচিন'জেন ৰূপে নিঃসৰণ কৰে, যাক অম্লই "
      "পেপচিনলৈ সলায়, আৰু ই প্ৰ'টিন পচন কৰে। মুখ, যকৃত আৰু অগ্ন্যাশয়ে ইয়াক নিঃসৰণ নকৰে। "
      "পৰীক্ষা: 'পেপচিন পেটত নিঃসৰিত হয়।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 58
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part A rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
