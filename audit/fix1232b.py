#!/usr/bin/env python3
"""Batch 1232 part B, DHS/DME biology human-physiology: rows 20-39, with rows 31 and 38 rebuilt because
row 31 repeated the thick ascending limb fact of row 47 and row 38 repeated the sphygmomanometer fact of
row 14."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/technical-science/biology/human-physiology/question-001.json'

EXPL = {
 20: ("Bile is produced by the liver, which makes it from the breakdown of haemoglobin, and it "
      "emulsifies fat in the small intestine. The pancreas makes digestive enzymes, and the stomach and "
      "kidney make no bile at all. "
      "Check: 'Bile is produced by the liver.'",
      "পিত্ত যকৃতে উৎপাদন কৰে, যি হিম'গ্লবিন ভাঙি ইয়াক বনায়, আৰু ই ক্ষুদ্ৰান্ত্ৰত চৰ্বিৰ "
      "ইমালচন কৰে। অগ্ন্যাশয়ে পাচক এনজাইম বনায়, আৰু পেট বা বৃক্কই পিত্ত নবনায়। "
      "পৰীক্ষা: 'পিত্ত যকৃতে উৎপাদন কৰে।'"),
 21: ("Bile is stored and concentrated in the gall bladder and released into the duodenum after a fatty "
      "meal. The pancreas, stomach and liver are not storage sites, although the liver is where it is "
      "made. "
      "Check: 'Bile is stored in the gall bladder.'",
      "পিত্ত পিত্তথলীত জমা হৈ ঘন হয় আৰু চৰ্বিযুক্ত আহাৰৰ পিছত ডিউডেনামলৈ ওলাই যায়। "
      "অগ্ন্যাশয়, পেট আৰু যকৃত জমা কৰা ঠাই নহয়, যদিও পিত্ত যকৃতত বনোৱা হয়। "
      "পৰীক্ষা: 'পিত্ত পিত্তথলীত জমা থাকে।'"),
 22: ("Platelets stick to the damaged vessel wall and release factors that start the clotting cascade, "
      "so a clot forms and bleeding stops. White cells defend, red cells carry oxygen, and plasma "
      "proteins assist but are not the cells. "
      "Check: 'Platelets help blood clotting.'",
      "প্লেটলেটে ক্ষতিগ্ৰস্ত ৰক্তনলীৰ বেৰত লাগি ৰক্ত জমা প্ৰক্ৰিয়া আৰম্ভ কৰা উপাদান "
      "এৰি দিয়ে, সেয়ে পিণ্ড হয় আৰু ৰক্তক্ষৰণ বন্ধ হয়। শ্বেত কোষে ৰক্ষা কৰে, ৰঙা কোষে "
      "অক্সিজেন কঢ়িয়ায়, আৰু প্লাজমাৰ প্ৰ'টিনে সহায় কৰে। "
      "পৰীক্ষা: 'প্লেটলেটে ৰক্ত জমাত সহায় কৰে।'"),
 23: ("White blood cells are also called leucocytes, and they defend the body against infection. "
      "Erythrocytes are the red cells that carry oxygen, and thrombocytes are the platelets that clot "
      "blood. "
      "Check: 'White blood cells are called leucocytes.'",
      "শ্বেত ৰক্ত কোষক লিউক'চাইটো বোলে, আৰু ই সংক্ৰমণৰপৰা শৰীৰ ৰক্ষা কৰে। ইৰিথ্ৰ'চাইট "
      "অক্সিজেন কঢ়িয়াই অনা ৰঙা কোষ, আৰু থ্ৰম্ব'চাইট ৰক্ত জমা কৰা প্লেটলেট। "
      "পৰীক্ষা: 'শ্বেত ৰক্ত কোষক লিউক'চাইট বোলে।'"),
 24: ("Red blood cells are also called erythrocytes, and they carry oxygen bound to haemoglobin. "
      "Leucocytes are the white cells of defence, and thrombocytes are the platelets that start "
      "clotting. "
      "Check: 'Red blood cells are called erythrocytes.'",
      "ৰঙা ৰক্ত কোষক ইৰিথ্ৰ'চাইটো বোলে, আৰু ই হিম'গ্লবিনৰ লগত বন্ধা অক্সিজেন কঢ়িয়ায়। "
      "লিউক'চাইট ৰক্ষাৰ শ্বেত কোষ, আৰু থ্ৰম্ব'চাইট ৰক্ত জমা আৰম্ভ কৰা প্লেটলেট। "
      "পৰীক্ষা: 'ৰঙা ৰক্ত কোষক ইৰিথ্ৰ'চাইট বোলে।'"),
 25: ("A red blood cell lives about 120 days, then it is broken down in the spleen and its iron is "
      "reused to make new haemoglobin. Ten, twenty and 365 days are far from the normal span. "
      "Check: 'The average life span of a red blood cell is about 120 days.'",
      "ৰঙা ৰক্ত কোষ প্ৰায় 120 দিন জীয়াই থাকে, তাৰ পিছত প্লীহাত ভাঙি যায় আৰু ইয়াৰ লোহা "
      "নতুন হিম'গ্লবিন বনাবলৈ পুনৰ ব্যৱহাৰ হয়। দহ, বিশ আৰু 365 দিন স্বাভাৱিক সময়ৰপৰা বহু আঁতৰ। "
      "পৰীক্ষা: 'ৰঙা ৰক্ত কোষৰ গড় জীৱনকাল প্ৰায় 120 দিন।'"),
 26: ("The sinoatrial node in the right atrium fires the impulse that sets the heart rate, so it is "
      "called the pacemaker. The AV node, the bundle of His and the Purkinje fibres only conduct that "
      "impulse onwards. "
      "Check: 'The SA node is the pacemaker of the heart.'",
      "সোঁ অলিন্দত থকা ছাইন'এট্ৰিয়েল ন'ডে হৃদয়ৰ গতি নিৰ্ধাৰণ কৰা ইম্পালছ সৃষ্টি কৰে, সেয়ে "
      "ইয়াক পেচমেকাৰ বোলে। AV ন'ড, বাণ্ডল অৱ হিছ আৰু পাৰ্কিনজি তন্তুৱে কেৱল সেই ইম্পালছ "
      "আগবঢ়ায়। "
      "পৰীক্ষা: 'SA ন'ড হৃদয়ৰ পেচমেকাৰ।'"),
 27: ("The pulmonary vein carries oxygenated blood from the lungs back to the left atrium, which is the "
      "exception to the rule that veins carry deoxygenated blood. The pulmonary artery, body veins and "
      "lymph vessels carry other blood or fluid. "
      "Check: 'The pulmonary vein carries oxygenated blood.'",
      "ফুসফুসীয় শিৰাই অক্সিজেনযুক্ত ৰক্ত ফুসফুসৰপৰা বাওঁ অলিন্দলৈ কঢ়িয়ায়, যি শিৰাই "
      "অক্সিজেনবিহীন ৰক্ত কঢ়িয়ায় এই নিয়মৰ ব্যতিক্ৰম। ফুসফুসীয় ধমনী, শৰীৰৰ শিৰা আৰু "
      "লিম্ফ নলীয়ে আন ৰক্ত বা তৰল কঢ়িয়ায়। "
      "পৰীক্ষা: 'ফুসফুসীয় শিৰাই অক্সিজেনযুক্ত ৰক্ত কঢ়িয়ায়।'"),
 28: ("The pulmonary artery carries deoxygenated blood from the right ventricle to the lungs for gas "
      "exchange, which is the exception to the rule that arteries carry oxygenated blood. It carries "
      "neither lymph nor food. "
      "Check: 'The pulmonary artery carries deoxygenated blood to the lungs.'",
      "ফুসফুসীয় ধমনীয়ে অক্সিজেনবিহীন ৰক্ত সোঁ নিলয়ৰপৰা গেছ বিনিময়ৰ বাবে ফুসফুসলৈ "
      "কঢ়িয়ায়, যি ধমনীয়ে অক্সিজেনযুক্ত ৰক্ত কঢ়িয়ায় এই নিয়মৰ ব্যতিক্ৰম। ই লিম্ফ বা "
      "খাদ্য কঢ়িয়ায় না। "
      "পৰীক্ষা: 'ফুসফুসীয় ধমনীয়ে অক্সিজেনবিহীন ৰক্ত ফুসফুসলৈ কঢ়িয়ায়।'"),
 29: ("The sarcomere is the smallest structural and functional unit of muscle, the segment between two "
      "Z lines that shortens during contraction. An alveolus, a neuron and a nephron belong to the lung, "
      "the nerve and the kidney. "
      "Check: 'The sarcomere is the functional unit of muscle.'",
      "ছাৰ্ক'মিয়াৰ পেশীৰ আটাইতকৈ সৰু গাঠনিক আৰু কাৰ্যকৰী একক, দুটা Z ৰেখাৰ মাজৰ অংশ যি "
      "সংকোচনৰ সময়ত চুটি হয়। এলভিঅ'লাছ, নিউৰ'ন আৰু নেফ্ৰ'ন ফুসফুস, স্নায়ু আৰু বৃক্কৰ। "
      "পৰীক্ষা: 'ছাৰ্ক'মিয়াৰ পেশীৰ কাৰ্যকৰী একক।'"),
 30: ("When oxygen runs short in a hard working muscle, pyruvate is converted to lactic acid instead of "
      "entering the Krebs cycle, so lactic acid is the end product of anaerobic respiration in muscle. "
      "Ethanol is the product in yeast, and glucose is the fuel. "
      "Check: 'Lactic acid is the end product of anaerobic respiration in muscle.'",
      "পৰিশ্ৰমী পেশীত অক্সিজেন কম হ'লে পাইৰুভেট ক্ৰেবছ চক্ৰত নোসোমাই লেক্টিক এচিডলৈ "
      "পৰিণত হয়, সেয়ে পেশীৰ অৱায়বিক শ্বসনৰ শেষ পদাৰ্থ লেক্টিক এচিড। ইথানল ইষ্টৰ "
      "পদাৰ্থ, আৰু গ্লুক'জ ইন্ধন। "
      "পৰীক্ষা: 'পেশীৰ অৱায়বিক শ্বসনৰ শেষ পদাৰ্থ লেক্টিক এচিড।'"),
 31: ("The ureter is the muscular tube that carries urine from the renal pelvis of the kidney down to "
      "the bladder by peristalsis. The urethra carries urine out of the body, while the collecting duct "
      "and the renal pelvis sit inside the kidney. "
      "Check: 'The ureter carries urine from the kidney to the bladder.'",
      "ইউৰেটাৰ পেশীৰ নলী যি বৃক্কৰ ৰেনেল পেলভিছৰপৰা প্ৰস্ৰাৱ পেৰিষ্টেলছিছেৰে মূত্ৰাশয়লৈ "
      "কঢ়িয়ায়। ইউৰিথ্ৰাই প্ৰস্ৰাৱ শৰীৰৰ বাহিৰলৈ কঢ়িয়ায়, আৰু কলেক্টিং ডাক্ট আৰু "
      "ৰেনেল পেলভিছ বৃক্কৰ ভিতৰত থাকে। "
      "পৰীক্ষা: 'ইউৰেটাৰে বৃক্কৰপৰা মূত্ৰাশয়লৈ প্ৰস্ৰাৱ কঢ়িয়ায়।'"),
 32: ("Surfactant is secreted by the type II pneumocytes that line the alveoli, and it lowers surface "
      "tension so the alveoli do not collapse at the end of each breath. Type I cells form the thin gas "
      "exchange surface, goblet cells make mucus and macrophages engulf debris. "
      "Check: 'Type II pneumocytes secrete surfactant.'",
      "ছাৰ্ফেক্টেণ্ট টাইপ II নিউম'চাইটে নিঃসৰণ কৰে যি এলভিঅ'লাছৰ ৰেখাত থাকে, আৰু ই পৃষ্ঠ "
      "টান কমাই প্ৰতিটো উশাহৰ শেষত এলভিঅ'লাছ ভাঙি পৰাৰপৰা ৰক্ষা কৰে। টাইপ I কোষে পাতল "
      "গেছ বিনিময় পৃষ্ঠ বনায়, গবলেট কোষে শ্লেষ্মা বনায় আৰু মেক্ৰ'ফেজে আৱৰ্জনা গ্ৰাস কৰে। "
      "পৰীক্ষা: 'টাইপ II নিউম'চাইটে ছাৰ্ফেক্টেণ্ট নিঃসৰণ কৰে।'"),
 33: ("The normal resting heart rate of an adult is about 72 beats per minute, and the usual range runs "
      "from 60 to 100. Forty beats is bradycardia, while 120 and 150 are tachycardic rates. "
      "Check: 'The normal resting heart rate is about 72 beats per minute.'",
      "প্ৰাপ্তবয়স্কৰ স্বাভাৱিক বিশ্ৰামৰ হৃদয় গতি প্ৰতি মিনিটত প্ৰায় 72, আৰু সাধাৰণ পৰিসৰ "
      "60 ৰপৰা 100 লৈ। চল্লিশ গতি ব্ৰেডিকাৰ্ডিয়া, আনহাতে 120 আৰু 150 টেকিকাৰ্ডিক হাৰ। "
      "পৰীক্ষা: 'স্বাভাৱিক বিশ্ৰামৰ হৃদয় গতি প্ৰতি মিনিটত প্ৰায় 72।'"),
 34: ("Most reabsorption of glucose and amino acids happens in the proximal convoluted tubule, where "
      "the cells have a brush border and plenty of mitochondria for active transport. Bowman's capsule "
      "filters, while the distal tubule and collecting duct fine tune water and ions. "
      "Check: 'Most glucose and amino acid reabsorption is in the proximal convoluted tubule.'",
      "গ্লুক'জ আৰু এমিন' এচিডৰ বেছিভাগ পুনৰ শোষণ প্ৰক্সিমেল কনভলিউটেড টিউবিউলত হয়, য'ত "
      "কোষত brush border আৰু সক্ৰিয় পৰিবহনৰ বাবে বেছি মাইট'কণ্ড্ৰিয়া থাকে। বাৱমেনছ "
      "কেপছুলে ছাঁনি, আৰু দিষ্টেল টিউবিউল আৰু কলেক্টিং ডাক্টে পানী আৰু আয়ন নিয়ন্ত্ৰণ কৰে। "
      "পৰীক্ষা: 'গ্লুক'জ আৰু এমিন' এচিডৰ বেছিভাগ শোষণ প্ৰক্সিমেল কনভলিউটেড টিউবিউলত।'"),
 35: ("Pepsin, secreted by the stomach as pepsinogen and activated by acid, begins protein digestion by "
      "breaking protein into peptides. Trypsin works in the small intestine, while amylase and lipase "
      "digest starch and fat. "
      "Check: 'Pepsin begins protein digestion in the stomach.'",
      "পেপচিন পেটে পেপচিন'জেন ৰূপে নিঃসৰণ কৰি অম্লই সক্ৰিয় কৰে, আৰু ই প্ৰ'টিন ভাঙি "
      "পেপ্টাইড বনাই প্ৰ'টিন পাচন আৰম্ভ কৰে। ট্ৰিপচিন ক্ষুদ্ৰান্ত্ৰত কাম কৰে, আৰু এমাইলেজ "
      "আৰু লাইপেজে শ্বেতসাৰ আৰু চৰ্বি পচন কৰে। "
      "পৰীক্ষা: 'পেপচিনে পেটত প্ৰ'টিন পাচন আৰম্ভ কৰে।'"),
 36: ("Insulin lowers blood glucose by making muscle, fat and liver cells take up glucose and store it "
      "as glycogen. Glucagon, adrenaline and cortisol all raise blood glucose instead. "
      "Check: 'Insulin lowers blood glucose by promoting its uptake into cells.'",
      "ইনচুলিনে পেশী, চৰ্বি আৰু যকৃতৰ কোষক গ্লুক'জ ল'বলৈ আৰু গ্লাইক'জেন ৰূপে জমা ৰাখিবলৈ "
      "কৰি ৰক্ত শৰ্কৰা কমায়। গ্লুকাগন, এড্ৰিনেলিন আৰু কৰ্টিছলে ইয়াৰ পৰিৱৰ্তে ৰক্ত শৰ্কৰা "
      "বঢ়ায়। "
      "পৰীক্ষা: 'ইনচুলিনে কোষত গ্লুক'জ গ্ৰহণ বঢ়াই ৰক্ত শৰ্কৰা কমায়।'"),
 37: ("Gases pass between blood and tissue cells through the thin wall of the capillaries, which is one "
      "cell thick and slow enough in flow for exchange. Artery walls are thick, and vein valves and "
      "lymph nodes do not exchange gas. "
      "Check: 'Gas exchange between blood and tissue cells takes place through capillary walls.'",
      "ৰক্ত আৰু কলাৰ কোষৰ মাজত গেছ কেপিলাৰীৰ পাতল বেৰেদি যায়, যি এটা কোষ ডাঠ আৰু "
      "বিনিময়ৰ বাবে যথেষ্ট লেহেম। ধমনীৰ বেৰ ডাঠ, আৰু শিৰাৰ ভাল্ভ আৰু লিম্ফ গ্ৰন্থিয়ে "
      "গেছ বিনিময় নকৰে। "
      "পৰীক্ষা: 'ৰক্ত আৰু কলাৰ মাজত গেছ বিনিময় কেপিলাৰীৰ বেৰেদি হয়।'"),
 38: ("A spirometer measures the volume of air moved in and out of the lungs, so tidal volume, vital "
      "capacity and forced expiratory volume can be read from it. A haemocytometer counts cells, a "
      "sphygmomanometer measures blood pressure and a stethoscope listens. "
      "Check: 'Lung volumes are measured with a spirometer.'",
      "স্পাইৰ'মিটাৰে ফুসফুসলৈ সোমোৱা আৰু ওলোৱা বতাহৰ আয়তন জোখে, সেয়ে টাইডেল ভলিউম, "
      "ভাইটেল কেপাচিটি আৰু ফৰ্চড এক্সপাইৰেটৰী ভলিউম পঢ়িব পাৰি। হিম'চাইট'মিটাৰে কোষ "
      "গণে, স্ফিগম'মেন'মিটাৰে ৰক্তচাপ জোখে আৰু ষ্টেথ'স্ক'পে শুনে। "
      "পৰীক্ষা: 'ফুসফুসৰ আয়তন স্পাইৰ'মিটাৰেৰে জোখা হয়।'"),
 39: ("The aorta is the largest artery in the body, leaving the left ventricle to carry oxygenated blood "
      "to every organ. The carotid, femoral and pulmonary arteries are smaller branches or separate "
      "vessels. "
      "Check: 'The aorta is the largest artery.'",
      "মহাধমনী (aorta) শৰীৰৰ আটাইতকৈ ডাঙৰ ধমনী, যি বাওঁ নিলয়ৰপৰা ওলাই প্ৰতিটো অংগলৈ "
      "অক্সিজেনযুক্ত ৰক্ত কঢ়িয়ায়। কেৰ'টিড, ফিম'ৰেল আৰু ফুসফুসীয় ধমনী সৰু শাখা বা "
      "বেলেগ নলী। "
      "পৰীক্ষা: 'মহাধমনী আটাইতকৈ ডাঙৰ ধমনী।'"),
}

REBUILD = {
 31: dict(
   q_en="The structure that carries urine from the kidney to the urinary bladder is the",
   q_as="বৃক্কৰপৰা প্ৰস্ৰাৱ মূত্ৰাশয়লৈ কঢ়িয়াই নিয়া গঠনটো কি",
   opts_en=["renal pelvis", "urethra", "ureter", "collecting duct"],
   opts_as=["ৰেনেল পেলভিছ", "ইউৰিথ্ৰা", "ইউৰেটাৰ", "কলেক্টিং ডাক্ট"],
   correct=2),
 38: dict(
   q_en="The volume of air a person moves in and out of the lungs in one breath is measured with a",
   q_as="এজন লোকে এটা উশাহত ফুসফুসলৈ সোমোৱা আৰু ওলোৱা বতাহৰ আয়তন কি সঁজুলিৰে জোখা হয়",
   opts_en=["haemocytometer", "sphygmomanometer", "stethoscope", "spirometer"],
   opts_as=["হিম'চাইট'মিটাৰ", "স্ফিগম'মেন'মিটাৰ", "ষ্টেথ'স্ক'প", "স্পাইৰ'মিটাৰ"],
   correct=3),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 58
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
