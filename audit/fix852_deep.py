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


# ---- wrong key: the row mixed Tagore's knighthood with Gandhi's medal ----
put(322,
    "Who renounced his knighthood to protest the Jallianwala Bagh massacre?",
    "জালিয়ানৱালাবাগ হত্যাকাণ্ডৰ প্ৰতিবাদত কোনে নিজৰ নাইট উপাধি ত্যাগ কৰিছিল?",
    "Rabindranath Tagore", "ৰবীন্দ্ৰনাথ ঠাকুৰ",
    [("Jawaharlal Nehru", "জৱাহৰলাল নেহৰু"), ("Mahatma Gandhi", "মহাত্মা গান্ধী"),
     ("Sardar Patel", "চৰ্দাৰ পেটেল")],
    "Rabindranath Tagore renounced his knighthood in May 1919 in protest against the Jallianwala Bagh massacre, "
    "in a letter to the Viceroy. Gandhi returned a different honour, the Kaiser-i-Hind medal, later in 1920, so "
    "the knighthood belongs to Tagore.",
    "ৰবীন্দ্ৰনাথ ঠাকুৰে 1919 চনৰ মে' মাহত জালিয়ানৱালাবাগ হত্যাকাণ্ডৰ প্ৰতিবাদত ভাইচৰয়লৈ চিঠি লিখি নিজৰ নাইট উপাধি "
    "ত্যাগ কৰিছিল। গান্ধীয়ে আন এক সন্মান কাইজাৰ-ই-হিন্দ পদক 1920 চনত ঘূৰাই দিছিল, সেয়ে নাইট উপাধি ঠাকুৰৰ।")

# ---- factual error: Jhansi was annexed in 1854, not 1853 ----
put(23,
    "Which state was annexed by Lord Dalhousie in 1856 on the grounds of misgovernment?",
    "কোন ৰাজ্য লৰ্ড ডালহৌছিয়ে 1856 চনত শাসন বিকলতাৰ অজুহাতত সংযুক্ত কৰিছিল?",
    "Awadh", "অৱধ",
    [("Jhansi", "ঝাঁসী"), ("Satara", "সাতাৰা"), ("Mysore", "মহীশূৰ")],
    "Awadh was annexed in 1856 on the ground of misgovernment, and its ruler Wajid Ali Shah was sent to Calcutta. "
    "Jhansi and Satara were taken under the Doctrine of Lapse in 1854 and 1848, and Mysore was not annexed in "
    "this way, so the 1856 annexation is Awadh.",
    "1856 চনত শাসন বিকলতাৰ অজুহাতত অৱধ সংযুক্ত কৰা হয়, আৰু ইয়াৰ শাসক ৱাজিদ আলী শাহক কলিকতালৈ পঠিওৱা হয়। ঝাঁসী "
    "আৰু সাতাৰা 1854 আৰু 1848 চনত স্বত্বলোপ নীতিৰে লোৱা হয়, আৰু মহীশূৰ এইদৰে সংযুক্ত হোৱা নাছিল, সেয়ে 1856 ৰ "
    "সংযোজন অৱধ।")

# ---- duplicate of 73: Curzon and the partition of Bengal asked twice ----
put(258,
    "Who was the Viceroy when the capital of India was shifted from Calcutta to Delhi?",
    "ভাৰতৰ ৰাজধানী কলিকতাৰ পৰা দিল্লীলৈ স্থানান্তৰিত হোৱাৰ সময়ত কোন ভাইচৰয় আছিল?",
    "Lord Hardinge", "লৰ্ড হাৰ্ডিঞ্জ",
    [("Lord Curzon", "লৰ্ড কাৰ্জন"), ("Lord Ripon", "লৰ্ড ৰিপন"), ("Lord Minto", "লৰ্ড মিণ্টো")],
    "The capital was shifted from Calcutta to Delhi in 1911, during the viceroyalty of Lord Hardinge, and the "
    "Durbar of that year announced it. Curzon partitioned Bengal in 1905, Ripon repealed that partition and "
    "Minto brought in the Morley-Minto reforms, so the capital shift belongs to Hardinge.",
    "1911 চনত কলিকতাৰ পৰা দিল্লীলৈ ৰাজধানী স্থানান্তৰিত হয় লৰ্ড হাৰ্ডিঞ্জৰ ভাইচৰয়ত্বত, আৰু সেই বছৰৰ দৰবাৰে এই "
    "ঘোষণা কৰে। কাৰ্জনে 1905 চনত বংগ বিভাজন কৰিছিল, ৰিপনে সেই বিভাজন বাতিল কৰিছিল আৰু মিণ্টোৱে মৰ্লি-মিণ্টো "
    "সংস্কাৰ আনিছিল, সেয়ে ৰাজধানী স্থানান্তৰ হাৰ্ডিঞ্জৰ।")

# ---- answer printed in the stem (year already given) ----
put(229,
    "In which year did the sepoys of Meerut rise against their British officers?",
    "কোন বছৰত মিৰাটৰ সিপাহীসকলে ব্ৰিটিছ বিষয়াসকলৰ বিৰুদ্ধে বিদ্ৰোহ কৰিছিল?",
    "1857 CE", "1857 CE",
    [("1858 CE", "1858 CE"), ("1856 CE", "1856 CE"), ("1859 CE", "1859 CE")],
    "The sepoys of Meerut rose on 10 May 1857 and marched to Delhi, where Bahadur Shah Zafar was proclaimed "
    "emperor, and the revolt spread across the north. 1858 saw the Queen's Proclamation, 1856 the annexation of "
    "Awadh and 1859 the formal end of the revolt, so the outbreak is 1857.",
    "মিৰাটৰ সিপাহীসকলে 1857 চনৰ 10 মে'ত বিদ্ৰোহ কৰি দিল্লীলৈ গৈ বাহাদুৰ শাহ জাফৰক সম্ৰাট ঘোষণা কৰে, আৰু বিদ্ৰোহ "
    "উত্তৰত বিয়পি পৰে। 1858 ত ৰাণীৰ ঘোষণাপত্ৰ, 1856 ত অৱধ সংযোজন আৰু 1859 ত বিদ্ৰোহৰ আনুষ্ঠানিক অন্ত, সেয়ে "
    "আৰম্ভণি 1857।")
put(307,
    "At which Congress session was the word 'Swaraj' first used by its president?",
    "কোন কংগ্ৰেছ অধিৱেশনত সভাপতিয়ে প্ৰথমবাৰ 'স্বৰাজ' শব্দ ব্যৱহাৰ কৰিছিল?",
    "The 1906 session", "1906 ৰ অধিৱেশন",
    [("The 1905 session", "1905 ৰ অধিৱেশন"), ("The 1907 session", "1907 ৰ অধিৱেশন"), ("The 1920 session", "1920 ৰ অধিৱেশন")],
    "Dadabhai Naoroji used the word Swaraj in his presidential address at the Calcutta session of 1906, and the "
    "Congress then adopted swaraj as its goal. The 1905 session came before the partition agitation, 1907 ended "
    "in the Surat split and 1920 saw the Non-Cooperation programme, so Swaraj was first used in 1906.",
    "দাদাভাই নৌৰজীয়ে 1906 চনৰ কলিকতা অধিৱেশনত সভাপতিৰ অভিভাষণত স্বৰাজ শব্দ ব্যৱহাৰ কৰে, আৰু তাৰ পিছত কংগ্ৰেছে "
    "স্বৰাজক লক্ষ্য হিচাপে গ্ৰহণ কৰে। 1905 ৰ অধিৱেশন বিভাজন আন্দোলনৰ আগতে, 1907 চুৰাট বিভক্তিৰে শেষ হয় আৰু "
    "1920 ত অসহযোগ কাৰ্যসূচী, সেয়ে স্বৰাজ প্ৰথমে 1906 ত।")

# ---- tautology: the key restated the stem ----
put(321,
    "Gandhi's first all-India satyagraha in 1919 was launched against which law?",
    "1919 চনত গান্ধীৰ প্ৰথম অল-ইণ্ডিয়া সত্যাগ্ৰহ কোন আইনৰ বিৰুদ্ধে আৰম্ভ হৈছিল?",
    "The Rowlatt Act", "ৰাওলাট আইন",
    [("The Vernacular Press Act", "দেশীয় ভাষা সংবাদপত্ৰ আইন"), ("The Arms Act", "অস্ত্ৰ আইন"),
     ("The Ilbert Bill", "ইলবাৰ্ট বিল")],
    "The Rowlatt Act of 1919 allowed detention without trial, and Gandhi's call for a countrywide hartal against "
    "it led to the Jallianwala Bagh massacre in April that year. The Vernacular Press Act was Curzon-era "
    "censorship, the Arms Act of 1878 restricted weapons and the Ilbert Bill was a judicial reform, so the 1919 "
    "satyagraha was against the Rowlatt Act.",
    "1919 চনৰ ৰাওলাট আইনে বিচাৰ অবিহনে আটক কৰাৰ অধিকাৰ দিছিল, আৰু ইয়াৰ বিৰুদ্ধে গান্ধীৰ দেশব্যাপী হৰতালৰ আহ্বানে "
    "সেই বছৰৰ এপ্ৰিলত জালিয়ানৱালাবাগ হত্যাকাণ্ডলৈ লৈ যায়। দেশীয় ভাষা সংবাদপত্ৰ আইন কাৰ্জনৰ সময়ৰ বাধানিষেধ, 1878 "
    "চনৰ অস্ত্ৰ আইনে অস্ত্ৰ সীমিত কৰিছিল আৰু ইলবাৰ্ট বিল ন্যায়িক সংস্কাৰ, সেয়ে 1919 ৰ সত্যাগ্ৰহ ৰাওলাট আইনৰ "
    "বিৰুদ্ধে।")

# ---- absurd distractors: three mainstream leaders made the answer obvious ----
put(121,
    "Which slogan was popularised by Bhagat Singh and his associates?",
    "ভগত সিং আৰু তেওঁৰ সংগীসকলে কোন স্ল'গান জনপ্ৰিয় কৰিছিল?",
    "Inquilab Zindabad", "ইনকিলাব জিন্দাবাদ",
    [("Do or Die", "কৰ অথবা মৰ"), ("Swaraj is my birthright", "স্বৰাজ মোৰ জন্মগত অধিকাৰ"),
     ("Jai Hind", "জয় হিন্দ")],
    "Bhagat Singh and his associates popularised Inquilab Zindabad, long live the revolution, in their writings "
    "and trials. Do or Die belongs to Gandhi's Quit India call, Swaraj is my birthright to Tilak and Jai Hind to "
    "Subhas Chandra Bose, so the revolutionary slogan is Inquilab Zindabad.",
    "ভগত সিং আৰু তেওঁৰ সংগীসকলে নিজৰ লেখা আৰু বিচাৰত ইনকিলাব জিন্দাবাদ, অৰ্থাৎ বিপ্লৱ জীয়াই থাকক, জনপ্ৰিয় "
    "কৰিছিল। কৰ অথবা মৰ গান্ধীৰ ভাৰত এৰাৰ আহ্বানৰ, স্বৰাজ মোৰ জন্মগত অধিকাৰ তিলকৰ আৰু জয় হিন্দ সুভাষ চন্দ্ৰ "
    "বসুৰ, সেয়ে বিপ্লৱী স্ল'গান ইনকিলাব জিন্দাবাদ।")
put(122,
    "Who founded the Naujawan Bharat Sabha?",
    "নৌজোৱান ভাৰত সভা কোনে প্ৰতিষ্ঠা কৰিছিল?",
    "Bhagat Singh", "ভগত সিং",
    [("Chandrashekhar Azad", "চন্দ্ৰশেখৰ আজাদ"), ("Ram Prasad Bismil", "ৰাম প্ৰসাদ বিসমিল"),
     ("Surya Sen", "সূৰ্য সেন")],
    "Bhagat Singh founded the Naujawan Bharat Sabha in 1926 at Lahore as a youth organisation of revolutionaries. "
    "Chandrashekhar Azad led the Hindustan Socialist Republican Association, Ram Prasad Bismil the Kakori action "
    "and Surya Sen the Chittagong raid, so the Naujawan Sabha is Bhagat Singh's.",
    "ভগত সিঙে 1926 চনত লাহোৰত বিপ্লৱী যুৱকসকলৰ সংগঠন নৌজোৱান ভাৰত সভা প্ৰতিষ্ঠা কৰে। চন্দ্ৰশেখৰ আজাদে হিন্দুস্তান "
    "ছ'চিয়েলিষ্ট ৰিপাব্লিকান এছ'চিয়েশ্যন, ৰাম প্ৰসাদ বিসমিলে কাকোৰি অভিযান আৰু সূৰ্য সেনে চট্টগ্ৰাম অভিযানৰ "
    "নেতৃত্ব দিছিল, সেয়ে নৌজোৱান সভা ভগত সিঙৰ।")
put(123,
    "Who threw bombs in the Central Legislative Assembly in April 1929?",
    "1929 চনৰ এপ্ৰিলত কেন্দ্ৰীয় বিধানসভাত কোনে বোমা নিক্ষেপ কৰিছিল?",
    "Bhagat Singh and B. K. Dutt", "ভগত সিং আৰু বি. কে. দত্ত",
    [("Chandrashekhar Azad and Ram Prasad Bismil", "চন্দ্ৰশেখৰ আজাদ আৰু ৰাম প্ৰসাদ বিসমিল"),
     ("Surya Sen and his group", "সূৰ্য সেন আৰু তেওঁৰ দল"), ("Khudiram Bose and Prafulla Chaki", "ক্ষুদিৰাম বসু আৰু প্ৰফুল্ল চাকী")],
    "Bhagat Singh and Batukeshwar Dutt threw two bombs in the Central Legislative Assembly on 8 April 1929 and "
    "court arrest to publicise their cause. Azad and Bismil were tied to Kakori, Surya Sen to Chittagong and "
    "Khudiram Bose to Muzaffarpur, so the Assembly bombs were thrown by Bhagat Singh and Dutt.",
    "ভগত সিং আৰু বটুকেশ্বৰ দত্তই 1929 চনৰ 8 এপ্ৰিলত কেন্দ্ৰীয় বিধানসভাত দুটা বোমা নিক্ষেপ কৰি নিজৰ উদ্দেশ্য "
    "প্ৰচাৰৰ বাবে গ্ৰেপ্তাৰ হোৱাৰ ইচ্ছা প্ৰকাশ কৰে। আজাদ আৰু বিসমিল কাকোৰিৰ, সূৰ্য সেন চট্টগ্ৰামৰ আৰু ক্ষুদিৰাম "
    "বসু মুজাফ্ফৰপুৰৰ, সেয়ে বিধানসভাৰ বোমা ভগত সিং আৰু দত্তৰ।")
put(125,
    "Who shot the British officer Saunders at Lahore?",
    "লাহোৰত ব্ৰিটিছ বিষয়া ছাউণ্ডাৰ্ছক কোনে গুলীয়াইছিল?",
    "Bhagat Singh", "ভগত সিং",
    [("Chandrashekhar Azad", "চন্দ্ৰশেখৰ আজাদ"), ("Ram Prasad Bismil", "ৰাম প্ৰসাদ বিসমিল"),
     ("Khudiram Bose", "ক্ষুদিৰাম বসু")],
    "Bhagat Singh shot the British officer Saunders at Lahore in December 1928 to avenge the lathi charge that "
    "killed Lala Lajpat Rai. Azad, Bismil and Khudiram Bose were revolutionaries of other actions, so the "
    "Saunders killing is Bhagat Singh's.",
    "লালা লাজপত ৰায়ৰ মৃত্যুৰ প্ৰতিশোধ ল'বলৈ ভগত সিঙে 1928 চনৰ ডিচেম্বৰত লাহোৰত ব্ৰিটিছ বিষয়া ছাউণ্ডাৰ্ছক গুলীয়াই। "
    "আজাদ, বিসমিল আৰু ক্ষুদিৰাম বসু আন অভিযানৰ বিপ্লৱী, সেয়ে ছাউণ্ডাৰ্ছ হত্যা ভগত সিঙৰ।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('10 rows repaired by the deep scan')
