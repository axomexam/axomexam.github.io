"""Batch 1310, medieval Assam: hand facts for the rows the gate and the advice pass flagged,
plus the five rows whose stem or key had to be repaired. Rows not listed keep their text."""
import json

BASE = '/tmp/b1310.json'
QS = json.load(open(BASE, encoding='utf8'))
ROWS = {}

H = {}
H[6] = ('Pratap Singha, the Susengphaa of the chronicles, is the first Ahom king whose Hindu name carried the suffix Singha, and the Ahom kings took Hindu names from his days onward.',
        'প্ৰতাপ সিংহ, বুৰঞ্জীৰ সুচেংফা, তেওঁৱেই প্ৰথম অসমীয়া ৰজা যাৰ হিন্দু নামত সিংহ উপাধি আছিল, তেওঁৰ দিনৰপৰা আহোম ৰজাসকলে হিন্দু নাম লবলৈ ধৰে।',
        'Suhungmung took the Hindu title Swarganarayana, Sukapha ruled long before Hindu titles and Jayadhwaj Singha came after Pratap Singha, so none of them is the first Singha.')
H[11] = ('The first Burmese invasion of Assam came in 1817, when a Burmese force entered the valley in support of an Ahom claimant.',
         'অসমলৈ প্ৰথম বৰ্মীজ আক্ৰমণ ১৮১৭ চনত, যেতিয়া এটা বৰ্মীজ সেনাই এজন আহোম দাবীদাৰক সমৰ্থন কৰি উপত্যকাত প্ৰৱেশ কৰে।',
         'The later invasions came in 1819 and 1821, and 1826 is the year of the treaty of Yandabo, so none of those years is the first invasion.')
H[13] = ('Gadadhar Singha rebuilt the Umananda temple on the Peacock island in the Brahmaputra, which is why the temple is linked with his reign.',
         'গদাধৰ সিংহই ব্ৰহ্মপুত্ৰৰ ময়ূৰ দ্বীপত উমানন্দ মন্দিৰ পুনৰ নিৰ্মাণ কৰায়, সেয়ে মন্দিৰটো তেওঁৰ ৰাজত্বকালৰ সৈতে জড়িত।',
         'Sukapha founded the kingdom, Rudra Singha built at Rangpur and Siva Singha patronised Kamakhya, so none of them rebuilt Umananda.')
H[14] = ('Lora Raja, the boy king, is the name given to Sulikphaa, also called Ratnadhwaj Singha, who ruled in the years around 1679 to 1681.',
         'লৰা ৰজা অৰ্থাৎ শিশু ৰজা বুলি চুলিক্ফাক কোৱা হয়, তেওঁক ৰত্নধ্বজ সিংহ বুলিও জনা যায়, যি প্ৰায় ১৬৭৯ৰপৰা ১৬৮১ লৈ ৰাজত্ব কৰে।',
         'Gadadhar Singha came after him, Pratap Singha and Suhungmung ruled much earlier, so none of them is the boy king.')
H[15] = ('Gadadhar Singha belonged to the Tungkhungia clan, and his line is therefore called the Tungkhungia dynasty of the Ahoms.',
         'গদাধৰ সিংহ টুংখুংগীয়া বংশৰ, সেয়ে তেওঁৰ বংশক আহোমসকলৰ টুংখুংগীয়া ৰাজবংশ বোলা হয়।',
         'The Dihingia, Samuguriya and Parvatiya houses are other Ahom royal houses, so none of them is his clan.')
H[16] = ('The Tungkhungia line of Ahom kings was founded by Gadadhar Singha, whose descendants ruled until the end of the kingdom.',
         'আহোম ৰজাসকলৰ টুংখুংগীয়া বংশ গদাধৰ সিংহই প্ৰতিষ্ঠা কৰে, যাৰ বংশধৰসকলে ৰাজ্যৰ শেষলৈকে ৰাজত্ব কৰে।',
         'Sukapha founded the kingdom itself, Rudra Singha was a Tungkhungia king and not its founder, and Suhungmung belonged to an earlier house.')
H[17] = ('Suremphaa, known as Rajeswar Singha, ruled from 1751 and is remembered for building more temples than any other Ahom king.',
         'চুৰেম্ফা, ৰাজেশ্বৰ সিংহ নামেৰে জনাজাত, ১৭৫১ চনৰপৰা ৰাজত্ব কৰে আৰু আন যিকোনো আহোম ৰজাতকৈ বেছি মন্দিৰ নিৰ্মাণৰ বাবে স্মৰণীয়।',
         'Lachit Borphukan was a commander and not a king, Gadadhar Singha ruled in the 1680s and Sukapha in the thirteenth century.')
H[19] = ('Captain Welsh was sent to Assam in 1792 during the reign of Gaurinath Singha, when the Moamoria rebellion had driven the king from his capital.',
         'কেপ্তেইন ৱেলছ ১৭৯২ চনত গৌৰীনাথ সিংহৰ ৰাজত্বকালত অসমলৈ পঠোৱা হয়, যেতিয়া মোৱামৰীয়া বিদ্ৰোহই ৰজাক ৰাজধানীৰপৰা বিতাড়িত কৰিছিল।',
         'Pratap Singha, Rudra Singha and Purandar Singha ruled in other periods, so none of them was king when Welsh came.')
H[20] = ('The Moamoria rebels belonged to the Mayamara or Moamara satra, the Vaishnava house that the Ahom state had offended.',
         'মোৱামৰীয়া বিদ্ৰোহীসকল মায়ামৰা বা মোৱামৰা সত্ৰৰ, সেই বৈষ্ণৱ ঘৰ যাৰ ওপৰত আহোম ৰাষ্ট্ৰই অপমান কৰিছিল।',
         'The Auniati, Kamalabari and Dakhinpat satras stayed loyal to the court, so none of them is the rebel house.')
H[21] = ('The Koch kingdom was founded by Biswa Singha in the early sixteenth century, and his son Naranarayan raised it to its height.',
         'ষোড়শ শতিকাৰ আৰম্ভণিত বিশ্ব সিংহই কোচ ৰাজ্য প্ৰতিষ্ঠা কৰে, আৰু তেওঁৰ পুত্ৰ নৰনাৰায়ণে ইয়াক শিখৰলৈ নিয়ে।',
         'Naranarayan inherited the kingdom, Chilarai was his general and brother, and Lakshmi Narayan ruled later, so none of them founded it.')
H[22] = ('The Koch general and brother of Naranarayan was Sukladhwaj, known by the title Chilarai, and both names are used for him.',
         'নৰনাৰায়ণৰ ভাই তথা কোচ সেনাপতি আছিল সুক্লধ্বজ, চিলাৰায় উপাধিৰে জনাজাত, আৰু দুয়োটা নাম তেওঁৰ বাবেই ব্যৱহৃত।',
         'Biswa Singha was the founder and Naranarayan the king, so neither of them is the general called Chilarai.')
H[23] = ('The Kamakhya temple was rebuilt in its present form during the reign of the Koch king Naranarayan, in the sixteenth century.',
         'বৰ্তমান ৰূপত কামাখ্যা মন্দিৰ ষোড়শ শতিকাত কোচ ৰজা নৰনাৰায়ণৰ ৰাজত্বকালত পুনৰ নিৰ্মাণ কৰা হয়।',
         'Biswa Singha founded the Koch line, Chilarai was a general and Rudra Singha ruled the Ahoms, so none of them rebuilt Kamakhya.')
H[24] = ('The Chutiya kingdom lay in eastern Assam around Sadiya, and the Ahoms annexed it in the sixteenth century.',
         'চুতীয়া ৰাজ্য পূব অসমত সাদিয়াৰ আশে-পাশে আছিল, আৰু ষোড়শ শতিকাত আহোমসকলে ইয়াক অধিকাৰ কৰে।',
         'The Barak valley, the Kamrup plains and the Karbi hills were held by other powers, so none of them is the Chutiya region.')
H[25] = ('The Kachari kingdom of the hills is also called the Dimasa kingdom, and its early capital was at Dimapur.',
         'পাহাৰৰ কছাৰী ৰাজ্যক ডিমাছা ৰাজ্য বুলিও কোৱা হয়, আৰু তাৰ প্ৰথম ৰাজধানী ডিমাপুৰত আছিল।',
         'The Chutiya, Koch and Jaintia kingdoms are separate states, so none of them is the other name of the Kachari kingdom.')
H[26] = ('The early capital of the Kachari or Dimasa kingdom was Dimapur, before the capital moved to Maibong and then to Khaspur.',
         'কছাৰী বা ডিমাছা ৰাজ্যৰ প্ৰথম ৰাজধানী ডিমাপুৰ আছিল, তাৰ পিছত ৰাজধানী মাইবঙলৈ আৰু শেষত খাসপুৰলৈ যায়।',
         'Garhgaon, Rangpur and Sivasagar are Ahom capitals, so none of them is a Kachari capital.')
H[27] = ('Suhungmung was the first Ahom king to take a Hindu title, Swarganarayana, and he expanded the kingdom over the Chutiya and Kachari lands.',
         'সুহুংমুং প্ৰথম আহোম ৰজা যি হিন্দু উপাধি স্বৰ্গনাৰায়ণ লয়, আৰু তেওঁ চুতীয়া আৰু কছাৰী অঞ্চললৈ ৰাজ্য বিস্তাৰ কৰে।',
         'Pratap Singha came later, Sukapha founded the kingdom and Suklenmung succeeded Suhungmung, so none of them is the first with a Hindu title.')
H[28] = ('Suklenmung, the son of Suhungmung, is credited with building the Garhgaon capital in the sixteenth century.',
         'সুহুংমুঙৰ পুত্ৰ সুক্লেংমুঙে ষোড়শ শতিকাত গড়গাঁও ৰাজধানী নিৰ্মাণ কৰাৰ কৃতিত্ব পায়।',
         'Suhungmung ruled at Bakata, Gadadhar Singha ruled in the 1680s and Pramatta Singha built the Rang Ghar, so none of them built Garhgaon.')
H[31] = ('Sukapha came from Mong Mao in present day Yunnan before he entered Assam, and his followers were Tai speaking.',
         'অসমত প্ৰৱেশৰ আগতে চুকাফা বৰ্তমান য়ুন্নানৰ মঙ মাওৰপৰা আহিছিল, আৰু তেওঁৰ অনুগামীসকলে টাই ভাষা কৈছিল।',
         'Mongol China, Tibet and Bengal are other regions, so none of them is the homeland named in the chronicles.')
H[40] = ('Mir Jumla reached Garhgaon in 1663 and forced a humiliating treaty, but the Mughals could not hold the valley and withdrew.',
         'মিৰ জুমলাই ১৬৬৩ চনত গড়গাঁও পালেগৈ আৰু অপমানজনক সন্ধি বলবৎ কৰে, কিন্তু মোগলে উপত্যকা ৰাখিব নোৱাৰি উভতি যায়।',
         'The Mughals did not annex Assam, did not convert its kings and did not stay for a century, so those claims are wrong.')
H[42] = ('The Burmese occupation before 1826 brought forced labour, plunder and flight, and the valley lost much of its population.',
         '১৮২৬ৰ আগৰ বৰ্মীজ দখলদাৰীত জবৰদস্তি শ্ৰম, লুটপাট আৰু পলায়ন ঘটিছিল, আৰু উপত্যকাই বহু জনসংখ্যা হেৰুৱায়।',
         'It did not bring prosperity, new industries or a settled peace, so those descriptions are the opposite of the record.')
H[61] = ('The Moamoria rebellion seriously weakened Ahom royal authority over decades, drained the treasury and left the state open to Burmese intervention.',
         'মোৱামৰীয়া বিদ্ৰোহই দশকজুৰি আহোম ৰাষ্ট্ৰক জোকাৰি যায়, ৰাজকোষ শুকুৱায় আৰু বৰ্মীজ হস্তক্ষেপৰ বাট মুকলি কৰে।',
         'The other choices describe effects that belong to other events, so none of them fits the rebellion.')
H[101] = ('Garhgaon grew into a large capital with palaces, offices and a mint, which is why the chronicles describe it as a city.',
         'গড়গাঁও প্ৰাসাদ, কাৰ্যালয় আৰু টকশালেৰে এখন ডাঙৰ ৰাজধানীলৈ বাঢ়ি উঠে, সেয়ে বুৰঞ্জীয়ে ইয়াক নগৰ বুলি বৰ্ণনা কৰে।',
         'It was not a market village, a hill fort or a religious centre only, so none of those descriptions fits.')
H[102] = ('Rotating paik labour spread public work across many households, so no single village carried the whole burden.',
         'পাইক শ্ৰমৰ পালাই বহু পৰিয়ালৰ মাজত ৰাজহুৱা কাম বিলাই দিয়ে, সেয়ে এটা গাঁৱে গোটেই ভাৰ বহন নকৰে।',
         'It did not concentrate work in the capital, abolish dues or free households from service, so those aims are wrong.')
H[106] = ('Several claimants to the throne in quick succession weakened central authority and invited factional rule at court.',
         'কম সময়ৰ ভিতৰতে কেইবাজনো ৰাজপাটৰ দাবীদাৰে কেন্দ্ৰীয় কৰ্তৃত্ব দুৰ্বল কৰি দৰবাৰত দলীয় শাসন মাতি আনে।',
         'The decline was not caused by a single strong king, by the satras alone or by trade collapse, so those causes are wrong.')
H[107] = ('The Ahom frontier policy towards the Naga and other hill groups mixed tribute, barter trade and occasional armed expeditions.',
         'নাগা আৰু আন পাহাৰীয়া গোষ্ঠীৰ প্ৰতি আহোম সীমান্ত নীতিত কৰ, বিনিময় বাণিজ্য আৰু মাজে মাজে সশস্ত্ৰ অভিযান মিলাই আছিল।',
         'Direct administration, complete withdrawal and conversion were not the methods used, so none of them describes the frontier.')
H[117] = ('The Phukan and Barua offices together formed the core of the civil and military administration of the Ahom state.',
         'ফুকন আৰু বৰুৱা পদে একেলগে আহোম ৰাষ্ট্ৰৰ অসামৰিক আৰু সামৰিক প্ৰশাসনৰ মূল গঠন কৰিছিল।',
         'They were not priestly posts, revenue clerks only or village headmen, so those descriptions are too narrow.')
H[120] = ('A khel was headed by a kheldar, the officer who kept its roll and answered for its service.',
         'এটা খেলৰ মুৰব্বী আছিল খেলদাৰ, যি তাৰ তালিকা ৰাখিছিল আৰু তাৰ সেৱাৰ বাবে দায়বদ্ধ আছিল।',
         'The Borphukan, Barbarua and Satradhikar held other charges, so none of them headed a khel.')
H[121] = ('The Sadiyal Khel was a group exempted or assigned to a specific duty, set apart from the ordinary rotation of paiks.',
         'সাদিয়াল খেল আছিল বিশেষ কামৰ বাবে নিৰ্ধাৰিত পাইকৰ দল, সাধাৰণ পালিৰ বাবে নহয়।',
         'The other choices name bodies of a different kind, so none of them describes this khel.')
H[126] = ('Rangpur, the Ahom capital built by Rudra Singha, later grew into the town known as Sivasagar.',
         'ৰুদ্ৰ সিংহই সজা আহোম ৰাজধানী ৰংপুৰ পিছত শিৱসাগৰ নামেৰে জনাজাত নগৰলৈ পৰিণত হয়।',
         'Jorhat, Garhgaon and Charaideo kept their own names, so none of them is the later name of Rangpur.')
H[127] = ('Rudra Singha mother and his queen are remembered for their patronage of temples, tanks and learned men at the capital.',
         'ৰুদ্ৰ সিংহৰ মাতৃ আৰু ৰাণী ৰাজধানীত মন্দিৰ, পুখুৰী আৰু পণ্ডিতসকলৰ পৃষ্ঠপোষকতাৰ বাবে স্মৰণীয়।',
         'They are not remembered for military command, for trade or for diplomacy, so those descriptions are wrong.')
H[128] = ('Siva Singha is remembered for the temples and tanks of Rangpur and for his patronage of Sanskrit learning.',
         'শিৱ সিংহ ৰংপুৰৰ মন্দিৰ আৰু পুখুৰী, লগতে সংস্কৃত শিক্ষাৰ পৃষ্ঠপোষকতাৰ বাবে স্মৰণীয়।',
         'He is not remembered for founding the kingdom, for the treaty of Yandabo or for the paik reform, so those claims are wrong.')
H[131] = ('At Itakhuli in 1682 the Ahom forces defeated the Mughals and recovered Guwahati, which is why the Manas became the frontier.',
         '১৬৮২ চনত ইটাখুলিত আহোম সেনাই মোগলক পৰাস্ত কৰি গুৱাহাটী উদ্ধাৰ কৰে, সেয়ে মনাহ নদী সীমান্ত হয়।',
         'The Burmese, the Koch and the British were not the opponents at Itakhuli, so none of them fits the battle.')
H[133] = ('Gadadhar Singha is also known by his Tai name Supatpha, the name he bore before he took the Hindu title.',
         'গদাধৰ সিংহক তেওঁৰ টাই নাম চুপাট্ফা বুলিও জনা যায়, হিন্দু উপাধি লোৱাৰ আগতে তেওঁ এই নামেৰে আছিল।',
         'Sukapha, Sulikpha and Suhungmung are other kings with other Tai names, so none of them is Gadadhar Singha.')
H[134] = ('The Ahom king called Lora Raja, the boy king, was Sulikphaa, who ruled briefly before Gadadhar Singha took the throne.',
         'লৰা ৰজা বুলি জনাজাত আহোম ৰজা আছিল চুলিক্ফা, যি গদাধৰ সিংহ ৰজা হোৱাৰ আগতে অলপ দিন ৰাজত্ব কৰে।',
         'Gadadhar Singha, Pratap Singha and Suhungmung ruled at other times, so none of them is the boy king.')
H[135] = ('Sujinpha, a prince of the Samuguriya house, ruled for about twenty days in 1674 before he was killed.',
         'সমুগুৰীয়া বংশৰ ৰাজকুমাৰ চুজিন্ফাই ১৬৭৪ চনত প্ৰায় বিশ দিন ৰাজত্ব কৰি হত্যাৰ সন্মুখীন হয়।',
         'Suhungmung, Sukapha and Lachit belong to other periods and other roles, so none of them is the short lived king of 1674.')
H[138] = ('Jorhat was the last Ahom capital before the British annexation, after the court moved there from Rangpur in the late eighteenth century.',
         'ব্ৰিটিছ অধিগ্ৰহণৰ আগৰ শেষ আহোম ৰাজধানী আছিল যোৰহাট, অষ্টাদশ শতিকাৰ শেষত দৰবাৰ ৰংপুৰৰপৰা তালৈ যায়।',
         'Rangpur, Garhgaon and Charaideo were capitals at earlier dates, so none of them was the last capital.')
H[140] = ('Before Vaishnava influence the Ahoms followed their own Tai religion of ancestor and spirit worship, served by the Deodhai and Bailung priests.',
         'বৈষ্ণৱ প্ৰভাৱৰ আগতে আহোমসকলে পূৰ্বপুৰুষ আৰু আত্মা পূজাৰ নিজৰ টাই ধৰ্ম পালন কৰিছিল, যাৰ পুৰোহিত আছিল দেওধাই আৰু বাইলুং।',
         'Islam, Buddhism and Saivism were not the early Ahom religion, so none of them fits the pre Vaishnava period.')
H[141] = ('The Deodhai and Bailung were the Ahom priests who conducted the traditional rites and kept the chronicles.',
         'দেওধাই আৰু বাইলুং আছিল আহোম পুৰোহিত, যি পৰম্পৰাগত ৰীতি চলাইছিল আৰু বুৰঞ্জী ৰাখিছিল।',
         'The Phukan, Barua and Gohain were secular officers, so none of them is the priestly class.')
H[147] = ('Ahom market centres were the hats and bazaars held at fixed places and times, where produce and dues changed hands.',
         'আহোম বজাৰ কেন্দ্ৰ আছিল নিৰ্দিষ্ট ঠাই আৰু সময়ত বহা হাট-বজাৰ, যত শস্য আৰু কৰ বিনিময় হৈছিল।',
         'Forts, temples and ferries were other kinds of site, so none of them is the name of a market centre.')
H[150] = ('Ahom agriculture rested mainly on wet rice cultivation in the flooded plains of the Brahmaputra valley.',
         'আহোম কৃষি মূলতঃ ব্ৰহ্মপুত্ৰ উপত্যকাৰ বানপানীৰ সমতলত তলনীয়া ধানৰ খেতিৰ ওপৰত নিৰ্ভৰশীল আছিল।',
         'Tea, jute and cotton were not the staple crops of the Ahom peasant, so none of them is the base of the agrarian economy.')
H[153] = ('Disputes in the Ahom country were usually heard first at the village or khel level before they reached higher officers.',
         'আহোম ৰাষ্ট্ৰত বিবাদ সাধাৰণতে প্ৰথমে গাঁও বা খেল পৰ্যায়ত শুনা হৈছিল, তাৰ পিছতহে ওখ বিষয়াসকলৰ ওচৰলৈ গৈছিল।',
         'The royal court, the satra and the Mughal courts were not the first forum, so none of them is where disputes began.')
H[166] = ('Every adult male commoner in the Ahom state was enrolled as a paik, bound to give labour and military service in rotation.',
         'আহোম ৰাষ্ট্ৰৰ প্ৰতিজন প্ৰাপ্তবয়স্ক পুৰুষ সাধাৰণ লোক পাইক হিচাপে তালিকাভুক্ত আছিল, যি পালি মতে শ্ৰম আৰু সামৰিক সেৱা দিব লাগিছিল।',
         'Only nobles, only priests or only traders would leave the mass of peasants out, so none of those descriptions fits.')
H[182] = ('Ahom relations with the Dimasa Kachari kingdom mixed open conflict with matrimonial alliances and boundary settlements.',
         'ডিমাছা কছাৰী ৰাজ্যৰ সৈতে আহোম সম্পৰ্কত মুকলি সংঘাত, বৈবাহিক সম্পৰ্ক আৰু সীমা নিৰ্ধাৰণ মিলাই আছিল।',
         'Permanent alliance, total subjection and complete isolation were not the pattern, so none of them describes the relation.')
H[203] = ('Bihu follows the agricultural calendar of sowing and harvest, which is why the Ahom state and the villages shared its cycle.',
         'বিহু বোৱা আৰু চপোৱাৰ কৃষি বৰ্ষপঞ্জী অনুসৰণ কৰে, সেয়ে আহোম ৰাষ্ট্ৰ আৰু গাঁৱে ইয়াৰ চক্ৰ ভাগ কৰিছিল।',
         'It is not a court ceremony, a Buddhist festival or a harvest of tea, so those descriptions are wrong.')
H[224] = ('The satras survived annexation because the British left their lands, customs and religious authority largely undisturbed.',
         'অধিগ্ৰহণৰ পিছতো সত্ৰসমূহ ৰক্ষা পায়, কাৰণ ব্ৰিটিছে তেওঁলোকৰ ভূমি, ৰীতি আৰু ধৰ্মীয় কৰ্তৃত্ব প্ৰায় অক্ষুণ্ণ ৰাখিছিল।',
         'The British did not confiscate the satra lands, abolish the satras or convert them into schools, so those claims are wrong.')
H[236] = ('Ahom coinage helps historians because the coins carry the king name and date, and their spread shows trade and minting activity.',
         'আহোম মুদ্ৰাই ইতিহাসবিদক সহায় কৰে, কাৰণ মুদ্ৰাত ৰজাৰ নাম আৰু তাৰিখ থাকে, আৰু বিস্তাৰে বাণিজ্য আৰু টকশালৰ কাম দেখুৱায়।',
         'The coins were not used for temple ritual, land measurement or military pay only, so those descriptions are too narrow.')
H[240] = ('Ahom road building linked the capital with frontier posts and market towns, which helped both troops and trade move.',
         'আহোম পথ নিৰ্মাণে ৰাজধানীক সীমান্ত চকী আৰু বজাৰ নগৰৰ সৈতে সংযোগ কৰিছিল, যাৰ পৰা সেনা আৰু বাণিজ্য দুয়ো চলিছিল।',
         'The roads were not built for religious pilgrimage, for the Mughals or for tea transport, so none of those purposes is right.')
H[243] = ('The annual flood left silt on the plains, and that silt renewed the fertility on which Ahom rice cultivation depended.',
         'বছৰেকীয়া বানপানীয়ে সমতলত পলসি এৰি যায়, আৰু সেই পলসিয়ে আহোম ধান খেতি নিৰ্ভৰশীল উৰ্বৰতা নবীকৰণ কৰে।',
         'The floods did not supply irrigation water in winter, fuel or fish alone, so none of those is the agricultural benefit.')
H[252] = ('Boats carried troops, goods and messages along the Brahmaputra, so boat building was a strategic industry of the Ahom state.',
         'নাওৱে ব্ৰহ্মপুত্ৰৰে সেনা, সামগ্ৰী আৰু বাৰ্তা কঢ়িয়াইছিল, সেয়ে নাও নিৰ্মাণ আহোম ৰাষ্ট্ৰৰ কৌশলগত উদ্যোগ আছিল।',
         'Boats were not used only for fishing, for the royal family or for the satras, so those descriptions are too narrow.')
H[253] = ('The Ahom war boat was a war canoe with rowers and fighters, rowed by many oarsmen and built for river battles.',
         'আহোম যুদ্ধৰ নাও আছিল বহু মাঙনিৰে বোৱা ডাঙৰ ডুবি, যত যোদ্ধা উঠিছিল, নদীৰ যুদ্ধৰ বাবে সজা।',
         'The other choices name vessels of a later age or another purpose, so none of them is the war boat.')
H[265] = ('Using local chiefs as intermediaries let the Ahom state govern distant areas with few officials of its own.',
         'স্থানীয় মুৰব্বীক মধ্যস্থক হিচাপে ব্যৱহাৰ কৰি আহোম ৰাষ্ট্ৰই নিজৰ অলপ বিষয়াৰে দূৰৱৰ্তী অঞ্চল শাসন কৰিব পাৰিছিল।',
         'It did not remove local chiefs, replace them with Mughal officers or end tribute, so those claims are wrong.')
H[270] = ('The monsoon months, when movement and warfare were difficult, were used for administration, construction and diplomacy at the capital.',
         'বৰ্ষাকালত চলাচল আৰু যুদ্ধ কঠিন হোৱাৰ বাবে সেই সময় ৰাজধানীত প্ৰশাসন, নিৰ্মাণ আৰু কূটনীতিৰ কামত ব্যৱহাৰ হৈছিল।',
         'The monsoon was not the season of campaigns, of harvest or of tribute collection, so none of those fits.')
H[209] = ('Gadadhar Singha came into conflict with the Vaishnava satras and persecuted their mahantas, leaning towards Saktism instead.',
         'গদাধৰ সিংহ বৈষ্ণৱ সত্ৰৰ সৈতে সংঘাতত লিপ্ত হয় আৰু তেওঁলোকৰ মহন্তসকলক নিপীড়ন কৰে, শাক্ত ধৰ্মৰ প্ৰতি ঝোঁক লয়।',
         'Sukapha, Purandar Singha and the sixteenth century kings did not lead this persecution, so none of them fits the row.')
