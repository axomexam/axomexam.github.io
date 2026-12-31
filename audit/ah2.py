"""Rows 50-99 of the Ahom bank. Rows 60-99 repeat thirteen facts in three phrasings each, so every
answer gives the fact from a different side: the officer's rank, the founding act, the date, the place."""

R = {
50: ("The Ahom title Saikia indicated command over a hundred paiks, the next step in the decimal chain that "
     "began at twenty and rose to a thousand. A Bora held twenty, a Hazarika a thousand and a Phukan a whole "
     "division, so a hundred is the Saikia's unit. "
     "Check: 'A Saikia commanded a hundred paiks.'",
     "শইকীয়া উপাধিয়ে এশ পাইকৰ অধিনায়কত্ব বুজাইছিল, সেই দশমিক শৃংখলাৰ পৰৱৰ্তী খাপ যি কুৰিৰ পৰা আৰম্ভ হৈ "
     "এহাজাৰলৈ উঠিছিল। বৰাই কুৰি, হাজৰিকাই এহাজাৰ আৰু ফুকনে গোটেই এটা বিভাগ চলাইছিল, গতিকে এশজনা শইকীয়াৰ একক।"),
51: ("The Ahom title Bora indicated command over twenty paiks, the smallest unit in the chain that ran from Bora to "
     "Saikia to Hazarika. A hundred belonged to Saikia and a thousand to Hazarika, so twenty is the Bora's own "
     "number. Check: 'A Bora commanded twenty paiks.'",
     "বৰা উপাধিয়ে কুৰিজন পাইকৰ অধিনায়কত্ব বুজাইছিল, বৰাৰ পৰা শইকীয়া আৰু তাৰ পৰা হাজৰিকালৈ যোৱা শৃংখলাৰ "
     "আটাইতকৈ সৰু একক। এশজনা শইকীয়াৰ আৰু এহাজাৰ হাজৰিকাৰ, গতিকে কুৰিজনা বৰাৰ নিজৰ সংখ্যা।"),
52: ("The chain from Bora to Saikia to Hazarika shows a graded military and labour organisation, because each rank "
     "commanded ten times the men of the one below and the whole body of paiks could be mustered by stepping up "
     "the ladder. A system of hereditary nobility, a tax department or a priestly order would not follow that "
     "arithmetic. Check: 'The ranks formed a graded organisation.'",
     "বৰাৰ পৰা শইকীয়া আৰু হাজৰিকালৈ যোৱা শৃংখলাই ক্ৰমবৰ্ধমান সামৰিক আৰু শ্ৰম সংগঠন দেখুৱায়, কাৰণ প্ৰতিটো "
     "খাপে তলৰ খাপতকৈ দহগুণ মানুহৰ অধিনায়কত্ব কৰিছিল আৰু সেই মইখেলাৰে গোটেই পাইক বাহিনী গোট খুৱাব পাৰি।"),
53: ("The British completed their annexation of the Ahom kingdom in 1838, when Purandar Singha was removed and the "
     "province was brought under direct Company rule after the earlier treaty of 1826 had left a nominal king. 1826 "
     "was the Treaty of Yandabo, 1824 the war's start and 1857 the year of the revolt, so none of them is the "
     "completion. Check: 'Annexation was completed in 1838.'",
     "ইংৰাজে আহোম ৰাজ্যৰ সংযুক্তি 1838 চনত সম্পূৰ্ণ কৰিছিল, য\'ত পুৰন্দৰ সিংহক আঁতৰাই প্ৰদেশখন কোম্পানীৰ "
     "প্ৰত্যক্ষ শাসনলৈ অনা হৈছিল, 1826 চনৰ সন্ধিয়ে নামত ৰজা ৰাখিছিল।"),
54: ("The Ahom king who occupied Dimapur, the Dimasa capital, in 1536 was Suhungmung, whose campaigns broke both the "
     "Chutiya and the Kachari powers and pushed the frontier far beyond the valley's old limits. Rudra Singha ruled "
     "two centuries later, Sukapha was the founder and Gadadhar Singha fought the Mughals, so none of them took "
     "Dimapur. Check: 'Suhungmung took Dimapur in 1536.'",
     "1536 চনত দিমাছা ৰাজধানী ডিমাপুৰ দখল কৰা আহোম ৰজা সুহুংমুং, যাৰ অভিযানে চুতীয়া আৰু কছাৰী দুয়ো শক্তিক "
     "ভাঙি উপত্যকাৰ পুৰণি সীমাৰ বহু বাহিৰলৈ সীমান্ত আগবঢ়াইছিল।"),
55: ("The Rang Ghar at Sivasagar was first constructed during the reign of Rudra Singha, the king who moved his "
     "capital to Rangpur and built the tank, the temples and the pavilions that make the town. Suhungmung ruled at "
     "Garhgaon two centuries earlier and Sukapha at Charaideo, so the pavilion belongs to Rudra Singha's reign. "
     "Check: 'Rudra Singha raised the Rang Ghar.'",
     "শিৱসাগৰৰ ৰংঘৰ প্ৰথমে ৰুদ্ৰ সিংহৰ ৰাজত্বকালত সজা হৈছিল, সেই ৰজা যি ৰাজধানী ৰংপুৰলৈ লৈ গৈ পুখুৰী, মন্দিৰ "
     "আৰু ৰাজকীয় ঘৰবোৰ সাজিছিল যি নগৰখনৰ পৰিচয়।"),
56: ("Sivasagar, the town of Ahom monuments, was formerly known as Rangpur, the capital that Rudra Singha built and "
     "that later gave its name to the district. Charaideo was the first capital and Jorhat the last, so neither is "
     "the town's old name. Check: 'Sivasagar was formerly Rangpur.'",
     "আহোম স্মৃতিৰ নগৰ শিৱসাগৰৰ পূৰ্বনাম আছিল ৰংপুৰ, ৰুদ্ৰ সিংহই সজা ৰাজধানী যি পিছত জিলাখনৰ নাম হৈ পৰিছিল। "
     "চৰাইদেউ প্ৰথম আৰু যোৰহাট শেষ ৰাজধানী আছিল।"),
57: ("The Ahom king who shifted his capital from Garhgaon to Rangpur in 1707 was Rudra Singha, who began the "
     "eighteenth-century building programme at the new seat. Suhungmung had moved the capital to Garhgaon, Gaurinath "
     "later moved it to Jorhat, so the move to Rangpur is Rudra Singha's. "
     "Check: 'Rudra Singha moved to Rangpur in 1707.'",
     "1707 চনত ৰাজধানী গড়গাঁৱৰ পৰা ৰংপুৰলৈ স্থানান্তৰ কৰা আহোম ৰজা ৰুদ্ৰ সিংহ, যি নতুন আসনত অষ্টাদশ "
     "শতিকাৰ নিৰ্মাণ কাৰ্যসূচী আৰম্ভ কৰিছিল।"),
58: ("Construction of the Talatal Ghar at Rangpur was begun under Rudra Singha, who started it as a palace and "
     "fortified residence, and his successors added the underground floors that give the building its name. "
     "Suhungmung and Sukapha ruled at other capitals centuries before, so the work begins in Rudra Singha's reign. "
     "Check: 'Rudra Singha began the Talatal Ghar.'",
     "ৰংপুৰত তলাতল ঘৰৰ নিৰ্মাণ ৰুদ্ৰ সিংহৰ অধীনত আৰম্ভ হৈছিল, যি ইয়াক ৰাজপ্ৰাসাদ আৰু সুৰক্ষিত বাসস্থান হিচাপে "
     "আৰম্ভ কৰিছিল, আৰু তেওঁৰ উত্তৰাধিকাৰীয়ে মাটিৰ তলৰ মহলা যোগ কৰিছিল।"),
59: ("The Sivasagar tank was dug in 1733 by Ambika Devi, the queen of Shiva Singha, whose reign continued the "
     "building at Rangpur after Rudra Singha. The tank, the temples on its bank and the name of the town all come "
     "from that work, so the queen rather than a king is the answer here. "
     "Check: 'Ambika Devi dug the Sivasagar tank in 1733.'",
     "শিৱসাগৰ পুখুৰী 1733 চনত অম্বিকা দেৱীয়ে খন্দাইছিল, শিৱ সিংহৰ ৰাণী, যাৰ ৰাজত্বকালত ৰুদ্ৰ সিংহৰ পিছত "
     "ৰংপুৰত নিৰ্মাণ আগবাঢ়িছিল।"),
60: ("The Ahom kingdom was founded by Sukapha, a Tai prince of Mong Mao who crossed the Patkai hills with his "
     "followers and set up rule in the Brahmaputra valley in 1228. Suhungmung and Rudra Singha were later kings of "
     "that same dynasty, so neither of them founded it. "
     "Check: 'Sukapha founded the Ahom kingdom.'",
     "আহোম ৰাজ্য প্ৰতিষ্ঠা কৰিছিল চুকাফাই, মং মাওৰ এজন টাই ৰাজকুমাৰ যি নিজৰ অনুগামীসকলৰ সৈতে পাটকাই পাহাৰ "
     "পাৰ হৈ 1228 চনত ব্ৰহ্মপুত্ৰ উপত্যকাত শাসন প্ৰতিষ্ঠা কৰিছিল। সুহুংমুং আৰু ৰুদ্ৰ সিংহ সেই বংশৰেই পিছৰ ৰজা।"),
61: ("The Ahom kingdom was founded by Sukapha, whose small band of Tai followers settled first at Charaideo and then "
     "spread across the valley over the following centuries. Lachit Borphukan was a general of that kingdom, not its "
     "founder, and the others ruled long after its beginning. "
     "Check: 'Sukapha founded the Ahom kingdom.'",
     "আহোম ৰাজ্য প্ৰতিষ্ঠা কৰিছিল চুকাফাই, যাৰ টাই অনুগামীসকলৰ সৰু দলে প্ৰথমে চৰাইদেউতপ্ৰতিষ্ঠা কৰি পিছৰ শতিকা "
     "ধৰি গোটেই উপত্যকাত বিয়পি পৰিছিল। লাচিত বৰফুকন সেই ৰাজ্যৰ সেনাপতি আছিল, প্ৰতিষ্ঠাপক নহয়।"),
62: ("Of the choices given, the Ahom kingdom is what Sukapha founded, because he arrived from Mong Mao in 1228 and "
     "established a Tai state that lasted six hundred years. The Mughal empire, the Koch kingdom and British Assam "
     "were founded or taken by other people at other times. "
     "Check: 'Sukapha founded the Ahom kingdom.'",
     "দিয়া বিকল্পবোৰৰ ভিতৰত চুকাফাই প্ৰতিষ্ঠা কৰা ৰাজ্যখন আহোম ৰাজ্য, কাৰণ তেওঁ 1228 চনত মং মাওৰ পৰা আহি "
     "ছশ বছৰ জীয়াই থকা টাই ৰাজ্য প্ৰতিষ্ঠা কৰিছিল। মোগল সাম্ৰাজ্য বা কছ ৰাজ্য আন লোকে পাতিছিল।"),
63: ("Sukapha founded the Ahom kingdom in 1228, the year the buranjis give for his entry into Assam and the start of "
     "Ahom rule. 1671 is Saraighat, 1826 the Treaty of Yandabo and 1536 Suhungmung's capture of Dimapur, so none of "
     "them is the founding year. Check: 'The kingdom began in 1228.'",
     "চুকাফাই আহোম ৰাজ্য 1228 চনত প্ৰতিষ্ঠা কৰিছিল, সেই বছৰটোৱেই বুৰঞ্জীয়ে অসমত তেওঁৰ প্ৰৱেশ আৰু আহোম শাসনৰ "
     "আৰম্ভণি হিচাপে দিয়ে। 1671 চন সৰাইঘাট আৰু 1826 চন ইয়াণ্ডাবু সন্ধি।"),
64: ("The capital of the early Ahom kingdom was Charaideo, the hill seat that Sukapha chose in 1228 and where later "
     "kings were buried in their maidams. Garhgaon, Rangpur and Jorhat came later, so none of them is the early "
     "capital. Check: 'Charaideo was the early capital.'",
     "প্ৰাৰম্ভিক আহোম ৰাজ্যৰ ৰাজধানী আছিল চৰাইদেউ, চুকাফাই 1228 চনত বাছনি কৰা পাহাৰীয়া আসন, য\'ত পিছৰ ৰজাসকলক "
     "মৈদামত সমাধি দিয়া হৈছিল।"),
65: ("The early Ahom capital was Charaideo, chosen for its secure hill position and kept as the dynasty's burial "
     "ground even after the court moved away. Rangpur belongs to the eighteenth century and Jorhat to the very end, "
     "so neither can be the early seat. Check: 'Charaideo was the early capital.'",
     "প্ৰাৰম্ভিক আহোম ৰাজধানী চৰাইদেউ, সুৰক্ষিত পাহাৰীয়া অৱস্থানৰ বাবে বাছনি কৰা হৈছিল আৰু ৰাজসভা গুচি যোৱাৰ "
     "পিছতো বংশৰ সমাধিক্ষেত্ৰ হিচাপে ৰখা হৈছিল।"),
66: ("Charaideo was the capital of the early Ahom kingdom, because Sukapha set up his seat there in 1228 and his "
     "successors buried their kings on the same hill. The later Ahom kingdom had Rangpur and Jorhat, the Koch kingdom "
     "had its own capitals and the Mughals ruled from Delhi, so only the early Ahom state fits. "
     "Check: 'Charaideo belonged to the early Ahom kingdom.'",
     "চৰাইদেউ আছিল প্ৰাৰম্ভিক আহোম ৰাজ্যৰ ৰাজধানী, কাৰণ চুকাফাই 1228 চনত তাত নিজৰ আসন পাতিছিল আৰু তেওঁৰ "
     "উত্তৰাধিকাৰীয়ে একেই পাহাৰত ৰজাসকলক সমাধি দিছিল।"),
67: ("The capital of the later Ahom kingdom was Rangpur, the seat that Rudra Singha built in 1707 and that grew into "
     "the town now called Sivasagar. Charaideo was the first capital and Garhgaon the sixteenth-century one, so "
     "neither is the later seat. Check: 'Rangpur was the later capital.'",
     "পিছৰ আহোম ৰাজ্যৰ ৰাজধানী আছিল ৰংপুৰ, ৰুদ্ৰ সিংহই 1707 চনত সজা আসন যি আজি শিৱসাগৰ নামৰ নগৰ হৈ পৰিছে। "
     "চৰাইদেউ প্ৰথম আৰু গড়গাঁও ষোড়শ শতিকাৰ ৰাজধানী আছিল।"),
68: ("The later Ahom capital was Rangpur, where the temples, the Rang Ghar and the Talatal Ghar still stand and from "
     "which the eighteenth-century kings ruled. Jorhat came only at the very end, so Rangpur is the seat of the "
     "kingdom's mature period. Check: 'Rangpur was the later capital.'",
     "পিছৰ আহোম ৰাজধানী ৰংপুৰ, য\'ত মন্দিৰ, ৰংঘৰ আৰু তলাতল ঘৰ আজিও আছে আৰু য\'ৰ পৰা অষ্টাদশ শতিকাৰ ৰজাসকলে "
     "শাসন কৰিছিল। যোৰহাট একেবাৰে শেষতহে আহিছিল।"),
69: ("Rangpur was the capital of the later Ahom kingdom, the phase that produced the monuments at Sivasagar under "
     "Rudra Singha and Shiva Singha. The early Ahom kingdom had Charaideo, the Koch state had Cooch Behar and the "
     "Mughals Delhi, so only the later Ahom state fits the name. "
     "Check: 'Rangpur belonged to the later Ahom kingdom.'",
     "ৰংপুৰ আছিল পিছৰ আহোম ৰাজ্যৰ ৰাজধানী, সেই পৰ্যায় যি ৰুদ্ৰ সিংহ আৰু শিৱ সিংহৰ অধীনত শিৱসাগৰৰ স্মৃতিসৌধ "
     "সাজিছিল। প্ৰাৰম্ভিক আহোম ৰাজ্যৰ ৰাজধানী চৰাইদেউ আছিল।"),
70: ("The first Ahom king was Sukapha, who led his people into Assam in 1228 and ruled until about 1268, founding the "
     "dynasty that lasted to the nineteenth century. Suhungmung was the first to take the title Swargadeo and Rudra "
     "Singha a great builder, but neither was the first king. "
     "Check: 'Sukapha was the first Ahom king.'",
     "প্ৰথম আহোম ৰজা আছিল চুকাফা, যি 1228 চনত নিজৰ লোকসকলক লৈ অসমত সোমাই প্ৰায় 1268 চনলৈকে শাসন কৰিছিল আৰু "
     "ঊনবিংশ শতিকালৈ চলি থকা বংশ প্ৰতিষ্ঠা কৰিছিল।"),
71: ("Sukapha was the first Ahom king, the Tai leader whose entry in 1228 begins the dynastic list in the buranjis. "
     "He was not a Mughal governor, a British officer or a Vaishnava saint, so the other descriptions do not fit the "
     "man who opens the Ahom record. Check: 'Sukapha was the first Ahom king.'",
     "চুকাফা আছিল প্ৰথম আহোম ৰজা, সেই টাই নেতা যাৰ 1228 চনৰ প্ৰৱেশেৰেই বুৰঞ্জীত বংশাৱলী আৰম্ভ হয়। তেওঁ "
     "মোগল ৰাজ্যপাল, ইংৰাজ বিষয়া বা বৈষ্ণৱ সন্ত নাছিল।"),
72: ("Sukapha became the first Ahom king in 1228, the year he entered Assam and set up his seat at Charaideo. The "
     "date is the same one the chronicles use for the dynasty's beginning, so 1228 answers both the entry and the "
     "accession. Check: 'Sukapha became king in 1228.'",
     "চুকাফা 1228 চনত প্ৰথম আহোম ৰজা হৈছিল, সেই বছৰেই তেওঁ অসমত সোমাই চৰাইদেউত নিজৰ আসন পাতিছিল। বুৰঞ্জীয়েও "
     "বংশৰ আৰম্ভণিৰ বাবে এই বছৰটোৱেই দিয়ে।"),
73: ("The Ahom king who expanded the kingdom was Suhungmung, whose reign saw the annexation of the Chutiya and "
     "Kachari states, the move to Garhgaon and the taking of the title Swargadeo. Sukapha founded the state and "
     "Lachit was a general, so the expansion belongs to Suhungmung. "
     "Check: 'Suhungmung expanded the kingdom.'",
     "আহোম ৰাজ্য বিস্তাৰ কৰা ৰজা আছিল সুহুংমুং, যাৰ ৰাজত্বকালত চুতীয়া আৰু কছাৰী ৰাজ্য অন্তৰ্ভুক্ত হয়, "
     "ৰাজধানী গড়গাঁৱলৈ যায় আৰু স্বৰ্গদেৱ উপাধি গ্ৰহণ কৰা হয়।"),
74: ("Suhungmung was the Ahom king who expanded the kingdom, ruling from about 1497 to 1539 and pushing its borders "
     "to the Chutiya lands in the east and the Kachari country in the south. He was not the founder, not a general "
     "and not a Mughal officer, so the expansion is what identifies him. "
     "Check: 'Suhungmung expanded the kingdom.'",
     "সুহুংমুং আছিল আহোম ৰাজ্য বিস্তাৰ কৰা ৰজা, প্ৰায় 1497 ৰ পৰা 1539 লৈকে শাসন কৰি পূৱে চুতীয়া অঞ্চল আৰু "
     "দক্ষিণে কছাৰী দেশলৈ সীমা আগবঢ়াইছিল। তেওঁ প্ৰতিষ্ঠাপক নাছিল।"),
75: ("A powerful Ahom king was Rudra Singha, whose reign from 1696 to 1714 combined military recovery in the west "
     "with the building of Rangpur and a reordering of the offices of state. Suhungmung was earlier and Purandar "
     "Singha was a weak late king, so the description of power fits Rudra. "
     "Check: 'Rudra Singha was a powerful Ahom king.'",
     "এজন শক্তিশালী আহোম ৰজা আছিল ৰুদ্ৰ সিংহ, যাৰ 1696 ৰ পৰা 1714 লৈকে ৰাজত্বকালত পশ্চিমে সামৰিক উদ্ধাৰৰ "
     "লগে লগে ৰংপুৰৰ নিৰ্মাণ আৰু ৰাজ্যৰ কাৰ্যালয়ৰ পুনৰ্গঠন হৈছিল।"),
76: ("Rudra Singha was a powerful Ahom king whose reign is remembered for the Rang Ghar, the Talatal Ghar, the "
     "Sivasagar tank works and a strong frontier against the Mughals. He did not found the kingdom and was not "
     "installed by the British, so the other descriptions belong to other men. "
     "Check: 'Rudra Singha was a powerful Ahom king.'",
     "ৰুদ্ৰ সিংহ আছিল এজন শক্তিশালী আহোম ৰজা, যাৰ ৰাজত্বকাল ৰংঘৰ, তলাতল ঘৰ, শিৱসাগৰৰ পুখুৰী আৰু মোগলৰ "
     "বিৰুদ্ধে সবল সীমান্তৰ বাবে স্মৰণীয়।"),
77: ("The Ahom king installed by the British was Purandar Singha, whom the Company placed on a truncated throne in "
     "1833 as a puppet ruler and removed again in 1838 when direct rule began. Sukapha founded the dynasty and "
     "Gadadhar Singha fought the Mughals, so the installation belongs to Purandar. "
     "Check: 'Purandar Singha was installed by the British.'",
     "ইংৰাজে পতা আহোম ৰজা আছিল পুৰন্দৰ সিংহ, যাক কোম্পানীয়ে 1833 চনত সৰু ৰাজ্যত ৰজা হিচাপে বহুৱাইছিল আৰু "
     "1838 চনত প্ৰত্যক্ষ শাসন আৰম্ভ হ\'লে আকৌ আঁতৰাইছিল।"),
78: ("Purandar Singha was an Ahom king installed by the British, ruling from 1833 to 1838 over the part of the old "
     "kingdom the Company allowed. He was not the founder, not the general of Saraighat and not a Mughal prince, so "
     "the British installation is what marks him out. "
     "Check: 'Purandar Singha was installed by the British.'",
     "পুৰন্দৰ সিংহ আছিল ইংৰাজে পতা আহোম ৰজা, 1833 ৰ পৰা 1838 লৈকে কোম্পানীয়ে দিয়া ৰাজ্যৰ অংশত শাসন কৰিছিল। "
     "তেওঁ প্ৰতিষ্ঠাপক বা সৰাইঘাটৰ সেনাপতি নাছিল।"),
79: ("Gadadhar Singha was an Ahom king, ruling from 1681 to 1696 after overthrowing Sulikpha and recovering Guwahati "
     "from the Mughals. He was not a general of another king, not a British nominee and not a priest, so king is the "
     "right description. Check: 'Gadadhar Singha was an Ahom king.'",
     "গদাধৰ সিংহ আছিল আহোম ৰজা, চুলিকফাক আঁতৰাই 1681 ৰ পৰা 1696 লৈকে শাসন কৰি মোগলৰ পৰা গুৱাহাটী উদ্ধাৰ "
     "কৰিছিল। তেওঁ আন ৰজাৰ সেনাপতি বা ইংৰাজৰ মনোনীত ৰজা নাছিল।"),
80: ("Gadadhar Singha was an Ahom king known also as Supatpha, whose reign is remembered for the westward campaign "
     "that pushed the frontier to the Manas. Sukapha was the founder and Suhungmung the expander, so the plain "
     "description of an Ahom king belongs to this ruler. "
     "Check: 'Gadadhar Singha was an Ahom king.'",
     "গদাধৰ সিংহ আছিল আহোম ৰজা, চুপাতফা নামেৰেও জনাজাত, যাৰ ৰাজত্বকাল সীমান্ত মানাহলৈ আগবঢ়োৱা পশ্চিমীয়া "
     "অভিযানৰ বাবে স্মৰণীয়।"),
81: ("Sulikpha was an Ahom king, remembered as Lora Raja because he came to the throne as a boy, and his reign ended "
     "when Gadadhar Singha overthrew him. He was not a Mughal commander, a British officer or a saint, so king is the "
     "correct description of him. Check: 'Sulikpha was an Ahom king.'",
     "চুলিকফা আছিল আহোম ৰজা, ল\'ৰা ৰজা নামেৰে স্মৰণীয়, কাৰণ ল\'ৰা অৱস্থাত সিংহাসনত বহিছিল, আৰু গদাধৰ "
     "সিংহই তেওঁক আঁতৰোৱাৰ লগে লগে ৰাজত্ব শেষ হয়।"),
82: ("The Ahoms used the smaller boats at Saraighat, because their light craft could work the narrow channel and turn "
     "against the current where the larger Mughal fleet could not. The Mughals had bigger vessels, and the British "
     "and Burmese were not present at all, so the small boats belong to the defenders. "
     "Check: 'The Ahoms used the smaller boats.'",
     "সৰাইঘাটত আহোমসকলে সৰু নাৱ ব্যৱহাৰ কৰিছিল, কাৰণ সিহঁতৰ পাতল নাৱে সৰু চ\'ঁতালত চলি সোঁতৰ বিপৰীতে "
     "ঘূৰিব পাৰিছিল, যি মোগলৰ ডাঙৰ নৌবহৰে নোৱাৰিছিল।"),
83: ("Alaboi was fought in 1669 and Saraighat in 1671, so the two battles are 1671 − 1669 = 2 years apart, counting "
     "the interval rather than the two years named. Four years would be the gap to Alaboi from a different battle, "
     "and one year would need the two to fall in consecutive summers. "
     "Check: 'The two battles are two years apart.'",
     "আলাবই 1669 চনত আৰু সৰাইঘাট 1671 চনত হৈছিল, গতিকে দুয়োৰে মাজত 1671 − 1669 = 2 বছৰ। তিনি বছৰ গণিব "
     "ল\'লে আৰম্ভণিৰ বছৰটোকো এটা সম্পূৰ্ণ বিৰতি হিচাপে ধৰা হয়।"),
84: ("The Battle of Saraighat was fought in 1671, when Lachit Borphukan's fleet broke the Mughal flotilla under Ram "
     "Singh on the Brahmaputra. 1669 is the Battle of Alaboi and 1681 Gadadhar Singha's recovery of Guwahati, so "
     "neither year is Saraighat. Check: 'Saraighat was fought in 1671.'",
     "সৰাইঘাটৰ যুদ্ধ 1671 চনত হৈছিল, য\'ত লাচিত বৰফুকনৰ নৌবহে ব্ৰহ্মপুত্ৰত ৰাম সিঙৰ মোগল নৌবহ ভাঙিছিল। "
     "1669 চন আলাবইৰ যুদ্ধ আৰু 1681 চন গদাধৰ সিংহৰ গুৱাহাটী উদ্ধাৰ।"),
85: ("The Ahom general at Saraighat was Lachit Borphukan, who commanded the river defence at Saraighat and died soon "
     "after the victory. Ram Singh commanded the Mughals, Mir Jumla had invaded earlier and Gadadhar Singha was a "
     "king, so only Lachit led the Ahom force in that battle. "
     "Check: 'Lachit Borphukan led at Saraighat.'",
     "সৰাইঘাটত আহোম সেনাপতি আছিল লাচিত বৰফুকন, যি সৰাইঘাটত নদীৰ প্ৰতিৰক্ষা চলাইছিল আৰু বিজয়ৰ কিছুদিন পিছত "
     "মৃত্যুবৰণ কৰিছিল।"),
86: ("Lachit Borphukan was the Ahom general at Saraighat, an officer of the Borphukan's office who held the western "
     "command and won the river battle of 1671. He was not a king, not a Mughal officer and not the founder of the "
     "dynasty, so general is the description that fits him. "
     "Check: 'Lachit Borphukan was the general at Saraighat.'",
     "লাচিত বৰফুকন আছিল সৰাইঘাটৰ আহোম সেনাপতি, বৰফুকন কাৰ্যালয়ৰ বিষয়া যি পশ্চিমীয়া অধিনায়কত্বত আছিল আৰু "
     "1671 চনৰ নদী যুদ্ধত জয়ী হৈছিল।"),
87: ("Mir Jumla's invasion of Assam was a Mughal invasion of the Ahom kingdom, launched in 1662 by Aurangzeb's "
     "general, which reached Garhgaon and forced the Treaty of Ghilajharighat. It was not an Ahom attack on Bengal, "
     "not a British campaign and not a Burmese raid, so the Mughal invasion is the correct description. "
     "Check: 'Mir Jumla led a Mughal invasion.'",
     "মিৰ জুমলাৰ অসম আক্ৰমণ আছিল আহোম ৰাজ্যলৈ মোগলৰ আক্ৰমণ, 1662 চনত ঔৰংজেৱৰ সেনাপতিয়ে আৰম্ভ কৰা, যি গড়গাঁৱলৈ "
     "পাই ঘিলাঝাৰিঘাট সন্ধি জাপি দিছিল।"),
88: ("Mir Jumla's invasion of Assam is associated with a Mughal invasion of the Ahom kingdom, the campaign that "
     "brought the imperial army up the Brahmaputra and into the Ahom capital. The Chutiya war, the Moamoria rising "
     "and the British annexation belong to other dates and other enemies. "
     "Check: 'Mir Jumla's invasion was Mughal.'",
     "মিৰ জুমলাৰ অসম আক্ৰমণ আহোম ৰাজ্যলৈ মোগলৰ আক্ৰমণৰ সৈতে জড়িত, সেই অভিযান যি সাম্ৰাজ্যিক সেনাক ব্ৰহ্মপুত্ৰেদি "
     "আহোম ৰাজধানীলৈ লৈ গৈছিল।"),
89: ("Mir Jumla's invasion of Assam is dated 1662, the year the Mughal army entered the valley and pushed to "
     "Garhgaon before the rains and disease broke it. 1671 is Saraighat, 1669 Alaboi and 1681 the Ahom recovery of "
     "Guwahati, so none of them is the invasion year. "
     "Check: 'Mir Jumla invaded in 1662.'",
     "মিৰ জুমলাৰ অসম আক্ৰমণ 1662 চনৰ, সেই বছৰেই মোগল সেনা উপত্যকাত সোমাই গড়গাঁৱলৈ আগবাঢ়িছিল। 1671 চন "
     "সৰাইঘাট আৰু 1681 চন গুৱাহাটী উদ্ধাৰৰ।"),
90: ("The buranji is the Ahom chronicle, a prose record of kings, campaigns and years kept in the court and continued "
     "over centuries. A temple inscription, a land grant and a poem are other kinds of document, so the chronicle is "
     "what the word names. Check: 'The buranji is the Ahom chronicle.'",
     "বুৰঞ্জী হ\'ল আহোমসকলৰ ইতিহাসপত্ৰ, ৰজা, অভিযান আৰু বছৰৰ গদ্য বিৱৰণ যি ৰাজসভাত ৰখা হৈছিল আৰু শতিকা ধৰি "
     "আগবাঢ়িছিল। মন্দিৰৰ শিলালিপি বা মাটি দানৰ পত্ৰ বেলেগ ধৰণৰ দস্তাবেজ।"),
91: ("The buranji is associated with the Ahom chronicles, the dynastic histories that make Ahom Assam one of the "
     "few pre-colonial Indian regions with a continuous dated record. It is not a Mughal revenue document, a "
     "Vaishnava scripture or a British gazetteer, so the chronicle is the association. "
     "Check: 'The buranji is associated with the Ahom chronicles.'",
     "বুৰঞ্জী আহোম ইতিহাসপত্ৰৰ সৈতে জড়িত, সেই বংশ-ইতিহাস যি আহোম অসমক ধাৰাবাহিক তাৰিখযুক্ত লিখিত পঞ্জী থকা "
     "ঔপনিৱেশিক পূৰ্বৰ অল্পসংখ্যক ভাৰতীয় অঞ্চলৰ এটা কৰি তুলিছে।"),
92: ("The Rang Ghar is known as an Ahom royal amphitheatre, the oval two-storeyed pavilion where kings watched sports "
     "and entertainments. It is not a temple, a granary or a burial mound, since its shape and its gallery were made "
     "for spectators. Check: 'The Rang Ghar is an amphitheatre.'",
     "ৰংঘৰ আহোম ৰাজকীয় এম্ফিথিয়েটাৰ হিচাপে জনাজাত, ডিম্বাকৃতিৰ দুমহলীয়া ঘৰ য\'ত ৰজাসকলে খেল আৰু মনোৰঞ্জন "
     "চাইছিল। ই মন্দিৰ, ধানভঁৰাল বা মৈদাম নহয়।"),
93: ("The Rang Ghar is associated with an Ahom royal amphitheatre, built at Rangpur under Rudra Singha for the "
     "spectator sports of the court. The Talatal Ghar is the palace, the Shiva Dol the temple and the maidams the "
     "burials, so the pavilion's use is the association. "
     "Check: 'The Rang Ghar is associated with the royal amphitheatre.'",
     "ৰংঘৰ আহোম ৰাজকীয় এম্ফিথিয়েটাৰৰ সৈতে জড়িত, ৰুদ্ৰ সিংহৰ অধীনত ৰংপুৰত সজা ৰাজসভাৰ দৰ্শক-খেলৰ বাবে। "
     "তলাতল ঘৰ ৰাজপ্ৰাসাদ আৰু মৈদাম সমাধি।"),
94: ("The Talatal Ghar is known as an Ahom royal palace, the multi-storey building at Rangpur that served as a "
     "residence and a stronghold with underground floors and escape passages. It is not a temple, a tank or a "
     "burial mound, so palace is the description that fits. "
     "Check: 'The Talatal Ghar is a royal palace.'",
     "তলাতল ঘৰ আহোম ৰাজপ্ৰাসাদ হিচাপে জনাজাত, ৰংপুৰত থকা কেইবামহলীয়া ঘৰ যি বাসস্থান আৰু দুৰ্গ দুয়ো কাম কৰিছিল, "
     "মাটিৰ তলৰ মহলা আৰু পলায়নৰ পথৰ সৈতে।"),
95: ("The Talatal Ghar is associated with an Ahom royal palace, begun under Rudra Singha and extended by his "
     "successors with the lower floors that give it the name. The Rang Ghar is the pavilion and the maidams the "
     "burials, so palace is this building's association. "
     "Check: 'The Talatal Ghar is associated with the palace.'",
     "তলাতল ঘৰ আহোম ৰাজপ্ৰাসাদৰ সৈতে জড়িত, ৰুদ্ৰ সিংহৰ অধীনত আৰম্ভ হৈ তেওঁৰ উত্তৰাধিকাৰীয়ে তলৰ মহলা যোগ "
     "কৰি সম্প্ৰসাৰণ কৰিছিল, যাৰ পৰাই ইয়াৰ নাম।"),
96: ("Sivasagar is known for the late Ahom capital, because Rudra Singha built Rangpur there in 1707 and the town "
     "kept the tanks, temples and palaces of the kingdom's last great phase. Charaideo belongs to the first phase "
     "and Jorhat to the end, so the late capital is the town's identity. "
     "Check: 'Sivasagar is the late Ahom capital.'",
     "শিৱসাগৰ পিছৰ আহোম ৰাজধানী হিচাপে জনাজাত, কাৰণ ৰুদ্ৰ সিংহই 1707 চনত তাত ৰংপুৰ সাজিছিল আৰু নগৰখনে ৰাজ্যৰ "
     "শেষ মহান পৰ্যায়ৰ পুখুৰী, মন্দিৰ আৰু ৰাজপ্ৰাসাদ ৰাখিছে।"),
97: ("Sivasagar is associated with the late Ahom capital, the seat called Rangpur where the eighteenth-century kings "
     "ruled and built. It is not the burial ground, not the battlefield of Saraighat and not the first capital, so "
     "the late capital is the association that fits. "
     "Check: 'Sivasagar is associated with the late capital.'",
     "শিৱসাগৰ পিছৰ আহোম ৰাজধানীৰ সৈতে জড়িত, ৰংপুৰ নামৰ আসন য\'ত অষ্টাদশ শতিকাৰ ৰজাসকলে শাসন আৰু নিৰ্মাণ "
     "কৰিছিল। ই সমাধিক্ষেত্ৰ বা সৰাইঘাটৰ ৰণক্ষেত্ৰ নহয়।"),
98: ("The Moamoria rebellion was a major Ahom-era uprising, the rising of the Moamoria satra's followers that began "
     "in 1769 and weakened royal authority for decades. It was not a Mughal invasion, a British campaign or a temple "
     "construction, so the uprising is the correct description. "
     "Check: 'The Moamoria rebellion was a major uprising.'",
     "মোৱামৰীয়া বিদ্ৰোহ আহোম যুগৰ এটা ডাঙৰ বিদ্ৰোহ, মোৱামৰীয়া সত্ৰৰ অনুগামীসকলৰ উত্থান যি 1769 চনত আৰম্ভ হৈ "
     "দশক ধৰি ৰাজকীয় শক্তি দুৰ্বল কৰিছিল।"),
99: ("The Moamoria rebellion is associated with a major Ahom-era uprising, the prolonged revolt that drew away the "
     "state's labour base and opened the way for Burmese and British intervention. The Saraighat battle, the "
     "buranji tradition and the paik offices belong to other matters, so the uprising is the association. "
     "Check: 'The Moamoria rebellion was a major uprising.'",
     "মোৱামৰীয়া বিদ্ৰোহ আহোম যুগৰ এটা ডাঙৰ বিদ্ৰোহৰ সৈতে জড়িত, সেই দীঘলীয়া উত্থান যি ৰাজ্যৰ শ্ৰমশক্তি আঁতৰাই "
     "বৰ্মী আৰু ইংৰাজৰ হস্তক্ষেপৰ পথ মুকলি কৰিছিল।"),
}
