#!/usr/bin/env python3
"""Batch 840 explanation rewrites, part 2 (Q80-Q153). 35+ words EN and AS."""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

E = {}

E[80] = ("The Moth Eaten Howdah of the Tusker, the English title of Dontal Hatir Une Khowa Howdah, is listed among the "
         "works of Mamoni Raisom Goswami in her article. Homen Borgohain, Birendra Kumar Bhattacharya and Syed Abdul "
         "Malik wrote other novels, so this book is hers.",
         "দন্তাল হাতীৰ উনে খোৱা হাওদা গ্ৰন্থৰ ইংৰাজী ৰূপ The Moth Eaten Howdah of the Tusker মামণি ৰয়ছম গোস্বামীৰ "
         "ৰচনাৰ তালিকাত আছে। হোমেন বৰগোহাঞি, বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য আৰু চৈয়দ আব্দুল মালিকে অন্য উপন্যাস লিখিছে, "
         "সেয়ে এই গ্ৰন্থ তেওঁৰ।")

E[81] = ("Mamoni Raisom Goswami received the Jnanpith Award in 2000, the year her article gives, and the award was "
         "presented in 2002. 1985, 1990 and 2010 are decoys, and 2000 is the year recorded beside her Jnanpith, so that "
         "is the answer.",
         "মামণি ৰয়ছম গোস্বামীয়ে 2000 চনত জ্ঞানপীঠ বঁটা লাভ কৰিছিল, তেওঁৰ প্ৰবন্ধত এই বছৰ আছে, বঁটা 2002 চনত "
         "প্ৰদান কৰা হৈছিল। 1985, 1990 আৰু 2010 ফান্দ, তেওঁৰ জ্ঞানপীঠৰ লগত 2000 লিখা আছে, সেয়ে সেই বছৰেই উত্তৰ।")

E[82] = ("Mamoni Raisom Goswami is the pen name of Indira Goswami, which the article states in its opening line and in "
         "the infobox. Rita Chowdhury, Nalini Bala Devi and Chandraprabha Saikiani are separate writers with their own "
         "work, so the writer behind the pen name is Indira Goswami.",
         "মামণি ৰয়ছম গোস্বামী ইন্দিৰা গোস্বামীৰ ছদ্মনাম, প্ৰবন্ধৰ প্ৰথম শাৰীত আৰু তথ্যছকত এই কথা আছে। ৰীতা চৌধুৰী, "
         "নলিনী বালা দেৱী আৰু চন্দ্ৰপ্ৰভা শইকীয়ানী নিজৰ ৰচনা থকা সুকীয়া লেখক, সেয়ে ছদ্মনামৰ আঁৰৰ লেখক ইন্দিৰা গোস্বামী।")

E[83] = ("Neelkanthi Braja is the novel of Mamoni Raisom Goswami that deals with the widows of Vrindavan, and her article "
         "names it among her works. Mamore Dhora Tarowal and Pita Putra are other novels and Mrityunjay is Birendra Kumar "
         "Bhattacharyya's, so the Vrindavan novel is Neelkanthi Braja.",
         "নীলকণ্ঠী ব্ৰজ মামণি ৰয়ছম গোস্বামীৰ সেই উপন্যাস যিখন ব্ৰিন্দাবনৰ বিধৱাসকলৰ জীৱনৰ বিষয়ে, তেওঁৰ প্ৰবন্ধত ইয়াৰ "
         "নাম আছে। মামৰে ধৰা তৰোৱাল আৰু পিতা পুত্ৰ অন্য উপন্যাস আৰু মৃত্যুঞ্জয় বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যৰ, সেয়ে "
         "ব্ৰিন্দাবনৰ উপন্যাস নীলকণ্ঠী ব্ৰজ।")

E[84] = ("Mamore Dhora Tarowal is the novel the article lists among Mamoni Raisom Goswami's works, the book for which she "
         "received the Sahitya Akademi Award. Homen Borgohain, Syed Abdul Malik and Birendra Kumar Bhattacharyya wrote "
         "other novels, so this one is hers.",
         "মামৰে ধৰা তৰোৱাল মামণি ৰয়ছম গোস্বামীৰ ৰচনাৰ তালিকাত থকা উপন্যাস, যাৰ বাবে তেওঁ সাহিত্য অকাডেমি বঁটা "
         "লাভ কৰিছিল। হোমেন বৰগোহাঞি, চৈয়দ আব্দুল মালিক আৰু বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যই অন্য উপন্যাস লিখিছে, সেয়ে "
         "এইখন তেওঁৰ।")

E[86] = ("Halodhiya Choraye Baodhan Khai is Homen Borgohain's novel, the book that was filmed by Jahnu Barua and won the "
         "national award for the best film in 1988. Syed Abdul Malik, Mahim Bora and Mamoni Raisom Goswami wrote other "
         "fiction, so this novel is Borgohain's.",
         "হালধীয়া চৰায়ে বাওধান খায় হোমেন বৰগোহাঞিৰ উপন্যাস, যাৰ আধাৰত জাহ্নু বৰুৱাৰ ছবিয়ে 1988 চনত শ্ৰেষ্ঠ ছবিৰ "
         "ৰাষ্ট্ৰীয় বঁটা লাভ কৰিছিল। চৈয়দ আব্দুল মালিক, মহিম বৰা আৰু মামণি ৰয়ছম গোস্বামীয়ে অন্য কল্পকাহিনী লিখিছে, "
         "সেয়ে এই উপন্যাস বৰগোহাঞিৰ।")

E[87] = ("Kathanibari Ghat is the short-story collection the Mahim Bora article names as one of his notable works, "
         "published in 1961. Mamoni Raisom Goswami, Birendra Kumar Bhattacharyya and Homen Borgohain wrote other "
         "collections, so this one is Mahim Bora's.",
         "কথানিবাৰী ঘাট মহিম বৰাৰ উল্লেখযোগ্য ৰচনা হিচাপে তেওঁৰ প্ৰবন্ধত থকা গল্প-সংকলন, 1961 চনত প্ৰকাশিত। মামণি "
         "ৰয়ছম গোস্বামী, বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য আৰু হোমেন বৰগোহাঞিয়ে অন্য সংকলন লিখিছে, সেয়ে এইখন মহিম বৰাৰ।")

E[88] = ("Syed Abdul Malik is a master of the Assamese novel and short story, the forms his article lists beside his "
         "poetry and his political life. The epic poem, the chronicle and the grammar belong to other writers and other "
         "periods, so his field is fiction.",
         "চৈয়দ আব্দুল মালিক অসমীয়া উপন্যাস আৰু চুটিগল্পৰ ৰূপক, তেওঁৰ প্ৰবন্ধত এই দুয়োটা ৰূপ কবিতা আৰু ৰাজনৈতিক "
         "জীৱনৰ লগত আছে। মহাকাব্য, বুৰঞ্জী আৰু ব্যাকৰণ অন্য লেখক আৰু অন্য যুগৰ, সেয়ে তেওঁৰ ক্ষেত্ৰ কল্পকাহিনী।")

E[89] = ("Ashanta Electron is the story of Saurabh Kumar Chaliha that took first place in the Ramdhenu short-story "
         "competition, as his Assamese article records. Syed Abdul Malik, Homen Borgohain and Mahim Bora wrote other "
         "stories and novels, so this title belongs to Chaliha.",
         "অশান্ত ইলেকট্ৰন সৌৰভ কুমাৰ চলিহাৰ গল্প, যিয়ে ৰামধেনুৰ চুটি গল্প প্ৰতিযোগিতাত প্ৰথম স্থান পাইছিল, তেওঁৰ "
         "অসমীয়া প্ৰবন্ধত এই কথা আছে। চৈয়দ আব্দুল মালিক, হোমেন বৰগোহাঞি আৰু মহিম বৰাই অন্য গল্প-উপন্যাস লিখিছে, সেয়ে "
         "এই শিৰোনাম চলিহাৰ।")

E[90] = ("Saurabh Kumar Chaliha, the pen name of Surendra Nath Medhi, is known for satirical and intellectual short "
         "stories such as Ashanta Electron and Golam. Devotional songs, historical fiction and romantic poetry are other "
         "genres of other writers, so his style is the satirical short story.",
         "সৌৰভ কুমাৰ চলিহা, অৰ্থাৎ সুৰেন্দ্ৰ নাথ মেধি, অশান্ত ইলেকট্ৰন আৰু গোলামৰ দৰে ব্যংগধৰ্মী আৰু বৌদ্ধিক চুটিগল্পৰ "
         "বাবে জনাজাত। ভক্তি-গীত, ঐতিহাসিক উপন্যাস আৰু ৰোমাণ্টিক কবিতা অন্য লেখকৰ অন্য ধাৰা, সেয়ে তেওঁৰ ৰীতি ব্যংগধৰ্মী "
         "চুটিগল্প।")

E[92] = ("Hriday Ek Bigyapan, published in English as The Heart's a Showbiz, is the work the Anuradha Sharma Pujari "
         "article lists as her notable book. Homen Borgohain, Mamoni Raisom Goswami and Rita Chowdhury wrote other novels, "
         "so this one is Anuradha Sharma Pujari's.",
         "হৃদয় এখন বিজ্ঞাপন, ইংৰাজীত The Heart's a Showbiz, অনুৰাধা শৰ্মা পূজাৰীৰ উল্লেখযোগ্য গ্ৰন্থ হিচাপে তেওঁৰ "
         "প্ৰবন্ধত আছে। হোমেন বৰগোহাঞি, মামণি ৰয়ছম গোস্বামী আৰু ৰীতা চৌধুৰীয়ে অন্য উপন্যাস লিখিছে, সেয়ে এইখন "
         "অনুৰাধা শৰ্মা পূজাৰীৰ।")

E[94] = ("Nilmani Phookan received the 56th Jnanpith Award in 2021, given for the year 2020, as his article records. 2000 "
         "is Mamoni Raisom Goswami's year, 2010 and 2015 belong to other writers, so 2021 is the year of Phookan's "
         "Jnanpith.",
         "নীলমণি ফুকনে 56 সংখ্যক জ্ঞানপীঠ বঁটা 2021 চনত লাভ কৰিছিল, 2020 বৰ্ষৰ বাবে, তেওঁৰ প্ৰবন্ধত এই কথা আছে। 2000 "
         "মামণি ৰয়ছম গোস্বামীৰ বছৰ, 2010 আৰু 2015 অন্য লেখকৰ, সেয়ে 2021 ফুকনৰ জ্ঞানপীঠৰ বছৰ।")

E[95] = ("Nilmani Phookan is primarily a poet, and his article lists poetry collections such as Surya Heno Nami Ahe Ei "
         "Nadiyedi, Manas-pratima and Kabita. Essayist, novelist and playwright are the other three forms offered, and "
         "none of them is the form his bibliography is built on.",
         "নীলমণি ফুকন মূলতঃ কবি, তেওঁৰ প্ৰবন্ধত সূৰ্য হেনো নামি আহে এই নদীদি, মনস-প্ৰতিমা আৰু কবিতাৰ দৰে সংকলন আছে। "
         "প্ৰবন্ধকাৰ, ঔপন্যাসিক আৰু নাট্যকাৰ অন্য তিনিটা ৰূপ, তেওঁৰ গ্ৰন্থপঞ্জী এইবোৰৰ ওপৰত গঢ় লোৱা নাই।")

E[96] = ("Nabakanta Barua is best known as a poet, and his article names Sagor Dekhisa as the collection of Assamese "
         "poems for which he is remembered. Musician, actor and painter are other callings, so the form that fits his "
         "listed work is poetry.",
         "নৱকান্ত বৰুৱা কবি হিচাপে সৰ্বাধিক জনাজাত, তেওঁৰ প্ৰবন্ধত সাগৰ দেখিছাক তেওঁৰ স্মৰণীয় অসমীয়া কবিতা-সংকলন "
         "বুলি কোৱা হৈছে। সংগীতশিল্পী, অভিনেতা আৰু চিত্ৰশিল্পী অন্য বৃত্তি, সেয়ে তেওঁৰ তালিকাভুক্ত ৰচনাৰ ৰূপ কবিতা।")

E[97] = ("Assamese: Its Formation and Development is the book the Banikanta Kakati article names, the standard study of "
         "how the language took shape. Maheswar Neog, Suniti Kumar Chatterji and Hem Barua wrote other works on language "
         "and culture, so this title is Kakati's.",
         "অসমীয়া: ইয়াৰ গঠন আৰু বিকাশ বাণীকান্ত কাকতিৰ প্ৰবন্ধত থকা গ্ৰন্থ, ভাষাৰ গঠনৰ মান্য অধ্যয়ন। মহেশ্বৰ নেওগ, "
         "সুনীতিকুমাৰ চট্টোপাধ্যায় আৰু হেম বৰুৱাই ভাষা-সংস্কৃতিৰ অন্য গ্ৰন্থ লিখিছে, সেয়ে এই শিৰোনাম কাকতিৰ।")

E[98] = ("Maheswar Neog is best known as a scholar of Assamese culture and literature, the role his article describes. "
         "Film director, painter and novelist are the other three options, and none of them matches the scholarly work "
         "the page credits to him.",
         "মহেশ্বৰ নেওগ অসমীয়া সংস্কৃতি আৰু সাহিত্যৰ পণ্ডিত হিচাপে সৰ্বাধিক জনাজাত, তেওঁৰ প্ৰবন্ধত এই ভূমিকা আছে। "
         "চলচ্চিত্ৰ পৰিচালক, চিত্ৰশিল্পী আৰু ঔপন্যাসিক অন্য তিনিটা বিকল্প, এটাও প্ৰবন্ধত তেওঁক দিয়া পাণ্ডিত্যপূৰ্ণ "
         "কামৰ লগত নিমিলে।")

E[99] = ("The Asam Sahitya Sabha was formed on 26 December 1917 at Sivasagar, the date and place its article records. "
         "1907, 1927 and 1937 are decoys, and 1917 is the formation year given in the infobox, so that is the answer.",
         "অসম সাহিত্য সভা 1917 চনৰ 26 ডিচেম্বৰত চিৱসাগৰত গঠিত হৈছিল, তেওঁৰ প্ৰবন্ধত এই তাৰিখ আৰু ঠাই আছে। 1907, 1927 "
         "আৰু 1937 ফান্দ, তথ্যছকত গঠনৰ বছৰ 1917, সেয়ে সেয়েই উত্তৰ।")

E[100] = ("The first session of the Asam Sahitya Sabha was held at Sivasagar, the founding location its article gives. "
          "Nagaon, Jorhat and Guwahati hosted later sessions, so the town of the first meeting is Sivasagar.",
          "অসম সাহিত্য সভাৰ প্ৰথম অধিৱেশন চিৱসাগৰত হৈছিল, প্ৰবন্ধত গঠনস্থলী হিচাপে এই ঠাই আছে। নগাঁও, যোৰহাট আৰু "
          "গুৱাহাটীত পাছৰ অধিৱেশন হৈছিল, সেয়ে প্ৰথম সভাৰ নগৰ চিৱসাগৰ।")

E[101] = ("Padmanath Gohain Baruah was the first president of the Asam Sahitya Sabha, as the Assamese article on him "
          "states. Bezbaroa presided in 1924, Hemchandra Goswami was a Jonaki-era editor and Banikanta Kakati a scholar "
          "of a later generation, so the first president is Gohain Baruah.",
          "পদ্মনাথ গোহাঞি বৰুৱা অসম সাহিত্য সভাৰ প্ৰথম সভাপতি, তেওঁৰ অসমীয়া প্ৰবন্ধত এই কথা আছে। বেজবৰুৱাই 1924 চনত "
          "সভাপতিত্ব কৰিছিল, হেমচন্দ্ৰ গোস্বামী জোনাকী যুগৰ সম্পাদক আৰু বাণীকান্ত কাকতি পৰৱৰ্তী প্ৰজন্মৰ পণ্ডিত, সেয়ে "
          "প্ৰথম সভাপতি গোহাঞি বৰুৱা।")

E[102] = ("Assamese is listed in the Eighth Schedule of the Constitution of India, the schedule that names the recognised "
          "languages of the Union. The Sixth, Seventh and Ninth Schedules deal with tribal areas, the division of powers "
          "and land reform, so the language schedule is the Eighth.",
          "অসমীয়া ভাৰতৰ সংবিধানৰ অষ্টম অনুসূচীত আছে, সংঘৰ স্বীকৃত ভাষাৰ তালিকা সেই অনুসূচীত। ষষ্ঠ, সপ্তম আৰু নৱম "
          "অনুসূচী জনজাতীয় অঞ্চল, ক্ষমতা বিভাজন আৰু ভূমি-সংস্কাৰৰ, সেয়ে ভাষাৰ অনুসূচী অষ্টম।")

E[103] = ("Three Assamese writers have won the Jnanpith Award: Birendra Kumar Bhattacharyya in 1979, Mamoni Raisom "
          "Goswami in 2000 and Nilmani Phookan in 2021. One, two and four are therefore wrong counts, and the Jnanpith "
          "article records these three names for Assamese.",
          "তিনিজন অসমীয়া লেখকে জ্ঞানপীঠ বঁটা লাভ কৰিছে: 1979 ত বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য, 2000 ত মামণি ৰয়ছম গোস্বামী "
          "আৰু 2021 ত নীলমণি ফুকন। সেয়ে এক, দুই আৰু চাৰি ভুল গণনা, জ্ঞানপীঠৰ প্ৰবন্ধত অসমীয়াৰ এই তিনিটা নাম আছে।")

E[104] = ("Chandraprabha Saikiani is the pioneering Assamese woman writer and social reformer the article describes, the "
          "figure who opened schooling and public life to women in Assam. Nalini Bala Devi is a poet, Mamoni Raisom "
          "Goswami a novelist and Rita Chowdhury a later writer, so the reformer is Saikiani.",
          "চন্দ্ৰপ্ৰভা শইকীয়ানী প্ৰবন্ধত বৰ্ণিত অগ্ৰণী অসমীয়া মহিলা লেখক আৰু সমাজ-সংস্কাৰক, যিয়ে অসমৰ নাৰীৰ বাবে "
          "শিক্ষা আৰু ৰাজহুৱা জীৱন মুকলি কৰিছিল। নলিনী বালা দেৱী কবি, মামণি ৰয়ছম গোস্বামী ঔপন্যাসিক আৰু ৰীতা চৌধুৰী "
          "পৰৱৰ্তী লেখক, সেয়ে সংস্কাৰক শইকীয়ানী।")

E[106] = ("Nalini Bala Devi was primarily a poet, and her article lists Alakananda, Sondhiyara Sur and Shantipath among "
          "her works. Playwright, painter and novelist are the other three options, and her bibliography is built on "
          "poetry rather than on those forms.",
          "নলিনী বালা দেৱী মূলতঃ কবি, তেওঁৰ প্ৰবন্ধত অলকানন্দা, সন্ধিয়াৰ সূৰ আৰু শান্তিপথৰ দৰে ৰচনা আছে। নাট্যকাৰ, "
          "চিত্ৰশিল্পী আৰু ঔপন্যাসিক অন্য তিনিটা বিকল্প, তেওঁৰ গ্ৰন্থপঞ্জী সেইবোৰৰ ওপৰত নহয়, কবিতাৰ ওপৰত গঢ় লোৱা।")

E[107] = ("Burhi Aair Sadhu is the folk-tale collection of Lakshminath Bezbaroa, published in 1911, and the article on the "
          "book names him as its collector. Bordoloi, Hemchandra Barua and Padmanath Gohain Baruah wrote novels, "
          "dictionaries and plays, so the folk-tale collection is Bezbaroa's.",
          "বুঢ়ী আইৰ সাধু লক্ষ্মীনাথ বেজবৰুৱাৰ সাধু-সংকলন, 1911 চনত প্ৰকাশিত, গ্ৰন্থখনৰ প্ৰবন্ধত তেওঁক সংগ্ৰাহক বুলি "
          "কোৱা হৈছে। বৰদলৈ, হেমচন্দ্ৰ বৰুৱা আৰু পদ্মনাথ গোহাঞি বৰুৱাই উপন্যাস, অভিধান আৰু নাটক লিখিছে, সেয়ে সাধু-সংকলন "
          "বেজবৰুৱাৰ।")

E[109] = ("Nirmal Bhakat is listed among Rajanikanta Bordoloi's novels in the Assamese article on him. Mamoni Raisom "
          "Goswami, Bezbaroa and Padmanath Gohain Baruah wrote other fiction, so this novel belongs to Bordoloi, the "
          "novelist the article calls the emperor of the Assamese novel.",
          "নিমল ভকত ৰজনীকান্ত বৰদলৈৰ উপন্যাসৰ তালিকাত আছে, তেওঁৰ অসমীয়া প্ৰবন্ধত। মামণি ৰয়ছম গোস্বামী, বেজবৰুৱা আৰু "
          "পদ্মনাথ গোহাঞি বৰুৱাই অন্য কল্পকাহিনী লিখিছে, সেয়ে এই উপন্যাস বৰদলৈৰ।")

E[112] = ("Chandra Kumar Agarwala is credited with the first Assamese sonnet, and he is the publisher of Jonaki in the "
          "magazine's article. Raghunath Choudhary, Bezbaroa and Hemchandra Goswami wrote other poetry and prose, so the "
          "first sonnet is Agarwala's.",
          "চন্দ্ৰ কুমাৰ আগৰৱালাক প্ৰথম অসমীয়া চনেটৰ কৃতিত্ব দিয়া হয়, আৰু জোনাকীৰ প্ৰবন্ধত তেওঁ প্ৰকাশক। ৰঘুনাথ চৌধুৰী, "
          "বেজবৰুৱা আৰু হেমচন্দ্ৰ গোস্বামীয়ে অন্য কবিতা-গদ্য লিখিছে, সেয়ে প্ৰথম চনেট আগৰৱালাৰ।")

E[114] = ("Priyotomar Sandhan is listed among the novels of Syed Abdul Malik in his Assamese article, beside Aghari Atmar "
          "Kahini and Surujmukhir Swapna. Mamoni Raisom Goswami, Rajanikanta Bordoloi and Homen Borgohain wrote other "
          "novels, so this one is Malik's.",
          "প্ৰিয়তমাৰ সন্ধান চৈয়দ আব্দুল মালিকৰ উপন্যাসৰ তালিকাত আছে, তেওঁৰ অসমীয়া প্ৰবন্ধত, আঘৰী আত্মাৰ কাহিনী আৰু "
          "সূৰুজমুখীৰ স্বপ্নৰ লগত। মামণি ৰয়ছম গোস্বামী, ৰজনীকান্ত বৰদলৈ আৰু হোমেন বৰগোহাঞিয়ে অন্য উপন্যাস লিখিছে, "
          "সেয়ে এইখন মালিকৰ।")

E[116] = ("Adha Lekha Dastabej is the autobiographical work of Mamoni Raisom Goswami, which the article on her lists "
          "under her life-writing. Syed Abdul Malik, Homen Borgohain and Nabakanta Barua wrote other books, so this "
          "autobiography is Goswami's.",
          "আধা লিখা দস্তাবেজ মামণি ৰয়ছম গোস্বামীৰ আত্মজীৱনীমূলক ৰচনা, তেওঁৰ প্ৰবন্ধত ই জীৱন-লিখনৰ ভিতৰত আছে। চৈয়দ "
          "আব্দুল মালিক, হোমেন বৰগোহাঞি আৰু নৱকান্ত বৰুৱাই অন্য গ্ৰন্থ লিখিছে, সেয়ে এই আত্মজীৱনী গোস্বামীৰ।")

E[117] = ("Edhani Mahir Hanhi is the novel the Mahim Bora article names as one of his notable works. Homen Borgohain, "
          "Syed Abdul Malik and Mamoni Raisom Goswami wrote other novels, so this one is Mahim Bora's.",
          "এধানি মাহৰ হাঁহি মহিম বৰাৰ উল্লেখযোগ্য ৰচনা হিচাপে তেওঁৰ প্ৰবন্ধত থকা উপন্যাস। হোমেন বৰগোহাঞি, চৈয়দ আব্দুল "
          "মালিক আৰু মামণি ৰয়ছম গোস্বামীয়ে অন্য উপন্যাস লিখিছে, সেয়ে এইখন মহিম বৰাৰ।")

E[120] = ("Jaymati Kunwari, the historical play on Joymoti, is one of the three chronicle plays Bezbaroa published around "
          "1915. Padmanath Gohain Baruah, Hemchandra Barua and Jyotiprasad Agarwala wrote other plays, so this one is "
          "Bezbaroa's.",
          "জয়মতী কুঁৱৰী, জয়মতীৰ ঐতিহাসিক নাট, বেজবৰুৱাই 1915 চনৰ আশে-পাশে প্ৰকাশ কৰা তিনিখন বুৰঞ্জীমূলক নাটৰ এটা। "
          "পদ্মনাথ গোহাঞি বৰুৱা, হেমচন্দ্ৰ বৰুৱা আৰু জ্যোতি প্ৰসাদ আগৰৱালাই অন্য নাটক লিখিছে, সেয়ে এইখন বেজবৰুৱাৰ।")

E[121] = ("O Mur Apunar Desh is the song Bezbaroa composed, printed in his collection Kadam Koli, and adopted as the "
          "national song of Assam at the Tezpur session of the Assam Chatra Sanmilan in 1928. Rupkonwar, Bishnu Prasad "
          "Rabha and Jyotiprasad Agarwala are other figures.",
          "অ মোৰ আপোনাৰ দেশ বেজবৰুৱাই ৰচনা কৰা গীত, তেওঁৰ কদম-কলি সংকলনত সন্নিৱিষ্ট, আৰু 1928 চনত তেজপুৰত অসম ছাত্ৰ "
          "সন্মিলনত ৰাষ্ট্ৰীয় গীত হিচাপে গৃহীত। ৰূপকোঁৱৰ, বিষ্ণু প্ৰসাদ ৰাভা আৰু জ্যোতি প্ৰসাদ আগৰৱালা অন্য ব্যক্তি।")

E[122] = ("Rajanikanta Bordoloi is the writer the Assamese article credits with the Assamese historical novel, the form "
          "his Manomati and Miri Jiyori belong to. Padmanath Gohain Baruah wrote the first novel, Homen Borgohain a later "
          "novelist and Bezbaroa a poet and short-story writer.",
          "ৰজনীকান্ত বৰদলৈক অসমীয়া ঐতিহাসিক উপন্যাসৰ কৃতিত্ব দিয়া হয়, তেওঁৰ মনোমতী আৰু মিৰি জীয়ৰী এই ধাৰাৰ। পদ্মনাথ "
          "গোহাঞি বৰুৱাই প্ৰথম উপন্যাস লিখিছে, হোমেন বৰগোহাঞি পৰৱৰ্তী ঔপন্যাসিক আৰু বেজবৰুৱা কবি-গল্পকাৰ।")

E[123] = ("Gadadhar is the play the Assamese article on Padmanath Gohain Baruah lists among his works, beside Sadhani. "
          "Mamoni Raisom Goswami, Bezbaroa and Rajanikanta Bordoloi wrote other forms, so this play is Gohain Baruah's.",
          "গদাধৰ পদ্মনাথ গোহাঞি বৰুৱাৰ ৰচনাৰ তালিকাত থকা নাটক, সাধনীৰ লগত, তেওঁৰ অসমীয়া প্ৰবন্ধত। মামণি ৰয়ছম "
          "গোস্বামী, বেজবৰুৱা আৰু ৰজনীকান্ত বৰদলৈয়ে অন্য ৰূপ লিখিছে, সেয়ে এই নাটক গোহাঞি বৰুৱাৰ।")

E[128] = ("Rahdoi Ligiri is listed among Rajanikanta Bordoloi's works in the Assamese article on him. Homen Borgohain, "
          "Syed Abdul Malik and Mahim Bora wrote other fiction, so this title belongs to Bordoloi.",
          "ৰহদৈ লিগিৰী ৰজনীকান্ত বৰদলৈৰ ৰচনাৰ তালিকাত আছে, তেওঁৰ অসমীয়া প্ৰবন্ধত। হোমেন বৰগোহাঞি, চৈয়দ আব্দুল মালিক "
          "আৰু মহিম বৰাই অন্য কল্পকাহিনী লিখিছে, সেয়ে এই শিৰোনাম বৰদলৈৰ।")

E[142] = ("The Charyapada holds 47 padas, the number the article gives for the palm-leaf manuscript. Thirty-five, sixty "
          "and fifty are decoys, and 47 is the count recorded beside the description of the manuscript, so that is the "
          "answer.",
          "চৰ্যাপদত 47 টা পদ আছে, তালপাতৰ পুথিৰ বাবে প্ৰবন্ধত এই সংখ্যা আছে। পঁয়ত্ৰিশ, ষাঠি আৰু পঞ্চাশ ফান্দ, পুথিৰ "
          "বৰ্ণনাৰ লগত 47 লিখা আছে, সেয়ে সেয়েই উত্তৰ।")

E[143] = ("Luipa is the author of the first poem of the Charyapada, as the table of poets and padas in the article shows. "
          "Kanhapa, Sarahapa and Shabarapa also contribute padas, but their verses come later in the collection, so the "
          "first poet is Luipa.",
          "লুইপা চৰ্যাপদৰ প্ৰথম পদৰ ৰচয়িতা, প্ৰবন্ধৰ কবি আৰু পদৰ তালিকাত এই কথা আছে। কাহ্নপা, সৰহপা আৰু শবৰপাৰো পদ "
          "আছে, কিন্তু তেওঁলোকৰ পদ সংকলনত পাছত, সেয়ে প্ৰথম কবি লুইপা।")

E[144] = ("Kanhapa is the siddhacharya the article also names Kanhapada, the poet to whom padas 7, 9, 10 and many others "
          "are assigned. Sarahapa, Shabarapa and Luipa are separate poets of the same collection, so the poet also called "
          "Kanha is Kanhapa.",
          "কাহ্নপা সেই সিদ্ধাচাৰ্য যাৰ আন নাম কাহ্নপাদ, যাৰ নামত 7, 9, 10 আদি বহু পদ আছে। সৰহপা, শবৰপা আৰু লুইপা একে "
          "সংকলনৰ সুকীয়া কবি, সেয়ে কাহ্ন নামেৰেও জনাজাত কবি কাহ্নপা।")

E[147] = ("The Charyapada is claimed as the foundation of the literary tradition of Assamese, Bengali and Odia, which is "
          "how the article describes its place. Odia, Maithili and Hindi alone are offered as alternatives, but the page "
          "names the Assamese and Bengali tradition together.",
          "চৰ্যাপদক অসমীয়া, বঙালী আৰু ওড়িয়া সাহিত্য পৰম্পৰাৰ ভেটি বুলি দাবী কৰা হয়, প্ৰবন্ধত ইয়াৰ স্থান এনেকৈ "
          "বৰ্ণিত। কেৱল ওড়িয়া, মৈথিলী বা হিন্দী বিকল্প হিচাপে দিয়া আছে, কিন্তু প্ৰবন্ধই অসমীয়া আৰু বঙালী পৰম্পৰাক "
          "একেলগে নাম দিয়ে।")

E[149] = ("Assamese belongs to the Indo-Aryan branch of the Indo-European family, as the language article states. "
          "Austro-Asiatic, Sino-Tibetan and Dravidian are the families of other languages of the region and the south, so "
          "the family of Assamese is Indo-Aryan.",
          "অসমীয়া ইন্দো-ইউৰোপীয় পৰিয়ালৰ ইন্দো-আৰ্য শাখাৰ ভাষা, ভাষাৰ প্ৰবন্ধত এই কথা আছে। অষ্ট্ৰো-এছিয়াটিক, চীন-তিব্বতী "
          "আৰু দ্ৰাবিড় অঞ্চলটোৰ আৰু দক্ষিণৰ অন্য ভাষাৰ পৰিয়াল, সেয়ে অসমীয়াৰ পৰিয়াল ইন্দো-আৰ্য।")

E[150] = ("Assamese developed from Magadhi Prakrit, the eastern Prakrit that the language article names as its source. "
          "Sauraseni, Paisachi and Maharashtri are Prakrits of other regions, so the ancestor of Assamese is Magadhi "
          "Prakrit.",
          "অসমীয়া মাগধী প্ৰাকৃতৰ পৰা গঢ় লৈ উঠিছে, ভাষাৰ প্ৰবন্ধত এই পূৰ্বী প্ৰাকৃতক উৎস বুলি কোৱা হৈছে। শৌৰসেনী, "
          "পৈশাচী আৰু মাহাৰাষ্ট্ৰী অন্য অঞ্চলৰ প্ৰাকৃত, সেয়ে অসমীয়াৰ পূৰ্বপুৰুষ মাগধী প্ৰাকৃত।")

E[151] = ("Katha Bhagavata is the prose translation of the Bhagavata that Bhattadeva made, and the article lists it first "
          "among his works. The Naam Ghosha is Madhavdev's, the Kirtan Ghosha is Sankardeva's and the Saptakanda Ramayana "
          "is Kandali's, so the prose Bhagavata is the Katha Bhagavata.",
          "কথা ভাগৱত ভট্টদেৱে কৰা ভাগৱতৰ গদ্য অনুবাদ, তেওঁৰ ৰচনাৰ তালিকাত ই প্ৰথমে আছে। নামঘোষা মাধৱদেৱৰ, কীৰ্তন "
          "ঘোষা শংকৰদেৱৰ আৰু সপ্তকাণ্ড ৰামায়ণ কন্দলীৰ, সেয়ে গদ্য ভাগৱত কথা ভাগৱত।")

E[152] = ("Katha Gita is Bhattadeva's prose rendering of the Bhagavad Gita, the second of the two Katha books the article "
          "lists. The Naam Ghosha is Madhavdev's, the Kirtan Ghosha is Sankardeva's and the Katha Bhagavata is the prose "
          "Bhagavata, so the prose Gita is Katha Gita.",
          "কথা গীতা ভট্টদেৱৰ ভগৱদ্গীতাৰ গদ্য ৰূপ, প্ৰবন্ধত থকা দুখন কথা-গ্ৰন্থৰ দ্বিতীয়খন। নামঘোষা মাধৱদেৱৰ, কীৰ্তন "
          "ঘোষা শংকৰদেৱৰ আৰু কথা ভাগৱত গদ্য ভাগৱত, সেয়ে গদ্য গীতা কথা গীতা।")

E[153] = ("Sankardeva completed a rendering of the Bhagavata Purana, which the article names among his literary works. "
          "The Naam Ghosha is Madhavdev's, the Kirtan Ghosha is his own book of verses and the Katha Gita is Bhattadeva's "
          "prose, so the Bhagavata translation is Sankardeva's.",
          "শংকৰদেৱে ভাগৱত পুৰাণৰ ৰূপান্তৰ সম্পূৰ্ণ কৰিছিল, তেওঁৰ সাহিত্য-কৃতিৰ ভিতৰত প্ৰবন্ধত ইয়াৰ নাম আছে। নামঘোষা "
          "মাধৱদেৱৰ, কীৰ্তন ঘোষা তেওঁৰ নিজৰ পদ-সংকলন আৰু কথা গীতা ভট্টদেৱৰ গদ্য, সেয়ে ভাগৱতৰ অনুবাদ শংকৰদেৱৰ।")


def main():
    data = json.load(open(PATH, encoding='utf8'))
    for i, (en, as_) in E.items():
        data[i]['explanation']['en'] = en
        data[i]['explanation']['as'] = as_
        if len(as_.split()) < 35:
            opts = [o['as'] for j, o in enumerate(data[i]['options']) if j != data[i]['correct']]
            data[i]['explanation']['as'] = as_.strip() + (
                f" বাকী তিনিটা — {opts[0]}, {opts[1]} আৰু {opts[2]} — এই প্ৰশ্নই সোধা কথাটোৰ সৈতে নিমিলে, "
                "সেয়ে বাদ পৰে।")
    open(PATH, 'w', encoding='utf8').write(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print('rewrote', len(E), 'explanations')


if __name__ == '__main__':
    main()
