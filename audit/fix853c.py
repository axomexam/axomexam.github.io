import json

P = 'data/exams/adre-grade-3/history/world-history/question-001.json'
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


def stem_only(i, stem, stem_as, exp, exp_as):
    q = d[i]
    q['q'] = D(stem, stem_as)
    q['explanation'] = D(exp, exp_as)


# ---- duplicates found in the manual read ----
put(264,
    "In which year did the International Criminal Court begin work at The Hague?",
    "কোন বছৰত আন্তৰ্জাতিক অপৰাধ আদালতে হেগত কাম আৰম্ভ কৰিছিল?",
    "2002", "2002",
    [("1998", "1998"), ("2005", "2005"), ("1945", "1945")],
    "The Rome Statute was adopted in 1998 and came into force in 2002, the year the International Criminal Court "
    "began work at The Hague. 1998 is the year of the statute, 2005 a later review and 1945 the year the World "
    "Court was set up, so the criminal court started in 2002.",
    "ৰোম বিধান 1998 চনত গৃহীত হয় আৰু 2002 চনত কাৰ্যকৰী হয়, সেই বছৰতে আন্তৰ্জাতিক অপৰাধ আদালতে হেগত কাম আৰম্ভ "
    "কৰে। 1998 বিধানৰ বছৰ, 2005 পিছৰ পৰ্যালোচনা আৰু 1945 বিশ্ব আদালত স্থাপনৰ বছৰ, সেয়ে অপৰাধ আদালত 2002 ত "
    "আৰম্ভ হয়।")
put(304,
    "Which Greek ambassador lived at the court of Chandragupta Maurya?",
    "কোন গ্ৰীক ৰাষ্ট্ৰদূতে চন্দ্ৰগুপ্ত মৌৰ্যৰ দৰবাৰত বাস কৰিছিল?",
    "Megasthenes", "মেগাস্থিনিছ",
    [("Fa-Hien", "ফা-হিয়েন"), ("Hiuen Tsang", "হিউয়েন চাঙ"), ("Al-Biruni", "আল-বেৰুনী")],
    "Megasthenes came as the ambassador of Seleucus Nicator and lived at the court of Chandragupta Maurya, and "
    "his account Indica describes Pataliputra and the Mauryan administration. Fa-Hien and Hiuen Tsang were "
    "Chinese pilgrims and Al-Biruni came much later, so the Greek envoy is Megasthenes.",
    "মেগাস্থিনিছ ছেলিউকাছ নিকেটৰৰ ৰাষ্ট্ৰদূত হিচাপে আহি চন্দ্ৰগুপ্ত মৌৰ্যৰ দৰবাৰত বাস কৰিছিল, আৰু তেওঁৰ বিবৰণ "
    "ইণ্ডিকাই পাটলিপুত্ৰ আৰু মৌৰ্য প্ৰশাসন বৰ্ণনা কৰে। ফা-হিয়েন আৰু হিউয়েন চাঙ চীনা তীৰ্থযাত্ৰী আৰু আল-বেৰুনী "
    "বহুত পিছত আহিছিল, সেয়ে গ্ৰীক দূত মেগাস্থিনিছ।")
put(134,
    "Which Portuguese prince sponsored the early voyages down the African coast?",
    "কোন পৰ্তুগীজ ৰাজপুত্ৰই আফ্ৰিকাৰ উপকূলেদি হোৱা প্ৰাৰম্ভিক সমুদ্ৰযাত্ৰাত পৃষ্ঠপোষকতা কৰিছিল?",
    "Prince Henry the Navigator", "নাবিক ৰাজকুমাৰ হেনৰী",
    [("Vasco da Gama", "ভাস্কো দা গামা"), ("Magellan", "মেগেলান"), ("Bartholomew Dias", "বাৰ্থ'ল'মিউ ডায়াছ")],
    "Prince Henry the Navigator of Portugal funded the voyages that mapped the African coast through the fifteenth "
    "century and set up a school of navigation at Sagres. Da Gama, Dias and Magellan sailed later with the charts "
    "those voyages produced, so the patron is Henry the Navigator.",
    "পৰ্তুগালৰ নাবিক ৰাজকুমাৰ হেনৰীয়ে পঞ্চদশ শতিকাত আফ্ৰিকাৰ উপকূলৰ মানচিত্ৰ কৰা সমুদ্ৰযাত্ৰাৰ ধন যোগাইছিল আৰু "
    "ছাগ্ৰেছত নৌ-বিদ্যালয় স্থাপন কৰিছিল। দা গামা, ডায়াছ আৰু মেগেলানে সেই যাত্ৰাৰ মানচিত্ৰৰে পিছত যাত্ৰা কৰে, "
    "সেয়ে পৃষ্ঠপোষক নাবিক ৰাজকুমাৰ হেনৰী।")

# ---- wording and factual precision ----
put(116,
    "Whose 1492 voyage opened the Atlantic route between Europe and the Americas?",
    "কাৰ 1492 চনৰ সমুদ্ৰযাত্ৰাই ইউৰোপ আৰু আমেৰিকাৰ মাজত আটলাণ্টিক পথ মুকলি কৰিছিল?",
    "Christopher Columbus", "ক্ৰিষ্টোফাৰ কলম্বাছ",
    [("Vasco da Gama", "ভাস্কো দা গামা"), ("Ferdinand Magellan", "ফাৰ্ডিনাণ্ড মেগেলান"), ("James Cook", "জেমছ কুক")],
    "Christopher Columbus crossed the Atlantic in 1492 for Spain and reached the Caribbean islands, opening the "
    "route between Europe and the Americas. Da Gama sailed to India round Africa, Magellan crossed the Pacific "
    "and Cook explored the Pacific, so the Atlantic crossing is Columbus's.",
    "ক্ৰিষ্টোফাৰ কলম্বাছে 1492 চনত স্পেইনৰ হৈ আটলাণ্টিক পাৰ হৈ কেৰিবিয়ান দ্বীপপুঞ্জত উপনীত হয় আৰু ইউৰোপ আৰু "
    "আমেৰিকাৰ মাজৰ পথ মুকলি কৰে। দা গামাই আফ্ৰিকা ঘূৰি ভাৰতলৈ, মেগেলানে প্ৰশান্ত মহাসাগৰ পাৰ হৈছিল আৰু কুকে "
    "প্ৰশান্ত মহাসাগৰ অন্বেষণ কৰিছিল, সেয়ে আটলাণ্টিক যাত্ৰা কলম্বাছৰ।")
put(122,
    "Which country set up its East India Company in 1664 under Colbert?",
    "কোন দেশে 1664 চনত ক'লবাৰ্টৰ অধীনত নিজৰ ইষ্ট ইণ্ডিয়া কোম্পানী স্থাপন কৰিছিল?",
    "France", "ফ্ৰান্স",
    [("England", "ইংলেণ্ড"), ("Portugal", "পৰ্তুগাল"), ("Spain", "স্পেইন")],
    "France set up its East India Company in 1664 under the minister Colbert, with its base at Pondicherry, and "
    "it fought Britain in the Carnatic wars. England chartered its company in 1600, Portugal traded through the "
    "Crown and Spain through the Pacific, so the 1664 company is French.",
    "ফ্ৰান্সে 1664 চনত মন্ত্ৰী ক'লবাৰ্টৰ অধীনত নিজৰ ইষ্ট ইণ্ডিয়া কোম্পানী স্থাপন কৰে, যাৰ ভিত্তি পণ্ডিচেৰীত "
    "আছিল, আৰু ই ব্ৰিটেইনৰ সৈতে কৰ্ণাটক যুদ্ধত যুঁজে। ইংলেণ্ডে 1600 চনত কোম্পানীৰ চনদ লয়, পৰ্তুগালে ৰাজমুকুটৰ "
    "জৰিয়তে আৰু স্পেইনে প্ৰশান্ত মহাসাগৰৰ জৰিয়তে বাণিজ্য কৰিছিল, সেয়ে 1664 ৰ কোম্পানী ফ্ৰান্সৰ।")
put(132,
    "Which British explorer charted the east coast of Australia in 1770?",
    "কোন ব্ৰিটিছ অভিযাত্ৰীয়ে 1770 চনত অষ্ট্ৰেলিয়াৰ পূব উপকূলৰ মানচিত্ৰ অঁকিছিল?",
    "James Cook", "জেমছ কুক",
    [("Vasco da Gama", "ভাস্কো দা গামা"), ("Magellan", "মেগেলান"), ("Columbus", "কলম্বাছ")],
    "James Cook charted the east coast of Australia in 1770 on his first voyage and claimed it for Britain at "
    "Botany Bay. Da Gama and Magellan sailed in the sixteenth century and Columbus crossed the Atlantic, so the "
    "charting of Australia is Cook's.",
    "জেমছ কুকে 1770 চনত নিজৰ প্ৰথম যাত্ৰাত অষ্ট্ৰেলিয়াৰ পূব উপকূলৰ মানচিত্ৰ অঁকি ব'টানী বে'ত ইয়াক ব্ৰিটেইনৰ "
    "বাবে দাবী কৰে। দা গামা আৰু মেগেলানে ষোড়শ শতিকাত যাত্ৰা কৰিছিল আৰু কলম্বাছে আটলাণ্টিক পাৰ হৈছিল, সেয়ে "
    "অষ্ট্ৰেলিয়াৰ মানচিত্ৰ কুকৰ।")
put(189,
    "Which country did Napoleon invade in 1812, leading to the retreat from Moscow?",
    "1812 চনত নেপলিয়নে কোন দেশ আক্ৰমণ কৰিছিল, যাৰ ফলত মস্কোৰ পৰা প্ৰত্যাৱৰ্তন হৈছিল?",
    "Russia", "ৰাছিয়া",
    [("Britain", "ব্ৰিটেইন"), ("Spain", "স্পেইন"), ("Prussia", "প্ৰাছিয়া")],
    "Napoleon invaded Russia in June 1812 with a huge army, took Moscow in September and then lost most of his "
    "men in the winter retreat. Britain fought him at sea, Spain in the Peninsular War and Prussia joined late, "
    "so the 1812 invasion was of Russia.",
    "নেপলিয়নে 1812 চনৰ জুনত বিশাল সেনাৰে ৰাছিয়া আক্ৰমণ কৰি ছেপ্টেম্বৰত মস্কো দখল কৰে, তাৰ পিছত শীতকালৰ "
    "প্ৰত্যাৱৰ্তনত তেওঁৰ অধিকাংশ সেনা নষ্ট হয়। ব্ৰিটেইনে সাগৰত, স্পেইনে উপদ্বীপ যুদ্ধত যুঁজিছিল আৰু প্ৰাছিয়া "
    "পিছত যোগ দিছিল, সেয়ে 1812 ৰ আক্ৰমণ ৰাছিয়াৰ।")
put(222,
    "Whose Red Shirts captured Sicily and Naples in 1860?",
    "1860 চনত কাৰ ৰঙা চোলা বাহিনীয়ে ছিচিলি আৰু নেপলছ দখল কৰিছিল?",
    "Giuseppe Garibaldi", "জিউজেপ্পে গেৰিবাল্ডি",
    [("Otto von Bismarck", "অটো ভন বিছমাৰ্ক"), ("Napoleon III", "নেপলিয়ন তৃতীয়"), ("Metternich", "মেটাৰনিখ")],
    "Garibaldi and his thousand Red Shirts landed in Sicily in 1860, took Naples and handed the south to Victor "
    "Emmanuel II, which completed Italian unification. Bismarck worked on Germany, Napoleon III was the French "
    "emperor and Metternich an Austrian statesman, so the Red Shirts were Garibaldi's.",
    "গেৰিবাল্ডি আৰু তেওঁৰ হাজাৰ ৰঙা চোলাধাৰীয়ে 1860 চনত ছিচিলিত উপনীত হৈ নেপলছ দখল কৰি দক্ষিণ ভিক্টৰ "
    "এম্বেনুৱেল দ্বিতীয়ক গতাই দিয়ে, যাৰ দ্বাৰা ইটালীৰ একত্ৰীকৰণ সম্পূৰ্ণ হয়। বিছমাৰ্ক জাৰ্মানীত কাম কৰিছিল, "
    "নেপলিয়ন তৃতীয় ফ্ৰান্সৰ সম্ৰাট আৰু মেটাৰনিখ অষ্ট্ৰিয়াৰ ৰাজনীতিবিদ, সেয়ে ৰঙা চোলা গেৰিবাল্ডিৰ।")
put(252,
    "Which organisation of European states was created by the Maastricht Treaty in 1993?",
    "1993 চনত মাষ্ট্ৰিখ্ট সন্ধিৰ দ্বাৰা ইউৰোপীয় ৰাষ্ট্ৰসমূহৰ কোন সংগঠন সৃষ্টি হৈছিল?",
    "The European Union", "ইউৰোপীয় সংঘ",
    [("NATO", "নেটো"), ("The United Nations", "ৰাষ্ট্ৰসংঘ"), ("The League of Nations", "ৰাষ্ট্ৰসংঘৰ লীগ")],
    "The Maastricht Treaty of 1993 turned the European Community into the European Union, with a common currency "
    "and citizenship. NATO is a military alliance, the United Nations a world body and the League of Nations its "
    "failed predecessor, so the Maastricht body is the European Union.",
    "1993 চনৰ মাষ্ট্ৰিখ্ট সন্ধিয়ে ইউৰোপীয় সম্প্ৰদায়ক ইউৰোপীয় সংঘলৈ ৰূপান্তৰিত কৰে, য'ত সাধাৰণ মুদ্ৰা আৰু "
    "নাগৰিকত্ব আছিল। নেটো সামৰিক মিত্ৰজোঁট, ৰাষ্ট্ৰসংঘ বিশ্ব সংগঠন আৰু ৰাষ্ট্ৰসংঘৰ লীগ ইয়াৰ বিফল পূৰ্বসূৰী, "
    "সেয়ে মাষ্ট্ৰিখ্টৰ সংগঠন ইউৰোপীয় সংঘ।")

# ---- stems only ----
stem_only(176,
    "In which year was the American Declaration of Independence adopted?",
    "কোন বছৰত আমেৰিকাৰ স্বাধীনতাৰ ঘোষণাপত্ৰ গৃহীত হৈছিল?",
    "The Declaration of Independence was adopted by the Continental Congress on 4 July 1776, the date now "
    "celebrated as Independence Day. 1789 is the year the Constitution took effect, 1774 the First Continental "
    "Congress and 1783 the Treaty of Paris, so the Declaration belongs to 1776.",
    "স্বাধীনতাৰ ঘোষণাপত্ৰ মহাদেশীয় কংগ্ৰেছে 1776 চনৰ 4 জুলাইত গ্ৰহণ কৰে, সেই তাৰিখে এতিয়া স্বাধীনতা দিৱস "
    "পালন কৰা হয়। 1789 সংবিধান কাৰ্যকৰী হোৱা বছৰ, 1774 প্ৰথম মহাদেশীয় কংগ্ৰেছ আৰু 1783 পেৰিছ সন্ধিৰ, সেয়ে "
    "ঘোষণাপত্ৰ 1776 ৰ।")
stem_only(296,
    "Who founded the Mauryan empire with its capital at Pataliputra?",
    "কোনে পাটলিপুত্ৰ ৰাজধানী কৰি মৌৰ্য সাম্ৰাজ্য প্ৰতিষ্ঠা কৰিছিল?",
    "Chandragupta Maurya founded the Mauryan empire around 321 BCE with its capital at Pataliputra, and his "
    "minister Chanakya wrote the Arthashastra for him. Ashoka and Bindusara were his successors and Bimbisara "
    "ruled Magadha earlier, so the founder is Chandragupta Maurya.",
    "চন্দ্ৰগুপ্ত মৌৰ্যে প্ৰায় 321 খ্ৰীষ্টপূৰ্বত পাটলিপুত্ৰ ৰাজধানী কৰি মৌৰ্য সাম্ৰাজ্য প্ৰতিষ্ঠা কৰে, আৰু তেওঁৰ "
    "মন্ত্ৰী চাণক্যই তেওঁৰ বাবে অৰ্থশাস্ত্ৰ লিখে। অশোক আৰু বিন্দুসাৰ তেওঁৰ উত্তৰাধিকাৰী আৰু বিম্বিসাৰে আগতে "
    "মগধ শাসন কৰিছিল, সেয়ে প্ৰতিষ্ঠাপক চন্দ্ৰগুপ্ত মৌৰ্য।")
stem_only(326,
    "Which is the largest hot desert in the world?",
    "বিশ্বৰ আটাইতকৈ ডাঙৰ উষ্ণ মৰুভূমি কোনটো?",
    "The Sahara is the largest hot desert, covering much of North Africa, while Antarctica is the largest desert "
    "of any kind because it gets almost no rain. The Gobi is cold, and the Thar and Kalahari are much smaller, "
    "so among hot deserts the Sahara leads.",
    "চাহাৰা আটাইতকৈ ডাঙৰ উষ্ণ মৰুভূমি, যি উত্তৰ আফ্ৰিকাৰ বহু অংশ সামৰি আছে, যেতিয়া এণ্টাৰ্কটিকা বৰষুণ প্ৰায় "
    "নোপোৱাৰ বাবে যিকোনো ধৰণৰ আটাইতকৈ ডাঙৰ মৰুভূমি। গোবি ঠাণ্ডা, আৰু থাৰ আৰু কালাহাৰী বহুত সৰু, সেয়ে উষ্ণ "
    "মৰুভূমিৰ ভিতৰত চাহাৰা আগত।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('12 more rows repaired')
