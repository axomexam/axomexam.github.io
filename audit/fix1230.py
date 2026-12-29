#!/usr/bin/env python3
"""Batch 1230 part A, DHS/DME nursing-paramedical physiotherapy-rehabilitation: rows 0-16."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/'
     'physiotherapy-rehabilitation/question-001.json')

EXPL = {
 0: ("Physiotherapy after a stroke works on the surviving brain and the muscles it drives, so the aim is "
     "to regain movement, balance and independence in daily tasks. The brain lesion itself cannot be "
     "cured, and physiotherapy does not change blood pressure or blood sugar. "
     "Check: 'The aim of physiotherapy after a stroke is to restore movement and independence.'",
     "ষ্ট্ৰ'কৰ পিছত ফিজিঅ'থেৰাপিয়ে ৰক্ষা পোৱা মগজু আৰু ই চলোৱা পেশীত কাম কৰে, সেয়ে উদ্দেশ্য "
     "হ'ল লৰচৰ, ভাৰসাম্য আৰু দৈনন্দিন কামত স্বাধীনতা ঘূৰাই অনা। মগজুৰ ঘা নিজে ভাল নহয়, আৰু "
     "ফিজিঅ'থেৰাপিয়ে ৰক্তচাপ বা ৰক্ত শৰ্কৰা নসলায়। "
     "পৰীক্ষা: 'ষ্ট্ৰ'কৰ পিছত ফিজিঅ'থেৰাপিৰ উদ্দেশ্য লৰচৰ আৰু স্বাধীনতা ঘূৰাই অনা।'"),
 1: ("In a passive movement the therapist supports the limb and moves the joint through its range while "
     "the patient makes no effort, which keeps the joint mobile when the muscles cannot work. Moving "
     "against resistance or alone is active exercise, and an immobilised joint is not moved at all. "
     "Check: 'A passive movement is one where the therapist moves the joint without patient effort.'",
     "পেছেৱ মুভমেণ্টত থেৰাপিষ্টে অংগটো ধৰি ৰাখি ৰোগীয়ে একো নকৰাকৈ গাঁঠিৰ পৰিসৰৰ মাজেৰে "
     "চলায়, যাৰ ফলত পেশীয়ে কাম কৰিব নোৱাৰিলেও গাঁঠি চলাচল কৰি থাকে। বাধাৰ বিৰুদ্ধে বা নিজে "
     "চলোৱা সক্ৰিয় ব্যায়াম, আৰু স্থিৰ কৰি ৰখা গাঁঠি একোৱে নচলে। "
     "পৰীক্ষা: 'পেছেৱ মুভমেণ্টত থেৰাপিষ্টে ৰোগীৰ প্ৰচেষ্টা নোহোৱাকৈ গাঁঠি চালায়।'"),
 2: ("A splint holds the limb in the position it needs for function and lets the inflamed tissue rest, "
     "so the joint does not shorten into a contracture. It does not build muscle power, measure a joint "
     "angle or replace an operation. "
     "Check: 'A splint supports and rests a limb in a functional position.'",
     "স্প্লিণ্টে অংগটো কামৰ বাবে প্ৰয়োজনীয় অৱস্থাত ধৰি ৰাখে আৰু প্ৰদাহ হোৱা কলাক জিৰণি দিয়ে, "
     "যাতে গাঁঠি চুটি হৈ কণ্ট্ৰেকচাৰ নহয়। ই পেশীৰ শক্তি নবঢ়ায়, গাঁঠিৰ কোণ নজোখে বা "
     "অপাৰেচনৰ সলনি নহয়। "
     "পৰীক্ষা: 'স্প্লিণ্টে অংগটো কাম কৰিব পৰা অৱস্থাত ধৰি ৰাখি জিৰণি দিয়ে।'"),
 3: ("Short wave diathermy passes a high frequency current through the tissue to produce deep heat, "
     "which is one of the physiotherapy modalities. Dialysis, endoscopy and blood transfusion are "
     "medical or surgical procedures and are not modalities of physiotherapy. "
     "Check: 'Short wave diathermy is a physiotherapy modality.'",
     "শৰ্ট ৱেৱ ডায়াথাৰ্মিয়ে উচ্চ কম্পনাংকৰ প্ৰৱাহ কলাৰ মাজেৰে পঠিয়াই গভীৰ উষ্ণতা সৃষ্টি কৰে, "
     "যি ফিজিঅ'থেৰাপিৰ এটা পদ্ধতি। ডায়েলাইছিছ, এণ্ড'স্কপি আৰু ৰক্ত সঞ্চাৰণ চিকিৎসা বা "
     "শল্যচিকিৎসাৰ পদ্ধতি, ফিজিঅ'থেৰাপিৰ নহয়। "
     "পৰীক্ষা: 'শৰ্ট ৱেৱ ডায়াথাৰ্মি ফিজিঅ'থেৰাপিৰ এটা পদ্ধতি।'"),
 4: ("A contracture forms when a joint is left still, so the capsule and the muscle shorten; regular "
     "range of motion exercises keep the tissue long and the joint free. Avoiding movement, complete bed "
     "rest and weeks of stillness all invite a contracture instead. "
     "Check: 'Regular range of motion exercises prevent a contracture.'",
     "গাঁঠি স্থিৰ হৈ থাকিলে কেপছুল আৰু পেশী চুটি হৈ কণ্ট্ৰেকচাৰ হয়; নিয়মীয়া ৰেঞ্জ অৱ "
     "ম'শ্বন ব্যায়ামে কলা দীঘল আৰু গাঁঠি মুক্ত ৰাখে। লৰচৰ এৰা, সম্পূৰ্ণ শয্যা বিশ্ৰাম আৰু "
     "সপ্তাহজুৰি স্থিৰ ৰখাই কণ্ট্ৰেকচাৰ মাতি আনে। "
     "পৰীক্ষা: 'নিয়মীয়া ৰেঞ্জ অৱ ম'শ্বন ব্যায়ামে কণ্ট্ৰেকচাৰ ৰোধ কৰে।'"),
 5: ("Traction pulls along the line of the limb to bring a fracture into line and to tire out the muscle "
     "spasm that holds it out of place. It does not stiffen a joint, reduce blood flow or strengthen the "
     "skin, so those choices describe other effects. "
     "Check: 'Traction aligns a fracture and relieves muscle spasm.'",
     "ট্ৰেকচনে অংগৰ ৰেখাত টান দি হাড় ভঙা ঠাই শাৰী কৰে আৰু ঠাইৰপৰা আঁতৰাই ধৰি ৰখা পেশীৰ "
     "স্পাজম শিথিল কৰে। ই গাঁঠি কঠিন নকৰে, ৰক্তস্ৰোত নকমায় বা ছাল শক্তিশালী নকৰে। "
     "পৰীক্ষা: 'ট্ৰেকচনে হাড় ভঙা ঠাই শাৰী কৰি পেশীৰ স্পাজম শিথিল কৰে।'"),
 6: ("In an active exercise the patient contracts the muscle and moves the joint himself, which builds "
     "strength and control. A therapist moving the joint is passive, and a machine or massage does the "
     "work for the patient, so those three are not active. "
     "Check: 'In an active exercise the patient moves the joint himself.'",
     "সক্ৰিয় ব্যায়ামত ৰোগীয়ে নিজেই পেশী সংকুচিত কৰি গাঁঠি চালায়, যাৰ ফলত শক্তি আৰু নিয়ন্ত্ৰণ "
     "বাঢ়ে। থেৰাপিষ্টে গাঁঠি চলোৱা পেছেৱ, আৰু যন্ত্ৰ বা মালিচে ৰোগীৰ সলনি কাম কৰে, সেয়ে "
     "সেই তিনিটা সক্ৰিয় নহয়। "
     "পৰীক্ষা: 'সক্ৰিয় ব্যায়ামত ৰোগীয়ে নিজেই গাঁঠি চালায়।'"),
 7: ("A walking stick is held on the stronger side, so the weight passes down the stick while the weak "
     "leg steps and the base of support is wider. Holding it on the weak side gives less support, and "
     "two hands or the mouth are not walking aids. "
     "Check: 'A walking stick is held on the stronger side.'",
     "খোজ কঢ়াৰ লাখুটিখন শক্তিশালী কাষত ধৰা হয়, যাতে দুৰ্বল ভৰিয়ে খোজ দিওঁতে ভাৰ লাখুটিখনেদি "
     "নামে আৰু ভৰিৰ ভেটা বহল হয়। দুৰ্বল কাষত ধৰিলে কম সহায় মেলে, আৰু দুয়ো হাত বা মুখেৰে "
     "খোজ কঢ়াৰ সহায়িকা নহয়। "
     "পৰীক্ষা: 'খোজ কঢ়াৰ লাখুটি শক্তিশালী কাষত ধৰা হয়।'"),
 8: ("Ultrasound sends high frequency sound waves into the tissue, which warms the deep structures, eases "
     "pain and softens scar and adhesion. It cannot measure blood pressure, take an image of bone or "
     "sterilise the skin. "
     "Check: 'Ultrasound therapy relieves pain and softens scar tissue.'",
     "আল্ট্ৰাছাউণ্ডে উচ্চ কম্পনাংকৰ শব্দ তৰংগ কলালৈ পঠিয়াই গভীৰ অংগ উমাই, বিষ কমায় আৰু "
     "দাগ তথা adhesion নৰম কৰে। ই ৰক্তচাপ জোখা, হাড়ৰ ছবি তোলা বা ছাল জীৱাণুমুক্ত কৰিব "
     "নোৱাৰে। "
     "পৰীক্ষা: 'আল্ট্ৰাছাউণ্ড থেৰাপিয়ে বিষ কমাই দাগ নৰম কৰে।'"),
 9: ("After a hip replacement the new joint can dislocate if the hip is flexed past ninety degrees, so "
     "the patient avoids deep bending, low seats and crossing the legs. Crossing the legs, bending "
     "forward and low stools all break that rule. "
     "Check: 'Avoid bending the hip beyond ninety degrees after a hip replacement.'",
     "হিপ ৰিপ্লেছমেণ্টৰ পিছত হিপ নব্বৈ ডিগ্ৰীতকৈ বেছি নীহ হ'লে নতুন গাঁঠি ওলাই যাব পাৰে, সেয়ে "
     "ৰোগীয়ে গভীৰকৈ নীহ হোৱা, চাপৰ চকী আৰু ভৰি জোৰা এৰে। ভৰি জোৰা, আগলৈ নীহ হোৱা আৰু চাপৰ "
     "ষ্টুলে এই নিয়ম ভাঙে। "
     "পৰীক্ষা: 'হিপ ৰিপ্লেছমেণ্টৰ পিছত হিপ নব্বৈ ডিগ্ৰীতকৈ বেছি ননব।'"),
 10: ("Rehabilitation aims at the highest function the person can reach with the body they have, whether "
      "that is walking, self care or work. It does not cure every disease, only shorten the hospital "
      "stay or replace medical treatment. "
      "Check: 'The goal of rehabilitation is the highest possible function.'",
      "পুনৰ্বাসনে ৰোগীয়ে নিজৰ শৰীৰেৰে যি সৰ্বোচ্চ কাৰ্যক্ষমতা পাব পাৰে তাৰ বাবে কাম কৰে, "
      "সেয়া খোজ কঢ়া, নিজৰ যতন বা কামেই নহওক। ই প্ৰতিটো ৰোগ ভাল নকৰে, কেৱল চিকিৎসালয়ৰ "
      "দিন নকমায় বা চিকিৎসাৰ সলনি নহয়। "
      "পৰীক্ষা: 'পুনৰ্বাসনৰ লক্ষ্য সৰ্বোচ্চ সম্ভৱ কাৰ্যক্ষমতা।'"),
 11: ("A hot pack is wrapped in cloth and the skin is checked often, because heat that is too intense "
      "burns skin that cannot feel it. Hours of application, use while the patient sleeps and direct "
      "contact with bare skin all risk a burn. "
      "Check: 'A hot pack is wrapped in cloth and the skin checked for reaction.'",
      "গৰম পোচ কাপোৰত মেৰিয়াই ছাল সঘনে চোৱা হয়, কাৰণ অতি তাপে অনুভূতি নথকা ছাল পুৰি পেলায়। "
      "ঘণ্টাজুৰি লগাই ৰখা, ৰোগী টোপনিত থকা অৱস্থাত ব্যৱহাৰ কৰা আৰু পোনে ছালত লগোৱাই পোৰাৰ "
      "বিপদ আনে। "
      "পৰীক্ষা: 'গৰম পোচ কাপোৰত মেৰিয়াই ছালৰ প্ৰতিক্ৰিয়া চোৱা হয়।'"),
 12: ("An assistive device is equipment that makes a task possible for a person with limited function, "
      "and a wheelchair is one. A thermometer, a stethoscope and a syringe are clinical tools, not aids "
      "to daily living. "
      "Check: 'A wheelchair is an assistive device.'",
      "সহায়ক সঁজুলি হ'ল এনে সজুলি যি সীমিত কাৰ্যক্ষমতা থকা লোকৰ বাবে কাম সম্ভৱ কৰে, আৰু "
      "হুইলচেয়াৰ তাৰ এটা। থাৰ্ম'মিটাৰ, ষ্টেথ'স্ক'প আৰু ছিৰিঞ্জ ক্লিনিকেল সঁজুলি, দৈনন্দিন "
      "জীৱনৰ সহায়ক নহয়। "
      "পৰীক্ষা: 'হুইলচেয়াৰ সহায়ক সঁজুলি।'"),
 13: ("Range of motion is the arc through which a joint can move, measured in degrees, and it is "
      "recorded before and after treatment to show progress. Muscle strength, bone length and walking "
      "speed are measured in other ways. "
      "Check: 'Range of motion means the full movement possible at a joint.'",
      "ৰেঞ্জ অৱ ম'শ্বন মানে গাঁঠি এটা যি বৃত্তত চলিব পাৰে, ডিগ্ৰীত জোখা হয়, আৰু উন্নতি "
      "দেখুৱাবলৈ চিকিৎসাৰ আগে পিছে লিখি ৰখা হয়। পেশীৰ শক্তি, হাড়ৰ দীঘ আৰু খোজৰ গতি বেলেগ "
      "উপায়েৰে জোখা হয়। "
      "পৰীক্ষা: 'ৰেঞ্জ অৱ ম'শ্বন মানে গাঁঠিৰ সম্পূৰ্ণ চলাচল।'"),
 14: ("A below knee prosthesis replaces the lost limb, so the patient can stand, transfer and walk again. "
      "It does not heal the stump faster, prevent every fall or replace physiotherapy and training. "
      "Check: 'A prosthesis allows standing and walking.'",
      "আঁঠুৰ তলৰ কৃত্ৰিম অংগই হেৰোৱা অংগৰ সলনি হয়, সেয়ে ৰোগীয়ে পুনৰ থিয় হ'ব, ঠাই সলাব "
      "আৰু খোজ কাঢ়িব পাৰে। ই ষ্টাম্প সোনকালে নিয়াৰায়, প্ৰতিটো পতন ৰোধ নকৰে বা "
      "ফিজিঅ'থেৰাপিৰ সলনি নহয়। "
      "পৰীক্ষা: 'কৃত্ৰিম অংগই থিয় হোৱা আৰু খোজ কঢ়াৰ সুযোগ দিয়ে।'"),
 15: ("Cryotherapy is the use of cold, through ice packs, cold packs or cold water, to reduce pain, "
      "swelling and muscle spasm. Electric current, a magnetic field and heat are other modalities, so "
      "none of them is cryotherapy. "
      "Check: 'Cryotherapy is the use of cold application.'",
      "ক্ৰায়'থেৰাপি মানে ঠাণ্ডাৰ ব্যৱহাৰ, বৰফৰ পোচ, ঠাণ্ডা পোচ বা ঠাণ্ডা পানীৰে, বিষ, ওফন্দা "
      "আৰু পেশীৰ স্পাজম কমাবলৈ। বিদ্যুৎ প্ৰৱাহ, চুম্বক ক্ষেত্ৰ আৰু তাপ আন পদ্ধতি, সেয়ে "
      "এটাও ক্ৰায়'থেৰাপি নহয়। "
      "পৰীক্ষা: 'ক্ৰায়'থেৰাপি ঠাণ্ডা প্ৰয়োগ।'"),
 16: ("In a spinal cord injury the cord must not bend or twist during a transfer, so the head, trunk and "
      "legs are kept in line and moved together. Lifting by the arms, sitting the patient up quickly or "
      "twisting the torso can damage the cord further. "
      "Check: 'Maintain spinal alignment throughout the transfer.'",
      "মেৰুদণ্ডৰ আঘাতত ঠাই সলোৱাৰ সময়ত মেৰুদণ্ড ননব আৰু নমেৰ খাব নালাগে, সেয়ে মূৰ, ধড় "
      "আৰু ভৰি একে ৰেখাত ৰাখি একেলগে লৰচৰ কৰা হয়। হাতেৰে দাঙা, সোনকালে বহুওৱা বা ধড় "
      "মেৰ খুওৱাই মেৰুদণ্ডৰ ক্ষতি বঢ়ায়। "
      "পৰীক্ষা: 'ঠাই সলোৱাৰ সময়ত মেৰুদণ্ডৰ ৰেখা ৰক্ষা কৰা।'"),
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
