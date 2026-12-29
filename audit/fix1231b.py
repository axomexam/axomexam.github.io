#!/usr/bin/env python3
"""Batch 1231 part B, DHS/DME nursing-paramedical radiography-imaging: rows 17-33 and the bare MRI
acronyms on rows 7 and 22."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/radiography-imaging/'
     'question-001.json')

EXPL = {
 17: ("The cassette holds the film, or in a digital system the detector plate, that records the image "
      "behind the patient. Contrast bottles, patient records and lead shields are kept away from the "
      "beam. "
      "Check: 'The cassette holds the film or detector plate.'",
      "কেছেটত ফিল্ম, বা ডিজিটেল পদ্ধতিত ডিটেক্টৰ প্লেট থাকে, যি ৰোগীৰ পিছফালে ছবি "
      "লিপিবদ্ধ কৰে। কণ্ট্ৰাষ্টৰ বটল, ৰোগীৰ ৰেকৰ্ড আৰু ছীসাৰ ঢাল ৰশ্মিৰপৰা আঁতৰত ৰখা হয়। "
      "পৰীক্ষা: 'কেছেটত ফিল্ম বা ডিটেক্টৰ প্লেট থাকে।'"),
 18: ("In digital radiography the image is captured electronically, so it can be processed, stored, sent "
      "and re-read without losing the original. It still uses radiation, still needs careful positioning "
      "and still needs an operator. "
      "Check: 'Digital radiography allows images to be processed and stored electronically.'",
      "ডিজিটেল ৰেডিঅ'গ্ৰাফিত ছবি ইলেক্ট্ৰনিকভাৱে ধৰা হয়, সেয়ে মূল নষ্ট নকৰাকৈ ইয়াক "
      "প্ৰচেছ, সংৰক্ষণ, প্ৰেৰণ আৰু পুনৰ পঢ়িব পাৰি। ই এতিয়াও বিকিৰণ ব্যৱহাৰ কৰে, সাৱধানে "
      "অৱস্থান লগা আৰু এজন অপাৰেটৰৰ প্ৰয়োজন হয়। "
      "পৰীক্ষা: 'ডিজিটেল ৰেডিঅ'গ্ৰাফিত ছবি ইলেক্ট্ৰনিকভাৱে প্ৰচেছ আৰু সংৰক্ষণ কৰিব পাৰি।'"),
 19: ("The personal dosimeter records the radiation dose the wearer receives over the monitoring period, "
      "so the dose is known and kept within the limit. It does not measure temperature, working hours or "
      "the number of patients. "
      "Check: 'A dosimeter measures the radiation dose received.'",
      "ব্যক্তিগত ড'ছিমিটাৰে নিৰীক্ষণৰ সময়ছোৱাত পিন্ধোতাই পোৱা বিকিৰণৰ মাত্ৰা লিপিবদ্ধ কৰে, "
      "যাতে মাত্ৰা জনা যায় আৰু সীমাৰ ভিতৰত ৰখা হয়। ই উষ্ণতা, কামৰ সময় বা ৰোগীৰ সংখ্যা "
      "নজোখে। "
      "পৰীক্ষা: 'ড'ছিমিটাৰে পোৱা বিকিৰণৰ মাত্ৰা জোখে।'"),
 20: ("A mammogram is a low dose X-ray of the breast taken with the tissue compressed, which shows "
      "breast tissue and microcalcification best. The knee joint, the skull and the lung base are shown "
      "by other examinations. "
      "Check: 'A mammogram best demonstrates breast tissue.'",
      "মেম'গ্ৰাম স্তনৰ কম মাত্ৰাৰ এক্স-ৰে', যি কলা চেপি লোৱা হয়, আৰু ই স্তনৰ কলা আৰু "
      "মাইক্ৰ'কেল্ছিফিকেশ্যন আটাইতকৈ ভালকৈ দেখুৱায়। আঁঠুৰ গাঁঠি, কৰ'টিয়েল আৰু ফুসফুসৰ "
      "তলৰ অংশ আন পৰীক্ষাৰে চোৱা হয়। "
      "পৰীক্ষা: 'মেম'গ্ৰামে স্তনৰ কলা আটাইতকৈ ভালকৈ দেখুৱায়।'"),
 21: ("The MRI magnet is very strong, so ferromagnetic objects can be pulled from the patient or the "
      "staff and injure someone, and implants can heat or move. Blocking the sound, the room temperature "
      "and the clothes are not the reason. "
      "Check: 'Metal objects are removed because the magnet may pull them and injure the patient.'",
      "MRI ৰ চুম্বক অতি প্ৰবল, সেয়ে লৌহচুম্বকীয় বস্তু ৰোগী বা কৰ্মীৰপৰা টানি নি কাৰোবাক "
      "আঘাত কৰিব পাৰে, আৰু ইম্প্লাণ্ট উমি বা লৰিব পাৰে। শব্দ ৰোধ, কোঠাৰ উষ্ণতা আৰু কাপোৰ "
      "ইয়াৰ কাৰণ নহয়। "
      "পৰীক্ষা: 'চুম্বকে টানি নি ৰোগীক আঘাত কৰিব পাৰে বাবে ধাতু আঁতৰোৱা হয়।'"),
 22: ("A nuclear medicine scan gives a radioactive tracer that collects in the organ of interest and "
      "emits gamma rays, which a camera detects. MRI, plain radiography and ultrasound do not use an "
      "injected radioactive tracer. "
      "Check: 'A nuclear medicine scan uses a radioactive tracer injected into the body.'",
      "নিউক্লিয়াৰ মেডিচিন স্কেনত ৰে'ডিঅ'সক্ৰিয় ট্ৰেছাৰ দিয়া হয়, যি লক্ষ্য অংগত জমা হৈ "
      "গামা ৰশ্মি নিৰ্গত কৰে, আৰু কেমেৰাই তাক ধৰে। MRI, সাধাৰণ ৰেডিঅ'গ্ৰাফি আৰু "
      "আল্ট্ৰাছাউণ্ডে ৰে'ডিঅ'সক্ৰিয় ট্ৰেছাৰ নিদিয়ে। "
      "পৰীক্ষা: 'নিউক্লিয়াৰ মেডিচিন স্কেনত শৰীৰত ৰে'ডিঅ'সক্ৰিয় ট্ৰেছাৰ দিয়া হয়।'"),
 23: ("A poor position can hide the lesion or cut off the anatomy, so the film is repeated and the "
      "patient receives a second dose. Noise from the machine, the contrast brand and the fee are not "
      "the concern. "
      "Check: 'Poor positioning may need a repeat exposure.'",
      "বেৰা অৱস্থানে ঘা লুকুৱাব পাৰে বা অংগ কাটি দিব পাৰে, সেয়ে ফিল্ম পুনৰ লোৱা হয় আৰু "
      "ৰোগীয়ে দ্বিতীয় মাত্ৰা পায়। যন্ত্ৰৰ শব্দ, কণ্ট্ৰাষ্টৰ ব্ৰেণ্ড আৰু মাচুল ইয়াৰ কথা নহয়। "
      "পৰীক্ষা: 'বেৰা অৱস্থানে পুনৰ এক্সপ'জাৰৰ প্ৰয়োজন কৰিব পাৰে।'"),
 24: ("The warning sign outside an X-ray room marks the area where radiation is in use, so staff and "
      "visitors stay out or take cover. It does not mean the room is closed, being cleaned or that "
      "photography is banned. "
      "Check: 'The sign warns that radiation is in use.'",
      "এক্স-ৰে' কোঠাৰ বাহিৰৰ সতৰ্কতা চিনে দেখুৱায় যে সেই এলেকাত বিকিৰণ চলি আছে, সেয়ে কৰ্মী "
      "আৰু দৰ্শকে বাহিৰত থাকে বা আঁৰ লয়। ই কোঠা বন্ধ, পৰিষ্কাৰ চলি আছে বা ফটো তোলা "
      "নিষিদ্ধ বুলি নুবুজায়। "
      "পৰীক্ষা: 'চিনে বিকিৰণ চলি থকাৰ সতৰ্কবাণী দিয়ে।'"),
 25: ("A chest film is taken erect with the shoulders rolled forward and a full deep breath held, so "
      "the lungs fill and the heart is not magnified. Sitting curled forward, walking and lying flat "
      "with a breath out all spoil the film. "
      "Check: 'A chest radiograph is taken standing with a deep breath.'",
      "বুকুৰ ফিল্ম থিয় হৈ, কান্ধ আগলৈ ঘূৰাই আৰু গভীৰ উশাহ ৰাখি তোলা হয়, যাতে ফুসফুস "
      "ভৰে আৰু হৃদয় ডাঙৰ হৈ নেদেখায়। নীহ হৈ বহা, খোজ কঢ়া আৰু উশাহ এৰি পথাৰত শুই থকাই "
      "ফিল্ম নষ্ট কৰে। "
      "পৰীক্ষা: 'বুকুৰ ৰেডিঅ'গ্ৰাফ থিয় হৈ গভীৰ উশাহৰ সৈতে তোলা হয়।'"),
 26: ("Late effects of excessive radiation include cancer and cataract, because the damage to DNA shows "
      "up years later. Sudden weight loss, immediate vomiting always and temporary red skin only "
      "describe acute or unrelated effects. "
      "Check: 'Cancer is a late effect of excessive radiation.'",
      "অতিৰিক্ত বিকিৰণৰ পলম প্ৰভাৱত কৰ্কট ৰোগ আৰু ছানি পৰে, কাৰণ DNA ৰ ক্ষতি বছৰৰ পিছত "
      "দেখা দিয়ে। হঠাতে ওজন কমা, সদায় লগে লগে বমি আৰু কেৱল অস্থায়ী ৰঙা ছালে তীব্ৰ বা "
      "সম্পৰ্কহীন প্ৰভাৱ বুজায়। "
      "পৰীক্ষা: 'কৰ্কট ৰোগ অতিৰিক্ত বিকিৰণৰ পলম প্ৰভাৱ।'"),
 27: ("Collimation narrows the beam to the part being examined, so the patient receives less dose and "
      "the image carries less scatter and better contrast. Longer exposure, a wider field always and "
      "cooling the tube are not its purpose. "
      "Check: 'Collimation restricts the beam to the area of interest.'",
      "কলিমেশনে ৰশ্মি পৰীক্ষা কৰা অংশলৈ সীমিত কৰে, সেয়ে ৰোগীয়ে কম মাত্ৰা পায় আৰু ছবিত "
      "কম বিক্ষিপ্ততা আৰু ভাল কণ্ট্ৰাষ্ট থাকে। বেছি সময়ৰ এক্সপ'জাৰ, সদায় বহল ক্ষেত্ৰ আৰু "
      "টিউব ঠাণ্ডা কৰা ইয়াৰ উদ্দেশ্য নহয়। "
      "পৰীক্ষা: 'কলিমেশনে ৰশ্মি প্ৰয়োজনীয় অংশলৈ সীমিত কৰে।'"),
 28: ("The radiograph confirms the site, the type and the displacement of the fracture, which decides "
      "the treatment. Blood pressure, blood sugar and hearing are checked by other means. "
      "Check: 'A radiograph confirms the site and type of fracture.'",
      "ৰেডিঅ'গ্ৰাফে হাড় ভঙাৰ ঠাই, প্ৰকাৰ আৰু স্থানচ্যুতি নিশ্চিত কৰে, যি চিকিৎসা নিৰ্ণয় "
      "কৰে। ৰক্তচাপ, ৰক্ত শৰ্কৰা আৰু শ্ৰৱণ ক্ষমতা আন উপায়েৰে পৰীক্ষা কৰা হয়। "
      "পৰীক্ষা: 'ৰেডিঅ'গ্ৰাফে হাড় ভঙাৰ ঠাই আৰু প্ৰকাৰ নিশ্চিত কৰে।'"),
 29: ("Metal chains and coins are radio-opaque and cast shadows over the lungs, so they are removed "
      "before a chest film. The identity band, cotton socks and the hospital gown do not hide the chest. "
      "Check: 'Metal chains and coins are removed before a chest X-ray.'",
      "ধাতুৰ চেইন আৰু মুদ্ৰা ৰেডিঅ'-অপেক আৰু ফুসফুসৰ ওপৰত ছাঁ পেলায়, সেয়ে বুকুৰ ফিল্মৰ "
      "আগতে আঁতৰোৱা হয়। পৰিচয়ৰ বেণ্ড, কপাহী মোজা আৰু চিকিৎসালয়ৰ গাউনে বুকু নেলুকুৱায়। "
      "পৰীক্ষা: 'বুকুৰ এক্স-ৰে'ৰ আগতে ধাতুৰ চেইন আৰু মুদ্ৰা আঁতৰোৱা হয়।'"),
 30: ("If pregnancy cannot be excluded, the exposure is deferred or the radiographer is told so the study "
      "can be justified and shielded, because the fetus is more sensitive. One film, shielding alone and "
      "a signed consent do not remove the risk. "
      "Check: 'Inform the radiographer and defer until pregnancy is excluded.'",
      "গৰ্ভাৱস্থা বাদ দিব নোৱাৰিলে এক্সপ'জাৰ পিছুৱাই বা ৰেডিঅ'গ্ৰাফাৰক জনাই পৰীক্ষা "
      "যুক্তিসংগ বনাই ঢাল দিয়া হয়, কাৰণ ভ্ৰুণ বেছি সংবেদনশীল। এটা ফিল্ম, কেৱল ঢাল আৰু "
      "সহি লোৱাই বিপদ নাইকিয়া নকৰে। "
      "পৰীক্ষা: 'ৰেডিঅ'গ্ৰাফাৰক জনাই গৰ্ভাৱস্থা বাদ নোহোৱালৈকে পিছুৱাই ৰখা।'"),
 31: ("Severe pain stops the patient lying flat, so prescribed analgesia is given and the limb is "
      "supported in the most comfortable position before the film. Cancelling, walking to the department "
      "and forcing the leg straight all harm the patient. "
      "Check: 'Give prescribed analgesia and support the limb in a comfortable position.'",
      "তীব্ৰ বিষে ৰোগীক পথাৰত শুব নিদিয়ে, সেয়ে ফিল্মৰ আগতে নিৰ্ধাৰিত ব্যথানাশক দি অংগটো "
      "আটাইতকৈ আৰামদায়ক অৱস্থাত ধৰি ৰখা হয়। বাতিল কৰা, খোজ কাঢ়ি বিভাগলৈ যোৱা আৰু ভৰি "
      "জোৰকৈ পোন কৰাই ৰোগীৰ ক্ষতি কৰে। "
      "পৰীক্ষা: 'নিৰ্ধাৰিত ব্যথানাশক দি অংগ আৰামদায়ক অৱস্থাত ধৰি ৰখা।'"),
 32: ("A barium enema needs a low residue diet and bowel cleansing as ordered, so the colon is empty and "
      "the barium coat is seen clearly. No preparation, a fatty meal and milk only leave stool that "
      "hides the mucosa. "
      "Check: 'Preparation for a barium enema is a low residue diet and bowel cleansing.'",
      "বেৰিয়াম ইনিমাৰ বাবে নিৰ্দেশ অনুসাৰে কম অৱশিষ্টযুক্ত খাদ্য আৰু অন্ত্ৰ পৰিষ্কাৰৰ "
      "প্ৰয়োজন, যাতে ক'লন খালী থাকে আৰু বেৰিয়ামৰ আৱৰণ স্পষ্ট দেখা যায়। কোনো প্ৰস্তুতি নাই, "
      "চৰ্বিযুক্ত আহাৰ আৰু কেৱল গাখীৰে মল ৰাখি শ্লেষ্মা লুকুৱায়। "
      "পৰীক্ষা: 'বেৰিয়াম ইনিমাৰ প্ৰস্তুতি কম অৱশিষ্টযুক্ত খাদ্য আৰু অন্ত্ৰ পৰিষ্কাৰ।'"),
 33: ("A cardiac pacemaker may be moved or heated by the MRI magnet and its leads can heat, so the "
      "radiographer must know before the scan. Saying nothing, removing the pacemaker and breath holding "
      "do not make it safe. "
      "Check: 'Inform the radiographer before the scan because a pacemaker may be unsafe.'",
      "MRI ৰ চুম্বকে হৃদযন্ত্ৰৰ পেচমেকাৰ লৰাব বা উমাব পাৰে আৰু ইয়াৰ লীড উমি যাব পাৰে, সেয়ে "
      "স্কেনৰ আগতে ৰেডিঅ'গ্ৰাফাৰক জনাব লাগে। একো নোকোৱা, পেচমেকাৰ আঁতৰোৱা আৰু উশাহ ৰখাই "
      "ইয়াক নিৰাপদ নকৰে। "
      "পৰীক্ষা: 'পেচমেকাৰ অসুৰক্ষিত হ'ব পাৰে বাবে স্কেনৰ আগতে ৰেডিঅ'গ্ৰাফাৰক জনোৱা।'"),
}

OPTIONS = {7: {0: "MRI (এম.আৰ.আই.)"}, 22: {0: "MRI (এম.আৰ.আই.)"}}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    for row, fixes in OPTIONS.items():
        for idx, text in fixes.items():
            qs[row]['options'][idx]['as'] = text
    inline, newline = render.save(P, qs)
    print(f'part B rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
