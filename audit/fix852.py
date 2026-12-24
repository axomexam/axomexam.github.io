import json

P = 'data/exams/adre-grade-3/history/indian-history/indian-history-modern/question-001.json'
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
put(302,
    "In 1907 the Congress split into moderates and extremists at which session?",
    "1907 চনত কংগ্ৰেছ মধ্যপন্থী আৰু চৰমপন্থীত বিভক্ত হোৱা অধিৱেশনখন কোন ঠাইত হৈছিল?",
    "Surat", "চুৰাট",
    [("Calcutta", "কলিকতা"), ("Bombay", "বম্বে"), ("Madras", "মাদ্ৰাজ")],
    "The Congress session of 1907 at Surat ended in a split between the moderates led by Gokhale and the "
    "extremists led by Tilak, and the two groups met separately afterwards. Calcutta, Bombay and Madras held "
    "other sessions, so the split belongs to Surat.",
    "1907 চনৰ চুৰাট কংগ্ৰেছ অধিৱেশন গোপাল কৃষ্ণ গোখলেৰ নেতৃত্বৰ মধ্যপন্থী আৰু তিলকৰ নেতৃত্বৰ চৰমপন্থীৰ মাজত বিভক্তিৰে "
    "শেষ হয়, আৰু পিছত দুয়ো গোটে সুকীয়াকৈ সভা কৰে। কলিকতা, বম্বে আৰু মাদ্ৰাজত আন অধিৱেশন হৈছিল, সেয়ে বিভক্তি চুৰাটৰ।")

# ---- duplicate rows rebuilt on fresh facts ----
put(190,
    "Dadabhai Naoroji was elected to the British House of Commons from which constituency?",
    "দাদাভাই নৌৰজী ব্ৰিটিছ হাউছ অৱ কমনছলৈ কোন সমষ্টিৰ পৰা নিৰ্বাচিত হৈছিল?",
    "Finsbury Central", "ফিন্ছবেৰী চেণ্ট্ৰেল",
    [("Manchester South", "মাঞ্চেষ্টাৰ দক্ষিণ"), ("Birmingham East", "বাৰ্মিংহাম পূব"),
     ("Leeds North", "লিড্ছ উত্তৰ")],
    "Dadabhai Naoroji won the Finsbury Central seat in London in 1892 and became the first Indian member of the "
    "British House of Commons, where he raised the drain of wealth from India. Manchester, Birmingham and Leeds "
    "returned other members, so his seat was Finsbury Central.",
    "দাদাভাই নৌৰজীয়ে 1892 চনত লণ্ডনৰ ফিন্ছবেৰী চেণ্ট্ৰেল সমষ্টিত জয়ী হৈ ব্ৰিটিছ হাউছ অৱ কমনছৰ প্ৰথম ভাৰতীয় সদস্য "
    "হয়, আৰু তাতেই ভাৰতৰ ধন নিষ্কাশনৰ প্ৰশ্ন তোলে। মাঞ্চেষ্টাৰ, বাৰ্মিংহাম আৰু লিড্ছে আন সদস্য নিৰ্বাচিত কৰিছিল, "
    "সেয়ে তেওঁৰ সমষ্টি ফিন্ছবেৰী চেণ্ট্ৰেল।")
put(305,
    "In which year did Dadabhai Naoroji first become president of the Indian National Congress?",
    "দাদাভাই নৌৰজী প্ৰথমবাৰৰ বাবে কোন বছৰত ভাৰতীয় জাতীয় কংগ্ৰেছৰ সভাপতি হয়?",
    "1886", "1886",
    [("1885", "1885"), ("1893", "1893"), ("1906", "1906")],
    "Dadabhai Naoroji presided over the Congress for the first time in 1886, then again in 1893 and in 1906, when "
    "he used the word Swaraj in his address. 1885 is the year the Congress was founded, 1893 and 1906 are his "
    "later terms, so his first term is 1886.",
    "দাদাভাই নৌৰজীয়ে 1886 চনত প্ৰথমবাৰৰ বাবে কংগ্ৰেছৰ সভাপতিত্ব কৰে, তাৰ পিছত 1893 আৰু 1906 চনত, যেতিয়া তেওঁ "
    "অভিভাষণত স্বৰাজ শব্দ ব্যৱহাৰ কৰে। 1885 কংগ্ৰেছ প্ৰতিষ্ঠাৰ বছৰ, 1893 আৰু 1906 তেওঁৰ পিছৰ কাৰ্যকাল, সেয়ে প্ৰথম "
    "কাৰ্যকাল 1886।")
put(334,
    "Which book did Bal Gangadhar Tilak write during his imprisonment in Mandalay?",
    "বাল গংগাধৰ তিলকে মাণ্ডালেৰ কাৰাগাৰত কোন গ্ৰন্থ লিখিছিল?",
    "Gita Rahasya", "গীতা ৰহস্য",
    [("Arctic Home in the Vedas", "আৰ্কটিক হোম ইন দ্য বেদাজ"), ("Kesari", "কেছৰী"), ("Maratha", "মাৰাঠা")],
    "Tilak wrote the Gita Rahasya, his commentary on the Bhagavad Gita, during his imprisonment at Mandalay from "
    "1908 to 1914. The Arctic Home in the Vedas is his other scholarly work and Kesari and Maratha are the "
    "newspapers he ran, so the jail book is the Gita Rahasya.",
    "তিলকে 1908 ৰ পৰা 1914 লৈ মাণ্ডালেৰ কাৰাগাৰত থকা সময়ত ভগৱদগীতাৰ ভাষ্য গীতা ৰহস্য লিখিছিল। আৰ্কটিক হোম ইন দ্য "
    "বেদাজ তেওঁৰ আন গৱেষণামূলক গ্ৰন্থ আৰু কেছৰী তথা মাৰাঠা তেওঁ চলোৱা বাতৰি কাকত, সেয়ে কাৰাগাৰৰ গ্ৰন্থ গীতা ৰহস্য।")
put(47,
    "Which Governor-General annexed Punjab after the Second Anglo-Sikh War?",
    "দ্বিতীয় ইংৰাজ-শিখ যুদ্ধৰ পিছত কোন গৱৰ্ণৰ-জেনেৰেলে পাঞ্জাৱ সংযুক্ত কৰিছিল?",
    "Lord Dalhousie", "লৰ্ড ডালহৌছি",
    [("Lord Canning", "লৰ্ড ক্যানিং"), ("Lord Wellesley", "লৰ্ড ৱেলেছলি"), ("Lord Cornwallis", "লৰ্ড কৰ্নৱালিছ")],
    "Lord Dalhousie annexed Punjab in 1849 after the Second Anglo-Sikh War, and the young Maharaja Dalip Singh was "
    "pensioned off. Canning faced the revolt of 1857, Wellesley fought the Marathas and Cornwallis framed the "
    "Permanent Settlement, so the Punjab annexation is Dalhousie's.",
    "লৰ্ড ডালহৌছিয়ে 1849 চনত দ্বিতীয় ইংৰাজ-শিখ যুদ্ধৰ পিছত পাঞ্জাৱ সংযুক্ত কৰে, আৰু অল্পবয়সীয়া মহাৰাজা দলিপ "
    "সিংহক পেন্সন দিয়া হয়। ক্যানিঙে 1857 ৰ বিদ্ৰোহৰ সন্মুখীন হয়, ৱেলেছলিয়ে মাৰাঠাসকলৰ সৈতে যুঁজিছিল আৰু "
    "কৰ্নৱালিছে স্থায়ী বন্দোবস্ত কৰিছিল, সেয়ে পাঞ্জাৱ সংযোজন ডালহৌছিৰ।")
put(265,
    "In which year were Bhagat Singh, Rajguru and Sukhdev executed?",
    "ভগত সিং, ৰাজগুৰু আৰু সুখদেৱক কোন বছৰত ফাঁচী দিয়া হৈছিল?",
    "1931", "1931",
    [("1929", "1929"), ("1930", "1930"), ("1932", "1932")],
    "Bhagat Singh, Rajguru and Sukhdev were hanged at Lahore on 23 March 1931 in the Saunders murder case. 1929 "
    "is the year of the Assembly bomb case, 1930 the year of the Chittagong raid and 1932 the year of the Poona "
    "Pact, so the executions belong to 1931.",
    "ভগত সিং, ৰাজগুৰু আৰু সুখদেৱক 1931 চনৰ 23 মাৰ্চত লাহোৰত ছাউণ্ডাৰ্ছ হত্যা গোচৰত ফাঁচী দিয়া হয়। 1929 বিধানসভা "
    "বোমা গোচৰৰ বছৰ, 1930 চট্টগ্ৰাম অভিযানৰ আৰু 1932 পুনা চুক্তিৰ, সেয়ে ফাঁচী 1931 চনৰ।")
put(314,
    "Who was the first Muslim president of the Indian National Congress?",
    "ভাৰতীয় জাতীয় কংগ্ৰেছৰ প্ৰথম মুছলমান সভাপতি কোন আছিল?",
    "Badruddin Tyabji", "বদৰুদ্দিন টায়াবজী",
    [("Jawaharlal Nehru", "জৱাহৰলাল নেহৰু"), ("Bal Gangadhar Tilak", "বাল গংগাধৰ তিলক"),
     ("Dadabhai Naoroji", "দাদাভাই নৌৰজী")],
    "Badruddin Tyabji presided over the Congress session of 1887 at Madras and was the first Muslim president of "
    "the organisation. Nehru and Tilak came later, and Naoroji, though a Parsi president, was not a Muslim, so "
    "Tyabji is the answer.",
    "বদৰুদ্দিন টায়াবজীয়ে 1887 চনত মাদ্ৰাজত কংগ্ৰেছ অধিৱেশনৰ সভাপতিত্ব কৰে আৰু সংগঠনটোৰ প্ৰথম মুছলমান সভাপতি হন। "
    "নেহৰু আৰু তিলক পিছত আহিছিল, আৰু নৌৰজী পাৰ্চী সভাপতি আছিল কিন্তু মুছলমান নহয়, সেয়ে টায়াবজী শুদ্ধ।")
put(326,
    "Annie Besant's Home Rule League had its headquarters at Adyar in which city?",
    "এনি বেছাণ্টৰ হোম ৰুল লীগৰ মুখ্য কাৰ্যালয় আডিয়াৰত আছিল, কোন চহৰত?",
    "Madras", "মাদ্ৰাজ",
    [("Bombay", "বম্বে"), ("Calcutta", "কলিকতা"), ("Poona", "পুনা")],
    "Annie Besant started her Home Rule League at Madras in September 1916, with its headquarters at Adyar, while "
    "Tilak's league worked from Poona and Bombay. Calcutta had the Congress office of the moderates, so the "
    "Besant league's base was Madras.",
    "এনি বেছাণ্টে 1916 চনৰ ছেপ্টেম্বৰত মাদ্ৰাজত নিজৰ হোম ৰুল লীগ আৰম্ভ কৰে, যাৰ মুখ্য কাৰ্যালয় আডিয়াৰত আছিল, "
    "যেতিয়া তিলকৰ লীগে পুনা আৰু বম্বেৰ পৰা কাম কৰিছিল। কলিকতাত মধ্যপন্থীসকলৰ কংগ্ৰেছ কাৰ্যালয় আছিল, সেয়ে বেছাণ্টৰ "
    "লীগৰ ভিত্তি মাদ্ৰাজ।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('8 rows rebuilt: 1 stem hit, 6 duplicates, 1 wrong key')
