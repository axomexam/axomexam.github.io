#!/usr/bin/env python3
"""Batch 840 duplicate repair, part 2 (slots 230-256). Owner rule R59."""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

R = {}


def q(se, sa, opts, key, ee, ea):
    return dict(stem=(se, sa), opts=opts, key=key, expl=(ee, ea))


R[230] = q("At which place was Homen Borgohain born?",
           "হোমেন বৰগোহাঞি কোন ঠাইত জন্মগ্ৰহণ কৰিছিল?",
           [("Dhakuakhana", "ঢকুৱাখনা"), ("Lawpara", "লাউপাৰা"),
            ("Mangaldoi", "মঙলদৈ"), ("Bordowa", "বৰদোৱা")], 0,
           "Homen Borgohain's article records his birth on 7 December 1932 at Dhakuakhana in undivided Lakhimpur "
           "district. Lawpara is Raghunath Choudhary's village, Mangaldoi is Chaliha's birthplace and Bordowa is "
           "Sankardeva's, so Dhakuakhana belongs to Borgohain.",
           "হোমেন বৰগোহাঞিৰ প্ৰবন্ধত 1932 চনৰ 7 ডিচেম্বৰত অবিভক্ত লখিমপুৰ জিলাৰ ঢকুৱাখনাত জন্ম বুলি আছে। লাউপাৰা "
           "ৰঘুনাথ চৌধুৰীৰ গাঁও, মঙলদৈ চলিহাৰ জন্মস্থান আৰু বৰদোৱা শংকৰদেৱৰ, সেয়ে ঢকুৱাখনা বৰগোহাঞিৰ।")

R[231] = q("Which of Homen Borgohain's books is a memoir of his own life?",
           "হোমেন বৰগোহাঞিৰ কোন গ্ৰন্থ তেওঁৰ নিজৰ জীৱনৰ স্মৃতিগ্ৰন্থ?",
           [("Dhumuha aru Ramdhenu", "ধুমুহা আৰু ৰামধেনু"), ("Atmanusandhan", "আত্মানুসন্ধান"),
            ("Matsyagandha", "মৎস্যগন্ধা"), ("Pita-Putra", "পিতা-পুত্ৰ")], 0,
           "Borgohain's article lists Dhumuha aru Ramdhenu as a two-volume memoir, and quotes from its second volume "
           "where he writes about his own life. Atmanusandhan, Matsyagandha and Pita-Putra are listed as his novels, so "
           "the memoir is Dhumuha aru Ramdhenu.",
           "বৰগোহাঞিৰ প্ৰবন্ধত ধুমুহা আৰু ৰামধেনু দুটা খণ্ডৰ স্মৃতিগ্ৰন্থ হিচাপে আছে, আৰু তাৰ দ্বিতীয় খণ্ডৰ পৰা তেওঁ "
           "নিজৰ জীৱনৰ কথা লিখা উদ্ধৃতি দিয়া হৈছে। আত্মানুসন্ধান, মৎস্যগন্ধা আৰু পিতা-পুত্ৰ তেওঁৰ উপন্যাস হিচাপে "
           "তালিকাভুক্ত, সেয়ে স্মৃতিগ্ৰন্থ ধুমুহা আৰু ৰামধেনু।")

R[232] = q("Who was the president of the Asam Sahitya Sabha from 2001 to 2002?",
           "2001 ৰ পৰা 2002 লৈ অসম সাহিত্য সভাৰ সভাপতি কোন আছিল?",
           [("Homen Borgohain", "হোমেন বৰগোহাঞি"), ("Mahim Bora", "মহিম বৰা"),
            ("Syed Abdul Malik", "চৈয়দ আব্দুল মালিক"), ("Birendra Kumar Bhattacharya", "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য")], 0,
           "Homen Borgohain's article states that he was president of the Assam Sahitya Sabha from 2001 to 2002. Mahim "
           "Bora held the post in 1989, Syed Abdul Malik in 1977 and Padmanath Gohain Baruah was the first president, so "
           "the years 2001 to 2002 belong to Borgohain.",
           "হোমেন বৰগোহাঞিৰ প্ৰবন্ধত তেওঁ 2001 ৰ পৰা 2002 লৈ অসম সাহিত্য সভাৰ সভাপতি আছিল বুলি আছে। মহিম বৰাই 1989 ত, "
           "চৈয়দ আব্দুল মালিকে 1977 ত পদত আছিল আৰু পদ্মনাথ গোহাঞি বৰুৱা প্ৰথম সভাপতি, সেয়ে 2001-2002 বৰগোহাঞিৰ।")

R[233] = q("In which year did Homen Borgohain die?",
           "হোমেন বৰগোহাঞি কোন বছৰত মৃত্যুবৰণ কৰিছিল?",
           [("2021", "2021"), ("2016", "2016"), ("2011", "2011"), ("1997", "1997")], 0,
           "Homen Borgohain's article gives his dates as 7 December 1932 to 12 May 2021. 2016 is Mahim Bora's death "
           "year, 2011 Mamoni Raisom Goswami's and 1997 Birendra Kumar Bhattacharya's, so 2021 is Borgohain's.",
           "হোমেন বৰগোহাঞিৰ প্ৰবন্ধত 1932 চনৰ 7 ডিচেম্বৰৰ পৰা 2021 চনৰ 12 মে' লৈ বছৰ আছে। 2016 মহিম বৰাৰ, 2011 "
           "মামণি ৰয়ছম গোস্বামীৰ আৰু 1997 বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যৰ মৃত্যুৰ বছৰ, সেয়ে 2021 বৰগোহাঞিৰ।")

R[234] = q("Which Assamese writer wrote the novel 'Puwar Purobi Sandhyar Bibhas' with his wife Niruphama?",
           "কোন অসমীয়া লেখকে পত্নী নিৰুপমাৰ সৈতে 'পুৱাৰ পূৰৱী সন্ধ্যাৰ বিভাস' উপন্যাস লিখিছিল?",
           [("Homen Borgohain", "হোমেন বৰগোহাঞি"), ("Nabakanta Barua", "নৱকান্ত বৰুৱা"),
            ("Nilmani Phookan", "নীলমণি ফুকন"), ("Saurabh Kumar Chaliha", "সৌৰভ কুমাৰ চলিহা")], 0,
           "Borgohain's Assamese article records that he and his wife, the writer Niruphama Borgohain, wrote the novel "
           "Puwar Purobi Sandhyar Bibhas together. Nabakanta Barua and Nilmani Phookan are poets and Chaliha a "
           "short-story writer, and none of them is linked to this novel.",
           "বৰগোহাঞিৰ অসমীয়া প্ৰবন্ধত তেওঁ আৰু পত্নী লেখিকা নিৰুপমা বৰগোহাঞিয়ে একেলগে পুৱাৰ পূৰৱী সন্ধ্যাৰ বিভাস "
           "উপন্যাস লিখা বুলি আছে। নৱকান্ত বৰুৱা আৰু নীলমণি ফুকন কবি আৰু চলিহা চুটিগল্পকাৰ, তেওঁলোকৰ লগত এই উপন্যাস "
           "জড়িত নহয়।")

R[235] = q("Which of these magazines was edited by Homen Borgohain?",
           "এই আলোচনীবোৰৰ কোনখন হোমেন বৰগোহাঞিয়ে সম্পাদনা কৰিছিল?",
           [("Nilachal", "নীলাচল"), ("Jonaki", "জোনাকী"),
            ("Orunodoi", "অৰুণোদই"), ("Ramdhenu", "ৰামধেনু")], 0,
           "Borgohain's article lists the newspapers and magazines he edited, including Nilachal, Satsari, Amar Asom "
           "and Sutradhar. Jonaki was Chandra Kumar Agarwala's, Orunodoi the Baptist mission's and Ramdhenu belongs to "
           "an earlier generation, so Nilachal is his.",
           "বৰগোহাঞিৰ প্ৰবন্ধত তেওঁ সম্পাদনা কৰা কাকত-আলোচনীৰ তালিকা আছে, য'ত নীলাচল, সাতসৰী, আমাৰ অসম আৰু সূত্ৰধাৰ "
           "আছে। জোনাকী চন্দ্ৰ কুমাৰ আগৰৱালাৰ, অৰুণোদই বেপ্টিষ্ট মিছনৰ আৰু ৰামধেনু পূৰ্বৰ প্ৰজন্মৰ, সেয়ে নীলাচল তেওঁৰ।")

R[236] = q("In which town was Saurabh Kumar Chaliha born?",
           "সৌৰভ কুমাৰ চলিহা কোন নগৰত জন্মগ্ৰহণ কৰিছিল?",
           [("Mangaldoi", "মঙলদৈ"), ("Lawpara", "লাউপাৰা"),
            ("Dhakuakhana", "ঢকুৱাখনা"), ("Guwahati", "গুৱাহাটী")], 0,
           "Chaliha's article records his birth in 1933 at Mangaldoi in Darrang district, as Surendra Nath Medhi. "
           "Lawpara is Raghunath Choudhary's village, Dhakuakhana is Borgohain's birthplace and Guwahati is Bordoloi's, "
           "so Mangaldoi is Chaliha's town.",
           "চলিহাৰ প্ৰবন্ধত 1933 চনত দৰং জিলাৰ মঙলদৈত সুৰেন্দ্ৰ নাথ মেধি হিচাপে জন্ম বুলি আছে। লাউপাৰা ৰঘুনাথ "
           "চৌধুৰীৰ গাঁও, ঢকুৱাখনা বৰগোহাঞিৰ জন্মস্থান আৰু গুৱাহাটী বৰদলৈৰ, সেয়ে মঙলদৈ চলিহাৰ নগৰ।")

R[237] = q("'Saurabh Kumar Chaliha' is the pen name of which writer?",
           "'সৌৰভ কুমাৰ চলিহা' কোন লেখকৰ ছদ্মনাম?",
           [("Surendra Nath Medhi", "সুৰেন্দ্ৰ নাথ মেধি"), ("Nabakanta Barua", "নৱকান্ত বৰুৱা"),
            ("Nilmani Phookan", "নীলমণি ফুকন"), ("Homen Borgohain", "হোমেন বৰগোহাঞি")], 0,
           "Chaliha's article opens with the statement that Surendra Nath Medhi, born in 1933, wrote under the name "
           "Saurabh Kumar Chaliha. Nabakanta Barua, Nilmani Phookan and Homen Borgohain wrote under their own names, so "
           "the writer behind the pen name is Surendra Nath Medhi.",
           "চলিহাৰ প্ৰবন্ধই আৰম্ভণিতে কয় যে 1933 চনত জন্মা সুৰেন্দ্ৰ নাথ মেধিয়ে সৌৰভ কুমাৰ চলিহা নামেৰে লিখিছিল। "
           "নৱকান্ত বৰুৱা, নীলমণি ফুকন আৰু হোমেন বৰগোহাঞিয়ে নিজৰ নামেৰে লিখিছে, সেয়ে ছদ্মনামৰ আঁৰৰ লেখক সুৰেন্দ্ৰ "
           "নাথ মেধি।")

R[238] = q("Which award did Saurabh Kumar Chaliha receive in 1995?",
           "সৌৰভ কুমাৰ চলিহাই 1995 চনত কোন বঁটা লাভ কৰিছিল?",
           [("Assam Valley Literary Award", "অসম উপত্যকা সাহিত্য বঁটা"),
            ("Sahitya Akademi Award", "সাহিত্য অকাডেমি বঁটা"),
            ("Jnanpith Award", "জ্ঞানপীঠ বঁটা"), ("Padma Shri", "পদ্মশ্ৰী")], 0,
           "Chaliha's article records the Assam Valley Literary Award in 1995, after the Sahitya Akademi Award of 1974 "
           "for Golam. The Akademi award therefore belongs to 1974, and no Jnanpith or Padma Shri is recorded for him, "
           "so 1995 is the Assam Valley award.",
           "চলিহাৰ প্ৰবন্ধত 1974 চনত গোলামৰ বাবে সাহিত্য অকাডেমি বঁটাৰ পাছত 1995 চনত অসম উপত্যকা সাহিত্য বঁটা "
           "লাভৰ কথা আছে। সেয়ে অকাডেমি বঁটা 1974 ৰ, আৰু তেওঁৰ নামত জ্ঞানপীঠ বা পদ্মশ্ৰী নাই, সেয়ে 1995 অসম উপত্যকা "
           "সাহিত্য বঁটাৰ।")

R[239] = q("In which year did Saurabh Kumar Chaliha's 'Golam' win the Sahitya Akademi Award?",
           "সৌৰভ কুমাৰ চলিহাৰ 'গোলাম'এ কোন বছৰত সাহিত্য অকাডেমি বঁটা লাভ কৰিছিল?",
           [("1974", "1974"), ("1981", "1981"), ("1983", "1983"), ("2008", "2008")], 0,
           "Chaliha's article says he received the Sahitya Akademi Award in 1974 for the collection Golam. 1981 is "
           "Nilmani Phookan's Akademi year, 1983 Mamoni Raisom Goswami's and 2008 Rita Chowdhury's, so 1974 is "
           "Chaliha's year.",
           "চলিহাৰ প্ৰবন্ধত তেওঁ 1974 চনত গোলাম সংকলনৰ বাবে সাহিত্য অকাডেমি বঁটা লাভ কৰা বুলি আছে। 1981 নীলমণি "
           "ফুকনৰ, 1983 মামণি ৰয়ছম গোস্বামীৰ আৰু 2008 ৰীতা চৌধুৰীৰ অকাডেমিৰ বছৰ, সেয়ে 1974 চলিহাৰ বছৰ।")

R[240] = q("In which year was Rita Chowdhury born?",
           "ৰীতা চৌধুৰী কোন বছৰত জন্মগ্ৰহণ কৰিছিল?",
           [("1960", "1960"), ("1942", "1942"), ("1964", "1964"), ("1932", "1932")], 0,
           "Rita Chowdhury's article gives 1960 as her birth year. 1942 is Mamoni Raisom Goswami's, 1964 Anuradha "
           "Sharma Pujari's and 1932 Homen Borgohain's, so 1960 belongs to Rita Chowdhury.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত জন্মৰ বছৰ 1960 বুলি আছে। 1942 মামণি ৰয়ছম গোস্বামীৰ, 1964 অনুৰাধা শৰ্মা পূজাৰীৰ "
           "আৰু 1932 হোমেন বৰগোহাঞিৰ, সেয়ে 1960 ৰীতা চৌধুৰীৰ।")

R[241] = q("Which Assamese literary magazine does Rita Chowdhury edit?",
           "ৰীতা চৌধুৰীয়ে কোন অসমীয়া সাহিত্য-আলোচনী সম্পাদনা কৰে?",
           [("Gariyoshi", "গৰীয়সী"), ("Sadin", "সাদিন"),
            ("Bahi", "বাঁহী"), ("Jonaki", "জোনাকী")], 0,
           "Rita Chowdhury's article calls her the literary editor of the magazine Gariyoshi. Sadin is edited by "
           "Anuradha Sharma Pujari, Bahi belonged to Bezbaroa and Jonaki to the 1889 generation, so Gariyoshi is "
           "Chowdhury's magazine.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত তেওঁক গৰীয়সী আলোচনীৰ সাহিত্য-সম্পাদক বুলি কোৱা হৈছে। সাদিন অনুৰাধা শৰ্মা পূজাৰীয়ে "
           "সম্পাদনা কৰে, বাঁহী বেজবৰুৱাৰ আৰু জোনাকী 1889 ৰ প্ৰজন্মৰ, সেয়ে গৰীয়সী চৌধুৰীৰ আলোচনী।")

R[242] = q("In which year did Rita Chowdhury receive the Sahitya Akademi Award?",
           "ৰীতা চৌধুৰীয়ে কোন বছৰত সাহিত্য অকাডেমি বঁটা লাভ কৰিছিল?",
           [("2008", "2008"), ("2017", "2017"), ("1981", "1981"), ("2021", "2021")], 0,
           "Rita Chowdhury's article lists the Sahitya Akademi Award in 2008, with the Assam Valley Literary Award "
           "following in 2017. 1981 is Nilmani Phookan's Akademi year and 2021 Anuradha Sharma Pujari's, so 2008 is "
           "Chowdhury's.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত 2008 চনত সাহিত্য অকাডেমি বঁটা আৰু 2017 চনত অসম উপত্যকা সাহিত্য বঁটা আছে। 1981 "
           "নীলমণি ফুকনৰ আৰু 2021 অনুৰাধা শৰ্মা পূজাৰীৰ অকাডেমিৰ বছৰ, সেয়ে 2008 চৌধুৰীৰ।")

R[243] = q("Which of these novels is Rita Chowdhury's?",
           "এই উপন্যাসবোৰৰ কোনখন ৰীতা চৌধুৰীৰ?",
           [("Deo Langkhui", "দেও লাংখুই"), ("Mamore Dhora Tarowal", "মামৰে ধৰা তৰোৱাল"),
            ("Pita Putra", "পিতা-পুত্ৰ"), ("Iyaruingam", "ইয়াৰুইংগম")], 0,
           "Rita Chowdhury's article lists Deo Langkhui, Makam and Chinatown Days as her notable works. Mamore Dhora "
           "Tarowal is Mamoni Raisom Goswami's, Pita Putra is Homen Borgohain's and Iyaruingam is Birendra Kumar "
           "Bhattacharya's, so Deo Langkhui is hers.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত দেও লাংখুই, মাকাম আৰু চায়নাটাউন ডেইজ তেওঁৰ উল্লেখযোগ্য ৰচনা হিচাপে আছে। মামৰে ধৰা "
           "তৰোৱাল মামণি ৰয়ছম গোস্বামীৰ, পিতা-পুত্ৰ হোমেন বৰগোহাঞিৰ আৰু ইয়াৰুইংগম বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যৰ, সেয়ে "
           "দেও লাংখুই তেওঁৰ।")

R[244] = q("In which year was Anuradha Sharma Pujari born?",
           "অনুৰাধা শৰ্মা পূজাৰী কোন বছৰত জন্মগ্ৰহণ কৰিছিল?",
           [("1964", "1964"), ("1960", "1960"), ("1933", "1933"), ("1942", "1942")], 0,
           "Anuradha Sharma Pujari's article gives 1964 as her birth year. 1960 is Rita Chowdhury's, 1933 Saurabh Kumar "
           "Chaliha's and 1942 Mamoni Raisom Goswami's, so 1964 belongs to Anuradha Sharma Pujari.",
           "অনুৰাধা শৰ্মা পূজাৰীৰ প্ৰবন্ধত জন্মৰ বছৰ 1964 বুলি আছে। 1960 ৰীতা চৌধুৰীৰ, 1933 সৌৰভ কুমাৰ চলিহাৰ আৰু "
           "1942 মামণি ৰয়ছম গোস্বামীৰ, সেয়ে 1964 অনুৰাধা শৰ্মা পূজাৰীৰ।")

R[245] = q("Which Assamese weekly does Anuradha Sharma Pujari edit?",
           "অনুৰাধা শৰ্মা পূজাৰীয়ে কোন অসমীয়া সাপ্তাহিক সম্পাদনা কৰে?",
           [("Sadin", "সাদিন"), ("Gariyoshi", "গৰীয়সী"),
            ("Bahi", "বাঁহী"), ("Satsari", "সাতসৰী")], 0,
           "Anuradha Sharma Pujari's article describes her as the editor of the weekly Sadin. Gariyoshi is Rita "
           "Chowdhury's magazine, Bahi was Bezbaroa's and Satsari was among the magazines Borgohain edited, so Sadin is "
           "hers.",
           "অনুৰাধা শৰ্মা পূজাৰীৰ প্ৰবন্ধত তেওঁক সাদিন সাপ্তাহিকৰ সম্পাদক বুলি কোৱা হৈছে। গৰীয়সী ৰীতা চৌধুৰীৰ, বাঁহী "
           "বেজবৰুৱাৰ আৰু সাতসৰী বৰগোহাঞিয়ে সম্পাদনা কৰা আলোচনীৰ ভিতৰত, সেয়ে সাদিন তেওঁৰ।")

R[246] = q("In which year did Anuradha Sharma Pujari receive the Sahitya Akademi Award?",
           "অনুৰাধা শৰ্মা পূজাৰীয়ে কোন বছৰত সাহিত্য অকাডেমি বঁটা লাভ কৰিছিল?",
           [("2021", "2021"), ("2008", "2008"), ("1981", "1981"), ("2017", "2017")], 0,
           "Anuradha Sharma Pujari's article records the Sahitya Akademi Award in 2021. 2008 is Rita Chowdhury's "
           "Akademi year, 1981 Nilmani Phookan's and 2017 the Assam Valley award for Rita Chowdhury, so 2021 is "
           "Pujari's year.",
           "অনুৰাধা শৰ্মা পূজাৰীৰ প্ৰবন্ধত 2021 চনত সাহিত্য অকাডেমি বঁটা লাভৰ কথা আছে। 2008 ৰীতা চৌধুৰীৰ অকাডেমিৰ, "
           "1981 নীলমণি ফুকনৰ আৰু 2017 ৰীতা চৌধুৰীৰ অসম উপত্যকা বঁটাৰ বছৰ, সেয়ে 2021 পূজাৰীৰ বছৰ।")

R[248] = q("Which poetry collection did Nilmani Phookan publish in 1963?",
           "নীলমণি ফুকনে 1963 চনত কোন কবিতা-সংকলন প্ৰকাশ কৰিছিল?",
           [("Surya Heno Nami Ahe Ei Nadiyedi", "সূৰ্য হেনো নামি আহে এই নদীদি"),
            ("Manas-pratima", "মনস-প্ৰতিমা"),
            ("Kabita", "কবিতা"),
            ("Gulapi Jamur Lagna", "গুলাপী জামুৰ লগ্ন")], 0,
           "Nilmani Phookan's article lists Surya Heno Nami Ahe Ei Nadiyedi as his 1963 collection. Manas-pratima and "
           "Phuli Thaka Suryamukhi Phultor Phale are dated 1971, and Kabita is the 2001 Sahitya Akademi volume, so the "
           "1963 book is Surya Heno Nami Ahe Ei Nadiyedi.",
           "নীলমণি ফুকনৰ প্ৰবন্ধত সূৰ্য হেনো নামি আহে এই নদীদি 1963 চনৰ সংকলন হিচাপে আছে। মনস-প্ৰতিমা আৰু ফুলি থকা "
           "সূৰ্যমুখী ফুলৰ ফালে 1971 চনৰ, আৰু কবিতা 2001 চনৰ সাহিত্য অকাডেমিৰ গ্ৰন্থ, সেয়ে 1963 ৰ পুথি সূৰ্য হেনো "
           "নামি আহে এই নদীদি।")

R[249] = q("In which year did the Sahitya Akademi publish Nilmani Phookan's 'Kabita'?",
           "সাহিত্য অকাডেমিয়ে নীলমণি ফুকনৰ 'কবিতা' কোন বছৰত প্ৰকাশ কৰিছিল?",
           [("2001", "2001"), ("1963", "1963"), ("1971", "1971"), ("1981", "1981")], 0,
           "Phookan's article dates the Sahitya Akademi edition of Kabita to 2001, with an ISBN of 81-260-1058-4. 1963 "
           "is the year of Surya Heno Nami Ahe Ei Nadiyedi, 1971 of Manas-pratima and 1981 the year of his Akademi "
           "award, so the book is the 2001 volume.",
           "ফুকনৰ প্ৰবন্ধত কবিতাৰ সাহিত্য অকাডেমি সংস্কৰণ 2001 চনৰ বুলি, ISBN 81-260-1058-4 সহ আছে। 1963 সূৰ্য হেনো "
           "নামি আহে এই নদীদিৰ, 1971 মনস-প্ৰতিমাৰ আৰু 1981 তেওঁৰ অকাডেমি বঁটাৰ বছৰ, সেয়ে গ্ৰন্থখন 2001 চনৰ সংস্কৰণ।")

R[251] = q("Which of these poetry collections is by Nilmani Phookan?",
           "এই কবিতা-সংকলনবোৰৰ কোনটো নীলমণি ফুকনৰ?",
           [("Manas-pratima", "মনস-প্ৰতিমা"), ("Alakananda", "অলকানন্দা"),
            ("Keteki", "কেতেকী"), ("Sagor Dekhisa", "সাগৰ দেখিছা")], 0,
           "Phookan's article lists Manas-pratima, published in 1971, among his collections. Alakananda is Nalini Bala "
           "Devi's, Keteki is Raghunath Choudhary's and Sagor Dekhisa is Nabakanta Barua's, so Manas-pratima is "
           "Phookan's.",
           "ফুকনৰ প্ৰবন্ধত 1971 চনত প্ৰকাশিত মনস-প্ৰতিমা তেওঁৰ সংকলন হিচাপে আছে। অলকানন্দা নলিনী বালা দেৱীৰ, কেতেকী "
           "ৰঘুনাথ চৌধুৰীৰ আৰু সাগৰ দেখিছা নৱকান্ত বৰুৱাৰ, সেয়ে মনস-প্ৰতিমা ফুকনৰ।")

R[252] = q("Which Assamese poet's collection is 'Sondhiyara Sur'?",
           "'সন্ধিয়াৰ সূৰ' কোন অসমীয়া কবিৰ সংকলন?",
           [("Nalini Bala Devi", "নলিনী বালা দেৱী"), ("Nilmani Phookan", "নীলমণি ফুকন"),
            ("Raghunath Choudhary", "ৰঘুনাথ চৌধুৰী"), ("Nabakanta Barua", "নৱকান্ত বৰুৱা")], 0,
           "Nalini Bala Devi's article lists Sondhiyara Sur first among her notable works. Nilmani Phookan's collections "
           "are Manas-pratima and Kabita, Raghunath Choudhary wrote Keteki and Nabakanta Barua Sagor Dekhisa, so "
           "Sondhiyara Sur is Nalini Bala Devi's.",
           "নলিনী বালা দেৱীৰ প্ৰবন্ধত সন্ধিয়াৰ সূৰ তেওঁৰ উল্লেখযোগ্য ৰচনাৰ তালিকাত প্ৰথমে আছে। নীলমণি ফুকনৰ সংকলন "
           "মনস-প্ৰতিমা আৰু কবিতা, ৰঘুনাথ চৌধুৰীয়ে কেতেকী আৰু নৱকান্ত বৰুৱাই সাগৰ দেখিছা লিখিছে, সেয়ে সন্ধিয়াৰ সূৰ "
           "নলিনী বালা দেৱীৰ।")

R[253] = q("Which work of Nalini Bala Devi is an autobiography?",
           "নলিনী বালা দেৱীৰ কোন ৰচনা আত্মজীৱনী?",
           [("Eri Oha Dinbur", "এৰি অহা দিনবোৰ"), ("Smritir Tirtha", "স্মৃতিৰ তীৰ্থ"),
            ("Biswadeepa", "বিশ্বদীপা"), ("Shantipath", "শান্তিপথ")], 0,
           "Nalini Bala Devi's article marks Eri Oha Dinbur as her autobiography, The Days Passed. Smritir Tirtha is a "
           "biography of her father, Biswadeepa collects biographies of famous women and Shantipath is an essay "
           "anthology, so the autobiography is Eri Oha Dinbur.",
           "নলিনী বালা দেৱীৰ প্ৰবন্ধত এৰি অহা দিনবোৰ আত্মজীৱনী হিচাপে চিহ্নিত। স্মৃতিৰ তীৰ্থ তেওঁৰ পিতৃৰ জীৱনী, "
           "বিশ্বদীপাত বিখ্যাত নাৰীসকলৰ জীৱনী সংকলিত আৰু শান্তিপথ প্ৰবন্ধ-সংকলন, সেয়ে আত্মজীৱনী এৰি অহা দিনবোৰ।")

R[254] = q("Which work of Nalini Bala Devi is a collection of essays?",
           "নলিনী বালা দেৱীৰ কোন ৰচনা প্ৰবন্ধ-সংকলন?",
           [("Shantipath", "শান্তিপথ"), ("Biswadeepa", "বিশ্বদীপা"),
            ("Alakananda", "অলকানন্দা"), ("Sondhiyara Sur", "সন্ধিয়াৰ সূৰ")], 0,
           "Nalini Bala Devi's article labels Shantipath an essay anthology. Biswadeepa is a collection of biographies, "
           "Alakananda and Sondhiyara Sur are poetry collections, so the essay collection is Shantipath.",
           "নলিনী বালা দেৱীৰ প্ৰবন্ধত শান্তিপথক প্ৰবন্ধ-সংকলন বুলি কোৱা হৈছে। বিশ্বদীপা জীৱনী-সংকলন, অলকানন্দা আৰু "
           "সন্ধিয়াৰ সূৰ কবিতা-সংকলন, সেয়ে প্ৰবন্ধ-সংকলন শান্তিপথ।")

R[255] = q("Which work of Nalini Bala Devi collects biographies of famous women?",
           "নলিনী বালা দেৱীৰ কোন ৰচনাত বিখ্যাত নাৰীসকলৰ জীৱনী সংকলিত?",
           [("Biswadeepa", "বিশ্বদীপা"), ("Shantipath", "শান্তিপথ"),
            ("Eri Oha Dinbur", "এৰি অহা দিনবোৰ"), ("Smritir Tirtha", "স্মৃতিৰ তীৰ্থ")], 0,
           "Nalini Bala Devi's article describes Biswadeepa as a collection of biographies of famous women. Shantipath "
           "is essays, Eri Oha Dinbur her autobiography and Smritir Tirtha the biography of her father, so Biswadeepa "
           "is the collection of women's lives.",
           "নলিনী বালা দেৱীৰ প্ৰবন্ধত বিশ্বদীপাক বিখ্যাত নাৰীসকলৰ জীৱনী-সংকলন বুলি বৰ্ণনা কৰা হৈছে। শান্তিপথ প্ৰবন্ধ, "
           "এৰি অহা দিনবোৰ আত্মজীৱনী আৰু স্মৃতিৰ তীৰ্থ পিতৃৰ জীৱনী, সেয়ে নাৰী-জীৱনীৰ সংকলন বিশ্বদীপা।")

R[256] = q("Who was the husband of the poet Nalini Bala Devi?",
           "কবি নলিনী বালা দেৱীৰ স্বামী কোন আছিল?",
           [("Jibeswar Changkakoti", "জীৱেশ্বৰ চাংকাকতি"),
            ("Chandra Mohan Patowary", "চন্দ্ৰ মোহন পাটোৱাৰী"),
            ("Madhaven Raisom Ayengar", "মাধৱেন ৰয়ছম আইয়েংগাৰ"),
            ("Indradhar Borgohain", "ইন্দ্ৰধৰ বৰগোহাঞি")], 0,
           "Nalini Bala Devi's article gives Jibeswar Changkakoti as her husband. Chandra Mohan Patowary is Rita "
           "Chowdhury's husband, Madhaven Raisom Ayengar was Mamoni Raisom Goswami's and Indradhar Borgohain was Homen "
           "Borgohain's father, so the poet's husband is Jibeswar Changkakoti.",
           "নলিনী বালা দেৱীৰ প্ৰবন্ধত জীৱেশ্বৰ চাংকাকতি তেওঁৰ স্বামী বুলি আছে। চন্দ্ৰ মোহন পাটোৱাৰী ৰীতা চৌধুৰীৰ স্বামী, "
           "মাধৱেন ৰয়ছম আইয়েংগাৰ মামণি ৰয়ছম গোস্বামীৰ আছিল আৰু ইন্দ্ৰধৰ বৰগোহাঞি হোমেন বৰগোহাঞিৰ পিতৃ, সেয়ে কবিৰ "
           "স্বামী জীৱেশ্বৰ চাংকাকতি।")


def main():
    data = json.load(open(PATH, encoding='utf8'))
    before = len(data)
    for i, spec in R.items():
        item = data[i]
        item['q']['en'], item['q']['as'] = spec['stem']
        for pos, (en, as_) in enumerate(spec['opts']):
            item['options'][pos]['en'] = en
            item['options'][pos]['as'] = as_
        item['correct'] = spec['key']
        item['explanation']['en'], item['explanation']['as'] = spec['expl']
    assert len(data) == before == 280, 'question count changed'
    open(PATH, 'w', encoding='utf8').write(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print('replaced', len(R), 'duplicate slots; count still', len(data))


if __name__ == '__main__':
    main()
