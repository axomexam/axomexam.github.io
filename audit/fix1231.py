#!/usr/bin/env python3
"""Batch 1231 part A, DHS/DME nursing-paramedical radiography-imaging: rows 0-16."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/radiography-imaging/'
     'question-001.json')

EXPL = {
 0: ("X-rays sit in the electromagnetic spectrum, like light and radio waves but with a much shorter "
     "wavelength and far more energy, so they pass through tissue and darken film. Sound waves, radio "
     "waves alone and water waves do not carry that energy. "
     "Check: 'X-rays are electromagnetic radiation.'",
     "এক্স-ৰে' বিদ্যুৎ চুম্বকীয় বৰ্ণালীত থাকে, পোহৰ আৰু ৰে'ডিঅ' তৰংগৰ দৰে, কিন্তু বহু চুটি "
     "তৰংগদৈৰ্ঘ্য আৰু বহু বেছি শক্তিৰ সৈতে, সেয়ে ই কলাৰ মাজেৰে যাই ফিল্ম ক'লা কৰে। শব্দ "
     "তৰংগ, কেৱল ৰে'ডিঅ' তৰংগ আৰু পানীৰ তৰংগত সেই শক্তি নাই। "
     "পৰীক্ষা: 'এক্স-ৰে' বিদ্যুৎ চুম্বকীয় বিকিৰণ।'"),
 1: ("A lead shield is laid over the gonads because lead absorbs X-rays almost completely, so the dose "
     "to the germ cells is cut to nearly nothing. A plastic apron, a cotton towel and a rubber sheet let "
     "the beam pass and protect nothing. "
     "Check: 'A lead shield protects the gonads.'",
     "জনন অংগৰ ওপৰত ছীসাৰ ঢাল ৰখা হয়, কাৰণ ছীসাই এক্স-ৰে' প্ৰায় সম্পূৰ্ণ শোষণ কৰে, সেয়ে "
     "জনন কোষলৈ যোৱা মাত্ৰা প্ৰায় শূন্য হয়। প্লাষ্টিক এপ্ৰন, কপাহী তাওৱেল আৰু ৰবৰৰ চাদৰে "
     "ৰশ্মি যাবলৈ দিয়ে আৰু একো ৰক্ষা নকৰে। "
     "পৰীক্ষা: 'ছীসাৰ ঢালে জনন অংগ ৰক্ষা কৰে।'"),
 2: ("Dense tissue such as bone absorbs the beam, so fewer X-rays reach the film and that area stays "
     "white, while air lets them through and looks black. Empty space, air and soft fat therefore look "
     "dark or grey rather than white. "
     "Check: 'A radiograph is white where the tissue is dense, such as bone.'",
     "হাড়ৰ দৰে ঘন কলাই ৰশ্মি শোষণ কৰে, সেয়ে ফিল্মলৈ কম এক্স-ৰে' পৌঁছে আৰু সেই অংশ বগা "
     "থাকে, আনহাতে বতাহে ৰশ্মি যাবলৈ দিয়ে আৰু ক'লা দেখায়। সেয়ে খালী ঠাই, বতাহ আৰু নৰম "
     "চৰ্বি বগা নহয়, ক'লা বা ধোঁৱা দেখায়। "
     "পৰীক্ষা: 'হাড়ৰ দৰে ঘন কলাত ৰেডিঅ'গ্ৰাফ বগা দেখায়।'"),
 3: ("Staff dose falls with distance from the source, with lead shielding and with the shortest time "
     "spent in the beam, which is the ALARA principle put into practice. More clothing, working faster "
     "only and brighter lights do not stop radiation. "
     "Check: 'Distance, shielding and time reduce staff dose.'",
     "উৎসৰপৰা দূৰত্ব, ছীসাৰ ঢাল আৰু ৰশ্মিত কম সময় থকাৰে কৰ্মীৰ মাত্ৰা কমে, যি ALARA নীতিৰ "
     "প্ৰয়োগ। বেছি কাপোৰ, কেৱল সোনকালে কাম কৰা আৰু বেছি পোহৰে বিকিৰণ ৰোধ নকৰে। "
     "পৰীক্ষা: 'দূৰত্ব, ঢাল আৰু সময়ে কৰ্মীৰ মাত্ৰা কমায়।'"),
 4: ("Ultrasound uses high frequency sound, which carries no ionising radiation, so it can be repeated "
     "in pregnancy without the fetal risk that X-rays carry. It is not the cheapest test everywhere, it "
     "does not show bone best and it still needs coupling gel. "
     "Check: 'Ultrasound is preferred in pregnancy because it uses sound waves and no ionising "
     "radiation.'",
     "আল্ট্ৰাছাউণ্ডে উচ্চ কম্পনাংকৰ শব্দ ব্যৱহাৰ কৰে, য'ত আয়নীকৰণ বিকিৰণ নাই, সেয়ে এক্স-ৰে'ৰ "
     "ভ্ৰুণৰ বিপদ নোহোৱাকৈ গৰ্ভাৱস্থাত ইয়াক পুনৰ কৰিব পাৰি। ই সৰ্বত্ৰ আটাইতকৈ সস্তা নহয়, "
     "হাড় আটাইতকৈ ভালকৈ নেদেখুৱায় আৰু কাপলিং জেলৰ প্ৰয়োজন হয়। "
     "পৰীক্ষা: 'শব্দ তৰংগ ব্যৱহাৰ কৰি আয়নীকৰণ বিকিৰণ নথকা বাবে গৰ্ভাৱস্থাত আল্ট্ৰাছাউণ্ড "
     "পছন্দ কৰা হয়।'"),
 5: ("Barium sulphate is swallowed as a thick suspension that coats the gut and is opaque to X-rays, so "
     "the outline of the oesophagus, stomach and bowel is seen. The lung, the brain and the kidney are "
     "studied with other tests. "
     "Check: 'A barium meal outlines the gastrointestinal tract.'",
     "বেৰিয়াম ছালফেট ডাঠ ছাছপেন্সন ৰূপে গিলা হয়, যি অন্ত্ৰৰ গাত লাগি এক্স-ৰে'লৈ অস্বচ্ছ হয়, "
     "সেয়ে খাদ্যনলী, পেট আৰু অন্ত্ৰৰ ৰেখা দেখা যায়। ফুসফুস, মগজু আৰু বৃক্ক আন পৰীক্ষাৰে "
     "চোৱা হয়। "
     "পৰীক্ষা: 'বেৰিয়াম মিলে পাচন তন্ত্ৰৰ ৰেখা দেখুৱায়।'"),
 6: ("Iodinated contrast can trigger an allergic reaction, from a rash and sneezing to anaphylaxis, so a "
     "previous reaction is asked about and resuscitation equipment stands ready. Tooth decay, hair loss "
     "and weight gain are not its risks. "
     "Check: 'The main risk of iodinated contrast is an allergic reaction.'",
     "আয়'ডিনযুক্ত কণ্ট্ৰাষ্টে এলাৰ্জী প্ৰতিক্ৰিয়া কৰিব পাৰে, ছালৰ দাগ আৰু হাঁচিৰপৰা "
     "এনাফাইলেক্সিছলৈ, সেয়ে আগৰ প্ৰতিক্ৰিয়াৰ কথা সোধা হয় আৰু পুনৰুজ্জীৱন সঁজুলি সাজু ৰখা হয়। "
     "দাঁত নষ্ট, চুলি সৰা আৰু ওজন বঢ়া ইয়াৰ বিপদ নহয়। "
     "পৰীক্ষা: 'আয়'ডিনযুক্ত কণ্ট্ৰাষ্টৰ মূল বিপদ এলাৰ্জী প্ৰতিক্ৰিয়া।'"),
 7: ("An MRI uses a strong magnetic field and radio waves, and builds the image from the signal of "
     "hydrogen nuclei in the tissue, with no ionising radiation. A CT scan, a plain X-ray and "
     "fluoroscopy all use X-rays instead. "
     "Check: 'MRI uses a magnetic field and radio waves.'",
     "MRI য়ে প্ৰবল চুম্বক ক্ষেত্ৰ আৰু ৰে'ডিঅ' তৰংগ ব্যৱহাৰ কৰি কলাৰ হাইড্ৰ'জেন কেন্দ্ৰৰ "
     "সংকেতৰপৰা ছবি গঢ়ে, আয়নীকৰণ বিকিৰণ নোহোৱাকৈ। CT স্কেন, সাধাৰণ এক্স-ৰে' আৰু "
     "ফ্ল'ৰ'স্কপিয়ে এক্স-ৰে' ব্যৱহাৰ কৰে। "
     "পৰীক্ষা: 'MRI য়ে চুম্বক ক্ষেত্ৰ আৰু ৰে'ডিঅ' তৰংগ ব্যৱহাৰ কৰে।'"),
 8: ("The magnet of an MRI can pull on a metallic implant, heat it or displace it, so the radiographer "
     "must know about it before the scan. The other examinations in the list use no magnet, so the "
     "implant is not a danger for them. "
     "Check: 'A patient with a metallic implant must inform the radiographer before an MRI.'",
     "MRI ৰ চুম্বকে ধাতব ইম্প্লাণ্ট টানি নিব, উমাই দিব বা স্থানচ্যুত কৰিব পাৰে, সেয়ে স্কেনৰ "
     "আগতে ৰেডিঅ'গ্ৰাফাৰক জনাব লাগে। সাধাৰণ এক্স-ৰে', আল্ট্ৰাছাউণ্ড আৰু ৰক্ত পৰীক্ষাত এনে "
     "প্ৰভাৱ নপৰে। "
     "পৰীক্ষা: 'ধাতব ইম্প্লাণ্ট থকা ৰোগীয়ে MRI ৰ আগতে ৰেডিঅ'গ্ৰাফাৰক জনাব লাগে।'"),
 9: ("ALARA stands for as low as reasonably achievable, so every exposure is kept to the smallest dose "
     "that still gives the information needed. A fixed dose, a dose above the legal limit and the "
     "highest allowed dose all break the principle. "
     "Check: 'ALARA means as low as reasonably achievable.'",
     "ALARA মানে যিমান সম্ভৱ কম, সেয়ে প্ৰতিটো এক্সপ'জাৰ প্ৰয়োজনীয় তথ্য দিয়া আটাইতকৈ কম "
     "মাত্ৰালৈ ৰখা হয়। নিৰ্দিষ্ট মাত্ৰা, আইনী সীমাৰ ওপৰৰ মাত্ৰা আৰু সৰ্বোচ্চ অনুমোদিত মাত্ৰাই "
     "এই নীতি ভাঙে। "
     "পৰীক্ষা: 'ALARA মানে যিমান সম্ভৱ কম।'"),
 10: ("A CT scanner takes many X-ray projections around the patient and a computer combines them into "
      "cross sectional images. It is not a blood test, a single photograph or a sound based scan. "
      "Check: 'A CT scan combines multiple X-ray images into cross sections.'",
      "CT স্কেনাৰে ৰোগীৰ চাৰিওফালে বহুতো এক্স-ৰে' প্ৰক্ষেপণ লয় আৰু কম্পিউটাৰে সেইবোৰ "
      "জোৰা লগাই ক্ৰছ-ছেক্ছনেল ছবি বনায়। ই ৰক্ত পৰীক্ষা, এটা ফটো বা শব্দভিত্তিক স্কেন নহয়। "
      "পৰীক্ষা: 'CT স্কেনে বহুতো এক্স-ৰে' ছবি জোৰা লগাই ক্ৰছ-ছেক্ছন বনায়।'"),
 11: ("Gas and food in the bowel scatter the sound beam, so the patient fasts before an abdominal scan, "
      "and a full bladder is needed when the pelvis is included, as the department advises. Milk only, "
      "vigorous exercise and a heavy meal all spoil the view. "
      "Check: 'The patient fasts and holds urine as advised before an abdominal ultrasound.'",
      "অন্ত্ৰৰ গেছ আৰু খাদ্যই শব্দ ৰশ্মি বিয়পাই দিয়ে, সেয়ে পেটৰ স্কেনৰ আগতে ৰোগীয়ে "
      "উপবাস কৰে, আৰু শ্ৰোণী অন্তৰ্ভুক্ত হ'লে বিভাগে কোৱাৰ দৰে ভৰা মূত্ৰাশয় লাগে। কেৱল "
      "গাখীৰ, জোৰকৈ ব্যায়াম আৰু গধুৰ আহাৰে দৃশ্য নষ্ট কৰে। "
      "পৰীক্ষা: 'পেটৰ আল্ট্ৰাছাউণ্ডৰ আগতে কোৱাৰ দৰে উপবাস আৰু প্ৰস্ৰাৱ ধৰি ৰখা হয়।'"),
 12: ("The lead apron absorbs the scattered radiation that bounces off the patient and the equipment, so "
      "it protects the wearer. It does nothing for infection, for light on the film or for heat in the "
      "machine. "
      "Check: 'The lead apron protects the wearer from scattered radiation.'",
      "ছীসাৰ এপ্ৰনে ৰোগী আৰু যন্ত্ৰৰপৰা ঘূৰি অহা বিক্ষিপ্ত বিকিৰণ শোষণ কৰে, সেয়ে ই পিন্ধোতাক "
      "ৰক্ষা কৰে। সংক্ৰমণ, ফিল্মত পোহৰ বা যন্ত্ৰৰ তাপত ই একো নকৰে। "
      "পৰীক্ষা: 'ছীসাৰ এপ্ৰনে পিন্ধোতাক বিক্ষিপ্ত বিকিৰণৰপৰা ৰক্ষা কৰে।'"),
 13: ("The patient is identified by asking the name and checking a second identifier, such as the "
      "hospital number or date of birth, against the request. The bed number, a guess from the form and "
      "a message through a ward boy all risk imaging the wrong person. "
      "Check: 'Identify the patient by name and a second identifier.'",
      "ৰোগীক নাম সোধি আৰু দ্বিতীয় পৰিচয়, যেনে চিকিৎসালয়ৰ নম্বৰ বা জন্ম তাৰিখ, অনুৰোধৰ "
      "লগত মিলাই চিনাক্ত কৰা হয়। শয্যাৰ নম্বৰ, ফৰ্মৰপৰা অনুমান আৰু ৱাৰ্ড বয়ৰ জৰিয়তে বাৰ্তাই "
      "ভুল ৰোগীৰ ছবি তোলাৰ বিপদ আনে। "
      "পৰীক্ষা: 'নাম আৰু দ্বিতীয় পৰিচয়েৰে ৰোগী চিনাক্ত কৰা।'"),
 14: ("A radiolucent structure lets X-rays pass, so more of the beam reaches the detector and the area "
      "looks dark, as air in the lung does. A structure that absorbs the beam looks white and is "
      "radio-opaque, and radiolucent tissue can certainly be imaged. "
      "Check: 'Radiolucent means the structure lets X-rays through and looks dark.'",
      "ৰেডিঅ'লুচেণ্ট গঠনে এক্স-ৰে' যাবলৈ দিয়ে, সেয়ে বেছি ৰশ্মি ডিটেক্টৰলৈ পৌঁছে আৰু "
      "অংশটো ক'লা দেখায়, যেনে ফুসফুসত বতাহ। ৰশ্মি শোষণ কৰা গঠন বগা দেখায় আৰু "
      "ৰেডিঅ'-অপেক, আৰু ৰেডিঅ'লুচেণ্ট কলাৰ ছবি নিশ্চয় তোলা যায়। "
      "পৰীক্ষা: 'ৰেডিঅ'লুচেণ্ট মানে এক্স-ৰে' যাবলৈ দি ক'লা দেখোৱা।'"),
 15: ("The fetus divides rapidly and is far more sensitive to radiation than an adult, so pregnancy is "
      "asked about before any exposure and the study is deferred or shielded. The film is not blurred by "
      "pregnancy, the machine does not break and contrast is not the issue. "
      "Check: 'Pregnancy is asked about because the fetus is more sensitive to radiation.'",
      "ভ্ৰুণে দ্ৰুত বিভাজন হয় আৰু প্ৰাপ্তবয়স্কতকৈ বিকিৰণলৈ বহু বেছি সংবেদনশীল, সেয়ে যিকোনো "
      "এক্সপ'জাৰৰ আগতে গৰ্ভাৱস্থাৰ কথা সোধা হয় আৰু পৰীক্ষা পিছুৱাই বা ঢাল দিয়া হয়। "
      "গৰ্ভাৱস্থাই ফিল্ম ধোঁৱা নকৰে, যন্ত্ৰ নভাঙে আৰু কণ্ট্ৰাষ্ট ইয়াৰ কথা নহয়। "
      "পৰীক্ষা: 'ভ্ৰুণ বিকিৰণলৈ বেছি সংবেদনশীল বাবে গৰ্ভাৱস্থা সোধা হয়।'"),
 16: ("Barium sulphate is opaque to X-rays and is used to outline the gut, which makes it a radio-opaque "
      "contrast agent. Normal saline, distilled water and glucose solution all let the beam through and "
      "cast no shadow. "
      "Check: 'Barium sulphate is a radio-opaque contrast agent.'",
      "বেৰিয়াম ছালফেট এক্স-ৰে'লৈ অস্বচ্ছ আৰু অন্ত্ৰৰ ৰেখা দেখুৱাবলৈ ব্যৱহাৰ হয়, সেয়ে ই "
      "ৰেডিঅ'-অপেক কণ্ট্ৰাষ্ট। সাধাৰণ ছেলাইন, ডিষ্টিল্ড পানী আৰু গ্লুক'জ দ্ৰৱে ৰশ্মি যাবলৈ "
      "দিয়ে আৰু ছাঁ নেপেলায়। "
      "পৰীক্ষা: 'বেৰিয়াম ছালফেট ৰেডিঅ'-অপেক কণ্ট্ৰাষ্ট।'"),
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
