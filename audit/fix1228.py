#!/usr/bin/env python3
"""Batch 1228 part A, DHS/DME nursing-paramedical medical-terminology: explanations for rows 0-16."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/medical-terminology/'
     'question-001.json')

EXPL = {
 0: ("The prefix tachy- comes from the Greek word for swift, so it marks speed: tachycardia is a fast "
     "heart and tachypnoea fast breathing. Its opposite is brady-, which means slow, and the other "
     "choices describe size rather than rate. "
     "Check: 'The prefix tachy- means fast.'",
     "উপসৰ্গ tachy- গ্ৰীক শব্দৰপৰা আহিছে যাৰ অৰ্থ দ্ৰুত, সেয়ে ই গতি দেখুৱায়: tachycardia মানে "
     "দ্ৰুত হৃদয় আৰু tachypnoea মানে দ্ৰুত উশাহ। ইয়াৰ বিপৰীত brady-, যাৰ অৰ্থ লেহেম, আৰু বাকী "
     "বাছনিবোৰে গতিৰ সলনি আকাৰ দেখুৱায়। "
     "পৰীক্ষা: 'tachy- উপসৰ্গৰ অৰ্থ দ্ৰুত।'"),
 1: ("The suffix -itis marks inflammation of the part named before it, so gastritis is inflammation of "
     "the stomach and cystitis inflammation of the bladder. Bleeding, deficiency and tumour have their "
     "own endings, -rrhagia, -penia and -oma, so none of them is -itis. "
     "Check: '-itis indicates inflammation.'",
     "প্ৰত্যয় -itis য়ে ইয়াৰ আগত কোৱা অংগৰ প্ৰদাহ দেখুৱায়, সেয়ে gastritis মানে পেটৰ প্ৰদাহ আৰু "
     "cystitis মানে মূত্ৰাশয়ৰ প্ৰদাহ। ৰক্তক্ষৰণ, অভাৱ আৰু টিউমাৰৰ নিজৰ প্ৰত্যয় -rrhagia, -penia "
     "আৰু -oma, সেয়ে এটাও -itis নহয়। "
     "পৰীক্ষা: '-itis এ প্ৰদাহ দেখুৱায়।'"),
 2: ("The prefix dys- means difficult or disordered and the ending -pnoea means breathing, so the term "
     "means difficult breathing. Deep breathing, absent breathing and rapid breathing each have their "
     "own names, hyperventilation, apnoea and tachypnoea, so the other choices fit those terms. "
     "Check: 'The term means difficult breathing.'",
     "উপসৰ্গ dys- মানে কষ্টকৰ বা বিকৃত আৰু শেষৰ অংশ -pnoea মানে উশাহ, সেয়ে শব্দটোৰ অৰ্থ কষ্টকৰ "
     "উশাহ। গভীৰ উশাহ, উশাহ নোহোৱা আৰু দ্ৰুত উশাহৰ নিজৰ নিজৰ নাম আছে, hyperventilation, apnoea "
     "আৰু tachypnoea, সেয়ে বাকী বাছনিবোৰ সেইবোৰলৈ যায়। "
     "পৰীক্ষা: 'শব্দটোৰ অৰ্থ কষ্টকৰ উশাহ।'"),
 3: ("Hypo- means below, glyc- means sugar and -aemia means blood, so the term is low blood sugar. "
     "The same stem with hyper- gives high sugar, while the potassium and calcium terms use kalaemia and "
     "calcaemia, so those choices name other minerals. "
     "Check: 'Low blood sugar is hypoglycaemia.'",
     "Hypo- মানে তল, glyc- মানে শৰ্কৰা আৰু -aemia মানে ৰক্ত, সেয়ে শব্দটোৰ অৰ্থ ৰক্তত কম শৰ্কৰা। "
     "একে মূল শব্দৰ লগত hyper- দিলে বেছি শৰ্কৰা, আনহাতে পটাছিয়াম আৰু কেলছিয়ামৰ শব্দত kalaemia "
     "আৰু calcaemia, সেয়ে সেই বাছনিবোৰে আন খনিজ দেখুৱায়। "
     "পৰীক্ষা: 'ৰক্তত কম শৰ্কৰা hypoglycaemia।'"),
 4: ("Haem- means blood and -uria means urine, so the term is blood in the urine, which points to "
     "bleeding somewhere in the urinary tract. Pus, sugar and protein in the urine have their own terms, "
     "pyuria, glycosuria and proteinuria, so each of those choices names a different finding. "
     "Check: 'Haematuria means blood in the urine.'",
     "Haem- মানে ৰক্ত আৰু -uria মানে প্ৰস্ৰাৱ, সেয়ে শব্দটোৰ অৰ্থ প্ৰস্ৰাৱত ৰক্ত, যি মূত্ৰপথৰ "
     "ক'ৰবাত ৰক্তক্ষৰণলৈ দেখুৱায়। প্ৰস্ৰাৱত পুঁজ, শৰ্কৰা আৰু প্ৰ'টিনৰ নিজৰ নাম pyuria, "
     "glycosuria আৰু proteinuria, সেয়ে প্ৰতিটো বাছনিয়ে বেলেগ কথা কয়। "
     "পৰীক্ষা: 'Haematuria মানে প্ৰস্ৰাৱত ৰক্ত।'"),
 5: ("The prefix brady- means slow, so bradycardia is a slow heart and bradypnoea slow breathing. Tachy- "
     "is its opposite, and pre- and post- mark time rather than speed, so those three choices belong to "
     "other kinds of word. "
     "Check: 'The prefix brady- means slow.'",
     "উপসৰ্গ brady- মানে লেহেম, সেয়ে bradycardia মানে লেহেম হৃদয় আৰু bradypnoea মানে লেহেম উশাহ। "
     "Tachy- ইয়াৰ বিপৰীত, আৰু pre- আৰু post- য়ে গতিৰ সলনি সময় দেখুৱায়, সেয়ে সেই তিনিটা "
     "বাছনি আন ধৰণৰ শব্দ। "
     "পৰীক্ষা: 'brady- উপসৰ্গৰ অৰ্থ লেহেম।'"),
 6: ("Oedema is the build-up of fluid in the tissue spaces, and it shows as swelling that pits when a "
     "finger is pressed into it. Increased appetite, loss of sensation and difficulty in speech have "
     "their own terms, so none of them describes fluid in the tissues. "
     "Check: 'Oedema means swelling due to fluid accumulation.'",
     "Oedema মানে কলাৰ ফাঁকত তৰল জমা হোৱা, আৰু ই ওফন্দা ৰূপে দেখা যায় যি আঙুলিৰে টিপিলে "
     "খাপ খাই যায়। ভোক বঢ়া, অনুভূতি হেৰুওৱা আৰু কথা ক'ব নোৱাৰাৰ নিজৰ নিজৰ শব্দ আছে, সেয়ে "
     "এটাওৱে কলাত তৰল জমালৈ নেদেখুৱায়। "
     "পৰীক্ষা: 'Oedema মানে তৰল জমাৰপৰা ওফন্দা।'"),
 7: ("The suffix -ectomy means cutting out, so appendicectomy removes the appendix and hysterectomy "
     "removes the uterus. An opening is -ostomy, an incision is -otomy and a repair is -plasty, so those "
     "three endings belong to other operations. "
     "Check: '-ectomy means surgical removal.'",
     "প্ৰত্যয় -ectomy মানে কাটি উলিওৱা, সেয়ে appendicectomy য়ে এপেণ্ডিক্স উলিয়ায় আৰু "
     "hysterectomy য়ে গৰ্ভাশয় উলিয়ায়। ছিদ্ৰ কৰা -ostomy, কটা -otomy আৰু জোৰা লগোৱা -plasty, "
     "সেয়ে সেই তিনিটা শেষাংশই আন অপাৰেচনৰ। "
     "পৰীক্ষা: '-ectomy মানে শল্যচিকিৎসাৰে আঁতৰোৱা।'"),
 8: ("Tension is pressure and hyper- means above, so the term is raised blood pressure; it says nothing "
     "about temperature or pulse. Low pressure is hypotension, a raised temperature is fever and a low "
     "pulse is bradycardia, so those choices name other findings. "
     "Check: 'Hypertension means raised blood pressure.'",
     "Tension মানে চাপ আৰু hyper- মানে ওপৰ, সেয়ে শব্দটোৰ অৰ্থ ওখ ৰক্তচাপ; ই উষ্ণতা বা নাড়ীৰ "
     "বিষয়ে একো নকয়। কম চাপ hypotension, ওখ উষ্ণতা জ্বৰ আৰু কম নাড়ী bradycardia, সেয়ে সেই "
     "বাছনিবোৰে আন লক্ষণ দেখুৱায়। "
     "পৰীক্ষা: 'Hypertension মানে ওখ ৰক্তচাপ।'"),
 9: ("Cardia refers to the heart and tachy- means fast, so the term is a rapid heart rate, above 100 "
     "beats a minute in an adult. Bradycardia is slow, arrhythmia is an irregular rhythm and asystole is "
     "no beat at all, so each of those names something else. "
     "Check: 'A rapid heart rate is tachycardia.'",
     "Cardia মানে হৃদয় আৰু tachy- মানে দ্ৰুত, সেয়ে শব্দটোৰ অৰ্থ দ্ৰুত হৃদয়ৰ গতি, প্ৰাপ্তবয়স্কত "
     "প্ৰতি মিনিটত 100 ৰ ওপৰত। Bradycardia লেহেম, arrhythmia অনিয়মীয়া ছন্দ আৰু asystole একো "
     "স্পন্দন নাই, সেয়ে প্ৰতিটোৱে বেলেগ কথা কয়। "
     "পৰীক্ষা: 'দ্ৰুত হৃদয়ৰ গতি tachycardia।'"),
 10: ("The prefix hyper- means above, beyond or excessive, as in hypertension and hyperglycaemia. Hypo- "
      "is its opposite, meaning below or deficient, while intra- and para- mark position, so those "
      "choices describe place rather than amount. "
      "Check: 'Hyper- means above or excessive.'",
      "উপসৰ্গ hyper- মানে ওপৰ, অতিক্ৰম বা অতিৰিক্ত, যেনে hypertension আৰু hyperglycaemia। Hypo- "
      "ইয়াৰ বিপৰীত, অৰ্থাৎ তল বা অভাৱ, আনহাতে intra- আৰু para- য়ে স্থান দেখুৱায়, সেয়ে সেই "
      "বাছনিবোৰে পৰিমাণৰ সলনি ঠাই কয়। "
      "পৰীক্ষা: 'Hyper- মানে ওপৰ বা অতিৰিক্ত।'"),
 11: ("Anaemia is built from an-, meaning without, and -aemia, meaning blood, so it literally means a "
      "lack of blood, and in practice a low haemoglobin. Excess blood, clotting and infection of the "
      "blood have their own names, so the other choices describe different states. "
      "Check: 'Anaemia literally means lack of blood.'",
      "Anaemia শব্দ an- (অভাব) আৰু -aemia (ৰক্ত) ৰে গঠিত, সেয়ে আক্ষৰিক অৰ্থ ৰক্তৰ অভাৱ, আৰু "
      "ব্যৱহাৰত কম হিম'গ্লবিন। বেছি ৰক্ত, ৰক্ত জমা আৰু ৰক্তৰ সংক্ৰমণৰ নিজৰ নাম আছে, সেয়ে বাকী "
      "বাছনিবোৰে বেলেগ অৱস্থা কয়। "
      "পৰীক্ষা: 'Anaemia ৰ আক্ষৰিক অৰ্থ ৰক্তৰ অভাৱ।'"),
 12: ("Gastr- means stomach and -algia means pain, so the term is pain in the stomach. Inflammation is "
      "gastritis, bleeding is gastrorrhagia and an ulcer is named separately, so those choices need "
      "other endings than -algia. "
      "Check: 'Gastralgia means pain in the stomach.'",
      "Gastr- মানে পেট আৰু -algia মানে বিষ, সেয়ে শব্দটোৰ অৰ্থ পেটৰ বিষ। প্ৰদাহ gastritis, "
      "ৰক্তক্ষৰণ gastrorrhagia আৰু আলচাৰ বেলেগকৈ কোৱা হয়, সেয়ে সেই বাছনিবোৰলৈ -algia ৰ সলনি "
      "আন প্ৰত্যয় লাগে। "
      "পৰীক্ষা: 'Gastralgia মানে পেটৰ বিষ।'"),
 13: ("Nephr- is the combining form for the kidney, so nephritis is inflammation of the kidney and "
      "nephrology its study. Cardi- is the heart, pneum- the lung and hepat- the liver, so those three "
      "combining forms point to other organs. "
      "Check: 'Nephr- refers to the kidney.'",
      "Nephr- বৃক্কৰ সংযোগী ৰূপ, সেয়ে nephritis মানে বৃক্কৰ প্ৰদাহ আৰু nephrology তাৰ অধ্যয়ন। "
      "Cardi- হৃদয়, pneum- ফুসফুস আৰু hepat- যকৃত, সেয়ে সেই তিনিটা সংযোগী ৰূপে আন অংগলৈ "
      "দেখুৱায়। "
      "পৰীক্ষা: 'Nephr- য়ে বৃক্কলৈ দেখুৱায়।'"),
 14: ("Cyanosis is the bluish tinge of skin, lips and nail beds when the blood carries too little "
      "oxygen. Pallor is paleness, jaundice is yellowing and erythema is redness, so each of those "
      "choices names a different colour change. "
      "Check: 'Cyanosis is a bluish discolouration due to lack of oxygen.'",
      "Cyanosis মানে ছাল, ওঁঠ আৰু নখৰ গুড়িত নীলাভ ৰং, যি তেতিয়া হয় যেতিয়া ৰক্তত অক্সিজেন কম। "
      "Pallor শেঁতা, jaundice হালধীয়া আৰু erythema ৰঙা, সেয়ে প্ৰতিটো বাছনিয়ে বেলেগ ৰঙৰ "
      "পৰিৱৰ্তন কয়। "
      "পৰীক্ষা: 'Cyanosis অক্সিজেনৰ অভাৱত হোৱা নীলাভ ৰং।'"),
 15: ("The suffix -otomy means a cutting into, so laparotomy opens the abdomen and tracheotomy opens "
      "the windpipe. Removal is -ectomy, inflammation is -itis and enlargement is -megaly, so those "
      "endings belong to other procedures. "
      "Check: '-otomy means surgical incision.'",
      "প্ৰত্যয় -otomy মানে কাটি খোলা, সেয়ে laparotomy পেট খোলে আৰু tracheotomy শ্বাসনলী খোলে। "
      "আঁতৰোৱা -ectomy, প্ৰদাহ -itis আৰু ডাঙৰ হোৱা -megaly, সেয়ে সেই শেষাংশই আন পদ্ধতিৰ। "
      "পৰীক্ষা: '-otomy মানে শল্যচিকিৎসাৰে কটা।'"),
 16: ("Anti- means against and pyretic means fever, so an antipyretic lowers fever. It is not an "
      "antibiotic and not a pure painkiller, although fever and pain often come together, so those two "
      "choices name different groups of drug. "
      "Check: 'An antipyretic reduces fever.'",
      "Anti- মানে বিৰুদ্ধে আৰু pyretic মানে জ্বৰ, সেয়ে antipyretic য়ে জ্বৰ কমায়। ই "
      "এণ্টিবায়'টিক নহয় আৰু কেৱল ব্যথানাশকো নহয়, যদিও জ্বৰ আৰু বিষ প্ৰায়ে একেলগে আহে, সেয়ে "
      "সেই দুটা বাছনিয়ে বেলেগ ঔষধৰ শ্ৰেণী কয়। "
      "পৰীক্ষা: 'Antipyretic য়ে জ্বৰ কমায়।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part A rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
