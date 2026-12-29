#!/usr/bin/env python3
"""Batch 1229 part A, DHS/DME nursing-paramedical pharmacology: explanations for rows 0-15."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/pharmacology/'
     'question-001.json')

EXPL = {
 0: ("The oral route needs the tablet to dissolve, cross the gut wall and pass the liver before it "
     "reaches the blood, so absorption is the slowest and least complete. Intravenous is immediate, "
     "while intramuscular and sublingual reach the blood within minutes. "
     "Check: 'The oral route is the slowest for absorption.'",
     "মৌখিক পথত টেবলেট গলি অন্ত্ৰৰ বেৰ পাৰ হৈ যকৃতেদি ৰক্তত পৌঁছিব লাগে, সেয়ে শোষণ আটাইতকৈ "
     "লেহেম আৰু আটাইতকৈ কম সম্পূৰ্ণ। শিৰাৰ পথেৰে লগে লগে, আৰু পেশী বা জিভাৰ তলৰ পথেৰে "
     "মিনিটৰ ভিতৰত ৰক্তত পৌঁছে। "
     "পৰীক্ষা: 'শোষণৰ বাবে মৌখিক পথ আটাইতকৈ লেহেম।'"),
 1: ("Paracetamol lowers fever and relieves mild to moderate pain, so it is classed as an analgesic and "
     "antipyretic. It does not thin the blood, remove fluid or kill bacteria, so the other three classes "
     "belong to different drugs. "
     "Check: 'Paracetamol is an analgesic and antipyretic.'",
     "পেৰাচিটামলে জ্বৰ কমায় আৰু লাহৰৰপৰা মধ্যম বিষ উপশম কৰে, সেয়ে ই analgesic আৰু "
     "antipyretic শ্ৰেণীৰ। ই ৰক্ত পাতল নকৰে, তৰল নিষ্কাশন নকৰে বা জীৱাণু নমাৰে, সেয়ে বাকী "
     "তিনিটা শ্ৰেণী বেলেগ ঔষধৰ। "
     "পৰীক্ষা: 'পেৰাচিটামল analgesic আৰু antipyretic।'"),
 2: ("Paracetamol overdose is treated with N-acetylcysteine, which restores the liver's glutathione and "
     "neutralises the toxic metabolite, and it works best within eight hours. Vitamin K, atropine and "
     "naloxone reverse other poisons. "
     "Check: 'N-acetylcysteine is the antidote for paracetamol overdose.'",
     "পেৰাচিটামলৰ অতিমাত্ৰাত N-acetylcysteine দিয়া হয়, যি যকৃতৰ গ্লুটাথায়ন ঘূৰাই আনে আৰু "
     "বিষাক্ত পদাৰ্থ নিষ্ক্ৰিয় কৰে, আৰু আঠ ঘণ্টাৰ ভিতৰত আটাইতকৈ ভাল কাম কৰে। ভিটামিন K, "
     "এট্ৰ'পিন আৰু নেলক্স'নে আন বিষৰ প্ৰতিষেধক। "
     "পৰীক্ষা: 'পেৰাচিটামল অতিমাত্ৰাৰ প্ৰতিষেধক N-acetylcysteine।'"),
 3: ("Naloxone blocks the opioid receptor and reverses the respiratory depression of an opioid overdose "
     "within minutes, so it is the drug used for that emergency. Adrenaline, insulin and heparin treat "
     "allergy, diabetes and clots instead. "
     "Check: 'Naloxone reverses opioid overdose.'",
     "নেলক্স'নে অপিঅয়ড ৰিচেপ্টৰ অৱৰোধ কৰি অপিঅয়ডৰ অতিমাত্ৰাৰ উশাহ বন্ধা মিনিটৰ ভিতৰত ঘূৰাই "
     "আনে, সেয়ে সেই জৰুৰী অৱস্থাত এই ঔষধ দিয়া হয়। এড্ৰিনেলিন, ইনচুলিন আৰু হেপাৰিনে এলাৰ্জী, "
     "মধুমেহ আৰু পিণ্ডৰ চিকিৎসা কৰে। "
     "পৰীক্ষা: 'নেলক্স'নে অপিঅয়ডৰ অতিমাত্ৰা ঘূৰাই আনে।'"),
 4: ("Insulin is a protein, so it would be digested if swallowed; it is given by subcutaneous injection, "
     "with an intravenous drip used only in emergencies. A tablet, a routine bolus and a cream are wrong "
     "routes for insulin. "
     "Check: 'Insulin is given by subcutaneous injection.'",
     "ইনচুলিন প্ৰ'টিন, সেয়ে গিলিলে পচন হয়; ই ছালৰ তলত ইঞ্জেকচনেৰে দিয়া হয়, আৰু শিৰাৰ ড্ৰিপ "
     "কেৱল জৰুৰী অৱস্থাত। টেবলেট, নিয়মীয়া বলাছ আৰু ক্ৰিম ইনচুলিনৰ ভুল পথ। "
     "পৰীক্ষা: 'ইনচুলিন ছালৰ তলত ইঞ্জেকচনেৰে দিয়া হয়।'"),
 5: ("Streptomycin and the other aminoglycosides damage the eighth cranial nerve, which carries hearing "
     "and balance, so deafness and vertigo are the classic effects. Tooth staining, weight gain and hair "
     "loss belong to other drugs. "
     "Check: 'Streptomycin damages the eighth cranial nerve.'",
     "ষ্ট্ৰেপ্ট'মাইচিন আৰু আন এমিন'গ্লাইক'ছাইডে অষ্টম কৰ'টিকেল স্নায়ুৰ ক্ষতি কৰে, যি শ্ৰৱণ আৰু "
     "ভাৰসাম্য কঢ়িয়ায়, সেয়ে বধিৰতা আৰু মূৰ ঘূৰণা ইয়াৰ প্ৰচলিত প্ৰভাৱ। দাঁত ৰঙা হোৱা, ওজন "
     "বঢ়া আৰু চুলি সৰা আন ঔষধৰ। "
     "পৰীক্ষা: 'ষ্ট্ৰেপ্ট'মাইচিনে অষ্টম কৰ'টিকেল স্নায়ুৰ ক্ষতি কৰে।'"),
 6: ("Tetracycline acts against a wide range of gram positive and gram negative organisms, and also "
     "against rickettsiae and chlamydiae, so it is called broad spectrum. Vancomycin, penicillin G and "
     "streptomycin each cover a narrow range. "
     "Check: 'Tetracycline is a broad spectrum antibiotic.'",
     "টেট্ৰাছাইক্লিনে বহুতো গ্ৰাম পজিটিভ আৰু গ্ৰাম নেগেটিভ জীৱাণুৰ বিৰুদ্ধে কাম কৰে, লগতে "
     "ৰিকেট্ছিয়া আৰু ক্লামিডিয়াৰ বিৰুদ্ধেও, সেয়ে ইয়াক ব্ৰড স্পেক্ট্ৰাম বোলে। ভেনক'মাইচিন, "
     "পেনিচিলিন জি আৰু ষ্ট্ৰেপ্ট'মাইচিনে সৰু পৰিসৰ ঢাকে। "
     "পৰীক্ষা: 'টেট্ৰাছাইক্লিন ব্ৰড স্পেক্ট্ৰাম এণ্টিবায়'টিক।'"),
 7: ("Warfarin blocks the vitamin K dependent clotting factors, so its effect is measured by the "
     "prothrombin time and reported as the INR, which guides the dose. Glucose, calcium and urine pH "
     "measure other things. "
     "Check: 'A patient on warfarin is monitored by prothrombin time or INR.'",
     "ৱাৰফেৰিনে ভিটামিন K নিৰ্ভৰ ৰক্ত জমা উপাদান অৱৰোধ কৰে, সেয়ে ইয়াৰ প্ৰভাৱ প্ৰ'থ্ৰম্বিন "
     "সময়ৰে জোখা হয় আৰু INR ৰূপে লিখা হয়, যি ড'জ নিৰ্ণয় কৰে। গ্লুক'জ, কেলছিয়াম আৰু প্ৰস্ৰাৱৰ "
     "pH য়ে আন কথা জোখে। "
     "পৰীক্ষা: 'ৱাৰফেৰিন লোৱা ৰোগীক প্ৰ'থ্ৰম্বিন সময় বা INR ৰে চোৱা হয়।'"),
 8: ("Furosemide blocks sodium reabsorption in the loop of Henle, so salt and water are lost in the "
     "urine and the drug is a diuretic. Ranitidine, salbutamol and diazepam act on acid, airways and the "
     "brain. "
     "Check: 'Furosemide is a diuretic.'",
     "ফুৰ'ছেমাইডে হেনলিৰ লুপত ছ'ডিয়াম পুনৰ শোষণ অৱৰোধ কৰে, সেয়ে লুণ আৰু পানী প্ৰস্ৰাৱেৰে "
     "ওলাই যায় আৰু ঔষধটো ডাইইউৰেটিক। ৰেনিটিডিন, ছালবিউটামল আৰু ডায়াজেপামে অম্ল, শ্বাসপথ আৰু "
     "মগজুত কাম কৰে। "
     "পৰীক্ষা: 'ফুৰ'ছেমাইড ডাইইউৰেটিক।'"),
 9: ("OD comes from the Latin omne in die, once a day, while BD is twice a day, QID four times a day "
     "and PRN as needed. Reading OD as four hourly would give a dangerous overdose of a once daily drug. "
     "Check: 'OD means once daily.'",
     "OD লেটিন omne in die ৰপৰা আহিছে, অৰ্থাৎ দিনে এবাৰ, আনহাতে BD দিনে দুবাৰ, QID দিনে চাৰিবাৰ "
     "আৰু PRN প্ৰয়োজনত। OD ক চাৰি ঘণ্টাৰ মূৰে মূৰে বুলি পঢ়িলে বিপদজনক অতিমাত্ৰা হ'ব। "
     "পৰীক্ষা: 'OD মানে দিনে এবাৰ।'"),
 10: ("Vitamin A forms rhodopsin, the pigment that lets the eye adapt to dim light, so its deficiency "
      "causes night blindness. B12, C and D deficiency cause anaemia, scurvy and rickets instead. "
      "Check: 'Vitamin A deficiency causes night blindness.'",
      "ভিটামিন A য়ে ৰ'ডপ্ছিন গঢ়ে, যি আন্ধাৰত চকু খাপ খুৱাবলৈ সহায় কৰে, সেয়ে ইয়াৰ অভাৱত "
      "ৰাতি চকু নেদেখা হয়। B12, C আৰু D ৰ অভাৱে ৰক্তহীনতা, স্কাৰ্ভি আৰু ৰিকেটছ কৰে। "
      "পৰীক্ষা: 'ভিটামিন A ৰ অভাৱত ৰাতি চকু নেদেখা হয়।'"),
 11: ("Adrenaline opens the airway, raises the blood pressure and stops the swelling of anaphylaxis, so "
      "it is the first drug in anaphylactic shock. It would be dangerous in high blood pressure, and it "
      "treats neither constipation nor insomnia. "
      "Check: 'Adrenaline is the drug of choice for anaphylactic shock.'",
      "এড্ৰিনেলিনে শ্বাসপথ খোলে, ৰক্তচাপ বঢ়ায় আৰু এনাফাইলেক্সিছৰ ওফন্দা বন্ধ কৰে, সেয়ে "
      "এনাফাইলেক্টিক শ্বকত ই প্ৰথম ঔষধ। উচ্চ ৰক্তচাপত ই বিপদজনক, আৰু কোষ্ঠবদ্ধতা বা নিদ্ৰাহীনতা "
      "নুপশমে। "
      "পৰীক্ষা: 'এনাফাইলেক্টিক শ্বকত এড্ৰিনেলিন পছন্দৰ ঔষধ।'"),
 12: ("A rapid intravenous push of potassium raises the blood level within seconds and can stop the "
      "heart, so potassium is always diluted and given slowly with monitoring. Hair loss, tooth decay "
      "and weight gain are not the danger of a bolus. "
      "Check: 'A rapid intravenous push of potassium can cause cardiac arrest.'",
      "পটাছিয়াম শিৰাৰে দ্ৰুত ঠেলি দিলে ৰক্তত ইয়াৰ পৰিমাণ ছেকেণ্ডৰ ভিতৰত বাঢ়ি হৃদয় বন্ধ কৰিব "
      "পাৰে, সেয়ে পটাছিয়াম সদায় পাতল কৰি লেহেমকৈ পৰ্যবেক্ষণৰ সৈতে দিয়া হয়। চুলি সৰা, দাঁত "
      "নষ্ট আৰু ওজন বঢ়া বলাছৰ বিপদ নহয়। "
      "পৰীক্ষা: 'পটাছিয়াম দ্ৰুত ঠেলি দিলে হৃদয় বন্ধ হ'ব পাৰে।'"),
 13: ("Heparin blocks clotting factors in the blood and is used to prevent and treat clots, so it is an "
      "anticoagulant. Paracetamol and metformin act elsewhere, and low dose aspirin is an antiplatelet "
      "rather than an anticoagulant. "
      "Check: 'Heparin is an anticoagulant.'",
      "হেপাৰিনে ৰক্তৰ ৰক্ত জমা উপাদান অৱৰোধ কৰি পিণ্ড ৰোধ আৰু চিকিৎসা কৰে, সেয়ে ই "
      "এণ্টিক'এগুলেণ্ট। পেৰাচিটামল আৰু মেটফৰ্মিনে আন ঠাইত কাম কৰে, আৰু কম মাত্ৰাৰ এছপিৰিন "
      "এণ্টিপ্লেটলেট, এণ্টিক'এগুলেণ্ট নহয়। "
      "পৰীক্ষা: 'হেপাৰিন এণ্টিক'এগুলেণ্ট।'"),
 14: ("Half-life is the time taken for the plasma concentration to fall by half, and it decides how "
      "often a dose is needed and how long a drug acts. Recovery time, full action and manufacture "
      "describe other things. "
      "Check: 'Half-life is the time for the plasma concentration to fall by half.'",
      "হাফ-লাইফ মানে ৰক্তৰ প্লাজমাত ঔষধৰ ঘনত্ব আধালৈ নামিবলৈ লগা সময়, আৰু ই কিমান সময়ৰ "
      "মূৰে ড'জ লাগে আৰু ঔষধ কিমান সময় কাম কৰে তাক নিৰ্ণয় কৰে। আৰোগ্যৰ সময়, সম্পূৰ্ণ ক্ৰিয়া "
      "আৰু উৎপাদন বেলেগ কথা। "
      "পৰীক্ষা: 'হাফ-লাইফ মানে প্লাজমাৰ ঘনত্ব আধালৈ নামিবলৈ লগা সময়।'"),
 15: ("Tetracyclines bind calcium in growing teeth and bone, so they stain teeth brown and are avoided "
      "in children under eight and in pregnancy. Penicillins, aminoglycosides and macrolides do not "
      "produce this staining. "
      "Check: 'Tetracyclines can stain the teeth of children.'",
      "টেট্ৰাছাইক্লিনে বাঢ়ি থকা দাঁত আৰু হাড়ৰ কেলছিয়ামৰ লগত বান্ধ খায়, সেয়ে দাঁত মটীয়া "
      "ৰঙৰ হয় আৰু আঠ বছৰৰ তলৰ শিশু আৰু গৰ্ভাৱস্থাত ইয়াৰ পৰা বিৰত থকা হয়। পেনিচিলিন, "
      "এমিন'গ্লাইক'ছাইড আৰু মেক্ৰ'লাইডে এনে ৰং নকৰে। "
      "পৰীক্ষা: 'টেট্ৰাছাইক্লিনে শিশুৰ দাঁত ৰঙা কৰিব পাৰে।'"),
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
