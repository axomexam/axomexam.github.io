#!/usr/bin/env python3
"""Batch 1228 part C, DHS/DME nursing-paramedical medical-terminology: explanations for rows 34-49, with
rows 39, 41, 44, 46 and 48 rebuilt because row 39 had no correct option and the other four repeated an
earlier row."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/medical-terminology/'
     'question-001.json')

EXPL = {
 34: ("Bradycardia takes brady-, meaning slow, and -cardia, meaning heart, so it is a heart rate below "
      "60 beats a minute in an adult. A rate above 100 is tachycardia, an irregular rhythm is an "
      "arrhythmia and no beat at all is asystole, so those choices describe other findings. "
      "Check: 'Bradycardia is a heart rate slower than normal.'",
      "Bradycardia শব্দ brady- (লেহেম) আৰু -cardia (হৃদয়) ৰে গঠিত, সেয়ে ই প্ৰাপ্তবয়স্কত "
      "প্ৰতি মিনিটত 60 ৰ তল গতি। 100 ৰ ওপৰ tachycardia, অনিয়মীয়া ছন্দ arrhythmia আৰু একো "
      "স্পন্দন নথকা asystole, সেয়ে সেই বাছনিবোৰে আন লক্ষণ কয়। "
      "পৰীক্ষা: 'Bradycardia স্বাভাৱিকতকৈ লেহেম গতি।'"),
 35: ("The suffix -algia means pain, so neuralgia is nerve pain and myalgia muscle pain. Bleeding is "
      "-rrhagia, fever is -pyrexia and swelling is -oedema, so those three endings point to other "
      "findings than pain. "
      "Check: '-algia indicates pain.'",
      "প্ৰত্যয় -algia মানে বিষ, সেয়ে neuralgia স্নায়ুৰ বিষ আৰু myalgia পেশীৰ বিষ। ৰক্তক্ষৰণ "
      "-rrhagia, জ্বৰ -pyrexia আৰু ওফন্দা -oedema, সেয়ে সেই তিনিটা শেষাংশই বিষৰ সলনি আন "
      "লক্ষণলৈ দেখুৱায়। "
      "পৰীক্ষা: '-algia য়ে বিষ দেখুৱায়।'"),
 36: ("NPO stands for nil per os, which is Latin for nothing by mouth, so the patient has had no food "
      "or fluid since midnight and any oral drug is held. A new order, absence of pain and normal "
      "pupils are written in other words, so those choices misread the abbreviation. "
      "Check: 'NPO means the patient has taken nothing by mouth.'",
      "NPO মানে nil per os, লেটিনত মুখেৰে একো নহয়, সেয়ে ৰোগীয়ে মাজৰাতিৰপৰা একো খাদ্য বা "
      "তৰল লোৱা নাই আৰু মৌখিক ঔষধো বন্ধ থাকে। নতুন নিৰ্দেশ, বিষ নথকা আৰু স্বাভাৱিক পিউপিল "
      "বেলেগ শব্দৰে লিখা হয়, সেয়ে সেই বাছনিবোৰে সংক্ষেপটো ভুল পঢ়ে। "
      "পৰীক্ষা: 'NPO মানে ৰোগীয়ে মুখেৰে একো লোৱা নাই।'"),
 39: ("Tachypnoea takes tachy-, meaning fast, and -pnoea, meaning breathing, so it is a breathing rate "
      "above the normal range for age, more than 20 a minute in an adult. Slow, absent and painful "
      "breathing have their own terms, so those choices describe other patterns. "
      "Check: 'Tachypnoea means rapid breathing.'",
      "Tachypnoea শব্দ tachy- (দ্ৰুত) আৰু -pnoea (উশাহ) ৰে গঠিত, সেয়ে ই বয়সৰ স্বাভাৱিক "
      "পৰিসৰৰ ওপৰ উশাহৰ গতি, প্ৰাপ্তবয়স্কত প্ৰতি মিনিটত 20 ৰ ওপৰত। লেহেম, উশাহ নোহোৱা আৰু "
      "বিষোৱা উশাহৰ নিজৰ নাম আছে, সেয়ে সেই বাছনিবোৰে আন আৰ্হি কয়। "
      "পৰীক্ষা: 'Tachypnoea মানে দ্ৰুত উশাহ।'"),
 40: ("The prefix hypo- means below or under, so hypothyroidism is an underactive thyroid that makes too "
      "little hormone and slows the body down. An absent gland is agenesis, an overactive one is "
      "hyperthyroidism and an enlarged one is a goitre, so those choices need other words. "
      "Check: 'The prefix hypo- shows that the thyroid is underactive.'",
      "উপসৰ্গ hypo- মানে তল বা কম, সেয়ে hypothyroidism মানে কম সক্ৰিয় থাইৰয়ড যি কম হৰম'ন বনায় "
      "আৰু শৰীৰ লেহেম কৰে। গ্ৰন্থি নোহোৱা agenesis, বেছি সক্ৰিয় hyperthyroidism আৰু ডাঙৰ "
      "হোৱা goitre, সেয়ে সেই বাছনিবোৰলৈ আন শব্দ লাগে। "
      "পৰীক্ষা: 'hypo- উপসৰ্গই থাইৰয়ড কম সক্ৰিয় দেখুৱায়।'"),
 41: ("Hepat- means liver and -itis means inflammation, so hepatitis is inflammation of the liver, "
      "which is the term a surgeon would use for a swollen tender liver. The same ending with nephr-, "
      "gastr- and cardi- names the kidney, stomach and heart, so those choices point elsewhere. "
      "Check: 'Hepatitis means inflammation of the liver.'",
      "Hepat- মানে যকৃত আৰু -itis মানে প্ৰদাহ, সেয়ে hepatitis মানে যকৃতৰ প্ৰদাহ, যি ওফন্দা "
      "আৰু বিষোৱা যকৃতলৈ চিকিৎসকে ব্যৱহাৰ কৰা শব্দ। একে শেষাংশ nephr-, gastr- আৰু cardi- ৰ "
      "লগত দিলে বৃক্ক, পেট আৰু হৃদয়, সেয়ে সেই বাছনিবোৰে আন ঠাইলৈ দেখুৱায়। "
      "পৰীক্ষা: 'Hepatitis মানে যকৃতৰ প্ৰদাহ।'"),
 42: ("The suffix -scopy means looking inside with an instrument, so endoscopy is a visual examination "
      "of the gut with a scope. Removal is -ectomy, taking a sample is a biopsy and measuring pressure "
      "is manometry, so those three choices name other procedures. "
      "Check: '-scopy means visual examination with an instrument.'",
      "প্ৰত্যয় -scopy মানে যন্ত্ৰৰে ভিতৰলৈ চোৱা, সেয়ে endoscopy য়ে স্ক'পেৰে অন্ত্ৰৰ "
      "ভিতৰলৈ চোৱা পৰীক্ষা। আঁতৰোৱা -ectomy, নমুনা লোৱা biopsy আৰু চাপ জোখা manometry, সেয়ে "
      "সেই তিনিটা বাছনিয়ে আন পদ্ধতি কয়। "
      "পৰীক্ষা: '-scopy মানে যন্ত্ৰৰে ভিতৰলৈ চোৱা পৰীক্ষা।'"),
 43: ("Acute means that the condition began suddenly and will run a short course, so acute appendicitis "
      "starts within hours and needs early surgery. Inherited, untreatable and mild but long standing "
      "describe other features, and long standing is the word chronic. "
      "Check: 'Acute means a sudden onset and a short course.'",
      "Acute মানে অৱস্থা হঠাতে আৰম্ভ হৈ চুটি সময় চলিব, সেয়ে acute appendicitis ঘণ্টাৰ ভিতৰত "
      "আৰম্ভ হয় আৰু সোনকালে অপাৰেচন লাগে। বংশগত, চিকিৎসা নোহোৱা আৰু লাহৰ কিন্তু দীঘলীয়া "
      "আন বৈশিষ্ট্য, আৰু দীঘলীয়াক chronic বোলে। "
      "পৰীক্ষা: 'Acute মানে হঠাতে আৰম্ভ আৰু চুটি সময়।'"),
 44: ("Haem- means blood and -oma means a mass, so haematoma is a collection of blood outside a vessel, "
      "as under the skin after a blow. Urine, pus and bile have their own stems, so those three "
      "combining forms name other fluids. "
      "Check: 'Haem- refers to blood.'",
      "Haem- মানে ৰক্ত আৰু -oma মানে পিণ্ড, সেয়ে haematoma মানে ৰক্তনলীৰ বাহিৰত ৰক্ত জমা, "
      "যেনে আঘাতৰ পিছত ছালৰ তলত। প্ৰস্ৰাৱ, পুঁজ আৰু পিত্তৰ নিজৰ মূল শব্দ আছে, সেয়ে সেই "
      "তিনিটা সংযোগী ৰূপে আন তৰল কয়। "
      "পৰীক্ষা: 'Haem- য়ে ৰক্তলৈ দেখুৱায়।'"),
 45: ("In a vital sign line PR stands for pulse rate, the beats counted in a minute, and it sits next to "
      "BP for blood pressure, RR for respiratory rate and SpO2 for oxygen saturation. Pupil reaction, "
      "protein ratio and per rectum are written differently, so those choices misread the abbreviation. "
      "Check: 'PR stands for pulse rate.'",
      "জীৱন চিহ্নৰ শাৰীত PR মানে pulse rate, এমিনিটত গণা স্পন্দন, আৰু ইয়াৰ কাষত BP ৰক্তচাপ, "
      "RR উশাহৰ গতি আৰু SpO2 অক্সিজেন সম্পৃক্তি। Pupil reaction, protein ratio আৰু per rectum "
      "বেলেগকৈ লিখা হয়, সেয়ে সেই বাছনিবোৰে সংক্ষেপটো ভুল পঢ়ে। "
      "পৰীক্ষা: 'PR মানে pulse rate।'"),
 46: ("Yellowing of the skin and the whites of the eyes is jaundice, caused by a build-up of bilirubin "
      "in the blood. Cyanosis is bluish, pallor is pale and erythema is red, so those choices name the "
      "other colour changes a nurse records. "
      "Check: 'Yellow skin and eyes are called jaundice.'",
      "ছাল আৰু চকুৰ বগা অংশ হালধীয়া হোৱা অৱস্থাক jaundice বোলে, যাৰ কাৰণ ৰক্তত বিলিৰুবিন "
      "বাঢ়ি যোৱা। Cyanosis নীলাভ, pallor শেঁতা আৰু erythema ৰঙা, সেয়ে সেই বাছনিবোৰে নাৰ্ছে "
      "লিখা আন ৰঙৰ পৰিৱৰ্তন কয়। "
      "পৰীক্ষা: 'হালধীয়া ছাল আৰু চকুক jaundice বোলে।'"),
 47: ("Haem- means blood and -ptysis means spitting, so haemoptysis is coughing up blood from the "
      "airway. Blood in the stool is melaena, nose bleeding is epistaxis and vomiting blood is "
      "haematemesis, so those choices name other sites. "
      "Check: 'Haemoptysis means coughing up blood.'",
      "Haem- মানে ৰক্ত আৰু -ptysis মানে থু পেলোৱা, সেয়ে haemoptysis মানে শ্বাসপথৰপৰা ৰক্ত "
      "কাহি উলিওৱা। মলত ৰক্ত melaena, নাকৰ ৰক্তক্ষৰণ epistaxis আৰু ৰক্ত বমি haematemesis, "
      "সেয়ে সেই বাছনিবোৰে আন ঠাই কয়। "
      "পৰীক্ষা: 'Haemoptysis মানে ৰক্ত কাহি উলিওৱা।'"),
 48: ("An analgesic is a drug that relieves pain, from an- (without) and -algesia (pain). A drug that "
      "lowers fever is an antipyretic, one that kills bacteria is an antibiotic and one that lowers "
      "pressure is an antihypertensive, so those choices name other groups. "
      "Check: 'An analgesic relieves pain.'",
      "Analgesic এনে ঔষধ যি বিষ উপশম কৰে, an- (নোহোৱা) আৰু -algesia (বিষ) ৰপৰা। জ্বৰ কমোৱা "
      "ঔষধ antipyretic, জীৱাণু মৰা antibiotic আৰু চাপ কমোৱা antihypertensive, সেয়ে সেই "
      "বাছনিবোৰে আন শ্ৰেণী কয়। "
      "পৰীক্ষা: 'Analgesic য়ে বিষ উপশম কৰে।'"),
 49: ("Pre- means before and operative means operation, so preoperative means before surgery, the period "
      "of assessment and consent. Post- means after, peri- means around and intra- means during, so "
      "those three prefixes place the word at other times. "
      "Check: 'Preoperative means before surgery.'",
      "Pre- মানে আগত আৰু operative মানে অপাৰেচন, সেয়ে preoperative মানে অস্ত্ৰোপচাৰৰ আগত, "
      "অৰ্থাৎ মূল্যাংকন আৰু সম্মতিৰ সময়। Post- মানে পিছত, peri- মানে চাৰিওফালে আৰু intra- "
      "মানে সময়ত, সেয়ে সেই তিনিটা উপসৰ্গই শব্দটো আন সময়ত ৰাখে। "
      "পৰীক্ষা: 'Preoperative মানে অস্ত্ৰোপচাৰৰ আগত।'"),
}

REBUILD = {
 39: dict(
   q_en="The term tachypnoea means",
   q_as="tachypnoea শব্দৰ অৰ্থ কি",
   opts_en=["slow breathing", "absent breathing", "rapid breathing", "painful breathing"],
   opts_as=["লেহেম উশাহ", "উশাহ নোহোৱা", "দ্ৰুত উশাহ", "বিষোৱা উশাহ"],
   correct=2),
 41: dict(
   q_en="The medical term for inflammation of the liver is",
   q_as="যকৃতৰ প্ৰদাহৰ চিকিৎসা শব্দ কি",
   opts_en=["hepatitis", "nephritis", "gastritis", "carditis"],
   opts_as=["হেপাটাইটিছ", "নেফ্ৰাইটিছ", "গেষ্ট্ৰাইটিছ", "কাৰ্ডাইটিছ"],
   correct=0),
 44: dict(
   q_en="The combining form haem- in haematoma refers to",
   q_as="haematoma ত সংযোগী ৰূপ haem- য়ে ক'লৈ দেখুৱায়",
   opts_en=["urine", "blood", "pus", "bile"],
   opts_as=["প্ৰস্ৰাৱ", "ৰক্ত", "পুঁজ", "পিত্ত"],
   correct=1),
 46: dict(
   q_en="A patient's skin and the whites of the eyes look yellow. The clinical term for this finding is",
   q_as="ৰোগীৰ ছাল আৰু চকুৰ বগা অংশ হালধীয়া দেখা যায়। এই লক্ষণৰ চিকিৎসা শব্দ কি",
   opts_en=["cyanosis", "erythema", "pallor", "jaundice"],
   opts_as=["চাইন'ছিছ", "এৰিথিমা", "পেলৰ", "জণ্ডিছ"],
   correct=3),
 48: dict(
   q_en="An analgesic is a drug that",
   q_as="analgesic হ'ল এনে ঔষধ যি",
   opts_en=["lowers blood pressure", "relieves pain", "kills bacteria", "prevents infection"],
   opts_as=["ৰক্তচাপ কমায়", "বিষ উপশম কৰে", "জীৱাণু মাৰে", "সংক্ৰমণ ৰোধ কৰে"],
   correct=1),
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
    print(f'part C rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
