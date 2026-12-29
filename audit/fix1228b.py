#!/usr/bin/env python3
"""Batch 1228 part B, DHS/DME nursing-paramedical medical-terminology: explanations for rows 17-33, with
rows 37 and 38 rebuilt in place because they repeated rows 17 and 24."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/medical-terminology/'
     'question-001.json')

EXPL = {
 17: ("Idiopathic is built from idio-, meaning own or self, and -pathic, meaning disease, so it marks a "
      "condition that arises without a known cause. Inherited disease, drug-induced disease and "
      "infection each have their own descriptions, so none of them is what idiopathic means. "
      "Check: 'Idiopathic means of unknown cause.'",
      "Idiopathic শব্দ idio- (নিজ) আৰু -pathic (ৰোগ) ৰে গঠিত, সেয়ে ই এনে অৱস্থালৈ দেখুৱায় যি "
      "জনা কাৰণ নোহোৱাকৈ হয়। বংশগত ৰোগ, ঔষধৰপৰা হোৱা ৰোগ আৰু সংক্ৰমণৰ নিজৰ বৰ্ণনা আছে, সেয়ে "
      "এটাও idiopathic ৰ অৰ্থ নহয়। "
      "পৰীক্ষা: 'Idiopathic মানে অজ্ঞাত কাৰণৰ।'"),
 18: ("Prognosis is the forecast of how a disease will run and end, which the doctor gives after "
      "diagnosis and treatment are planned. The test used to find a disease is a diagnostic test, its "
      "cause is aetiology and its name is the diagnosis, so those three choices name other things. "
      "Check: 'Prognosis is the likely outcome of a disease.'",
      "Prognosis মানে ৰোগ কেনেকৈ চলি কি হ'ব তাৰ ভৱিষ্যদ্বাণী, যি চিকিৎসকে নিৰ্ণয় আৰু চিকিৎসা "
      "প্লেন কৰাৰ পিছত দিয়ে। ৰোগ ধৰা পৰীক্ষা diagnostic test, কাৰণ aetiology আৰু নাম diagnosis, "
      "সেয়ে সেই তিনিটা বাছনিয়ে বেলেগ কথা কয়। "
      "পৰীক্ষা: 'Prognosis মানে ৰোগৰ সম্ভাব্য পৰিণতি।'"),
 19: ("Cardi- is the combining form for the heart, so cardiology is the study of the heart and "
      "cardiomegaly an enlarged heart. Pneum- is the lung, encephal- the brain and gastr- the stomach, "
      "so those three forms point elsewhere. "
      "Check: 'Cardi- refers to the heart.'",
      "Cardi- হৃদয়ৰ সংযোগী ৰূপ, সেয়ে cardiology হৃদয়ৰ অধ্যয়ন আৰু cardiomegaly ডাঙৰ হৃদয়। "
      "Pneum- ফুসফুস, encephal- মগজু আৰু gastr- পেট, সেয়ে সেই তিনিটা ৰূপে আন ঠাইলৈ দেখুৱায়। "
      "পৰীক্ষা: 'Cardi- য়ে হৃদয়লৈ দেখুৱায়।'"),
 20: ("Arthr- means joint and -algia means pain, so the term is pain in a joint without saying that "
      "the joint is inflamed, stiff or dislocated. Inflammation is arthritis, stiffness is described "
      "separately and dislocation is a luxation, so those choices need other words. "
      "Check: 'Arthralgia means pain in a joint.'",
      "Arthr- মানে গাঁঠি আৰু -algia মানে বিষ, সেয়ে শব্দটোৰ অৰ্থ গাঁঠিৰ বিষ, গাঁঠি প্ৰদাহ, "
      "কঠিন বা ওলাই যোৱা নকৈ। প্ৰদাহ arthritis, কঠিনতা বেলেগকৈ কোৱা হয় আৰু ওলাই যোৱা luxation, "
      "সেয়ে সেই বাছনিবোৰলৈ আন শব্দ লাগে। "
      "পৰীক্ষা: 'Arthralgia মানে গাঁঠিৰ বিষ।'"),
 21: ("The prefix post- means after, so postoperative care is the care given after an operation. Pre- "
      "means before, intra- means during and peri- means around, so those three prefixes place the care "
      "at other times. "
      "Check: 'The prefix post- means after.'",
      "উপসৰ্গ post- মানে পিছত, সেয়ে postoperative যতন অস্ত্ৰোপচাৰৰ পিছৰ যতন। Pre- মানে আগত, "
      "intra- মানে সময়ত আৰু peri- মানে চাৰিওফালে, সেয়ে সেই তিনিটা উপসৰ্গই যতনক আন সময়ত ৰাখে। "
      "পৰীক্ষা: 'post- উপসৰ্গৰ অৰ্থ পিছত।'"),
 22: ("Poly- means much or many and -uria means urine, so the term means passing an excessive volume "
      "of urine, as in diabetes. Blood in the urine is haematuria, absent urine is anuria and painful "
      "passing is dysuria, so those choices name other findings. "
      "Check: 'Polyuria means excessive urine output.'",
      "Poly- মানে বহু আৰু -uria মানে প্ৰস্ৰাৱ, সেয়ে শব্দটোৰ অৰ্থ অত্যধিক পৰিমাণৰ প্ৰস্ৰাৱ, "
      "যেনে মধুমেহত। প্ৰস্ৰাৱত ৰক্ত haematuria, প্ৰস্ৰাৱ নোহোৱা anuria আৰু বিষোৱাকৈ প্ৰস্ৰাৱ "
      "dysuria, সেয়ে সেই বাছনিবোৰে আন লক্ষণ কয়। "
      "পৰীক্ষা: 'Polyuria মানে অত্যধিক প্ৰস্ৰাৱ।'"),
 23: ("Carcinoma is a malignant tumour that starts in epithelial tissue, the cells that line skin and "
      "organs. A benign growth is not malignant, an infection is caused by organisms and a fracture is "
      "a break in bone, so those three choices are not tumours of this kind. "
      "Check: 'Carcinoma is a malignant tumour of epithelial tissue.'",
      "Carcinoma মানে এপিথেলিয়েল কলাৰপৰা আৰম্ভ হোৱা মাৰাত্মক টিউমাৰ, অৰ্থাৎ ছাল আৰু অংগৰ "
      "আৱৰণৰ কোষৰপৰা। Benign বৃদ্ধি মাৰাত্মক নহয়, সংক্ৰমণ জীৱাণুৰপৰা হয় আৰু fracture হাড় "
      "ভঙা, সেয়ে সেই তিনিটা এই ধৰণৰ টিউমাৰ নহয়। "
      "পৰীক্ষা: 'Carcinoma এপিথেলিয়েল কলাৰ মাৰাত্মক টিউমাৰ।'"),
 24: ("Metastasis is the spread of cancer cells from the first tumour to another site, usually through "
      "the lymph channels or the blood. Shrinkage, removal and biopsy are treatment or diagnosis steps, "
      "so none of them describes spread. "
      "Check: 'Metastasis means spread of cancer to another site.'",
      "Metastasis মানে প্ৰথম টিউমাৰৰপৰা কেন্সাৰ কোষ আন ঠাইলৈ বিয়পা, সাধাৰণতে লসিকা বা ৰক্তৰে। "
      "সৰু হোৱা, আঁতৰোৱা আৰু বায়'প্সি চিকিৎসা বা নিৰ্ণয়ৰ পদক্ষেপ, সেয়ে এটাওৱে বিয়পালৈ "
      "নেদেখুৱায়। "
      "পৰীক্ষা: 'Metastasis মানে কেন্সাৰ আন ঠাইলৈ বিয়পা।'"),
 25: ("Dermat- is the combining form for the skin, so dermatitis is inflammation of the skin and "
      "dermatology its study. Neur- is the nerve, my- the muscle and oste- the bone, so those three "
      "forms belong to other tissues. "
      "Check: 'Dermat- refers to the skin.'",
      "Dermat- ছালৰ সংযোগী ৰূপ, সেয়ে dermatitis ছালৰ প্ৰদাহ আৰু dermatology তাৰ অধ্যয়ন। Neur- "
      "স্নায়ু, my- পেশী আৰু oste- হাড়, সেয়ে সেই তিনিটা ৰূপে আন কলালৈ দেখুৱায়। "
      "পৰীক্ষা: 'Dermat- য়ে ছাললৈ দেখুৱায়।'"),
 26: ("The prefix dys- means difficult and -phagia means swallowing, so the term is difficulty in "
      "swallowing, which raises the risk of aspiration. Walking, speaking and seeing have their own "
      "terms, so those three choices describe other functions. "
      "Check: 'The term means difficulty in swallowing.'",
      "উপসৰ্গ dys- মানে কষ্টকৰ আৰু -phagia মানে গিলা, সেয়ে শব্দটোৰ অৰ্থ গিলাত কষ্ট, যি "
      "শ্বাসপথলৈ খাদ্য যোৱাৰ আশংকা বঢ়ায়। খোজ কঢ়া, কথা কোৱা আৰু দেখা নিজৰ নিজৰ শব্দৰে কোৱা "
      "হয়, সেয়ে সেই তিনিটা বাছনিয়ে আন কাৰ্য কয়। "
      "পৰীক্ষা: 'শব্দটোৰ অৰ্থ গিলাত কষ্ট।'"),
 27: ("Atrophy is the wasting or shrinking of tissue from disuse, poor blood supply or nerve loss, so "
      "a limb in a cast shrinks. Overgrowth is hypertrophy, inflammation is -itis and death of tissue "
      "is necrosis, so those three choices name other processes. "
      "Check: 'Atrophy means wasting of tissue.'",
      "Atrophy মানে অচলতা, কম ৰক্তসংচাৰ বা স্নায়ুৰ ক্ষতিৰপৰা কলা ক্ষয় বা সৰু হোৱা, সেয়ে "
      "প্লাষ্টাৰত থকা ভৰি সৰু হয়। বাঢ়ি যোৱা hypertrophy, প্ৰদাহ -itis আৰু কলাৰ মৃত্যু necrosis, "
      "সেয়ে সেই তিনিটা বাছনিয়ে আন প্ৰক্ৰিয়া কয়। "
      "পৰীক্ষা: 'Atrophy মানে কলাৰ ক্ষয়।'"),
 28: ("Benign means not cancerous: the growth stays where it started and does not spread, though it "
      "may still need removal if it presses on something. Rapid spread, certain death and "
      "infectiousness describe malignant or infective growths, so those choices are the opposite. "
      "Check: 'Benign means not cancerous.'",
      "Benign মানে কেন্সাৰ নহয়: বৃদ্ধি য'ত আৰম্ভ হৈছিল তাতে থাকে আৰু নিবিয়পে, যদিও ক'ৰবাত "
      "চাপ দিলে আঁতৰোৱাৰ প্ৰয়োজন হ'ব পাৰে। দ্ৰুত বিয়পা, নিশ্চিত মৃত্যু আৰু সংক্ৰামকতাই মাৰাত্মক "
      "বা সংক্ৰামক বৃদ্ধি কয়, সেয়ে সেই বাছনিবোৰ বিপৰীত। "
      "পৰীক্ষা: 'Benign মানে কেন্সাৰ নহয়।'"),
 29: ("Tachycardia means a heart rate above 100 beats a minute in a resting adult, and the rate is "
      "counted for a full minute. Exactly 72 is normal, a rate below 60 is bradycardia and an "
      "irregular rhythm alone is an arrhythmia, so those choices describe other findings. "
      "Check: 'Tachycardia is a pulse rate above 100 per minute.'",
      "Tachycardia মানে বিশ্ৰামত থকা প্ৰাপ্তবয়স্কৰ হৃদয়ৰ গতি প্ৰতি মিনিটত 100 ৰ ওপৰত, আৰু "
      "গণনা এমিনিট সম্পূৰ্ণ লোৱা হয়। ঠিক 72 স্বাভাৱিক, 60 ৰ তল bradycardia আৰু কেৱল "
      "অনিয়মীয়া ছন্দ arrhythmia, সেয়ে সেই বাছনিবোৰে আন লক্ষণ কয়। "
      "পৰীক্ষা: 'Tachycardia প্ৰতি মিনিটত 100 ৰ ওপৰ গতি।'"),
 30: ("Haemat- means blood and -emesis means vomiting, so the term is vomiting of blood, which points "
      "to bleeding in the upper gut. Blood in the stool is melaena or haematochezia, coughing up blood "
      "is haemoptysis and blood in the urine is haematuria, so those choices name other sites. "
      "Check: 'Haematemesis means vomiting of blood.'",
      "Haemat- মানে ৰক্ত আৰু -emesis মানে বমি, সেয়ে শব্দটোৰ অৰ্থ ৰক্ত বমি কৰা, যি ওপৰৰ "
      "অন্ত্ৰত ৰক্তক্ষৰণলৈ দেখুৱায়। মলত ৰক্ত melaena বা haematochezia, কাহি ৰক্ত haemoptysis "
      "আৰু প্ৰস্ৰাৱত ৰক্ত haematuria, সেয়ে সেই বাছনিবোৰে আন ঠাই কয়। "
      "পৰীক্ষা: 'Haematemesis মানে ৰক্ত বমি।'"),
 31: ("The suffix -plasty means surgical repair or reshaping, so rhinoplasty reshapes the nose and "
      "angioplasty opens a vessel. An opening is -ostomy, an incision is -otomy and removal is "
      "-ectomy, so those three endings belong to other operations. "
      "Check: '-plasty means surgical repair.'",
      "প্ৰত্যয় -plasty মানে শল্যচিকিৎসাৰে জোৰা লগোৱা বা ৰূপ সলোৱা, সেয়ে rhinoplasty নাকৰ "
      "আকৃতি সলায় আৰু angioplasty ৰক্তনলী খোলে। ছিদ্ৰ -ostomy, কটা -otomy আৰু আঁতৰোৱা "
      "-ectomy, সেয়ে সেই শেষাংশই আন অপাৰেচনৰ। "
      "পৰীক্ষা: '-plasty মানে শল্যচিকিৎসাৰে জোৰা লগোৱা।'"),
 32: ("Dys- means difficult or painful and -uria means passing urine, so the term is painful or "
      "difficult urination, the usual symptom of a urinary infection. Blood in the urine, no urine and "
      "excessive urine have their own terms, so those choices name other findings. "
      "Check: 'Dysuria means painful or difficult urination.'",
      "Dys- মানে কষ্টকৰ বা বিষোৱা আৰু -uria মানে প্ৰস্ৰাৱ কৰা, সেয়ে শব্দটোৰ অৰ্থ বিষোৱা বা "
      "কষ্টকৰ প্ৰস্ৰাৱ, যি মূত্ৰ সংক্ৰমণৰ সাধাৰণ লক্ষণ। প্ৰস্ৰাৱত ৰক্ত, প্ৰস্ৰাৱ নোহোৱা আৰু "
      "অত্যধিক প্ৰস্ৰাৱৰ নিজৰ নাম আছে, সেয়ে সেই বাছনিবোৰে আন লক্ষণ কয়। "
      "পৰীক্ষা: 'Dysuria মানে বিষোৱা বা কষ্টকৰ প্ৰস্ৰাৱ।'"),
 33: ("Hepat- is the combining form for the liver, so hepatitis is inflammation of the liver and "
      "hepatomegaly an enlarged liver. Nephr- is the kidney, gastr- the stomach and pneum- the lung, so "
      "those three forms belong to other organs. "
      "Check: 'Hepat- refers to the liver.'",
      "Hepat- যকৃতৰ সংযোগী ৰূপ, সেয়ে hepatitis যকৃতৰ প্ৰদাহ আৰু hepatomegaly ডাঙৰ যকৃত। Nephr- "
      "বৃক্ক, gastr- পেট আৰু pneum- ফুসফুস, সেয়ে সেই তিনিটা ৰূপে আন অংগৰ। "
      "পৰীক্ষা: 'Hepat- য়ে যকৃতলৈ দেখুৱায়।'"),
 37: ("The suffix -plegia means paralysis, so hemiplegia is paralysis of one side of the body and "
      "paraplegia paralysis of the legs. Pain is -algia, inflammation is -itis and bleeding is "
      "-rrhagia, so those three endings name other findings. "
      "Check: '-plegia means paralysis.'",
      "প্ৰত্যয় -plegia মানে পক্ষাঘাত, সেয়ে hemiplegia মানে শৰীৰৰ এফালৰ পক্ষাঘাত আৰু paraplegia "
      "ভৰিৰ পক্ষাঘাত। বিষ -algia, প্ৰদাহ -itis আৰু ৰক্তক্ষৰণ -rrhagia, সেয়ে সেই তিনিটা "
      "শেষাংশই আন লক্ষণ কয়। "
      "পৰীক্ষা: '-plegia মানে পক্ষাঘাত।'"),
 38: ("Distal means farther from the point where the limb joins the trunk, so the fingers are distal to "
      "the wrist. Nearer the trunk is proximal, towards the head is cephalad or superior and the same "
      "side is ipsilateral, so those choices name other directions. "
      "Check: 'Distal means farther from the point of attachment.'",
      "Distal মানে অংগ শৰীৰৰ লগত সংযোগ হোৱা ঠাইৰপৰা বেছি আঁতৰত, সেয়ে আঙুলি কব্জিৰ distal। "
      "মূলৰ ওচৰত proximal, মূৰৰ ফালে cephalad বা superior আৰু একে কাষে ipsilateral, সেয়ে "
      "সেই বাছনিবোৰে আন দিশ কয়। "
      "পৰীক্ষা: 'Distal মানে সংযোগ স্থানৰপৰা বেছি আঁতৰত।'"),
}

REBUILD = {
 37: dict(
   q_en="The suffix -plegia in hemiplegia means",
   q_as="hemiplegia ত প্ৰত্যয় -plegia ৰ অৰ্থ কি",
   opts_en=["paralysis", "pain", "inflammation", "bleeding"],
   opts_as=["পক্ষাঘাত", "বিষ", "প্ৰদাহ", "ৰক্তক্ষৰণ"],
   correct=0),
 38: dict(
   q_en="The term distal means a position",
   q_as="distal শব্দই ক'ৰ অৱস্থান দেখুৱায়",
   opts_en=["nearer to the trunk", "towards the head", "on the same side of the body",
            "farther from the point of attachment"],
   opts_as=["শৰীৰৰ মূলৰ ওচৰত", "মূৰৰ ফালে", "শৰীৰৰ একে কাষে",
            "সংযোগ স্থানৰপৰা বেছি আঁতৰত"],
   correct=3),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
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
