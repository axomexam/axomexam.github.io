import json

P = 'data/exams/adre-grade-3/history/indian-history/indian-history-ancient/question-001.json'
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
put(3,
    "The Rigvedic Sapta Sindhu region, the land of seven rivers, was centred on which river?",
    "সপ্ত সিন্ধু অঞ্চল, অৰ্থাৎ সাত নদীৰ দেশ, মূলতঃ কোন নদীক কেন্দ্ৰ কৰি আছিল?",
    "the Indus", "সিন্ধু নদী",
    [("the Ganga", "গংগা নদী"), ("the Yamuna", "যমুনা নদী"), ("the Godavari", "গোদাবৰী নদী")],
    "The Sapta Sindhu of the Rigveda is the land of seven rivers centred on the Indus and its Punjab tributaries, "
    "and the Indus Valley Civilisation also grew in this basin. The Ganga and the Yamuna belong to the later "
    "Vedic heartland and the Godavari to the Deccan, so the Indus is the answer.",
    "ঋগ্বেদৰ সপ্ত সিন্ধু সিন্ধু নদী আৰু ইয়াৰ পাঞ্জাৱৰ উপনৈসমূহক কেন্দ্ৰ কৰি সাত নদীৰ দেশ, আৰু সিন্ধু সভ্যতাও এই "
    "অৱবাহিকাত গঢ় লৈ উঠিছিল। গংগা আৰু যমুনা পিছৰ বৈদিক মূল ভূখণ্ডৰ আৰু গোদাবৰী দাক্ষিণাত্যৰ, সেয়ে সিন্ধু নদী শুদ্ধ।")
put(95,
    "Which later Vedic kingdom had its capital at Hastinapura?",
    "কোন পিছৰ বৈদিক ৰাজ্যৰ ৰাজধানী হস্তিনাপুৰ আছিল?",
    "Kuru", "কুৰু",
    [("Magadha only", "কেৱল মগধ"), ("Anga only", "কেৱল অংগ"), ("Vanga only", "কেৱল বংগ")],
    "The Kuru kingdom of the later Vedic period had its capital at Hastinapura and is the setting of the "
    "Mahabharata war. Magadha rose later in the east, Anga lay near the Ganga delta and Vanga was the Bengal "
    "delta region, so Hastinapura belongs to the Kuru.",
    "পিছৰ বৈদিক যুগৰ কুৰু ৰাজ্যৰ ৰাজধানী হস্তিনাপুৰ আছিল আৰু মহাভাৰত যুদ্ধৰ পটভূমি এই ৰাজ্য। মগধ পিছত পূবত উঠি "
    "আহিছিল, অংগ গংগা ব-দ্বীপৰ ওচৰত আছিল আৰু বংগ বংগ ব-দ্বীপৰ অঞ্চল, সেয়ে হস্তিনাপুৰ কুৰুৰ।")
put(184,
    "Which Mauryan emperor embraced Buddhism after the Kalinga war?",
    "কলিঙ্গ যুদ্ধৰ পিছত কোন মৌৰ্য সম্ৰাটে বৌদ্ধ ধৰ্ম গ্ৰহণ কৰিছিল?",
    "Ashoka", "অশোক",
    [("Chandragupta Maurya", "চন্দ্ৰগুপ্ত মৌৰ্য"), ("Bindusara", "বিন্দুসাৰ"), ("Brihadratha", "বৃহদ্ৰথ")],
    "Ashoka embraced Buddhism after the bloodshed of the Kalinga war, and his edicts then spread the policy of "
    "Dhamma across the empire. Chandragupta founded the dynasty with Chanakya, Bindusara was his son and "
    "Brihadratha the last Mauryan, so the Kalinga war belongs to Ashoka.",
    "কলিঙ্গ যুদ্ধৰ ৰক্তপাতৰ পিছত অশোকে বৌদ্ধ ধৰ্ম গ্ৰহণ কৰিছিল, আৰু তেওঁৰ শিলালিপিয়ে সমগ্ৰ সাম্ৰাজ্যত ধম্ম নীতি "
    "বিয়পাইছিল। চন্দ্ৰগুপ্তই চাণক্যৰ সৈতে ৰাজবংশ প্ৰতিষ্ঠা কৰিছিল, বিন্দুসাৰ তেওঁৰ পুত্ৰ আৰু বৃহদ্ৰথ শেষ মৌৰ্য, সেয়ে "
    "কলিঙ্গ যুদ্ধ অশোকৰ।")
put(265,
    "Which ancient Indian text is a treatise on surgery?",
    "কোন প্ৰাচীন ভাৰতীয় গ্ৰন্থ শল্য চিকিৎসাৰ ওপৰত ৰচিত?",
    "the Sushruta Samhita", "সুশ্ৰুত সংহিতা",
    [("the Charaka Samhita", "চৰক সংহিতা"), ("the Arthashastra", "অৰ্থশাস্ত্ৰ"), ("the Natyashastra", "নাট্যশাস্ত্ৰ")],
    "The Sushruta Samhita is the ancient Indian treatise on surgery, describing operations, instruments and "
    "plastic surgery of the nose. The Charaka Samhita deals with medicine, the Arthashastra with statecraft and "
    "the Natyashastra with drama and dance, so surgery is the subject of the Sushruta Samhita.",
    "সুশ্ৰুত সংহিতা শল্য চিকিৎসাৰ প্ৰাচীন ভাৰতীয় গ্ৰন্থ, যত অস্ত্ৰোপচাৰ, যন্ত্ৰ আৰু নাকৰ প্লাষ্টিক চিকিৎসাৰ বৰ্ণনা "
    "আছে। চৰক সংহিতা ঔষধশাস্ত্ৰ, অৰ্থশাস্ত্ৰ ৰাজনীতি আৰু নাট্যশাস্ত্ৰ নাট্য-নৃত্যৰ, সেয়ে শল্য চিকিৎসা সুশ্ৰুত সংহিতাৰ "
    "বিষয়।")
put(267,
    "Which ancient Indian text is a compendium of internal medicine?",
    "কোন প্ৰাচীন ভাৰতীয় গ্ৰন্থ আভ্যন্তৰীণ ঔষধশাস্ত্ৰৰ সংগ্ৰহ?",
    "the Charaka Samhita", "চৰক সংহিতা",
    [("the Sushruta Samhita", "সুশ্ৰুত সংহিতা"), ("the Manusmriti", "মনুস্মৃতি"), ("the Panchatantra", "পঞ্চতন্ত্ৰ")],
    "The Charaka Samhita is the ancient Indian compendium of internal medicine, listing diseases, diagnosis and "
    "drugs, and it is the base of Ayurveda along with the Sushruta Samhita. The Sushruta Samhita covers surgery, "
    "the Manusmriti law and the Panchatantra fables, so internal medicine is the Charaka Samhita.",
    "চৰক সংহিতা আভ্যন্তৰীণ ঔষধশাস্ত্ৰৰ প্ৰাচীন ভাৰতীয় সংগ্ৰহ, যত ৰোগ, নিৰ্ণয় আৰু ঔষধৰ তালিকা আছে, আৰু সুশ্ৰুত সংহিতাৰ "
    "সৈতে ই আয়ুৰ্বেদৰ ভিত্তি। সুশ্ৰুত সংহিতা শল্য চিকিৎসাৰ, মনুস্মৃতি আইনৰ আৰু পঞ্চতন্ত্ৰ কাহিনীৰ, সেয়ে আভ্যন্তৰীণ "
    "ঔষধশাস্ত্ৰ চৰক সংহিতা।")

# ---- NOT rows: the key must state the exception ----
put(9,
    "Which metal was NOT known to the Indus Valley people?",
    "কোন ধাতু সিন্ধু উপত্যকাৰ লোকে নাজানিছিল?",
    "Iron (a metal the Indus people did not use)", "লো (সিন্ধুৰ লোকে ব্যৱহাৰ নকৰা ধাতু)",
    [("Copper (used for vessels and tools)", "তাম (পাত্ৰ আৰু সঁজুলিৰ বাবে ব্যৱহৃত)"),
     ("Bronze (used for tools and figurines)", "ব্ৰঞ্জ (সঁজুলি আৰু মূৰ্তিৰ বাবে ব্যৱহৃত)"),
     ("Gold (used for ornaments)", "সোণ (অলংকাৰৰ বাবে ব্যৱহৃত)")],
    "Iron was not known to the Indus Valley people, whose tools were of copper and bronze and whose ornaments "
    "used gold and silver. Copper, bronze and gold were all in use at Harappa and Mohenjo-daro, so iron is the "
    "metal that the question excludes.",
    "সিন্ধু উপত্যকাৰ লোকে লো নাজানিছিল; তেওঁলোকৰ সঁজুলি তাম আৰু ব্ৰঞ্জৰ আছিল আৰু অলংকাৰত সোণ-ৰূপ ব্যৱহাৰ হৈছিল। "
    "তাম, ব্ৰঞ্জ আৰু সোণ হৰপ্পা আৰু মহেঞ্জোদাৰোত ব্যৱহৃত আছিল, সেয়ে লো সেই ধাতু যিটো প্ৰশ্নই বাদ দিছে।")
put(38,
    "Which of the following was NOT a feature of the Indus Valley Civilisation?",
    "তলৰ কোনটো সিন্ধু সভ্যতাৰ বৈশিষ্ট্য নাছিল?",
    "Use of iron (iron was not used in the Indus cities)",
    "লোৰ ব্যৱহাৰ (সিন্ধু নগৰত লো ব্যৱহাৰ হোৱা নাছিল)",
    [("Use of bronze (used for tools)", "ব্ৰঞ্জৰ ব্যৱহাৰ (সঁজুলিৰ বাবে)"),
     ("Grid town planning (streets in a grid)", "গ্ৰীড নগৰ পৰিকল্পনা (জালিকাৰ দৰে পথ)"),
     ("Undeciphered script (seals with signs)", "অপঠিত লিপি (চিনযুক্ত মোহৰ)")],
    "Grid town planning, bronze tools and an undeciphered script on seals are all features of the Indus Valley "
    "Civilisation, while iron came into use in the subcontinent only in the later Vedic period. That is why iron "
    "is the exception the question asks for.",
    "গ্ৰীড নগৰ পৰিকল্পনা, ব্ৰঞ্জৰ সঁজুলি আৰু মোহৰত অপঠিত লিপি সিন্ধু সভ্যতাৰ বৈশিষ্ট্য, কিন্তু লো উপমহাদেশত পিছৰ "
    "বৈদিক যুগতহে ব্যৱহাৰ হ'বলৈ ধৰে। সেয়ে লোৱেই সেই ব্যতিক্ৰম যিটো প্ৰশ্নই বিচাৰে।")

# ---- duplicate rows rebuilt on fresh facts ----
put(141,
    "Which Mahajanapada had its capital at Vaishali?",
    "কোন মহাজনপদৰ ৰাজধানী বৈশালী আছিল?",
    "Vajji", "বজ্জি",
    [("Avanti", "অৱন্তী"), ("Chedi", "চেদি"), ("Kuru", "কুৰু")],
    "Vajji was the confederacy of the Licchavis with its capital at Vaishali, and it was one of the sixteen "
    "Mahajanapadas of the sixth century BCE. Avanti had its capital at Ujjayini, Chedi at Suktimati and Kuru at "
    "Hastinapura, so Vaishali belongs to Vajji.",
    "বজ্জি লিচ্ছবিসকলৰ সংঘ আছিল, যাৰ ৰাজধানী বৈশালী, আৰু ই খ্ৰীষ্টপূৰ্ব ষষ্ঠ শতিকাৰ ষোল্ল মহাজনপদৰ এটা। অৱন্তীৰ "
    "ৰাজধানী উজ্জয়িনী, চেদিৰ সুক্তিমতী আৰু কুৰুৰ হস্তিনাপুৰ, সেয়ে বৈশালী বজ্জিৰ।")
put(143,
    "Which Mahajanapada was located in the region of present-day Bihar?",
    "কোন মহাজনপদ বৰ্তমান বিহাৰৰ অঞ্চলত অৱস্থিত আছিল?",
    "Magadha", "মগধ",
    [("Gandhara", "গান্ধাৰ"), ("Kamboja", "কম্বোজ"), ("Avanti", "অৱন্তী")],
    "Magadha lay in the region of present-day Bihar, with Rajagriha and later Pataliputra as its capitals, and it "
    "became the base of the Mauryan empire. Gandhara and Kamboja lay in the north-west and Avanti in central "
    "India, so the Bihar Mahajanapada is Magadha.",
    "মগধ বৰ্তমান বিহাৰৰ অঞ্চলত আছিল, যাৰ ৰাজধানী ৰাজগৃহ আৰু পিছত পাটলিপুত্ৰ, আৰু ই মৌৰ্য সাম্ৰাজ্যৰ ভিত্তি হয়। "
    "গান্ধাৰ আৰু কম্বোজ উত্তৰ-পশ্চিমত আৰু অৱন্তী মধ্য ভাৰতত, সেয়ে বিহাৰৰ মহাজনপদ মগধ।")
put(140,
    "Which Mahajanapada was the capital of the Haryanka dynasty?",
    "কোন মহাজনপদ হৰ্যক বংশৰ ৰাজধানী আছিল?",
    "Magadha", "মগধ",
    [("Avanti", "অৱন্তী"), ("Chedi", "চেদি"), ("Kuru", "কুৰু")],
    "The Haryanka dynasty ruled Magadha from Rajagriha, and Bimbisara and Ajatashatru of this line made Magadha "
    "the strongest Mahajanapada of the sixth century BCE. Avanti, Chedi and Kuru had their own ruling houses, so "
    "the Haryanka capital is Magadha.",
    "হৰ্যক বংশই ৰাজগৃহৰ পৰা মগধ শাসন কৰিছিল, আৰু এই বংশৰ বিম্বিসাৰ আৰু অজাতশত্ৰুৱে মগধক খ্ৰীষ্টপূৰ্ব ষষ্ঠ শতিকাৰ "
    "সৰ্বাধিক শক্তিশালী মহাজনপদ কৰিছিল। অৱন্তী, চেদি আৰু কুৰুৰ নিজৰ ৰাজবংশ আছিল, সেয়ে হৰ্যকৰ ৰাজধানী মগধ।")
put(118,
    "The city of Ujjayini was the capital of which Mahajanapada?",
    "উজ্জয়িনী নগৰ কোন মহাজনপদৰ ৰাজধানী আছিল?",
    "Avanti", "অৱন্তী",
    [("Magadha", "মগধ"), ("Kosala", "কোশল"), ("Vatsa", "বৎস")],
    "Ujjayini, on the Shipra in present-day Madhya Pradesh, was the capital of Avanti, one of the sixteen "
    "Mahajanapadas. Magadha's capitals were Rajagriha and Pataliputra, Kosala's was Shravasti and Vatsa's was "
    "Kaushambi, so Ujjayini belongs to Avanti.",
    "বৰ্তমান মধ্য প্ৰদেশৰ শিপ্ৰা নদীৰ পাৰত উজ্জয়িনী অৱন্তী মহাজনপদৰ ৰাজধানী আছিল। মগধৰ ৰাজধানী ৰাজগৃহ আৰু "
    "পাটলিপুত্ৰ, কোশলৰ শ্ৰাৱস্তী আৰু বৎসৰ কৌশাম্বী, সেয়ে উজ্জয়িনী অৱন্তীৰ।")
put(144,
    "Which Mahajanapada was located in the region of present-day Rajasthan and Madhya Pradesh?",
    "কোন মহাজনপদ বৰ্তমান ৰাজস্থান আৰু মধ্য প্ৰদেশৰ অঞ্চলত অৱস্থিত আছিল?",
    "Avanti", "অৱন্তী",
    [("Gandhara", "গান্ধাৰ"), ("Kamboja", "কম্বোজ"), ("Magadha", "মগধ")],
    "Avanti, with its capital at Ujjayini, covered the Malwa country of present-day Madhya Pradesh and touched the "
    "region of Rajasthan. Gandhara and Kamboja lay in the north-west and Magadha in Bihar, so the Malwa "
    "Mahajanapada is Avanti.",
    "উজ্জয়িনী ৰাজধানীৰ অৱন্তীয়ে বৰ্তমান মধ্য প্ৰদেশৰ মালৱা অঞ্চল সামৰিছিল আৰু ৰাজস্থানৰ অঞ্চললৈও বিস্তৃত আছিল। "
    "গান্ধাৰ আৰু কম্বোজ উত্তৰ-পশ্চিমত আৰু মগধ বিহাৰত, সেয়ে মালৱাৰ মহাজনপদ অৱন্তী।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('12 rows rebuilt: 5 stem hits, 2 NOT rows, 5 duplicates')
