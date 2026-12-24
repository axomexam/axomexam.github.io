#!/usr/bin/env python3
"""Batch 840 duplicate repair, part 4 (slots 29, 115, 120, 157, 158, 160, 161, 201, 210). R59."""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

R = {}


def q(se, sa, opts, key, ee, ea):
    return dict(stem=(se, sa), opts=opts, key=key, expl=(ee, ea))


R[29] = q("In which years did the prose writer Bhattadeva live?",
          "গদ্যকাৰ ভট্টদেৱে কোন বছৰছোৱাত জীৱন ধাৰণ কৰিছিল?",
          [("1558 to 1638", "1558 ৰ পৰা 1638"), ("1449 to 1568", "1449 ৰ পৰা 1568"),
           ("1829 to 1859", "1829 ৰ পৰা 1859"), ("1864 to 1938", "1864 ৰ পৰা 1938")], 0,
          "Bhattadeva's article gives his dates as 1558 to 1638, the seventeenth-century prose writer and Sanskrit "
          "scholar of the Ekasarana order. 1449 to 1568 are Sankardeva's dates, 1829 to 1859 Anandaram Dhekial Phukan's "
          "and 1864 to 1938 Bezbaroa's, so the prose writer's span is the first option.",
          "ভট্টদেৱৰ প্ৰবন্ধত 1558 ৰ পৰা 1638 লৈ বছৰ আছে, একশৰণ ধৰ্মৰ সপ্তদশ শতিকাৰ গদ্যকাৰ আৰু সংস্কৃত পণ্ডিত। 1449 ৰ "
          "পৰা 1568 শংকৰদেৱৰ, 1829 ৰ পৰা 1859 আনন্দৰাম ঢেকিয়াল ফুকনৰ আৰু 1864 ৰ পৰা 1938 বেজবৰুৱাৰ, সেয়ে গদ্যকাৰৰ "
          "সময় প্ৰথমটো।")

R[115] = q("Which of these novels is Syed Abdul Malik's?",
           "এই উপন্যাসবোৰৰ কোনখন চৈয়দ আব্দুল মালিকৰ?",
           [("Surujmukhir Swapna", "সূৰুজমুখীৰ স্বপ্ন"), ("Matsyagandha", "মৎস্যগন্ধা"),
            ("Pita Putra", "পিতা-পুত্ৰ"), ("Mamore Dhora Tarowal", "মামৰে ধৰা তৰোৱাল")], 0,
           "Syed Abdul Malik's Assamese article lists Aghari Atmar Kahini, Surujmukhir Swapna, Adharshila and Prem "
           "Amritar Nadi among his novels. Matsyagandha and Pita Putra are Homen Borgohain's and Mamore Dhora Tarowal is "
           "Mamoni Raisom Goswami's, so Surujmukhir Swapna is Malik's.",
           "চৈয়দ আব্দুল মালিকৰ অসমীয়া প্ৰবন্ধত অঘৰী আত্মাৰ কাহিনী, সূৰুজমুখীৰ স্বপ্ন, আধাৰশিলা আৰু প্ৰেম অমৃতৰ নদী "
           "উপন্যাস হিচাপে আছে। মৎস্যগন্ধা আৰু পিতা-পুত্ৰ হোমেন বৰগোহাঞিৰ আৰু মামৰে ধৰা তৰোৱাল মামণি ৰয়ছম গোস্বামীৰ, "
           "সেয়ে সূৰুজমুখীৰ স্বপ্ন মালিকৰ।")

R[120] = q("Which collection did Bezbaroa publish in 1912?",
           "বেজবৰুৱাই 1912 চনত কোন সংকলন প্ৰকাশ কৰিছিল?",
           [("Sadhu-Kothar Kuki", "সাধু-কথাৰ কুকি"), ("Junuka", "জুনুকা"),
            ("Surabhi", "সুৰভি"), ("Jon-Biri", "জোন-বিৰি")], 0,
           "Bezbaroa's bibliography dates Sadhu-Kothar Kuki to 1912, with Junuka in 1910, Surabhi in 1909 and Jon-Biri in "
           "1913. The three other titles therefore belong to different years, so 1912 is the year of Sadhu-Kothar Kuki.",
           "বেজবৰুৱাৰ গ্ৰন্থপঞ্জীত সাধু-কথাৰ কুকি 1912 চনৰ, জুনুকা 1910, সুৰভি 1909 আৰু জোন-বিৰি 1913 চনৰ। সেয়ে বাকী "
           "তিনিটা শিৰোনাম অন্য বছৰৰ, আৰু 1912 সাধু-কথাৰ কুকিৰ বছৰ।")

R[157] = q("In which year was Bezbaroa's collection 'Surabhi' published?",
           "বেজবৰুৱাৰ 'সুৰভি' সংকলন কোন বছৰত প্ৰকাশ পাইছিল?",
           [("1909", "1909"), ("1910", "1910"), ("1912", "1912"), ("1913", "1913")], 0,
           "Bezbaroa's bibliography dates Surabhi to 1909, the short-story collection that opens his prose. Junuka is "
           "1910, Sadhu-Kothar Kuki 1912 and Jon-Biri 1913, so 1909 is the year of Surabhi.",
           "বেজবৰুৱাৰ গ্ৰন্থপঞ্জীত সুৰভি 1909 চনৰ, তেওঁৰ গদ্যৰ আৰম্ভণি কৰা চুটিগল্প-সংকলন। জুনুকা 1910, সাধু-কথাৰ কুকি "
           "1912 আৰু জোন-বিৰি 1913, সেয়ে 1909 সুৰভিৰ বছৰ।")

R[158] = q("Which of Bezbaroa's collections of 1910 is a children's book?",
           "বেজবৰুৱাৰ 1910 চনৰ কোন সংকলন শিশু-সাহিত্য?",
           [("Junuka", "জুনুকা"), ("Surabhi", "সুৰভি"),
            ("Jon-Biri", "জোন-বিৰি"), ("Kadam Koli", "কদম কলি")], 0,
           "Bezbaroa's bibliography lists Junuka of 1910 under children's literature, beside Burhi Aair Sadhu of 1911 "
           "and Kokadeuta Aru Nati-Lora of 1912. Surabhi and Jon-Biri are short-story collections and Kadam Koli is "
           "poetry, so the children's book of 1910 is Junuka.",
           "বেজবৰুৱাৰ গ্ৰন্থপঞ্জীত 1910 চনৰ জুনুকা শিশু-সাহিত্যৰ অধীনত আছে, 1911 চনৰ বুঢ়ী আইৰ সাধু আৰু 1912 চনৰ "
           "ককাদেউতা আৰু নাতি-ল'ৰাৰ লগত। সুৰভি আৰু জোন-বিৰি চুটিগল্প-সংকলন আৰু কদম কলি কবিতা, সেয়ে 1910 চনৰ "
           "শিশু-গ্ৰন্থ জুনুকা।")

R[160] = q("Which collection did Bezbaroa publish in 1913?",
           "বেজবৰুৱাই 1913 চনত কোন সংকলন প্ৰকাশ কৰিছিল?",
           [("Jon-Biri", "জোন-বিৰি"), ("Junuka", "জুনুকা"),
            ("Surabhi", "সুৰভি"), ("Sadhu-Kothar Kuki", "সাধু-কথাৰ কুকি")], 0,
           "Bezbaroa's bibliography places Jon-Biri in 1913 among his short-story collections. Junuka is 1910, Surabhi "
           "1909 and Sadhu-Kothar Kuki 1912, so 1913 is the year of Jon-Biri.",
           "বেজবৰুৱাৰ গ্ৰন্থপঞ্জীত জোন-বিৰি 1913 চনত চুটিগল্প-সংকলনৰ ভিতৰত আছে। জুনুকা 1910, সুৰভি 1909 আৰু সাধু-কথাৰ "
           "কুকি 1912, সেয়ে 1913 জোন-বিৰিৰ বছৰ।")

R[161] = q("Which play of 1931 did Bezbaroa publish with four scenes?",
           "১৯৩১ চনত বেজবৰুৱাই চাৰিটা দৰ্শন থকা কোন নাটক প্ৰকাশ কৰিছিল?",
           [("Ho Ya Ba Ra La", "হ য ব ৰ ল"), ("Belimar", "বেলিমাৰ"),
            ("Litikai", "লিতিকাই"), ("Nomal", "নোমল")], 0,
           "Bezbaroa's Assamese article describes the play Ho Ya Ba Ra La, published in 1931 in Bahi, as a situational "
           "play with four scenes. Belimar is his historical drama of 1915 and Litikai and Nomal are prahasans, so the "
           "1931 play is Ho Ya Ba Ra La.",
           "বেজবৰুৱাৰ অসমীয়া প্ৰবন্ধত 1931 চনত বাঁহীত প্ৰকাশিত হ য ব ৰ ল নাটক চাৰিটা দৰ্শন থকা পৰিস্থিতিভিত্তিক নাট "
           "বুলি আছে। বেলিমাৰ 1915 চনৰ বুৰঞ্জীমূলক নাট আৰু লিতিকাই ও নোমল প্ৰহসন, সেয়ে 1931 চনৰ নাটক হ য ব ৰ ল।")

R[201] = q("The Ahom buranjis are compared on Wikipedia with the chronicles of which empire?",
           "ৱিকিপিডিয়াত আহোম বুৰঞ্জীক কোন সাম্ৰাজ্যৰ ইতিহাস-গ্ৰন্থৰ সৈতে তুলনা কৰা হয়?",
           [("The Mughal Empire", "মোগল সাম্ৰাজ্য"), ("The Maratha Empire", "মাৰাঠা সাম্ৰাজ্য"),
            ("The British Empire", "ব্ৰিটিছ সাম্ৰাজ্য"), ("The Pala Empire", "পাল সাম্ৰাজ্য")], 0,
           "The Buranji article compares the Ahom chronicles with Mughal works such as the Baharistan, Padshahnama, "
           "Alamgirnamah and Fathiyyah, and notes that the buranjis add detail the Mughal records lack. The Maratha, "
           "British and Pala empires are not the comparison the page draws, so the empire is the Mughal.",
           "বুৰঞ্জীৰ প্ৰবন্ধই আহোম বুৰঞ্জীক বাহাৰিস্তান, পাদশাহনামা, আলমগীৰনামা আৰু ফতিয়্যাৰ দৰে মোগল গ্ৰন্থৰ সৈতে "
           "তুলনা কৰি কয় যে বুৰঞ্জীত মোগল অভিলেখত নথকা বিৱৰণো আছে। মাৰাঠা, ব্ৰিটিছ আৰু পাল সাম্ৰাজ্য প্ৰবন্ধই "
           "তুলনা কৰা নাই, সেয়ে সাম্ৰাজ্য মোগল।")

R[210] = q("Which collection of Bezbaroa's humorous writings was published in 1909?",
           "বেজবৰুৱাৰ হাস্যৰসাত্মক ৰচনাৰ কোন সংকলন 1909 চনত প্ৰকাশ পাইছিল?",
           [("Kripabar Barbaruar Ovhotoni", "কৃপাবৰ বৰবৰুৱাৰ ওভতনি"),
            ("Surabhi", "সুৰভি"), ("Junuka", "জুনুকা"), ("Kadam Koli", "কদম কলি")], 0,
           "Bezbaroa's bibliography dates Kripabar Barbaruar Ovhotoni, the second of the Kripabar books, to 1909, after "
           "Kakotar Topola of 1904. Surabhi is a short-story collection, Junuka a children's book and Kadam Koli poetry, "
           "so the humorous collection of 1909 is Ovhotoni.",
           "বেজবৰুৱাৰ গ্ৰন্থপঞ্জীত কৃপাবৰ বৰবৰুৱাৰ কাকতৰ টোপোলাৰ 1904 চনৰ পাছত কৃপাবৰ বৰবৰুৱাৰ ওভতনি 1909 চনৰ। সুৰভি "
           "চুটিগল্প-সংকলন, জুনুকা শিশু-গ্ৰন্থ আৰু কদম কলি কবিতা, সেয়ে 1909 চনৰ হাস্যৰসাত্মক সংকলন ওভতনি।")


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
