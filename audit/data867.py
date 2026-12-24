"""Batch 867: worked explanations for the geography bank (25 questions).

All 25 keys were right when checked against the standard facts, so the batch rewrites the explanations, which only
repeated the answer, and breaks a key position leak: every one of the 25 answers sat on option A.
"""

EXPL = [
    # 0 rice
    ("Rice needs a temperature above 25 degrees and more than 200 cm of rain, which is why it is grown in the "
     "monsoon belts of Assam, West Bengal and the coastal plains. Wheat, gram and mustard are rabi crops that need "
     "a cool growing season and far less water.",
     "ধানৰ বাবে 25 ডিগ্ৰীৰ ওপৰৰ উষ্ণতা আৰু 200 চেমিৰো অধিক বৰষুণ লাগে, সেয়ে অসম, পশ্চিমবংগ আৰু উপকূলীয় সমতলত "
     "ইয়াক বতৰা কৰা হয়। ঘেঁহু, মটৰ আৰু সৰিষা ৰবি শস্য, যিবোৰৰ বাবে শীতল ঋতু আৰু বহুত কম পানী লাগে।"),
    # 1 muga silk
    ("Muga silk is produced by the silkworm Antheraea assamensis, which feeds on the som and soalu plants of the "
     "Brahmaputra valley. Its natural golden colour is the reason for the GI tag given to Assam muga. Karnataka "
     "leads in mulberry silk, not in muga.",
     "মুগা পাট ব্ৰহ্মপুত্ৰ উপত্যকাৰ সম আৰু শোৱালু গছত পোহনীয়া পলুৱে উৎপন্ন কৰে। ইয়াৰ প্ৰাকৃতিক "
     "সোণালী ৰঙৰ বাবেই অসমৰ মুগাই জি.আই. মৰ্যাদা পাইছে। কৰ্ণাটক মুগাত নহয়, নুনী পাটত আগত।"),
    # 2 laterite soil
    ("Laterite soil forms where heavy rain washes the silica out of the rock and leaves iron and aluminium oxides "
     "behind, so it is red, acidic and poor in nitrogen. It covers the plateaus of Kerala, Karnataka and parts of "
     "the north-east, and is used for tea, cashew and rubber.",
     "অধিক বৰষুণে শিলৰ পৰা ছিলিকা ধুই নিয়াৰ ফলত লেটেৰাইট মাটি হয় আৰু লো-এলুমিনিয়াম অক্সাইড ৰৈ যায়, সেয়ে ই ৰঙা, "
     "অম্লীয় আৰু নাইট্ৰজেনত দুৰ্বল। কেৰালা, কৰ্ণাটক আৰু উত্তৰ-পূৰ্বাঞ্চলৰ মালভূমিত ই আছে; চাহ, কাজু আৰু ৰবৰৰ বাবে ব্যৱহাৰ হয়।"),
    # 3 coal reserves
    ("Jharkhand holds the largest coal reserves of India, in the Damodar valley fields of Jharia, Bokaro and "
     "Karanpura. Chhattisgarh and Odisha follow in reserves, though Chhattisgarh and Odisha often lead in yearly "
     "production, which is a different measure.",
     "ভাৰতৰ আটাইতকৈ বেছি কয়লা ভাণ্ডাৰ ঝাৰখণ্ডত, দামোদৰ উপত্যকাৰ ঝাৰিয়া, বোকাৰো আৰু কৰণপুৰা খনি অঞ্চলত। সংৰক্ষণত "
     "ছত্তীশগড় আৰু ওড়িশা পিছত, যদিও বছৰেকীয়া উৎপাদনত সেয়া প্ৰায়ে আগত থাকে, যি সুকীয়া জোখ।"),
    # 4 iron ore
    ("Odisha is the largest producer of iron ore in India, with the mines of Barbil, Joda and Keonjhar in the "
     "Bailadila belt. Chhattisgarh, Karnataka and Jharkhand also mine iron ore, but their output is smaller than "
     "Odisha's.",
     "ভাৰতত লো-আকৰি উৎপাদনত ওড়িশা আগত, বাইলাডিলা অঞ্চলৰ বাৰবিল, জোডা আৰু কেওনঝৰ খনিত। ছত্তীশগড়, কৰ্ণাটক আৰু "
     "ঝাৰখণ্ডেও লো-আকৰি তোলে, কিন্তু সিহঁতৰ উৎপাদন ওড়িশাতকৈ কম।"),
    # 5 bauxite
    ("Odisha produces the largest share of India's bauxite, from the Kalahandi and Koraput plateaus. Bauxite is the "
     "ore from which aluminium is made. Jharkhand, Gujarat and Maharashtra produce bauxite too, but in smaller "
     "quantities.",
     "ভাৰতৰ বক্সাইটৰ আটাইতকৈ বেছি অংশ ওড়িশাই উৎপাদন কৰে, কালাহাণ্ডি আৰু কৰাপুট মালভূমিৰ পৰা। বক্সাইটৰ পৰাই "
     "এলুমিনিয়াম পোৱা যায়। ঝাৰখণ্ড, গুজৰাট আৰু মহাৰাষ্ট্ৰইও বক্সাইট উৎপাদন কৰে, কিন্তু কম পৰিমাণত।"),
    # 6 manganese
    ("Madhya Pradesh is the leading producer of manganese ore, mainly from the Balaghat mines. Manganese is used to "
     "make steel tough. Maharashtra, Odisha and Karnataka also produce manganese, but the largest share comes from "
     "Madhya Pradesh.",
     "মেংগানিজ আকৰিৰ আটাইতকৈ ডাঙৰ উৎপাদক মধ্যপ্ৰদেশ, মূলতঃ বালাঘাট খনিত। ইস্পাত কঠিন কৰিবলৈ মেংগানিজ ব্যৱহাৰ "
     "হয়। মহাৰাষ্ট্ৰ, ওড়িশা আৰু কৰ্ণাটকেও মেংগানিজ উৎপাদন কৰে, কিন্তু আটাইতকৈ বেছি অংশ মধ্যপ্ৰদেশৰ পৰা।"),
    # 7 Digboi
    ("Digboi in Tinsukia district of Assam is the oldest oil field of India; oil was struck there in 1889 and the "
     "refinery began in 1901. Gujarat, Maharashtra and Rajasthan have oil fields too, but none of them is the "
     "oldest.",
     "অসমৰ তিনিচুকীয়া জিলাৰ ডিগবৈ ভাৰতৰ আটাইতকৈ পুৰণি তেল ক্ষেত্ৰ; 1889 চনত তাত তেল পোৱা গৈছিল আৰু 1901 চনত "
     "শোধনাগাৰ আৰম্ভ হৈছিল। গুজৰাট, মহাৰাষ্ট্ৰ আৰু ৰাজস্থানতো তেল ক্ষেত্ৰ আছে, কিন্তু কোনোটোৱেই পুৰণি নহয়।"),
    # 8 Jamnagar
    ("The Jamnagar refinery of Reliance in Gujarat is the largest oil refining complex in the world, with a "
     "capacity of more than a million barrels a day at one site. Maharashtra, Assam and Tamil Nadu have refineries, "
     "but none of this size.",
     "গুজৰাটৰ জামনগৰত ৰিলায়েন্সৰ শোধনাগাৰ পৃথিৱীৰ আটাইতকৈ ডাঙৰ তেল শোধন কমপ্লেক্স, এঠাইত দিনে দহ লাখৰো অধিক বেৰেল "
     "ক্ষমতাৰ সৈতে। মহাৰাষ্ট্ৰ, অসম আৰু তামিলনাডুত শোধনাগাৰ আছে, কিন্তু এই আকাৰৰ নহয়।"),
    # 9 Bhakra Nangal
    ("Bhakra Nangal is built on the Sutlej, the eastern-most river of the Indus system, at the border of Punjab and "
     "Himachal Pradesh. Its reservoir is called Gobind Sagar. The Beas, Ravi and Chenab have other dams, such as "
     "Pong on the Beas.",
     "ভাখৰা নাঙ্গাল সিন্ধু ব্যৱস্থাৰ আটাইতকৈ পূবৰ নদী সতদ্ৰু নদীত, পঞ্জাব আৰু হিমাচল প্ৰদেশৰ সীমাত নিৰ্মিত। ইয়াৰ "
     "জলাশয়ৰ নাম গোবিন্দ সাগৰ। বিতস্তা, ৰাৱী আৰু চেনাবত আন বান্ধ আছে, যেনে বিতস্তাত পং।"),
    # 10 Hirakud
    ("Hirakud dam stands on the Mahanadi in Sambalpur district of Odisha and is one of the longest dams in the "
     "world. It controls the floods of the Mahanadi delta and feeds a long irrigation canal. The Godavari, Krishna "
     "and Narmada have their own dams.",
     "হিৰাকুড বান্ধ ওড়িশাৰ সম্ভলপুৰ জিলাত মহানদী নদীত আছে আৰু পৃথিৱীৰ আটাইতকৈ দীঘল বান্ধবোৰৰ এটা। ই মহানদী "
     "ডেল্টাৰ বান নিয়ন্ত্ৰণ কৰি দীঘল খালত পানী যোগায়। গোদাবৰী, কৃষ্ণা আৰু নৰ্মদাৰ নিজৰ বান্ধ আছে।"),
    # 11 Silicon Valley
    ("Bengaluru is called the Silicon Valley of India because of its concentration of software firms, start-ups "
     "and research centres such as ISRO and Infosys. Hyderabad is called Cyberabad for a similar reason, but the "
     "Silicon Valley name belongs to Bengaluru.",
     "বেংগালুৰুক ভাৰতৰ ছিলিকন ভেলী বোলা হয়, কাৰণ তাত ছফ্টৱেৰ কোম্পানী, ষ্টাৰ্ট-আপ আৰু ইছৰো, ইনফ’চিছৰ দৰে গৱেষণা "
     "কেন্দ্ৰ ঘন হৈ আছে। একেই কাৰণে হায়দৰাবাদক চাইবেৰাবাদ বোলে, কিন্তু ছিলিকন ভেলী নাম বেংগালুৰুৰ।"),
    # 12 NH 44
    ("NH 44 is the longest National Highway of India, running about 3,745 km from Srinagar to Kanyakumari through "
     "Delhi and Nagpur. It was formed by merging the old NH 1A, NH 1, NH 2, NH 3, NH 75 and NH 26 after the "
     "renumbering of 2010.",
     "NH 44 ভাৰতৰ আটাইতকৈ দীঘল ৰাষ্ট্ৰীয় ঘাইপথ, শ্ৰীনগৰৰ পৰা কন্যাকুমাৰীলৈ দিল্লী আৰু নাগপুৰ হৈ প্ৰায় 3,745 কিমি। "
     "2010 চনৰ পুনঃসংখ্যাকৰণৰ পিছত পুৰণি কেইখনমান ৰাষ্ট্ৰীয় ঘাইপথ যোগ কৰি ইয়াক গঠন কৰা হৈছিল।"),
    # 13 riverine port
    ("Kolkata port, with its Haldia dock, stands on the Hooghly river about 130 km from the sea, which makes it "
     "India's only major riverine port. Paradip, Visakhapatnam and Kandla are deep-water sea ports on the open "
     "coast.",
     "কলকাতা বন্দৰ, হালদিয়া ডকৰ সৈতে, সাগৰৰ পৰা প্ৰায় 130 কিমি ভিতৰত হুগলী নদীত আছে, সেয়ে ই ভাৰতৰ একমাত্ৰ প্ৰধান "
     "নদীগৰ্ভ বন্দৰ। পাৰাদ্বীপ, বিশাখাপট্টনম আৰু কাণ্ডলা মুকলি উপকূলৰ গভীৰ পানীৰ সাগৰীয় বন্দৰ।"),
    # 14 first train
    ("The first train in India ran on 16 April 1853 from Bori Bunder in Mumbai to Thane, covering about 34 km with "
     "three locomotives. The 1857 and 1861 dates belong to other events, and 1849 is before any Indian railway "
     "line opened.",
     "ভাৰতৰ প্ৰথম ৰে'ল 1853 চনৰ 16 এপ্ৰিলত মুম্বাইৰ বৰী বন্দৰৰ পৰা থানেলৈ চলিছিল, তিনি ইঞ্জিনেৰে প্ৰায় 34 কিমি। "
     "1857 আৰু 1861 চন আন ঘটনাৰ, আৰু 1849 চনত ভাৰতত কোনো ৰে'লপথ মুকলি হোৱা নাছিল।"),
    # 15 Assam resources
    ("Besides tea, Assam is known for crude oil and natural gas from Digboi, Naharkatiya and Moran, and for its four "
     "refineries at Digboi, Guwahati, Bongaigaon and Numaligarh. Gold, diamonds and copper are not associated with "
     "Assam in the same way.",
     "চাহৰ উপৰিও অসম ডিগবৈ, নাহৰকটীয়া আৰু মৰাণৰ পৰা পোৱা অশোধিত তেল আৰু প্ৰাকৃতিক গেছৰ বাবে জনাজাত, আৰু ডিগবৈ, "
     "গুৱাহাটী, বঙাইগাঁও আৰু নুমলীগড়ৰ চাৰিখন শোধনাগাৰৰ বাবে। সোণ, হীৰা বা তাম অসমৰ লগত এইদৰে জড়িত নহয়।"),
    # 16 Numaligarh
    ("The Numaligarh Refinery stands at Golaghat district in Assam and was commissioned in 1999, taking crude from "
     "the Assam fields through a pipeline. Bihar, West Bengal and Odisha have no refinery of this name.",
     "নুমলীগড় শোধনাগাৰ অসমৰ গোলাঘাট জিলাত আছে আৰু 1999 চনত আৰম্ভ হৈছিল, পাইপলাইনৰ জৰিয়তে অসমৰ ক্ষেত্ৰৰ পৰা অশোধিত "
     "তেল লৈ। বিহাৰ, পশ্চিমবংগ বা ওড়িশাত এই নামৰ শোধনাগাৰ নাই।"),
    # 17 TISCO
    ("TISCO at Jamshedpur was set up in 1907 by Jamsetji Tata, with the plant starting in 1912, and it was India's "
     "first steel plant. JRD Tata led the company later, and GD Birla and Walchand Hirachand founded other "
     "industrial houses.",
     "জামশেদপুৰৰ টিছকো 1907 চনত জামছেটজী টাটাই স্থাপন কৰিছিল, কাৰখানা 1912 চনত আৰম্ভ হৈছিল, আৰু ই ভাৰতৰ প্ৰথম "
     "ইস্পাত কাৰখানা। পিছত জে.আৰ.ডি. টাটাই কোম্পানী চলাইছিল, আৰু জি.ডি. বিৰলা তথা ৱালচান্দ হিৰাচান্দে আন উদ্যোগ গঢ়িছিল।"),
    # 18 coal power
    ("Coal-fired thermal plants supply the largest share of India's electricity, well over half of the total "
     "generation. Hydro, nuclear and solar together make a smaller share, although solar is the fastest growing "
     "source.",
     "কয়লা-চালিত তাপ বিদ্যুৎ কেন্দ্ৰই ভাৰতৰ আটাইতকৈ বেছি বিদ্যুৎ যোগায়, মুঠ উৎপাদনৰ আধাতকৈও অধিক। জল, পাৰমাণৱিক "
     "আৰু সৌৰ মিলি কম অংশ যোগায়, যদিও সৌৰেই আটাইতকৈ দ্ৰুত বাঢ়ি থকা উৎস।"),
    # 19 Koyna
    ("Koyna dam is in Satara district of Maharashtra on the Koyna river, a tributary of the Krishna, and it is a "
     "major hydro-electric project of the state. Gujarat, Karnataka and Madhya Pradesh have their own dams, but "
     "Koyna is in Maharashtra.",
     "কয়না বান্ধ মহাৰাষ্ট্ৰৰ সাতাৰা জিলাত কৃষ্ণা নদীৰ উপনদী কয়না নদীত, আৰু ই ৰাজ্যখনৰ এটা ডাঙৰ জল-বিদ্যুৎ প্ৰকল্প। "
     "গুজৰাট, কৰ্ণাটক আৰু মধ্যপ্ৰদেশৰ নিজৰ বান্ধ আছে, কিন্তু কয়না মহাৰাষ্ট্ৰত।"),
    # 20 black gold
    ("Petroleum is called black gold because it is dark, comes out of the ground, and drives transport, industry "
     "and trade, so its price moves whole economies. Coal is called black diamond, and iron ore and mica have no "
     "such name.",
     "পেট্ৰলিয়ামক ক'লা সোণ বোলা হয়, কাৰণ ই ক'লা, মাটিৰ পৰা ওলায়, আৰু পৰিবহণ, উদ্যোগ তথা বাণিজ্য চলায়, সেয়ে ইয়াৰ "
     "দামে গোটেই অৰ্থনীতি লৰায়। কয়লাক ক'লা হীৰা বোলে, লো-আকৰি বা অভ্ৰকৰ এনে নাম নাই।"),
    # 21 Coimbatore
    ("Coimbatore in Tamil Nadu is called the Manchester of South India for its cotton textile mills and "
     "engineering units. Tiruppur nearby is known for knitwear exports, Madurai for temples and Salem for steel, so "
     "the Manchester name stays with Coimbatore.",
     "তামিলনাডুৰ কোয়েম্বাটোৰক দক্ষিণ ভাৰতৰ মাঞ্চেষ্টাৰ বোলা হয়, কাৰণ তাত কপাহী বস্ত্ৰ কল আৰু অভিযান্ত্ৰিক উদ্যোগ "
     "আছে। ওচৰৰ তিৰুপ্পুৰ নিটৱেৰ ৰপ্তানি, মাদুৰাই মন্দিৰ আৰু চালেম ইস্পাতৰ বাবে জনাজাত, সেয়ে মাঞ্চেষ্টাৰ নাম কোয়েম্বাটোৰৰ।"),
    # 22 Neyveli
    ("Neyveli in Cuddalore district of Tamil Nadu holds large lignite deposits, and the Neyveli Lignite Corporation "
     "runs mines and thermal plants there. Karnataka, Gujarat and Rajasthan have lignite too, but the corporation "
     "is at Neyveli.",
     "তামিলনাডুৰ কুড্ডালোৰ জিলাৰ নেভেলিত বহুত লিগনাইট আছে, আৰু নেভেলি লিগনাইট নিগমে তাত খনি আৰু তাপ বিদ্যুৎ কেন্দ্ৰ "
     "চলায়। কৰ্ণাটক, গুজৰাট আৰু ৰাজস্থানো লিগনাইট আছে, কিন্তু নিগমটো নেভেলিত।"),
    # 23 Kandla
    ("Kandla, now called Deendayal Port, is a tidal port in the Gulf of Kutch in Gujarat and handles a large volume "
     "of petroleum and fertiliser cargo. Maharashtra, Karnataka and Kerala have other ports, such as Mumbai, "
     "New Mangalore and Kochi.",
     "কাণ্ডলা, এতিয়া দীনদয়াল বন্দৰ, গুজৰাটৰ কচ্ছ উপসাগৰত এটা জোৱাৰ-ভাটাৰ বন্দৰ, আৰু ই বহুত পেট্ৰলিয়াম তথা সাৰৰ "
     "মাল চলায়। মহাৰাষ্ট্ৰ, কৰ্ণাটক আৰু কেৰালাৰ আন বন্দৰ আছে, যেনে মুম্বাই, নতুন মাংগালুৰু আৰু কোচি।"),
    # 24 salt
    ("Gujarat produces the largest share of India's salt, from the salt pans of the Rann of Kutch and the Saurashtra "
     "coast, where strong sun and dry wind help evaporation. Tamil Nadu, Rajasthan and Andhra Pradesh produce salt "
     "too, but less.",
     "ভাৰতৰ আটাইতকৈ বেছি নিমখ গুজৰাটে উৎপাদন কৰে, কচ্ছৰ ৰণ আৰু সৌৰাষ্ট্ৰ উপকূলৰ নিমখৰ পথাৰত, য'ত তীব্ৰ ৰ'দ আৰু "
     "শুকান বতাহে বাষ্পীভৱনত সহায় কৰে। তামিলনাডু, ৰাজস্থান আৰু অন্ধ্ৰ প্ৰদেশেও নিমখ উৎপাদন কৰে, কিন্তু কম।"),
]
