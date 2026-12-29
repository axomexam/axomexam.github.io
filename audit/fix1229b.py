#!/usr/bin/env python3
"""Batch 1229 part B, DHS/DME nursing-paramedical pharmacology: explanations for rows 16-31 and the BCG
gloss that was missing on row 22."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/pharmacology/'
     'question-001.json')

EXPL = {
 16: ("Salbutamol stimulates beta-2 receptors in the airway, so the muscle relaxes, the bronchus widens "
      "and the wheeze eases within minutes. It does not kill bacteria, lower blood sugar or increase "
      "urine. "
      "Check: 'Salbutamol relieves bronchospasm.'",
      "ছালবিউটামলে শ্বাসপথৰ বিটা-2 ৰিচেপ্টৰ উদ্দীপিত কৰে, সেয়ে পেশী শিথিল হয়, শ্বাসনলী "
      "প্ৰশস্ত হয় আৰু মিনিটৰ ভিতৰত হুইজ কমে। ই জীৱাণু নমাৰে, ৰক্ত শৰ্কৰা নকমায় বা প্ৰস্ৰাৱ "
      "নবঢ়ায়। "
      "পৰীক্ষা: 'ছালবিউটামলে ব্ৰংক'স্পাজম উপশম কৰে।'"),
 17: ("SOS means si opus sit, to be given when the need arises in an emergency, and it is written for a "
      "painkiller or an antiemetic rather than on a fixed round. Before food, after food and every hour "
      "are written as other instructions. "
      "Check: 'SOS means when required in an emergency.'",
      "SOS মানে si opus sit, অৰ্থাৎ জৰুৰী প্ৰয়োজনত দিব লাগে, আৰু ই ব্যথানাশক বা বমিৰ ঔষধৰ "
      "বাবে লিখা হয়, নিৰ্দিষ্ট সময়সূচীত নহয়। খাদ্যৰ আগত, খাদ্যৰ পিছত আৰু প্ৰতি ঘণ্টাই বেলেগ "
      "নিৰ্দেশনা। "
      "পৰীক্ষা: 'SOS মানে জৰুৰী প্ৰয়োজনত।'"),
 18: ("A wrong dose is reported at once and the patient is observed for the effect, so treatment can "
      "start early and the incident is recorded. Doubling a dose, waiting for the next shift or hiding "
      "the entry all add harm and lose the chance to help. "
      "Check: 'Observe the patient and report at once.'",
      "ভুল ড'জ লগে লগে জনাই ৰোগীক প্ৰভাৱলৈ চোৱা হয়, যাতে সোনকালে চিকিৎসা আৰম্ভ হয় আৰু ঘটনা "
      "লিপিবদ্ধ হয়। দুগুণ ড'জ দিয়া, পিছৰ শ্বিফ্টলৈ ৰ'লা বা লিখনী লুকুওৱাই ক্ষতি বঢ়ায় আৰু "
      "সহায়ৰ সুযোগ হেৰুৱায়। "
      "পৰীক্ষা: 'ৰোগীক চোৱা আৰু লগে লগে জনোৱা।'"),
 19: ("Iron is absorbed best in the acid, empty stomach, and vitamin C converts it to the ferrous form "
      "that crosses the gut wall, so it is taken an hour before food with citrus juice. Tea, milk and "
      "antacids bind iron and cut absorption. "
      "Check: 'Oral iron is best absorbed on an empty stomach with vitamin C.'",
      "আয়ৰন অম্লীয় খালী পেটত আটাইতকৈ ভাল শোষিত হয়, আৰু ভিটামিন C য়ে ইয়াক অন্ত্ৰৰ বেৰ পাৰ "
      "হোৱা ফেৰাছ ৰূপলৈ সলায়, সেয়ে খাদ্যৰ এঘণ্টা আগতে টেঙা ৰসৰ সৈতে লোৱা হয়। চাহ, গাখীৰ "
      "আৰু এণ্টাছিডে আয়ৰন বান্ধি শোষণ কমায়। "
      "পৰীক্ষা: 'মৌখিক আয়ৰন খালী পেটত ভিটামিন C ৰ সৈতে ভাল শোষিত হয়।'"),
 20: ("Isoniazid is one of the first line drugs for tuberculosis, given together with rifampicin, "
      "pyrazinamide and ethambutol for the first two months of treatment, because it kills the actively "
      "dividing bacilli. Paracetamol, furosemide and salbutamol have no action against mycobacteria. "
      "Check: 'Isoniazid is first line treatment for tuberculosis.'",
      "আইছ'নিয়াজিড যক্ষ্মাৰ প্ৰথম শাৰীৰ ঔষধ, ৰিফাম্পিচিন, পাইৰাজিনামাইড আৰু ইথাম্বিউটলৰ লগত। "
      "পেৰাচিটামল, ফুৰ'ছেমাইড আৰু ছালবিউটামলে মাইক'বেক্টেৰিয়াৰ বিৰুদ্ধে একো নকৰে। "
      "পৰীক্ষা: 'আইছ'নিয়াজিড যক্ষ্মাৰ প্ৰথম শাৰীৰ চিকিৎসা।'"),
 21: ("Gentamicin and the other aminoglycosides are cleared by the kidney and can damage its tubules, "
      "and they also damage the hearing and balance nerve. Teeth, hair and skin are not their target. "
      "Check: 'Aminoglycosides can damage the kidney and hearing.'",
      "জেণ্টামাইচিন আৰু আন এমিন'গ্লাইক'ছাইড বৃক্কই নিষ্কাশন কৰে আৰু বৃক্কৰ টিউবিউলৰ ক্ষতি "
      "কৰিব পাৰে, লগতে শ্ৰৱণ আৰু ভাৰসাম্যৰ স্নায়ুৰো ক্ষতি কৰে। দাঁত, চুলি আৰু ছাল ইয়াৰ লক্ষ্য "
      "নহয়। "
      "পৰীক্ষা: 'এমিন'গ্লাইক'ছাইডে বৃক্ক আৰু শ্ৰৱণৰ ক্ষতি কৰিব পাৰে।'"),
 22: ("BCG is made from a weakened live strain of the tuberculosis bacillus, so it is a live attenuated "
      "vaccine. Inactivated polio, tetanus toxoid and hepatitis B are killed or subunit vaccines. "
      "Check: 'BCG is a live attenuated vaccine.'",
      "বি.চি.জি. যক্ষ্মাৰ বেক্টেৰিয়াৰ দুৰ্বল জীৱিত ষ্ট্ৰেইনৰপৰা বনোৱা হয়, সেয়ে ই জীৱিত "
      "দুৰ্বল টীকা। নিষ্ক্ৰিয় প'লিঅ', টেটানাছ টক্সয়ড আৰু হেপাটাইটিছ বি মৃত বা ছাব-ইউনিট টীকা। "
      "পৰীক্ষা: 'বি.চি.জি. জীৱিত দুৰ্বল টীকা।'"),
 23: ("The upper outer quadrant of the buttock holds the gluteus muscle away from the sciatic nerve and "
      "the major vessels, so it is the safe site for a deep intramuscular injection. The front thigh, "
      "the inner wrist and the sole are not used for this. "
      "Check: 'The upper outer quadrant of the buttock is the site for an intramuscular injection.'",
      "নিতম্বৰ ওপৰৰ বাহিৰৰ চতুৰ্থাংশত গ্লুটিয়াছ পেশী আছে, sciatic স্নায়ু আৰু ডাঙৰ ৰক্তনলীৰপৰা "
      "আঁতৰত, সেয়ে গভীৰ পেশী ইঞ্জেকচনৰ বাবে এই ঠাই সুৰক্ষিত। আগফালৰ উৰু, কব্জিৰ ভিতৰ আৰু "
      "তলুৱা ইয়াৰ বাবে ব্যৱহাৰ নহয়। "
      "পৰীক্ষা: 'পেশী ইঞ্জেকচনৰ ঠাই নিতম্বৰ ওপৰৰ বাহিৰৰ চতুৰ্থাংশ।'"),
 24: ("Metformin lowers glucose by making muscle and liver more sensitive to insulin and by reducing the "
      "glucose the liver releases. Furosemide, ranitidine and salbutamol do not act on glucose at all. "
      "Check: 'Metformin lowers blood glucose by improving insulin sensitivity.'",
      "মেটফৰ্মিনে পেশী আৰু যকৃতক ইনচুলিনলৈ বেছি সংবেদনশীল কৰি আৰু যকৃতৰপৰা ওলোৱা গ্লুক'জ কমাই "
      "ৰক্ত শৰ্কৰা কমায়। ফুৰ'ছেমাইড, ৰেনিটিডিন আৰু ছালবিউটামলে গ্লুক'জত একো নকৰে। "
      "পৰীক্ষা: 'মেটফৰ্মিনে ইনচুলিন সংবেদনশীলতা বঢ়াই ৰক্ত শৰ্কৰা কমায়।'"),
 25: ("Ondansetron blocks serotonin receptors in the gut and in the vomiting centre of the brain, so "
      "nausea and vomiting stop. Heparin, furosemide and insulin act on clotting, urine output and "
      "glucose instead. "
      "Check: 'Ondansetron is an antiemetic.'",
      "অণ্ডানছেট্ৰ'নে অন্ত্ৰ আৰু মগজুৰ বমি কেন্দ্ৰত ছেৰ'ট'নিন ৰিচেপ্টৰ অৱৰোধ কৰে, সেয়ে বমিৰ "
      "ভাব আৰু বমি বন্ধ হয়। হেপাৰিন, ফুৰ'ছেমাইড আৰু ইনচুলিনে ৰক্ত জমা, প্ৰস্ৰাৱ আৰু গ্লুক'জত "
      "কাম কৰে। "
      "পৰীক্ষা: 'অণ্ডানছেট্ৰ'ন এণ্টিএমেটিক।'"),
 27: ("Salbutamol is inhaled as a fine mist that reaches the bronchial muscle directly, so it acts "
      "within minutes and with few effects on the rest of the body. Metformin, warfarin and ondansetron "
      "are given by mouth or injection. "
      "Check: 'Salbutamol is a bronchodilator given by inhalation.'",
      "ছালবিউটামল সূক্ষ্ম কণিকা ৰূপে উশাহত লোৱা হয় যি পোনে ব্ৰংকিয়েল পেশীত পৌঁছে, সেয়ে ই "
      "মিনিটৰ ভিতৰত কাম কৰে আৰু শৰীৰৰ বাকী অংশত কম প্ৰভাৱ পেলায়। মেটফৰ্মিন, ৱাৰফেৰিন আৰু "
      "অণ্ডানছেট্ৰ'ন মৌখিক বা ইঞ্জেকচনেৰে দিয়া হয়। "
      "পৰীক্ষা: 'ছালবিউটামল উশাহেৰে লোৱা ব্ৰংক'ডাইলেটৰ।'"),
 28: ("In a suspension the drug is not dissolved but held in the liquid, so it settles on standing and "
      "must be shaken to spread it evenly through the dose. Colour, sterility and evaporation are not "
      "the reason for shaking. "
      "Check: 'A suspension is shaken because the drug settles and the dose would be uneven.'",
      "ছাছপেন্সনত ঔষধ গলি নাযায়, তৰলত ওপঙি থাকে, সেয়ে ৰখাই থ'লে তলত জমা হয় আৰু ড'জটোত "
      "সমানভাৱে বিলাবলৈ জোকাৰিব লাগে। ৰং, জীৱাণুমুক্ততা আৰু বাষ্পীভৱন জোকাৰাৰ কাৰণ নহয়। "
      "পৰীক্ষা: 'ঔষধ তলত জমা হয় আৰু ড'জ অসমান হ'ব বাবে ছাছপেন্সন জোকাৰিব লাগে।'"),
 29: ("A placebo is an inactive substance given for its psychological effect, and trials use it to "
      "compare against the real drug. A vaccine, a vitamin injection and a strong antibiotic all contain "
      "active substances, so none of them is a placebo. "
      "Check: 'A placebo is an inactive substance given for its psychological effect.'",
      "প্লাছিব' হ'ল নিষ্ক্ৰিয় পদাৰ্থ যি মনস্তাত্ত্বিক প্ৰভাৱৰ বাবে দিয়া হয়, আৰু পৰীক্ষাত "
      "প্ৰকৃত ঔষধৰ লগত তুলনা কৰিবলৈ ব্যৱহাৰ হয়। টীকা, ভিটামিন ইঞ্জেকচন আৰু শক্তিশালী "
      "এণ্টিবায়'টিকত সক্ৰিয় পদাৰ্থ থাকে, সেয়ে এটাও প্লাছিব' নহয়। "
      "পৰীক্ষা: 'প্লাছিব' মনস্তাত্ত্বিক প্ৰভাৱৰ বাবে দিয়া নিষ্ক্ৰিয় পদাৰ্থ।'"),
 30: ("Ringing in the ears and reduced hearing on gentamicin are signs of ototoxicity, so the drug is "
      "stopped and reported at once to prevent permanent deafness. Continuing, raising the dose or "
      "reassurance would let the damage go on. "
      "Check: 'Stop the drug and report at once because it is ototoxic.'",
      "জেণ্টামাইচিনত কাণত ৰিঙনি আৰু শ্ৰৱণ কমা অ'ট'টক্সিচিটীৰ চিন, সেয়ে ঔষধ বন্ধ কৰি লগে লগে "
      "জনোৱা হয় যাতে স্থায়ী বধিৰতা ৰোধ হয়। চলাই ৰখা, ড'জ বঢ়োৱা বা সান্ত্বনা দিয়াই ক্ষতি "
      "আগবঢ়াই যায়। "
      "পৰীক্ষা: 'ঔষধ বন্ধ কৰি লগে লগে জনোৱা, কাৰণ ই অ'ট'টক্সিক।'"),
 31: ("Furosemide loses potassium in the urine, so muscle weakness with a potassium of 2.9 means "
      "hypokalaemia, which is reported and replaced as ordered. More furosemide, a high salt diet or "
      "withholding fluids would not correct the potassium. "
      "Check: 'Report the value and prepare potassium replacement as ordered.'",
      "ফুৰ'ছেমাইডে প্ৰস্ৰাৱেৰে পটাছিয়াম হেৰুৱায়, সেয়ে পটাছিয়াম 2.9 ৰ সৈতে পেশী দুৰ্বলতা "
      "মানে হাইপ'কালেমিয়া, যি জনাই নিৰ্দেশ অনুসাৰে পূৰণ কৰা হয়। বেছি ফুৰ'ছেমাইড, বেছি লুণ "
      "বা তৰল বন্ধ ৰখাই পটাছিয়াম শুধৰণি নকৰে। "
      "পৰীক্ষা: 'মানটো জনাই নিৰ্দেশ অনুসাৰে পটাছিয়াম পূৰণৰ ব্যৱস্থা কৰা।'"),

 26: ("A loading dose is a larger first dose that fills the distribution space of the body, so the "
      "blood level reaches the therapeutic range within hours instead of days. It does not remove the "
      "need for later maintenance doses and it does not make monitoring unnecessary. "
      "Check: 'A loading dose reaches the therapeutic level quickly.'",
      "ল'ডিং ড'জ হ'ল প্ৰথমে দিয়া ডাঙৰ ড'জ যি শৰীৰৰ বিতৰণ স্থান ভৰায়, সেয়ে ৰক্তত ঔষধৰ "
      "পৰিমাণ দিনৰ সলনি ঘণ্টাৰ ভিতৰত চিকিৎসাৰ পৰিসৰত পৌঁছে। ই পিছৰ ৰক্ষণাবেক্ষণ ড'জৰ প্ৰয়োজন "
      "নাইকিয়া নকৰে আৰু পৰ্যবেক্ষণ অনাৱশ্যকও নকৰে। "
      "পৰীক্ষা: 'ল'ডিং ড'জে চিকিৎসাৰ পৰিমাণ সোনকালে পৌঁচায়।'"),
}

OPTIONS = {22: {1: "BCG (বি.চি.জি.)"}}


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
