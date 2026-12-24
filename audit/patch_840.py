#!/usr/bin/env python3
"""Batch 840 corrections: assamese-literature/question-001.json.

Every entry below is backed by a fetched Wikipedia article; the article and the
sentence are recorded in audit/verified-...assamese-literature...json.
"""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

# index -> dict(stem=(en,as), opts={i:(en,as)}, key=int, expl=(en,as))
C = {}

C[6] = dict(
    opts={2: ('Kachari', 'কছাৰী')},
    expl=(
        "Madhava Kandali's patron was Mahamanikya, the Kachari king of the Baraha lineage who ruled in the mid "
        "fourteenth century, so the Saptakanda Ramayana belongs to the Kachari court. The Varman, Ahom and Pala "
        "dynasties are centuries away from him, and the Koch kingdom rose only in the sixteenth century.",
        "মাধৱ কন্দলীৰ পৃষ্ঠপোষক আছিল চতুৰ্দশ শতিকাৰ মাজভাগৰ বৰাহ বংশীয় কছাৰী ৰজা মহামাণিক্য, সেয়ে সপ্তকাণ্ড ৰামায়ণ "
        "কছাৰী ৰাজসভাৰ ৰচনা। বৰ্মন, আহোম আৰু পাল ৰাজবংশ তেওঁৰ সময়ৰ পৰা বহু আঁতৰত, আনহাতে কোচ ৰাজ্য ষোড়শ শতিকাতহে "
        "গঢ় লৈ উঠিছিল।"))

C[8] = dict(
    stem=("Which Assamese poet's Ramayana is the earliest translation of the Ramayana into an Indo-Aryan language?",
          "কোন অসমীয়া কবিৰ ৰামায়ণ ভাৰতীয় আৰ্য ভাষালৈ ৰামায়ণৰ আটাইতকৈ পুৰণি অনুবাদ?"),
    expl=(
        "Madhava Kandali's fourteenth-century Saptakanda Ramayana is described as the earliest translation of the "
        "Ramayana into an Indo-Aryan language, Assamese. Tulsidas and Krittibas wrote in later centuries, and Valmiki "
        "composed the original Sanskrit epic rather than a translation of it.",
        "মাধৱ কন্দলীৰ চতুৰ্দশ শতিকাৰ সপ্তকাণ্ড ৰামায়ণক ভাৰতীয় আৰ্য ভাষা অসমীয়ালৈ ৰামায়ণৰ আটাইতকৈ পুৰণি অনুবাদ বুলি "
        "কোৱা হয়। তুলসীদাস আৰু কৃত্তিবাস পৰৱৰ্তী শতিকাৰ কবি, আনহাতে বাল্মীকিয়ে মূল সংস্কৃত ৰামায়ণ ৰচনা কৰিছিল, "
        "অনুবাদ নহয়।"))

C[12] = dict(
    opts={0: ('Kaviratna Saraswati', 'কবীৰত্ন সৰস্বতী')},
    expl=(
        "The Assamese literature article lists Jayadratha-vadha as the work of Kaviratna Saraswati, beside Rudra "
        "Kandali's Satyaki-pravesa. Rudra Kandali, Madhava Kandali and Sankardeva wrote other works of different "
        "periods, so none of the three is the author of this narrative poem.",
        "অসমীয়া সাহিত্যৰ প্ৰবন্ধত জয়দ্ৰথ-বধ কবীৰত্ন সৰস্বতীৰ ৰচনা বুলি উল্লেখ আছে, ৰুদ্ৰ কন্দলীৰ সত্যকি-প্ৰৱেশৰ "
        "সমান্তৰালভাৱে। ৰুদ্ৰ কন্দলী, মাধৱ কন্দলী আৰু শংকৰদেৱে ভিন্ন সময়ৰ অন্য ৰচনা লিখিছে, সেয়ে এই আখ্যান-কাব্য "
        "তেওঁলোকৰ নহয়।"))

C[13] = dict(
    stem=("Besides Katha Bhagavata and Katha Gita, which third prose work is credited to Bhattadeva?",
          "কথা ভাগৱত আৰু কথা গীতাৰ উপৰি ভট্টদেৱৰ নামত থকা তৃতীয় গদ্য কৰ্ম কোনটো?"),
    opts={0: ('Katha Ratnavali', 'কথা ৰত্নাৱলী'),
          1: ('Katha Ramayana', 'কথা ৰামায়ণ'),
          2: ('Katha Mahabharata', 'কথা মহাভাৰত'),
          3: ('Katha Upanishad', 'কথা উপনিষদ')},
    key=0,
    expl=(
        "Bhattadeva's article lists Katha Bhagavata, Katha Gita and Katha Ratnavali as his notable works, and the "
        "Assamese literature page names the first two. No prose Katha Ramayana, Katha Mahabharata or Katha Upanishad "
        "is credited to him anywhere, so the third work is Katha Ratnavali.",
        "ভট্টদেৱৰ প্ৰবন্ধত কথা ভাগৱত, কথা গীতা আৰু কথা ৰত্নাৱলী তেওঁৰ উল্লেখযোগ্য ৰচনা হিচাপে আছে, আৰু অসমীয়া "
        "সাহিত্যৰ প্ৰবন্ধত প্ৰথম দুখনৰ নাম আছে। কথা ৰামায়ণ, কথা মহাভাৰত বা কথা উপনিষদ নামৰ কোনো গদ্য কৰ্ম তেওঁৰ "
        "নামত নাই, সেয়ে তৃতীয়খন কথা ৰত্নাৱলী।"))

C[19] = dict(
    stem=("Sankardeva wrote the drama 'Patniprasad' while he was living at which place?",
          "শংকৰদেৱে 'পত্নীপ্ৰসাদ' নাটক কোন ঠাইত থাকোঁতে লিখিছিল?"),
    opts={0: ('Gangmau', 'গাংমৌ'), 1: ('Bordowa', 'বৰদোৱা'),
          2: ('Dhuwahat', 'ধুৱাহাট'), 3: ('Barpeta', 'বৰপেটা')},
    key=0,
    expl=(
        "Sankardeva's biography says that while at Gangmau he wrote the drama Patniprasad, and that he afterwards "
        "lived alone at Gajalasuti. Bordowa is his birthplace, Dhuwahat is the place of his meeting with Madhavdev, "
        "and Barpeta is Madhavdev's later seat, so the play belongs to Gangmau.",
        "শংকৰদেৱৰ জীৱনী অনুসৰি গাংমৌত থাকোঁতে তেওঁ পত্নীপ্ৰসাদ নাটক ৰচনা কৰিছিল, তাৰ পাছত গজালাসুতিত অকলে বাস "
        "কৰিছিল। বৰদোৱা তেওঁৰ জন্মস্থান, ধুৱাহাট মাধৱদেৱৰ সৈতে মিলনৰ ঠাই আৰু বৰপেটা মাধৱদেৱৰ পৰৱৰ্তী আসন, সেয়ে "
        "নাটকখন গাংমৌৰ।"))

C[32] = dict(
    stem=("Which of these works is credited to the Vaishnavite poet Ananta Kandali?",
          "এই ৰচনাসমূহৰ কোনটো বৈষ্ণৱ কবি অনন্ত কন্দলীৰ?"),
    opts={0: ('Kumara Harana', 'কুমাৰ হৰণ'),
          1: ('Jayadratha-vadha', 'জয়দ্ৰথ-বধ'),
          2: ('Babhruvahanar Yuddha', 'বভ্ৰুবাহনৰ যুদ্ধ'),
          3: ('Satyaki-pravesa', 'সত্যকি-প্ৰৱেশ')},
    key=0,
    expl=(
        "Ananta Kandali's article lists Mahiravana Vadha, Harihara Yuddha, Vrttrasura Vadha, Kumara Harana and "
        "Sahasra Nama Vrttanta among his works. Jayadratha-vadha is Kaviratna Saraswati's, Babhruvahanar Yuddha is "
        "Harivara Vipra's and Satyaki-pravesa is Rudra Kandali's, so the other three belong to different poets.",
        "অনন্ত কন্দলীৰ প্ৰবন্ধত মহিৰাৱণ বধ, হৰিহৰ যুদ্ধ, বৃত্ৰাসুৰ বধ, কুমাৰ হৰণ আৰু সহস্ৰ নাম বৃত্তান্ত তেওঁৰ ৰচনা "
        "হিচাপে আছে। জয়দ্ৰথ-বধ কবীৰত্ন সৰস্বতীৰ, বভ্ৰুবাহনৰ যুদ্ধ হৰিবৰ বিপ্ৰৰ আৰু সত্যকি-প্ৰৱেশ ৰুদ্ৰ কন্দলীৰ, "
        "সেয়ে বাকী তিনিটা অন্য কবিৰ।"))

C[42] = dict(
    stem=("Which Satra, situated in the south-east corner of Majuli, was completed in 1654 under Banamalideva?",
          "মাজুলীৰ দক্ষিণ-পূৱ কোণত অৱস্থিত কোন সত্ৰ ১৬৫৪ চনত বনমালীদেৱৰ অধীনত সম্পূৰ্ণ হৈছিল?"),
    key=1,
    expl=(
        "The Dakhinpat Satra article places it in the south-east corner of Majuli district, records completion in "
        "1654 and names Banamalidev as its founder, with the Raasleela as its festival. Samaguri, Auniati and "
        "Kamalabari stand in Majuli too but have different founders and dates, so the year and founder point to "
        "Dakhinpat.",
        "দক্ষিণপাট সত্ৰৰ প্ৰবন্ধ অনুসৰি সত্ৰখন মাজুলী জিলাৰ দক্ষিণ-পূৱ কোণত, ১৬৫৪ চনত সম্পূৰ্ণ হৈছিল আৰু বনমালীদেৱ "
        "ইয়াৰ প্ৰতিষ্ঠাপক, উৎসৱ ৰাসলীলা। সমাগুৰি, আউনীআটী আৰু কমলাবাৰীও মাজুলীত কিন্তু তেওঁলোকৰ প্ৰতিষ্ঠাপক আৰু "
        "তাৰিখ বেলেগ, সেয়ে বছৰ আৰু প্ৰতিষ্ঠাপকে দক্ষিণপাট দেখুৱায়।"))

C[46] = dict(
    stem=("Which poet wrote at the court of the Kachari king Mahamanikya?",
          "কোন কবিয়ে কছাৰী ৰজা মহামাণিক্যৰ ৰাজসভাত ৰচনা কৰিছিল?"),
    opts={0: ('Hema Saraswati', 'হেম সৰস্বতী'),
          1: ('Madhava Kandali', 'মাধৱ কন্দলী'),
          2: ('Bhattadeva', 'ভট্টদেৱ'),
          3: ('Ram Saraswati', 'ৰাম সৰস্বতী')},
    key=1,
    expl=(
        "Madhava Kandali's article names Mahamanikya, the Kachari king of the Baraha lineage in the mid fourteenth "
        "century, as his patron. Hema Saraswati belongs to the earlier Kamata court, Bhattadeva wrote Vaishnavite "
        "prose in the seventeenth century and Ram Saraswati served the Koch kings, so the Kachari court is "
        "Kandali's.",
        "মাধৱ কন্দলীৰ প্ৰবন্ধত চতুৰ্দশ শতিকাৰ মাজভাগৰ বৰাহ বংশীয় কছাৰী ৰজা মহামাণিক্যক তেওঁৰ পৃষ্ঠপোষক বুলি কোৱা "
        "হৈছে। হেম সৰস্বতী পূৰ্বৰ কামত ৰাজসভাৰ, ভট্টদেৱে সপ্তদশ শতিকাত বৈষ্ণৱ গদ্য লিখিছিল আৰু ৰাম সৰস্বতীয়ে "
        "কোচ ৰজাৰ আশ্ৰয়ত আছিল, সেয়ে কছাৰী ৰাজসভা কন্দলীৰ।"))

C[105] = dict(
    stem=("Who wrote 'Smritir Tirtha', a biography of her father in Assamese?",
          "পিতৃৰ জীৱনী 'স্মৃতিৰ তীৰ্থ' অসমীয়াত কোনে লিখিছিল?"),
    expl=(
        "Nalini Bala Devi's works include Smritir Tirtha, which the article calls a biography on her father, along "
        "with Alakananda, Shantipath and Biswadeepa. Mamoni Raisom Goswami's life-writing is Adha Lekha Dastabej, "
        "Bezbaroa's memoir is Mor Jivan Xonwaron, and no such biography is credited to Chandraprabha Saikiani.",
        "নলিনী বালা দেৱীৰ ৰচনাত স্মৃতিৰ তীৰ্থ আছে, যিখন প্ৰবন্ধই তেওঁৰ পিতৃৰ জীৱনী বুলি কয়, লগতে অলকানন্দা, "
        "শান্তিপথ আৰু বিশ্বদীপা। মামণি ৰয়ছম গোস্বামীৰ আত্মজীৱনী আধা লিখা দস্তাবেজ, বেজবৰুৱাৰ স্মৃতিগ্ৰন্থ মোৰ "
        "জীৱন সোঁৱৰণ, আৰু চন্দ্ৰপ্ৰভা শইকীয়ানীৰ নামত এনে জীৱনী নাই।"))

C[108] = dict(
    stem=("Who wrote 'Kadam Kali', a poetry collection published in 1915?",
          "১৯১৫ চনত প্ৰকাশিত কবিতা-সংকলন 'কদম কলি' কোনে লিখিছিল?"),
    key=2,
    expl=(
        "Bezbaroa's bibliography lists Kadam Koli (1915) and Padum Koli (1968) among his poetry collections, and the "
        "national song O Mur Apunar Desh is carried in Kadam Koli. Bordoloi, Mamoni Raisom Goswami and Homen "
        "Borgohain are novelists of other periods, and none of their bibliographies contains this collection.",
        "বেজবৰুৱাৰ গ্ৰন্থপঞ্জীত কাব্যসংকলন হিচাপে কদম-কলি (১৯১৫) আৰু পদুম-কলি (১৯৬৮) আছে, আৰু ৰাষ্ট্ৰীয় গীত অ "
        "মোৰ আপোনাৰ দেশ কদম-কলিত সন্নিৱিষ্ট। বৰদলৈ, মামণি ৰয়ছম গোস্বামী আৰু হোমেন বৰগোহাঞি অন্য সময়ৰ "
        "ঔপন্যাসিক, তেওঁলোকৰ গ্ৰন্থপঞ্জীত এই সংকলন নাই।"))

C[110] = dict(
    opts={2: ('Lakshminath Bezbaroa', 'লক্ষ্মীনাথ বেজবৰুৱা')},
    expl=(
        "Bezbaroa's article groups Belimar with Jaymati Kunwari and Chakradhwaj Singha as his three historical "
        "dramas, published in 1915. Padmanath Gohain Baruah wrote Sadhani and Bhanumati, Gunabhiram Barua wrote Ram "
        "Navami, and neither Jyotiprasad Agarwala nor Hemchandra Barua is credited with Belimar.",
        "বেজবৰুৱাৰ প্ৰবন্ধত বেলিমাৰক জয়মতী কুঁৱৰী আৰু চক্ৰধ্বজ সিংহৰ লগত তেওঁৰ তিনিখন বুৰঞ্জীমূলক নাটকৰ এটা বুলি "
        "কোৱা হৈছে, ১৯১৫ চনত প্ৰকাশিত। পদ্মনাথ গোহাঞি বৰুৱাই সাধনী আৰু ভানুমতী লিখিছে, গুণাভিৰাম বৰুৱাই ৰাম "
        "নৱমী, আৰু জ্যোতি প্ৰসাদ বা হেমচন্দ্ৰ বৰুৱাৰ নামত বেলিমাৰ নাই।"))

C[113] = dict(
    stem=("Which Assamese poet is known for the poetry collection 'Kaarbala' (1923)?",
          "কোন অসমীয়া কবি ১৯২৩ চনৰ 'কাৰবালা' কবিতা-সংকলনৰ বাবে জনাজাত?"),
    expl=(
        "Raghunath Choudhary's poetry books are Xaadori (1910), Keteki (1918), Kaarbala (1923), Dohikatara (1931), "
        "Navamallika (1958) and Gulap. Chandra Kumar Agarwala, Bezbaroa and Nalini Bala Devi published other "
        "collections, so Kaarbala belongs to Choudhary, the poet known as Bihogi Kobi.",
        "ৰঘুনাথ চৌধুৰীৰ কবিতা-পুথি হ'ল শাওদৰী (১৯১০), কেতেকী (১৯১৮), কাৰবালা (১৯২৩), দহিকতৰা (১৯৩১), নৱমল্লিকা "
        "(১৯৫৮) আৰু গুলাপ। চন্দ্ৰ কুমাৰ আগৰৱালা, বেজবৰুৱা আৰু নলিনী বালা দেৱীয়ে অন্য সংকলন প্ৰকাশ কৰিছে, সেয়ে "
        "কাৰবালা বিহগী কবি চৌধুৰীৰ।"))

C[118] = dict(
    stem=("Who wrote 'Saudor Puteke Nao Meli Jai', a noted Assamese novel?",
          "উল্লেখযোগ্য অসমীয়া উপন্যাস 'সাউদৰ পুতেকে নাও মেলি যায়' কোনে লিখিছিল?"),
    key=3,
    expl=(
        "Homen Borgohain's article lists Saudor Puteke Nau Meli Jaai among his novels, beside Pita-Putra, "
        "Matsyagandha and Halodhiya Choraye Baodhan Khai. Mamoni Raisom Goswami, Rita Chowdhury and Mahim Bora are "
        "the other novelists offered, and none of their listed works carries this title.",
        "হোমেন বৰগোহাঞিৰ প্ৰবন্ধত পিতা-পুত্ৰ, মৎস্যগন্ধা আৰু হালধীয়া চৰায়ে বাওধান খায়ৰ লগত সাউদৰ পুতেকে নাও মেলি "
        "যায় উপন্যাস হিচাপে আছে। মামণি ৰয়ছম গোস্বামী, ৰীতা চৌধুৰী আৰু মহিম বৰা অন্য তিনিজন ঔপন্যাসিক, তেওঁলোকৰ "
        "তালিকাত এই শিৰোনাম নাই।"))

C[124] = dict(
    key=3,
    expl=(
        "Nabakanta Barua's article names Sagor Dekhisa as the collection of Assamese poems for which he is best "
        "known. Nilmani Phookan's collections are Surya Heno Nami Ahe Ei Nadiyedi, Manas-pratima, Phuli Thaka "
        "Suryamukhi Phultor Phale and Kabita, Raghunath Choudhary wrote Keteki and Nalini Bala Devi wrote Alakananda.",
        "নৱকান্ত বৰুৱাৰ প্ৰবন্ধত সাগৰ দেখিছাক তেওঁৰ আটাইতকৈ পৰিচিত অসমীয়া কবিতা-সংকলন বুলি কোৱা হৈছে। নীলমণি ফুকনৰ "
        "সংকলন সূৰ্য হেনো নামি আহে এই নদীদি, মনস-প্ৰতিমা, ফুলি থকা সূৰ্যমুখী ফুলৰ ফালে আৰু কবিতা, ৰঘুনাথ চৌধুৰীৰ "
        "কেতেকী আৰু নলিনী বালা দেৱীৰ অলকানন্দা।"))

C[141] = dict(
    stem=("What is the Sanskrit title of the Charyapada manuscript?",
          "চৰ্যাপদ পুথিৰ সংস্কৃত নাম কি?"),
    opts={0: ('Charyacaryavinishcaya', 'চৰ্যাচৰ্যাবিনিশ্চয়'),
          1: ('Charyagiti-koshavrtti', 'চৰ্যাগীতি-কোষবৃত্তি'),
          2: ('Charyapatha', 'চৰ্যপথ'),
          3: ('Charyasutra', 'চৰ্যসূত্ৰ')},
    key=0,
    expl=(
        "The Charyapada article gives Caryacaryavinishcaya as the Sanskrit name of the palm-leaf manuscript holding "
        "47 padas. Charyagiti-koshavrtti is the title of Munidatta's commentary on the text, and Charyapatha and "
        "Charyasutra are forms that no article records, so the manuscript's own title is the first option.",
        "চৰ্যাপদৰ প্ৰবন্ধত ৪৭ পদ থকা তালপাতৰ পুথিখনৰ সংস্কৃত নাম চৰ্যাচৰ্যাবিনিশ্চয় বুলি দিয়া আছে। চৰ্যাগীতি-কোষবৃত্তি "
        "হৈছে মুণিদত্তৰ টীকাৰ নাম, আনহাতে চৰ্যপথ আৰু চৰ্যসূত্ৰ কোনো সূত্ৰত নাই, সেয়ে পুথিৰ নিজৰ নাম প্ৰথমটো।"))

C[145] = dict(
    stem=("Who wrote the Sanskrit commentary 'Charyagiti-koshavrtti' on the Charyapada?",
          "চৰ্যাপদৰ সংস্কৃত টীকা 'চৰ্যাগীতি-কোষবৃত্তি' কোনে লিখিছিল?"),
    opts={0: ('Munidatta', 'মুণিদত্ত')},
    key=0,
    expl=(
        "The Charyapada article states that the Sanskrit commentary in the manuscript, known as Charyagiti-koshavrtti, "
        "was written by Munidatta. Luipa, Kanhapa and Sarahapa are siddhacharya poets whose songs are collected in "
        "the Charyapada, so they composed verses for the anthology and did not write its commentary.",
        "চৰ্যাপদৰ প্ৰবন্ধত পুথিৰ সংস্কৃত টীকা চৰ্যাগীতি-কোষবৃত্তি মুণিদত্তই লিখা বুলি কোৱা হৈছে। লুইপা, কাহ্নপা আৰু "
        "সৰহপা চৰ্যাপদত সংকলিত গীত ৰচনা কৰা সিদ্ধাচাৰ্য কবি, তেওঁলোকে পদ ৰচনা কৰিছে, টীকা নহয়।"))

C[146] = dict(
    opts={0: ('Hinduism', 'হিন্দু ধৰ্ম'), 1: ('Vaishnavism', 'বৈষ্ণৱ ধৰ্ম'),
          2: ('Buddhism', 'বৌদ্ধ ধৰ্ম'), 3: ('Islam', 'ইছলাম')},
    key=2,
    expl=(
        "The Charyapada article describes these as mystical Buddhist songs composed between about 1000 and 1200 CE "
        "by the siddhacharyas. Vaishnavism arrives with Sankardeva in the sixteenth century and Islam with later "
        "settlers, and the tantric vocabulary of the songs belongs to Buddhist practice rather than to either.",
        "চৰ্যাপদৰ প্ৰবন্ধই এইবোৰক প্ৰায় ১০০০-১২০০ খ্ৰীষ্টাব্দত সিদ্ধাচাৰ্যসকলে ৰচনা কৰা ৰহস্যময় বৌদ্ধ গীত বুলি "
        "বৰ্ণনা কৰিছে। বৈষ্ণৱ ধৰ্ম ষোড়শ শতিকাত শংকৰদেৱৰ সৈতে আৰু ইছলাম পৰৱৰ্তী সময়ত আহিছে, আনহাতে গীতৰ তান্ত্ৰিক "
        "শব্দাৱলী বৌদ্ধ সাধনাৰ।"))

C[148] = dict(
    stem=("The Charyapada palm-leaf manuscript carries a commentary in which language?",
          "চৰ্যাপদৰ তালপাতৰ পুথিত কোন ভাষাৰ টীকা আছে?"),
    opts={0: ('Sanskrit', 'সংস্কৃত'), 1: ('Tibetan', 'তিব্বতী'),
          2: ('Assamese', 'অসমীয়া'), 3: ('Pali', 'পালি')},
    key=0,
    expl=(
        "The Charyapada article records that the palm-leaf manuscript holds 47 padas together with a Sanskrit "
        "commentary, and that a Tibetan translation helped identify its author Munidatta. Tibetan therefore appears "
        "only as a later translation, and neither Assamese nor Pali is named as the language of the commentary.",
        "চৰ্যাপদৰ প্ৰবন্ধত ৪৭ পদৰ লগত সংস্কৃত টীকা থকা বুলি আৰু তিব্বতী অনুবাদেৰে টীকাকাৰ মুণিদত্তক চিনাক্ত কৰা বুলি "
        "আছে। সেয়ে তিব্বতী কেৱল পৰৱৰ্তী অনুবাদ, আৰু টীকাৰ ভাষা হিচাপে অসমীয়া বা পালিৰ উল্লেখ নাই।"))

C[154] = dict(
    stem=("Sankardeva instructed which poet to translate the 'Uttara Kanda' of the Ramayana?",
          "শংকৰদেৱে ৰামায়ণৰ 'উত্তৰ কাণ্ড' অনুবাদ কৰিবলৈ কোন কবিক নিৰ্দেশ দিছিল?"),
    opts={0: ('Madhavdeva', 'মাধৱদেৱ')},
    key=0,
    expl=(
        "Sankardeva's article says he translated the first canto, the Adi Kanda, himself and instructed Madhavdev to "
        "translate the last canto, the Uttara Kanda. Bhattadeva wrote the prose Katha texts, Madhava Kandali composed "
        "the fourteenth-century Saptakanda and Ram Saraswati translated the Mahabharata, so the instruction went to "
        "Madhavdev.",
        "শংকৰদেৱৰ প্ৰবন্ধ অনুসৰি তেওঁ নিজে ৰামায়ণৰ প্ৰথম কাণ্ড আদি কাণ্ড অনুবাদ কৰি মাধৱদেৱক শেষ কাণ্ড উত্তৰ কাণ্ড "
        "অনুবাদ কৰিবলৈ নিৰ্দেশ দিছিল। ভট্টদেৱে গদ্য কথা-গ্ৰন্থ লিখিছে, মাধৱ কন্দলীয়ে চতুৰ্দশ শতিকাৰ সপ্তকাণ্ড ৰচনা "
        "কৰিছে আৰু ৰাম সৰস্বতীয়ে মহাভাৰত অনুবাদ কৰিছে, সেয়ে নিৰ্দেশ মাধৱদেৱলৈ।"))

C[155] = dict(
    stem=("Sankardeva himself translated which canto of the Ramayana into Assamese?",
          "শংকৰদেৱে নিজে ৰামায়ণৰ কোন কাণ্ড অসমীয়ালৈ অনুবাদ কৰিছিল?"),
    key=2,
    expl=(
        "Sankardeva's article states that he translated the first canto of the Ramayana, the Adi Kanda, and asked "
        "Madhavdev to translate the Uttara Kanda. Madhava Kandali's Saptakanda is a separate fourteenth-century "
        "rendering, Bhattadeva wrote prose Katha works and Ram Saraswati is credited with the Mahabharata.",
        "শংকৰদেৱৰ প্ৰবন্ধত তেওঁ ৰামায়ণৰ প্ৰথম কাণ্ড আদি কাণ্ড অনুবাদ কৰি উত্তৰ কাণ্ডৰ বাবে মাধৱদেৱক কৈছিল বুলি "
        "আছে। মাধৱ কন্দলীৰ সপ্তকাণ্ড চতুৰ্দশ শতিকাৰ সুকীয়া অনুবাদ, ভট্টদেৱে গদ্য কথা লিখিছে আৰু ৰাম সৰস্বতীৰ "
        "নামত মহাভাৰত।"))

C[159] = dict(
    stem=("In which century did Madhava Kandali compose his Ramayana?",
          "মাধৱ কন্দলীয়ে কোন শতিকাত ৰামায়ণ ৰচনা কৰিছিল?"),
    opts={0: ('Fourteenth', 'চতুৰ্দশ'), 1: ('Twelfth', 'দ্বাদশ'),
          2: ('Sixteenth', 'ষোড়শ'), 3: ('Eighteenth', 'অষ্টাদশ')},
    key=0,
    expl=(
        "Madhava Kandali's patron Mahamanikya is placed in the mid fourteenth century, which dates the Saptakanda "
        "Ramayana to that century. The twelfth century comes before the Assamese literary record begins, and the "
        "sixteenth and eighteenth centuries belong to the Koch and later Ahom periods, well after Kandali.",
        "মাধৱ কন্দলীৰ পৃষ্ঠপোষক মহামাণিক্যক চতুৰ্দশ শতিকাৰ মাজভাগত ৰখা হৈছে, সেয়ে সপ্তকাণ্ড ৰামায়ণ সেই শতিকাৰ। "
        "দ্বাদশ শতিকাত অসমীয়া সাহিত্যৰ লিখিত আৰম্ভণিয়েই হোৱা নাই, আনহাতে ষোড়শ আৰু অষ্টাদশ শতিকাৰ কোচ তথা "
        "পৰৱৰ্তী আহোম যুগ।"))

C[167] = dict(
    stem=("Madhavdev composed a third chapter of the Kirtan Ghosha under which title?",
          "মাধৱদেৱে কীৰ্তন ঘোষাৰ তৃতীয় অধ্যায় কোন নামেৰে ৰচনা কৰিছিল?"),
    opts={0: ('Dhyana Varnana', 'ধ্যান বৰ্ণনা'), 1: ('Arjun Bhanjan', 'অৰ্জুন ভঞ্জন'),
          2: ('Naam Ghosha', 'নামঘোষা'), 3: ('Borgeet', 'বৰগীত')},
    key=0,
    expl=(
        "Madhavdev's article says he composed a third chapter of the Kirtan-Ghosha titled Dhyana Varnana after two "
        "chapters by Sankardeva were lost. Arjun Bhanjan is his one-act play, the Naam Ghosha is a separate book of "
        "his and the Borgeet are devotional songs, so the chapter is Dhyana Varnana.",
        "মাধৱদেৱৰ প্ৰবন্ধত শংকৰদেৱৰ দুটা অধ্যায় হেৰোৱাৰ পাছত তেওঁ ধ্যান বৰ্ণনা নামেৰে কীৰ্তন-ঘোষাৰ তৃতীয় অধ্যায় "
        "ৰচনা কৰা বুলি আছে। অৰ্জুন ভঞ্জন তেওঁৰ একাংক নাট, নামঘোষা সুকীয়া গ্ৰন্থ আৰু বৰগীত ভক্তি-সংগীত, সেয়ে "
        "অধ্যায়টো ধ্যান বৰ্ণনা।"))

C[172] = dict(
    stem=("The Borgeet tradition began in which period?",
          "বৰগীত পৰম্পৰা কোন সময়ছোৱাত আৰম্ভ হৈছিল?"),
    opts={0: ('Early sixteenth century', 'ষোড়শ শতিকাৰ আৰম্ভণি'),
          1: ('Early twelfth century', 'দ্বাদশ শতিকাৰ আৰম্ভণি'),
          2: ('Late nineteenth century', 'ঊনবিংশ শতিকাৰ শেষ'),
          3: ('Early twentieth century', 'বিংশ শতিকাৰ আৰম্ভণি')},
    key=0,
    expl=(
        "The Borgeet article gives the early 1500s to the late 1700s as the cultural origin of the form, and notes "
        "that it is contemporary with the rise of Dhrupad at the court of Man Singh Tomar. The twelfth century is "
        "the Charyapada period, and the nineteenth and twentieth centuries belong to modern Assamese literature.",
        "বৰগীতৰ প্ৰবন্ধত ষোড়শ শতিকাৰ আৰম্ভণিৰ পৰা অষ্টাদশ শতিকাৰ শেষলৈ এই ৰূপৰ সাংস্কৃতিক উৎপত্তি বুলি আৰু মনসিংহ "
        "তমৰৰ ৰাজসভাত ধ্ৰুপদৰ উত্থানৰ সমসাময়িক বুলি কোৱা হৈছে। দ্বাদশ শতিকা চৰ্যাপদৰ যুগ, আৰু ঊনবিংশ-বিংশ শতিকা "
        "আধুনিক অসমীয়া সাহিত্যৰ।"))

C[178] = dict(
    stem=("Namghars were introduced in Assam by which group of Vaishnavite saints?",
          "অসমত নামঘৰ কোন বৈষ্ণৱ গুৰুসকলে প্ৰৱৰ্তন কৰিছিল?"),
    opts={0: ('Damodardev, Madhavdev and Sankardeva', 'দামোদৰদেৱ, মাধৱদেৱ আৰু শংকৰদেৱ'),
          1: ('Bhattadeva and Harideva', 'ভট্টদেৱ আৰু হৰিদেৱ'),
          2: ('Gopaladeva and Ananta Kandali', 'গোপালদেৱ আৰু অনন্ত কন্দলী'),
          3: ('Ram Saraswati and Madhava Kandali', 'ৰাম সৰস্বতী আৰু মাধৱ কন্দলী')},
    key=0,
    expl=(
        "The Namghar article states that Namghars were introduced in Assam by the Vaishnavite saints Damodardev, "
        "Madhavdev and Sankardeva, and that a village often holds more than one. Bhattadeva, Harideva, Gopaladeva, "
        "Ananta Kandali, Ram Saraswati and Madhava Kandali hold other roles, and the page credits none of them with "
        "the prayer hall.",
        "নামঘৰৰ প্ৰবন্ধত অসমত নামঘৰ বৈষ্ণৱ গুৰু দামোদৰদেৱ, মাধৱদেৱ আৰু শংকৰদেৱে প্ৰৱৰ্তন কৰা বুলি আৰু এখন গাঁৱত "
        "একাধিক নামঘৰ থকাৰ কথা কোৱা হৈছে। ভট্টদেৱ, হৰিদেৱ, গোপালদেৱ, অনন্ত কন্দলী, ৰাম সৰস্বতী আৰু মাধৱ কন্দলী "
        "অন্য ভূমিকাৰ, তেওঁলোকক প্ৰবন্ধই নামঘৰৰ প্ৰৱৰ্তক বুলি নকয়।"))

C[183] = dict(
    stem=("Which Satra in Majuli was completed in 1653 with Swargadeo Jayadhwaj Singha as its patron king?",
          "মাজুলীৰ কোন সত্ৰ ১৬৫৩ চনত স্বৰ্গদেউ জয়ধ্বজ সিংহৰ পৃষ্ঠপোষকতাত সম্পূৰ্ণ হৈছিল?"),
    opts={2: ('Auniati Satra', 'আউনীআটী সত্ৰ')},
    key=2,
    expl=(
        "The Auniati Satra article records completion in 1653 CE, Sri Sri Niranjana Deva Goswami as first "
        "satradhikar and Swargadeo Jayadhwaj Singha as patron king. Dhuwahat is linked to Sankardeva's meeting with "
        "Madhavdev, Barpeta lies outside Majuli and Dakhinpat was completed in 1654, so the 1653 date fixes Auniati.",
        "আউনীআটী সত্ৰৰ প্ৰবন্ধত ১৬৫৩ চনত সম্পূৰ্ণ, শ্ৰী শ্ৰী নিৰঞ্জন দেৱ গোস্বামী প্ৰথম সত্ৰাধিকাৰ আৰু স্বৰ্গদেউ জয়ধ্বজ "
        "সিংহ পৃষ্ঠপোষক ৰজা বুলি আছে। ধুৱাহাট শংকৰদেৱ-মাধৱদেৱৰ মিলনৰ লগত জড়িত, বৰপেটা মাজুলীৰ বাহিৰত আৰু "
        "দক্ষিণপাট ১৬৫৪ চনত সম্পূৰ্ণ, সেয়ে ১৬৫৩য়ে আউনীআটী দেখুৱায়।"))

C[196] = dict(
    stem=("Buranji chronicles are written mainly in which language?",
          "বুৰঞ্জীসমূহ মূলতঃ কোন ভাষাত লিখা হৈছে?"),
    opts={0: ('Assamese', 'অসমীয়া'), 1: ('Sanskrit', 'সংস্কৃত'),
          2: ('Persian', 'পাৰ্ছী'), 3: ('Bengali', 'বঙালী')},
    key=0,
    expl=(
        "The Buranji article catalogues the Ahom and other chronicles under the heading Assamese, and titles such as "
        "Tungkhungia Buranji, Kachari Buranji and Kamrupar Buranji are Assamese works. Sanskrit, Persian and Bengali "
        "appear on the page as the languages of the Mughal chronicles that the buranjis are compared with.",
        "বুৰঞ্জীৰ প্ৰবন্ধত আহোম আৰু অন্য বুৰঞ্জীসমূহ অসমীয়া শিৰোনামাৰ তলত তালিকাভুক্ত, আৰু টুংখুঙীয়া বুৰঞ্জী, কছাৰী "
        "বুৰঞ্জী, কামৰূপৰ বুৰঞ্জী আদি অসমীয়া ৰচনা। সংস্কৃত, পাৰ্ছী আৰু বঙালী সেই মোগল বুৰঞ্জীসমূহৰ ভাষা যিবোৰৰ লগত "
        "তুলনা কৰা হৈছে।"))

C[197] = dict(
    stem=("Which starting year do several Ahom buranjis take as the beginning of their account?",
          "কেইবাখনো আহোম বুৰঞ্জীয়ে বৰ্ণনাৰ আৰম্ভণি হিচাপে কোন বছৰ লয়?"),
    opts={0: ('1228', '১২২৮'), 1: ('1498', '১৪৯৮'), 2: ('1681', '১৬৮১'), 3: ('1790', '১৭৯০')},
    key=0,
    expl=(
        "The Buranji article lists chronicles running from 1228 to 1660 and from 1228 to 1714, the year the Ahoms "
        "entered Assam under Sukapha. 1681 and 1790 are later spans inside the same list and 1498 belongs to no "
        "buranji in it, so the opening year is 1228.",
        "বুৰঞ্জীৰ প্ৰবন্ধত ১২২৮ৰ পৰা ১৬৬০ আৰু ১২২৮ৰ পৰা ১৭১৪ লৈকে চলা বুৰঞ্জীৰ তালিকা আছে, ১২২৮ চনত চুকাফাৰ নেতৃত্বত "
        "আহোমসকল অসমত সোমাইছিল। ১৬৮১ আৰু ১৭৯০ একে তালিকাৰ পৰৱৰ্তী সময়ছোৱা আৰু ১৪৯৮ কোনো বুৰঞ্জীত নাই, সেয়ে "
        "আৰম্ভণিৰ বছৰ ১২২৮।"))

C[206] = dict(
    key=1,
    expl=(
        "Miles Bronson published A Dictionary in Assamese and English from the American Baptist Mission Press in "
        "1867, the earliest Assamese dictionary. Hemchandra Barua's Hemkosh followed much later, Nathan Brown worked "
        "on Assamese grammar, translation and script rather than a dictionary, and Bezbaroa is a literary figure.",
        "মাইলছ ব্ৰনছনে ১৮৬৭ চনত আমেৰিকান বেপ্টিষ্ট মিছন প্ৰেছৰ পৰা A Dictionary in Assamese and English প্ৰকাশ "
        "কৰিছিল, যিখন আটাইতকৈ পুৰণি অসমীয়া অভিধান। হেমচন্দ্ৰ বৰুৱাৰ হেমকোষ বহু পাছত, নাথান ব্ৰাউনে ব্যাকৰণ, অনুবাদ "
        "আৰু লিপিত কাম কৰিছিল, আৰু বেজবৰুৱা সাহিত্যিক।"))

C[211] = dict(
    expl=(
        "The Jonaki article lists Chandra Kumar Agarwala, Hemchandra Goswami, Satyanath Borah and Kanaklal Baruah "
        "among the magazine's editors. Bezbaroa, Bordoloi and Padmanath Gohain Baruah wrote for the Jonaki era but "
        "are absent from that editor list, so the writer beside Chandra Kumar Agarwala is Hemchandra Goswami.",
        "জোনাকীৰ প্ৰবন্ধত আলোচনীখনৰ সম্পাদক হিচাপে চন্দ্ৰ কুমাৰ আগৰৱালা, হেমচন্দ্ৰ গোস্বামী, সত্যনাথ বৰা আৰু কনকলাল "
        "বৰুৱাৰ নাম আছে। বেজবৰুৱা, বৰদলৈ আৰু পদ্মনাথ গোহাঞি বৰুৱা জোনাকী যুগৰ লেখক কিন্তু সম্পাদক-তালিকাত নাই, "
        "সেয়ে চন্দ্ৰ কুমাৰৰ লগৰ সম্পাদক হেমচন্দ্ৰ গোস্বামী।"))

C[217] = dict(
    opts={1: ('Lakshminath Bezbaroa', 'লক্ষ্মীনাথ বেজবৰুৱা')},
    key=1,
    expl=(
        "Bezbaroa's article lists Belimar with Jaymati Kunwari and Chakradhwaj Singha as his historical dramas of "
        "1915. Padmanath Gohain Baruah wrote Sadhani, Hemchandra Barua wrote Kaniyar Kirtan, and neither Rajanikanta "
        "Bordoloi nor Jyotiprasad Agarwala is credited with this play.",
        "বেজবৰুৱাৰ প্ৰবন্ধত বেলিমাৰ জয়মতী কুঁৱৰী আৰু চক্ৰধ্বজ সিংহৰ লগত ১৯১৫ চনৰ বুৰঞ্জীমূলক নাটক হিচাপে আছে। "
        "পদ্মনাথ গোহাঞি বৰুৱাই সাধনী, হেমচন্দ্ৰ বৰুৱাই কনিয়াৰ কীৰ্তন লিখিছে, আৰু বৰদলৈ বা জ্যোতি প্ৰসাদৰ নামত "
        "এই নাটক নাই।"))

C[229] = dict(
    stem=("For which poetry collection did Nilmani Phookan receive the Sahitya Akademi Award in 1981?",
          "১৯৮১ চনত নীলমণি ফুকনে কোন কবিতা-সংকলনৰ বাবে সাহিত্য অকাডেমি বঁটা লাভ কৰিছিল?"),
    opts={0: ('Kobita', 'কবিতা'),
          1: ('Sagar Dekhisa', 'সাগৰ দেখিছা'),
          2: ('Phuli Thaka Suryamukhi Phultor Phale', 'ফুলি থকা সূৰ্যমুখী ফুলৰ ফালে'),
          3: ('Gulapi Jamur Lagna', 'গুলাপী জামুৰ লগ্ন')},
    key=0,
    expl=(
        "Nilmani Phookan's article records the 1981 Sahitya Akademi Award for his poetry collection Kabita, and "
        "lists Surya Heno Nami Ahe Ei Nadiyedi, Manas-pratima and Phuli Thaka Suryamukhi Phultor Phale among his "
        "works. Sagar Dekhisa is Nabakanta Barua's collection, so it cannot be the book that won Phookan this award.",
        "নীলমণি ফুকনৰ প্ৰবন্ধত কবিতা সংকলনৰ বাবে ১৯৮১ চনৰ সাহিত্য অকাডেমি বঁটা লাভৰ কথা আছে, আৰু তেওঁৰ ৰচনাত সূৰ্য "
        "হেনো নামি আহে এই নদীদি, মনস-প্ৰতিমা আৰু ফুলি থকা সূৰ্যমুখী ফুলৰ ফালে আছে। সাগৰ দেখিছা নৱকান্ত বৰুৱাৰ "
        "সংকলন, সেয়ে সেইখন এই বঁটাৰ গ্ৰন্থ নহয়।"))

C[241] = dict(
    stem=("Which Assamese writer is known for the novel 'Saudor Puteke Nao Meli Jai'?",
          "কোন অসমীয়া লেখক উপন্যাস 'সাউদৰ পুতেকে নাও মেলি যায়'ৰ বাবে জনাজাত?"),
    key=3,
    expl=(
        "Homen Borgohain's article lists Saudor Puteke Nau Meli Jaai among his novels together with Pita-Putra and "
        "Matsyagandha. Syed Abdul Malik's novels are Aghari Atmar Kahini and Surujmukhir Swapna, Mahim Bora's are "
        "Edhani Mahir Hanhi and Kathanibari Ghat, and Mamoni Raisom Goswami wrote Mamore Dhora Tarowal.",
        "হোমেন বৰগোহাঞিৰ প্ৰবন্ধত সাউদৰ পুতেকে নাও মেলি যায় পিতা-পুত্ৰ আৰু মৎস্যগন্ধাৰ লগত উপন্যাস হিচাপে আছে। "
        "চৈয়দ আব্দুল মালিকৰ উপন্যাস অঘৰী আত্মাৰ কাহিনী আৰু সূৰুজমুখীৰ স্বপ্ন, মহিম বৰাৰ এধানি মাহৰ হাঁহি আৰু "
        "কথানিবাৰী ঘাট, আৰু মামণি ৰয়ছম গোস্বামীৰ মামৰে ধৰা তৰোৱাল।"))

C[247] = dict(
    stem=("Saurabh Kumar Chaliha's story 'Ashanta Electron' won first place in a competition held by which magazine?",
          "সৌৰভ কুমাৰ চলিহাৰ 'অশান্ত ইলেক্ট্ৰন' গল্পই কোন আলোচনীৰ প্ৰতিযোগিতাত প্ৰথম স্থান পাইছিল?"),
    opts={0: ('Ramdhenu', 'ৰামধেনু'), 1: ('Jonaki', 'জোনাকী'),
          2: ('Bahi', 'বাঁহী'), 3: ('Awahan', 'আহ্বান')},
    key=0,
    expl=(
        "Chaliha's Assamese article says his story Ashanta Electron took first place in the Ramdhenu short-story "
        "competition, and that his first story was Panjab Simantar Sahajatri. Jonaki belongs to 1889 and Bahi to "
        "Bezbaroa's editorship, so neither magazine ran the competition that honoured this story.",
        "চলিহাৰ অসমীয়া প্ৰবন্ধত তেওঁৰ অশান্ত ইলেকট্ৰন গল্পই ৰামধেনুৰ চুটি গল্প প্ৰতিযোগিতাত প্ৰথম স্থান পাইছিল আৰু "
        "তেওঁৰ প্ৰথম গল্প পঞ্জাব সীমান্তৰ সহযাত্ৰী আছিল বুলি আছে। জোনাকী ১৮৮৯ চনৰ আৰু বাঁহী বেজবৰুৱাৰ সম্পাদনাৰ, "
        "সেয়ে এই গল্পক সন্মান জনোৱা প্ৰতিযোগিতা সেই আলোচনীৰ নহয়।"))

C[250] = dict(
    stem=("Which Assamese poet is known for the collection 'Phuli Thaka Suryamukhi Phultor Phale'?",
          "কোন অসমীয়া কবি 'ফুলি থকা সূৰ্যমুখী ফুলৰ ফালে' সংকলনৰ বাবে জনাজাত?"),
    key=3,
    expl=(
        "Nilmani Phookan's article lists Phuli Thaka Suryamukhi Phultor Phale, published in 1971, among his works. "
        "Nalini Bala Devi's collections are Alakananda and Sondhiyara Sur, Raghunath Choudhary wrote Keteki and "
        "Kaarbala, and Nabakanta Barua is known for Sagor Dekhisa, so this collection is Phookan's.",
        "নীলমণি ফুকনৰ প্ৰবন্ধত ১৯৭১ চনত প্ৰকাশিত ফুলি থকা সূৰ্যমুখী ফুলৰ ফালে তেওঁৰ ৰচনা হিচাপে আছে। নলিনী বালা "
        "দেৱীৰ সংকলন অলকানন্দা আৰু সন্ধিয়াৰ সূৰ, ৰঘুনাথ চৌধুৰীয়ে কেতেকী আৰু কাৰবালা লিখিছে, আৰু নৱকান্ত বৰুৱা "
        "সাগৰ দেখিছাৰ বাবে জনাজাত, সেয়ে এই সংকলন ফুকনৰ।"))

C[256] = dict(
    stem=("Which Assamese writer is known for the poetry collection 'Kadam Kali' (1915)?",
          "কোন অসমীয়া লেখক ১৯১৫ চনৰ কবিতা-সংকলন 'কদম কলি'ৰ বাবে জনাজাত?"),
    key=3,
    expl=(
        "Kadam Koli of 1915 is listed among Bezbaroa's poetry collections, and the national song O Mur Apunar Desh "
        "is printed in it. Rajanikanta Bordoloi, Homen Borgohain and Padmanath Gohain Baruah wrote novels and plays, "
        "and none of their bibliographies contains Kadam Kali.",
        "১৯১৫ চনৰ কদম-কলি বেজবৰুৱাৰ কাব্যসংকলনৰ তালিকাত আছে, আৰু ৰাষ্ট্ৰীয় গীত অ মোৰ আপোনাৰ দেশ ইয়াত "
        "সন্নিৱিষ্ট। ৰজনীকান্ত বৰদলৈ, হোমেন বৰগোহাঞি আৰু পদ্মনাথ গোহাঞি বৰুৱাই উপন্যাস আৰু নাটক লিখিছে, "
        "তেওঁলোকৰ গ্ৰন্থপঞ্জীত কদম কলি নাই।"))

C[269] = dict(
    stem=("Which writer wrote both the historical plays 'Jaymati Kunwari' and 'Chakradhwaj Singha'?",
          "কোন লেখকে 'জয়মতী কুঁৱৰী' আৰু 'চক্ৰধ্বজ সিংহ' দুয়োখন বুৰঞ্জীমূলক নাটক লিখিছিল?"),
    opts={0: ('Lakshminath Bezbaroa', 'লক্ষ্মীনাথ বেজবৰুৱা')},
    key=0,
    expl=(
        "Bezbaroa's article groups Jaymati Kunwari, Chakradhwaj Singha and Belimar as his three historical dramas, "
        "published around 1915. Padmanath Gohain Baruah wrote Sadhani, Hemchandra Barua wrote Kaniyar Kirtan and "
        "Jyotiprasad Agarwala belongs to a later generation, so both named plays are Bezbaroa's.",
        "বেজবৰুৱাৰ প্ৰবন্ধত জয়মতী কুঁৱৰী, চক্ৰধ্বজ সিংহ আৰু বেলিমাৰ তেওঁৰ তিনি বুৰঞ্জীমূলক নাটক বুলি ১৯১৫ চনৰ "
        "আশে-পাশে প্ৰকাশিত। পদ্মনাথ গোহাঞি বৰুৱাই সাধনী, হেমচন্দ্ৰ বৰুৱাই কনিয়াৰ কীৰ্তন লিখিছে আৰু জ্যোতি প্ৰসাদ "
        "আগৰৱালা পৰৱৰ্তী প্ৰজন্মৰ, সেয়ে দুয়োখন নাটক বেজবৰুৱাৰ।"))


def main():
    with open(PATH, encoding='utf8') as fh:
        data = json.load(fh)
    for idx, spec in C.items():
        q = data[idx]
        if 'stem' in spec:
            q['q']['en'], q['q']['as'] = spec['stem']
        for pos, (en, as_) in spec.get('opts', {}).items():
            q['options'][pos]['en'] = en
            q['options'][pos]['as'] = as_
        if 'key' in spec:
            q['correct'] = spec['key']
        q['explanation']['en'], q['explanation']['as'] = spec['expl']
    with open(PATH, 'w', encoding='utf8') as fh:
        fh.write(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print(f'patched {len(C)} questions')


if __name__ == '__main__':
    main()
