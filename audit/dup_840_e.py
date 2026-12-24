#!/usr/bin/env python3
"""Batch 840: rebuild the 16 unsourced titles (Q91-Q140 block) on new verified facts. R59."""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

R = {}


def q(se, sa, opts, key, ee, ea):
    return dict(stem=(se, sa), opts=opts, key=key, expl=(ee, ea))


R[91] = q("In which year was Saurabh Kumar Chaliha born?",
          "সৌৰভ কুমাৰ চলিহা কোন বছৰত জন্মগ্ৰহণ কৰিছিল?",
          [("1933", "1933"), ("1924", "1924"), ("1932", "1932"), ("1942", "1942")], 0,
          "Chaliha's article gives 1933 as his birth year, at Mangaldoi in Darrang district. 1924 is Birendra Kumar "
          "Bhattacharya's birth year, 1932 Homen Borgohain's and 1942 Mamoni Raisom Goswami's, so 1933 belongs to "
          "Chaliha, who wrote as Surendra Nath Medhi.",
          "চলিহাৰ প্ৰবন্ধত জন্মৰ বছৰ 1933, দৰং জিলাৰ মঙলদৈত, বুলি আছে। 1924 বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যৰ, 1932 হোমেন "
          "বৰগোহাঞিৰ আৰু 1942 মামণি ৰয়ছম গোস্বামীৰ জন্মৰ বছৰ, সেয়ে 1933 সুৰেন্দ্ৰ নাথ মেধি নামেৰে লিখা চলিহাৰ।")

R[93] = q("Birendra Kumar Bhattacharya is described on Wikipedia as one of the pioneers of which literature?",
          "ৱিকিপিডিয়াত বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যক কোন সাহিত্যৰ অগ্ৰণীসকলৰ এজন বুলি কোৱা হৈছে?",
          [("Modern Assamese literature", "আধুনিক অসমীয়া সাহিত্য"),
           ("Bengali literature", "বঙালী সাহিত্য"),
           ("Hindi literature", "হিন্দী সাহিত্য"),
           ("Odia literature", "ওড়িয়া সাহিত্য")], 0,
          "Bhattacharya's article calls him one of the pioneers of modern Assamese literature, and names Mrityunjay, "
          "Iyaruingam and Aai among his works. Bengali, Hindi and Odia literature are the traditions of other states, "
          "and no page connects him with them, so the literature is modern Assamese.",
          "ভট্টাচাৰ্যৰ প্ৰবন্ধত তেওঁক আধুনিক অসমীয়া সাহিত্যৰ অগ্ৰণীসকলৰ এজন বুলি কোৱা হৈছে, আৰু মৃত্যুঞ্জয়, ইয়াৰুইংগম "
          "আৰু আই তেওঁৰ ৰচনা হিচাপে আছে। বঙালী, হিন্দী আৰু ওড়িয়া অন্য ৰাজ্যৰ পৰম্পৰা, কোনো পৃষ্ঠাই তেওঁক সেইবোৰৰ "
          "লগত নজুৰায়, সেয়ে সাহিত্য আধুনিক অসমীয়া।")

R[119] = q("Which short-story collection did Mahim Bora publish in 1967?",
           "মহিম বৰাই 1967 চনত কোন চুটিগল্প-সংকলন প্ৰকাশ কৰিছিল?",
           [("Deha Garaka Prem", "দেহা গৰকা প্ৰেম"), ("Kathanibari Ghat", "কাথনিবাৰী ঘাট"),
            ("Ekhon Nadir Mrityu", "এখন নদীৰ মৃত্যু"), ("Rati Phula Phul", "ৰাতি ফুলা ফুল")], 0,
           "Mahim Bora's bibliography dates Deha Garaka Prem to 1967, with Kathanibari Ghat in 1961, Ekhon Nadir Mrityu "
           "in 1972 and Rati Phula Phul in 1977. The three other collections therefore belong to other years, so 1967 "
           "is the year of Deha Garaka Prem.",
           "মহিম বৰাৰ গ্ৰন্থপঞ্জীত দেহা গৰকা প্ৰেম 1967 চনৰ, কাথনিবাৰী ঘাট 1961, এখন নদীৰ মৃত্যু 1972 আৰু ৰাতি ফুলা "
           "ফুল 1977 চনৰ। সেয়ে বাকী তিনিটা সংকলন অন্য বছৰৰ, আৰু 1967 দেহা গৰকা প্ৰেমৰ বছৰ।")

R[125] = q("Nabakanta Barua's 'Sagor Dekhisa' is a collection of what?",
           "নৱকান্ত বৰুৱাৰ 'সাগৰ দেখিছা' কিৰ সংকলন?",
           [("Assamese poems", "অসমীয়া কবিতা"), ("Short stories", "চুটিগল্প"),
            ("Essays", "প্ৰবন্ধ"), ("One-act plays", "একাংক নাট")], 0,
           "Nabakanta Barua's article calls Sagor Dekhisa a collection of Assamese poems, the book for which he is best "
           "known. Short stories, essays and one-act plays are the other forms offered, and the page gives poetry as "
           "the form of this collection.",
           "নৱকান্ত বৰুৱাৰ প্ৰবন্ধত সাগৰ দেখিছাক অসমীয়া কবিতাৰ সংকলন বুলি কোৱা হৈছে, যিখনৰ বাবে তেওঁ সৰ্বাধিক "
           "জনাজাত। চুটিগল্প, প্ৰবন্ধ আৰু একাংক নাট অন্য ৰূপ, আৰু প্ৰবন্ধই এই সংকলনৰ ৰূপ কবিতা বুলি দিছে।")

R[126] = q("Which of these novels is Homen Borgohain's?",
           "এই উপন্যাসবোৰৰ কোনখন হোমেন বৰগোহাঞিৰ?",
           [("Atmanusandhan", "আত্মানুসন্ধান"), ("Mamore Dhora Tarowal", "মামৰে ধৰা তৰোৱাল"),
            ("Manomati", "মনোমতী"), ("Bhanumati", "ভানুমতী")], 0,
           "Homen Borgohain's article lists Atmanusandhan among his novels, with Pita-Putra, Matsyagandha and Saudor "
           "Puteke Nau Meli Jaai. Mamore Dhora Tarowal is Mamoni Raisom Goswami's, Manomati is Rajanikanta Bordoloi's "
           "and Bhanumati is Padmanath Gohain Baruah's, so Atmanusandhan is Borgohain's.",
           "হোমেন বৰগোহাঞিৰ প্ৰবন্ধত পিতা-পুত্ৰ, মৎস্যগন্ধা আৰু সাউদৰ পুতেকে নাও মেলি যায়ৰ লগত আত্মানুসন্ধান উপন্যাস "
           "হিচাপে আছে। মামৰে ধৰা তৰোৱাল মামণি ৰয়ছম গোস্বামীৰ, মনোমতী ৰজনীকান্ত বৰদলৈৰ আৰু ভানুমতী পদ্মনাথ গোহাঞি "
           "বৰুৱাৰ, সেয়ে আত্মানুসন্ধান বৰগোহাঞিৰ।")

R[129] = q("Which of Mamoni Raisom Goswami's novels is titled 'The Man from Chinnamasta' in English?",
           "মামণি ৰয়ছম গোস্বামীৰ কোন উপন্যাসৰ ইংৰাজী নাম 'The Man from Chinnamasta'?",
           [("Chinnamastar Manuhto", "ছিন্নমস্তাৰ মানুহ"), ("Mamore Dhora Tarowal", "মামৰে ধৰা তৰোৱাল"),
            ("Neelkanthi Braja", "নীলকণ্ঠী ব্ৰজ"), ("Adha Lekha Dastabej", "আধা লিখা দস্তাবেজ")], 0,
           "Goswami's article lists The Man from Chinnamasta among her works beside The Moth Eaten Howdah of the "
           "Tusker and Pages Stained With Blood. Mamore Dhora Tarowal and Neelkanthi Braja are other novels of hers and "
           "Adha Lekha Dastabej is her autobiography, so the Chinnamasta novel is Chinnamastar Manuhto.",
           "গোস্বামীৰ প্ৰবন্ধত The Moth Eaten Howdah of the Tusker আৰু Pages Stained With Bloodৰ লগত The Man from "
           "Chinnamasta তেওঁৰ ৰচনা হিচাপে আছে। মামৰে ধৰা তৰোৱাল আৰু নীলকণ্ঠী ব্ৰজ তেওঁৰ অন্য উপন্যাস আৰু আধা লিখা "
           "দস্তাবেজ আত্মজীৱনী, সেয়ে ছিন্নমস্তাৰ উপন্যাস ছিন্নমস্তাৰ মানুহ।")

R[130] = q("In which year did Mamoni Raisom Goswami receive the Sahitya Akademi Award?",
           "মামণি ৰয়ছম গোস্বামীয়ে কোন বছৰত সাহিত্য অকাডেমি বঁটা লাভ কৰিছিল?",
           [("1983", "1983"), ("2000", "2000"), ("2002", "2002"), ("2008", "2008")], 0,
           "Goswami's article records the Sahitya Akademi Award in 1983, before the Jnanpith of 2000. 2002 is the year "
           "of her Padma Shri and 2008 the year of the Principal Prince Claus award, so 1983 is the Akademi year.",
           "গোস্বামীৰ প্ৰবন্ধত 2000 চনৰ জ্ঞানপীঠৰ আগতে 1983 চনত সাহিত্য অকাডেমি বঁটা লাভৰ কথা আছে। 2002 তেওঁৰ "
           "পদ্মশ্ৰীৰ আৰু 2008 প্ৰিন্স ক্লজ বঁটাৰ বছৰ, সেয়ে 1983 অকাডেমিৰ বছৰ।")

R[131] = q("Which honour did Mahim Bora receive from the Government of India?",
           "মহিম বৰাই ভাৰত চৰকাৰৰ পৰা কোন সন্মান লাভ কৰিছিল?",
           [("The Padma Shri", "পদ্মশ্ৰী"), ("The Jnanpith Award", "জ্ঞানপীঠ বঁটা"),
            ("The Prince Claus Award", "প্ৰিন্স ক্লজ বঁটা"), ("The Assam Valley Literary Award", "অসম উপত্যকা সাহিত্য বঁটা")], 0,
           "Mahim Bora's article lists the Padma Shri beside the Sahitya Akademi Award among his honours. The Jnanpith "
           "went to Bhattacharya, Goswami and Phookan, the Prince Claus to Goswami and the Assam Valley award to "
           "Chaliha, so the honour from the Government of India is the Padma Shri.",
           "মহিম বৰাৰ প্ৰবন্ধত সাহিত্য অকাডেমি বঁটাৰ লগত পদ্মশ্ৰী তেওঁৰ সন্মান হিচাপে আছে। জ্ঞানপীঠ ভট্টাচাৰ্য, "
           "গোস্বামী আৰু ফুকনে পাইছিল, প্ৰিন্স ক্লজ গোস্বামীয়ে আৰু অসম উপত্যকা বঁটা চলিহাই, সেয়ে ভাৰত চৰকাৰৰ সন্মান "
           "পদ্মশ্ৰী।")

R[132] = q("Which short-story collection did Mahim Bora publish in 1972?",
           "মহিম বৰাই 1972 চনত কোন চুটিগল্প-সংকলন প্ৰকাশ কৰিছিল?",
           [("Ekhon Nadir Mrityu", "এখন নদীৰ মৃত্যু"), ("Deha Garaka Prem", "দেহা গৰকা প্ৰেম"),
            ("Kathanibari Ghat", "কাথনিবাৰী ঘাট"), ("Rati Phula Phul", "ৰাতি ফুলা ফুল")], 0,
           "Mahim Bora's bibliography dates Ekhon Nadir Mrityu to 1972, after Deha Garaka Prem of 1967 and Kathanibari "
           "Ghat of 1961. Rati Phula Phul is the collection of 1977, so 1972 is the year of Ekhon Nadir Mrityu.",
           "মহিম বৰাৰ গ্ৰন্থপঞ্জীত 1967 চনৰ দেহা গৰকা প্ৰেম আৰু 1961 চনৰ কাথনিবাৰী ঘাটৰ পাছত এখন নদীৰ মৃত্যু 1972 "
           "চনৰ। ৰাতি ফুলা ফুল 1977 চনৰ সংকলন, সেয়ে 1972 এখন নদীৰ মৃত্যুৰ বছৰ।")

R[133] = q("In which year was Mahim Bora president of the Asam Sahitya Sabha?",
           "মহিম বৰা কোন বছৰত অসম সাহিত্য সভাৰ সভাপতি আছিল?",
           [("1989", "1989"), ("1977", "1977"), ("2001", "2001"), ("1917", "1917")], 0,
           "Mahim Bora's Assamese article records that he was made president of the Asam Sahitya Sabha in 1989. 1977 is "
           "Syed Abdul Malik's term, 2001 to 2002 Homen Borgohain's and 1917 the year the Sabha was founded, so 1989 is "
           "Bora's year.",
           "মহিম বৰাৰ অসমীয়া প্ৰবন্ধত তেওঁ 1989 চনত অসম সাহিত্য সভাৰ সভাপতি পদত অধিষ্ঠিত হোৱা বুলি আছে। 1977 চৈয়দ "
           "আব্দুল মালিকৰ, 2001-2002 হোমেন বৰগোহাঞিৰ আৰু 1917 সভা গঠনৰ বছৰ, সেয়ে 1989 বৰাৰ বছৰ।")

R[134] = q("Which short-story collection did Mahim Bora publish in 1977?",
           "মহিম বৰাই 1977 চনত কোন চুটিগল্প-সংকলন প্ৰকাশ কৰিছিল?",
           [("Rati Phula Phul", "ৰাতি ফুলা ফুল"), ("Ekhon Nadir Mrityu", "এখন নদীৰ মৃত্যু"),
            ("Deha Garaka Prem", "দেহা গৰকা প্ৰেম"), ("Kathanibari Ghat", "কাথনিবাৰী ঘাট")], 0,
           "Mahim Bora's bibliography places Rati Phula Phul in 1977, after Ekhon Nadir Mrityu of 1972. Deha Garaka "
           "Prem is 1967 and Kathanibari Ghat 1961, so the collection of 1977 is Rati Phula Phul.",
           "মহিম বৰাৰ গ্ৰন্থপঞ্জীত 1972 চনৰ এখন নদীৰ মৃত্যুৰ পাছত ৰাতি ফুলা ফুল 1977 চনত আছে। দেহা গৰকা প্ৰেম 1967 "
           "আৰু কাথনিবাৰী ঘাট 1961, সেয়ে 1977 চনৰ সংকলন ৰাতি ফুলা ফুল।")

R[135] = q("Which of these novels is Rita Chowdhury's?",
           "এই উপন্যাসবোৰৰ কোনখন ৰীতা চৌধুৰীৰ?",
           [("Makam", "মাকাম"), ("Halodhiya Choraye Baodhan Khai", "হালধীয়া চৰায়ে বাওধান খায়"),
            ("Pita Putra", "পিতা-পুত্ৰ"), ("Edhani Mahir Hanhi", "এধানি মাহৰ হাঁহি")], 0,
           "Rita Chowdhury's article lists Makam with Deo Langkhui and Chinatown Days among her notable works. "
           "Halodhiya Choraye Baodhan Khai and Pita Putra are Homen Borgohain's and Edhani Mahir Hanhi is Mahim Bora's, "
           "so Makam is Chowdhury's.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত দেও লাংখুই আৰু চায়নাটাউন ডেইজৰ লগত মাকাম তেওঁৰ উল্লেখযোগ্য ৰচনা হিচাপে আছে। "
           "হালধীয়া চৰায়ে বাওধান খায় আৰু পিতা-পুত্ৰ হোমেন বৰগোহাঞিৰ আৰু এধানি মাহৰ হাঁহি মহিম বৰাৰ, সেয়ে মাকাম "
           "চৌধুৰীৰ।")

R[136] = q("Which of these novels is titled 'Chinatown Days' in English?",
           "এই উপন্যাসবোৰৰ কোনখনৰ ইংৰাজী নাম 'Chinatown Days'?",
           [("Chinatown Days", "চায়নাটাউন ডেইজ"), ("Makam", "মাকাম"),
            ("Deo Langkhui", "দেও লাংখুই"), ("Mamore Dhora Tarowal", "মামৰে ধৰা তৰোৱাল")], 0,
           "Rita Chowdhury's article lists Chinatown Days with Deo Langkhui and Makam among her notable works. Makam "
           "and Deo Langkhui are her other novels under their own titles and Mamore Dhora Tarowal is Mamoni Raisom "
           "Goswami's, so the English title Chinatown Days is the book itself.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত দেও লাংখুই আৰু মাকামৰ লগত চায়নাটাউন ডেইজ তেওঁৰ উল্লেখযোগ্য ৰচনা হিচাপে আছে। মাকাম "
           "আৰু দেও লাংখুই নিজৰ নামেৰে তেওঁৰ অন্য উপন্যাস আৰু মামৰে ধৰা তৰোৱাল মামণি ৰয়ছম গোস্বামীৰ, সেয়ে "
           "ইংৰাজী নাম চায়নাটাউন ডেইজ গ্ৰন্থখনেই।")

R[137] = q("In which year did Rita Chowdhury receive the Assam Valley Literary Award?",
           "ৰীতা চৌধুৰীয়ে কোন বছৰত অসম উপত্যকা সাহিত্য বঁটা লাভ কৰিছিল?",
           [("2017", "2017"), ("2008", "2008"), ("1981", "1981"), ("1995", "1995")], 0,
           "Rita Chowdhury's article lists the Assam Valley Literary Award in 2017, after her Sahitya Akademi Award of "
           "2008. 1981 is an Assam Sahitya Sabha award recorded for her and 1995 is Chaliha's Assam Valley year, so "
           "2017 is Chowdhury's.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত 2008 চনৰ সাহিত্য অকাডেমিৰ পাছত 2017 চনত অসম উপত্যকা সাহিত্য বঁটা আছে। 1981 তেওঁৰ "
           "অসম সাহিত্য সভাৰ বঁটা আৰু 1995 চলিহাৰ অসম উপত্যকা বঁটাৰ বছৰ, সেয়ে 2017 চৌধুৰীৰ।")

R[138] = q("Which of these works is by Anuradha Sharma Pujari?",
           "এই ৰচনাবোৰৰ কোনটো অনুৰাধা শৰ্মা পূজাৰীৰ?",
           [("Kanchan", "কাঞ্চন"), ("Jalchhabi", "জলছবি"),
            ("Mamore Dhora Tarowal", "মামৰে ধৰা তৰোৱাল"), ("Deo Langkhui", "দেও লাংখুই")], 0,
           "Anuradha Sharma Pujari's article lists Kanchan with The Heart's a Showbiz, Autograph and Yat Ekhon Aranya "
           "Asi among her works. Jalchhabi is also hers but it is asked in another question, while Mamore Dhora Tarowal "
           "is Goswami's and Deo Langkhui is Chowdhury's.",
           "অনুৰাধা শৰ্মা পূজাৰীৰ প্ৰবন্ধত The Heart's a Showbiz, Autograph আৰু Yat Ekhon Aranya Asiৰ লগত কাঞ্চন "
           "তেওঁৰ ৰচনা হিচাপে আছে। জলছবিও তেওঁৰ কিন্তু অন্য প্ৰশ্নত সোধা হৈছে, আনহাতে মামৰে ধৰা তৰোৱাল গোস্বামীৰ "
           "আৰু দেও লাংখুই চৌধুৰীৰ।")

R[140] = q("Which of these works is an autobiography by Anuradha Sharma Pujari?",
           "এই ৰচনাবোৰৰ কোনটো অনুৰাধা শৰ্মা পূজাৰীৰ আত্মজীৱনী?",
           [("Autograph", "অটোগ্ৰাফ"), ("Kanchan", "কাঞ্চন"),
            ("Jalchhabi", "জলছবি"), ("Yat Ekhon Aranya Asi", "যত এখন অৰণ্য আছে")], 0,
           "Anuradha Sharma Pujari's article lists Autograph as an autobiography among her works. Kanchan and Jalchhabi "
           "are her novels and Yat Ekhon Aranya Asi is listed as a novel, so the life-writing title is Autograph.",
           "অনুৰাধা শৰ্মা পূজাৰীৰ প্ৰবন্ধত অটোগ্ৰাফ আত্মজীৱনী হিচাপে তেওঁৰ ৰচনাৰ ভিতৰত আছে। কাঞ্চন আৰু জলছবি তেওঁৰ "
           "উপন্যাস আৰু যত এখন অৰণ্য আছে উপন্যাস হিচাপে তালিকাভুক্ত, সেয়ে জীৱন-লিখনৰ শিৰোনাম অটোগ্ৰাফ।")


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
    print('rebuilt', len(R), 'unsourced slots; count still', len(data))


if __name__ == '__main__':
    main()
