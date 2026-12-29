#!/usr/bin/env python3
"""Batch 1230 part C, DHS/DME nursing-paramedical physiotherapy-rehabilitation: rows 34-49, with row 37
rebuilt because it repeated the isometric fact of row 17."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/'
     'physiotherapy-rehabilitation/question-001.json')

EXPL = {
 34: ("A bandage that is too tight stops the blood flow, so the toes are checked for colour, warmth, "
      "sensation and capillary refill after it is applied and at every round. Tightest possible, "
      "covering the toes and raising the foot above the head are not the checks. "
      "Check: 'Check the toes for colour, warmth, sensation and capillary refill.'",
      "অতি টান বেণ্ডেজে ৰক্তস্ৰোত বন্ধ কৰে, সেয়ে লগোৱাৰ পিছত আৰু প্ৰতিটো ৰাউণ্ডত ভৰিৰ "
      "আঙুলিৰ ৰং, উম, অনুভূতি আৰু capillary refill চোৱা হয়। যিমান পাৰি টান, আঙুলি ঢাকি দিয়া "
      "আৰু ভৰি মূৰৰ ওপৰত ৰখা — এইবোৰ পৰীক্ষা নহয়। "
      "পৰীক্ষা: 'আঙুলিৰ ৰং, উম, অনুভূতি আৰু capillary refill চোৱা।'"),
 35: ("Two weeks in bed let the flexor muscles shorten, so the knee cannot straighten; this is a flexion "
      "contracture and it needs early mobilisation and stretching. A new fracture, immediate surgery and "
      "normal stiffness that settles are not the explanation. "
      "Check: 'A knee that cannot straighten after bed rest is a flexion contracture.'",
      "দুই সপ্তাহ শয্যাত থাকিলে নমনীয় পেশী চুটি হয়, সেয়ে আঁঠু পোন কৰিব নোৱাৰি; এইটো "
      "ফ্লেক্সন কণ্ট্ৰেকচাৰ আৰু ইয়াৰ বাবে সোনকালে লৰচৰ আৰু টানি মেলা লাগে। নতুন হাড় ভঙা, "
      "ততালিকে অপাৰেচন আৰু নিজে ভাল হোৱা কঠিনতা ইয়াৰ কাৰণ নহয়। "
      "পৰীক্ষা: 'শয্যা বিশ্ৰামৰ পিছত পোন কৰিব নোৱাৰা আঁঠু ফ্লেক্সন কণ্ট্ৰেকচাৰ।'"),
 36: ("A sliding board lets the patient move across with the head and trunk supported in line, so the "
      "spine does not twist during the transfer. Dragging on a sheet, lifting under the arms and asking "
      "the patient to stand and pivot all risk cord damage. "
      "Check: 'Use a sliding board with the head and trunk supported in line.'",
      "স্লাইডিং ব'ৰ্ডে মূৰ আৰু ধড় একে ৰেখাত ধৰি ৰাখি ৰোগীক পিছলাই নিয়াৰ সুযোগ দিয়ে, যাতে "
      "ঠাই সলোৱাৰ সময়ত মেৰুদণ্ড নমেৰ খায়। চাদৰত টানি নিয়া, বগলিৰে দাঙা আৰু থিয় হৈ ঘূৰিবলৈ "
      "কোৱাই মেৰুদণ্ডৰ ক্ষতিৰ বিপদ আনে। "
      "পৰীক্ষা: 'মূৰ আৰু ধড় একে ৰেখাত ধৰি স্লাইডিং ব'ৰ্ড ব্যৱহাৰ কৰা।'"),
 37: ("Flaccid paralysis means the muscle has lost its tone and feels soft and weak, and it follows a "
      "lower motor nerve lesion. Increased tone with spasm is spasticity, while pain on movement and "
      "loss of sensation alone are different findings. "
      "Check: 'Flaccid paralysis is loss of muscle tone with weakness.'",
      "ফ্লাছিড পেৰালাইছিছ মানে পেশীয়ে নিজৰ টান হেৰুৱাই নৰম আৰু দুৰ্বল হয়, আৰু ই তলৰ "
      "মটৰ স্নায়ুৰ ক্ষতিৰ পিছত হয়। স্পাজমৰ সৈতে টান বঢ়া স্পাষ্টিচিটি, আনহাতে কেৱল চলোৱাত "
      "বিষ বা অনুভূতি হেৰুওৱা বেলেগ লক্ষণ। "
      "পৰীক্ষা: 'ফ্লাছিড পেৰালাইছিছ পেশীৰ টান হেৰুৱাই দুৰ্বল হোৱা।'"),
 38: ("In a recent deep vein thrombosis the clot can break off, so vigorous massage and strong exercise "
      "of that leg are avoided until anticoagulation has settled it. Deep massage before exercise, "
      "resisted work and hanging the leg down all raise that risk. "
      "Check: 'Avoid vigorous massage and exercise of the leg with a deep vein thrombosis.'",
      "শেহতীয়া ডিপ ভেইন থ্ৰম্ব'ছিছত পিণ্ড ভাঙি যাব পাৰে, সেয়ে ঔষধে ইয়াক স্থিৰ নকৰালৈকে সেই "
      "ভৰিৰ জোৰকৈ মালিচ আৰু শক্তিশালী ব্যায়াম এৰা হয়। ব্যায়ামৰ আগতে গভীৰ মালিচ, বাধাৰ "
      "বিৰুদ্ধে কাম আৰু ভৰি ওলমাই ৰখাই সেই বিপদ বঢ়ায়। "
      "পৰীক্ষা: 'ডিপ ভেইন থ্ৰম্ব'ছিছ থকা ভৰিত জোৰকৈ মালিচ আৰু ব্যায়াম এৰা।'"),
 39: ("Ninety degrees of flexion on day two is on track after a knee replacement, so the prescribed "
      "exercises continue and the range is recorded each day. Keeping the knee still, stopping exercise "
      "and forcing it to 120 degrees would lose the movement gained. "
      "Check: 'Continue the prescribed exercise programme and record the range.'",
      "আঁঠু ৰিপ্লেছমেণ্টৰ পিছত দ্বিতীয় দিনত নব্বৈ ডিগ্ৰী নমন শুদ্ধ পথত, সেয়ে নিৰ্দেশিত "
      "ব্যায়াম চলাই ৰাখি প্ৰতিদিনে পৰিসৰ লিখি ৰখা হয়। আঁঠু স্থিৰ ৰখা, ব্যায়াম বন্ধ কৰা আৰু "
      "জোৰকৈ 120 ডিগ্ৰীলৈ নমোৱাই পোৱা চলাচল হেৰুৱায়। "
      "পৰীক্ষা: 'নিৰ্দেশিত ব্যায়াম চলাই ৰাখি পৰিসৰ লিখি ৰখা।'"),
 40: ("A walker is moved forward first and then the patient steps into it, so the frame is always in "
      "front for support. Stepping backwards, lifting it with each step and holding it on one side all "
      "take that support away. "
      "Check: 'Move the walker forward first, then step into it.'",
      "ৱাকাৰ আগতে আগবঢ়াই তাৰ পিছত ৰোগীয়ে তাত খোজ দিয়ে, যাতে ফ্ৰেম সদায় সহায়ৰ বাবে আগত "
      "থাকে। পিছলৈ খোজ দিয়া, প্ৰতিটো খোজত দাঙি লৈ যোৱা আৰু এফালে ধৰাই সেই সহায় আঁতৰায়। "
      "পৰীক্ষা: 'ৱাকাৰ আগতে আগবঢ়াই তাৰ পিছত তাত খোজ দিয়া।'"),
 41: ("Red marks on the heels mean the pressure is not being relieved, so the patient is repositioned "
      "regularly and the heels are floated on a pillow. Relying on the mattress, rubbing the marks and "
      "keeping the head up at forty-five degrees do not offload them. "
      "Check: 'Reposition regularly and offload the heels with a pillow.'",
      "গোৰোহাত ৰঙা দাগ মানে চাপ লাঘৱ হোৱা নাই, সেয়ে ৰোগীক নিয়মীয়াকৈ লৰচৰ কৰোৱা হয় আৰু "
      "গোৰোহা গাৰুৰ ওপৰত ওপঙাই ৰখা হয়। মেট্ৰেছৰ ওপৰত নিৰ্ভৰ কৰা, দাগ ঘঁহা আৰু মূৰ পঞ্চল্লিশ "
      "ডিগ্ৰীত ওখকৈ ৰখাই চাপ নলাঘৱায়। "
      "পৰীক্ষা: 'নিয়মীয়াকৈ লৰচৰ কৰাই গাৰুৰে গোৰোহাৰ চাপ লাঘৱ কৰা।'"),
 42: ("Drooling with a wet voice after swallowing means the swallow is unsafe, so the patient is kept "
      "nil by mouth and a swallowing assessment is requested. Thin fluids, soft food and reassurance all "
      "risk aspiration into the airway. "
      "Check: 'Keep the patient nil by mouth and request a swallowing assessment.'",
      "গিলাৰ পিছত লেলা ওলোৱা আৰু কণ্ঠ ভিজা হোৱা মানে গিলা নিৰাপদ নহয়, সেয়ে ৰোগীক মুখেৰে "
      "একো নিদিয়াকৈ ৰাখি গিলাৰ মূল্যাংকন বিচৰা হয়। পাতল তৰল, নৰম খাদ্য আৰু সান্ত্বনাই শ্বাসপথলৈ "
      "খাদ্য যোৱাৰ বিপদ আনে। "
      "পৰীক্ষা: 'ৰোগীক মুখেৰে একো নিদি গিলাৰ মূল্যাংকন বিচৰা।'"),
 43: ("Diaphragmatic breathing is taught with a hand on the abdomen and slow deep breaths through the "
      "nose, so the diaphragm does the work and the abdominal wound is not strained. Holding the breath, "
      "shallow breathing and rapid mouth breathing defeat that. "
      "Check: 'Place a hand on the abdomen and teach slow deep breaths through the nose.'",
      "মধ্যচ্ছদাৰ উশাহ পেটত হাত থৈ নাকেদি লেহেমকৈ গভীৰ উশাহ লোৱাৰে শিকোৱা হয়, যাতে মধ্যচ্ছদাই "
      "কাম কৰে আৰু পেটৰ ঘাত জোৰ নপৰে। উশাহ ৰখা, অগভীৰ উশাহ আৰু মুখেৰে দ্ৰুত উশাহে ইয়াক "
      "নিষ্ফল কৰে। "
      "পৰীক্ষা: 'পেটত হাত থৈ নাকেদি লেহেমকৈ গভীৰ উশাহ লোৱা শিকোৱা।'"),
 44: ("Heat relaxes the tissue and reduces pain, so the shoulder can be moved further with less "
      "discomfort in the exercise that follows. It does not replace exercise, strengthen the muscle "
      "directly or numb the joint permanently. "
      "Check: 'Heat relaxes tissue and reduces pain so exercise is easier.'",
      "তাপে কলা শিথিল কৰি বিষ কমায়, সেয়ে পিছৰ ব্যায়ামত কান্ধ কম অস্বস্তিৰে বেছি চলাব পাৰি। "
      "ই ব্যায়ামৰ সলনি নহয়, পেশী পোনে শক্তিশালী নকৰে বা গাঁঠি স্থায়ীভাৱে অনুভূতিহীন নকৰে। "
      "পৰীক্ষা: 'তাপে কলা শিথিল কৰি বিষ কমাই ব্যায়াম সহজ কৰে।'"),
 45: ("Rehabilitation is goal based and continues while function is still improving, so the end is set "
      "by the goals rather than by discharge, a fixed number of weeks or a healed wound. "
      "Check: 'Rehabilitation is goal based and continues while function improves.'",
      "পুনৰ্বাসন লক্ষ্যভিত্তিক আৰু কাৰ্যক্ষমতা বাঢ়ি থকালৈকে চলি থাকে, সেয়ে শেষত লক্ষ্যয়ে "
      "নিৰ্ণয় কৰে, চিকিৎসালয়ৰপৰা ওলোৱা, নিৰ্দিষ্ট সপ্তাহ বা ঘা জোৰা লগাই নহয়। "
      "পৰীক্ষা: 'পুনৰ্বাসন লক্ষ্যভিত্তিক আৰু কাৰ্যক্ষমতা বঢ়াৰ লগে লগে চলি থাকে।'"),
 46: ("A cold pack is left on for fifteen to twenty minutes with the skin checked, because a longer "
      "application can cause a cold burn and a reflex rush of blood. One full hour, five seconds and an "
      "unlimited time are all wrong. "
      "Check: 'Apply a cold pack for fifteen to twenty minutes with the skin checked.'",
      "ঠাণ্ডা পোচ পোন্ধৰৰপৰা বিশ মিনিটলৈ ৰাখি ছাল চোৱা হয়, কাৰণ বেছি সময় লগালে ঠাণ্ডাৰে পোৰণি "
      "আৰু ৰক্ত প্ৰবাহ হঠাতে বাঢ়ে। এঘণ্টা সম্পূৰ্ণ, পাঁচ ছেকেণ্ড আৰু সীমা নোহোৱা সময় — "
      "সবেই ভুল। "
      "পৰীক্ষা: 'ঠাণ্ডা পোচ পোন্ধৰৰপৰা বিশ মিনিটলৈ ৰাখি ছাল চোৱা।'"),
 47: ("A limb with reduced sensation does not feel the pressure of the socket, so damage can begin "
      "without pain and is found only by daily inspection. The skin is not replaced monthly and the "
      "prosthesis does not change colour from day to day. "
      "Check: 'Pressure damage begins before it is felt in a limb with reduced sensation.'",
      "অনুভূতি কম থকা অংগই ছকেটৰ চাপ অনুভৱ নকৰে, সেয়ে বিষ নোহোৱাকৈয়ে ক্ষতি আৰম্ভ হয় আৰু "
      "কেৱল প্ৰতিদিনৰ পৰীক্ষাই ধৰিব পাৰে। ছাল মাহে মাহে সলনি নহয় আৰু কৃত্ৰিম অংগই দিনে দিনে "
      "ৰং নসলায়। "
      "পৰীক্ষা: 'অনুভূতি কম থকা অংগত চাপৰ ক্ষতি অনুভৱৰ আগতে আৰম্ভ হয়।'"),
 48: ("A hand that cannot feed after three months is still worth training, so occupational therapy works "
      "on feeding tasks and on adapting the method. Stopping therapy, calling recovery over and feeding "
      "the patient at every meal all remove the chance to improve. "
      "Check: 'Involve occupational therapy to work on feeding tasks.'",
      "তিনি মাহৰ পিছতো খুৱাব নোৱাৰা হাতত এতিয়াও প্ৰশিক্ষণৰ মূল্য আছে, সেয়ে অকিউপেছনেল "
      "থেৰাপিয়ে খোৱাৰ কাম আৰু পদ্ধতি খাপ খুওৱাত কাম কৰে। থেৰাপি বন্ধ কৰা, আৰোগ্য শেষ বুলি "
      "কোৱা আৰু প্ৰতিবাৰে খুৱাই দিয়াই উন্নতিৰ সুযোগ আঁতৰায়। "
      "পৰীক্ষা: 'খোৱাৰ কামত কাম কৰিবলৈ অকিউপেছনেল থেৰাপি জড়িত কৰা।'"),
 49: ("An activity log shows how much the patient is doing and picks up chest pain, breathlessness or "
      "palpitations early, so the programme can be adjusted. It does not replace medication, prove "
      "fitness for surgery or remove the need for follow up. "
      "Check: 'Track progress and detect warning symptoms early.'",
      "কাৰ্যকলাপৰ লগে ৰোগীয়ে কিমান কৰিছে দেখুৱায় আৰু বুকুৰ বিষ, উশাহ কষ্ট বা ধপধপনি "
      "সোনকালে ধৰা পেলায়, যাতে কাৰ্যসূচী সলনি কৰিব পাৰি। ই ঔষধৰ সলনি নহয়, অপাৰেচনৰ বাবে "
      "সক্ষম বুলি প্ৰমাণ নকৰে বা ফল' আপৰ প্ৰয়োজন নাইকিয়া নকৰে। "
      "পৰীক্ষা: 'অগ্ৰগতি লিখি ৰাখি বিপদৰ লক্ষণ সোনকালে ধৰা।'"),
}

TEXT = {41: {('options', 3, 'as'): "শয্যাৰ মূৰ স্থায়ীভাৱে পঞ্চল্লিশ ডিগ্ৰীলৈ দাঙি ৰখা"}}


REBUILD = {
 37: dict(
   q_en="The term flaccid paralysis means",
   q_as="flaccid paralysis শব্দৰ অৰ্থ কি",
   opts_en=["loss of muscle tone with weakness", "increased muscle tone with spasm",
            "pain on movement only", "loss of sensation without weakness"],
   opts_as=["পেশীৰ টান হেৰুৱাই দুৰ্বল হোৱা", "স্পাজমৰ সৈতে পেশীৰ টান বঢ়া",
            "কেৱল চলোৱাত বিষ", "দুৰ্বলতা নোহোৱাকৈ অনুভূতি হেৰুওৱা"],
   correct=0),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, spec in REBUILD.items():
        assert qs[row]['correct'] == spec['correct']
        qs[row]['q'] = {'en': spec['q_en'], 'as': spec['q_as']}
        qs[row]['options'] = [{'en': e, 'as': a} for e, a in zip(spec['opts_en'], spec['opts_as'])]
    for row, fixes in TEXT.items():
        for key, text in fixes.items():
            qs[row][key[0]][key[1]][key[2]] = text
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part C rows {sorted(EXPL)} | rebuilt {sorted(REBUILD)} | inline={inline}')


if __name__ == '__main__':
    main()
