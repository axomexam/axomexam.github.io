"""Batch 1289, DHS/DME geography: the page sentence that decides each row.

`v` is `page` when the sentence below states the answer outright and `rule` when the page gives the
pieces and the answer follows from them. Rows 2, 11 and 53 were reworded in place, because the old
stems were ambiguous or printed their own answer; row 57 carried a wrong key (Assam has seven
national parks, not eight) and row 70 rests on current official output rather than the 2001-02 table
quoted by the Cotton article.
"""
ROWS = {}

ROWS[0] = dict(t='Forest cover by state in India', u='https://en.wikipedia.org/wiki/Forest_cover_by_state_in_India',
 q='Madhya Pradesh had the highest forest cover by area followed by Arunachal Pradesh.', v='page',
 f='The Forest Survey of India ranks Madhya Pradesh first in forest cover by area and Arunachal Pradesh second, because the state holds about 77,000 sq km of forest even though its percentage cover is lower than that of the north-eastern states',
 w='Arunachal Pradesh has a larger share of its land under forest but a smaller absolute area, and Odisha and Chhattisgarh come further down the table, so neither of them can take the first rank',
 c='Madhya Pradesh has the largest forest cover by area in India',
 fa='ভাৰতৰ বন আৱৰণৰ হিচাপত মধ্যপ্ৰদেশৰ বনৰ মাটিকালি আটাইতকৈ বেছি আৰু অৰুণাচল প্ৰদেশ দ্বিতীয়, কাৰণ ৰাজ্যখনত প্ৰায় ৭৭,০০০ বৰ্গ কিলোমিটাৰ বন আছে যদিও শতাংশ হিচাপত উত্তৰ-পূবৰ ৰাজ্যতকৈ কম',
 wa='অৰুণাচল প্ৰদেশত বনৰ শতাংশ বেছি কিন্তু মুঠ মাটিকালি কম, আনহাতে ওড়িশা আৰু ছত্তীশগড় তালিকাত বহু তলত, গতিকে সেই দুয়োখনৰ কোনোটোৱেই প্ৰথম স্থান নাপায়',
 ca='মধ্যপ্ৰদেশত ভাৰতৰ আটাইতকৈ বেছি বনাঞ্চল আছে')

ROWS[1] = dict(t='Green Revolution in India', u='https://en.wikipedia.org/wiki/Green_Revolution_in_India',
 q='Major milestones in this undertaking were the development of high-yielding varieties of wheat', v='page',
 f='The Green Revolution of the 1960s was built on high-yielding varieties of wheat, first in Punjab, Haryana and western Uttar Pradesh, because wheat answered fastest to assured canal water and fertiliser',
 w='Rice and pulses gained from the same package only later, and oilseeds were taken up by a separate Yellow Revolution in the 1980s, so none of them was the crop the programme was built around',
 c='Wheat was the crop at the centre of the Green Revolution in India',
 fa='১৯৬০ৰ দশকৰ সেউজ বিপ্লৱ ঘাইকৈ ঘেঁহুৰ উচ্চ উৎপাদনশীল জাতৰ ওপৰত ৰচিত হৈছিল, প্ৰথমে পঞ্জাব, হাৰিয়ানা আৰু পশ্চিম উত্তৰ প্ৰদেশত, কাৰণ নিগনিৰ পানী আৰু সাৰৰ প্ৰতি ঘেঁহুৱে আটাইতকৈ সোনকালে সঁহাৰি দিছিল',
 wa='ধান আৰু মাহজাতীয় শস্যই একেটা কাৰ্যসূচীৰ পৰা পাছতহে লাভ পাইছিল, আৰু তেলজাতীয় শস্য ১৯৮০ৰ দশকৰ সুকীয়া হালধীয়া বিপ্লৱৰ বিষয় আছিল, গতিকে সেইবোৰৰ কোনোটোৱেই এই কাৰ্যসূচীৰ মূল শস্য নহয়',
 ca='ভাৰতৰ সেউজ বিপ্লৱৰ মূল শস্য আছিল ঘেঁহু')

ROWS[2] = dict(t='Krishna River', u='https://en.wikipedia.org/wiki/Krishna_River',
 q='The Krishna-Godavari delta is known as "Rice Granary of India".', v='page',
 f='The Krishna-Godavari delta is called the Rice Granary of India because the two rivers lay down deep alluvium and the Prakasam Barrage canals spread water over it, which makes the delta the densest rice tract of the country',
 w='Punjab grows wheat rather than rice, Kerala has a wet climate but little level land for paddy, and West Bengal lies outside this delta, so none of them fits the granary name',
 c='The Krishna-Godavari delta, the Rice Granary of India, lies in Andhra Pradesh',
 fa='কৃষ্ণা-গোদাবৰী ব-দ্বীপক ভাৰতৰ ধানৰ ভঁৰাল বোলা হয়, কাৰণ দুয়োখন নদীয়ে গভীৰ পলস মাটি জমা কৰে আৰু প্ৰকাশম বেৰেজৰ খালে তাত পানী বিস্তাৰ কৰে, যাৰ ফলত এই ব-দ্বীপ দেশৰ আটাইতকৈ ঘন ধান খেতিৰ অঞ্চল হয়',
 wa='পঞ্জাবত ঘেঁহু হয়, ধান নহয়, কেৰালাত বৰষুণ বেছি যদিও সমতল মাটি কম, আৰু পশ্চিম বংগ এই ব-দ্বীপৰ বাহিৰত, গতিকে সেইবোৰৰ কোনোটোৱেই ভঁৰালৰ নামৰ যোগ্য নহয়',
 ca='কৃষ্ণা-গোদাবৰী ব-দ্বীপ অন্ধ্ৰ প্ৰদেশত আছে')

ROWS[3] = dict(t='Jamshedpur', u='https://en.wikipedia.org/wiki/Jamshedpur',
 q="nickname = 'Steel City of India'", v='page',
 f='Jamshedpur carries the name Steel City because Tata Iron and Steel set its first works there in 1907 beside the Subarnarekha and the Kharkai, and the town grew around that single plant',
 w='Bhilai, Durgapur and Rourkela also have steel plants, but those were built in the 1950s under the second five-year plan, and none of them carries the older nickname',
 c='Jamshedpur is the city known as the Steel City of India',
 fa='যমশেদপুৰক ইস্পাত নগৰী বোলা হয়, কাৰণ ১৯০৭ চনত টাটা আয়ৰ এণ্ড ষ্টিলে সুবৰ্ণৰেখা আৰু খৰকৈ নদীৰ কাষত নিজৰ প্ৰথম কাৰখানা তাত স্থাপন কৰিছিল আৰু নগৰখন সেই কাৰখানাৰ চাৰিওফালে গঢ় লৈ উঠিছিল',
 wa='ভিলাই, দুৰ্গাপুৰ আৰু ৰাউৰকেলাতো ইস্পাত কাৰখানা আছে, কিন্তু সেইবোৰ ১৯৫০ৰ দশকত দ্বিতীয় পঞ্চবৰ্ষীয় পৰিকল্পনাৰ অধীনত নিৰ্মাণ হৈছিল, গতিকে সেইবোৰৰ কোনোটোৱেই পুৰণি উপনামটো নাপায়',
 ca='ভাৰতৰ ইস্পাত নগৰী হৈছে যমশেদপুৰ')

ROWS[4] = dict(t='Great Himalayas', u='https://en.wikipedia.org/wiki/Great_Himalayas',
 q='The Great Himalayas (also known as Greater Himalayas, Inner Himalayas, or Himadri) is one of the four parallel sub-ranges of the Himalayas.', v='page',
 f='The Great Himalayas are also called the Greater Himalayas, the Inner Himalayas or Himadri, the snowbound range that carries the highest peaks of the system',
 w='The Trans-Himalaya lies beyond the Indus-Tsangpo suture, the Middle Himalaya is the lower Pir Panjal band and the Shiwaliks are the outermost foothills, so none of those three is Himadri',
 c='Himadri is another name for the Great or Greater Himalaya',
 fa='মহা হিমালয়ক বৃহত্তৰ হিমালয়, অন্তৰ্গত হিমালয় বা হিমাদ্ৰি বুলিও কোৱা হয়; এই শ্ৰেণীটোৱেই চিৰবৰফেৰে ঢকা আৰু পৰ্বতশ্ৰেণীৰ আটাইতকৈ ওখ শৃংগবোৰ ধাৰণ কৰে',
 wa='পাৰ-হিমালয় সিন্ধু-চাংপো চিলাৰ সিপাৰে, মধ্য হিমালয় নিম্ন পীৰ পাঞ্জাল শ্ৰেণী আৰু শিৱালিক আটাইতকৈ বাহিৰৰ পাহাৰশাৰী, গতিকে সেই তিনিওটাৰ কোনোটোৱেই হিমাদ্ৰি নহয়',
 ca='হিমাদ্ৰি মহা বা বৃহত্তৰ হিমালয়ৰ আন এটা নাম')

ROWS[5] = dict(t='Brahmaputra River', u='https://en.wikipedia.org/wiki/Brahmaputra_River',
 q='other_name = Yarlung Tsangpo, Siang, Dihang', v='page',
 f='The Brahmaputra crosses southern Tibet as the Yarlung Tsangpo before it breaks through the Himalaya, so Tsangpo is the name it carries upstream of India',
 w='Siang and Dihang are the names it takes in Arunachal Pradesh, Jamuna is its name in Bangladesh and the Meghna is a different river of the delta, so none of them is the Tibetan name',
 c='In Tibet the Brahmaputra is called the Tsangpo',
 fa='ব্ৰহ্মপুত্ৰই হিমালয় ভাঙি ওলোৱাৰ আগতে দক্ষিণ তিব্বতৰ মাজেৰে য়াৰলুং চাংপো নামেৰে বৈ যায়, গতিকে ভাৰতত সোমোৱাৰ আগলৈকে ই চাংপো নামে পৰিচিত',
 wa='চিয়াং আৰু দিহাং অৰুণাচল প্ৰদেশত ইয়াৰ নাম, বাংলাদেশত ইয়াৰ নাম যমুনা, আৰু মেঘনা ব-দ্বীপৰ আন এখন সুকীয়া নদী, গতিকে সেইবোৰৰ কোনোটোৱেই তিব্বতীয় নাম নহয়',
 ca='তিব্বতত ব্ৰহ্মপুত্ৰক চাংপো বোলা হয়')

ROWS[6] = dict(t='Coffee production in India', u='https://en.wikipedia.org/wiki/Coffee_production_in_India',
 q='Coffee production in India is dominated in the hill tracts of South Indian states, with Karnataka accounting for 71%', v='page',
 f='Karnataka grows about 71 per cent of the Indian coffee crop, in the hill tracts of Kodagu, Chikmagalur and Hassan, which is why it leads the other southern states by a wide margin',
 w='Kerala follows with about 21 per cent and Tamil Nadu with 5, while Andhra Pradesh grows almost none, so none of them is the leading producer',
 c='Karnataka is the largest coffee producing state of India',
 fa='কৰ্ণাটকত ভাৰতৰ প্ৰায় ৭১ শতাংশ কফি উৎপন্ন হয়, কোডাগু, চিকমাগালুৰ আৰু হাছানৰ পাহাৰীয়া অঞ্চলত, সেয়ে বাকী দক্ষিণৰ ৰাজ্যতকৈ ই বহু আগবঢ়া',
 wa='কেৰালাৰ অংশ প্ৰায় ২১ শতাংশ আৰু তামিলনাডুৰ ৫ শতাংশ, আনহাতে অন্ধ্ৰ প্ৰদেশত প্ৰায় নহয়েই, গতিকে সেইবোৰৰ কোনোটোৱেই শীৰ্ষ উৎপাদক নহয়',
 ca='ভাৰতৰ আটাইতকৈ বেছি কফি উৎপাদন কৰা ৰাজ্য কৰ্ণাটক')

ROWS[7] = dict(t='Kaziranga National Park', u='https://en.wikipedia.org/wiki/Kaziranga_National_Park',
 q='Located on the edge of the Brahmaputra River', v='page',
 f='Kaziranga lies along the southern edge of the Brahmaputra, and the yearly floods of that river renew the grassland and the beels on which the rhinos depend',
 w='The Kopili and the Dhansiri are southern tributaries that touch the fringes of the park, and the Barak drains the far south of Assam, so none of them is the river the park borders',
 c='Kaziranga National Park stands on the bank of the Brahmaputra',
 fa='কাজিৰঙা ব্ৰহ্মপুত্ৰৰ দক্ষিণ কাষেৰে বিস্তৃত, আৰু এই নদীৰ বাৰ্ষিক বানপানীয়ে গঁড়ৰ নিৰ্ভৰশীল ঘাঁহনি আৰু বিলবোৰ নতুনকৈ সজীৱ কৰি তোলে',
 wa='কপিলী আৰু ধনশিৰি দক্ষিণৰ উপনদী, সেইবোৰে উদ্যানখনৰ কাষ চুই যায়, আৰু বৰাক নামে অসমৰ দূৰ দক্ষিণ অঞ্চলত বৈ যায়, গতিকে সেইবোৰৰ কোনোটোৱেই উদ্যানখনে সীমা কৰা নদী নহয়',
 ca='কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যান ব্ৰহ্মপুত্ৰৰ পাৰত অৱস্থিত')

ROWS[8] = dict(t='দেওহাঁহ', u='https://as.wikipedia.org/wiki/দেওহাঁহ',
 q='name = দেওহাঁহ White-winged Duck', v='page',
 f='Assamese speakers call the white-winged duck Deo hah (Deohah), literally the duck of the gods, and that is the title of its article on the Assamese Wikipedia',
 w='Raj hanh is the bar-headed goose, khaondua is the whistling teal and madan bhorol is another waterbird of the beels, so none of them is the white-winged duck',
 c='The white-winged wood duck is called deo hah in Assamese',
 fa='অসমীয়াত বগা-ডেউকা হাঁহক দেওহাঁহ বোলা হয়, অৰ্থাৎ দেৱতাৰ হাঁহ, আৰু অসমীয়া ৱিকিপিডিয়াত ইয়াৰ প্ৰবন্ধৰ শিৰোনামো এইয়েই',
 wa='ৰাজ হাঁহ মানে বৰমূৰীয়া হাঁহ, খাওন্দুৱা মানে চিলাবলি হাঁহ, আৰু মদন ভৰল বিলৰ আন এবিধ জলচৰ, গতিকে সেইবোৰৰ কোনোটোৱেই বগা-ডেউকা হাঁহ নহয়',
 ca='বগা-ডেউকা হাঁহক অসমীয়াত দেওহাঁহ বোলে')

ROWS[9] = dict(t='Rain shadow', u='https://en.wikipedia.org/wiki/Rain_shadow',
 q='Leeward side of a mountain range', v='page',
 f='Air sheds its moisture while climbing the windward slope, so the leeward side, the rain shadow, stays dry and gets far less rain than the face turned to the wind',
 w='The windward side takes the heavy rain, and the summit and the two flanks cannot share one rainfall figure, so neither of those choices describes a rain shadow',
 c='The leeward side of a mountain is the rain shadow area',
 fa='বায়ু বতাহৰ দিশে থকা ঢালত উঠি যাওঁতে নিজৰ জলীয় অংশ হেৰুৱায়, গতিকে বতাহৰ বিপৰীত ফালে, অৰ্থাৎ বৰষুণৰ ছাঁ অঞ্চলত, শুকান হৈ থাকে আৰু বতাহৰ মুখী ফালতকৈ বহুত কম বৰষুণ পায়',
 wa='বতাহৰ মুখী ফালে ধাৰাসাৰ বৰষুণ পায়, আৰু শৃংগ আৰু দুয়ো কাষৰ ঢালে একে বৰষুণৰ হিচাপ নিদিয়ে, গতিকে সেই দুয়োটা বিকল্পই বৰষুণৰ ছাঁ নুবুজায়',
 ca='পৰ্বতৰ বতাহৰ বিপৰীত ফালেই বৰষুণৰ ছাঁ অঞ্চল')

ROWS[10] = dict(t='Manas National Park', u='https://en.wikipedia.org/wiki/Manas_National_Park',
 q='established = 1990', v='page',
 f='Manas was declared a national park in 1990, sixteen years after Kaziranga, after it had already been a tiger reserve and a World Heritage site',
 w='1985 is the year of its World Heritage listing, 1974 is the year Kaziranga became a national park, and 2000 is later than the notification, so none of those years is right',
 c='Manas National Park was declared a national park in 1990',
 fa='মানসক ১৯৯০ চনত ৰাষ্ট্ৰীয় উদ্যান ঘোষণা কৰা হৈছিল, কাজিৰঙাৰ ষোল্ল বছৰ পাছত, তেতিয়ালৈকে ই বাঘ সংৰক্ষিত বনাঞ্চল আৰু বিশ্ব ঐতিহ্য ক্ষেত্ৰ হৈ পৰিছিল',
 wa='১৯৮৫ চনত ই বিশ্ব ঐতিহ্য তালিকাত স্থান পায়, ১৯৭৪ চনত কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যান হয়, আৰু ২০০০ চন ঘোষণাৰ পাছৰ বছৰ, গতিকে সেই বছৰবোৰৰ কোনোটোৱেই শুদ্ধ নহয়',
 ca='মানস ৰাষ্ট্ৰীয় উদ্যান ১৯৯০ চনত ঘোষণা কৰা হৈছিল')

ROWS[11] = dict(t='Jute', u='https://en.wikipedia.org/wiki/Jute',
 q='In Bangladesh, jute is called the "golden fiber" for its color and monetary value.', v='page',
 f='Jute is called the golden fibre for its colour and its cash value, the name recorded for the crop that the Bengal delta grows and trades',
 w='Cotton is the white fibre of the Deccan, silk comes out of the cocoon and hemp is a coarse fibre, so none of them carries the golden name',
 c='Jute is known as the golden fibre',
 fa='পাটক সোণালী আঁহ বোলা হয় ইয়াৰ ৰং আৰু বজাৰ মূল্যৰ বাবে, বংগৰ ব-দ্বীপত উৎপন্ন আৰু বেহাবলগীয়া এই শস্যৰ বাবেই এই নাম প্ৰচলিত',
 wa='কপাহ দাক্ষিণাত্যৰ বগা আঁহ, পাটৰ পলুৰ পৰা ৰেচম ওলায়, আৰু শণ এডাল মোটা আঁহ, গতিকে সেইবোৰৰ কোনোটোৱেই সোণালী নাম নাপায়',
 ca='পাটক সোণালী আঁহ বুলি জনা যায়')

ROWS[12] = dict(t='Sundarbans', u='https://en.wikipedia.org/wiki/Sundarbans',
 q='Location of the Sundarbans in the Ganges-Brahmaputra delta', v='page',
 f='The Sundarbans is the seaward part of the delta that the Ganges and the Brahmaputra build together, the largest delta in the world',
 w='The Godavari-Krishna, Kaveri-Vaigai and Mahanadi-Brahmani deltas are far smaller and lie along the eastern coast of the peninsula, so none of them forms the Sundarbans',
 c='The Sundarbans delta is formed by the Ganges and the Brahmaputra',
 fa='সুন্দৰবন গংগা আৰু ব্ৰহ্মপুত্ৰই একেলগে গঢ়া ব-দ্বীপৰ সাগৰমুখী অংশ, পৃথিৱীৰ আটাইতকৈ ডাঙৰ ব-দ্বীপ',
 wa='গোদাবৰী-কৃষ্ণা, কাবেৰী-বৈগাই আৰু মহানদী-ব্ৰাহ্মণী ব-দ্বীপ বহুত সৰু আৰু উপদ্বীপৰ পূব উপকূলত আছে, গতিকে সেইবোৰৰ কোনোটোৱেই সুন্দৰবন নগঢ়ে',
 ca='সুন্দৰবন ব-দ্বীপ গংগা আৰু ব্ৰহ্মপুত্ৰই গঢ়িছে')

ROWS[13] = dict(t='Arctic Ocean', u='https://en.wikipedia.org/wiki/Arctic_Ocean',
 q="The Arctic Ocean is the smallest and shallowest of the world's five oceanic divisions.", v='page',
 f='The Arctic Ocean is the smallest and shallowest of the five oceans, ringed by Eurasia and North America and covered by sea ice for much of the year',
 w='The Pacific is the largest and deepest, and the Atlantic and the Indian are several times bigger than the Arctic, so none of them is the smallest ocean',
 c='The Arctic is the smallest ocean in the world',
 fa='উত্তৰ মহাসাগৰ পাঁচ মহাসাগৰৰ ভিতৰত আটাইতকৈ সৰু আৰু আটাইতকৈ অগভীৰ, ইউৰেছিয়া আৰু উত্তৰ আমেৰিকাই ইয়াৰ চাৰিওফালে আছে আৰু বছৰৰ বেছিভাগ সময় ই সাগৰীয় বৰফেৰে ঢকা থাকে',
 wa='প্ৰশান্ত মহাসাগৰ আটাইতকৈ ডাঙৰ আৰু গভীৰ, আটলাণ্টিক আৰু ভাৰত মহাসাগৰ উত্তৰ মহাসাগৰতকৈ কেইবাগুণ ডাঙৰ, গতিকে সেইবোৰৰ কোনোটোৱেই আটাইতকৈ সৰু নহয়',
 ca='উত্তৰ মহাসাগৰ পৃথিৱীৰ আটাইতকৈ সৰু মহাসাগৰ')

ROWS[14] = dict(t='Barak Valley', u='https://en.wikipedia.org/wiki/Barak_Valley',
 q='Districts: Cachar, Karimganj, Hailakandi', v='page',
 f='The Barak valley division of Assam holds exactly three districts, Cachar, Karimganj and Hailakandi, all of them drained by the Barak and its tributaries',
 w='Dibrugarh, Tinsukia and Sivasagar lie in upper Assam, Kokrajhar, Bongaigaon and Barpeta in lower Assam, and Nagaon, Morigaon and Golaghat in the middle, so none of those groups is the Barak valley',
 c='The Barak valley consists of Cachar, Karimganj and Hailakandi',
 fa='অসমৰ বৰাক উপত্যকা বিভাগত মুঠতে তিনি জিলা আছে, কাছাৰ, কৰিমগঞ্জ আৰু হাইলাকান্দি, আটাইকেইখন বৰাক আৰু ইয়াৰ উপনদীৰ দ্বাৰা পৰিবাহিত',
 wa='ডিব্ৰুগড়, তিনিচুকীয়া আৰু শিৱসাগৰ ওপৰ অসমত, কোকৰাঝাৰ, বঙাইগাঁও আৰু বৰপেটা নামনি অসমত, নগাঁও, মৰিগাঁও আৰু গোলাঘাট মাজ অসমত, গতিকে সেই গোটবোৰৰ কোনোটোৱেই বৰাক উপত্যকা নহয়',
 ca='বৰাক উপত্যকাত কাছাৰ, কৰিমগঞ্জ আৰু হাইলাকান্দি আছে')

ROWS[15] = dict(t='Raimona National Park', u='https://en.wikipedia.org/wiki/Raimona_National_Park',
 q='location = Gossaigaon, Kokrajhar District, Assam ... created = 9 June 2021', v='page',
 f='Raimona was created on 9 June 2021 out of the western part of the Ripu reserve forest in Kokrajhar district, along the Bhutan border',
 w='Tinsukia and Sonitpur hold Dibru-Saikhowa and Nameri, and Karbi Anglong has its own hill parks, so none of those districts contains Raimona',
 c='Raimona National Park lies in Kokrajhar district',
 fa='ৰাইমনাক ২০২১ চনৰ ৯ জুনত কোকৰাঝাৰ জিলাৰ ৰিপু সংৰক্ষিত বনাঞ্চলৰ পশ্চিম অংশৰ পৰা ভূটান সীমান্তৰ কাষত ঘোষণা কৰা হৈছিল',
 wa='তিনিচুকীয়া আৰু শোণিতপুৰত দিব্ৰু-শৈখোৱা আৰু নামেৰি আছে, আৰু কৰ্বি আংলঙৰ নিজা পাহাৰীয়া উদ্যান আছে, গতিকে সেই জিলাবোৰৰ কোনোটোতেই ৰাইমনা নাই',
 ca='ৰাইমনা ৰাষ্ট্ৰীয় উদ্যান কোকৰাঝাৰ জিলাত আছে')

ROWS[16] = dict(t='Ganges', u='https://en.wikipedia.org/wiki/Ganges',
 q='The Bhagirathi rises at the foot of Gangotri Glacier at Gomukh', v='page',
 f='The Bhagirathi, the headstream that gives the Ganga its name, rises at Gomukh at the foot of the Gangotri glacier in Uttarakhand',
 w='The Milam and the Pindari glaciers feed the Goriganga and the Pindar, and the Siachen lies far away in the Karakoram, so none of them is the source of the Ganga',
 c='The Ganga starts from the Gangotri glacier',
 fa='গংগাৰ নাম দিয়া মূল ধাৰা ভাগীৰথীয়ে উত্তৰাখণ্ডত গংগোত্ৰী হিমবাহৰ তলত গোমুখত উৎপত্তি লাভ কৰে',
 wa='মিলাম আৰু পিণ্ডাৰী হিমবাহে গোৰীগংগা আৰু পিণ্ডাৰক পানী যোগায়, আৰু চিয়াচেন কৰাকোৰামত বহু দূৰত, গতিকে সেইবোৰৰ কোনোটোৱেই গংগাৰ উৎস নহয়',
 ca='গংগাৰ উৎপত্তি গংগোত্ৰী হিমবাহৰ পৰা')

ROWS[17] = dict(t='Alluvium', u='https://en.wikipedia.org/wiki/Alluvium',
 q='Loose soil deposited by running water', v='page',
 f='Alluvium is loose soil carried and laid down by running water, which is why river plains and deltas are built out of it',
 w='Black soil comes from weathered basalt, laterite from leached tropical rock and mountain soil from frost shattering, so none of them is a river deposit',
 c='Alluvial soil is formed by deposition by rivers',
 fa='পলস মাটি হৈছে বৈ যোৱা পানীয়ে কঢ়িয়াই অনা আৰু জমা কৰা ঢিলা মাটি, সেয়ে নদীৰ সমতল আৰু ব-দ্বীপবোৰ এই মাটিৰে গঠিত',
 wa='কৃষ্ণ মাটি ক্ষয় হোৱা বেছল্ট শিলৰ পৰা, লেটেৰাইট নিষ্কাশিত গ্ৰীষ্মমণ্ডলীয় শিলৰ পৰা আৰু পৰ্বতীয়া মাটি শীতল প্ৰভাৱত শিল ফাটি হোৱাৰ পৰা জন্মে, গতিকে সেইবোৰৰ কোনোটোৱেই নদীৰ সঞ্চয় নহয়',
 ca='পলস মাটি নদীৰ সঞ্চয়ৰ পৰা গঠিত হয়')

ROWS[18] = dict(t='Climate of India', u='https://en.wikipedia.org/wiki/Climate_of_India',
 q='monsoon or south-west monsoon (June to September)', v='page',
 f='The south-west monsoon, blowing in from the Indian Ocean between June and September, brings about three quarters of the Indian annual rain',
 w='Western disturbances water only the northern winter, the north-east monsoon touches Tamil Nadu in October and November, and the trade winds are the dry easterlies, so none of them is the main rain bringer',
 c='The south-west monsoon brings most of the rainfall to India',
 fa='জুনৰ পৰা ছেপ্তেম্বৰলৈ ভাৰত মহাসাগৰৰ পৰা অহা দক্ষিণ-পশ্চিম মৌচুমী বতাহে ভাৰতৰ বাৰ্ষিক বৰষুণৰ প্ৰায় তিনি চতুৰ্থাংশ আনে',
 wa='পশ্চিমীয়া বিক্ষোভে কেৱল উত্তৰৰ শীতকালত বৰষুণ দিয়ে, উত্তৰ-পূব মৌচুমীয়ে অক্টোবৰ-নৱেম্বৰত তামিলনাডুক চুই যায়, আৰু বাণিজ্য বতাহ শুকান পূবীয়া, গতিকে সেইবোৰৰ কোনোটোৱেই মূল বৰষুণ-বাহক নহয়',
 ca='ভাৰতত বৰষুণৰ বেছিভাগ দক্ষিণ-পশ্চিম মৌচুমীয়ে আনে')

ROWS[19] = dict(t='Norman Borlaug', u='https://en.wikipedia.org/wiki/Norman_Borlaug',
 q='known_for = Green Revolution ... awards = Nobel Peace Prize (1970)', v='page',
 f='Norman Borlaug, who won the Nobel Peace Prize in 1970, led the wheat breeding that began the Green Revolution in Mexico and was then carried into India',
 w='The Blue Revolution stands for fish, the White for milk and the Yellow for oilseeds, so none of them is the revolution linked with Borlaug',
 c='Norman Borlaug is known as the father of the Green Revolution',
 fa='১৯৭০ চনত ন’বেল শান্তি বঁটা পোৱা নৰ্মান বৰ্লাউগে মেক্সিকোত আৰম্ভ হোৱা ঘেঁহুৰ জাত উন্নয়নৰ নেতৃত্ব দিছিল, যি পাছত ভাৰতলৈও বিয়পিছিল',
 wa='নীলা বিপ্লৱ মাছৰ, বগা বিপ্লৱ গাখীৰৰ আৰু হালধীয়া বিপ্লৱ তেলজাতীয় শস্যৰ, গতিকে সেইবোৰৰ কোনোটোৱেই বৰ্লাউগৰ লগত জড়িত বিপ্লৱ নহয়',
 ca='নৰ্মান বৰ্লাউগক সেউজ বিপ্লৱৰ পিতৃ বুলি জনা যায়')

ROWS[20] = dict(t='Great Barrier Reef', u='https://en.wikipedia.org/wiki/Great_Barrier_Reef',
 q='Coral reef system in Queensland, Australia', v='page',
 f='The Great Barrier Reef stretches for about 2,300 km off Queensland in Australia, the largest coral reef system on earth and the only one visible from space',
 w='Brazil, Indonesia and Mexico have reefs of their own, but none of them is more than a fraction of this size, so none of those countries holds the largest reef system',
 c='The Great Barrier Reef lies off the coast of Australia',
 fa='মহা প্ৰৱাল প্ৰাচীৰ অষ্ট্ৰেলিয়াৰ কুইন্সলেণ্ড উপকূলৰ কাষেৰে প্ৰায় ২,৩০০ কিলোমিটাৰ বিস্তৃত, পৃথিৱীৰ আটাইতকৈ ডাঙৰ প্ৰৱাল প্ৰাচীৰ আৰু মহাকাশৰ পৰাও দেখা পোৱা একমাত্ৰ প্ৰাচীৰ',
 wa='ব্ৰাজিল, ইণ্ডোনেছিয়া আৰু মেক্সিকোৰ নিজা প্ৰৱাল প্ৰাচীৰ আছে, কিন্তু সেইবোৰৰ কোনোটোৱেই ইয়াৰ এক ভগ্নাংশও নহয়, গতিকে সেই দেশবোৰৰ কোনোটোতে আটাইতকৈ ডাঙৰ প্ৰাচীৰ নাই',
 ca='মহা প্ৰৱাল প্ৰাচীৰ অষ্ট্ৰেলিয়াৰ উপকূলত আছে')

ROWS[21] = dict(t='Dehing Patkai National Park', u='https://en.wikipedia.org/wiki/Dehing_Patkai_National_Park',
 q='location = Dibrugarh and Tinsukia, Assam', v='page',
 f='Dehing Patkai spreads over Dibrugarh and Tinsukia, the two easternmost districts of the Brahmaputra valley, which is why it is placed in upper Assam',
 w='The Barak valley lies in the south of the state, lower Assam runs from Goalpara to Sonitpur, and the central hills are Karbi Anglong, so none of those regions contains this park',
 c='Dehing Patkai lies in upper (eastern) Assam',
 fa='দিহিং পাটকাই ডিব্ৰুগড় আৰু তিনিচুকীয়া জিলাত বিস্তৃত, এই দুয়োখন ব্ৰহ্মপুত্ৰ উপত্যকাৰ আটাইতকৈ পূবৰ জিলা, সেয়ে ইয়াক ওপৰ অসমত ধৰা হয়',
 wa='বৰাক উপত্যকা ৰাজ্যৰ দক্ষিণে, নামনি অসম গোৱালপাৰাৰ পৰা শোণিতপুৰলৈ, আৰু মাজৰ পাহাৰ কৰ্বি আংলং, গতিকে সেই অঞ্চলবোৰৰ কোনোটোতেই এই উদ্যান নাই',
 ca='দিহিং পাটকাই ওপৰ অসমত অৱস্থিত')

ROWS[22] = dict(t='Troposphere', u='https://en.wikipedia.org/wiki/Troposphere',
 q="Lowest layer of Earth's atmosphere", v='page',
 f='The troposphere is the layer nearest the ground, where temperature falls with height, clouds form and almost all weather happens',
 w='The stratosphere holds the ozone layer above it, the mesosphere lies higher still and the ionosphere is part of the upper atmosphere, so none of them is the lowest layer',
 c='The troposphere is the lowest layer of the atmosphere',
 fa='বায়ুমণ্ডলৰ আটাইতকৈ তলৰ স্তৰটোৱেই ট্ৰপ’স্ফিয়াৰ, যত উচ্চতাৰ লগে লগে উষ্ণতা কমে, ডাৱৰ গঠন হয় আৰু প্ৰায় সকলো বতৰৰ পৰিঘটনা ঘটে',
 wa='ষ্ট্ৰেট’স্ফিয়াৰত ওজোন স্তৰ আছে, মেছ’স্ফিয়াৰ তাৰো ওপৰত, আৰু আয়ন’স্ফিয়াৰ ওপৰৰ বায়ুমণ্ডলৰ অংশ, গতিকে সেইবোৰৰ কোনোটোৱেই আটাইতকৈ তলৰ স্তৰ নহয়',
 ca='ট্ৰপ’স্ফিয়াৰ বায়ুমণ্ডলৰ আটাইতকৈ তলৰ স্তৰ')

ROWS[23] = dict(t='Karbi-Meghalaya Plateau', u='https://en.wikipedia.org/wiki/Karbi-Meghalaya_Plateau',
 q='originally two different plateaus - Karbi Anglong Plateau and Meghalaya plateau. The Meghalaya Plateau is traditionally divided into Garo, Khasi and Jaintia Hills.', v='rule',
 f='The Karbi Anglong hills are read as the eastern half of the Karbi-Meghalaya Plateau, the western half of which is the Meghalaya or Shillong plateau, so the Assam hills continue that plateau eastwards',
 w='The Tibetan plateau lies beyond the Himalaya, the Deccan plateau fills the peninsula and Chotanagpur lies in Jharkhand, so none of them is the block the Assam hills belong to',
 c='The Karbi Anglong and Dima Hasao hills continue the Shillong plateau',
 fa='কৰ্বি আংলং পাহাৰক কৰ্বি-মেঘালয় মালভূমিৰ পূব অংশ বুলি লোৱা হয়, যাৰ পশ্চিম অংশ মেঘালয় বা শ্বিলং মালভূমি, গতিকে অসমৰ পাহাৰে সেই মালভূমিখনকে পূবলৈ আগবঢ়াই নিছে',
 wa='তিব্বতীয় মালভূমি হিমালয়ৰ সিপাৰে, দাক্ষিণাত্য মালভূমি উপদ্বীপত আৰু ছোটানাগপুৰ ঝাৰখণ্ডত, গতিকে সেইবোৰৰ কোনোটোৱেই অসমৰ পাহাৰৰ মালভূমি নহয়',
 ca='কৰ্বি আংলং আৰু ডিমা হাছাওৰ পাহাৰ শ্বিলং মালভূমিৰেই আগবঢ়া অংশ')

ROWS[24] = dict(t='Igneous rock', u='https://en.wikipedia.org/wiki/Igneous_rock',
 q='Rock formed through the cooling and solidification of magma or lava', v='page',
 f='Igneous rock forms when magma or lava cools and solidifies, which is why granite and basalt carry crystals rather than layers of sediment',
 w='Deposition of sediment makes sedimentary rock, heat and pressure on older rock make metamorphic rock and weathering only breaks rock down, so none of those processes makes igneous rock',
 c='Igneous rock forms by the cooling and solidification of magma or lava',
 fa='মেগমা বা লাভা ঠাণ্ডা হৈ কঠিন হোৱাৰ পৰাই আগ্নেয় শিল গঠন হয়, সেয়ে গ্ৰেনাইট আৰু বেছল্টত স্তৰ নাথাকি স্ফটিক থাকে',
 wa='পলস জমা হৈ পলস শিল, পুৰণি শিলৰ ওপৰত তাপ আৰু চাপ প্ৰয়োগ হৈ ৰূপান্তৰিত শিল হয়, আৰু অপক্ষয়ই কেৱল শিল ভাঙে, গতিকে সেই প্ৰক্ৰিয়াবোৰৰ কোনোটোৱেই আগ্নেয় শিল নগঢ়ে',
 ca='মেগমা বা লাভা ঠাণ্ডা হৈ কঠিন হোৱাৰ পৰা আগ্নেয় শিল হয়')

ROWS[25] = dict(t='Manas River', u='https://en.wikipedia.org/wiki/Manas_River',
 q='River in Bhutan, China and India ... The Manas River on the Assam-Bhutan border', v='rule',
 f='The Manas is a Bhutanese river, the Drangme Chhu, which comes down from the Bhutan Himalaya and enters India on the Assam border before joining the Brahmaputra',
 w='Nepal, Bangladesh and China do not carry the Manas, and its water reaches Assam from the north, so none of those three countries is its home',
 c='The Manas river comes down from Bhutan',
 fa='মানস এখন ভূটানৰ নদী, ইয়াৰ নাম ড্ৰাঙমে ছু, ভূটান হিমালয়ৰ পৰা নামি অসম সীমান্তত ভাৰতত সোমাই ব্ৰহ্মপুত্ৰত পৰে',
 wa='নেপাল, বাংলাদেশ আৰু চীনেদি মানস বৈ নাযায়, আৰু ইয়াৰ পানী উত্তৰৰ পৰা অসমত আহে, গতিকে সেই তিনিওখন দেশৰ কোনোটোৱেই ইয়াৰ ঘৰ নহয়',
 ca='মানস নদী ভূটানৰ পৰা নামি আহে')

ROWS[26] = dict(t='Dibru-Saikhowa National Park', u='https://en.wikipedia.org/wiki/Dibru-Saikhowa_National_Park',
 q='The feral horses living in the park are descendants of army horses let loose after the end of World War II.', v='page',
 f='Dibru-Saikhowa is known for its feral horses, the descendants of army horses turned loose at the end of the Second World War, which now roam the riverain grassland',
 w='The park also holds tigers and a few rhinos, and crocodiles are found in other Assam rivers, so none of those is the feature that makes the park famous',
 c='Dibru-Saikhowa is famous for its feral horses',
 fa='দিব্ৰু-শৈখোৱা উদ্যান তাৰ বন্য ঘোঁৰাৰ বাবে জনাজাত, দ্বিতীয় বিশ্বযুদ্ধৰ শেষত এৰি দিয়া সেনাবাহিনীৰ ঘোঁৰাৰ বংশধৰ, যিবোৰ এতিয়া নদীৰ ঘাঁহনিত ঘূৰি ফুৰে',
 wa='উদ্যানখনত বাঘ আৰু অলপ গঁড়ো আছে, আৰু কুমিৰ অসমৰ আন নদীত পোৱা যায়, গতিকে সেইবোৰৰ কোনোটোৱেই উদ্যানখনৰ প্ৰধান পৰিচয় নহয়',
 ca='দিব্ৰু-শৈখোৱা বন্য ঘোঁৰাৰ বাবে বিখ্যাত')

ROWS[27] = dict(t='Panna, Madhya Pradesh', u='https://en.wikipedia.org/wiki/Panna%2C_Madhya_Pradesh',
 q='It is known for its diamond mines and temples.', v='page',
 f='Panna in Madhya Pradesh is the diamond town of India, the only place where the country mines diamonds at scale, and it also holds a national park and a tiger reserve',
 w='Gujarat, Odisha and Rajasthan mine other minerals and have no diamond field of this kind, so none of them holds the Panna mines',
 c='The Panna diamond mines lie in Madhya Pradesh',
 fa='মধ্যপ্ৰদেশৰ পান্না ভাৰতৰ হীৰাৰ নগৰ, দেশত একমাত্ৰ ঠাই যত পৰিসৰত হীৰা উৎপাদন হয়, ইয়াৰ লগতে এখন ৰাষ্ট্ৰীয় উদ্যান আৰু বাঘ সংৰক্ষিত বনাঞ্চলো আছে',
 wa='গুজৰাট, ওড়িশা আৰু ৰাজস্থানত আন খনিজ উৎপন্ন হয়, এনে হীৰাৰ খনি নাই, গতিকে সেইবোৰৰ কোনোটোতেই পান্নাৰ খনি নাই',
 ca='পান্নাৰ হীৰাৰ খনি মধ্যপ্ৰদেশত')

ROWS[28] = dict(t='Mawsynram', u='https://en.wikipedia.org/wiki/Mawsynram',
 q='Mawsynram receives the highest rainfall in India. It is reportedly the wettest place on Earth', v='page',
 f='Mawsynram in the Khasi hills of Meghalaya takes about 11,872 mm of rain a year, the highest figure recorded for any place on earth',
 w='Cherrapunji lies on the same ridge but gets less, Shillong stands in its rain shadow and Agumbe is the wet place of the Western Ghats, so none of them holds the record',
 c='Mawsynram receives the highest rainfall in the world',
 fa='মেঘালয়ৰ খাচী পাহাৰৰ মাউচিনৰামত বছৰি প্ৰায় ১১,৮৭২ মিলিমিটাৰ বৰষুণ হয়, পৃথিৱীৰ যিকোনো ঠাইৰ তুলনাত আটাইতকৈ বেছি',
 wa='চেৰাপুঞ্জী একেখন শ্ৰেণীতে কিন্তু কম বৰষুণ পায়, শিলং তাৰ বৰষুণৰ ছাঁত আৰু আগুম্বে পশ্চিম ঘাটৰ ভিজা ঠাই, গতিকে সেইবোৰৰ কোনোটোৱেই অভিলেখ ধৰি ৰখা নাই',
 ca='মাউচিনৰামত পৃথিৱীৰ আটাইতকৈ বেছি বৰষুণ হয়')

ROWS[29] = dict(t='Himalayas', u='https://en.wikipedia.org/wiki/Himalayas',
 q='The Himalayas were uplifted after the collision of the Indian tectonic plate with the Eurasian plate', v='page',
 f='The Himalaya rose when the Indian plate drove north into the Eurasian plate, folding and lifting the crust along the line where the two meet',
 w='The African, South American, Australian and Pacific plates lie far from this belt, so no collision among them built the Himalaya',
 c='The Himalaya formed from the collision of the Indian and Eurasian plates',
 fa='ভাৰতীয় পাত উত্তৰলৈ ইউৰেছিয়ান পাতৰ ভিতৰত সোমোৱাৰ ফলতেই হিমালয়ৰ উত্থান ঘটিছিল, দুয়োৰে মিলনৰেখাত ভূত্বক ভাঁজ খাই ওপৰলৈ উঠিছিল',
 wa='আফ্ৰিকান, দক্ষিণ আমেৰিকান, অষ্ট্ৰেলিয়ান আৰু প্ৰশান্ত মহাসাগৰীয় পাত এই বেল্টৰ পৰা বহু দূৰত, গতিকে সেইবোৰৰ মাজৰ কোনো সংঘৰ্ষই হিমালয় নগঢ়ে',
 ca='ভাৰতীয় আৰু ইউৰেছিয়ান পাতৰ সংঘৰ্ষত হিমালয় গঠিত হৈছিল')

ROWS[30] = dict(t='Sambhar Salt Lake', u='https://en.wikipedia.org/wiki/Sambhar_Salt_Lake',
 q="India's largest inland salt lake", v='page',
 f='Sambhar in Rajasthan is a salt lake, worked for brine that is dried into salt, and the Ramsar listing of the site rests on that salt economy',
 w='Pearls come from sea beds, soda ash is made from limestone and brine elsewhere, and freshwater fish belong to lakes without salt, so none of them is what Sambhar yields',
 c='Sambhar Lake is worked for salt',
 fa='ৰাজস্থানৰ সাম্ভাৰ এখন নিমখৰ হ্ৰদ, ইয়াৰ নিমখীয়া পানী শুকুৱাই নিমখ উৎপাদন কৰা হয়, আৰু এই নিমখ অৰ্থনীতিৰ বাবেই ই ৰামছাৰ তালিকাত স্থান পাইছে',
 wa='মুকুতা সাগৰৰ তলিৰ পৰা, চ’ডা এছ চূণশিলৰ পৰা, আৰু মিঠা পানীৰ মাছ নিমখ নথকা হ্ৰদত, গতিকে সেইবোৰৰ কোনোটোৱেই সাম্ভাৰৰ উৎপাদন নহয়',
 ca='সাম্ভাৰ হ্ৰদ নিমখৰ বাবে জনাজাত')

ROWS[31] = dict(t='Rhynchostylis retusa', u='https://en.wikipedia.org/wiki/Rhynchostylis_retusa',
 q='Rhynchostylis retusa is recognized as the state flower of Arunachal Pradesh and Assam', v='page',
 f='The foxtail orchid, kopou phool, is the state flower of Assam, a fact recorded for Rhynchostylis retusa, the orchid that Bihu dancers wear in their hair',
 w='The rose and the sunflower are garden flowers, and the lotus is the national flower, so none of them is the state flower of Assam',
 c='The foxtail orchid, kopou phool, is the state flower of Assam',
 fa='কপৌ ফুল অসমৰ ৰাজ্যিক ফুল, এই তথ্য ৰিংকোষ্টাইলিছ ৰেটুছা অৰ্কিডৰ বাবে লিখা আছে, বিহু নাচনীয়ে মূৰত এই ফুলেই পিন্ধে',
 wa='গোলাপ আৰু সূৰ্যমুখী বাগানৰ ফুল, পদুম জাতীয় ফুল, গতিকে সেইবোৰৰ কোনোটোৱেই অসমৰ ৰাজ্যিক ফুল নহয়',
 ca='কপৌ ফুল অসমৰ ৰাজ্যিক ফুল')

ROWS[32] = dict(t='Majuli district', u='https://en.wikipedia.org/wiki/Majuli_district',
 q='On September 8, 2016, an additional district was announced ... Majuli was carved out of the Northern parts', v='page',
 f='Majuli became a district of its own in 2016, when it was carved out of the northern part of Jorhat, and it is the first river island district of India',
 w='Golaghat, Sivasagar and Jorhat are older mainland districts, and Majuli was taken out of one of them, so none of those three is the district that now contains the island',
 c='Majuli is a district in its own right',
 fa='মাজুলী ২০১৬ চনত নিজা জিলা হয়, যেতিয়া ইয়াক যোৰহাটৰ উত্তৰ অংশৰ পৰা উলিয়াই অনা হৈছিল, আৰু ভাৰতৰ প্ৰথম নদী-দ্বীপ জিলা এইয়েই',
 wa='গোলাঘাট, শিৱসাগৰ আৰু যোৰহাট পুৰণি ভূখণ্ডৰ জিলা, আৰু মাজুলী সেইবোৰৰ এটাৰ পৰা ওলাই আহিছে, গতিকে সেই তিনিওখনৰ কোনোটোৱেই এতিয়া দ্বীপখন ধাৰণ কৰা জিলা নহয়',
 ca='মাজুলী নিজা অস্তিত্বৰ জিলা')

ROWS[33] = dict(t='Pobitora Wildlife Sanctuary', u='https://en.wikipedia.org/wiki/Pobitora_Wildlife_Sanctuary',
 q='As of 2008, there were around 2,885 individuals in Assam including 2,613 in Kaziranga National Park, 125 in Orang National Park, 107 in Pobitora Wildlife Sanctuary', v='rule',
 f='Pobitora keeps more than a hundred rhinos inside a sanctuary of only about 38 sq km, which works out to the highest density of the one-horned rhino anywhere in the world',
 w='Kaziranga holds far more rhinos but over a much larger area, Pobitora has no white tigers at all, and its elephant and tiger numbers are small, so none of the other choices describes the park',
 c='Pobitora holds the highest density of one-horned rhinos in the world',
 fa='পবিতৰা অভয়াৰণ্যত প্ৰায় ৩৮ বৰ্গ কিলোমিটাৰৰ ভিতৰত এশৰো অধিক গঁড় আছে, যাৰ ফলত পৃথিৱীত এশিঙীয়া গঁড়ৰ আটাইতকৈ বেছি ঘনত্ব ইয়াতেই',
 wa='কাজিৰঙাত গঁড় বহুত বেছি কিন্তু বহু ডাঙৰ এলেকাত, পবিতৰাত বগা বাঘ নাই, হাতী আৰু বাঘৰ সংখ্যাও কম, গতিকে আন বিকল্পবোৰৰ কোনোটোৱেই উদ্যানখনৰ বৰ্ণনা নহয়',
 ca='পবিতৰাত পৃথিৱীৰ আটাইতকৈ বেছি ঘনত্বত এশিঙীয়া গঁড় আছে')

ROWS[34] = dict(t='Kharif crop', u='https://en.wikipedia.org/wiki/Kharif_crop',
 q='Rice crop is a major kharif crop grown in the monsoon season', v='page',
 f='Kharif crops are sown with the arrival of the monsoon in June and July and harvested in autumn, and paddy, maize and cotton are the usual examples',
 w='The rabi crop is the winter sowing of October and November, spring and year-round sowing belong to other crops, so none of those choices is the kharif season',
 c='Kharif crops are sown with the onset of the monsoon in June and July',
 fa='খৰিফ শস্য জুন-জুলাইত মৌচুমী বৰষুণৰ লগে লগে সিঁচা হয় আৰু শৰৎকালত চপোৱা হয়, ধান, মাকৈ আৰু কপাহ ইয়াৰ সাধাৰণ উদাহৰণ',
 wa='ৰবি শস্য অক্টোবৰ-নৱেম্বৰৰ শীতকালি সিঁচা হয়, বসন্ত আৰু বছৰজোৰা সিঁচনী আন শস্যৰ, গতিকে সেইবোৰৰ কোনোটোৱেই খৰিফ কাল নহয়',
 ca='মৌচুমী আৰম্ভ হোৱাৰ লগে লগে খৰিফ শস্য সিঁচা হয়')

ROWS[35] = dict(t='Mariana Trench', u='https://en.wikipedia.org/wiki/Mariana_Trench',
 q='oceans = Pacific Ocean', v='page',
 f='The Mariana Trench lies in the western Pacific, and its Challenger Deep, about 10,935 m down, is the deepest point measured on earth',
 w='The Atlantic, the Indian and the Southern oceans hold their own trenches but none so deep, so none of them contains the Mariana Trench',
 c='The Mariana Trench lies in the Pacific Ocean',
 fa='মাৰিয়ানা খাদ পশ্চিম প্ৰশান্ত মহাসাগৰত আছে, আৰু ইয়াৰ চেলেঞ্জাৰ ডিপ প্ৰায় ১০,৯৩৫ মিটাৰ গভীৰ, পৃথিৱীত জোখা আটাইতকৈ গভীৰ ঠাই',
 wa='আটলাণ্টিক, ভাৰত আৰু দক্ষিণ মহাসাগৰত নিজা খাদ আছে কিন্তু সিমান গভীৰ নহয়, গতিকে সেইবোৰৰ কোনোটোতেই মাৰিয়ানা খাদ নাই',
 ca='মাৰিয়ানা খাদ প্ৰশান্ত মহাসাগৰত আছে')

ROWS[36] = dict(t='White-winged duck', u='https://en.wikipedia.org/wiki/White-winged_duck',
 q='The white-winged duck is the state bird of Assam.', v='page',
 f='The white-winged wood duck, deo hah, is the state bird of Assam, a forest duck of the beels and swampy woodland that is now critically endangered',
 w='The great Indian hornbill, the drongo and the peacock are birds of other states or of the forest canopy, so none of them is the state bird of Assam',
 c='The white-winged wood duck is the state bird of Assam',
 fa='বগা-ডেউকা হাঁহ, অৰ্থাৎ দেওহাঁহ, অসমৰ ৰাজ্যিক চৰাই, বিল আৰু জলাকৰ্ষিত অৰণ্যৰ এই হাঁহবিধ এতিয়া চৰম সংকটাপন্ন',
 wa='মহা ভাৰতীয় ধনেশ, ড্ৰংগ’ আৰু ময়ূৰ আন ৰাজ্যৰ বা ওপৰৰ চালিৰ চৰাই, গতিকে সেইবোৰৰ কোনোটোৱেই অসমৰ ৰাজ্যিক চৰাই নহয়',
 ca='বগা-ডেউকা হাঁহ অসমৰ ৰাজ্যিক চৰাই')

ROWS[37] = dict(t='Barak River', u='https://en.wikipedia.org/wiki/Barak_River',
 q='The local rainfall run off of the valley along with that of adjacent hilly areas flows through river Barak', v='page',
 f='The Barak gathers the rainfall of the southern hills and drains the whole valley that carries its name before it turns into Bangladesh as the Surma',
 w='The Brahmaputra drains the northern valley, and the Dhansiri and the Manas are its tributaries far to the north, so none of them drains the southern valley',
 c='The Barak river drains the Barak valley of southern Assam',
 fa='বৰাকে দক্ষিণৰ পাহাৰৰ বৰষুণ সংগ্ৰহ কৰি নিজৰ নামৰ সমগ্ৰ উপত্যকা নিষ্কাশন কৰে, তাৰ পাছত বাংলাদেশত সোমাই সূৰ্মা নাম লয়',
 wa='ব্ৰহ্মপুত্ৰই উত্তৰৰ উপত্যকা নিষ্কাশন কৰে, আৰু ধনশিৰি আৰু মানস উত্তৰে তাৰ উপনদী, গতিকে সেইবোৰৰ কোনোটোৱেই দক্ষিণৰ উপত্যকা নিষ্কাশন নকৰে',
 ca='বৰাক নদীয়ে অসমৰ দক্ষিণৰ বৰাক উপত্যকা নিষ্কাশন কৰে')

ROWS[38] = dict(t='Bhakra Dam', u='https://en.wikipedia.org/wiki/Bhakra_Dam',
 q='Jawaharlal Nehru poured the first bucket of concrete into the dry riverbed of the Sutlej', v='page',
 f='The Bhakra dam stands across the Sutlej at the Himachal border, and its reservoir, Gobind Sagar, feeds the canals of Punjab and Haryana',
 w='The Ravi, the Jhelum and the Beas are the other Punjab rivers, and Bhakra is not built on any of them, so none of those three carries the dam',
 c='The Bhakra Nangal dam is built on the Sutlej',
 fa='ভাকৰা বান্ধ হিমাচল সীমান্তত সুতলেজ নদীৰ ওপৰত আছে, আৰু ইয়াৰ গোবিন্দ সাগৰ জলাশয়ে পঞ্জাব আৰু হাৰিয়ানাৰ খালবোৰত পানী যোগায়',
 wa='ৰাৱী, ঝিলাম আৰু বিয়াছ পঞ্জাবৰ আন নদী, ভাকৰা সেইবোৰৰ ওপৰত নাই, গতিকে সেই তিনিওটাৰ কোনোটোৱেই এই বান্ধ নহয়',
 ca='ভাকৰা নাঙ্গাল বান্ধ সুতলেজ নদীৰ ওপৰত')

ROWS[39] = dict(t='Angel Falls', u='https://en.wikipedia.org/wiki/Angel_Falls',
 q='Tallest single drop waterfall in the world, Venezuela', v='page',
 f='Angel Falls in Venezuela drops about 979 m from the Auyan Tepui, the tallest single drop of any waterfall on earth',
 w='Canada, Brazil and Norway have tall falls of their own, but none reaches this height, so none of those countries holds the tallest waterfall',
 c='Angel Falls is in Venezuela',
 fa='ভেনিজুৱেলাৰ এঞ্জেল জলপ্ৰপাত আইয়ান টেপুইৰ পৰা প্ৰায় ৯৭৯ মিটাৰ নামে, পৃথিৱীৰ যিকোনো জলপ্ৰপাতৰ আটাইতকৈ ওখ একক পতন',
 wa='কানাডা, ব্ৰাজিল আৰু নৰৱেৰ নিজা ওখ জলপ্ৰপাত আছে, কিন্তু সেইবোৰৰ কোনোটোৱেই এই উচ্চতাত নাপায়, গতিকে সেই দেশবোৰৰ কোনোটোতে আটাইতকৈ ওখ জলপ্ৰপাত নাই',
 ca='এঞ্জেল জলপ্ৰপাত ভেনিজুৱেলাত আছে')

ROWS[40] = dict(t='Wheat production in India', u='https://en.wikipedia.org/wiki/Wheat_production_in_India',
 q="Most of India's wheat is produced in States of Uttar Pradesh, Punjab, Haryana, and Madhya Pradesh.", v='rule',
 f='Uttar Pradesh leads Indian wheat output, ahead of Punjab, Haryana and Madhya Pradesh, because the western part of the state carries the same canal and tube-well irrigation that the Green Revolution used',
 w='Punjab grows the most wheat per hectare but on a much smaller area, while Madhya Pradesh and Haryana stay below the Uttar Pradesh total, so none of them is the largest producer',
 c='Uttar Pradesh is the largest wheat producing state of India',
 fa='ভাৰতৰ ঘেঁহু উৎপাদনত উত্তৰ প্ৰদেশ আগত, তাৰ পাছত পঞ্জাব, হাৰিয়ানা আৰু মধ্যপ্ৰদেশ, কাৰণ ৰাজ্যখনৰ পশ্চিম অংশত সেউজ বিপ্লৱৰ সেই একেই খাল আৰু নলকূপৰ জলসিঞ্চন আছে',
 wa='পঞ্জাবত প্ৰতি হেক্টৰত ঘেঁহু বেছি কিন্তু মাটিকালি বহুত কম, আনহাতে মধ্যপ্ৰদেশ আৰু হাৰিয়ানা উত্তৰ প্ৰদেশৰ মুঠতকৈ কম, গতিকে সেইবোৰৰ কোনোটোৱেই শীৰ্ষ উৎপাদক নহয়',
 ca='উত্তৰ প্ৰদেশ ভাৰতৰ আটাইতকৈ বেছি ঘেঁহু উৎপাদন কৰা ৰাজ্য')

ROWS[41] = dict(t='Dhansiri River', u='https://en.wikipedia.org/wiki/Dhansiri_River',
 q='source1_location = Laisang Peak (Nagaland)', v='page',
 f='The Dhansiri rises at Laisang Peak in Nagaland and runs down through the hills to join the Brahmaputra near Golaghat in Assam',
 w='Tripura, Meghalaya and Manipur lie away from its course, and none of them holds the peak where the river starts, so none of those states is its source',
 c='The Dhansiri river rises in Nagaland',
 fa='ধনশিৰি নাগালেণ্ডৰ লাইছাং শৃংগত উৎপত্তি হৈ পাহাৰৰ মাজেৰে নামি গোলাঘাটৰ ওচৰত ব্ৰহ্মপুত্ৰত পৰে',
 wa='ত্ৰিপুৰা, মেঘালয় আৰু মণিপুৰ ইয়াৰ পথৰ পৰা আঁতৰত, আৰু নদীখন যত আৰম্ভ হয় সেই শৃংগ সেইবোৰৰ কোনোটোতেই নাই, গতিকে সেই ৰাজ্যবোৰৰ কোনোটোৱেই ইয়াৰ উৎস নহয়',
 ca='ধনশিৰি নদী নাগালেণ্ডত উৎপত্তি হয়')

ROWS[42] = dict(t='Subansiri River', u='https://en.wikipedia.org/wiki/Subansiri_River',
 q='is a trans-Himalayan river and a tributary of the Brahmaputra River', v='rule',
 f='The Subansiri comes down from Tibet through Arunachal Pradesh and joins the Brahmaputra from the north, which makes it the largest of the north-bank tributaries',
 w='The Kopili, the Dhansiri and the Burhi Dihing all reach the Brahmaputra from the south, so none of those three is a north-bank tributary',
 c='The Subansiri is a north-bank tributary of the Brahmaputra',
 fa='সুবনশিৰি তিব্বতৰ পৰা অৰুণাচল প্ৰদেশেদি নামি উত্তৰফালৰ পৰা ব্ৰহ্মপুত্ৰত পৰে, সেয়ে ই উত্তৰ পাৰৰ উপনদীসমূহৰ ভিতৰত আটাইতকৈ ডাঙৰ',
 wa='কপিলী, ধনশিৰি আৰু বুঢ়ী দিহিং দক্ষিণফালৰ পৰা ব্ৰহ্মপুত্ৰত পৰে, গতিকে সেই তিনিওটাৰ কোনোটোৱেই উত্তৰ পাৰৰ উপনদী নহয়',
 ca='সুবনশিৰি ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰৰ উপনদী')

ROWS[43] = dict(t='Jamuna River (Bangladesh)', u='https://en.wikipedia.org/wiki/Jamuna_River_(Bangladesh)',
 q='The Jamuna is the lower stream of the Brahmaputra River', v='page',
 f='The Jamuna is the lower Brahmaputra inside Bangladesh, where the river turns south and joins the Padma near Goalundo Ghat',
 w='Myanmar, Bhutan and Nepal lie on other parts of the basin and none of them carries the Jamuna, so none of those countries is where the name is used',
 c='The Brahmaputra is called the Jamuna in Bangladesh',
 fa='যমুনা বাংলাদেশৰ ভিতৰত ব্ৰহ্মপুত্ৰৰ তলৰ ধাৰা, যত নদীখন দক্ষিণলৈ ঘূৰি গোৱালুণ্ড ঘাটৰ ওচৰত পদ্মাত পৰে',
 wa='ম্যানমাৰ, ভূটান আৰু নেপাল অববাহিকাৰ আন অংশত আছে আৰু সেইবোৰৰ কোনোটোতেই যমুনা নাই, গতিকে সেই দেশবোৰৰ কোনোটোৱেই এই নামৰ ঠাই নহয়',
 ca='বাংলাদেশত ব্ৰহ্মপুত্ৰক যমুনা বোলা হয়')

ROWS[44] = dict(t='Brahmaputra River', u='https://en.wikipedia.org/wiki/Brahmaputra_River',
 q='break through the Himalayas in great gorges (including the Yarlung Tsangpo Grand Canyon) and into Arunachal Pradesh', v='page',
 f='The Brahmaputra enters India through the great gorge of the Yarlung Tsangpo in Arunachal Pradesh, and only after that does it reach the Assam valley',
 w='Assam, Nagaland and Meghalaya lie downstream of that entry, so none of them is the state where the river first crosses into India',
 c='The Brahmaputra first enters India in Arunachal Pradesh',
 fa='ব্ৰহ্মপুত্ৰই য়াৰলুং চাংপোৰ মহাখাদেদি অৰুণাচল প্ৰদেশত ভাৰতত সোমায়, তাৰ পাছতহে অসম উপত্যকাত উপনীত হয়',
 wa='অসম, নাগালেণ্ড আৰু মেঘালয় সেই প্ৰৱেশৰ তলত আছে, গতিকে সেইবোৰৰ কোনোটোৱেই নদীখনে ভাৰতত প্ৰথম সোমোৱা ৰাজ্য নহয়',
 ca='ব্ৰহ্মপুত্ৰ প্ৰথমে অৰুণাচল প্ৰদেশত ভাৰতত সোমায়')

ROWS[45] = dict(t='Brahmaputra River', u='https://en.wikipedia.org/wiki/Brahmaputra_River',
 q='other_name = Yarlung Tsangpo, Siang, Dihang', v='page',
 f='Inside Arunachal Pradesh the Brahmaputra is called the Siang or Dihang, the name it keeps until it comes out of the hills into the plains of Assam',
 w='Subansiri, Kameng and Lohit are tributaries that join the river later, and none of them is the name of the main stream itself',
 c='In Arunachal Pradesh the Brahmaputra is known as the Siang or Dihang',
 fa='অৰুণাচল প্ৰদেশত ব্ৰহ্মপুত্ৰক চিয়াং বা দিহাং বোলা হয়, পাহাৰৰ পৰা ওলাই অসমৰ সমতলত নপৰালৈকে এই নামেই থাকে',
 wa='সুবনশিৰি, কামেং আৰু লোহিত পাছত লগা উপনদী, গতিকে সেইবোৰৰ কোনোটোৱেই মূল ধাৰাৰ নাম নহয়',
 ca='অৰুণাচল প্ৰদেশত ব্ৰহ্মপুত্ৰক চিয়াং বা দিহাং বোলা হয়')

ROWS[46] = dict(t='Karbi-Meghalaya Plateau', u='https://en.wikipedia.org/wiki/Karbi-Meghalaya_Plateau',
 q='The Meghalaya Plateau is traditionally divided into Garo, Khasi and Jaintia Hills.', v='page',
 f='The Garo, Khasi and Jaintia hills stand as one block on the southern rim of the Assam valley and carry the Meghalaya plateau, so that range is what separates the valley from the plateau',
 w='The Patkai hills close the south-east against Myanmar, the Aravallis lie in Rajasthan and the Himalaya stands far to the north, so none of them forms the southern wall of the valley',
 c='The Khasi-Garo-Jaintia hills separate the Assam valley from the Meghalaya plateau',
 fa='গাৰো, খাচী আৰু জয়ন্তীয়া পাহাৰ অসম উপত্যকাৰ দক্ষিণ সীমাত এটা গোট হৈ আছে আৰু মেঘালয় মালভূমি ধাৰণ কৰিছে, সেয়ে এই শ্ৰেণীয়েই উপত্যকাক মালভূমিৰ পৰা আঁতৰাই ৰাখিছে',
 wa='পাটকাই পাহাৰে দক্ষিণ-পূবে ম্যানমাৰৰ সীমা বান্ধে, অৰাৱলী ৰাজস্থানত আৰু হিমালয় বহু উত্তৰে, গতিকে সেইবোৰৰ কোনোটোৱেই উপত্যকাৰ দক্ষিণ দেৱাল নহয়',
 ca='খাচী-গাৰো-জয়ন্তীয়া পাহাৰে অসম উপত্যকাক মেঘালয় মালভূমিৰ পৰা আঁতৰাই ৰাখে')

ROWS[47] = dict(t='Patkai', u='https://en.wikipedia.org/wiki/Patkai',
 q='Mountain range in India/Myanmar', v='page',
 f='The Patkai range runs along the south-east of Assam on the Myanmar border, and the Pangsau pass crosses it into that country',
 w='The Satpura and the Vindhya lie in central India, and the Khasi hills stand to the south-west of Assam, so none of them forms the Myanmar border',
 c='The Patkai hills form the south-eastern boundary of Assam along Myanmar',
 fa='পাটকাই শ্ৰেণী অসমৰ দক্ষিণ-পূবে ম্যানমাৰ সীমান্তৰ কাষেৰে বৈ গৈছে, আৰু পাংচাউ পাছ তাৰ মাজেদি সেই দেশলৈ যায়',
 wa='সৎপুৰা আৰু বিন্ধ্য মধ্য ভাৰতত, আৰু খাচী পাহাৰ অসমৰ দক্ষিণ-পশ্চিমে, গতিকে সেইবোৰৰ কোনোটোৱেই ম্যানমাৰ সীমান্ত নহয়',
 ca='পাটকাই পাহাৰে ম্যানমাৰৰ কাষেৰে অসমৰ দক্ষিণ-পূব সীমা গঠন কৰে')

ROWS[48] = dict(t='Manas National Park', u='https://en.wikipedia.org/wiki/Manas_National_Park',
 q='location = Chirang and Baksa District, Bodoland Territorial Region, Assam', v='page',
 f='Manas spreads over Chirang and Baksa in the Bodoland region, on the north bank of the Brahmaputra along the Bhutan border',
 w='Cachar and Karimganj lie in the Barak valley, Dibrugarh and Tinsukia in upper Assam, and Nagaon and Golaghat in the middle, so none of those districts holds Manas',
 c='Manas National Park lies in Chirang and Baksa',
 fa='মানস বড়োলেণ্ড অঞ্চলৰ চিৰাং আৰু বাক্সা জিলাত বিস্তৃত, ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰে ভূটান সীমান্তৰ কাষেৰে',
 wa='কাছাৰ আৰু কৰিমগঞ্জ বৰাক উপত্যকাত, ডিব্ৰুগড় আৰু তিনিচুকীয়া ওপৰ অসমত, নগাঁও আৰু গোলাঘাট মাজ অসমত, গতিকে সেই জিলাবোৰৰ কোনোটোতেই মানস নাই',
 ca='মানস ৰাষ্ট্ৰীয় উদ্যান চিৰাং আৰু বাক্সাত আছে')

ROWS[49] = dict(t="Gee's golden langur", u='https://en.wikipedia.org/wiki/Gee%27s_golden_langur',
 q='bounded on the south by the Brahmaputra River, on the east by the Manas River, on the west by the Sankosh River', v='page',
 f='The golden langur lives only in the belt between the Sankosh and the Manas, north of the Brahmaputra, and Manas is the park where it is most easily seen',
 w='The hoolock gibbon is a tailless ape of the same forests, and the rhesus macaque and the slow loris are common elsewhere, so none of them is the rare primate of Manas',
 c='Manas is famous for the golden langur',
 fa='সোণালী লাজুকী বান্দৰ কেৱল সোণকোষ আৰু মানসৰ মাজৰ ব্ৰহ্মপুত্ৰৰ উত্তৰৰ বেল্টত থাকে, আৰু মানসেই ইয়াক সহজে দেখিব পৰা উদ্যান',
 wa='হুলক গিবন একেখন অৰণ্যৰ নেজ নথকা বান্দৰ, আৰু ৰিছুছ মেকাক আৰু স্লো লৰিছ আন ঠাইত সাধাৰণ, গতিকে সেইবোৰৰ কোনোটোৱেই মানসৰ বিৰল বান্দৰ নহয়',
 ca='মানস সোণালী লাজুকী বান্দৰৰ বাবে বিখ্যাত')

ROWS[50] = dict(t='Manas National Park', u='https://en.wikipedia.org/wiki/Manas_National_Park',
 q='designation1 = WHS ... designation1_date = 1985', v='page',
 f='Manas was inscribed as a UNESCO World Heritage site in 1985 for its grassland and riverine habitat, and it is also a tiger reserve and a biosphere reserve',
 w='A Ramsar site is a wetland listed under a different convention, and no Indian park is only a biosphere reserve while also carrying the World Heritage tag, so the narrower choices are wrong',
 c='Manas Wildlife Sanctuary is a UNESCO World Heritage Site',
 fa='মানসক ১৯৮৫ চনত ইয়াৰ ঘাঁহনি আৰু নদী-কাষৰ বাসস্থানৰ বাবে ইউনেস্কো বিশ্ব ঐতিহ্য ক্ষেত্ৰ হিচাপে তালিকাভুক্ত কৰা হৈছিল, ই একে সময়তে বাঘ সংৰক্ষিত আৰু জীৱমণ্ডল সংৰক্ষিত অঞ্চলো',
 wa='ৰামছাৰ ক্ষেত্ৰ বেলেগ সন্ধিৰ অধীনৰ জলভূমি, আৰু ভাৰতৰ কোনো উদ্যান কেৱল জীৱমণ্ডল সংৰক্ষিত হৈ বিশ্ব ঐতিহ্যৰ টেগো নাপায়, গতিকে সৰু বিকল্পবোৰ অশুদ্ধ',
 ca='মানস অভয়াৰণ্য ইউনেস্কো বিশ্ব ঐতিহ্য ক্ষেত্ৰ')

ROWS[51] = dict(t='Nameri National Park', u='https://en.wikipedia.org/wiki/Nameri_National_Park',
 q='The river Jia-Bharali is the lifeline of Nameri, which flows along the southern boundary of the park', v='page',
 f='The Jia Bharali flows along the southern edge of Nameri and is called the lifeline of the park, which is why the park is known for its river and its white-winged wood duck',
 w='The Manas and the Dhansiri lie well to the west, and the Subansiri runs farther east, so none of them touches the boundary of Nameri',
 c='The Jia Bharali flows through Nameri National Park',
 fa='জিয়া ভৰলী নামেৰিৰ দক্ষিণ সীমাৰ কাষেৰে বৈ যায় আৰু উদ্যানখনৰ জীৱন-ৰেখা বুলি কোৱা হয়, সেয়ে উদ্যানখন নিজৰ নদী আৰু দেওহাঁহৰ বাবে জনাজাত',
 wa='মানস আৰু ধনশিৰি বহু পশ্চিমে, আৰু সুবনশিৰি আৰু পূবে বৈ যায়, গতিকে সেইবোৰৰ কোনোটোৱেই নামেৰিৰ সীমা নুচুই',
 ca='জিয়া ভৰলী নামেৰি ৰাষ্ট্ৰীয় উদ্যানেদি বৈ যায়')

ROWS[52] = dict(t='Haflong', u='https://en.wikipedia.org/wiki/Haflong',
 q='subdivision_name2 = Dima Hasao', v='page',
 f='Haflong is the headquarters of Dima Hasao, the hill district of Assam that was once called the North Cachar Hills',
 w='Hailakandi and Cachar lie in the Barak valley, and Karbi Anglong has Diphu as its headquarters, so none of those districts is administered from Haflong',
 c='Haflong is the headquarters of Dima Hasao district',
 fa='হাফলং ডিমা হাছাওৰ সদৰ, অসমৰ পাহাৰীয়া জিলা যাক আগতে উত্তৰ কাছাৰ পাহাৰ বুলি কোৱা হৈছিল',
 wa='হাইলাকান্দি আৰু কাছাৰ বৰাক উপত্যকাত, আৰু কৰ্বি আংলঙৰ সদৰ দিফু, গতিকে সেই জিলাবোৰৰ কোনোটোৱেই হাফলঙৰ পৰা পৰিচালিত নহয়',
 ca='হাফলং ডিমা হাছাও জিলাৰ সদৰ')

ROWS[53] = dict(t='Barak River', u='https://en.wikipedia.org/wiki/Barak_River',
 q='It flows into Bangladesh where it bifurcates into the Surma River and Kushiyara River', v='page',
 f='The Barak is the river of the southern valley of Assam, rising in the Manipur hills and reaching Bangladesh as the Surma and the Kushiyara',
 w='The Brahmaputra carries the northern valley, and the Dhansiri and the Manas are its tributaries, so none of them is the river of the southern valley',
 c='The Barak drains the southern valley of Assam',
 fa='বৰাক অসমৰ দক্ষিণ উপত্যকাৰ নদী, মণিপুৰ পাহাৰত উৎপত্তি হৈ বাংলাদেশত সূৰ্মা আৰু কুশিয়াৰা হৈ পৰে',
 wa='ব্ৰহ্মপুত্ৰই উত্তৰ উপত্যকা কঢ়িয়ায়, আৰু ধনশিৰি আৰু মানস তাৰ উপনদী, গতিকে সেইবোৰৰ কোনোটোৱেই দক্ষিণ উপত্যকাৰ নদী নহয়',
 ca='বৰাকে অসমৰ দক্ষিণ উপত্যকা নিষ্কাশন কৰে')

ROWS[54] = dict(t='Surma River', u='https://en.wikipedia.org/wiki/Surma_River',
 q='subdivision_name1 = Bangladesh and India', v='page',
 f='In Bangladesh the Barak is known as the Surma, the river that waters Sylhet before it joins the Kushiyara and the Meghna system',
 w='The Karnaphuli drains the Chittagong hills, the Padma is the lower Ganges and the Jamuna is the lower Brahmaputra, so none of them is the Barak',
 c='In Bangladesh the Barak is called the Surma',
 fa='বাংলাদেশত বৰাকক সূৰ্মা বোলা হয়, এই নদীয়ে চিলেট অঞ্চলত পানী যোগাই কুশিয়াৰা আৰু মেঘনাৰ সৈতে মিলে',
 wa='কৰ্ণফুলী চট্টগ্ৰাম পাহাৰ নিষ্কাশন কৰে, পদ্মা গংগাৰ তলৰ ধাৰা আৰু যমুনা ব্ৰহ্মপুত্ৰৰ তলৰ ধাৰা, গতিকে সেইবোৰৰ কোনোটোৱেই বৰাক নহয়',
 ca='বাংলাদেশত বৰাকক সূৰ্মা বোলা হয়')

ROWS[55] = dict(t='Assam', u='https://en.wikipedia.org/wiki/Assam',
 q='It borders the Indian states of Arunachal Pradesh to the north; Nagaland and Manipur to the east; Meghalaya, Tripura, and Mizoram to the south; and West Bengal to the west.', v='rule',
 f='Assam runs along the Meghalaya boundary for about 885 km, longer than its boundary with Arunachal Pradesh at about 804 km, so Meghalaya is the state that shares the longest border',
 w='Arunachal Pradesh comes second, and Nagaland and West Bengal share much shorter stretches, so none of them is the state with the longest boundary',
 c='Assam shares its longest interstate boundary with Meghalaya',
 fa='অসমৰ মেঘালয়ৰ সৈতে সীমা প্ৰায় ৮৮৫ কিলোমিটাৰ, অৰুণাচল প্ৰদেশৰ সৈতে প্ৰায় ৮০৪ কিলোমিটাৰতকৈ বেছি, গতিকে আটাইতকৈ দীঘল আন্তঃৰাজ্যিক সীমা মেঘালয়ৰ সৈতে',
 wa='অৰুণাচল প্ৰদেশ দ্বিতীয়, আৰু নাগালেণ্ড আৰু পশ্চিম বংগৰ অংশ বহুত চুটি, গতিকে সেইবোৰৰ কোনোটোৱেই আটাইতকৈ দীঘল সীমা নহয়',
 ca='অসমৰ আটাইতকৈ দীঘল আন্তঃৰাজ্যিক সীমা মেঘালয়ৰ সৈতে')

ROWS[56] = dict(t='Assam', u='https://en.wikipedia.org/wiki/Assam',
 q='It shares international borders with Bhutan to the north and with Bangladesh to the southwest.', v='page',
 f='Assam meets Bhutan along its northern edge and Bangladesh along the south-western edge, and it touches no other country',
 w='Myanmar lies beyond Nagaland and Arunachal, Nepal is separated by a strip of Bengal and China is far beyond the Himalaya, so none of those pairs is right',
 c='Assam borders Bangladesh and Bhutan',
 fa='অসমে উত্তৰ সীমাত ভূটান আৰু দক্ষিণ-পশ্চিম সীমাত বাংলাদেশৰ সৈতে মিলে, আন কোনো দেশৰ সৈতে ইয়াৰ সীমা নাই',
 wa='ম্যানমাৰ নাগালেণ্ড আৰু অৰুণাচলৰ সিপাৰে, নেপাল বংগৰ এডাল পಟ্টিৰে আঁতৰত আৰু চীন হিমালয়ৰ বহু সিপাৰে, গতিকে সেই যোৰবোৰৰ কোনোটোৱেই শুদ্ধ নহয়',
 ca='অসমৰ সীমা বাংলাদেশ আৰু ভূটানৰ সৈতে')

ROWS[57] = dict(t='List of protected areas of Assam', u='https://en.wikipedia.org/wiki/List_of_protected_areas_of_Assam',
 q='Assam protected areas includes Seven national parks (2.51% of Assam area), 17 wildlife sanctuaries', v='page',
 f='Assam holds seven national parks, from Kaziranga and Manas to the newest, Raimona, notified in 2021, and the state list gives that number with its share of the state area',
 w='Eight, nine and five are the figures quoted for other states or for older counts before Raimona and Dehing Patkai were notified, so none of them matches the present list',
 c='Assam has seven national parks at present',
 fa='অসমত সাতখন ৰাষ্ট্ৰীয় উদ্যান আছে, কাজিৰঙা আৰু মানসৰ পৰা ২০২১ চনত ঘোষিত নতুন ৰাইমনা লৈকে, ৰাজ্যৰ তালিকাত এই সংখ্যাই ৰাজ্যৰ মাটিকালিৰ অংশসহ উল্লেখ পাইছে',
 wa='আঠ, ন আৰু পাঁচ আন ৰাজ্যৰ বা ৰাইমনা আৰু দিহিং পাটকাই ঘোষণাৰ আগৰ পুৰণি হিচাপ, গতিকে সেইবোৰৰ কোনোটোৱেই বৰ্তমান তালিকাৰ সৈতে নিমিলে',
 ca='বৰ্তমান অসমত সাতখন ৰাষ্ট্ৰীয় উদ্যান আছে')

ROWS[58] = dict(t='Kaziranga National Park', u='https://en.wikipedia.org/wiki/Kaziranga_National_Park',
 q='established = 1905 ... 1974 (as national park)', v='rule',
 f='Kaziranga was made a national park in 1974, the first in Assam, and Manas followed only in 1990, so Kaziranga holds the earliest date in the state',
 w='Nameri, Orang and Manas were all notified later, in 1998, 1999 and 1990, so none of them is the first national park of Assam',
 c='Kaziranga is the first national park of Assam',
 fa='কাজিৰঙাক ১৯৭৪ চনত ৰাষ্ট্ৰীয় উদ্যান কৰা হৈছিল, অসমত প্ৰথম, আৰু মানস ১৯৯০ চনতহে আহিছিল, গতিকে ৰাজ্যত আটাইতকৈ আগৰ তাৰিখ কাজিৰঙাৰ',
 wa='নামেৰি, ওৰাং আৰু মানস পাছত, ১৯৯৮, ১৯৯৯ আৰু ১৯৯০ চনত ঘোষিত হৈছিল, গতিকে সেইবোৰৰ কোনোটোৱেই অসমৰ প্ৰথম ৰাষ্ট্ৰীয় উদ্যান নহয়',
 ca='কাজিৰঙা অসমৰ প্ৰথম ৰাষ্ট্ৰীয় উদ্যান')

ROWS[59] = dict(t='Godavari River', u='https://en.wikipedia.org/wiki/Godavari_River',
 q="the Godavari is the largest in peninsular India, and had been dubbed as the Dakshina Ganga (Southern Ganges)", v='page',
 f='The Godavari is called Dakshina Ganga because it is the longest river of the peninsula and carries the same sacred standing in the south that the Ganga has in the north',
 w='The Krishna, the Tungabhadra and the Kaveri are shorter peninsular rivers, so none of them carries the southern Ganga name',
 c='The Godavari is known as the Dakshina Ganga',
 fa='গোদাবৰীক দক্ষিণ গংগা বোলা হয়, কাৰণ ই উপদ্বীপৰ আটাইতকৈ দীঘল নদী আৰু উত্তৰত গংগাৰ যি পবিত্ৰ স্থান, দক্ষিণত সেই স্থান ইয়াৰ',
 wa='কৃষ্ণা, তুংগভদ্ৰা আৰু কাবেৰী উপদ্বীপৰ চুটি নদী, গতিকে সেইবোৰৰ কোনোটোৱেই দক্ষিণ গংগাৰ নাম নাপায়',
 ca='গোদাবৰীক দক্ষিণ গংগা বুলি জনা যায়')

ROWS[60] = dict(t='Kanyakumari', u='https://en.wikipedia.org/wiki/Kanyakumari',
 q='It is the southernmost tip of the contiguous Indian subcontinent', v='page',
 f='Kanyakumari is the southernmost tip of the Indian mainland, where the Arabian Sea, the Bay of Bengal and the Indian Ocean meet',
 w='Dhanushkodi and Rameswaram are islands off the Tamil Nadu coast, and Indira Point lies in the Nicobar islands, so none of them is the tip of the mainland',
 c='Kanyakumari is the southernmost tip of the Indian mainland',
 fa='কন্যাকুমাৰী ভাৰতীয় মূল ভূখণ্ডৰ আটাইতকৈ দক্ষিণৰ মূৰ, যত আৰৱ সাগৰ, বংগোপসাগৰ আৰু ভাৰত মহাসাগৰ মিলে',
 wa='ধনুষ্কোডি আৰু ৰামেশ্বৰম তামিলনাডু উপকূলৰ ওচৰৰ দ্বীপ, আৰু ইন্দিৰা পইণ্ট নিকোবৰ দ্বীপপুঞ্জত, গতিকে সেইবোৰৰ কোনোটোৱেই মূল ভূখণ্ডৰ মূৰ নহয়',
 ca='কন্যাকুমাৰী ভাৰতীয় মূল ভূখণ্ডৰ আটাইতকৈ দক্ষিণৰ মূৰ')

ROWS[61] = dict(t='Chota Nagpur Plateau', u='https://en.wikipedia.org/wiki/Chota_Nagpur_Plateau',
 q='Mining for minerals like coal, iron ore, and bauxite has led to large-scale deforestation ... The valley is called "the Ruhr of India" (Damodar River)', v='rule',
 f='The Chota Nagpur plateau is called the Ruhr of India for its coal, iron ore and bauxite, the same mineral base that made the German Ruhr an industrial district',
 w='Its rainfall is heavy but that is not what the comparison names, and its rivers and forests follow from the minerals rather than causing the name, so none of the other choices is the reason',
 c='The Chota Nagpur plateau is called the Ruhr of India for its mineral wealth',
 fa='ছোটানাগপুৰ মালভূমিক ভাৰতৰ ৰুৰ বোলা হয় ইয়াৰ কয়লা, লো-আকৰি আৰু বক্সাইটৰ বাবে, জাৰ্মান ৰুৰ অঞ্চলক ঔদ্যোগিক কৰা সেই একেই খনিজ ভিত্তিৰ বাবে',
 wa='ইয়াত বৰষুণ বেছি কিন্তু তুলনাই তাক নুবুজায়, আৰু ইয়াৰ নদী আৰু অৰণ্য খনিজৰ পৰাই আহে, নামৰ কাৰণ নহয়, গতিকে আন বিকল্পবোৰ কাৰণ নহয়',
 ca='খনিজ সম্পদৰ বাবেই ছোটানাগপুৰ মালভূমিক ভাৰতৰ ৰুৰ বোলা হয়')

ROWS[62] = dict(t='Jog Falls', u='https://en.wikipedia.org/wiki/Jog_Falls',
 q='watercourse = Sharavati River', v='page',
 f='Jog Falls drops in four streams where the Sharavati river falls near Sagara in Karnataka, and it is the highest plunge waterfall of the country',
 w='The Godavari, the Krishna and the Kaveri are the large peninsular rivers, and Jog does not stand on any of them, so none of those three carries the falls',
 c='Jog Falls is on the Sharavati river',
 fa='শৰাৱতী নদী কৰ্ণাটকৰ সাগৰৰ ওচৰত নামি যোৱা ঠাইত চাৰি ধাৰাত জোগ জলপ্ৰপাত পৰে, আৰু দেশৰ আটাইতকৈ ওখ প্ৰপাত এয়ােই',
 wa='গোদাবৰী, কৃষ্ণা আৰু কাবেৰী উপদ্বীপৰ ডাঙৰ নদী, জোগ সেইবোৰৰ ওপৰত নাই, গতিকে সেই তিনিওটাৰ কোনোটোৱেই এই প্ৰপাত নহয়',
 ca='জোগ জলপ্ৰপাত শৰাৱতী নদীৰ ওপৰত')

ROWS[63] = dict(t='Chilika Lake', u='https://en.wikipedia.org/wiki/Chilika_Lake',
 q='lake_type = Brackish, lagoon ... location = Odisha', v='page',
 f='Chilika on the Odisha coast is the largest brackish water lagoon of India, and its mouth keeps opening and closing with the drift of sand',
 w='West Bengal holds the Sundarbans, Andhra Pradesh has Pulicat and Tamil Nadu has its own backwaters, so none of them holds this lagoon',
 c='Chilika Lake lies in Odisha',
 fa='ওড়িশা উপকূলৰ চিলিকা ভাৰতৰ আটাইতকৈ ডাঙৰ নিমখীয়া পানীৰ উপহ্ৰদ, ইয়াৰ মুখ বালিৰ সঞ্চয়নৰ লগে লগে বন্ধ আৰু খোল খাই থাকে',
 wa='পশ্চিম বংগত সুন্দৰবন, অন্ধ্ৰ প্ৰদেশত পুলিকট আৰু তামিলনাডুত নিজা কয়াল, গতিকে সেইবোৰৰ কোনোটোতেই এই উপহ্ৰদ নাই',
 ca='চিলিকা হ্ৰদ ওড়িশাত আছে')

ROWS[64] = dict(t='Nathu La', u='https://en.wikipedia.org/wiki/Nathu_La',
 q='Mountain pass on the Sikkim, India–China border', v='page',
 f='Nathu La is the pass that links Sikkim with the Chumbi valley of Tibet, and trade through it was reopened in 2006',
 w='Bomdi La lies in Arunachal, Shipki La in Himachal and Zoji La in Ladakh, so none of them connects Sikkim with Tibet',
 c='Nathu La connects Sikkim with Tibet',
 fa='নাথু লা এনে এটা গিৰিপথ যি ছিক্কিমক তিব্বতৰ চুম্বি উপত্যকাৰ সৈতে সংযোগ কৰে, আৰু ইয়াৰ মাজেৰে বাণিজ্য ২০০৬ চনত পুনৰ আৰম্ভ হয়',
 wa='বমডি লা অৰুণাচলত, শিপকি লা হিমাচলত আৰু জোজি লা লাডাখত, গতিকে সেইবোৰৰ কোনোটোৱেই ছিক্কিমক তিব্বতৰ সৈতে নুজুৰায়',
 ca='নাথু লা ছিক্কিমক তিব্বতৰ সৈতে সংযোগ কৰে')

ROWS[65] = dict(t='Narmada River', u='https://en.wikipedia.org/wiki/Narmada_River',
 q='It is one of a few rivers in India that flows in a rift valley, bordered by the Satpura and Vindhya ranges', v='page',
 f='The Narmada runs west through a rift valley between the Vindhya and the Satpura, and for that reason it forms an estuary instead of a delta',
 w='The Ganga, the Godavari and the Mahanadi flow east across the peninsula and build deltas, so none of them runs in this rift',
 c='The Narmada flows through a rift valley into the Arabian Sea',
 fa='নৰ্মদা বিন্ধ্য আৰু সৎপুৰাৰ মাজৰ খাদ উপত্যকাৰ মাজেৰে পশ্চিমলৈ বৈ যায়, সেয়ে ই ব-দ্বীপ নগঢ়ি মোহনা গঠন কৰে',
 wa='গংগা, গোদাবৰী আৰু মহানদী পূবলৈ বৈ গৈ ব-দ্বীপ গঢ়ে, গতিকে সেইবোৰৰ কোনোটোৱেই এই খাদত বৈ নাযায়',
 ca='নৰ্মদা খাদ উপত্যকাৰ মাজেৰে আৰৱ সাগৰত পৰে')

ROWS[66] = dict(t='Sambhar Salt Lake', u='https://en.wikipedia.org/wiki/Sambhar_Salt_Lake',
 q="The Sambhar Salt Lake is India's largest inland salt lake", v='page',
 f='Sambhar in Rajasthan is the largest inland salt lake of India, and the brine it holds is dried in pans that supply much of the salt of the north',
 w='Wular is a freshwater lake, Chilika is a brackish lagoon on the coast and Pulicat is another coastal lagoon, so none of them is the largest inland salt lake',
 c='Sambhar is the largest inland salt lake of India',
 fa='ৰাজস্থানৰ সাম্ভাৰ ভাৰতৰ আটাইতকৈ ডাঙৰ অন্তৰ্দেশীয় নিমখৰ হ্ৰদ, ইয়াৰ নিমখীয়া পানী চৌকাত শুকুৱাই উত্তৰ ভাৰতৰ বেছিভাগ নিমখ যোগান ধৰা হয়',
 wa='ৱুলাৰ মিঠা পানীৰ হ্ৰদ, চিলিকা উপকূলৰ নিমখীয়া উপহ্ৰদ আৰু পুলিকট আন এটা উপকূলীয় উপহ্ৰদ, গতিকে সেইবোৰৰ কোনোটোৱেই আটাইতকৈ ডাঙৰ অন্তৰ্দেশীয় নিমখৰ হ্ৰদ নহয়',
 ca='সাম্ভাৰ ভাৰতৰ আটাইতকৈ ডাঙৰ অন্তৰ্দেশীয় নিমখৰ হ্ৰদ')

ROWS[67] = dict(t='Palakkad Gap', u='https://en.wikipedia.org/wiki/Palakkad_Gap',
 q='location = Tamil Nadu–Kerala, India', v='page',
 f='The Palghat Gap is the low break in the Western Ghats between Kerala and Tamil Nadu, and the road and rail lines between Coimbatore and Kochi pass through it',
 w='Tamil Nadu and Andhra Pradesh meet far to the north-east, Maharashtra and Gujarat meet on the west coast and Karnataka lies north of Kerala, so none of those pairs is joined by this gap',
 c='The Palghat Gap connects Kerala and Tamil Nadu',
 fa='পালঘাট গিৰিপথ পশ্চিম ঘাটৰ কেৰালা আৰু তামিলনাডুৰ মাজৰ নিম্ন ফাঁক, আৰু কোয়েম্বাটুৰ-কোচি পথ আৰু ৰে’ল ইয়াৰ মাজেদি যায়',
 wa='তামিলনাডু আৰু অন্ধ্ৰ প্ৰদেশ বহু উত্তৰ-পূবে মিলে, মহাৰাষ্ট্ৰ আৰু গুজৰাট পশ্চিম উপকূলত আৰু কৰ্ণাটক কেৰালাৰ উত্তৰে, গতিকে সেই যোৰবোৰৰ কোনোটোৱেই এই গিৰিপথে নুজুৰায়',
 ca='পালঘাট গিৰিপথে কেৰালা আৰু তামিলনাডুক জুৰায়')

ROWS[68] = dict(t='Agumbe', u='https://en.wikipedia.org/wiki/Agumbe',
 q='nicknames = Cherrapunji of South India, Cherrapunji of Karnataka', v='page',
 f='Agumbe in the Western Ghats of Karnataka is called the Cherrapunji of the South because it takes the heaviest rain of that range',
 w='Kodaikanal and Mahabaleshwar are hill stations with moderate rain, and Mawsynram is the wet place of Meghalaya, so none of them carries the southern Cherrapunji name',
 c='Agumbe is known as the Cherrapunji of the South',
 fa='কৰ্ণাটকৰ পশ্চিম ঘাটৰ আগুম্বেক দক্ষিণৰ চেৰাপুঞ্জী বোলা হয়, কাৰণ এই শ্ৰেণীত আটাইতকৈ বেছি বৰষুণ ইয়াতেই হয়',
 wa='কোডাইকানাল আৰু মহাবালেশ্বৰ মধ্যম বৰষুণৰ পাহাৰীয়া ঠাই, আৰু মাউচিনৰাম মেঘালয়ৰ ভিজা ঠাই, গতিকে সেইবোৰৰ কোনোটোৱেই দক্ষিণৰ চেৰাপুঞ্জী নাম নাপায়',
 ca='আগুম্বেক দক্ষিণৰ চেৰাপুঞ্জী বুলি জনা যায়')

ROWS[69] = dict(t='Climate of India', u='https://en.wikipedia.org/wiki/Climate_of_India',
 q='monsoon or south-west monsoon (June to September)', v='page',
 f='India gets its main rain from the south-west monsoon between June and September, when the low over the north-west pulls the moist sea air inland',
 w='The retreating monsoon gives only the October rain of the south-east, the north-east monsoon waters Tamil Nadu and western disturbances belong to winter, so none of them is the main source',
 c="India's main rainfall comes from the south-west monsoon",
 fa='ভাৰতত মূল বৰষুণ জুনৰ পৰা ছেপ্তেম্বৰলৈ দক্ষিণ-পশ্চিম মৌচুমীৰ পৰা হয়, যেতিয়া উত্তৰ-পশ্চিমৰ নিম্ন চাপে সাগৰীয় আৰ্দ্ৰ বতাহ ভিতৰলৈ টানি আনে',
 wa='প্ৰত্যাৱৰ্তী মৌচুমীয়ে কেৱল দক্ষিণ-পূবৰ অক্টোবৰৰ বৰষুণ দিয়ে, উত্তৰ-পূব মৌচুমীয়ে তামিলনাডুত আৰু পশ্চিমীয়া বিক্ষোভে শীতকালত, গতিকে সেইবোৰৰ কোনোটোৱেই মূল উৎস নহয়',
 ca='ভাৰতৰ মূল বৰষুণ দক্ষিণ-পশ্চিম মৌচুমীৰ পৰা আহে')

ROWS[70] = dict(t='Cotton', u='https://en.wikipedia.org/wiki/Cotton',
 q='In India, the states of Maharashtra (26.63%), Gujarat (17.96%) and Andhra Pradesh (13.75%) and also Madhya Pradesh are the leading cotton producing states', v='rule',
 f='Gujarat is the largest cotton producer of India today, with about a third of the crop, because the black soil of Saurashtra and the irrigated north of the state carry the largest area under cotton',
 w='Maharashtra, Punjab and Telangana grow cotton too, but their recent output stays below the Gujarat figure, so none of them is the largest producer at present',
 c='Gujarat is the largest cotton producing state of India',
 fa='আজি ভাৰতৰ আটাইতকৈ বেছি কপাহ গুজৰাটত উৎপন্ন হয়, প্ৰায় এক তৃতীয়াংশ, কাৰণ সৌৰাষ্ট্ৰৰ কৃষ্ণ মাটি আৰু ৰাজ্যৰ উত্তৰৰ জলসিঞ্চিত অঞ্চলত কপাহৰ মাটিকালি আটাইতকৈ বেছি',
 wa='মহাৰাষ্ট্ৰ, পঞ্জাব আৰু তেলেংগানাতো কপাহ হয়, কিন্তু শেহতীয়া উৎপাদন গুজৰাটৰ হিচাপতকৈ কম, গতিকে সেইবোৰৰ কোনোটোৱেই বৰ্তমান শীৰ্ষ উৎপাদক নহয়',
 ca='গুজৰাট ভাৰতৰ আটাইতকৈ বেছি কপাহ উৎপাদন কৰা ৰাজ্য')

ROWS[71] = dict(t='Major soil deposits of India', u='https://en.wikipedia.org/wiki/Major_soil_deposits_of_India',
 q='Also known as regur soil, black soil is ideal for growing cotton', v='page',
 f='Black soil holds moisture well and does not cake, which is why the cotton belt of the Deccan is planted on it, and the same page calls it the ideal soil for cotton',
 w='Laterite is leached and poor, red soil is thin and alluvial soil is better for paddy and wheat, so none of them is the classic cotton soil',
 c='Black soil is the soil best suited to cotton',
 fa='কৃষ্ণ মাটিয়ে পানী ভালকৈ ধৰি ৰাখে আৰু টান নহয়, সেয়ে দাক্ষিণাত্যৰ কপাহ অঞ্চলত এই মাটিয়েই ব্যৱহাৰ হয়, আৰু পৃষ্ঠাখনে ইয়াক কপাহৰ বাবে আদৰ্শ মাটি বোলে',
 wa='লেটেৰাইট নিষ্কাশিত আৰু দুৰ্বল, ৰঙা মাটি পাতল আৰু পলস মাটি ধান-ঘেঁহুৰ বাবে ভাল, গতিকে সেইবোৰৰ কোনোটোৱেই কপাহৰ প্ৰকৃত মাটি নহয়',
 ca='কৃষ্ণ মাটি কপাহৰ বাবে আটাইতকৈ উপযুক্ত')

ROWS[72] = dict(t='Major soil deposits of India', u='https://en.wikipedia.org/wiki/Major_soil_deposits_of_India',
 q="Also known as ''regur soil'', black soil is ideal for growing cotton and is known as ''black cotton soil''", v='page',
 f='Black soil is also called regur, the name given to the cotton soil of the Deccan trap, and it is known as black cotton soil for the same reason',
 w='Laterite is the leached soil of the wet tropics, khadar and bangar are the two grades of alluvium, so none of them is another name for black soil',
 c='Black soil is also known as regur soil',
 fa='কৃষ্ণ মাটিক ৰেগুৰ বুলিও কোৱা হয়, দাক্ষিণাত্যৰ বেছল্ট অঞ্চলৰ কপাহ মাটিৰ এই নাম, আৰু একে কাৰণতে ইয়াক কৃষ্ণ কপাহ মাটি বুলিও জনা যায়',
 wa='লেটেৰাইট ভিজা গ্ৰীষ্মমণ্ডলৰ নিষ্কাশিত মাটি, খাদৰ আৰু বাংগৰ পলস মাটিৰ দুটা শ্ৰেণী, গতিকে সেইবোৰৰ কোনোটোৱেই কৃষ্ণ মাটিৰ আন নাম নহয়',
 ca='কৃষ্ণ মাটিক ৰেগুৰ মাটি বুলিও জনা যায়')

ROWS[73] = dict(t='Major soil deposits of India', u='https://en.wikipedia.org/wiki/Major_soil_deposits_of_India',
 q='The rivers deposit very fine particles of soil in different parts of India. This type of soil is widespread in the Northern Plains of India.', v='rule',
 f='Alluvial soil covers the largest area of India because the whole Indo-Gangetic-Brahmaputra plain and both coasts are built of river silt, which is more ground than any other soil group holds',
 w='Black soil is confined to the Deccan traps, red soil to the old crystalline south and laterite to the wet hill margins, so none of them covers so wide an area',
 c='Alluvial soil covers the largest area of India',
 fa='ভাৰতত পলস মাটিৰ আয়তন আটাইতকৈ বেছি, কাৰণ গোটেই সিন্ধু-গংগা-ব্ৰহ্মপুত্ৰ সমতল আৰু দুয়ো উপকূল নদীৰ পলসেৰে গঠিত, যি আন যিকোনো মাটিৰ শ্ৰেণীতকৈ বেছি মাটি',
 wa='কৃষ্ণ মাটি দাক্ষিণাত্যৰ বেছল্টত সীমিত, ৰঙা মাটি পুৰণি ক্ৰিষ্টেলিন দক্ষিণত আৰু লেটেৰাইট ভিজা পাহাৰৰ কাষত, গতিকে সেইবোৰৰ কোনোটোৱেই সিমান বিস্তৃত নহয়',
 ca='ভাৰতত আটাইতকৈ বেছি মাটিকালি পলস মাটিৰ')

ROWS[74] = dict(t='Laterite', u='https://en.wikipedia.org/wiki/Laterite',
 q='Laterite soils develop by intensive and prolonged weathering of the underlying parent rock, usually under conditions of high temperatures and heavy rainfall', v='page',
 f='Laterite forms where high temperature and heavy rain leach the rock for a long time, which is why it belongs to the wet tropics and not to dry country',
 w='Low rainfall and low temperature give thin desert soils, cold desert and dry arid climates give sand and saline crusts, so none of those settings produces laterite',
 c='Laterite soil forms under high rainfall and high temperature',
 fa='উচ্চ উষ্ণতা আৰু ধাৰাসাৰ বৰষুণে দীৰ্ঘ সময় ধৰি শিল নিষ্কাশন কৰা ঠাইত লেটেৰাইট গঠন হয়, সেয়ে ই ভিজা গ্ৰীষ্মমণ্ডলৰ মাটি, শুকান অঞ্চলৰ নহয়',
 wa='কম বৰষুণ আৰু কম উষ্ণতাত পাতল মৰুভূমিৰ মাটি, শীতল মৰুভূমি আৰু শুকান জলবায়ুত বালি আৰু নিমখীয়া আৱৰণ হয়, গতিকে সেই পৰিৱেশৰ কোনোটোৱেই লেটেৰাইট নগঢ়ে',
 ca='বেছি বৰষুণ আৰু বেছি উষ্ণতাত লেটেৰাইট মাটি গঠন হয়')

ROWS[75] = dict(t='Northeast India', u='https://en.wikipedia.org/wiki/Northeast_India',
 q='Although jhum cultivation, a traditional system of agriculture, is often cited as a reason for the loss of forest cover of the region', v='page',
 f='Jhum or slash-and-burn cultivation is the traditional hill farming of north-east India, where the field is cut, burnt, cropped for a year or two and then left to regrow',
 w='Rajasthan, Punjab and Gujarat are plough plains where fields are kept permanent, so none of them practises this rotation of forest and field',
 c='Jhum cultivation is mainly practised in north-east India',
 fa='ঝুম বা কাটি-পোৰা খেতি উত্তৰ-পূব ভাৰতৰ পাহাৰীয়া পৰম্পৰাগত খেতি, যত পথাৰ কাটি, পুৰি, এবছৰমান শস্য লৈ এৰি দিয়া হয় যাতে পুনৰ গছ-বন গজে',
 wa='ৰাজস্থান, পঞ্জাব আৰু গুজৰাট হালোৱা সমতল, তাত পথাৰ স্থায়ীভাৱে ৰখা হয়, গতিকে সেইবোৰৰ কোনোটোতেই অৰণ্য-পথাৰৰ এই পৰ্যায় নাই',
 ca='ঝুম খেতি মূলত উত্তৰ-পূব ভাৰতত কৰা হয়')

ROWS[76] = dict(t='Assam tea', u='https://en.wikipedia.org/wiki/Assam_tea',
 q="The state of Assam is the world's largest tea-growing region by production", v='page',
 f='Assam is the largest tea growing state of India and the largest tea region in the world, with the gardens of the Brahmaputra valley on both banks of the river',
 w='Kerala, Tamil Nadu and West Bengal grow tea in the Nilgiris, the Anamalais and the Darjeeling hills, but none of them reaches the Assam output',
 c='Assam is the largest tea producing state of India',
 fa='অসম ভাৰতৰ আটাইতকৈ বেছি চাহ উৎপাদন কৰা ৰাজ্য আৰু পৃথিৱীৰ আটাইতকৈ ডাঙৰ চাহ অঞ্চল, ব্ৰহ্মপুত্ৰ উপত্যকাৰ দুয়ো পাৰে ইয়াৰ বাগানবোৰ আছে',
 wa='কেৰালা, তামিলনাডু আৰু পশ্চিম বংগই নীলগিৰি, আনামালাই আৰু দাৰ্জিলিঙত চাহ কৰে, কিন্তু সেইবোৰৰ কোনোটোৱেই অসমৰ উৎপাদনত নাপায়',
 ca='অসম ভাৰতৰ আটাইতকৈ বেছি চাহ উৎপাদন কৰা ৰাজ্য')

ROWS[77] = dict(t='Economy of Uttar Pradesh', u='https://en.wikipedia.org/wiki/Economy_of_Uttar_Pradesh',
 q="From wheat to milk: Uttar Pradesh's agriculture clocks record output, boosts farm incomes", v='rule',
 f='Uttar Pradesh is the largest milk producer of India, with the biggest cattle and buffalo herd of any state and a co-operative chain that collects the milk of the Gangetic plain',
 w='Punjab, Rajasthan and Gujarat have large dairy sectors of their own, but their yearly output stays below the Uttar Pradesh total, so none of them is the largest producer',
 c='Uttar Pradesh is the largest milk producing state of India',
 fa='উত্তৰ প্ৰদেশ ভাৰতৰ আটাইতকৈ বেছি গাখীৰ উৎপাদন কৰা ৰাজ্য, যিকোনো ৰাজ্যতকৈ ডাঙৰ গৰু-ম’হৰ জাক আৰু গংগা সমতলৰ গাখীৰ সংগ্ৰহ কৰা সমবায় শৃংখল ইয়াৰ আছে',
 wa='পঞ্জাব, ৰাজস্থান আৰু গুজৰাটৰ নিজা ডাঙৰ গাখীৰ খণ্ড আছে, কিন্তু বছৰেকীয়া উৎপাদন উত্তৰ প্ৰদেশৰ মুঠতকৈ কম, গতিকে সেইবোৰৰ কোনোটোৱেই শীৰ্ষ উৎপাদক নহয়',
 ca='উত্তৰ প্ৰদেশ ভাৰতৰ আটাইতকৈ বেছি গাখীৰ উৎপাদন কৰা ৰাজ্য')

ROWS[78] = dict(t='Kerala', u='https://en.wikipedia.org/wiki/Kerala',
 q='The production of black pepper and natural rubber contributes significantly to the national output', v='page',
 f='Kerala grows most of the black pepper of India, on the wet slopes of the Western Ghats, and the crop has been the state trade good since the Roman period',
 w='Rajasthan, Gujarat and Assam grow other spices and other crops, but none of them leads the pepper output, so none of those states is the right answer',
 c='Kerala is the largest producer of pepper in India',
 fa='ভাৰতৰ বেছিভাগ ক’লা জালুক কেৰালাত, পশ্চিম ঘাটৰ ভিজা ঢালত হয়, আৰু ৰোমান যুগৰ পৰাই এই শস্য ৰাজ্যৰ বাণিজ্য সামগ্ৰী',
 wa='ৰাজস্থান, গুজৰাট আৰু অসমে আন মছলা আৰু শস্য কৰে, কিন্তু সেইবোৰৰ কোনোটোৱেই জালুক উৎপাদনত আগত নহয়, গতিকে সেই ৰাজ্যবোৰ শুদ্ধ উত্তৰ নহয়',
 ca='কেৰালা ভাৰতৰ আটাইতকৈ বেছি জালুক উৎপাদন কৰা ৰাজ্য')

ROWS[79] = dict(t='Major soil deposits of India', u='https://en.wikipedia.org/wiki/Major_soil_deposits_of_India',
 q='Black soil is typical of the Deccan trap (Basalt) region spread over northwest Deccan Plateau and is made up of lava flows', v='page',
 f='Black soil is the weathered cover of the Deccan lava flows, so basalt is the parent rock, and the iron and magnesia in it give the soil its dark colour',
 w='Sandstone, limestone and granite weather into other soils, and none of them is the rock that the Deccan traps are built of, so none of them makes black soil',
 c='Black soil is formed by the weathering of basaltic lava',
 fa='কৃষ্ণ মাটি দাক্ষিণাত্যৰ লাভা প্ৰবাহৰ ক্ষয় হোৱা আৱৰণ, গতিকে বেছল্ট ইয়াৰ মূল শিল, আৰু ইয়াৰ লো আৰু মেগনেছিয়াই মাটিক ক’লা ৰং দিয়ে',
 wa='বালিশিল, চূণশিল আৰু গ্ৰেনাইট ক্ষয় হৈ আন মাটি হয়, আৰু সেইবোৰৰ কোনোটোৱেই দাক্ষিণাত্যৰ ট্ৰেপ গঠন কৰা শিল নহয়, গতিকে সেইবোৰৰ পৰা কৃষ্ণ মাটি নহয়',
 ca='বেছল্ট লাভা ক্ষয় হৈ কৃষ্ণ মাটি গঠন হয়')
