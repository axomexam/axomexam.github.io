#!/usr/bin/env python3
"""Batch 840 explanation rewrites, part 1 (Q0-Q79). 35+ words EN and AS."""
import json

PATH = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
        'assam-history-culture/assamese-literature/question-001.json')

E = {}

E[0] = ("The Charyapada was compiled between about 1000 and 1200 CE in late Apabhramsa or the Abahatta dialects that "
        "stand at the formative stage of the eastern Indo-Aryan languages, so Abahatta is the answer. Hindi, Sanskrit "
        "and Pali are other languages or other stages, and none of them is the dialect named for these songs.",
        "চৰ্যাপদ প্ৰায় 1000-1200 খ্ৰীষ্টাব্দত পূৰ্বী ভাৰত-আৰ্য ভাষাৰ গঠনকালীন অপভ্ৰংশ বা অবহট্ঠ উপভাষাত সংকলিত হৈছিল, "
        "সেয়ে অবহট্ঠ শুদ্ধ। হিন্দী, সংস্কৃত আৰু পালি অন্য ভাষা বা অন্য যুগৰ, গীতসমূহৰ উপভাষা তেওঁলোক নহয়।")

E[1] = ("The Charyapada songs are the work of the Buddhist siddhacharyas, the tantric masters of the Pala period, and "
        "the article calls them mystical Buddhist songs. Ahom priests, Vaishnavite saints and Muslim Sufis belong to "
        "later religious traditions of Assam, so none of them composed this collection.",
        "চৰ্যাপদৰ গীতসমূহ পাল যুগৰ তান্ত্ৰিক গুৰু বৌদ্ধ সিদ্ধাচাৰ্যসকলৰ ৰচনা, আৰু প্ৰবন্ধই এইবোৰক ৰহস্যময় বৌদ্ধ গীত বুলি "
        "কয়। আহোম পুৰোহিত, বৈষ্ণৱ সন্ত আৰু চুফীসকল অসমৰ পৰৱৰ্তী ধৰ্মীয় পৰম্পৰাৰ, সেয়ে তেওঁলোকে এই সংকলন ৰচনা কৰা নাই।")

E[2] = ("The palm-leaf manuscript was rediscovered in the early twentieth century by Haraprasad Shastri at the Nepal "
        "Royal Court Library, and he edited it for the Bangiya Sahitya Parishad. Hemchandra Barua, Suniti Kumar "
        "Chatterji and Banikanta Kakati are Assamese scholars of a later date who did not bring the manuscript to notice.",
        "তালপাতৰ পুথিখন বিংশ শতিকাৰ আৰম্ভণিত হৰপ্ৰসাদ শাস্ত্ৰীয়ে নেপালৰ ৰাজদৰবাৰ পুথিভঁৰালত পুনৰ আৱিষ্কাৰ কৰি বঙ্গীয় "
        "সাহিত্য পৰিষদৰ বাবে সম্পাদনা কৰিছিল। হেমচন্দ্ৰ বৰুৱা, সুনীতিকুমাৰ চট্টোপাধ্যায় আৰু বাণীকান্ত কাকতি পৰৱৰ্তী "
        "সময়ৰ অসমীয়া পণ্ডিত, তেওঁলোকে পুথিখন উলিয়াই অনা নাই।")

E[3] = ("The Charyapada manuscript was found at the Nepal Royal Court Library, which is why Nepal is the country the "
        "article names. Tibet, China and Bhutan are offered as alternatives, but the page records Nepal as the place of "
        "the rediscovery, and the Tibetan translation is a separate later witness to the text.",
        "চৰ্যাপদৰ পুথিখন নেপালৰ ৰাজদৰবাৰ পুথিভঁৰালত পোৱা গৈছিল, সেয়ে নেপাল উত্তৰ। তিব্বত, চীন আৰু ভূটানক বিকল্প "
        "হিচাপে দিয়া হৈছে, কিন্তু প্ৰবন্ধত পুনৰ আৱিষ্কাৰৰ ঠাই নেপাল, আৰু তিব্বতী অনুবাদ এই পুথিৰ সুকীয়া পৰৱৰ্তী সাক্ষ্য।")

E[4] = ("The songs were first published in 1916, when Haraprasad Shastri brought them out as part of his Hajar Bacharer "
        "Purano Bangala Bhasay Bauddhagan O Doha. The other three years are offered as decoys, and the article gives "
        "1916 for the first publication, not for the composition of the songs themselves.",
        "গীতসমূহ প্ৰথমে 1916 চনত প্ৰকাশ পাইছিল, যেতিয়া হৰপ্ৰসাদ শাস্ত্ৰীয়ে হাজাৰ বছৰেৰ পুৰানো বঙলা ভাষায় বৌদ্ধগান ও "
        "দোহাৰ অংশ হিচাপে উলিয়াইছিল। বাকী তিনিটা বছৰ ফান্দ, প্ৰবন্ধত প্ৰথম প্ৰকাশৰ বাবে 1916 আছে, গীত ৰচনাৰ বাবে নহয়।")

E[5] = ("Madhava Kandali's Ramayana is the Saptakanda Ramayana, the seven-canto rendering that the article names as his "
        "work. The Mahabharata is an epic of a different tradition, the Kirtan Ghosha is Sankardeva's devotional book and "
        "the Bhagavata is the Vaishnava scripture, so none of them is Kandali's Ramayana.",
        "মাধৱ কন্দলীৰ ৰামায়ণ সপ্তকাণ্ড ৰামায়ণ, সাত কাণ্ডৰ অনুবাদ যিখন প্ৰবন্ধই তেওঁৰ ৰচনা বুলি কয়। মহাভাৰত অন্য "
        "পৰম্পৰাৰ মহাকাব্য, কীৰ্তন ঘোষা শংকৰদেৱৰ ভক্তি-গ্ৰন্থ আৰু ভাগৱত বৈষ্ণৱ শাস্ত্ৰ, সেয়ে এটাও কন্দলীৰ ৰামায়ণ নহয়।")

E[7] = ("Saptakanda means seven kandas: the Ramayana is divided into seven books, and the title records that Kandali "
        "rendered all seven. Seven poets, seven kings and seven years are the decoys, and the article itself glosses the "
        "title as the seven-canto Ramayana.",
        "সপ্তকাণ্ডৰ অৰ্থ সাত কাণ্ড: ৰামায়ণ সাতখন ভাগত বিভক্ত, আৰু শিৰোনামে কন্দলীয়ে সাতোটা কাণ্ড অনুবাদ কৰাৰ কথা কয়। "
        "সাতজন কবি, সাতজন ৰজা আৰু সাত বছৰ ফান্দ, প্ৰবন্ধই নিজেই শিৰোনামৰ অৰ্থ সাত কাণ্ডৰ ৰামায়ণ বুলি দিছে।")

E[9] = ("Hema Saraswati is the earliest known Assamese writer of the period, and her works are Prahlad Charita and Hara "
        "Gauri Samvada. Harivara Vipra wrote Babhruvahanar Yuddha, Madhava Kandali wrote the Saptakanda Ramayana and "
        "Sankardeva came two centuries later, so Prahlada Charitra belongs to Hema Saraswati.",
        "হেম সৰস্বতী সেই যুগৰ আটাইতকৈ পুৰণি জনাজাত অসমীয়া লেখক, তেওঁৰ ৰচনা প্ৰহ্লাদ চৰিত আৰু হৰগৌৰী সংবাদ। হৰিবৰ "
        "বিপ্ৰই বভ্ৰুবাহনৰ যুদ্ধ, মাধৱ কন্দলীয়ে সপ্তকাণ্ড ৰামায়ণ লিখিছে আৰু শংকৰদেৱ দুশ বছৰ পাছত, সেয়ে প্ৰহ্লাদ চৰিত "
        "হেম সৰস্বতীৰ।")

E[10] = ("Hara Gauri Samvada, which carries the myth of the marriage of Hara and Gauri and the birth of Kartik, is listed "
         "among Hema Saraswati's works. Rudra Kandali wrote Satyaki-pravesa, Harivara Vipra wrote Babhruvahanar Yuddha and "
         "Madhava Kandali wrote the Saptakanda, so this poem is hers.",
         "হৰ-গৌৰীৰ বিবাহ আৰু কাৰ্তিকৰ জন্মৰ পৌৰাণিক কথা থকা হৰগৌৰী সংবাদ হেম সৰস্বতীৰ ৰচনাৰ তালিকাত আছে। ৰুদ্ৰ কন্দলীয়ে "
         "সত্যকি-প্ৰৱেশ, হৰিবৰ বিপ্ৰই বভ্ৰুবাহনৰ যুদ্ধ আৰু মাধৱ কন্দলীয়ে সপ্তকাণ্ড লিখিছে, সেয়ে এই কবিতা তেওঁৰ।")

E[11] = ("The Assamese literature article names Harivara Vipra, a court poet of the Kamata kingdom, as the author of "
         "Babhruvahanar Yuddha, a narrative drawn from the Mahabharata. The Kirtan Ghosha is Sankardeva's, the Saptakanda "
         "Ramayana is Kandali's and Prahlada Charitra is Hema Saraswati's, so the other three belong elsewhere.",
         "অসমীয়া সাহিত্যৰ প্ৰবন্ধত কামত ৰাজ্যৰ ৰাজকবি হৰিবৰ বিপ্ৰক মহাভাৰতৰ কাহিনী লৈ ৰচিত বভ্ৰুবাহনৰ যুদ্ধৰ ৰচয়িতা "
         "বুলি কোৱা হৈছে। কীৰ্তন ঘোষা শংকৰদেৱৰ, সপ্তকাণ্ড ৰামায়ণ কন্দলীৰ আৰু প্ৰহ্লাদ চৰিত হেম সৰস্বতীৰ, সেয়ে বাকী "
         "তিনিটা অন্য কবিৰ।")

E[14] = ("Bhattadeva is the Assamese prose writer and translator whose Katha Bhagavata and Katha Gita turned Sanskrit "
         "scripture into Assamese prose, and the tradition calls him the father of Assamese prose. Kandali wrote poetry, "
         "Hemchandra Barua belongs to the nineteenth century and Sankardeva is the saint of the movement.",
         "ভট্টদেৱ সেই গদ্য লেখক আৰু অনুবাদক যাৰ কথা ভাগৱত আৰু কথা গীতাই সংস্কৃত শাস্ত্ৰ অসমীয়া গদ্যলৈ আনিছিল, সেয়ে "
         "পৰম্পৰাত তেওঁক অসমীয়া গদ্যৰ পিতৃ বোলা হয়। কন্দলীয়ে পদ্য লিখিছে, হেমচন্দ্ৰ বৰুৱা ঊনবিংশ শতিকাৰ আৰু "
         "শংকৰদেৱ আন্দোলনৰ গুৰু, সেয়ে উপাধি ভট্টদেৱৰ।")

E[15] = ("Sankardeva founded Ekasarana Dharma, the Vaishnavite movement the article names as Ekasarana, and it shaped "
         "the sattras, the namghars and the Bhaona. Buddhism, Saivism and Sufism are older or parallel traditions of the "
         "region, and none of them is the movement he founded.",
         "শংকৰদেৱে একশৰণ ধৰ্ম প্ৰৱৰ্তন কৰিছিল, যিখন বৈষ্ণৱ আন্দোলনৰ নাম প্ৰবন্ধই একশৰণ বুলি দিছে, আৰু ইয়াৰ পৰাই "
         "সত্ৰ, নামঘৰ আৰু ভাওনা গঢ় লৈ উঠিছে। বৌদ্ধ, শৈৱ আৰু চুফী পৰম্পৰা অঞ্চলটোৰ পুৰণি বা সমান্তৰাল ধৰ্ম, তেওঁ "
         "সেইবোৰ প্ৰৱৰ্তন কৰা নাই।")

E[16] = ("The Kirtan Ghosha is the work the article names among Sankardeva's literary achievements, a book of devotional "
         "verses that he continued composing through his life. The Bhagavata is the scripture he rendered, the Naam "
         "Ghosha is Madhavdev's and the Saptakanda Ramayana is Kandali's.",
         "কীৰ্তন ঘোষা শংকৰদেৱৰ সাহিত্য-কৃতিৰ ভিতৰত প্ৰবন্ধত নাম থকা গ্ৰন্থ, ভক্তি-পদৰ সংকলন যিখন তেওঁ জীৱনজুৰি ৰচনা "
         "কৰিছিল। ভাগৱত তেওঁ অনুবাদ কৰা শাস্ত্ৰ, নামঘোষা মাধৱদেৱৰ আৰু সপ্তকাণ্ড ৰামায়ণ কন্দলীৰ, সেয়ে তেওঁৰ শ্ৰেষ্ঠ "
         "কৃতি কীৰ্তন ঘোষা।")

E[17] = ("The Naam Ghosha is Madhavdev's book of devotional hymns, the text recited in the namghars, and the Assamese "
         "article on the Naam Ghosha names him as its author. Ram Saraswati translated the Mahabharata, Sankardeva wrote "
         "the Kirtan Ghosha and Bhattadeva wrote prose Katha texts.",
         "নামঘোষা মাধৱদেৱৰ ভক্তি-স্তোত্ৰৰ গ্ৰন্থ, নামঘৰত পঢ়া পুথি, আৰু নামঘোষাৰ অসমীয়া প্ৰবন্ধত তেওঁক ৰচয়িতা বুলি "
         "কোৱা হৈছে। ৰাম সৰস্বতীয়ে মহাভাৰত অনুবাদ, শংকৰদেৱে কীৰ্তন ঘোষা আৰু ভট্টদেৱে গদ্য কথা লিখিছে, সেয়ে এই গ্ৰন্থ "
         "মাধৱদেৱৰ।")

E[18] = ("The Ankiya Naats are the one-act plays performed in Assam that Sankardeva devised, and the article describes "
         "the class as one act plays. Yakshagana, Nautanki and Jatra are theatre forms of Karnataka, north India and "
         "Bengal, so the Assamese form he introduced is the Ankiya Naat.",
         "অঙ্কীয়া নাট অসমত পৰিৱেশন কৰা একাংক নাট, যিবোৰ শংকৰদেৱে সৃষ্টি কৰিছিল, আৰু প্ৰবন্ধই এই শ্ৰেণীক একাংক নাট "
         "বুলি বৰ্ণনা কৰিছে। যক্ষগান, নৌটংকী আৰু যাত্ৰা কৰ্ণাটক, উত্তৰ ভাৰত আৰু বংগৰ ৰূপ, সেয়ে তেওঁ আৰম্ভ কৰা "
         "অসমীয়া ৰূপ অঙ্কীয়া নাট।")

E[20] = ("Rukmini Haran, the play on Krishna's elopement with Rukmini, is one of the Ankiya Naats listed for Sankardeva. "
         "Parijat Haran deals with the parijat flower, Kaliya Daman with the serpent Kaliya and Keli Gopal with Krishna's "
         "play, so the abduction of Rukmini is the subject of Rukmini Haran.",
         "কৃষ্ণই ৰুক্মিণীক হৰণ কৰাৰ কাহিনীৰ নাট ৰুক্মিণী হৰণ শংকৰদেৱৰ অঙ্কীয়া নাটৰ তালিকাত আছে। পাৰিজাত হৰণ পাৰিজাত "
         "ফুলৰ, কালীয় দমন কালীয় সৰ্পৰ আৰু কেলি গোপাল কৃষ্ণৰ কেলিৰ, সেয়ে ৰুক্মিণীৰ হৰণ ৰুক্মিণী হৰণ নাটৰ বিষয়।")

E[21] = ("Parijat Haran takes its name from the parijat flower, the heavenly tree at the centre of the quarrel between "
         "Satyabhama and Rukmini that the play stages. Rukmini Haran is about the elopement, Patni Prasad about the wife's "
         "offering and Kaliya Daman about the serpent, so the flower tale is Parijat Haran.",
         "পাৰিজাত হৰণৰ নাম পাৰিজাত ফুলৰ পৰা, স্বৰ্গৰ গছ যিটোৰ বাবে সত্যভামা আৰু ৰুক্মিণীৰ কাজিয়া নাটত দেখুওৱা হয়। "
         "ৰুক্মিণী হৰণ হৰণৰ, পত্নীপ্ৰসাদ পত্নীৰ নৈবেদ্যৰ আৰু কালীয় দমন সৰ্পৰ, সেয়ে ফুলৰ কাহিনী পাৰিজাত হৰণ।")

E[23] = ("The Madhavdev article lists Arjun Bhanjan, also called Dadhimathan, as his drama, and names Chordhara, Pimpara "
         "Guchowa, Bhumi Letowa and Bhojan Bihar beside it. Rukmini Haran, Chihna Yatra and Parijat Haran are "
         "Sankardeva's plays, so the one attributed to Madhavdev here is Arjun Bhanjan.",
         "মাধৱদেৱৰ প্ৰবন্ধত অৰ্জুন ভঞ্জন, যাৰ আন নাম দধিমথন, তেওঁৰ নাট হিচাপে আছে, লগতে চোৰধৰা, পিম্পৰা গুচোৱা, ভূমি "
         "লেতোৱা আৰু ভোজন বিহাৰ। ৰুক্মিণী হৰণ, চিহ্নযাত্ৰা আৰু পাৰিজাত হৰণ শংকৰদেৱৰ, সেয়ে মাধৱদেৱৰ নাট অৰ্জুন ভঞ্জন।")

E[24] = ("Madhavdev is the disciple the article presents as Sankardeva's closest follower, the one who met him at "
         "Dhuwahat and led the order afterwards. Bhattadeva was a later prose writer, and Damodardeva and Harideva "
         "founded their own branches of the faith, so the foremost disciple is Madhavdev.",
         "মাধৱদেৱ সেই শিষ্য যাক প্ৰবন্ধই শংকৰদেৱৰ আটাইতকৈ নিকটৱৰ্তী অনুগামী বুলি দেখুৱায়, ধুৱাহাটত তেওঁৰ লগত মিলি "
         "পাছত ধৰ্মৰ নেতৃত্ব লোৱা জন। ভট্টদেৱ পৰৱৰ্তী গদ্য লেখক, আৰু দামোদৰদেৱ ও হৰিদেৱে নিজৰ শাখা স্থাপন কৰিছিল, "
         "সেয়ে প্ৰধান শিষ্য মাধৱদেৱ।")

E[25] = ("The Borgeet article attributes the form to Sankardev and Madhavdev, the two saints whose songs make up the body "
         "of Borgeet. Bhattadeva wrote prose, Damodardeva and Harideva led separate branches, and Ram Saraswati "
         "translated the epic, so the two composers are Sankardeva and Madhavdeva.",
         "বৰগীতৰ প্ৰবন্ধই এই ৰূপ শংকৰদেৱ আৰু মাধৱদেৱৰ নামত দিয়ে, তেওঁলোকৰ গীতেই বৰগীতৰ মূল ভাণ্ডাৰ। ভট্টদেৱে গদ্য "
         "লিখিছে, দামোদৰদেৱ আৰু হৰিদেৱে সুকীয়া শাখা চলাইছিল আৰু ৰাম সৰস্বতীয়ে মহাকাব্য অনুবাদ কৰিছে, সেয়ে ৰচয়িতা "
         "শংকৰদেৱ আৰু মাধৱদেৱ।")

E[26] = ("The Borgeets are written in the Brajavali dialect, a language that mixes Maithili inflections with Assamese "
         "words and pronunciation, and the article separates it from the Brajabuli of Orissa and Bengal. Sanskrit, pure "
         "Assamese and Bengali are not the dialect of these songs, so Brajavali is the answer.",
         "বৰগীত ব্ৰজাৱলী উপভাষাত ৰচিত, যি ভাষাত মৈথিলী বিভক্তিৰ লগত অসমীয়া শব্দ আৰু উচ্চাৰণ মিলিছে, আৰু প্ৰবন্ধই ইয়াক "
         "উৰিষ্যা-বংগৰ ব্ৰজবুলীৰ পৰা পৃথক কৰে। সংস্কৃত, শুদ্ধ অসমীয়া বা বঙালী এই গীতৰ ভাষা নহয়, সেয়ে ব্ৰজাৱলী।")

E[27] = ("Kandali wrote in Assamese, the language the article names for the Saptakanda Ramayana, and its "
         "fourteenth-century form is called Early Assamese. Brajavali is the language of the Borgeet and the Ankiya "
         "Naats, while Sanskrit and Bengali are other languages of other texts.",
         "কন্দলীয়ে অসমীয়া ভাষাত লিখিছিল, যিখন ভাষা প্ৰবন্ধই সপ্তকাণ্ড ৰামায়ণৰ বাবে কয়, আৰু চতুৰ্দশ শতিকাৰ ৰূপক "
         "পূৰ্ব-অসমীয়া বোলা হয়। ব্ৰজাৱলী বৰগীত আৰু অঙ্কীয়া নাটৰ ভাষা, আনহাতে সংস্কৃত আৰু বঙালী অন্য গ্ৰন্থৰ ভাষা, "
         "সেয়ে কন্দলীৰ মাধ্যম পূৰ্ব-অসমীয়া।")

E[28] = ("The Koch king Nara Narayan accepted Sankardeva's faith and gave the movement royal support, which the "
         "Sankardev article records. Chilarai is his brother and general, Rudra Singha is an Ahom king of a later century "
         "and Sukapha founded the Ahom kingdom, so the Koch ruler who patronised the faith is Naranarayan.",
         "কোচ ৰজা নৰনাৰায়ণে শংকৰদেৱৰ ধৰ্ম গ্ৰহণ কৰি আন্দোলনক ৰাজকীয় আশ্ৰয় দিছিল, শংকৰদেৱৰ প্ৰবন্ধত এই কথা আছে। "
         "চিলাৰায় তেওঁৰ ভাতৃ আৰু সেনাপতি, ৰুদ্ৰ সিংহ পৰৱৰ্তী শতিকাৰ আহোম ৰজা আৰু চুকাফাই আহোম ৰাজ্য প্ৰতিষ্ঠা "
         "কৰিছিল, সেয়ে পৃষ্ঠপোষক কোচ ৰজা নৰনাৰায়ণ।")

E[30] = ("Bhattadeva's notable works are Katha Bhagavata and Katha Gita, the two prose renderings of Sanskrit scripture "
         "that the article lists for him. Rukmini Haran and Parijat Haran are Sankardeva's plays, the Saptakanda Ramayana "
         "is Kandali's and the Kirtan and Naam Ghosha belong to Sankardeva and Madhavdev.",
         "ভট্টদেৱৰ উল্লেখযোগ্য ৰচনা কথা ভাগৱত আৰু কথা গীতা, সংস্কৃত শাস্ত্ৰৰ গদ্য ৰূপান্তৰ যুগল। ৰুক্মিণী হৰণ আৰু "
         "পাৰিজাত হৰণ শংকৰদেৱৰ নাট, সপ্তকাণ্ড ৰামায়ণ কন্দলীৰ, কীৰ্তন আৰু নামঘোষা শংকৰদেৱ-মাধৱদেৱৰ, সেয়ে যুগল "
         "কথা-গ্ৰন্থ দুখন।")

E[31] = ("The Assamese literature article credits Ram Saraswati with translating the Mahabharata into Assamese, a work of "
         "the Koch period. Bhattadeva wrote the prose Katha texts, Madhava Kandali composed the Saptakanda Ramayana and "
         "Ananta Kandali wrote Kumara Harana, so the epic translation is Ram Saraswati's.",
         "অসমীয়া সাহিত্যৰ প্ৰবন্ধত ৰাম সৰস্বতীক মহাভাৰত অসমীয়ালৈ অনুবাদৰ কৃতিত্ব দিয়া হৈছে, যিখন কোচ যুগৰ ৰচনা। "
         "ভট্টদেৱে গদ্য কথা লিখিছে, মাধৱ কন্দলীয়ে সপ্তকাণ্ড ৰামায়ণ আৰু অনন্ত কন্দলীয়ে কুমাৰ হৰণ, সেয়ে মহাকাব্যৰ "
         "অনুবাদ ৰাম সৰস্বতীৰ।")

E[33] = ("The satra institution is traced to Sankardeva, the saint whose Ekasarana movement built the monasteries, and "
         "the Satra article describes them as the monasteries of the Ekasarana dharma. Bhattadeva wrote prose, Ram "
         "Saraswati translated the epic and Madhavdev led the order after him.",
         "সত্ৰ প্ৰথা শংকৰদেৱৰ পৰা আৰম্ভ, তেওঁৰ একশৰণ আন্দোলনেই মঠসমূহ গঢ়িছিল, আৰু সত্ৰৰ প্ৰবন্ধই এইবোৰক একশৰণ ধৰ্মৰ "
         "মঠ বুলি কয়। ভট্টদেৱে গদ্য লিখিছে, ৰাম সৰস্বতীয়ে মহাকাব্য অনুবাদ কৰিছে আৰু মাধৱদেৱে পাছত নেতৃত্ব দিছে, "
         "সেয়ে প্ৰৱৰ্তক শংকৰদেৱ।")

E[34] = ("A buranji is a chronicle of kings and events, the Assamese historical record that the article catalogues by "
         "title and date. A love poem, a devotional song and a dictionary are other kinds of book, so the chronicle is "
         "the meaning of buranji.",
         "বুৰঞ্জী ৰজা আৰু ঘটনাৱলীৰ ইতিহাস-গ্ৰন্থ, অসমীয়া ঐতিহাসিক অভিলেখ যিবোৰ প্ৰবন্ধই শিৰোনাম আৰু বছৰসহ "
         "তালিকাভুক্ত কৰিছে। প্ৰেম-কবিতা, ভক্তি-গীত আৰু অভিধান অন্য ধৰণৰ গ্ৰন্থ, সেয়ে বুৰঞ্জীৰ অৰ্থ ইতিহাস।")

E[35] = ("The Ahom court kept its historical records as buranjis, the chronicles the article lists for the Ahom kingdom. "
         "Borgeet are devotional songs, the Naam Ghosha is Madhavdev's hymn book and a Charit Puthi is a saint's "
         "biography, so the royal record is the buranji.",
         "আহোম ৰাজসভাই নিজৰ ঐতিহাসিক অভিলেখ বুৰঞ্জী হিচাপে ৰাখিছিল, প্ৰবন্ধই আহোম ৰাজ্যৰ যিবোৰ তালিকাভুক্ত "
         "কৰিছে। বৰগীত ভক্তি-গীত, নামঘোষা মাধৱদেৱৰ স্তোত্ৰ-গ্ৰন্থ আৰু চৰিত পুথি সন্তৰ জীৱনী, সেয়ে ৰাজকীয় অভিলেখ "
         "বুৰঞ্জী।")

E[36] = ("The Tungkhungia Buranji is an Ahom royal chronicle, the history of the Tungkhungia line that the Buranji "
         "article lists among the Assamese chronicles. A devotional poem, a dictionary and a grammar are different kinds "
         "of book, so the Tungkhungia Buranji is a royal chronicle.",
         "টুংখুঙীয়া বুৰঞ্জী আহোম ৰাজকীয় ইতিহাস-গ্ৰন্থ, টুংখুঙীয়া বংশৰ ইতিহাস যিখন বুৰঞ্জীৰ প্ৰবন্ধত অসমীয়া বুৰঞ্জীৰ "
         "তালিকাত আছে। ভক্তি-কবিতা, অভিধান আৰু ব্যাকৰণ অন্য ধৰণৰ গ্ৰন্থ, সেয়ে টুংখুঙীয়া বুৰঞ্জী ৰাজকীয় ইতিহাস।")

E[37] = ("Charit Puthi means the biographies of the Vaishnavite saints, the hagiographic books that record the lives of "
         "Sankardeva, Madhavdev and the other gurus. A grammar, a dictionary and a collection of folk tales are other "
         "genres, so the charit puthi is the saint's life.",
         "চৰিত পুথিৰ অৰ্থ বৈষ্ণৱ সন্তসকলৰ জীৱনী, শংকৰদেৱ, মাধৱদেৱ আৰু অন্য গুৰুৰ জীৱন লিপিবদ্ধ কৰা গ্ৰন্থ। "
         "ব্যাকৰণ, অভিধান আৰু সাধু-কথাৰ সংকলন অন্য ধাৰা, সেয়ে চৰিত পুথি সন্তৰ জীৱনী।")

E[38] = ("The Guru Charit Katha records the lives of the Vaishnavite gurus of the Ekasarana order, which is why the "
         "article places it with the charit literature. Ahom kings, Koch kings and British officers are the subjects of "
         "buranjis and administrative records, not of the charit puthi.",
         "গুৰু চৰিত কথা একশৰণ ধৰ্মৰ বৈষ্ণৱ গুৰুসকলৰ জীৱন লিপিবদ্ধ কৰে, সেয়ে প্ৰবন্ধই ইয়াক চৰিত-সাহিত্যৰ লগত ৰাখে। "
         "আহোম ৰজা, কোচ ৰজা আৰু ব্ৰিটিছ বিষয়া বুৰঞ্জী আৰু প্ৰশাসনিক অভিলেখৰ বিষয়, চৰিত পুথিৰ নহয়, সেয়ে গুৰুসকল।")

E[39] = ("Buranji literature was maintained by the Ahom court chroniclers, the officials who wrote and kept the royal "
         "chronicles. Vaishnavite monks wrote charit puthi and devotional works, British missionaries wrote grammars and "
         "dictionaries, and village elders kept no such record.",
         "বুৰঞ্জী সাহিত্য আহোম ৰাজসভাৰ ইতিহাস-লেখকসকলে ৰাখিছিল, তেওঁলোকেই ৰাজকীয় বুৰঞ্জী লিখি সংৰক্ষণ কৰিছিল। "
         "বৈষ্ণৱ ভিক্ষুৱে চৰিত পুথি আৰু ভক্তি-গ্ৰন্থ লিখিছে, ব্ৰিটিছ মিছনেৰীয়ে ব্যাকৰণ-অভিধান, গাঁৱৰ মূৰব্বীয়ে এনে "
         "অভিলেখ ৰখা নাই, সেয়ে ইতিহাস-লেখকসকল।")

E[40] = ("The Kachari Buranji is the chronicle of the Kachari people, and the Buranji article lists it among the Assamese "
         "chronicles of the region's kingdoms. The Koch, the Bodo and the Ahom have their own buranjis and histories, so "
         "this one belongs to the Kachari, the Dimasa kingdom of the south.",
         "কছাৰী বুৰঞ্জী কছাৰী লোকসকলৰ ইতিহাস-গ্ৰন্থ, আৰু বুৰঞ্জীৰ প্ৰবন্ধই ইয়াক অঞ্চলটোৰ ৰাজ্যৰ অসমীয়া বুৰঞ্জীৰ "
         "তালিকাত ৰাখিছে। কোচ, বড়ো আৰু আহোমৰ নিজা বুৰঞ্জী আৰু ইতিহাস আছে, সেয়ে এইখন কছাৰী, অৰ্থাৎ দক্ষিণৰ "
         "ডিমাছা ৰাজ্যৰ।")

E[41] = ("The Padshah Buranji is a chronicle of the Mughal period, the record of the Mughal emperors and their dealings "
         "with Assam that the Buranji article lists. A dictionary, a devotional song and a grammar are other kinds of "
         "book, so the Padshah Buranji is a Mughal-period chronicle.",
         "পাদশাহ বুৰঞ্জী মোগল যুগৰ ইতিহাস-গ্ৰন্থ, মোগল সম্ৰাট আৰু অসমৰ সৈতে তেওঁলোকৰ সম্পৰ্কৰ অভিলেখ যিখন বুৰঞ্জীৰ "
         "প্ৰবন্ধত আছে। অভিধান, ভক্তি-গীত আৰু ব্যাকৰণ অন্য ধৰণৰ গ্ৰন্থ, সেয়ে পাদশাহ বুৰঞ্জী মোগল যুগৰ ইতিহাস।")

E[43] = ("The Kirtan Ghosha is the collection of devotional verses that the article names among Sankardeva's works and "
         "that stands at the centre of Assamese Vaishnavism. The Charit Puthi is biography, the Buranji is chronicle and "
         "the Saptakanda Ramayana is Kandali's epic.",
         "কীৰ্তন ঘোষা ভক্তি-পদৰ সংকলন, যিখন প্ৰবন্ধই শংকৰদেৱৰ ৰচনাৰ ভিতৰত নাম দিছে আৰু অসমীয়া বৈষ্ণৱ ধৰ্মৰ কেন্দ্ৰত "
         "আছে। চৰিত পুথি জীৱনী, বুৰঞ্জী ইতিহাস আৰু সপ্তকাণ্ড ৰামায়ণ কন্দলীৰ মহাকাব্য, সেয়ে ভক্তি-গ্ৰন্থ কীৰ্তন ঘোষা।")

E[44] = ("The Kirtan Ghosha is divided into sections called khandas, and the article uses that word for its parts. Kandas "
         "are the books of the Ramayana, parvas are the books of the Mahabharata and sargas are the cantos of Sanskrit "
         "epic, so the Kirtan's sections are khandas.",
         "কীৰ্তন ঘোষা খণ্ড নামৰ ভাগত বিভক্ত, প্ৰবন্ধই ইয়াৰ অংশৰ বাবে সেই শব্দ ব্যৱহাৰ কৰে। কাণ্ড ৰামায়ণৰ ভাগ, পৰ্ব "
         "মহাভাৰতৰ আৰু সৰ্গ সংস্কৃত মহাকাব্যৰ, সেয়ে কীৰ্তনৰ ভাগ খণ্ড।")

E[45] = ("The Koch king Nara Narayan is the patron the Koch dynasty article names, and his court saw the Ramayana and "
         "Mahabharata translations of the Koch period. Rudra Singha and Gadadhar Singha are Ahom kings and Chilarai is "
         "Naranarayan's brother and general, so the patron of letters is Naranarayan.",
         "কোচ ৰজা নৰনাৰায়ণ সেই পৃষ্ঠপোষক যাৰ নাম কোচ ৰাজবংশৰ প্ৰবন্ধত আছে, তেওঁৰ ৰাজসভাত কোচ যুগৰ ৰামায়ণ-মহাভাৰত "
         "অনুবাদ হৈছিল। ৰুদ্ৰ সিংহ আৰু গদাধৰ সিংহ আহোম ৰজা, চিলাৰায় নৰনাৰায়ণৰ ভাতৃ আৰু সেনাপতি, সেয়ে সাহিত্যৰ "
         "পৃষ্ঠপোষক নৰনাৰায়ণ।")

E[47] = ("Madhavdev wrote the Naam Ghosha and led the Ekasarana order after Sankardeva, which the articles on him and on "
         "the Naam Ghosha both record. Bhattadeva wrote prose, Harideva and Damodardeva founded their own branches, so the "
         "saint who wrote the Naam Ghosha and led the order is Madhavdev.",
         "মাধৱদেৱে নামঘোষা লিখি শংকৰদেৱৰ পাছত একশৰণ ধৰ্মৰ নেতৃত্ব লৈছিল, তেওঁৰ আৰু নামঘোষাৰ প্ৰবন্ধত এই কথা আছে। "
         "ভট্টদেৱে গদ্য লিখিছে, হৰিদেৱ আৰু দামোদৰদেৱে নিজৰ শাখা স্থাপন কৰিছে, সেয়ে নামঘোষা ৰচি নেতৃত্ব লোৱা গুৰু "
         "মাধৱদেৱ।")

E[48] = ("Gopaladeva is associated with the Kala Sanghati, the branch of the Ekasarana order that the article on him "
         "names. Buddhism, the Sakta tradition and the Ahom chronicle tradition are other religious and literary streams, "
         "so Gopaladeva's place is in the Vaishnavite Kala Sanghati.",
         "গোপালদেৱ কালা সংঘতিৰ লগত জড়িত, একশৰণ ধৰ্মৰ সেই শাখা যাৰ নাম তেওঁৰ প্ৰবন্ধত আছে। বৌদ্ধ ধৰ্ম, শাক্ত পৰম্পৰা "
         "আৰু আহোম বুৰঞ্জী পৰম্পৰা অন্য ধাৰা, সেয়ে গোপালদেৱৰ স্থান বৈষ্ণৱ কালা সংঘতিত।")

E[49] = ("The Bhaona is the theatrical performance of an Ankiya Naat that Sankardeva's movement staged, and the article "
         "calls it a performance of a nat or one-act play. Bihu is a seasonal folk festival, Kushan is a Rajbongshi folk "
         "drama and Ojapali is a narrative singing form.",
         "ভাওনা অঙ্কীয়া নাটৰ মঞ্চ পৰিৱেশন যি শংকৰদেৱৰ আন্দোলনে দেখুৱাইছিল, আৰু প্ৰবন্ধই ইয়াক নাট বা একাংক নাটৰ "
         "পৰিৱেশন বুলি কয়। বিহু ঋতুভিত্তিক লোক-উৎসৱ, কুশান ৰাজবংশী লোক-নাট আৰু ওজাপালি আখ্যান-গীত, সেয়ে বৈষ্ণৱ "
         "নাট্য ভাওনা।")

E[50] = ("The sutradhar acts as the director and narrator of a Bhaona, the figure who introduces the play and holds it "
         "together. The oja leads Ojapali singing, the pali is a singer in that form and the bhaoriya is an actor, so the "
         "narrator's name is sutradhara.",
         "ভাওনাত সুত্ৰধাৰে পৰিচালক আৰু কথকৰ ভূমিকা লয়, তেওঁ নাটকৰ আৰম্ভণি কৰি সূত্ৰ ধৰি ৰাখে। ওজাই ওজাপালিৰ গীত "
         "চলায়, পালি সেই ৰূপৰ গায়ক আৰু ভাওৰীয়া অভিনেতা, সেয়ে কথকৰ নাম সুত্ৰধাৰ।")

E[51] = ("The actors of a Bhaona are called bhaoriya, the performers who act the nat while the gayan sing and the baayan "
         "play the instruments. The oja and pali belong to Ojapali and the sattradhikar heads a satra, so the performers "
         "are the bhaoriya.",
         "ভাওনাৰ অভিনেতাসকলক ভাওৰীয়া বোলা হয়, তেওঁলোকে নাট অভিনয় কৰে, গায়নে গায় আৰু বায়নে বাদ্য বজায়। ওজা আৰু "
         "পালি ওজাপালিৰ আৰু সত্ৰাধিকাৰ সত্ৰৰ মুৰব্বী, সেয়ে অভিনেতা ভাওৰীয়া।")

E[52] = ("The Barpeta Satra is the satra at Barpeta that Madhavdev founded, which the article on the satra records. "
         "Dakhinpat, Kamalabari and Auniati stand in Majuli, so the satra named for Barpeta is the Barpeta Satra.",
         "বৰপেটা সত্ৰ মাধৱদেৱে প্ৰতিষ্ঠা কৰা বৰপেটাৰ সত্ৰ, সত্ৰৰ প্ৰবন্ধত এই কথা আছে। দক্ষিণপাট, কমলাবাৰী আৰু আউনীআটী "
         "মাজুলীত, সেয়ে বৰপেটাৰ সত্ৰ বৰপেটা সত্ৰ।")

E[53] = ("Kamalabari Satra is the Majuli satra the article names for its Raas festival, the Raas Leela that draws "
         "visitors to the island every year. Sarthebari is a bell-metal town rather than a satra, Samaguri is known for "
         "masks and Barpeta lies outside Majuli.",
         "কমলাবাৰী সত্ৰ মাজুলীৰ সেই সত্ৰ যাৰ ৰাস উৎসৱৰ বাবে প্ৰবন্ধত নাম আছে, প্ৰতি বছৰে ৰাসলীলাই দৰ্শক আনে। সৰ্থেবাৰী "
         "কাঁহ-পিতলৰ নগৰ, সত্ৰ নহয়, সমাগুৰি মুখা শিল্পৰ বাবে জনাজাত আৰু বৰপেটা মাজুলীৰ বাহিৰত, সেয়ে ৰাসৰ সত্ৰ "
         "কমলাবাৰী।")

E[54] = ("Samaguri Satra is the satra in Majuli known for the traditional mask-making craft, which the Satra article "
         "lists. Dakhinpat, Barpeta and Auniati are known for other things, and Barpeta is not even in Majuli, so the "
         "mask satra is Samaguri.",
         "সমাগুৰি সত্ৰ মাজুলীৰ সেই সত্ৰ যিখন পৰম্পৰাগত মুখা শিল্পৰ বাবে জনাজাত, সত্ৰৰ প্ৰবন্ধত এই কথা আছে। দক্ষিণপাট, "
         "বৰপেটা আৰু আউনীআটী অন্য বাবে জনাজাত, বৰপেটা মাজুলীত নাইয়েই, সেয়ে মুখাৰ সত্ৰ সমাগুৰি।")

E[55] = ("Orunodoi was printed at the Baptist Missionary Printing Press, the press of the American Baptist Mission that "
         "the article names. The Catholic Mission, the Church of England and the Welsh Mission ran other presses "
         "elsewhere in India, so the mission behind Orunodoi is the American Baptist Mission.",
         "অৰুণোদই বেপ্টিষ্ট মিছনেৰী প্ৰিণ্টিং প্ৰেছত ছপা হৈছিল, প্ৰবন্ধত থকা আমেৰিকান বেপ্টিষ্ট মিছনৰ প্ৰেছ। কেথলিক "
         "মিছন, চাৰ্চ অৱ ইংলেণ্ড আৰু ৱেলছ মিছনে ভাৰতৰ অন্য ঠাইত প্ৰেছ চলাইছিল, সেয়ে অৰুণোদইৰ মিছন আমেৰিকান "
         "বেপ্টিষ্ট মিছন।")

E[56] = ("Orunodoi's first issue appeared in January 1846, the date the article gives, and it ran until 1883. The other "
         "three years are decoys, and the article records 1846 for the first issue, so that is the year the newspaper "
         "began publication.",
         "অৰুণোদইৰ প্ৰথম সংখ্যা 1846 চনৰ জানুৱাৰীত ওলাইছিল, প্ৰবন্ধত এই তাৰিখ আছে, আৰু ই 1883 লৈ চলিছিল। বাকী তিনিটা "
         "বছৰ ফান্দ, প্ৰবন্ধত প্ৰথম সংখ্যাৰ বাবে 1846 আছে, সেয়ে কাকতখন সেই বছৰত আৰম্ভ হৈছিল।")

E[57] = ("The Orunodoi article records Sibsagar as the place the paper was based in, where the Baptist press stood. "
         "Tezpur, Guwahati and Calcutta were other printing and literary centres of the period, so the press that issued "
         "Orunodoi was at Sibsagar.",
         "অৰুণোদইৰ প্ৰবন্ধত কাকতখনৰ কেন্দ্ৰ চিৱসাগৰ বুলি আছে, য'ত বেপ্টিষ্ট প্ৰেছ আছিল। তেজপুৰ, গুৱাহাটী আৰু কলিকতা সেই "
         "সময়ৰ অন্য ছপা আৰু সাহিত্য কেন্দ্ৰ, সেয়ে অৰুণোদই ছপা হোৱা প্ৰেছ চিৱসাগৰত।")

E[58] = ("The Orunodoi article lists Nathan Brown among the paper's previous editors, and he was also the missionary who "
         "worked on Assamese grammar and translation. Anandaram Dhekial Phukan and Hemchandra Barua were Assamese writers, "
         "and Bezbaroa was born in 1864, so the missionary editor is Nathan Brown.",
         "অৰুণোদইৰ প্ৰবন্ধত নাথান ব্ৰাউনক কাকতখনৰ পূৰ্বৰ সম্পাদকৰ তালিকাত ৰখা হৈছে, তেৱেঁই অসমীয়া ব্যাকৰণ আৰু অনুবাদত "
         "কাম কৰা মিছনেৰী। আনন্দৰাম ঢেকিয়াল ফুকন আৰু হেমচন্দ্ৰ বৰুৱা অসমীয়া লেখক, বেজবৰুৱা 1864 চনত জন্মা, সেয়ে "
         "মিছনেৰী সম্পাদক নাথান ব্ৰাউন।")

E[59] = ("The article calls Anandaram Dhekial Phukan one of the pioneers of Assamese literature in the Orunodoi era, the "
         "writer who joined the literary work the missionaries began. Rajanikanta Bordoloi and Bezbaroa belong to the "
         "Jonaki generation, Hemchandra Barua to the dictionary and grammar work.",
         "প্ৰবন্ধই আনন্দৰাম ঢেকিয়াল ফুকনক অৰুণোদই যুগৰ অসমীয়া সাহিত্যৰ অগ্ৰণীসকলৰ এজন বুলি কয়, মিছনেৰীসকলে আৰম্ভ কৰা "
         "কামত যোগ দিয়া লেখক। ৰজনীকান্ত বৰদলৈ আৰু বেজবৰুৱা জোনাকী প্ৰজন্মৰ, হেমচন্দ্ৰ বৰুৱা অভিধান-ব্যাকৰণৰ, সেয়ে "
         "অৰুণোদই যুগৰ অগ্ৰণী ঢেকিয়াল ফুকন।")

E[60] = ("Hemchandra Barua compiled Hemkosh, the Assamese dictionary that the article names as his notable work. "
         "Bezbaroa wrote literature, Dhekial Phukan belongs to the Orunodoi era and Bhattadeva wrote seventeenth-century "
         "prose, so the compiler of Hemkosh is Hemchandra Barua.",
         "হেমচন্দ্ৰ বৰুৱাই হেমকোষ সংকলন কৰিছিল, তেওঁৰ উল্লেখযোগ্য ৰচনা হিচাপে প্ৰবন্ধত থকা অসমীয়া অভিধান। বেজবৰুৱা "
         "সাহিত্যিক, ঢেকিয়াল ফুকন অৰুণোদই যুগৰ আৰু ভট্টদেৱ সপ্তদশ শতিকাৰ গদ্যকাৰ, সেয়ে হেমকোষৰ সংকলক হেমচন্দ্ৰ বৰুৱা।")

E[61] = ("Hemchandra Barua's Oxomiya Byakoron of 1859 is the Assamese grammar the article lists among his works. Dhekial "
         "Phukan wrote on the language in the Orunodoi era, Bezbaroa is a literary figure and Nathan Brown wrote in "
         "English, so the early Assamese grammar is Hemchandra Barua's.",
         "হেমচন্দ্ৰ বৰুৱাৰ 1859 চনৰ অসমীয়া ব্যাকৰণ তেওঁৰ ৰচনাৰ তালিকাত থকা ব্যাকৰণ-গ্ৰন্থ। ঢেকিয়াল ফুকনে অৰুণোদই যুগত "
         "ভাষাৰ বিষয়ে লিখিছে, বেজবৰুৱা সাহিত্যিক আৰু নাথান ব্ৰাউনে ইংৰাজীত লিখিছে, সেয়ে প্ৰাচীন অসমীয়া ব্যাকৰণ "
         "হেমচন্দ্ৰ বৰুৱাৰ।")

E[62] = ("Kaniyar Kirtton of 1861 is the work the article lists under Hemchandra Barua, and it is the earliest Assamese "
         "drama. Jyotiprasad Agarwala wrote for the screen and the stage of the twentieth century, Padmanath Gohain "
         "Baruah wrote Sadhani, and Gunabhiram Barua wrote Ram Navami.",
         "1861 চনৰ কনিয়াৰ কীৰ্তন হেমচন্দ্ৰ বৰুৱাৰ ৰচনাৰ তালিকাত আছে, আৰু ই আটাইতকৈ পুৰণি অসমীয়া নাটক। জ্যোতি প্ৰসাদ "
         "আগৰৱালা বিংশ শতিকাৰ, পদ্মনাথ গোহাঞি বৰুৱাই সাধনী আৰু গুণাভিৰাম বৰুৱাই ৰাম নৱমী লিখিছে, সেয়ে কনিয়াৰ কীৰ্তন "
         "হেমচন্দ্ৰ বৰুৱাৰ।")

E[63] = ("Jonaki's first issue appeared on 9 February 1889, the date the magazine's article gives. The other three years "
         "are decoys, and 1889 marks the start of the Jonaki era that the article describes, so that is the year the "
         "magazine began.",
         "জোনাকীৰ প্ৰথম সংখ্যা 1889 চনৰ 9 ফেব্ৰুৱাৰীত ওলাইছিল, আলোচনীৰ প্ৰবন্ধত এই তাৰিখ আছে। বাকী তিনিটা বছৰ ফান্দ, "
         "আৰু 1889 ৰ পৰাই প্ৰবন্ধত বৰ্ণিত জোনাকী যুগ আৰম্ভ, সেয়ে আলোচনী সেই বছৰত আৰম্ভ হৈছিল।")

E[64] = ("Jonaki was published from Calcutta, the city the magazine's article records as its base. Tezpur, Jorhat and "
         "Guwahati are Assam towns associated with other journals and associations, so the city that brought out Jonaki "
         "is Calcutta.",
         "জোনাকী কলিকতাৰ পৰা প্ৰকাশ পাইছিল, আলোচনীৰ প্ৰবন্ধত ইয়াৰ কেন্দ্ৰ সেই নগৰ। তেজপুৰ, যোৰহাট আৰু গুৱাহাটী অন্য "
         "আলোচনী-অনুষ্ঠানৰ সৈতে জড়িত অসমৰ নগৰ, সেয়ে জোনাকী উলিওৱা নগৰ কলিকতা।")

E[65] = ("Chandra Kumar Agarwala is the publisher and editor the Jonaki article names for the magazine. Padmanath "
         "Gohain Baruah, Bezbaroa and Hemchandra Goswami wrote for the Jonaki era and some edited it later, so the writer "
         "who launched the magazine is Chandra Kumar Agarwala.",
         "চন্দ্ৰ কুমাৰ আগৰৱালা জোনাকীৰ প্ৰকাশক আৰু সম্পাদক, আলোচনীৰ প্ৰবন্ধত তেওঁৰ নাম আছে। পদ্মনাথ গোহাঞি বৰুৱা, বেজবৰুৱা "
         "আৰু হেমচন্দ্ৰ গোস্বামীয়ে জোনাকী যুগত লিখিছে আৰু কিছুমানে পাছত সম্পাদনা কৰিছে, সেয়ে আলোচনী আৰম্ভ কৰা লেখক "
         "চন্দ্ৰ কুমাৰ আগৰৱালা।")

E[66] = ("Bezbaroa is known as Sahityarathi, and the Assamese article on him gives both Sahityarathi and Rasaraj as his "
         "titles. Biswakabi is Rabindranath Tagore's title, Rupkonwar is Jyotiprasad Agarwala's and Kalaguru is Bishnu "
         "Prasad Rabha's, so the title that fits Bezbaroa is Sahityarathi.",
         "বেজবৰুৱা সাহিত্যৰথী নামেৰে জনাজাত, তেওঁৰ অসমীয়া প্ৰবন্ধত সাহিত্যৰথী আৰু ৰসৰাজ দুয়োটা উপাধি আছে। বিশ্বকবি "
         "ৰবীন্দ্ৰনাথ ঠাকুৰৰ, ৰূপকোঁৱৰ জ্যোতি প্ৰসাদ আগৰৱালাৰ আৰু কালাগুৰু বিষ্ণু প্ৰসাদ ৰাভাৰ, সেয়ে বেজবৰুৱাৰ উপাধি "
         "সাহিত্যৰথী।")

E[67] = ("Bezbaroa is the writer the article credits with the Assamese short story, and his collections Surabhi, "
         "Sadhu-Kothar Kuki and Jon-Biri stand at the start of the form. Bordoloi wrote novels, Hemchandra Barua wrote "
         "drama and dictionaries and Padmanath Gohain Baruah wrote the first novel.",
         "বেজবৰুৱাক অসমীয়া চুটিগল্পৰ প্ৰথম লেখক বুলি তেওঁৰ প্ৰবন্ধই কয়, তেওঁৰ সুৰভি, সাধু-কথাৰ কুকি আৰু জোন-বিৰি "
         "সংকলন এই ধাৰাৰ আৰম্ভণি। বৰদলৈয়ে উপন্যাস, হেমচন্দ্ৰ বৰুৱাই নাটক-অভিধান আৰু পদ্মনাথ গোহাঞি বৰুৱাই প্ৰথম "
         "উপন্যাস লিখিছে, সেয়ে প্ৰথম চুটিগল্পকাৰ বেজবৰুৱা।")

E[68] = ("Bhanumati of 1891 is the first novel of Padmanath Gohain Baruah, as the Assamese article on him states in its "
         "first-novel line. Bordoloi wrote Miri Jiyori and Manomati, Bezbaroa wrote Padum Kunwari and Hemchandra Goswami "
         "is a Jonaki-era writer, so Bhanumati is Gohain Baruah's.",
         "1891 চনৰ ভানুমতী পদ্মনাথ গোহাঞি বৰুৱাৰ প্ৰথম উপন্যাস, তেওঁৰ অসমীয়া প্ৰবন্ধৰ প্ৰথম-উপন্যাস শাৰীত এই কথা "
         "আছে। বৰদলৈয়ে মিৰি জীয়ৰী আৰু মনোমতী, বেজবৰুৱাই পদুম কুঁৱৰী লিখিছে আৰু হেমচন্দ্ৰ গোস্বামী জোনাকী যুগৰ লেখক, "
         "সেয়ে ভানুমতী গোহাঞি বৰুৱাৰ।")

E[69] = ("Miri Jiyori, the novel on the life of the Mishing community, is Rajanikanta Bordoloi's, and the article names "
         "it among his works. Homen Borgohain, Bezbaroa and Padmanath Gohain Baruah wrote other novels of other periods, "
         "so the Mishing novel is Bordoloi's.",
         "মিচিং সমাজৰ জীৱন লৈ লিখা মিৰি জীয়ৰী ৰজনীকান্ত বৰদলৈৰ, তেওঁৰ ৰচনাৰ তালিকাত এই উপন্যাস আছে। হোমেন বৰগোহাঞি, "
         "বেজবৰুৱা আৰু পদ্মনাথ গোহাঞি বৰুৱাই অন্য সময়ৰ অন্য উপন্যাস লিখিছে, সেয়ে মিচিং উপন্যাস বৰদলৈৰ।")

E[70] = ("Manomati, the historical romance, is listed among Rajanikanta Bordoloi's novels in the Assamese article on him. "
         "Bezbaroa, Birendra Kumar Bhattacharya and Padmanath Gohain Baruah wrote other fiction, so this historical novel "
         "belongs to Bordoloi, the novelist the article calls the emperor of the Assamese novel.",
         "মনোমতী ঐতিহাসিক ৰোমাঞ্চ ৰজনীকান্ত বৰদলৈৰ উপন্যাসৰ তালিকাত আছে, তেওঁৰ অসমীয়া প্ৰবন্ধত। বেজবৰুৱা, বীৰেন্দ্ৰ "
         "কুমাৰ ভট্টাচাৰ্য আৰু পদ্মনাথ গোহাঞি বৰুৱাই অন্য কল্পকাহিনী লিখিছে, সেয়ে এই ঐতিহাসিক উপন্যাস বৰদলৈৰ।")

E[71] = ("Rupkonwar is the title of Jyotiprasad Agarwala, the poet and film-maker, as the article on him records. "
         "Birendra Kumar Bhattacharya, Bezbaroa and Bishnu Prasad Rabha carry other names and titles, so the Rupkonwar of "
         "Assamese culture is Jyotiprasad Agarwala.",
         "ৰূপকোঁৱৰ জ্যোতি প্ৰসাদ আগৰৱালাৰ উপাধি, কবি আৰু চলচ্চিত্ৰকাৰ, তেওঁৰ প্ৰবন্ধত এই কথা আছে। বীৰেন্দ্ৰ কুমাৰ "
         "ভট্টাচাৰ্য, বেজবৰুৱা আৰু বিষ্ণু প্ৰসাদ ৰাভাৰ অন্য নাম-উপাধি, সেয়ে অসমীয়া সংস্কৃতিৰ ৰূপকোঁৱৰ জ্যোতি প্ৰসাদ "
         "আগৰৱালা।")

E[72] = ("Joymoti, the first Assamese feature film, was made by Jyotiprasad Agarwala, as the film's article records. "
         "Rupkonwar is his own title rather than another film-maker, Phani Sarma acted in the film and Bishnu Prasad "
         "Rabha made Indramalati, so the director of Joymoti is Agarwala.",
         "প্ৰথম অসমীয়া কাহিনীচিত্ৰ জয়মতী জ্যোতি প্ৰসাদ আগৰৱালাই নিৰ্মাণ কৰিছিল, চিত্ৰখনৰ প্ৰবন্ধত এই কথা আছে। ৰূপকোঁৱৰ "
         "তেওঁৰ নিজৰ উপাধি, ফণী শৰ্মাই চিত্ৰখনত অভিনয় কৰিছে আৰু বিষ্ণু প্ৰসাদ ৰাভাই ইন্দ্ৰমালতী নিৰ্মাণ কৰিছে, সেয়ে "
         "জয়মতীৰ পৰিচালক আগৰৱালা।")

E[73] = ("Joymoti was released in 1935, the year the film's article gives, and it is the first Assamese feature film. "
         "The other three years are decoys, and 1935 marks both the release and the beginning of Assamese cinema, so that "
         "is the answer.",
         "জয়মতী 1935 চনত মুক্তি পাইছিল, চিত্ৰখনৰ প্ৰবন্ধত এই বছৰ আছে, আৰু ই প্ৰথম অসমীয়া কাহিনীচিত্ৰ। বাকী তিনিটা বছৰ "
         "ফান্দ, 1935 ৰ পৰাই অসমীয়া চলচ্চিত্ৰৰ আৰম্ভণি, সেয়ে এই বছৰ।")

E[74] = ("Kalaguru is the title of Bishnu Prasad Rabha, the artist and revolutionary, as the article on him records. "
         "Bezbaroa, Hemango Biswas and Jyotiprasad Agarwala are other figures with other names, so the Kalaguru of "
         "Assamese culture is Bishnu Prasad Rabha.",
         "কালাগুৰু বিষ্ণু প্ৰসাদ ৰাভাৰ উপাধি, শিল্পী আৰু বিপ্লৱী, তেওঁৰ প্ৰবন্ধত এই কথা আছে। বেজবৰুৱা, হেমাংগ বিশ্বাস "
         "আৰু জ্যোতি প্ৰসাদ আগৰৱালা অন্য নামৰ অন্য ব্যক্তি, সেয়ে অসমীয়া সংস্কৃতিৰ কালাগুৰু বিষ্ণু প্ৰসাদ ৰাভা।")

E[75] = ("Alakananda is listed among the notable works of Nalini Bala Devi in her article, beside Sondhiyara Sur. "
         "Bezbaroa, Nilmani Phookan and Raghunath Choudhary published their own collections under other titles, so "
         "Alakananda belongs to Nalini Bala Devi.",
         "অলকানন্দা নলিনী বালা দেৱীৰ উল্লেখযোগ্য ৰচনাৰ তালিকাত আছে, সন্ধিয়াৰ সূৰৰ লগত। বেজবৰুৱা, নীলমণি ফুকন আৰু "
         "ৰঘুনাথ চৌধুৰীয়ে নিজৰ সংকলন অন্য নামেৰে প্ৰকাশ কৰিছে, সেয়ে অলকানন্দা নলিনী বালা দেৱীৰ।")

E[76] = ("Birendra Kumar Bhattacharyya won the Jnanpith Award in 1979, the first Assamese writer to receive it, as the "
         "Jnanpith article records. Mamoni Raisom Goswami won it in 2000 and Nilmani Phookan in 2021, and Syed Abdul "
         "Malik never won it, so the first Assamese winner is Bhattacharyya.",
         "বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যই 1979 চনত জ্ঞানপীঠ বঁটা লাভ কৰিছিল, অসমীয়াৰ ভিতৰত প্ৰথম, জ্ঞানপীঠৰ প্ৰবন্ধত এই কথা "
         "আছে। মামণি ৰয়ছম গোস্বামীয়ে 2000 ত আৰু নীলমণি ফুকনে 2021 ত লাভ কৰিছে, চৈয়দ আব্দুল মালিকে কেতিয়াও পোৱা নাই, "
         "সেয়ে প্ৰথম অসমীয়া বিজয়ী ভট্টাচাৰ্য।")

E[77] = ("Mrityunjay is the novel for which Birendra Kumar Bhattacharyya received the Jnanpith Award, and the article "
         "lists it as his notable work. Halodhiya Choraye Baodhan Khai is Homen Borgohain's, Iyaruingam won Bhattacharyya "
         "the Sahitya Akademi and Aghari Atmar Kahini is Syed Abdul Malik's.",
         "মৃত্যুঞ্জয় সেই উপন্যাস যাৰ বাবে বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যই জ্ঞানপীঠ লাভ কৰিছিল, প্ৰবন্ধত ই তেওঁৰ উল্লেখযোগ্য "
         "ৰচনা। হালধীয়া চৰায়ে বাওধান খায় হোমেন বৰগোহাঞিৰ, ইয়াৰুইংগমে ভট্টাচাৰ্যক সাহিত্য অকাডেমি দিছিল আৰু আঘৰী "
         "আত্মাৰ কাহিনী চৈয়দ আব্দুল মালিকৰ, সেয়ে জ্ঞানপীঠৰ উপন্যাস মৃত্যুঞ্জয়।")

E[78] = ("Mrityunjay is set against the Quit India Movement of 1942, the freedom struggle that the article on the novel "
         "names as its background. The Partition, the Assam Movement and the Chinese aggression are later or different "
         "events, so the backdrop is the 1942 movement.",
         "মৃত্যুঞ্জয় 1942 চনৰ ভাৰত ছোৱা আন্দোলনৰ পটভূমিত ৰচিত, উপন্যাসৰ প্ৰবন্ধই এই স্বাধীনতা সংগ্ৰামক ইয়াৰ পটভূমি "
         "বুলি কয়। দেশভাগ, অসম আন্দোলন আৰু চীনৰ আক্ৰমণ পাছৰ বা অন্য ঘটনা, সেয়ে পটভূমি 1942 ৰ আন্দোলন।")

E[79] = ("Iyaruingam won Birendra Kumar Bhattacharyya the Sahitya Akademi Award in 1961, and the article calls the novel "
         "a masterpiece. Homen Borgohain, Syed Abdul Malik and Mamoni Raisom Goswami wrote other Akademi-winning books, so "
         "Iyaruingam is Bhattacharyya's.",
         "ইয়াৰুইংগমে বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্যক 1961 চনত সাহিত্য অকাডেমি বঁটা দিছিল, প্ৰবন্ধই উপন্যাসখনক উৎকৃষ্ট ৰচনা "
         "বুলি কয়। হোমেন বৰগোহাঞি, চৈয়দ আব্দুল মালিক আৰু মামনি ৰয়ছম গোস্বামীয়ে অন্য বঁটা-জয়ী গ্ৰন্থ লিখিছে, সেয়ে "
         "ইয়াৰুইংগম ভট্টাচাৰ্যৰ।")


def main():
    data = json.load(open(PATH, encoding='utf8'))
    for i, (en, as_) in E.items():
        data[i]['explanation']['en'] = en
        data[i]['explanation']['as'] = as_
    open(PATH, 'w', encoding='utf8').write(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print('rewrote', len(E), 'explanations')


if __name__ == '__main__':
    main()
