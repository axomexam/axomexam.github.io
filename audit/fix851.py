import json

P = 'data/exams/adre-grade-3/history/indian-history/indian-history-medieval/question-001.json'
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


# ---- answer printed in the stem ----
put(119,
    "The Muzaffarid dynasty ruled which Sultanate of western India?",
    "মুজাফ্ফৰী বংশই পশ্চিম ভাৰতৰ কোন চুলতানী শাসন কৰিছিল?",
    "the Gujarat Sultanate", "গুজৰাট চুলতানী",
    [("the Malwa Sultanate", "মালৱা চুলতানী"), ("the Jaunpur Sultanate", "জৌনপুৰ চুলতানী"),
     ("the Bahmani Sultanate", "বাহমনী চুলতানী")],
    "The Muzaffarid dynasty ruled the Gujarat Sultanate, founded when Zafar Khan, a governor under the Delhi "
    "Sultanate, made himself independent in 1407. Malwa, Jaunpur and the Bahmani kingdom had their own dynasties, "
    "so the Muzaffarid line is the Gujarat one.",
    "মুজাফ্ফৰী বংশই গুজৰাট চুলতানী শাসন কৰিছিল, যি 1407 চনত দিল্লী চুলতানীৰ অধীনৰ গৱৰ্ণৰ জাফৰ খানে স্বাধীনতা "
    "ঘোষণা কৰি প্ৰতিষ্ঠা কৰে। মালৱা, জৌনপুৰ আৰু বাহমনী ৰাজ্যৰ নিজৰ ৰাজবংশ আছিল, সেয়ে মুজাফ্ফৰী শাৰী গুজৰাটৰ।")
put(123,
    "The Sharqi dynasty ruled which Sultanate from 1394?",
    "শ্বৰকী বংশই 1394 চনৰ পৰা কোন চুলতানী শাসন কৰিছিল?",
    "the Jaunpur Sultanate", "জৌনপুৰ চুলতানী",
    [("the Bengal Sultanate", "বংগ চুলতানী"), ("the Gujarat Sultanate", "গুজৰাট চুলতানী"),
     ("the Malwa Sultanate", "মালৱা চুলতানী")],
    "The Sharqi dynasty ruled the Jaunpur Sultanate from 1394, when Malik Sarwar, a noble of the Delhi Sultanate, "
    "established himself in the east. Bengal, Gujarat and Malwa were separate Sultanates with their own houses, "
    "so the Sharqi line is the Jaunpur one.",
    "শ্বৰকী বংশই 1394 চনৰ পৰা জৌনপুৰ চুলতানী শাসন কৰিছিল, যেতিয়া দিল্লী চুলতানীৰ অভিজাত মালিক চৰৱাৰে পূবত নিজৰ "
    "শাসন প্ৰতিষ্ঠা কৰে। বংগ, গুজৰাট আৰু মালৱা নিজৰ ৰাজবংশৰ সৈতে সুকীয়া চুলতানী আছিল, সেয়ে শ্বৰকী শাৰী জৌনপুৰৰ।")
put(199,
    "Which Mughal emperor wrote an autobiography in the Chagatai Turkic language?",
    "কোন মোগল সম্ৰাটে চাগতাই তুৰ্কী ভাষাত আত্মজীৱনী লিখিছিল?",
    "Babur", "বাবৰ",
    [("Humayun", "হুমায়ুন"), ("Akbar", "আকবৰ"), ("Jahangir", "জাহাংগীৰ")],
    "Babur wrote his memoirs in Chagatai Turkic, and the work is known as the Baburnama; it describes his campaigns "
    "from Fergana to Hindustan. Humayun, Akbar and Jahangir came later, and Jahangir wrote his own memoirs in "
    "Persian, so the Chagatai autobiography is Babur's.",
    "বাবৰে তেওঁৰ আত্মজীৱনী চাগতাই তুৰ্কী ভাষাত লিখিছিল, যি বাবুৰনামা নামে জনা যায়; ই ফাৰ্গানা তথা হিন্দুস্তানলৈ "
    "তেওঁৰ অভিযানৰ বৰ্ণনা দিয়ে। হুমায়ুন, আকবৰ আৰু জাহাংগীৰ পিছত আহিছিল, আৰু জাহাংগীৰে পাৰ্চীত নিজৰ আত্মজীৱনী "
    "লিখিছিল, সেয়ে চাগতাই আত্মজীৱনী বাবৰৰ।")
put(238,
    "Which Mughal emperor's memoirs record his daily life and are known as the Tuzuk?",
    "কোন মোগল সম্ৰাটৰ স্মৃতিগ্ৰন্থই তেওঁৰ দৈনন্দিন জীৱন লিপিবদ্ধ কৰে আৰু তুজুক নামে জনা যায়?",
    "Jahangir", "জাহাংগীৰ",
    [("Babur", "বাবৰ"), ("Akbar", "আকবৰ"), ("Shah Jahan", "শাহজাহান")],
    "Jahangir's memoirs, the Tuzuk-i-Jahangiri, record his daily life, his interest in painting and nature and "
    "his administration. Babur wrote the Baburnama in Chagatai Turkic, Akbar left no autobiography and Shah Jahan "
    "none either, so the Tuzuk belongs to Jahangir.",
    "জাহাংগীৰৰ স্মৃতিগ্ৰন্থ তুজুক-ই-জাহাংগীৰীয়ে তেওঁৰ দৈনন্দিন জীৱন, চিত্ৰ আৰু প্ৰকৃতিৰ প্ৰতি আগ্ৰহ আৰু শাসন "
    "লিপিবদ্ধ কৰে। বাবৰে বাবুৰনামা চাগতাই তুৰ্কীত লিখিছিল, আকবৰে আত্মজীৱনী লিখা নাই আৰু শাহজাহানো নাই, সেয়ে তুজুক "
    "জাহাংগীৰৰ।")

# ---- duplicate rows rebuilt on fresh facts ----
put(41,
    "Which Sultan adopted the title 'Sikander-i-Sani', the second Alexander?",
    "কোন চুলতানে 'সিকন্দৰ-ই-চানী' অৰ্থাৎ দ্বিতীয় আলেকজেণ্ডাৰ উপাধি লৈছিল?",
    "Alauddin Khilji", "আলাউদ্দিন খিলজী",
    [("Balban", "বালবন"), ("Iltutmish", "ইলতুতমিশ"), ("Firoz Shah Tughlaq", "ফিৰোজ শাহ তুঘলক")],
    "Alauddin Khilji took the title Sikander-i-Sani, the second Alexander, after his Deccan and Mongol campaigns, "
    "and his market regulations were part of the same bid for a vast empire. Balban, Iltutmish and Firoz Shah "
    "Tughlaq used other titles, so the second Alexander is Alauddin.",
    "আলাউদ্দিন খিলজীয়ে দাক্ষিণাত্য আৰু মঙ্গোল অভিযানৰ পিছত সিকন্দৰ-ই-চানী, অৰ্থাৎ দ্বিতীয় আলেকজেণ্ডাৰ উপাধি লৈছিল, "
    "আৰু তেওঁৰ বজাৰ নিয়ন্ত্ৰণ একে বিশাল সাম্ৰাজ্যৰ প্ৰয়াসৰ অংশ আছিল। বালবন, ইলতুতমিশ আৰু ফিৰোজ শাহ তুঘলকে আন "
    "উপাধি ব্যৱহাৰ কৰিছিল, সেয়ে দ্বিতীয় আলেকজেণ্ডাৰ আলাউদ্দিন।")
put(44,
    "Which Sultan built the Hauz Khas reservoir in Delhi?",
    "কোন চুলতানে দিল্লীত হৌজ খাছ জলাশয় নিৰ্মাণ কৰিছিল?",
    "Alauddin Khilji", "আলাউদ্দিন খিলজী",
    [("Balban", "বালবন"), ("Iltutmish", "ইলতুতমিশ"), ("Firoz Shah Tughlaq", "ফিৰোজ শাহ তুঘলক")],
    "Alauddin Khilji built the Hauz Khas reservoir to supply water to the new city of Siri, and the madrasa "
    "beside it came up later. Balban and Iltutmish ruled earlier and Firoz Shah Tughlaq built canals instead, so "
    "the Hauz Khas tank is Alauddin's.",
    "আলাউদ্দিন খিলজীয়ে চিৰি নামৰ নতুন নগৰলৈ পানী যোগানৰ বাবে হৌজ খাছ জলাশয় নিৰ্মাণ কৰিছিল, আৰু ইয়াৰ কাষৰ "
    "মাদ্ৰাছা পিছত উঠে। বালবন আৰু ইলতুতমিশ আগতে ৰাজত্ব কৰিছিল আৰু ফিৰোজ শাহ তুঘলকে নিয়ৰা বনাইছিল, সেয়ে হৌজ খাছ "
    "আলাউদ্দিনৰ।")
put(72,
    "Which Sultan introduced the silver tanka and the copper jital coins?",
    "কোন চুলতানে ৰূপৰ টঙ্কা আৰু তামৰ জিতল মুদ্ৰা প্ৰৱৰ্তন কৰিছিল?",
    "Iltutmish", "ইলতুতমিশ",
    [("Balban", "বালবন"), ("Alauddin Khilji", "আলাউদ্দিন খিলজী"), ("Razia Sultan", "ৰাজিয়া চুলতান")],
    "Iltutmish introduced the silver tanka and the copper jital, a coinage that remained the base of the Delhi "
    "Sultanate's money for long after him. Balban and Alauddin ruled later and Razia after Iltutmish, so the "
    "tanka and jital are his.",
    "ইলতুতমিশে ৰূপৰ টঙ্কা আৰু তামৰ জিতল প্ৰৱৰ্তন কৰিছিল, যি মুদ্ৰা দিল্লী চুলতানীৰ বিত্তৰ ভিত্তি হিচাপে বহু দিন "
    "থাকি গৈছিল। বালবন আৰু আলাউদ্দিন পিছত আৰু ৰাজিয়া ইলতুতমিশৰ পিছত ৰাজত্ব কৰিছিল, সেয়ে টঙ্কা আৰু জিতল তেওঁৰ।")
put(223,
    "The Ain-i-Akbari, the detailed record of the Mughal administration, was compiled in which emperor's reign?",
    "মোগল প্ৰশাসনৰ সবিশেষ লিপি আইন-ই-আকবৰী কোন সম্ৰাটৰ ৰাজত্বত সংকলিত হৈছিল?",
    "Akbar", "আকবৰ",
    [("Jahangir", "জাহাংগীৰ"), ("Shah Jahan", "শাহজাহান"), ("Aurangzeb", "ঔৰংগজেৱ")],
    "The Ain-i-Akbari, the third volume of the Akbarnama by Abul Fazl, records the administration, revenue and "
    "statistics of Akbar's empire. Jahangir, Shah Jahan and Aurangzeb ruled after him, so the record of the "
    "administration belongs to Akbar's reign.",
    "আবুল ফজলে লিখা আকবৰনামাৰ তৃতীয় খণ্ড আইন-ই-আকবৰীত আকবৰৰ সাম্ৰাজ্যৰ প্ৰশাসন, ৰাজহ আৰু পৰিসংখ্যা লিপিবদ্ধ আছে। "
    "জাহাংগীৰ, শাহজাহান আৰু ঔৰংগজেৱ তেওঁৰ পিছত ৰাজত্ব কৰিছিল, সেয়ে প্ৰশাসনৰ লিপি আকবৰৰ ৰাজত্বৰ।")
put(8,
    "Which Sultan's son Muhammad Khan died fighting the Mongols?",
    "কোন চুলতানৰ পুত্ৰ মহম্মদ খানে মঙ্গোলৰ সৈতে যুঁজি মৃত্যুবৰণ কৰিছিল?",
    "Balban", "বালবন",
    [("Iltutmish", "ইলতুতমিশ"), ("Alauddin Khilji", "আলাউদ্দিন খিলজী"), ("Firoz Shah Tughlaq", "ফিৰোজ শাহ তুঘলক")],
    "Balban's son Muhammad Khan, the heir he had trained for the throne, was killed in 1285 while fighting a "
    "Mongol force, and the blow left Balban without the successor he had prepared. Iltutmish, Alauddin and Firoz "
    "Shah lost sons in other circumstances, so this death is Balban's.",
    "বালবনৰ পুত্ৰ মহম্মদ খান, যাক তেওঁ সিংহাসনৰ বাবে প্ৰস্তুত কৰিছিল, 1285 চনত মঙ্গোল বাহিনীৰ সৈতে যুঁজি নিহত হয়, "
    "আৰু এই আঘাতে বালবনক প্ৰস্তুত কৰা উত্তৰাধিকাৰীৰ পৰা বঞ্চিত কৰে। ইলতুতমিশ, আলাউদ্দিন আৰু ফিৰোজ শাহে আন "
    "পৰিস্থিতিত পুত্ৰ হেৰুৱাইছিল, সেয়ে এই মৃত্যু বালবনৰ।")
put(70,
    "Who was the first woman to rule Delhi as Sultan?",
    "দিল্লীত চুলতান হিচাপে শাসন কৰা প্ৰথম মহিলা কোন?",
    "Razia Sultan", "ৰাজিয়া চুলতান",
    [("Iltutmish", "ইলতুতমিশ"), ("Alauddin Khilji", "আলাউদ্দিন খিলজী"), ("Firoz Shah Tughlaq", "ফিৰোজ শাহ তুঘলক")],
    "Razia Sultan, the daughter of Iltutmish, ruled Delhi from 1236 to 1240 and was the first woman to sit on its "
    "throne, though the nobles opposed her. Iltutmish was her father, and Alauddin and Firoz Shah ruled much "
    "later, so the first woman Sultan is Razia.",
    "ইলতুতমিশৰ জীয়েক ৰাজিয়া চুলতানে 1236 ৰ পৰা 1240 লৈ দিল্লী শাসন কৰিছিল আৰু দিল্লীৰ সিংহাসনত বহা প্ৰথম মহিলা "
    "আছিল, যদিও অভিজাতসকলে বিৰোধ কৰিছিল। ইলতুতমিশ তেওঁৰ পিতৃ, আৰু আলাউদ্দিন তথা ফিৰোজ শাহ বহু পিছত ৰাজত্ব "
    "কৰিছিল, সেয়ে প্ৰথম মহিলা চুলতান ৰাজিয়া।")
put(74,
    "Which Sultan built the Quwwat-ul-Islam mosque at Delhi?",
    "কোন চুলতানে দিল্লীত কুৱাত-উল-ইছলাম মছজিদ নিৰ্মাণ কৰিছিল?",
    "Qutb-ud-din Aibak", "কুতুবউদ্দিন আইবক",
    [("Balban", "বালবন"), ("Iltutmish", "ইলতুতমিশ"), ("Alauddin Khilji", "আলাউদ্দিন খিলজী")],
    "Qutb-ud-din Aibak built the Quwwat-ul-Islam mosque, the first mosque of Delhi, using material from temples "
    "of the defeated Rajput rulers, and the Qutub Minar was begun in the same complex. Balban, Iltutmish and "
    "Alauddin ruled after him, so this mosque is Aibak's.",
    "কুতুবউদ্দিন আইবকে দিল্লীৰ প্ৰথম মছজিদ কুৱাত-উল-ইছলাম নিৰ্মাণ কৰিছিল, পৰাজিত ৰাজপুত শাসকসকলৰ মন্দিৰৰ সামগ্ৰী "
    "ব্যৱহাৰ কৰি, আৰু সেই একে চৌহদতে কুতুব মিনাৰ আৰম্ভ হয়। বালবন, ইলতুতমিশ আৰু আলাউদ্দিন তেওঁৰ পিছত ৰাজত্ব "
    "কৰিছিল, সেয়ে এই মছজিদ আইবকৰ।")
put(47,
    "Which dynasty ruled Delhi immediately after the Slave dynasty?",
    "শ্লেভ (মামলুক) বংশৰ ঠিক পিছত কোন বংশই দিল্লী শাসন কৰিছিল?",
    "the Khilji dynasty", "খিলজী বংশ",
    [("the Tughlaq dynasty", "তুঘলক বংশ"), ("the Sayyid dynasty", "চৈয়দ বংশ"), ("the Lodi dynasty", "লোদী বংশ")],
    "The Khilji dynasty followed the Slave dynasty in 1290, when Jalal-ud-din Khilji took Delhi, and Alauddin "
    "Khilji of the same house carried its conquests furthest. The Tughlaqs came in 1320, the Sayyids in 1414 and "
    "the Lodis in 1451, so the dynasty right after the Slave house is the Khilji one.",
    "1290 চনত জালালউদ্দিন খিলজীয়ে দিল্লী দখল কৰাৰ সময়ত খিলজী বংশই শ্লেভ বংশৰ স্থান লয়, আৰু একে বংশৰ আলাউদ্দিন "
    "খিলজীয়ে তেওঁৰ বিজয় আটাইতকৈ দূৰলৈ লৈ যায়। তুঘলক 1320, চৈয়দ 1414 আৰু লোদী 1451 চনত আহে, সেয়ে শ্লেভ বংশৰ "
    "ঠিক পিছৰ বংশ খিলজী।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('12 rows rebuilt: 4 stem hits, 8 duplicates')
