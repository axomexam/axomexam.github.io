#!/usr/bin/env python3
"""Batch 1227 part A, DHS/DME nursing-paramedical maternal-child-health: explanations for rows 0-17,
row 15 rebuilt because it repeated the six month fact of rows 3 and 44, and the BCG option translated."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/maternal-child-health/'
     'question-001.json')

EXPL = {
 0: ("In a first labour the cervix effaces and opens to full in about 12 hours on average, and later "
     "labours are usually shorter. Two hours would be a precipitate labour, while 30 or 48 hours are "
     "far outside the normal range and suggest obstructed labour. "
     "Check: 'The first stage of labour in a primigravida lasts about 12 hours.'",
     "প্ৰথম প্ৰসৱত গৰ্ভাশয় মুখ সোনকালে মিলি প্ৰায় 12 ঘণ্টাত সম্পূৰ্ণ খুলি যায়, আৰু পিছৰ প্ৰসৱ "
     "সাধাৰণতে চুটি হয়। দুঘণ্টা অতি দ্ৰুত প্ৰসৱ, আনহাতে 30 বা 48 ঘণ্টা স্বাভাৱিক পৰিসৰৰ বহু "
     "বাহিৰত আৰু অৱৰোধ প্ৰসৱলৈ দেখুৱায়। "
     "পৰীক্ষা: 'প্ৰথম প্ৰসৱৰ প্ৰথম পৰ্যায় প্ৰায় 12 ঘণ্টা থাকে।'"),
 1: ("A healthy fetus at term keeps a heart rate between 120 and 160 beats per minute, and the rate is "
     "counted for a full minute between contractions. A rate near 100 or below, or above 180, is a "
     "warning of distress or arrhythmia, so the other ranges on offer are abnormal. "
     "Check: 'The normal fetal heart rate is 120 to 160 beats per minute.'",
     "সময়ত হোৱা স্বাস্থ্যৱান ভ্ৰুণৰ হৃদয়ৰ গতি প্ৰতি মিনিটত 120 ৰপৰা 160 বাৰ থাকে, আৰু সংকোচনৰ "
     "মাজত এমিনিট সম্পূৰ্ণ গনি লোৱা হয়। 100 বা তাতকৈ কম, বা 180 তকৈ বেছি গতি বিপদৰ চিন, সেয়ে "
     "বাকী পৰিসৰবোৰ অস্বাভাৱিক। "
     "পৰীক্ষা: 'স্বাভাৱিক ভ্ৰুণৰ হৃদয়ৰ গতি প্ৰতি মিনিটত 120 ৰপৰা 160 বাৰ।'"),
 2: ("Colostrum is the thick yellow milk of the first days and it carries immunoglobulin A and white "
     "cells that coat the newborn gut, which is why it is the first protection against infection. Its "
     "energy content is lower than mature milk, so the choice naming a single nutrient describes later "
     "milk rather than this first feed. "
     "Check: 'Colostrum is rich in antibodies.'",
     "ক'ল'ষ্ট্ৰাম প্ৰথম কেইদিনৰ ঘন হালধীয়া গাখীৰ, য'ত ইমিউন'গ্লবুলিন A আৰু শ্বেত কোষ থাকে যি "
     "নৱজাতকৰ অন্ত্ৰ ঢাকে, সেয়ে ই সংক্ৰমণৰ প্ৰথম সুৰক্ষা। ইয়াৰ শক্তিৰ পৰিমাণ পকা গাখীৰতকৈ কম, "
     "সেয়ে এটা পুষ্টিকৰ বস্তুৰ নাম লোৱা বাছনিয়ে পিছৰ গাখীৰলৈ দেখুৱায়। "
     "পৰীক্ষা: 'ক'ল'ষ্ট্ৰামত প্ৰচুৰ প্ৰতিদেহ থাকে।'"),
 3: ("Exclusive breast feeding means only breast milk, with no water or other liquid, for the first six "
     "months, because milk alone meets every need in that time. Two weeks or one month would leave the "
     "infant short, and two years describes the whole period of breast feeding, not the exclusive part. "
     "Check: 'Exclusive breast feeding is recommended for the first six months.'",
     "কেৱল স্তনপান মানে প্ৰথম ছমাহ কেৱল মাকৰ গাখীৰ, পানী বা আন তৰল নহয়, কাৰণ গাখীৰে সেই সময়ৰ "
     "সকলো প্ৰয়োজন পূৰায়। দুসপ্তাহ বা এমাহে শিশুক আধৰুৱা ৰাখে, আৰু দুবছৰে গোটেই স্তনপানৰ "
     "সময়লৈ দেখুৱায়, কেৱল প্ৰথম ছমাহলৈ নহয়। "
     "পৰীক্ষা: 'প্ৰথম ছমাহ কেৱল স্তনপান কৰিবলৈ কোৱা হয়।'"),
 4: ("Postpartum haemorrhage is blood loss of more than 500 ml after a vaginal delivery or more than "
     "1000 ml after a caesarean, with signs of volume loss. The smaller figures are far too little to "
     "count as haemorrhage, and the one before delivery describes a different event. "
     "Check: 'Postpartum haemorrhage is blood loss of more than 500 ml after vaginal delivery.'",
     "প্ৰসৱৰ পিছৰ ৰক্তক্ষৰণ মানে যোনিৰে প্ৰসৱৰ পিছত 500 মি.লি. তকৈ বেছি বা চিজাৰিয়ানৰ পিছত "
     "1000 মি.লি. তকৈ বেছি ৰক্ত যোৱা, লগতে ৰক্ত কমাৰ চিন। সৰু সংখ্যাবোৰ ৰক্তক্ষৰণৰ গণনাত "
     "নধৰে, আৰু প্ৰসৱৰ আগৰ সংখ্যাটো আন ঘটনা। "
     "পৰীক্ষা: 'প্ৰসৱৰ পিছৰ ৰক্তক্ষৰণ যোনিৰে প্ৰসৱৰ পিছত 500 মি.লি. তকৈ বেছি।'"),
 5: ("The Apgar score is taken at one minute to judge how the newborn tolerated labour and again at "
     "five minutes to see the response to any help given. Before birth, one hour and one day fall "
     "outside the timing the score was designed for, so none of them is the answer. "
     "Check: 'The Apgar score is assessed at one and five minutes after birth.'",
     "এপগাৰ স্ক'ৰ জন্মৰ এমিনিটত লোৱা হয় নৱজাতকে প্ৰসৱ কেনেকৈ সহিছিল চাবলৈ, আৰু পাঁচ মিনিটত "
     "দিয়া সহায়ৰ ফল চাবলৈ। জন্মৰ আগতে, এঘণ্টা বা এদিনত লোৱা স্ক'ৰৰ সময়সীমাৰ বাহিৰত পৰে, "
     "সেয়ে এটাও শুদ্ধ নহয়। "
     "পৰীক্ষা: 'এপগাৰ স্ক'ৰ জন্মৰ এমিনিট আৰু পাঁচ মিনিটত লোৱা হয়।'"),
 6: ("Any vaginal bleeding in pregnancy is a danger sign, because it may mean a threatened abortion, "
     "placenta praevia, abruption or preterm labour, so it is reported the same day. Mild nausea, a "
     "good appetite and mild backache are common discomforts of normal pregnancy. "
     "Check: 'Vaginal bleeding is a danger sign in pregnancy.'",
     "গৰ্ভাৱস্থাত যোনিৰে যিকোনো ৰক্তক্ষৰণ বিপদৰ চিন, কাৰণ ই গৰ্ভপাতৰ আশংকা, প্লাছেণ্টা প্ৰিভিয়া, "
     "প্লাছেণ্টা ফাটি যোৱা বা অকাল প্ৰসৱলৈ দেখুৱাব পাৰে, সেয়ে সেইদিনাই জনোৱা হয়। লাহৰ বমিৰ "
     "ভাব, ভোক ভাল আৰু লাহৰ পিঠিৰ বিষ স্বাভাৱিক গৰ্ভাৱস্থাৰ সাধাৰণ অসুবিধা। "
     "পৰীক্ষা: 'গৰ্ভাৱস্থাত যোনিৰ ৰক্তক্ষৰণ বিপদৰ চিন।'"),
 7: ("A newborn loses heat quickly because the skin surface is large against the body weight, and cold "
     "stress burns glucose and oxygen and can kill. Keeping the baby warm therefore prevents "
     "hypothermia, while jaundice, constipation and fever have other causes and are not prevented by "
     "warmth. "
     "Check: 'The newborn is kept warm mainly to prevent hypothermia.'",
     "নৱজাতকৰ ছালৰ কালি শৰীৰৰ ওজনৰ তুলনাত ডাঙৰ হোৱা বাবে সোনকালে তাপ হেৰুৱায়, আৰু ঠাণ্ডাৰ "
     "চাপে গ্লুক'জ আৰু অক্সিজেন খৰচ কৰি প্ৰাণ ল'ব পাৰে। সেয়ে উম ৰখাই হাইপ'থাৰ্মিয়া ৰোধ কৰে, "
     "আনহাতে জণ্ডিছ, কোষ্ঠবদ্ধতা আৰু জ্বৰৰ কাৰণ বেলেগ আৰু উমে ৰোধ নকৰে। "
     "পৰীক্ষা: 'নৱজাতকক মূলতঃ হাইপ'থাৰ্মিয়া ৰোধ কৰিবলৈ উম ৰখা হয়।'"),
 8: ("Newborns have low vitamin K stores and cannot yet make enough clotting factor, so an "
     "intramuscular dose at birth prevents haemorrhagic disease of the newborn. Beriberi, rickets and "
     "scurvy come from other vitamin deficiencies and are not prevented by vitamin K. "
     "Check: 'Vitamin K is given to a newborn to prevent haemorrhagic disease of the newborn.'",
     "নৱজাতকৰ ভিটামিন K ৰ ভাণ্ডাৰ কম আৰু ৰক্ত জমা কৰা উপাদান পৰ্যাপ্ত বনাব নোৱাৰে, সেয়ে জন্মতে "
     "পেশীত দিয়া ড'জে নৱজাতকৰ ৰক্তক্ষৰণ ৰোগ ৰোধ কৰে। বেৰিবেৰি, ৰিকেটছ আৰু স্কাৰ্ভি আন "
     "ভিটামিনৰ অভাৱৰপৰা হয় আৰু ভিটামিন K য়ে ৰোধ নকৰে। "
     "পৰীক্ষা: 'নৱজাতকৰ ৰক্তক্ষৰণ ৰোগ ৰোধ কৰিবলৈ ভিটামিন K দিয়া হয়।'"),
 9: ("The third stage runs from the birth of the baby to the delivery of the placenta and membranes, "
     "so it ends when the placenta is expelled. Full dilatation ends the first stage, the birth of the "
     "head belongs to the second, and membrane rupture may happen before labour begins. "
     "Check: 'The third stage of labour ends with expulsion of the placenta.'",
     "তৃতীয় পৰ্যায় শিশুৰ জন্মৰপৰা প্লাছেণ্টা আৰু পৰ্দা ওলোৱালৈ চলে, সেয়ে প্লাছেণ্টা ওলালেই "
     "শেষ হয়। সম্পূৰ্ণ খোলা হোৱাই প্ৰথম পৰ্যায় শেষ কৰে, মূৰৰ জন্ম দ্বিতীয় পৰ্যায়ৰ, আৰু "
     "পৰ্দা ফটা প্ৰসৱ আৰম্ভ হোৱাৰ আগতো হ'ব পাৰে। "
     "পৰীক্ষা: 'প্ৰসৱৰ তৃতীয় পৰ্যায় প্লাছেণ্টা ওলোৱাৰে শেষ হয়।'"),
 10: ("BCG, the vaccine against tuberculosis, is given at birth in India, together with the birth dose "
      "of oral polio vaccine and hepatitis B. Measles comes at nine to twelve months, the DPT booster "
      "at sixteen to twenty-four months, and typhoid later in the schedule. "
      "Check: 'BCG is given at birth in India.'",
      "যক্ষ্মাৰ বেক্টেৰিয়া বি.চি.জি. টীকা ভাৰতত জন্মতে দিয়া হয়, লগতে মৌখিক প'লিঅ' আৰু "
      "হেপাটাইটিছ বি ৰ জন্ম ড'জ। মীমাংসা ন গৰাকী মাহত, ডি.পি.টি. বুষ্টাৰ ষোল্লৰপৰা চৌবিশ মাহত "
      "আৰু টাইফইড তাৰ পিছত দিয়া হয়। "
      "পৰীক্ষা: 'ভাৰতত জন্মতে বি.চি.জি. দিয়া হয়।'"),
 11: ("Uterine atony, a uterus that stays soft and fails to contract after delivery, causes about "
      "seven of every ten cases of postpartum haemorrhage, so massage and a uterotonic come first. "
      "Infection, anaemia and a retained placenta can add to bleeding but are not the commonest cause. "
      "Check: 'The most common cause of postpartum haemorrhage is uterine atony.'",
      "গৰ্ভাশয়ৰ এট'নী, অৰ্থাৎ প্ৰসৱৰ পিছত গৰ্ভাশয় নৰম হৈ সংকুচিত নোহোৱা অৱস্থা, প্ৰসৱৰ পিছৰ "
      "ৰক্তক্ষৰণৰ প্ৰতি দহটাৰ প্ৰায় সাতটা কাৰণ, সেয়ে প্ৰথমে মালিচ আৰু গৰ্ভাশয় সংকোচক ঔষধ। "
      "সংক্ৰমণ, ৰক্তহীনতা আৰু প্লাছেণ্টা ৰৈ যোৱাই ৰক্তক্ষৰণ বঢ়ায় কিন্তু আটাইতকৈ সাধাৰণ কাৰণ নহয়। "
      "পৰীক্ষা: 'প্ৰসৱৰ পিছৰ ৰক্তক্ষৰণৰ আটাইতকৈ সাধাৰণ কাৰণ গৰ্ভাশয়ৰ এট'নী।'"),
 12: ("A birth weight below 2500 grams is low birth weight whatever the gestational age, and it raises "
      "the risk of infection, low glucose and breathing difficulty. Post term and macrosomic describe "
      "heavy babies, and normal weight sits above the cut-off. "
      "Check: 'A newborn under 2500 grams is low birth weight.'",
      "জন্মৰ ওজন 2500 গ্ৰামতকৈ কম হ'লে গৰ্ভকাল যিয়েই নহওক, তাক কম জন্ম ওজন বোলে, আৰু ই "
      "সংক্ৰমণ, কম গ্লুক'জ আৰু উশাহ কষ্টৰ আশংকা বঢ়ায়। প'ষ্ট টাৰ্ম আৰু মেক্ৰ'ছ'মিকে গধুৰ "
      "শিশুলৈ দেখুৱায়, আৰু স্বাভাৱিক ওজন এই সীমাৰ ওপৰত। "
      "পৰীক্ষা: '2500 গ্ৰামতকৈ কম ওজনৰ নৱজাতক কম জন্ম ওজন।'"),
 13: ("Combined pills stop the pituitary surge that ripens an egg, so no ovulation occurs and pregnancy "
      "cannot begin. They do not kill sperm, block the fallopian tube or thicken the uterine wall, and "
      "the cervical mucus change is only an added barrier. "
      "Check: 'Oral contraceptive pills act mainly by suppressing ovulation.'",
      "মিলিত টেবলেটে পিট্যুইটাৰিৰ সেই ঢৌ ৰোধ কৰে যি ডিম্বাণু পকায়, সেয়ে ডিম্বস্ফোটন নহয় আৰু "
      "গৰ্ভধাৰণ নহয়। ই শুক্ৰাণু নমাৰে, ফেল'পিয়ান নলী বন্ধ নকৰে বা গৰ্ভাশয়ৰ বেৰ নমোটাকৈ নকৰে, "
      "আৰু গৰ্ভাশয় মুখৰ শ্লেষ্মাৰ পৰিৱৰ্তন কেৱল অতিৰিক্ত বাধা। "
      "পৰীক্ষা: 'মৌখিক গৰ্ভনিৰোধক বড়িয়ে মূলতঃ ডিম্বস্ফোটন ৰোধ কৰে।'"),
 14: ("Severe headache with blurred vision suggests pre-eclampsia or eclampsia and needs same-day "
      "assessment with blood pressure and urine testing. Mild evening ankle swelling, food cravings and "
      "occasional heartburn are common in pregnancy and are mentioned at the next visit. "
      "Check: 'Report severe headache with blurred vision immediately.'",
      "তীব্ৰ মূৰৰ বিষ আৰু ধোঁৱা দেখা প্ৰি-এক্লাম্পছিয়া বা এক্লাম্পছিয়ালৈ দেখুৱায় আৰু সেইদিনাই "
      "ৰক্তচাপ আৰু প্ৰস্ৰাৱ পৰীক্ষাৰে মূল্যাংকন লাগে। লাহৰ গধূলিৰ ভৰি ওফন্দা, খাদ্যৰ হেঁপাহ "
      "আৰু মাজে মাজে বুকু জ্বলা গৰ্ভাৱস্থাত সাধাৰণ, পিছৰ ভ্ৰমণত জনোৱা হয়। "
      "পৰীক্ষা: 'তীব্ৰ মূৰৰ বিষ আৰু ধোঁৱা দেখিলে লগে লগে জনোৱা হয়।'"),
 15: ("Weight gain in pregnancy for a woman of normal body mass index is about 11 to 12 kilograms, "
      "made up of the baby, placenta, fluid, blood and fat stores. Two or five kilograms is too little "
      "for a healthy pregnancy, and 20 kilograms raises the risk of diabetes and a large baby. "
      "Check: 'Normal weight gain in pregnancy is about 11 to 12 kg.'",
      "স্বাভাৱিক বডি মাছ ইনডেক্স থকা মহিলাৰ গৰ্ভাৱস্থাত ওজন বৃদ্ধি প্ৰায় 11 ৰপৰা 12 কি.গ্ৰা., "
      "য'ত শিশু, প্লাছেণ্টা, তৰল, ৰক্ত আৰু চৰ্বি জমা থাকে। দুই বা পাঁচ কি.গ্ৰা. সুস্থ "
      "গৰ্ভাৱস্থালৈ অতি কম, আৰু 20 কি.গ্ৰা.ৱে মধুমেহ আৰু ডাঙৰ শিশুৰ আশংকা বঢ়ায়। "
      "পৰীক্ষা: 'গৰ্ভাৱস্থাত স্বাভাৱিক ওজন বৃদ্ধি প্ৰায় 11 ৰপৰা 12 কি.গ্ৰা.'"),
 16: ("A newborn is laid on the back to sleep, with the head turned and no pillow, because this keeps "
      "the airway open and lowers the risk of sudden infant death. Head down, prone and side-only "
      "positions each bring a risk of suffocation or obstruction. "
      "Check: 'A newborn sleeps on the back.'",
      "নৱজাতক পিঠিলৈ শুৱাই টোপনি যাবলৈ দিয়া হয়, মূৰ এফালে ঘূৰাই আৰু গাৰু নিদিয়াকৈ, কাৰণ এনে "
      "অৱস্থাত শ্বাসপথ খোলা থাকে আৰু হঠাতে শিশুৰ মৃত্যুৰ আশংকা কমে। মূৰ তল, পেটলৈ বা কেৱল "
      "একাষে শোৱাই উশাহ বন্ধ বা দম বন্ধৰ বিপদ আনে। "
      "পৰীক্ষা: 'নৱজাতক পিঠিলৈ শুৱাই টোপনি যাবলৈ দিয়া হয়।'"),
 17: ("Gestational diabetes is glucose intolerance that is first recognised during pregnancy; it "
      "usually settles after delivery but raises the later risk of type 2 diabetes. Diabetes that "
      "exists before pregnancy is a separate diagnosis, and in either case mother and baby need "
      "monitoring. "
      "Check: 'Gestational diabetes first appears during pregnancy.'",
      "গৰ্ভকালীন মধুমেহ মানে গৰ্ভাৱস্থাত প্ৰথম ধৰা পৰা গ্লুক'জ অসহিষ্ণুতা; ই প্ৰসৱৰ পিছত সাধাৰণতে "
      "শাম কাটে কিন্তু পিছত টাইপ 2 মধুমেহৰ আশংকা বঢ়ায়। গৰ্ভাৱস্থাৰ আগতে থকা মধুমেহ বেলেগ "
      "নিৰ্ণয়, আৰু দুয়ো অৱস্থাত মাক আৰু শিশুৰ পৰ্যবেক্ষণ লাগে। "
      "পৰীক্ষা: 'গৰ্ভকালীন মধুমেহ গৰ্ভাৱস্থাত প্ৰথম ওলায়।'"),
}

REBUILD = {
 15: dict(
   q_en="The normal weight gain in pregnancy for a woman of normal body mass index is about",
   q_as="স্বাভাৱিক বডি মাছ ইনডেক্স থকা মহিলাৰ গৰ্ভাৱস্থাত স্বাভাৱিক ওজন বৃদ্ধি প্ৰায়",
   opts_en=["2 kg", "5 kg", "11 to 12 kg", "20 kg"],
   opts_as=["2 কি.গ্ৰা.", "5 কি.গ্ৰা.", "11 ৰপৰা 12 কি.গ্ৰা.", "20 কি.গ্ৰা."],
   correct=2),
}

OPTIONS = {10: {3: "BCG (বি.চি.জি.)"}}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, spec in REBUILD.items():
        assert qs[row]['correct'] == spec['correct']
        qs[row]['q'] = {'en': spec['q_en'], 'as': spec['q_as']}
        qs[row]['options'] = [{'en': e, 'as': a} for e, a in zip(spec['opts_en'], spec['opts_as'])]
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    for row, fixes in OPTIONS.items():
        for idx, text in fixes.items():
            qs[row]['options'][idx]['as'] = text
    inline, newline = render.save(P, qs)
    print(f'part A rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
