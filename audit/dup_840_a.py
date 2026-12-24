#!/usr/bin/env python3
"""Batch 840 duplicate repair, part 1 (slots 208-228).

Owner rule R59: a duplicate is replaced in its own slot by a same-type question on a
different fact from another verified source. The count stays 280; nothing is removed.
Every new key below is backed by a sentence from en/as Wikipedia fetched in this session.
"""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

W4 = ('Lakshminath Bezbaroa', 'Rajanikanta Bordoloi', 'Padmanath Gohain Baruah', 'Homen Borgohain')
W4A = ('লক্ষ্মীনাথ বেজবৰুৱা', 'ৰজনীকান্ত বৰদলৈ', 'পদ্মনাথ গোহাঞি বৰুৱা', 'হোমেন বৰগোহাঞি')

R = {}


def q(stem_en, stem_as, opts, key, expl_en, expl_as):
    return dict(stem=(stem_en, stem_as), opts=opts, key=key, expl=(expl_en, expl_as))


R[208] = q(
    "How many tales does Lakshminath Bezbaroa's 'Burhi Aair Sadhu' contain?",
    "লক্ষ্মীনাথ বেজবৰুৱাৰ 'বুঢ়ী আইৰ সাধু'ত কিমানটা সাধু আছে?",
    [("Thirty-one", "একত্ৰিশ"), ("Twenty-nine", "ঊনত্ৰিশ"), ("Twenty-five", "পঁচিশ"), ("Forty", "চল্লিশ")], 0,
    "Bezbaroa's article states that Burhi Air Xadhu contains thirty-one tales, while Kokadeuta Aru Nati-Lora contains "
    "twenty-nine. Twenty-nine therefore belongs to the other collection, and twenty-five and forty are counts that no "
    "page gives, so thirty-one is the number for Burhi Aair Sadhu.",
    "বেজবৰুৱাৰ প্ৰবন্ধত বুঢ়ী আইৰ সাধুত একত্ৰিশটা সাধু আছে বুলি কোৱা হৈছে, আনহাতে ককাদেউতা আৰু নাতি-ল'ৰাত "
    "ঊনত্ৰিশটা। সেয়ে ঊনত্ৰিশ আন সংকলনৰ, আৰু পঁচিশ ও চল্লিশ কোনো পৃষ্ঠাই নিদিয়া গণনা, সেয়ে বুঢ়ী আইৰ সাধুৰ "
    "সংখ্যা একত্ৰিশ।")

R[214] = q(
    "Which pen name does Rajanikanta Bordoloi carry in his Wikipedia article?",
    "ৰজনীকান্ত বৰদলৈৰ ৱিকিপিডিয়া প্ৰবন্ধত থকা ছদ্মনাম কোনটো?",
    [("Upanyash Samrat", "উপন্যাস সম্ৰাট"), ("Kalaguru", "কালাগুৰু"),
     ("Rupkonwar", "ৰূপকোঁৱৰ"), ("Sahityarathi", "সাহিত্যৰথী")], 0,
    "Bordoloi's article gives Upanyash Samrat, meaning king of the novel, as his pen name. Kalaguru is Bishnu Prasad "
    "Rabha's title, Rupkonwar is Jyotiprasad Agarwala's and Sahityarathi is Bezbaroa's, so the pen name recorded for "
    "Bordoloi is Upanyash Samrat.",
    "বৰদলৈৰ প্ৰবন্ধত উপন্যাস সম্ৰাট, অৰ্থাৎ উপন্যাসৰ ৰজা, তেওঁৰ ছদ্মনাম হিচাপে দিয়া আছে। কালাগুৰু বিষ্ণু প্ৰসাদ "
    "ৰাভাৰ, ৰূপকোঁৱৰ জ্যোতি প্ৰসাদ আগৰৱালাৰ আৰু সাহিত্যৰথী বেজবৰুৱাৰ, সেয়ে বৰদলৈৰ ছদ্মনাম উপন্যাস সম্ৰাট।")

R[215] = q(
    "In which city was Rajanikanta Bordoloi born?",
    "ৰজনীকান্ত বৰদলৈ কোন নগৰত জন্মগ্ৰহণ কৰিছিল?",
    [("Guwahati", "গুৱাহাটী"), ("Nagaon", "নগাঁও"), ("Jorhat", "যোৰহাট"), ("Tezpur", "তেজপুৰ")], 0,
    "Bordoloi's article records Guwahati as his birth place, on 24 November 1867, and the Assamese article adds that the "
    "family lived at Hedayetpur in the Kukurmuta area of the city. Nagaon, Jorhat and Tezpur are towns linked to other "
    "writers, so the birth city is Guwahati.",
    "বৰদলৈৰ প্ৰবন্ধত 1867 চনৰ 24 নৱেম্বৰত গুৱাহাটীত জন্ম বুলি আছে, আৰু অসমীয়া প্ৰবন্ধই যোগ দিয়ে যে পৰিয়ালটো "
    "নগৰখনৰ কুকুৰমূতাৰ হেদায়েতপুৰত থাকিছিল। নগাঁও, যোৰহাট আৰু তেজপুৰ অন্য লেখকৰ সৈতে জড়িত নগৰ, সেয়ে জন্মস্থান "
    "গুৱাহাটী।")

R[216] = q(
    "In which year did Rajanikanta Bordoloi die?",
    "ৰজনীকান্ত বৰদলৈ কোন বছৰত মৃত্যুবৰণ কৰিছিল?",
    [("1940", "1940"), ("1938", "1938"), ("1946", "1946"), ("1924", "1924")], 0,
    "Bordoloi's article gives 25 March 1940 as the date of his death, at Guwahati. 1938 is the year Bezbaroa died, 1946 "
    "is Padmanath Gohain Baruah's death year and 1924 is the year Bezbaroa presided over the Asam Sahitya Sabha, so 1940 "
    "belongs to Bordoloi.",
    "বৰদলৈৰ প্ৰবন্ধত 1940 চনৰ 25 মাৰ্চত গুৱাহাটীত মৃত্যু বুলি আছে। 1938 বেজবৰুৱাৰ মৃত্যুৰ বছৰ, 1946 পদ্মনাথ গোহাঞি "
    "বৰুৱাৰ মৃত্যুৰ বছৰ আৰু 1924 ত বেজবৰুৱাই অসম সাহিত্য সভাৰ সভাপতিত্ব কৰিছিল, সেয়ে 1940 বৰদলৈৰ।")

R[217] = q(
    "Bezbaroa's novel 'Podum Kunwari' is set against the backdrop of which rebellion?",
    "বেজবৰুৱাৰ 'পদুম কুঁৱৰী' উপন্যাস কোন বিদ্ৰোহৰ পটভূমিত ৰচিত?",
    [("The Dundiya rebellion", "দুন্দিয়া বিদ্ৰোহ"), ("The Phulaguri uprising", "ফুলগুৰি বিদ্ৰোহ"),
     ("The Quit India Movement", "ভাৰত ছোৱা আন্দোলন"), ("The Assam Movement", "অসম আন্দোলন")], 0,
    "Bezbaroa's article says that he wrote the novel Podum Kunwari in 1891 against the backdrop of the Dundiya "
    "rebellion, an uprising in Kamrup at the end of the eighteenth century. Phulaguri, the Quit India Movement and the "
    "Assam Movement are later or different events, so the backdrop is the Dundiya rebellion.",
    "বেজবৰুৱাৰ প্ৰবন্ধত তেওঁ 1891 চনত দুন্দিয়া বিদ্ৰোহৰ পটভূমিত পদুম কুঁৱৰী উপন্যাস লিখা বুলি আছে, যি বিদ্ৰোহ "
    "অষ্টাদশ শতিকাৰ শেষত কামৰূপত হৈছিল। ফুলগুৰি, ভাৰত ছোৱা আন্দোলন আৰু অসম আন্দোলন পাছৰ বা অন্য ঘটনা, সেয়ে "
    "পটভূমি দুন্দিয়া বিদ্ৰোহ।")

R[218] = q(
    "In which year was Padmanath Gohain Baruah born?",
    "পদ্মনাথ গোহাঞি বৰুৱা কোন বছৰত জন্মগ্ৰহণ কৰিছিল?",
    [("1871", "1871"), ("1867", "1867"), ("1868", "1868"), ("1879", "1879")], 0,
    "Padmanath Gohain Baruah's article gives his dates as 1871 to 1946, and the Assamese article places the birth on 24 "
    "November 1871 at Nakari village in North Lakhimpur. 1867 is Bordoloi's birth year, 1868 Bezbaroa's and 1879 "
    "Raghunath Choudhary's, so 1871 is Gohain Baruah's.",
    "পদ্মনাথ গোহাঞি বৰুৱাৰ প্ৰবন্ধত 1871 ৰ পৰা 1946 লৈ বছৰ আছে, আৰু অসমীয়া প্ৰবন্ধত 1871 চনৰ 24 নৱেম্বৰত উত্তৰ "
    "লখিমপুৰৰ নকাৰী গাঁৱত জন্ম বুলি আছে। 1867 বৰদলৈৰ, 1868 বেজবৰুৱাৰ আৰু 1879 ৰঘুনাথ চৌধুৰীৰ, সেয়ে 1871 "
    "গোহাঞি বৰুৱাৰ।")

R[219] = q(
    "Which magazine did Lakshminath Bezbaroa publish and edit from 1909?",
    "১৯০৯ চনৰ পৰা লক্ষ্মীনাথ বেজবৰুৱাই কোন আলোচনী প্ৰকাশ আৰু সম্পাদনা কৰিছিল?",
    [("Bahi", "বাঁহী"), ("Jonaki", "জোনাকী"), ("Orunodoi", "অৰুণোদই"), ("Ramdhenu", "ৰামধেনু")], 0,
    "The Assamese article on Bezbaroa records that in 1909 he published and edited the magazine Bahi. Jonaki was "
    "launched by Chandra Kumar Agarwala in 1889, Orunodoi belongs to the Baptist mission and Ramdhenu to a later "
    "generation, so the magazine of 1909 is Bahi.",
    "বেজবৰুৱাৰ অসমীয়া প্ৰবন্ধত 1909 চনত তেওঁ বাঁহী আলোচনী প্ৰকাশ আৰু সম্পাদনা কৰা বুলি আছে। জোনাকী 1889 চনত চন্দ্ৰ "
    "কুমাৰ আগৰৱালাই আৰম্ভ কৰিছিল, অৰুণোদই বেপ্টিষ্ট মিছনৰ আৰু ৰামধেনু পৰৱৰ্তী প্ৰজন্মৰ, সেয়ে 1909 চনৰ আলোচনী বাঁহী।")

R[220] = q(
    "How many tales does 'Kokadeuta Aru Nati-Lora' contain?",
    "'ককাদেউতা আৰু নাতি-ল'ৰা'ত কিমানটা সাধু আছে?",
    [("Twenty-nine", "ঊনত্ৰিশ"), ("Thirty-one", "একত্ৰিশ"), ("Twenty-five", "পঁচিশ"), ("Forty", "চল্লিশ")], 0,
    "Bezbaroa's article gives twenty-nine tales for Kokadeuta Aru Nati-Lora, against thirty-one for Burhi Air Xadhu. "
    "Thirty-one therefore belongs to the other collection, and twenty-five and forty are counts no page records, so "
    "twenty-nine is the number here.",
    "বেজবৰুৱাৰ প্ৰবন্ধত ককাদেউতা আৰু নাতি-ল'ৰাৰ বাবে ঊনত্ৰিশটা সাধু আছে, আনহাতে বুঢ়ী আইৰ সাধুত একত্ৰিশটা। সেয়ে "
    "একত্ৰিশ আন সংকলনৰ, আৰু পঁচিশ ও চল্লিশ কোনো পৃষ্ঠাই নিদিয়া গণনা, সেয়ে ইয়াত ঊনত্ৰিশ।")

R[221] = q(
    "In which village was the poet Raghunath Choudhary born?",
    "কবি ৰঘুনাথ চৌধুৰী কোন গাঁৱত জন্মগ্ৰহণ কৰিছিল?",
    [("Lawpara", "লাউপাৰা"), ("Bordowa", "বৰদোৱা"), ("Dhakuakhana", "ঢকুৱাখনা"), ("Mangaldoi", "মঙলদৈ")], 0,
    "Raghunath Choudhary's article records his birth in 1879 at Lawpara village in undivided Kamrup district, now part "
    "of Nalbari. Bordowa is Sankardeva's birthplace, Dhakuakhana is Homen Borgohain's and Mangaldoi is Chaliha's, so the "
    "village of the poet is Lawpara.",
    "ৰঘুনাথ চৌধুৰীৰ প্ৰবন্ধত 1879 চনত অবিভক্ত কামৰূপ জিলাৰ লাউপাৰা গাঁৱত জন্ম বুলি আছে, যি এতিয়া নলবাৰীৰ অন্তৰ্গত। "
    "বৰদোৱা শংকৰদেৱৰ জন্মস্থান, ঢকুৱাখনা হোমেন বৰগোহাঞিৰ আৰু মঙলদৈ চলিহাৰ, সেয়ে কবিৰ গাঁও লাউপাৰা।")

R[222] = q(
    "Which poetry collection did Raghunath Choudhary publish in 1910?",
    "ৰঘুনাথ চৌধুৰীয়ে 1910 চনত কোন কবিতা-সংকলন প্ৰকাশ কৰিছিল?",
    [("Xaadori", "শাওদৰী"), ("Keteki", "কেতেকী"), ("Kaarbala", "কাৰবালা"), ("Dohikatara", "দহিকতৰা")], 0,
    "Raghunath Choudhary's bibliography opens with Xaadori in 1910, followed by Keteki in 1918, Kaarbala in 1923 and "
    "Dohikatara in 1931. The other three titles therefore belong to later years, and 1910 is the year of Xaadori, his "
    "first literary work.",
    "ৰঘুনাথ চৌধুৰীৰ গ্ৰন্থপঞ্জী 1910 চনৰ শাওদৰীৰে আৰম্ভ হয়, পাছত 1918 ত কেতেকী, 1923 ত কাৰবালা আৰু 1931 ত দহিকতৰা। "
    "সেয়ে বাকী তিনিটা শিৰোনাম পাছৰ বছৰৰ, আৰু 1910 তেওঁৰ প্ৰথম সাহিত্য-কৃতি শাওদৰীৰ বছৰ।")

R[223] = q(
    "Who composed the tune of 'O Mur Apunar Desh', the Assamese national song?",
    "'অ মোৰ আপোনাৰ দেশ' অসমীয়া ৰাষ্ট্ৰীয় গীতৰ সুৰকাৰ কোন?",
    [("Kamalaprasad Agarwala", "কমলাপ্ৰসাদ আগৰৱালা"), ("Jyotiprasad Agarwala", "জ্যোতি প্ৰসাদ আগৰৱালা"),
     ("Bishnu Prasad Rabha", "বিষ্ণু প্ৰসাদ ৰাভা"), ("Lakshminath Bezbaroa", "লক্ষ্মীনাথ বেজবৰুৱা")], 0,
    "The Assamese article on Bezbaroa says the words of O Mur Apunar Desh are his and that the tune was composed by "
    "Kamalaprasad Agarwala, and that the song was adopted as the national song at Tezpur in 1928. Jyotiprasad and "
    "Bishnu Prasad Rabha are other artists and Bezbaroa wrote the words, not the tune.",
    "বেজবৰুৱাৰ অসমীয়া প্ৰবন্ধত অ মোৰ আপোনাৰ দেশৰ কথা তেওঁৰ আৰু সুৰ কমলাপ্ৰসাদ আগৰৱালাৰ বুলি, আৰু 1928 চনত তেজপুৰত "
    "গীতটিক ৰাষ্ট্ৰীয় গীত হিচাপে গ্ৰহণ কৰা বুলি আছে। জ্যোতি প্ৰসাদ আৰু বিষ্ণু প্ৰসাদ ৰাভা অন্য শিল্পী, বেজবৰুৱাই "
    "কথা লিখিছে, সুৰ নহয়।")

R[224] = q(
    "In which year was Bezbaroa's historical play 'Belimar' published?",
    "বেজবৰুৱাৰ বুৰঞ্জীমূলক নাট 'বেলিমাৰ' কোন বছৰত প্ৰকাশ পাইছিল?",
    [("1915", "1915"), ("1904", "1904"), ("1931", "1931"), ("1909", "1909")], 0,
    "Bezbaroa's article dates Belimar, with Jaymati Kunwari and Chakradhwaj Singha, to 1915. 1904 is the year of "
    "Kripabar Barbaruar Kakotar Topola, 1931 is the year of the play Ho Ya Ba Ra La and 1909 is the year of Surabhi, so "
    "1915 is Belimar's year.",
    "বেজবৰুৱাৰ প্ৰবন্ধত জয়মতী কুঁৱৰী আৰু চক্ৰধ্বজ সিংহৰ লগত বেলিমাৰ 1915 চনৰ বুলি আছে। 1904 কৃপাবৰ বৰবৰুৱাৰ কাকতৰ "
    "টোপোলাৰ বছৰ, 1931 নাটক হ য ব ৰ লৰ বছৰ আৰু 1909 সুৰভিৰ বছৰ, সেয়ে বেলিমাৰ 1915 চনৰ।")

R[226] = q(
    "Which of these is a prahasan (farce) written by Bezbaroa?",
    "এইবোৰৰ কোনটো বেজবৰুৱাই লিখা প্ৰহসন?",
    [("Litikai", "লিতিকাই"), ("Belimar", "বেলিমাৰ"),
     ("Sadhani", "সাধনী"), ("Kaniyar Kirtan", "কনিয়াৰ কীৰ্তন")], 0,
    "Bezbaroa's article divides his plays into prahasan and chronicle plays, and lists Litikai, Nomal, Pachani and "
    "Chikarpati-Nikarpati as the prahasans. Belimar is one of his chronicle plays, Sadhani is Padmanath Gohain Baruah's "
    "and Kaniyar Kirtan is Hemchandra Barua's, so the farce here is Litikai.",
    "বেজবৰুৱাৰ প্ৰবন্ধই তেওঁৰ নাটক প্ৰহসন আৰু বুৰঞ্জীমূলক শাখাত ভাগ কৰি লিতিকাই, নোমল, পাচনি আৰু চিকৰপতি-নিকৰপতিক "
    "প্ৰহসন বুলি দিছে। বেলিমাৰ তেওঁৰ বুৰঞ্জীমূলক নাট, সাধনী পদ্মনাথ গোহাঞি বৰুৱাৰ আৰু কনিয়াৰ কীৰ্তন হেমচন্দ্ৰ "
    "বৰুৱাৰ, সেয়ে ইয়াৰ প্ৰহসন লিতিকাই।")

R[227] = q(
    "In which year did Mamoni Raisom Goswami die?",
    "মামণি ৰয়ছম গোস্বামী কোন বছৰত মৃত্যুবৰণ কৰিছিল?",
    [("2011", "2011"), ("2000", "2000"), ("2002", "2002"), ("2008", "2008")], 0,
    "Mamoni Raisom Goswami's article gives her dates as 14 November 1942 to 29 November 2011. 2000 is the year of her "
    "Jnanpith, 2002 the year of her Padma Shri and 2008 the year of the Prince Claus award, so 2011 is the year of her "
    "death.",
    "মামণি ৰয়ছম গোস্বামীৰ প্ৰবন্ধত 1942 চনৰ 14 নৱেম্বৰৰ পৰা 2011 চনৰ 29 নৱেম্বৰ লৈ বছৰ আছে। 2000 তেওঁৰ জ্ঞানপীঠৰ, "
    "2002 পদ্মশ্ৰীৰ আৰু 2008 প্ৰিন্স ক্লজ বঁটাৰ বছৰ, সেয়ে 2011 তেওঁৰ মৃত্যুৰ বছৰ।")

R[228] = q(
    "Which honour did Mamoni Raisom Goswami receive in 2002?",
    "মামণি ৰয়ছম গোস্বামীয়ে 2002 চনত কোন সন্মান লাভ কৰিছিল?",
    [("Padma Shri", "পদ্মশ্ৰী"), ("Jnanpith Award", "জ্ঞানপীঠ বঁটা"),
     ("Sahitya Akademi Award", "সাহিত্য অকাডেমি বঁটা"), ("Prince Claus Award", "প্ৰিন্স ক্লজ বঁটা")], 0,
    "Her article lists the Padma Shri in 2002 beside the Jnanpith of 2000 and the Principal Prince Claus award of 2008. "
    "The Sahitya Akademi Award came in 1983, so 2002 is the year of the Padma Shri and not of the other three honours.",
    "তেওঁৰ প্ৰবন্ধত 2002 চনৰ পদ্মশ্ৰী, 2000 চনৰ জ্ঞানপীঠ আৰু 2008 চনৰ প্ৰিন্স ক্লজ বঁটা আছে। সাহিত্য অকাডেমি বঁটা "
    "1983 চনত, সেয়ে 2002 পদ্মশ্ৰীৰ বছৰ, বাকী তিনিটা সন্মানৰ নহয়।")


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
