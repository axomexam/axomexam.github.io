"""Batch 1316, India geography: hand facts for the 117 rows the gate and the advice pass flagged."""
import json

QS = json.load(open('/tmp/b1316.json', encoding='utf8'))
H = {}

H[0] = ('Madhya Pradesh has the largest forest cover in India by area, while Mizoram leads by percentage of area.',
        'ভাৰতত এলেকাৰ ফালৰপৰা মধ্যপ্ৰদেশত আটাইতকৈ বেছি অৰণ্য আছে, শতাংশৰ ফালৰপৰা মিজোৰাম আগত।')
H[1] = ('The Green Revolution in India centred on wheat, with high yielding seeds and assured irrigation in Punjab and Haryana.',
        'ভাৰতৰ সেউজ বিপ্লৱ ঘেঁহুৰ ওপৰত কেন্দ্ৰীভূত আছিল, পঞ্জাব আৰু হাৰিয়ানাত উচ্চ ফলনশীল বীজ আৰু নিশ্চিত জলসিঞ্চনৰ সৈতে।')
H[2] = ('Andhra Pradesh is called the Rice Bowl of India for its delta paddy fields of the Krishna and Godavari.',
        'কৃষ্ণা আৰু গোদাবৰীৰ ব-দ্বীপৰ ধাননিৰ বাবে অন্ধ্ৰপ্ৰদেশক ভাৰতৰ চাউলৰ ভঁৰাল বোলা হয়।')
H[3] = ('Jamshedpur in Jharkhand is the Steel City because the Tata Iron and Steel plant has stood there since 1907.',
        'ঝাৰখণ্ডৰ জামছেদপুৰ ষ্টীল চিটি, কাৰণ ১৯০৭ চনৰপৰা টাটা আয়ৰ এণ্ড ষ্টীল কাৰখানা তাত আছে।')
H[4] = ('Himadri is the northernmost and highest range of the Himalayas, called the Great Himalaya, holding Everest and Kanchenjunga.',
        'হিমাদ্ৰি হিমালয়ৰ আটাইতকৈ উত্তৰ আৰু ওখ শ্ৰেণী, যাক মহান হিমালয় বোলে, এভাৰেষ্ট আৰু কাঞ্চনজঙ্ঘা ইয়াত আছে।')
H[5] = ('Karnataka grows the largest share of India coffee, on the hills of Chikmagalur, Kodagu and Hassan.',
        'ভাৰতৰ বেছিভাগ কফি কৰ্ণাটকত চিকমাগালুৰ, কুৰ্গ আৰু হাছানৰ পাহাৰত হয়।')
H[6] = ('The leeward side of a mountain gets less rain because the air has already shed its moisture on the windward slope.',
        'পাহাৰৰ বতাহৰ বিপৰীত দিশত কম বৰষুণ হয়, কাৰণ বতাহে ইতিমধ্যে বতাহৰ অভিমুখী ঢালত পানী এৰি দিছে।')
H[7] = ('Jute is called the Golden Fibre of India because of the golden colour of the fibre and its cash value.',
        'জুটক ভাৰতৰ সোণালী আঁহ বোলা হয়, কাৰণ আঁহৰ সোণালী ৰং আৰু ইয়াৰ নগদ মূল্য।')
H[8] = ('The Sundarbans delta is built by the Ganga and the Brahmaputra, joined by the Meghna, and is the largest delta in the world.',
        'সুন্দৰবন ব-দ্বীপ গংগা আৰু ব্ৰহ্মপুত্ৰই মেঘনাৰ সৈতে গঢ়ে, আৰু ই বিশ্বৰ আটাইতকৈ ডাঙৰ ব-দ্বীপ।')
H[9] = ('The Arctic Ocean is the smallest and shallowest of the world oceans, around the North Pole.',
        'উত্তৰ মেৰুৰ চাৰিওফালে থকা সাগৰখন বিশ্বৰ আটাইতকৈ সৰু আৰু অগভীৰ মহাসাগৰ।')
H[10] = ('The Ganga begins at the Gangotri glacier as the Bhagirathi, at Gaumukh in Uttarakhand.',
         'গংগা গংগোত্ৰী হিমবাহত ভাগীৰথী হিচাপে উত্তৰাখণ্ডৰ গৌমুখত আৰম্ভ হয়।')
H[11] = ('Alluvial soil is laid down by rivers, which is why it is the richest soil of the northern plain.',
         'পলসুৱা মাটি নদীয়ে জমা কৰে, সেয়ে ই উত্তৰ সমতলৰ আটাইতকৈ উৰ্বৰ মাটি।')
H[12] = ('The south west monsoon brings most of India rainfall, from June to September, off the Arabian Sea and the Bay of Bengal.',
         'দক্ষিণ-পশ্চিম মৌচুমীয়ে ভাৰতৰ বেছিভাগ বৰষুণ আনে, জুনৰপৰা ছেপ্তেম্বৰলৈ, আৰৱ সাগৰ আৰু বংগোপসাগৰৰপৰা।')
H[14] = ('The Great Barrier Reef lies off the coast of Queensland in Australia and is the largest coral reef system.',
         'গ্ৰেট বেৰিয়াৰ ৰিফ অষ্ট্ৰেলিয়াৰ কুইন্সলেণ্ড উপকূলত আছে আৰু ই আটাইতকৈ ডাঙৰ প্ৰবাল প্ৰাচীৰ ব্যৱস্থা।')
H[15] = ('The troposphere is the lowest layer of the atmosphere, where weather and clouds form.',
         'ট্ৰপস্ফিয়াৰ বায়ুমণ্ডলৰ আটাইতকৈ তলৰ স্তৰ, যত বতৰ আৰু ডাৱৰৰ সৃষ্টি হয়।')
H[16] = ('Igneous rocks form when magma or lava cools and solidifies, as in basalt and granite.',
         'মেগমা বা লাভা ঠাণ্ডা হৈ কঠিন হোৱাৰপৰা আগ্নেয় শিলা গঠন হয়, যেনে বেছাল্ট আৰু গ্ৰেনাইট।')
H[17] = ('The Panna diamond mines lie in Madhya Pradesh, the only working diamond mines of India.',
         'পান্নাৰ হীৰাৰ খনি মধ্যপ্ৰদেশত, ভাৰতৰ একমাত্ৰ চলি থকা হীৰাৰ খনি।')
H[18] = ('Mawsynram in Meghalaya records the highest rainfall in the world, on the southern slope of the Khasi hills.',
         'মেঘালয়ৰ মৌচিনৰামত বিশ্বৰ সৰ্বাধিক বৰষুণ হয়, খাচী পাহাৰৰ দক্ষিণ ঢালত।')
H[19] = ('The Himalayas rose from the collision of the Indian plate with the Eurasian plate.',
         'ভাৰতীয় পাত আৰু ইউৰেছিয়ান পাতৰ সংঘৰ্ষৰপৰা হিমালয়ৰ উত্থান হয়।')
H[20] = ('Sambhar Lake in Rajasthan is famous for salt production from its brine.',
         'ৰাজেশ্বানৰ সাম্ভাৰ হ্ৰদ ইয়াৰ লুণীয়া পানীৰপৰা নিমখ উৎপাদনৰ বাবে বিখ্যাত।')
H[21] = ('Kharif crops are sown with the onset of the monsoon in June and July and harvested in autumn.',
         'খাৰিফ শস্য জুন-জুলাইত মৌচুমী আৰম্ভ হোৱাৰ লগে লগে সিঁচা হয় আৰু শৰৎকালত চপোৱা হয়।')
H[22] = ('The Mariana Trench, the deepest point on earth, lies in the Pacific Ocean near the Mariana islands.',
         'মাৰিয়ানা ট্ৰেঞ্চ, পৃথিৱীৰ আটাইতকৈ গভীৰ স্থান, মাৰিয়ানা দ্বীপপুঞ্জৰ ওচৰত প্ৰশান্ত মহাসাগৰত আছে।')
H[23] = ('The Bhakra Nangal dam stands on the Sutlej in Himachal Pradesh and feeds Punjab and Haryana.',
         'ভাক্ৰা নাঙ্গাল বান্ধ হিমাচল প্ৰদেশত সুতলুজ নদীত আছে আৰু পঞ্জাব তথা হাৰিয়ানাক পানী দিয়ে।')
H[24] = ('Angel Falls, the highest waterfall in the world, drops from the Auyan Tepui in Venezuela.',
         'এঞ্জেল ফলছ, বিশ্বৰ আটাইতকৈ ওখ জলপ্ৰপাত, ভেনিজুৱেলাৰ আউয়ান টেপুইৰপৰা পৰে।')
H[25] = ('Uttar Pradesh produces the largest share of India wheat, followed by Madhya Pradesh and Punjab.',
         'ভাৰতৰ ঘেঁহুৰ সৰ্বাধিক অংশ উত্তৰ প্ৰদেশত হয়, তাৰ পিছত মধ্যপ্ৰদেশ আৰু পঞ্জাব।')
H[26] = ('Nameri National Park in Sonitpur lies on the Jia Bharali, a north bank tributary of the Brahmaputra.',
         'শোণিতপুৰৰ নামেৰী ৰাষ্ট্ৰীয় উদ্যান জীয়া ভৰলী নদীৰ পাৰত, যি ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰৰ উপনদী।')
H[27] = ('The Godavari is called the Dakshin Ganga because it is the largest river of peninsular India.',
         'গোদাবৰীক দক্ষিণ গংগা বোলা হয়, কাৰণ ই উপদ্বীপীয় ভাৰতৰ আটাইতকৈ ডাঙৰ নদী।')
H[28] = ('Kanyakumari is the southernmost tip of the Indian mainland, where three seas meet.',
         'কন্যাকুমাৰী ভাৰতীয় মূল ভূখণ্ডৰ আটাইতকৈ দক্ষিণৰ মূৰ, যত তিনিখন সাগৰ মিলে।')
H[29] = ('The Chotanagpur plateau is called the Ruhr of India for its coal, iron and other minerals.',
         'কয়লা, লো আৰু অন্যান্য খনিজৰ বাবে ছোটানাগপুৰ মালভূমিক ভাৰতৰ ৰুৰ বোলা হয়।')
H[30] = ('Jog Falls on the Sharavati river in Karnataka is one of the highest plunge waterfalls of India.',
         'কৰ্ণাটকৰ শৰাৱতী নদীৰ জোগ জলপ্ৰপাত ভাৰতৰ আটাইতকৈ ওখ জলপ্ৰপাতবোৰৰ এটা।')
H[31] = ('Chilika in Odisha is the largest brackish water lagoon of India and a Ramsar site.',
         'ওড়িশাৰ চিলিকা ভাৰতৰ আটাইতকৈ ডাঙৰ লুণীয়া জলাশয় আৰু ৰামচাৰ স্থান।')
H[32] = ('Nathu La is the mountain pass on the Sikkim border with China, used for border trade.',
         'নাথু লা চীনৰ সৈতে ছিক্কিম সীমান্তৰ পৰ্বতীয়া গিৰিপথ, সীমান্ত বেপাৰত ব্যৱহৃত।')
H[33] = ('The Narmada flows through a rift valley between the Vindhya and Satpura and drains into the Arabian Sea.',
         'নৰ্মদা বিন্ধ্য আৰু সৎপুৰাৰ মাজৰ ফাট উপত্যকাৰ মাজেৰে বৈ আৰৱ সাগৰত পৰে।')
H[34] = ('Sambhar in Rajasthan is the largest inland saline lake of India, worked for salt.',
         'ৰাজেশ্বানৰ সাম্ভাৰ ভাৰতৰ আটাইতকৈ ডাঙৰ অন্তৰ্দেশীয় লুণীয়া হ্ৰদ, নিমখৰ বাবে ব্যৱহৃত।')
H[35] = ('The Palghat Gap in the Western Ghats links Kerala with Tamil Nadu through a low pass.',
         'পশ্চিম ঘাটৰ পালঘাট গিৰিপথে নিম্ন গিৰিপথেৰে কেৰালাক তামিলনাডুৰ সৈতে সংযোগ কৰে।')
H[36] = ('The south west monsoon brings India its main rainfall, and the retreating monsoon adds rain to the east coast.',
         'দক্ষিণ-পশ্চিম মৌচুমীয়ে ভাৰতৰ মূল বৰষুণ আনে, আৰু উভতি যোৱা মৌচুমীয়ে পূব উপকূলত বৰষুণ যোগ কৰে।')
H[37] = ('Gujarat produces the largest share of India cotton, on the black soil of Saurashtra and the north Gujarat plain.',
         'ভাৰতৰ বেছিভাগ কপাহ গুজৰাটত সৌৰাষ্ট্ৰৰ কৃষ্ণ মাটি আৰু উত্তৰ গুজৰাট সমতলত হয়।')
H[38] = ('Black soil holds moisture well and suits cotton, which is why it is called cotton soil.',
         'কৃষ্ণ মাটিয়ে পানী ধৰি ৰাখে আৰু কপাহৰ বাবে উপযুক্ত, সেয়ে ইয়াক কপাহী মাটি বোলা হয়।')
H[39] = ('Black soil is also called regur soil, formed from weathered lava of the Deccan.',
         'কৃষ্ণ মাটিক ৰেগুৰ মাটিও বোলা হয়, যি ডেক্কানৰ ক্ষয় হোৱা লাভাৰপৰা গঠিত।')
H[40] = ('Alluvial soil covers the largest area of India, spread over the northern plain and the deltas.',
         'পলসুৱা মাটিয়ে ভাৰতৰ আটাইতকৈ বেছি এলেকা আগুৰে, উত্তৰ সমতল আৰু ব-দ্বীপবোৰত বিস্তৃত।')
H[80] = ('The Narmada and the Tapti flow westwards into the Arabian Sea through rift valleys, unlike most peninsular rivers.',
         'নৰ্মদা আৰু তাপ্তীয়ে ফাট উপত্যকাৰ মাজেৰে পশ্চিমে আৰৱ সাগৰত পৰে, বেছিভাগ উপদ্বীপীয় নদীৰ বিপৰীতে।')
H[90] = ('The Indus Waters Treaty of 1960 gave India the eastern rivers, the Ravi, the Beas and the Sutlej.',
         '১৯৬০ চনৰ সিন্ধু জল চুক্তিয়ে ভাৰতক পূবৰ নদী ৰাৱী, বিয়াস আৰু সুতলুজ দিছিল।')
H[95] = ('The Godavari is called the Dakshin Ganga, the Ganga of the South, for its size and sanctity.',
         'আকাৰ আৰু পৱিত্ৰতাৰ বাবে গোদাবৰীক দক্ষিণ গংগা বোলা হয়।')
H[97] = ('The Kaveri waters the delta of Tamil Nadu and the uplands of Karnataka, so both states depend on it.',
         'কাবেৰীয়ে তামিলনাডুৰ ব-দ্বীপ আৰু কৰ্ণাটকৰ ওখ ভূমি জলসিঞ্চিত কৰে, সেয়ে দুয়ো ৰাজ্য ইয়াৰ ওপৰত নিৰ্ভৰশীল।')
H[104] = ('The Farakka barrage stands on the Ganga in West Bengal and diverts water to flush the Hooghly.',
          'ফৰাক্কা বেৰাজ পশ্চিম বংগত গংগা নদীত আছে আৰু হুগলীক পৰিষ্কাৰ কৰিবলৈ পানী ঘূৰায়।')
H[125] = ('The retreating monsoon brings rain to the east coast in October and November.',
          'উভতি যোৱা মৌচুমীয়ে অক্টোবৰ আৰু নৱেম্বৰত পূব উপকূলত বৰষুণ আনে।')
H[129] = ('Thorn forest and scrub grow in the semi arid parts of Rajasthan and Gujarat, where rain is scanty.',
          'বিৰল বৰষুণৰ ৰাজেশ্বান আৰু গুজৰাটৰ অৰ্ধ-শুকান অংশত কাঁইটীয়া অৰণ্য আৰু জোপোহা গছ-বন জন্মে।')
H[141] = ('The Narmada Bachao Andolan opposed the displacement caused by large dams on the Narmada.',
          'নৰ্মদা বচাও আন্দোলনে নৰ্মদাৰ ডাঙৰ বান্ধৰ বাবে হোৱা উচ্ছেদৰ বিৰোধিতা কৰিছিল।')
H[162] = ('The Coromandel coast runs along Tamil Nadu and Andhra Pradesh, facing the Bay of Bengal.',
          'কৰমণ্ডল উপকূল তামিলনাডু আৰু অন্ধ্ৰপ্ৰদেশৰ কাষেৰে বংগোপসাগৰৰ সন্মুখত বিস্তৃত।')
H[163] = ('The Northern Circars is the coastal plain of Odisha and Andhra Pradesh, north of the Coromandel.',
          'উত্তৰ চিৰকাৰ্ছ ওড়িশা আৰু অন্ধ্ৰপ্ৰদেশৰ উপকূলীয় সমতল, কৰমণ্ডলৰ উত্তৰে।')
H[166] = ('Iron ore is mined mainly in Odisha, Jharkhand and Chhattisgarh, in the Chota Nagpur and Bailadila belts.',
          'লো-আকৰিক মূলতঃ ওড়িশা, ঝাৰখণ্ড আৰু ছত্তীশগড়ত ছোটা নাগপুৰ আৰু বালিয়াদিলা পট্টিত তোলা হয়।')
H[167] = ('Coal reserves lie mainly in Jharkhand, Odisha and Chhattisgarh, in the Damodar and Mahanadi valleys.',
          'কয়লাৰ ভাণ্ডাৰ মূলতঃ ঝাৰখণ্ড, ওড়িশা আৰু ছত্তীশগড়ত দামোদৰ আৰু মহানদী উপত্যকাত।')
H[172] = ('The Durgapur steel plant was built with the help of the United Kingdom, as part of the second five year plan.',
          'দুৰ্গাপুৰ ইস্পাত কাৰখানা দ্বিতীয় পঞ্চবৰ্ষীয় পৰিকল্পনাৰ অংশ হিচাপে যুক্তৰাজ্যৰ সহায়ত নিৰ্মিত।')
H[175] = ('The cotton textile industry is concentrated in Maharashtra and Gujarat, near the cotton belt and the ports.',
          'কপাহী বস্ত্ৰ উদ্যোগ মূলতঃ মহাৰাষ্ট্ৰ আৰু গুজৰাটত, কপাহী অঞ্চল আৰু বন্দৰৰ ওচৰত।')
H[176] = ('The jute industry is concentrated in West Bengal along the Hooghly, close to the jute fields of the delta.',
          'জুট উদ্যোগ পশ্চিম বংগত হুগলীৰ কাষে, ব-দ্বীপৰ পাট খেতিৰ ওচৰত কেন্দ্ৰীভূত।')
H[177] = ('Sugar mills cluster in Uttar Pradesh and Maharashtra, the two largest cane growing states.',
          'চেনিৰ কল উত্তৰ প্ৰদেশ আৰু মহাৰাষ্ট্ৰত, দুখন আটাইতকৈ ডাঙৰ আখ উৎপাদক ৰাজ্যত।')
H[178] = ('Iron and steel plants cluster on the Chota Nagpur plateau because coal, iron ore and water are all near.',
          'কয়লা, লো-আকৰি আৰু পানী ওচৰত থকাৰ বাবে ইস্পাত কাৰখানা ছোটা নাগপুৰ মালভূমিত গোট খাইছে।')
H[179] = ('The software industry clusters in Bengaluru, Hyderabad and Pune, around their engineering talent and parks.',
          'চফ্টৱেৰ উদ্যোগ বেংগালুৰু, হায়দৰাবাদ আৰু পুণেত, তেওঁলোকৰ অভিযান্ত্ৰিক প্ৰতিভা আৰু উদ্যানৰ চাৰিওফালে গোট খাইছে।')
H[181] = ('Tarapur, Rawatbhata and Kalpakkam are among the nuclear power stations of India, in Maharashtra, Rajasthan and Tamil Nadu.',
          'তাৰাপুৰ, ৰাৱতভাটা আৰু কল্পক্কম ভাৰতৰ পাৰমাণৱিক কেন্দ্ৰ, মহাৰাষ্ট্ৰ, ৰাজেশ্বান আৰু তামিলনাডুত।')
H[189] = ('The Grand Trunk Road runs from Kolkata through Delhi and on to Peshawar, the old imperial highway.',
          'গ্ৰেণ্ড ট্ৰাংক ৰোড কলকাতাৰপৰা দিল্লী হৈ পেশাৱাৰলৈ যায়, পুৰণি সাম্ৰাজ্যিক পথ।')
H[190] = ('The Golden Quadrilateral links Delhi, Mumbai, Chennai and Kolkata in a four sided highway network.',
          'সোণালী চতুৰ্ভুজে দিল্লী, মুম্বাই, চেন্নাই আৰু কলকাতাক চাৰি ফালৰ পথ জালত সংযোগ কৰে।')
H[211] = ('The Himalayas are fold mountains, raised by the compression of crust as the Indian plate pushed north.',
          'হিমালয় ভাঁজ পৰ্বত, ভাৰতীয় পাত উত্তৰে ঠেলাৰ ফলত ভূত্বকৰ চাপৰপৰা উত্থিত।')
H[212] = ('The Aravalli is one of the oldest fold mountain systems in the world, worn down to low hills.',
          'আৰাৱলী বিশ্বৰ আটাইতকৈ পুৰণি ভাঁজ পৰ্বত শ্ৰেণীৰ এটা, জীৰ্ণ হৈ নিচ পাহাৰ হৈছে।')
H[215] = ('The Deccan plateau slopes gently towards the east, so its big rivers run into the Bay of Bengal.',
          'ডেক্কান মালভূমি পূবে লাহে লাহে ঢাল খায়, সেয়ে ইয়াৰ ডাঙৰ নদীবোৰ বংগোপসাগৰত পৰে।')
H[216] = ('The Chota Nagpur plateau is important for its minerals and the heavy industry built on them.',
          'ছোটা নাগপুৰ মালভূমি ইয়াৰ খনিজ আৰু তাত নিৰ্মিত গধুৰ উদ্যোগৰ বাবে গুৰুত্বপূৰ্ণ।')
H[217] = ('The Malwa plateau lies mainly in Madhya Pradesh, between the Vindhya and the Aravalli.',
          'মালৱা মালভূমি মূলতঃ মধ্যপ্ৰদেশত, বিন্ধ্য আৰু আৰাৱলীৰ মাজত।')
H[219] = ('The Garo-Rajmahal gap separates the Meghalaya plateau from the main peninsular block.',
          'গাৰো-ৰাজমহল ফাটে মেঘালয় মালভূমিক মূল উপদ্বীপীয় খণ্ডৰপৰা পৃথক কৰে।')
H[226] = ('The northern plain is built of alluvium laid down by the Himalayan rivers over long ages.',
          'উত্তৰ সমতল দীৰ্ঘ কালজুৰি হিমালয়ৰ নদীয়ে জমা কৰা পলসেৰে গঠিত।')
H[229] = ('A doab is the land between two rivers, as the Ganga-Yamuna doab of Uttar Pradesh.',
          'দোৱাব হৈছে দুই নদীৰ মাজৰ ভূমি, যেনে উত্তৰ প্ৰদেশৰ গংগা-যমুনা দোৱাব।')
H[232] = ('The Thar gets little rain because the Aravalli stands across the monsoon path and the region is far inland.',
          'থৰত কম বৰষুণ হয়, কাৰণ আৰাৱলীয়ে মৌচুমীৰ পথ অতিক্ৰম কৰি আছে আৰু অঞ্চলটো অন্তৰ্দেশীয়।')
H[237] = ('October heat comes when humidity stays high after the rains while temperatures are still warm.',
          'বৰষুণৰ পিছত আৰ্দ্ৰতা বেছি থাকি উষ্ণতাও গৰম থাকিলে অক্টোবৰৰ গৰম হয়।')
H[246] = ('The Sundarbans is threatened by rising salinity and sea level change, besides cyclones and clearing.',
          'ঘূৰ্ণীবতাহ আৰু পৰিষ্কাৰৰ বাহিৰেও বাঢ়ি অহা লুণীয়াভাৱ আৰু সাগৰ পৃষ্ঠৰ পৰিৱৰ্তনে সুন্দৰবনক ভাবুকি দিয়ে।')
H[255] = ('India coral reefs lie in the Gulf of Mannar, the Gulf of Kutch and the Andaman and Nicobar islands.',
          'ভাৰতৰ প্ৰবাল প্ৰাচীৰ মান্নাৰ উপসাগৰ, কচ্ছ উপসাগৰ আৰু আন্দামান-নিকোবৰ দ্বীপপুঞ্জত আছে।')
H[268] = ('Sambhar, the largest inland salt lake of India, lies in Rajasthan near Jaipur.',
          'ভাৰতৰ আটাইতকৈ ডাঙৰ অন্তৰ্দেশীয় নিমখৰ হ্ৰদ সাম্ভাৰ ৰাজেশ্বানত জয়পুৰৰ ওচৰত আছে।')
H[270] = ('Keibul Lamjao in Manipur is the only floating national park in the world, on Loktak Lake.',
          'মণিপুৰৰ কেইবুল লামজাও বিশ্বৰ একমাত্ৰ ভাসমান ৰাষ্ট্ৰীয় উদ্যান, লোকতাক হ্ৰদত।')
H[272] = ('The Indian one horned rhinoceros survives mainly in Assam and West Bengal, in Kaziranga and Jaldapara.',
          'ভাৰতীয় একশিংগীয়া গঁড় মূলতঃ অসম আৰু পশ্চিম বংগত, কাজিৰঙা আৰু জলদাপাড়াত ৰৈছে।')
H[273] = ('The Asiatic wild ass, the ghudkhar, lives mainly in the Little Rann of Kutch in Gujarat.',
          'এছিয়ান বনৰীয়া গাধ, ঘুড়খৰ, মূলতঃ গুজৰাটৰ সৰু কচ্ছৰ ৰণত বাস কৰে।')
H[293] = ('The Centre for Earth Science Studies is located at Thiruvananthapuram in Kerala.',
          'ভূ-বিজ্ঞান অধ্যয়ন কেন্দ্ৰ কেৰালাৰ তিৰুৱনন্তপুৰমত অৱস্থিত।')
H[294] = ('The Met department runs area cyclone warning centres for the Bay of Bengal at Kolkata and Bhubaneswar.',
          'বতৰ বিভাগে বংগোপসাগৰৰ বাবে কলকাতা আৰু ভুৱনেশ্বৰত অঞ্চল ভিত্তিক ঘূৰ্ণীবতাহ সতৰ্কতা কেন্দ্ৰ চলায়।')
H[299] = ('The monsoon forecast guides sowing, reservoir release and drought planning for agriculture and water management.',
          'মৌচুমীৰ পূৰ্বানুমানে সিঁচা, জলভঁৰাল এৰা আৰু খৰাং পৰিকল্পনাত কৃষি আৰু জল ব্যৱস্থাপনাক পথ দেখুৱায়।')
H[301] = ('A monsoon season is called deficient when rainfall is below 90 per cent of the long period average.',
          'বৰষুণ দীৰ্ঘকালীন গড়ৰ ৯০ শতাংশৰ তলত থাকিলে মৌচুমী ঋতুক অভাৱপূৰ্ণ বোলা হয়।')
H[304] = ('The monsoon trough is the low pressure belt over the northern plain that shifts north and south with the monsoon.',
          'মৌচুমী খাদ হৈছে উত্তৰ সমতলৰ ওপৰৰ নিম্ন চাপৰ পটি, যি মৌচুমীৰ সৈতে উত্তৰ-দক্ষিণলৈ লৰচৰ কৰে।')
H[305] = ('Himalayan rivers run all year because snow and glacier melt feed them in the dry summer months.',
          'হিমালয়ৰ নদী বছৰজুৰি বৈ থাকে, কাৰণ শুকান গ্ৰীষ্মত বৰফ আৰু হিমবাহ গলি সিহঁতক পুষ্টি দিয়ে।')
H[307] = ('The peninsular rivers mostly follow the slope of the plateau and run east, with radial patterns around domes.',
          'উপদ্বীপীয় নদীবোৰে বেছিভাগ মালভূমিৰ ঢাল অনুসৰি পূবে বৈ যায়, গম্বুজৰ চাৰিওফালে ৰেডিয়েল আকাৰত।')
H[308] = ('The Ganga basin is the largest in India and covers about a quarter of the country area.',
          'গংগা অৱবাহিকা ভাৰতৰ আটাইতকৈ ডাঙৰ আৰু দেশৰ প্ৰায় চতুৰ্থাংশ এলেকা আগুৰে।')
H[311] = ('The Indus basin in India lies mainly in Punjab, Haryana and Ladakh, with parts of Himachal and Rajasthan.',
          'ভাৰতত সিন্ধু অৱবাহিকা মূলতঃ পঞ্জাব, হাৰিয়ানা আৰু লাদাখত, হিমাচল আৰু ৰাজেশ্বানৰ অংশ লৈ।')
H[312] = ('The Narmada runs through a rift valley between the Vindhya and the Satpura, which gives it a straight course.',
          'নৰ্মদা বিন্ধ্য আৰু সৎপুৰাৰ মাজৰ ফাট উপত্যকাৰ মাজেৰে বৈ যায়, সেয়ে ইয়াৰ গতিপথ সৰল।')
H[313] = ('The Mahanadi basin lies mainly in Chhattisgarh, where it rises, and Odisha, where it forms its delta.',
          'মহানদী অৱবাহিকা মূলতঃ ছত্তীশগড়ত, যত উৎপত্তি, আৰু ওড়িশাত, যত ব-দ্বীপ গঢ়ে।')
H[315] = ('The Kaveri dispute involves Karnataka, Tamil Nadu, Kerala and Puducherry, the states in its basin.',
          'কাবেৰী বিবাদত কৰ্ণাটক, তামিলনাডু, কেৰালা আৰু পুডুচেৰী জড়িত, ইয়াৰ অৱবাহিকাৰ ৰাজ্যসমূহ।')
H[317] = ('The Ghaggar-Hakra palaeochannel is studied because it may be the lost Saraswati of ancient texts.',
          'ঘগ্গৰ-হাক্ৰা পুৰা-জলপথ অধ্যয়ন কৰা হয়, কাৰণ ই পুৰণি গ্ৰন্থৰ হেৰুৱা সৰস্বতী হব পাৰে।')
H[319] = ('The Upper Bari Doab canal is one of the oldest canal systems in India, built in the Punjab in the Mughal and Sikh years.',
          'উজনি বাড়ী দোৱাব খাল ভাৰতৰ আটাইতকৈ পুৰণি খাল ব্যৱস্থাৰ এটা, পঞ্জাবত মোগল আৰু শিখ কালত নিৰ্মিত।')
H[320] = ('The Suez route matters to India west coast trade because it shortens the sea distance to Europe.',
          'চুয়েজ পথে ভাৰতৰ পশ্চিম উপকূলৰ বেপাৰত গুৰুত্বপূৰ্ণ, কাৰণ ই ইউৰোপলৈ সাগৰীয় দুৰত্ব কমায়।')
H[322] = ('The Palk Bay fishing dispute is between India and Sri Lanka over fishing rights across the narrow strait.',
          'পাল্ক উপসাগৰৰ মাছমৰীয়া বিবাদ ভাৰত আৰু শ্ৰীলংকাৰ মাজত, সৰু সাগৰীয় সন্ধিৰ মাছমৰীয়া অধিকাৰ লৈ।')
H[323] = ('The Sir Creek dispute is between India and Pakistan over a marshy creek in the Rann of Kutch.',
          'চিৰ ক্ৰীক বিবাদ ভাৰত আৰু পাকিস্তানৰ মাজত, কচ্ছৰ ৰণৰ জলাশয় অঞ্চল লৈ।')
H[324] = ('The New Moore island dispute was between India and Bangladesh over a bay island that has since submerged.',
          'নিউ মূৰ দ্বীপ বিবাদ ভাৰত আৰু বাংলাদেশৰ মাজত আছিল, উপসাগৰীয় দ্বীপ লৈ, যি এতিয়া ডুব গৈছে।')
H[325] = ('The Kalapani area dispute is between India and Nepal over the source of the Kali river.',
          'কালাপানী এলেকাৰ বিবাদ ভাৰত আৰু নেপালৰ মাজত, কালী নদীৰ উৎস লৈ।')
H[326] = ('The Doklam standoff involved India, Bhutan and China at the trijunction of their borders.',
          'ডোকলাম সংঘৰ্ষত ভাৰত, ভূটান আৰু চীন জড়িত আছিল, তেওঁলোকৰ সীমাৰ তিনিও-সংযোগস্থলত।')
H[327] = ('The Line of Actual Control is the effective boundary between India and China, without a settled alignment.',
          'প্ৰকৃত নিয়ন্ত্ৰণ ৰেখা ভাৰত আৰু চীনৰ মাজৰ কাৰ্যকৰী সীমা, স্থিৰ সীমাৰেখা নোহোৱাকৈ।')
H[331] = ('The northernmost latitude of India passes through Jammu and Kashmir, near the Karakoram.',
          'ভাৰতৰ আটাইতকৈ উত্তৰৰ অক্ষাংশ জম্মু-কাশ্মীৰৰ মাজেৰে, কাৰাকোৰামৰ ওচৰত যায়।')
H[332] = ('The Karakoram range lies in the northern part of Jammu and Kashmir and Ladakh, beyond the Himalaya.',
          'কাৰাকোৰাম শ্ৰেণী জম্মু-কাশ্মীৰ আৰু লাদাখৰ উত্তৰ অংশত, হিমালয়ৰ সিপাৰে আছে।')
H[339] = ('The Nandakini and the Alaknanda meet at Nandaprayag, one of the prayags of Uttarakhand.',
          'নন্দাকিনী আৰু অলকানন্দা নন্দপ্ৰয়াগত মিলে, উত্তৰাখণ্ডৰ প্ৰয়াগবোৰৰ এটা।')
H[341] = ('At Devprayag the Bhagirathi and the Alaknanda unite and the river is called the Ganga from there.',
          'দেৱপ্ৰয়াগত ভাগীৰথী আৰু অলকানন্দা মিলে আৰু তাৰপৰাই নদীখনক গংগা বোলা হয়।')
H[342] = ('The Ganga is called the Bhagirathi from Gaumukh down to Devprayag.',
          'গৌমুখৰপৰা দেৱপ্ৰয়াগলৈ গংগাক ভাগীৰথী বোলা হয়।')
H[344] = ('The Hooghly carries the port traffic of Kolkata, linking the city to the sea.',
          'হুগলীয়ে কলকাতাৰ বন্দৰৰ চলাচল কঢ়িয়ায়, চহৰখনক সাগৰৰ সৈতে সংযোগ কৰি।')
H[345] = ('The Damodar Valley Corporation provides power, irrigation and flood control on the Damodar.',
          'দামোদৰ উপত্যকা নিগমে দামোদৰত বিদ্যুৎ, জলসিঞ্চন আৰু বানপানী নিয়ন্ত্ৰণ যোগায়।')
H[346] = ('The Tungabhadra project is a joint venture of Karnataka and Andhra Pradesh on the Tungabhadra.',
          'তুঙ্গভদ্ৰা প্ৰকল্প কৰ্ণাটক আৰু অন্ধ্ৰপ্ৰদেশৰ যুটীয়া উদ্যোগ, তুঙ্গভদ্ৰা নদীত।')
H[347] = ('The Indira Gandhi canal has extended cultivation into the desert fringe of Rajasthan.',
          'ইন্দিৰা গান্ধী খালে ৰাজেশ্বানৰ মৰুভূমিৰ কিনাৰালৈ খেতি বিস্তাৰ কৰিছে।')
H[348] = ('The Krishna-Godavari basin is important for oil and gas production off the Andhra coast.',
          'কৃষ্ণা-গোদাবৰী অৱবাহিকা অন্ধ্ৰ উপকূলৰ তেল আৰু গেছ উৎপাদনৰ বাবে গুৰুত্বপূৰ্ণ।')
H[349] = ('The Cauvery delta is important for rice cultivation, watered by the Grand Anicut canal system.',
          'কাবেৰী ব-দ্বীপ ধান খেতিৰ বাবে গুৰুত্বপূৰ্ণ, গ্ৰেণ্ড এনিকাট খাল ব্যৱস্থাৰে জলসিঞ্চিত।')
H[350] = ('The Godavari delta supports rice, coconut and fishing in Andhra Pradesh.',
          'গোদাবৰী ব-দ্বীপে অন্ধ্ৰপ্ৰদেশত ধান, নাৰিকল আৰু মাছমৰীয়াক ধৰি ৰাখে।')
H[352] = ('The Sundarbans mangroves absorb storm surges and reduce erosion along the coast.',
          'সুন্দৰবনৰ মেনগ্ৰোভে ধুমুহাৰ ঢৌ শোষণ কৰে আৰু উপকূলৰ ক্ষয় কমায়।')
H[363] = ('The Indian Ocean supplies the moisture that the monsoon carries over India.',
          'ভাৰত মহাসাগৰে সেই আৰ্দ্ৰতা যোগায় যি মৌচুমীয়ে ভাৰতৰ ওপৰত কঢ়িয়ায়।')
H[366] = ('The 1999 Odisha super cyclone caused very heavy loss of life and led to much better preparedness.',
          '১৯৯৯ৰ ওড়িশাৰ মহা ঘূৰ্ণীবতাহে বিশাল প্ৰাণহানি ঘটাইছিল আৰু বহুত উন্নত পূৰ্বপ্ৰস্তুতিৰ সূচনা কৰিছিল।')
H[367] = ('The Bhuj earthquake of 2001 struck Gujarat and was one of the most destructive quakes of India.',
          '২০০১ৰ ভূজ ভূমিকম্পে গুজৰাটত আঘাত হানিছিল আৰু ভাৰতৰ আটাইতকৈ ধ্বংসকাৰী ভূমিকম্পবোৰৰ এটা আছিল।')
H[368] = ('The Latur earthquake of 1993 struck Maharashtra and led to a national review of building codes.',
          '১৯৯৩ৰ লাতুৰ ভূমিকম্পে মহাৰাষ্ট্ৰত আঘাত হানি নিৰ্মাণ নীতিৰ ৰাষ্ট্ৰীয় পুনৰীক্ষণৰ সূচনা কৰিছিল।')
H[371] = ('The Chennai water crisis is a problem of groundwater depletion and an erratic monsoon.',
          'চেন্নাইৰ পানী সংকট ভূগৰ্ভস্থ পানীৰ ক্ষয় আৰু অনিয়মিত মৌচুমীৰ সমস্যা।')
H[387] = ('The Mahadayi dispute involves Goa, Karnataka and Maharashtra over sharing the river water.',
          'মহাদায়ী বিবাদত গোৱা, কৰ্ণাটক আৰু মহাৰাষ্ট্ৰ নদীৰ পানী ভাগ কৰাৰ বিষয়ত জড়িত।')
H[388] = ('The Mahanadi water dispute is between Odisha and Chhattisgarh over the upper Mahanadi.',
          'মহানদী জল বিবাদ ওড়িশা আৰু ছত্তীশগড়ৰ মাজত, উজনি মহানদী লৈ।')
H[389] = ('The Vansadhara water dispute is between Odisha and Andhra Pradesh.',
          'বংশধাৰা জল বিবাদ ওড়িশা আৰু অন্ধ্ৰপ্ৰদেশৰ মাজত।')
H[390] = ('The Babli barrage dispute is between Maharashtra and Telangana on the Godavari.',
          'বাবলী বেৰাজ বিবাদ মহাৰাষ্ট্ৰ আৰু তেলেংগানাৰ মাজত, গোদাবৰী নদীত।')
H[41] = ('Laterite soil forms where high rainfall and high temperature leach the soil, as on the Konkan and Malabar coasts.',
         'উচ্চ বৰষুণ আৰু উচ্চ উষ্ণতাত মাটি ধুই যোৱাৰপৰা লেটেৰাইট মাটি গঠন হয়, যেনে কোংকণ আৰু মালাবাৰ উপকূলত।')
H[42] = ('Jhum, the slash and burn cultivation, is practised mainly in the hills of North-East India.',
         'ঝুম, অৰ্থাৎ কাটি-পুৰি খেতি, মূলতঃ উত্তৰ-পূব ভাৰতৰ পাহাৰত কৰা হয়।')
H[43] = ('Assam produces the largest share of India tea, on the plains of the Brahmaputra and Barak valleys.',
         'ভাৰতৰ বেছিভাগ চাহ অসমত হয়, ব্ৰহ্মপুত্ৰ আৰু বৰাক উপত্যকাৰ সমতলত।')
H[44] = ('Uttar Pradesh produces the most milk in India, followed by Rajasthan and Madhya Pradesh.',
         'ভাৰতত সৰ্বাধিক গাখীৰ উত্তৰ প্ৰদেশত উৎপাদন হয়, তাৰ পিছত ৰাজেশ্বান আৰু মধ্যপ্ৰদেশ।')
H[45] = ('Kerala leads in pepper and spices, on the humid slopes of the Western Ghats.',
         'পশ্চিম ঘাটৰ আৰ্দ্ৰ ঢালত কেৰালাই মৰিচ আৰু মছলাৰ ক্ষেত্ৰত আগত।')
H[46] = ('Black soil of the Deccan formed by the weathering of basaltic lava, which is why it is also called lava soil.',
         'ডেক্কানৰ কৃষ্ণ মাটি বেছাল্টিক লাভাৰ ক্ষয়ৰপৰা গঠিত, সেয়ে ইয়াক লাভা মাটিও বোলা হয়।')
H[50] = ('The Tropic of Cancer crosses eight Indian states, from Gujarat to Mizoram.',
         'কৰ্কট ৰেখাই ভাৰতৰ আঠখন ৰাজ্য অতিক্ৰম কৰে, গুজৰাটৰপৰা মিজোৰামলৈ।')
H[51] = ('The Tropic of Cancer does not pass through Kerala, which lies south of it.',
         'কৰ্কট ৰেখা কেৰালাৰ মাজেৰে নাযায়, কাৰণ ৰাজ্যখন ইয়াৰ দক্ষিণে।')
H[53] = ('India standard meridian, 82 degrees 30 minutes east, passes near Mirzapur in Uttar Pradesh and sets Indian Standard Time.',
         'ভাৰতৰ মানক মধ্যৰেখা, ৮২ ডিগ্ৰী ৩০ মিনিট পূব, উত্তৰ প্ৰদেশৰ মিৰ্জাপুৰৰ ওচৰেৰে যায় আৰু ভাৰতীয় মান সময় নিৰ্ধাৰণ কৰে।')
H[54] = ('India runs about 3,214 km from north to south and about 2,933 km from east to west.',
         'ভাৰত উত্তৰৰপৰা দক্ষিণলৈ প্ৰায় ৩,২১৪ কিলোমিটাৰ আৰু পূবৰপৰা পশ্চিমলৈ প্ৰায় ২,৯৩৩ কিলোমিটাৰ।')
H[58] = ('The northernmost point of India lies in the Jammu and Kashmir region, in the Karakoram near Indira Col.',
         'ভাৰতৰ আটাইতকৈ উত্তৰৰ বিন্দু জম্মু-কাশ্মীৰ অঞ্চলত, কাৰাকোৰামৰ ইন্দিৰা কোলৰ ওচৰত।')
H[60] = ('India coastline, including the islands, runs about 7,516 km, with Gujarat having the longest state coast.',
         'দ্বীপপুঞ্জকে ধৰি ভাৰতৰ উপকূল প্ৰায় ৭,৫১৬ কিলোমিটাৰ, গুজৰাটৰ উপকূল ৰাজ্যসমূহৰ ভিতৰত আটাইতকৈ দীঘল।')
H[66] = ('The Indian landmass collided with the Eurasian plate, and that collision raised the Himalayan chain.',
         'ভাৰতীয় ভূখণ্ড ইউৰেছিয়ান পাতৰ সৈতে সংঘৰ্ষিত হৈছিল, আৰু সেই সংঘৰ্ষণে হিমালয় শৃংখলা উত্থাপন কৰিছিল।')
H[85] = ('The Ganga splits near Farakka in West Bengal, and the Bhagirathi-Hooghly branch reaches the sea at Sagar.',
         'গংগা পশ্চিম বংগত ফৰাক্কাৰ ওচৰত দুভাগ হয়, আৰু ভাগীৰথী-হুগলী শাখা সাগৰত পৰে।')
H[101] = ('The Tehri dam stands on the Bhagirathi in Uttarakhand, one of the highest dams of India.',
          'তেহৰী বান্ধ উত্তৰাখণ্ডত ভাগীৰথী নদীত আছে, ভাৰতৰ আটাইতকৈ ওখ বান্ধবোৰৰ এটা।')
H[111] = ('The Thar desert lies mainly in western Rajasthan, with parts in Gujarat and Punjab.',
          'থৰ মৰুভূমি মূলতঃ পশ্চিম ৰাজেশ্বানত, কিছুমান অংশ গুজৰাট আৰু পঞ্জাবত।')
H[112] = ('The Indian desert is also called Marusthali, the land of death, in the Rajasthan plain.',
          'ভাৰতীয় মৰুভূমিক মৰুস্থলীও বোলা হয়, ৰাজেশ্বান সমতলত।')
H[131] = ('The Indian Council of Forestry Research and Education is headquartered at Dehradun in Uttarakhand.',
          'ভাৰতীয় বন গৱেষণা আৰু শিক্ষা পৰিষদৰ মুখ্য কাৰ্যালয় উত্তৰাখণ্ডৰ ডেৰাডুনত।')
H[134] = ('The Zoological Survey of India is headquartered at Kolkata, the oldest zoological survey body of the country.',
          'ভাৰতীয় প্ৰাণীবিজ্ঞান সমীক্ষাৰ মুখ্য কাৰ্যালয় কলকাতাত, দেশৰ আটাইতকৈ পুৰণি প্ৰাণী সমীক্ষা সংস্থা।')
H[135] = ('The Nilgiri biosphere reserve was the first of India, declared in 1986.',
          'নীলগিৰি জীৱমণ্ডল সংৰক্ষণ ভাৰতৰ প্ৰথম, ১৯৮৬ চনত ঘোষিত।')
H[136] = ('Project Tiger was launched in 1973 to save the tiger and its habitat.',
          '১৯৭৩ চনত বাঘ আৰু ইয়াৰ বাসস্থান ৰক্ষাৰ বাবে প্ৰজেক্ট টাইগাৰ আৰম্ভ হয়।')
H[137] = ('Project Elephant was launched in 1992 to protect elephants and their corridors.',
          '১৯৯২ চনত হাতী আৰু ইয়াৰ পথ সুৰক্ষাৰ বাবে প্ৰজেক্ট এলিফেণ্ট আৰম্ভ হয়।')
H[138] = ('The Wildlife Protection Act of India was passed in 1972 and set up the schedules of protected species.',
          'ভাৰতৰ বন্যপ্ৰাণী সুৰক্ষা আইন ১৯৭২ চনত গৃহীত হয় আৰু সংৰক্ষিত প্ৰজাতিৰ তালিকা স্থাপন কৰে।')
H[143] = ('The 2011 census put the population of India at about 121 crore.',
          '২০১১ৰ জনগণনাত ভাৰতৰ জনসংখ্যা প্ৰায় ১২১ কোটি আছিল।')
H[145] = ('Bihar has the highest population density among the states of India.',
          'ভাৰতৰ ৰাজ্যসমূহৰ ভিতৰত বিহাৰত জনঘনত্ব সৰ্বাধিক।')
H[149] = ('Goa is the smallest state of India by area, after the union territories are set aside.',
          'কেন্দ্ৰীয় শাসিত অঞ্চল বাদ দিলে এলেকাৰ ফালৰপৰা গোৱা ভাৰতৰ আটাইতকৈ সৰু ৰাজ্য।')
H[151] = ('Telangana was created in 2014, carved out of Andhra Pradesh.',
          'তেলেংগানা ২০১৪ চনত অন্ধ্ৰপ্ৰদেশৰপৰা পৃথক কৰি গঠন কৰা হয়।')
H[152] = ('Uttarakhand was created in 2000 out of Uttar Pradesh, and was first called Uttaranchal.',
          'উত্তৰাখণ্ড ২০০০ চনত উত্তৰ প্ৰদেশৰপৰা গঠিত, আৰু প্ৰথমে উত্তৰাঞ্চল নামেৰে জনাজাত আছিল।')
H[153] = ('Jharkhand was created in 2000 out of Bihar.',
          'ঝাৰখণ্ড ২০০০ চনত বিহাৰৰপৰা গঠিত হয়।')
H[154] = ('Chhattisgarh was created in 2000 out of Madhya Pradesh.',
          'ছত্তীশগড় ২০০০ চনত মধ্যপ্ৰদেশৰপৰা গঠিত হয়।')
H[158] = ('Lakshadweep is separated from the Maldives by the Eight Degree Channel.',
          'আঠ ডিগ্ৰী চেনেলে লক্ষদ্বীপক মালদ্বীপৰপৰা পৃথক কৰে।')
H[174] = ('The first cotton textile mill of India was set up at Mumbai in 1854.',
          'ভাৰতৰ প্ৰথম কপাহী বস্ত্ৰ কাৰখানা ১৮৫৪ চনত মুম্বাইত স্থাপিত হয়।')
H[203] = ('The National Atlas and Thematic Mapping Organisation is located at Kolkata.',
          'ৰাষ্ট্ৰীয় এটলাছ আৰু থিমেটিক মেপিং সংস্থা কলকাতাত অৱস্থিত।')
H[204] = ('The Wadia Institute of Himalayan Geology is located at Dehradun.',
          'ৱাদিয়া হিমালয় ভূতত্ত্ব প্ৰতিষ্ঠান ডেৰাডুনত অৱস্থিত।')
H[205] = ('The Geological Survey of India was established in 1851, one of the oldest survey bodies in the world.',
          'ভাৰতীয় ভূতাত্ত্বিক সমীক্ষা ১৮৫১ চনত স্থাপিত, বিশ্বৰ আটাইতকৈ পুৰণি সমীক্ষা সংস্থাবোৰৰ এটা।')
H[247] = ('The Gir forest in Gujarat is the last home of the Asiatic lion.',
          'গুজৰাটৰ গিৰ অৰণ্য এছিয়ান সিংহৰ অন্তিম বাসস্থান।')
H[263] = ('Gujarat has the longest coastline among the Indian states.',
          'ভাৰতীয় ৰাজ্যসমূহৰ ভিতৰত গুজৰাটৰ উপকূল আটাইতকৈ দীঘল।')
H[282] = ('The National Green Tribunal was established in 2010 to hear environmental cases.',
          'পৰিৱেশ গোচৰ শুনিবলৈ ৰাষ্ট্ৰীয় সেউজ ন্যায়াধিকৰণ ২০১০ চনত স্থাপিত হয়।')
H[283] = ('The Wildlife Institute of India is located at Dehradun in Uttarakhand.',
          'ভাৰতীয় বন্যপ্ৰাণী প্ৰতিষ্ঠান উত্তৰাখণ্ডৰ ডেৰাডুনত অৱস্থিত।')
H[284] = ('The Indian Institute of Forest Management is located at Bhopal in Madhya Pradesh.',
          'ভাৰতীয় বন ব্যৱস্থাপনা প্ৰতিষ্ঠান মধ্যপ্ৰদেশৰ ভূপালত অৱস্থিত।')
H[286] = ('The Central Marine Fisheries Research Institute is located at Kochi in Kerala.',
          'কেন্দ্ৰীয় সাগৰীয় মাছমৰীয়া গৱেষণা প্ৰতিষ্ঠান কেৰালাৰ কোচিত অৱস্থিত।')
H[287] = ('The National Bureau of Soil Survey and Land Use Planning is located at Nagpur in Maharashtra.',
          'ৰাষ্ট্ৰীয় মাটি সমীক্ষা আৰু ভূমি ব্যৱহাৰ পৰিকল্পনা ব্যুৰো মহাৰাষ্ট্ৰৰ নাগপুৰত অৱস্থিত।')
H[288] = ('The National Remote Sensing Centre is located at Hyderabad in Telangana.',
          'ৰাষ্ট্ৰীয় দূৰ সংবেদন কেন্দ্ৰ তেলেংগানাৰ হায়দৰাবাদত অৱস্থিত।')
H[292] = ('The National Institute of Oceanography is located at Goa.',
          'ৰাষ্ট্ৰীয় সাগৰবিজ্ঞান প্ৰতিষ্ঠান গোৱাত অৱস্থিত।')
H[297] = ('The National Crisis Management Committee is chaired by the Cabinet Secretary.',
          'ৰাষ্ট্ৰীয় সংকট ব্যৱস্থাপনা সমিতিৰ অধ্যক্ষ কেবিনেট সচিব।')
H[329] = ('The Radcliffe Line, the boundary between India and Pakistan, was drawn in 1947.',
          'ভাৰত আৰু পাকিস্তানৰ সীমা ৰেডক্লিফ ৰেখা ১৯৪৭ চনত টনা হয়।')
H[336] = ('The Yamunotri glacier feeds the Yamuna, which rises in Uttarakhand.',
          'যমুনোত্ৰী হিমবাহে যমুনা নদীক পুষ্টি দিয়ে, যি উত্তৰাখণ্ডত উৎপত্তি হয়।')
H[338] = ('The Mandakini and the Alaknanda meet at Rudraprayag in Uttarakhand.',
          'মন্দাকিনী আৰু অলকানন্দা উত্তৰাখণ্ডৰ ৰুদ্ৰপ্ৰয়াগত মিলে।')
H[340] = ('The Dhauliganga and the Alaknanda meet at Vishnuprayag in Uttarakhand.',
          'ধৌলিগংগা আৰু অলকানন্দা উত্তৰাখণ্ডৰ বিষ্ণুপ্ৰয়াগত মিলে।')
H[377] = ('The National Water Policy of India was last revised in 2012.',
          'ভাৰতৰ ৰাষ্ট্ৰীয় জল নীতি শেষবাৰ ২০১২ চনত সংস্কাৰ কৰা হয়।')
H[378] = ('The Central Ground Water Board is headquartered at Faridabad in Haryana.',
          'কেন্দ্ৰীয় ভূগৰ্ভস্থ জল বৰ্ডৰ মুখ্য কাৰ্যালয় হাৰিয়ানাৰ ফৰিদাবাদত।')
H[379] = ('The National Institute of Hydrology is located at Roorkee in Uttarakhand.',
          'ৰাষ্ট্ৰীয় জলবিজ্ঞান প্ৰতিষ্ঠান উত্তৰাখণ্ডৰ ৰুৰ্কীত অৱস্থিত।')
H[381] = ('The Brahmaputra Board is headquartered at Guwahati in Assam.',
          'ব্ৰহ্মপুত্ৰ বৰ্ডৰ মুখ্য কাৰ্যালয় অসমৰ গুৱাহাটীত।')
H[382] = ('The Ganga Flood Control Commission is headquartered at Patna in Bihar.',
          'গংগা বানপানী নিয়ন্ত্ৰণ আয়োগৰ মুখ্য কাৰ্যালয় বিহাৰৰ পাটনাত।')
H[384] = ('The Teesta water sharing issue involves India and Bangladesh.',
          'তিস্তা জল ভাগ কৰাৰ বিষয়ত ভাৰত আৰু বাংলাদেশ জড়িত।')
H[385] = ('The Ganga water sharing treaty of 1996 was signed with Bangladesh.',
          '১৯৯৬ চনৰ গংগা জল ভাগ চুক্তি বাংলাদেশৰ সৈতে স্বাক্ষৰিত হয়।')

H[13] = ('Norman Borlaug is called the father of the Green Revolution for his dwarf wheat varieties.',
         'চাপৰ ঘেঁহুৰ জাতৰ বাবে নৰ্মান বাৰ্লাগক সেউজ বিপ্লৱৰ পিতৃ বোলা হয়।')
H[48] = ('India lies between 8 degrees 4 minutes north and 37 degrees 6 minutes north latitude.',
         'ভাৰত ৮ ডিগ্ৰী ৪ মিনিট উত্তৰৰপৰা ৩৭ ডিগ্ৰী ৬ মিনিট উত্তৰ অক্ষাংশৰ মাজত আছে।')
H[62] = ('After Bangladesh, the longest border of India is with China, about 3,488 km long.',
         'বাংলাদেশৰ পিছত ভাৰতৰ আটাইতকৈ দীঘল সীমা চীনৰ সৈতে, প্ৰায় ৩,৪৮৮ কিলোমিটাৰ।')
H[67] = ('The Himalayas are divided into three main parallel ranges, the Himadri, Himachal and Shiwalik.',
         'হিমালয় তিনিটা প্ৰধান সমান্তৰাল শ্ৰেণীত বিভক্ত, হিমাদ্ৰি, হিমাচল আৰু শিৱালিক।')
H[150] = ('India has 28 states and 8 union territories at present, after the changes of 2019 and 2020.',
          '২০১৯ আৰু ২০২০ৰ পৰিৱৰ্তনৰ পিছত ভাৰতত এতিয়া ২৮খন ৰাজ্য আৰু ৮খন কেন্দ্ৰীয় শাসিত অঞ্চল আছে।')
H[223] = ('The Deccan lava flows are of Cretaceous to early Eocene age, and they built the Deccan traps.',
          'ডেক্কানৰ লাভা প্ৰবাহ ক্ৰিটেচিয়াছৰপৰা আদি ইঅ’চিন যুগৰ, আৰু সেয়ে ডেক্কান ট্ৰেপ গঢ়িছিল।')
H[258] = ('The Lakshadweep islands are coral atolls built on submarine ridges in the Arabian Sea.',
          'লক্ষদ্বীপ দ্বীপবোৰ আৰৱ সাগৰৰ সাগৰীয় শৈলশ্ৰেণীৰ ওপৰত গঢ়া প্ৰবাল দ্বীপ।')
H[259] = ('The Andaman islands are the summits of a submerged mountain arc raised by tectonic uplift.',
          'আন্দামান দ্বীপবোৰ ভূগৰ্ভৰ গতিৰে উঠা ডুব যোৱা পৰ্বত শ্ৰেণীৰ শিখৰ।')
H[262] = ('The Indian coastline is divided between nine coastal states and four union territories.',
          'ভাৰতৰ উপকূল নখন উপকূলীয় ৰাজ্য আৰু চাৰিখন কেন্দ্ৰীয় শাসিত অঞ্চলৰ মাজত বিভক্ত।')
H[300] = ('A normal monsoon is rainfall between 96 and 104 per cent of the long period average.',
          'দীৰ্ঘকালীন গড়ৰ ৯৬ৰপৰা ১০৪ শতাংশ বৰ্ষুণক স্বাভাৱিক মৌচুমী বোলা হয়।')
