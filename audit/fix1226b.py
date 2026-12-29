#!/usr/bin/env python3
"""Batch 1226 part B, DHS/DME nursing-paramedical medical-surgical-nursing: explanations for rows 20-48
that sit below the owner's 35 word shape. Same shape as part A."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/medical-surgical-nursing/'
     'question-001.json')

EXPL = {
 20: ("Hypertension is controlled by cutting salt, taking the medicine every day and keeping some "
      "activity, because the pressure stays high without symptoms and stopping the tablets lets it "
      "climb again. Stopping treatment when well, adding salt and avoiding all exercise each push the "
      "pressure up. "
      "Check: 'A patient with hypertension reduces salt and takes medicine regularly.'",
      "উচ্চ ৰক্তচাপ লুণ কমোৱা, প্ৰতিদিনে ঔষধ খোৱা আৰু কিছু ব্যায়াম কৰাৰ দ্বাৰা নিয়ন্ত্ৰণত থাকে, "
      "কাৰণ লক্ষণ নাথাকিলেও চাপ ওখ থাকে আৰু টেবলেট বন্ধ কৰিলে পুনৰ বাঢ়ে। ভাল লাগিলে ঔষধ বন্ধ "
      "কৰা, লুণ বঢ়োৱা আৰু ব্যায়াম এৰা — প্ৰতিটোৱে চাপ বঢ়ায়। "
      "পৰীক্ষা: 'উচ্চ ৰক্তচাপৰ ৰোগীয়ে লুণ কমাই নিয়মিত ঔষধ খায়।'"),
 21: ("Personal protective equipment goes on from the cleanest item to the dirtiest: gown first, then "
      "mask, then goggles, then gloves last, so the gloves cover the gown cuffs. Any order that puts "
      "gloves before the gown or the mask defeats the purpose of the sequence. "
      "Check: 'The donning order is gown, mask, goggles, gloves.'",
      "ব্যক্তিগত সুৰক্ষা সঁজুলি আটাইতকৈ পৰিষ্কাৰৰপৰা আটাইতকৈ মলিনলৈ পিন্ধা হয়: প্ৰথমে গাউন, "
      "পিছত মাস্ক, পিছত চশমা আৰু শেষত গ্লাভছ, যাতে গ্লাভছে গাউনৰ মুৰি ঢাকে। গ্লাভছ আগতে পিন্ধা "
      "কোনো ক্ৰমে ক্ৰমটোৰ উদ্দেশ্য নষ্ট কৰে। "
      "পৰীক্ষা: 'পিন্ধাৰ ক্ৰম গাউন, মাস্ক, চশমা, গ্লাভছ।'"),
 22: ("A cast that is too tight presses on vessels and nerves, so colour, warmth, sensation, movement "
      "and capillary refill of the exposed fingers or toes are checked every shift. The bed number, "
      "the colour of the cast and the patient's shoes say nothing about the limb inside. "
      "Check: 'A plaster cast is checked for circulation, sensation and movement of the limb.'",
      "বেছি টান কাষ্টে ৰক্তনলী আৰু স্নায়ুত চাপ দিয়ে, সেয়ে প্ৰতিটো শ্বিফ্টত বাহিৰলৈ থকা আঙুলিৰ "
      "ৰং, উম, অনুভূতি, লৰচৰ আৰু capillary refill চোৱা হয়। শয্যাৰ নম্বৰ, কাষ্টৰ ৰং আৰু ৰোগীৰ "
      "জোতাই ভিতৰৰ অংগৰ বিষয়ে একো নকয়। "
      "পৰীক্ষা: 'প্লাষ্টাৰ কাষ্টত অংগৰ ৰক্তসংচাৰ, অনুভূতি আৰু লৰচৰ চোৱা হয়।'"),
 23: ("After thyroid surgery a neck that swells with difficulty in breathing means a haematoma is "
      "pressing on the trachea, and it is reported at once. Mild wound pain, a dry mouth and a slight "
      "headache are expected after anaesthesia and surgery and are managed without an emergency call. "
      "Check: 'Difficulty in breathing with neck swelling is reported immediately after thyroid "
      "surgery.'",
      "থাইৰয়ড অস্ত্ৰোপচাৰৰ পিছত ডিঙি ওফন্দি উশাহ কষ্ট হ'লে ৰক্তগোটে শ্বাসনলীত চাপ দিছে, আৰু "
      "লগে লগে জনোৱা হয়। সামান্য ঘাৰ বিষ, মুখ শুকান হোৱা আৰু লাহৰ মূৰৰ বিষ এনাস্থেছিয়া আৰু "
      "অস্ত্ৰোপচাৰৰ পিছত সাধাৰণ, আৰু জৰুৰী কল নকৰাকৈয়ে চলোৱা হয়। "
      "পৰীক্ষা: 'থাইৰয়ড অস্ত্ৰোপচাৰৰ পিছত ডিঙি ওফন্দি উশাহ কষ্ট হ'লে লগে লগে জনোৱা হয়।'"),
 24: ("The drainage bag stays below bladder level so urine cannot run back up the tube into the "
      "bladder, where it would carry organisms and cause infection. Keeping the bag light, saving "
      "space and hiding it from visitors are not the reason for the rule. "
      "Check: 'The bag is kept below bladder level to prevent backflow of urine into the bladder.'",
      "নিষ্কাশনৰ মোনা মূত্ৰাশয়ৰ স্তৰৰ তলত ৰখা হয়, যাতে প্ৰস্ৰাৱ নলীৰে ঘূৰি মূত্ৰাশয়লৈ নাযায়, "
      "য'ত সি জীৱাণু কঢ়িয়াই সংক্ৰমণ কৰিব। মোনা পাতল ৰখা, ঠাই বচোৱা আৰু দৰ্শনাৰ্থীৰপৰা লুকুওৱা "
      "এই নিয়মৰ কাৰণ নহয়। "
      "পৰীক্ষা: 'প্ৰস্ৰাৱ ঘূৰি মূত্ৰাশয়লৈ যোৱা ৰোধ কৰিবলৈ মোনা মূত্ৰাশয়ৰ তলত ৰখা হয়।'"),
 25: ("Vomiting removes gastric acid and potassium, so the blood turns alkaline and potassium falls, "
      "giving metabolic alkalosis with hypokalaemia. Hypercalcaemia, polycythaemia and metabolic "
      "acidosis belong to other losses, and diarrhoea is the usual cause of acidosis. "
      "Check: 'Severe vomiting causes metabolic alkalosis and hypokalaemia.'",
      "বমি হ'লে পেটৰ অম্ল আৰু পটাছিয়াম যায়, সেয়ে ৰক্ত ক্ষাৰীয় হয় আৰু পটাছিয়াম কমে, অৰ্থাৎ "
      "মেটাবলিক এলকাল'চিছৰ লগত হাইপ'কালেমিয়া। হাইপাৰকেলছেমিয়া, পলিচাইথিমিয়া আৰু মেটাবলিক "
      "এচিড'চিছ আন ক্ষতিৰ, আৰু ডায়েৰিয়া এচিড'চিছৰ সাধাৰণ কাৰণ। "
      "পৰীক্ষা: 'তীব্ৰ বমিয়ে মেটাবলিক এলকাল'চিছ আৰু হাইপ'কালেমিয়া কৰে।'"),
 26: ("A patient with a new colostomy learns to clean the stoma with water, dry the skin, inspect it "
      "for redness or breakdown and fit a pouch of the right size, and to report any change in "
      "output. Stopping fibre for life, keeping the bag free of air only and avoiding fluids are all "
      "wrong advice. "
      "Check: 'Clean the stoma and inspect the skin around it.'",
      "নতুন ক'ল'ষ্টমি থকা ৰোগীয়ে ষ্ট'মা পানীৰে ধুই, ছাল শুকুৱাই, ৰঙা বা ফটা আছে নে নাই চাই, "
      "শুদ্ধ মাপৰ পাউচ লগাই আৰু নিষ্কাশনৰ পৰিৱৰ্তন জনাই শিকে। আজীৱন আঁহ বন্ধ ৰখা, মোনাত কেৱল "
      "বতাহ নথকা কৰা আৰু তৰল এৰা — সবেই ভুল পৰামৰ্শ। "
      "পৰীক্ষা: 'ষ্ট'মা পৰিষ্কাৰ কৰি চাৰিওফালৰ ছাল চোৱা হয়।'"),
 27: ("A wound that becomes infected hurts more, turns red and warm and discharges pus, often with "
      "fever. A dry clean scar, mild itching on day ten and a healed edge are signs of normal "
      "healing, not infection. "
      "Check: 'Increasing pain, redness and purulent discharge suggest an infected wound.'",
      "সংক্ৰমিত ঘাত বিষ বাঢ়ে, ৰঙা আৰু গৰম হয় আৰু পুঁজ ওলায়, প্ৰায়ে জ্বৰৰ সৈতে। শুকান পৰিষ্কাৰ "
      "দাগ, দশম দিনত লাহৰ খজুৱতি আৰু জোৰা লগা কিনাৰা স্বাভাৱিক আৰোগ্যৰ চিন, সংক্ৰমণৰ নহয়। "
      "পৰীক্ষা: 'বাঢ়ি যোৱা বিষ, ৰঙা ভাব আৰু পুঁজ ওলোৱাই সংক্ৰমিত ঘা দেখুৱায়।'"),
 28: ("After cataract surgery the eye is protected for a few weeks, so the patient avoids rubbing it "
      "and avoids lifting heavy weights, straining or bending, all of which raise the pressure inside "
      "the eye. Rubbing the eye, lifting daily and sleeping face down would each risk the new lens or "
      "the wound. "
      "Check: 'Avoid rubbing the eye and lifting heavy weights after cataract surgery.'",
      "মটিয়াবিন্দু অস্ত্ৰোপচাৰৰ পিছত চকু কেইসপ্তাহমান সুৰক্ষিত ৰখা হয়, সেয়ে ৰোগীয়ে ঘঁহা এৰে "
      "আৰু গধুৰ ওজন দাঙা, জোৰ লগোৱা বা নীহ হোৱা এৰে, কাৰণ সেইবোৰে চকুৰ ভিতৰৰ চাপ বঢ়ায়। চকু "
      "ঘঁহা, প্ৰতিদিনে গধুৰ দাঙা আৰু মুখলৈ শোৱাই নতুন লেন্ছ বা ঘাৰ বিপদ। "
      "পৰীক্ষা: 'মটিয়াবিন্দু অস্ত্ৰোপচাৰৰ পিছত চকু ঘঁহা আৰু গধুৰ দাঙা এৰা হয়।'"),
 29: ("Internal bleeding after surgery shows as a falling blood pressure with a rising pulse, together "
      "with pallor, restlessness and falling urine output, because the lost volume is hidden inside. A "
      "dry mouth, a good appetite and mild wound pain do not add up to hidden bleeding. "
      "Check: 'Falling blood pressure with a rising pulse is the reliable sign of internal bleeding.'",
      "অস্ত্ৰোপচাৰৰ পিছত ভিতৰত ৰক্তক্ষৰণ হ'লে ৰক্তচাপ নামে আৰু নাড়ী বাঢ়ে, লগতে শেঁতা, অস্থিৰতা "
      "আৰু প্ৰস্ৰাৱ কমা দেখা যায়, কাৰণ হেৰোৱা ৰক্ত ভিতৰতে লুকাই থাকে। মুখ শুকান হোৱা, ভোক ভাল "
      "থকা আৰু সামান্য ঘাৰ বিষে লুকাই থকা ৰক্তক্ষৰণ নকয়। "
      "পৰীক্ষা: 'ৰক্তচাপ নামি নাড়ী বঢ়াই ভিতৰৰ ৰক্তক্ষৰণৰ ভৰসাযোগ্য চিন।'"),
 31: ("A stoma that is dark purple and dry with no output is ischaemic and may die, so it is reported "
      "immediately. Waiting for it to pinken, irrigating it with cold water or applying a tight binder "
      "each wastes the hours in which blood flow might be restored. "
      "Check: 'A dark purple dry stoma with no output is reported immediately as possible ischaemia.'",
      "গাঢ় বেঙুনীয়া, শুকান আৰু নিষ্কাশন নথকা ষ্ট'মাত ৰক্তসংচাৰ কমি গৈছে আৰু মৰিব পাৰে, সেয়ে "
      "লগে লগে জনোৱা হয়। ৰঙা হোৱালৈ ৰ'লা, ঠাণ্ডা পানীৰে ধোৱা বা টান বান্ধনী লগোৱা — প্ৰতিটোৱে "
      "ৰক্তসংচাৰ ঘূৰাই অনাৰ ঘণ্টা নষ্ট কৰে। "
      "পৰীক্ষা: 'গাঢ় বেঙুনীয়া শুকান ষ্ট'মা নিষ্কাশন নোহোৱাকৈ লগে লগে জনোৱা হয়।'"),
 34: ("A potassium of 6.8 with peaked T waves means the heart is at risk of a dangerous rhythm, so it "
      "is reported at once as an emergency and treated with calcium, insulin with glucose and "
      "measures to remove potassium. A supplement, bananas and coconut water add potassium, and a "
      "repeat after a meal delays treatment. "
      "Check: 'A potassium of 6.8 with peaked T waves is reported at once as a cardiac emergency.'",
      "পটাছিয়াম 6.8 আৰু টপৰ দৰে ওখ T তৰঙাই হৃদয়ত বিপদজনক ছন্দৰ আশংকা দেখুৱায়, সেয়ে লগে লগে "
      "জৰুৰী অৱস্থা হিচাপে জনাই কেলছিয়াম, ইনচুলিনৰ সৈতে গ্লুক'জ আৰু পটাছিয়াম আঁতৰোৱা ব্যৱস্থা "
      "লোৱা হয়। চাপ্লিমেণ্ট, কল আৰু নাৰিকলৰ পানীয়ে পটাছিয়াম বঢ়ায়, আৰু আহাৰৰ পিছত পুনৰ পৰীক্ষা "
      "কৰিলে চিকিৎসা পলম হয়। "
      "পৰীক্ষা: 'পটাছিয়াম 6.8 আৰু টপৰ দৰে T তৰঙা লগে লগে হৃদযন্ত্ৰৰ জৰুৰী অৱস্থা হিচাপে জনোৱা হয়।'"),
 35: ("Neck swelling with breathlessness after thyroid surgery means a haematoma is pressing the "
      "airway, and opening the wound edges at the bedside releases the trapped blood and buys the "
      "minutes until definitive control. Delay, or anything taken by mouth, would let the airway "
      "close further. "
      "Check: 'Open the wound edges and call for emergency help.'",
      "থাইৰয়ড অস্ত্ৰোপচাৰৰ পিছত ডিঙি ওফন্দি উশাহ কষ্ট হ'লে ৰক্তগোটে শ্বাসপথত চাপ দিছে, আৰু "
      "শয্যাৰ কাষতে ঘাৰ চিলাই খুলি দিলে আটকা পৰা ৰক্ত ওলাই যায় আৰু নিশ্চিত নিয়ন্ত্ৰণলৈকে "
      "মিনিট কিনি দিয়ে। পলম কৰা বা মুখেৰে একো লোৱাই শ্বাসপথ আৰু বন্ধ কৰে। "
      "পৰীক্ষা: 'ঘাৰ চিলাই খুলি জৰুৰী সহায়লৈ কল কৰা।'"),
 36: ("Pain out of proportion to the injury, with pale numb toes, means the pressure inside the limb "
      "has risen and muscle and nerve are being starved, which is compartment syndrome. Massaging the "
      "toes, waiting with a stronger painkiller or raising the leg high all lose the minutes in which "
      "the limb can be saved. "
      "Check: 'Severe unrelieved pain with pale numb toes is reported immediately as possible "
      "compartment syndrome.'",
      "আঘাতৰ তুলনাত অসহনীয় বিষ, শেঁতা আৰু অনুভূতিহীন ভৰিৰ আঙুলিয়ে অংগৰ ভিতৰৰ চাপ বঢ়া আৰু পেশী-"
      "স্নায়ুত ৰক্ত নোপোৱা অৱস্থা দেখুৱায়, যাক কম্পাৰ্টমেণ্ট চিণ্ড্ৰ'ম বোলে। আঙুলি মালিচ কৰা, "
      "বেছি শক্তিশালী ব্যথানাশক দি ৰ'লা বা ভৰি ওখকৈ দাঙি ৰখা — প্ৰতিটোৱে অংগ ৰক্ষা কৰাৰ মিনিট "
      "হেৰুৱায়। "
      "পৰীক্ষা: 'অসহনীয় বিষ আৰু শেঁতা অনুভূতিহীন ভৰিৰ আঙুলি লগে লগে কম্পাৰ্টমেণ্ট চিণ্ড্ৰ'ম "
      "হিচাপে জনোৱা হয়।'"),
 37: ("A patient who was alert and becomes drowsy, with a pupil that enlarges and reacts slowly, is "
      "showing rising intracranial pressure, so it is reported at once. Recording and rechecking in "
      "four hours, sedating the patient or waiting for the pupil to react all delay the treatment "
      "that prevents brain injury. "
      "Check: 'Drowsiness with an enlarging slow pupil is reported at once as rising intracranial "
      "pressure.'",
      "সজাগ থকা ৰোগী টোপনিয়াই যোৱা আৰু পিউপিল ডাঙৰ হৈ লেহেমীয়াকৈ প্ৰতিক্ৰিয়া কৰাই মূৰৰ ভিতৰৰ "
      "চাপ বঢ়া দেখুৱায়, সেয়ে লগে লগে জনোৱা হয়। চাৰি ঘণ্টাৰ পিছত পুনৰ চোৱা, ৰোগীক শান্ত কৰা "
      "বা পিউপিল প্ৰতিক্ৰিয়া কৰালৈ ৰ'লা — প্ৰতিটোৱে মগজুৰ ক্ষতি ৰোধ কৰা চিকিৎসা পলম কৰায়। "
      "পৰীক্ষা: 'টোপনিয়নী আৰু ডাঙৰ লেহেমীয়া পিউপিল লগে লগে মূৰৰ ভিতৰৰ চাপ বঢ়া হিচাপে জনোৱা হয়।'"),
 39: ("A painful swollen calf after bed rest suggests a deep vein clot, so the leg is kept still and "
      "the finding is reported for scanning and anticoagulation. Walking, a hot pack with tight "
      "wrapping and massage can dislodge the clot and send it to the lungs. "
      "Check: 'Keep the leg still and report for investigation of a clot.'",
      "শয্যাত থকাৰ পিছত বিষোৱা ওফন্দা গোৰোহাই গভীৰ শিৰাৰ পিণ্ড দেখুৱায়, সেয়ে ভৰি স্থিৰ ৰাখি "
      "স্কেন আৰু ৰক্ত পাতল কৰা চিকিৎসালৈ জনোৱা হয়। খোজ কঢ়া, গৰম পোচৰ সৈতে টান বন্ধা আৰু "
      "মালিচে পিণ্ড খুলি ফুসফুসলৈ পঠিয়াব পাৰে। "
      "পৰীক্ষা: 'ভৰি স্থিৰ ৰাখি পিণ্ডৰ পৰীক্ষালৈ জনোৱা হয়।'"),
 42: ("A nosebleed that will not stop, with bruising in a patient on warfarin, means the clotting is "
      "too slow, so pressure is held and an urgent clotting test is requested. An early dose, vitamin "
      "K given without reporting or a hot compress each make the bleeding worse or hide the danger. "
      "Check: 'Hold pressure and report for an urgent clotting test.'",
      "ৱাৰফেৰিন খোৱা ৰোগীৰ নাকৰ ৰক্তক্ষৰণ বন্ধ নোহোৱা আৰু শৰীৰত দাগ পৰাই ৰক্ত জমা লেহেমীয়া "
      "হোৱা দেখুৱায়, সেয়ে চাপ ধৰি ৰাখি জৰুৰী ৰক্ত জমা পৰীক্ষালৈ পঠিওৱা হয়। আগতীয়া ড'জ, "
      "নজনাকৈ ভিটামিন K বা গৰম পোচে ৰক্তক্ষৰণ বঢ়ায় বা বিপদ লুকুৱায়। "
      "পৰীক্ষা: 'চাপ ধৰি ৰাখি জৰুৰী ৰক্ত জমা পৰীক্ষালৈ জনোৱা হয়।'"),
 46: ("Coffee-ground vomit means blood has been changed by stomach acid, so the patient is kept nil by "
      "mouth and reported at once for endoscopy and fluids. A hot drink, oral antacids and a soft diet "
      "each risk feeding a bleeding ulcer and delaying the treatment that stops the bleed. "
      "Check: 'Keep the patient nil by mouth and report at once after coffee-ground vomit.'",
      "কফিৰ গুৰিৰ দৰে বমি মানে পেটৰ অম্লই ৰক্ত সলনি কৰিছে, সেয়ে ৰোগীক মুখেৰে একো নিদিয়াকৈ "
      "ৰাখি লগে লগে এণ্ড'স্কপি আৰু তৰললৈ জনোৱা হয়। গৰম পানীয়, মৌখিক এণ্টাছিড আৰু নৰম খাদ্যই "
      "ৰক্তক্ষৰণ থকা আলচাৰত খাদ্য দি চিকিৎসা পলম কৰাৰ বিপদ আনে। "
      "পৰীক্ষা: 'কফিৰ গুৰিৰ দৰে বমিৰ পিছত ৰোগীক মুখেৰে একো নিদি লগে লগে জনোৱা হয়।'"),
 48: ("Suctioning removes oxygen as well as secretions, so the patient is pre-oxygenated and told what "
      "will happen, suction is limited to about ten seconds and the oxygen is not disconnected. Two "
      "minutes of continuous suction, cold water instilled into the tube and disconnecting oxygen all "
      "cause harm. "
      "Check: 'Pre-oxygenate and explain before suctioning a ventilated patient.'",
      "চাকচন কৰিলে নিঃসৃত বস্তুৰ লগতে অক্সিজেনো আঁতৰে, সেয়ে ৰোগীক আগতে অক্সিজেন দি কি হ'ব "
      "বুজোৱা হয়, চাকচন প্ৰায় দহ ছেকেণ্ডলৈ সীমিত ৰখা হয় আৰু অক্সিজেন বন্ধ নকৰা হয়। দুমিনিট "
      "অবিৰাম চাকচন, নলীত ঠাণ্ডা পানী দিয়া আৰু অক্সিজেন বন্ধ কৰা — প্ৰতিটোৱে ক্ষতি কৰে। "
      "পৰীক্ষা: 'ভেণ্টিলেটৰ ৰোগীক চাকচন কৰাৰ আগতে অক্সিজেন দি বুজোৱা হয়।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part B rows {sorted(EXPL)} | inline={inline} newline={newline}')


if __name__ == '__main__':
    main()
