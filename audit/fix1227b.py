#!/usr/bin/env python3
"""Batch 1227 part B, DHS/DME nursing-paramedical maternal-child-health: explanations for rows 18-45,
row 44 rebuilt because it repeated the six month fact, same shape as part A."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/maternal-child-health/'
     'question-001.json')

EXPL = {
 18: ("The cord carries two arteries that return blood from the fetus and one large vein that brings "
      "oxygenated blood to it, so the count is two arteries and one vein. Three of either does not "
      "occur, and the reversed count is the common trap. "
      "Check: 'The umbilical cord has two arteries and one vein.'",
      "নাভিৰ ডালিত দুটা ধমনী থাকে যি ভ্ৰুণৰপৰা ৰক্ত ঘূৰাই আনে, আৰু এটা ডাঙৰ শিৰা যি অক্সিজেনযুক্ত "
      "ৰক্ত তালৈ নিয়ে, সেয়ে গণনা দুটা ধমনী আৰু এটা শিৰা। তিনিটা ধমনী বা তিনিটা শিৰা নহয়, আৰু "
      "ওলোটাকৈ কোৱাটো সাধাৰণ ভুল। "
      "পৰীক্ষা: 'নাভিৰ ডালিত দুটা ধমনী আৰু এটা শিৰা থাকে।'"),
 19: ("True labour brings regular contractions that grow stronger and closer and are not relieved by "
      "rest, with a show and steady dilatation. Painless tightening, irregular pain that settles with "
      "rest and sudden weight gain belong to false labour or other causes. "
      "Check: 'Regular painful contractions that increase in strength are a sign of true labour.'",
      "প্ৰকৃত প্ৰসৱত নিয়মীয়া সংকোচন হয় যি শক্তিশালী আৰু ওচৰা-ওচৰি হয়, জিৰণিত নকমে, লগতে "
      "ৰক্তমিশ্ৰিত শ্লেষ্মা আৰু ক্ৰমাগত খোলা হোৱা দেখা যায়। বিষ নোহোৱা টান, জিৰণিত শাম কটা "
      "অনিয়মীয়া বিষ আৰু হঠাতে ওজন বঢ়া মিছা প্ৰসৱ বা আন কাৰণলৈ দেখুৱায়। "
      "পৰীক্ষা: 'শক্তি বঢ়োৱা নিয়মীয়া বিষোৱা সংকোচন প্ৰকৃত প্ৰসৱৰ চিন।'"),
 20: ("Breast feeding is started within one hour of birth, during the first skin-to-skin contact, "
      "because suckling is strongest then and it sets up the milk supply and bonding. One week, twelve "
      "hours and one day all miss that window and lower the chance of exclusive breast feeding. "
      "Check: 'Breast feeding is initiated within one hour of birth.'",
      "জন্মৰ এঘণ্টাৰ ভিতৰতে প্ৰথম ছালে-ছালে সংযোগৰ সময়ত স্তনপান আৰম্ভ কৰা হয়, কাৰণ তেতিয়া "
      "চুহাৰ শক্তি আটাইতকৈ বেছি আৰু ই গাখীৰৰ যোগান আৰু মমতা গঢ়ে। এসপ্তাহ, বাৰ ঘণ্টা বা এদিনে "
      "সেই সময় হেৰুৱায় আৰু কেৱল স্তনপানৰ সম্ভাৱনা কমায়। "
      "পৰীক্ষা: 'জন্মৰ এঘণ্টাৰ ভিতৰত স্তনপান আৰম্ভ কৰা হয়।'"),
 21: ("Pre-eclampsia is new hypertension after 20 weeks of pregnancy together with protein in the "
      "urine or other organ damage, and it can progress to fits. Low blood pressure, high blood sugar "
      "and low temperature belong to other conditions, so none of them defines it. "
      "Check: 'Pre-eclampsia is hypertension with protein in the urine.'",
      "প্ৰি-এক্লাম্পছিয়া মানে গৰ্ভাৱস্থাৰ 20 সপ্তাহৰ পিছত নতুনকৈ ওখ ৰক্তচাপ, লগতে প্ৰস্ৰাৱত "
      "প্ৰ'টিন বা আন অংগৰ ক্ষতি, আৰু ই মৃগীৰ দৰে খিঁচুনিলৈ বাঢ়িব পাৰে। কম ৰক্তচাপ, বেছি "
      "ৰক্ত শৰ্কৰা আৰু কম উষ্ণতা আন ৰোগৰ, সেয়ে এটাও ইয়াৰ সংজ্ঞা নহয়। "
      "পৰীক্ষা: 'প্ৰি-এক্লাম্পছিয়া ওখ ৰক্তচাপৰ লগত প্ৰস্ৰাৱত প্ৰ'টিন।'"),
 22: ("Mother-to-child transmission of HIV falls below two per cent when the mother takes "
      "antiretroviral treatment through pregnancy and delivery and the baby receives prophylaxis. "
      "Avoiding check-ups, stopping breast feeding alone and giving antibiotics do not touch the "
      "virus itself. "
      "Check: 'Antiretroviral treatment for mother and baby is the best way to prevent "
      "mother-to-child transmission of HIV.'",
      "মাকে গৰ্ভাৱস্থা আৰু প্ৰসৱৰ সময়ত এণ্টিৰিট্ৰ'ভাইৰেল চিকিৎসা ল'লে আৰু শিশুৱে প্ৰতিৰোধ "
      "ড'জ পালে মাকৰপৰা শিশুলৈ HIV যোৱাৰ হাৰ দুই শতাংশৰ তললৈ নামে। পৰীক্ষা এৰাই চলা, কেৱল "
      "স্তনপান বন্ধ কৰা আৰু এণ্টিবায়'টিকে ভাইৰাছত একো নকৰে। "
      "পৰীক্ষা: 'মাক আৰু শিশুৰ এণ্টিৰিট্ৰ'ভাইৰেল চিকিৎসাই মাকৰপৰা শিশুলৈ HIV ৰোধৰ শ্ৰেষ্ঠ উপায়।'"),
 23: ("The Apgar score grades heart rate, breathing effort, muscle tone, reflex response and colour, "
      "each from zero to two, for a total out of ten. Weight, length, head circumference and blood "
      "group are written down separately and are not part of the score. "
      "Check: 'Apgar scores heart rate, breathing, tone, reflex and colour.'",
      "এপগাৰ স্ক'ৰে হৃদয়ৰ গতি, উশাহৰ প্ৰচেষ্টা, পেশীৰ টান, প্ৰতিক্ৰিয়া আৰু শৰীৰৰ ৰং শ্ৰেণী "
      "কৰে, প্ৰতিটো শূন্যৰপৰা দুই, মুঠ দহৰ ভিতৰত। ওজন, দীঘ, মূৰৰ পৰিধি আৰু ৰক্ত গোট বেলেগকৈ "
      "লিখা হয় আৰু স্ক'ৰৰ ভিতৰত নপৰে। "
      "পৰীক্ষা: 'এপগাৰে হৃদয়ৰ গতি, উশাহ, পেশীৰ টান, প্ৰতিক্ৰিয়া আৰু ৰং নম্বৰ দিয়ে।'"),
 24: ("Complementary feeding starts at six months with soft mashed family food enriched with a little "
      "oil or ghee, offered by spoon two or three times a day and increased with age. Plain water, tea "
      "with biscuits and fruit juice alone give too little energy and protein for growth. "
      "Check: 'Start complementary feeding with mashed home food with added oil.'",
      "ছমাহত অতিৰিক্ত খাদ্য আৰম্ভ হয় ঘৰুৱা নৰম মছলাকৈ থেতেলা খাদ্যৰে, অলপ তেল বা ঘিঁউ মিহলাই, "
      "দিনত দুই বা তিনি বাৰ চামুচেৰে দি বয়সৰ লগত বঢ়োৱা হয়। কেৱল পানী, বিস্কুটৰ সৈতে চাহ "
      "আৰু কেৱল ফুলৰ ৰসে বৃদ্ধিলৈ অতি কম শক্তি আৰু প্ৰ'টিন দিয়ে। "
      "পৰীক্ষা: 'তেল মিহলোৱা ঘৰুৱা থেতেলা খাদ্যৰে অতিৰিক্ত খাদ্য আৰম্ভ কৰা হয়।'"),
 25: ("Cytotoxic drugs pass into breast milk and can harm the rapidly dividing cells of the baby, so "
      "breast feeding is stopped while the mother is on them. A common cold, prematurity and maternal "
      "anaemia are not contraindications, and milk remains the best feed in each of those situations. "
      "Check: 'A mother on a cytotoxic drug should not breast feed.'",
      "চাইট'টক্সিক ঔষধ স্তনৰ গাখীৰত সোমাই শিশুৰ দ্ৰুত বিভাজন হোৱা কোষৰ ক্ষতি কৰিব পাৰে, সেয়ে "
      "মাকে সেই ঔষধ খোৱা সময়ত স্তনপান বন্ধ ৰখা হয়। সাধাৰণ চৰ্দি, অকাল জন্ম আৰু মাকৰ ৰক্তহীনতা "
      "নিষেধ নহয়, আৰু সেই অৱস্থাত গাখীৰেই শ্ৰেষ্ঠ খাদ্য। "
      "পৰীক্ষা: 'চাইট'টক্সিক ঔষধ খোৱা মাকে স্তনপান নকৰিব।'"),
 26: ("The single measure that lowers maternal deaths most is a skilled birth attendant with emergency "
      "obstetric care at every delivery, because most deaths come from haemorrhage, sepsis and "
      "eclampsia, which can be treated when help is at hand. Buildings, fewer hospitals and delayed "
      "referral all make outcomes worse. "
      "Check: 'Skilled attendance at every birth reduces maternal mortality most.'",
      "মাতৃ মৃত্যু আটাইতকৈ বেছি কমোৱা এটা ব্যৱস্থা হ'ল প্ৰতিটো প্ৰসৱত দক্ষ প্ৰসৱ সহায়ক আৰু "
      "জৰুৰী প্ৰসূতি সেবা, কাৰণ বেছিভাগ মৃত্যু ৰক্তক্ষৰণ, ছেপ্সিছ আৰু এক্লাম্পছিয়াৰপৰা হয়, "
      "যিবোৰ সময়ত সহায় থাকিলে চিকিৎসা সম্ভৱ। অট্টালিকা, কম চিকিৎসালয় আৰু পলমকৈ পঠিওৱাই "
      "ফল বেয়া কৰে। "
      "পৰীক্ষা: 'প্ৰতিটো প্ৰসৱত দক্ষ সহায়কে মাতৃ মৃত্যু আটাইতকৈ বেছি কমায়।'"),
 27: ("Physiological jaundice appears after the first 24 hours, peaks around the third to fifth day "
      "and fades without treatment. Jaundice inside the first day, or one that lasts a month, is "
      "always pathological and needs investigation. "
      "Check: 'Physiological jaundice appears after 24 hours of birth.'",
      "শাৰীৰিক জণ্ডিছ প্ৰথম 24 ঘণ্টাৰ পিছত ওলায়, তৃতীয়ৰপৰা পঞ্চম দিনত শিখৰত থাকে আৰু চিকিৎসা "
      "নোহোৱাকৈয়ে শাম কাটে। প্ৰথম দিনতে ওলোৱা বা এমাহ জুৰি থকা জণ্ডিছ সদায় ৰোগজনিত আৰু "
      "পৰীক্ষা লাগে। "
      "পৰীক্ষা: 'শাৰীৰিক জণ্ডিছ জন্মৰ 24 ঘণ্টাৰ পিছত ওলায়।'"),
 28: ("An intrauterine device prevents pregnancy but gives no protection against sexually transmitted "
      "infection, so a barrier method is added when there is risk. It does not cause permanent "
      "infertility, and it is replaced only after years, not every month. "
      "Check: 'An intrauterine device does not protect against sexually transmitted infection.'",
      "গৰ্ভাশয়ৰ ভিতৰৰ সঁজুলিয়ে গৰ্ভধাৰণ ৰোধ কৰে কিন্তু যৌন সংক্ৰমণৰপৰা ৰক্ষা নিদিয়ে, সেয়ে "
      "বিপদ থাকিলে বাধা পদ্ধতি লগতে ব্যৱহাৰ কৰিব লাগে। ই স্থায়ী বন্ধ্যাত্ব নকৰে, আৰু কেইবছৰ "
      "পিছতহে সলনি কৰা হয়, মাহে মাহে নহয়। "
      "পৰীক্ষা: 'গৰ্ভাশয়ৰ ভিতৰৰ সঁজুলিয়ে যৌন সংক্ৰমণৰপৰা ৰক্ষা নিদিয়ে।'"),
 29: ("A sunken fontanelle means dehydration and a bulging one means raised intracranial pressure, so "
      "the nurse feels it with the baby lying quiet. Hair growth, hearing and blood group are assessed "
      "by other means and are not shown by the fontanelle. "
      "Check: 'The fontanelle is assessed for hydration and intracranial pressure.'",
      "মূৰৰ নৰম ঠাই ধঁ‌সি যোৱা মানে পানীৰ অভাৱ আৰু ফুলি থকা মানে মূৰৰ ভিতৰৰ চাপ বঢ়া, সেয়ে "
      "শিশুক শান্তকৈ শুৱাই নাৰ্ছে তাক চুই চায়। চুলিৰ বৃদ্ধি, শ্ৰৱণ শক্তি আৰু ৰক্ত গোট আন "
      "উপায়েৰে পৰীক্ষা কৰা হয়, নৰম ঠাইয়ে সেইবোৰ নেদেখুৱায়। "
      "পৰীক্ষা: 'পানীৰ অভাৱ আৰু মূৰৰ ভিতৰৰ চাপ চাবলৈ নৰম ঠাই পৰীক্ষা কৰা হয়।'"),
 30: ("A painless gush of watery fluid at 36 weeks means the membranes may have ruptured, so she is "
      "admitted for confirmation, a sterile speculum check and monitoring for infection and cord "
      "prolapse. Waiting at home, a hot bath or calling it urine leakage risks infection and cord "
      "compression. "
      "Check: 'Admit her for assessment because the membranes may have ruptured.'",
      "36 সপ্তাহত বিষ নোহোৱাকৈ পানীৰ দৰে তৰল হঠাতে ওলালে পৰ্দা ফাটি থাকিব পাৰে, সেয়ে নিশ্চিত "
      "কৰিবলৈ, জীৱাণুমুক্ত স্পেকুলাম পৰীক্ষালৈ আৰু সংক্ৰমণ তথা নাভিৰ ডালি তললৈ পৰাৰ পৰ্যবেক্ষণলৈ "
      "ভৰ্তি কৰা হয়। ঘৰত ৰ'লা, গৰম পানীত গা ধোৱা বা প্ৰস্ৰাৱ বুলি ভবাই সংক্ৰমণ আৰু নাভিৰ চাপৰ "
      "বিপদ আনে। "
      "পৰীক্ষা: 'পৰ্দা ফাটি থাকিব পাৰে বাবে মূল্যাংকনলৈ ভৰ্তি কৰা হয়।'"),
 33: ("A blood pressure of 150 by 100 with protein in the urine and a severe headache at 34 weeks is "
      "severe pre-eclampsia, which can progress to fits, so it is reported at once for magnesium "
      "sulphate and delivery planning. Reassurance, salt advice with a review next month or a "
      "painkiller alone would delay that care. "
      "Check: 'Report at once because this is severe pre-eclampsia.'",
      "34 সপ্তাহত ৰক্তচাপ 150 বাই 100, প্ৰস্ৰাৱত প্ৰ'টিন আৰু তীব্ৰ মূৰৰ বিষ মানে তীব্ৰ "
      "প্ৰি-এক্লাম্পছিয়া, যি খিঁচুনিলৈ বাঢ়িব পাৰে, সেয়ে লগে লগে মেগনেছিয়াম ছালফেট আৰু প্ৰসৱৰ "
      "পৰিকল্পনালৈ জনোৱা হয়। সান্ত্বনা, লুণ কমোৱাৰ পৰামৰ্শৰ সৈতে পিছৰ মাহত পুনৰ চোৱা বা কেৱল "
      "ব্যথানাশকে সেই চিকিৎসা পলম কৰায়। "
      "পৰীক্ষা: 'এইটো তীব্ৰ প্ৰি-এক্লাম্পছিয়া বাবে লগে লগে জনোৱা হয়।'"),
 34: ("A 2.2 kg term baby who feeds poorly has small glucose stores and burns them fast, so feeds are "
      "started early and often and the blood glucose is checked. Withholding feeds for six hours, "
      "giving only water or waiting for a strong demand all deepen the hypoglycaemia. "
      "Check: 'Feed early and often and check the blood glucose.'",
      "2.2 কি.গ্ৰা. ওজনৰ সময়ত হোৱা শিশুৱে কম খোৱাই গ্লুক'জৰ ভাণ্ডাৰ সৰু আৰু সোনকালে খৰচ কৰে, "
      "সেয়ে সোনকালে আৰু সঘনে খুৱাই ৰক্ত গ্লুক'জ পৰীক্ষা কৰা হয়। ছঘণ্টা খাদ্য বন্ধ ৰখা, কেৱল "
      "পানী দিয়া বা শিশুৱে জোৰকৈ বিচৰালৈ ৰ'লেই হাইপ'গ্লাইচিমিয়া গভীৰ হয়। "
      "পৰীক্ষা: 'সোনকালে আৰু সঘনে খুৱাই ৰক্ত গ্লুক'জ পৰীক্ষা কৰা হয়।'"),
 40: ("A child who has missed doses resumes the schedule at the point where it stopped; no dose "
      "already given is repeated and the series is not restarted. Giving only the nine month vaccines "
      "would leave the earlier doses out, and waiting until one year adds risk without benefit. "
      "Check: 'Start the schedule from where it stopped without restarting.'",
      "ড'জ বাদ পৰা শিশুৱে য'ত বন্ধ হৈছিল তাৰপৰাই সময়সূচী আগবঢ়ায়; আগতে দিয়া ড'জ পুনৰ নিদিয়ে "
      "আৰু শৃংখলা নতুনকৈ আৰম্ভ নকৰে। কেৱল ন মাহৰ টীকা দিলে আগৰ ড'জবোৰ বাদ পৰে, আৰু এ বছৰলৈ "
      "ৰ'লেই লাভ নোহোৱাকৈ বিপদ বঢ়ায়। "
      "পৰীক্ষা: 'য'ত বন্ধ হৈছিল তাৰপৰাই নতুনকৈ আৰম্ভ নকৰাকৈ সময়সূচী আগবঢ়োৱা হয়।'"),
 44: ("Birth spacing of at least 24 months after a delivery lets the mother rebuild her iron stores "
      "and weight and lowers the risk of preterm birth and low birth weight. Six months is too short "
      "for recovery, and 36 or 48 months is longer than most families need. "
      "Check: 'The recommended birth spacing after a normal delivery is at least 24 months.'",
      "প্ৰসৱৰ পিছত কমেও 24 মাহৰ ব্যৱধানত মাকৰ ৰক্তৰ ভাণ্ডাৰ আৰু ওজন ঘূৰি আহে আৰু অকাল প্ৰসৱ তথা "
      "কম জন্ম ওজনৰ আশংকা কমে। ছমাহ পুনৰুদ্ধাৰলৈ অতি কম, আৰু 36 বা 48 মাহ বেছিভাগ পৰিয়ালৰ "
      "প্ৰয়োজনতকৈ বেছি। "
      "পৰীক্ষা: 'স্বাভাৱিক প্ৰসৱৰ পিছত কমেও 24 মাহ ব্যৱধান ৰখাৰ পৰামৰ্শ।'"),
 45: ("Vomiting severe enough to cause weight loss at 12 weeks can bring dehydration, ketosis and "
      "electrolyte loss, so hydration, urine output and electrolytes are assessed and treatment "
      "started. Dry food with waiting, or an antiemetic given without assessment, misses the "
      "dehydration. "
      "Check: 'Assess hydration and electrolytes and report for treatment.'",
      "12 সপ্তাহত ওজন কমাৰ দৰে তীব্ৰ বমিয়ে পানীৰ অভাৱ, কিট'চিছ আৰু ইলেক্ট্ৰ'লাইট হেৰুওৱা আনিব "
      "পাৰে, সেয়ে পানীৰ অৱস্থা, প্ৰস্ৰাৱ আৰু ইলেক্ট্ৰ'লাইট পৰীক্ষা কৰি চিকিৎসা আৰম্ভ কৰা হয়। "
      "শুকান খাদ্যৰ সৈতে ৰ'লা বা পৰীক্ষা নকৰাকৈ বমিৰ ঔষধ দিয়াই পানীৰ অভাৱ ধৰিব নোৱাৰে। "
      "পৰীক্ষা: 'পানীৰ অৱস্থা আৰু ইলেক্ট্ৰ'লাইট পৰীক্ষা কৰি চিকিৎসালৈ জনোৱা হয়।'"),
}

REBUILD = {
 44: dict(
   q_en="The recommended interval between births after a normal delivery is at least",
   q_as="স্বাভাৱিক প্ৰসৱৰ পিছত পৰৱৰ্তী সন্তানৰ বাবে কমেও কিমান ব্যৱধান ৰাখিবলৈ কোৱা হয়",
   opts_en=["6 months", "24 months", "36 months", "48 months"],
   opts_as=["6 মাহ", "24 মাহ", "36 মাহ", "48 মাহ"],
   correct=1),
}


TEXT = {48: {('q', 'as'): "নৱজাতকৰ বয়স 30 মিনিট, মাকে ৱাৰ্ডলৈ যোৱালৈ স্তনপান পিছুৱাব বিচাৰে। নাৰ্ছে"}}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, spec in REBUILD.items():
        assert qs[row]['correct'] == spec['correct']
        qs[row]['q'] = {'en': spec['q_en'], 'as': spec['q_as']}
        qs[row]['options'] = [{'en': e, 'as': a} for e, a in zip(spec['opts_en'], spec['opts_as'])]
    for row, fixes in TEXT.items():
        for key, text in fixes.items():
            qs[row][key[0]][key[1]] = text
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part B rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
