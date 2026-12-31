"""Per-row explanations for trending-topics/assam-gk-special.json (batch 1402).

Every key was re-checked against the fact it names; the explanations were rewritten
because 86 of the 100 only restated the answer.
"""
import json
import sys

W = {}

W[0] = (
 "Dispur became the capital of Assam in 1973, after Meghalaya was carved out and the capital moved from "
 "Shillong. It sits inside greater Guwahati, which is why Guwahati is often taken for the capital, while Jorhat "
 "and Silchar are district towns of Upper Assam and the Barak valley. "
 "Check: Dispur, 1973, inside Guwahati.",
 "1973 চনত মেঘালয় সুকীয়া ৰাজ্য হোৱাৰ পিছত ৰাজধানী শ্বিলঙৰ পৰা স্থানান্তৰিত হৈ দিছপুৰ অসমৰ ৰাজধানী হয়। ই "
 "বৃহত্তৰ গুৱাহাটীৰ ভিতৰত, সেয়ে গুৱাহাটীক ৰাজধানী বুলি ভুল কৰা হয়, আনহাতে যোৰহাট আৰু শিলচৰ ক্ৰমে উজনি অসম "
 "আৰু বৰাক উপত্যকাৰ জিলা নগৰ। পৰীক্ষা: দিছপুৰ, 1973, গুৱাহাটীৰ ভিতৰত।")

W[1] = (
 "Assam became a full state of the Indian Union on 26 January 1950, the day the Constitution came into force; "
 "before that it was a Part A state under a Governor. 15 August 1947 is Independence Day, 2 October 1950 is "
 "Gandhi Jayanti, and 26 January 1947 never carried statehood. Check: 26 January 1950.",
 "সংবিধান কাৰ্যকৰী হোৱা দিনা, 1950 চনৰ 26 জানুৱাৰীত অসম ভাৰতীয় সংঘৰ পূৰ্ণ ৰাজ্য হয়; তাৰ আগতে ই ৰাজ্যপালৰ "
 "অধীনত এ শ্ৰেণীৰ ৰাজ্য আছিল। 1947 চনৰ 15 আগষ্ট স্বাধীনতা দিৱস, 1950 চনৰ 2 অক্টোবৰ গান্ধী জয়ন্তী, আৰু "
 "1947 চনৰ 26 জানুৱাৰীত ৰাজ্যত্ব কেতিয়াও নাছিল। পৰীক্ষা: 1950 চনৰ 26 জানুৱাৰী।")

W[2] = (
 "Gopinath Bordoloi headed the first ministry of Assam and is called Lokapriya for steering the state through "
 "partition and the grouping controversy. Bimala Prasad Chaliha and Bishnuram Medhi were later Chief "
 "Ministers, and Sarat Chandra Sinha held office in the 1970s. "
 "Check: Gopinath Bordoloi, the first Chief Minister.",
 "গোপীনাথ বৰদলৈয়ে অসমৰ প্ৰথম মন্ত্ৰীসভাৰ নেতৃত্ব দিছিল আৰু দেশ বিভাজন তথা গোটবন্ধন বিতৰ্কৰ মাজেদি ৰাজ্যক "
 "পৰিচালনা কৰাৰ বাবে লোকপ্ৰিয় বোলা হয়। বীৰমলা প্ৰসাদ চলিহা আৰু বিষ্ণুৰাম মেধি পিছৰ মুখ্যমন্ত্ৰী, আৰু "
 "সৰৎ চন্দ্ৰ সিন্হাই 1970ৰ দশকত কাৰ্যভাৰ চলাইছিল। পৰীক্ষা: গোপীনাথ বৰদলৈ, প্ৰথম মুখ্যমন্ত্ৰী।")

W[3] = (
 "Sir Akbar Hydari took office as the first Governor of Assam after independence in 1947 and held the post "
 "until 1948. Sir Robert Reid had been Governor of the colonial province before 1947, Bishnuram Medhi was "
 "Chief Minister and later Governor, and Prakash Mehrotra came much later. "
 "Check: Sir Akbar Hydari, Governor from 1947.",
 "ছাৰ আকবৰ হাইদৰীয়ে 1947 চনত স্বাধীনতাৰ পিছত অসমৰ প্ৰথম ৰাজ্যপাল হিচাপে কাৰ্যভাৰ গ্ৰহণ কৰি 1948 চনলৈকে "
 "আছিল। ছাৰ ৰবাৰ্ট ৰিড 1947 চনৰ আগতে ঔপনিৱেশিক প্ৰদেশৰ ৰাজ্যপাল আছিল, বিষ্ণুৰাম মেধি মুখ্যমন্ত্ৰী আৰু "
 "পিছত ৰাজ্যপাল, আৰু প্ৰকাশ মেহৰোত্ৰা বহু পিছত আহিছিল। পৰীক্ষা: ছাৰ আকবৰ হাইদৰী, 1947 চনৰ পৰা ৰাজ্যপাল।")

W[4] = (
 "Bishnuram Medhi was the first Assamese to become Governor of Assam, serving from 1957 after his term as "
 "Chief Minister. Gopinath Bordoloi died in 1950 as Chief Minister, Dev Kanta Barooah was a Chief Minister and "
 "Union minister, and Fakhruddin Ali Ahmed became President of India, not Governor of Assam. "
 "Check: Bishnuram Medhi, Governor from 1957.",
 "বিষ্ণুৰাম মেধি অসমৰ ৰাজ্যপাল হোৱা প্ৰথম অসমীয়া, মুখ্যমন্ত্ৰীৰ কাৰ্যকালৰ পিছত 1957 চনৰ পৰা কাৰ্যভাৰ চলাইছিল। "
 "গোপীনাথ বৰদলৈ 1950 চনত মুখ্যমন্ত্ৰী হৈ থকাৰ সময়তে মৃত্যু হয়, দেৱকান্ত বৰুৱা মুখ্যমন্ত্ৰী আৰু কেন্দ্ৰীয় "
 "মন্ত্ৰী আছিল, আৰু ফখৰুদ্দিন আলি আহমেদ ভাৰতৰ ৰাষ্ট্ৰপতি হৈছিল, অসমৰ ৰাজ্যপাল নহয়। "
 "পৰীক্ষা: বিষ্ণুৰাম মেধি, 1957 চনৰ পৰা ৰাজ্যপাল।")

W[5] = (
 "The Brahmaputra is the longest river of Assam, running about 900 km through the state from Sadiya to Dhubri "
 "before entering Bangladesh. The Barak serves the southern valley, and the Dhansiri and Subansiri are its "
 "tributaries, all far shorter within Assam. "
 "Check: the Brahmaputra, Sadiya to Dhubri.",
 "ব্ৰহ্মপুত্ৰ অসমৰ আটাইতকৈ দীঘল নদী, চাদিয়াৰ পৰা ধুবুৰীলৈ ৰাজ্যখনৰ মাজেৰে প্ৰায় 900 কিলোমিটাৰ বৈ "
 "বাংলাদেশত সোমায়। বৰাকে দক্ষিণ উপত্যকাত সেৱা কৰে, আৰু ধনশিৰি ও সোৱণশিৰি তাৰ উপনদী, অসমৰ ভিতৰত "
 "সকলো বহু চুটি। পৰীক্ষা: ব্ৰহ্মপুত্ৰ, চাদিয়াৰ পৰা ধুবুৰী।")

W[6] = (
 "In Tibet the Brahmaputra is called the Tsangpo, or Yarlung Tsangpo, before it turns south and enters India. "
 "Dihang and Siang are the names it takes in Arunachal Pradesh, and Padma is the name it carries in Bangladesh "
 "after joining the Ganga. Check: Tsangpo in Tibet, Siang in Arunachal, Padma in Bangladesh.",
 "তিব্বতত ব্ৰহ্মপুত্ৰক ছাংপো বা য়াৰলুং ছাংপো বোলা হয়, দক্ষিণলৈ ঘূৰি ভাৰতত সোমোৱাৰ আগতে। দিহাং আৰু "
 "ছিয়াং অৰুণাচল প্ৰদেশত ইয়াৰ নাম, আৰু গংগাৰ সৈতে মিলি বাংলাদেশত ইয়াৰ নাম পদ্মা। "
 "পৰীক্ষা: তিব্বতত ছাংপো, অৰুণাচলত ছিয়াং, বাংলাদেশত পদ্মা।")

W[7] = (
 "The Brahmaputra enters Assam at Sadiya in the north-east corner of the state, after flowing through "
 "Arunachal Pradesh as the Siang. Pasighat lies in Arunachal, and Tinsukia and Dibrugarh are districts "
 "downstream of the entry point. Check: Sadiya, the entry point into Assam.",
 "ব্ৰহ্মপুত্ৰে অৰুণাচল প্ৰদেশৰ মাজেৰে ছিয়াং হিচাপে বৈ ৰাজ্যৰ উত্তৰ-পূব কোণৰ চাদিয়াত অসমত সোমায়। পাছিঘাট "
 "অৰুণাচলত, আৰু তিনিচুকিয়া ও ডিব্ৰুগড় প্ৰৱেশ বিন্দুৰ তলত অৱস্থিত জিলা। "
 "পৰীক্ষা: চাদিয়া, অসমত প্ৰৱেশ বিন্দু।")

W[8] = (
 "Majuli, in the Brahmaputra off Jorhat, is the largest river island in the world. Umananda is a tiny rock "
 "island with a temple, and Bhashan Char and Sandwip are islands of Bangladesh, not of Assam. "
 "Check: Majuli, the largest river island.",
 "যোৰহাটৰ সন্মুখত ব্ৰহ্মপুত্ৰৰ মাজত মাজুলী পৃথিৱীৰ আটাইতকৈ ডাঙৰ নদী-দ্বীপ। উমানন্দ মন্দিৰ থকা সৰু "
 "শিলৰ দ্বীপ, আৰু ভাষাণ চৰ ও সন্দ্বীপ বাংলাদেশৰ দ্বীপ, অসমৰ নহয়। "
 "পৰীক্ষা: মাজুলী, আটাইতকৈ ডাঙৰ নদী-দ্বীপ।")

W[9] = (
 "Majuli became India's first island district in 2016 when it was separated from Jorhat, with its headquarters "
 "at Garamur. Umananda is a temple rock, and Bhashan Char and Srirampur are not districts of Assam at all. "
 "Check: Majuli, district since 2016.",
 "মাজুলী 2016 চনত যোৰহাটৰ পৰা পৃথক হৈ ভাৰতৰ প্ৰথম দ্বীপ জিলা হয়, যাৰ সদৰ গড়মূৰত। উমানন্দ মন্দিৰৰ শিল, "
 "আৰু ভাষাণ চৰ ও শ্ৰীৰামপুৰ অসমৰ জিলা নহয়। পৰীক্ষা: মাজুলী, 2016 চনৰ পৰা জিলা।")

W[10] = (
 "The Indian one-horned rhinoceros is the state animal of Assam, protected chiefly in Kaziranga. The Asian "
 "elephant and the Royal Bengal tiger live in the state but are not its state animal, and the golden langur is "
 "a protected primate of the western hills. Check: one-horned rhinoceros, the state animal.",
 "ভাৰতীয় এশিঙীয়া গঁড় অসমৰ ৰাজ্যিক পশু, মুখ্যতঃ কাজিৰঙাত সুৰক্ষিত। এছিয়াৰ হাতী আৰু ৰয়েল বেংগল বাঘ "
 "ৰাজ্যত আছে কিন্তু ৰাজ্যিক পশু নহয়, আৰু সোণালী লাজুকী পশ্চিমৰ পাহাৰৰ সুৰক্ষিত প্ৰাইমেট। "
 "পৰীক্ষা: এশিঙীয়া গঁড়, ৰাজ্যিক পশু।")

W[11] = (
 "The white-winged wood duck, called deo haah in Assamese, is the state bird of Assam and lives in the wet "
 "forests of Upper Assam. The great hornbill is the state bird of Kerala, the peacock is the national bird, "
 "and the greater adjutant is a stork of the wetlands. "
 "Check: white-winged wood duck, the state bird.",
 "বগা-ডেউকা কাঠমাইনা, অসমীয়াত দেউ হাঁহ, অসমৰ ৰাজ্যিক চৰাই আৰু উজনি অসমৰ জলাকুল বনত থাকে। ডাঙৰ "
 "হৰ্ণবিল কেৰালাৰ ৰাজ্যিক চৰাই, ময়ূৰ ৰাষ্ট্ৰীয় চৰাই, আৰু ডাঙৰ হাড়গিলা জলাশয়ৰ চৰাই। "
 "পৰীক্ষা: বগা-ডেউকা কাঠমাইনা, ৰাজ্যিক চৰাই।")

W[12] = (
 "The Hollong, Dipterocarpus macrocarpus, is the state tree of Assam and the tall emergent tree of the "
 "evergreen forests. Sal grows in the plains but is not the state tree, teak is not native to Assam, and the "
 "banyan is a sacred fig of village squares. Check: Hollong, the state tree.",
 "হলং, ডিপ্টেৰ'কাৰ্পাছ মেক্ৰ'কাৰ্পাছ, অসমৰ ৰাজ্যিক গছ আৰু চিৰসেভা বনৰ ওখ ওপৰত থকা গছ। শাল সমতলত হয় "
 "কিন্তু ৰাজ্যিক গছ নহয়, শেগুন অসমৰ স্থানীয় নহয়, আৰু বট গাঁৱৰ চ'ৰাৰ পবিত্ৰ গছ। "
 "পৰীক্ষা: হলং, ৰাজ্যিক গছ।")

W[13] = (
 "The foxtail orchid, Kopou phool, is the state flower of Assam and the flower of the Bihu dance. Marigold and "
 "lotus are common temple and garden flowers without state status, and rhododendron is the state flower of "
 "Nagaland and Sikkim. Check: Kopou phool, the state flower.",
 "কপৌ ফুল, ফক্সটেইল অৰ্কিড, অসমৰ ৰাজ্যিক ফুল আৰু বিহু নাচৰ ফুল। গেন্দা আৰু পদুম মন্দিৰ আৰু বাৰীৰ "
 "সাধাৰণ ফুল, ৰাজ্যিক মৰ্যাদা নাই, আৰু ৰ'ড'ডেনড্ৰন নাগালেণ্ড আৰু চিকিমৰ ৰাজ্যিক ফুল। "
 "পৰীক্ষা: কপৌ ফুল, ৰাজ্যিক ফুল।")

W[14] = (
 "Kaziranga National Park holds the great majority of the world's one-horned rhinos and is the park the animal "
 "is identified with. Nameri is an elephant and rafting park, Orang has a small rhino population, and Manas is "
 "known for its tiger reserve and biosphere status. "
 "Check: Kaziranga, the rhino park.",
 "কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যানত পৃথিৱীৰ এশিঙীয়া গঁড়ৰ বৃহৎ অংশ আছে আৰু এই পশুৰ সৈতে ইয়াক চিনি পোৱা হয়। "
 "নামেৰী হাতী আৰু নৌকা-ভ্ৰমণৰ উদ্যান, ওৰাঙত অলপ গঁড় আছে, আৰু মানাহ বাঘ সংৰক্ষিত বনাঞ্চল আৰু জীৱমণ্ডল "
 "মৰ্যাদাৰ বাবে বিখ্যাত। পৰীক্ষা: কাজিৰঙা, গঁড়ৰ উদ্যান।")

W[15] = (
 "Kaziranga was inscribed as a UNESCO World Heritage Site in 1985 for its grasslands and the rhino population "
 "they carry. 1974 is the year it became a national park, 1983 is not a Kaziranga date, and 1990 belongs to "
 "other listings. Check: Kaziranga, World Heritage Site in 1985.",
 "কাজিৰঙাক 1985 চনত তাৰ পামনি আৰু তাৰ গঁড়ৰ বাবে ইউনেস্কো বিশ্ব ঐতিহ্য স্থান হিচাপে তালিকাভুক্ত কৰা "
 "হৈছিল। 1974 চনত ই ৰাষ্ট্ৰীয় উদ্যান হয়, 1983 কোনো কাজিৰঙাৰ তাৰিখ নহয়, আৰু 1990 আন তালিকাৰ। "
 "পৰীক্ষা: কাজিৰঙা, 1985 চনত বিশ্ব ঐতিহ্য স্থান।")

W[16] = (
 "Manas was declared a UNESCO World Heritage Site in 1985, in the same round as Kaziranga, and later became a "
 "biosphere reserve and a tiger reserve. 1989 is the year of its biosphere status, 1974 is Kaziranga's park "
 "year, and 1992 belongs to other sites. Check: Manas, World Heritage Site in 1985.",
 "মানাহক কাজিৰঙাৰ লগতে একেই পৰ্যায়ত 1985 চনত ইউনেস্কো বিশ্ব ঐতিহ্য স্থান ঘোষণা কৰা হৈছিল, আৰু পিছত ই "
 "জীৱমণ্ডল সংৰক্ষিত অঞ্চল আৰু বাঘ সংৰক্ষিত বনাঞ্চল হয়। 1989 তাৰ জীৱমণ্ডল মৰ্যাদাৰ বছৰ, 1974 কাজিৰঙাৰ "
 "উদ্যান বছৰ, আৰু 1992 আন স্থানৰ। পৰীক্ষা: মানাহ, 1985 চনত বিশ্ব ঐতিহ্য স্থান।")

W[17] = (
 "The Moidams of Charaideo, the burial mounds of the Ahom kings, were inscribed as a UNESCO World Heritage "
 "Site in 2024, the first cultural site from the north-east on the list. 2021, 2022 and 2023 were the years of "
 "the nomination and its deferral, not of the inscription. "
 "Check: the Moidams of Charaideo, inscribed in 2024.",
 "আহোম ৰজাসকলৰ সমাধি-স্তূপ চৰাইদেউৰ মৈদাম 2024 চনত ইউনেস্কো বিশ্ব ঐতিহ্য স্থান হিচাপে তালিকাভুক্ত হয়, "
 "তালিকাত উত্তৰ-পূৰ্বাঞ্চলৰ প্ৰথম সাংস্কৃতিক স্থান। 2021, 2022 আৰু 2023 মনোনয়ন আৰু তাৰ স্থগিতৰ বছৰ, "
 "তালিকাভুক্তিৰ নহয়। পৰীক্ষা: চৰাইদেউৰ মৈদাম, 2024 চনত তালিকাভুক্ত।")

W[18] = (
 "Chaolung Sukapha came from Mong Mao in 1228 and founded the Ahom kingdom, which lasted six hundred years. "
 "Rudra Singha and Gadadhar Singha were later Ahom kings, and Sutuphaa was an Ahom ruler of a much later "
 "generation. Check: Sukapha, 1228, the founder of the Ahom kingdom.",
 "চাওলুং চুকাফা 1228 চনত মঙ মাওৰ পৰা আহি আহোম ৰাজ্য প্ৰতিষ্ঠা কৰিছিল, যি ছশ বছৰ টিকি আছিল। ৰুদ্ৰ সিংহ "
 "আৰু গদাধৰ সিংহ পিছৰ আহোম ৰজা, আৰু সুতুফা বহু পিছৰ প্ৰজন্মৰ আহোম শাসক। "
 "পৰীক্ষা: চুকাফা, 1228, আহোম ৰাজ্যৰ প্ৰতিষ্ঠাপক।")

W[19] = (
 "The Battle of Saraighat was fought in 1671 on the Brahmaputra at Guwahati, when the Ahom fleet stopped the "
 "Mughal advance. 1662 and 1682 belong to other Mughal-Ahom campaigns, and 1769 is a date of the later Ahom "
 "decline. Check: Saraighat, 1671.",
 "শৰাইঘাটৰ যুদ্ধ 1671 চনত গুৱাহাটীত ব্ৰহ্মপুত্ৰত হৈছিল, যেতিয়া আহোম নৌসেনাই মোগলৰ অগ্ৰগতি ৰোধ কৰিছিল। "
 "1662 আৰু 1682 আন মোগল-আহোম অভিযানৰ, আৰু 1769 পিছৰ আহোম অৱক্ষয়ৰ তাৰিখ। "
 "পৰীক্ষা: শৰাইঘাট, 1671।")

W[20] = (
 "Lachit Borphukan commanded the Ahom forces at Saraighat and is remembered for the victory of 1671. Ram Singh "
 "was the Mughal commander he defeated, Chakradhwaj Singha was the Ahom king who ordered the campaign, and Atan "
 "Buragohain was a minister of the court. "
 "Check: Lachit Borphukan, the Ahom commander at Saraighat.",
 "শৰাইঘাটত আহোম বাহিনীৰ নেতৃত্ব লছিত বৰফুকনে দিছিল আৰু 1671 চনৰ বিজয়ৰ বাবে স্মৰণীয়। ৰাম সিং তেওঁ "
 "পৰাস্ত কৰা মোগল সেনাপতি, চক্ৰধ্বজ সিংহ অভিযানৰ আদেশ দিয়া আহোম ৰজা, আৰু আতন বুঢ়াগোহাঁই দৰবাৰৰ মন্ত্ৰী। "
 "পৰীক্ষা: লছিত বৰফুকন, শৰাইঘাটত আহোম সেনাপতি।")

W[21] = (
 "The Treaty of Yandabo, signed in February 1826 at the end of the First Anglo-Burmese War, handed Assam to the "
 "British. The Treaty of Calcutta of 1757 belongs to the East India Company's Bengal dealings, Seringapatam to "
 "Tipu Sultan, and Allahabad to the Mughal settlement of 1765. "
 "Check: Treaty of Yandabo, 1826.",
 "প্ৰথম ইংৰাজ-বৰ্মা যুদ্ধৰ শেষত 1826 চনৰ ফেব্ৰুৱাৰীত স্বাক্ষৰিত য়াণ্ডাব' সন্ধিয়ে অসম ব্ৰিটিছৰ হাতত "
 "সমৰ্পণ কৰে। 1757 চনৰ কলিকতা সন্ধি ইষ্ট ইণ্ডিয়া কোম্পানীৰ বংগ সম্পৰ্কীয়, শ্ৰীৰঙ্গপট্টন টিপু চুলতানৰ, "
 "আৰু এলাহাবাদ 1765 চনৰ মোগল নিষ্পত্তিৰ। পৰীক্ষা: য়াণ্ডাব' সন্ধি, 1826।")

W[22] = (
 "The Assam Accord was signed on 15 August 1985 between the central government, the state and the leaders of "
 "the Assam movement, fixing 1971 as the cut-off for citizenship. 1983 is the year of the Nellie election, "
 "1990 belongs to later agitation, and 1979 is when the movement began. "
 "Check: Assam Accord, 15 August 1985.",
 "অসম চুক্তি 1985 চনৰ 15 আগষ্টত কেন্দ্ৰ চৰকাৰ, ৰাজ্য আৰু অসম আন্দোলনৰ নেতাসকলৰ মাজত স্বাক্ষৰিত হৈ "
 "নাগৰিকত্বৰ বাবে 1971 চনক সীমা নিৰ্ধাৰণ কৰে। 1983 নেলী নিৰ্বাচনৰ বছৰ, 1990 পিছৰ আন্দোলনৰ, আৰু 1979 "
 "আন্দোলন আৰম্ভ হোৱা বছৰ। পৰীক্ষা: অসম চুক্তি, 15 আগষ্ট 1985।")

W[23] = (
 "Assam celebrates three Bihus in a year: Bohag or Rongali in April, Kati or Kongali in October and Magh or "
 "Bhogali in January. The first option mixes Bohag with Baisakh, the second uses Domahi, a name for the Magh "
 "feast, and the third brings in Ali-Ai-Ligang, a Mising festival. "
 "Check: Bohag, Kati and Magh, the three Bihus.",
 "অসমে বছৰত তিনি বিহু পালন কৰে: এপ্ৰিলত ব'হাগ বা ৰঙালী, অক্টোবৰত কাতি বা কঙালী আৰু জানুৱাৰীত মাঘ বা "
 "ভোগালী। প্ৰথম বিকল্পে ব'হাগৰ লগত বৈশাখ মিলায়, দ্বিতীয়টোৱে মাঘ ভোজৰ নাম দোমাহী ব্যৱহাৰ কৰে, আৰু "
 "তৃতীয়টোৱে মিচিং উৎসৱ আলি-আই-লিগাং আনে। পৰীক্ষা: ব'হাগ, কাতি আৰু মাঘ, তিনি বিহু।")

W[24] = (
 "Bohag Bihu, also called Rongali Bihu, falls in mid-April and opens the Assamese year with song, dance and the "
 "Husori. Magh Bihu is the January harvest feast, Kati Bihu the October lamp festival, and Raati Bihu is a "
 "night observance of the cold season, not the new year. "
 "Check: Bohag Bihu, mid-April, the Assamese new year.",
 "ব'হাগ বিহু, ৰঙালী বিহুও কোৱা হয়, এপ্ৰিল মাজত পৰে আৰু গান, নাচ আৰু হুচৰিৰে অসমীয়া বছৰ আৰম্ভ কৰে। "
 "মাঘ বিহু জানুৱাৰীৰ শস্য চপোৱা ভোজ, কাতি বিহু অক্টোবৰৰ চাকি উৎসৱ, আৰু ৰাতি বিহু শীতকালৰ ৰাতিৰ "
 "পালন, নতুন বছৰ নহয়। পৰীক্ষা: ব'হাগ বিহু, এপ্ৰিল মাজ, অসমীয়া নতুন বছৰ।")

W[25] = (
 "Magh Bihu, or Bhogali Bihu, is the harvest festival, celebrated in mid-January after the paddy is cut, with "
 "feasts in bamboo huts called bhelaghar and bonfires called meji. Raati Bihu is a night observance, Bohag "
 "Bihu is the April new year, and Kati Bihu is the October lamp festival. "
 "Check: Magh Bihu, mid-January, the harvest feast.",
 "মাঘ বিহু, ভোগালী বিহু, শস্য চপোৱা উৎসৱ, ধান কটাৰ পিছত জানুৱাৰী মাজত পালন কৰা হয়, বেলাঘৰ নামৰ বাঁহৰ "
 "ঘৰত ভোজ আৰু মেজি নামৰ জুইৰ সৈতে। ৰাতি বিহু ৰাতিৰ পালন, ব'হাগ বিহু এপ্ৰিলৰ নতুন বছৰ, আৰু কাতি বিহু "
 "অক্টোবৰৰ চাকি উৎসৱ। পৰীক্ষা: মাঘ বিহু, জানুৱাৰী মাজ, শস্য চপোৱা ভোজ।")

W[26] = (
 "Srimanta Sankardeva spread Vaishnavism in Assam from the sixteenth century, founding the Sattra and Namghar "
 "and writing the Kirtan Ghosha. Chaitanya worked in Bengal, Bhattadev was his follower who wrote Assamese "
 "prose, and Madhavdev was his chief disciple who carried the movement forward. "
 "Check: Srimanta Sankardeva, the preacher of Assam's Vaishnavism.",
 "ষোড়শ শতিকাৰ পৰা শ্ৰীমন্ত শংকৰদেৱে অসমত বৈষ্ণৱ ধৰ্ম প্ৰচাৰ কৰিছিল, সত্ৰ আৰু নামঘৰ প্ৰতিষ্ঠা কৰি কীৰ্তন "
 "ঘোষা ৰচনা কৰিছিল। চৈতন্য বংগত কাম কৰিছিল, ভট্টদেৱ তেওঁৰ অনুগামী যি অসমীয়া গদ্য লিখিছিল, আৰু "
 "মাধৱদেৱ তেওঁৰ মুখ্য শিষ্য যি আন্দোলন আগবঢ়াই নিছিল। পৰীক্ষা: শ্ৰীমন্ত শংকৰদেৱ, অসমৰ বৈষ্ণৱ ধৰ্মৰ প্ৰচাৰক।")

W[27] = (
 "Sattriya was recognised as a classical dance of India in 2000 by the Sangeet Natak Akademi, after decades of "
 "work by the Sattras to bring it out of the monastery. 1998, 2001 and 2005 are dates of other Akademi "
 "decisions, not of Sattriya's recognition. "
 "Check: Sattriya, classical status in 2000.",
 "সংগীত নাটক অকাদেমীয়ে 2000 চনত সত্ৰীয়াক ভাৰতৰ শাস্ত্ৰীয় নাচ হিচাপে স্বীকৃতি দিছিল, সত্ৰসমূহে ইয়াক "
 "মঠৰ পৰা বাহিৰলৈ অনাৰ বাবে দশকজুৰি কাম কৰাৰ পিছত। 1998, 2001 আৰু 2005 অকাদেমীৰ আন সিদ্ধান্তৰ "
 "তাৰিখ, সত্ৰীয়াৰ স্বীকৃতিৰ নহয়। পৰীক্ষা: সত্ৰীয়া, 2000 চনত শাস্ত্ৰীয় মৰ্যাদা।")

W[28] = (
 "Lakshminath Bezbaroa wrote 'O Mur Apunar Desh', the song sung as the state anthem of Assam. Jyoti Prasad "
 "Agarwala wrote the film songs and the Jyoti Sangit, Bishnu Prasad Rabha composed revolutionary songs, and "
 "Hem Barua was a poet and parliamentarian. "
 "Check: Lakshminath Bezbaroa, the author of O Mur Apunar Desh.",
 "লক্ষ্মীনাথ বেজবৰুৱাই 'অ' মোৰ আপোন দেশ' লিখিছিল, যি অসমৰ ৰাজ্যিক সংগীত হিচাপে গোৱা হয়। জ্যোতি প্ৰসাদ "
 "আগৰৱালাই চলচ্চিত্ৰ গীত আৰু জ্যোতি সংগীত ৰচনা কৰিছিল, বিষ্ণু প্ৰসাদ ৰাভাই বিপ্লৱী গীত ৰচনা কৰিছিল, "
 "আৰু হেম বৰুৱা কবি আৰু সংসদ সদস্য আছিল। পৰীক্ষা: লক্ষ্মীনাথ বেজবৰুৱা, 'অ' মোৰ আপোন দেশ'ৰ ৰচয়িতা।")

W[29] = (
 "Joymoti, the first Assamese film, was released in 1935, made by Jyoti Chitraban at Bholaguri. 1933 was the "
 "year of its shooting, 1937 belongs to the second film Indramalati, and 1948 is the year of later Assamese "
 "productions. Check: Joymoti, released 1935.",
 "প্ৰথম অসমীয়া ছবি জয়মতী 1935 চনত মুক্তি পাইছিল, জ্যোতি চিত্ৰবনত ভোলাগুৰিত নিৰ্মিত। 1933 তাৰ চিত্ৰগ্ৰহণৰ "
 "বছৰ, 1937 দ্বিতীয় ছবি ইন্দ্ৰমালতীৰ, আৰু 1948 পিছৰ অসমীয়া ছবিৰ বছৰ। পৰীক্ষা: জয়মতী, 1935 চনত মুক্তি।")

W[30] = (
 "Jyoti Prasad Agarwala directed Joymoti in 1935 and is called Rupkonwar for that work. Lakshminath Bezbaroa "
 "was a writer, Phani Sarma acted in and later directed films, and Bishnu Prasad Rabha was a composer and "
 "revolutionary rather than the director of Joymoti. "
 "Check: Jyoti Prasad Agarwala, the director of Joymoti.",
 "জ্যোতি প্ৰসাদ আগৰৱালাই 1935 চনত জয়মতী পৰিচালনা কৰিছিল আৰু সেই কামৰ বাবে ৰূপকোঁৱৰ বোলা হয়। লক্ষ্মীনাথ "
 "বেজবৰুৱা লেখক, ফণী শৰ্মাই অভিনয় কৰি পিছত ছবি পৰিচালনা কৰিছিল, আৰু বিষ্ণু প্ৰসাদ ৰাভা সংগীতকাৰ আৰু "
 "বিপ্লৱী, জয়মতীৰ পৰিচালক নহয়। পৰীক্ষা: জ্যোতি প্ৰসাদ আগৰৱালা, জয়মতীৰ পৰিচালক।")

W[31] = (
 "Arunodoi, started in 1846 by the American Baptist Mission at Sibsagar, was the first newspaper of Assam and "
 "the beginning of Assamese prose journalism. The Assam Tribune came in 1939, Dainik Janambhumi much later, "
 "and Asam Hitoishi was a later nineteenth-century paper. "
 "Check: Arunodoi, 1846, the first Assamese newspaper.",
 "1846 চনত শিৱসাগৰত আমেৰিকান বেপ্টিষ্ট মিছনে আৰম্ভ কৰা অৰুণোদই অসমৰ প্ৰথম বাতৰি কাকত আৰু অসমীয়া "
 "গদ্য সাংবাদিকতাৰ আৰম্ভণি। অসম ট্ৰিবিউন 1939 চনত, দৈনিক জনমভূমি বহু পিছত, আৰু অসম হিতৈষী উনবিংশ "
 "শতিকাৰ পিছৰ কাকত। পৰীক্ষা: অৰুণোদই, 1846, প্ৰথম অসমীয়া বাতৰি কাকত।")

W[32] = (
 "Lakshminath Bezbaroa carries the title Sahityarathi, the charioteer of literature, for his stories, novels, "
 "plays and the Burhi Aair Sadhu collection. Hemchandra Goswami was a scholar and editor, Padmanath Gohain "
 "Baruah the first president of the Sahitya Sabha, and Chandra Kumar Agarwala a poet and editor. "
 "Check: Sahityarathi, the title of Lakshminath Bezbaroa.",
 "লক্ষ্মীনাথ বেজবৰুৱাই সাহিত্যৰথী উপাধি বহন কৰে, তেওঁৰ গল্প, উপন্যাস, নাটক আৰু বুঢ়ী আইৰ সাধু সংকলনৰ "
 "বাবে। হেমচন্দ্ৰ গোস্বামী পণ্ডিত আৰু সম্পাদক, পদ্মনাথ গোহাঞি বৰুৱা সাহিত্য সভাৰ প্ৰথম সভাপতি, আৰু "
 "চন্দ্ৰকুমাৰ আগৰৱালা কবি আৰু সম্পাদক। পৰীক্ষা: সাহিত্যৰথী, লক্ষ্মীনাথ বেজবৰুৱাৰ উপাধি।")

W[33] = (
 "Jyoti Prasad Agarwala is called Rupkonwar, the prince of beauty, for his films, songs and poetry. Parvati "
 "Prasad Baruva was a lyricist and actor, Bishnu Prasad Rabha is Kalaguru, and Khagen Mahanta was a Bihu and "
 "folk singer. Check: Rupkonwar, the title of Jyoti Prasad Agarwala.",
 "জ্যোতি প্ৰসাদ আগৰৱালাক ৰূপকোঁৱৰ, সৌন্দৰ্যৰ ৰাজকোঁৱৰ, বোলা হয়, তেওঁৰ ছবি, গীত আৰু কবিতাৰ বাবে। পাৰ্বতী "
 "প্ৰসাদ বৰুৱা গীতিকাৰ আৰু অভিনেতা, বিষ্ণু প্ৰসাদ ৰাভা কলাগুৰু, আৰু খগেন মহন্ত বিহু আৰু লোক সংগীতৰ "
 "শিল্পী। পৰীক্ষা: ৰূপকোঁৱৰ, জ্যোতি প্ৰসাদ আগৰৱালাৰ উপাধি।")

W[34] = (
 "Bishnu Prasad Rabha is Kalaguru, the teacher of the arts, for his songs, dance, painting and his work among "
 "the peasantry. Bhupen Hazarika was a singer and film maker, Hemango Biswas a folk singer of the IPTA, and "
 "Jyoti Prasad Agarwala is Rupkonwar. "
 "Check: Kalaguru, the title of Bishnu Prasad Rabha.",
 "বিষ্ণু প্ৰসাদ ৰাভা কলাগুৰু, কলাৰ গুৰু, তেওঁৰ গীত, নাচ, চিত্ৰ আৰু কৃষকৰ মাজত কামৰ বাবে। ভূপেন হাজৰিকা "
 "গায়ক আৰু চলচ্চিত্ৰ নিৰ্মাতা, হেমাঙ্গ বিশ্বাস আই পি টি এৰ লোক সংগীতৰ শিল্পী, আৰু জ্যোতি প্ৰসাদ "
 "আগৰৱালা ৰূপকোঁৱৰ। পৰীক্ষা: কলাগুৰু, বিষ্ণু প্ৰসাদ ৰাভাৰ উপাধি।")

W[35] = (
 "Dr Bhupen Hazarika is called the Bard of the Brahmaputra for the river imagery that runs through his songs. "
 "Bishnu Prasad Rabha, Jyoti Prasad Agarwala and Khagen Mahanta were all major figures of Assamese music, but "
 "the river title belongs to Hazarika alone. "
 "Check: the Bard of the Brahmaputra, Dr Bhupen Hazarika.",
 "ড° ভূপেন হাজৰিকাক ব্ৰহ্মপুত্ৰৰ গীতিকাৰ বোলা হয়, তেওঁৰ গীতত নদীৰ প্ৰতিচ্ছবি বিৰাজমান। বিষ্ণু প্ৰসাদ "
 "ৰাভা, জ্যোতি প্ৰসাদ আগৰৱালা আৰু খগেন মহন্ত অসমীয়া সংগীতৰ প্ৰধান ব্যক্তি, কিন্তু নদীৰ উপাধি কেৱল "
 "হাজৰিকাৰ। পৰীক্ষা: ব্ৰহ্মপুত্ৰৰ গীতিকাৰ, ড° ভূপেন হাজৰিকা।")

W[36] = (
 "Gopinath Bordoloi received the Bharat Ratna in 1999, the first and so far only Assamese to be so honoured, "
 "for his role in keeping Assam within India during the grouping debate. Jyoti Prasad Agarwala, Bhupen "
 "Hazarika and Bishnuram Medhi received other honours, not the Bharat Ratna. "
 "Check: Gopinath Bordoloi, Bharat Ratna 1999.",
 "গোপীনাথ বৰদলৈয়ে 1999 চনত ভাৰত ৰত্ন পাইছিল, এয়া পৰ্যন্ত সন্মানিত একমাত্ৰ অসমীয়া, গোটবন্ধন বিতৰ্কৰ "
 "সময়ত অসমক ভাৰতৰ ভিতৰত ৰখাৰ ভূমিকাৰ বাবে। জ্যোতি প্ৰসাদ আগৰৱালা, ভূপেন হাজৰিকা আৰু বিষ্ণুৰাম মেধিয়ে "
 "আন সন্মান পাইছিল, ভাৰত ৰত্ন নহয়। পৰীক্ষা: গোপীনাথ বৰদলৈ, 1999 চনত ভাৰত ৰত্ন।")

W[37] = (
 "Asia's first oil well was drilled at Digboi in Upper Assam in 1866, and the town still carries the oldest "
 "working refinery in India. Rudrasagar, Naharkatia and Moran are later oil fields of the same belt, opened in "
 "the twentieth century. Check: Digboi, Asia's first oil well.",
 "এছিয়াৰ প্ৰথম তেলৰ কুঁৱা 1866 চনত উজনি অসমৰ ডিগবৈত খন্দা হৈছিল, আৰু নগৰখনে এতিয়াও ভাৰতৰ আটাইতকৈ "
 "পুৰণি চলি থকা শোধনাগাৰ বহন কৰে। ৰুদ্ৰসাগৰ, নাহৰকটীয়া আৰু মৰাণ একেই অঞ্চলৰ পিছৰ তেল ক্ষেত্ৰ, "
 "বিংশ শতিকাত আৰম্ভ হোৱা। পৰীক্ষা: ডিগবৈ, এছিয়াৰ প্ৰথম তেলৰ কুঁৱা।")

W[38] = (
 "The Digboi Refinery, set up in 1901 by the Assam Oil Company, was the first oil refinery in India and is "
 "still the oldest working one. Guwahati came in 1962 as the first public sector refinery, Bongaigaon in the "
 "1970s and Numaligarh in 2000. Check: Digboi Refinery, 1901, the first in India.",
 "1901 চনত আছাম অইল কোম্পানীয়ে স্থাপন কৰা ডিগবৈ শোধনাগাৰ ভাৰতৰ প্ৰথম তেল শোধনাগাৰ আৰু এতিয়াও "
 "আটাইতকৈ পুৰণি চলি থকা। গুৱাহাটী 1962 চনত প্ৰথম ৰাজহুৱা খণ্ডৰ শোধনাগাৰ হিচাপে, বঙাইগাঁও 1970ৰ দশকত "
 "আৰু নুমলীগড় 2000 চনত। পৰীক্ষা: ডিগবৈ শোধনাগাৰ, 1901, ভাৰতৰ প্ৰথম।")

W[39] = (
 "Maniram Dewan planted tea on his own account at Chengalimora and was hanged in 1858 for his part in the "
 "events of 1857, so he is remembered as the first Assamese tea planter and a martyr. Piyali Barua was a "
 "martyr of the same year, Anandaram Dhekial Phukan a reformer of education, and Hemchandra Deka a later "
 "figure. Check: Maniram Dewan, tea planter and martyr of 1857.",
 "মণিৰাম দেৱানে চেঙেলিমৰাত নিজৰ হিচাপত চাহ ৰুইছিল আৰু 1857 চনৰ ঘটনাত অংশ লোৱাৰ বাবে 1858 চনত ফাঁচি "
 "দিয়া হৈছিল, সেয়ে তেওঁ প্ৰথম অসমীয়া চাহ খেতিয়ক আৰু শ্বহীদ হিচাপে স্মৰণীয়। পীয়লি বৰুৱা একেই বছৰৰ "
 "শ্বহীদ, আনন্দৰাম ঢেকিয়াল ফুকন শিক্ষাৰ সংস্কাৰক, আৰু হেমচন্দ্ৰ ডেকা পিছৰ ব্যক্তি। "
 "পৰীক্ষা: মণিৰাম দেৱান, চাহ খেতিয়ক আৰু 1857 ৰ শ্বহীদ।")

W[40] = (
 "Assam is the largest tea-producing state of India, growing more than half the national crop from the "
 "Brahmaputra and Barak valleys. West Bengal is second with the Darjeeling and Dooars gardens, and Tamil Nadu "
 "and Kerala grow tea only in the Nilgiri and High Range pockets. "
 "Check: Assam, more than half of India's tea.",
 "অসম ভাৰতৰ আটাইতকৈ ডাঙৰ চাহ উৎপাদক ৰাজ্য, ব্ৰহ্মপুত্ৰ আৰু বৰাক উপত্যকাৰ পৰা ৰাষ্ট্ৰীয় উৎপাদনৰ আধাতকৈ "
 "বেছি উৎপাদন কৰে। পশ্চিমবঙ্গ দ্বিতীয়, দাৰ্জিলিং আৰু ডুৱাৰ্ছ বাগিচাৰ সৈতে, আৰু তামিলনাডু ও কেৰালাই "
 "কেৱল নীলগিৰি আৰু হাই ৰেঞ্জ অঞ্চলত চাহ কৰে। পৰীক্ষা: অসম, ভাৰতৰ আধাতকৈ বেছি চাহ।")

W[41] = (
 "Muga silk is called the golden silk of Assam for its natural golden colour and is reared only in the state. "
 "Tasar is a wild silk of central India, pat is the white mulberry silk of Assam, and eri is the peace silk "
 "spun from emptied cocoons. Check: Muga, the golden silk.",
 "মুগা ৰেচমক প্ৰাকৃতিক সোণালী ৰঙৰ বাবে অসমৰ সোণালী ৰেচম কোৱা হয় আৰু ই কেৱল ৰাজ্যখনত পোহা হয়। তছৰ "
 "মধ্য ভাৰতৰ বনৰীয়া ৰেচম, পাট অসমৰ বগা মালবেৰী ৰেচম, আৰু এৰী ৰিক্ত গুটিটোৰ পৰা কটা শান্তিৰ ৰেচম। "
 "পৰীক্ষা: মুগা, সোণালী ৰেচম।")

W[42] = (
 "The first session of the Assam Sahitya Sabha was held at Sivasagar in 1917, the year the Sabha was founded. "
 "Jorhat, Nagaon and Guwahati hosted later sessions, and Guwahati became its permanent home only much later. "
 "Check: Sivasagar, 1917, the first Sahitya Sabha session.",
 "অসম সাহিত্য সভাৰ প্ৰথম অধিৱেশন 1917 চনত শিৱসাগৰত অনুষ্ঠিত হৈছিল, যি বছৰ সভা প্ৰতিষ্ঠা হৈছিল। যোৰহাট, "
 "নগাঁও আৰু গুৱাহাটীয়ে পিছৰ অধিৱেশন আয়োজন কৰিছিল, আৰু গুৱাহাটী বহু পিছত ইয়াৰ স্থায়ী ঘৰ হ'ল। "
 "পৰীক্ষা: শিৱসাগৰ, 1917, প্ৰথম সাহিত্য সভা অধিৱেশন।")

W[43] = (
 "Padmanath Gohain Baruah was the first president of the Assam Sahitya Sabha in 1917 and is called the father "
 "of the Assamese novel. Lakshminath Bezbaroa and Hemchandra Goswami were founding figures of the Sabha but "
 "not its first president, and Chandradhar Barua was a later president and poet. "
 "Check: Padmanath Gohain Baruah, first president, 1917.",
 "পদ্মনাথ গোহাঞি বৰুৱা 1917 চনত অসম সাহিত্য সভাৰ প্ৰথম সভাপতি আৰু অসমীয়া উপন্যাসৰ পিতৃ বোলা হয়। "
 "লক্ষ্মীনাথ বেজবৰুৱা আৰু হেমচন্দ্ৰ গোস্বামী সভাৰ প্ৰতিষ্ঠাপক ব্যক্তি কিন্তু প্ৰথম সভাপতি নহয়, আৰু "
 "চন্দ্ৰধৰ বৰুৱা পিছৰ সভাপতি আৰু কবি। পৰীক্ষা: পদ্মনাথ গোহাঞি বৰুৱা, প্ৰথম সভাপতি, 1917।")

W[44] = (
 "Gauhati University was established in 1948 as the first university of the north-east, taking over from "
 "Cotton College. 1947 is the year of independence, 1950 the year Assam became a full state, and 1946 predates "
 "the university's act. Check: Gauhati University, 1948.",
 "গুৱাহাটী বিশ্ববিদ্যালয় 1948 চনত উত্তৰ-পূৰ্বাঞ্চলৰ প্ৰথম বিশ্ববিদ্যালয় হিচাপে স্থাপিত হয়, কটন কলেজৰ "
 "পৰা দায়িত্ব লৈ। 1947 স্বাধীনতাৰ বছৰ, 1950 অসম পূৰ্ণ ৰাজ্য হোৱা বছৰ, আৰু 1946 বিশ্ববিদ্যালয়ৰ আইনৰ "
 "আগৰ। পৰীক্ষা: গুৱাহাটী বিশ্ববিদ্যালয়, 1948।")

W[45] = (
 "Assam Medical College at Dibrugarh, opened in 1947 from the Berry White Medical School, is the first medical "
 "college of Assam and of the north-east. Gauhati Medical College came in 1960, Silchar Medical College in "
 "1968 and Jorhat Medical College in 2010. "
 "Check: Assam Medical College, Dibrugarh, 1947.",
 "বেৰী হোৱাইট মেডিকেল স্কুলৰ পৰা 1947 চনত আৰম্ভ হোৱা ডিব্ৰুগড়ৰ অসম মেডিকেল কলেজ অসম আৰু "
 "উত্তৰ-পূৰ্বাঞ্চলৰ প্ৰথম চিকিৎসা মহাবিদ্যালয়। গুৱাহাটী মেডিকেল কলেজ 1960, শিলচৰ 1968 আৰু যোৰহাট "
 "2010 চনত। পৰীক্ষা: অসম মেডিকেল কলেজ, ডিব্ৰুগড়, 1947।")

W[46] = (
 "Shillong was the capital of Assam from 1874 until 1972, first as the capital of the province and then of the "
 "state, because the hill station was cooler and healthier than the valley. Jorhat, Dibrugarh and Guwahati "
 "were district towns, though Guwahati was the commercial centre. "
 "Check: Shillong, the capital before Dispur.",
 "শ্বিলঙ 1874 চনৰ পৰা 1972 চনলৈ অসমৰ ৰাজধানী আছিল, প্ৰথমে প্ৰদেশৰ আৰু পিছত ৰাজ্যৰ, কাৰণ পাহাৰীয়া "
 "নগৰখন উপত্যকাতকৈ শীতল আৰু স্বাস্থ্যকৰ আছিল। যোৰহাট, ডিব্ৰুগড় আৰু গুৱাহাটী জিলা নগৰ আছিল, যদিও "
 "গুৱাহাটী বাণিজ্যিক কেন্দ্ৰ আছিল। পৰীক্ষা: শ্বিলঙ, দিছপুৰৰ আগৰ ৰাজধানী।")

W[47] = (
 "The capital of Assam moved from Shillong to Dispur in 1973, after Meghalaya became a separate state in 1972 "
 "and took Shillong with it. 1970 and 1972 are the years of the decision and of Meghalaya's statehood, and "
 "1975 is later than the move. Check: Dispur, capital from 1973.",
 "মেঘালয় 1972 চনত সুকীয়া ৰাজ্য হৈ শ্বিলঙক লৈ যোৱাৰ পিছত 1973 চনত অসমৰ ৰাজধানী শ্বিলঙৰ পৰা দিছপুৰলৈ "
 "স্থানান্তৰিত হয়। 1970 আৰু 1972 সিদ্ধান্ত আৰু মেঘালয়ৰ ৰাজ্যত্বৰ বছৰ, আৰু 1975 স্থানান্তৰৰ পিছৰ। "
 "পৰীক্ষা: দিছপুৰ, 1973 চনৰ পৰা ৰাজধানী।")

W[48] = (
 "Deepor Beel, the wetland on the south-western edge of Guwahati, is the only Ramsar site of Assam, listed in "
 "2002 for its migratory waterfowl. Sonbeel is the largest wetland by area but not a Ramsar site, and "
 "Chandubi and Urpad Beel are smaller lakes of the plains. "
 "Check: Deepor Beel, the only Ramsar site of Assam.",
 "গুৱাহাটীৰ দক্ষিণ-পশ্চিম সীমাৰ জলাশয় দীপৰ বিল অসমৰ একমাত্ৰ ৰামছাৰ স্থান, 2002 চনত পৰিভ্ৰমী জলচৰৰ "
 "বাবে তালিকাভুক্ত। শোণবিল মাটিৰ হিচাপত আটাইতকৈ ডাঙৰ জলাশয় কিন্তু ৰামছাৰ স্থান নহয়, আৰু চান্দুবি ও "
 "উৰপদ বিল সমতলৰ সৰু হ্ৰদ। পৰীক্ষা: দীপৰ বিল, অসমৰ একমাত্ৰ ৰামছাৰ স্থান।")

W[49] = (
 "The Union Cabinet granted Assamese the status of a classical language in 2024, along with Marathi, Pali, "
 "Prakrit and Bengali. 2011 and 2020 were years of earlier demands and committee work, and 2022 saw no such "
 "decision. Check: Assamese, classical language status in 2024.",
 "কেন্দ্ৰীয় মন্ত্ৰীসভাই 2024 চনত মাৰাঠী, পালি, প্ৰাকৃত আৰু বঙালীৰ লগতে অসমীয়াক শাস্ত্ৰীয় ভাষাৰ মৰ্যাদা "
 "দিছিল। 2011 আৰু 2020 পূৰ্বৰ দাবী আৰু সমিতিৰ কামৰ বছৰ, আৰু 2022 চনত তেনে সিদ্ধান্ত নহ'ল। "
 "পৰীক্ষা: অসমীয়া, 2024 চনত শাস্ত্ৰীয় ভাষাৰ মৰ্যাদা।")

W[50] = (
 "Assam covers 78,438 square kilometres, the figure the state's own records and the census use. 22,327 is the "
 "area of Meghalaya, 55,000 is closer to Arunachal's forest area and 92,400 does not match any north-eastern "
 "state. Check: Assam, 78,438 sq km.",
 "অসমৰ মাটিকালি 78,438 বৰ্গ কিলোমিটাৰ, ৰাজ্যৰ নিজা অভিলেখ আৰু লোকপিয়লে ব্যৱহাৰ কৰা সংখ্যা। 22,327 "
 "মেঘালয়ৰ মাটিকালি, 55,000 অৰুণাচলৰ বনাঞ্চলৰ ওচৰত, আৰু 92,400 কোনো উত্তৰ-পূৰ্বাঞ্চলীয় ৰাজ্যৰ সৈতে "
 "নিমিলে। পৰীক্ষা: অসম, 78,438 বৰ্গ কিমি।")

W[51] = (
 "Assam has seven national parks: Kaziranga, Manas, Nameri, Orang, Dibru-Saikhowa, Raimona and Dihing Patkai, "
 "the last two added in 2021. Five and six were the counts before those two were notified, and eight would "
 "count a sanctuary that is not a park. Check: seven national parks.",
 "অসমত সাতখন ৰাষ্ট্ৰীয় উদ্যান আছে: কাজিৰঙা, মানাহ, নামেৰী, ওৰাং, ডিব্ৰু-শৈখোৱা, ৰাইমনা আৰু "
 "দিহিং পাটকাই, শেষৰ দুখন 2021 চনত যোগ হৈছিল। পাঁচ আৰু ছয় তাৰ আগৰ সংখ্যা, আৰু আঠ হ'লে উদ্যান নোহোৱা "
 "অভয়াৰণ্য গণনা কৰা হ'ব। পৰীক্ষা: সাতখন ৰাষ্ট্ৰীয় উদ্যান।")

W[52] = (
 "Kaziranga was declared a national park in 1974, the first in Assam, after being a reserve forest and a game "
 "sanctuary. Manas, Nameri and Dibru-Saikhowa became parks later, so none of them can be the first. "
 "Check: Kaziranga, the first national park of Assam, 1974.",
 "কাজিৰঙা 1974 চনত ৰাষ্ট্ৰীয় উদ্যান ঘোষিত হয়, অসমত প্ৰথম, সংৰক্ষিত বন আৰু চিকাৰ অভয়াৰণ্য হোৱাৰ পিছত। "
 "মানাহ, নামেৰী আৰু ডিব্ৰু-শৈখোৱা পিছত উদ্যান হয়, গতিকে কোনোটোৱেই প্ৰথম নহয়। "
 "পৰীক্ষা: কাজিৰঙা, অসমৰ প্ৰথম ৰাষ্ট্ৰীয় উদ্যান, 1974।")

W[53] = (
 "Orang National Park, about 79 square kilometres on the north bank in Darrang and Sonitpur, is the smallest "
 "national park of Assam. Nameri is about 200, Dibru-Saikhowa about 340 and Manas about 950 square kilometres. "
 "Check: Orang, the smallest national park.",
 "দৰং আৰু শোণিতপুৰত উত্তৰ পাৰত প্ৰায় 79 বৰ্গ কিলোমিটাৰৰ ওৰাং ৰাষ্ট্ৰীয় উদ্যান অসমৰ আটাইতকৈ সৰু "
 "ৰাষ্ট্ৰীয় উদ্যান। নামেৰী প্ৰায় 200, ডিব্ৰু-শৈকোৱা প্ৰায় 340 আৰু মানাহ প্ৰায় 950 বৰ্গ কিলোমিটাৰ। "
 "পৰীক্ষা: ওৰাং, আটাইতকৈ সৰু ৰাষ্ট্ৰীয় উদ্যান।")

W[54] = (
 "Chakrashila Wildlife Sanctuary in Dhubri district is famous for its golden langur, protected in the hills "
 "above the Brahmaputra. Garampani and Bornadi are smaller sanctuaries of the hills, and Pobitora is the rhino "
 "sanctuary near Guwahati. Check: Chakrashila, the golden langur sanctuary.",
 "ধুবুৰী জিলাৰ চক্ৰশিলা অভয়াৰণ্য নিজৰ সোণালী লাজুকীৰ বাবে বিখ্যাত, ব্ৰহ্মপুত্ৰৰ ওপৰৰ পাহাৰত সুৰক্ষিত। "
 "গৰমপানী আৰু বৰনদী পাহাৰৰ সৰু অভয়াৰণ্য, আৰু পবিতৰা গুৱাহাটীৰ ওচৰৰ গঁড়ৰ অভয়াৰণ্য। "
 "পৰীক্ষা: চক্ৰশিলা, সোণালী লাজুকীৰ অভয়াৰণ্য।")

W[55] = (
 "Manas was declared a biosphere reserve in 1989, the first in Assam and among the first in the north-east, "
 "before its World Heritage listing. 1990 is the year of the Manas tiger reserve notification, and Kaziranga "
 "and Nameri are not biosphere reserves. Check: Manas, biosphere reserve in 1989.",
 "মানাহ 1989 চনত জীৱমণ্ডল সংৰক্ষিত অঞ্চল ঘোষিত হয়, অসমত প্ৰথম আৰু উত্তৰ-পূৰ্বাঞ্চলত আগশাৰীৰ, বিশ্ব "
 "ঐতিহ্য তালিকাৰ আগতে। 1990 মানাহ বাঘ সংৰক্ষিত বনাঞ্চলৰ অধিসূচনাৰ বছৰ, আৰু কাজিৰঙা ও নামেৰী জীৱমণ্ডল "
 "সংৰক্ষিত অঞ্চল নহয়। পৰীক্ষা: মানাহ, 1989 চনত জীৱমণ্ডল সংৰক্ষিত অঞ্চল।")

W[56] = (
 "The Brahmaputra is called the Sorrow of Assam because its annual floods drown the valley, breach embankments "
 "and erode thousands of hectares of bank. The Barak floods the southern valley but is smaller, and the "
 "Subansiri and Dhansiri are tributaries that flood only their own reaches. "
 "Check: the Brahmaputra, the sorrow of Assam.",
 "ব্ৰহ্মপুত্ৰক অসমৰ দুখ বোলা হয়, কাৰণ তাৰ বছৰেকীয়া বানে উপত্যকা বুৰায়, বান্ধ ভাঙে আৰু হাজাৰ হেক্টৰ পাৰ "
 "ক্ষয় কৰে। বৰাকে দক্ষিণ উপত্যকা বুৰায় কিন্তু সৰু, আৰু সোৱণশিৰি ও ধনশিৰি কেৱল নিজৰ অংশত বানপানী "
 "কৰা উপনদী। পৰীক্ষা: ব্ৰহ্মপুত্ৰ, অসমৰ দুখ।")

W[57] = (
 "The Subansiri, coming from Arunachal with a huge catchment, is the largest tributary of the Brahmaputra "
 "inside Assam. The Barak is a separate river system of the southern valley, and the Manas and Dhansiri are "
 "smaller tributaries of the north and south banks. "
 "Check: the Subansiri, the largest tributary in Assam.",
 "অৰুণাচলৰ পৰা বিশাল জলগ্ৰহণ অঞ্চল লৈ অহা সোৱণশিৰি অসমৰ ভিতৰত ব্ৰহ্মপুত্ৰৰ আটাইতকৈ ডাঙৰ উপনদী। বৰাক "
 "দক্ষিণ উপত্যকাৰ সুকীয়া নদী ব্যৱস্থা, আৰু মানাহ ও ধনশিৰি উত্তৰ আৰু দক্ষিণ পাৰৰ সৰু উপনদী। "
 "পৰীক্ষা: সোৱণশিৰি, অসমত আটাইতকৈ ডাঙৰ উপনদী।")

W[58] = (
 "Umananda, the temple rock in the Brahmaputra at Guwahati, is described as the smallest inhabited river island "
 "in the world, with a temple and a few residents. Majuli is the largest river island, and Bhashan Char and "
 "Sandwip are large islands of Bangladesh. "
 "Check: Umananda, the smallest inhabited river island.",
 "গুৱাহাটীত ব্ৰহ্মপুত্ৰৰ মাজত মন্দিৰৰ শিল উমানন্দক পৃথিৱীৰ আটাইতকৈ সৰু জনবসতিপূৰ্ণ নদী-দ্বীপ বুলি কোৱা "
 "হয়, এটা মন্দিৰ আৰু অলপ বাসিন্দাৰ সৈতে। মাজুলী আটাইতকৈ ডাঙৰ নদী-দ্বীপ, আৰু ভাষাণ চৰ ও সন্দ্বীপ "
 "বাংলাদেশৰ ডাঙৰ দ্বীপ। পৰীক্ষা: উমানন্দ, আটাইতকৈ সৰু জনবসতিপূৰ্ণ নদী-দ্বীপ।")

W[59] = (
 "Sonbeel in Karimganj district is the largest wetland of Assam by area, a lake that swells in the monsoon and "
 "is used for fisher and paddy farming. Deepor Beel is the Ramsar site, and Chandubi and Urpad Beel are much "
 "smaller lakes of Kamrup and Goalpara. "
 "Check: Sonbeel, Karimganj, the largest wetland.",
 "কৰিমগঞ্জ জিলাৰ শোণবিল মাটিকালিৰ হিচাপত অসমৰ আটাইতকৈ ডাঙৰ জলাশয়, বৰ্ষাকালত ওফন্দি পৰা হ্ৰদ যি মাছ "
 "ধৰা আৰু ধান খেতিত ব্যৱহৃত হয়। দীপৰ বিল ৰামছাৰ স্থান, আৰু চান্দুবি ও উৰপদ বিল কমৰূপ আৰু গোৱালপাৰাৰ "
 "বহু সৰু হ্ৰদ। পৰীক্ষা: শোণবিল, কৰিমগঞ্জ, আটাইতকৈ ডাঙৰ জলাশয়।")

W[60] = (
 "Haflong in Dima Hasao district is the only hill station of Assam, set among the Borail range at about a "
 "thousand metres. Umrangso is a smaller hill town of the same district, and Diphu and Hamren are the "
 "headquarters of the Karbi Anglong districts, not hill stations. "
 "Check: Haflong, Dima Hasao, the hill station.",
 "ডিমা হাছাও জিলাৰ হাফলং অসমৰ একমাত্ৰ পাহাৰীয়া নগৰ, বাৰাইল শ্ৰেণীৰ মাজত প্ৰায় এক হাজাৰ মিটাৰ উচ্চতাত। "
 "উমৰাংছ' একেই জিলাৰ সৰু পাহাৰীয়া নগৰ, আৰু দিফু ও হামৰেন কাৰ্বি আংলং জিলাৰ সদৰ, পাহাৰীয়া নগৰ নহয়। "
 "পৰীক্ষা: হাফলং, ডিমা হাছাও, পাহাৰীয়া নগৰ।")

W[61] = (
 "Guwahati is called the Gateway of North East India because the Brahmaputra crossing, the main railway line "
 "and the largest airport of the region all meet there. Tezpur, Jorhat and Silchar are regional towns reached "
 "only after crossing Guwahati. Check: Guwahati, the gateway of the north-east.",
 "গুৱাহাটীক উত্তৰ-পূৰ্বাঞ্চলৰ প্ৰৱেশদ্বাৰ কোৱা হয়, কাৰণ ব্ৰহ্মপুত্ৰৰ সেতু, মূল ৰেলপথ আৰু অঞ্চলৰ আটাইতকৈ "
 "ডাঙৰ বিমানবন্দৰ তাতেই মিলে। টেজপুৰ, যোৰহাট আৰু শিলচৰ অঞ্চলীয় নগৰ, গুৱাহাটী পাৰ হৈহে পোৱা যায়। "
 "পৰীক্ষা: গুৱাহাটী, উত্তৰ-পূৰ্বাঞ্চলৰ প্ৰৱেশদ্বাৰ।")

W[62] = (
 "Jorhat is called the cultural capital of Assam for its Sattras, its literary institutions and the "
 "Sahitya Sabha activity centred there. Nagaon is an old town of the central valley, Sivasagar is the Ahom "
 "capital, and Guwahati is the commercial and political centre. "
 "Check: Jorhat, the cultural capital.",
 "যোৰহাটক অসমৰ সাংস্কৃতিক ৰাজধানী কোৱা হয়, তাৰ সত্ৰ, সাহিত্য প্ৰতিষ্ঠান আৰু তাত কেন্দ্ৰিত সাহিত্য সভাৰ "
 "কামৰ বাবে। নগাঁও মধ্য উপত্যকাৰ পুৰণি নগৰ, শিৱসাগৰ আহোম ৰাজধানী, আৰু গুৱাহাটী বাণিজ্যিক আৰু ৰাজনৈতিক "
 "কেন্দ্ৰ। পৰীক্ষা: যোৰহাট, সাংস্কৃতিক ৰাজধানী।")

W[63] = (
 "Dibrugarh is called the Tea City of India because the largest concentration of tea gardens and a major "
 "auction centre lie around it. Jorhat is the research town, Tinsukia an industrial town and Silchar the "
 "Barak valley's city. Check: Dibrugarh, the tea city.",
 "ডিব্ৰুগড়ক ভাৰতৰ চাহ নগৰী কোৱা হয়, কাৰণ আটাইতকৈ বেছি চাহ বাগিচা আৰু এটা প্ৰধান নিলাম কেন্দ্ৰ তাৰ "
 "চাৰিওফালে। যোৰহাট গৱেষণা নগৰ, তিনিচুকিয়া উদ্যোগ নগৰ আৰু শিলচৰ বৰাক উপত্যকাৰ চহৰ। "
 "পৰীক্ষা: ডিব্ৰুগড়, চাহ নগৰী।")

W[64] = (
 "Sualkuchi, the weaving town on the north bank near Guwahati, is called the Manchester of Assam for its "
 "handloom industry. Jorhat, Nagaon and Barpeta have weaving traditions too but no such title, which belongs "
 "to the town that produces Muga and pat silk on a commercial scale. "
 "Check: Sualkuchi, the Manchester of Assam.",
 "গুৱাহাটীৰ ওচৰত উত্তৰ পাৰৰ বোৱা নগৰ শুৱালকুছিক তাৰ হাতত বোৱা উদ্যোগৰ বাবে অসমৰ মাঞ্চেষ্টাৰ কোৱা হয়। "
 "যোৰহাট, নগাঁও আৰু বৰপেটাৰো বোৱা পৰম্পৰা আছে কিন্তু তেনে উপাধি নাই, যি বাণিজ্যিক পৰিসৰত মুগা আৰু "
 "পাট ৰেচম উৎপাদন কৰা নগৰখনৰ। পৰীক্ষা: শুৱালকুছি, অসমৰ মাঞ্চেষ্টাৰ।")

W[65] = (
 "Purandar Singha was the last Ahom king, placed on the throne by the British in 1833 and removed in 1838 "
 "when the province was annexed. Chandrakanta Singha ruled earlier in the nineteenth century, Rudra Singha in "
 "the early eighteenth and Kamaleswar Singha at its end. "
 "Check: Purandar Singha, the last Ahom king.",
 "পুৰন্দৰ সিংহ আটাইতকৈ শেষৰ আহোম ৰজা, 1833 চনত ব্ৰিটিছে সিংহাসনত বহুৱাইছিল আৰু 1838 চনত প্ৰদেশ "
 "সংযুক্ত কৰি আঁতৰাইছিল। চন্দ্ৰকান্ত সিংহ উনবিংশ শতিকাৰ আগতে, ৰুদ্ৰ সিংহ অষ্টাদশ শতিকাৰ আৰম্ভণিত আৰু "
 "কমলেশ্বৰ সিংহ তাৰ শেষত শাসন কৰিছিল। পৰীক্ষা: পুৰন্দৰ সিংহ, শেষ আহোম ৰজা।")

W[66] = (
 "The Rang Ghar at Sivasagar, the two-storeyed oval pavilion for royal sports and festivals, was built by King "
 "Pramatta Singha in the eighteenth century. Kareng Ghar and Talatal Ghar are the palace buildings of "
 "Rudra Singha's line, and Jaisagar is a tank, not a pavilion. "
 "Check: Rang Ghar, built by Pramatta Singha.",
 "শিৱসাগৰৰ ৰংঘৰ, ৰাজকীয় ক্ৰীড়া আৰু উৎসৱৰ বাবে দুমহলীয়া ডিম্বাকৃতিৰ মণ্ডপ, অষ্টাদশ শতিকাত ৰজা "
 "প্ৰমত্ত সিংহই বনাইছিল। কাৰেংঘৰ আৰু তলাতল ঘৰ ৰুদ্ৰ সিংহৰ বংশৰ ৰাজপ্ৰাসাদ, আৰু জয়সাগৰ পুখুৰী, মণ্ডপ নহয়। "
 "পৰীক্ষা: ৰংঘৰ, প্ৰমত্ত সিংহই নিৰ্মাণ কৰা।")

W[67] = (
 "Rudra Singha, who ruled from 1696 to 1714, took the title Buddha Swarganarayan and is remembered for the "
 "Ahom revival after the Mughal wars. Siva Singha, Pramatta Singha and Rajeswar Singha were later kings of "
 "the same dynasty with their own titles. "
 "Check: Rudra Singha, called Buddha Swarganarayan.",
 "1696 চনৰ পৰা 1714 চনলৈ শাসন কৰা ৰুদ্ৰ সিংহই বুদ্ধ স্বৰ্গনাৰায়ণ উপাধি লৈছিল আৰু মোগল যুদ্ধৰ পিছত আহোম "
 "পুনৰুত্থানৰ বাবে স্মৰণীয়। শিৱ সিংহ, প্ৰমত্ত সিংহ আৰু ৰাজেশ্বৰ সিংহ একেই বংশৰ পিছৰ ৰজা, নিজৰ নিজৰ "
 "উপাধিৰ সৈতে। পৰীক্ষা: ৰুদ্ৰ সিংহ, বুদ্ধ স্বৰ্গনাৰায়ণ বোলা।")

W[68] = (
 "Ram Singh commanded the Mughal army that Aurangzeb sent against Assam and was defeated at Saraighat in 1671 "
 "by Lachit Borphukan's fleet. Mir Jumla had invaded Assam earlier in 1662, Islam Khan was a Mughal governor "
 "of Bengal, and Dara Shukoh was a Mughal prince. "
 "Check: Ram Singh, the general defeated at Saraighat.",
 "ঔৰংজেৱে অসমৰ বিৰুদ্ধে পঠোৱা মোগল সেনাৰ নেতৃত্ব ৰাম সিংহই দিছিল আৰু 1671 চনত শৰাইঘাটত লছিত বৰফুকনৰ "
 "নৌসেনাই তেওঁক পৰাস্ত কৰিছিল। মীৰ জুমলাই 1662 চনত আগতে অসম আক্ৰমণ কৰিছিল, ইছলাম খান বংগৰ মোগল "
 "ৰাজ্যপাল, আৰু দাৰা শুকো মোগল ৰাজকুমাৰ। পৰীক্ষা: ৰাম সিংহ, শৰাইঘাটত পৰাস্ত সেনাপতি।")

W[69] = (
 "Viswa Singha founded the Koch dynasty in the early sixteenth century and ruled from Kamatapur. Naranarayan "
 "and Chilarai were his sons who expanded the kingdom, and Raghu Dev was a later Koch ruler of the eastern "
 "branch. Check: Viswa Singha, the founder of the Koch dynasty.",
 "ষোড়শ শতিকাৰ আৰম্ভণিতে বিশ্ব সিংহই কছ ৰাজবংশ প্ৰতিষ্ঠা কৰি কমতাপুৰৰ পৰা শাসন কৰিছিল। নৰনাৰায়ণ আৰু "
 "চিলাৰায় তেওঁৰ পুত্ৰ যি ৰাজ্য বিস্তাৰ কৰিছিল, আৰু ৰঘু দেৱ পূব শাখাৰ পিছৰ কছ শাসক। "
 "পৰীক্ষা: বিশ্ব সিংহ, কছ ৰাজবংশৰ প্ৰতিষ্ঠাপক।")

W[70] = (
 "Naranarayan was the most famous Koch king, ruling in the sixteenth century with his brother Chilarai as "
 "commander, and his court patronised Sankardeva. Chilarai was the general, Raghu Dev a later ruler, and Viswa "
 "Singha the founder of the dynasty. "
 "Check: Naranarayan, the most famous Koch king.",
 "নৰনাৰায়ণ আটাইতকৈ বিখ্যাত কছ ৰজা, ষোড়শ শতিকাত ভাতৃ চিলাৰায়ক সেনাপতি কৰি শাসন কৰিছিল, আৰু তেওঁৰ "
 "দৰবাৰে শংকৰদেৱক পৃষ্ঠপোষকতা কৰিছিল। চিলাৰায় সেনাপতি, ৰঘু দেৱ পিছৰ শাসক, আৰু বিশ্ব সিংহ বংশৰ "
 "প্ৰতিষ্ঠাপক। পৰীক্ষা: নৰনাৰায়ণ, আটাইতকৈ বিখ্যাত কছ ৰজা।")

W[71] = (
 "Madhava Kandali translated the Ramayana into Assamese in the fourteenth century, the earliest major work in "
 "the language. Sankardeva and Madhavdev wrote devotional verse and drama, and Bhattadev wrote prose "
 "retellings of the epics, but the Ramayana itself is Kandali's. "
 "Check: Madhava Kandali, the Assamese Ramayana.",
 "মাধৱ কন্দলীয়ে চতুৰ্দশ শতিকাত ৰামায়ণ অসমীয়ালৈ অনুবাদ কৰিছিল, ভাষাৰ আটাইতকৈ পুৰণি প্ৰধান ৰচনা। "
 "শংকৰদেৱ আৰু মাধৱদেৱে ভক্তি পদ আৰু নাট লিখিছিল, আৰু ভট্টদেৱে মহাকাব্যৰ গদ্য ৰূপান্তৰ লিখিছিল, কিন্তু "
 "ৰামায়ণ কন্দলীৰ। পৰীক্ষা: মাধৱ কন্দলী, অসমীয়া ৰামায়ণ।")

W[72] = (
 "The Charyapada, the Buddhist mystic songs of about the tenth century, is treated as the oldest specimen of "
 "Assamese literature. The Kirtan Ghosha and Naam Ghosha belong to the sixteenth-century Vaishnavite "
 "movement, and Kandali's Ramayana came after the Charyapada. "
 "Check: the Charyapada, the oldest Assamese text.",
 "প্ৰায় দশম শতিকাৰ বৌদ্ধ সহজিয়া গীতৰ সংকলন চৰ্যাপদক অসমীয়া সাহিত্যৰ আটাইতকৈ পুৰণি নিদৰ্শন ধৰা হয়। "
 "কীৰ্তন ঘোষা আৰু নামঘোষা ষোড়শ শতিকাৰ বৈষ্ণৱ আন্দোলনৰ, আৰু কন্দলীৰ ৰামায়ণ চৰ্যাপদৰ পিছত। "
 "পৰীক্ষা: চৰ্যাপদ, আটাইতকৈ পুৰণি অসমীয়া ৰচনা।")

W[73] = (
 "Bhattadev, a disciple of Sankardeva, wrote the Katha Bhagavata and the Katha Gita in prose and is called the "
 "father of Assamese prose. Madhava Kandali wrote verse, Sankardeva and Madhavdev wrote devotional poetry and "
 "drama, so the prose title belongs to Bhattadev. "
 "Check: Bhattadev, the father of Assamese prose.",
 "শংকৰদেৱৰ শিষ্য ভট্টদেৱে কথা ভাগৱত আৰু কথা গীতা গদ্যত লিখিছিল আৰু অসমীয়া গদ্যৰ পিতৃ বোলা হয়। "
 "মাধৱ কন্দলীয়ে পদ ৰচনা কৰিছিল, শংকৰদেৱ আৰু মাধৱদেৱে ভক্তি কবিতা আৰু নাট লিখিছিল, গতিকে গদ্যৰ উপাধি "
 "ভট্টদেৱৰ। পৰীক্ষা: ভট্টদেৱ, অসমীয়া গদ্যৰ পিতৃ।")

W[74] = (
 "Srimanta Sankardeva composed the Kirtan Ghosha, the great book of devotional songs that opens the Assamese "
 "Vaishnavite canon. Madhavdev wrote the Naam Ghosha, Bhattadev the prose Bhagavata, and Madhava Kandali the "
 "Ramayana. Check: the Kirtan Ghosha, composed by Sankardeva.",
 "শ্ৰীমন্ত শংকৰদেৱে কীৰ্তন ঘোষা ৰচনা কৰিছিল, ভক্তি গীতৰ মহান পুথি যি অসমীয়া বৈষ্ণৱ সাহিত্যৰ আৰম্ভণি "
 "কৰে। মাধৱদেৱে নামঘোষা, ভট্টদেৱে গদ্য ভাগৱত, আৰু মাধৱ কন্দলীয়ে ৰামায়ণ লিখিছিল। "
 "পৰীক্ষা: কীৰ্তন ঘোষা, শংকৰদেৱ ৰচিত।")

W[75] = (
 "The Naam Ghosha, the book of prayers sung in every Namghar, was composed by Madhavdev, Sankardeva's chief "
 "disciple and successor. Sankardeva wrote the Kirtan Ghosha, Bhattadev the prose Bhagavata, and Gopaldev a "
 "later devotional writer of the same tradition. "
 "Check: the Naam Ghosha, composed by Madhavdev.",
 "প্ৰতিখন নামঘৰত গোৱা প্ৰাৰ্থনাৰ পুথি নামঘোষা মাধৱদেৱে ৰচনা কৰিছিল, শংকৰদেৱৰ মুখ্য শিষ্য আৰু উত্তৰাধিকাৰী। "
 "শংকৰদেৱে কীৰ্তন ঘোষা, ভট্টদেৱে গদ্য ভাগৱত, আৰু গোপালদেৱে একেই পৰম্পৰাৰ পিছৰ ভক্তি লেখক। "
 "পৰীক্ষা: নামঘোষা, মাধৱদেৱ ৰচিত।")

W[76] = (
 "Khagen Mahanta is called the Bihu Samrat for the decades he spent singing and popularising Bihu songs. "
 "Bhupen Hazarika and Bishnu Prasad Rabha were major composers of other genres, and Pratima Barua Pandey was "
 "the singer of Goalpariya folk songs. Check: Bihu Samrat, Khagen Mahanta.",
 "খগেন মহন্তক বিহু সম্ৰাট কোৱা হয়, বিহু গীত গাই আৰু জনপ্ৰিয় কৰি কটোৱা দশকবোৰৰ বাবে। ভূপেন হাজৰিকা আৰু "
 "বিষ্ণু প্ৰসাদ ৰাভা আন ধাৰাৰ প্ৰধান সংগীতকাৰ, আৰু প্ৰতিমা বৰুৱা পাণ্ডে গোৱালপাৰীয়া লোক গীতৰ শিল্পী। "
 "পৰীক্ষা: বিহু সম্ৰাট, খগেন মহন্ত।")

W[77] = (
 "Syeda Anwara Taimur became the first woman Chief Minister of Assam in 1980 and is the only woman to have "
 "held the post. Prafulla Kumar Mahanta, Golap Borbora and Hiteswar Saikia were all male Chief Ministers of "
 "the state. Check: Syeda Anwara Taimur, Chief Minister in 1980.",
 "চৈয়দা আনোৱাৰা তৈমুৰ 1980 চনত অসমৰ প্ৰথম মহিলা মুখ্যমন্ত্ৰী হৈছিল আৰু এই পদত থকা একমাত্ৰ মহিলা। "
 "প্ৰফুল্ল কুমাৰ মহন্ত, গোলাপ বৰবৰা আৰু হিতেশ্বৰ শইকীয়া ৰাজ্যৰ পুৰুষ মুখ্যমন্ত্ৰী আছিল। "
 "পৰীক্ষা: চৈয়দা আনোৱাৰা তৈমুৰ, 1980 চনত মুখ্যমন্ত্ৰী।")

W[78] = (
 "Assam sends 14 members to the Lok Sabha, the number fixed for the state after the delimitation of 1976. "
 "126 is the number of Assembly seats, and 7 is the number of Rajya Sabha seats, so the other figures belong "
 "to different houses. Check: Assam, 14 Lok Sabha seats.",
 "অসমে লোকসভালৈ 14 জন সদস্য পঠিয়ায়, 1976 চনৰ সীমা নিৰ্ধাৰণৰ পিছত ৰাজ্যৰ বাবে নিৰ্ধাৰিত সংখ্যা। "
 "126 বিধানসভা আসনৰ সংখ্যা, আৰু 7 ৰাজ্যসভা আসনৰ সংখ্যা, গতিকে আন সংখ্যাবোৰ সুকীয়া সদনৰ। "
 "পৰীক্ষা: অসম, 14 লোকসভা আসন।")

W[79] = (
 "Assam has 7 seats in the Rajya Sabha, elected by the members of the State Legislative Assembly. 14 is the "
 "Lok Sabha figure and 126 the Assembly figure, and 5 belongs to a smaller state. "
 "Check: Assam, 7 Rajya Sabha seats.",
 "ৰাজ্যিক বিধানসভাৰ সদস্যসকলে নিৰ্বাচিত অসমৰ ৰাজ্যসভাত 7 টা আসন আছে। 14 লোকসভাৰ সংখ্যা আৰু 126 "
 "বিধানসভাৰ, আৰু 5 সৰু ৰাজ্যৰ। পৰীক্ষা: অসম, 7 ৰাজ্যসভা আসন।")

W[80] = (
 "The Assam Legislative Assembly has 126 constituencies, of which 8 are reserved for Scheduled Castes and 16 "
 "for Scheduled Tribes. 14 is the Lok Sabha figure, 140 belongs to a larger state, and 100 is not an Assam "
 "number. Check: 126 Assembly constituencies.",
 "অসম বিধানসভাত 126 টা সমষ্টি আছে, যাৰ 8 টা অনুসূচিত জাতিৰ বাবে আৰু 16 টা অনুসূচিত জনজাতিৰ বাবে "
 "সংৰক্ষিত। 14 লোকসভাৰ সংখ্যা, 140 ডাঙৰ ৰাজ্যৰ, আৰু 100 অসমৰ সংখ্যা নহয়। "
 "পৰীক্ষা: 126 বিধানসভা সমষ্টি।")

W[81] = (
 "Article 371B of the Constitution provides for a committee of the Assam Legislative Assembly members from "
 "the tribal areas, a special provision made for the state in 1969. Article 370 dealt with Jammu and Kashmir, "
 "371A with Nagaland, and 356 with President's rule. "
 "Check: Article 371B, the special provision for Assam.",
 "সংবিধানৰ অনুচ্ছেদ 371B-এ জনজাতীয় অঞ্চলৰ অসম বিধানসভা সদস্যসকলৰ এখন সমিতিৰ ব্যৱস্থা কৰে, 1969 চনত "
 "ৰাজ্যৰ বাবে কৰা বিশেষ ব্যৱস্থা। অনুচ্ছেদ 370 জম্মু-কাশ্মীৰৰ, 371A নাগালেণ্ডৰ, আৰু 356 ৰাষ্ট্ৰপতিৰ "
 "শাসনৰ। পৰীক্ষা: অনুচ্ছেদ 371B, অসমৰ বাবে বিশেষ ব্যৱস্থা।")

W[82] = (
 "Nagaland was separated from Assam in 1963 and became the sixteenth state of India, after the Naga Hills "
 "district was merged with the Tuensang frontier division. 1972 is the year Meghalaya and Mizoram were "
 "carved out, and 1957 and 1966 belong to other reorganisations. "
 "Check: Nagaland separated from Assam in 1963.",
 "নাগা পাহাৰ জিলাক টুয়েনছাং সীমান্ত বিভাগৰ সৈতে মিলাই 1963 চনত নাগালেণ্ড অসমৰ পৰা পৃথক হৈ ভাৰতৰ "
 "ষোড়শ ৰাজ্য হয়। 1972 মেঘালয় আৰু মিজোৰাম পৃথক হোৱা বছৰ, আৰু 1957 ও 1966 আন পুনৰ্গঠনৰ। "
 "পৰীক্ষা: 1963 চনত নাগালেণ্ড অসমৰ পৰা পৃথক।")

W[83] = (
 "Meghalaya became a full state on 21 January 1972 under the North Eastern Areas Reorganisation Act, after "
 "being an autonomous state within Assam from 1970. 1963 is Nagaland's year, 1971 the year of the Act, and "
 "1975 belongs to later changes. Check: Meghalaya, a state from 1972.",
 "উত্তৰ-পূব অঞ্চল পুনৰ্গঠন আইনৰ অধীনত 1972 চনৰ 21 জানুৱাৰীত মেঘালয় পূৰ্ণ ৰাজ্য হয়, 1970 চনৰ পৰা অসমৰ "
 "ভিতৰত স্বায়ত্তশাসিত ৰাজ্য হোৱাৰ পিছত। 1963 নাগালেণ্ডৰ বছৰ, 1971 আইনৰ বছৰ, আৰু 1975 পিছৰ পৰিৱৰ্তনৰ। "
 "পৰীক্ষা: মেঘালয়, 1972 চনৰ পৰা ৰাজ্য।")

W[84] = (
 "Lovlina Borgohain won the bronze medal in boxing at the Tokyo Olympics of 2021, the first Olympic medal for "
 "Assam. Mary Kom is from Manipur, Shiva Thapa is an Assam boxer without an Olympic medal, and Hima Das is a "
 "sprinter from Dhing in Nagaon with world junior gold. "
 "Check: Lovlina Borgohain, bronze at Tokyo 2020.",
 "লাভলীনা বৰগোহাঁয়ে 2021 চনৰ টকিঅ' অলিম্পিকত বক্সিঙত ব্ৰঞ্জৰ পদক জিকিছিল, অসমৰ প্ৰথম অলিম্পিক পদক। "
 "মেৰী কম মণিপুৰৰ, শিৱ থাপা অসমৰ বক্সাৰ কিন্তু অলিম্পিক পদক নাই, আৰু হিমা দাস নগাঁৱৰ ঢিঙৰ ধাৱক, "
 "বিশ্ব জুনিয়ৰ সোণৰ সৈতে। পৰীক্ষা: লাভলীনা বৰগোহাঁই, টকিঅ' 2020 ত ব্ৰঞ্জ।")

W[85] = (
 "Assam Baibhav is the highest civilian award of Assam, the first of the three state awards instituted in "
 "2015, followed by Assam Gaurav and Assam Sourav. Assam Ratna is not a state award, and Padma Shri is a "
 "national honour. Check: Assam Baibhav, the highest state award.",
 "অসম বাইভৱ অসমৰ সৰ্বোচ্চ অসামৰিক সন্মান, 2015 চনত প্ৰতিষ্ঠিত তিনিটা ৰাজ্যিক সন্মানৰ প্ৰথম, তাৰ পিছত "
 "অসম গৌৰৱ আৰু অসম সৌৰভ। অসম ৰত্ন ৰাজ্যিক সন্মান নহয়, আৰু পদ্মশ্ৰী ৰাষ্ট্ৰীয় সন্মান। "
 "পৰীক্ষা: অসম বাইভৱ, সৰ্বোচ্চ ৰাজ্যিক সন্মান।")

W[86] = (
 "Cotton College was established at Guwahati in 1901 by the British administration and remained the leading "
 "college of the province until Gauhati University was founded in 1948. 1917 is the Sahitya Sabha year, 1948 "
 "the university year, and 1889 predates the college. "
 "Check: Cotton College, 1901.",
 "ব্ৰিটিছ প্ৰশাসনে 1901 চনত গুৱাহাটীত কটন কলেজ স্থাপন কৰিছিল আৰু 1948 চনত গুৱাহাটী বিশ্ববিদ্যালয় "
 "প্ৰতিষ্ঠা নোহোৱালৈকে ই প্ৰদেশৰ আগশাৰীৰ মহাবিদ্যালয় আছিল। 1917 সাহিত্য সভাৰ বছৰ, 1948 বিশ্ববিদ্যালয়ৰ, "
 "আৰু 1889 কলেজৰ আগৰ। পৰীক্ষা: কটন কলেজ, 1901।")

W[87] = (
 "Cotton College is named after Sir Henry Cotton, the Chief Commissioner of Assam who pressed for higher "
 "education in the province. Sir Robert Reid and Sir Edward Gait were later administrators, and Sir Akbar "
 "Hydari was the first Governor after independence. "
 "Check: Sir Henry Cotton, the name behind Cotton College.",
 "কটন কলেজৰ নাম ছাৰ হেনৰী কটনৰ নামেৰে, অসমৰ মুখ্য আয়ুক্ত যি প্ৰদেশত উচ্চ শিক্ষাৰ বাবে হেঁচা দিছিল। "
 "ছাৰ ৰবাৰ্ট ৰিড আৰু ছাৰ এডৱাৰ্ড গেইট পিছৰ প্ৰশাসক, আৰু ছাৰ আকবৰ হাইদৰী স্বাধীনতাৰ পিছৰ প্ৰথম ৰাজ্যপাল। "
 "পৰীক্ষা: ছাৰ হেনৰী কটন, কটন কলেজৰ নামৰ আঁৰৰ ব্যক্তি।")

W[88] = (
 "The Assam State Museum stands at GNB Road in Guwahati, beside the State Library, and holds sculpture, "
 "manuscripts and Ahom antiquities. Jorhat, Sivasagar and Tezpur have smaller district museums and "
 "monuments but not the state museum. Check: Assam State Museum, Guwahati.",
 "অসম ৰাজ্যিক সংগ্ৰহালয় গুৱাহাটীৰ জি এন বি পথত, ৰাজ্যিক পুথিভঁৰালৰ কাষত, আৰু ভাস্কৰ্য, পুথি আৰু আহোম "
 "পুৰাৱশেষ ৰাখে। যোৰহাট, শিৱসাগৰ আৰু টেজপুৰত সৰু জিলা সংগ্ৰহালয় আৰু স্মৃতিচিহ্ন আছে কিন্তু ৰাজ্যিক "
 "সংগ্ৰহালয় নাই। পৰীক্ষা: অসম ৰাজ্যিক সংগ্ৰহালয়, গুৱাহাটী।")

W[89] = (
 "The Numaligarh Refinery in Golaghat district, with a capacity of about three million tonnes a year, is the "
 "largest refinery of Assam. Bongaigaon handles about 2.35 million tonnes, Guwahati about one million and "
 "Digboi under one million. Check: Numaligarh, the largest refinery of Assam.",
 "গোলাঘাট জিলাৰ নুমলীগড় শোধনাগাৰ, বছৰি প্ৰায় তিনি মিলিয়ন টন ক্ষমতাৰ সৈতে, অসমৰ আটাইতকৈ ডাঙৰ শোধনাগাৰ। "
 "বঙাইগাঁৱে প্ৰায় 2.35 মিলিয়ন টন, গুৱাহাটীয়ে প্ৰায় এমিলিয়ন আৰু ডিগবৈয়ে এমিলিয়নৰ তলত চম্ভালে। "
 "পৰীক্ষা: নুমলীগড়, অসমৰ আটাইতকৈ ডাঙৰ শোধনাগাৰ।")

W[90] = (
 "Karbi Anglong, the hill district in the middle of the state, is the largest district of Assam by area at "
 "over ten thousand square kilometres. Dibrugarh, Goalpara and Sonitpur are plains districts, all much "
 "smaller. Check: Karbi Anglong, the largest district by area.",
 "ৰাজ্যৰ মাজত থকা পাহাৰীয়া জিলা কাৰ্বি আংলং দহ হাজাৰ বৰ্গ কিলোমিটাৰতকৈ অধিক মাটিকালিৰে অসমৰ আটাইতকৈ "
 "ডাঙৰ জিলা। ডিব্ৰুগড়, গোৱালপাৰা আৰু শোণিতপুৰ সমতলৰ জিলা, সকলো বহু সৰু। "
 "পৰীক্ষা: কাৰ্বি আংলং, মাটিকালিৰ হিচাপত আটাইতকৈ ডাঙৰ জিলা।")

W[91] = (
 "Silchar, the headquarters of Cachar district, is the second largest city of Assam by population and the "
 "commercial centre of the Barak valley. Jorhat, Dibrugarh and Tezpur are large towns of the Brahmaputra "
 "valley but smaller than Silchar. Check: Silchar, the second city of Assam.",
 "কাছাৰ জিলাৰ সদৰ শিলচৰ জনসংখ্যাৰ হিচাপত অসমৰ দ্বিতীয় আটাইতকৈ ডাঙৰ চহৰ আৰু বৰাক উপত্যকাৰ বাণিজ্যিক "
 "কেন্দ্ৰ। যোৰহাট, ডিব্ৰুগড় আৰু টেজপুৰ ব্ৰহ্মপুত্ৰ উপত্যকাৰ ডাঙৰ নগৰ কিন্তু শিলচৰতকৈ সৰু। "
 "পৰীক্ষা: শিলচৰ, অসমৰ দ্বিতীয় চহৰ।")

W[92] = (
 "Ambikagiri Raichoudhury is called Assam Kesari for his nationalist poetry and his work in the Assam "
 "movement of his time. Chandra Kumar Agarwala and Hem Barua were poets of other generations, and "
 "Lakshminath Bezbaroa is Sahityarathi. Check: Assam Kesari, Ambikagiri Raichoudhury.",
 "অম্বিকাগিৰি ৰায়চৌধুৰীক অসম কেশৰী কোৱা হয়, তেওঁৰ জাতীয়তাবাদী কবিতা আৰু সময়ৰ অসম আন্দোলনত কামৰ বাবে। "
 "চন্দ্ৰকুমাৰ আগৰৱালা আৰু হেম বৰুৱা আন প্ৰজন্মৰ কবি, আৰু লক্ষ্মীনাথ বেজবৰুৱা সাহিত্যৰথী। "
 "পৰীক্ষা: অসম কেশৰী, অম্বিকাগিৰি ৰায়চৌধুৰী।")

W[93] = (
 "Birendra Kumar Bhattacharya was the first Assamese to win the Jnanpith Award, in 1979, and is the only "
 "Assamese writer with the award apart from Mamoni Raisom Goswami. Syed Abdul Malik won the Sahitya Akademi "
 "award, and Amrita Pritam was a Punjabi writer. "
 "Check: Birendra Kumar Bhattacharya, the first Assamese Jnanpith winner.",
 "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য 1979 চনত জ্ঞানপীঠ বঁটা জিকা প্ৰথম অসমীয়া, আৰু মামণি ৰয়ছম গোস্বামীৰ বাহিৰে "
 "বঁটাটো পোৱা একমাত্ৰ অসমীয়া লেখক। চৈয়দ আব্দুল মালিকে সাহিত্য অকাদেমি বঁটা জিকিছিল, আৰু অমৃতা প্ৰীতম "
 "পঞ্জাবী লেখিকা। পৰীক্ষা: বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য, প্ৰথম অসমীয়া জ্ঞানপীঠ বিজয়ী।")

W[94] = (
 "Birendra Kumar Bhattacharya won the Jnanpith for Mritunjay, his novel of the 1942 movement and the "
 "underground years. Aai is his earlier novel, Iyaruingam is by Birendra Kumar Bhattacharya's contemporary "
 "writers of the same period, and Rangamati is a later work. "
 "Check: Mritunjay, the Jnanpith novel.",
 "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যই 1942 চনৰ আন্দোলন আৰু গুপুত বছৰবোৰৰ উপন্যাস মৃতুঞ্জয়ৰ বাবে জ্ঞানপীঠ জিকিছিল। "
 "আই তেওঁৰ আগৰ উপন্যাস, ইয়াৰুইংগম সেই সময়ৰ সমসাময়িক লেখকৰ, আৰু ৰংগমতী পিছৰ ৰচনা। "
 "পৰীক্ষা: মৃতুঞ্জয়, জ্ঞানপীঠ উপন্যাস।")

W[95] = (
 "Dr Bhupen Hazarika received the Dadasaheb Phalke Award in 1992, the first Assamese to do so, for his work "
 "in films as singer, composer and director. Jyoti Prasad Agarwala and Bishnu Prasad Rabha died before the "
 "award reached them, and Adoor Gopalakrishnan is a Malayalam director. "
 "Check: Dr Bhupen Hazarika, Dadasaheb Phalke Award 1992.",
 "ড° ভূপেন হাজৰিকাই 1992 চনত দাদাচাহেব ফাল্কে বঁটা পাইছিল, এয়া পোৱা প্ৰথম অসমীয়া, গায়ক, সংগীতকাৰ আৰু "
 "পৰিচালক হিচাপে চলচ্চিত্ৰত কামৰ বাবে। জ্যোতি প্ৰসাদ আগৰৱালা আৰু বিষ্ণু প্ৰসাদ ৰাভাৰ বঁটা নোপোৱাকৈয়ে "
 "মৃত্যু হয়, আৰু অদূৰ গোপালকৃষ্ণন মালয়ালম পৰিচালক। পৰীক্ষা: ড° ভূপেন হাজৰিকা, 1992 চনত দাদাচাহেব ফাল্কে বঁটা।")

W[96] = (
 "The Bhupen Hazarika Setu between Dhola and Sadiya, opened in 2017, is the longest bridge over the "
 "Brahmaputra at 9.15 km and the longest river bridge in India. Saraighat, Bogibeel and Naranarayan Setu are "
 "all shorter crossings. Check: Bhupen Hazarika Setu, Dhola-Sadiya, 9.15 km.",
 "2017 চনত মুকলি ধলা আৰু চাদিয়াৰ মাজৰ ভূপেন হাজৰিকা সেতু 9.15 কিলোমিটাৰেৰে ব্ৰহ্মপুত্ৰৰ ওপৰত আটাইতকৈ "
 "দীঘল সেতু আৰু ভাৰতৰ আটাইতকৈ দীঘল নদী সেতু। শৰাইঘাট, বগীবিল আৰু নৰনাৰায়ণ সেতু সকলো চুটি সংযোগ। "
 "পৰীক্ষা: ভূপেন হাজৰিকা সেতু, ধলা-চাদিয়া, 9.15 কিমি।")

W[97] = (
 "The Guwahati Tea Auction Centre is the largest tea auction centre of India by volume, selling the gardens of "
 "Assam and neighbouring states. Jorhat has a smaller centre, and Kolkata and Siliguri handle the Dooars and "
 "Darjeeling trade. Check: Guwahati, the largest tea auction centre.",
 "গুৱাহাটী চাহ নিলাম কেন্দ্ৰ পৰিমাণৰ হিচাপত ভাৰতৰ আটাইতকৈ ডাঙৰ চাহ নিলাম কেন্দ্ৰ, অসম আৰু ওচৰৰ ৰাজ্যৰ "
 "বাগিচা বিক্ৰী কৰে। যোৰহাটত সৰু কেন্দ্ৰ, আৰু কলকাতা ও শিলিগুৰিয়ে ডুৱাৰ্ছ আৰু দাৰ্জিলিঙৰ বাণিজ্য চম্ভালে। "
 "পৰীক্ষা: গুৱাহাটী, আটাইতকৈ ডাঙৰ চাহ নিলাম কেন্দ্ৰ।")

W[98] = (
 "Assam Engineering College at Guwahati, founded in 1955, is the first engineering college of Assam and one "
 "of the earliest in the north-east. NIT Silchar came in 1967, Jorhat Engineering College in 1960 and Tezpur "
 "University in 1994. Check: Assam Engineering College, 1955.",
 "1955 চনত প্ৰতিষ্ঠিত গুৱাহাটীৰ অসম অভিযান্ত্ৰিক মহাবিদ্যালয় অসমৰ প্ৰথম অভিযান্ত্ৰিক মহাবিদ্যালয় আৰু "
 "উত্তৰ-পূৰ্বাঞ্চলৰ আটাইতকৈ পুৰণিৰ ভিতৰত। এন আই টি শিলচৰ 1967, যোৰহাট অভিযান্ত্ৰিক মহাবিদ্যালয় 1960 "
 "আৰু টেজপুৰ বিশ্ববিদ্যালয় 1994 চনত। পৰীক্ষা: অসম অভিযান্ত্ৰিক মহাবিদ্যালয়, 1955।")

W[99] = (
 "The Assam Agricultural University is located at Borbheta in Jorhat, where it runs the state's farm research "
 "stations and the College of Agriculture. Guwahati, Silchar and Tezpur have universities of their own but "
 "not the agricultural university. Check: Assam Agricultural University, Jorhat.",
 "অসম কৃষি বিশ্ববিদ্যালয় যোৰহাটৰ বৰভেটাত অৱস্থিত, য'ত ই ৰাজ্যৰ কৃষি গৱেষণা কেন্দ্ৰ আৰু কৃষি মহাবিদ্যালয় "
 "চলায়। গুৱাহাটী, শিলচৰ আৰু টেজপুৰৰ নিজৰ বিশ্ববিদ্যালয় আছে কিন্তু কৃষি বিশ্ববিদ্যালয় নহয়। "
 "পৰীক্ষা: অসম কৃষি বিশ্ববিদ্যালয়, যোৰহাট।")

if __name__ == '__main__':
    print('entries', len(W))
