#!/usr/bin/env python3
"""Build the 210-question Assam History bank for Assam Police Combo.

The factual core is the hand-authored Assam-history source bank already used by
the DHS/DME book.  Forty-seven additional questions cover the peasant uprisings,
the freedom movement and the Koch/Kachari kingdoms, which the older source bank
does not cover in enough depth.  Every item carries a Wikipedia source URL used
for the answer check.
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "assam-history-src")
OUT = os.path.join(
    ROOT, "data", "exams", "assam-police-combo",
    "assam-history-geography-polity-economy", "assam-history",
)
WIKI = "https://en.wikipedia.org/wiki/"

SOURCE_SELECTION = {
    "ancient-part1.json": [0, 1, 3, 6, 7, 11, 12, 14, 15, 16, 17, 18, 19, 21, 22, 23, 25, 27, 28, 29, 31, 32, 35, 39, 40, 41, 43],
    "ancient-part3.json": [0, 6, 8, 9, 10, 12, 13, 20, 21, 22, 23, 24, 26, 35, 36],
    "ancient-part4.json": [0, 1, 2, 4, 5, 18, 19, 20],
    "medieval-part1.json": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 15, 16, 17, 18, 19, 20, 21,
                            30, 31, 32, 33, 35, 38, 39, 40, 46, 55],
    "medieval-part3.json": [1, 2, 3, 4, 6, 8, 9, 13, 19, 20, 21, 24, 25, 28, 29, 45, 46, 47,
                            55, 57, 58, 59, 60, 84],
    "modern-part1.json": [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 16, 17, 18, 19, 20, 21, 23, 24, 25,
                          31, 33, 34, 37, 38, 40, 43, 46, 47, 48, 50, 51, 59],
    "modern-part3.json": [0, 1, 2, 3, 4, 5, 6, 9, 47, 48, 49, 50],
    "modern-part4.json": [5, 6, 7, 8, 10, 8, 9, 10],
}

# The same row index cannot be used twice from modern-part4; the list above is
# corrected below when the bank is assembled.
SOURCE_SELECTION["modern-part4.json"] = [5, 6, 7, 8, 10]


def source_page(stem, category):
    s = stem.lower()
    rules = [
        ("xuanzang", "Bhaskaravarman"), ("hiuen tsang", "Bhaskaravarman"),
        ("bhaskarvarman", "Bhaskaravarman"), ("nidhanpur", "Nidhanpur_copperplate_inscription"),
        ("dubi", "Bhaskaravarman"), ("sukapha", "Sukapha"), ("charaideo", "Charaideo"),
        ("suhungmung", "Suhungmung"), ("rudra", "Rudra_Singha"),
        ("gadadhar", "Gadadhar_Singha"), ("siva singha", "Siva_Singha"),
        ("purandar", "Purandar_Singha"), ("saraighat", "Battle_of_Saraighat"),
        ("lachit", "Lachit_Borphukan"), ("moamoria", "Moamoria_rebellions"),
        ("buranji", "Buranji"), ("yandabo", "Treaty_of_Yandabo"),
        ("burmese", "First_Anglo-Burmese_War"), ("koch", "Koch_dynasty"),
        ("chilarai", "Chilarai"), ("nara narayan", "Nara_Narayan"),
        ("kachari", "Dimasa_Kingdom"), ("dimasa", "Dimasa_Kingdom"),
        ("kamakhya", "Kamakhya_Temple"), ("salastambha", "Mlechchha_dynasty"),
        ("mlechchha", "Mlechchha_dynasty"), ("vanamala", "Mlechchha_dynasty"),
        ("pala", "Pala_dynasty_(Kamarupa)"), ("sankardeva", "Sankardev"),
        ("lora raja", "Sulikpha"), ("sulikpha", "Sulikpha"),
        ("talatal", "Talatal_Ghar"), ("rang ghar", "Rang_Ghar"),
        ("sivasagar", "Sivasagar"), ("digboi", "Digboi"),
        ("tea", "Assam_tea"), ("oil", "Digboi"),
        ("kanaklata", "Kanaklata_Barua"), ("kushal", "Kushal_Konwar"),
        ("bordoloi", "Gopinath_Bordoloi"), ("maniram", "Maniram_Dewan"),
        ("gomdhar", "Gomdhar_Konwar"), ("phulaguri", "Phulaguri_Uprising"),
        ("patharighat", "Patharighat"), ("assam province", "Assam_Province"),
        ("colonial", "British_rule_in_Assam"), ("non-cooperation", "Indian_independence_movement"),
        ("civil disobedience", "Civil_disobedience"), ("quit india", "Quit_India_Movement"),
    ]
    for key, page in rules:
        if key in s:
            return WIKI + page
    return {
        "ancient": WIKI + "Kamarupa",
        "ahom": WIKI + "Ahom_kingdom",
        "koch": WIKI + "Koch_dynasty",
        "yandabo": WIKI + "Treaty_of_Yandabo",
        "colonial": WIKI + "Assam_Province",
        "freedom": WIKI + "Indian_independence_movement",
    }[category]


def source_items():
    rows = {}
    for name in SOURCE_SELECTION:
        rows[name] = json.load(open(os.path.join(SRC, name), encoding="utf-8"))
    items = []
    for name, idxs in SOURCE_SELECTION.items():
        category = ("ancient" if name.startswith("ancient") else
                    "ahom" if name.startswith("medieval") else
                    "colonial")
        for i in idxs:
            q = rows[name][i]
            opts = [{"en": o[0], "as": o[1]} for o in q[2:6]]
            items.append({
                "q": {"en": q[0], "as": q[1]},
                "options": opts,
                "correct": q[6],
                "explanation": {"en": q[7], "as": q[8]},
                "source": source_page(q[0], category),
            })
    return items


def f(qen, qas, opts, correct, exp_en, exp_as, source):
    return {
        "q": {"en": qen, "as": qas},
        "options": [{"en": a, "as": b} for a, b in opts],
        "correct": correct,
        "explanation": {"en": exp_en, "as": exp_as},
        "source": WIKI + source,
    }


FRESH = [
    # Koch and Kachari kingdoms
    f("Who founded the Koch dynasty and established Koch power in the former Kamata kingdom?",
      "কামতা ৰাজ্যত কোচ শক্তি প্ৰতিষ্ঠা কৰি কোচ বংশৰ প্ৰতিষ্ঠা কৰিছিল কোনে?",
      [("Biswa Singha", "বিশ্ব সিংহ"), ("Nara Narayan", "নাৰা নাৰায়ণ"),
       ("Chilarai", "চিলাৰায়"), ("Raghudev", "ৰঘুদেৱ")], 0,
      "Biswa Singha (Bisu) established Koch power in Kamata and was crowned in 1515, founding the Koch dynasty.",
      "বিশ্ব সিংহ (বিশু)য়ে কামতাত কোচ শক্তি প্ৰতিষ্ঠা কৰি ১৫১৫ চনত ৰাজ্যাভিষেক কৰি কোচ বংশৰ প্ৰতিষ্ঠা কৰিছিল।",
      "Koch_dynasty"),
    f("In which year was Biswa Singha crowned king of Kamata?",
      "কোন বছৰত বিশ্ব সিংহ কামতাৰ ৰজা হিচাপে ৰাজ্যাভিষিক্ত হৈছিল?",
      [("1498", "১৪৯৮"), ("1515", "১৫১৫"), ("1540", "১৫৪০"), ("1586", "১৫৮৬")], 1,
      "Biswa Singha announced himself king of Kamata in 1515, which is taken as the beginning of Koch rule.",
      "বিশ্ব সিংহই ১৫১৫ চনত নিজকে কামতাৰ ৰজা ঘোষণা কৰিছিল, যাক কোচ শাসনৰ আৰম্ভণি বুলি ধৰা হয়।",
      "Koch_dynasty"),
    f("The Koch kingdom reached its zenith under which ruler, assisted by his brother Chilarai?",
      "কোন শাসকৰ ৰাজত্বত আৰু তেওঁৰ ভাতৃ চিলাৰায়ৰ সহায়ত কোচ ৰাজ্য শিখৰত উপনীত হৈছিল?",
      [("Nara Narayan", "নাৰা নাৰায়ণ"), ("Biswa Singha", "বিশ্ব সিংহ"),
       ("Raghudev", "ৰঘুদেৱ"), ("Parikshit Narayan", "পৰীক্ষিত নাৰায়ণ")], 0,
      "Nara Narayan and his brother Chilarai took the Koch kingdom to its greatest extent in the sixteenth century.",
      "ষোড়শ শতিকাত নাৰা নাৰায়ণ আৰু তেওঁৰ ভাতৃ চিলাৰায়ে কোচ ৰাজ্যক সৰ্বাধিক বিস্তাৰলৈ লৈ গৈছিল।",
      "Koch_dynasty"),
    f("What office did Chilarai hold in the Koch kingdom?",
      "কোচ ৰাজ্যত চিলাৰায়ে কোন পদত আছিল?",
      [("Commander-in-chief", "সেনাপতি"), ("Chief priest", "মুখ্য পুৰোহিত"),
       ("Revenue minister", "ৰাজহ মন্ত্ৰী"), ("Governor of Koch Bihar", "কোচ বিহাৰৰ ৰাজ্যপাল")], 0,
      "Chilarai, the brother of Nara Narayan, was the commander-in-chief of the Koch army.",
      "নাৰা নাৰায়ণৰ ভাতৃ চিলাৰায় কোচ সেনাবাহিনীৰ সেনাপতি আছিল।",
      "Chilarai"),
    f("After Nara Narayan's death, the Koch kingdom was permanently divided into",
      "নাৰা নাৰায়ণৰ মৃত্যুৰ পিছত কোচ ৰাজ্য স্থায়ীভাৱে বিভক্ত হৈছিল",
      [("Koch Bihar and Koch Hajo", "কোচ বিহাৰ আৰু কোচ হাজো"),
       ("Koch Bihar and Kamrup", "কোচ বিহাৰ আৰু কামৰূপ"),
       ("Koch Hajo and Darrang", "কোচ হাজো আৰু দৰং"),
       ("Kamata and Kamarupa", "কামতা আৰু কামৰূপ")], 0,
      "The Koch kingdom split into Koch Bihar in the west and Koch Hajo in the east after Nara Narayan's death.",
      "নাৰা নাৰায়ণৰ মৃত্যুৰ পিছত কোচ ৰাজ্য পশ্চিমে কোচ বিহাৰ আৰু পূবে কোচ হাজোত বিভক্ত হৈছিল।",
      "Koch_dynasty"),
    f("The Dimasa kingdom is also known by which name?",
      "দিমাছা ৰাজ্যক আন কোন নামেৰে জনা যায়?",
      [("Kachari kingdom", "কছাৰী ৰাজ্য"), ("Chutiya kingdom", "চুতীয়া ৰাজ্য"),
       ("Kamata kingdom", "কামতা ৰাজ্য"), ("Jaintia kingdom", "জয়ন্তীয়া ৰাজ্য")], 0,
      "The Dimasa kingdom is also called the Kachari kingdom; Ahom buranjis called it Timisa.",
      "দিমাছা ৰাজ্যক কছাৰী ৰাজ্যও বোলা হয়; আহোম বুৰঞ্জীত ইয়াক তিমিছা বুলি কোৱা হৈছে।",
      "Dimasa_Kingdom"),
    f("Which Ahom king occupied Dimapur, the Dimasa capital, in 1536?",
      "১৫৩৬ চনত দিমাছাৰ ৰাজধানী দিমাপুৰ দখল কৰা আহোম ৰজা কোন আছিল?",
      [("Suhungmung", "চুহুংমুং"), ("Sukapha", "চুকাফা"),
       ("Rudra Singha", "ৰুদ্ৰ সিংহ"), ("Gadadhar Singha", "গদাধৰ সিংহ")], 0,
      "Suhungmung's forces occupied Dimapur in 1536, after which the Dimasa rulers moved their capital.",
      "চুহুংমুঙৰ সেনাই ১৫৩৬ চনত দিমাপুৰ দখল কৰিছিল, তাৰ পিছত দিমাছা শাসকসকলে ৰাজধানী স্থানান্তৰ কৰিছিল।",
      "Dimasa_Kingdom"),

    # Treaty of Yandabo and the Burmese wars
    f("The Treaty of Yandabo was signed on",
      "য়াণ্ডাবু সন্ধি স্বাক্ষৰিত হৈছিল",
      [("5 March 1824", "৫ মাৰ্চ ১৮২৪"), ("24 February 1826", "২৪ ফেব্ৰুৱাৰী ১৮২৬"),
       ("26 February 1858", "২৬ ফেব্ৰুৱাৰী ১৮৫৮"), ("28 January 1894", "২৮ জানুৱাৰী ১৮৯৪")], 1,
      "The Treaty of Yandabo was signed on 24 February 1826, ending the First Anglo-Burmese War.",
      "য়াণ্ডাবু সন্ধি ২৪ ফেব্ৰুৱাৰী ১৮২৬ চনত স্বাক্ষৰিত হৈ প্ৰথম ইংৰাজ-বাৰ্মী যুদ্ধৰ সমাপ্তি ঘটাইছিল।",
      "Treaty_of_Yandabo"),
    f("The Treaty of Yandabo ended which war?",
      "য়াণ্ডাবু সন্ধিয়ে কোন যুদ্ধৰ সমাপ্তি ঘটাইছিল?",
      [("First Anglo-Burmese War", "প্ৰথম ইংৰাজ-বাৰ্মী যুদ্ধ"),
       ("Third Anglo-Maratha War", "তৃতীয় ইংৰাজ-মাৰাঠা যুদ্ধ"),
       ("First Anglo-Sikh War", "প্ৰথম ইংৰাজ-শিখ যুদ্ধ"),
       ("Anglo-Nepalese War", "ইংৰাজ-নেপাল যুদ্ধ")], 0,
      "Yandabo was the peace treaty that ended the First Anglo-Burmese War (1824-1826).",
      "য়াণ্ডাবু হৈছে প্ৰথম ইংৰাজ-বাৰ্মী যুদ্ধ (১৮২৪-১৮২৬) সমাপ্ত কৰা শান্তি সন্ধি।",
      "Treaty_of_Yandabo"),
    f("Who signed the Treaty of Yandabo for the British?",
      "ব্ৰিটিছৰ ফালৰ পৰা য়াণ্ডাবু সন্ধিত স্বাক্ষৰ কৰিছিল কোনে?",
      [("General Sir Archibald Campbell", "জেনেৰেল ছাৰ আৰ্চিবল্ড কেম্পবেল"),
       ("David Scott", "ডেভিড স্কট"), ("Robert Bruce", "ৰবাৰ্ট ব্ৰুছ"),
       ("Captain Welsh", "কেপ্টেইন ৱেলছ")], 0,
      "General Sir Archibald Campbell signed for the British; the Burmese signatory was the Governor of Legaing.",
      "ব্ৰিটিছৰ হৈ জেনেৰেল ছাৰ আৰ্চিবল্ড কেম্পবেলে স্বাক্ষৰ কৰিছিল; বাৰ্মাৰ হৈ লেগাইঙৰ গৱৰ্ণৰে স্বাক্ষৰ কৰিছিল।",
      "Treaty_of_Yandabo"),
    f("Under the Treaty of Yandabo, Burma ceded which Indian territory to the British?",
      "য়াণ্ডাবু সন্ধিৰ অধীনত বাৰ্মাই ব্ৰিটিছক কোন ভাৰতীয় ভূখণ্ড এৰি দিছিল?",
      [("Assam", "অসম"), ("Bengal", "বংগ"), ("Punjab", "পঞ্জাব"), ("Madras", "মাদ্ৰাজ")], 0,
      "Burma ceded Assam, Manipur, Rakhine and the Tanintharyi coast to the British under the treaty.",
      "সন্ধিৰ অধীনত বাৰ্মাই অসম, মণিপুৰ, ৰাখাইন আৰু তানিন্থাৰী উপকূল ব্ৰিটিছক এৰি দিছিল।",
      "Treaty_of_Yandabo"),
    f("What indemnity did Burma agree to pay under the Treaty of Yandabo?",
      "য়াণ্ডাবু সন্ধিৰ অধীনত বাৰ্মাই কিমান ক্ষতিপূৰণ দিবলৈ সন্মত হৈছিল?",
      [("One million pounds sterling", "দহ লাখ পাউণ্ড ষ্টাৰ্লিং"),
       ("Ten thousand pounds sterling", "দহ হাজাৰ পাউণ্ড ষ্টাৰ্লিং"),
       ("One hundred thousand rupees", "এক লাখ টকা"),
       ("Five million rupees", "পঞ্চাশ লাখ টকা")], 0,
      "The treaty imposed an indemnity of one million pounds sterling, payable in four instalments.",
      "সন্ধিয়ে চাৰি কিস্তিত দিবলগীয়া দহ লাখ পাউণ্ড ষ্টাৰ্লিং ক্ষতিপূৰণ জাপি দিছিল।",
      "Treaty_of_Yandabo"),
]

FRESH += [
    # Peasant uprisings
    f("The Phulaguri Uprising took place in which year?",
      "ফুলাগুৰি বিদ্ৰোহ কোন বছৰত সংঘটিত হৈছিল?",
      [("1857", "১৮৫৭"), ("1861", "১৮৬১"), ("1894", "১৮৯৪"), ("1942", "১৯৪২")], 1,
      "The Phulaguri Uprising broke out in October 1861 against new income and farm taxes imposed after 1857.",
      "ফুলাগুৰি বিদ্ৰোহ ১৮৫৭ চনৰ পিছত আৰোপিত নতুন আয় আৰু কৃষি কৰৰ বিৰুদ্ধে ১৮৬১ চনৰ অক্টোবৰ মাহত আৰম্ভ হৈছিল।",
      "Phulaguri_Uprising"),
    f("Phulaguri, the site of the 1861 uprising, is in which present-day district?",
      "১৮৬১ চনৰ বিদ্ৰোহৰ স্থান ফুলাগুৰি বৰ্তমান কোন জিলাত আছে?",
      [("Nagaon", "নগাঁও"), ("Darrang", "দৰং"), ("Golaghat", "গোলাঘাট"),
       ("Sivasagar", "শিৱসাগৰ")], 0,
      "Phulaguri village lies in the Brahmaputra valley in present-day Nagaon district, then called Nowgong.",
      "ফুলাগুৰি গাঁও ব্ৰহ্মপুত্ৰ উপত্যকাৰ বৰ্তমান নগাঁও জিলাত আছে, তেতিয়া ইয়াক নগাঁও (Nowgong) বুলি কোৱা হৈছিল।",
      "Phulaguri_Uprising"),
    f("Which tax was the final spark for the Phulaguri Uprising?",
      "ফুলাগুৰি বিদ্ৰোহৰ চূড়ান্ত কাৰণ কোনটো কৰ আছিল?",
      [("Tax on betel leaf and areca nut", "তামোল-পাণৰ কৰ"),
       ("Tax on salt", "নিমখৰ কৰ"), ("Tax on tea", "চাহৰ কৰ"),
       ("Tax on opium", "আফিংৰ কৰ")], 0,
      "The British move to tax betel leaf and areca nut farming was the final spark for the farmer revolt.",
      "ব্ৰিটিছে তামোল-পাণৰ খেতিত কৰ আৰোপ কৰাৰ সিদ্ধান্তই কৃষক বিদ্ৰোহৰ চূড়ান্ত কাৰণ হৈছিল।",
      "Phulaguri_Uprising"),
    f("In which year did the British ban poppy cultivation, worsening conditions before the Phulaguri Uprising?",
      "ফুলাগুৰি বিদ্ৰোহৰ আগত পৰিস্থিতি বেয়া কৰা আফিং খেতি ব্ৰিটিছে কোন বছৰত নিষিদ্ধ কৰিছিল?",
      [("1858", "১৮৫৮"), ("1860", "১৮৬০"), ("1861", "১৮৬১"), ("1865", "১৮৬৫")], 1,
      "A ban on poppy cultivation in 1860 made matters worse for farmers already facing new taxes.",
      "১৮৬০ চনত আফিং খেতি নিষিদ্ধ কৰাৰ ফলত নতুন কৰৰ সন্মুখীন হোৱা কৃষকসকলৰ অৱস্থা আৰু বেয়া হৈছিল।",
      "Phulaguri_Uprising"),
    f("In the context of the Phulaguri Uprising, what was a 'raijmel'?",
      "ফুলাগুৰি বিদ্ৰোহৰ প্ৰসংগত 'ৰাইজমেল' কি আছিল?",
      [("A people's assembly", "জনসভা"), ("A British court", "ব্ৰিটিছ আদালত"),
       ("A tax office", "কৰ কাৰ্যালয়"), ("A military camp", "সেনা শিবিৰ")], 0,
      "Raijmel was the people's assembly in which farmers debated and agreed on collective action.",
      "ৰাইজমেল আছিল জনসভা, য'ত কৃষকসকলে আলোচনা কৰি যুটীয়া কৰ্মৰ সিদ্ধান্ত লৈছিল।",
      "Phulaguri_Uprising"),
    f("Which British officer was killed at Phulaguri on 18 October 1861?",
      "১৮ অক্টোবৰ ১৮৬১ চনত ফুলাগুৰিত কোন ব্ৰিটিছ বিষয়া নিহত হৈছিল?",
      [("Lieutenant G. B. Singer", "লেফটেনেণ্ট জি. বি. ছিংগাৰ"),
       ("David Scott", "ডেভিড স্কট"), ("Herbert Sconce", "হাৰ্বাৰ্ট স্কন্স"),
       ("Henry Hopkinson", "হেনৰী হপকিনছন")], 0,
      "Lieutenant G. B. Singer, Assistant Commissioner in Nowgong, was killed during the clash at Phulaguri.",
      "নগাঁওৰ সহায়ক কমিছনাৰ লেফটেনেণ্ট জি. বি. ছিংগাৰ ফুলাগুৰিৰ সংঘৰ্ষত নিহত হৈছিল।",
      "Phulaguri_Uprising"),
    f("According to the Wikipedia account, at least how many Assamese farmers were killed in the reprisals after the Phulaguri Uprising?",
      "ৱিকিপিডিয়াৰ বিৱৰণ অনুসৰি ফুলাগুৰি বিদ্ৰোহৰ পিছৰ প্ৰতিশোধত কমেও কিমান অসমীয়া কৃষক নিহত হৈছিল?",
      [("14", "১৪"), ("24", "২৪"), ("54", "৫৪"), ("140", "১৪০")], 2,
      "The reprisals after the uprising killed at least 54 Assamese farmers.",
      "বিদ্ৰোহৰ পিছৰ প্ৰতিশোধত কমেও ৫৪ জন অসমীয়া কৃষক নিহত হৈছিল।",
      "Phulaguri_Uprising"),
    f("Who acted as the spokesman of the farmers at Phulaguri?",
      "ফুলাগুৰিত কৃষকসকলৰ মুখপাত্ৰ হিচাপে কাম কৰিছিল কোনে?",
      [("Jati Kalita", "জাতি কলিতা"), ("Mora Singh", "মৰা সিং"),
       ("Babu Doom", "বাবু দুম"), ("Lakshman Singh Deka", "লক্ষ্মণ সিং দেকা")], 0,
      "Jati Kalita spoke for the assembled farmers when Lieutenant Singer asked the crowd to disperse.",
      "লেফটেনেণ্ট ছিংগাৰে ভিৰ বিচ্ছিন্ন কৰিবলৈ কোৱাৰ সময়ত জাতি কলিতাই কৃষকসকলৰ হৈ কথা প্ৰকাশ কৰিছিল।",
      "Phulaguri_Uprising"),
    f("Who struck Lieutenant Singer on the head with a lathi at Phulaguri?",
      "ফুলাগুৰিত লেফটেনেণ্ট ছিংগাৰৰ মূৰত লাঠিৰে আঘাত কৰিছিল কোনে?",
      [("Babu Doom", "বাবু দুম"), ("Jati Kalita", "জাতি কলিতা"),
       ("Mora Singh", "মৰা সিং"), ("Rangbar Deka", "ৰংবৰ দেকা")], 0,
      "The fisherman Babu Doom struck Singer on the head with a lathi during the melee.",
      "মাছমৰীয়া বাবু দুমে হুলস্থুলৰ মাজত ছিংগাৰৰ মূৰত লাঠিৰে আঘাত কৰিছিল।",
      "Phulaguri_Uprising"),
    f("Which of these men was executed at Nowgong for his role in the Phulaguri Uprising?",
      "ফুলাগুৰি বিদ্ৰোহত ভূমিকা লোৱাৰ বাবে নগাঁওত কাক ফাঁচি দিয়া হৈছিল?",
      [("Lakshman Singh Deka", "লক্ষ্মণ সিং দেকা"), ("Jati Kalita", "জাতি কলিতা"),
       ("Babu Doom", "বাবু দুম"), ("Mora Singh", "মৰা সিং")], 0,
      "Lakshman Singh Deka, Sangbar Lalung and Rangbar Deka were executed at Nowgong.",
      "লক্ষ্মণ সিং দেকা, সংবৰ লালুং আৰু ৰংবৰ দেকাক নগাঁওত ফাঁচি দিয়া হৈছিল।",
      "Phulaguri_Uprising"),
    f("Who was the Deputy Commissioner of Nowgong during the Phulaguri Uprising?",
      "ফুলাগুৰি বিদ্ৰোহৰ সময়ত নগাঁওৰ ডেপুটি কমিছনাৰ কোন আছিল?",
      [("Herbert Sconce", "হাৰ্বাৰ্ট স্কন্স"), ("Henry Hopkinson", "হেনৰী হপকিনছন"),
       ("David Scott", "ডেভিড স্কট"), ("Archibald Campbell", "আৰ্চিবল্ড কেম্পবেল")], 0,
      "Lieutenant Herbert Sconce was the Deputy Commissioner of Nowgong and handled the protests harshly.",
      "লেফটেনেণ্ট হাৰ্বাৰ্ট স্কন্স নগাঁওৰ ডেপুটি কমিছনাৰ আছিল আৰু প্ৰতিবাদক কঠোৰভাৱে মোকাবিলা কৰিছিল।",
      "Phulaguri_Uprising"),
    f("Which senior officer was the Assam Commissioner during the Phulaguri Uprising?",
      "ফুলাগুৰি বিদ্ৰোহৰ সময়ত অসমৰ কমিছনাৰ কোন আছিল?",
      [("Henry Hopkinson", "হেনৰী হপকিনছন"), ("Herbert Sconce", "হাৰ্বাৰ্ট স্কন্স"),
       ("Archibald Campbell", "আৰ্চিবল্ড কেম্পবেল"), ("Robert Bruce", "ৰবাৰ্ট ব্ৰুছ")], 0,
      "Major Henry Hopkinson, the Assam Commissioner, organised troops to suppress the uprising.",
      "অসমৰ কমিছনাৰ মেজৰ হেনৰী হপকিনছনে বিদ্ৰোহ দমন কৰিবলৈ সৈন্য সংগঠিত কৰিছিল।",
      "Phulaguri_Uprising"),
    f("The Patharighat peasant uprising took place on",
      "পাথৰিঘাট কৃষক বিদ্ৰোহ সংঘটিত হৈছিল",
      [("18 October 1861", "১৮ অক্টোবৰ ১৮৬১"), ("28 January 1894", "২৮ জানুৱাৰী ১৮৯৪"),
       ("20 September 1942", "২০ ছেপ্টেম্বৰ ১৯৪২"), ("15 June 1943", "১৫ জুন ১৯৪৩")], 1,
      "The Patharighat uprising and massacre took place on 28 January 1894.",
      "পাথৰিঘাট বিদ্ৰোহ আৰু হত্যাকাণ্ড ২৮ জানুৱাৰী ১৮৯৪ চনত সংঘটিত হৈছিল।",
      "Patharighat"),
    f("Patharighat, the site of the 1894 peasant uprising, is in which district?",
      "১৮৯৪ চনৰ কৃষক বিদ্ৰোহৰ স্থান পাথৰিঘাট কোন জিলাত আছে?",
      [("Darrang", "দৰং"), ("Nagaon", "নগাঁও"), ("Golaghat", "গোলাঘাট"),
       ("Kamrup", "কামৰূপ")], 0,
      "Patharighat is in Darrang district, on the north bank of the Brahmaputra.",
      "পাথৰিঘাট দৰং জিলাত, ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰে আছে।",
      "Patharighat"),
    f("By roughly how much did the colonial authorities raise land taxes before the Patharighat uprising?",
      "পাথৰিঘাট বিদ্ৰোহৰ আগত ঔপনিৱেশিক কৰ্তৃপক্ষই মাটি কৰ প্ৰায় কিমান শতাংশ বৃদ্ধি কৰিছিল?",
      [("10-20 per cent", "১০-২০ শতাংশ"), ("30-40 per cent", "৩০-৪০ শতাংশ"),
       ("70-80 per cent", "৭০-৮০ শতাংশ"), ("200 per cent", "২০০ শতাংশ")], 2,
      "Land taxes were reportedly raised by 70-80 per cent, causing widespread resentment among farmers.",
      "মাটি কৰ reportedly ৭০-৮০ শতাংশ বৃদ্ধি কৰা হৈছিল, যাৰ ফলত কৃষকসকলৰ মাজত ব্যাপক অসন্তোষ সৃষ্টি হৈছিল।",
      "Patharighat"),
    f("According to official Raj records, how many peasants were killed in the Patharighat firing of 1894?",
      "ৰাজৰ চৰকাৰী অভিলেখ অনুসৰি ১৮৯৪ চনৰ পাথৰিঘাট গুলীত কিমান কৃষক নিহত হৈছিল?",
      [("5", "৫"), ("15", "১৫"), ("54", "৫৪"), ("140", "১৪০")], 1,
      "Official records put the death toll at 15 killed and 37 wounded; unofficial sources say about 140 were killed.",
      "চৰকাৰী অভিলেখত ১৫ জন নিহত আৰু ৩৭ জন আহত বুলি কোৱা হৈছে; অনানুষ্ঠানিক উৎসত প্ৰায় ১৪০ জন নিহত বুলি কোৱা হয়।",
      "Patharighat"),
    f("According to unofficial sources, about how many peasants were killed at Patharighat in 1894?",
      "অনানুষ্ঠানিক উৎস অনুসৰি ১৮৯৪ চনত পাথৰিঘাটত প্ৰায় কিমান কৃষক নিহত হৈছিল?",
      [("15", "১৫"), ("37", "৩৭"), ("54", "৫৪"), ("140", "১৪০")], 3,
      "Unofficial sources put the Patharighat death toll at about 140, much higher than the official figure of 15.",
      "অনানুষ্ঠানিক উৎসত পাথৰিঘাটৰ মৃত্যুসংখ্যা প্ৰায় ১৪০ বুলি কোৱা হয়, যি চৰকাৰী ১৫ ৰ বহু ওপৰত।",
      "Patharighat"),
    f("Patharighat is often described as Assam's",
      "পাথৰিঘাটক প্ৰায়ে অসমৰ কি বুলি বৰ্ণনা কৰা হয়?",
      [("Jallianwala Bagh", "জালিয়ানৱালা বাগ"), ("Saraighat", "শৰাইঘাট"),
       ("Chauri Chaura", "চৌৰী চৌৰা"), ("Dandi", "দাণ্ডী")], 0,
      "Patharighat is known as Assam's Jallianwala Bagh because of the 1894 police firing on peasants.",
      "১৮৯৪ চনত কৃষকসকলৰ ওপৰত পুলিছৰ গুলীচালনাৰ বাবে পাথৰিঘাটক অসমৰ জালিয়ানৱালা বাগ বুলি জনা যায়।",
      "Patharighat"),
    f("Which day is commemorated as Krishak Swahid Divas in Assam?",
      "অসমত কোন দিনটো কৃষক শ্বহীদ দিৱস হিচাপে পালন কৰা হয়?",
      [("28 January", "২৮ জানুৱাৰী"), ("18 October", "১৮ অক্টোবৰ"),
       ("20 September", "২০ ছেপ্টেম্বৰ"), ("15 June", "১৫ জুন")], 0,
      "28 January is observed as Krishak Swahid Divas to remember the peasants killed at Patharighat in 1894.",
      "১৮৯৪ চনত পাথৰিঘাটত নিহত কৃষকসকলৰ স্মৃতিত ২৮ জানুৱাৰী কৃষক শ্বহীদ দিৱস হিচাপে পালন কৰা হয়।",
      "Patharighat"),
    f("The Assamese term 'Patharughatar Ran' means",
      "অসমীয়া শব্দ 'পাথৰুঘাটৰ ৰণ'ৰ অৰ্থ কি?",
      [("Battle of Patharughat", "পাথৰুঘাটৰ যুদ্ধ"), ("Tax of Patharughat", "পাথৰুঘাটৰ কৰ"),
       ("Market of Patharughat", "পাথৰুঘাটৰ বজাৰ"), ("Fort of Patharughat", "পাথৰুঘাটৰ দুৰ্গ")], 0,
      "Patharughatar Ran means the Battle of Patharughat, the 1894 confrontation between peasants and police.",
      "পাথৰুঘাটৰ ৰণৰ অৰ্থ পাথৰুঘাটৰ যুদ্ধ, ১৮৯৪ চনত কৃষক আৰু পুলিছৰ মাজত সংঘটিত সংঘৰ্ষ।",
      "Patharighat"),
]

FRESH += [
    # Burmese invasions
    f("The first Burmese invasion of Assam took place in which year?",
      "অসমত প্ৰথম বাৰ্মী আক্ৰমণ কোন বছৰত হৈছিল?",
      [("1817", "১৮১৭"), ("1819", "১৮১৯"), ("1821", "১৮২১"), ("1826", "১৮২৬")], 0,
      "The first Burmese army entered Assam at the end of 1816 and returned in April 1817, so the invasion is dated to 1817.",
      "প্ৰথম বাৰ্মী সেনাই ১৮১৬ চনৰ শেষত অসমত প্ৰৱেশ কৰি ১৮১৭ চনৰ এপ্ৰিলত ঘূৰি গৈছিল, সেয়ে আক্ৰমণক ১৮১৭ চন বুলি ধৰা হয়।",
      "Purandar_Singha"),
    f("The third Burmese invasion of Assam began in",
      "অসমত তৃতীয় বাৰ্মী আক্ৰমণ আৰম্ভ হৈছিল",
      [("March 1821", "মাৰ্চ ১৮২১"), ("February 1819", "ফেব্ৰুৱাৰী ১৮১৯"),
       ("April 1817", "এপ্ৰিল ১৮১৭"), ("February 1826", "ফেব্ৰুৱাৰী ১৮২৬")], 0,
      "The third Burmese invasion began in March 1821, when Chandrakanta Singha tried to free himself from Burmese influence.",
      "তৃতীয় বাৰ্মী আক্ৰমণ ১৮২১ চনৰ মাৰ্চ মাহত আৰম্ভ হৈছিল, যেতিয়া চন্দ্ৰকান্ত সিংহই বাৰ্মী প্ৰভাৱৰ পৰা মুক্ত হ'বলৈ চেষ্টা কৰিছিল।",
      "Purandar_Singha"),

    # Freedom movement
    f("Kanaklata Barua was born on",
      "কনকলতা বৰুৱাৰ জন্ম হৈছিল",
      [("22 December 1924", "২২ ডিচেম্বৰ ১৯২৪"), ("20 September 1942", "২০ ছেপ্টেম্বৰ ১৯৪২"),
       ("6 June 1890", "৬ জুন ১৮৯০"), ("21 March 1905", "২১ মাৰ্চ ১৯০৫")], 0,
      "Kanaklata Barua was born on 22 December 1924 in Borangabari village in undivided Darrang district.",
      "কনকলতা বৰুৱাৰ জন্ম ২২ ডিচেম্বৰ ১৯২৪ চনত অবিভক্ত দৰং জিলাৰ বৰঙ্গাবাৰী গাঁৱত হৈছিল।",
      "Kanaklata_Barua"),
    f("Kanaklata Barua joined which organisation during the Quit India Movement?",
      "ভাৰত ছোৱা আন্দোলনৰ সময়ত কনকলতা বৰুৱা কোন সংগঠনত যোগ দিছিল?",
      [("Mrityu Bahini", "মৃত্যু বাহিনী"), ("Assam Association", "অসম এছোচিয়েশ্যন"),
       ("Assam Chatra Sanmilan", "অসম ছাত্ৰ সন্মিলন"), ("Raijmel", "ৰাইজমেল")], 0,
      "She joined the Mrityu Bahini, a death squad of youth from the Gohpur sub-division.",
      "তেওঁ গোহপুৰ মহকুমাৰ যুৱকসকলৰ মৃত্যু বাহিনীত যোগ দিছিল।",
      "Kanaklata_Barua"),
    f("Kanaklata Barua was shot dead on 20 September 1942 while leading a procession to hoist the national flag at",
      "২০ ছেপ্টেম্বৰ ১৯৪২ চনত ৰাষ্ট্ৰীয় পতাকা উত্তোলনৰ শোভাযাত্ৰাৰ নেতৃত্ব দি কনকলতা বৰুৱাক গুলীয়াই হত্যা কৰা হৈছিল",
      [("Gohpur police station", "গোহপুৰ আৰক্ষী থানাত"), ("Jorhat jail", "যোৰহাট কাৰাগাৰত"),
       ("Guwahati court", "গুৱাহাটী আদালতত"), ("Dibrugarh police station", "ডিব্ৰুগড় আৰক্ষী থানাত")], 0,
      "She was shot by police while leading an unarmed procession to hoist the flag at Gohpur police station.",
      "গোহপুৰ আৰক্ষী থানাত পতাকা উত্তোলন কৰিবলৈ নিৰস্ত্ৰ শোভাযাত্ৰাৰ নেতৃত্ব দি থকা অৱস্থাত পুলিছে তেওঁক গুলীয়াইছিল।",
      "Kanaklata_Barua"),
    f("Who was killed along with Kanaklata Barua in the police firing at Gohpur?",
      "গোহপুৰত পুলিছৰ গুলীত কনকলতা বৰুৱাৰ সৈতে কাক হত্যা কৰা হৈছিল?",
      [("Mukunda Kakoti", "মুকুন্দ কাকতি"), ("Kushal Konwar", "কুশল কোঁৱৰ"),
       ("Gopinath Bordoloi", "গোপীনাথ বৰদলৈ"), ("Maniram Dewan", "মণিৰাম দেৱান")], 0,
      "Mukunda Kakoti took up the flag after Kanaklata fell and was also shot dead.",
      "কনকলতা পৰি যোৱাৰ পিছত মুকুন্দ কাকতিয়ে পতাকা তুলি লৈছিল আৰু তেওঁকো গুলীয়াই হত্যা কৰা হৈছিল।",
      "Kanaklata_Barua"),
    f("Kushal Konwar was born in which present-day district of Assam?",
      "কুশল কোঁৱৰৰ জন্ম অসমৰ কোন বৰ্তমান জিলাত হৈছিল?",
      [("Golaghat", "গোলাঘাট"), ("Nagaon", "নগাঁও"), ("Darrang", "দৰং"),
       ("Kamrup", "কামৰূপ")], 0,
      "Kushal Konwar was born in 1905 at Chaodang Chariali in Golaghat district, then part of Sivasagar district.",
      "কুশল কোঁৱৰৰ জন্ম ১৯০৫ চনত গোলাঘাট জিলাৰ চাওদাং চাৰিআলিত হৈছিল, তেতিয়া ই শিৱসাগৰ জিলাৰ অংশ আছিল।",
      "Kushal_Konwar"),
    f("Kushal Konwar was hanged on",
      "কুশল কোঁৱৰক ফাঁচি দিয়া হৈছিল",
      [("15 June 1943", "১৫ জুন ১৯৪৩"), ("10 October 1942", "১০ অক্টোবৰ ১৯৪২"),
       ("20 September 1942", "২০ ছেপ্টেম্বৰ ১৯৪২"), ("26 February 1858", "২৬ ফেব্ৰুৱাৰী ১৮৫৮")], 0,
      "Kushal Konwar was hanged at dawn on 15 June 1943 in Jorhat Jail.",
      "কুশল কোঁৱৰক ১৫ জুন ১৯৪৩ চনৰ ৰাতিপুৱা যোৰহাট কাৰাগাৰত ফাঁচি দিয়া হৈছিল।",
      "Kushal_Konwar"),
    f("Kushal Konwar was accused of involvement in which 1942 incident?",
      "কুশল কোঁৱৰক ১৯৪২ চনৰ কোন ঘটনাত জড়িত বুলি অভিযুক্ত কৰা হৈছিল?",
      [("Sarupathar railway sabotage", "শৰুপথাৰ ৰে'ল ধ্বংস"),
       ("Gohpur flag procession", "গোহপুৰ পতাকা শোভাযাত্ৰা"),
       ("Phulaguri tax protest", "ফুলাগুৰি কৰ প্ৰতিবাদ"),
       ("Patharighat peasant rally", "পাথৰিঘাট কৃষক সমাৱেশ")], 0,
      "Police accused him of being the chief conspirator in the Sarupathar railway sabotage of 10 October 1942.",
      "পুলিছে তেওঁক ১০ অক্টোবৰ ১৯৪২ চনৰ শৰুপথাৰ ৰে'ল ধ্বংসৰ মুখ্য ষড়যন্ত্ৰী বুলি অভিযুক্ত কৰিছিল।",
      "Kushal_Konwar"),
    f("Gopinath Bordoloi was born in which district of Assam?",
      "গোপীনাথ বৰদলৈৰ জন্ম অসমৰ কোন জিলাত হৈছিল?",
      [("Nagaon", "নগাঁও"), ("Golaghat", "গোলাঘাট"), ("Darrang", "দৰং"),
       ("Sivasagar", "শিৱসাগৰ")], 0,
      "Gopinath Bordoloi was born on 6 June 1890 at Raha in Nagaon district.",
      "গোপীনাথ বৰদলৈৰ জন্ম ৬ জুন ১৮৯০ চনত নগাঁও জিলাৰ ৰাহাত হৈছিল।",
      "Gopinath_Bordoloi"),
    f("Gopinath Bordoloi became the first Chief Minister of Assam in which year?",
      "গোপীনাথ বৰদলৈ কোন বছৰত অসমৰ প্ৰথম মুখ্যমন্ত্ৰী হৈছিল?",
      [("1937", "১৯৩৭"), ("1946", "১৯৪৬"), ("1950", "১৯৫০"), ("1952", "১৯৫২")], 1,
      "Bordoloi's ministry was sworn in on 11 February 1946, and he served as Chief Minister until 1950.",
      "বৰদলৈৰ মন্ত্ৰীসভাই ১১ ফেব্ৰুৱাৰী ১৯৪৬ চনত শপত গ্ৰহণ কৰিছিল আৰু তেওঁ ১৯৫০ চনলৈ মুখ্যমন্ত্ৰী হিচাপে কাৰ্যনিৰ্বাহ কৰিছিল।",
      "Gopinath_Bordoloi"),
    f("Gopinath Bordoloi was posthumously awarded the Bharat Ratna in which year?",
      "গোপীনাথ বৰদলৈক মৰণোত্তৰভাৱে কোন বছৰত ভাৰত ৰত্ন প্ৰদান কৰা হৈছিল?",
      [("1985", "১৯৮৫"), ("1992", "১৯৯২"), ("1999", "১৯৯৯"), ("2002", "২০০২")], 2,
      "Former Prime Minister Atal Bihari Vajpayee conferred the Bharat Ratna on Bordoloi posthumously in 1999.",
      "প্ৰাক্তন প্ৰধানমন্ত্ৰী অটল বিহাৰী বাজপেয়ীয়ে ১৯৯৯ চনত বৰদলৈক মৰণোত্তৰভাৱে ভাৰত ৰত্ন প্ৰদান কৰিছিল।",
      "Gopinath_Bordoloi"),
    f("Maniram Dewan and Piyali Barua were publicly hanged on",
      "মণিৰাম দেৱান আৰু পিয়লী বৰুৱাক ৰাজহুৱাভাৱে ফাঁচি দিয়া হৈছিল",
      [("26 February 1858", "২৬ ফেব্ৰুৱাৰী ১৮৫৮"), ("29 August 1857", "২৯ আগষ্ট ১৮৫৭"),
       ("10 May 1857", "১০ মে' ১৮৫৭"), ("6 May 1857", "৬ মে' ১৮৫৭")], 0,
      "They were hanged on 26 February 1858 at Jorhat Central Jail for the anti-British plot of 1857.",
      "১৮৫৭ চনৰ ব্ৰিটিছ-বিৰোধী ষড়যন্ত্ৰৰ বাবে ২৬ ফেব্ৰুৱাৰী ১৮৫৮ চনত যোৰহাট কেন্দ্ৰীয় কাৰাগাৰত তেওঁলোকক ফাঁচি দিয়া হৈছিল।",
      "Maniram_Dewan"),
    f("Maniram Dewan established which tea garden, becoming the first Indian to grow tea commercially in Assam?",
      "মণিৰাম দেৱানে কোন চাহ বাগিছা প্ৰতিষ্ঠা কৰি অসমত বাণিজ্যিকভাৱে চাহ খেতি কৰা প্ৰথম ভাৰতীয় হৈছিল?",
      [("Cinnamara", "চিন্নামৰা"), ("Chabua", "চাবুৱা"), ("Toklai", "টক্লাই"),
       ("Nazira", "নাজিৰা")], 0,
      "Maniram established his own Cinnamara tea garden in Jorhat, becoming the first Indian commercial tea planter in Assam.",
      "মণিৰামে যোৰহাটত নিজৰ চিন্নামৰা চাহ বাগিছা প্ৰতিষ্ঠা কৰি অসমৰ প্ৰথম ভাৰতীয় বাণিজ্যিক চাহ খেতিয়ক হৈছিল।",
      "Maniram_Dewan"),
    f("Gomdhar Konwar led a revolt against the British in which year?",
      "গোমধৰ কোঁৱৰে কোন বছৰত ব্ৰিটিছৰ বিৰুদ্ধে বিদ্ৰোহৰ নেতৃত্ব দিছিল?",
      [("1828", "১৮২৮"), ("1857", "১৮৫৭"), ("1861", "১৮৬১"), ("1894", "১৮৯৪")], 0,
      "Gomdhar Konwar, an Ahom prince, led one of the first revolts against British rule in 1828.",
      "আহোম ৰাজপুত্ৰ গোমধৰ কোঁৱৰে ১৮২৮ চনত ব্ৰিটিছ শাসনৰ বিৰুদ্ধে প্ৰথম বিদ্ৰোহবোৰৰ এটাত নেতৃত্ব দিছিল।",
      "Gomdhar_Konwar"),
    f("The Assam Pradesh Congress Committee was founded in",
      "অসম প্ৰদেশ কংগ্ৰেছ কমিটি প্ৰতিষ্ঠা হৈছিল",
      [("June 1921", "জুন ১৯২১"), ("1903", "১৯০৩"), ("1874", "১৮৭৪"),
       ("1946", "১৯৪৬")], 0,
      "The Assam Pradesh Congress Committee was founded in June 1921, with Gopinath Bordoloi among its first leaders.",
      "অসম প্ৰদেশ কংগ্ৰেছ কমিটি ১৯২১ চনৰ জুন মাহত প্ৰতিষ্ঠা হৈছিল, ইয়াৰ প্ৰথম নেতাসকলৰ এজন আছিল গোপীনাথ বৰদলৈ।",
      "Gopinath_Bordoloi"),
]


FRESH += [
    f("The Chinese pilgrim Xuanzang visited the court of which Kamarupa king around 643 CE?",
      "চীনা পৰিব্ৰাজক হিউয়েন চাঙে ৬৪৩ খ্ৰীষ্টাব্দৰ আশে-পাশে কোন কামৰূপ ৰজাৰ ৰাজসভাত ভ্ৰমণ কৰিছিল?",
      [("Bhaskarvarman", "ভাস্কৰবৰ্মন"), ("Pushyavarman", "পুষ্যভৰ্মন"),
       ("Sthitavarman", "স্থিতবৰ্মন"), ("Brahma Pala", "ব্ৰহ্মপাল")], 0,
      "Xuanzang visited Bhaskarvarman's court around 643 CE and described Kamarupa in his travel account.",
      "হিউয়েন চাঙে ৬৪৩ খ্ৰীষ্টাব্দৰ আশে-পাশে ভাস্কৰবৰ্মনৰ ৰাজসভাত ভ্ৰমণ কৰি নিজৰ ভ্ৰমণ বৃত্তান্তত কামৰূপৰ বৰ্ণনা কৰিছিল।",
      "Bhaskaravarman"),
    f("Which two copper-plate grants were issued by Bhaskarvarman?",
      "ভাস্কৰবৰ্মনে কোন দুখন তাম্ৰপত্ৰ শাসনপত্ৰ জাৰি কৰিছিল?",
      [("Dubi and Nidhanpur", "দুবী আৰু নিধনপুৰ"), ("Dubi and Hayungthal", "দুবী আৰু হয়ুংথাল"),
       ("Nidhanpur and Hayungthal", "নিধনপুৰ আৰু হয়ুংথাল"), ("Nidhanpur and Kamarupanagara", "নিধনপুৰ আৰু কামৰূপনগৰ")], 0,
      "Bhaskarvarman issued the Dubi and Nidhanpur copper-plate grants, which are key sources for Varman history.",
      "ভাস্কৰবৰ্মনে দুবী আৰু নিধনপুৰ তাম্ৰপত্ৰ শাসনপত্ৰ জাৰি কৰিছিল, যি বৰ্মন ইতিহাসৰ মূল উৎস।",
      "Bhaskaravarman"),
    f("The Pala dynasty of Kamarupa came to an end when Kamarupa was invaded by which Gaur king?",
      "কামৰূপৰ পাল বংশৰ সমাপ্তি ঘটিছিল কোন গৌড় ৰজাৰ কামৰূপ আক্ৰমণৰ ফলত?",
      [("Ramapala", "ৰামপাল"), ("Brahma Pala", "ব্ৰহ্মপাল"),
       ("Ratna Pala", "ৰত্নপাল"), ("Dharma Pala", "ধৰ্মপাল")], 0,
      "The Pala dynasty ended when the Gaur king Ramapala invaded Kamarupa in the twelfth century.",
      "দ্বাদশ শতিকাত গৌড় ৰজা ৰামপালে কামৰূপ আক্ৰমণ কৰাৰ ফলত পাল বংশৰ সমাপ্তি ঘটিছিল।",
      "Pala_dynasty_(Kamarupa)"),
    f("The Nidhanpur copper-plate grant renewed a land grant originally made by which king?",
      "নিধনপুৰ তাম্ৰপত্ৰ শাসনপত্ৰই মূলত কোন ৰজাৰ কৰা ভূমিদান নবীকৰণ কৰিছিল?",
      [("Bhutivarman", "ভূতিবৰ্মন"), ("Pushyavarman", "পুষ্যভৰ্মন"),
       ("Sthitavarman", "স্থিতবৰ্মন"), ("Brahma Pala", "ব্ৰহ্মপাল")], 0,
      "Bhaskarvarman's Nidhanpur grant renewed a grant originally issued by his great-great-grandfather Bhutivarman.",
      "ভাস্কৰবৰ্মনৰ নিধনপুৰ শাসনপত্ৰই তেওঁৰ পূৰ্বপুৰুষ ভূতিবৰ্মনে জাৰি কৰা ভূমিদান নবীকৰণ কৰিছিল।",
      "Nidhanpur_copperplate_inscription"),
]

FRESH += [
    f("The Rang Ghar at Sivasagar was first constructed during the reign of which Ahom king?",
      "শিৱসাগৰৰ ৰংঘৰ প্ৰথমে কোন আহোম ৰজাৰ ৰাজত্বত নিৰ্মাণ কৰা হৈছিল?",
      [("Rudra Singha", "ৰুদ্ৰ সিংহ"), ("Sukapha", "চুকাফা"),
       ("Gadadhar Singha", "গদাধৰ সিংহ"), ("Purandar Singha", "পুৰন্দৰ সিংহ")], 0,
      "Rang Ghar was first built with bamboo and wood under Rudra Singha and later rebuilt in brick by Pramatta Singha.",
      "ৰংঘৰ প্ৰথমে ৰুদ্ৰ সিংহৰ ৰাজত্বত বাঁহ-কাঠেৰে নিৰ্মাণ কৰা হৈছিল আৰু পিছত প্ৰমত্ত সিংহই ইটাৰে পুনৰ নিৰ্মাণ কৰিছিল।",
      "Rang_Ghar"),
    f("Sivasagar, the town of Ahom monuments, was formerly known by which name?",
      "আহোম স্মৃতিসৌধৰ নগৰ শিৱসাগৰ আগতে কোন নামেৰে জনা গৈছিল?",
      [("Rangpur", "ৰংপুৰ"), ("Garhgaon", "গড়গাঁও"),
       ("Charaideo", "চৰাইদেউ"), ("Jorhat", "যোৰহাট")], 0,
      "Sivasagar was formerly called Rangpur and served as the Ahom capital from 1699 to 1788.",
      "শিৱসাগৰ আগতে ৰংপুৰ নামেৰে জনা গৈছিল আৰু ১৬৯৯ ৰ পৰা ১৭৮৮ লৈ আহোম ৰাজধানী আছিল।",
      "Sivasagar"),
    f("Which Ahom king shifted his capital from Garhgaon to Rangpur in 1707?",
      "কোন আহোম ৰজাই ১৭০৭ চনত ৰাজধানী গড়গাঁওৰ পৰা ৰংপুৰলৈ স্থানান্তৰ কৰিছিল?",
      [("Rudra Singha", "ৰুদ্ৰ সিংহ"), ("Siva Singha", "শিৱ সিংহ"),
       ("Sujinpha", "চুজিনফা"), ("Sulikpha", "চুলিকফা")], 0,
      "Rudra Singha shifted the Ahom capital from Garhgaon to Rangpur in 1707.",
      "ৰুদ্ৰ সিংহই ১৭০৭ চনত আহোম ৰাজধানী গড়গাঁওৰ পৰা ৰংপুৰলৈ স্থানান্তৰ কৰিছিল।",
      "Rudra_Singha"),
]
FRESH += [
    f("Construction of the Talatal Ghar at Rangpur was begun under which Ahom king?",
      "ৰংপুৰত তালাতল ঘৰৰ নিৰ্মাণ কোন আহোম ৰজাৰ ৰাজত্বত আৰম্ভ হৈছিল?",
      [("Rudra Singha", "ৰুদ্ৰ সিংহ"), ("Sukapha", "চুকাফা"),
       ("Sulikpha", "চুলিকফা"), ("Purandar Singha", "পুৰন্দৰ সিংহ")], 0,
      "Rudra Singha began the Talatal Ghar at Rangpur; Rajeswar Singha later added its brick structure and underground floors.",
      "ৰুদ্ৰ সিংহই ৰংপুৰত তালাতল ঘৰৰ নিৰ্মাণ আৰম্ভ কৰিছিল; পিছত ৰাজেশ্বৰ সিংহই ইয়াৰ ইটাৰ গঠন আৰু ভূগৰ্ভৰ মহলা যোগ কৰিছিল।",
      "Talatal_Ghar"),
    f("The Sivasagar tank was dug in 1733 by which Ahom queen?",
      "১৭৩৩ চনত শিৱসাগৰ পুখুৰী খন্দাইছিল কোন আহোম ৰাণীয়ে?",
      [("Ambika Devi", "অম্বিকা দেৱী"), ("Phuleswari", "ফুলেশ্বৰী"),
       ("Joymoti Konwari", "জয়মতী কোঁৱৰী"), ("Mula Gabharu", "মুলা গাভৰু")], 0,
      "Queen Ambika Devi dug the Sivasagar tank at Rangpur in 1733; the Siva Dol stands on its bank.",
      "ৰাণী অম্বিকা দেৱীয়ে ১৭৩৩ চনত ৰংপুৰত শিৱসাগৰ পুখুৰী খন্দাইছিল; ইয়াৰ পাৰত শিৱদ'ল আছে।",
      "Sivasagar"),
]
def place_correct(opts, correct, target):
    rest = [o for i, o in enumerate(opts) if i != correct]
    out = [None] * 4
    out[target] = opts[correct]
    for i in range(4):
        if i != target:
            out[i] = rest.pop(0)
    return out, target


def normalise(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def main():
    items = source_items() + FRESH
    seen = set()
    unique = []
    for item in items:
        key = normalise(item["q"]["en"])
        if key in seen:
            raise SystemExit("duplicate stem: " + item["q"]["en"])
        seen.add(key)
        unique.append(item)

    bank = []
    for i, item in enumerate(unique):
        opts = item["options"]
        correct = item["correct"]
        if len(opts) != 4 or not (0 <= correct < 4):
            raise SystemExit("bad options: " + item["q"]["en"])
        target = i % 4
        new_opts, new_correct = place_correct(opts, correct, target)
        bank.append({
            "id": f"assam-history-{i+1:03d}",
            "q": item["q"],
            "options": new_opts,
            "correct": new_correct,
            "explanation": item["explanation"],
            "source": item["source"],
        })

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "question-001.json"), "w", encoding="utf-8") as fh:
        json.dump(bank, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as fh:
        json.dump({"subcategory": "assam-history", "countOwnQuestions": True, "files": ["question-001.json"]}, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(f"wrote {len(bank)} questions")


if __name__ == "__main__":
    main()
