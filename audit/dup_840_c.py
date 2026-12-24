#!/usr/bin/env python3
"""Batch 840 duplicate repair, part 3 (slots 257-279). Owner rule R59."""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

R = {}


def q(se, sa, opts, key, ee, ea):
    return dict(stem=(se, sa), opts=opts, key=key, expl=(ee, ea))


R[257] = q("In which year did Birendra Kumar Bhattacharya die?",
           "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য কোন বছৰত মৃত্যুবৰণ কৰিছিল?",
           [("1997", "1997"), ("2011", "2011"), ("2016", "2016"), ("2021", "2021")], 0,
           "Birendra Kumar Bhattacharya's article gives his dates as 14 October 1924 to 6 August 1997. 2011 is Mamoni "
           "Raisom Goswami's death year, 2016 Mahim Bora's and 2021 Homen Borgohain's, so 1997 belongs to "
           "Bhattacharya.",
           "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যৰ প্ৰবন্ধত 1924 চনৰ 14 অক্টোবৰৰ পৰা 1997 চনৰ 6 আগষ্ট লৈ বছৰ আছে। 2011 মামণি "
           "ৰয়ছম গোস্বামীৰ, 2016 মহিম বৰাৰ আৰু 2021 হোমেন বৰগোহাঞিৰ মৃত্যুৰ বছৰ, সেয়ে 1997 ভট্টাচাৰ্যৰ।")

R[258] = q("Which of these is a novel by Birendra Kumar Bhattacharya?",
           "এইবোৰৰ কোনখন বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যৰ উপন্যাস?",
           [("Aai", "আই"), ("Pita Putra", "পিতা-পুত্ৰ"),
            ("Matsyagandha", "মৎস্যগন্ধা"), ("Neelkanthi Braja", "নীলকণ্ঠী ব্ৰজ")], 0,
           "Bhattacharya's article lists Aai with Mrityunjay and Iyaruingam among his notable works. Pita Putra and "
           "Matsyagandha are Homen Borgohain's and Neelkanthi Braja is Mamoni Raisom Goswami's, so Aai is "
           "Bhattacharya's novel.",
           "ভট্টাচাৰ্যৰ প্ৰবন্ধত মৃত্যুঞ্জয় আৰু ইয়াৰুইংগমৰ লগত আই তেওঁৰ উল্লেখযোগ্য ৰচনা হিচাপে আছে। পিতা-পুত্ৰ আৰু "
           "মৎস্যগন্ধা হোমেন বৰগোহাঞিৰ আৰু নীলকণ্ঠী ব্ৰজ মামণি ৰয়ছম গোস্বামীৰ, সেয়ে আই ভট্টাচাৰ্যৰ উপন্যাস।")

R[259] = q("In which year was Birendra Kumar Bhattacharya born?",
           "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য কোন বছৰত জন্মগ্ৰহণ কৰিছিল?",
           [("1924", "1924"), ("1932", "1932"), ("1942", "1942"), ("1933", "1933")], 0,
           "Bhattacharya's article gives 14 October 1924 as his birth date. 1932 is Homen Borgohain's birth year, 1942 "
           "Mamoni Raisom Goswami's and 1933 Saurabh Kumar Chaliha's, so 1924 is Bhattacharya's.",
           "ভট্টাচাৰ্যৰ প্ৰবন্ধত 1924 চনৰ 14 অক্টোবৰ জন্ম তাৰিখ বুলি আছে। 1932 হোমেন বৰগোহাঞিৰ, 1942 মামণি ৰয়ছম "
           "গোস্বামীৰ আৰু 1933 সৌৰভ কুমাৰ চলিহাৰ জন্মৰ বছৰ, সেয়ে 1924 ভট্টাচাৰ্যৰ।")

R[260] = q("In which year did Birendra Kumar Bhattacharya receive the Jnanpith Award?",
           "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যই কোন বছৰত জ্ঞানপীঠ বঁটা লাভ কৰিছিল?",
           [("1979", "1979"), ("2000", "2000"), ("2021", "2021"), ("1961", "1961")], 0,
           "Bhattacharya's article records the Jnanpith Award in 1979, the first for an Assamese writer. 2000 is Mamoni "
           "Raisom Goswami's Jnanpith year, 2021 Nilmani Phookan's and 1961 the year of his own Sahitya Akademi for "
           "Iyaruingam, so 1979 is the Jnanpith year.",
           "ভট্টাচাৰ্যৰ প্ৰবন্ধত 1979 চনত জ্ঞানপীঠ বঁটা লাভৰ কথা আছে, অসমীয়াৰ ভিতৰত প্ৰথম। 2000 মামণি ৰয়ছম "
           "গোস্বামীৰ জ্ঞানপীঠৰ, 2021 নীলমণি ফুকনৰ আৰু 1961 তেওঁৰে ইয়াৰুইংগমৰ সাহিত্য অকাডেমিৰ বছৰ, সেয়ে 1979 "
           "জ্ঞানপীঠৰ বছৰ।")

R[261] = q("Rita Chowdhury served as the director of which institution?",
           "ৰীতা চৌধুৰীয়ে কোন প্ৰতিষ্ঠানৰ সঞ্চালক হিচাপে কাম কৰিছিল?",
           [("The National Book Trust", "ৰাষ্ট্ৰীয় গ্ৰন্থ ন্যাস"),
            ("The Sahitya Akademi", "সাহিত্য অকাডেমি"),
            ("The Asam Sahitya Sabha", "অসম সাহিত্য সভা"),
            ("Cotton College", "কটন কলেজ")], 0,
           "Rita Chowdhury's article describes her as a former director of the National Book Trust, India, besides her "
           "editorship of Gariyoshi. The Sahitya Akademi is the award-giving body, the Asam Sahitya Sabha is the "
           "state's literary organisation and Cotton College is a college where she taught.",
           "ৰীতা চৌধুৰীৰ প্ৰবন্ধত গৰীয়সীৰ সম্পাদনাৰ বাহিৰেও তেওঁক ভাৰতৰ ৰাষ্ট্ৰীয় গ্ৰন্থ ন্যাসৰ প্ৰাক্তন সঞ্চালক বুলি "
           "কোৱা হৈছে। সাহিত্য অকাডেমি বঁটা-প্ৰদানকাৰী সংস্থা, অসম সাহিত্য সভা ৰাজ্যৰ সাহিত্য-অনুষ্ঠান আৰু কটন কলেজ "
           "তেওঁ অধ্যাপনা কৰা মহাবিদ্যালয়।")

R[262] = q("From which university did Nabakanta Barua take his M.A. in 1953?",
           "নৱকান্ত বৰুৱাই 1953 চনত কোন বিশ্ববিদ্যালয়ৰ পৰা এম.এ. লাভ কৰিছিল?",
           [("Aligarh Muslim University", "আলিগড় মুছলিম বিশ্ববিদ্যালয়"),
            ("Gauhati University", "গুৱাহাটী বিশ্ববিদ্যালয়"),
            ("Calcutta University", "কলিকতা বিশ্ববিদ্যালয়"),
            ("Visva-Bharati", "বিশ্বভাৰতী")], 0,
           "Nabakanta Barua's article records his M.A. from Aligarh Muslim University in 1953, after a B.A. with English "
           "honours in 1947. He studied at Cotton College and at Shantiniketan earlier, and Gauhati and Calcutta "
           "universities are not named for his degrees, so the M.A. is from Aligarh.",
           "নৱকান্ত বৰুৱাৰ প্ৰবন্ধত 1947 চনত ইংৰাজী সন্মানসহ বি.এ.ৰ পাছত 1953 চনত আলিগড় মুছলিম বিশ্ববিদ্যালয়ৰ পৰা "
           "এম.এ. বুলি আছে। তেওঁ আগতে কটন কলেজ আৰু শান্তিনিকেতনত পঢ়িছিল, আৰু গুৱাহাটী বা কলিকতা বিশ্ববিদ্যালয় "
           "তেওঁৰ ডিগ্ৰীৰ বাবে উল্লেখ নাই, সেয়ে এম.এ. আলিগড়ৰ।")

R[263] = q("In which year did Nabakanta Barua complete his B.A. with English honours?",
           "নৱকান্ত বৰুৱাই কোন বছৰত ইংৰাজী সন্মানসহ বি.এ. সম্পূৰ্ণ কৰিছিল?",
           [("1947", "1947"), ("1953", "1953"), ("1941", "1941"), ("1943", "1943")], 0,
           "Nabakanta Barua's article gives 1947 for his B.A. with English honours, taken after his time at Cotton "
           "College and Shantiniketan. 1953 is the year of his M.A., 1941 his matriculation and 1943 the year he went "
           "to Shantiniketan, so 1947 is the B.A. year.",
           "নৱকান্ত বৰুৱাৰ প্ৰবন্ধত কটন কলেজ আৰু শান্তিনিকেতনৰ পাছত 1947 চনত ইংৰাজী সন্মানসহ বি.এ. বুলি আছে। 1953 "
           "তেওঁৰ এম.এ.ৰ বছৰ, 1941 মেট্ৰিকৰ আৰু 1943 শান্তিনিকেতনলৈ যোৱা বছৰ, সেয়ে 1947 বি.এ.ৰ বছৰ।")

R[265] = q("In which year did Hemchandra Barua publish 'Adipath'?",
           "হেমচন্দ্ৰ বৰুৱাই 'আদিপাঠ' কোন বছৰত প্ৰকাশ কৰিছিল?",
           [("1873", "1873"), ("1859", "1859"), ("1882", "1882"), ("1892", "1892")], 0,
           "Hemchandra Barua's bibliography dates Adipath to 1873, after the Assamese grammar of 1859. 1882 is the year "
           "of Pathmala and 1892 the year of the school dictionary, so 1873 is Adipath's year.",
           "হেমচন্দ্ৰ বৰুৱাৰ গ্ৰন্থপঞ্জীত 1859 চনৰ অসমীয়া ব্যাকৰণৰ পাছত আদিপাঠ 1873 চনৰ বুলি আছে। 1882 পাঠ-মালাৰ "
           "বছৰ আৰু 1892 পঢ়াশলীয়া অভিধানৰ বছৰ, সেয়ে 1873 আদিপাঠৰ বছৰ।")

R[266] = q("In which year did Hemchandra Barua publish 'Pathmala'?",
           "হেমচন্দ্ৰ বৰুৱাই 'পাঠ-মালা' কোন বছৰত প্ৰকাশ কৰিছিল?",
           [("1882", "1882"), ("1873", "1873"), ("1859", "1859"), ("1892", "1892")], 0,
           "Hemchandra Barua's bibliography places Pathmala in 1882, between Adipath of 1873 and the school dictionary of "
           "1892. 1859 is the year of his Assamese grammar, so 1882 is the year of Pathmala.",
           "হেমচন্দ্ৰ বৰুৱাৰ গ্ৰন্থপঞ্জীত পাঠ-মালা 1882 চনত, 1873 চনৰ আদিপাঠ আৰু 1892 চনৰ পঢ়াশলীয়া অভিধানৰ মাজত। "
           "1859 তেওঁৰ অসমীয়া ব্যাকৰণৰ বছৰ, সেয়ে 1882 পাঠ-মালাৰ বছৰ।")

R[267] = q("In which year did Hemchandra Barua publish his school dictionary 'Porhaxoliya Obhidhan'?",
           "হেমচন্দ্ৰ বৰুৱাই তেওঁৰ পঢ়াশলীয়া অভিধান কোন বছৰত প্ৰকাশ কৰিছিল?",
           [("1892", "1892"), ("1859", "1859"), ("1873", "1873"), ("1882", "1882")], 0,
           "Hemchandra Barua's bibliography dates the Porhaxoliya Obhidhan to 1892, the school dictionary that followed "
           "Hemkosh. 1859 is the grammar, 1873 Adipath and 1882 Pathmala, so 1892 belongs to the school dictionary.",
           "হেমচন্দ্ৰ বৰুৱাৰ গ্ৰন্থপঞ্জীত হেমকোষৰ পাছত অহা পঢ়াশলীয়া অভিধান 1892 চনৰ। 1859 ব্যাকৰণ, 1873 আদিপাঠ আৰু "
           "1882 পাঠ-মালা, সেয়ে 1892 পঢ়াশলীয়া অভিধানৰ বছৰ।")

R[268] = q("In which year was Anandaram Dhekial Phukan born?",
           "আনন্দৰাম ঢেকিয়াল ফুকন কোন বছৰত জন্মগ্ৰহণ কৰিছিল?",
           [("1829", "1829"), ("1859", "1859"), ("1864", "1864"), ("1871", "1871")], 0,
           "Anandaram Dhekial Phukan's article gives his dates as 1829 to 1859. 1859 is his death year, 1864 Bezbaroa's "
           "birth year and 1871 Padmanath Gohain Baruah's, so 1829 is the year he was born.",
           "আনন্দৰাম ঢেকিয়াল ফুকনৰ প্ৰবন্ধত 1829 ৰ পৰা 1859 লৈ বছৰ আছে। 1859 তেওঁৰ মৃত্যুৰ বছৰ, 1864 বেজবৰুৱাৰ "
           "জন্মৰ আৰু 1871 পদ্মনাথ গোহাঞি বৰুৱাৰ, সেয়ে 1829 তেওঁৰ জন্মৰ বছৰ।")

R[270] = q("In which year did Anandaram Dhekial Phukan die?",
           "আনন্দৰাম ঢেকিয়াল ফুকন কোন বছৰত মৃত্যুবৰণ কৰিছিল?",
           [("1859", "1859"), ("1829", "1829"), ("1864", "1864"), ("1882", "1882")], 0,
           "Anandaram Dhekial Phukan's article gives 1859 as the end of his life, thirty years after his birth in 1829. "
           "1864 is Bezbaroa's birth year and 1882 the year of Hemchandra Barua's Pathmala, so 1859 is Phukan's death "
           "year.",
           "আনন্দৰাম ঢেকিয়াল ফুকনৰ প্ৰবন্ধত 1829 চনত জন্মৰ তিনি দশক পাছত 1859 চনত জীৱনৰ অন্ত বুলি আছে। 1864 বেজবৰুৱাৰ "
           "জন্মৰ বছৰ আৰু 1882 হেমচন্দ্ৰ বৰুৱাৰ পাঠ-মালাৰ বছৰ, সেয়ে 1859 ফুকনৰ মৃত্যুৰ বছৰ।")

R[271] = q("Under which pen name did Anandaram Dhekial Phukan write?",
           "আনন্দৰাম ঢেকিয়াল ফুকনে কোন ছদ্মনামেৰে লিখিছিল?",
           [("A Native", "এ নেটিভ"), ("Bihogi Kobi", "বিহগী কবি"),
            ("Sahityarathi", "সাহিত্যৰথী"), ("Upanyash Samrat", "উপন্যাস সম্ৰাট")], 0,
           "Anandaram Dhekial Phukan's article gives A Native as his pen name. Bihogi Kobi is Raghunath Choudhary's, "
           "Sahityarathi Bezbaroa's and Upanyash Samrat Bordoloi's, so the pen name of the Orunodoi-era pioneer is A "
           "Native.",
           "আনন্দৰাম ঢেকিয়াল ফুকনৰ প্ৰবন্ধত এ নেটিভ তেওঁৰ ছদ্মনাম বুলি আছে। বিহগী কবি ৰঘুনাথ চৌধুৰীৰ, সাহিত্যৰথী "
           "বেজবৰুৱাৰ আৰু উপন্যাস সম্ৰাট বৰদলৈৰ, সেয়ে অৰুণোদই যুগৰ অগ্ৰণীৰ ছদ্মনাম এ নেটিভ।")

R[272] = q("In which year did 'Orunodoi' stop publication?",
           "অৰুণোদই কোন বছৰত প্ৰকাশ বন্ধ কৰিছিল?",
           [("1883", "1883"), ("1846", "1846"), ("1889", "1889"), ("1903", "1903")], 0,
           "The Orunodoi article gives January 1846 for the first issue and 1883 for the final issue. 1889 is the year "
           "Jonaki began and 1903 the year Jonaki ended, so 1883 is the year Orunodoi closed.",
           "অৰুণোদইৰ প্ৰবন্ধত প্ৰথম সংখ্যা 1846 চনৰ জানুৱাৰী আৰু শেষ সংখ্যা 1883 চনত বুলি আছে। 1889 জোনাকী আৰম্ভ হোৱা "
           "আৰু 1903 জোনাকী শেষ হোৱা বছৰ, সেয়ে 1883 অৰুণোদই বন্ধ হোৱা বছৰ।")

R[273] = q("How often was 'Orunodoi' published?",
           "অৰুণোদই কিমান সময়ৰ মূৰে মূৰে প্ৰকাশ হৈছিল?",
           [("Monthly", "মাহেকীয়া"), ("Weekly", "সাপ্তাহিক"),
            ("Fortnightly", "পক্ষীয়া"), ("Quarterly", "ত্ৰৈমাসিক")], 0,
           "The Orunodoi article records the paper's frequency as monthly, with a circulation of seven hundred copies. "
           "Weekly, fortnightly and quarterly are the other intervals offered, and none of them is the frequency the "
           "page gives for this journal.",
           "অৰুণোদইৰ প্ৰবন্ধত কাকতখনৰ প্ৰকাশ মাহেকীয়া আৰু প্ৰচলন সাতশ কপি বুলি আছে। সাপ্তাহিক, পক্ষীয়া আৰু ত্ৰৈমাসিক "
           "অন্য সময়ছোৱা, তাৰ এটাও প্ৰবন্ধত দিয়া প্ৰকাশৰ সময় নহয়।")

R[274] = q("Who was the publisher of 'Orunodoi'?",
           "অৰুণোদইৰ প্ৰকাশক কোন আছিল?",
           [("Oliver Thomas Cutter", "অলিভাৰ টমাছ কাটাৰ"),
            ("Nathan Brown", "নাথান ব্ৰাউন"),
            ("Miles Bronson", "মাইলছ ব্ৰনছন"),
            ("Hemchandra Barua", "হেমচন্দ্ৰ বৰুৱা")], 0,
           "The Orunodoi article names Oliver Thomas Cutter as the publisher of the paper, printed at the Baptist "
           "Missionary Printing Press. Nathan Brown and Miles Bronson appear in its list of previous editors, and "
           "Hemchandra Barua was an Assamese writer, so the publisher is Cutter.",
           "অৰুণোদইৰ প্ৰবন্ধত বেপ্টিষ্ট মিছনেৰী প্ৰিণ্টিং প্ৰেছত ছপা কাকতখনৰ প্ৰকাশক অলিভাৰ টমাছ কাটাৰ বুলি আছে। নাথান "
           "ব্ৰাউন আৰু মাইলছ ব্ৰনছন ইয়াৰ পূৰ্বৰ সম্পাদকৰ তালিকাত, আৰু হেমচন্দ্ৰ বৰুৱা অসমীয়া লেখক, সেয়ে প্ৰকাশক "
           "কাটাৰ।")

R[275] = q("Which organisation brought out the magazine 'Jonaki'?",
           "কোন অনুষ্ঠানে 'জোনাকী' আলোচনী উলিয়াইছিল?",
           [("Asamiya Bhasa Unnati Sadhini Sabha", "অসমীয়া ভাষা উন্নতি সাধিনী সভা"),
            ("The Baptist Mission", "বেপ্টিষ্ট মিছন"),
            ("The Asam Sahitya Sabha", "অসম সাহিত্য সভা"),
            ("Cotton College", "কটন কলেজ")], 0,
           "The Jonaki article names the Asamiya Bhasa Unnati Sadhini Sabha as the company behind the magazine, with "
           "Chandra Kumar Agarwala as publisher. The Baptist Mission ran Orunodoi, the Asam Sahitya Sabha was founded in "
           "1917 and Cotton College is a college, so the Sabha of 1889 is the answer.",
           "জোনাকীৰ প্ৰবন্ধত আলোচনীখনৰ প্ৰতিষ্ঠান অসমীয়া ভাষা উন্নতি সাধিনী সভা বুলি আছে, প্ৰকাশক চন্দ্ৰ কুমাৰ "
           "আগৰৱালা। বেপ্টিষ্ট মিছনে অৰুণোদই চলাইছিল, অসম সাহিত্য সভা 1917 চনত গঠিত আৰু কটন কলেজ এখন মহাবিদ্যালয়, "
           "সেয়ে 1889 চনৰ সভাই উত্তৰ।")

R[276] = q("In which year did the magazine 'Jonaki' stop publication?",
           "জোনাকী আলোচনী কোন বছৰত প্ৰকাশ বন্ধ কৰিছিল?",
           [("1903", "1903"), ("1889", "1889"), ("1883", "1883"), ("1846", "1846")], 0,
           "The Jonaki article gives 9 February 1889 for the first issue and 1903 for the final issue. 1883 is the year "
           "Orunodoi closed and 1846 the year it began, so 1903 is the year Jonaki ended.",
           "জোনাকীৰ প্ৰবন্ধত প্ৰথম সংখ্যা 1889 চনৰ 9 ফেব্ৰুৱাৰী আৰু শেষ সংখ্যা 1903 চনত বুলি আছে। 1883 অৰুণোদই বন্ধ "
           "হোৱা আৰু 1846 আৰম্ভ হোৱা বছৰ, সেয়ে 1903 জোনাকী শেষ হোৱা বছৰ।")

R[277] = q("Who founded the Asam Sahitya Sabha along with Padmanath Gohain Baruah?",
           "পদ্মনাথ গোহাঞি বৰুৱাৰ লগত কোনে অসম সাহিত্য সভা প্ৰতিষ্ঠা কৰিছিল?",
           [("Chandranath Sharma and Sarat Chandra Goswami", "চন্দ্ৰনাথ শৰ্মা আৰু সৰৎ চন্দ্ৰ গোস্বামী"),
            ("Hemchandra Goswami and Satyanath Borah", "হেমচন্দ্ৰ গোস্বামী আৰু সত্যনাথ বৰা"),
            ("Chandra Kumar Agarwala and Kanaklal Baruah", "চন্দ্ৰ কুমাৰ আগৰৱালা আৰু কনকলাল বৰুৱা"),
            ("Lakshminath Bezbaroa and Rajanikanta Bordoloi", "লক্ষ্মীনাথ বেজবৰুৱা আৰু ৰজনীকান্ত বৰদলৈ")], 0,
           "The Asam Sahitya Sabha article names Padmanath Gohain Baruah, Chandranath Sharma and Sarat Chandra Goswami "
           "as its founders at Sivasagar in 1917. Hemchandra Goswami, Satyanath Borah, Chandra Kumar Agarwala and "
           "Kanaklal Baruah belong to the Jonaki editorial list, so the two founders with Gohain Baruah are Sharma and "
           "Goswami.",
           "অসম সাহিত্য সভাৰ প্ৰবন্ধত 1917 চনত চিৱসাগৰত পদ্মনাথ গোহাঞি বৰুৱা, চন্দ্ৰনাথ শৰ্মা আৰু সৰৎ চন্দ্ৰ গোস্বামীক "
           "প্ৰতিষ্ঠাপক বুলি কোৱা হৈছে। হেমচন্দ্ৰ গোস্বামী, সত্যনাথ বৰা, চন্দ্ৰ কুমাৰ আগৰৱালা আৰু কনকলাল বৰুৱা জোনাকীৰ "
           "সম্পাদক-তালিকাৰ, সেয়ে গোহাঞি বৰুৱাৰ লগৰ দুজন শৰ্মা আৰু গোস্বামী।")

R[278] = q("Which journal does the Asam Sahitya Sabha publish?",
           "অসম সাহিত্য সভাই কোন আলোচনী প্ৰকাশ কৰে?",
           [("Asam Sahitya Sabha Patrika", "অসম সাহিত্য সভা পত্ৰিকা"),
            ("Jonaki", "জোনাকী"), ("Bahi", "বাঁহী"), ("Gariyoshi", "গৰীয়সী")], 0,
           "The Asam Sahitya Sabha article gives Asam Sahitya Sabha Patrika as the organisation's publication. Jonaki "
           "belongs to 1889, Bahi to Bezbaroa's editorship and Gariyoshi to Rita Chowdhury, so the Sabha's own journal "
           "is the Patrika.",
           "অসম সাহিত্য সভাৰ প্ৰবন্ধত সংস্থাটোৰ প্ৰকাশনা হিচাপে অসম সাহিত্য সভা পত্ৰিকা দিয়া আছে। জোনাকী 1889 চনৰ, "
           "বাঁহী বেজবৰুৱাৰ সম্পাদনাৰ আৰু গৰীয়সী ৰীতা চৌধুৰীৰ, সেয়ে সভাৰ নিজৰ আলোচনী পত্ৰিকা।")

R[279] = q("Who was the 44th president of the Asam Sahitya Sabha, in 1977?",
           "1977 চনত অসম সাহিত্য সভাৰ 44 সংখ্যক সভাপতি কোন আছিল?",
           [("Syed Abdul Malik", "চৈয়দ আব্দুল মালিক"), ("Homen Borgohain", "হোমেন বৰগোহাঞি"),
            ("Mahim Bora", "মহিম বৰা"), ("Padmanath Gohain Baruah", "পদ্মনাথ গোহাঞি বৰুৱা")], 0,
           "Syed Abdul Malik's article records him as the 44th president of the Asam Sahitya Sabha in 1977. Homen "
           "Borgohain presided in 2001-2002, Mahim Bora in 1989 and Padmanath Gohain Baruah was the first president, so "
           "the 1977 term is Malik's.",
           "চৈয়দ আব্দুল মালিকৰ প্ৰবন্ধত তেওঁ 1977 চনত অসম সাহিত্য সভাৰ 44 সংখ্যক সভাপতি বুলি আছে। হোমেন বৰগোহাঞিয়ে "
           "2001-2002 ত, মহিম বৰাই 1989 ত আৰু পদ্মনাথ গোহাঞি বৰুৱা প্ৰথম সভাপতি, সেয়ে 1977 ৰ কাৰ্যকাল মালিকৰ।")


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
