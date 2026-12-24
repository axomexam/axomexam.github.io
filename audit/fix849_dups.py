import json

P = 'data/exams/adre-grade-3/history/assam-history/assam-history-modern/question-001.json'
d = json.load(open(P, encoding='utf8'))


def D(en, as_):
    return {'en': en, 'as': as_}


def put(i, stem, stem_as, key, key_as, others, exp, exp_as):
    q = d[i]
    idx = q['correct']
    rest = [D(a, b) for a, b in others]
    q['q'] = D(stem, stem_as)
    q['options'] = rest[:idx] + [D(key, key_as)] + rest[idx:]
    q['correct'] = idx
    q['explanation'] = D(exp, exp_as)


# ---- duplicate rows rebuilt on facts the file did not ask ----
put(89,
    "In which year was Gopinath Bordoloi awarded the Bharat Ratna?",
    "গোপীনাথ বৰদলৈক কোন বছৰত ভাৰত ৰত্ন প্ৰদান কৰা হৈছিল?",
    "1999", "1999",
    [("1950", "1950"), ("1971", "1971"), ("1985", "1985")],
    "Gopinath Bordoloi was awarded the Bharat Ratna in 1999, decades after his death, for his role in public "
    "affairs and for keeping Assam within India at partition. 1950 is the year he died, while 1971 and 1985 are "
    "years of later Assam events, so 1999 is the award year.",
    "গোপীনাথ বৰদলৈক মৃত্যুৰ বহু দশক পিছত 1999 চনত ৰাজহুৱা জীৱনৰ অৱদান আৰু বিভাজনৰ সময়ত অসমক ভাৰতৰ ভিতৰত ৰখাৰ বাবে "
    "ভাৰত ৰত্ন প্ৰদান কৰা হয়। 1950 তেওঁৰ মৃত্যুৰ বছৰ, 1971 আৰু 1985 পিছৰ অসমৰ ঘটনাৰ বছৰ, সেয়ে 1999 প্ৰদানৰ বছৰ।")
put(108,
    "Which Assamese leader served as Chief Minister of Assam from 1950 to 1957?",
    "কোন অসমীয়া নেতাই 1950 ৰ পৰা 1957 লৈ অসমৰ মুখ্যমন্ত্ৰী আছিল?",
    "Bishnuram Medhi", "বিষ্ণুৰাম মেধি",
    [("Gopinath Bordoloi", "গোপীনাথ বৰদলৈ"), ("Bimala Prasad Chaliha", "বিমলা প্ৰসাদ চালিহা"),
     ("Sarat Chandra Sinha", "সৰৎ চন্দ্ৰ সিংহ")],
    "Bishnuram Medhi held the office of Chief Minister of Assam from 1950 to 1957, after Gopinath Bordoloi, and "
    "his term saw the start of planned development in the state. Bordoloi held office before him, Chaliha from "
    "1957 and Sarat Chandra Sinha later, so the 1950-1957 term is Medhi's.",
    "বিষ্ণুৰাম মেধিয়ে গোপীনাথ বৰদলৈৰ পিছত 1950 ৰ পৰা 1957 লৈ অসমৰ মুখ্যমন্ত্ৰী পদত আছিল, আৰু তেওঁৰ কালত ৰাজ্যত "
    "পৰিকল্পিত উন্নয়ন আৰম্ভ হয়। বৰদলৈ তেওঁৰ আগতে, চালিহা 1957 ৰ পৰা আৰু সৰৎ চন্দ্ৰ সিংহ পিছত আছিল, সেয়ে "
    "1950-1957 কাৰ্যকাল মেধিৰ।")
put(109,
    "The 1960 language movement in Assam protested against which decision?",
    "1960 চনৰ অসম ভাষা আন্দোলনে কোন সিদ্ধান্তৰ বিৰুদ্ধে প্ৰতিবাদ কৰিছিল?",
    "making Assamese the sole official language of the state",
    "অসমীয়াক ৰাজ্যৰ একমাত্ৰ চৰকাৰী ভাষা কৰা",
    [("making English the official language", "ইংৰাজীক চৰকাৰী ভাষা কৰা"),
     ("merging Assam with Bengal", "অসমক বংগৰ সৈতে চামিল কৰা"),
     ("shifting the capital from Shillong", "ৰাজধানী শ্বিলঙৰ পৰা স্থানান্তৰ কৰা")],
    "The language movement of 1960 in Assam arose against the move to make Assamese the sole official language of "
    "the state, and it was strongest in the Barak valley and in the tribal districts. English, a merger with "
    "Bengal and the capital shift were not the issue of that agitation, so the official-language decision is the "
    "answer.",
    "1960 চনৰ অসম ভাষা আন্দোলন অসমীয়াক ৰাজ্যৰ একমাত্ৰ চৰকাৰী ভাষা কৰাৰ প্ৰস্তাৱৰ বিৰুদ্ধে গঢ় লৈ উঠিছিল, আৰু ই বৰাক "
    "উপত্যকা আৰু জনজাতীয় জিলাবোৰত সৰ্বাধিক প্ৰবল আছিল। ইংৰাজী, বংগৰ সৈতে চামিল আৰু ৰাজধানী স্থানান্তৰ সেই "
    "আন্দোলনৰ বিষয় নাছিল, সেয়ে চৰকাৰী ভাষাৰ সিদ্ধান্ত শুদ্ধ।")
put(148,
    "The Assam Accord was signed in which year?",
    "অসম চুক্তি কোন বছৰত স্বাক্ষৰিত হৈছিল?",
    "1985", "1985",
    [("1971", "1971"), ("1966", "1966"), ("1990", "1990")],
    "The Assam Accord was signed in 1985, ending the six-year anti-foreigners agitation, and it fixed 1971 as the "
    "cut-off year for detecting and deleting foreigners from the electoral rolls. 1971 is the cut-off date inside "
    "the Accord, while 1966 and 1990 are years of other Assam events, so the Accord year is 1985.",
    "অসম চুক্তি 1985 চনত স্বাক্ষৰিত হয়, যিয়ে ছবছৰীয়া বিদেশী বিৰোধী আন্দোলনৰ অন্ত পেলায়, আৰু ভোটাৰ তালিকাৰ পৰা "
    "বিদেশী চিনাক্ত কৰি বাদ দিয়াৰ কাট-অফ বছৰ 1971 নিৰ্ধাৰণ কৰে। 1971 চুক্তিৰ ভিতৰৰ কাট-অফ তাৰিখ, 1966 আৰু 1990 "
    "অসমৰ আন ঘটনাৰ বছৰ, সেয়ে চুক্তিৰ বছৰ 1985।")
put(268,
    "Which Assamese leader became Chief Minister after the Assam Accord of 1985?",
    "1985 চনৰ অসম চুক্তিৰ পিছত কোন অসমীয়া নেতা মুখ্যমন্ত্ৰী হৈছিল?",
    "Prafulla Kumar Mahanta", "প্ৰফুল্ল কুমাৰ মহন্ত",
    [("Hiteswar Saikia", "হিতেশ্বৰ শইকীয়া"), ("Bimala Prasad Chaliha", "বিমলা প্ৰসাদ চালিহা"),
     ("Sarat Chandra Sinha", "সৰৎ চন্দ্ৰ সিংহ")],
    "Prafulla Kumar Mahanta became Chief Minister in 1985, when the Asom Gana Parishad formed the government after "
    "the Assam Accord, and he was then the youngest chief minister of the state. Hiteswar Saikia and Sarat "
    "Chandra Sinha belonged to the Congress line of chief ministers, so the post-Accord government was Mahanta's.",
    "প্ৰফুল্ল কুমাৰ মহন্ত 1985 চনত মুখ্যমন্ত্ৰী হয়, যেতিয়া অসম চুক্তিৰ পিছত অসম গণ পৰিষদে চৰকাৰ গঠন কৰে, আৰু তেতিয়া "
    "তেওঁ ৰাজ্যৰ আটাইতকৈ কম বয়সীয়া মুখ্যমন্ত্ৰী আছিল। হিতেশ্বৰ শইকীয়া আৰু সৰৎ চন্দ্ৰ সিংহ কংগ্ৰেছৰ মুখ্যমন্ত্ৰী "
    "শাৰীৰ, সেয়ে চুক্তিৰ পিছৰ চৰকাৰ মহন্তৰ।")
put(269,
    "Assam's capital was shifted from Shillong to Dispur in which year?",
    "অসমৰ ৰাজধানী শ্বিলঙৰ পৰা দিছপুৰলৈ কোন বছৰত স্থানান্তৰিত হয়?",
    "1973", "1973",
    [("1960", "1960"), ("1985", "1985"), ("1947", "1947")],
    "Dispur, a locality of Guwahati, became the capital of Assam in 1973, when the state capital was shifted from "
    "Shillong after Meghalaya was carved out as a separate state. 1960 belongs to the language movement, 1985 to "
    "the Assam Accord and 1947 to independence, so the capital shift is 1973.",
    "গুৱাহাটীৰ দিছপুৰ 1973 চনত অসমৰ ৰাজধানী হয়, যেতিয়া মেঘালয় সুকীয়া ৰাজ্য হিচাপে গঠন হোৱাৰ পিছত ৰাজধানী শ্বিলঙৰ "
    "পৰা স্থানান্তৰিত হয়। 1960 ভাষা আন্দোলনৰ, 1985 অসম চুক্তিৰ আৰু 1947 স্বাধীনতাৰ, সেয়ে ৰাজধানী স্থানান্তৰ 1973।")
put(297,
    "Dibrugarh University is located in which town?",
    "ডিব্ৰুগড় বিশ্ববিদ্যালয় কোন নগৰত অৱস্থিত?",
    "Dibrugarh", "ডিব্ৰুগড়",
    [("Jorhat", "যোৰহাট"), ("Silchar", "শিলচৰ"), ("Tezpur", "তেজপুৰ")],
    "Dibrugarh University is in Dibrugarh, the tea town of upper Assam on the Brahmaputra. Jorhat has Assam "
    "Agricultural University, Silchar has Assam University and Tezpur has Tezpur University, so Dibrugarh "
    "University belongs to Dibrugarh.",
    "ডিব্ৰুগড় বিশ্ববিদ্যালয় ডিব্ৰুগড়ত অৱস্থিত, যি ব্ৰহ্মপুত্ৰৰ পাৰত উচ্চ অসমৰ চাহ নগৰ। যোৰহাটত অসম কৃষি বিশ্ববিদ্যালয়, "
    "শিলচৰত অসম বিশ্ববিদ্যালয় আৰু তেজপুৰত তেজপুৰ বিশ্ববিদ্যালয় আছে, সেয়ে ডিব্ৰুগড় বিশ্ববিদ্যালয় ডিব্ৰুগড়ৰ।")
put(298,
    "The tea gardens of the Barak valley lie around which town?",
    "বৰাক উপত্যাকাৰ চাহ বাগিচা কোন নগৰৰ চাৰিওফালে আছে?",
    "Silchar", "শিলচৰ",
    [("Jorhat", "যোৰহাট"), ("Dibrugarh", "ডিব্ৰুগড়"), ("Tezpur", "তেজপুৰ")],
    "The tea gardens of the Barak valley are spread around Silchar, the main town of that valley, though the "
    "Brahmaputra valley districts of Jorhat, Dibrugarh and Tezpur are the larger tea areas of the state. Since "
    "the question asks about the Barak valley, Silchar is the answer.",
    "বৰাক উপত্যাকাৰ চাহ বাগিচা শিলচৰৰ চাৰিওফালে বিস্তৃত, যি উপত্যকাখনৰ প্ৰধান নগৰ, যদিও যোৰহাট, ডিব্ৰুগড় আৰু তেজপুৰ "
    "ব্ৰহ্মপুত্ৰ উপত্যকাৰ ডাঙৰ চাহ অঞ্চল। প্ৰশ্নই বৰাক উপত্যকাৰ কথা সোধা বাবে শিলচৰ শুদ্ধ।")
put(335,
    "The Umananda temple stands on an island in the Brahmaputra at which city?",
    "উমানন্দ মন্দিৰ ব্ৰহ্মপুত্ৰৰ এখন দ্বীপত অৱস্থিত, কোন চহৰত?",
    "Guwahati", "গুৱাহাটী",
    [("Jorhat", "যোৰহাট"), ("Dibrugarh", "ডিব্ৰুগড়"), ("Tezpur", "তেজপুৰ")],
    "The Umananda temple stands on Peacock island in the Brahmaputra at Guwahati and is reached by boat from the "
    "Kachari ghat. Jorhat, Dibrugarh and Tezpur have their own river fronts but no Umananda temple, so the island "
    "shrine belongs to Guwahati.",
    "উমানন্দ মন্দিৰ গুৱাহাটীত ব্ৰহ্মপুত্ৰৰ ময়ূৰ দ্বীপত অৱস্থিত আৰু কচাৰী ঘাটৰ পৰা নাৱেৰে তাত উপনীত হয়। যোৰহাট, "
    "ডিব্ৰুগড় আৰু তেজপুৰৰ নিজৰ নদীপাৰ আছে কিন্তু উমানন্দ মন্দিৰ নাই, সেয়ে দ্বীপৰ মন্দিৰ গুৱাহাটীৰ।")
put(347,
    "The sattras of Majuli follow the tradition of which saint?",
    "মাজুলীৰ সত্ৰসমূহে কোন মহাপুৰুষৰ পৰম্পৰা অনুসৰণ কৰে?",
    "Srimanta Sankardeva", "শ্ৰীমন্ত শংকৰদেৱ",
    [("Madhavdev alone", "কেৱল মাধৱদেৱ"), ("Chaitanya Mahaprabhu", "চৈতন্য মহাপ্ৰভু"),
     ("Basavanna", "বসৱন্ন")],
    "The sattras of Majuli, the island in the Brahmaputra, follow the Ekasarana tradition of Srimanta Sankardeva "
    "and his successor Madhavdev, and they remain the centre of Vaishnava culture in Assam. Chaitanya and "
    "Basavanna belonged to other traditions, so Sankardeva is the saint whose tradition the sattras follow.",
    "ব্ৰহ্মপুত্ৰৰ দ্বীপ মাজুলীৰ সত্ৰসমূহে শ্ৰীমন্ত শংকৰদেৱ আৰু তেওঁৰ উত্তৰাধিকাৰী মাধৱদেৱৰ একশৰণ পৰম্পৰা অনুসৰণ কৰে, "
    "আৰু সেয়া অসমৰ বৈষ্ণৱ সংস্কৃতিৰ কেন্দ্ৰ হৈ আছে। চৈতন্য আৰু বসৱন্ন আন পৰম্পৰাৰ, সেয়ে সত্ৰই শংকৰদেৱৰ পৰম্পৰা মানে।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('10 duplicate rows rebuilt')
