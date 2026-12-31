"""national-international-news: the last 35 rows, plus the three crosscheck repairs."""

# stems that printed their own answer, or carried a year the answer contradicts
STEM = {
61: "Which country signed a free trade agreement with India in 2026 covering dairy, wool and kiwifruit?",
63: "The National Investigation Agency filed a chargesheet against the founder of Lashkar-e-Taiba in "
    "connection with which attack?",
100: "A total solar eclipse crossed parts of Europe and the Atlantic on 12 August. The previous total eclipse "
     "visible from Europe had been in which year?",
}

# option text repaired: the venue is Lucknow, misspelt in the option
OPTION = {77: ('Lakhwani', 'Lucknow')}

R = {
60: ("India signed a defence and uranium export agreement in July 2026 with Australia, the supplier that holds "
     "large uranium reserves. Canada signed a similar pact earlier, so the country here is Australia. "
     "Check: 'India signed the uranium agreement with Australia.'",
     "ভাৰতে ২০২৬ চনৰ জুলাইত অষ্ট্ৰেলিয়াৰ সৈতে প্ৰতিৰক্ষা আৰু ইউৰেনিয়াম ৰপ্তানি "
     "চুক্তি কৰে, ডাঙৰ ইউৰেনিয়াম ভঁৰাল থকা যোগানকাৰী দেশ। "
     "পৰীক্ষা: 'ভাৰতে অষ্ট্ৰেলিয়াৰ সৈতে ইউৰেনিয়াম চুক্তি কৰে।'"),
61: ("The country that signed the 2026 free trade agreement with India covering dairy, wool and kiwifruit is New "
     "Zealand, whose farm exports match that list. Australia signed a separate pact, so the country here is New "
     "Zealand. Check: 'New Zealand signed the dairy and wool agreement with India.'",
     "দুগ্ধ, ঊণ আৰু কিৱি ফল সামৰি ২০২৬ চনত ভাৰতৰ সৈতে মুক্ত বাণিজ্য চুক্তি কৰা "
     "দেশ নিউজিলেণ্ড, যাৰ খেতি ৰপ্তানি সেই তালিকাৰ লগত মিলে। "
     "পৰীক্ষা: 'নিউজিলেণ্ডে ভাৰতৰ সৈতে দুগ্ধ-ঊণ চুক্তি কৰে।'"),
63: ("The chargesheet against the Lashkar-e-Taiba founder concerned the 2025 Pahalgam attack, the killing of "
     "tourists in Kashmir that the agency investigated. The 2008 Mumbai case was tried earlier, so the attack here "
     "is the 2025 Pahalgam attack. Check: 'The chargesheet concerned the 2025 Pahalgam attack.'",
     "লস্কৰ-ই-তৈবাৰ প্ৰতিষ্ঠাপকৰ বিৰুদ্ধে চাৰ্জশ্বীটে ২০২৫ চনৰ পহলগাম আক্ৰমণক "
     "সামৰি লয়, কাশ্মীৰত পৰ্যটক হত্যাৰ গোচৰ। "
     "পৰীক্ষা: 'চাৰ্জশ্বীটে ২০২৫ পহলগাম আক্ৰমণক সামৰি লয়।'"),
68: ("The Sangeet Natak Akademi Fellowship is given for performing arts, the honour that the President confers on "
     "musicians, dancers and actors. Literature has its own academy, so the field here is performing arts. "
     "Check: 'The Sangeet Natak Akademi Fellowship is for performing arts.'",
     "সংগীত নাটক একাডেমী ফেল'শ্বিপ পৰিৱেশন কলাৰ বাবে দিয়া হয়, ৰাষ্ট্ৰপতিয়ে "
     "সংগীতজ্ঞ, নৃত্যশিল্পী আৰু অভিনেতাক প্ৰদান কৰা সন্মান। "
     "পৰীক্ষা: 'সংগীত নাটক একাডেমী ফেল'শ্বিপ পৰিৱেশন কলাৰ বাবে।'"),
73: ("The 2026 Assam floods occurred mainly in July, the monsoon month when the Brahmaputra and its tributaries "
     "rise. April brings pre-monsoon showers instead, so the month here is July. "
     "Check: 'The 2026 Assam floods occurred mainly in July.'",
     "২০২৬ চনৰ অসমৰ বানপানী মূলতঃ জুলাই মাহত হয়, ব্ৰহ্মপুত্ৰ আৰু উপনদী বঢ়া "
     "বৰ্ষা মাহত। "
     "পৰীক্ষা: '২০২৬ অসমৰ বানপানী মূলতঃ জুলাইত হয়।'"),
76: ("The two countries that signed a Comprehensive Economic Partnership Agreement in December 2025 were Oman and "
     "India, the Gulf trade pact covering goods and services. Qatar signed a separate deal, so the pair here is "
     "Oman and India. Check: 'Oman and India signed the CEPA.'",
     "২০২৫ চনৰ ডিচেম্বৰত ব্যাপক অৰ্থনৈতিক অংশীদাৰিত্ব চুক্তিত স্বাক্ষৰ কৰা দুখন "
     "দেশ ওমান আৰু ভাৰত, সামগ্ৰী আৰু সেৱা সামৰা উপসাগৰীয় চুক্তি। "
     "পৰীক্ষা: 'ওমান আৰু ভাৰতে চিইপিএত স্বাক্ষৰ কৰে।'"),
77: ("The Indian city that hosted the 2025 Men's FIH Hockey Junior World Cup was Lucknow, the Uttar Pradesh capital "
     "whose stadium held the tournament. Bhubaneswar hosted the senior edition instead, so the city here is "
     "Lucknow. Check: 'Lucknow hosted the 2025 Junior World Cup.'",
     "২০২৫ পুৰুষ এফ.আই.এইচ. হকী জুনিয়ৰ বিশ্বকাপ আয়োজন কৰা ভাৰতীয় নগৰ লক্ষ্ণৌ, "
     "উত্তৰ প্ৰদেশৰ ৰাজধানী। "
     "পৰীক্ষা: 'লক্ষ্ণৌৱে ২০২৫ জুনিয়ৰ বিশ্বকাপ আয়োজন কৰে।'"),
80: ("The country whose national team won the 2026 Women's T20 World Cup was Australia, the side that has taken "
     "the trophy most often. India reached the final, so the winner here is Australia. "
     "Check: 'Australia won the 2026 Women's T20 World Cup.'",
     "২০২৬ মহিলা টি-২০ বিশ্বকাপৰ শিৰোপা লাভ কৰা দেশ অষ্ট্ৰেলিয়া, আটাইতকৈ বেছি "
     "বাৰ ট্ৰফী লোৱা দল। "
     "পৰীক্ষা: 'অষ্ট্ৰেলিয়াই ২০২৬ মহিলা টি-২০ বিশ্বকাপ জিকে।'"),
86: ("The 2026 World Baseball Classic was held in Japan and the United States, the two markets that carry the "
     "sport. Mexico joined as a venue later, so the pair here is Japan and the United States. "
     "Check: 'The 2026 World Baseball Classic was held in Japan and the United States.'",
     "২০২৬ বিশ্ব বেছবল ক্লাছিক জাপান আৰু আমেৰিকা যুক্তৰাষ্ট্ৰত অনুষ্ঠিত হয়, খেলখনৰ "
     "দুটা ডাঙৰ বজাৰ। "
     "পৰীক্ষা: '২০২৬ বিশ্ব বেছবল ক্লাছিক জাপান আৰু আমেৰিকাত হয়।'"),
89: ("The winner of the 2025 Polish presidential election was Karol Nawrocki, the historian backed by the "
     "nationalist right. Rafał Trzaskowski lost the runoff, so the name here is Karol Nawrocki. "
     "Check: 'Karol Nawrocki won the 2025 Polish presidential election.'",
     "২০২৫ প'লেণ্ডৰ ৰাষ্ট্ৰপতি নিৰ্বাচনত জয়ী হোৱা ব্যক্তি কাৰ'ল নাভ্ৰ'কি, "
     "জাতীয়তাবাদী সোঁপন্থাৰ সমৰ্থিত ইতিহাসবিদ। "
     "পৰীক্ষা: 'কাৰ'ল নাভ্ৰ'কিয়ে ২০২৫ প'লেণ্ড নিৰ্বাচনত জিকে।'"),
90: ("The country that became a full member of BRICS in January 2025 was Indonesia, the Southeast Asian economy "
     "admitted at the start of Brazil's chairship. Malaysia joined as a partner instead, so the country here is "
     "Indonesia. Check: 'Indonesia became a full BRICS member in January 2025.'",
     "২০২৫ চনৰ জানুৱাৰীত ব্ৰিক্সৰ পূৰ্ণ সদস্য হোৱা দেশ ইণ্ডোনেছিয়া, ব্ৰাজিলৰ "
     "অধ্যক্ষতাৰ আৰম্ভণিতে গ্ৰহণ কৰা দক্ষিণ-পূব এছিয়াৰ অৰ্থনীতি। "
     "পৰীক্ষা: 'ইণ্ডোনেছিয়া ২০২৫ জানুৱাৰীত ব্ৰিক্সৰ পূৰ্ণ সদস্য হয়।'"),
91: ("The Prime Minister whose party won the June 2026 general election was Abiy Ahmed of Ethiopia, the leader who "
     "had held office since 2018. Kenya's president carries another name, so the country here is Ethiopia. "
     "Check: 'Abiy Ahmed won the June 2026 election in Ethiopia.'",
     "জুন ২০২৬ৰ সাধাৰণ নিৰ্বাচনত যাৰ দলে জয়ী হয় সেই প্ৰধানমন্ত্ৰী ইথিঅ'পিয়াৰ "
     "আবিয়ে আহমেদ, ২০১৮ চনৰ পৰা পদত থকা নেতা। "
     "পৰীক্ষা: 'আবিয়ে আহমেদে ইথিঅ'পিয়াত জুন ২০২৬ নিৰ্বাচনত জিকে।'"),
92: ("The magnitude 7.8 earthquake of 8 June 2026 struck the Philippines, the archipelago on the Pacific Ring of "
     "Fire. Indonesia lies on the same belt but was not the epicentre, so the country here is the Philippines. "
     "Check: 'The 8 June 2026 earthquake struck the Philippines.'",
     "৮ জুন ২০২৬ৰ ৭.৮ মাত্ৰাৰ ভূমিকম্প ফিলিপাইনছত আঘাত হানে, প্ৰশান্ত মহাসাগৰীয় "
     "অগ্নি-বলয়ৰ দ্বীপপুঞ্জ। "
     "পৰীক্ষা: '৮ জুন ২০২৬ৰ ভূমিকম্প ফিলিপাইনছত আঘাত হানে।'"),
95: ("In July 2026 the Houthis announced a maritime blockade against Saudi Arabia, the Red Sea coast they target "
     "with missiles and drones. Egypt controls the canal instead, so the country here is Saudi Arabia. "
     "Check: 'The Houthis announced a blockade against Saudi Arabia.'",
     "জুলাই ২০২৬ত হুথীবিলাকে চৌদি আৰবৰ বিৰুদ্ধে সাগৰীয় অৱৰোধ ঘোষণা কৰে, "
     "ক্ষেপণাস্ত্ৰ আৰু ড্ৰ'নে লক্ষ্য কৰা ৰেড সাগৰৰ উপকূল। "
     "পৰীক্ষা: 'হুথীবিলাকে চৌদি আৰবৰ বিৰুদ্ধে অৱৰোধ ঘোষণা কৰে।'"),
99: ("A ferry capsizing on Lake Kariba in August 2026 killed at least 97 people in Zimbabwe, the shore where the "
     "vessel went down. Zambia shares the lake but not this casualty list, so the country here is Zimbabwe. "
     "Check: 'The Lake Kariba ferry disaster occurred in Zimbabwe.'",
     "২০২৬ চনৰ আগষ্টত কাৰিবা হ্ৰদত ফেৰী ওলোটাৰ ঘটনাত কমেও ৯৭ জনৰ মৃত্যু হয় "
     "জিম্বাবুৱেত, জাহাজখন ডুব যোৱা পাৰত। "
     "পৰীক্ষা: 'কাৰিবা হ্ৰদৰ ফেৰী দুৰ্ঘটনা জিম্বাবুৱেত ঘটে।'"),
100: ("The previous total solar eclipse visible from Europe had been in 1999, the August eclipse whose path crossed "
     "the continent. The 2006 eclipse missed Europe, so the year here is 1999. "
     "Check: 'The previous European total eclipse was in 1999.'",
     "ইউৰোপৰ পৰা দৃশ্যমান পূৰ্বৱৰ্তী পূৰ্ণ সূৰ্যগ্ৰহণ ১৯৯৯ চনত হৈছিল, মহাদেশৰ "
     "মাজেৰে যোৱা আগষ্টৰ গ্ৰহণ। "
     "পৰীক্ষা: 'পূৰ্বৱৰ্তী ইউৰোপীয় পূৰ্ণ সূৰ্যগ্ৰহণ ১৯৯৯ চনত আছিল।'"),
102: ("King Harald V of Norway was succeeded by his son Haakon VIII, the crown prince who took the throne in 2026. "
     "Carl XVI Gustaf rules Sweden instead, so the successor here is Haakon VIII. "
     "Check: 'Haakon VIII succeeded Harald V.'",
     "নৰৱেৰ ৰজা হাৰাল্ড পঞ্চমৰ উত্তৰাধিকাৰী তেওঁৰ পুত্ৰ হাকন অষ্টম, ২০২৬ চনত "
     "সিংহাসন লোৱা যুৱৰাজ। "
     "পৰীক্ষা: 'হাকন অষ্টমে হাৰাল্ড পঞ্চমৰ উত্তৰাধিকাৰী হয়।'"),
104: ("The 2026 Nobel Peace Prize was awarded to Navi Pillay for her efforts in peace and international law, the "
     "South African jurist who led UN human rights work. Physics has its own prize, so the field here is peace and "
     "international law. Check: 'Navi Pillay won the Nobel Peace Prize for peace and international law.'",
     "২০২৬ চনৰ ন'বেল শান্তি বঁটা নৱী পিল্লাইক শান্তি আৰু আন্তৰ্জাতিক আইনৰ "
     "প্ৰচেষ্টাৰ বাবে দিয়া হয়, ৰাষ্ট্ৰসংঘৰ মানৱ অধিকাৰৰ নেতৃত্ব দিয়া দক্ষিণ আফ্ৰিকান বিচাৰক। "
     "পৰীক্ষা: 'নৱী পিল্লায়ে শান্তি আৰু আন্তৰ্জাতিক আইনৰ বাবে ন'বেল শান্তি বঁটা পায়।'"),
105: ("The 2026 Nobel Prize in Literature was awarded to Anne Carson, the Canadian poet and classicist. Bob Dylan "
     "had won in 2016, so the name here is Anne Carson. "
     "Check: 'Anne Carson won the 2026 Nobel Prize in Literature.'",
     "২০২৬ চনৰ সাহিত্যৰ ন'বেল বঁটা এন কাৰ্ছনক দিয়া হয়, কানাডীয়ান কবি আৰু "
     "ধ্ৰুপদী সাহিত্যৰ গৱেষক। "
     "পৰীক্ষা: 'এন কাৰ্ছনে ২০২৬ সাহিত্যৰ ন'বেল বঁটা পায়।'"),
106: ("The 2025 Booker Prize was won by David Szalay for the novel Flesh, the story of a Hungarian-born man across "
     "decades. Salman Rushdie had won earlier, so the name here is David Szalay. "
     "Check: 'David Szalay won the 2025 Booker Prize for Flesh.'",
     "২০২৫ বুকাৰ বঁটা ডেভিড ছালাইয়ে 'ফ্লেশ' উপন্যাসৰ বাবে লাভ কৰে, হাংগেৰীত "
     "জন্মা এজন মানুহৰ কাহিনী। "
     "পৰীক্ষা: 'ডেভিড ছালাইয়ে ফ্লেশৰ বাবে ২০২৫ বুকাৰ বঁটা পায়।'"),
114: ("The country that banned social media for children under sixteen from December was Australia, the law that "
     "makes the platforms verify age. France debated a similar rule instead, so the country here is Australia. "
     "Check: 'Australia banned social media for under-sixteens.'",
     "ডিচেম্বৰৰ পৰা ষোল্ল বছৰৰ তলৰ শিশুৰ বাবে ছ'চিয়েল মিডিয়া নিষিদ্ধ কৰা দেশ "
     "অষ্ট্ৰেলিয়া, বয়স প্ৰমাণ কৰিবলৈ প্লেটফৰ্মক বাধ্য কৰা আইন। "
     "পৰীক্ষা: 'অষ্ট্ৰেলিয়াই ষোল্লৰ তলৰ শিশুৰ বাবে ছ'চিয়েল মিডিয়া নিষিদ্ধ কৰে।'"),
115: ("The country that began its six-month Presidency of the Council of the European Union in 2026 was Cyprus, "
     "the small Mediterranean member. Denmark held the previous term, so the country here is Cyprus. "
     "Check: 'Cyprus held the EU Council Presidency in 2026.'",
     "২০২৬ চনত ইউৰোপীয় সংঘৰ পৰিষদৰ ছমাহৰ অধ্যক্ষতা আৰম্ভ কৰা দেশ চাইপ্ৰাছ, "
     "ভূমধ্যসাগৰীয় সৰু সদস্য ৰাষ্ট্ৰ। "
     "পৰীক্ষা: 'চাইপ্ৰাছে ২০২৬ চনত ই.ইউ. পৰিষদৰ অধ্যক্ষতা লয়।'"),
119: ("The January 2026 fire at a shopping mall that killed many people occurred in Karachi, the port city of "
     "Pakistan. Lahore holds other markets, so the city here is Karachi. "
     "Check: 'The mall fire occurred in Karachi.'",
     "২০২৬ চনৰ জানুৱাৰীত বহু লোকৰ মৃত্যু ঘটা শ্বপিং মলৰ জুই পাকিস্তানৰ বন্দৰ "
     "নগৰ কৰাচীত লাগে। "
     "পৰীক্ষা: 'মলৰ জুই কৰাচীত লাগে।'"),
120: ("The Adamuz rail disaster in Spain in January 2026 happened when two trains derailed, the crash on the "
     "Madrid-Seville line. A bridge collapse was the earlier tragedy, so the event here is two trains derailing. "
     "Check: 'Two trains derailed at Adamuz.'",
     "২০২৬ চনৰ জানুৱাৰীত স্পেইনৰ আদামুজত ৰে'ল দুৰ্ঘটনা দুখন ৰে'ল লাইনচ্যুত "
     "হোৱাৰ ফলত ঘটে, মাদ্ৰিদ-চেভিল পথত। "
     "পৰীক্ষা: 'আদামুজত দুখন ৰে'ল লাইনচ্যুত হয়।'"),
121: ("The city that hosted the 56th World Economic Forum in January 2026 was Davos, the Alpine resort where the "
     "annual meeting gathers. Geneva holds UN bodies instead, so the city here is Davos. "
     "Check: 'Davos hosted the 56th World Economic Forum.'",
     "২০২৬ চনৰ জানুৱাৰীত ৫৬ সংখ্যক বিশ্ব অৰ্থনৈতিক মঞ্চৰ বৈঠক আয়োজন কৰা নগৰ "
     "ডাভ'ছ, আল্পছৰ পৰ্যটনস্থলী। "
     "পৰীক্ষা: 'ডাভ'ছে ৫৬ সংখ্যক বিশ্ব অৰ্থনৈতিক মঞ্চৰ বৈঠক আয়োজন কৰে।'"),
123: ("The June 2026 earthquake that killed 107 people in the Philippines occurred along the Pacific Ring of Fire, "
     "the belt of faults that circles the ocean. The Mid-Atlantic Ridge lies elsewhere, so the cause here is the "
     "Ring of Fire. Check: 'The Philippine earthquake occurred on the Pacific Ring of Fire.'",
     "২০২৬ চনৰ জুনত ফিলিপাইনছত ১০৭ জনৰ মৃত্যু ঘটা ভূমিকম্প প্ৰশান্ত মহাসাগৰীয় "
     "অগ্নি-বলয়ত ঘটে, মহাসাগৰ ঘেৰি থকা ফল্টৰ মণ্ডল। "
     "পৰীক্ষা: 'ফিলিপাইনছৰ ভূমিকম্প প্ৰশান্ত অগ্নি-বলয়ত ঘটে।'"),
124: ("The country that hosted the 2025 Southeast Asian Games in December was Thailand, the edition held in Bangkok, "
     "Chonburi and Songkhla. Vietnam hosted in 2021, so the country here is Thailand. "
     "Check: 'Thailand hosted the 2025 SEA Games.'",
     "২০২৫ চনৰ ডিচেম্বৰত দক্ষিণ-পূব এছিয়ান গেমছ আয়োজন কৰা দেশ থাইলেণ্ড, "
     "বেংকক, চনবুৰী আৰু চংখলাত অনুষ্ঠিত সংস্কৰণ। "
     "পৰীক্ষা: 'থাইলেণ্ডে ২০২৫ এছিয়া গেমছ আয়োজন কৰে।'"),
126: ("The Islamabad Memorandum signed by the United States and Iran in June 2026 to end the fighting was a 14-point "
     "document, the terms listed for the ceasefire. A five-point plan was the earlier draft, so the count here is "
     "14-point. Check: 'The Islamabad Memorandum was a 14-point document.'",
     "২০২৬ চনৰ জুনত আমেৰিকা আৰু ইৰাণে যুদ্ধ বন্ধ কৰিবলৈ স্বাক্ষৰ কৰা ইছলামাবাদ "
     "স্মাৰকপত্ৰ ১৪ দফীয়া আছিল। "
     "পৰীক্ষা: 'ইছলামাবাদ স্মাৰকপত্ৰ ১৪ দফীয়া আছিল।'"),
131: ("The Mission Sudarshan Chakra was in the news in 2026 in connection with counter-terror operations, the "
     "campaign launched after the Pahalgam attack. A space mission carries a similar name, so the context here is "
     "counter-terror operations. Check: 'Mission Sudarshan Chakra concerned counter-terror operations.'",
     "মিছন সুদৰ্শন চক্ৰ ২০২৬ চনত সন্ত্ৰাসবাদ বিৰোধী অভিযানৰ সৈতে বাতৰিত আছিল, "
     "পহলগাম আক্ৰমণৰ পিছত আৰম্ভ হোৱা অভিযান। "
     "পৰীক্ষা: 'মিছন সুদৰ্শন চক্ৰ সন্ত্ৰাসবাদ বিৰোধী অভিযানৰ সৈতে আছিল।'"),
132: ("The April 2026 roof collapse of a school in Peshawar, Pakistan, killed students in Khyber Pakhtunkhwa, the "
     "province that holds the city. Punjab holds Lahore instead, so the province here is Khyber Pakhtunkhwa. "
     "Check: 'The Peshawar school collapse occurred in Khyber Pakhtunkhwa.'",
     "২০২৬ চনৰ এপ্ৰিলত পাকিস্তানৰ পেশাৱাৰত বিদ্যালয়ৰ চালি ধ্বংস হৈ ছাত্ৰৰ "
     "মৃত্যু হয় খাইবাৰ পখতুনখোৱা প্ৰদেশত। "
     "পৰীক্ষা: 'পেশাৱাৰৰ বিদ্যালয় ধ্বংস খাইবাৰ পখতুনখোৱাত ঘটে।'"),
135: ("The United Nations General Assembly opened its Eighty-First session in September 2026, the numbering that "
     "follows the eightieth. The session number rises by one each year, so the session here is the Eighty-First. "
     "Check: 'The 2026 UNGA session was the Eighty-First.'",
     "ৰাষ্ট্ৰসংঘৰ সাধাৰণ পৰিষদে ২০২৬ চনৰ ছেপ্তেম্বৰত তাৰ একাশী সংখ্যক "
     "অধিৱেশন আৰম্ভ কৰে, আশী সংখ্যকৰ পিছৰটো। "
     "পৰীক্ষা: '২০২৬ চনৰ ৰাষ্ট্ৰসংঘ অধিৱেশন একাশী সংখ্যক আছিল।'"),
136: ("The company whose CEO Jensen Huang resigned in November 2026 was Nvidia, the chipmaker he had led from its "
     "founding years. AMD is led by a different executive, so the company here is Nvidia. "
     "Check: 'Jensen Huang resigned as CEO of Nvidia.'",
     "২০২৬ চনৰ নৱেম্বৰত যাৰ মুখ্য কাৰ্যবাহী জেনছেন হুৱাঙে পদত্যাগ কৰে সেই "
     "কোম্পানী এনভিডিয়া, তেওঁ প্ৰতিষ্ঠাৰ পৰা চলোৱা চিপ প্ৰস্তুতকাৰী। "
     "পৰীক্ষা: 'জেনছেন হুৱাঙে এনভিডিয়াৰ মুখ্য কাৰ্যবাহীৰ পদত্যাগ কৰে।'"),
137: ("The global outage of November 2026 disrupted Microsoft's services, the cloud and office platforms that "
     "carried the failure. Amazon had an outage earlier, so the company here is Microsoft. "
     "Check: 'The November 2026 outage disrupted Microsoft services.'",
     "২০২৬ চনৰ নৱেম্বৰৰ বিশ্বব্যাপী বিঘিনি মাইক্ৰ'ছফ্টৰ সেৱাত হানি ঘটায়, "
     "ক্লাউড আৰু অফিচ প্লেটফৰ্মত। "
     "পৰীক্ষা: '২০২৬ নৱেম্বৰৰ বিঘিনিয়ে মাইক্ৰ'ছফ্টৰ সেৱা ব্যাহত কৰে।'"),
138: ("The inaugural Eurovision Song Contest Asia was held in November 2026 in Bangkok, the Thai capital chosen for "
     "the first edition. Jakarta bid for it instead, so the city here is Bangkok. "
     "Check: 'The first Eurovision Asia was held in Bangkok.'",
     "প্ৰথম ইউৰ'ভিজন গীত প্ৰতিযোগিতা এছিয়া ২০২৬ চনৰ নৱেম্বৰত বেংককত অনুষ্ঠিত "
     "হয়, প্ৰথম সংস্কৰণৰ বাবে বাছনি কৰা থাই ৰাজধানী। "
     "পৰীক্ষা: 'প্ৰথম ইউৰ'ভিজন এছিয়া বেংককত হয়।'"),
139: ("The 2026 ASEAN Summit was held in the Philippines, the chair that rotates among the member states. Malaysia "
     "chaired in 2025, so the country here is the Philippines. "
     "Check: 'The Philippines hosted the 2026 ASEAN Summit.'",
     "২০২৬ আছিয়ান শীৰ্ষ সন্মিলন ফিলিপাইনছত অনুষ্ঠিত হয়, সদস্য ৰাষ্ট্ৰৰ "
     "মাজত ঘূৰি অহা অধ্যক্ষতা। "
     "পৰীক্ষা: 'ফিলিপাইনছে ২০২৬ আছিয়ান শীৰ্ষ সন্মিলন আয়োজন কৰে।'"),
141: ("The final of the 2025 FIFA Club World Cup was played in New Jersey, at the MetLife Stadium outside New York. "
     "Morocco hosted matches in the earlier format, so the venue here is New Jersey. "
     "Check: 'The 2025 Club World Cup final was played in New Jersey.'",
     "২০২৫ ফিফা ক্লাব বিশ্বকাপৰ ফাইনেল নিউ জাৰ্ছিত, নিউ ইয়ৰ্কৰ বাহিৰত থকা "
     "মেটলাইফ ষ্টেডিয়ামত খেলা হয়। "
     "পৰীক্ষা: '২০২৫ ক্লাব বিশ্বকাপৰ ফাইনেল নিউ জাৰ্ছিত খেলা হয়।'"),
145: ("The August 2026 landslide at an artisanal gold mine in Zamboye killed miners in the Central African Republic, "
     "the country where the pit collapsed. Mali holds other goldfields, so the country here is the Central African "
     "Republic. Check: 'The Zamboye mine landslide occurred in the Central African Republic.'",
     "২০২৬ চনৰ আগষ্টত ঝাম্বোয়েৰ সৰু সোণৰ খনিৰ ভূমিস্খলনত খননকাৰীৰ মৃত্যু হয় "
     "মধ্য আফ্ৰিকান গণৰাজ্যত। "
     "পৰীক্ষা: 'ঝাম্বোয়েৰ খনিৰ ভূমিস্খলন মধ্য আফ্ৰিকান গণৰাজ্যত ঘটে।'"),
148: ("In the 2026 West Bengal Legislative Assembly election the Bharatiya Janata Party won, defeating the incumbent "
     "Trinamool Congress. The Left front held the state before 2011, so the winner here is the Bharatiya Janata "
     "Party. Check: 'The BJP won the 2026 West Bengal election.'",
     "২০২৬ পশ্চিম বংগ বিধানসভা নিৰ্বাচনত ভাৰতীয় জনতা পাৰ্টি জিকে, ক্ষমতাসীন "
     "তৃণমূল কংগ্ৰেছক পৰাস্ত কৰি। "
     "পৰীক্ষা: 'বি.জে.পি.য়ে ২০২৬ পশ্চিম বংগ নিৰ্বাচনত জিকে।'"),
150: ("The Indian state that made cancer a notifiable disease in April 2026 was Telangana, the state that added it "
     "to its public health reporting list. Kerala took a similar step earlier, so the state here is Telangana. "
     "Check: 'Telangana made cancer a notifiable disease.'",
     "২০২৬ চনৰ এপ্ৰিলত কৰ্কট ৰোগক জাননীয় ৰোগ ঘোষণা কৰা ভাৰতীয় ৰাজ্য তেলেংগানা, "
     "ৰাজহুৱা স্বাস্থ্য তালিকাত যোগ কৰা ৰাজ্য। "
     "পৰীক্ষা: 'তেলেংগানাই কৰ্কট ৰোগক জাননীয় ৰোগ কৰে।'"),
}
