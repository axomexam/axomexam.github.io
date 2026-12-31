"""appointments-obituaries rows 121-160, and three stems whose death year clashed with the answer year."""

STEM = {
107: "Hockey player Gurbux Singh was an Olympic champion in which year?",
108: "Former BCCI president Inderjit Singh Bindra held the post during which period?",
110: "Former Chief of the Army Staff Vishwa Nath Sharma served in which period?",
}

R = {
121: ("Assam MLA Bir Bhadra Hagjer, who passed away in January 2026, belonged to Karbi Anglong, the hill district "
      "whose assembly seat he held. Barak Valley seats carry other names, so the constituency here is Karbi "
      "Anglong. Check: 'Bir Bhadra Hagjer was an MLA from Karbi Anglong.'",
      "২০২৬ চনৰ জানুৱাৰীত প্ৰয়াত অসমৰ বিধায়ক বীৰ ভদ্ৰ হাগজেৰ কৰবী আংলংৰ আছিল, "
      "যি পাহাৰীয়া জিলাৰ আসনত তেওঁ আছিল। "
      "পৰীক্ষা: 'বীৰ ভদ্ৰ হাগজেৰ কৰবী আংলঙৰ বিধায়ক আছিল।'"),
122: ("Veteran cinematographer Chezhiyan, who passed away in July 2026, worked in Tamil cinema, the industry where "
      "his camera work won national recognition. Telugu films have other cameramen, so the industry here is Tamil "
      "cinema. Check: 'Chezhiyan was a Tamil cinematographer.'",
      "২০২৬ চনৰ জুলাইত প্ৰয়াত প্ৰবীণ চিত্ৰগ্ৰাহক চেজিয়ান তামিল ছবিত কাম কৰিছিল, "
      "য'ত তেওঁৰ কেমেৰাৰ কামে জাতীয় স্বীকৃতি পাইছিল। "
      "পৰীক্ষা: 'চেজিয়ান তামিল চিত্ৰগ্ৰাহক আছিল।'"),
123: ("Film director Sanjay Gupta, known for Kaabil and Shootout at Wadala, worked in Hindi cinema, the Mumbai "
      "industry that made those films. Tamil films have other directors, so the industry here is Hindi cinema. "
      "Check: 'Sanjay Gupta directed Hindi films.'",
      "কাবিল আৰু শ্বুটআউট এট ৱাডালাৰ বাবে জনাজাত পৰিচালক সঞ্জয় গুপ্তা হিন্দী ছবিত "
      "কাম কৰিছিল। "
      "পৰীক্ষা: 'সঞ্জয় গুপ্তাই হিন্দী ছবি পৰিচালনা কৰিছিল।'"),
124: ("Eminent scientist Palle Rama Rao, who passed away in October 2026, worked in metallurgy, the field of metals "
      "and alloys where he led national laboratories. Astronomy belongs to other scientists, so the field here is "
      "metallurgy. Check: 'Palle Rama Rao was a metallurgist.'",
      "২০২৬ চনৰ অক্টোবৰত প্ৰয়াত বিজ্ঞানী পাল্লে ৰামা ৰাৱে ধাতুবিদ্যাত কাম কৰিছিল, "
      "ধাতু আৰু মিশ্ৰ ধাতুৰ ক্ষেত্ৰত। "
      "পৰীক্ষা: 'পাল্লে ৰামা ৰাৱে ধাতুবিদ আছিল।'"),
125: ("Veteran film director Singeetham Srinivasa Rao, who passed away, directed Pushpaka Vimana, the silent comedy "
      "that won national awards. A documentary series is a different form, so the film here is Pushpaka Vimana. "
      "Check: 'Singeetham Srinivasa Rao directed Pushpaka Vimana.'",
      "প্ৰয়াত প্ৰবীণ পৰিচালক সিংগীতম শ্ৰীনিবাস ৰাৱে 'পুষ্পক বিমান' পৰিচালনা কৰিছিল, "
      "জাতীয় বঁটা লাভ কৰা নীৰৱ কমেডি ছবি। "
      "পৰীক্ষা: 'সিংগীতম শ্ৰীনিবাস ৰাৱে পুষ্পক বিমান পৰিচালনা কৰিছিল।'"),
126: ("Veteran politician R. Nallakannu, who passed away in February 2026, was a leader of Tamil Nadu, the state "
      "where he led the communist movement for decades. Kerala has its own communist leaders, so the state here is "
      "Tamil Nadu. Check: 'R. Nallakannu was a Tamil Nadu leader.'",
      "২০২৬ চনৰ ফেব্ৰুৱাৰীত প্ৰয়াত প্ৰবীণ ৰাজনীতিবিদ আৰ. নল্লাকান্নু তামিলনাডুৰ নেতা "
      "আছিল, দশকজুৰি কমিউনিষ্ট আন্দোলন চলোৱা ৰাজ্য। "
      "পৰীক্ষা: 'আৰ. নল্লাকান্নু তামিলনাডুৰ নেতা আছিল।'"),
127: ("Veteran journalist Sir Mark Tully, who died in January 2026, spent his working life based in New Delhi, the "
      "capital from which he reported on India. Kolkata hosted him briefly in the 1960s, so the base here is New "
      "Delhi. Check: 'Mark Tully was based in New Delhi.'",
      "২০২৬ চনৰ জানুৱাৰীত প্ৰয়াত প্ৰবীণ সাংবাদিক ছাৰ মাৰ্ক টালিয়ে জীৱনৰ কাম নতুন "
      "দিল্লীত কৰিছিল, য'ৰ পৰা ভাৰতৰ প্ৰতিবেদন দিছিল। "
      "পৰীক্ষা: 'মাৰ্ক টালী নতুন দিল্লীত আছিল।'"),
128: ("Noted playback singer Humane Sagar, who passed away in November 2026, sang in Odia, the language of Odisha's "
      "film industry. Bengali playback has other voices, so the language here is Odia. "
      "Check: 'Humane Sagar sang in Odia.'",
      "২০২৬ চনৰ নৱেম্বৰত প্ৰয়াত গায়ক হিউমেন সাগৰে ওড়িয়া ভাষাত গাইছিল, ওড়িশাৰ "
      "ছবি জগতৰ ভাষা। "
      "পৰীক্ষা: 'হিউমেন সাগৰে ওড়িয়া ভাষাত গাইছিল।'"),
129: ("Noted poet Tamilanban, who passed away in November 2025, wrote in Tamil, the language of his published "
      "collections. Kannada poets of his generation carried other names, so the language here is Tamil. "
      "Check: 'Tamilanban wrote in Tamil.'",
      "২০২৫ চনৰ নৱেম্বৰত প্ৰয়াত কবি তামিলনবনে তামিল ভাষাত লিখিছিল। "
      "পৰীক্ষা: 'তামিলনবনে তামিল ভাষাত লিখিছিল।'"),
130: ("Chef Damu, who passed away in October 2026, was a well-known chef of Tamil Nadu, the state whose cuisine he "
      "popularised on television. Kerala has its own celebrity chefs, so the state here is Tamil Nadu. "
      "Check: 'Chef Damu was from Tamil Nadu.'",
      "২০২৬ চনৰ অক্টোবৰত প্ৰয়াত শেফ দামু তামিলনাডুৰ প্ৰখ্যাত ৰন্ধন বিশেষজ্ঞ আছিল, "
      "টিভিত যাৰ খাদ্য জনপ্ৰিয় কৰিছিল। "
      "পৰীক্ষা: 'শেফ দামু তামিলনাডুৰ আছিল।'"),
131: ("Abdrabbuh Mansour Hadi, who passed away in May 2026, was a former President of Yemen, the office he held "
      "during the civil war. Saudi Arabia is a different state, so the country here is Yemen. "
      "Check: 'Abdrabbuh Mansour Hadi was a former President of Yemen.'",
      "২০২৬ চনৰ মে'ত প্ৰয়াত আব্দৰাব্বুহ মনছুৰ হাদী য়েমেনৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল, "
      "গৃহযুদ্ধৰ সময়ত পদত। "
      "পৰীক্ষা: 'আব্দৰাব্বুহ মনছুৰ হাদী য়েমেনৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
132: ("Festus Mogae, who passed away in May 2026, was a former President of Botswana, the diamond economy he led "
      "for a decade. South Africa neighbours it, so the country here is Botswana. "
      "Check: 'Festus Mogae was a former President of Botswana.'",
      "২০২৬ চনৰ মে'ত প্ৰয়াত ফেষ্টাছ ম'গে বটছৱানাৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল, দশকজুৰি "
      "চলোৱা হীৰাৰ অৰ্থনীতি। "
      "পৰীক্ষা: 'ফেষ্টাছ ম'গে বটছৱানাৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
133: ("Liamine Zéroual, who passed away in March 2026, was a former President of Algeria, the office he held in the "
      "1990s. Morocco neighbours it, so the country here is Algeria. "
      "Check: 'Liamine Zéroual was a former President of Algeria.'",
      "২০২৬ চনৰ মাৰ্চত প্ৰয়াত লিয়ামিন জেৰুৱাল আলজেৰিয়াৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল, "
      "১৯৯০ৰ দশকত পদত। "
      "পৰীক্ষা: 'লিয়ামিন জেৰুৱাল আলজেৰিয়াৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
134: ("Chan Santokhi, who passed away in March 2026, was a former President of Suriname, the South American state "
      "with Indian-origin families. Guyana lies next door, so the country here is Suriname. "
      "Check: 'Chan Santokhi was a former President of Suriname.'",
      "২০২৬ চনৰ মাৰ্চত প্ৰয়াত চান সান্ত'খী ছুৰিনামৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল, ভাৰতীয় "
      "বংশৰ পৰিয়াল থকা দক্ষিণ আমেৰিকাৰ ৰাষ্ট্ৰ। "
      "পৰীক্ষা: 'চান সান্ত'খী ছুৰিনামৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
135: ("Epeli Nailatikau, who passed away in March 2026, was a former President of Fiji, the Pacific state where he "
      "had also served as military commander. Samoa has other leaders, so the country here is Fiji. "
      "Check: 'Epeli Nailatikau was a former President of Fiji.'",
      "২০২৬ চনৰ মাৰ্চত প্ৰয়াত এপেলি নাইলাটিকাউ ফিজিৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল, "
      "সেনা অধিনায়ক হিচাপেও কাম কৰা প্ৰশান্তীয় ৰাষ্ট্ৰ। "
      "পৰীক্ষা: 'এপেলি নাইলাটিকাউ ফিজিৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
136: ("George Vasiliou, who passed away in January 2026, was a former President of Cyprus, the island state he led "
      "in the late 1980s. Greece is a different country, so the country here is Cyprus. "
      "Check: 'George Vasiliou was a former President of Cyprus.'",
      "২০২৬ চনৰ জানুৱাৰীত প্ৰয়াত জৰ্জ ভাচিলিউ ছাইপ্ৰাছৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল, "
      "১৯৮০ৰ দশকৰ শেষত চলোৱা দ্বীপ ৰাষ্ট্ৰ। "
      "পৰীক্ষা: 'জৰ্জ ভাচিলিউ ছাইপ্ৰাছৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
137: ("David Kabua, who passed away in April 2026, was a former President of the Marshall Islands, the Pacific "
      "atoll state. Kiribati is another atoll nation, so the country here is the Marshall Islands. "
      "Check: 'David Kabua was a former President of the Marshall Islands.'",
      "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত ডেভিড কাবুৱা মাৰ্শাল দ্বীপপুঞ্জৰ প্ৰাক্তন ৰাষ্ট্ৰপতি "
      "আছিল, প্ৰশান্ত মহাসাগৰৰ পৰিভ্ৰমী ৰাষ্ট্ৰ। "
      "পৰীক্ষা: 'ডেভিড কাবুৱা মাৰ্শাল দ্বীপপুঞ্জৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
138: ("Ludwig Scotty, who passed away in February 2026, was a former President of Nauru, the tiny phosphate island "
      "state. Tuvalu is smaller still, so the country here is Nauru. "
      "Check: 'Ludwig Scotty was a former President of Nauru.'",
      "২০২৬ চনৰ ফেব্ৰুৱাৰীত প্ৰয়াত লাডৱিগ স্কটি নাউৰুৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল, "
      "ফছফেট খনিৰ সৰু দ্বীপ ৰাষ্ট্ৰ। "
      "পৰীক্ষা: 'লাডৱিগ স্কটি নাউৰুৰ প্ৰাক্তন ৰাষ্ট্ৰপতি আছিল।'"),
139: ("Milan Panić, who passed away in September 2026, was a former Prime Minister of Yugoslavia, the federation he "
      "served in 1992. Croatia is a successor state, so the country here is Yugoslavia. "
      "Check: 'Milan Panić was a former Prime Minister of Yugoslavia.'",
      "২০২৬ চনৰ ছেপ্তেম্বৰত প্ৰয়াত মিলান পানিচ যুগোশ্লাভিয়াৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী "
      "আছিল, ১৯৯২ চনত কাম কৰা সংঘ। "
      "পৰীক্ষা: 'মিলান পানিচ যুগোশ্লাভিয়াৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল।'"),
140: ("Sidya Touré, who died in September 2026, led the government of Guinea, the West African state where he "
      "served as prime minister. Mali lies inland, so the country here is Guinea. "
      "Check: 'Sidya Touré led the government of Guinea.'",
      "২০২৬ চনৰ ছেপ্তেম্বৰত প্ৰয়াত ছিদিয়া টুৰে গিনিৰ চৰকাৰ চলাইছিল, পশ্চিম "
      "আফ্ৰিকাৰ ৰাষ্ট্ৰ য'ত তেওঁ প্ৰধানমন্ত্ৰী আছিল। "
      "পৰীক্ষা: 'ছিদিয়া টুৰে গিনিৰ চৰকাৰ চলাইছিল।'"),
141: ("Cesar Virata, who passed away in October 2026, was a former Prime Minister of the Philippines, the office he "
      "held under Ferdinand Marcos. Indonesia has other leaders, so the country here is the Philippines. "
      "Check: 'Cesar Virata was a former Prime Minister of the Philippines.'",
      "২০২৬ চনৰ অক্টোবৰত প্ৰয়াত চিজাৰ ভিৰাটা ফিলিপাইনছৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল, "
      "মাৰ্ক'ছৰ অধীনত পদত। "
      "পৰীক্ষা: 'চিজাৰ ভিৰাটা ফিলিপাইনছৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল।'"),
142: ("Luísa Diogo, who passed away in January 2026, was a former Prime Minister of Mozambique, the southern African "
      "state she led from 2004. Angola lies on the other coast, so the country here is Mozambique. "
      "Check: 'Luísa Diogo was a former Prime Minister of Mozambique.'",
      "২০২৬ চনৰ জানুৱাৰীত প্ৰয়াত লুইজা ডিঅ'গ' মজাম্বিকৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল, "
      "২০০৪ চনৰ পৰা চলোৱা ৰাষ্ট্ৰ। "
      "পৰীক্ষা: 'লুইজা ডিঅ'গ' মজাম্বিকৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল।'"),
143: ("Ahmed Obeidat, who passed away in February 2026, was a former Prime Minister of Jordan, the office he held "
      "in the 1980s and 1990s. Egypt neighbours it, so the country here is Jordan. "
      "Check: 'Ahmed Obeidat was a former Prime Minister of Jordan.'",
      "২০২৬ চনৰ ফেব্ৰুৱাৰীত প্ৰয়াত আহমেদ ওবেইদাত জৰ্ডানৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল, "
      "১৯৮০-৯০ৰ দশকত পদত। "
      "পৰীক্ষা: 'আহমেদ ওবেইদাত জৰ্ডানৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল।'"),
144: ("Fahd bin Mahmoud al Said, who passed away in March 2026, served as Deputy Prime Minister of Oman, the Gulf "
      "state where he worked for decades. Bahrain has other ministers, so the country here is Oman. "
      "Check: 'Fahd bin Mahmoud al Said served Oman as Deputy Prime Minister.'",
      "২০২৬ চনৰ মাৰ্চত প্ৰয়াত ফাহদ বিন মাহমুদ আল ছাইদ ওমানৰ উপ-প্ৰধানমন্ত্ৰী "
      "আছিল, দশকজুৰি কাম কৰা উপসাগৰীয় ৰাষ্ট্ৰ। "
      "পৰীক্ষা: 'ফাহদ বিন মাহমুদ আল ছাইদ ওমানৰ উপ-প্ৰধানমন্ত্ৰী আছিল।'"),
145: ("Lee Hae-chan, who died in 2026, led the government of South Korea, the country where he served as prime "
      "minister. Japan is a neighbour, so the country here is South Korea. "
      "Check: 'Lee Hae-chan led the government of South Korea.'",
      "২০২৬ চনত প্ৰয়াত লি হে-চানে দক্ষিণ কোৰিয়াৰ চৰকাৰ চলাইছিল, য'ত তেওঁ "
      "প্ৰধানমন্ত্ৰী আছিল। "
      "পৰীক্ষা: 'লি হে-চানে দক্ষিণ কোৰিয়াৰ চৰকাৰ চলাইছিল।'"),
146: ("Lee Hong-koo, who passed away in May 2026, was a former Prime Minister of South Korea, the office he held in "
      "the mid-1990s. North Korea is a separate state, so the country here is South Korea. "
      "Check: 'Lee Hong-koo was a former Prime Minister of South Korea.'",
      "২০২৬ চনৰ মে'ত প্ৰয়াত লি হং-কু দক্ষিণ কোৰিয়াৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল, "
      "১৯৯০ৰ দশকৰ মাজত পদত। "
      "পৰীক্ষা: 'লি হং-কু দক্ষিণ কোৰিয়াৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল।'"),
147: ("The type of current-affairs news that covers the appointment of a person to a post and the resignation from "
      "it is Appointments and Resignation, the category that carries both. Sports news covers results instead, so "
      "the category here is appointments and resignation. "
      "Check: 'Appointments and resignation news covers both hirings and resignations.'",
      "এজন ব্যক্তিৰ পদত নিয়োগ আৰু পদত্যাগ দুয়োকে সামৰি লোৱা "
      "সমসাময়িক ঘটনাৰ শ্ৰেণী হ'ল নিয়োগ আৰু পদত্যাগ। "
      "পৰীক্ষা: 'নিয়োগ আৰু পদত্যাগৰ বাতৰিয়ে দুয়োকে সামৰি লয়।'"),
148: ("The Pandavani folk singing tradition, associated with a recently departed artist, belongs to Chhattisgarh, "
      "the state where it grew. Rajasthan has other folk forms, so the state here is Chhattisgarh. "
      "Check: 'Pandavani belongs to Chhattisgarh.'",
      "পাণ্ডৱানী লোকগীতৰ পৰম্পৰা ছত্তীশগড়ৰ, য'ত ই গঢ় লৈছিল। "
      "পৰীক্ষা: 'পাণ্ডৱানী ছত্তীশগড়ৰ।'"),
149: ("Kuchipudi, the classical dance form associated with a recently departed artist, belongs to Andhra Pradesh, "
      "the state whose village gave it the name. Tamil Nadu has Bharatanatyam instead, so the state here is Andhra "
      "Pradesh. Check: 'Kuchipudi belongs to Andhra Pradesh.'",
      "কুচিপুডি শাস্ত্ৰীয় নৃত্যৰ ৰূপ অন্ধ্ৰ প্ৰদেশৰ, যাৰ গাঁৱৰ পৰা ই নাম পাইছে। "
      "পৰীক্ষা: 'কুচিপুডি অন্ধ্ৰ প্ৰদেশৰ।'"),
150: ("Mark Carney became the Prime Minister of Canada in 2025, the former central banker who replaced Justin "
      "Trudeau. Pierre Poilievre leads the opposition instead, so the name here is Mark Carney. "
      "Check: 'Mark Carney became the Prime Minister of Canada in 2025.'",
      "মাৰ্ক কাৰ্ণি ২০২৫ চনত কানাডাৰ প্ৰধানমন্ত্ৰী হয়, জাষ্টিন ট্ৰুড'ৰ পিছত অহা "
      "প্ৰাক্তন কেন্দ্ৰীয় বেংকাৰ। "
      "পৰীক্ষা: 'মাৰ্ক কাৰ্ণি ২০২৫ চনত কানাডাৰ প্ৰধানমন্ত্ৰী হয়।'"),
151: ("Ireland elected Catherine Connolly as its President in 2025, the independent candidate who won the count. "
      "Michael D. Higgins had held the office before, so the name here is Catherine Connolly. "
      "Check: 'Catherine Connolly was elected President of Ireland.'",
      "আয়াৰলেণ্ডে ২০২৫ চনত কেথেৰিন কন'লীক ৰাষ্ট্ৰপতি হিচাপে নিৰ্বাচিত কৰে, "
      "নিৰ্দলীয় প্ৰাৰ্থী। "
      "পৰীক্ষা: 'কেথেৰিন কন'লী আয়াৰলেণ্ডৰ ৰাষ্ট্ৰপতি নিৰ্বাচিত হয়।'"),
152: ("Sanae Takaichi took oath as the Prime Minister of Japan in October 2025, the first woman to hold the office. "
      "Shigeru Ishiba preceded her, so the name here is Sanae Takaichi. "
      "Check: 'Sanae Takaichi became the Prime Minister of Japan in October 2025.'",
      "চানায়ে টাকাইচিয়ে ২০২৫ চনৰ অক্টোবৰত জাপানৰ প্ৰধানমন্ত্ৰী হিচাপে শপত লয়, "
      "পদটো লোৱা প্ৰথম মহিলা। "
      "পৰীক্ষা: 'চানায়ে টাকাইচি ২০২৫ অক্টোবৰত জাপানৰ প্ৰধানমন্ত্ৰী হয়।'"),
153: ("Annalena Baerbock became the President of the 80th session of the United Nations General Assembly, the "
      "German diplomat elected to chair the session. A secretary general holds another office, so the name here is "
      "Annalena Baerbock. Check: 'Annalena Baerbock presided over the 80th UNGA session.'",
      "আন্নালেনা বেয়াৰবক ৰাষ্ট্ৰসংঘৰ সাধাৰণ পৰিষদৰ আশীতম অধিৱেশনৰ সভাপতি "
      "হন, অধিৱেশন চলাবলৈ নিৰ্বাচিত জাৰ্মান কূটনীতিবিদ। "
      "পৰীক্ষা: 'আন্নালেনা বেয়াৰবকে আশীতম ৰাষ্ট্ৰসংঘ অধিৱেশন চলায়।'"),
154: ("Mark Rutte is the Secretary General of the North Atlantic Treaty Organisation, the post he took in 2024 "
      "after Jens Stoltenberg. A military chair holds another title, so the name here is Mark Rutte. "
      "Check: 'Mark Rutte is the Secretary General of NATO.'",
      "মাৰ্ক ৰুট নেট'ৰ সাধাৰণ সম্পাদক, ২০২৪ চনত জেন্স ষ্ট'লটেনবাৰ্গৰ পিছত "
      "লোৱা পদ। "
      "পৰীক্ষা: 'মাৰ্ক ৰুট নেট'ৰ সাধাৰণ সম্পাদক।'"),
155: ("P. Harish became India's Permanent Representative to the United Nations in 2024, the diplomat posted at the "
      "New York mission. A high commissioner heads a Commonwealth mission instead, so the name here is P. Harish. "
      "Check: 'P. Harish became India's Permanent Representative to the UN in 2024.'",
      "পি. হৰিষ ২০২৪ চনত ৰাষ্ট্ৰসংঘত ভাৰতৰ স্থায়ী প্ৰতিনিধি হয়। "
      "পৰীক্ষা: 'পি. হৰিষ ২০২৪ চনত ৰাষ্ট্ৰসংঘত ভাৰতৰ স্থায়ী প্ৰতিনিধি হয়।'"),
156: ("Vinay Kwatra is serving as India's Ambassador to the United States, the post he took after serving as "
      "Foreign Secretary. Taranjit Sandhu held the embassy before him, so the name here is Vinay Kwatra. "
      "Check: 'Vinay Kwatra is India's Ambassador to the United States.'",
      "বিনয় কৌত্ৰ ভাৰতৰ আমেৰিকা দূত হিচাপে কাম কৰি আছে, বিদেশ সচিব হোৱাৰ পিছত "
      "লোৱা পদ। "
      "পৰীক্ষা: 'বিনয় কৌত্ৰ ভাৰতৰ আমেৰিকা দূত।'"),
157: ("T. V. Somanathan took charge as the Union Cabinet Secretary in 2024, the top civil servant who coordinates "
      "the ministries. A state chief secretary holds another post, so the name here is T. V. Somanathan. "
      "Check: 'T. V. Somanathan became the Cabinet Secretary in 2024.'",
      "টি. ভি. সোমনাথন ২০২৪ চনত কেন্দ্ৰীয় কেবিনেট সচিব হিচাপে দায়িত্ব লয়, "
      "মন্ত্ৰালয়সমূহ সমন্বয় কৰা শীৰ্ষ কৰ্মচাৰী। "
      "পৰীক্ষা: 'টি. ভি. সোমনাথন ২০২৪ চনত কেবিনেট সচিব হয়।'"),
158: ("Preeti Sudan is serving as the Chairman of the Union Public Service Commission, the body that conducts the "
      "civil services examination. The SSC recruits other staff instead, so the name here is Preeti Sudan. "
      "Check: 'Preeti Sudan chairs the UPSC.'",
      "প্ৰীতি চুদান ভাৰতীয় সংঘ লোকসেৱা আয়োগৰ অধ্যক্ষ হিচাপে কাম কৰি আছে, "
      "চিভিল চাৰ্ভিছ পৰীক্ষা লোৱা সংস্থা। "
      "পৰীক্ষা: 'প্ৰীতি চুদান ইউ.পি.এছ.চি.ৰ অধ্যক্ষ।'"),
159: ("Tushar Mehta was appointed the Solicitor General of India, the law officer who assists the government in "
      "court after the Attorney General. A state advocate general holds another post, so the name here is Tushar "
      "Mehta. Check: 'Tushar Mehta is the Solicitor General of India.'",
      "তুষাৰ মেহতা ভাৰতৰ ছলিচিটৰ জেনেৰেল হিচাপে নিযুক্ত হয়, মহাধিবক্তাৰ পিছত "
      "চৰকাৰক সহায় কৰা আইনী বিষয়া। "
      "পৰীক্ষা: 'তুষাৰ মেহতা ভাৰতৰ ছলিচিটৰ জেনেৰেল।'"),
160: ("R. Venkataramani currently holds the post of Attorney General for India, the government's senior-most law "
      "officer. The Solicitor General ranks below him, so the name here is R. Venkataramani. "
      "Check: 'R. Venkataramani is the Attorney General for India.'",
      "আৰ. ভেংকটৰমণি ভাৰতৰ মহাধিবক্তা পদত আছে, চৰকাৰৰ শীৰ্ষ আইনী বিষয়া। "
      "পৰীক্ষা: 'আৰ. ভেংকটৰমণি ভাৰতৰ মহাধিবক্তা।'"),
}
