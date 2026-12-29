#!/usr/bin/env python3
"""Batch 1225, DHS/DME nursing-paramedical lab-technology: eight explanations rewritten, three rows
rebuilt because they repeated another row, three option sets translated. Nothing is deleted (R59)
and no key index moves: each rebuilt row keeps the answer slot its old row used."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/lab-technology/'
     'question-001.json')

EXPL = {
 0: ("A healthy adult man carries about 13 to 17 g/dL of haemoglobin, and the range falls with age "
     "and differs in pregnancy. A value below it is anaemia, and a value far above it suggests "
     "polycythaemia or dehydration rather than good health. "
     "Check: 'The normal adult male haemoglobin is 13 to 17 g/dL.'",
     "সুস্থ প্ৰাপ্তবয়স্ক পুৰুষৰ হিম'গ্লবিন প্ৰায় 13 ৰপৰা 17 গ্ৰা./ডে.লি., আৰু বয়সৰ লগত পৰিসৰ "
     "নামে আৰু গৰ্ভাৱস্থাত বেলেগ হয়। তলৰ মান ৰক্তহীনতা, আৰু বহু ওপৰৰ মান পলিচাইথিমিয়া বা "
     "পানীৰ অভাৱ, সুস্বাস্থ্য নহয়। "
     "পৰীক্ষা: 'প্ৰাপ্তবয়স্ক পুৰুষৰ স্বাভাৱিক হিম'গ্লবিন 13 ৰপৰা 17 গ্ৰা./ডে.লি.'"),
 5: ("The median cubital vein runs across the front of the elbow, is large and superficial, and has "
     "no big artery or nerve lying over it, so a needle there is easy to place and safe. The femoral "
     "vein needs deep pressure beside a major artery, the jugular vein sits next to the carotid, and "
     "foot veins are small and painful. "
     "Check: 'The median cubital vein is the usual venepuncture site.'",
     "মিডিয়ান কিউবিটেল শিৰা কিলাকুটিৰ আগফালে থাকে, ডাঙৰ আৰু পৃষ্ঠত, আৰু ওপৰত কোনো ডাঙৰ ধমনী বা "
     "স্নায়ু নাই, সেয়ে তাত ছুচ মৰা সহজ আৰু নিৰাপদ। ফিম'ৰেল শিৰালৈ ডাঙৰ ধমনীৰ কাষেৰে গভীৰে "
     "চাপিব লাগে, জগুলাৰ শিৰা কেৰ'টিডৰ কাষত আৰু ভৰিৰ শিৰা সৰু আৰু বিষদায়ক। "
     "পৰীক্ষা: 'মিডিয়ান কিউবিটেল শিৰাই ছুচ মৰাৰ সাধাৰণ ঠাই।'"),
 8: ("Coagulation tests need the calcium of the sample bound, because the clotting cascade uses it, "
     "and sodium citrate does exactly that in a fixed one to nine ratio; the laboratory adds calcium "
     "back to start the reaction. EDTA and heparin also stop clotting but distort the test, and "
     "fluoride is kept for glucose. "
     "Check: 'Sodium citrate is the anticoagulant in a prothrombin time tube.'",
     "জমা পৰীক্ষাত নমুনাৰ কেলছিয়াম বান্ধি ৰাখিব লাগে, কাৰণ জমা প্ৰক্ৰিয়াই তাক ব্যৱহাৰ কৰে, আৰু "
     "ছ'ডিয়াম ছাইট্ৰেটে এক অনুপাত নৰ পৰা নত ঠিক তাকেই কৰে; পৰীক্ষাগাৰে কেলছিয়াম ঘূৰাই দি প্ৰক্ৰিয়া "
     "আৰম্ভ কৰে। EDTA আৰু হেপাৰিনেও জমা ৰোধ কৰে কিন্তু পৰীক্ষা বিকৃত কৰে, আৰু ফ্ল'ৰাইড গ্লুক'জলৈ। "
     "পৰীক্ষা: 'প্ৰথ্ৰম্বিন টাইম টিউবৰ ৰোধক ছ'ডিয়াম ছাইট্ৰেট।'"),
 12: ("A tourniquet is tied above the puncture to hold back venous return while the artery keeps "
      "filling the arm, so the vein swells and stands out for the needle. It must never stop arterial "
      "flow: if the radial pulse fades the band is too tight. Skin cleaning, pain relief and arterial "
      "control are separate steps. "
      "Check: 'A tourniquet makes the vein prominent by obstructing venous return.'",
      "ছুচ মৰাৰ ওপৰত টুৰ্নিকে বান্ধি শিৰাৰ ঘূৰি অহা ৰক্ত ৰোধ কৰা হয়, আনহাতে ধমনীয়ে বাহু ভৰাই থাকে, "
      "সেয়ে শিৰা ফুলি ওলাই আহে। ই কেতিয়াও ধমনীৰ ৰক্তপ্ৰবাহ বন্ধ কৰিব নালাগে: ৰেডিয়েল স্পন্দন কমি "
      "গ'লে বান্ধনী বেছি টান। ছাল পৰিষ্কাৰ, বিষ উপশম আৰু ধমনী নিয়ন্ত্ৰণ বেলেগ বেলেগ পদক্ষেপ। "
      "পৰীক্ষা: 'টুৰ্নিকে শিৰাৰ ঘূৰি অহা ৰক্ত ৰোধ কৰি শিৰা ওলোৱাই দিয়ে।'"),
 13: ("A fasting plasma glucose of 70 to 100 mg/dL is the normal range, while 126 mg/dL or more on "
      "two occasions means diabetes and 300 mg/dL sits far outside any normal range. A serum sodium "
      "of 40 mEq/L and a haemoglobin of 2 g/dL are values no living adult holds, so the first pair "
      "is the only correct match. "
      "Check: 'Fasting blood glucose of 70 to 100 mg/dL is normal.'",
      "খালী পেটৰ প্লাজমা গ্লুক'জ 70 ৰপৰা 100 মি.গ্ৰা./ডে.লি. স্বাভাৱিক পৰিসৰ, আনহাতে দুবাৰ "
      "126 মি.গ্ৰা./ডে.লি. বা বেছি হ'লে মধুমেহ আৰু 300 মি.গ্ৰা./ডে.লি. যিকোনো স্বাভাৱিক "
      "পৰিসৰৰ বহু বাহিৰত। ছিৰাম ছ'ডিয়াম 40 mEq/L আৰু হিম'গ্লবিন 2 গ্ৰা./ডে.লি. জীয়াই থকা "
      "প্ৰাপ্তবয়স্কৰ অসম্ভৱ মান, সেয়ে প্ৰথম যোৰটোৱেই শুদ্ধ। "
      "পৰীক্ষা: 'খালী পেটৰ ৰক্ত গ্লুক'জ 70 ৰপৰা 100 মি.গ্ৰা./ডে.লি. স্বাভাৱিক।'"),
 18: ("The Widal test looks in the patient's serum for antibodies against Salmonella typhi, the "
      "organism of typhoid fever. Malaria is shown by a blood smear or a rapid antigen card, dengue "
      "by NS1 antigen or IgM, and tuberculosis by sputum microscopy, culture or a molecular test, so "
      "none of those three fits. "
      "Check: 'The Widal test is used for typhoid.'",
      "ৱাইডাল পৰীক্ষাই ৰোগীৰ ছিৰামত ছালম'নেলা টাইফাইৰ প্ৰতিদেহ বিচাৰে, যি টাইফইড জ্বৰৰ জীৱাণু। "
      "মেলেৰিয়া ৰক্ত স্মিয়াৰ বা দ্ৰুত এণ্টিজেন কাৰ্ডেৰে, ডেংগু NS1 এণ্টিজেন বা IgM ৰে আৰু যক্ষ্মা "
      "কফৰ অণুবীক্ষণ, সংৱৰ্ধন বা আণৱিক পৰীক্ষাৰে ধৰা পৰে, সেয়ে বাকী তিনিটা নিমিলে। "
      "পৰীক্ষা: 'ৱাইডাল পৰীক্ষা টাইফইডলৈ ব্যৱহাৰ হয়।'"),
 21: ("Blood drawn into a plain tube clots, the clot then shrinks, and centrifugation throws the cells "
      "to the bottom, leaving serum on top; serum is therefore plasma without the clotting proteins. "
      "A tube with EDTA or heparin never clots and yields plasma, and water would dilute every value. "
      "Check: 'Serum comes from blood that has clotted and then been centrifuged.'",
      "সাধাৰণ টিউবত লোৱা ৰক্ত জমে, পিছত পিণ্ড সংকুচিত হয়, আৰু ছেণ্ট্ৰিফিউজত কোষ তললৈ যায়, ওপৰত "
      "ছিৰাম থাকে; সেয়ে ছিৰাম মানে জমা প্ৰ'টিন নথকা প্লাজমা। EDTA বা হেপাৰিন থকা টিউব নজমি প্লাজমা "
      "দিয়ে, আৰু পানীয়ে প্ৰতিটো মান পাতল কৰি দিব। "
      "পৰীক্ষা: 'জমি ছেণ্ট্ৰিফিউজ কৰা ৰক্তৰপৰা ছিৰাম পোৱা যায়।'"),
 23: ("An adult carries about 4000 to 11000 white cells per cubic millimetre. A count above the "
      "range is leukocytosis and points to infection, inflammation or leukaemia, while a count below "
      "it is leukopenia. The other options give counts that belong to no healthy adult. "
      "Check: 'The adult white cell count is 4000 to 11000 per cubic millimetre.'",
      "প্ৰাপ্তবয়স্কৰ প্ৰতি ঘন মিলিমিটাৰত প্ৰায় 4000 ৰপৰা 11000 শ্বেত কণিকা থাকে। পৰিসৰৰ ওপৰৰ "
      "সংখ্যা লিউক'চাইট'চিছ আৰু সংক্ৰমণ, প্ৰদাহ বা লিউকিমিয়ালৈ দেখুৱায়, তলৰ সংখ্যা "
      "লিউক'পিনিয়া। বাকী বাছনিবোৰত কোনো সুস্থ প্ৰাপ্তবয়স্কৰ নোহোৱা সংখ্যা। "
      "পৰীক্ষা: 'প্ৰাপ্তবয়স্কৰ শ্বেত কণিকা সংখ্যা 4000 ৰপৰা 11000 প্ৰতি ঘন মিলিমিটাৰ।'"),
 26: ("The World Health Organization handwash with soap and water runs for forty to sixty seconds, "
      "long enough to cover the palms, the backs, between the fingers, the thumbs, the fingertips and "
      "the wrists. Five or ten seconds only wets the hands, and five minutes belongs to a surgical "
      "scrub, not routine care. "
      "Check: 'Hands are washed with soap and water for 40 to 60 seconds.'",
      "বিশ্ব স্বাস্থ্য সংস্থাৰ চাবোন আৰু পানীৰে হাত ধোৱা চল্লিশৰপৰা ষাঠি ছেকেণ্ড চলে, যাৰ ভিতৰত হাতৰ "
      "তলু, পিঠি, আঙুলিৰ মাজ, বুঢ়া আঙুলি, আঙুলিৰ আগ আৰু কব্জি ঢাকে। পাঁচ বা দহ ছেকেণ্ডে কেৱল হাত "
      "তিয়ায়, আৰু পাঁচ মিনিট অস্ত্ৰোপচাৰৰ স্ক্ৰাবলৈ, সাধাৰণ যতনলৈ নহয়। "
      "পৰীক্ষা: 'চাবোন আৰু পানীৰে হাত 40 ৰপৰা 60 ছেকেণ্ড ধোৱা হয়।'"),
 39: ("Arterial blood is kept slightly alkaline and its normal pH is 7.35 to 7.45; a lower figure is "
      "acidaemia and a higher one alkalaemia. The other ranges offered sit far too low or too high, "
      "because they describe severe acidosis, venous blood or a value no healthy person holds. "
      "Check: 'The normal arterial pH is 7.35 to 7.45.'",
      "ধমনীৰ ৰক্ত অলপ ক্ষাৰীয় আৰু ইয়াৰ সাধাৰণ pH 7.35 ৰপৰা 7.45; ইয়াৰ তলৰ মান অম্লৰক্ততা আৰু "
      "ওপৰৰ মান ক্ষাৰৰক্ততা। বাকী পৰিসৰবোৰ বহুত তল বা বহুত ওপৰত, কাৰণ সেইবোৰ তীব্ৰ অম্লৰক্ততা, "
      "শিৰাৰ ৰক্ত বা সুস্থ মানুহৰ অবাস্তৱ মান। "
      "পৰীক্ষা: 'ধমনীৰ ৰক্তৰ সাধাৰণ pH 7.35 ৰপৰা 7.45।'"),
 46: ("An autoclave holds steam under pressure at 121 °C for about fifteen minutes, and the pressure "
      "lets the steam reach a temperature that kills spores as well as growing cells. Dry heat needs "
      "160 °C for two hours, ultraviolet light only treats surfaces, and boiling at 100 °C leaves "
      "some spores alive. "
      "Check: 'An autoclave uses steam under pressure at 121 °C.'",
      "অ'ট'ক্লেভে চাপৰ তলত 121 °C ত ভাপ প্ৰায় পোন্ধৰ মিনিট ৰাখে, আৰু চাপে ভাপক এনে উষ্ণতালৈ নিয়ে "
      "যি বীজাণু আৰু বাঢ়ি থকা কোষ দুয়োটাকে মাৰে। শুকান তাপে 160 °C ত দুঘণ্টা লাগে, অতি-বেঙুনীয়া "
      "ৰশ্মিয়ে কেৱল পৃষ্ঠ শোধন কৰে আৰু 100 °C ত উতলাই কিছুমান বীজাণু জীয়াই ৰাখে। "
      "পৰীক্ষা: 'অ'ট'ক্লেভে চাপৰ তলত 121 °C ৰ ভাপ ব্যৱহাৰ কৰে।'"),
}

REBUILD = {
 8: dict(
   q_en="The anticoagulant in the tube used for a prothrombin time test is",
   q_as="প্ৰথ্ৰম্বিন টাইম পৰীক্ষাৰ টিউবত ব্যৱহৃত ৰোধকটো কি",
   opts_en=["EDTA", "sodium citrate", "heparin", "sodium fluoride"],
   opts_as=["EDTA (ইডিটিএ)", "ছ'ডিয়াম ছাইট্ৰেট", "হেপাৰিন", "ছ'ডিয়াম ফ্ল'ৰাইড"],
   correct=1),
 39: dict(
   q_en="The normal pH of arterial blood is",
   q_as="ধমনীৰ ৰক্তৰ সাধাৰণ pH কি",
   opts_en=["7.00 to 7.10", "7.20 to 7.30", "7.35 to 7.45", "7.55 to 7.65"],
   opts_as=["7.00 ৰপৰা 7.10", "7.20 ৰপৰা 7.30", "7.35 ৰপৰা 7.45", "7.55 ৰপৰা 7.65"],
   correct=2),
 46: dict(
   q_en="An autoclave sterilises laboratory equipment with",
   q_as="অ'ট'ক্লেভে পৰীক্ষাগাৰৰ সঁজুলি কি ব্যৱহাৰ কৰি শোধন কৰে",
   opts_en=["dry heat at 100 °C", "ultraviolet light for ten minutes",
            "boiling water at 100 °C", "steam under pressure at 121 °C"],
   opts_as=["100 °C ৰ শুকান তাপ", "দহ মিনিট অতি-বেঙুনীয়া ৰশ্মি",
            "100 °C ৰ উতলা পানী", "চাপৰ তলত 121 °C ৰ ভাপ"],
   correct=3),
}

OPTIONS = {
 1: {0: "EDTA (ইডিটিএ)"},
 3: {3: "EDTA (ইডিটিএ)"},
 9: {3: "ESR (ইএছআৰ)"},
}


TEXT = {
 23: {('options', 0, 'as'): "50000 ৰপৰা 100000"},
 36: {('q', 'as'): "ৰোগীক 24 ঘণ্টাৰ প্ৰস্ৰাৱ সংগ্ৰহ কৰিব লাগে। নাৰ্ছে",
      ('options', 1, 'as'): "প্ৰথম নমুনা পেলাই সময় আৰম্ভ কৰি 24 ঘণ্টাৰ সকলো প্ৰস্ৰাৱ সংগ্ৰহ কৰা"},
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 50
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    for row, spec in REBUILD.items():
        old = qs[row]
        assert old['correct'] == spec['correct'], (row, old['correct'], spec['correct'])
        qs[row]['q'] = {'en': spec['q_en'], 'as': spec['q_as']}
        qs[row]['options'] = [{'en': e, 'as': a}
                              for e, a in zip(spec['opts_en'], spec['opts_as'])]
    for row, fixes in TEXT.items():
        for key, text in fixes.items():
            if key[0] == 'q':
                qs[row]['q'][key[1]] = text
            else:
                qs[row]['options'][key[1]][key[2]] = text
    for row, fixes in OPTIONS.items():
        for idx, text in fixes.items():
            qs[row]['options'][idx]['as'] = text
    inline, newline = render.save(P, qs)
    print(f'rows 50 | explanations {len(EXPL)} | rebuilt {sorted(REBUILD)} | '
          f'options {sorted(OPTIONS)} | inline={inline} newline={newline}')


if __name__ == '__main__':
    main()
