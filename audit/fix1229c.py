#!/usr/bin/env python3
"""Batch 1229 part C, DHS/DME nursing-paramedical pharmacology: explanations for rows 32-49, with rows 36
and 46 rebuilt because they repeated rows 26 and 19."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/pharmacology/'
     'question-001.json')

EXPL = {
 32: ("A swallowed drug is carried to the liver and partly destroyed before it reaches the rest of the "
      "body, which is first pass metabolism; under the tongue it goes straight into the blood and acts "
      "within minutes. Addiction, taste and stomach absorption are not the reason. "
      "Check: 'Sublingual administration avoids first pass metabolism and acts faster.'",
      "গিলা ঔষধ যকৃতলৈ গৈ শৰীৰৰ বাকী অংশত পৌঁছাৰ আগতে আংশিক নষ্ট হয়, যাক ফাৰ্ষ্ট পাছ "
      "মেটাবলিজম বোলে; জিভাৰ তলত ঔষধ পোনে ৰক্তত সোমাই মিনিটৰ ভিতৰত কাম কৰে। "
      "নিচাসক্তি, সোৱাদ আৰু পেটত শোষণ ইয়াৰ কাৰণ নহয়। "
      "পৰীক্ষা: 'জিভাৰ তলৰ পথে ফাৰ্ষ্ট পাছ মেটাবলিজম এৰাই সোনকালে কাম কৰে।'"),
 33: ("Two drugs that both lengthen the QT interval can together set off a dangerous rhythm, so the "
      "combination is clarified with the prescriber before either is given. Giving both, doubling one or "
      "stopping one quietly are all unsafe. "
      "Check: 'Clarify the combination with the prescriber before giving.'",
      "দুয়োটা ঔষধে QT অন্তৰাল দীঘল কৰিলে একেলগে বিপদজনক ছন্দ আৰম্ভ হ'ব পাৰে, সেয়ে এটাও "
      "দিয়াৰ আগতে চিকিৎসকৰ লগত স্পষ্ট কৰা হয়। দুয়োটা দিয়া, এটাত দুগুণ দিয়া বা নজনাকৈ এটা "
      "বন্ধ কৰা — সবেই অসুৰক্ষিত। "
      "পৰীক্ষা: 'দিয়াৰ আগতে চিকিৎসকৰ লগত সংযোগটো স্পষ্ট কৰা।'"),
 34: ("A glucose of 55 with the patient awake is hypoglycaemia, so fifteen grams of fast acting "
      "carbohydrate is given and the glucose is rechecked in fifteen minutes. The next insulin dose, a "
      "protein meal or water and rest would let the glucose fall further. "
      "Check: 'Give fifteen grams of fast acting carbohydrate and recheck in fifteen minutes.'",
      "ৰোগী সজাগ অৱস্থাত গ্লুক'জ 55 হোৱা মানে হাইপ'গ্লাইচিমিয়া, সেয়ে পোন্ধৰ গ্ৰাম দ্ৰুত "
      "কাম কৰা কাৰ্ব'হাইড্ৰেট দি পোন্ধৰ মিনিটৰ পিছত গ্লুক'জ পুনৰ চোৱা হয়। পিছৰ ইনচুলিন "
      "ড'জ, প্ৰ'টিনযুক্ত আহাৰ বা পানী আৰু জিৰণিয়ে গ্লুক'জ আৰু কমাব। "
      "পৰীক্ষা: 'পোন্ধৰ গ্ৰাম দ্ৰুত কাৰ্ব'হাইড্ৰেট দি পোন্ধৰ মিনিটত পুনৰ চোৱা।'"),
 35: ("Flushing over the face and trunk with itching during a vancomycin infusion is the infusion "
      "reaction, so the rate is slowed and the reaction reported. A rapid bolus, ignoring it or speeding "
      "up to finish would make it worse. "
      "Check: 'Slow the infusion and report the reaction.'",
      "ভেনক'মাইচিন ড্ৰিপ চলি থকা সময়ত মুখ আৰু বুকুত ৰঙা ভাব আৰু খজুৱতি হোৱা ইনফিউশন "
      "প্ৰতিক্ৰিয়া, সেয়ে ড্ৰিপৰ গতি কমাই প্ৰতিক্ৰিয়া জনোৱা হয়। দ্ৰুত বলাছ, আওকাণ কৰা বা "
      "সোনকালে শেষ কৰিবলৈ গতি বঢ়োৱাই অৱস্থা বেয়া কৰে। "
      "পৰীক্ষা: 'ড্ৰিপৰ গতি কমাই প্ৰতিক্ৰিয়া জনোৱা।'"),
 36: ("Heparin is neutralised by protamine sulphate, which binds it and reverses its effect within "
      "minutes, so this is the antidote after an overdose. Vitamin K reverses warfarin, naloxone "
      "reverses opioids and atropine reverses cholinergic poisoning. "
      "Check: 'Protamine sulphate is the antidote for heparin overdose.'",
      "হেপাৰিন protamine sulphate য়ে নিষ্ক্ৰিয় কৰে, যি ইয়াৰ লগত বান্ধ খাই মিনিটৰ ভিতৰত "
      "প্ৰভাৱ উলটি দিয়ে, সেয়ে অতিমাত্ৰাৰ পিছত এইটো প্ৰতিষেধক। ভিটামিন K য়ে ৱাৰফেৰিন, "
      "নেলক্স'নে অপিঅয়ড আৰু এট্ৰ'পিনে ক'লিনাৰ্জিক বিষ উলটি দিয়ে। "
      "পৰীক্ষা: 'হেপাৰিন অতিমাত্ৰাৰ প্ৰতিষেধক protamine sulphate।'"),
 37: ("Isoniazid interferes with vitamin B6, so numbness and tingling in the feet mean peripheral "
      "neuropathy and pyridoxine is added to prevent it. Rifampicin, streptomycin and ethambutol treat "
      "the infection but do not correct this deficiency. "
      "Check: 'Pyridoxine is added for isoniazid neuropathy.'",
      "আইছ'নিয়াজিডে ভিটামিন B6 ৰ কামত বাধা দিয়ে, সেয়ে ভৰিত জুমুৱা আৰু জিনজিননি মানে "
      "পেৰিফেৰেল নিউৰ'পেথি, আৰু ইয়াক ৰোধ কৰিবলৈ পাইৰিডক্সিন যোগ কৰা হয়। ৰিফাম্পিচিন, "
      "ষ্ট্ৰেপ্ট'মাইচিন আৰু ইথাম্বিউটলে সংক্ৰমণৰ চিকিৎসা কৰে কিন্তু এই অভাৱ শুধৰণি নকৰে। "
      "পৰীক্ষা: 'আইছ'নিয়াজিডৰ নিউৰ'পেথিলৈ পাইৰিডক্সিন যোগ কৰা হয়।'"),
 38: ("Morphine slows the gut, so constipation is expected and is prevented from the first day with a "
      "stool softener, a laxative, fluids and fibre. Halving the dose, drinking less water or daily "
      "enemas are the wrong approach. "
      "Check: 'Start a stool softener and laxative prophylactically.'",
      "মৰ্ফিনে অন্ত্ৰৰ গতি লেহেম কৰে, সেয়ে কোষ্ঠবদ্ধতা আশা কৰিব পাৰি আৰু প্ৰথম দিনাৰপৰাই "
      "মল নৰম কৰা ঔষধ, ৰেচক, তৰল আৰু আঁহৰে ৰোধ কৰা হয়। ড'জ আধা কৰা, কম পানী খোৱা বা "
      "প্ৰতিদিনে ইনিমা দিয়া ভুল পদ্ধতি। "
      "পৰীক্ষা: 'আগতীয়াকৈ মল নৰম কৰা ঔষধ আৰু ৰেচক আৰম্ভ কৰা।'"),
 39: ("An irritant drug is given deep into the ventrogluteal muscle and injected slowly, which lets the "
      "drug spread and reduces the pain. The shortest needle, hard massage or a rapid deltoid injection "
      "all increase pain and leakage. "
      "Check: 'Use the ventrogluteal site and inject slowly.'",
      "উত্তেজক ঔষধ ভেণ্ট্ৰ'গ্লুটিয়েল পেশীত গভীৰকৈ লেহেমকৈ দিয়া হয়, যাৰ ফলত ঔষধ বিয়পি যায় "
      "আৰু বিষ কমে। আটাইতকৈ চুটি ছুই, জোৰেৰে মালিচ বা ডেল্টয়ডত দ্ৰুত ইঞ্জেকচনে বিষ আৰু "
      "ওলাই যোৱা বঢ়ায়। "
      "পৰীক্ষা: 'ভেণ্ট্ৰ'গ্লুটিয়েল ঠাই ব্যৱহাৰ কৰি লেহেমকৈ দিয়া।'"),
 40: ("Many drugs cross the placenta and can harm the fetus, so a medicine prescribed for someone else "
      "is never taken in pregnancy and she must see her own doctor. A half dose, the same dose or a "
      "twelve week cut-off are all unsafe advice. "
      "Check: 'Many drugs cross the placenta, so she must see her own doctor.'",
      "বহুতো ঔষধে প্লাছেণ্টা পাৰ হৈ ভ্ৰুণৰ ক্ষতি কৰিব পাৰে, সেয়ে আনৰ বাবে লিখা ঔষধ "
      "গৰ্ভাৱস্থাত কেতিয়াও নলয় আৰু তেওঁ নিজৰ চিকিৎসকক চাব লাগে। আধা ড'জ, একে ড'জ বা বাৰ "
      "সপ্তাহৰ পিছত যিকোনো ঔষধ নিৰাপদ বুলি কোৱা — সবেই অসুৰক্ষিত পৰামৰ্শ। "
      "পৰীক্ষা: 'বহুতো ঔষধে প্লাছেণ্টা পাৰ হয়, সেয়ে তেওঁ নিজৰ চিকিৎসকক চাব লাগে।'"),
 41: ("The abdomen has loose tissue and steady absorption, so the skin is pinched and the needle goes "
      "in at forty-five to ninety degrees. A deep deltoid injection, scarred skin and firm massage are "
      "wrong for this route. "
      "Check: 'Use the abdomen, pinch the skin and inject at forty-five to ninety degrees.'",
      "পেটৰ কলা শিথিল আৰু শোষণ সমান, সেয়ে ছাল টানি ধৰি ছুই পঞ্চল্লিশৰপৰা নব্বৈ ডিগ্ৰীত "
      "সোমোৱা হয়। ডেল্টয়ডত গভীৰ ইঞ্জেকচন, দাগ পৰা ছাল আৰু জোৰেৰে মালিচ এই পথৰ বাবে ভুল। "
      "পৰীক্ষা: 'পেট ব্যৱহাৰ কৰি ছাল টানি পঞ্চল্লিশৰপৰা নব্বৈ ডিগ্ৰীত দিয়া।'"),
 42: ("Photosensitivity means the skin reacts badly to sunlight, so direct sun is avoided and "
      "protective clothing and sunscreen are used. Sunbathing, night dosing with free sun or stopping "
      "the drug alone are unsafe. "
      "Check: 'Avoid direct sunlight and use protective clothing and sunscreen.'",
      "ফ'ট'ছেনছিটিভিটী মানে ছালে সূৰ্যৰ পোহৰত বেয়াকৈ প্ৰতিক্ৰিয়া কৰে, সেয়ে পোনে সূৰ্যৰ পোহৰ "
      "এৰি সুৰক্ষামূলক বস্ত্ৰ আৰু ছানস্ক্ৰিন ব্যৱহাৰ কৰা হয়। ৰ'দত বহা, ৰাতি ঔষধ লৈ দিনত "
      "মুকলিকৈ ঘূৰা বা নিজেই ঔষধ বন্ধ কৰা অসুৰক্ষিত। "
      "পৰীক্ষা: 'পোনে সূৰ্যৰ পোহৰ এৰি সুৰক্ষামূলক বস্ত্ৰ আৰু ছানস্ক্ৰিন ব্যৱহাৰ কৰা।'"),
 43: ("Vomiting, tremor and confusion on lithium suggest a raised blood level, so the next dose is held "
      "and a serum level is requested at once. A low salt diet, ignoring the tremor or continuing the "
      "dose would let the toxicity worsen. "
      "Check: 'Hold the next dose and report for a serum level at once.'",
      "লিথিয়াম লোৱা ৰোগীত বমি, কম্পন আৰু বিভ্ৰান্তি হ'লে ৰক্তত ইয়াৰ পৰিমাণ বঢ়া বুজায়, "
      "সেয়ে পিছৰ ড'জ ধৰি ৰাখি লগে লগে ৰক্ত পৰীক্ষা বিচৰা হয়। কম লুণযুক্ত খাদ্য, কম্পন "
      "আওকাণ কৰা বা ড'জ চলাই ৰখাই বিষাক্ততা বঢ়ায়। "
      "পৰীক্ষা: 'পিছৰ ড'জ ধৰি ৰাখি লগে লগে ৰক্ত পৰীক্ষালৈ জনোৱা।'"),
 44: ("A late dose is given as charted without doubling, and the delay is documented and reported, "
      "because a double dose can reach a toxic level. Changing the frequency, doubling or skipping the "
      "dose all distort the treatment. "
      "Check: 'Document the delay and give the dose without doubling it.'",
      "পলম হোৱা ড'জ দুগুণ নকৰি লিখা অনুসাৰে দিয়া হয়, আৰু পলম লিপিবদ্ধ কৰি জনোৱা হয়, কাৰণ "
      "দুগুণ ড'জে বিষাক্ত মাত্ৰাত পৌঁছাব পাৰে। সময়সূচী সলোৱা, দুগুণ দিয়া বা ড'জ এৰি দিয়াই "
      "চিকিৎসা বিকৃত কৰে। "
      "পৰীক্ষা: 'পলম লিপিবদ্ধ কৰি দুগুণ নকৰাকৈ ড'জ দিয়া।'"),
 45: ("Needing a reliever more than ten times a day means the asthma is not controlled, so the nurse "
      "reports for a preventer inhaler to be added. More reliever, stopping it or a second reliever "
      "would not treat the inflammation behind the wheeze. "
      "Check: 'Report because frequent reliever use means the asthma is not controlled.'",
      "দিনে দহ বাৰতকৈ বেছি ৰিলিভাৰ লাগিলে হাঁপানি নিয়ন্ত্ৰণত নাই, সেয়ে নাৰ্ছে প্ৰিভেণ্টৰ "
      "ইনহেলৰ যোগ কৰিবলৈ জনায়। বেছি ৰিলিভাৰ, বন্ধ কৰা বা দ্বিতীয় ৰিলিভাৰে হুইজৰ পিছৰ প্ৰদাহৰ "
      "চিকিৎসা নকৰে। "
      "পৰীক্ষা: 'সঘনে ৰিলিভাৰ মানে হাঁপানি নিয়ন্ত্ৰণত নাই বাবে জনোৱা।'"),
 46: ("Digoxin slows the heart, so a pulse of 48 means another dose could slow it further, and the "
      "dose is held and reported. Giving the dose, half of it or with coffee would not be safe, and a "
      "rate under 60 is checked before every dose. "
      "Check: 'Hold the dose and report the bradycardia.'",
      "ডাইগক্সিনে হৃদয় লেহেম কৰে, সেয়ে নাড়ী 48 হ'লে পিছৰ ড'জে আৰু লেহেম কৰিব পাৰে, আৰু "
      "ড'জ ধৰি ৰাখি জনোৱা হয়। ড'জ দিয়া, আধা দিয়া বা কফিৰ সৈতে দিয়া সুৰক্ষিত নহয়, আৰু "
      "60 ৰ তল গতি প্ৰতিটো ড'জৰ আগতে পৰীক্ষা কৰা হয়। "
      "পৰীক্ষা: 'ড'জ ধৰি ৰাখি ব্ৰেডিকাৰ্ডিয়া জনোৱা।'"),
 47: ("Fever, chills and back pain ten minutes into a transfusion is a reaction, so the transfusion is "
      "stopped at once, the line kept open with saline and the reaction reported. Continuing, a "
      "painkiller or slowing the rate risks a severe reaction. "
      "Check: 'Stop the transfusion at once, keep the line open with saline and report.'",
      "ৰক্ত সঞ্চাৰণ আৰম্ভ হোৱাৰ দহ মিনিটত জ্বৰ, কঁপনি আৰু পিঠিৰ বিষ হ'লে প্ৰতিক্ৰিয়া, সেয়ে "
      "লগে লগে বন্ধ কৰি ছেলাইনৰে লাইন খোলা ৰাখি জনোৱা হয়। চলাই ৰখা, ব্যথানাশক দিয়া বা "
      "গতি কমোৱাই গুৰুতৰ প্ৰতিক্ৰিয়াৰ বিপদ আনে। "
      "পৰীক্ষা: 'লগে লগে বন্ধ কৰি ছেলাইনৰে লাইন খোলা ৰাখি জনোৱা।'"),
 48: ("Brands of the same medicine contain the same active ingredient, but the fillers, the release form "
      "and the cost can differ, which is why the prescriber may switch. Doubling the dose, calling it a "
      "different drug or denying any shared ingredient are all wrong. "
      "Check: 'The active ingredient is the same but fillers and cost may differ.'",
      "একে ঔষধৰ বিভিন্ন ব্ৰেণ্ডত একে সক্ৰিয় উপাদান থাকে, কিন্তু ভৰোৱা পদাৰ্থ, ওলোৱাৰ ধৰণ আৰু "
      "দাম বেলেগ হ'ব পাৰে, সেয়ে চিকিৎসকে ব্ৰেণ্ড সলাব পাৰে। ড'জ দুগুণ কৰা, সম্পূৰ্ণ বেলেগ "
      "ঔষধ বুলি কোৱা বা একে উপাদান নাই বুলি অমান্য কৰা — সবেই ভুল। "
      "পৰীক্ষা: 'সক্ৰিয় উপাদান একে, কিন্তু ভৰোৱা পদাৰ্থ আৰু দাম বেলেগ হ'ব পাৰে।'"),
 49: ("A monoamine oxidase inhibitor with cheese, which is rich in tyramine, can push the blood pressure "
      "up sharply, so a severe headache with a stiff neck is reported at once as a hypertensive crisis. "
      "A hot drink, more cheese or an early dose would make it worse. "
      "Check: 'Report at once as a possible hypertensive crisis.'",
      "টাইৰামিনযুক্ত পনীৰৰ লগত ম'ন'এমিন অক্সিডেজ ইনহিবিটৰ ল'লে ৰক্তচাপ হঠাতে বহুত বাঢ়ে, "
      "সেয়ে তীব্ৰ মূৰৰ বিষ আৰু ডিঙি টান হ'লে লগে লগে হাইপাৰটেনছিভ ক্ৰাইছিছ হিচাপে জনোৱা হয়। "
      "গৰম পানীয়, বেছি পনীৰ বা আগতীয়া ড'জে অৱস্থা বেয়া কৰে। "
      "পৰীক্ষা: 'সম্ভাব্য হাইপাৰটেনছিভ ক্ৰাইছিছ হিচাপে লগে লগে জনোৱা।'"),
}

TEXT = {41: {('options', 0, 'as'): "পেটত ছাল টানি ধৰি পঞ্চল্লিশৰপৰা নব্বৈ ডিগ্ৰীত ইঞ্জেকচন দিয়া"}}


REBUILD = {
 36: dict(
   q_en="The antidote for heparin overdose is",
   q_as="হেপাৰিনৰ অতিমাত্ৰাৰ প্ৰতিষেধক কি",
   opts_en=["vitamin K", "protamine sulphate", "naloxone", "atropine"],
   opts_as=["ভিটামিন K", "প্ৰ'টামিন ছালফেট", "নেলক্স'ন", "এট্ৰ'পিন"],
   correct=1),
 46: dict(
   q_en="A patient on digoxin has an apical pulse of 48 per minute. The nurse should",
   q_as="ডাইগক্সিন লোৱা ৰোগীৰ হৃদয়ৰ গতি প্ৰতি মিনিটত 48। নাৰ্ছে কি কৰিব",
   opts_en=["give the dose as charted", "give half the dose",
            "give the dose with a cup of coffee", "hold the dose and report the bradycardia"],
   opts_as=["লিখা অনুসাৰে ড'জ দিব", "আধা ড'জ দিব",
            "এক কাপ কফিৰ সৈতে ড'জ দিব", "ড'জ ধৰি ৰাখি ব্ৰেডিকাৰ্ডিয়া জনাব"],
   correct=3),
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
