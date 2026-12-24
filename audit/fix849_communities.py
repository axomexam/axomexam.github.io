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


# These nine rows all keyed "All Assamese communities" or "the Vaishnava community" against options
# like "only the Bodos", which is not a factual answer to a "which community" question.
put(313,
    "The Bihu dance is performed during which Assamese festival?",
    "বিহু নৃত্য কোন অসমীয়া উৎসৱত পৰিৱেশন কৰা হয়?",
    "Bohag Bihu", "বহাগ বিহু",
    [("Kati Bihu", "কাতি বিহু"), ("Magh Bihu", "মাঘ বিহু"), ("Bhogali Bihu", "ভোগালী বিহু")],
    "The Bihu dance is performed during Bohag Bihu, the spring festival that opens the Assamese year in the month "
    "of Bohag. Kati Bihu is marked by lamps at the paddy fields without dancing, Magh Bihu is the harvest feast "
    "and Bhogali is another name for Magh Bihu, so the dance belongs to Bohag Bihu.",
    "বিহু নৃত্য বহাগ বিহুত পৰিৱেশন কৰা হয়, যি বহাগ মাহত অসমীয়া বছৰ আৰম্ভ কৰা বসন্ত উৎসৱ। কাতি বিহুত ধাননি পথাৰত "
    "চাকি জ্বলোৱা হয়, নাচ নহয়, মাঘ বিহু শস্য চপোৱাৰ ভোজ আৰু ভোগালী মাঘ বিহুৰ আন নাম, সেয়ে নৃত্য বহাগ বিহুৰ।")
put(324,
    "Bihu songs are accompanied by which traditional Assamese drum?",
    "বিহু গীতত কোন পৰম্পৰাগত অসমীয়া ঢোল সংগত কৰে?",
    "the dhol", "ঢোল",
    [("the tabla", "তবলা"), ("the mridangam", "মৃদংগম"), ("the chenda", "চেণ্ডা")],
    "Bihu songs are accompanied by the dhol, a barrel-shaped drum played with sticks, along with the pepa, the "
    "gagana and the taal. The tabla is a Hindustani pair of drums, the mridangam belongs to Carnatic music and the "
    "chenda to Kerala's temple arts, so the dhol is the Bihu drum.",
    "বিহু গীতত ঢোলে সংগত কৰে, যি লাঠিৰে বজোৱা পিপাৰ আকৃতিৰ ঢোল, লগতে পেপা, গগনা আৰু তাল। তবলা হিন্দুস্থানী ঢোলৰ "
    "যোৰ, মৃদংগম কৰ্ণাটকী সংগীতৰ আৰু চেণ্ডা কেৰালাৰ মন্দিৰ কলাৰ, সেয়ে ঢোল বিহুৰ বাদ্য।")
put(325,
    "Which weaving village of Assam is called the Manchester of the East?",
    "অসমৰ কোন বোৱা গাঁওখন পূবৰ মাঞ্চেষ্টাৰ বুলি জনা যায়?",
    "Sualkuchi", "শুৱালকুছি",
    [("Majuli", "মাজুলী"), ("Hajo", "হাজো"), ("Barpeta", "বৰপেটা")],
    "Sualkuchi, a weaving village in Kamrup district on the north bank of the Brahmaputra, is called the "
    "Manchester of the East for its silk and handloom production. Majuli is an island of sattras, Hajo a "
    "pilgrimage centre and Barpeta a town of sattras and the raas festival, so the weaving village is Sualkuchi.",
    "ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰত কামৰূপ জিলাৰ শুৱালকুছি এখন বোৱা গাঁও, যাক ৰেচম আৰু হাতেৰে বোৱা কাপোৰ উৎপাদনৰ বাবে পূবৰ "
    "মাঞ্চেষ্টাৰ বুলি কোৱা হয়। মাজুলী সত্ৰৰ দ্বীপ, হাজো তীৰ্থস্থান আৰু বৰপেটা সত্ৰ আৰু ৰাস উৎসৱৰ নগৰ, সেয়ে বোৱা "
    "গাঁওখন শুৱালকুছি।")
put(326,
    "Sualkuchi, the silk weaving village of Assam, lies in which district?",
    "অসমৰ ৰেচম বোৱা গাঁও শুৱালকুছি কোন জিলাত অৱস্থিত?",
    "Kamrup", "কামৰূপ",
    [("Golaghat", "গোলাঘাট"), ("Dibrugarh", "ডিব্ৰুগড়"), ("Cachar", "কাছাৰ")],
    "Sualkuchi lies in Kamrup district on the north bank of the Brahmaputra near Guwahati, and its weavers produce "
    "muga, pat and eri silk. Golaghat and Dibrugarh are tea and oil districts of upper Assam and Cachar covers "
    "the Barak valley, so the silk village is in Kamrup.",
    "শুৱালকুছি গুৱাহাটীৰ ওচৰত ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰত কামৰূপ জিলাত অৱস্থিত, আৰু ইয়াৰ বোৱনিয়ে মুগা, পাট আৰু এৰী ৰেচম "
    "উৎপাদন কৰে। গোলাঘাট আৰু ডিব্ৰুগড় উচ্চ অসমৰ চাহ আৰু তেলৰ জিলা আৰু কাছাৰে বৰাক উপত্যাকা সামৰে, সেয়ে ৰেচম "
    "গাঁওখন কামৰূপত।")
put(327,
    "Which Assam silk is called golden silk and holds a GI tag?",
    "কোন অসমৰ ৰেচমক সোণালী ৰেচম বুলি কোৱা হয় আৰু ইয়াৰ জি আই টেগ আছে?",
    "Muga silk", "মুগা ৰেচম",
    [("Eri silk", "এৰী ৰেচম"), ("Pat silk", "পাট ৰেচম"), ("Tasar silk", "তছৰ ৰেচম")],
    "Muga silk, produced by the Antheraea assamensis worm that feeds on som and sualu leaves, has a natural "
    "golden colour and holds a Geographical Indication tag for Assam. Eri and pat are the other Assam silks, and "
    "tasar is produced in other states, so golden silk is muga.",
    "মুগা ৰেচম অণ্ঠেৰিয়া অসমেন্সিছ পোকৰ পৰা হয়, যি পোকাই সোম আৰু শুৱালু পাতে খায়, ইয়াৰ স্বাভাৱিক সোণালী ৰং আছে "
    "আৰু অসমৰ বাবে ভৌগোলিক সংকেত (জি আই) টেগ আছে। এৰী আৰু পাট অসমৰ আন ৰেচম, আৰু তছৰ আন ৰাজ্যত হয়, সেয়ে সোণালী "
    "ৰেচম মুগা।")
put(328,
    "Which Assam silk is called ahimsa silk because the worm is not killed?",
    "কোন অসমৰ ৰেচমক অহিংসা ৰেচম বুলি কোৱা হয়, কাৰণ পোকটো মৰা নহয়?",
    "Eri silk", "এৰী ৰেচম",
    [("Muga silk", "মুগা ৰেচম"), ("Pat silk", "পাট ৰেচম"), ("Mulberry silk", "নুনি ৰেচম")],
    "Eri silk is called ahimsa silk because the cocoon is spun after the worm has left it, so the worm is not "
    "killed, and it is produced widely in Assam. Muga and pat cocoons are reeled with the worm inside, and "
    "mulberry silk is the mulberry-fed silk of other states, so ahimsa silk is eri.",
    "এৰী ৰেচমক অহিংসা ৰেচম বুলি কোৱা হয় কাৰণ পোকটো ওলাই যোৱাৰ পিছত গুটিটো কটা হয়, সেয়ে পোকটো মৰা নহয়, আৰু ই "
    "অসমত বহুলভাৱে উৎপাদিত হয়। মুগা আৰু পাটৰ গুটিত পোক ভিতৰতে থাকি সূতা কঢ়া হয়, আৰু নুনি ৰেচম আন ৰাজ্যৰ "
    "নুনি-খোৱা ৰেচম, সেয়ে অহিংসা ৰেচম এৰী।")
put(329,
    "The pat silk of Assam is woven mainly in which district?",
    "অসমৰ পাট ৰেচম মূলতঃ কোন জিলাত বোৱা হয়?",
    "Kamrup", "কামৰূপ",
    [("Sivasagar", "শিৱসাগৰ"), ("Karbi Anglong", "কাৰ্বি আংলং"), ("Dhubri", "ধুবুৰী")],
    "Pat silk, the white silk used in the mekhela chador, is woven mainly in Kamrup district around Sualkuchi. "
    "Sivasagar is known for its Ahom monuments, Karbi Anglong for its hills and Dhubri for its river port, so the "
    "pat weaving belt is Kamrup.",
    "মেখেলা চাদৰত ব্যৱহৃত বগা ৰেচম পাট মূলতঃ শুৱালকুছিৰ আশে-পাশে কামৰূপ জিলাত বোৱা হয়। শিৱসাগৰ আহোম স্মৃতিচিহ্নৰ, "
    "কাৰ্বি আংলং পাহাৰৰ আৰু ধুবুৰী নদী বন্দৰৰ বাবে জনাজাত, সেয়ে পাট বোৱা অঞ্চল কামৰূপ।")
put(330,
    "The gamosa, a symbol of Assamese identity, is what kind of object?",
    "গামোচা, অসমীয়া পৰিচয়ৰ প্ৰতীক, কি ধৰণৰ বস্তু?",
    "a woven cloth", "বোৱা কাপোৰ",
    [("a metal ornament", "ধাতুৰ অলংকাৰ"), ("a clay pot", "মাটিৰ পাত্ৰ"), ("a bamboo basket", "বাঁহৰ টোকা")],
    "The gamosa is a woven cotton cloth, usually white with a red border and woven motifs, offered as a mark of "
    "respect and worn round the neck or head. Metal ornaments, clay pots and bamboo baskets are other Assamese "
    "crafts, so the gamosa is a woven cloth.",
    "গামোচা বোৱা কপাহী কাপোৰ, সাধাৰণতে বগা, ৰঙা পাৰি আৰু বোৱা নক্সাসহ, যি সন্মানৰ চিন হিচাপে আগবঢ়োৱা হয় আৰু ডিঙি "
    "বা মূৰত মেৰিয়াই লোৱা হয়। ধাতুৰ অলংকাৰ, মাটিৰ পাত্ৰ আৰু বাঁহৰ টোকা অসমৰ আন শিল্প, সেয়ে গামোচা বোৱা কাপোৰ।")
put(331,
    "The japi is a traditional Assamese what?",
    "জাপি অসমৰ পৰম্পৰাগত কি?",
    "a bamboo hat", "বাঁহৰ টুপী",
    [("a drum", "ঢোল"), ("a boat", "নাও"), ("a lamp", "চাকি")],
    "The japi is a traditional Assamese hat woven from bamboo and palm leaves, worn by farmers and dancers and "
    "given as a mark of respect. The drum, the boat and the lamp are other everyday Assamese objects, so the japi "
    "is a bamboo hat.",
    "জাপি বাঁহ আৰু তাল পাতৰ পৰা বোৱা পৰম্পৰাগত অসমীয়া টুপী, যি কৃষক আৰু নৃত্যশিল্পীয়ে পিন্ধে আৰু সন্মানৰ চিন "
    "হিচাপে দিয়া হয়। ঢোল, নাও আৰু চাকি অসমৰ আন প্ৰতিদিনৰ বস্তু, সেয়ে জাপি বাঁহৰ টুপী।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('9 non-answer rows rebuilt as specific facts')
