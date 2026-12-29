#!/usr/bin/env python3
"""Batch 1231 part C, DHS/DME nursing-paramedical radiography-imaging: rows 34-49."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/radiography-imaging/'
     'question-001.json')

EXPL = {
 34: ("Itching and sneezing straight after the injection are the start of an allergic reaction, so the "
      "injection stops, the airway is kept open and the radiographer is called at once. Continuing, an "
      "antihistamine alone and observation alone could let anaphylaxis develop. "
      "Check: 'Stop the injection, maintain the airway and report at once.'",
      "ইঞ্জেকচনৰ লগে লগে খজুৱতি আৰু হাঁচি এলাৰ্জী প্ৰতিক্ৰিয়াৰ আৰম্ভণি, সেয়ে ইঞ্জেকচন বন্ধ "
      "কৰি শ্বাসপথ খোলা ৰাখি লগে লগে ৰেডিঅ'গ্ৰাফাৰক মতা হয়। চলাই ৰখা, কেৱল এণ্টিহিষ্টামিন "
      "আৰু কেৱল পৰ্যবেক্ষণে এনাফাইলেক্সিছ আগবঢ়াবলৈ দিয়ে। "
      "পৰীক্ষা: 'ইঞ্জেকচন বন্ধ কৰি শ্বাসপথ ৰাখি লগে লগে জনোৱা।'"),
 35: ("Metal is opaque to X-rays, so a necklace or a zip casts a dense shadow that can hide a lung "
      "lesion or mimic one. It does not change the blood group, is not itself radioactive and does not "
      "overheat the machine. "
      "Check: 'Metal appears opaque and can hide lung pathology.'",
      "ধাতু এক্স-ৰে'লৈ অস্বচ্ছ, সেয়ে চেইন বা জিপে ঘন ছাঁ পেলাই ফুসফুসৰ ঘা লুকুৱাব পাৰে বা "
      "ঘা থকা যেন দেখুৱাব পাৰে। ই ৰক্ত গোট নসলায়, নিজে ৰে'ডিঅ'সক্ৰিয় নহয় আৰু যন্ত্ৰ "
      "অতি উমাই নেপেলায়। "
      "পৰীক্ষা: 'ধাতু অস্বচ্ছ দেখায় আৰু ফুসফুসৰ ৰোগ লুকুৱাব পাৰে।'"),
 36: ("Ultrasound uses high frequency sound and no ionising radiation, which is why it is safe in "
      "pregnancy and can be repeated. It is not unsafe in pregnancy, does not use X-rays and needs no "
      "radioactive tracer. "
      "Check: 'Ultrasound uses high frequency sound and no ionising radiation.'",
      "আল্ট্ৰাছাউণ্ডে উচ্চ কম্পনাংকৰ শব্দ ব্যৱহাৰ কৰে, আয়নীকৰণ বিকিৰণ নহয়, সেয়ে গৰ্ভাৱস্থাত "
      "ই নিৰাপদ আৰু পুনৰ কৰিব পাৰি। ই গৰ্ভাৱস্থাত অসুৰক্ষিত নহয়, এক্স-ৰে' নব্যৱহাৰ কৰে "
      "আৰু ৰে'ডিঅ'সক্ৰিয় ট্ৰেছাৰ নালাগে। "
      "পৰীক্ষা: 'আল্ট্ৰাছাউণ্ডে উচ্চ কম্পনাংকৰ শব্দ ব্যৱহাৰ কৰে, আয়নীকৰণ বিকিৰণ নহয়।'"),
 37: ("Explaining the procedure and answering fears helps the patient hold still, which is exactly what "
      "a good scan needs. Restraint, cancelling without explanation and sedation without an order all "
      "add distress and risk. "
      "Check: 'Explain the procedure, address fears and support stillness.'",
      "পৰীক্ষা বুজাই ভয়ৰ উত্তৰ দিলে ৰোগীয়ে স্থিৰ হৈ থাকিব পাৰে, যি ভাল স্কেনৰ বাবে প্ৰয়োজন। "
      "বান্ধি ৰখা, নুবুজোৱাকৈ বাতিল কৰা আৰু নিৰ্দেশ নোহোৱাকৈ ঔষধ দিয়াই অস্বস্তি আৰু বিপদ "
      "বঢ়ায়। "
      "পৰীক্ষা: 'পৰীক্ষা বুজাই ভয় দূৰ কৰি স্থিৰ হৈ থাকিবলৈ সহায় কৰা।'"),
 38: ("Barium thickens and dries in the colon and can cause constipation or impaction, so fluids are "
      "encouraged and the symptom is reported. A laxative without reporting, calling it harmless and a "
      "barium enema all risk harm. "
      "Check: 'Encourage fluids and report because barium can cause constipation.'",
      "বেৰিয়ামে ক'লনত ডাঠ হৈ শুকাই কোষ্ঠবদ্ধতা বা মল জমা কৰিব পাৰে, সেয়ে তৰল খাবলৈ "
      "উৎসাহ দি লক্ষণ জনোৱা হয়। নজনাকৈ ৰেচক দিয়া, নিৰাপদ বুলি কোৱা আৰু বেৰিয়াম ইনিমা "
      "দিয়াই ক্ষতিৰ বিপদ আনে। "
      "পৰীক্ষা: 'তৰল খাবলৈ উৎসাহ দিয়া আৰু বেৰিয়ামে কোষ্ঠবদ্ধতা কৰিব পাৰে বাবে জনোৱা।'"),
 39: ("Ultrasound is the first line in pregnancy, with MRI added if more detail is needed, because "
      "neither uses ionising radiation. CT with contrast, nuclear medicine and abdominal radiographs all "
      "deliver radiation to the fetus. "
      "Check: 'Ultrasound first, then MRI if further detail is needed.'",
      "গৰ্ভাৱস্থাত আল্ট্ৰাছাউণ্ড প্ৰথম শাৰী, বেছি বিৱৰণ লাগিলে MRI যোগ কৰা হয়, কাৰণ "
      "দুয়োটাই আয়নীকৰণ বিকিৰণ নব্যৱহাৰ কৰে। কণ্ট্ৰাষ্টসহ CT, নিউক্লিয়াৰ মেডিচিন আৰু "
      "পেটৰ ৰেডিঅ'গ্ৰাফে ভ্ৰুণলৈ বিকিৰণ দিয়ে। "
      "পৰীক্ষা: 'প্ৰথমে আল্ট্ৰাছাউণ্ড, বেছি বিৱৰণ লাগিলে MRI।'"),
 40: ("Holding a patient in the beam would expose the nurse to unnecessary radiation, so the request is "
      "declined and another plan is made, such as a carer with shielding or a shorter exposure. Holding "
      "firmly, using an unshielded relative and standing behind the radiographer without an apron all "
      "add dose. "
      "Check: 'Decline to hold the patient in the beam and suggest another plan.'",
      "ৰশ্মিত ৰোগীক ধৰি ৰখাই নাৰ্ছক অনাৱশ্যক বিকিৰণলৈ দিয়ে, সেয়ে অনুৰোধ নাকচ কৰি "
      "আন পৰিকল্পনা কৰা হয়, যেনে ঢাল লোৱা সহায়ক বা চুটি এক্সপ'জাৰ। জোৰেৰে ধৰা, ঢাল নোহোৱা "
      "সম্পৰ্কীয়ক ব্যৱহাৰ কৰা আৰু এপ্ৰন নোহোৱাকৈ ৰেডিঅ'গ্ৰাফাৰৰ পিছত থিয় হোৱাই মাত্ৰা বঢ়ায়। "
      "পৰীক্ষা: 'ৰশ্মিত ৰোগী ধৰিবলৈ নাকচ কৰি আন পৰিকল্পনা দিয়া।'"),
 41: ("Rubbing or pressing the eye can drive the foreign body deeper, so the patient is told to keep the "
      "eye still and not rub it until the imaging is done. Removing it with forceps, pressing on the eye "
      "and forceful flushing are all wrong first steps. "
      "Check: 'Advise the patient not to rub the eye and to keep it still.'",
      "চকু ঘঁহা বা চেপিলে বাহিৰা বস্তু আৰু গভীৰলৈ যাব পাৰে, সেয়ে ছবি নোলোৱালৈকে চকু স্থিৰ "
      "ৰাখি নঘঁহিবলৈ কোৱা হয়। চিমটাৰে উলিওৱা, চকুত চাপ দিয়া আৰু জোৰেৰে ধুয়াই প্ৰথম "
      "খোজত ভুল। "
      "পৰীক্ষা: 'চকু নঘঁহি স্থিৰ ৰাখিবলৈ পৰামৰ্শ দিয়া।'"),
 42: ("Talcum powder contains particles that are opaque to X-rays and can mimic microcalcification, so "
      "the area is washed before the mammogram. Proceeding, adding powder and cancelling permanently are "
      "all wrong. "
      "Check: 'Ask her to wash the area because powder can mimic calcification.'",
      "টেলকাম পাউডাৰত এক্স-ৰে'লৈ অস্বচ্ছ কণিকা থাকে যি মাইক্ৰ'কেল্ছিফিকেশ্যন যেন দেখুৱাব পাৰে, "
      "সেয়ে মেম'গ্ৰামৰ আগতে সেই অংশ ধুই লোৱা হয়। চলাই যোৱা, পাউডাৰ বঢ়োৱা আৰু স্থায়ীভাৱে "
      "বাতিল কৰা — সবেই ভুল। "
      "পৰীক্ষা: 'পাউডাৰে কেল্ছিফিকেশ্যন যেন দেখুৱাব পাৰে বাবে ধুই ল'বলৈ কোৱা।'"),
 43: ("A normal radiograph does not rule out a fracture in the first days, so the limb stays immobilised "
      "and the patient is reported for review or further imaging. Exercise, an unrequested repeat and "
      "discharge with reassurance all risk harm. "
      "Check: 'Keep the limb immobilised and report for review.'",
      "প্ৰথম দিনবোৰত সাধাৰণ ৰেডিঅ'গ্ৰাফে হাড় ভঙা বাদ দিব নোৱাৰে, সেয়ে অংগ স্থিৰ ৰাখি "
      "পুনৰীক্ষা বা বেছি ইমেজিঙৰ বাবে জনোৱা হয়। ব্যায়াম, অনুৰোধ নোহোৱাকৈ পুনৰ ছবি আৰু "
      "ভৰসা দি ঘৰলৈ পঠিয়াই ক্ষতিৰ বিপদ আনে। "
      "পৰীক্ষা: 'অংগ স্থিৰ ৰাখি পুনৰীক্ষাৰ বাবে জনোৱা।'"),
 44: ("A confused patient after a head injury needs airway monitoring and a trained escort, and the "
      "radiology team is told in advance so the scan can be done safely. Delaying until fully alert, "
      "sending the patient alone and heavy sedation all add risk. "
      "Check: 'Escort the patient, monitor the airway and inform the radiology team.'",
      "মূৰত আঘাতৰ পিছত বিভ্ৰান্ত ৰোগীৰ শ্বাসপথ পৰ্যবেক্ষণ আৰু প্ৰশিক্ষিত লগত যোৱা লোক "
      "লাগে, আৰু স্কেন নিৰাপদে কৰিবলৈ ৰেডিঅ'লজি দলক আগতীয়াকৈ জনোৱা হয়। পূৰ্ণ সজাগ "
      "নোহোৱালৈকে পিছুৱাই, অকলে পঠিয়াই আৰু গধুৰ ঔষধ দিয়াই বিপদ বঢ়ায়। "
      "পৰীক্ষা: 'ৰোগীক লগত লৈ যোৱা, শ্বাসপথ চোৱা আৰু ৰেডিঅ'লজি দলক জনোৱা।'"),
 45: ("The radiographer steps behind the lead screen during the exposure to avoid unnecessary "
      "occupational dose, which is ALARA applied to staff. It is not a lack of training, a need to check "
      "the film elsewhere or fear of the patient. "
      "Check: 'The radiographer avoids unnecessary exposure as required by ALARA.'",
      "ৰেডিঅ'গ্ৰাফাৰে এক্সপ'জাৰৰ সময়ত ছীসাৰ পৰ্দাৰ পিছলৈ যায় অনাৱশ্যক কৰ্ম-মাত্ৰা এৰাবলৈ, "
      "যি কৰ্মীলৈ ALARA ৰ প্ৰয়োগ। ই প্ৰশিক্ষণৰ অভাৱ, আন ঠাইত ফিল্ম চোৱাৰ প্ৰয়োজন বা "
      "ৰোগীক ভয় নহয়। "
      "পৰীক্ষা: 'ALARA অনুসাৰে ৰেডিঅ'গ্ৰাফাৰে অনাৱশ্যক এক্সপ'জাৰ এৰায়।'"),
 46: ("Not every implant is safe in a magnet, so the radiographer checks the make and model of the "
      "prosthesis before the scan. Assuming safety, asking the patient to remove it and saying nothing "
      "are all unsafe. "
      "Check: 'Inform the radiographer so the implant can be checked for safety.'",
      "প্ৰতিটো ইম্প্লাণ্ট চুম্বকত নিৰাপদ নহয়, সেয়ে স্কেনৰ আগতে ৰেডিঅ'গ্ৰাফাৰে কৃত্ৰিম অংগৰ "
      "মেক আৰু মডেল পৰীক্ষা কৰে। নিৰাপদ বুলি ধৰি লোৱা, ৰোগীক আঁতৰাবলৈ কোৱা আৰু একো "
      "নোকোৱা — সবেই অসুৰক্ষিত। "
      "পৰীক্ষা: 'ইম্প্লাণ্টৰ নিৰাপত্তা পৰীক্ষা কৰিবলৈ ৰেডিঅ'গ্ৰাফাৰক জনোৱা।'"),
 47: ("A rise in creatinine after iodinated contrast suggests contrast induced kidney injury, which is "
      "reported, the patient hydrated and the level followed up. More contrast, withholding fluids and "
      "reassurance that the kidney is never affected are all wrong. "
      "Check: 'Report it as possible contrast induced kidney injury.'",
      "আয়'ডিনযুক্ত কণ্ট্ৰাষ্টৰ পিছত ক্ৰিয়েটিনিন বঢ়া মানে কণ্ট্ৰাষ্টৰপৰা হোৱা বৃক্কৰ আঘাতৰ "
      "সম্ভাৱনা, যি জনাই ৰোগীক তৰল দি মান অনুসৰণ কৰা হয়। বেছি কণ্ট্ৰাষ্ট, তৰল বন্ধ ৰখা আৰু "
      "বৃক্কত কেতিয়াও প্ৰভাৱ নপৰে বুলি ভৰসা দিয়া — সবেই ভুল। "
      "পৰীক্ষা: 'কণ্ট্ৰাষ্টৰপৰা হোৱা বৃক্কৰ আঘাত বুলি জনোৱা।'"),
 48: ("A frightened child is prepared with simple words, a parent at the side and distraction, so the "
      "film can be taken without a struggle. Cancelling, tight restraint without explanation and threats "
      "all add fear and movement. "
      "Check: 'Explain simply, allow a parent to stay and use distraction.'",
      "ভয় খোৱা শিশুক সহজ কথাৰে, কাষত অভিভাৱক ৰাখি আৰু মনোযোগ ঘূৰাই প্ৰস্তুত কৰা হয়, যাতে "
      "ফিল্ম কাজিয়া নোহোৱাকৈ তোলা যায়। বাতিল কৰা, নুবুজোৱাকৈ টানকৈ বান্ধি ৰখা আৰু ভয় "
      "দেখুওৱাই ভয় আৰু লৰচৰ বঢ়ায়। "
      "পৰীক্ষা: 'সহজকৈ বুজাই অভিভাৱক ৰাখি মনোযোগ ঘূৰোৱা।'"),
 49: ("A radiolucent area absorbs fewer X-rays, so more of the beam reaches the detector and the area "
      "looks darker on the film. A dense area looks white, and a radiolucent area can be seen, though it "
      "is not always malignant. "
      "Check: 'A radiolucent area appears darker because it absorbs fewer X-rays.'",
      "ৰেডিঅ'লুচেণ্ট অংশই কম এক্স-ৰে' শোষণ কৰে, সেয়ে বেছি ৰশ্মি ডিটেক্টৰলৈ পৌঁছে আৰু "
      "ফিল্মত অংশটো ক'লা দেখায়। ঘন অংশ বগা দেখায়, আৰু ৰেডিঅ'লুচেণ্ট অংশ দেখা যায়, "
      "যদিও সদায় কৰ্কট নহয়। "
      "পৰীক্ষা: 'ৰেডিঅ'লুচেণ্ট অংশ কম এক্স-ৰে' শোষণ কৰি ক'লা দেখায়।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part C rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
