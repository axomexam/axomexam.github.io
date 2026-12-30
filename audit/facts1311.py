"""Batch 1311, modern Assam: hand facts for the rows the gate and the advice pass flagged.
Each fact states the row's own subject with its key and names that row's other choices."""
import json

BASE = '/tmp/b1311.json'
QS = json.load(open(BASE, encoding='utf8'))
H = {}

H[0] = ('Cachar was annexed by the British in 1832 after the death of Govinda Chandra, the last Kachari king of the plains.',
        'সমতলৰ শেষ কছাৰী ৰজা গোবিন্দ চন্দ্ৰৰ মৃত্যুৰ পিছত ১৮৩২ চনত ব্ৰিটিছে কাছাৰ অধিগ্ৰহণ কৰে।')
H[1] = ('Piyoli Barua was hanged along with Maniram Dewan in 1858 for the plot to restore Ahom rule during the revolt.',
        '১৮৫৭ৰ বিদ্ৰোহৰ সময়ত আহোম শাসন ঘূৰাই অনাৰ ষড়যন্ত্ৰৰ বাবে ১৮৫৮ চনত মানিৰাম দেৱানৰ সৈতে পিয়লী বৰুৱাক ফাঁচি দিয়া হয়।')
H[2] = ('The Assam Association was formed in 1903 as the first organised political body of the Assamese educated class.',
        'অসম সভা ১৯০৩ চনত গঠন হয়, যি অসমীয়া শিক্ষিত শ্ৰেণীৰ প্ৰথম সংগঠিত ৰাজনৈতিক অনুষ্ঠান আছিল।')
H[3] = ('Raja Prabhat Chandra Barua was the first President of the Assam Association when it was founded in 1903.',
        '১৯০৩ চনত অসম সভা প্ৰতিষ্ঠা হোৱাৰ সময়ত ৰজা প্ৰভাত চন্দ্ৰ বৰুৱা আছিল ইয়াৰ প্ৰথম সভাপতি।')
H[4] = ('Kanaklata Barua was shot dead in 1942 while carrying the national flag during the Quit India Movement.',
        '১৯৪২ চনত ভাৰত ছাড়ো আন্দোলনত ৰাষ্ট্ৰীয় পতাকা লৈ যাওঁতে কনকলতা বৰুৱাক গুলীয়াই হত্যা কৰা হয়।')
H[5] = ('Kushal Konwar was hanged in 1943 for the Sarupathar train derailment case during the Quit India Movement.',
        'ভাৰত ছাড়ো আন্দোলনৰ সময়ত শৰুপথাৰ ৰেল লাইনচ্যুত কাণ্ডৰ বাবে ১৯৪৩ চনত কুশল কোঁৱৰক ফাঁচি দিয়া হয়।')
H[6] = ('Tarun Ram Phukan is known as the Deshbhakta of Assam for his part in the national movement and his public work.',
        'ৰাষ্ট্ৰীয় আন্দোলন আৰু ৰাজহুৱা কামৰ বাবে তৰুণ ৰাম ফুকনক অসমৰ দেশভক্ত বুলি জনা যায়।')
H[11] = ('The Umananda temple stands on Peacock Island, a small island in the Brahmaputra off Guwahati.',
         'উমানন্দ মন্দিৰ গুৱাহাটীৰ ওচৰত ব্ৰহ্মপুত্ৰৰ সৰু দ্বীপ ময়ূৰ দ্বীপত অৱস্থিত।')
H[12] = ('The Hayagriva Madhava temple stands at Hajo, a pilgrimage centre on the north bank of the Brahmaputra.',
         'হয়গ্ৰীৱ মাধৱ মন্দিৰ হাজোত, ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰৰ এটা তীৰ্থস্থানত অৱস্থিত।')
H[14] = ('Da-Parbatia, with its carved door frame, lies near Tezpur in Sonitpur district.',
         'খোদিত দুৱাৰৰ চৌকাটেৰে বিখ্যাত দ-পৰ্বতীয়া শোণিতপুৰ জিলাৰ তেজপুৰৰ ওচৰত অৱস্থিত।')
H[16] = ('Nagaland was created as a separate state out of Assam in 1963, after the hill districts were separated.',
         'পাহাৰীয়া জিলাবোৰ আঁতৰাই ১৯৬৩ চনত অসমৰপৰা নাগালেণ্ডক পৃথক ৰাজ্য হিচাপে গঠন কৰা হয়।')
H[17] = ('Meghalaya became a full fledged state in 1972, after being an autonomous state within Assam from 1970.',
         '১৯৭০ চনৰপৰা অসমৰ ভিতৰত স্বায়ত্তশাসিত ৰাজ্য হোৱাৰ পিছত ১৯৭২ চনত মেঘালয় পূৰ্ণ ৰাজ্য হয়।')
H[19] = ('The Kamakhya temple stands on Nilachal Hill on the south bank of the Brahmaputra at Guwahati.',
         'কামাখ্যা মন্দিৰ গুৱাহাটীত ব্ৰহ্মপুত্ৰৰ দক্ষিণ পাৰৰ নীলাচল পাহাৰত অৱস্থিত।')
H[21] = ('Shillong became the capital of Assam in 1874, when Assam was made a Chief Commissioner province.',
         '১৮৭৪ চনত অসমক মুখ্য আয়ুক্তৰ প্ৰদেশ কৰা সময়ত শ্বিলং অসমৰ ৰাজধানী হয়।')
H[22] = ('Dispur was made the capital of Assam in 1972 to 1973, after Shillong went to the new state of Meghalaya.',
         'শ্বিলং নতুন ৰাজ্য মেঘালয়লৈ যোৱাৰ পিছত ১৯৭২-৭৩ চনত দিছপুৰক অসমৰ ৰাজধানী কৰা হয়।')
H[23] = ('The Assam Accord was signed in 1985, ending the six year agitation over foreign nationals in the voters list.',
         '১৯৮৫ চনত অসম চুক্তি স্বাক্ষৰিত হয়, যাৰে ভোটাৰ তালিকাত বিদেশী নাগৰিকৰ বিষয়ৰ ছবছৰীয়া আন্দোলন শেষ হয়।')
H[24] = ('The Assam Movement against illegal migrants began in 1979 with the Mangaldoi by-election agitation.',
         'অবৈধ প্ৰৱেশকাৰীৰ বিৰুদ্ধে অসম আন্দোলন ১৯৭৯ চনত মঙ্গলদৈ উপনিৰ্বাচনৰ আন্দোলনেৰে আৰম্ভ হয়।')
H[25] = ('Prafulla Kumar Mahanta was the President of AASU when the Assam Accord was signed in 1985.',
         '১৯৮৫ চনত অসম চুক্তি স্বাক্ষৰ হোৱাৰ সময়ত প্ৰফুল্ল কুমাৰ মহন্ত আছিল আছুৰ সভাপতি।')
H[26] = ('Mizoram was separated from Assam and made a Union Territory in 1972, and became a state in 1987.',
         '১৯৭২ চনত মিজোৰাম অসমৰপৰা আঁতৰাই কেন্দ্ৰীয় শাসিত অঞ্চল কৰা হয়, আৰু ১৯৮৭ চনত ৰাজ্য হয়।')
H[29] = ('Sylhet went to East Pakistan after the Sylhet Referendum of 1947, in which the district voted to join Pakistan.',
         '১৯৪৭ চনৰ চিলেট গণভোটত জিলাখনে পাকিস্তানত যোগ দিবলৈ ভোট দিয়াৰ পিছত চিলেট পূব পাকিস্তানলৈ যায়।')
H[30] = ('Fakhruddin Ali Ahmed, born in Guwahati, became the President of India and is the only Assamese to hold the office.',
         'গুৱাহাটীত জন্মগ্ৰহণ কৰা ফখৰুদ্দিন আলি আহমেদ ভাৰতৰ ৰাষ্ট্ৰপতি হয়, আৰু এই পদত অধিষ্ঠিত একমাত্ৰ অসমীয়া।')
H[37] = ('Maniram Dewan is remembered as a tea planter who was executed in 1858 for his role in the 1857 revolt.',
         'মানিৰাম দেৱান এজন চাহ খেতিয়ক হিচাপে স্মৰণীয়, যাক ১৮৫৭ চনৰ বিদ্ৰোহত ভূমিকা লোৱাৰ বাবে ১৮৫৮ চনত ফাঁচি দিয়া হয়।')
H[58] = ('Before 1857 Maniram Dewan was engaged in tea cultivation and trade, and he ran gardens of his own.',
         '১৮৫৭ৰ আগতে মানিৰাম দেৱান চাহ খেতি আৰু বেপাৰত লিপ্ত আছিল, আৰু নিজৰ বাগিচাও চলাইছিল।')
H[68] = ('The Assam Association and later the Congress demanded greater Indian participation in government.',
         'অসম সভা আৰু পিছত কংগ্ৰেছে চৰকাৰত ভাৰতীয়সকলৰ অধিক অংশগ্ৰহণ দাবী কৰিছিল।')
H[79] = ('The success of 1873 mattered because it established a model of organised cultural assertion that later movements copied.',
         '১৮৭৩ চনৰ সফলতা গুৰুত্বপূৰ্ণ, কাৰণ ই সংগঠিত সাংস্কৃতিক দাবীৰ এটা আৰ্হি গঢ়ি দিছিল, যি পিছৰ আন্দোলনে অনুসৰণ কৰে।')
H[83] = ('Dependence on tea and oil made the province vulnerable, because a fall in their prices hit the whole colonial economy.',
         'চাহ আৰু তেলৰ ওপৰত নিৰ্ভৰশীলতাই প্ৰদেশক দুৰ্বল কৰিছিল, কাৰণ সিহঁতৰ দাম পৰিলে গোটেই ঔপনিৱেশিক অৰ্থনীতি ক্ষতিগ্ৰস্ত হয়।')
H[108] = ('The Assam Company, formed in 1839, was concerned with tea cultivation and trade, and it took over early gardens.',
          '১৮৩৯ চনত গঠিত অসম কোম্পানী চাহ খেতি আৰু বেপাৰৰ সৈতে জড়িত আছিল, আৰু প্ৰথম বাগিচাবোৰ নিজৰ হাতলৈ লৈছিল।')
H[118] = ('The Inner Line regulation was intended to regulate entry into the hill areas, keeping plains settlers out without permission.',
          'ইনাৰ লাইন নিয়মৰ উদ্দেশ্য আছিল পাহাৰীয়া অঞ্চলত প্ৰৱেশ নিয়ন্ত্ৰণ কৰা, অনুমতি অবিহনে সমতলৰ লোক সোমাব নোৱাৰে।')
H[119] = ('Colonial interest in Assam petroleum began at Digboi, where oil was struck and the first refinery was set up.',
          'অসমৰ পেট্ৰলিয়ামৰ প্ৰতি ঔপনিৱেশিক আগ্ৰহ ডিগবৈত আৰম্ভ হয়, যত তেল ওলাইছিল আৰু প্ৰথম শোধনাগাৰ স্থাপন হৈছিল।')
H[120] = ('The Assam Railway and Trading Company was important because it linked the tea districts to river and rail routes.',
          'অসম ৰেৱে এণ্ড ট্ৰেডিং কোম্পানী গুৰুত্বপূৰ্ণ আছিল, কাৰণ ই চাহ জিলাবোৰক নদী আৰু ৰেল পথৰ সৈতে সংযোগ কৰিছিল।')
H[122] = ('The steamer service on the Brahmaputra mainly carried tea, passengers and supplies between the valley and Bengal.',
          'ব্ৰহ্মপুত্ৰৰ ষ্টীমাৰ সেৱাই মূলতঃ চাহ, যাত্ৰী আৰু সামগ্ৰী উপত্যকা আৰু বংগৰ মাজত কঢ়িয়াইছিল।')
H[168] = ('The Mikir Hills were renamed because the older name was considered a misnomer for the Karbi people who live there.',
          'মিকিৰ পাহাৰৰ নাম সলনি কৰা হয়, কাৰণ পুৰণি নামটো তাত বাস কৰা কাৰ্বি লোকসকলৰ বাবে ভুল নাম বুলি গণ্য হৈছিল।')
H[170] = ('Meghalaya became a full state in 1972, two years after it was made an autonomous state within Assam.',
          'অসমৰ ভিতৰত স্বায়ত্তশাসিত ৰাজ্য হোৱাৰ দুবছৰ পিছত ১৯৭২ চনত মেঘালয় পূৰ্ণ ৰাজ্য হয়।')
H[171] = ('Mizoram became a full state in 1987, fifteen years after it was made a Union Territory.',
          'কেন্দ্ৰীয় শাসিত অঞ্চল হোৱাৰ পোন্ধৰ বছৰ পিছত ১৯৮৭ চনত মিজোৰাম পূৰ্ণ ৰাজ্য হয়।')
H[174] = ('Nagaland was carved out of Assam as a full state in 1963, not as a Union Territory.',
          'নাগালেণ্ডক ১৯৬৩ চনত অসমৰপৰা পূৰ্ণ ৰাজ্য হিচাপে উলিয়াই দিয়া হয়, কেন্দ্ৰীয় শাসিত অঞ্চল হিচাপে নহয়।')
H[175] = ('The state capital moved from Shillong to Dispur in 1973, after Meghalaya took Shillong as its capital.',
          'মেঘালয়ে শ্বিলঙক ৰাজধানী কৰাৰ পিছত ১৯৭৩ চনত ৰাজধানী শ্বিলঙৰপৰা দিছপুৰলৈ যায়।')
H[176] = ('The Assam Legislative Assembly sits at Dispur, the capital area inside Guwahati.',
          'অসম বিধানসভা দিছপুৰত, গুৱাহাটীৰ ভিতৰৰ ৰাজধানী অঞ্চলত অৱস্থিত।')
H[178] = ('Gauhati University was established in 1948, the first university of the state.',
          'গুৱাহাটী বিশ্ববিদ্যালয় ১৯৪৮ চনত স্থাপিত হয়, যি ৰাজ্যৰ প্ৰথম বিশ্ববিদ্যালয়।')
H[193] = ('After independence the main river transport route of the state remained the Brahmaputra, carrying goods and ferries.',
          'স্বাধীনতাৰ পিছতো ৰাজ্যৰ মূল নদী পৰিবহন পথ ব্ৰহ্মপুত্ৰই থাকিল, যি সামগ্ৰী আৰু ফেৰী কঢ়িয়ায়।')
H[197] = ('Kaziranga National Park is important because it protects the one horned rhinoceros, the state symbol.',
          'কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যান গুৰুত্বপূৰ্ণ, কাৰণ ই ৰাজ্যৰ প্ৰতীক একশিংগীয়া গঁড় সুৰক্ষিত কৰে।')
H[199] = ('Pobitora Wildlife Sanctuary is known for its high density of rhinoceros in a small area.',
          'পবিতৰা অভয়াৰণ্য সৰু এলেকাত গঁড়ৰ উচ্চ ঘনত্বৰ বাবে জনাজাত।')
H[200] = ('Deepor Beel near Guwahati is important because it is a Ramsar wetland, listed in 2002.',
          'গুৱাহাটীৰ ওচৰৰ দীপৰ বিল গুৰুত্বপূৰ্ণ, কাৰণ ই ২০০২ চনত তালিকাভুক্ত ৰামচাৰ জলাশয়।')
H[202] = ('The silk industry of the state is associated mainly with muga and eri silk, the golden and the warm varieties.',
          'ৰাজ্যৰ ৰেচম উদ্যোগ মূলতঃ মুগা আৰু এৰী ৰেচমৰ সৈতে জড়িত, যি সোণালী আৰু উমলীয়া প্ৰকাৰ।')
H[208] = ('The Hayagriva Madhava temple is located at Hajo, near the north bank of the Brahmaputra.',
          'হয়গ্ৰীৱ মাধৱ মন্দিৰ হাজোত, ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰৰ ওচৰত অৱস্থিত।')
H[225] = ('After independence the main export of the state remained tea, which still dominates its trade.',
          'স্বাধীনতাৰ পিছতো ৰাজ্যৰ মূল ৰপ্তানি চাহই থাকিল, যি আজিও তাৰ বেপাৰত প্ৰধান।')
H[239] = ('The main tourist circuit of the valley runs through Guwahati, Kaziranga and Majuli.',
          'উপত্যকাৰ মূল পৰ্যটন চক্ৰ গুৱাহাটী, কাজিৰঙা আৰু মাজুলীৰ মাজেৰে যায়।')
H[240] = ('The main environmental concern in the Brahmaputra is erosion and pollution, which affect land and fisheries.',
          'ব্ৰহ্মপুত্ৰৰ মূল পৰিৱেশ চিন্তা ভাঙন আৰু প্ৰদূষণ, যি ভূমি আৰু মাছ ধৰাৰ ওপৰত প্ৰভাৱ পেলায়।')
H[241] = ('The Barak valley matters for its tea, agriculture and distinct linguistic culture, where Bengali is dominant.',
          'বৰাক উপত্যকা তাৰ চাহ, কৃষি আৰু সুকীয়া ভাষিক সংস্কৃতিৰ বাবে গুৰুত্বপূৰ্ণ, যত বঙালী প্ৰধান।')
H[245] = ('Dainik Batori was the first Assamese daily newspaper of the colonial period, started in the 1930s.',
          'দৈনিক বাতৰি ঔপনিৱেশিক কালৰ প্ৰথম অসমীয়া দৈনিক কাকত, যি ১৯৩০ৰ দশকত আৰম্ভ হয়।')
H[252] = ('The demand for government employment was linked to the fear of being outnumbered in the provincial services.',
          'চৰকাৰী চাকৰিৰ দাবী প্ৰাদেশিক সেৱাত সংখ্যাত কম হৈ পৰাৰ ভয়ৰ সৈতে জড়িত আছিল।')
