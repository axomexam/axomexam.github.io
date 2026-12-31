"""appointments-obituaries rows 66-119: the obituary pages, first half."""

# row 119 printed its own answer, "Assam", in the stem
STEM = {119: "Siddique Ahmed, the MLA who passed away in September 2026, represented a seat in which state?"}

R = {
66: ("King Harald V, who passed away in August 2026, was the monarch of Norway, the throne he held from 1991. "
     "Sweden's king carries another name, so the country here is Norway. "
     "Check: 'Harald V was the monarch of Norway.'",
     "২০২৬ চনৰ আগষ্টত প্ৰয়াত ৰজা হাৰাল্ড পঞ্চম নৰৱেৰ ৰজা আছিল, ১৯৯১ চনৰ পৰা "
     "সিংহাসনত। ছুইডেনৰ ৰজাৰ নাম বেলেগ। "
     "পৰীক্ষা: 'হাৰাল্ড পঞ্চম নৰৱেৰ ৰজা আছিল।'"),
68: ("Yasuo Fukuda, who passed away in October 2026, was a former Prime Minister of Japan, the office he held in "
     "2007-08. His father Takeo Fukuda had also governed, so the country here is Japan. "
     "Check: 'Yasuo Fukuda was a former Prime Minister of Japan.'",
     "২০২৬ চনৰ অক্টোবৰত প্ৰয়াত য়াছুও ফুকুদা জাপানৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল, "
     "২০০৭-০৮ চনত পদত। "
     "পৰীক্ষা: 'য়াছুও ফুকুদা জাপানৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল।'"),
69: ("Édouard Balladur, who passed away in August 2026, was a former Prime Minister of France, the office he held "
     "in 1993-95 under François Mitterrand. A president's title is different, so the country here is France. "
     "Check: 'Édouard Balladur was a former Prime Minister of France.'",
     "২০২৬ চনৰ আগষ্টত প্ৰয়াত এডুৱাৰ্ড বালাদুৰ ফ্ৰান্সৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল, "
     "১৯৯৩-৯৫ চনত পদত। "
     "পৰীক্ষা: 'এডুৱাৰ্ড বালাদুৰ ফ্ৰান্সৰ প্ৰাক্তন প্ৰধানমন্ত্ৰী আছিল।'"),
71: ("Hideki Shirakawa, who passed away in August 2026, won the Nobel Prize in Chemistry for conductive polymers, "
     "the plastics that carry current. Physics was awarded to another discovery that year, so the prize here is "
     "Chemistry. Check: 'Hideki Shirakawa won the Nobel Prize in Chemistry.'",
     "২০২৬ চনৰ আগষ্টত প্ৰয়াত হিডেকি শিৰাকাৱাই পৰিবাহী পলিমাৰৰ বাবে ৰসায়ন "
     "বিজ্ঞানৰ ন'বেল বঁটা লাভ কৰিছিল। "
     "পৰীক্ষা: 'হিডেকি শিৰাকাৱাই ৰসায়ন বিজ্ঞানৰ ন'বেল বঁটা পাইছিল।'"),
80: ("Ornella Vanoni, who passed away in November 2025, was an Italian singer, the voice behind decades of Italian "
     "pop. France produced other chanson singers, so the country here is Italy. "
     "Check: 'Ornella Vanoni was an Italian singer.'",
     "২০২৫ চনৰ নৱেম্বৰত প্ৰয়াত অৰ্নেলা ভান'নী ইটালীয়ান গায়িকা আছিল, দশকজুৰি "
     "ইটালীয়ান পপৰ কণ্ঠ। "
     "পৰীক্ষা: 'অৰ্নেলা ভান'নী ইটালীয়ান গায়িকা আছিল।'"),
81: ("Mario Adorf, who passed away in April 2026, was a veteran German actor, known for films such as The Tin Drum. "
     "Austria produced other actors of that generation, so the country here is Germany. "
     "Check: 'Mario Adorf was a German actor.'",
     "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত মাৰিঅ' এডৰ্ফ জাৰ্মান অভিনেতা আছিল, 'দ্য টিন ড্ৰাম' "
     "ছবিৰ বাবে জনাজাত। "
     "পৰীক্ষা: 'মাৰিঅ' এডৰ্ফ জাৰ্মান অভিনেতা আছিল।'"),
82: ("Mircea Lucescu, who passed away in April 2026, was an association football manager, the coach who won titles "
     "in Romania, Ukraine and Turkey. Cricket has other coaches, so the sport here is football. "
     "Check: 'Mircea Lucescu was a football manager.'",
     "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত মিৰ্চিয়া লুচেছ্কু ফুটবল পৰিচালক আছিল, ৰোমানিয়া, "
     "ইউক্ৰেইন আৰু তুৰ্কীত খিতাপ জয় কৰা প্ৰশিক্ষক। "
     "পৰীক্ষা: 'মিৰ্চিয়া লুচেছ্কু ফুটবল পৰিচালক আছিল।'"),
83: ("José Santamaría, who passed away in April 2026, was a legendary footballer of Uruguay, the defender who also "
     "played for Spain and Real Madrid. Argentina produced other defenders, so the country here is Uruguay. "
     "Check: 'José Santamaría was a Uruguayan footballer.'",
     "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত হ'জে চাণ্টামাৰিয়া উৰুগুৱেৰ কিংবদন্তি ফুটবলাৰ আছিল, "
     "স্পেইন আৰু ৰিয়েল মাদ্ৰিদতো খেলা ডিফেণ্ডাৰ। "
     "পৰীক্ষা: 'হ'জে চাণ্টামাৰিয়া উৰুগুৱেৰ ফুটবলাৰ আছিল।'"),
84: ("Nikita Simonyan, who passed away in November 2025, was a football legend of the Soviet Union, the striker who "
     "played for Spartak Moscow. Ice hockey carries other names, so the sport here is football. "
     "Check: 'Nikita Simonyan was a footballer.'",
     "২০২৫ চনৰ নৱেম্বৰত প্ৰয়াত নিকিতা চিম'নিয়ান ছ'ভিয়েট সংঘৰ ফুটবল "
     "কিংবদন্তি আছিল, স্পাৰ্টাক মস্ক'ৰ ষ্ট্ৰাইকাৰ। "
     "পৰীক্ষা: 'নিকিতা চিম'নিয়ান ফুটবলাৰ আছিল।'"),
85: ("Lorenzo Buffon, who passed away in November 2025, was a goalkeeper, the Italian who kept goal for AC Milan "
     "and the national side. A striker's role is different, so the position here is goalkeeper. "
     "Check: 'Lorenzo Buffon was a goalkeeper.'",
     "২০২৫ চনৰ নৱেম্বৰত প্ৰয়াত ল'ৰেঞ্জ' বুফন গ'লকীপাৰ আছিল, এ.চি. মিলান আৰু "
     "জাতীয় দলৰ বাবে গ'ল ৰখা ইটালীয়ান। "
     "পৰীক্ষা: 'ল'ৰেঞ্জ' বুফন গ'লকীপাৰ আছিল।'"),
86: ("Steve Clark, who passed away in April 2026, was a three-time Olympian in swimming, the American who swam the "
     "freestyle relays. Diving is scored differently, so the sport here is swimming. "
     "Check: 'Steve Clark was a swimmer.'",
     "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত ষ্টিভ ক্লাৰ্ক সাঁতোৰৰ তিনিবাৰৰ অলিম্পিয়ান আছিল, "
     "আমেৰিকান ফ্ৰীষ্টাইল ৰিলে সাঁতোৰা। "
     "পৰীক্ষা: 'ষ্টিভ ক্লাৰ্ক সাঁতোৰবিদ আছিল।'"),
87: ("Moya Brennan, who passed away in April 2026, was the lead singer of Clannad, the Irish group that blended "
     "Gaelic song with modern arrangement. The Chieftains played instruments instead, so the band here is Clannad. "
     "Check: 'Moya Brennan led the band Clannad.'",
     "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত ময়া ব্ৰেনান ক্লেনাড গোটৰ মূল গায়িকা আছিল, গেলিক "
     "গীত আৰু আধুনিক সংগীত মিলোৱা আইৰিছ দল। "
     "পৰীক্ষা: 'ময়া ব্ৰেনানে ক্লেনাড দল চলাইছিল।'"),
88: ("Davey Lopes, who passed away in April 2026, was a star player of baseball, the second baseman of the Los "
     "Angeles Dodgers. Basketball courts carry other names, so the sport here is baseball. "
     "Check: 'Davey Lopes was a baseball player.'",
     "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত ডেভি ল'পেছ বেছবলৰ তাৰকা খেলুৱৈ আছিল, লছ এঞ্জেলছ "
     "ডজাৰ্ছৰ দ্বিতীয় বেছমেন। "
     "পৰীক্ষা: 'ডেভি ল'পেছ বেছবল খেলুৱৈ আছিল।'"),
89: ("Christopher Sims, who passed away in March 2026, was a Nobel laureate in Economics, the macroeconomist who "
     "shared the 2011 prize for work on cause and effect in policy. Physics has its own laureates, so the field "
     "here is Economics. Check: 'Christopher Sims won the Nobel Prize in Economics.'",
     "২০২৬ চনৰ মাৰ্চত প্ৰয়াত ক্ৰিষ্ট'ফাৰ ছিমছ অৰ্থনীতিৰ ন'বেল বিজয়ী আছিল, "
     "২০১১ চনত বঁটা লাভ কৰা সামষ্টিক অৰ্থনীতিবিদ। "
     "পৰীক্ষা: 'ক্ৰিষ্ট'ফাৰ ছিমছে অৰ্থনীতিৰ ন'বেল বঁটা পাইছিল।'"),
90: ("Rosa Rosal, who passed away in November 2025, was a veteran actress of the Philippines, also known for her "
     "Red Cross relief work. Indonesia produced other actresses of that era, so the country here is the "
     "Philippines. Check: 'Rosa Rosal was a Filipino actress.'",
     "২০২৫ চনৰ নৱেম্বৰত প্ৰয়াত ৰ'জা ৰ'ছাল ফিলিপাইনছৰ বeteran অভিনেত্ৰী আছিল, ৰেড "
     "ক্ৰছৰ সহায় কামৰ বাবেও জনাজাত। "
     "পৰীক্ষা: 'ৰ'জা ৰ'ছাল ফিলিপাইনছৰ অভিনেত্ৰী আছিল।'"),
91: ("Imran Sherwani, who passed away in November 2025, was an English field hockey player, the forward who scored "
     "in the 1988 Olympic final. Cricket has other stars, so the sport here is field hockey. "
     "Check: 'Imran Sherwani was a field hockey player.'",
     "২০২৫ চনৰ নৱেম্বৰত প্ৰয়াত ইমৰান শ্বেৰৱানী ইংৰাজ ফিল্ড হকী খেলুৱৈ আছিল, "
     "১৯৮৮ অলিম্পিক ফাইনেলত গ'ল দিয়া ফৰৱাৰ্ড। "
     "পৰীক্ষা: 'ইমৰান শ্বেৰৱানী ফিল্ড হকী খেলুৱৈ আছিল।'"),
92: ("Lee Moon-soo, who passed away in November 2025, was a veteran actor of South Korea, a familiar face of its "
     "television dramas. Japan produced other actors of that generation, so the country here is South Korea. "
     "Check: 'Lee Moon-soo was a South Korean actor.'",
     "২০২৫ চনৰ নৱেম্বৰত প্ৰয়াত লি মুন-ছু দক্ষিণ কোৰিয়াৰ veteran অভিনেতা আছিল, "
     "টিভি নাটকৰ পৰিচিত মুখ। "
     "পৰীক্ষা: 'লি মুন-ছু দক্ষিণ কোৰিয়াৰ অভিনেতা আছিল।'"),
93: ("Udo Kier and Mario Adorf, who passed away in 2025-26, were actors of Germany, both of them working across "
     "European cinema. France produced other actors of that generation, so the country here is Germany. "
     "Check: 'Udo Kier and Mario Adorf were German actors.'",
     "২০২৫-২৬ চনত প্ৰয়াত উদ' কিৰ আৰু মাৰিঅ' এডৰ্ফ জাৰ্মানীৰ অভিনেতা আছিল, দুয়ো "
     "ইউৰোপীয় ছবিত কাম কৰিছিল। "
     "পৰীক্ষা: 'উদ' কিৰ আৰু মাৰিঅ' এডৰ্ফ জাৰ্মান অভিনেতা আছিল।'"),
94: ("The legendary playback singer who passed away in April 2026 was Asha Bhosle, and her elder sister was Lata "
     "Mangeshkar, the two voices that defined Hindi film song. Anuradha Paudwal is not a sister, so the name here "
     "is Lata Mangeshkar. Check: 'Asha Bhosle's elder sister was Lata Mangeshkar.'",
     "২০২৬ চনৰ এপ্ৰিলত প্ৰয়াত কিংবদন্তি নেপথ্য গায়িকা আছিল আশা ভোছলে, যাৰ বায়েক "
     "লতা মংগেশকাৰ। "
     "পৰীক্ষা: 'আশা ভোছলেৰ বায়েক লতা মংগেশকাৰ আছিল।'"),
95: ("The veteran Hindi film actor famous for films such as Sholay, who passed away, was Dharmendra, the star called "
     "the He-man of Hindi cinema. Amitabh Bachchan played the other lead in Sholay, so the name here is "
     "Dharmendra. Check: 'Dharmendra was the veteran actor of Sholay.'",
     "শোলে ছবিৰ বাবে জনাজাত প্ৰয়াত veteran হিন্দী অভিনেতা ধৰ্মেন্দ্ৰ, হিন্দী ছবিৰ "
     "'হি-মেন' বুলি জনাজাত তাৰকা। "
     "পৰীক্ষা: 'ধৰ্মেন্দ্ৰ শোলেৰ veteran অভিনেতা আছিল।'"),
98: ("Sir Mark Tully, the veteran BBC journalist who passed away, reported from India, the country where he spent "
     "most of his career and wrote No Full Stops in India. Pakistan hosted other correspondents, so the country "
     "here is India. Check: 'Mark Tully reported from India.'",
     "প্ৰয়াত veteran বিবিচি সাংবাদিক ছাৰ মাৰ্ক টালিয়ে ভাৰতৰ পৰা প্ৰতিবেদন দিছিল, "
     "য'ত তেওঁ জীৱনৰ বেছিভাগ কাম কৰিছিল। "
     "পৰীক্ষা: 'মাৰ্ক টালিয়ে ভাৰতৰ পৰা প্ৰতিবেদন দিছিল।'"),
99: ("Suman Kalyanpur, who passed away in 2026, was a veteran playback singer of Hindi cinema, the voice of songs "
     "in the 1960s. Bengali cinema had other singers, so the industry here is Hindi cinema. "
     "Check: 'Suman Kalyanpur sang for Hindi cinema.'",
     "২০২৬ চনত প্ৰয়াত সুমন কল্যাণপুৰ veteran নেপথ্য গায়িকা আছিল, ষাঠিৰ দশকৰ "
     "হিন্দী ছবিৰ গীতৰ কণ্ঠ। "
     "পৰীক্ষা: 'সুমন কল্যাণপুৰে হিন্দী ছবিৰ বাবে গাইছিল।'"),
100: ("S. Janaki, the legendary playback singer who passed away, was a voice of South Indian cinema, singing in "
      "Tamil, Telugu, Kannada and Malayalam. Marathi films had other singers, so the industry here is South Indian "
      "cinema. Check: 'S. Janaki sang for South Indian cinema.'",
      "প্ৰয়াত কিংবদন্তি নেপথ্য গায়িকা এছ. জানকী দক্ষিণ ভাৰতীয় ছবিৰ কণ্ঠ আছিল, "
      "তামিল, তেলুগু, কন্নড় আৰু মালায়ালমত গাইছিল। "
      "পৰীক্ষা: 'এছ. জানকীয়ে দক্ষিণ ভাৰতীয় ছবিৰ বাবে গাইছিল।'"),
101: ("Teejan Bai, who passed away in July 2026, was a celebrated exponent of Pandavani, the Chhattisgarhi form in "
      "which the singer enacts Mahabharata tales. Kathakali belongs to Kerala, so the art form here is Pandavani. "
      "Check: 'Teejan Bai was an exponent of Pandavani.'",
      "২০২৬ চনৰ জুলাইত প্ৰয়াত তীজান বাই পাণ্ডৱানীৰ প্ৰখ্যাত শিল্পী আছিল, মহাভাৰতৰ "
      "কথা গাই অভিনয় কৰা ছত্তীশগড়ৰ ৰূপ। "
      "পৰীক্ষা: 'তীজান বাই পাণ্ডৱানীৰ শিল্পী আছিল।'"),
102: ("The veteran actor Nana Patekar, known for films such as Parinda and Krantiveer, passed away in October, the "
      "month given in the report. November belongs to another death in the file, so the month here is October. "
      "Check: 'Nana Patekar passed away in October.'",
      "পৰিন্দা আৰু ক্ৰান্তিবীৰৰ দৰে ছবিৰ বাবে জনাজাত veteran অভিনেতা নানা পাটেকাৰ "
      "অক্টোবৰত প্ৰয়াত হৈছিল। "
      "পৰীক্ষা: 'নানা পাটেকাৰ অক্টোবৰত প্ৰয়াত হয়।'"),
103: ("Olympic sport shooter and coach Jaspal Rana passed away in 2026, the shooter who won Asian Games gold and "
      "later coached champions. Wrestling carries other names, so the sport here is shooting. "
      "Check: 'Jaspal Rana was a sport shooter.'",
      "অলিম্পিক শ্বুটাৰ আৰু প্ৰশিক্ষক জছপাল ৰাণা ২০২৬ চনত প্ৰয়াত হয়, এছিয়ান গে'মছত "
      "সোণ জয় কৰা আৰু পিছত চেম্পিয়নক প্ৰশিক্ষণ দিয়া। "
      "পৰীক্ষা: 'জছপাল ৰাণা শ্বুটাৰ আছিল।'"),
104: ("Industrialist Vijaypat Singhania, who passed away in 2026, was associated with the Raymond Group, the textile "
      "and apparel house he led. The Tata Group is a different conglomerate, so the group here is Raymond. "
      "Check: 'Vijaypat Singhania was associated with the Raymond Group.'",
      "২০২৬ চনত প্ৰয়াত উদ্যোগপতি বিজয়পত সিংহানিয়া ৰে'মণ্ড গোটৰ সৈতে জড়িত আছিল, "
      "তেওঁ চলোৱা বস্ত্ৰ প্ৰতিষ্ঠান। "
      "পৰীক্ষা: 'বিজয়পত সিংহানিয়া ৰে'মণ্ড গোটৰ সৈতে জড়িত আছিল।'"),
111: ("Former Uttarakhand Chief Minister B. C. Khanduri, who passed away, belonged to the Bharatiya Janata Party, "
      "the party he served as a union minister too. The Congress held the state at other times, so the party here "
      "is the BJP. Check: 'B. C. Khanduri belonged to the BJP.'",
      "প্ৰয়াত প্ৰাক্তন উত্তৰাখণ্ড মুখ্যমন্ত্ৰী বি. চি. খাণ্ডুৰী ভাৰতীয় জনতা পাৰ্টিৰ "
      "আছিল, যি দলত কেন্দ্ৰীয় মন্ত্ৰীও আছিল। "
      "পৰীক্ষা: 'বি. চি. খাণ্ডুৰী বি.জে.পি.ৰ আছিল।'"),
112: ("Historian Sumit Sarkar, who passed away in August 2026, worked on modern Indian history, the field of his "
      "studies on colonial Bengal and nationalism. Ancient epigraphy belongs to other scholars, so the field here "
      "is modern Indian history. Check: 'Sumit Sarkar was a historian of modern India.'",
      "২০২৬ চনৰ আগষ্টত প্ৰয়াত ইতিহাসবিদ সুমিত সৰকাৰ আধুনিক ভাৰতীয় ইতিহাসত কাম "
      "কৰিছিল, ঔপনিৱেশিক বংগ আৰু জাতীয়তাবাদৰ গৱেষণাত। "
      "পৰীক্ষা: 'সুমিত সৰকাৰ আধুনিক ভাৰতৰ ইতিহাসবিদ আছিল।'"),
114: ("Singer and actor Prashant Tamang, who passed away in January 2026, rose to fame as the winner of Indian Idol, "
      "the television singing contest. Sa Re Ga Ma Pa is another show, so the platform here is Indian Idol. "
      "Check: 'Prashant Tamang won Indian Idol.'",
      "২০২৬ চনৰ জানুৱাৰীত প্ৰয়াত গায়ক আৰু অভিনেতা প্ৰশান্ত তামাং ইণ্ডিয়ান আইডল "
      "জিকি বিখ্যাত হয়। "
      "পৰীক্ষা: 'প্ৰশান্ত তামাং ইণ্ডিয়ান আইডল জিকিছিল।'"),
115: ("Veteran film producer Pahlaj Nihalani, who passed away, headed the Central Board of Film Certification, the "
      "body that certifies films for release. The NFDC funds films instead, so the body here is the CBFC. "
      "Check: 'Pahlaj Nihalani headed the CBFC.'",
      "প্ৰয়াত veteran ছবি প্ৰযোজক পহলাজ নিহালানীয়ে কেন্দ্ৰীয় চলচ্চিত্ৰ প্ৰমাণন "
      "পৰিষদৰ মুৰব্বীত্ব কৰিছিল। "
      "পৰীক্ষা: 'পহলাজ নিহালানীয়ে চি.বি.এফ.চি.ৰ মুৰব্বীত্ব কৰিছিল।'"),
116: ("Film director Bharathiraja, who passed away in June 2026, was a director of Tamil cinema, the maker of "
      "village-centred films. Malayalam films have other masters, so the industry here is Tamil cinema. "
      "Check: 'Bharathiraja directed Tamil films.'",
      "২০২৬ চনৰ জুনত প্ৰয়াত পৰিচালক ভাৰতীৰাজা তামিল ছবিৰ পৰিচালক আছিল, গাঁও-কেন্দ্ৰিক "
      "ছবি নিৰ্মাতা। "
      "পৰীক্ষা: 'ভাৰতীৰাজাই তামিল ছবি পৰিচালনা কৰিছিল।'"),
118: ("Veteran actress Kumari Kamala, who passed away in November, was a Bharatanatyam dancer, the artist who also "
      "acted in films. Odissi belongs to Odisha, so the dance form here is Bharatanatyam. "
      "Check: 'Kumari Kamala was a Bharatanatyam dancer.'",
      "নৱেম্বৰত প্ৰয়াত veteran অভিনেত্ৰী কুমাৰী কমলা ভৰতনাট্যম নৃত্যশিল্পী আছিল, "
      "ছবিতো অভিনয় কৰা শিল্পী। "
      "পৰীক্ষা: 'কুমাৰী কমলা ভৰতনাট্যম নৃত্যশিল্পী আছিল।'"),
119: ("Siddique Ahmed, the MLA who passed away in September 2026, represented a seat in Assam, the state whose "
      "assembly he sat in. West Bengal has its own MLAs, so the state here is Assam. "
      "Check: 'Siddique Ahmed was an MLA of Assam.'",
      "২০২৬ চনৰ ছেপ্তেম্বৰত প্ৰয়াত বিধায়ক ছিদ্দিক আহমেদে অসমৰ এখন আসনৰ "
      "প্ৰতিনিধিত্ব কৰিছিল। "
      "পৰীক্ষা: 'ছিদ্দিক আহমেদ অসমৰ বিধায়ক আছিল।'"),
}
