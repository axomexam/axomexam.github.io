#!/usr/bin/env python3
"""Batch 1232 part C, DHS/DME biology human-physiology: rows 40-57. Rows 46, 48, 49, 50, 53, 55, 56 and
57 already met the owner's shape and were left as they stand."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/technical-science/biology/human-physiology/question-001.json'

EXPL = {
 40: ("White blood cells, chiefly the lymphocytes and the neutrophils, recognise and destroy pathogens "
      "and foreign material, so they carry immunity. Red cells carry oxygen, platelets clot, and plasma "
      "cells are only one kind of white cell. "
      "Check: 'White blood cells are chiefly responsible for immunity.'",
      "শ্বেত ৰক্ত কোষ, মূলতঃ লিম্ফ'চাইট আৰু নিউট্ৰ'ফিল, ৰোগজীৱাণু আৰু বাহিৰা পদাৰ্থ "
      "চিনি ধ্বংস কৰে, সেয়ে ইহঁতে ৰোগ প্ৰতিৰোধ ক্ষমতা কঢ়িয়ায়। ৰঙা কোষে অক্সিজেন "
      "কঢ়িয়ায়, প্লেটলেটে ৰক্ত জমায়, আৰু প্লাজমা কোষ শ্বেত কোষৰ এটা প্ৰকাৰ মাত্ৰ। "
      "পৰীক্ষা: 'ৰোগ প্ৰতিৰোধ ক্ষমতাৰ বাবে মূলতঃ শ্বেত ৰক্ত কোষ দায়ী।'"),
 41: ("Most absorption of digested food takes place in the small intestine, whose villi and microvilli "
      "give a huge surface with a rich blood supply. The oesophagus only conducts food, and the stomach "
      "and large intestine absorb little. "
      "Check: 'Most absorption occurs in the small intestine.'",
      "পচিত খাদ্যৰ বেছিভাগ শোষণ ক্ষুদ্ৰান্ত্ৰত হয়, যাৰ ভিলাই আৰু মাইক্ৰ'ভিলাইয়ে "
      "ৰক্তসংচাৰযুক্ত বিশাল পৃষ্ঠ দিয়ে। খাদ্যনলীয়ে কেৱল খাদ্য কঢ়িয়ায়, আৰু পেট আৰু "
      "ডাঙৰ অন্ত্ৰই কম শোষণ কৰে। "
      "পৰীক্ষা: 'বেছিভাগ শোষণ ক্ষুদ্ৰান্ত্ৰত হয়।'"),
 42: ("The right lung has three lobes, the upper, middle and lower, while the left has two, because the "
      "heart takes space on that side. Four, one and two lobes do not describe the right lung. "
      "Check: 'The right lung has three lobes.'",
      "সোঁ ফুসফুসত তিনিাটা ল'ব, ওপৰ, মাজ আৰু তলৰ, আনহাতে বাওঁ ফুসফুসত দুই, কাৰণ সেই "
      "ফালে হৃদয়ে ঠাই লয়। চাৰি, এটা আৰু দুই ল'বে সোঁ ফুসফুসৰ বৰ্ণনা নকৰে। "
      "পৰীক্ষা: 'সোঁ ফুসফুসত তিনিাটা ল'ব থাকে।'"),
 43: ("The adrenal medulla secretes adrenaline, which raises heart rate, blood pressure and blood sugar "
      "and prepares the body for an emergency. Thyroxine, oestrogen and insulin act on metabolism, "
      "reproduction and glucose instead. "
      "Check: 'The adrenal medulla secretes adrenaline.'",
      "এড্ৰিনেল মেডুলাই এড্ৰিনেলিন নিঃসৰণ কৰে, যি হৃদয়ৰ গতি, ৰক্তচাপ আৰু ৰক্ত শৰ্কৰা "
      "বঢ়াই শৰীৰক জৰুৰী অৱস্থাৰ বাবে সাজু কৰে। থাইৰক্সিন, ইষ্ট্ৰ'জেন আৰু ইনচুলিনে "
      "বিপাক, প্ৰজনন আৰু গ্লুক'জত কাম কৰে। "
      "পৰীক্ষা: 'এড্ৰিনেল মেডুলাই এড্ৰিনেলিন নিঃসৰণ কৰে।'"),
 44: ("The epiglottis folds over the opening of the larynx during swallowing, so food passes into the "
      "oesophagus and not into the windpipe. The larynx is the voice box, the pharynx the throat and the "
      "uvula part of the soft palate. "
      "Check: 'The epiglottis prevents food from entering the windpipe.'",
      "গিলাৰ সময়ত এপিগ্লটিছে লেৰিংক্সৰ মুখ ঢাকি দিয়ে, সেয়ে খাদ্য খাদ্যনলীলৈ যায়, "
      "শ্বাসনলীলৈ নাযায়। লেৰিংক্স স্বৰযন্ত্ৰ, ফেৰিংক্স ডিঙি আৰু ইউভুলা ক'মল তালুৰ অংশ। "
      "পৰীক্ষা: 'এপিগ্লটিছে খাদ্য শ্বাসনলীত সোমোৱাৰপৰা ৰোধ কৰে।'"),
 45: ("Urea is the main nitrogenous waste in human urine, made in the liver from ammonia and carried to "
      "the kidney for excretion. Creatinine comes from muscle and is excreted in smaller amounts, while "
      "ammonia and uric acid are minor fractions. "
      "Check: 'The principal nitrogenous waste in urine is urea.'",
      "মানুহৰ প্ৰস্ৰাৱত প্ৰধান নাইট্ৰ'জেনযুক্ত আৱৰ্জনা ইউৰিয়া, যি যকৃতত এম'নিয়াৰপৰা "
      "বনোৱা হয় আৰু নিষ্কাশনৰ বাবে বৃক্কলৈ নিয়া হয়। ক্ৰিয়েটিনিন পেশীৰপৰা আহি কম "
      "পৰিমাণত নিৰ্গত হয়, আনহাতে এম'নিয়া আৰু ইউৰিক এচিড সৰু অংশ। "
      "পৰীক্ষা: 'প্ৰস্ৰাৱৰ প্ৰধান নাইট্ৰ'জেনযুক্ত আৱৰ্জনা ইউৰিয়া।'"),
 47: ("The thick ascending limb is impermeable to water yet pumps sodium and chloride into the "
      "interstitium, so the tubular fluid becomes dilute while the medulla becomes concentrated. The "
      "proximal tubule and the ADH driven collecting duct do other jobs. "
      "Check: 'The thick ascending limb dilutes the tubular fluid.'",
      "ডাঠ আৰোহী শাখা পানীলৈ অপাৰগম্য কিন্তু ছ'ডিয়াম আৰু ক্ল'ৰাইড ইন্টাৰষ্টিছিয়ামলৈ "
      "পাম্প কৰে, সেয়ে টিউবুলাৰ তৰল পাতল হয় আৰু মেডুলা ঘন হয়। প্ৰক্সিমেল টিউবিউল আৰু "
      "ADH নিয়ন্ত্ৰিত কলেক্টিং ডাক্টে আন কাম কৰে। "
      "পৰীক্ষা: 'ডাঠ আৰোহী শাখাই টিউবুলাৰ তৰল পাতল কৰে।'"),
 51: ("Erythropoietin, released by the kidney when oxygen is low, stimulates the bone marrow to make "
      "more red cells, which is why a mountaineer's count rises at altitude. Insulin, thyroxine and "
      "cortisol do not control red cell production. "
      "Check: 'Erythropoietin raises the red cell count at altitude.'",
      "অক্সিজেন কম হ'লে বৃক্কই এৰিথ্ৰ'পয়েটিন এৰি দিয়ে, যি অস্থি মজ্জাক বেছি ৰঙা কোষ "
      "বনাবলৈ উদ্দীপিত কৰে, সেয়ে উচ্চ স্থানত আৰোহীৰ ৰঙা কোষ বাঢ়ে। ইনচুলিন, থাইৰক্সিন "
      "আৰু কৰ্টিছলে ৰঙা কোষ উৎপাদন নিয়ন্ত্ৰণ নকৰে। "
      "পৰীক্ষা: 'এৰিথ্ৰ'পয়েটিনে উচ্চ স্থানত ৰঙা কোষ বঢ়ায়।'"),
 52: ("Large volumes of dilute urine with intense thirst point to a lack of antidiuretic hormone, as in "
      "diabetes insipidus, because the collecting duct cannot reabsorb water. Glucagon, aldosterone and "
      "adrenaline do not control water reabsorption. "
      "Check: 'The defect is a deficiency of antidiuretic hormone.'",
      "বেছি পৰিমাণৰ পাতল প্ৰস্ৰাৱ আৰু তীব্ৰ পিয়াহে এণ্টিডাইউৰেটিক হৰম'নৰ অভাৱ বুজায়, "
      "ডায়েবিটিছ ইনছিপিডাছৰ দৰে, কাৰণ কলেক্টিং ডাক্টে পানী পুনৰ শোষণ কৰিব নোৱাৰে। "
      "গ্লুকাগন, এল্ড'ষ্টেৰন আৰু এড্ৰিনেলিনে পানীৰ পুনৰ শোষণ নিয়ন্ত্ৰণ নকৰে। "
      "পৰীক্ষা: 'দোষটো এণ্টিডাইউৰেটিক হৰম'নৰ অভাৱ।'"),
 54: ("The medulla oblongata holds the respiratory and the cardiac centres, so a lesion there disturbs "
      "automatic breathing and heart rate most directly. Vision, balance and voluntary movement are "
      "served by the occipital lobe, the cerebellum and the motor cortex. "
      "Check: 'A medullary lesion disturbs automatic breathing and heart rate.'",
      "মেডুলা অবলংগাটাত শ্বসন আৰু হৃদয়ৰ কেন্দ্ৰ থাকে, সেয়ে তাত ঘা হ'লে স্বয়ংক্ৰিয় উশাহ "
      "আৰু হৃদয়ৰ গতি আটাইতকৈ পোনে ক্ষতিগ্ৰস্ত হয়। দৃষ্টি, ভাৰসাম্য আৰু ইচ্ছাকৃত লৰচৰ "
      "অক্সিপিটেল ল'ব, চেৰিবেলাম আৰু মটৰ কৰ্টেক্সে কৰে। "
      "পৰীক্ষা: 'মেডুলাৰ ঘাই স্বয়ংক্ৰিয় উশাহ আৰু হৃদয়ৰ গতি ক্ষতিগ্ৰস্ত কৰে।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 58
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part C rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()
