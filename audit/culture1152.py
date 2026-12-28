"""Batch 1152: the fact behind every art and culture row."""

EXPL = {
0: ("Eri silk is called ahimsa silk because the cocoon is not boiled with the pupa inside: the moth is allowed to leave and "
    "the fibre is spun from the open cocoon. Sea silk comes from a shellfish, golden silk names the colour of muga and wild "
    "silk is a general term, so none of them carries the non-violent sense.",
    "এৰি ৰেচমক অহিংসা ৰেচম বোলে কাৰণ পিউপা সোমাই থকা কোঁ‌চটো উতলাই নহয়: পৰুৱাটো ওলাই যাবলৈ দি খোলা কোঁ‌চৰ পৰা সুতা কাটি "
    "লোৱা হয়। সাগৰীয় ৰেচম শামুকজাতীয় প্ৰাণীৰ, সোণালী ৰেচম মুগাৰ ৰঙৰ নাম আৰু বনৰীয়া ৰেচম সাধাৰণ শব্দ, এটাও অহিংসাৰ "
    "অৰ্থ নিদিয়ে।"),
1: ("The gogona is a small bamboo instrument: a thin bamboo tongue is cut in a bamboo frame and the player's mouth and hand "
    "make it buzz. Coconut shell, clay and buffalo horn belong to other instruments, so bamboo is the material here.",
    "গগনা সৰু বাঁহৰ বাদ্যযন্ত্ৰ: বাঁহৰ ফ্ৰেমত বাঁহৰ পাতলী জিভা কাটি মুখ আৰু হাতেৰে অনুনাদ সৃষ্টি কৰা হয়। নাৰিকলৰ খোলা, "
    "মাটি আৰু ম'হৰ শিং আন বাদ্যযন্ত্ৰৰ, সেয়ে ইয়াত সামগ্ৰী বাঁহ।"),
2: ("The pepa is a wind instrument made from a buffalo horn with a bamboo reed fitted at the narrow end. A clay pot, wood "
    "and bamboo are used for other Bihu instruments, but the horn is what gives the pepa its body and its name.",
    "পেঁপা ম'হৰ শিঙৰ পৰা বনোৱা বতাহৰ বাদ্যযন্ত্ৰ, সৰু মূৰত বাঁহৰ ৰিড লগোৱা হয়। মাটিৰ পাত্ৰ, কাঠ আৰু বাঁহ আন বিহু "
    "বাদ্যযন্ত্ৰত ব্যৱহাৰ হয়, কিন্তু পেঁপাৰ গাৰু আৰু নাম শিঙেই দিয়ে।"),
3: ("The Deodhani dance is performed by the Deodhani, a woman who is believed to be possessed by the goddess Manasa, the "
    "serpent goddess, during the Manasa puja. Durga, Lakshmi and Saraswati have their own festivals and dances.",
    "দেওধনী নাচ মনসা পূজাত দেৱধনীয়ে পৰিৱেশন কৰে, যাক সৰ্পদেৱী মনসাই ভৰ কৰে বুলি বিশ্বাস কৰা হয়। দুৰ্গা, লক্ষ্মী আৰু "
    "সৰস্বতীৰ নিজস্ব উৎসৱ আৰু নৃত্য আছে।"),
4: ("Bagurumba is the traditional dance of the Bodo, the largest tribe of Assam, and it is danced by women in the Bwisagu "
    "season. The Karbi, Ahom and Mishing have their own dances, so none of them is the community of Bagurumba.",
    "বাগৰুম্বা অসমৰ বৃহত্তম জনগোষ্ঠী বড়োৰ পৰম্পৰাগত নৃত্য, বিছু উৎসৱত মহিলাই ইয়াক নাচে। কৰ্বি, আহোম আৰু মিচিংৰ নিজস্ব "
    "নৃত্য আছে, সেয়ে ইহঁতৰ এটাও বাগৰুম্বাৰ জনগোষ্ঠী নহয়।"),
5: ("Jhumur songs and dances belong to the tea garden labour communities, whose ancestors came from Jharkhand and Odisha and "
    "who dance in the tea estates of Assam. The Bodo, Rabha and Tiwa have their own separate traditions.",
    "ঝুমুৰ গীত আৰু নৃত্য চাহ বাগিচাৰ শ্ৰমিক জনগোষ্ঠীৰ, যিসকলৰ পূৰ্বপুৰুষ ঝাৰখণ্ড আৰু ওড়িশাৰ পৰা আহিছিল আৰু অসমৰ চাহ "
    "বাগিচাত নাচে। বড়ো, ৰাভা আৰু তিৱাৰ নিজস্ব সুকীয়া পৰম্পৰা আছে।"),
6: ("Me-Dam-Me-Phi is the ancestor worship of the Ahom, offered to the phi, the ancestral spirits, on 31 January. The "
    "Kachari, Deori and Sonowal Kachari keep their own festivals, so none of them is the community of this rite.",
    "মে-দাম-মে-ফি আহোমসকলৰ পূৰ্বপুৰুষ পূজা, 31 জানুৱাৰীত ফি অৰ্থাৎ পূৰ্বপুৰুষৰ আত্মালৈ আগবঢ়োৱা হয়। কছাৰী, দেউৰী আৰু "
    "শোনোৱাল কছাৰীৰ নিজস্ব উৎসৱ আছে, সেয়ে এটাও এই ৰীতিৰ জনগোষ্ঠী নহয়।"),
7: ("Ali-Ai-Ligang is the Mishing (Miri) festival of sowing, held in February-March, and its name means the sowing of seeds. "
    "The Bodo, Karbi and Garo keep their own spring festivals such as Bwisagu and Rongker.",
    "আলি-আই-লিগাং মিচিং (মিৰি)সকলৰ সিঁচনী উৎসৱ, ফেব্ৰুৱাৰী-মাৰ্চত অনুষ্ঠিত হয়, আৰু নামটোৰ অৰ্থ বীজ সিঁচা। বড়ো, কৰ্বি আৰু "
    "গাৰোৰ বিছু আৰু ৰংকেৰ দৰে নিজস্ব বসন্ত উৎসৱ আছে।"),
8: ("Bhangra is the harvest dance of Punjab, danced to the beat of the dhol in the Baisakhi season. Haryana, Gujarat and "
    "Rajasthan have their own folk dances such as Ghoomar and Garba, so none of them is the home of Bhangra.",
    "ভাংগ্ৰা পঞ্জাৱৰ শস্য চপোৱা নৃত্য, বৈশাখীৰ সময়ত ঢোলৰ তালত নচা হয়। হাৰিয়ানা, গুজৰাট আৰু ৰাজস্থানৰ ঘূমৰ আৰু গৰবা "
    "দৰে নিজস্ব লোকনৃত্য আছে, সেয়ে এটাও ভাংগ্ৰাৰ ঠাই নহয়।"),
9: ("Garba is danced in Gujarat during Navratri, in a circle around a lamp or an image of the goddess. Madhya Pradesh, "
    "Maharashtra and Rajasthan have their own Navratri dances, so Gujarat is the state named here.",
    "গৰবা গুজৰাটত নৱৰাত্ৰিত প্ৰদীপ বা দেৱীৰ মূৰ্তিৰ চাৰিওফালে বৃত্তত নচা হয়। মধ্যপ্ৰদেশ, মহাৰাষ্ট্ৰ আৰু ৰাজস্থানৰ নিজস্ব "
    "নৱৰাত্ৰি নৃত্য আছে, সেয়ে ইয়াত গুজৰাট ৰাজ্য।"),
10: ("Ghoomar is a Rajasthani dance in which women move in a widening circle, and it is performed at weddings and festivals. "
     "Gujarat, Punjab and Himachal Pradesh have other folk dances, so Rajasthan is the state.",
     "ঘূমৰ ৰাজস্থানৰ নৃত্য, য'ত মহিলাই বহল হৈ যোৱা বৃত্তত ঘূৰি নাচে, বিয়া আৰু উৎসৱত পৰিৱেশন কৰা হয়। গুজৰাট, পঞ্জাৱ আৰু "
     "হিমাচল প্ৰদেশৰ আন লোকনৃত্য আছে, সেয়ে ৰাজ্য ৰাজস্থান।"),
11: ("Lavani is the dance and song form of Maharashtra, performed to the beat of the dholki and known for its quick rhythm. "
     "Goa, Karnataka and Andhra Pradesh have their own forms such as Fugdi and Kuchipudi, so Maharashtra is the answer.",
     "লাৱণী মহাৰাষ্ট্ৰৰ নৃত্য আৰু গীত, ঢোলকীৰ তালত পৰিৱেশন কৰা হয় আৰু দ্ৰুত লয়ৰ বাবে জনাজাত। গোৱা, কৰ্ণাটক আৰু অন্ধ্ৰ "
     "প্ৰদেশৰ ফুগডী আৰু কুচিপুড়ি দৰে নিজস্ব ৰূপ আছে, সেয়ে মহাৰাষ্ট্ৰ।"),
12: ("Chhau is a masked dance of the eastern belt, danced in Odisha (Mayurbhanj), West Bengal (Purulia) and Jharkhand "
     "(Seraikella). Assam, Gujarat, Kerala and Tamil Nadu have other dance traditions, so that group of three states is right.",
     "ছৌ পূৰ্বাঞ্চলৰ মুখা নৃত্য, ওড়িশা (ময়ূৰভঞ্জ), পশ্চিম বংগ (পুৰুলিয়া) আৰু ঝাৰখণ্ড (সেৰাইকেলা)ত নচা হয়। অসম, গুজৰাট, "
     "কেৰালা আৰু তামিলনাডুৰ আন নৃত্য পৰম্পৰা আছে, সেয়ে তিনিখন ৰাজ্যৰ গোটটো শুদ্ধ।"),
13: ("Madhubani painting comes from the Mithila region of Bihar, where women paint walls and paper with fish, parrots and "
     "lotus in bright colours. Madhya Pradesh, Uttar Pradesh and West Bengal have other painting styles.",
     "মধুবনী চিত্ৰ বিহাৰৰ মিথিলা অঞ্চলৰ, য'ত মহিলাই বেৰ আৰু কাগজত মাছ, ভাটৌ আৰু পদুম উজ্জ্বল ৰঙেৰে আঁকে। মধ্যপ্ৰদেশ, উত্তৰ "
     "প্ৰদেশ আৰু পশ্চিম বংগৰ আন চিত্ৰশৈলী আছে।"),
14: ("Pattachitra is the cloth-based scroll painting of Odisha, made around Puri and used to tell the stories of Jagannath. "
     "Gujarat, Bihar and Rajasthan have other folk arts, so Odisha is the state.",
     "পটচিত্ৰ ওড়িশাৰ কাপোৰত অঁকা স্ক্ৰল চিত্ৰ, পুৰীৰ আশে-পাশে বনোৱা হয় আৰু জগন্নাথৰ কথা ক'বলৈ ব্যৱহাৰ হয়। গুজৰাট, বিহাৰ "
     "আৰু ৰাজস্থানৰ আন লোককলা আছে, সেয়ে ৰাজ্য ওড়িশা।"),
15: ("Warli painting is the wall art of the Warli tribe of Maharashtra, drawn in white rice paste on a mud base with "
     "triangles, circles and squares. Rajasthan, Gujarat and Kerala have other tribal arts.",
     "ৱাৰ্লি চিত্ৰ মহাৰাষ্ট্ৰৰ ৱাৰ্লি জনজাতিৰ বেৰশিল্প, বোকা পৃষ্ঠত বগা চাউলৰ লেপেৰে ত্ৰিভুজ, বৃত্ত আৰু বৰ্গ অঁকা হয়। "
     "ৰাজস্থান, গুজৰাট আৰু কেৰালাৰ আন জনজাতীয় কলা আছে।"),
16: ("Kalamkari is the pen-work painting and block printing of Andhra Pradesh, done at Srikalahasti and Machilipatnam with "
     "natural dyes. Kerala, Tamil Nadu and Karnataka have other textile arts, so Andhra Pradesh is the state.",
     "কলমকাৰী অন্ধ্ৰ প্ৰদেশৰ কলমেৰে অঁকা চিত্ৰ আৰু ব্লক প্ৰিণ্ট, শ্ৰীকালহস্তী আৰু মছলিপট্টনমত প্ৰাকৃতিক ৰঙেৰে কৰা হয়। "
     "কেৰালা, তামিলনাডু আৰু কৰ্ণাটকৰ আন বস্ত্ৰকলা আছে, সেয়ে অন্ধ্ৰ প্ৰদেশ।"),
17: ("Phulkari means flower work and is the embroidery of Punjab, done with darning stitch in silk thread on the back of the "
     "cloth. Kashmir, Gujarat and Rajasthan have their own embroidery styles such as Kashida and mirror work.",
     "ফুলকাৰীৰ অৰ্থ ফুলৰ কাম আৰু ই পঞ্জাৱৰ কাঢ়নী, কাপোৰৰ পিছফালে ৰেচমী সূতাৰে ডাৰ্নিং চিলাই কৰা হয়। কাশ্মীৰ, গুজৰাট আৰু "
     "ৰাজস্থানৰ কশিদা আৰু আৰ্ছি কাম দৰে নিজস্ব কাঢ়নী আছে।"),
18: ("Chikankari is the white thread embroidery of Lucknow, done on muslin in about thirty-six stitches. Agra, Varanasi and "
     "Kanpur are known for other crafts, so Lucknow is the city.",
     "চিকনকাৰী লক্ষ্ণৌৰ বগা সূতাৰ কাঢ়নী, মলমল কাপোৰত প্ৰায় ছত্ৰিশ ৰকমৰ চিলাইৰে কৰা হয়। আগ্ৰা, বাৰাণসী আৰু কাণপুৰ আন "
     "শিল্পৰ বাবে জনাজাত, সেয়ে নগৰ লক্ষ্ণৌ।"),
19: ("Tanjore painting is the Thanjavur style of Tamil Nadu, known for gold foil, gesso relief and rich colours on wooden "
     "panels. Karnataka, Andhra Pradesh and Kerala have other painting traditions.",
     "তাঞ্জোৰ চিত্ৰ তামিলনাডুৰ তাঞ্জাৱুৰ শৈলী, কাঠৰ পটত সোণৰ পাত, জিপ্ছ ৰিলিফ আৰু গাঢ় ৰঙৰ বাবে জনাজাত। কৰ্ণাটক, অন্ধ্ৰ "
     "প্ৰদেশ আৰু কেৰালাৰ আন চিত্ৰ পৰম্পৰা আছে।"),
20: ("Bhupen Hazarika is called the Bard of the Brahmaputra, and Sudhakantha means the nectar-voiced one, both titles given "
     "for his songs of the river and its people. Rudra Baruah, Jyoti Prasad Agarwala and Bishnu Prasad Rabha have other titles.",
     "ভূপেন হাজৰিকাক ব্ৰহ্মপুত্ৰৰ সুধাকণ্ঠ বোলা হয়, আৰু সুধাকণ্ঠৰ অৰ্থ অমৃতকণ্ঠ, নদী আৰু ইয়াৰ মানুহৰ গীতৰ বাবে এই উপাধি। "
     "ৰুদ্ৰ বৰুৱা, জ্যোতি প্ৰসাদ আগৰৱালা আৰু বিষ্ণু প্ৰসাদ ৰাভাৰ আন উপাধি আছে।"),
21: ("Jyoti Prasad Agarwala is called Rupkonwar, the prince of beauty, for his plays, poems and the first Assamese film. "
     "Lakshminath Bezbaroa is Sahityarathi, Atul Chandra Hazarika is a playwright and Hem Barua a poet and politician.",
     "জ্যোতি প্ৰসাদ আগৰৱালাক ৰূপকোঁৱৰ বোলা হয়, নাট, কবিতা আৰু প্ৰথম অসমীয়া চলচ্চিত্ৰৰ বাবে। লক্ষ্মীনাথ বেজবৰুৱা "
     "সাহিত্যৰথী, অতুল চন্দ্ৰ হাজৰিকা নাট্যকাৰ আৰু হেম বৰুৱা কবি তথা ৰাজনীতিবিদ।"),
22: ("Joymoti, released in 1935, was directed by Jyoti Prasad Agarwala and is counted as the first Assamese film. Phani Sarma "
     "acted in it, Bishnu Prasad Rabha and Bhupen Hazarika worked in later cinema, so Agarwala is the director.",
     "১৯৩৫ চনত মুক্তি পোৱা জয়মতী জ্যোতি প্ৰসাদ আগৰৱালাৰ পৰিচালনা, আৰু ইয়াক প্ৰথম অসমীয়া চলচ্চিত্ৰ বুলি গণ্য কৰা হয়। "
     "ফণী শৰ্মাই অভিনয় কৰিছিল, বিষ্ণু প্ৰসাদ ৰাভা আৰু ভূপেন হাজৰিকা পিছৰ ছবিত, সেয়ে পৰিচালক আগৰৱালা।"),
23: ("Bishnu Prasad Rabha is Kalaguru, the master of the arts, for his music, dance, painting and revolutionary writing. "
     "Jyoti Prasad Agarwala is Rupkonwar, Phani Sarma a playwright and Bhupen Hazarika the Sudhakantha.",
     "বিষ্ণু প্ৰসাদ ৰাভা কলাগুৰু, সংগীত, নৃত্য, চিত্ৰ আৰু বিপ্লৱী সাহিত্যৰ বাবে। জ্যোতি প্ৰসাদ আগৰৱালা ৰূপকোঁৱৰ, ফণী শৰ্মা "
     "নাট্যকাৰ আৰু ভূপেন হাজৰিকা সুধাকণ্ঠ।"),
24: ("Lakshminath Bezbaroa is Sahityarathi, the charioteer of literature, for his stories, plays and the magazine Bahi. "
     "Padmanath Gohain Baruah is a novelist, Banikanta Kakati a scholar and Surya Kumar Bhuyan a historian.",
     "লক্ষ্মীনাথ বেজবৰুৱা সাহিত্যৰথী, গল্প, নাট আৰু বাঁহী আলোচনীৰ বাবে। পদ্মনাথ গোহাঞি বৰুৱা ঔপন্যাসিক, বাণীকান্ত কাকতি "
     "পণ্ডিত আৰু সূৰ্যকুমাৰ ভূঞা ইতিহাসবিদ।"),
25: ("The Asom Sahitya Sabha was founded in 1917 at Sivasagar under Padmanath Gohain Baruah. 1905 is the year of the Partition "
     "of Bengal, 1936 the year of the Assam Sahitya Sabha's later sessions and 1889 the year of the Asamiya magazine.",
     "অসম সাহিত্য সভা ১৯১৭ চনত শিৱসাগৰত পদ্মনাথ গোহাঞি বৰুৱাৰ নেতৃত্বত স্থাপিত হয়। ১৯০৫ বংগ বিভাজনৰ বছৰ, ১৯৩৬ পিছৰ "
     "অধিৱেশনৰ আৰু ১৮৮৯ 'আসমীয়া' আলোচনীৰ বছৰ।"),
26: ("Padmanath Gohain Baruah was the first President of the Asom Sahitya Sabha in 1917, and he is also called the first "
     "Assamese novelist. Chandra Kumar Agarwala, Lakshminath Bezbaroa and Hemchandra Baruah were writers and lexicographers.",
     "পদ্মনাথ গোহাঞি বৰুৱা ১৯১৭ চনত অসম সাহিত্য সভাৰ প্ৰথম সভাপতি, আৰু তেওঁক প্ৰথম অসমীয়া ঔপন্যাসিকও বোলা হয়। চন্দ্ৰকুমাৰ "
     "আগৰৱালা, লক্ষ্মীনাথ বেজবৰুৱা আৰু হেমচন্দ্ৰ বৰুৱা লেখক আৰু অভিধানকাৰ।"),
27: ("The Namghosa is the collection of devotional songs and prayers composed by Madhavdeva, Sankardeva's chief disciple. "
     "Damodardev and Gopaldeva founded later satras and Sankardeva wrote the Kirtan Ghosha, so Madhavdeva is the author.",
     "নামঘোষা মাধৱদেৱ ৰচিত ভক্তিমূলক গীত আৰু প্ৰাৰ্থনাৰ সংকলন, তেওঁ শংকৰদেৱৰ প্ৰধান শিষ্য। দামোদৰদেৱ আৰু গোপালদেৱে পিছৰ "
     "সত্ৰ স্থাপন কৰিছিল আৰু শংকৰদেৱে কীৰ্তন ঘোষা লিখিছিল, সেয়ে ৰচয়িতা মাধৱদেৱ।"),
28: ("Srimanta Sankardeva founded Ekasarana Naam Dharma, the worship of one god Vishnu through the name, in the sixteenth "
     "century. Madhavdeva carried it forward, and Damodardev and Harideva led their own branches of the faith.",
     "শ্ৰীমন্ত শংকৰদেৱে ষোড়শ শতিকাত নামৰ জৰিয়তে এক ঈশ্বৰ বিষ্ণুৰ উপাসনা একশৰণ নাম ধৰ্ম প্ৰৱৰ্তন কৰে। মাধৱদেৱে ইয়াক "
     "আগবঢ়ায়, আৰু দামোদৰদেৱ তথা হৰিদেৱে নিজস্ব শাখা চলাইছিল।"),
29: ("The Charyapada is a collection of esoteric songs composed by the Buddhist Siddhacharyas such as Luipa and Kanha between "
     "the eighth and twelfth centuries. Ahom scholars, British officers and Vaishnavite saints wrote much later texts.",
     "চৰ্যাপদ অষ্টমৰ পৰা দ্বাদশ শতিকাৰ ভিতৰত লুইপা আৰু কাহ্নপাদ দৰে বৌদ্ধ সিদ্ধাচাৰ্যসকলে ৰচনা কৰা গূঢ় গীতৰ সংকলন। আহোম "
     "পণ্ডিত, ব্ৰিটিছ বিষয়া আৰু বৈষ্ণৱ সন্তসকলে বহু পিছত লিখিছিল।"),
30: ("Husori is the group of men who sing and dance from house to house during Bohag Bihu, asking for gifts in the courtyard. "
     "Ojapali is a narrative performance, Deodhani a dance of possession and Bhaona a play of the satras.",
     "হুচৰি বহাগ বিহুত ঘৰে ঘৰে গাই নচা পুৰুষৰ দল, চোতালত উপহাৰ বিচাৰি। ওজাপালি আখ্যান পৰিৱেশন, দেওধনী ভৰ-নৃত্য আৰু "
     "ভাওনা সত্ৰৰ নাট।"),
31: ("The Kirtan Ghosha is the Assamese rendering of the Bhagavata Purana's first and second books, compiled by Madhavdeva from "
     "Sankardeva's verses. Bhattadeva wrote prose, Raghunath Mahanta the Katha Ramayan and Bezbaroa modern fiction.",
     "কীৰ্তন ঘোষা ভাগৱত পুৰাণৰ প্ৰথম আৰু দ্বিতীয় স্কন্ধৰ অসমীয়া ৰূপ, শংকৰদেৱৰ পদ মাধৱদেৱে সংকলন কৰিছিল। ভট্টদেৱে গদ্য, "
     "ৰঘুনাথ মহন্তই কথা ৰামায়ণ আৰু বেজবৰুৱাই আধুনিক কল্পকাহিনী লিখিছিল।"),
32: ("The Natya Shastra, the ancient treatise on drama, dance and music, is attributed to Bharata Muni. Valmiki wrote the "
     "Ramayana, Panini the grammar of Sanskrit and Kalidasa the plays and poems such as Abhijnanashakuntalam.",
     "নাট্যশাস্ত্ৰ, নাট, নৃত্য আৰু সংগীতৰ প্ৰাচীন শাস্ত্ৰ, ভৰত মুনিৰ নামেৰে জনা যায়। বাল্মীকি ৰামায়ণ, পাণিনি সংস্কৃত "
     "ব্যাকৰণ আৰু কালিদাসে অভিজ্ঞানশকুন্তলম দৰে নাট আৰু কবিতা লিখিছিল।"),
33: ("Indian classical music has two systems, the Hindustani of the north and the Carnatic of the south. Ghazal and Qawwali "
     "are song forms, folk and tribal music are not classical systems and bhakti and sufi are devotional traditions.",
     "ভাৰতীয় শাস্ত্ৰীয় সংগীতৰ দুটা পদ্ধতি, উত্তৰৰ হিন্দুস্তানী আৰু দক্ষিণৰ কৰ্ণাটক। গজল আৰু কৱালী গীতৰ ৰূপ, লোক আৰু "
     "জনজাতীয় সংগীত শাস্ত্ৰীয় পদ্ধতি নহয় আৰু ভক্তি তথা চুফী ভক্তিধাৰা।"),
34: ("The tabla, a pair of hand drums, belongs to Hindustani music, where it plays the tala for khyal and instrumental pieces. "
     "Carnatic music uses the mridangam, western music the drum kit and folk music its own drums.",
     "তবলা, যোৰ হাতৰ ঢোল, হিন্দুস্তানী সংগীতৰ, য'ত খেয়াল আৰু বাদ্য সংগীতৰ তাল বজায়। কৰ্ণাটক সংগীতত মৃদঙ্গ, পাশ্চাত্য "
     "সংগীতত ড্ৰাম কিট আৰু লোকসংগীতত নিজস্ব ঢোল।"),
35: ("The mridangam is the main percussion instrument of Carnatic music, played in the south for kritis and varnams. "
     "Hindustani music uses the tabla, Rabindra Sangeet has its own ensemble and Sufi music uses the dholak and harmonium.",
     "মৃদঙ্গ কৰ্ণাটক সংগীতৰ প্ৰধান তালবাদ্য, দক্ষিণত কৃতি আৰু বৰ্ণমৰ লগত বজোৱা হয়। হিন্দুস্তানী সংগীতত তবলা, "
     "ৰবীন্দ্ৰ সংগীতত নিজস্ব দল আৰু চুফী সংগীতত ঢোলক আৰু হাৰমোনিয়াম।"),
36: ("A raga is the melodic framework of a composition: a set of notes with rules for ascending and descending, which gives "
     "the piece its mood. Tala is the rhythmic cycle, swar is a single note and laya is the tempo.",
     "ৰাগ হ'ল ৰচনাৰ সূৰ-গঠন: আৰোহ-অৱৰোহৰ নিয়ম থকা সূৰসমূহ, যি ৰচনাক ভাৱ দিয়ে। তাল হ'ল ছন্দৰ চক্ৰ, স্বৰ এটা সূৰ আৰু "
     "লয় হ'ল গতি।"),
37: ("A tala is the rhythmic cycle of beats that the percussionist keeps, such as the sixteen-beat teentaal. Alankar is a "
     "pattern of notes, raga is the melodic framework and meend is a glide between notes.",
     "তাল হ'ল তালবাদকে ৰখা মাত্ৰাৰ ছন্দ চক্ৰ, যেনে ষোল্ল মাত্ৰাৰ তীন্তাল। অলংকাৰ সূৰৰ আৰ্হি, ৰাগ সূৰ-গঠন আৰু মীণ্ড দুটা "
     "সূৰৰ মাজৰ গতি।"),
38: ("The veena, the ancient stringed instrument of the goddess, is held by Saraswati, who is shown playing it in her four "
     "hands. Durga rides a lion, Lakshmi sits on a lotus and Parvati is shown with Shiva.",
     "বীণা, দেৱীৰ প্ৰাচীন তাঁৰযুক্ত বাদ্য, সৰস্বতীৰ হাতত থাকে, চাৰি হাতৰ এহাতে বজাই থকা দেখা যায়। দুৰ্গা সিংহত, লক্ষ্মী "
     "পদুমত আৰু পাৰ্বতী শিৱৰ লগত।"),
39: ("Ustad Amjad Ali Khan is the sarod player of the Maihar gharana, known for his deep tone and for taking the sarod to the "
     "concert stage. The sitar, saxophone and violin are played by other artists.",
     "ওস্তাদ আমজাদ আলী খান মাইহাৰ ঘৰানাৰ চাৰোদবাদক, গভীৰ ধ্বনি আৰু চাৰোদক মঞ্চলৈ নিয়াৰ বাবে জনাজাত। চিতাৰ, চেক্সোফোন আৰু "
     "বেহেলা আন শিল্পীয়ে বজায়।"),
40: ("Pandit Shivkumar Sharma brought the santoor, the hundred-stringed hammered dulcimer of Kashmir, into Hindustani classical "
     "music. Tabla, veena and sitar are played by other musicians with other techniques.",
     "পণ্ডিত শিৱকুমাৰ শৰ্মাই কাশ্মীৰৰ শততাঁৰী চান্তুৰক হিন্দুস্তানী শাস্ত্ৰীয় সংগীতলৈ আনিছিল। তবলা, বীণা আৰু চিতাৰ আন "
     "শিল্পীয়ে আন কৌশলেৰে বজায়।"),
41: ("Pandit Hariprasad Chaurasia is the master of the bansuri, the bamboo flute, and made it a solo concert instrument. "
     "Sitar, sarod and shehnai are the instruments of other players.",
     "পণ্ডিত হৰিপ্ৰসাদ চৌৰাসিয়াই বাঁহী, অৰ্থাৎ বাঁহৰ বাঁহীৰ ওস্তাদ, আৰু ইয়াক একক মঞ্চবাদ্য কৰি তুলিছিল। চিতাৰ, চাৰোদ আৰু "
     "চেহনাই আন শিল্পীৰ বাদ্য।"),
42: ("Pandit Birju Maharaj was the legendary Kathak dancer of the Lucknow gharana, famous for his abhinaya and his mastery of "
     "laya. Kathakali, Odissi and Bharatanatyam are other classical dance forms with other exponents.",
     "পণ্ডিত বিৰju মহাৰাজ লক্ষ্ণৌ ঘৰানাৰ কিংবদন্তি কথক নৃত্যশিল্পী, অভিনয় আৰু লয়ৰ ওপৰত দক্ষতাৰ বাবে জনাজাত। কথাকলি, "
     "ওড়িছী আৰু ভৰতনাট্যম আন শাস্ত্ৰীয় নৃত্য, আন শিল্পীৰ।"),
43: ("Rukmini Devi Arundale revived Bharatanatyam in the twentieth century and founded Kalakshetra at Chennai in 1936. M.S. "
     "Subbulakshmi was a singer, Yamini Krishnamurthy a dancer of later years and Balasaraswati a Bharatanatyam exponent.",
     "ৰুক্মিণী দেৱী অৰুণ্ডলে বিংশ শতিকাত ভৰতনাট্যম পুনৰুজ্জীৱিত কৰি ১৯৩৬ চনত চেন্নাইত কলাক্ষেত্ৰ স্থাপন কৰে। এম.এছ. "
     "সুব্বুলক্ষ্মী গায়িকা, য়ামিনী কৃষ্ণমূৰ্তি পিছৰ নৃত্যশিল্পী আৰু বলসৰস্বতী ভৰতনাট্যমৰ শিল্পী।"),
44: ("M.S. Subbulakshmi was the Carnatic vocalist who in 1998 became the first musician to receive the Bharat Ratna. Kathak, "
     "shehnai and painting belong to other artists such as Birju Maharaj and Bismillah Khan.",
     "এম.এছ. সুব্বুলক্ষ্মী কৰ্ণাটক সংগীতৰ গায়িকা, ১৯৯৮ চনত ভাৰত ৰত্ন পোৱা প্ৰথম সংগীতশিল্পী। কথক, চেহনাই আৰু চিত্ৰকলা "
     "বিৰju মহাৰাজ আৰু বিসমিল্লাহ খান দৰে আন শিল্পীৰ।"),
45: ("Magh Bihu is also called Bhogali Bihu, from bhoga meaning a feast, because it follows the harvest and the granary is "
     "full. Kongali is Kati Bihu, Rongali is Bohag Bihu and Xandhya is the evening of the same day.",
     "মাঘ বিহুক ভোগালী বিহুও বোলে, ভোগ অৰ্থাৎ ভোজনৰ পৰা, কাৰণ শস্য চপোৱাৰ পিছত ভঁৰাল ভৰি থাকে। কঙালী কাতি বিহু, ৰঙালী "
     "বহাগ বিহু আৰু সন্ধ্যা সেই দিনৰ সন্ধিয়া।"),
46: ("The bonfire burnt in the fields on the morning of Bhogali Bihu is the meji, built on a bamboo platform with wood and "
     "grass. Uruka is the feast of the night before, the bhelaghar is the thatched hut burnt with it and saki are the lamps of Kati Bihu.",
     "ভোগালী বিহুৰ ৰাতিপুৱা পথাৰত জ্বলোৱা জুই মেজি, বাঁহৰ মঞ্চত কাঠ আৰু ঘাঁহেৰে সজা হয়। উৰুকা আগৰ ৰাতিৰ ভোজ, ভেলাঘৰ "
     "তাৰ লগত জ্বলোৱা জুপুৰী আৰু চাকি কাতি বিহুৰ প্ৰদীপ।"),
47: ("During Kati Bihu, lamps called saki are lit at the foot of the tulsi plant and in the paddy fields, with a prayer for "
     "the growing crop. Neem, mango and banana are not the plant of this rite.",
     "কাতি বিহুত তুলসী গছৰ গুৰিত আৰু ধাননি পথাৰত চাকি জ্বলোৱা হয়, ৰুৱা শস্যৰ বাবে প্ৰাৰ্থনা কৰি। নিম, আম আৰু কল এই "
     "ৰীতিৰ গছ নহয়।"),
48: ("Kaziranga was declared a UNESCO World Heritage Site in 1985, eleven years after it became a national park in 1974. "
     "1990 and 2000 are years of other listings and 1974 is the year of the park, not of the world heritage status.",
     "কাজিৰঙাক ১৯৮৫ চনত ইউনেস্কো বিশ্ব ঐতিহ্য ক্ষেত্ৰ ঘোষণা কৰা হয়, ১৯৭৪ চনত ৰাষ্ট্ৰীয় উদ্যান হোৱাৰ এঘাৰ বছৰ পিছত। ১৯৯০ "
     "আৰু ২০০০ আন তালিকাৰ বছৰ আৰু ১৯৭৪ উদ্যানৰ বছৰ, বিশ্ব ঐতিহ্যৰ নহয়।"),
49: ("Kaziranga lies on the southern bank of the Brahmaputra, its flood plain making the tall grass that the rhino needs. "
     "The Barak is the other river of Assam, the Manas is in the west and the Subansiri is a tributary.",
     "কাজিৰঙা ব্ৰহ্মপুত্ৰৰ দক্ষিণ পাৰত, ইয়াৰ বানপীড়িত সমতুল ভূমিত গঁড়ৰ বাবে প্ৰয়োজনীয় ওখ ঘাঁহ হয়। বৰাক অসমৰ আন নদী, "
     "মানস পশ্চিমত আৰু সুবনশিৰি এখন উপনদী।"),
50: ("Manas National Park lies on the Manas river, which forms the border with Bhutan and gives the park its name. The "
     "Jiadhal, Dikhow and Dhansiri are other rivers of Assam, far from this park.",
     "মানস ৰাষ্ট্ৰীয় উদ্যান মানস নদীৰ পাৰত, যি ভূটানৰ সীমা গঠন কৰে আৰু উদ্যানক নাম দিয়ে। জিয়াধল, দিখৌ আৰু ধনশিৰি অসমৰ "
     "আন নদী, এই উদ্যানৰ পৰা আঁতৰত।"),
51: ("Nameri National Park lies in Sonitpur district, on the northern bank of the Brahmaputra near the Arunachal border. "
     "Lakhimpur, Morigaon and Nagaon hold other protected areas such as Pobitora and Orang.",
     "নামেৰি ৰাষ্ট্ৰীয় উদ্যান শোণিতপুৰ জিলাত, অৰুণাচল সীমাৰ ওচৰত ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰত। লখিমপুৰ, মৰিগাঁও আৰু নগাঁওত "
     "পবিতৰা আৰু ওৰাং দৰে আন সংৰক্ষিত অঞ্চল আছে।"),
52: ("Pobitora Wildlife Sanctuary is in Morigaon district, east of Guwahati, and is known for the densest population of the "
     "one-horned rhino. Dima Hasao, Golaghat and Karbi Anglong have other parks and hills.",
     "পবিতৰা অভয়াৰণ্য মৰিগাঁও জিলাত, গুৱাহাটীৰ পূবে, আৰু এশিঙীয়া গঁড়ৰ সৰ্বাধিক ঘনত্বৰ বাবে জনাজাত। দিমা হাছাও, গোলাঘাট "
     "আৰু কাৰ্বি আংলঙত আন উদ্যান আৰু পাহাৰ আছে।"),
53: ("Bhogali Bihu falls in the Assamese month of Magh, which is mid-January, at the end of the harvest. October is Kati "
     "Bihu, April is Bohag Bihu and March is the sowing season.",
     "ভোগালী বিহু অসমীয়া মাঘ মাহত পৰে, অৰ্থাৎ জানুৱাৰীৰ মাজভাগত, শস্য চপোৱাৰ শেষত। অক্টোবৰ কাতি বিহু, এপ্ৰিল বহাগ বিহু "
     "আৰু মাৰ্চ সিঁচনীৰ সময়।"),
54: ("Uruka is the community feast on the eve of Bhogali Bihu, when people gather in the fields, cook and eat together before "
     "the meji is burnt. Husori is a Bohag Bihu dance, naam prasanga a prayer meeting and meji the bonfire itself.",
     "উৰুকা ভোগালী বিহুৰ আগৰ ৰাতিৰ ৰাইজৰ ভোজ, মানুহে পথাৰত গোট খাই ৰান্ধি একেলগে খায়, মেজি জ্বলোৱাৰ আগতে। হুচৰি বহাগ "
     "বিহুৰ নৃত্য, নাম প্ৰসংগ প্ৰাৰ্থনা সভা আৰু মেজি নিজেই জুই।"),
55: ("Majuli, the river island, is famous for its Raas Mahotsav, when the satras stage the life of Krishna over several days. "
     "Nalbari, Dhubri and Sivasagar hold other festivals but not this one.",
     "মাজুলী, নদীৰ দ্বীপ, ৰাস মহোৎসৱৰ বাবে বিখ্যাত, য'ত সত্ৰসমূহে কেইবাদিনো কৃষ্ণৰ জীৱন মঞ্চস্থ কৰে। নলবাৰী, ধুবুৰী আৰু "
     "শিৱসাগৰত আন উৎসৱ হয়, এইটো নহয়।"),
56: ("Kamakhya is a Shakti Peetha, one of the shrines where the body of Sati is said to have fallen, and the Ambubachi Mela "
     "is held there. A jyotirlinga is a Shiva shrine, a stupa is Buddhist and the Char Dham are four other pilgrimage sites.",
     "কামাখ্যা শক্তি পীঠ, য'ত সতীৰ দেহৰ অংশ পৰিছিল বুলি কোৱা হয়, তাত অম্বুবাচী মেলা হয়। জ্যোতিৰ্লিংগ শিৱৰ পীঠ, স্তূপ "
     "বৌদ্ধ আৰু চাৰ ধাম আন চাৰি তীৰ্থ।"),
57: ("Diwali is the festival of lights, when rows of lamps are lit to mark the return of Rama to Ayodhya. Flowers belong to "
     "Onam, fruits to the harvest festivals and colours to Holi, so none of them names Diwali.",
     "দীৱালী পোহৰৰ উৎসৱ, ৰাম অযোধ্যালৈ ঘূৰি অহাৰ স্মৃতিত শাৰী শাৰী চাকি জ্বলোৱা হয়। ফুল ওনমৰ, ফল শস্য উৎসৱৰ আৰু ৰঙ "
     "হোলীৰ, সেয়ে এটাও দীৱালীৰ নাম নহয়।"),
58: ("Holi is the festival of colours, when people throw coloured powder and water at each other in spring. Lights belong to "
     "Diwali, snakes to Nag Panchami and the harvest is a separate theme.",
     "হোলী ৰঙৰ উৎসৱ, বসন্তত মানুহে এজনে আনজনৰ ওপৰত ৰঙ আৰু পানী ছটিয়ায়। পোহৰ দীৱালীৰ, সাপ নাগ পঞ্চমীৰ আৰু শস্য চপোৱা "
     "সুকীয়া বিষয়।"),
59: ("The snake boat race, Vallam Kali, is held in Kerala during Onam, when long chundan boats race on the backwaters. "
     "Thrissur Pooram, Pongal and Vishu are other festivals of the region.",
     "সৰ্পদীঘা নাও দৌৰ, বল্লম কলি, কেৰালাত ওনমৰ সময়ত হয়, য'ত দীঘল চুণ্ডন নাওৱে বেকৱাটাৰত দৌৰে। ত্ৰিশূৰ পূৰম, পোংগল আৰু "
     "বিষু এই অঞ্চলৰ আন উৎসৱ।"),
60: ("Pongal is the harvest festival of Tamil Nadu, celebrated in January when the new rice is cooked in a clay pot. Kerala, "
     "Andhra Pradesh and Karnataka have Onam, Sankranti and Ugadi instead.",
     "পোংগল তামিলনাডুৰ শস্য চপোৱা উৎসৱ, জানুৱাৰীত পালন কৰা হয়, নতুন চাউল মাটিৰ পাত্ৰত ৰন্ধা হয়। কেৰালা, অন্ধ্ৰ প্ৰদেশ আৰু "
     "কৰ্ণাটকত ইয়াৰ সলনি ওনম, সংক্ৰান্তি আৰু উগাদি।"),
61: ("Baisakhi is the harvest and new year festival of Punjab, celebrated on 13 or 14 April, and it is also the day the Khalsa "
     "was founded. Rajasthan, Haryana and Uttarakhand keep other spring festivals.",
     "বৈশাখী পঞ্জাৱৰ শস্য চপোৱা আৰু নৱবৰ্ষ উৎসৱ, ১৩ বা ১৪ এপ্ৰিলত পালন কৰা হয়, আৰু এই দিনাই খালছা প্ৰতিষ্ঠা হৈছিল। "
     "ৰাজস্থান, হাৰিয়ানা আৰু উত্তৰাখণ্ডত আন বসন্ত উৎসৱ।"),
62: ("Uttarayan, the kite festival on Makar Sankranti, is famous in Gujarat, where the sky over Ahmedabad fills with kites. "
     "Maharashtra, Rajasthan and Punjab have other Sankranti customs.",
     "উত্তৰায়ণ, মকৰ সংক্ৰান্তিৰ ঘুৰি উৎসৱ, গুজৰাটত বিখ্যাত, আহমেদাবাদৰ আকাশ ঘুৰিৰে ভৰি যায়। মহাৰাষ্ট্ৰ, ৰাজস্থান আৰু "
     "পঞ্জাৱত সংক্ৰান্তিৰ আন ৰীতি।"),
63: ("Bal Gangadhar Tilak started the public celebration of Ganesh Chaturthi at Pune in the 1890s, to bring people together "
     "against colonial rule. Gokhale, Lajpat Rai and Gandhi led other movements.",
     "বাল গংগাধৰ তিলকে ১৮৯০ৰ দশকত পুনেত গণেশ চতুৰ্থীৰ ৰাজহুৱা উদযাপন আৰম্ভ কৰিছিল, ঔপনিৱেশিক শাসনৰ বিৰুদ্ধে মানুহ "
     "একত্ৰিত কৰিবলৈ। গোখলে, লাজপত ৰায় আৰু গান্ধীয়ে আন আন্দোলন চলাইছিল।"),
64: ("Durga Puja is celebrated with the greatest enthusiasm in West Bengal, where the pandals of Kolkata draw crowds for five "
     "days. Assam, Bihar and Odisha keep the festival too but on a smaller scale.",
     "দুৰ্গা পূজা পশ্চিম বংগত সৰ্বাধিক উৎসাহেৰে পালন কৰা হয়, কলকাতাৰ পেণ্ডেলে পাঁচ দিন ভিৰ টানে। অসম, বিহাৰ আৰু ওড়িশাতো "
     "এই উৎসৱ হয়, কিন্তু সৰু পৰিসৰত।"),
65: ("The Rath Yatra is held at Puri in Odisha, where the images of Jagannath, Balabhadra and Subhadra are pulled on huge "
     "chariots. Kerala, Tamil Nadu and West Bengal have other temple festivals.",
     "ৰথযাত্ৰা ওড়িশাৰ পুৰীত হয়, য'ত জগন্নাথ, বলভদ্ৰ আৰু সুভদ্ৰাৰ মূৰ্তি বিশাল ৰথত টনা হয়। কেৰালা, তামিলনাডু আৰু পশ্চিম "
     "বংগত আন মন্দিৰ উৎসৱ।"),
66: ("Sundarbans National Park, the mangrove forest of the Royal Bengal tiger, lies in West Bengal at the mouth of the "
     "Ganges. Andhra Pradesh, Tamil Nadu and Odisha have other coastal parks.",
     "সুন্দৰবন ৰাষ্ট্ৰীয় উদ্যান, ৰয়েল বেংগল বাঘৰ মেনগ্ৰোভ অৰণ্য, পশ্চিম বংগত গংগাৰ মোহনাত। অন্ধ্ৰ প্ৰদেশ, তামিলনাডু আৰু "
     "ওড়িশাত আন উপকূলীয় উদ্যান।"),
67: ("The bird sanctuary at Bharatpur in Rajasthan is the Keoladeo Ghana National Park, once the hunting ground of the "
     "maharajas and now a Ramsar site. Kumarakom, Ranganathittu and Vedanthangal are sanctuaries in the south.",
     "ৰাজস্থানৰ ভৰতপুৰৰ চৰাই অভয়াৰণ্য কেওলাদেৱ ঘানা ৰাষ্ট্ৰীয় উদ্যান, আগতে মহাৰাজাৰ চিকাৰ ভূমি আৰু এতিয়া ৰামছাৰ ক্ষেত্ৰ। "
     "কুমাৰকম, ৰংগনথিট্টু আৰু বেদন্থংগল দক্ষিণৰ অভয়াৰণ্য।"),
68: ("The Dasara procession of Mysore belongs to Karnataka, where the palace is lit and the idol of Chamundeshwari is carried "
     "in a golden howdah. Telangana, Andhra Pradesh and Tamil Nadu have other Dasara customs.",
     "মহীশূৰৰ দশেৰা শোভাযাত্ৰা কৰ্ণাটকৰ, য'ত ৰাজপ্ৰাসাদ আলোকিত হয় আৰু চামুণ্ডেশ্বৰীৰ মূৰ্তি সোণৰ হাউদাত লৈ যোৱা হয়। "
     "তেলেংগানা, অন্ধ্ৰ প্ৰদেশ আৰু তামিলনাডুত দশেৰাৰ আন ৰীতি।"),
69: ("The Hornbill Festival is held every December at Kisama near Kohima in Nagaland, where all the Naga tribes gather to "
     "show their dance and crafts. Mizoram, Manipur and Meghalaya have other festivals.",
     "হৰ্ণবিল উৎসৱ প্ৰতি ডিচেম্বৰত নাগালেণ্ডৰ কোহিমাৰ ওচৰৰ কিসামাত হয়, য'ত সকলো নাগা জনজাতি গোট খাই নৃত্য আৰু শিল্প "
     "দেখুৱায়। মিজোৰাম, মণিপুৰ আৰু মেঘালয়ত আন উৎসৱ।"),
70: ("Rongali Bihu is celebrated in April, in the Assamese month of Bohag, at the start of the agricultural year. January is "
     "Bhogali, October is Kati and July is the rainy season without a Bihu.",
     "ৰঙালী বিহু এপ্ৰিলত, অসমীয়া বহাগ মাহত, কৃষি বছৰৰ আৰম্ভণিত পালন কৰা হয়। জানুৱাৰী ভোগালী, অক্টোবৰ কাতি আৰু জুলাই "
     "বিহু নথকা বৰষুণৰ সময়।"),
71: ("Rongali Bihu is also called Bohag Bihu, from the month of Bohag, and it is the spring festival of song and dance. Kati "
     "is Kongali and Magh is Bhogali, so the other names belong to the other two Bihus.",
     "ৰঙালী বিহুক বহাগ বিহুও বোলে, বহাগ মাহৰ পৰা, আৰু ই গীত-নৃত্যৰ বসন্ত উৎসৱ। কাতি কঙালী আৰু মাঘ ভোগালী, সেয়ে আন "
     "নামবোৰ বাকী দুটা বিহুৰ।"),
72: ("Sattriya was introduced by Srimanta Sankardeva in the sixteenth century as part of the satra worship, and Madhavdeva "
     "and later saints developed it. Damodardev and Bhattadev led other branches of the faith.",
     "সত্ৰীয়া ষোড়শ শতিকাত শ্ৰীমন্ত শংকৰদেৱে সত্ৰৰ উপাসনাৰ অংগ হিচাপে প্ৰৱৰ্তন কৰে, মাধৱদেৱ আৰু পিছৰ সন্তসকলে ইয়াক "
     "বিকশিত কৰে। দামোদৰদেৱ আৰু ভট্টদেৱে ধৰ্মৰ আন শাখা চলাইছিল।"),
73: ("The Sangeet Natak Akademi recognised Sattriya as a classical dance form in 2000, making it the eighth classical dance of "
     "India. 1995, 1985 and 2010 are years of other decisions and awards.",
     "সংগীত নাটক অকাডেমীয়ে ২০০০ চনত সত্ৰীয়াক শাস্ত্ৰীয় নৃত্যৰ মৰ্যাদা দিয়ে, ভাৰতৰ অষ্টম শাস্ত্ৰীয় নৃত্য হিচাপে। ১৯৯৫, "
     "১৯৮৫ আৰু ২০১০ আন সিদ্ধান্ত আৰু বঁটাৰ বছৰ।"),
74: ("The japi is the wide conical headgear of Assam, woven from bamboo and palm leaf and worn by farmers and dancers. It is "
     "not a vessel, a weapon or an instrument.",
     "জাপি অসমৰ বহল শঙ্কু আকৃতিৰ মূৰৰ পোচাক, বাঁহ আৰু তালপাতেৰে বোৱা হয়, কৃষক আৰু নৃত্যশিল্পীয়ে পিন্ধে। ই পাত্ৰ, অস্ত্ৰ "
     "বা বাদ্যযন্ত্ৰ নহয়।"),
75: ("The dhol is a percussion instrument, a barrel drum beaten with a stick on one side and the hand on the other during "
     "Bihu. It is not a keyboard, a string or a wind instrument.",
     "ঢোল তালবাদ্য, বিহুত এফালে লাখুটেৰে আৰু আনফালে হাতেৰে বজোৱা পিপাৰ আকৃতিৰ ঢোল। ই কীবৰ্ড, তাঁৰ বা বতাহৰ বাদ্য নহয়।"),
76: ("The pepa is made from the horn of the buffalo, with a bamboo reed and a gourd or coconut shell opening. Cow, deer and "
     "goat horns are not used for this instrument.",
     "পেঁপা ম'হৰ শিঙৰ পৰা বনোৱা হয়, বাঁহৰ ৰিড আৰু লাউ বা নাৰিকলৰ খোলাৰ মুখেৰে। গৰু, হৰিণ আৰু ছাগলীৰ শিং এই বাদ্যত "
     "ব্যৱহাৰ নহয়।"),
77: ("Muga silk is famous for its natural golden colour, which deepens with every wash, and it is produced only in Assam. "
     "Green, white and red are the colours of other silks and dyes.",
     "মুগা ৰেচম নিজৰ সোণালী ৰঙৰ বাবে বিখ্যাত, প্ৰতিবাৰ ধোৱাত ৰং গাঢ় হয়, আৰু ই কেৱল অসমত উৎপাদিত হয়। সেউজ, বগা আৰু ৰঙা "
     "আন ৰেচম আৰু ৰঙৰ।"),
78: ("The gamosa is a white cotton cloth with a red border, used as a towel and offered as a mark of respect to guests and "
     "elders. It is not a bedsheet, a curtain or a carpet.",
     "গামোচা ৰঙা পাৰ থকা বগা Cotton কাপোৰ, চোলা হিচাপে ব্যৱহাৰ কৰা হয় আৰু অতিথি তথা জ্যেষ্ঠক সন্মানৰ চিন হিচাপে দিয়া হয়। "
     "ই বিছনাৰ চাদৰ, পৰ্দা বা গালিচা নহয়।"),
79: ("Bagurumba is the traditional dance of the Bodo tribe, danced by women in the Bwisagu season with slow, graceful steps. "
     "The Rabha, Karbi and Mishing have their own dances.",
     "বাগৰুম্বা বড়ো জনজাতিৰ পৰম্পৰাগত নৃত্য, বিছু উৎসৱত মহিলাই লেহেমীয়া সুন্দৰ খোজেৰে নাচে। ৰাভা, কৰ্বি আৰু মিচিংৰ "
     "নিজস্ব নৃত্য আছে।"),
}
