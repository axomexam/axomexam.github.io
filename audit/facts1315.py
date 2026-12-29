"""Batch 1315, Assam geography: hand facts for the rows the gate and the advice pass flagged."""
import json

QS = json.load(open('/tmp/b1315.json', encoding='utf8'))
H = {}

H[0] = ('In Tibet the Brahmaputra is called the Tsangpo, and it becomes the Siang or Dihang in Arunachal Pradesh and the Jamuna in Bangladesh.',
        'তিব্বতত ব্ৰহ্মপুত্ৰক ৎসাংপো বোলে, অৰুণাচলত সিয়াং বা দিহাং আৰু বাংলাদেশত যমুনা হয়।')
H[1] = ('Kaziranga National Park lies on the south bank of the Brahmaputra in Golaghat and Nagaon, so the river it stands on is the Brahmaputra.',
        'কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যান ব্ৰহ্মপুত্ৰৰ দক্ষিণ পাৰত গোলাঘাট আৰু নগাঁৱত অৱস্থিত, সেয়ে ই ব্ৰহ্মপুত্ৰৰ পাৰত।')
H[2] = ('The white winged wood duck is called Deo hah (Deohah) in Assamese, the name used for it in the state bird lists.',
        'বগা ডেউকা বনৰৌক অসমীয়াত দেও হাঁহ (Deohah) বোলে, ৰাজ্যৰ চৰাই তালিকাত এই নামেই আছে।')
H[3] = ('Manas was declared a national park in 1990, after being a tiger reserve and a world heritage site.',
        'মানস ১৯৯০ চনত ৰাষ্ট্ৰীয় উদ্যান ঘোষিত হয়, তাৰ আগতে ই বাঘ সংৰক্ষিত বনাঞ্চল আৰু বিশ্ব ঐতিহ্য স্থান আছিল।')
H[4] = ('The Barak valley holds the three districts of Cachar, Karimganj and Hailakandi, with Silchar as its main town.',
        'বৰাক উপত্যকাত কাছাৰ, কৰিমগঞ্জ আৰু হাইলাকান্দি এই তিনিখন জিলা আছে, মূল চহৰ শিলচৰ।')
H[5] = ('Raimona, declared a national park in 2021, lies in Kokrajhar district on the Bhutan border.',
        '২০২১ চনত ৰাষ্ট্ৰীয় উদ্যান ঘোষিত ৰাইমনা কোকৰাঝাৰ জিলাত ভূটান সীমান্তত অৱস্থিত।')
H[6] = ('Dehing Patkai lies in the eastern or upper part of Assam, in Dibrugarh and Tinsukia, and is known for lowland rainforest.',
        'দিহিং পাটকাই অসমৰ পূব অংশত ডিব্ৰুগড় আৰু তিনিচুকীয়াত অৱস্থিত, সমতলীয় বৰ্ষাৰণ্যৰ বাবে জনাজাত।')
H[7] = ('The Karbi Anglong and Dima Hasao hills are a continuation of the Shillong plateau, also called the Meghalaya plateau.',
        'কাৰ্বি আংলং আৰু ডিমা হাছাওৰ পাহাৰ শ্বিলং মালভূমিৰ ধাৰাবাহিক অংশ, যাক মেঘালয় মালভূমিও বোলে।')
H[8] = ('The Manas rises in Bhutan and enters Assam as a border river, feeding Manas National Park.',
        'মানস ভূটানত উৎপত্তি হৈ সীমান্ত নদী হিচাপে অসমত সোমায় আৰু মানস ৰাষ্ট্ৰীয় উদ্যানক পুষ্টি দিয়ে।')
H[9] = ('Dibru-Saikhowa is famous for its feral horses, which roam the grassland and wetland of the park.',
        'ডিব্ৰু-শৈখোৱা তেওঁৰ বনৰীয়া ঘোঁৰাৰ বাবে বিখ্যাত, যি উদ্যানৰ ঘাঁহনিত বিচৰণ কৰে।')
H[10] = ('The state flower of Assam is the foxtail orchid, called Kopou phool, which flowers around Bihu.',
         'অসমৰ ৰাজ্যিক ফুল কপৌ ফুল, শিংগা ফুল নামেৰেও জনাজাত, যি বিহুৰ সময়ত ফুলে।')
H[11] = ('Majuli is now a district in its own right, separated from Jorhat in 2016.',
         'মাজুলী এতিয়া নিজা জিলা, ২০১৬ চনত যোৰহাটৰপৰা পৃথক কৰা হয়।')
H[12] = ('Pobitora holds the highest density of one horned rhinoceros in the world in a small area near Morigaon.',
         'পবিতৰাত মৰিগাঁওৰ ওচৰত সৰু এলেকাত বিশ্বৰ সৰ্বাধিক ঘনত্বত একশিংগীয়া গঁড় আছে।')
H[13] = ('The state bird of Assam is the white winged wood duck, a forest wetland species.',
         'অসমৰ ৰাজ্যিক চৰাই বগা ডেউকা বনৰৌ, যি অৰণ্য জলাশয়ৰ প্ৰজাতি।')
H[14] = ('The Barak flows through the Barak valley of southern Assam before entering Bangladesh.',
         'বৰাক নদী দক্ষিণ অসমৰ বৰাক উপত্যকাৰ মাজেৰে বৈ বাংলাদেশত সোমায়।')
H[15] = ('The Dhansiri of the Brahmaputra valley rises in Nagaland and joins the Brahmaputra near Golaghat.',
         'ব্ৰহ্মপুত্ৰ উপত্যকাৰ ধনশিৰী নাগালেণ্ডত উৎপত্তি হৈ গোলাঘাটৰ ওচৰত ব্ৰহ্মপুত্ৰত পৰে।')
H[16] = ('The Subansiri comes from Arunachal Pradesh on the north bank, and the north bank tributaries are the large Himalayan ones.',
         'সুবনশিৰী অৰুণাচলৰপৰা উত্তৰ পাৰেৰে আহে, উত্তৰ পাৰৰ উপনদীবোৰ হিমালয়ৰ ডাঙৰ নদী।')
H[17] = ('The Brahmaputra is called the Jamuna in Bangladesh, where it joins the Padma.',
         'বাংলাদেশত ব্ৰহ্মপুত্ৰক যমুনা বোলে, তাত ই পদ্মাত মিলি যায়।')
H[18] = ('The Brahmaputra first enters India in Arunachal Pradesh, where it is called the Siang.',
         'ব্ৰহ্মপুত্ৰ প্ৰথমে অৰুণাচল প্ৰদেশত ভাৰতত সোমায়, তাত ইয়াৰ নাম সিয়াং।')
H[19] = ('In Arunachal Pradesh the river is called the Siang or Dihang before it reaches Assam.',
         'অৰুণাচল প্ৰদেশত নদীখনক সিয়াং বা দিহাং বোলে, অসমত উপনীত হোৱাৰ আগতে।')
H[20] = ('The Khasi, Garo and Jaintia hills of Meghalaya separate the Assam valley from the Meghalaya plateau.',
         'মেঘালয়ৰ খাচী, গাৰো আৰু জয়ন্তীয়া পাহাৰে অসম উপত্যকাক মেঘালয় মালভূমিৰপৰা পৃথক কৰে।')
H[21] = ('The Patkai hills form the south eastern boundary of Assam along the Myanmar border.',
         'পাটকাই পাহাৰে ম্যানমাৰ সীমান্তৰে অসমৰ দক্ষিণ-পূব সীমা গঠন কৰে।')
H[22] = ('Manas National Park lies mainly in Chirang and Baksa districts of the Bodoland region.',
         'মানস ৰাষ্ট্ৰীয় উদ্যান মূলতঃ বড়োলেণ্ডৰ চিৰাং আৰু বাক্সা জিলাত অৱস্থিত।')
H[23] = ('Manas is famous for the golden langur, found in its forests along the Bhutan border.',
         'মানস সোণালী বান্দৰৰ বাবে বিখ্যাত, যি ভূটান সীমান্তৰ অৰণ্যত পোৱা যায়।')
H[24] = ('Manas Wildlife Sanctuary is a UNESCO World Heritage Site, listed in 1985.',
         'মানস অভয়াৰণ্য ইউনেস্কো বিশ্ব ঐতিহ্য স্থান, ১৯৮৫ চনত তালিকাভুক্ত।')
H[25] = ('Haflong is the headquarters of Dima Hasao district, the hill district of southern Assam.',
         'হাফলং দক্ষিণ অসমৰ পাহাৰীয়া জিলা ডিমা হাছাওৰ সদৰ।')
H[26] = ('The Barak drains the Barak valley of southern Assam and is the second river system of the state.',
         'বৰাক নদীয়ে দক্ষিণ অসমৰ বৰাক উপত্যকা নিষ্কাশন কৰে, ৰাজ্যৰ দ্বিতীয় নদী ব্যৱস্থা।')
H[27] = ('In Bangladesh the Barak is called the Surma, and its branch there is the Kushiyara.',
         'বাংলাদেশত বৰাকক সূৰ্মা বোলে, তাৰ শাখা কুশিয়াৰা।')
H[28] = ('Assam shares its longest interstate boundary with Meghalaya, about 880 km.',
         'অসমে আটাইতকৈ দীঘল আন্তঃৰাজ্যিক সীমা মেঘালয়ৰ সৈতে ভাগ কৰে, প্ৰায় ৮৮০ কিলোমিটাৰ।')
H[29] = ('Assam borders two countries, Bangladesh in the south west and Bhutan in the north.',
         'অসমে দুখন দেশৰ সৈতে সীমা ভাগ কৰে, দক্ষিণ-পশ্চিমে বাংলাদেশ আৰু উত্তৰে ভূটান।')
H[31] = ('Kaziranga was the first national park of Assam, declared in 1974.',
         'কাজিৰঙা অসমৰ প্ৰথম ৰাষ্ট্ৰীয় উদ্যান, ১৯৭৪ চনত ঘোষিত।')
H[32] = ('Agumbe in Karnataka is called the Cherrapunji of the South for its heavy rainfall.',
         'কৰ্ণাটকৰ আগুম্বে অধিক বৰষুণৰ বাবে দক্ষিণৰ চেৰাপুঞ্জী বুলি জনাজাত।')
H[45] = ('The Brahmaputra is called the Tsangpo in Tibet, before it turns south into India.',
         'তিব্বতত ব্ৰহ্মপুত্ৰক ৎসাংপো বোলে, ভাৰতলৈ দক্ষিণে ঘূৰাৰ আগতে।')
H[46] = ('Assamese speakers call the Brahmaputra the Luit, the name used in Assamese literature.',
         'অসমীয়া ভাষীসকলে ব্ৰহ্মপুত্ৰক লুইত বোলে, অসমীয়া সাহিত্যত এই নামেই ব্যৱহৃত।')
H[62] = ('The Patkai range lies along the border with Myanmar, in the south east of the state.',
         'পাটকাই শ্ৰেণী ৰাজ্যৰ দক্ষিণ-পূবে ম্যানমাৰৰ সীমাৰে অৱস্থিত।')
H[80] = ('The one horned rhinoceros is the state animal of Assam, and Kaziranga holds most of its wild population.',
         'একশিংগীয়া গঁড় অসমৰ ৰাজ্যিক পশু, আৰু ইয়াৰ বনৰীয়া জনসংখ্যাৰ বেছিভাগ কাজিৰঙাত আছে।')
H[88] = ('Jute is the main cash crop of Assam besides tea, grown mainly in the low lying flood plain.',
         'চাহৰ বাহিৰে অসমৰ মূল নগদ শস্য পাট, যি মূলতঃ নিম্ন সমতলত খেতি হয়।')
H[94] = ('The 2011 census put the population of Assam at about 3.12 crore.',
         '২০১১ৰ জনগণনাত অসমৰ জনসংখ্যা প্ৰায় ৩.১২ কোটি আছিল।')
H[112] = ('Orang National Park is called the mini Kaziranga for its rhino and grassland landscape.',
         'ওৰাং ৰাষ্ট্ৰীয় উদ্যানক গঁড় আৰু ঘাঁহনিভূমিৰ বাবে সৰু কাজিৰঙা বোলে।')
H[115] = ('Raimona was declared a national park in 2021, the sixth of the state at that time.',
         'ৰাইমনা ২০২১ চনত ৰাষ্ট্ৰীয় উদ্যান ঘোষিত হয়, তেতিয়া ৰাজ্যৰ ষষ্ঠ।')
H[68] = ('Assam rainfall falls from the wet eastern hills towards the western plain, so the east gets the most rain.',
         'অসমৰ বৰষুণ পূবৰ পাহাৰৰপৰা পশ্চিমৰ সমতললৈ কমি যায়, সেয়ে পূবে সৰ্বাধিক বৰষুণ পায়।')
H[70] = ('Red and laterite soils occur on the hill districts of Karbi Anglong and Dima Hasao, where heavy rain leaches the soil.',
         'ৰঙা আৰু লেটেৰাইট মাটি কাৰ্বি আংলং আৰু ডিমা হাছাওৰ পাহাৰীয়া জিলাত পোৱা যায়, যত বৰষুণে মাটি ধুই নিয়ে।')
H[72] = ('Bamboo matters in Assam because it is used for housing, crafts and paper pulp, and the state holds large bamboo resources.',
         'অসমত বাঁহ ঘৰ, শিল্প আৰু কাগজৰ মণ্ডত ব্যৱহাৰ হয়, আৰু ৰাজ্যত বাঁহৰ বিশাল ভাণ্ডাৰ আছে।')
H[75] = ('Manas is at once a tiger reserve, a biosphere reserve and a world heritage site.',
         'মানস একে সময়তে বাঘ সংৰক্ষিত বনাঞ্চল, জীৱমণ্ডল সংৰক্ষণ আৰু বিশ্ব ঐতিহ্য স্থান।')
H[83] = ('Petroleum and natural gas bring the largest mineral revenue to Assam, ahead of coal and limestone.',
         'পেট্ৰলিয়াম আৰু প্ৰাকৃতিক গেছে অসমলৈ সৰ্বাধিক খনিজ ৰাজহ আনে, কয়লা আৰু চূণশিলৰ আগত।')
H[87] = ('Rice grows well in Assam because heavy rainfall and alluvial soil suit paddy through the monsoon.',
         'অসমত ধান ভাল হয়, কাৰণ বৰষুণ আৰু পলসুৱা মাটি বাৰিষাৰ ধানৰ বাবে উপযুক্ত।')
H[105] = ('Assam lies in seismic zone V, the highest risk zone of the Indian seismic code.',
          'অসম ভূমিকম্প অঞ্চল পাঁচত আছে, ভাৰতীয় নীতিৰ সৰ্বাধিক বিপদ অঞ্চল।')
H[107] = ('The 1897 earthquake wrecked the Shillong plateau region and was felt across Assam and Bengal.',
          '১৮৯৭ৰ ভূমিকম্পে শ্বিলং মালভূমি অঞ্চল ধ্বংস কৰিছিল আৰু অসম তথা বংগত অনুভূত হৈছিল।')
H[113] = ('Laokhowa and Burhachapori together with Kaziranga form the rhino and tiger habitat complex near Nagaon.',
          'লাওখোৱা আৰু বুঢ়াচাপৰীয়ে কাজিৰঙাৰ সৈতে নগাঁওৰ ওচৰত গঁড় আৰু বাঘৰ বাসস্থান গোট গঠন কৰে।')
H[138] = ('Tourism is promoted because it brings income and employment without the heavy industry the terrain discourages.',
          'পৰ্যটনক প্ৰসাৰ কৰা হয়, কাৰণ ই ভূ-প্ৰকৃতিৰ বাধা থকা অঞ্চলত গধুৰ উদ্যোগ নোহোৱাকৈ আয় আৰু নিয়োগ আনে।')
H[140] = ('Sivasagar holds the Ahom era temples, tanks and palaces such as Rang Ghar and Talatal Ghar.',
          'শিৱসাগৰত ৰংঘৰ, তলাতল ঘৰৰ দৰে আহোম যুগৰ মন্দিৰ, পুখুৰী আৰু ৰাজপ্ৰাসাদ আছে।')
H[145] = ('The Barak valley economy rests on tea, agriculture and small trade, with Cachar tea at its centre.',
          'বৰাক উপত্যকাৰ অৰ্থনীতি চাহ, কৃষি আৰু সৰু বেপাৰৰ ওপৰত নিৰ্ভৰশীল, কাছাৰৰ চাহ কেন্দ্ৰত।')
H[147] = ('The hill districts of Karbi Anglong and Dima Hasao have the lowest population density in the state.',
          'কাৰ্বি আংলং আৰু ডিমা হাছাও পাহাৰীয়া জিলাত ৰাজ্যৰ আটাইতকৈ কম জনঘনত্ব।')
H[148] = ('Assam is mostly rural because its economy is agrarian and it has few large cities.',
          'অসম বেছিভাগ গ্ৰাম্য, কাৰণ ইয়াৰ অৰ্থনীতি কৃষিভিত্তিক আৰু ডাঙৰ চহৰ কম।')
H[152] = ('The Brahmaputra valley covers about two thirds of the state area, and the Barak valley about a tenth.',
          'ব্ৰহ্মপুত্ৰ উপত্যকাই ৰাজ্যৰ প্ৰায় দুই-তৃতীয়াংশ আৰু বৰাক উপত্যকাই প্ৰায় দশমাংশ এলেকা আগুৰে।')
H[153] = ('The Barak valley covers about a tenth of Assam, which is why it is called the tail of the state.',
          'বৰাক উপত্যকাই অসমৰ প্ৰায় দশমাংশ আগুৰে, সেয়ে ইয়াক ৰাজ্যৰ নেজ বোলা হয়।')
H[154] = ('The hill districts together cover about a fifth of Assam, the rest being the two valleys.',
          'পাহাৰীয়া জিলাবোৰে একেলগে অসমৰ প্ৰায় পঞ্চমাংশ আগুৰে, বাকী অংশ দুয়ো উপত্যকা।')
H[156] = ('South Salmara Mankachar is the smallest district of Assam by area, carved out in 2015.',
          'দক্ষিণ শালমাৰা মানকাচৰ এলেকাৰ ফালৰপৰা অসমৰ আটাইতকৈ সৰু জিলা, ২০১৫ চনত গঠিত।')
H[158] = ('Dima Hasao has the lowest population density in Assam because it is a sparsely settled hill district.',
          'ডিমা হাছাওত অসমৰ আটাইতকৈ কম জনঘনত্ব, কাৰণ ই বিৰল বসতিৰ পাহাৰীয়া জিলা।')
H[159] = ('Kamrup Metropolitan has the highest population density because Guwahati, the state capital region, lies in it.',
          'কামৰূপ মহানগৰত সৰ্বাধিক জনঘনত্ব, কাৰণ ৰাজ্যৰ ৰাজধানী গুৱাহাটী ইয়াৰ ভিতৰত।')
H[163] = ('In the flood season the Brahmaputra spreads over several kilometres, which is why it is called braided.',
          'বানপানীৰ সময়ত ব্ৰহ্মপুত্ৰ কেইবাটাও কিলোমিটাৰ বিস্তৃত হয়, সেয়ে ইয়াক শাখা-প্ৰশাখাময় বোলা হয়।')
H[164] = ('The Brahmaputra is navigable between Sadiya and Dhubri, the stretch declared National Waterway 2.',
          'ব্ৰহ্মপুত্ৰ সাধিয়াৰপৰা ধুবুৰীলৈ নৌচলনযোগ্য, এই অংশক ৰাষ্ট্ৰীয় জলপথ ২ ঘোষণা কৰা হৈছে।')
H[166] = ('The Barak is navigable mainly between Lakhipur and Karimganj, where it carries local cargo.',
          'বৰাক মূলতঃ লাখীপুৰৰপৰা কৰিমগঞ্জলৈ নৌচলনযোগ্য, তাত স্থানীয় সামগ্ৰী চলাচল কৰে।')
H[167] = ('The Dhansiri joins the Brahmaputra near the Sivasagar and Golaghat boundary, south of Jorhat.',
          'ধনশিৰীয়ে যোৰহাটৰ দক্ষিণে শিৱসাগৰ আৰু গোলাঘাটৰ সীমাৰ ওচৰত ব্ৰহ্মপুত্ৰত পৰে।')
H[177] = ('The Mora Diphlu and Diphlu rivers run through Kaziranga National Park and feed its grassland.',
          'মৰা দিফলু আৰু দিফলু নদীয়ে কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যানৰ মাজেৰে বৈ ইয়াৰ ঘাঁহনিক পুষ্টি দিয়ে।')
H[178] = ('The Champawati and Saralbhanga flow through the Bodoland area of western Assam.',
          'চাম্পাৱতী আৰু সৰলভাংগা নদী পশ্চিম অসমৰ বড়োলেণ্ড অঞ্চলৰ মাজেৰে বৈ যায়।')
H[179] = ('The Sankosh marks part of Assam boundary with West Bengal and with Bhutan.',
          'শঙ্খ নদীয়ে পশ্চিম বংগ আৰু ভূটানৰ সৈতে অসমৰ সীমাৰ অংশ গঠন কৰে।')
H[180] = ('The Gangadhar and Gadadhar are small tributaries in the western part of the state.',
          'গংগাধৰ আৰু গদাধৰ ৰাজ্যৰ পশ্চিম অংশৰ সৰু উপনদী।')
H[184] = ('Winter temperatures in Assam rarely fall below about ten degrees Celsius, so frost is unusual in the plain.',
          'অসমত শীতকালত উষ্ণতা প্ৰায় দহ ডিগ্ৰী চেলছিয়াছৰ তললৈ বিৰলেহে যায়, সেয়ে সমতলত পকনিপাত বিৰল।')
H[185] = ('Summer temperatures in Assam generally reach about thirty five degrees Celsius before the monsoon breaks.',
          'বৰষুণ আৰম্ভ হোৱাৰ আগতে অসমত গ্ৰীষ্মকালত উষ্ণতা প্ৰায় পঁয়ত্ৰিশ ডিগ্ৰী চেলছিয়াছলৈ যায়।')
H[190] = ('Tea soils in Assam are acidic and well drained, which suits the tea bush and is corrected with lime.',
          'অসমৰ চাহ বাগিচাৰ মাটি আম্লিক আৰু ভালদৰে নিষ্কাশিত, যি চাহ গছৰ বাবে উপযুক্ত আৰু চূণেৰে শুধৰণি কৰা হয়।')
H[192] = ('Soil erosion is worst on steep hill slopes after forest loss, where the monsoon strips the topsoil.',
          'অৰণ্য নষ্ট হোৱাৰ পিছত খৰস্ৰোত পাহাৰীয়া ঢালত মাটি ক্ষয় আটাইতকৈ বেছি, যত বৰষুণে ওপৰৰ মাটি ধুই নিয়ে।')
H[199] = ('Forest is lost in Assam mainly to encroachment, logging and infrastructure expansion.',
          'অসমত অৰণ্য মূলতঃ অধিগ্ৰহণ, গছ কটা আৰু আন্তঃগাঁথনি বিস্তাৰৰ বাবে নষ্ট হয়।')
H[200] = ('The Kaziranga and Nameri landscape is the main protected area for the Asian elephant in Assam.',
          'কাজিৰঙা আৰু নামেৰী অঞ্চল অসমত এছিয়ান হাতীৰ মূল সংৰক্ষিত এলেকা।')
H[204] = ('Burachapori forms part of the Kaziranga rhino landscape on the north bank near Tezpur.',
          'বুঢ়াচাপৰীয়ে তেজপুৰৰ ওচৰত উত্তৰ পাৰে কাজিৰঙাৰ গঁড় এলেকাৰ অংশ গঠন কৰে।')
H[207] = ('Amchang wildlife sanctuary lies just outside Guwahati and protects forest close to the city.',
          'আমচাং অভয়াৰণ্যই গুৱাহাটীৰ ঠিক বাহিৰত অৱস্থিত আৰু চহৰৰ ওচৰৰ অৰণ্য ৰক্ষা কৰে।')
H[208] = ('Assam crude is refined at Digboi, Guwahati and Numaligarh, the three refineries of the state.',
          'অসমৰ অশোধিত তেল ডিগবৈ, গুৱাহাটী আৰু নুমলীগড়ত শোধন কৰা হয়, এই তিনিখন ৰাজ্যৰ শোধনাগাৰ।')
H[210] = ('Assam natural gas goes mainly to power generation and to petrochemical units such as Namrup.',
          'অসমৰ প্ৰাকৃতিক গেছ মূলতঃ বিদ্যুৎ উৎপাদন আৰু নামৰূপৰ দৰে পেট্ৰ'+"'"+'কেমিকেল এককত যায়।')
H[217] = ('Assam handloom is known for muga, eri and pat silk, the golden muga being unique to the state.',
          'অসমৰ হাতেবোৱা কাপোৰ মুগা, এৰী আৰু পাট ৰেচমৰ বাবে জনাজাত, সোণালী মুগা ৰাজ্যৰ নিজা।')
H[220] = ('Tea and agricultural produce are the main exports sent through the land border to Bangladesh.',
          'চাহ আৰু কৃষিজাত সামগ্ৰী বাংলাদেশলৈ স্থল সীমান্তৰে পঠিওৱা মূল ৰপ্তানি।')
H[221] = ('Mankachar and Sutarkandi are the main land customs stations for India-Bangladesh trade in Assam.',
          'মানকাচৰ আৰু সুতাৰকান্দি অসমত ভাৰত-বাংলাদেশ বেপাৰৰ মূল স্থল শুল্ক কেন্দ্ৰ।')
H[223] = ('The Bogibeel bridge carries both rail and road across the Brahmaputra and links the north and south banks.',
          'বগীবিল দলঙে ব্ৰহ্মপুত্ৰৰ ওপৰেৰে ৰেল আৰু পথ দুয়োটা কঢ়িয়াই উত্তৰ আৰু দক্ষিণ পাৰ সংযোগ কৰে।')
H[225] = ('The Naranarayan bridge crosses the Brahmaputra between Goalpara and Dhubri areas.',
          'নৰনাৰায়ণ দলঙে গোৱালপাৰা আৰু ধুবুৰী অঞ্চলৰ মাজত ব্ৰহ্মপুত্ৰ অতিক্ৰম কৰে।')
H[227] = ('The Rangiya division routes trains between Assam and the rest of the country through the Kamakhya junction.',
          'ৰঙিয়া বিভাগে কমাখ্যা জংচনৰে অসম আৰু দেশৰ বাকী অংশৰ মাজত ৰেল চলাচল নিয়ন্ত্ৰণ কৰে।')
H[237] = ('Rural drinking water in Assam comes mainly from tube wells and ring wells.',
          'অসমৰ গ্ৰাম্য খোৱাপানী মূলতঃ টিউবৱেল আৰু ৰিংৱেলৰপৰা আহে।')
H[239] = ('About one third of Assam is flood prone, mostly in the Brahmaputra and Barak plains.',
          'অসমৰ প্ৰায় এক-তৃতীয়াংশ বানপানীৰ সন্মুখীন, বেছিভাগ ব্ৰহ্মপুত্ৰ আৰু বৰাক সমতলত।')
H[242] = ('The 1950 earthquake raised the Brahmaputra bed with silt and changed its course in places.',
          '১৯৫০ৰ ভূমিকম্পে পলসেৰে ব্ৰহ্মপুত্ৰৰ তলি ওপৰলৈ তুলিছিল আৰু কিছুমান ঠাইত গতিপথ সলনি কৰিছিল।')
H[243] = ('Assam is classified as seismic zone V, with some western areas in zone IV.',
          'অসমক ভূমিকম্প অঞ্চল পাঁচত শ্ৰেণীভুক্ত কৰা হয়, কিছুমান পশ্চিম অঞ্চল চাৰিত।')
H[248] = ('The tiger estimate is highest in Kaziranga and Manas, the two large tiger reserves of the state.',
          'বাঘৰ হিচাপ কাজিৰঙা আৰু মানসত সৰ্বাধিক, ৰাজ্যৰ দুখন ডাঙৰ বাঘ সংৰক্ষিত বনাঞ্চল।')
H[251] = ('Deepor Beel is the main wetland bird habitat near Guwahati and a Ramsar site.',
          'দীপৰ বিল গুৱাহাটীৰ ওচৰৰ মূল জলচৰ চৰাইৰ বাসস্থান আৰু ৰামচাৰ স্থান।')
H[256] = ('Tea is grown mainly in the upper Brahmaputra valley, in Dibrugarh, Tinsukia, Sivasagar and Jorhat.',
          'চাহ মূলতঃ ওপৰ ব্ৰহ্মপুত্ৰ উপত্যকাত ডিব্ৰুগড়, তিনিচুকীয়া, শিৱসাগৰ আৰু যোৰহাটত খেতি হয়।')
H[257] = ('Tea grows on well drained uplands and low hills, where water does not stand at the roots.',
          'চাহ ভালদৰে নিষ্কাশিত ওখ ভূমি আৰু সৰু পাহাৰত হয়, যত শিপত পানী জমা নহয়।')
H[259] = ('The second flush gives the strong malty liquor that Assam tea is known for.',
          'দ্বিতীয় ফ্লাছে অসমৰ চাহৰ পৰিচিত শক্তিশালী মল্টি ৰস দিয়ে।')
H[268] = ('Nagaon, Barpeta and Kamrup have the main beel based fisheries of the state.',
          'নগাঁও, বৰপেটা আৰু কামৰূপত ৰাজ্যৰ মূল বিলভিত্তিক মাছপাম আছে।')
H[269] = ('Wetlands decline in Assam mainly through encroachment, siltation and urban waste.',
          'অসমত জলাশয় মূলতঃ অধিগ্ৰহণ, পলস আৰু চহৰৰ আৱৰ্জনাৰ বাবে কমি যায়।')
H[270] = ('Vehicle emissions and road dust are the main sources of city air pollution in Assam.',
          'অসমৰ চহৰত বায়ু প্ৰদূষণৰ মূল উৎস বাহনৰ নিৰ্গমন আৰু পথৰ ধূলি।')
H[278] = ('Deforestation and encroachment in the upper catchments worsen the flood peak in Assam.',
          'ওপৰৰ জলানুসন্ধান অঞ্চলত অৰণ্য নষ্ট আৰু অধিগ্ৰহণে অসমত বানপানীৰ শিখৰ বঢ়ায়।')
H[281] = ('Flood early warning exists so that people and livestock can be moved before the water arrives.',
          'বানপানীৰ পূৰ্ব সতৰ্কবাণী থাকে যাতে পানী অহাৰ আগতে মানুহ আৰু পশুধন স্থানান্তৰ কৰিব পাৰি।')
H[282] = ('Parts of the western and central plain of Assam are drought prone in weak monsoon years.',
          'দুৰ্বল বৰষুণৰ বছৰত অসমৰ পশ্চিম আৰু মধ্য সমতলৰ কিছুমান অংশ খৰাঙৰ সন্মুখীন হয়।')
H[295] = ('Namdapha in Arunachal Pradesh holds four big cat species, including the snow leopard and the tiger.',
          'অৰুণাচলৰ নামদফাত চাৰি প্ৰকাৰৰ ডাঙৰ বাঘৰ প্ৰজাতি আছে, হিম বাঘ আৰু বাঘকে ধৰি।')
H[298] = ('The Naga hills form the watershed between the Brahmaputra system and the Chindwin system of Myanmar.',
          'নাগা পাহাৰে ব্ৰহ্মপুত্ৰ ব্যৱস্থা আৰু ম্যানমাৰৰ চিন্দৱিন ব্যৱস্থাৰ মাজত জলবিভাজিকা গঠন কৰে।')
H[299] = ('The Mikir hills are now called Karbi Anglong, the name used since 1976.',
          'মিকিৰ পাহাৰক এতিয়া কাৰ্বি আংলং বোলা হয়, ১৯৭৬ চনৰপৰা এই নাম ব্যৱহৃত।')
H[300] = ('The North Cachar Hills district is now Dima Hasao, renamed in 2010.',
          'উত্তৰ কাছাৰ পাহাৰ জিলা এতিয়া ডিমা হাছাও, ২০১০ চনত নাম সলনি কৰা হয়।')
H[301] = ('The Bodoland Territorial Region holds Kokrajhar, Chirang, Baksa and Udalguri districts.',
          'বড়োলেণ্ড আঞ্চলিক অঞ্চলত কোকৰাঝাৰ, চিৰাং, বাক্সা আৰু ওদালগুৰি জিলা আছে।')
H[303] = ('The Barak tributaries in Assam include the Sonai, Rukni and Katakhal, all rising in the hills to the south.',
          'অসমত বৰাকৰ উপনদীবোৰৰ ভিতৰত সোণাই, ৰুকিনী আৰু কটাখাল আছে, যি দক্ষিণৰ পাহাৰত উৎপত্তি হয়।')
H[123] = ('The Brahmaputra is the main inland water transport route of Assam, carrying ferries and cargo through the valley.',
          'ব্ৰহ্মপুত্ৰ অসমৰ মূল অন্তৰ্দেশীয় জলপৰিবহন পথ, যি উপত্যকাৰ মাজেৰে ফেৰী আৰু সামগ্ৰী কঢ়িয়ায়।')
H[125] = ('Karimganj town stands on the bank of the Kushiyara, the branch of the Barak that enters Bangladesh nearby.',
          'কৰিমগঞ্জ চহৰ কুশিয়াৰা নদীৰ পাৰত, যি বৰাকৰ শাখা আৰু ওচৰতে বাংলাদেশত সোমায়।')
H[126] = ('Hailakandi is one of the three districts of the Barak valley, along with Cachar and Karimganj.',
          'হাইলাকান্দি বৰাক উপত্যকাৰ তিনিখন জিলাৰ এটা, কাছাৰ আৰু কৰিমগঞ্জৰ সৈতে।')
H[141] = ('Tezpur town stands on the north bank of the Brahmaputra in Sonitpur district.',
          'তেজপুৰ চহৰ শোণিতপুৰ জিলাত ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰত অৱস্থিত।')
H[146] = ('Most of the population of Assam lives in the Brahmaputra valley, where the plain, the towns and the tea gardens are.',
          'অসমৰ বেছিভাগ লোক ব্ৰহ্মপুত্ৰ উপত্যকাত বাস কৰে, যত সমতল, চহৰ আৰু চাহ বাগিচা আছে।')
H[149] = ('Rice and jute are the main crops of the Barak valley besides tea, grown on the flood plain.',
          'চাহৰ বাহিৰে বৰাক উপত্যকাৰ মূল শস্য ধান আৰু পাট, যি বানপীড়িত সমতলত খেতি হয়।')
H[162] = ('The Brahmaputra runs about 640 km inside Assam, from Sadiya to the Dhubri border.',
          'ব্ৰহ্মপুত্ৰ অসমৰ ভিতৰত প্ৰায় ৬৪০ কিলোমিটাৰ বৈ যায়, সাধিয়াৰপৰা ধুবুৰী সীমালৈ।')
H[171] = ('The Disang, also called the Dihing, is a tributary of the Brahmaputra in eastern Assam.',
          'দিচাং, দিহিং নামেৰেও জনাজাত, পূব অসমত ব্ৰহ্মপুত্ৰৰ উপনদী।')
H[197] = ('The Kopou Phul orchid is the state flower of Assam and a symbol used in Bihu songs.',
          'কপৌ ফুল অসমৰ ৰাজ্যিক ফুল আৰু বিহু গীতত ব্যৱহৃত প্ৰতীক।')
H[235] = ('The Namrup thermal power station in Dibrugarh district runs on natural gas and is the main thermal plant of the state.',
          'ডিব্ৰুগড় জিলাৰ নামৰূপ তাপ বিদ্যুৎ কেন্দ্ৰ প্ৰাকৃতিক গেছেৰে চলে আৰু ৰাজ্যৰ মূল তাপ কেন্দ্ৰ।')
