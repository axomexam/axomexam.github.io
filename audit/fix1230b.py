#!/usr/bin/env python3
"""Batch 1230 part B, DHS/DME nursing-paramedical physiotherapy-rehabilitation: rows 17-33, with row 33
rebuilt because it repeated the passive movement fact of row 1."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/'
     'physiotherapy-rehabilitation/question-001.json')

EXPL = {
 17: ("In an isometric exercise the muscle contracts and holds while the joint does not move, which "
      "builds strength without stressing a healing joint. Joint movement, movement against resistance "
      "and stretching are other forms of exercise. "
      "Check: 'Isometric exercise is muscle contraction without joint movement.'",
      "আইছ'মেট্ৰিক ব্যায়ামত পেশী সংকুচিত হৈ ধৰি থাকে কিন্তু গাঁঠি নচলে, যাৰ ফলত আৰোগ্য হৈ "
      "থকা গাঁঠিত চাপ নিদিয়াকৈ শক্তি বাঢ়ে। গাঁঠি চলোৱা, বাধাৰ বিৰুদ্ধে চলোৱা আৰু টানি "
      "মেলোৱা আন ধৰণৰ ব্যায়াম। "
      "পৰীক্ষা: 'আইছ'মেট্ৰিক ব্যায়াম গাঁঠি নচলাকৈ পেশী সংকোচন।'"),
 18: ("A pressure relieving mattress spreads the body weight and changes the pressure points, so the "
      "skin is not squeezed against one spot for hours. Keeping the patient warm, improving appetite and "
      "measuring weight are not its purpose. "
      "Check: 'A pressure relieving mattress reduces the risk of pressure sores.'",
      "চাপ লাঘৱ কৰা মেট্ৰেছে শৰীৰৰ ওজন বিলাই দিয়ে আৰু চাপৰ ঠাই সলনি কৰে, যাতে ছাল ঘণ্টাজুৰি "
      "একে ঠাইত চেপ খাই নাথাকে। ৰোগীক উম ৰখা, ভোক বঢ়োৱা আৰু ওজন জোখা ইয়াৰ উদ্দেশ্য নহয়। "
      "পৰীক্ষা: 'চাপ লাঘৱ কৰা মেট্ৰেছে চাপৰ ঘাৰ আশংকা কমায়।'"),
 19: ("Chest pain, severe breathlessness, dizziness or a falling blood pressure mean the exercise is "
      "beyond the patient's capacity, so the session stops and the finding is reported. Slight sweating, "
      "a wish to rest briefly and mild tiredness are expected. "
      "Check: 'Stop the session at once if chest pain or severe breathlessness appears.'",
      "বুকুৰ বিষ, তীব্ৰ উশাহ কষ্ট, মূৰ ঘূৰণা বা ৰক্তচাপ নামা মানে ব্যায়াম ৰোগীৰ সামৰ্থ্যৰ "
      "বাহিৰত, সেয়ে ছেছন বন্ধ কৰি জনোৱা হয়। লাহৰ ঘাম, অলপ জিৰণিৰ ইচ্ছা আৰু লাহৰ পেশী "
      "ক্লান্তি স্বাভাৱিক। "
      "পৰীক্ষা: 'বুকুৰ বিষ বা তীব্ৰ উশাহ কষ্ট হ'লে লগে লগে ছেছন বন্ধ কৰা।'"),
 20: ("Occupational therapy works on the tasks of daily life, such as dressing, feeding and adapting the "
      "home, while physiotherapy works on movement, strength and modalities. Surgery, joint range only "
      "and electrotherapy only do not describe it. "
      "Check: 'Occupational therapy focuses on daily living tasks and adaptive techniques.'",
      "অকিউপেছনেল থেৰাপিয়ে দৈনন্দিন জীৱনৰ কামত কাম কৰে, যেনে কাপোৰ পিন্ধা, খোৱা আৰু ঘৰ "
      "খাপ খুওৱা, আনহাতে ফিজিঅ'থেৰাপিয়ে লৰচৰ, শক্তি আৰু পদ্ধতিত। অপাৰেচন, কেৱল গাঁঠিৰ "
      "পৰিসৰ আৰু কেৱল ইলেক্ট্ৰ'থেৰাপিয়ে ইয়াৰ বৰ্ণনা নহয়। "
      "পৰীক্ষা: 'অকিউপেছনেল থেৰাপি দৈনন্দিন কাম আৰু খাপ খুওৱা পদ্ধতিত কেন্দ্ৰিত।'"),
 21: ("Early mobilisation keeps the chest clear, the circulation moving and the gut working, so chest "
      "infection, clots and ileus are fewer. It does not increase wound infection, pain always or the "
      "length of the stay. "
      "Check: 'Early mobilisation means fewer chest infections and clots.'",
      "সোনকালে লৰচৰ কৰিলে বুকু পৰিষ্কাৰ, ৰক্ত চলাচল সচল আৰু অন্ত্ৰৰ গতি থাকে, সেয়ে বুকুৰ "
      "সংক্ৰমণ, পিণ্ড আৰু ileus কম হয়। ই ঘাৰ সংক্ৰমণ, সদায় বিষ বা চিকিৎসালয়ত থকাৰ দিন "
      "নবঢ়ায়। "
      "পৰীক্ষা: 'সোনকালে লৰচৰ কৰিলে বুকুৰ সংক্ৰমণ আৰু পিণ্ড কম হয়।'"),
 22: ("A TENS unit sends a mild electric current through the skin, which blocks pain signals along the "
      "nerve, so pain eases without drugs. It does not strengthen bone, take images or measure a joint "
      "angle. "
      "Check: 'TENS relieves pain by electrical stimulation.'",
      "TENS যন্ত্ৰই ছালেদি মৃদু বিদ্যুৎ প্ৰৱাহ পঠিয়াই স্নায়ুৰে যোৱা বিষৰ সংকেত অৱৰোধ কৰে, "
      "সেয়ে ঔষধ নোহোৱাকৈ বিষ কমে। ই হাড় শক্তিশালী নকৰে, ছবি নতোলে বা গাঁঠিৰ কোণ নজোখে। "
      "পৰীক্ষা: 'TENS য়ে বিদ্যুৎ উদ্দীপনাৰে বিষ কমায়।'"),
 23: ("Before a transfer the wheels are locked, the brakes are checked and each step is explained, so "
      "the chair cannot slide and the patient can help. A twisted back, free wheels and no explanation "
      "risk a fall and a back injury. "
      "Check: 'Lock the wheels and explain each step.'",
      "ঠাই সলোৱাৰ আগতে চকা লক কৰি, ব্ৰেক চাই আৰু প্ৰতিটো খোজ বুজাই দিয়া হয়, যাতে চকী পিছলি "
      "নাযায় আৰু ৰোগীয়ে সহায় কৰিব পাৰে। পিঠি মেৰ খুওৱা, চকা মুকলি ৰখা আৰু নুবুজোৱাই পতন "
      "আৰু পিঠিৰ আঘাতৰ বিপদ আনে। "
      "পৰীক্ষা: 'চকা লক কৰি প্ৰতিটো খোজ বুজোৱা।'"),
 24: ("A below elbow prosthesis carries a hook or a hand that lets the patient grasp objects and manage "
      "daily tasks such as eating and dressing. It is not for hearing, for walking or for seeing. "
      "Check: 'A below elbow prosthesis is used for grasping and daily tasks.'",
      "কিলাকুটিৰ তলৰ কৃত্ৰিম অংগত হুক বা হাত থাকে যি ৰোগীক বস্তু ধৰিবলৈ আৰু খোৱা-পিন্ধাৰ দৰে "
      "দৈনন্দিন কাম কৰিবলৈ দিয়ে। ই শুনা, খোজ কঢ়া বা দেখা কামৰ বাবে নহয়। "
      "পৰীক্ষা: 'কিলাকুটিৰ তলৰ কৃত্ৰিম অংগ ধৰা আৰু দৈনন্দিন কামৰ বাবে।'"),
 25: ("Ankylosis is the stiffening and fixation of a joint so that it cannot move, and it may follow "
      "arthritis, injury or infection. Increased joint movement, muscle weakness and a fracture are "
      "different findings, so none of them is ankylosis. "
      "Check: 'Ankylosis means stiffening and fixation of a joint.'",
      "এংকাইল'ছিছ মানে গাঁঠি কঠিন হৈ স্থিৰ হৈ যোৱা, যাৰ ফলত ই নচলেই, আৰু ই আৰ্থ্ৰাইটিছ, "
      "আঘাত বা সংক্ৰমণৰ পিছত হ'ব পাৰে। গাঁঠিৰ চলাচল বঢ়া, পেশী দুৰ্বলতা আৰু হাড় ভঙা বেলেগ "
      "লক্ষণ, সেয়ে এটাও এংকাইল'ছিছ নহয়। "
      "পৰীক্ষা: 'এংকাইল'ছিছ মানে গাঁঠি কঠিন হৈ স্থিৰ হোৱা।'"),
 26: ("Crutches are fitted so the top sits two to three fingers below the armpit and the elbows bend "
      "slightly, which keeps the weight on the hands and off the nerves in the armpit. Pressing into the "
      "armpit or straight elbows causes nerve palsy. "
      "Check: 'The crutch top sits two to three fingers below the armpit.'",
      "ক্ৰাঞ্চ এনে ভাৱে লগোৱা হয় যাতে ওপৰৰ অংশ বগলিৰ দুৰৰপৰা তিনিটা আঙুলি তলত থাকে আৰু "
      "কিলাকুটি অলপ নীহ থাকে, যাৰ ফলত ভাৰ হাতত পৰে আৰু বগলিৰ স্নায়ুত নপৰে। বগলিত টেপ খোৱা "
      "বা কিলাকুটি পোনে ৰখাই স্নায়ুৰ পক্ষাঘাত কৰে। "
      "পৰীক্ষা: 'ক্ৰাঞ্চৰ ওপৰৰ অংশ বগলিৰ দুৰৰপৰা তিনিটা আঙুলি তলত থাকে।'"),
 27: ("A compression bandage squeezes the tissues and limits the swelling that follows a sprain, which "
      "reduces pain and stiffness. It does not stiffen the joint permanently, replace rest or increase "
      "bleeding. "
      "Check: 'A compression bandage limits swelling.'",
      "কম্প্ৰেছন বেণ্ডেজে কলাত চাপ দি মোচ খোৱাৰ পিছৰ ওফন্দা সীমিত কৰে, যাৰ ফলত বিষ আৰু কঠিনতা "
      "কমে। ই গাঁঠি স্থায়ীভাৱে কঠিন নকৰে, জিৰণিৰ সলনি নহয় বা ৰক্তক্ষৰণ নবঢ়ায়। "
      "পৰীক্ষা: 'কম্প্ৰেছন বেণ্ডেজে ওফন্দা সীমিত কৰে।'"),
 28: ("A prosthesis presses on the stump and on the bony points inside the socket, so that skin is "
      "checked every day for redness, blistering or breakdown. Fingertips, scalp and elbows are not "
      "where a leg prosthesis presses. "
      "Check: 'Check the stump and pressure points for skin breakdown.'",
      "কৃত্ৰিম অংগে ষ্টাম্প আৰু ছকেটৰ ভিতৰৰ হাড়ৰ ওপৰত চাপ দিয়ে, সেয়ে সেই ছাল প্ৰতিদিনে ৰঙা, "
      "ফোপা বা ফটা আছে নে নাই চোৱা হয়। আঙুলিৰ মূৰ, মূৰৰ ছাল আৰু কিলাকুটি ভৰিৰ কৃত্ৰিম "
      "অংগই চাপ দিয়া ঠাই নহয়। "
      "পৰীক্ষা: 'ষ্টাম্প আৰু চাপৰ ঠাইত ছাল ফটা আছে নে নাই চোৱা।'"),
 29: ("Good body mechanics keep the load close to the body, the feet apart, the back straight and the "
      "leg muscles working, which protects the spine. Lifting with the back muscles, twisting and "
      "reaching far forward all load the discs. "
      "Check: 'Keep the load close and use the leg muscles.'",
      "ভাল বডি মেকানিক্সে ভাৰ শৰীৰৰ ওচৰত, ভৰি আঁতৰাই, পিঠি পোনে আৰু ভৰিৰ পেশী চলাই ৰাখে, "
      "যি মেৰুদণ্ড ৰক্ষা কৰে। পিঠিৰ পেশীৰে দাঙা, মেৰ খুওৱা আৰু বহু আগলৈ হাত মেলাই ডিস্কত "
      "চাপ পেলায়। "
      "পৰীক্ষা: 'ভাৰ শৰীৰৰ ওচৰত ৰাখি ভৰিৰ পেশী ব্যৱহাৰ কৰা।'"),
 30: ("A stump bandage is applied firmly at the distal end and more loosely towards the groin in a "
      "figure of eight, so the stump is shaped for the socket and the blood supply is not cut off. Tight "
      "at the top, loose throughout or night only are wrong. "
      "Check: 'Wrap the stump distally firm and proximally looser in a figure of eight.'",
      "ষ্টাম্পৰ বেণ্ডেজ আগৰ মূৰত টান আৰু কুঁচতলিৰ ফালে অলপ শিথিলকৈ আঠৰ দৰে মেৰিওৱা হয়, "
      "যাতে ষ্টাম্প ছকেটৰ বাবে আকৃতি লয় আৰু ৰক্তসংচাৰ বন্ধ নহয়। ওপৰত টান, গোটেইখন শিথিল "
      "বা কেৱল ৰাতি — সবেই ভুল। "
      "পৰীক্ষা: 'ষ্টাম্প আগত টান আৰু ওপৰলৈ শিথিলকৈ আঠৰ দৰে মেৰিওৱা।'"),
 31: ("A painful shoulder after a stroke is often a subluxation from weak muscles, so the arm is "
      "supported in a sling or on a pillow and never pulled by the hand or the arm. Full range at once, "
      "deep massage and lifting by the arm add pain and injury. "
      "Check: 'Support the arm in a sling or on a pillow and avoid pulling it.'",
      "ষ্ট্ৰ'কৰ পিছত কান্ধৰ বিষ প্ৰায়ে দুৰ্বল পেশীৰপৰা হোৱা subluxation, সেয়ে বাহুটো "
      "স্লিং বা গাৰুত ধৰি ৰখা হয় আৰু হাত বা বাহুৰপৰা কেতিয়াও নাটানি। লগে লগে সম্পূৰ্ণ "
      "পৰিসৰ, গভীৰ মালিচ আৰু বাহুৰে দাঙাই বিষ আৰু আঘাত বঢ়ায়। "
      "পৰীক্ষা: 'বাহু স্লিং বা গাৰুত ধৰি ৰাখি নাটানিব।'"),
 32: ("The hand grips sit at wrist level with the elbows slightly bent, so the arms take the weight and "
      "the axillary pads never press into the armpit. Shorter crutches, pads pressed into the armpit and "
      "stooping to hold them are all wrong fitting. "
      "Check: 'The hand grips sit at wrist level with the elbows slightly bent.'",
      "হাতৰ গ্ৰিপ কব্জিৰ সমান উচ্চতাত থাকে আৰু কিলাকুটি অলপ নীহ থাকে, যাতে ভাৰ বাহুৱে লয় আৰু "
      "বগলিৰ পেডে বগলিত কেতিয়াও টেপ নাখায়। চুটি ক্ৰাঞ্চ, বগলিত পেড টেপ খোৱা আৰু নীহ হৈ "
      "ধৰা — সবেই ভুল ফিটিং। "
      "পৰীক্ষা: 'হাতৰ গ্ৰিপ কব্জিৰ সমানত আৰু কিলাকুটি অলপ নীহ।'"),
 33: ("Gait training teaches the patient to walk in a safe and efficient pattern, with or without an aid, "
      "and it is built up step by step from standing balance to a full stride. A permanent wheelchair, "
      "weight lifting and breathing work are other parts of rehabilitation. "
      "Check: 'Gait training teaches a safe and efficient walking pattern.'",
      "গেইট ট্ৰেইনিঙে ৰোগীক সহায়িকা লগত বা নোহোৱাকৈ সুৰক্ষিত আৰু কাৰ্যকৰী আৰ্হিত খোজ "
      "কাঢ়িবলৈ শিকায়, আৰু ই থিয় হোৱাৰ ভাৰসাম্যৰপৰা সম্পূৰ্ণ খোজলৈ খোজে খোজে আগবাঢ়ে। "
      "স্থায়ী হুইলচেয়াৰ, ওজন দাঙা আৰু উশাহৰ ব্যায়াম পুনৰ্বাসনৰ আন অংশ। "
      "পৰীক্ষা: 'গেইট ট্ৰেইনিঙে সুৰক্ষিত আৰু কাৰ্যকৰী খোজৰ আৰ্হি শিকায়।'"),
}

REBUILD = {
 33: dict(
   q_en="The term gait training means teaching the patient to",
   q_as="গেইট ট্ৰেইনিং শব্দৰ অৰ্থ ৰোগীক কি শিকোৱা",
   opts_en=["walk in a safe and efficient pattern", "use a wheelchair permanently",
            "lift weights with the arms", "breathe deeply during exercise"],
   opts_as=["সুৰক্ষিত আৰু কাৰ্যকৰী আৰ্হিত খোজ কাঢ়িবলৈ", "স্থায়ীভাৱে হুইলচেয়াৰ ব্যৱহাৰ কৰিবলৈ",
            "বাহুৰে ওজন দাঙিবলৈ", "ব্যায়ামৰ সময়ত গভীৰ উশাহ ল'বলৈ"],
   correct=0),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, spec in REBUILD.items():
        assert qs[row]['correct'] == spec['correct']
        qs[row]['q'] = {'en': spec['q_en'], 'as': spec['q_as']}
        qs[row]['options'] = [{'en': e, 'as': a} for e, a in zip(spec['opts_en'], spec['opts_as'])]
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part B rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
