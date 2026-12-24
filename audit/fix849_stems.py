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


put(220,
    "The refinery of Indian Oil Corporation in Assam is at Dhaligaon in which district?",
    "অসমত ইণ্ডিয়ান অয়েল কৰ্পোৰেচনৰ শোধনাগাৰ ধলিগাঁৱত অৱস্থিত, কোন জিলাত?",
    "Bongaigaon", "বঙাইগাঁও",
    [("Dibrugarh", "ডিব্ৰুগড়"), ("Golaghat", "গোলাঘাট"), ("Sivasagar", "শিৱসাগৰ")],
    "The Bongaigaon refinery stands at Dhaligaon in Bongaigaon district of lower Assam, and it was merged into "
    "Indian Oil Corporation after the Bongaigaon Refinery and Petrochemicals period. Dibrugarh, Golaghat and "
    "Sivasagar have refineries or oil fields of their own, so the Dhaligaon unit is the Bongaigaon one.",
    "বঙাইগাঁও শোধনাগাৰ নামনি অসমৰ বঙাইগাঁও জিলাৰ ধলিগাঁৱত অৱস্থিত, আৰু বঙাইগাঁও শোধনাগাৰ আৰু পেট্ৰ'কেমিকেলছৰ পিছত "
    "ইণ্ডিয়ান অয়েল কৰ্পোৰেচনত অন্তৰ্ভুক্ত হয়। ডিব্ৰুগড়, গোলাঘাট আৰু শিৱসাগৰৰ নিজৰ শোধনাগাৰ বা তেলক্ষেত্ৰ আছে, "
    "সেয়ে ধলিগাঁৱৰ এককটো বঙাইগাঁৱৰ।")
put(221,
    "The oldest oil refinery of Assam, at Noonmati, is in which city?",
    "অসমৰ আটাইতকৈ পুৰণি তেল শোধনাগাৰ নুনমাটিত, কোন চহৰত?",
    "Guwahati", "গুৱাহাটী",
    [("Jorhat", "যোৰহাট"), ("Dibrugarh", "ডিব্ৰুগড়"), ("Tezpur", "তেজপুৰ")],
    "The Noonmati refinery, the first oil refinery of Assam, is in Guwahati and is run by Indian Oil Corporation. "
    "Jorhat and Dibrugarh are linked to the tea industry and to Digboi's oil history, while Tezpur is an "
    "administrative and cultural centre, so Noonmati belongs to Guwahati.",
    "অসমৰ প্ৰথম তেল শোধনাগাৰ নুনমাটিৰ শোধনাগাৰ গুৱাহাটীত অৱস্থিত আৰু ইণ্ডিয়ান অয়েল কৰ্পোৰেচনে পৰিচালনা কৰে। যোৰহাট "
    "আৰু ডিব্ৰুগড় চাহ উদ্যোগ আৰু ডিগবৈৰ তেল ইতিহাসৰ সৈতে জড়িত, তেজপুৰ প্ৰশাসনিক আৰু সাংস্কৃতিক কেন্দ্ৰ, সেয়ে "
    "নুনমাটি গুৱাহাটীৰ।")
put(222,
    "The Numaligarh refinery is located in which district?",
    "নুমলীগড় শোধনাগাৰ কোন জিলাত অৱস্থিত?",
    "Golaghat", "গোলাঘাট",
    [("Bongaigaon", "বঙাইগাঁও"), ("Dibrugarh", "ডিব্ৰুগড়"), ("Kamrup", "কামৰূপ")],
    "The Numaligarh refinery stands at Numaligarh in Golaghat district of upper Assam. Bongaigaon has its own "
    "refinery at Dhaligaon, Dibrugarh is a tea and oil town of upper Assam, and Kamrup holds the Guwahati "
    "refineries, so Numaligarh is the Golaghat one.",
    "নুমলীগড় শোধনাগাৰ উচ্চ অসমৰ গোলাঘাট জিলাৰ নুমলীগড়ত অৱস্থিত। বঙাইগাঁৱৰ ধলিগাঁৱত নিজৰ শোধনাগাৰ আছে, ডিব্ৰুগড় উচ্চ "
    "অসমৰ চাহ আৰু তেলৰ নগৰ, আৰু কামৰূপত গুৱাহাটীৰ শোধনাগাৰ আছে, সেয়ে নুমলীগড় গোলাঘাটৰ।")
put(261,
    "The medical college of the Barak valley is located in which town?",
    "বৰাক উপত্যাকাৰ চিকিৎসা মহাবিদ্যালয় কোন নগৰত অৱস্থিত?",
    "Silchar", "শিলচৰ",
    [("Jorhat", "যোৰহাট"), ("Tezpur", "তেজপুৰ"), ("Dibrugarh", "ডিব্ৰুগড়")],
    "Silchar Medical College, the medical college serving the Barak valley, is in Silchar, the main town of the "
    "valley. Jorhat, Tezpur and Dibrugarh all lie in the Brahmaputra valley and have their own colleges, so the "
    "Barak valley institution is the Silchar one.",
    "বৰাক উপত্যাকাৰ চিকিৎসা মহাবিদ্যালয় শিলচৰত অৱস্থিত, যি উপত্যকাখনৰ প্ৰধান নগৰ। যোৰহাট, তেজপুৰ আৰু ডিব্ৰুগড় "
    "ব্ৰহ্মপুত্ৰ উপত্যকাত আছে আৰু তেওঁলোকৰ নিজৰ মহাবিদ্যালয় আছে, সেয়ে বৰাক উপত্যকাৰ প্ৰতিষ্ঠান শিলচৰৰ।")
put(263,
    "The central university of Sonitpur district is located in which town?",
    "শোণিতপুৰ জিলাৰ কেন্দ্ৰীয় বিশ্ববিদ্যালয় কোন নগৰত অৱস্থিত?",
    "Tezpur", "তেজপুৰ",
    [("Jorhat", "যোৰহাট"), ("Silchar", "শিলচৰ"), ("Dibrugarh", "ডিব্ৰুগড়")],
    "Tezpur University, a central university, stands at Napaam in Sonitpur district near Tezpur town. Jorhat has "
    "Assam Agricultural University, Silchar has Assam University and Dibrugarh has Dibrugarh University, so the "
    "Sonitpur central university is the Tezpur one.",
    "কেন্দ্ৰীয় বিশ্ববিদ্যালয় তেজপুৰ বিশ্ববিদ্যালয় শোণিতপুৰ জিলাৰ নপামত তেজপুৰ নগৰৰ ওচৰত অৱস্থিত। যোৰহাটত অসম কৃষি "
    "বিশ্ববিদ্যালয়, শিলচৰত অসম বিশ্ববিদ্যালয় আৰু ডিব্ৰুগড়ত ডিব্ৰুগড় বিশ্ববিদ্যালয় আছে, সেয়ে শোণিতপুৰৰ কেন্দ্ৰীয় "
    "বিশ্ববিদ্যালয় তেজপুৰৰ।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('5 answer-in-stem rows rebuilt')
