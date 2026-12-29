#!/usr/bin/env python3
"""Batch 1226 part A, DHS/DME nursing-paramedical medical-surgical-nursing: explanations for rows 0-19,
written to the owner's shape (the rule that decides it, what the wrong choice would say, a Check line)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/medical-surgical-nursing/'
     'question-001.json')

EXPL = {
 0: ("A myocardial infarction causes crushing central chest pain that spreads to the left arm, jaw or "
     "back, because heart muscle is starved of blood. Ankle pain, scalp itching and blurred near "
     "vision belong to other systems and none of them follows a cardiac pattern. "
     "Check: 'Crushing chest pain radiating to the left arm is the classic symptom of myocardial "
     "infarction.'",
     "মাইঅ'কাৰ্ডিয়েল ইনফাৰ্কচনত বুকুৰ মাজত চেপি ধৰা বিষ হয় যি বাওঁ হাত, চেলু বা পিঠিলৈ বিয়পে, "
     "কাৰণ হৃদপেশীত ৰক্ত নোপোৱা হয়। ভৰিৰ গাঁঠিৰ বিষ, মূৰৰ ছালৰ খজুৱতি আৰু ওচৰৰ দৃষ্টি ধোঁৱা হোৱা "
     "আন তন্ত্ৰৰ, ইয়াৰ এটাও হৃদযন্ত্ৰৰ আৰ্হি নহয়। "
     "পৰীক্ষা: 'বাওঁ হাতলৈ বিয়পা চেপি ধৰা বুকুৰ বিষ মাইঅ'কাৰ্ডিয়েল ইনফাৰ্কচনৰ প্ৰচলিত লক্ষণ।'"),
 1: ("A fractured femur lets marrow fat enter torn veins, and that fat lodges in the small vessels of "
     "the lungs as a fat embolism, usually a day or two after the injury. Diabetes, asthma and anaemia "
     "are not produced by a broken bone, and the limb is immobilised early to lower this risk. "
     "Check: 'A patient with a fractured femur is most at risk of fat embolism.'",
     "ভঙা ফিমাৰে মজ্জাৰ চৰ্বি ছিঁড়া শিৰাত সোমাবলৈ দিয়ে, আৰু সেই চৰ্বিয়ে ফুসফুসৰ সৰু ৰক্তনলীত "
     "লাগি চৰ্বিৰ এম্ব'লিজম হয়, সাধাৰণতে আঘাতৰ এদিন বা দুদিনৰ পিছত। মধুমেহ, হাঁপানি আৰু ৰক্তহীনতা "
     "ভঙা হাড়ে নজনমায়, আৰু এই বিপদ কমাবলৈ অংগটো সোনকালে স্থিৰ কৰা হয়। "
     "পৰীক্ষা: 'ভঙা ফিমাৰ থকা ৰোগীৰ চৰ্বিৰ এম্ব'লিজমৰ বিপদ আটাই বেছি।'"),
 2: ("After abdominal surgery the wound is watched for bleeding, separation and infection, and early "
     "mobilisation keeps the chest clear, the gut moving and the legs free of clots. Keeping the "
     "patient flat for a week, withholding fluids and skipping observation would each add a "
     "complication instead of preventing one. "
     "Check: 'Monitor the wound and encourage early mobilisation after abdominal surgery.'",
     "পেটৰ অস্ত্ৰোপচাৰৰ পিছত ঘা ৰক্তক্ষৰণ, ফাটি যোৱা আৰু সংক্ৰমণলৈ চোৱা হয়, আৰু সোনকালে লৰচৰ "
     "কৰালে বুকু পৰিষ্কাৰ, অন্ত্ৰ চলাচল আৰু ভৰিত পিণ্ড নোহোৱা হয়। ৰোগীক এসপ্তাহ সমান শুৱাই ৰখা, "
     "তৰল বন্ধ ৰখা আৰু পৰ্যবেক্ষণ নকৰা — প্ৰতিটোৱে জটিলতা বঢ়ায়। "
     "পৰীক্ষা: 'পেটৰ অস্ত্ৰোপচাৰৰ পিছত ঘালৈ চোৱা আৰু সোনকালে লৰচৰ কৰোৱা হয়।'"),
 3: ("In diabetic ketoacidosis the body burns fat and makes ketones, and acetone among them is "
     "breathed out, so the breath smells fruity or like nail polish remover. Ammonia points to liver "
     "or kidney failure, garlic to a swallowed substance and alcohol to drinking. "
     "Check: 'The breath in diabetic ketoacidosis smells of acetone.'",
     "ডায়েবেটিক কিট'এচিড'চিছত শৰীৰে চৰ্বি জ্বলাই কিট'ন বনায়, আৰু তাৰে এছিট'ন উশাহৰ সৈতে ওলাই "
     "যায়, সেয়ে উশাহত ফলীয়া বা নেইল পলিছ ৰিম'ভাৰৰ দৰে গোন্ধ হয়। এম'নিয়া যকৃত বা বৃক্ক বিকললৈ, "
     "নহৰুৱে গিলা বস্তুলৈ আৰু এলকহ'লে পিয়াহলৈ দেখুৱায়। "
     "পৰীক্ষা: 'ডায়েবেটিক কিট'এচিড'চিছত উশাহত এছিট'নৰ গোন্ধ হয়।'"),
 4: ("An upright sitting position lets the diaphragm drop and the neck and chest muscles help, and it "
     "takes the weight of the abdominal organs off the chest, so breathing is easier. Lying flat, "
     "head-down or prone each pushes the diaphragm up and makes the breathlessness worse. "
     "Check: 'A patient with severe breathlessness is nursed upright in a sitting position.'",
     "পোনে বহি থকা অৱস্থাত মধ্যচ্ছদা তললৈ নামে, ডিঙি আৰু বুকুৰ পেশীয়ে সহায় কৰে, আৰু পেটৰ অংগৰ "
     "ভাৰ বুকুৰপৰা আঁতৰে, সেয়ে উশাহ লোৱা সহজ হয়। সমান শোৱা, মূৰ তল কৰি শোৱা বা পেটলৈ শোৱা — "
     "প্ৰতিটোৱে মধ্যচ্ছদাক ওপৰলৈ ঠেলে আৰু উশাহ কষ্ট বঢ়ায়। "
     "পৰীক্ষা: 'তীব্ৰ উশাহ কষ্ট থকা ৰোগীক পোনে বহুৱাই ৰখা হয়।'"),
 5: ("A colostomy brings a loop of colon to the abdominal wall so stool leaves before the diseased or "
     "removed segment. An opening into the bladder is a cystostomy, into the trachea a tracheostomy "
     "and into the stomach a gastrostomy, so those three names belong to other organs. "
     "Check: 'A colostomy is an opening made in the colon.'",
     "ক'ল'ষ্টমিয়ে ক'লনৰ এটা অংশ পেটৰ বেৰলৈ আনে, যাতে ৰোগগ্ৰস্ত বা কটা অংশৰ আগতে মল ওলায়। "
     "মূত্ৰাশয়লৈ ছিদ্ৰ ছিষ্ট'ষ্টমি, শ্বাসনলীলৈ ট্ৰেকিঅ'ষ্টমি আৰু পেটলৈ গেষ্ট্ৰ'ষ্টমি, সেয়ে সেই "
     "তিনিটা নাম আন অংগৰ। "
     "পৰীক্ষা: 'ক'ল'ষ্টমি ক'লনত কৰা ছিদ্ৰ।'"),
 6: ("When the circulating volume falls, the heart beats faster and the vessels narrow to hold the "
     "blood pressure up, so a rising pulse is the earliest measurable sign and the pressure falls only "
     "later. A falling pulse, a drop in temperature and a rise in urine output do not fit a shrinking "
     "volume. "
     "Check: 'A rising pulse rate is usually the first sign of hypovolaemic shock.'",
     "ৰক্তৰ পৰিমাণ কমিলে হৃদয়ে দ্ৰুত চালিত হয় আৰু নলী সৰু হৈ ৰক্তচাপ ধৰি ৰাখে, সেয়ে বাঢ়ি যোৱা "
     "নাড়ীৰ গতি প্ৰথম জোখা চিন আৰু চাপ পিছতহে নামে। নাড়ী কমা, উষ্ণতা নামা আৰু প্ৰস্ৰাৱ বঢ়া — "
     "এটাও ৰক্ত কমাৰ লগত নিমিলে। "
     "পৰীক্ষা: 'বাঢ়ি যোৱা নাড়ীৰ গতি হাইপ'ভলেমিক শ্বকৰ প্ৰথম চিন।'"),
 7: ("Blood stagnates in the leg veins during bed rest and clots, and a clot can break away and travel "
     "to the lungs as a pulmonary embolism. Muscle wasting, weaker lungs and slower healing are the "
     "other costs, so more muscle and faster healing are the opposite of what immobility brings. "
     "Check: 'Prolonged bed rest puts the patient at risk of deep vein thrombosis.'",
     "শয্যাত দীঘলীয়া সময় থকিলে ভৰিৰ শিৰাত ৰক্ত জমা হৈ পিণ্ড হয়, আৰু পিণ্ড ভাঙি ফুসফুসলৈ "
     "গৈ পালম'নেৰী এম্ব'লিজম কৰে। পেশী ক্ষয়, দুৰ্বল ফুসফুস আৰু লেহেমীয়া আৰোগ্য অচলতাৰ আন "
     "ক্ষতি, সেয়ে পেশী বঢ়া আৰু সোনকালে আৰোগ্য হোৱা অচলতাৰ ফল নহয়। "
     "পৰীক্ষা: 'দীঘলীয়া শয্যা বিশ্ৰামে ডিপ ভেইন থ্ৰম্ব'চিছৰ বিপদ আনে।'"),
 8: ("A clean wound heals in three overlapping phases: inflammation clears debris, proliferation lays "
     "down new tissue and maturation strengthens the scar over months. Infection, sepsis and necrosis "
     "describe complications, and clotting alone or scarring alone leaves out most of the process. "
     "Check: 'Normal healing passes through inflammation, proliferation and maturation.'",
     "পৰিষ্কাৰ ঘা তিনিটা ওপৰা-উপৰি পৰ্যায়েৰে আৰোগ্য হয়: প্ৰদাহে আৱৰ্জনা পৰিষ্কাৰ কৰে, "
     "প্ৰ'লিফাৰেচনে নতুন কলা সজায় আৰু পৰিপক্বতাই মাহৰ ভিতৰত দাগ মজবুত কৰে। সংক্ৰমণ, ছেপ্সিছ আৰু "
     "কলা মৃত্যু জটিলতা, আৰু কেৱল জমা বা কেৱল দাগে প্ৰক্ৰিয়াৰ বেছিভাগ এৰি দিয়ে। "
     "পৰীক্ষা: 'স্বাভাৱিক আৰোগ্য প্ৰদাহ, প্ৰ'লিফাৰেচন আৰু পৰিপক্বতাৰ মাজেৰে যায়।'"),
 9: ("A falling blood glucose makes the body release adrenaline, so the patient sweats, trembles and "
     "becomes confused or irritable, and these signs come before unconsciousness. Slow breathing "
     "without sweating, thirst with passing urine and deep sleep belong to high glucose or other "
     "states. "
     "Check: 'Sweating, tremor and confusion signal an approaching hypoglycaemic episode.'",
     "ৰক্ত গ্লুক'জ কমিলে শৰীৰে এড্ৰিনেলিন এৰে, সেয়ে ৰোগীয়ে ঘামে, কম্পন হয় আৰু বিভ্ৰান্ত বা "
     "খিংখিঙীয়া হয়, আৰু এই চিনবোৰ অচেতন হোৱাৰ আগতে আহে। ঘাম নোহোৱাকৈ লেহেমীয়া উশাহ, পিয়াহৰ "
     "সৈতে প্ৰস্ৰাৱ বঢ়া আৰু গভীৰ টোপনি বেছি গ্লুক'জ বা আন অৱস্থাৰ। "
     "পৰীক্ষা: 'ঘাম, কম্পন আৰু বিভ্ৰান্তিয়ে অহা হাইপ'গ্লাইচিমিয়া দেখুৱায়।'"),
 10: ("Before surgery the nurse confirms that the consent form is signed and that the correct site is "
      "marked, because an unsigned form or a wrong site is a never event. Switching off a radio, "
      "changing the sheets and sending relatives home are comfort steps and none of them protects the "
      "patient from wrong-site surgery. "
      "Check: 'The consent form is signed and the site is marked before surgery.'",
      "অস্ত্ৰোপচাৰৰ আগতে নাৰ্ছে সম্মতি পত্ৰত স্বাক্ষৰ আছে নে নাই আৰু শুদ্ধ ঠাই চিহ্নিত হৈছে নে নাই "
      "নিশ্চিত কৰে, কাৰণ স্বাক্ষৰ নথকা পত্ৰ বা ভুল ঠাই কেতিয়াও ঘটা উচিত নহয়। ৰেডিঅ' বন্ধ কৰা, "
      "পত্ৰা সলোৱা আৰু আত্মীয় পঠিওৱা আৰামৰ পদক্ষেপ, এটাওৱে ভুল ঠাইৰ অস্ত্ৰোপচাৰৰপৰা ৰক্ষা নকৰে। "
      "পৰীক্ষা: 'অস্ত্ৰোপচাৰৰ আগতে সম্মতি পত্ৰত স্বাক্ষৰ আৰু ঠাই চিহ্নিত হোৱা লাগে।'"),
 11: ("A chest drain is watched for bubbling, which shows an air leak or a connection to the pleural "
      "space, and for the volume, colour and rate of drainage, which show bleeding or infection. The "
      "curtains, the number of visitors and the clock tell nothing about the drain. "
      "Check: 'A chest drain is observed for bubbling and the amount of drainage.'",
      "বুকুৰ ড্ৰেইনত বুৰবুৰণি চোৱা হয়, যি বতাহৰ লিক বা pleural space লৈ সংযোগ দেখুৱায়, আৰু "
      "নিষ্কাশনৰ পৰিমাণ, ৰং আৰু গতি চোৱা হয়, যি ৰক্তক্ষৰণ বা সংক্ৰমণ দেখুৱায়। পৰ্দা, দৰ্শনাৰ্থীৰ "
      "সংখ্যা আৰু ঘড়ীয়ে ড্ৰেইনৰ বিষয়ে একো নকয়। "
      "পৰীক্ষা: 'বুকুৰ ড্ৰেইনত বুৰবুৰণি আৰু নিষ্কাশনৰ পৰিমাণ চোৱা হয়।'"),
 12: ("Pressure damage starts as redness over a bony point that does not fade when pressed, because "
      "the small vessels there are already congested. Pus, black dead tissue and a deep ulcer with "
      "bone visible are later stages, and waiting for them means the chance to prevent the sore is "
      "gone. "
      "Check: 'Non-blanching redness over a bony point is the earliest sign of a pressure sore.'",
      "চাপৰ ক্ষতি হাড়ৰ ওপৰৰ ছাল ৰঙা হোৱাৰপৰা আৰম্ভ হয় যি টিপিলে নাইকিয়া নহয়, কাৰণ তাত সৰু "
      "ৰক্তনলী ইতিমধ্যে ভৰি আছে। পুঁজ, ক'লা মৃত কলা আৰু হাড় দেখা পোৱা গভীৰ ঘা পিছৰ পৰ্যায়, আৰু "
      "সেইবোৰলৈ ৰ'লেই ঘা ৰোধ কৰাৰ সুযোগ হেৰায়। "
      "পৰীক্ষা: 'হাড়ৰ ওপৰত টিপিলে নমৰা ৰঙা ছাল চাপৰ ঘাৰ প্ৰথম চিন।'"),
 13: ("Burning on passing urine with frequency and urgency points to infection of the lower urinary "
      "tract, and a sample is sent for culture before antibiotics start. Loss of eyelashes, a dry "
      "scalp and ear pain belong to the eye, the skin and the ear, so none of them suggests a urinary "
      "infection. "
      "Check: 'Burning on passing urine with frequency suggests a urinary tract infection.'",
      "প্ৰস্ৰাৱ কৰোঁতে জ্বলা আৰু সঘনতে যোৱাই তলৰ মূত্ৰপথৰ সংক্ৰমণ দেখুৱায়, আৰু এণ্টিবায়'টিক "
      "আৰম্ভ কৰাৰ আগতে নমুনা সংৱৰ্ধনলৈ পঠিওৱা হয়। চকুৰ চুলি সৰা, মূৰৰ ছাল শুকান হোৱা আৰু কাণৰ "
      "বিষ — চকু, ছাল আৰু কাণৰ কথা, এটাওৱে মূত্ৰ সংক্ৰমণ নকয়। "
      "পৰীক্ষা: 'প্ৰস্ৰাৱত জ্বলা আৰু সঘনতাই মূত্ৰপথৰ সংক্ৰমণ দেখুৱায়।'"),
 14: ("Pursed-lip breathing slows the breath out and keeps the small airways open, so trapped air "
      "leaves the chest and the patient is less breathless. Mouth-only breathing, rapid shallow "
      "breathing and holding the breath each increase air trapping and the work of breathing. "
      "Check: 'A patient with COPD is taught pursed-lip breathing.'",
      "ঠোঁট জোৰা কৰি উশাহ এৰিলে উশাহ লেহেমীয়া হয় আৰু সৰু শ্বাসনলী খোলা থাকে, সেয়ে আটকা পৰা "
      "বতাহ ওলাই যায় আৰু উশাহ কষ্ট কমে। কেৱল মুখেৰে উশাহ, দ্ৰুত অগভীৰ উশাহ আৰু উশাহ ৰখা — "
      "প্ৰতিটোৱে বতাহ আটকা পৰা আৰু উশাহৰ শ্ৰম বঢ়ায়। "
      "পৰীক্ষা: 'COPD ৰোগীক ঠোঁট জোৰা কৰি উশাহ লোৱা শিকোৱা হয়।'"),
 15: ("Penicillin can cause anaphylaxis within minutes, so the first dose is given where adrenaline "
      "and oxygen are at hand and the patient is watched. Oral glucose, normal saline and oxygen by "
      "mask do not carry that risk on a first exposure. "
      "Check: 'An allergic reaction is watched for after a first dose of penicillin.'",
      "পেনিচিলিনে মিনিটৰ ভিতৰতে এনাফাইলেক্সিছ কৰিব পাৰে, সেয়ে প্ৰথম ড'জ তাত দিয়া হয় যত "
      "এড্ৰিনেলিন আৰু অক্সিজেন ওচৰত থাকে আৰু ৰোগীক চোৱা হয়। মৌখিক গ্লুক'জ, সাধাৰণ ছেলাইন আৰু "
      "মাস্কেৰে অক্সিজেন — প্ৰথমবাৰত সেই বিপদ নাই। "
      "পৰীক্ষা: 'পেনিচিলিনৰ প্ৰথম ড'জৰ পিছত এলাৰ্জী প্ৰতিক্ৰিয়ালৈ চোৱা হয়।'"),
 16: ("After a head injury a falling level of consciousness and a pupil that enlarges or reacts slowly "
      "show rising intracranial pressure, and they are charted with pulse, blood pressure and "
      "respiration. Hair colour, shoe size and food preference say nothing about the injured brain. "
      "Check: 'Level of consciousness and pupil size are observed after a head injury.'",
      "মূৰত আঘাতৰ পিছত চেতনা কমি যোৱা আৰু পিউপিল ডাঙৰ হৈ লেহেমীয়াকৈ প্ৰতিক্ৰিয়া কৰাই মূৰৰ "
      "ভিতৰৰ চাপ বঢ়া দেখুৱায়, আৰু সেইবোৰ নাড়ী, ৰক্তচাপ আৰু উশাহৰ লগত লিখি ৰখা হয়। চুলিৰ ৰং, "
      "জোতাৰ মাপ আৰু খাদ্যৰ পছন্দই আঘাতপ্ৰাপ্ত মগজুৰ বিষয়ে একো নকয়। "
      "পৰীক্ষা: 'মূৰত আঘাতৰ পিছত চেতনাৰ স্তৰ আৰু পিউপিলৰ আকাৰ চোৱা হয়।'"),
 17: ("Pre-operative teaching explains what will happen, how pain will be controlled and what the "
      "patient must do afterwards, which lowers anxiety and gains cooperation for deep breathing, "
      "coughing and early movement. Shortening a ward round, avoiding consent and raising a fee are "
      "not aims of teaching. "
      "Check: 'Pre-operative teaching reduces anxiety and gains cooperation.'",
      "অস্ত্ৰোপচাৰৰ আগৰ শিক্ষাই কি হ'ব, বিষ কেনেকৈ নিয়ন্ত্ৰণ কৰা হ'ব আৰু পিছত ৰোগীয়ে কি কৰিব "
      "লাগে তাক বুজায়, যাৰ ফলত ভয় কমে আৰু গভীৰ উশাহ, কাহ আৰু সোনকালে লৰচৰ কৰাত সহযোগ মেলে। "
      "ৱাৰ্ড ৰাউণ্ড চুটি কৰা, সম্মতি এৰাই চলা আৰু মাছুল বঢ়োৱা শিক্ষাৰ উদ্দেশ্য নহয়। "
      "পৰীক্ষা: 'অস্ত্ৰোপচাৰৰ আগৰ শিক্ষাই ভয় কমাই সহযোগ লাভ কৰে।'"),
 18: ("A transfusion reaction shows as chills, fever, back or chest pain, breathlessness and a "
      "falling blood pressure soon after the infusion starts, so the transfusion is stopped at once "
      "and saline runs through a new line. Deep sleep, a better appetite and a slow steady pulse are "
      "not reaction signs. "
      "Check: 'Chills, fever and back pain soon after starting a transfusion indicate a reaction.'",
      "ৰক্ত সঞ্চাৰণৰ প্ৰতিক্ৰিয়াত transfusion আৰম্ভ হোৱাৰ লগে লগে কঁপনি, জ্বৰ, পিঠি বা বুকুৰ বিষ, "
      "উশাহ কষ্ট আৰু ৰক্তচাপ নামা দেখা যায়, সেয়ে লগে লগে বন্ধ কৰি নতুন লাইনত ছেলাইন চলোৱা হয়। "
      "গভীৰ টোপনি, ভোক বঢ়া আৰু লেহেমীয়া সমান নাড়ী প্ৰতিক্ৰিয়াৰ চিন নহয়। "
      "পৰীক্ষা: 'Transfusion আৰম্ভ কৰাৰ পিছতে কঁপনি, জ্বৰ আৰু পিঠিৰ বিষে প্ৰতিক্ৰিয়া দেখুৱায়।'"),
 19: ("After a stroke the swallow is assessed before anything goes by mouth, because a failed swallow "
      "sends food and fluid into the airway and causes aspiration pneumonia. Water at once, feeding "
      "lying flat and solid food immediately each carry that risk. "
      "Check: 'A stroke patient with swallowing difficulty is assessed before any oral feed.'",
      "ষ্ট্ৰ'কৰ পিছত মুখেৰে একো নিদিয়াৰ আগতে গিলাৰ ক্ষমতা পৰীক্ষা কৰা হয়, কাৰণ গিলিব "
      "নোৱাৰিলে খাদ্য আৰু তৰল শ্বাসপথলৈ গৈ aspiration নিউম'নিয়া কৰে। লগে লগে পানী দিয়া, "
      "সমান শুৱাই খুৱাই দিয়া আৰু লগে লগে গোটা খাদ্য দিয়া — প্ৰতিটোৱে সেই বিপদ আনে। "
      "পৰীক্ষা: 'গিলাত কষ্ট থকা ষ্ট্ৰ'ক ৰোগীক মুখেৰে খুৱাবলৈ আগতে পৰীক্ষা কৰা হয়।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part A rows {sorted(EXPL)} | inline={inline} newline={newline}')


if __name__ == '__main__':
    main()
