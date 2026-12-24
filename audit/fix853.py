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


# ---- answer printed in the stem ----
put(3,
    "Which river gave its name to the bronze-age civilisation of Mohenjo-daro and Harappa?",
    "মহেঞ্জোদাৰো আৰু হৰপ্পাৰ ব্ৰঞ্জ যুগৰ সভ্যতাক কোন নদীয়ে নিজৰ নাম দিছিল?",
    "The Indus", "সিন্ধু নদী",
    [("The Nile", "নীল নদী"), ("The Tigris", "টাইগ্ৰীছ নদী"), ("The Yellow River", "হালধীয়া নদী")],
    "Mohenjo-daro and Harappa stand in the valley of the Indus river, which gives the civilisation its name, "
    "and the river also carried its trade to the sea. The Nile belongs to Egypt, the Tigris to Mesopotamia and "
    "the Yellow River to China, so the bronze-age cities of the subcontinent belong to the Indus.",
    "মহেঞ্জোদাৰো আৰু হৰপ্পা সিন্ধু নদীৰ উপত্যকাত আছে, আৰু সেই নদীৰ পৰাই সভ্যতাই নাম পায়, লগতে নদীখনে সাগৰলৈ "
    "ইয়াৰ বাণিজ্য কঢ়িয়াইছিল। নীল মিচৰৰ, টাইগ্ৰীছ মেছ'পটেমিয়াৰ আৰু হালধীয়া নদী চীনৰ, সেয়ে উপমহাদেশৰ ব্ৰঞ্জ "
    "যুগৰ নগৰ সিন্ধুৰ।")
put(96,
    "Which Central Asian conqueror founded the empire that had its capital at Samarkand?",
    "মধ্য এছিয়াৰ কোন বিজেতাই সমৰখণ্ড ৰাজধানী কৰি সাম্ৰাজ্য প্ৰতিষ্ঠা কৰিছিল?",
    "Timur", "তিমুৰ",
    [("Genghis Khan", "চেঙ্গিজ খান"), ("Babur", "বাবৰ"), ("Akbar", "আকবৰ")],
    "Timur, also called Tamerlane, founded the Timurid empire from Samarkand in 1370 and his campaigns reached "
    "Delhi in 1398. Genghis Khan founded the Mongol empire, Babur the Mughal empire and Akbar ruled it later, so "
    "the Samarkand empire belongs to Timur.",
    "তিমুৰ, অৰ্থাৎ তামেৰলেনে, 1370 চনত সমৰখণ্ডৰ পৰা তৈমুৰী সাম্ৰাজ্য প্ৰতিষ্ঠা কৰে আৰু তেওঁৰ অভিযান 1398 চনত "
    "দিল্লীলৈকে যায়। চেঙ্গিজ খানে মংগোল সাম্ৰাজ্য, বাবৰে মোগল সাম্ৰাজ্য প্ৰতিষ্ঠা কৰে আৰু আকবৰে পিছত শাসন কৰে, "
    "সেয়ে সমৰখণ্ডৰ সাম্ৰাজ্য তিমুৰৰ।")

# ---- answer restated the stem ----
put(46,
    "Which of the seven wonders of the ancient world stood on the island of Pharos?",
    "প্ৰাচীন বিশ্বৰ সাতটা আশ্চৰ্যৰ কোনটো ফাৰ'ছ দ্বীপত আছিল?",
    "The Lighthouse of Alexandria", "আলেকজান্দ্ৰিয়াৰ পোহৰ-ঘৰ",
    [("The Colossus of Rhodes", "ৰডেছৰ বিশাল মূৰ্তি"), ("The Hanging Gardens", "ওলমি থকা উদ্যান"),
     ("The Pyramids", "পিৰামিড")],
    "The Lighthouse of Alexandria stood on the island of Pharos at the mouth of the Nile and guided ships into "
    "the harbour of the city. The Colossus stood at Rhodes, the Hanging Gardens at Babylon and the Pyramids at "
    "Giza, so the Pharos wonder is the lighthouse.",
    "আলেকজান্দ্ৰিয়াৰ পোহৰ-ঘৰ নীল নদীৰ মুখত ফাৰ'ছ দ্বীপত আছিল আৰু জাহাজবোৰক চহৰৰ বন্দৰলৈ পথ দেখুৱাইছিল। "
    "বিশাল মূৰ্তি ৰডেছত, ওলমি থকা উদ্যান বেবিলনত আৰু পিৰামিড গিজাত আছিল, সেয়ে ফাৰ'ছৰ আশ্চৰ্য পোহৰ-ঘৰ।")
put(92,
    "Which empire was founded by Osman I in Anatolia around 1299?",
    "কোন সাম্ৰাজ্য 1299 চনৰ আশে-পাশে আনাতোলিয়াত ওছমান প্ৰথমে প্ৰতিষ্ঠা কৰিছিল?",
    "The Ottoman Empire", "অটোমান সাম্ৰাজ্য",
    [("The Mongol Empire", "মংগোল সাম্ৰাজ্য"), ("The Mughal Empire", "মোগল সাম্ৰাজ্য"),
     ("The Persian Empire", "পাৰ্ছি সাম্ৰাজ্য")],
    "Osman I founded the Ottoman state in Anatolia around 1299, and it grew into the empire that took "
    "Constantinople in 1453. The Mongol empire was Genghis Khan's, the Mughal empire Babur's and the Persian "
    "empire was older, so Osman's state is the Ottoman empire.",
    "ওছমান প্ৰথমে 1299 চনৰ আশে-পাশে আনাতোলিয়াত অটোমান ৰাজ্য প্ৰতিষ্ঠা কৰে, আৰু সেয়ে 1453 চনত কনষ্টেণ্টিনোপল "
    "দখল কৰা সাম্ৰাজ্যলৈ বৃদ্ধি পায়। মংগোল সাম্ৰাজ্য চেঙ্গিজ খানৰ, মোগল সাম্ৰাজ্য বাবৰৰ আৰু পাৰ্ছি সাম্ৰাজ্য "
    "আগৰ, সেয়ে ওছমানৰ ৰাজ্য অটোমান সাম্ৰাজ্য।")
put(230,
    "Which 1823 doctrine warned European powers against colonising the Americas?",
    "কোন 1823 চনৰ নীতিয়ে আমেৰিকা মহাদেশত উপনিৱেশ স্থাপনৰ বিৰুদ্ধে ইউৰোপীয় শক্তিক সকীয়াইছিল?",
    "The Monroe Doctrine", "মণ্‌ৰো নীতি",
    [("The Truman Doctrine", "ট্ৰুমেন নীতি"), ("The Brezhnev Doctrine", "ব্ৰেজনেভ নীতি"),
     ("The Marshall Plan", "মাৰ্শাল প্লেন")],
    "The Monroe Doctrine of 1823 declared that the Americas were closed to further European colonisation, and "
    "it encouraged the newly independent Latin American republics. The Truman Doctrine was about Greece and "
    "Turkey, the Brezhnev Doctrine about socialist states and the Marshall Plan about aid, so the 1823 warning "
    "is Monroe's.",
    "1823 চনৰ মণ্‌ৰো নীতিয়ে ঘোষণা কৰে যে আমেৰিকা মহাদেশত আৰু ইউৰোপীয় উপনিৱেশ চলিব নোৱাৰে, আৰু ই নতুনকৈ "
    "স্বাধীন হোৱা লেটিন আমেৰিকাৰ গণৰাজ্যক উৎসাহ দিয়ে। ট্ৰুমেন নীতি গ্ৰীচ আৰু টাৰ্কিৰ বিষয়ে, ব্ৰেজনেভ নীতি "
    "সমাজবাদী ৰাষ্ট্ৰৰ আৰু মাৰ্শাল প্লেন সাহায্যৰ, সেয়ে 1823 ৰ সতৰ্কবাণী মণ্‌ৰোৰ।")
put(251,
    "In which year did the Vietnam War end with the fall of Saigon?",
    "কোন বছৰত ছাইগনৰ পতনৰ সৈতে ভিয়েটনাম যুদ্ধ শেষ হৈছিল?",
    "1975", "1975",
    [("1954", "1954"), ("1968", "1968"), ("1973", "1973")],
    "Saigon fell in April 1975 and the war ended with the reunification of Vietnam under the north. 1954 is the "
    "year of Dien Bien Phu and the Geneva partition, 1968 the Tet offensive and 1973 the Paris agreement, so the "
    "final fall is 1975.",
    "ছাইগন 1975 চনৰ এপ্ৰিলত পতিত হয় আৰু উত্তৰৰ অধীনত ভিয়েটনাম একত্ৰিত হোৱাৰ সৈতে যুদ্ধ শেষ হয়। 1954 "
    "ডিয়েন বিয়েন ফু আৰু জেনেভা বিভাজনৰ বছৰ, 1968 টেট আক্ৰমণৰ আৰু 1973 পেৰিছ চুক্তিৰ, সেয়ে অন্তিম পতন 1975।")
put(255,
    "In which year was the World Health Organization established?",
    "বিশ্ব স্বাস্থ্য সংস্থা কোন বছৰত স্থাপিত হৈছিল?",
    "1948", "1948",
    [("1945", "1945"), ("1950", "1950"), ("1952", "1952")],
    "The World Health Organization was established on 7 April 1948, a date now observed as World Health Day. "
    "1945 is the year the United Nations was founded, 1950 saw the Colombo Plan and 1952 the first polio vaccine "
    "campaigns, so the health body dates from 1948.",
    "বিশ্ব স্বাস্থ্য সংস্থা 1948 চনৰ 7 এপ্ৰিলত স্থাপিত হয়, যি দিনা এতিয়া বিশ্ব স্বাস্থ্য দিৱস হিচাপে পালন "
    "কৰা হয়। 1945 ৰাষ্ট্ৰসংঘ প্ৰতিষ্ঠাৰ বছৰ, 1950 ত কলম্বো প্লেন আৰু 1952 ত প্ৰথম পলিঅ' টিকাকৰণ অভিযান, সেয়ে "
    "স্বাস্থ্য সংস্থা 1948 ৰ।")
put(263,
    "The International Criminal Court was set up by which treaty?",
    "আন্তৰ্জাতিক অপৰাধ আদালত কোন চুক্তিৰ জৰিয়তে স্থাপিত হৈছিল?",
    "The Rome Statute", "ৰোম বিধান",
    [("The Geneva Convention", "জেনেভা সন্মিলন"), ("The Versailles Treaty", "ভাৰ্ছেই সন্ধি"),
     ("The Charter of the United Nations", "ৰাষ্ট্ৰসংঘৰ চনদ")],
    "The International Criminal Court was created by the Rome Statute of 1998 and began work at The Hague in "
    "2002. The Geneva Convention covers the laws of war, the Versailles Treaty ended the First World War and the "
    "UN Charter set up the World Court, so the criminal court rests on the Rome Statute.",
    "আন্তৰ্জাতিক অপৰাধ আদালত 1998 চনৰ ৰোম বিধানৰ দ্বাৰা সৃষ্টি হয় আৰু 2002 চনত হেগত কাম আৰম্ভ কৰে। জেনেভা "
    "সন্মিলনে যুদ্ধৰ নিয়ম সামৰে, ভাৰ্ছেই সন্ধিয়ে প্ৰথম বিশ্বযুদ্ধ অন্ত কৰে আৰু ৰাষ্ট্ৰসংঘৰ চনদে বিশ্ব আদালত "
    "স্থাপন কৰে, সেয়ে অপৰাধ আদালত ৰোম বিধানৰ ওপৰত।")
put(348,
    "Which war ended with the Treaty of Paris of 1783?",
    "কোন যুদ্ধ 1783 চনৰ পেৰিছ সন্ধিৰে শেষ হৈছিল?",
    "The American War of Independence", "আমেৰিকাৰ স্বাধীনতা যুদ্ধ",
    [("The American Civil War", "আমেৰিকাৰ গৃহযুদ্ধ"), ("The War of 1812", "1812 ৰ যুদ্ধ"),
     ("The Seven Years' War", "সাত বছৰীয়া যুদ্ধ")],
    "The Treaty of Paris of 1783 recognised the independence of the thirteen colonies and ended the war between "
    "Britain and its American colonies. The Civil War came in 1861, the War of 1812 was a later Anglo-American "
    "conflict and the Seven Years' War ended in 1763, so 1783 closes the War of Independence.",
    "1783 চনৰ পেৰিছ সন্ধিয়ে তেৰখন উপনিৱেশৰ স্বাধীনতা স্বীকাৰ কৰে আৰু ব্ৰিটেইন আৰু ইয়াৰ আমেৰিকান উপনিৱেশৰ "
    "মাজৰ যুদ্ধ অন্ত কৰে। গৃহযুদ্ধ 1861 ত, 1812 ৰ যুদ্ধ পিছৰ ইংৰাজ-আমেৰিকান সংঘৰ্ষ আৰু সাত বছৰীয়া যুদ্ধ 1763 ত "
    "শেষ হয়, সেয়ে 1783 ত স্বাধীনতা যুদ্ধৰ অন্ত।")

# ---- duplicate rows ----
put(274,
    "Who was the first Secretary of the Treasury of the United States?",
    "আমেৰিকা যুক্তৰাষ্ট্ৰৰ প্ৰথম বিত্ত সচিব কোন আছিল?",
    "Alexander Hamilton", "আলেকজেণ্ডাৰ হেমিল্টন",
    [("Thomas Jefferson", "টমাছ জেফাৰ্ছন"), ("Abraham Lincoln", "আব্ৰাহাম লিংকন"), ("John Adams", "জন এডাম্ছ")],
    "Alexander Hamilton was the first Secretary of the Treasury, from 1789, and he set up the national bank and "
    "the federal debt plan. Jefferson was the first Secretary of State, Lincoln a later president and Adams the "
    "second president, so the Treasury post belongs to Hamilton.",
    "আলেকজেণ্ডাৰ হেমিল্টন 1789 চনৰ পৰা প্ৰথম বিত্ত সচিব আছিল, আৰু তেওঁ ৰাষ্ট্ৰীয় বেংক আৰু সংঘীয় ঋণ পৰিকল্পনা "
    "প্ৰস্তুত কৰে। জেফাৰ্ছন প্ৰথম ৰাজ্য সচিব, লিংকন পিছৰ ৰাষ্ট্ৰপতি আৰু এডাম্ছ দ্বিতীয় ৰাষ্ট্ৰপতি, সেয়ে বিত্ত "
    "বিভাগৰ পদ হেমিল্টনৰ।")
put(269,
    "On which date was the armistice ending the First World War signed?",
    "প্ৰথম বিশ্বযুদ্ধৰ অন্ত কৰা যুদ্ধবিৰতি চুক্তি কোন তাৰিখে স্বাক্ষৰিত হৈছিল?",
    "11 November 1918", "11 নৱেম্বৰ 1918",
    [("28 June 1919", "28 জুন 1919"), ("11 November 1919", "11 নৱেম্বৰ 1919"), ("3 November 1918", "3 নৱেম্বৰ 1918")],
    "The armistice that stopped the fighting was signed on 11 November 1918 and took effect at eleven that "
    "morning. 28 June 1919 is the Treaty of Versailles, 11 November 1919 is a year too late and 3 November 1918 "
    "is the Austrian armistice, so the German armistice is 11 November 1918.",
    "যুদ্ধ বন্ধ কৰা যুদ্ধবিৰতি 1918 চনৰ 11 নৱেম্বৰত স্বাক্ষৰিত হয় আৰু সেই দিনাৰ এঘাৰ বজাত কাৰ্যকৰী হয়। 28 জুন "
    "1919 ভাৰ্ছেই সন্ধি, 11 নৱেম্বৰ 1919 এটা বছৰ পলম আৰু 3 নৱেম্বৰ 1918 অষ্ট্ৰিয়াৰ যুদ্ধবিৰতি, সেয়ে জাৰ্মান "
    "যুদ্ধবিৰতি 11 নৱেম্বৰ 1918।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('11 rows repaired')
