"""Per-row explanations for the Assam economy file (batch 1401).

Each entry is (english, assamese): the deciding fact, why the other options fail,
and a Check line that restates the evidence.
"""
import json
import sys

E = {}

E[0] = (
 "The Assam Company planted the state's first commercial tea garden at Chabua in Upper Assam in 1837, "
 "twelve years after Robert Bruce reported the wild tea plant of the region. Jorhat later became the research "
 "centre and Dibrugarh the largest garden district, while Tezpur sits in the north-bank belt, but none of those "
 "three holds the first commercial planting. Check: Chabua, 1837, the Assam Company.",
 "আছাম কোম্পানীয়ে 1837 চনত উজনি অসমৰ চাবুৱাত ৰাজ্যখনৰ প্ৰথম বাণিজ্যিক চাহ বাগিচা পাতিছিল, ৰবাৰ্ট ব্ৰুছে "
 "অঞ্চলটোৰ বনৰীয়া চাহ গছৰ কথা জনোৱাৰ বাৰ বছৰৰ পিছত। যোৰহাট পিছত গৱেষণাৰ কেন্দ্ৰ হ'ল আৰু ডিব্ৰুগড় আটাইতকৈ "
 "ডাঙৰ বাগিচা জিলা, আনহাতে টেজপুৰ উত্তৰ পাৰৰ বাগিচা অঞ্চলত, কিন্তু এই তিনিওটাই প্ৰথম বাণিজ্যিক ৰোপণ নহয়। "
 "পৰীক্ষা: চাবুৱা, 1837, আছাম কোম্পানী।")

E[1] = (
 "The Tocklai Tea Research Institute stands at Tocklai near Jorhat, where the Tea Research Association has run "
 "the world's oldest and largest tea research station since 1911. Dibrugarh is a garden district rather than a "
 "research centre, Guwahati is the commercial capital, and Tezpur has no tea research station. "
 "Check: Tocklai, Jorhat district, the Tea Research Association.",
 "টক্লাই চাহ গৱেষণা প্ৰতিষ্ঠান যোৰহাটৰ ওচৰৰ টক্লাইত অৱস্থিত, য'ত 1911 চনৰ পৰা চাহ গৱেষণা সংস্থাই পৃথিৱীৰ "
 "আটাইতকৈ পুৰণি আৰু ডাঙৰ চাহ গৱেষণা কেন্দ্ৰ চলাই আহিছে। ডিব্ৰুগড় এখন বাগিচা জিলা, গৱেষণা কেন্দ্ৰ নহয়, "
 "গুৱাহাটী বাণিজ্যিক ৰাজধানী, আৰু টেজপুৰত চাহ গৱেষণা কেন্দ্ৰ নাই। পৰীক্ষা: টক্লাই, যোৰহাট জিলা, চাহ গৱেষণা সংস্থা।")

E[2] = (
 "Dibrugarh grows more tea than any other district of Assam, with the largest area under the crop in the "
 "Upper Assam belt. Jorhat and Sivasagar are large producers too but stand behind it, and Cachar in the Barak "
 "valley grows far less. Check: Dibrugarh, the district with the largest tea area and output in Assam.",
 "অসমৰ আন যিকোনো জিলাতকৈ ডিব্ৰুগড়ত বেছি চাহ হয়, উজনি অসমৰ বাগিচা অঞ্চলত আটাইতকৈ বেছি মাটি ইয়াৰ অধীনত। "
 "যোৰহাট আৰু শিৱসাগৰো ডাঙৰ উৎপাদক কিন্তু ডিব্ৰুগড়ৰ পিছত, আৰু বৰাক উপত্যকাৰ কাছাৰ বহু কম। "
 "পৰীক্ষা: ডিব্ৰুগড়, অসমত আটাইতকৈ বেছি চাহ মাটি আৰু উৎপাদনৰ জিলা।")

E[3] = (
 "Dibrugarh carries the title Tea City of India because the largest concentration of tea gardens and the "
 "Dibrugarh auction centre lie in and around it. Guwahati is the state's commercial capital, Silchar leads the "
 "Barak valley, and Tezpur is a smaller garden town. Check: Dibrugarh, the tea city of India.",
 "ডিব্ৰুগড়ে ভাৰতৰ চাহ নগৰী উপাধি পাইছে, কাৰণ আটাইতকৈ বেছি চাহ বাগিচা আৰু ডিব্ৰুগড় নিলাম কেন্দ্ৰ তাৰ ভিতৰত "
 "আৰু ওচৰে-পাঁজৰে আছে। গুৱাহাটী ৰাজ্যখনৰ বাণিজ্যিক ৰাজধানী, শিলচৰ বৰাক উপত্যকাৰ আগৰণুৱা, টেজপুৰ সৰু বাগিচা "
 "নগৰ। পৰীক্ষা: ডিব্ৰুগড়, ভাৰতৰ চাহ নগৰী।")

E[4] = (
 "The Tocklai Tea Research Institute at Jorhat is the apex body for tea research in Assam, and the Tea Research "
 "Association works under it for the whole industry. Assam Agricultural University does crop research in "
 "general but not tea in particular, NABARD is a refinancing bank, and the Tea Board regulates the industry "
 "rather than researching it. Check: Tocklai, the tea research institute at Jorhat.",
 "যোৰহাটৰ টক্লাই চাহ গৱেষণা প্ৰতিষ্ঠান অসমত চাহ গৱেষণাৰ শীৰ্ষ সংস্থা, আৰু চাহ গৱেষণা সংস্থাই ইয়াৰ অধীনত গোটেই "
 "উদ্যোগৰ বাবে কাম কৰে। অসম কৃষি বিশ্ববিদ্যালয়ে সাধাৰণ শস্য গৱেষণা কৰে, চাহ বিশেষভাৱে নহয়, নাবাৰ্ড এক "
 "পুনৰ্বিত্ত ব্যাংক, আৰু চাহ ব'ৰ্ডে উদ্যোগ নিয়ন্ত্ৰণ কৰে, গৱেষণা নকৰে। পৰীক্ষা: টক্লাই, যোৰহাটৰ চাহ গৱেষণা প্ৰতিষ্ঠান।")

E[5] = (
 "The Tea Board of India, the statutory body that licenses gardens, fixes quality norms and runs promotion, "
 "has its headquarters in Kolkata. Guwahati and Jorhat host auction centres and research stations, and "
 "Dibrugarh is a garden district, but the Board itself sits in Kolkata. Check: Tea Board of India, Kolkata.",
 "চাহ ব'ৰ্ড অফ ইণ্ডিয়া, যি বাগিচাক অনুজ্ঞাপত্ৰ দিয়ে, গুণগত মান নিৰ্ধাৰণ কৰে আৰু প্ৰচাৰ চলায়, তাৰ মুখ্য "
 "কাৰ্যালয় কলকাতাত। গুৱাহাটী আৰু যোৰহাটত নিলাম কেন্দ্ৰ আৰু গৱেষণা কেন্দ্ৰ আছে, ডিব্ৰুগড় বাগিচা জিলা, কিন্তু "
 "ব'ৰ্ড নিজেই কলকাতাত। পৰীক্ষা: চাহ ব'ৰ্ড অফ ইণ্ডিয়া, কলকাতা।")

E[6] = (
 "Among the four districts listed, Sivasagar has the largest tea area and output, being part of the Upper Assam "
 "garden belt that also holds Dibrugarh and Jorhat. Cachar is a much smaller producer in the Barak valley, "
 "Darrang has scattered gardens on the north bank, and Goalpara has little tea. "
 "Check: Sivasagar, the largest of the four listed tea districts.",
 "তালিকাত থকা চাৰিখনৰ ভিতৰত শিৱসাগৰত আটাইতকৈ বেছি চাহ মাটি আৰু উৎপাদন, কাৰণ ই উজনি অসমৰ বাগিচা অঞ্চলৰ অংশ, "
 "য'ত ডিব্ৰুগড় আৰু যোৰহাটো আছে। কাছাৰ বৰাক উপত্যকাৰ বহু সৰু উৎপাদক, দৰঙত উত্তৰ পাৰত সিঁচৰতি বাগিচা, আৰু "
 "গোৱালপাৰাত চাহ কম। পৰীক্ষা: শিৱসাগৰ, তালিকাৰ চাৰিখনৰ ভিতৰত আটাইতকৈ ডাঙৰ চাহ জিলা।")

E[7] = (
 "The Brahmaputra valley, the long trough from Sadiya to Dhubri, holds the great majority of Assam's tea "
 "gardens and is the main tea-growing region. The Barak valley grows tea too but on a much smaller scale, and "
 "the Dhansiri and Subansiri are tributary valleys inside the Brahmaputra basin rather than separate regions. "
 "Check: the Brahmaputra valley, the main tea region of Assam.",
 "ব্ৰহ্মপুত্ৰ উপত্যকা, চাদিয়াৰ পৰা ধুবুৰীলৈ দীঘল অঞ্চলটোত অসমৰ বেছিভাগ চাহ বাগিচা আছে আৰু ইয়ে মূল চাহ উৎপাদন "
 "অঞ্চল। বৰাক উপত্যকাতো চাহ হয় কিন্তু বহু কম, আৰু ধনশিৰি ও সোৱণশিৰি ব্ৰহ্মপুত্ৰ অৱবাহিকাৰ ভিতৰৰ উপনদী "
 "উপত্যকা, সুকীয়া অঞ্চল নহয়। পৰীক্ষা: ব্ৰহ্মপুত্ৰ উপত্যকা, অসমৰ মূল চাহ অঞ্চল।")

E[8] = (
 "The Barak valley in southern Assam, with Silchar at its centre, is the valley whose southern gardens are "
 "counted separately from the Brahmaputra belt. The Brahmaputra valley lies to the north, and the Dhansiri and "
 "Kopili are tributary valleys with few gardens of their own. Check: the Barak valley, southern Assam.",
 "দক্ষিণ অসমৰ বৰাক উপত্যকা, শিলচৰ কেন্দ্ৰ হিচাপে, সেই উপত্যকা যাৰ দক্ষিণৰ বাগিচা ব্ৰহ্মপুত্ৰ অঞ্চলৰ পৰা সুকীয়াকৈ "
 "গণা হয়। ব্ৰহ্মপুত্ৰ উপত্যকা উত্তৰে, আৰু ধনশিৰি ও কপিলী উপনদী উপত্যকা য'ত নিজাকৈ বাগিচা কম। "
 "পৰীক্ষা: বৰাক উপত্যকা, দক্ষিণ অসম।")

E[9] = (
 "Rice occupies more land than any other crop in Assam, grown in both the Brahmaputra and the Barak valleys as "
 "the staple food crop. Tea covers a large area but is a plantation crop, jute is limited to the Barak valley "
 "and parts of lower Assam, and sugarcane is a small crop. Check: rice, the largest crop by area in Assam.",
 "অসমত ধানেই আটাইতকৈ বেছি মাটিত হয়, ব্ৰহ্মপুত্ৰ আৰু বৰাক দুয়ো উপত্যকাত মূল খাদ্য শস্য হিচাপে। চাহে বহু মাটি "
 "আৱৰে কিন্তু ই বাগিচা শস্য, পাট বৰাক উপত্যকা আৰু নামনি অসমৰ কিছুমান অংশত সীমিত, আৰু কুঁহিয়াৰ সৰু শস্য। "
 "পৰীক্ষা: ধান, অসমত মাটিৰ হিচাপত আটাইতকৈ ডাঙৰ শস্য।")

E[10] = (
 "Joha rice is Assam's fragrant rice, a small-grained aromatic variety prized for its scent and now a geographical "
 "indication product. Basmati belongs to Punjab and Haryana, Ponni is a Tamil Nadu variety, and Sona Masuri is "
 "grown in Andhra Pradesh and Karnataka. Check: Joha, the aromatic rice of Assam.",
 "জহা অসমৰ সুগন্ধি ধান, সৰু দানাৰ সুবাসযুক্ত জাত যি নিজৰ গন্ধৰ বাবে মূল্যৱান আৰু এতিয়া ভৌগোলিক সংকেত "
 "সূচকৰ সামগ্ৰী। বাছমতী পঞ্জাব আৰু হাৰিয়ানাৰ, পন্নী তামিলনাডুৰ জাত, আৰু সোণা মাছুৰী অন্ধ্ৰপ্ৰদেশ ও "
 "কৰ্ণাটকত হয়। পৰীক্ষা: জহা, অসমৰ সুগন্ধি ধান।")

E[11] = (
 "Joha rice of Assam received a geographical indication tag in 2019 for its aroma and small grain. Bora and "
 "Chokuwa are real Assamese rice types but are glutinous varieties without a GI tag, and Aijung is a hill rice "
 "of the Karbi area that has no GI registration either. Check: Joha, the GI-tagged rice of Assam.",
 "অসমৰ জহা ধানে 2019 চনত নিজৰ সুবাস আৰু সৰু দানাৰ বাবে ভৌগোলিক সংকেত সূচক পাইছিল। বৰা আৰু চকুৱা অসমৰ "
 "প্ৰকৃত ধানৰ জাত কিন্তু আঠাযুক্ত, ভৌগোলিক সংকেত নাই, আৰু আইজুং কাৰ্বি অঞ্চলৰ পাহাৰীয়া ধান যাৰো পঞ্জীয়ন "
 "নাই। পৰীক্ষা: জহা, অসমৰ ভৌগোলিক সংকেত পোৱা ধান।")

E[12] = (
 "Jute is the main commercial crop of Assam besides tea, grown chiefly in the Barak valley and the lower "
 "Brahmaputra districts for fibre. Coffee is a plantation crop of the hills further south, rubber is grown on a "
 "small scale, and coconut is a garden crop rather than a field crop. Check: jute, the second commercial crop.",
 "চাহৰ বাদে অসমৰ মূল বাণিজ্যিক শস্য পাট, মুখ্যতঃ বৰাক উপত্যকা আৰু নামনি ব্ৰহ্মপুত্ৰৰ জিলাত আঁহৰ বাবে হয়। "
 "কফি দক্ষিণৰ পাহাৰৰ বাগিচা শস্য, ৰবৰ সৰু পৰিসৰত হয়, আৰু নাৰিকল বাৰীৰ শস্য, পথাৰৰ নহয়। "
 "পৰীক্ষা: পাট, দ্বিতীয় বাণিজ্যিক শস্য।")

E[13] = (
 "Assam's farming depends mainly on the monsoon rain, with small canals and lift irrigation schemes only as a "
 "supplement. The state has no large dam network, tube wells serve a small fraction of the area, and lakes are "
 "not an irrigation source. Check: rainfall, supplemented by small canals.",
 "অসমৰ খেতি মূলতঃ বৰ্ষাৰ বৰষুণৰ ওপৰত নিৰ্ভৰশীল, সৰু খাল আৰু লিফ্ট জলসিঞ্চন আঁচনি মাত্ৰ পূৰক হিচাপে। ৰাজ্যত "
 "ডাঙৰ বান্ধৰ জাল নাই, নলীকূপে মাটিৰ সৰু অংশহে সেৱা কৰে, আৰু হ্ৰদ জলসিঞ্চনৰ উৎস নহয়। "
 "পৰীক্ষা: বৰষুণ, সৰু খালেৰে পূৰক।")

E[14] = (
 "Floods in Assam come mainly from the Brahmaputra and its tributaries, which swell in the monsoon, breach "
 "embankments and spread over the valley floor. The state has no snowfall-fed flood source, no volcano, and "
 "earthquakes, while they worsen erosion, are not the annual cause of flooding. "
 "Check: the Brahmaputra and its tributaries in the monsoon.",
 "অসমত বান মূলতঃ ব্ৰহ্মপুত্ৰ আৰু তাৰ উপনদীৰ পৰা আহে, যি বৰ্ষাকালত ওফন্দি বান্ধ ভাঙি উপত্যকাৰ মাটিত "
 "বিয়পি পৰে। ৰাজ্যত বৰফ গলি অহা বানৰ উৎস নাই, আগ্নেয়গিৰি নাই, আৰু ভূমিকম্পই ক্ষয় বঢ়ায় যদিও বছৰেকীয়া "
 "বানৰ কাৰণ নহয়। পৰীক্ষা: বৰ্ষাকালত ব্ৰহ্মপুত্ৰ আৰু তাৰ উপনদী।")

E[15] = (
 "Petroleum and natural gas are Assam's most valuable mineral resources, the base of the Digboi, Naharkatiya, "
 "Rudrasagar and Lakwa fields and of four refineries. Iron ore is mined in other states, coal is important but "
 "second to oil in value, and bauxite is not a leading Assam mineral. "
 "Check: petroleum and natural gas, the state's leading minerals.",
 "পেট্ৰ'লিয়াম আৰু প্ৰাকৃতিক গেছ অসমৰ আটাইতকৈ মূল্যৱান খনিজ সম্পদ, ডিগবৈ, নাহৰকটীয়া, ৰুদ্ৰসাগৰ আৰু লাকোৱা "
 "ক্ষেত্ৰ তথা চাৰিখন শোধনাগাৰৰ ভিত্তি। লো-আকৰি আন ৰাজ্যত খনন হয়, কয়লা গুৰুত্বপূৰ্ণ কিন্তু মূল্যত তেলৰ পিছত, "
 "আৰু বক্সাইট অসমৰ আগশাৰীৰ খনিজ নহয়। পৰীক্ষা: পেট্ৰ'লিয়াম আৰু প্ৰাকৃতিক গেছ, ৰাজ্যখনৰ মুখ্য খনিজ।")

E[16] = (
 "Asia's first oil well was drilled at Digboi in Upper Assam in 1866, and the field has produced continuously "
 "since. Bombay High and Ankleshwar are Gujarat and offshore fields opened a century later, and Naharkatiya "
 "was drilled only in the 1950s. Check: Digboi, 1866, Asia's first oil well.",
 "এছিয়াৰ প্ৰথম তেলৰ কুঁৱা 1866 চনত উজনি অসমৰ ডিগবৈত খন্দা হৈছিল, আৰু ক্ষেত্ৰটো তেতিয়াৰ পৰা অবিৰতভাৱে "
 "উৎপাদন কৰি আছে। বম্বে হাই আৰু আংক্লেশ্বৰ গুজৰাট আৰু সাগৰীয় ক্ষেত্ৰ, এশ বছৰ পিছত আৰম্ভ হোৱা, আৰু "
 "নাহৰকটীয়া 1950ৰ দশকতহে খন্দা হৈছিল। পৰীক্ষা: ডিগবৈ, 1866, এছিয়াৰ প্ৰথম তেলৰ কুঁৱা।")

E[17] = (
 "The Digboi Refinery, commissioned in 1901 by the Assam Oil Company, stands at the Digboi oil field and is the "
 "oldest refinery in India still working. Numaligarh is in Golaghat district, Bongaigaon in the west, and the "
 "Guwahati Refinery was built in 1962. Check: Digboi Refinery, 1901, at the Digboi field.",
 "ডিগবৈ শোধনাগাৰ, 1901 চনত আছাম অইল কোম্পানীয়ে আৰম্ভ কৰা, ডিগবৈ তেল ক্ষেত্ৰত অৱস্থিত আৰু ভাৰতত এতিয়াও "
 "চলি থকা আটাইতকৈ পুৰণি শোধনাগাৰ। নুমলীগড় গোলাঘাট জিলাত, বঙাইগাঁও পশ্চিমে, আৰু গুৱাহাটী শোধনাগাৰ 1962 চনত "
 "বনোৱা হৈছিল। পৰীক্ষা: ডিগবৈ শোধনাগাৰ, 1901, ডিগবৈ ক্ষেত্ৰত।")

E[18] = (
 "The Numaligarh Refinery stands at Numaligarh in Golaghat district and was commissioned in 2000 to process "
 "Assam crude. Digboi is the oldest refinery, Guwahati the first public sector one, and Bongaigaon lies in "
 "western Assam with its own petrochemical units. "
 "Check: Numaligarh, Golaghat district, commissioned in 2000.",
 "নুমলীগড় শোধনাগাৰ গোলাঘাট জিলাৰ নুমলীগড়ত অৱস্থিত আৰু অসমৰ অশোধিত তেল শোধনৰ বাবে 2000 চনত আৰম্ভ কৰা হৈছিল। "
 "ডিগবৈ আটাইতকৈ পুৰণি শোধনাগাৰ, গুৱাহাটী প্ৰথম ৰাজহুৱা খণ্ডৰ, আৰু বঙাইগাঁও পশ্চিম অসমত নিজৰ পেট্ৰ'ৰসায়ন "
 "একক লৈ। পৰীক্ষা: নুমলীগড়, গোলাঘাট জিলা, 2000 চনত আৰম্ভ।")

E[19] = (
 "The Guwahati Refinery, commissioned in 1962 with Soviet help, was the first refinery built in the public "
 "sector in India. Digboi was built by a private company in 1901, Numaligarh came in 2000, and Bongaigaon in "
 "the 1970s. Check: Guwahati Refinery, 1962, India's first public sector refinery.",
 "গুৱাহাটী শোধনাগাৰ, 1962 চনত ছোভিয়েট সহায়ত আৰম্ভ কৰা, ভাৰতত ৰাজহুৱা খণ্ডত নিৰ্মিত প্ৰথম শোধনাগাৰ। ডিগবৈ "
 "1901 চনত ব্যক্তিগত কোম্পানীয়ে বনাইছিল, নুমলীগড় 2000 চনত, আৰু বঙাইগাঁও 1970ৰ দশকত। "
 "পৰীক্ষা: গুৱাহাটী শোধনাগাৰ, 1962, ভাৰতৰ প্ৰথম ৰাজহুৱা খণ্ডৰ শোধনাগাৰ।")

E[20] = (
 "Digboi is called the Oil Town of India because Asia's first oil well and India's oldest working refinery "
 "stand there. Duliajan is the headquarters of Oil India Limited, Naharkatiya is a large field, and Moran is a "
 "smaller field town, but the historic title belongs to Digboi. "
 "Check: Digboi, the first oil well and the oldest refinery.",
 "ডিগবৈক ভাৰতৰ তেল নগৰী কোৱা হয়, কাৰণ এছিয়াৰ প্ৰথম তেলৰ কুঁৱা আৰু ভাৰতৰ আটাইতকৈ পুৰণি চলি থকা শোধনাগাৰ "
 "তাতেই আছে। ডুলিয়াজান অইল ইণ্ডিয়া লিমিটেডৰ মুখ্য কাৰ্যালয়, নাহৰকটীয়া ডাঙৰ ক্ষেত্ৰ, মৰাণ সৰু ক্ষেত্ৰ "
 "নগৰ, কিন্তু ঐতিহাসিক উপাধি ডিগবৈৰ। পৰীক্ষা: ডিগবৈ, প্ৰথম তেলৰ কুঁৱা আৰু আটাইতকৈ পুৰণি শোধনাগাৰ।")

E[21] = (
 "The Naharkatiya and Moran fields of Upper Assam, discovered in the 1950s, are the largest oil fields of the "
 "state and feed the Duliajan installations. Digboi is historic but small and ageing, and the Rudrasagar and "
 "Lakwa fields are smaller structures worked by ONGC. "
 "Check: the Naharkatiya and Moran fields, Upper Assam.",
 "উজনি অসমৰ নাহৰকটীয়া আৰু মৰাণ ক্ষেত্ৰ, 1950ৰ দশকত আৱিষ্কৃত, ৰাজ্যখনৰ আটাইতকৈ ডাঙৰ তেল ক্ষেত্ৰ আৰু "
 "ডুলিয়াজানৰ স্থাপনাসমূহক যোগান ধৰে। ডিগবৈ ঐতিহাসিক কিন্তু সৰু আৰু জৰাজীৰ্ণ, আৰু ৰুদ্ৰসাগৰ ও লাকোৱা ক্ষেত্ৰ "
 "অনগ্চি-ই চলোৱা সৰু গঠন। পৰীক্ষা: নাহৰকটীয়া আৰু মৰাণ ক্ষেত্ৰ, উজনি অসম।")

E[22] = (
 "Oil India Limited has its headquarters at Duliajan in Dibrugarh district and has produced crude and gas in "
 "Upper Assam since 1959, when it took over the Assam Oil Company's fields. Indian Oil runs the refineries, "
 "GAIL transports gas, and ONGC works other fields, but the Duliajan company is OIL. "
 "Check: Oil India Limited, Duliajan, incorporated 1959.",
 "অইল ইণ্ডিয়া লিমিটেডৰ মুখ্য কাৰ্যালয় ডিব্ৰুগড় জিলাৰ ডুলিয়াজানত আৰু 1959 চনত আছাম অইল কোম্পানীৰ ক্ষেত্ৰ "
 "অধিগ্ৰহণ কৰি তেতিয়াৰ পৰা উজনি অসমত অশোধিত তেল আৰু গেছ উৎপাদন কৰি আছে। ইণ্ডিয়ান অইলে শোধনাগাৰ চলায়, "
 "গেইলে গেছ পৰিবহণ কৰে, অনগ্চি-ই আন ক্ষেত্ৰত কাম কৰে, কিন্তু ডুলিয়াজানৰ কোম্পানীটো অইল। "
 "পৰীক্ষা: অইল ইণ্ডিয়া লিমিটেড, ডুলিয়াজান, 1959 চনত নিগমিত।")

E[23] = (
 "Oil India Limited was incorporated on 18 February 1959, with the Government of India and Burmah Oil as "
 "shareholders, and set up its headquarters at Duliajan. India became independent in 1947 and the other dates "
 "belong to later refinery and corporation decisions, not to OIL's registration. "
 "Check: Oil India Limited, incorporated 1959, Duliajan.",
 "অইল ইণ্ডিয়া লিমিটেড 1959 চনৰ 18 ফেব্ৰুৱাৰীত নিগমিত হৈছিল, ভাৰত চৰকাৰ আৰু বাৰ্মা অইল অংশীদাৰ হিচাপে, আৰু "
 "মুখ্য কাৰ্যালয় ডুলিয়াজানত পাতিছিল। ভাৰত 1947 চনত স্বাধীন হৈছিল আৰু বাকী তাৰিখবোৰ পিছৰ শোধনাগাৰ আৰু "
 "নিগমৰ সিদ্ধান্তৰ, অইলৰ পঞ্জীয়নৰ নহয়। পৰীক্ষা: অইল ইণ্ডিয়া লিমিটেড, 1959 চনত নিগমিত, ডুলিয়াজান।")

E[24] = (
 "Coal is the mineral found in the largest quantity in Assam after petroleum, worked in the Makum, Ledo and "
 "Namdang fields of Tinsukia and the Karbi Anglong belt. Iron ore, manganese and copper are mined in other "
 "states and are not major Assam minerals. Check: coal, with limestone and gas, after petroleum.",
 "পেট্ৰ'লিয়ামৰ পিছত অসমত আটাইতকৈ বেছি পৰিমাণে পোৱা খনিজ কয়লা, টিনিচুকিয়াৰ মাকুম, লেডো আৰু নামডাং ক্ষেত্ৰ "
 "আৰু কাৰ্বি আংলং অঞ্চলত খনন হয়। লো-আকৰি, মেংগানিজ আৰু তাম আন ৰাজ্যত খনন হয়, অসমৰ মুখ্য খনিজ নহয়। "
 "পৰীক্ষা: কয়লা, চূণশিল আৰু গেছৰ সৈতে, পেট্ৰ'লিয়ামৰ পিছত।")

E[25] = (
 "The Makum coal field of Tinsukia district is the best known coal field of Assam and has been worked since the "
 "nineteenth century. Bokaro, Jharia and Raniganj are the great coal fields of Jharkhand and West Bengal, not "
 "of Assam. Check: the Makum field, Tinsukia district.",
 "টিনিচুকিয়া জিলাৰ মাকুম কয়লা ক্ষেত্ৰ অসমৰ আটাইতকৈ পৰিচিত কয়লা ক্ষেত্ৰ আৰু উনবিংশ শতিকাৰ পৰা খনন হৈ "
 "আহিছে। বোকাৰো, ঝাৰিয়া আৰু ৰাণীগঞ্জ ঝাৰখণ্ড আৰু পশ্চিমবঙ্গৰ ডাঙৰ কয়লা ক্ষেত্ৰ, অসমৰ নহয়। "
 "পৰীক্ষা: মাকুম ক্ষেত্ৰ, টিনিচুকিয়া জিলা।")

E[26] = (
 "Margherita in Tinsukia district grew up around the Makum coal mines and the nearby oil structures, and the "
 "town still carries both industries. Goalpara and Barpeta lie in lower Assam with no coal, and Nagaon has "
 "neither coal nor oil. Check: Margherita, Tinsukia district, coal and oil.",
 "টিনিচুকিয়া জিলাৰ মাৰ্ঘেৰিটা মাকুম কয়লা খনি আৰু ওচৰৰ তেল গঠনৰ চাৰিওফালে গঢ় লৈ উঠিছিল, আৰু নগৰখনে "
 "এতিয়াও দুয়ো উদ্যোগ বহন কৰে। গোৱালপাৰা আৰু বৰপেটা নামনি অসমত, কয়লা নাই, আৰু নগাঁৱত কয়লা বা তেল "
 "কোনোৱেই নাই। পৰীক্ষা: মাৰ্ঘেৰিটা, টিনিচুকিয়া জিলা, কয়লা আৰু তেল।")

E[27] = (
 "The tea industry ranks first in Assam by both employment and output, supporting more than eight hundred "
 "gardens and several lakh workers. Jute employs far fewer, cement is capital-intensive with a small workforce, "
 "and sugar is a minor industry. Check: tea, first by employment and output.",
 "নিয়োজন আৰু উৎপাদন দুয়োটাৰে হিচাপত অসমত চাহ উদ্যোগেই প্ৰথম, আঠশৰো অধিক বাগিচা আৰু কেইবা লাখ শ্ৰমিকৰ "
 "জীৱিকা। পাটে বহু কম লোক নিয়োগ কৰে, চিমেণ্ট মূলধন-নিবিড় আৰু শ্ৰমিক কম, আৰু চেনি নগণ্য উদ্যোগ। "
 "পৰীক্ষা: চাহ, নিয়োজন আৰু উৎপাদনত প্ৰথম।")

E[28] = (
 "Petroleum and natural gas form the second largest industry of Assam after tea, with four refineries, the "
 "Duliajan and Nazira installations and the Namrup gas plants. Jute is small, sugar is seasonal and limited, "
 "and cement is a single-plant industry. Check: petroleum and natural gas, second after tea.",
 "চাহৰ পিছত অসমৰ দ্বিতীয় আটাইতকৈ ডাঙৰ উদ্যোগ পেট্ৰ'লিয়াম আৰু প্ৰাকৃতিক গেছ, চাৰিখন শোধনাগাৰ, ডুলিয়াজান "
 "আৰু নাজিৰাৰ স্থাপনা আৰু নামৰূপৰ গেছ কাৰখানা লৈ। পাট সৰু, চেনি ঋতুভিত্তিক আৰু সীমিত, আৰু চিমেণ্ট এটা "
 "কাৰখানাৰ উদ্যোগ। পৰীক্ষা: পেট্ৰ'লিয়াম আৰু প্ৰাকৃতিক গেছ, চাহৰ পিছত দ্বিতীয়।")

E[29] = (
 "Muga silk is the silk of Assam, a golden-coloured fibre from the Antheraea assamensis moth that is reared only in "
 "the state and carries a geographical indication tag. Tussar is produced across several states, mulberry is "
 "the ordinary silk of the country, and eri is a separate Assam silk, not the famous one of this question. "
 "Check: Muga, the golden silk reared only in Assam.",
 "মুগা অসমৰ ৰেচম, এন্থেৰিয়া অসমেন্সিছ পোকৰ পৰা পোৱা সোণালী আঁহ যি কেৱল ৰাজ্যখনতেই পোহা হয় আৰু ভৌগোলিক "
 "সংকেত সূচক বহন কৰে। তছৰ কেইবাখনো ৰাজ্যত উৎপাদিত হয়, মালবেৰী দেশৰ সাধাৰণ ৰেচম, আৰু এৰী অসমৰ সুকীয়া "
 "ৰেচম, এই প্ৰশ্নৰ বিখ্যাত ৰেচম নহয়। পৰীক্ষা: মুগা, কেৱল অসমত পোহা সোণালী ৰেচম।")

E[30] = (
 "Sualkuchi, on the north bank of the Brahmaputra near Guwahati, is the weaving town where Muga and pat silk "
 "are produced on handlooms and is called the Manchester of Assam. Dibrugarh and Tezpur are tea towns, and "
 "Silchar is the Barak valley's commercial centre. "
 "Check: Sualkuchi, the Muga weaving town near Guwahati.",
 "গুৱাহাটীৰ ওচৰত ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰৰ শুৱালকুছি সেই বোৱা নগৰ য'ত হাতত বোৱা মুগা আৰু পাট ৰেচম উৎপাদন "
 "হয় আৰু ইয়াক অসমৰ মাঞ্চেষ্টাৰ কোৱা হয়। ডিব্ৰুগড় আৰু টেজপুৰ চাহ নগৰ, শিলচৰ বৰাক উপত্যকাৰ বাণিজ্যিক "
 "কেন্দ্ৰ। পৰীক্ষা: শুৱালকুছি, গুৱাহাটীৰ ওচৰৰ মুগা বোৱা নগৰ।")

E[31] = (
 "Muga silk is called the golden silk because its fibre has a natural golden sheen that does not fade, and it is "
 "reared only in Assam. Eri is the peace silk, tussar is a wild silk of central India, and mulberry silk is "
 "the ordinary white silk. Check: Muga, the natural golden silk of Assam.",
 "মুগাক সোণালী ৰেচম কোৱা হয়, কাৰণ তাৰ আঁহত প্ৰাকৃতিক সোণালী চিকমিক আছে যি নুমাই নাযায়, আৰু ই কেৱল "
 "অসমত পোহা হয়। এৰী শান্তিৰ ৰেচম, তছৰ মধ্য ভাৰতৰ বনৰীয়া ৰেচম, আৰু মালবেৰী ৰেচম সাধাৰণ বগা ৰেচম। "
 "পৰীক্ষা: মুগা, অসমৰ প্ৰাকৃতিক সোণালী ৰেচম।")

E[32] = (
 "Eri silk is called peace silk or ahimsa silk because the cocoon is spun after the moth has left it, so the "
 "insect is not killed. Muga and mulberry silk are reeled from cocoons with the pupa inside, and tussar is "
 "also harvested with the pupa. Check: eri silk, spun from emptied cocoons.",
 "এৰী ৰেচমক শান্তিৰ ৰেচম বা অহিংসা ৰেচম কোৱা হয়, কাৰণ পোকটো ওলাই যোৱাৰ পিছত গুটিটো কটা হয়, সেয়ে "
 "কীটটো মৰা নপৰে। মুগা আৰু মালবেৰী ৰেচম পিউপা ভিতৰত থকা অৱস্থাত গুটিটোৰ পৰা উলিয়াই লোৱা হয়, আৰু "
 "তছৰো পিউপাসহ চপোৱা হয়। পৰীক্ষা: এৰী ৰেচম, ৰিক্ত গুটিটোৰ পৰা কটা।")

E[33] = (
 "The name peace silk belongs to Eri silk alone, the Assam silk whose cocoon is spun after the moth emerges, so no "
 "pupa is killed. Muga, tussar and mulberry are all reeled from cocoons that still hold the living pupa. "
 "Check: eri, the only silk here spun without killing the moth.",
 "শান্তিৰ ৰেচম নাম কেৱল এৰীৰ, অসমৰ সেই ৰেচম যাৰ গুটিটো পোক ওলোৱাৰ পিছত কটা হয়, সেয়ে কোনো পিউপা মৰা "
 "নপৰে। মুগা, তছৰ আৰু মালবেৰী সবেই জীৱিত পিউপা থকা গুটিটোৰ পৰা উলিওৱা হয়। "
 "পৰীক্ষা: এৰী, ইয়াত একমাত্ৰ ৰেচম যি পোক নমৰাকৈ কটা হয়।")

E[34] = (
 "The Central Muga Eri Research and Training Institute at Lahdoigarh in Jorhat district is the national "
 "institute for the non-mulberry silks of the north-east. Tocklai works on tea, Assam Agricultural University "
 "on general crops, and NABARD is a development bank. "
 "Check: CMERI, Lahdoigarh, Jorhat, for Muga and Eri.",
 "যোৰহাট জিলাৰ লাহদৈগড়ত থকা কেন্দ্ৰীয় মুগা এৰী গৱেষণা আৰু প্ৰশিক্ষণ প্ৰতিষ্ঠান উত্তৰ-পূৰ্বাঞ্চলৰ "
 "অ-মালবেৰী ৰেচমৰ ৰাষ্ট্ৰীয় প্ৰতিষ্ঠান। টক্লাইয়ে চাহত কাম কৰে, অসম কৃষি বিশ্ববিদ্যালয়ে সাধাৰণ শস্যত, "
 "আৰু নাবাৰ্ড উন্নয়ন ব্যাংক। পৰীক্ষা: চি এম ই আৰ আই, লাহদৈগড়, যোৰহাট, মুগা আৰু এৰীৰ বাবে।")

E[35] = (
 "The Assam Agricultural University at Jorhat, established in 1969, is the state's main agricultural "
 "university and runs the research stations that support field crops. Gauhati, Dibrugarh and Tezpur "
 "universities are general universities without a farm mandate. "
 "Check: Assam Agricultural University, Jorhat, founded 1969.",
 "যোৰহাটত 1969 চনত স্থাপিত অসম কৃষি বিশ্ববিদ্যালয় ৰাজ্যখনৰ মূল কৃষি বিশ্ববিদ্যালয় আৰু পথাৰ শস্যক সহায় "
 "কৰা গৱেষণা কেন্দ্ৰসমূহ চলায়। গুৱাহাটী, ডিব্ৰুগড় আৰু টেজপুৰ বিশ্ববিদ্যালয় সাধাৰণ বিশ্ববিদ্যালয়, "
 "খেতিৰ দায়িত্ব নাই। পৰীক্ষা: অসম কৃষি বিশ্ববিদ্যালয়, যোৰহাট, 1969 চনত স্থাপিত।")

E[36] = (
 "Jute is the fibre crop of Assam used for ropes, mats, bags and gunny, grown in the Barak valley and the "
 "lower Brahmaputra districts. Cotton is a small crop, silk is an animal fibre from sericulture, and wool is "
 "not produced in Assam's climate. Check: jute, the rope and mat fibre of Assam.",
 "পাট অসমৰ আঁহ শস্য যি ৰছী, মেট, মোন আৰু বস্তাৰ বাবে ব্যৱহাৰ হয়, বৰাক উপত্যকা আৰু নামনি ব্ৰহ্মপুত্ৰৰ "
 "জিলাত হয়। কপাহ সৰু শস্য, ৰেচম ৰেচম-পালনৰ পৰা পোৱা জীৱজ আঁহ, আৰু ঊণ অসমৰ জলবায়ুত উৎপাদন নহয়। "
 "পৰীক্ষা: পাট, অসমৰ ৰছী আৰু মেটৰ আঁহ।")

E[37] = (
 "Kaji Nemu, the Assam lemon, received a geographical indication tag for its thin skin, high juice content and "
 "distinct aroma. Mango and banana are grown widely but without a state GI of their own, and papaya has no GI. "
 "Check: Kaji Nemu, the GI-tagged Assam lemon.",
 "কাজী নেমু, অসমৰ নেমুৱে, পাতল বাকলি, বেছি ৰস আৰু সুকীয়া সুবাসৰ বাবে ভৌগোলিক সংকেত সূচক পাইছিল। আম আৰু "
 "কল বহুলভাৱে হয় কিন্তু নিজা ৰাজ্যিক ভৌগোলিক সংকেত নাই, আৰু মধুৰিয়ামৰ কোনো নাই। "
 "পৰীক্ষা: কাজী নেমু, ভৌগোলিক সংকেত পোৱা অসমৰ নেমু।")

E[38] = (
 "Bhut Jolokia, the ghost chilli of Assam, holds a geographical indication tag and was once recorded as the "
 "hottest chilli in the world. Black pepper and cardamom belong to Kerala and the southern hills, and clove is "
 "an imported spice. Check: Bhut Jolokia, the GI-tagged chilli of Assam.",
 "ভূত জলকীয়া, অসমৰ ভূত-জলকীয়াই ভৌগোলিক সংকেত সূচক বহন কৰে আৰু এবাৰ পৃথিৱীৰ আটাইতকৈ জ্বলা জলকীয়া হিচাপে "
 "লিপিবদ্ধ হৈছিল। ক'লা জালুক আৰু ইলাচি কেৰালা আৰু দক্ষিণৰ পাহাৰৰ, আৰু লবংগ আমদানি কৰা মচলা। "
 "পৰীক্ষা: ভূত জলকীয়া, ভৌগোলিক সংকেত পোৱা অসমৰ জলকীয়া।")

E[39] = (
 "Assam tea is known for a strong, malty liquor and bright colour that come from the hot, humid valley and the "
 "Assamica variety of the plant. Darjeeling tea is light and floral, Nilgiri tea is milder, and Ceylon tea "
 "comes from Sri Lanka. Check: Assam tea, the malty tea of the Brahmaputra valley.",
 "অসমৰ চাহ তীব্ৰ, মল্টযুক্ত পানী আৰু উজ্জ্বল ৰঙৰ বাবে বিখ্যাত, যি গৰম আৰ্দ্ৰ উপত্যকা আৰু গছৰ অসমিকা জাতৰ "
 "পৰা আহে। দাৰ্জিলিং চাহ পাতল আৰু ফুলৰ দৰে, নীলগিৰি চাহ কম তীব্ৰ, আৰু চিলন চাহ শ্ৰীলংকাৰ। "
 "পৰীক্ষা: অসম চাহ, ব্ৰহ্মপুত্ৰ উপত্যকাৰ মল্টযুক্ত চাহ।")

E[40] = (
 "Rubber is the second plantation crop of Assam after tea, grown in the Barak valley and the foothill tracts "
 "of lower Assam. Coffee is grown only in small pockets, coconut is a homestead tree, and oil palm is being "
 "extended but is still smaller than rubber. "
 "Check: rubber, the second plantation crop after tea.",
 "চাহৰ পিছত অসমৰ দ্বিতীয় বাগিচা শস্য ৰবৰ, বৰাক উপত্যকা আৰু নামনি অসমৰ পাহাৰৰ পাদদেশত হয়। কফি কেৱল সৰু "
 "অঞ্চলত, নাৰিকল ঘৰুৱা গছ, আৰু তেল-তাল সম্প্ৰসাৰিত হৈছে কিন্তু এতিয়াও ৰবৰতকৈ সৰু। "
 "পৰীক্ষা: ৰবৰ, চাহৰ পিছত দ্বিতীয় বাগিচা শস্য।")

E[41] = (
 "Oil palm is cultivated in the Barak valley districts of Cachar and Karimganj, where the rainfall and "
 "temperature suit the crop, and in parts of lower Assam. Dibrugarh, Jorhat and Nagaon are tea and rice "
 "districts with no oil palm estates. Check: Cachar and Karimganj, the oil palm districts.",
 "তেল-তাল কাছাৰ আৰু কৰিমগঞ্জৰ বৰাক উপত্যকা জিলাত খেতি কৰা হয়, য'ত বৰষুণ আৰু উষ্ণতা শস্যৰ উপযোগী, আৰু "
 "নামনি অসমৰ কিছুমান অংশত। ডিব্ৰুগড়, যোৰহাট আৰু নগাঁও চাহ আৰু ধানৰ জিলা, তেল-তালৰ বাগিচা নাই। "
 "পৰীক্ষা: কাছাৰ আৰু কৰিমগঞ্জ, তেল-তালৰ জিলা।")

E[42] = (
 "Banana is the leading horticultural crop of Assam by area and production, grown in almost every district "
 "along with citrus and pineapple. Apple and grapes need a temperate climate the state does not have, and "
 "orange is grown but is not the main crop. Check: banana, the main horticultural crop.",
 "মাটি আৰু উৎপাদনৰ হিচাপত কল অসমৰ আগশাৰীৰ উদ্যান শস্য, প্ৰায় প্ৰতিখন জিলাত নেমু-জাতি আৰু আনাৰসৰ সৈতে "
 "হয়। আপেল আৰু আঙুৰৰ বাবে ৰাজ্যত নথকা শীতল জলবায়ু লাগে, আৰু কমলা হয় কিন্তু মূল শস্য নহয়। "
 "পৰীক্ষা: কল, মূল উদ্যান শস্য।")

E[43] = (
 "Agriculture and allied activities employ the largest share of Assam's workforce and remain the biggest "
 "source of livelihood, though tea employs many workers too. The oil industry is capital-intensive with few "
 "jobs, and tourism is growing but small. Check: agriculture, the largest livelihood in Assam.",
 "কৃষি আৰু সংশ্লিষ্ট কামে অসমৰ শ্ৰমশক্তিৰ আটাইতকৈ ডাঙৰ অংশ নিয়োগ কৰে আৰু জীৱিকাৰ আটাইতকৈ ডাঙৰ উৎস হৈ "
 "আছে, যদিও চাহেও বহু শ্ৰমিক নিয়োগ কৰে। তেল উদ্যোগ মূলধন-নিবিড়, কম চাকৰি, আৰু পৰ্যটন বাঢ়িছে কিন্তু সৰু। "
 "পৰীক্ষা: কৃষি, অসমৰ আটাইতকৈ ডাঙৰ জীৱিকা।")

E[44] = (
 "Alluvial soil laid down by the Brahmaputra and its tributaries covers most of the valley and is its most "
 "fertile soil. Black soil belongs to the Deccan, laterite is found on the hills and high grounds, and desert "
 "soil does not occur in Assam at all. Check: alluvial soil, the soil of the Brahmaputra valley.",
 "ব্ৰহ্মপুত্ৰ আৰু তাৰ উপনদীয়ে জমা কৰা পলসুৱা মাটিয়ে উপত্যকাৰ বেছিভাগ ঢাকি আছে আৰু আটাইতকৈ উৰ্বৰ মাটি। "
 "কৃষ্ণ মাটি দাক্ষিণাত্যৰ, লেটেৰাইট পাহাৰ আৰু ওখ মাটিত, আৰু মৰুভূমিৰ মাটি অসমত একেবাৰে নাই। "
 "পৰীক্ষা: পলসুৱা মাটি, ব্ৰহ্মপুত্ৰ উপত্যকাৰ মাটি।")

E[45] = (
 "Magh Bihu, also called Bhogali Bihu, is the harvest festival celebrated in mid-January after the paddy is "
 "cut, with community feasts in temporary huts called mejis. Bohag and Rongali Bihu mark the new year in "
 "April, and Kati Bihu falls in October. Check: Magh Bihu, mid-January, the harvest festival.",
 "মাঘ বিহু, ভোগালী বিহুও কোৱা হয়, ধান কটাৰ পিছত জানুৱাৰী মাজত উদযাপিত শস্য চপোৱা উৎসৱ, মেজি নামৰ অস্থায়ী "
 "ঘৰত সমূহীয়া ভোজৰ সৈতে। ব'হাগ আৰু ৰঙালী বিহুৱে এপ্ৰিলত নতুন বছৰৰ আৰম্ভণি কৰে, আৰু কাতি বিহু অক্টোবৰত। "
 "পৰীক্ষা: মাঘ বিহু, জানুৱাৰী মাজ, শস্য চপোৱা উৎসৱ।")

E[46] = (
 "Recurrent floods and the riverbank erosion that follows them are the main problems of Assam's agriculture, "
 "washing away fields and changing the course of the Brahmaputra. The state has no drought of the Rajasthan "
 "kind, no volcano, and frost is unknown in the plains. "
 "Check: floods and erosion, the chief agricultural problem.",
 "বাৰে বছৰে হোৱা বান আৰু তাৰ পিছত হোৱা নদীৰ পাৰৰ ক্ষয় অসমৰ কৃষিৰ মূল সমস্যা, পথাৰ উটুৱাই নিয়ে আৰু "
 "ব্ৰহ্মপুত্ৰৰ গতিপথ সলনি কৰে। ৰাজ্যত ৰাজস্থানৰ দৰে খৰাঙ নাই, আগ্নেয়গিৰি নাই, আৰু সমতলত তুহিন "
 "অজ্ঞাত। পৰীক্ষা: বান আৰু ক্ষয়, মুখ্য কৃষি সমস্যা।")

E[47] = (
 "The Brahmaputra shifts its channel every year and erodes thousands of hectares of bank, submerging villages "
 "and displacing families. The Barak erodes in its own valley but on a smaller scale, and the Subansiri and "
 "Dhansiri are tributaries that cause local damage only. "
 "Check: the Brahmaputra, the river of severe bank erosion.",
 "ব্ৰহ্মপুত্ৰই প্ৰতি বছৰে নিজৰ গতিপথ সলনি কৰে আৰু হাজাৰ হেক্টৰ পাৰ ক্ষয় কৰে, গাঁও বুৰাই পৰিয়াল উচ্ছেদ "
 "কৰে। বৰাকে নিজৰ উপত্যকাত ক্ষয় কৰে কিন্তু সৰু পৰিসৰত, আৰু সোৱণশিৰি ও ধনশিৰি উপনদীয়ে কেৱল স্থানীয় "
 "ক্ষতি কৰে। পৰীক্ষা: ব্ৰহ্মপুত্ৰ, তীব্ৰ পাৰ ক্ষয়ৰ নদী।")

E[48] = (
 "Majuli, in the Brahmaputra off Jorhat, is described as the world's largest river island and is the seat of "
 "the Sattra monasteries. Umananda is a small island temple rock, Peacock Island is the same rock, and Dibru "
 "Saikhowa is a national park on a floodplain, not a river island. "
 "Check: Majuli, the world's largest river island.",
 "যোৰহাটৰ সন্মুখত ব্ৰহ্মপুত্ৰৰ মাজত মাজুলীক পৃথিৱীৰ আটাইতকৈ ডাঙৰ নদী-দ্বীপ বুলি কোৱা হয় আৰু ই সত্ৰ "
 "মঠসমূহৰ আসন। উমানন্দ সৰু দ্বীপ-শিলৰ মন্দিৰ, ময়ূৰ দ্বীপ সেই একেই শিল, আৰু ডিব্ৰু-শৈখোৱা বানপানীৰ "
 "সমতলত ৰাষ্ট্ৰীয় উদ্যান, নদী-দ্বীপ নহয়। পৰীক্ষা: মাজুলী, পৃথিৱীৰ আটাইতকৈ ডাঙৰ নদী-দ্বীপ।")

E[49] = (
 "Majuli was carved out of Jorhat district in 2016 and became India's first island district, with its "
 "headquarters at Garamur. Dhemaji and Lakhimpur are older districts on the north bank, and Sivasagar is an "
 "Upper Assam district with no island territory. "
 "Check: Majuli, separated from Jorhat in 2016, headquarters Garamur.",
 "মাজুলী 2016 চনত যোৰহাট জিলাৰ পৰা পৃথক হৈ ভাৰতৰ প্ৰথম দ্বীপ জিলা হ'ল, যাৰ সদৰ গড়মূৰত। ধেমাজি আৰু "
 "লখিমপুৰ উত্তৰ পাৰৰ পুৰণি জিলা, আৰু শিৱসাগৰ উজনি অসমৰ জিলা যাৰ দ্বীপ অঞ্চল নাই। "
 "পৰীক্ষা: মাজুলী, 2016 চনত যোৰহাটৰ পৰা পৃথক, সদৰ গড়মূৰ।")

E[50] = (
 "The char areas, the sandbars and shifting islands inside the Brahmaputra, grow jute and rice in the silt "
 "that the river leaves each year. Tea needs stable garden land, coffee needs hill shade, and rubber needs "
 "well-drained slopes, none of which a shifting sandbar offers. "
 "Check: jute and rice on the chars of the Brahmaputra.",
 "চৰ অঞ্চল, ব্ৰহ্মপুত্ৰৰ ভিতৰৰ বালিৰ চাপৰি আৰু গতিশীল দ্বীপবোৰত বছৰি নদীয়ে এৰি যোৱা পলসত পাট আৰু ধান "
 "হয়। চাহৰ বাবে স্থিৰ বাগিচা মাটি লাগে, কফিৰ বাবে পাহাৰৰ ছাঁ, ৰবৰৰ বাবে পানী নমা ঢাল, যি গতিশীল "
 "বালিচাপৰিত নাই। পৰীক্ষা: ব্ৰহ্মপুত্ৰৰ চৰত পাট আৰু ধান।")

E[51] = (
 "Dispur, the hill suburb inside greater Guwahati, holds the State Secretariat, the Legislative Assembly and "
 "the Raj Bhavan, so it is the administrative and legislative capital. Dibrugarh, Silchar and Jorhat are "
 "district towns of trade and industry without the state's offices. "
 "Check: Dispur, inside Guwahati, the seat of the Assembly and Secretariat.",
 "গুৱাহাটী মহানগৰৰ ভিতৰত পাহাৰীয়া উপনগৰ দিসপুৰত ৰাজ্যিক সচিবালয়, বিধানসভা আৰু ৰাজভৱন আছে, সেয়ে ই "
 "প্ৰশাসনিক আৰু বিধানিক ৰাজধানী। ডিব্ৰুগড়, শিলচৰ আৰু যোৰহাট বাণিজ্য আৰু উদ্যোগৰ জিলা নগৰ, ৰাজ্যৰ "
 "কাৰ্যালয় নাই। পৰীক্ষা: দিসপুৰ, গুৱাহাটীৰ ভিতৰত, বিধানসভা আৰু সচিবালয়ৰ আসন।")

E[52] = (
 "The Assam Legislative Assembly and the Civil Secretariat both stand at Dispur, the capital complex inside "
 "Guwahati. Guwahati itself is the commercial and educational hub, Dibrugarh a tea town and Silchar the Barak "
 "valley's centre, but the state's offices are in Dispur. "
 "Check: Dispur, where the Assembly and Secretariat sit.",
 "অসম বিধানসভা আৰু অসামৰিক সচিবালয় দুয়োটা দিসপুৰত, গুৱাহাটীৰ ভিতৰৰ ৰাজধানী চৌহদত। গুৱাহাটী নিজেই "
 "বাণিজ্যিক আৰু শৈক্ষিক কেন্দ্ৰ, ডিব্ৰুগড় চাহ নগৰ আৰু শিলচৰ বৰাক উপত্যকাৰ কেন্দ্ৰ, কিন্তু ৰাজ্যৰ "
 "কাৰ্যালয় দিসপুৰত। পৰীক্ষা: দিসপুৰ, য'ত বিধানসভা আৰু সচিবালয় আছে।")

E[53] = (
 "Pandu Port on the south bank at Guwahati is the state's chief river port on the Brahmaputra, handling "
 "fertiliser, coal and foodgrain moved by barge. Dibrugarh and Tezpur have ghats but no port of this size, and "
 "Silchar lies on the Barak, not the Brahmaputra. "
 "Check: Pandu Port, Guwahati, on the Brahmaputra.",
 "গুৱাহাটীৰ দক্ষিণ পাৰৰ পাণ্ডু বন্দৰ ব্ৰহ্মপুত্ৰত ৰাজ্যখনৰ মুখ্য নদী বন্দৰ, বজৰাৰে অনা সাৰ, কয়লা আৰু "
 "খাদ্যশস্য চম্ভালে। ডিব্ৰুগড় আৰু টেজপুৰত ঘাট আছে কিন্তু ইমান ডাঙৰ বন্দৰ নাই, আৰু শিলচৰ বৰাকত, "
 "ব্ৰহ্মপুত্ৰত নহয়। পৰীক্ষা: পাণ্ডু বন্দৰ, গুৱাহাটী, ব্ৰহ্মপুত্ৰত।")

E[54] = (
 "National Waterway 2 runs along the Brahmaputra from Sadiya to Dhubri and is the waterway of Assam. Waterway "
 "1 is the Ganga between Haldia and Prayagraj, waterway 3 is the West Coast Canal in Kerala, and waterway 4 "
 "covers the Godavari and Krishna. Check: National Waterway 2, the Brahmaputra, Sadiya to Dhubri.",
 "ৰাষ্ট্ৰীয় জলপথ ২ ব্ৰহ্মপুত্ৰৰেদি চাদিয়াৰ পৰা ধুবুৰীলৈ যায় আৰু ই অসমৰ জলপথ। জলপথ ১ হালদিয়াৰ পৰা "
 "প্ৰয়াগৰাজলৈ গংগা, জলপথ ৩ কেৰালাৰ পশ্চিম উপকূল খাল, আৰু জলপথ ৪ গোদাবৰী আৰু কৃষ্ণা। "
 "পৰীক্ষা: ৰাষ্ট্ৰীয় জলপথ ২, ব্ৰহ্মপুত্ৰ, চাদিয়াৰ পৰা ধুবুৰী।")

E[55] = (
 "The Saraighat Bridge at Guwahati, opened in 1963, was the first road bridge across the Brahmaputra and "
 "carried the first rail link into the valley as well. Naranarayan Setu, Kolia Bhomora Setu and Bogibeel were "
 "all built decades later at other crossings. "
 "Check: Saraighat Bridge, Guwahati, the first road bridge over the Brahmaputra.",
 "গুৱাহাটীৰ শৰাইঘাট দলং, 1963 চনত মুকলি, ব্ৰহ্মপুত্ৰৰ ওপৰত প্ৰথম পথ দলং আছিল আৰু উপত্যকালৈ প্ৰথম ৰেল "
 "সংযোগো বহন কৰিছিল। নৰনাৰায়ণ সেতু, কলীয়াভোমোৰা সেতু আৰু বগীবিল সকলো দশকৰ পিছত আন ঠাইত "
 "বনোৱা হৈছিল। পৰীক্ষা: শৰাইঘাট দলং, গুৱাহাটী, ব্ৰহ্মপুত্ৰৰ প্ৰথম পথ দলং।")

E[56] = (
 "The Bogibeel Bridge between Dibrugarh and Dhemaji, opened in 2018, is India's longest rail-cum-road bridge "
 "and the longest over the Brahmaputra. Saraighat is a much older and shorter bridge, Naranarayan Setu is a "
 "road bridge at Jogighopa, and Kolia Bhomora is a road bridge at Tezpur. "
 "Check: Bogibeel, Dibrugarh to Dhemaji, the longest rail-cum-road bridge.",
 "ডিব্ৰুগড় আৰু ধেমাজিৰ মাজৰ বগীবিল দলং, 2018 চনত মুকলি, ভাৰতৰ আটাইতকৈ দীঘল ৰেল-আৰু-পথ দলং আৰু "
 "ব্ৰহ্মপুত্ৰৰ ওপৰত আটাইতকৈ দীঘল। শৰাইঘাট বহু পুৰণি আৰু চুটি, নৰনাৰায়ণ সেতু যোগীঘোপাৰ পথ দলং, আৰু "
 "কলীয়াভোমোৰা টেজপুৰৰ পথ দলং। পৰীক্ষা: বগীবিল, ডিব্ৰুগড়ৰ পৰা ধেমাজি, আটাইতকৈ দীঘল ৰেল-পথ দলং।")

E[57] = (
 "The Kolia Bhomora Setu, opened in 1987, links Tezpur in Sonitpur district with Kaliabor in Nagaon district "
 "across the Brahmaputra. Saraighat is at Guwahati, Bogibeel at Dibrugarh and Naranarayan Setu at Jogighopa, "
 "so none of them joins Tezpur with Nagaon. "
 "Check: Kolia Bhomora Setu, Tezpur to Kaliabor in Nagaon.",
 "কলীয়াভোমোৰা সেতু, 1987 চনত মুকলি, ব্ৰহ্মপুত্ৰৰ ওপৰেদি শোণিতপুৰ জিলাৰ টেজপুৰক নগাঁও জিলাৰ কলিয়াবৰৰ "
 "সৈতে সংযোগ কৰে। শৰাইঘাট গুৱাহাটীত, বগীবিল ডিব্ৰুগড়ত আৰু নৰনাৰায়ণ সেতু যোগীঘোপাত, গতিকে কোনোটোৱেই "
 "টেজপুৰক নগাঁৱৰ সৈতে নুজুৰায়। পৰীক্ষা: কলীয়াভোমোৰা সেতু, টেজপুৰৰ পৰা নগাঁৱৰ কলিয়াবৰ।")

E[58] = (
 "The Naranarayan Setu connects Jogighopa in Bongaigaon district with Pancharatna in Goalpara district and "
 "carries both road and rail. Saraighat is at Guwahati, Bogibeel at Dibrugarh and Kolia Bhomora at Tezpur, so "
 "the Jogighopa crossing belongs to Naranarayan Setu alone. "
 "Check: Naranarayan Setu, Jogighopa to Pancharatna.",
 "নৰনাৰায়ণ সেতুৱে বঙাইগাঁও জিলাৰ যোগীঘোপাক গোৱালপাৰা জিলাৰ পঞ্চৰত্নৰ সৈতে সংযোগ কৰে আৰু পথ আৰু ৰেল "
 "দুয়োটা বহন কৰে। শৰাইঘাট গুৱাহাটীত, বগীবিল ডিব্ৰুগড়ত আৰু কলীয়াভোমোৰা টেজপুৰত, গতিকে যোগীঘোপাৰ "
 "সংযোগ কেৱল নৰনাৰায়ণ সেতুৰ। পৰীক্ষা: নৰনাৰায়ণ সেতু, যোগীঘোপাৰ পৰা পঞ্চৰত্ন।")

E[59] = (
 "The Lokpriya Gopinath Bordoloi International Airport at Borjhar, Guwahati, is the largest and busiest airport "
 "of Assam and the gateway to the north-east. Dibrugarh, Silchar and Jorhat have smaller airports serving "
 "their own regions. Check: LGBI Airport, Borjhar, Guwahati.",
 "বৰঝাৰ, গুৱাহাটীত থকা লোকপ্ৰিয় গোপীনাথ বৰদলৈ আন্তঃৰাষ্ট্ৰীয় বিমানবন্দৰ অসমৰ আটাইতকৈ ডাঙৰ আৰু ব্যস্ত "
 "বিমানবন্দৰ আৰু উত্তৰ-পূৰ্বাঞ্চলৰ প্ৰৱেশদ্বাৰ। ডিব্ৰুগড়, শিলচৰ আৰু যোৰহাটত নিজৰ অঞ্চলৰ সৰু "
 "বিমানবন্দৰ আছে। পৰীক্ষা: এল জি বি আই বিমানবন্দৰ, বৰঝাৰ, গুৱাহাটী।")

E[60] = (
 "Guwahati is the main railway junction of Assam, where the lines from Lower Assam, the Barak valley and "
 "Upper Assam meet and connect to the rest of India through the Saraighat bridge. Dibrugarh, Silchar and "
 "Tinsukia are important stations but not the state's main junction. "
 "Check: Guwahati, the junction that joins every Assam line.",
 "গুৱাহাটী অসমৰ মূল ৰেল সংযোগস্থল, য'ত নামনি অসম, বৰাক উপত্যকা আৰু উজনি অসমৰ লাইন লগ হয় আৰু শৰাইঘাট "
 "দলঙৰেদি ভাৰতৰ বাকী অংশলৈ সংযুক্ত হয়। ডিব্ৰুগড়, শিলচৰ আৰু টিনিচুকিয়া গুৰুত্বপূৰ্ণ ষ্টেচন কিন্তু "
 "ৰাজ্যখনৰ মূল সংযোগস্থল নহয়। পৰীক্ষা: গুৱাহাটী, অসমৰ সকলো লাইন জোৰা সংযোগস্থল।")

E[61] = (
 "The Amingaon industrial area on the north bank at Guwahati is the largest industrial estate of Assam, with "
 "food processing, plastics and engineering units. Tinsukia, Silchar and Jorhat have industrial areas but of "
 "smaller size. Check: Amingaon, north bank of the Brahmaputra at Guwahati.",
 "গুৱাহাটীৰ উত্তৰ পাৰৰ আমিনগাঁও উদ্যোগ অঞ্চল অসমৰ আটাইতকৈ ডাঙৰ উদ্যোগ ক্ষেত্ৰ, খাদ্য প্ৰক্ৰিয়াকৰণ, "
 "প্লাষ্টিক আৰু অভিযান্ত্ৰিক এককৰ সৈতে। টিনিচুকিয়া, শিলচৰ আৰু যোৰহাটত উদ্যোগ অঞ্চল আছে কিন্তু "
 "সৰু। পৰীক্ষা: আমিনগাঁও, গুৱাহাটীত ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰ।")

E[62] = (
 "After agriculture, the tea industry is the largest employer in Assam, giving work to garden labour, factory "
 "staff and transport workers. Cement and steel are capital-intensive with few jobs, and sugar employs only "
 "seasonal labour. Check: tea, the largest employer after agriculture.",
 "কৃষিৰ পিছত অসমত আটাইতকৈ বেছি লোক নিয়োগ কৰা উদ্যোগ চাহ, বাগিচা শ্ৰমিক, কাৰখানা কৰ্মী আৰু পৰিবহণ "
 "শ্ৰমিকক কাম দিয়ে। চিমেণ্ট আৰু ইস্পাত মূলধন-নিবিড়, কম চাকৰি, আৰু চেনিয়ে কেৱল ঋতুভিত্তিক শ্ৰমিক "
 "নিয়োগ কৰে। পৰীক্ষা: চাহ, কৃষিৰ পিছত আটাইতকৈ ডাঙৰ নিয়োগকৰ্তা।")

E[63] = (
 "The cement plant at Bokajan in Karbi Anglong, run by the Cement Corporation of India, is the largest cement "
 "unit of Assam and uses limestone from the surrounding hills. Guwahati, Jorhat and Silchar have no cement "
 "plant of this size. Check: Bokajan, Karbi Anglong, the largest cement plant.",
 "কাৰ্বি আংলঙৰ বোকাজানত চিমেণ্ট কৰ্পোৰেশ্যন অফ ইণ্ডিয়াৰ চিমেণ্ট কাৰখানা অসমৰ আটাইতকৈ ডাঙৰ চিমেণ্ট একক "
 "আৰু ওচৰৰ পাহাৰৰ চূণশিল ব্যৱহাৰ কৰে। গুৱাহাটী, যোৰহাট আৰু শিলচৰত ইমান ডাঙৰ চিমেণ্ট কাৰখানা নাই। "
 "পৰীক্ষা: বোকাজান, কাৰ্বি আংলং, আটাইতকৈ ডাঙৰ চিমেণ্ট কাৰখানা।")

E[64] = (
 "The Cachar Paper Mill at Panchgram in Hailakandi district is a Hindustan Paper Corporation mill and one of "
 "the two large paper mills of Assam, the other being the Nagaon mill at Jagiroad. Titagarh, Ballarpur and "
 "West Coast mills are in West Bengal, Maharashtra and Karnataka. "
 "Check: Cachar Paper Mill, Panchgram, Hindustan Paper Corporation.",
 "হাইলাকান্দি জিলাৰ পাঞ্চগ্ৰামত থকা কাছাৰ পেপাৰ মিল হিন্দুস্তান পেপাৰ কৰ্পোৰেশ্যনৰ মিল আৰু অসমৰ দুখন "
 "ডাঙৰ কাগজ কাৰখানাৰ এখন, আনখন জাগীৰোডৰ নগাঁও মিল। টিটাগড়, বালাৰপুৰ আৰু ৱেষ্ট কোষ্ট মিল পশ্চিমবঙ্গ, "
 "মহাৰাষ্ট্ৰ আৰু কৰ্ণাটকত। পৰীক্ষা: কাছাৰ পেপাৰ মিল, পাঞ্চগ্ৰাম, হিন্দুস্তান পেপাৰ কৰ্পোৰেশ্যন।")

E[65] = (
 "The Bongaigaon Refinery in Chirang district, commissioned in 1972, is the refinery of western Assam and was "
 "built with a petrochemical unit beside it. Digboi is the oldest, Guwahati the first public sector one, and "
 "Numaligarh lies in Golaghat district. "
 "Check: Bongaigaon Refinery, western Assam, commissioned 1972.",
 "চিৰাং জিলাৰ বঙাইগাঁও শোধনাগাৰ, 1972 চনত আৰম্ভ, পশ্চিম অসমৰ শোধনাগাৰ আৰু ইয়াৰ কাষতে পেট্ৰ'ৰসায়ন একক "
 "বনোৱা হৈছিল। ডিগবৈ আটাইতকৈ পুৰণি, গুৱাহাটী প্ৰথম ৰাজহুৱা খণ্ডৰ, আৰু নুমলীগড় গোলাঘাট জিলাত। "
 "পৰীক্ষা: বঙাইগাঁও শোধনাগাৰ, পশ্চিম অসম, 1972 চনত আৰম্ভ।")

E[66] = (
 "The Brahmaputra Valley Fertilizer Corporation at Namrup in Dibrugarh district makes urea from natural gas "
 "piped from the Assam fields. Sindri, Nangal and Trombay plants are in Jharkhand, Punjab and Maharashtra and "
 "run on other feedstocks. Check: BVFCL, Namrup, gas-based urea.",
 "ডিব্ৰুগড় জিলাৰ নামৰূপত থকা ব্ৰহ্মপুত্ৰ ভেলী ফাৰ্টিলাইজাৰ কৰ্পোৰেশ্যনে অসমৰ ক্ষেত্ৰৰ পৰা পাইপেৰে অনা "
 "প্ৰাকৃতিক গেছৰ পৰা ইউৰিয়া বনায়। সিন্দ্ৰী, নাংগল আৰু ট্ৰম্বে কাৰখানা ঝাৰখণ্ড, পঞ্জাব আৰু মহাৰাষ্ট্ৰত "
 "আৰু আন কেঁচামালত চলে। পৰীক্ষা: বি ভি এফ চি এল, নামৰূপ, গেছ-ভিত্তিক ইউৰিয়া।")

E[67] = (
 "Namrup in Dibrugarh district is the fertiliser town of Assam, with the BVFCL urea plants and the Namrup "
 "thermal power station beside them. Digboi is an oil town, Sualkuchi a weaving town, and Majuli an island of "
 "Sattras. Check: Namrup, Dibrugarh district, fertiliser and power.",
 "ডিব্ৰুগড় জিলাৰ নামৰূপ অসমৰ সাৰ নগৰ, তাৰ লগতে বি ভি এফ চি এলৰ ইউৰিয়া কাৰখানা আৰু নামৰূপ তাপ বিদ্যুৎ "
 "কেন্দ্ৰ আছে। ডিগবৈ তেল নগৰ, শুৱালকুছি বোৱা নগৰ, আৰু মাজুলী সত্ৰৰ দ্বীপ। "
 "পৰীক্ষা: নামৰূপ, ডিব্ৰুগড় জিলা, সাৰ আৰু বিদ্যুৎ।")

E[68] = (
 "Guwahati has the chief tea auction centre of the north-east, where gardens from Assam and neighbouring "
 "states sell their lots. Dibrugarh, Jorhat and Silchar are garden and trading towns, but the large auction "
 "house is in Guwahati. Check: Guwahati, the tea auction centre of the north-east.",
 "উত্তৰ-পূৰ্বাঞ্চলৰ মুখ্য চাহ নিলাম কেন্দ্ৰ গুৱাহাটীত, য'ত অসম আৰু ওচৰৰ ৰাজ্যৰ বাগিচাই নিজৰ লট বিক্ৰী "
 "কৰে। ডিব্ৰুগড়, যোৰহাট আৰু শিলচৰ বাগিচা আৰু বাণিজ্য নগৰ, কিন্তু ডাঙৰ নিলাম ঘৰ গুৱাহাটীত। "
 "পৰীক্ষা: গুৱাহাটী, উত্তৰ-পূৰ্বাঞ্চলৰ চাহ নিলাম কেন্দ্ৰ।")

E[69] = (
 "Tinsukia district holds the Makum and Ledo coal fields, the Margherita mines and the coal-based units that "
 "grew around them. Nagaon, Barpeta and Goalpara lie in the central and lower valley where no coal is mined. "
 "Check: Tinsukia, the district of the Makum coal fields.",
 "টিনিচুকিয়া জিলাত মাকুম আৰু লেডো কয়লা ক্ষেত্ৰ, মাৰ্ঘেৰিটা খনি আৰু তাৰ চাৰিওফালে গঢ় লোৱা কয়লা-ভিত্তিক "
 "একক আছে। নগাঁও, বৰপেটা আৰু গোৱালপাৰা মধ্য আৰু নামনি উপত্যকাত, য'ত কয়লা খনন নহয়। "
 "পৰীক্ষা: টিনিচুকিয়া, মাকুম কয়লা ক্ষেত্ৰৰ জিলা।")

E[70] = (
 "Tourism has grown quickly in Assam in recent years, drawing visitors to Kaziranga, Manas, Majuli and the "
 "temples of Guwahati, with hotels and river cruises following. Shipbuilding, aircraft and automobile "
 "manufacture are not established industries of the state. "
 "Check: tourism, the fast-growing service industry of Assam.",
 "শেহতীয়া বছৰবোৰত অসমত পৰ্যটন দ্ৰুত বাঢ়িছে, কাজিৰঙা, মানাহ, মাজুলী আৰু গুৱাহাটীৰ মন্দিৰলৈ দৰ্শনাৰ্থী "
 "আকৰ্ষণ কৰি, হোটেল আৰু নদী ভ্ৰমণৰ সৈতে। জাহাজ নিৰ্মাণ, বিমান আৰু মটৰ নিৰ্মাণ ৰাজ্যখনৰ প্ৰতিষ্ঠিত "
 "উদ্যোগ নহয়। পৰীক্ষা: পৰ্যটন, অসমৰ দ্ৰুত বাঢ়ি থকা সেৱা উদ্যোগ।")

E[71] = (
 "Kaziranga National Park on the south bank of the Brahmaputra holds the largest population of the Indian "
 "one-horned rhinoceros and is the state's best-known wildlife destination. Manas has rhinos too but fewer, "
 "and Nameri and Dibru Saikhowa have none. "
 "Check: Kaziranga, the rhino park of Assam.",
 "ব্ৰহ্মপুত্ৰৰ দক্ষিণ পাৰৰ কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যানত ভাৰতীয় এশিঙীয়া গঁড়ৰ আটাইতকৈ ডাঙৰ জনসংখ্যা আছে আৰু "
 "ই ৰাজ্যখনৰ আটাইতকৈ পৰিচিত বন্যপ্ৰাণী গন্তব্য। মানাহত গঁড় আছে কিন্তু কম, আৰু নামেৰী ও ডিব্ৰু-শৈখোৱাত "
 "নাই। পৰীক্ষা: কাজিৰঙা, অসমৰ গঁড়ৰ উদ্যান।")

E[72] = (
 "Kaziranga holds the largest population of the wild water buffalo in India, along with swamp deer and "
 "hog deer in its wet grasslands. Nameri and Dibru Saikhowa have small numbers, and Orang is known more for "
 "its rhinos and tigers than for buffalo. "
 "Check: Kaziranga, the stronghold of the wild water buffalo.",
 "কাজিৰঙাত ভাৰতৰ বনৰীয়া ম'হৰ আটাইতকৈ ডাঙৰ জনসংখ্যা আছে, তাৰ তিতা-হৰিণা আৰু খটীয়া হৰিণাৰ সৈতে "
 "জলাকুল পামনি। নামেৰী আৰু ডিব্ৰু-শৈখোৱাত কম, আৰু ওৰাং গঁড় আৰু বাঘৰ বাবে বেছি পৰিচিত, ম'হৰ বাবে "
 "নহয়। পৰীক্ষা: কাজিৰঙা, বনৰীয়া ম'হৰ মুখ্য আশ্ৰয়।")

E[73] = (
 "Both Kaziranga and Manas are UNESCO World Heritage Sites, Kaziranga for its grasslands and rhinos and Manas "
 "for its tiger reserve and biosphere. Nameri, Orang and Dibru Saikhowa are important parks but none of them "
 "carries the World Heritage tag. "
 "Check: Kaziranga and Manas, the two World Heritage Sites of Assam.",
 "কাজিৰঙা আৰু মানাহ দুয়োটা ইউনেস্কো বিশ্ব ঐতিহ্য স্থান, কাজিৰঙা তাৰ পামনি আৰু গঁড়ৰ বাবে আৰু মানাহ "
 "বাঘ সংৰক্ষিত বনাঞ্চল আৰু জীৱমণ্ডলৰ বাবে। নামেৰী, ওৰাং আৰু ডিব্ৰু-শৈখোৱা গুৰুত্বপূৰ্ণ উদ্যান কিন্তু "
 "কোনোটোৱেই বিশ্ব ঐতিহ্য মৰ্যাদা নাই। পৰীক্ষা: কাজিৰঙা আৰু মানাহ, অসমৰ দুখন বিশ্ব ঐতিহ্য স্থান।")

E[74] = (
 "Manas National Park, on the Bhutan border in the Bodoland area, is a biosphere reserve as well as a tiger "
 "reserve and a World Heritage Site. Orang, Nameri and Dibru Saikhowa are national parks without biosphere "
 "status. Check: Manas, the biosphere reserve of Assam.",
 "ভুটান সীমান্তত বড়োলেণ্ড অঞ্চলত থকা মানাহ ৰাষ্ট্ৰীয় উদ্যান জীৱমণ্ডল সংৰক্ষিত অঞ্চল, লগতে বাঘ সংৰক্ষিত "
 "বনাঞ্চল আৰু বিশ্ব ঐতিহ্য স্থান। ওৰাং, নামেৰী আৰু ডিব্ৰু-শৈখোৱা ৰাষ্ট্ৰীয় উদ্যান কিন্তু জীৱমণ্ডল "
 "মৰ্যাদা নাই। পৰীক্ষা: মানাহ, অসমৰ জীৱমণ্ডল সংৰক্ষিত অঞ্চল।")

E[75] = (
 "Dibru Saikhowa National Park near Tinsukia is the park known for a herd of feral horses left behind by "
 "people who moved out of the area, along with its riverine grassland birds. Kaziranga is the rhino park, "
 "Manas the biosphere reserve, and Nameri an elephant and rafting park. "
 "Check: Dibru Saikhowa, the feral horse park of Assam.",
 "টিনিচুকিয়াৰ ওচৰৰ ডিব্ৰু-শৈখোৱা ৰাষ্ট্ৰীয় উদ্যান সেই উদ্যান যি অঞ্চলটো এৰি যোৱা লোকৰ পৰা বাকী ৰৈ যোৱা "
 "বনৰীয়া ঘোঁৰাৰ জাকৰ বাবে পৰিচিত, তাৰ নদী-পামনিৰ চৰাইৰ সৈতে। কাজিৰঙা গঁড়ৰ উদ্যান, মানাহ জীৱমণ্ডল "
 "সংৰক্ষিত অঞ্চল, আৰু নামেৰী হাতী আৰু নৌকা-ভ্ৰমণৰ উদ্যান। পৰীক্ষা: ডিব্ৰু-শৈখোৱা, অসমৰ বনৰীয়া ঘোঁৰাৰ উদ্যান।")

E[76] = (
 "Nameri National Park lies in Sonitpur district on the Arunachal border, on the Jia Bharali river, and is "
 "known for elephants, the white-winged wood duck and river rafting. Kaziranga spans Golaghat and Nagaon, "
 "Manas is in Bodoland, and Orang is in Darrang and Sonitpur but on the north bank further west. "
 "Check: Nameri, Sonitpur district, on the Jia Bharali.",
 "নামেৰী ৰাষ্ট্ৰীয় উদ্যান অৰুণাচল সীমান্তত শোণিতপুৰ জিলাত, জীয়াভৰলী নদীৰ পাৰত, আৰু হাতী, বগা-ডেউকা "
 "কাঠমাইনা আৰু নদী-ভ্ৰমণৰ বাবে পৰিচিত। কাজিৰঙা গোলাঘাট আৰু নগাঁৱত, মানাহ বড়োলেণ্ডত, আৰু ওৰাং দৰং আৰু "
 "শোণিতপুৰত কিন্তু পশ্চিমে উত্তৰ পাৰত। পৰীক্ষা: নামেৰী, শোণিতপুৰ জিলা, জীয়াভৰলীৰ পাৰত।")

E[77] = (
 "Karbi Anglong, the large hill district in the middle of the state, has the largest forest cover by area "
 "among Assam's districts and the highest share of its land under forest. Nagaon, Barpeta and Goalpara are "
 "plains districts that are mostly farmland. "
 "Check: Karbi Anglong, the hill district with the largest forest cover.",
 "ৰাজ্যৰ মাজত থকা ডাঙৰ পাহাৰীয়া জিলা কাৰ্বি আংলঙত অসমৰ জিলাসমূহৰ ভিতৰত মাটিৰ হিচাপত আটাইতকৈ বেছি "
 "বনাঞ্চল আছে আৰু তাৰ মাটিৰ সৰ্বাধিক অংশ বনৰ অধীনত। নগাঁও, বৰপেটা আৰু গোৱালপাৰা সমতলৰ জিলা, "
 "বেছিভাগ খেতিৰ মাটি। পৰীক্ষা: কাৰ্বি আংলং, আটাইতকৈ বেছি বনাঞ্চলৰ পাহাৰীয়া জিলা।")

E[78] = (
 "The Umananda Temple stands on Peacock Island in the middle of the Brahmaputra below Guwahati and is reached "
 "by boat. Kamakhya, Navagraha and Madan Kamdev are all on land near Guwahati, so the island shrine is "
 "Umananda alone. Check: Umananda, Peacock Island, Brahmaputra at Guwahati.",
 "উমানন্দ মন্দিৰ গুৱাহাটীৰ তলত ব্ৰহ্মপুত্ৰৰ মাজত ময়ূৰ দ্বীপত অৱস্থিত আৰু নাৱেৰে গৈ পোৱা যায়। কমাখ্যা, "
 "নৱগ্ৰহ আৰু মদন কমদেৱ সকলো গুৱাহাটীৰ ওচৰত স্থলত, গতিকে দ্বীপৰ মন্দিৰ কেৱল উমানন্দ। "
 "পৰীক্ষা: উমানন্দ, ময়ূৰ দ্বীপ, গুৱাহাটীত ব্ৰহ্মপুত্ৰ।")

E[79] = (
 "The Kamakhya Temple on Nilachal hill at Guwahati is the great Shakti shrine of Assam and one of the "
 "fifty-one Shakti Peethas, thronged during the Ambubachi fair. Umananda is a Shiva temple, Navagraha is "
 "dedicated to the nine planets, and Madan Kamdev is an archaeological site of stone images. "
 "Check: Kamakhya, Nilachal hill, the Shakti shrine of Assam.",
 "গুৱাহাটীৰ নীলাচল পাহাৰত কমাখ্যা মন্দিৰ অসমৰ মহান শক্তি মন্দিৰ আৰু একান্ন শক্তি পীঠৰ এটা, অম্বুবাচী "
 "মেলাত ভিৰ হয়। উমানন্দ শিৱ মন্দিৰ, নৱগ্ৰহ ন গ্ৰহৰ বাবে, আৰু মদন কমদেৱ শিলামূৰ্তিৰ পুৰাতাত্ত্বিক "
 "স্থান। পৰীক্ষা: কমাখ্যা, নীলাচল পাহাৰ, অসমৰ শক্তি মন্দিৰ।")

E[80] = (
 "Bihu is the biggest cultural festival of Assam, celebrated three times a year with the Rongali or Bohag "
 "Bihu in April as the largest. Durga Puja and Diwali are observed by parts of the population, and Holi is a "
 "north Indian spring festival, but Bihu is the state festival. "
 "Check: Bihu, the state festival, in its three seasonal forms.",
 "বিহু অসমৰ আটাইতকৈ ডাঙৰ সাংস্কৃতিক উৎসৱ, বছৰত তিনিবাৰ উদযাপিত, এপ্ৰিলৰ ৰঙালী বা ব'হাগ বিহু আটাইতকৈ "
 "ডাঙৰ। দুৰ্গা পূজা আৰু দীপাৱলী জনসংখ্যাৰ কিছুমান অংশে পালন কৰে, আৰু হোলী উত্তৰ ভাৰতৰ বসন্ত উৎসৱ, "
 "কিন্তু বিহু ৰাজ্যৰ উৎসৱ। পৰীক্ষা: বিহু, ৰাজ্যিক উৎসৱ, তাৰ তিনিটা ঋতুভিত্তিক ৰূপত।")

E[81] = (
 "Bihu is observed three times a year: Bohag or Rongali Bihu in mid-April, Kati or Kongali Bihu in October, "
 "and Magh or Bhogali Bihu in mid-January. Two or four would miss one of the three seasonal points, and once "
 "a year would ignore the Kati and Magh observances. "
 "Check: three Bihus, Bohag, Kati and Magh.",
 "বিহু বছৰত তিনিবাৰ পালন কৰা হয়: এপ্ৰিল মাজত ব'হাগ বা ৰঙালী বিহু, অক্টোবৰত কাতি বা কঙালী বিহু, আৰু "
 "জানুৱাৰী মাজত মাঘ বা ভোগালী বিহু। দুবাৰ বা চাৰিবাৰ হ'লে তিনিটা ঋতুভিত্তিক বিন্দুৰ এটা এৰি যাব, আৰু "
 "বছৰত এবাৰ হ'লে কাতি আৰু মাঘৰ পালনক অৱহেলা কৰিব। পৰীক্ষা: তিনি বিহু, ব'হাগ, কাতি আৰু মাঘ।")

E[82] = (
 "Bohag Bihu, also called Rongali Bihu, falls in mid-April at the Assamese new year and is the spring festival "
 "of song and dance. Kati Bihu in October is a quiet lamp festival, Magh Bihu in January is the harvest feast, "
 "and there is no fourth Bihu. Check: Bohag Bihu, mid-April, the Assamese new year.",
 "ব'হাগ বিহু, ৰঙালী বিহুও কোৱা হয়, এপ্ৰিল মাজত অসমীয়া নতুন বছৰত পৰে আৰু ই গান-নাচৰ বসন্ত উৎসৱ। "
 "অক্টোবৰত কাতি বিহু শান্ত চাকিৰ উৎসৱ, জানুৱাৰীত মাঘ বিহু শস্য চপোৱা ভোজ, আৰু চতুৰ্থ বিহু নাই। "
 "পৰীক্ষা: ব'হাগ বিহু, এপ্ৰিল মাজ, অসমীয়া নতুন বছৰ।")

E[83] = (
 "Kaziranga National Park spreads over Golaghat and Nagaon districts, with parts touching Sonitpur and Biswanath "
 "on the north bank. Manas lies in Bodoland, Nameri in Sonitpur and Orang in Darrang and Sonitpur, so the "
 "Golaghat-Nagaon pair points to Kaziranga. "
 "Check: Kaziranga, Golaghat and Nagaon districts.",
 "কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যান গোলাঘাট আৰু নগাঁও জিলাত বিয়পি আছে, কিছুমান অংশে উত্তৰ পাৰত শোণিতপুৰ আৰু "
 "বিশ্বনাথ স্পৰ্শ কৰে। মানাহ বড়োলেণ্ডত, নামেৰী শোণিতপুৰত আৰু ওৰাং দৰং ও শোণিতপুৰত, গতিকে গোলাঘাট-নগাঁও "
 "যোৰাই কাজিৰঙালৈ আঙুলিয়ায়। পৰীক্ষা: কাজিৰঙা, গোলাঘাট আৰু নগাঁও জিলা।")

E[84] = (
 "Kati Bihu, also called Kongali Bihu, is observed in October when the paddy is still growing, with lamps lit "
 "at the tulsi plant and in the fields to ask for a good crop. Bohag Bihu is the April new year, Magh Bihu the "
 "January harvest feast. Check: Kati Bihu, October, lamps in the fields.",
 "কাতি বিহু, কঙালী বিহুও কোৱা হয়, অক্টোবৰত পালন কৰা হয় যেতিয়া ধান এতিয়াও বাঢ়ি আছে, তুলসী গছত আৰু "
 "পথাৰত চাকি জ্বলাই ভাল শস্যৰ বাবে প্ৰাৰ্থনা কৰা হয়। ব'হাগ বিহু এপ্ৰিলৰ নতুন বছৰ, মাঘ বিহু জানুৱাৰীৰ "
 "শস্য চপোৱা ভোজ। পৰীক্ষা: কাতি বিহু, অক্টোবৰ, পথাৰত চাকি।")

E[85] = (
 "Sattriya dance, the dance of the Sattra monasteries created by Sankardeva, was recognised by UNESCO as an "
 "intangible cultural heritage and is counted among India's classical dances. Bihu dance is folk, Bhortal is "
 "a cymbal dance, and Bagurumba is the Bodo folk dance, none of them on the UNESCO list. "
 "Check: Sattriya, the UNESCO-listed classical dance of Assam.",
 "সত্ৰীয়া নাচ, শংকৰদেৱে সৃষ্টি কৰা সত্ৰ মঠসমূহৰ নাচ, ইউনেস্কোৱে অদৃশ্য সাংস্কৃতিক ঐতিহ্য হিচাপে "
 "স্বীকৃতি দিছে আৰু ভাৰতৰ শাস্ত্ৰীয় নাচৰ ভিতৰত গণা হয়। বিহু নাচ লোক-নাচ, ভৰতাল কৰতাল নাচ, আৰু বাগুৰুম্বা "
 "বড়ো লোক-নাচ, কোনোটোৱেই ইউনেস্কোৰ তালিকাত নাই। পৰীক্ষা: সত্ৰীয়া, ইউনেস্কো তালিকাৰ অসমৰ শাস্ত্ৰীয় নাচ।")

E[86] = (
 "Bwisagu, celebrated in mid-April, is the chief festival of the Bodo people of Assam, marking their new year "
 "with dance and worship of the cattle. Bihu is the Assamese festival, Ali Aye Ligang belongs to the Mising, "
 "and Wangala is a Garo festival of Meghalaya. "
 "Check: Bwisagu, the Bodo new year festival of Assam.",
 "এপ্ৰিল মাজত উদযাপিত বাইচাগু অসমৰ বড়ো লোকসকলৰ মুখ্য উৎসৱ, নাচ আৰু গৰু পূজাৰে নিজৰ নতুন বছৰ "
 "আৰম্ভ কৰে। বিহু অসমীয়াৰ উৎসৱ, আলি আই লিগাং মিচিংসকলৰ, আৰু ৱাংলা মেঘালয়ৰ গাৰো উৎসৱ। "
 "পৰীক্ষা: বাইচাগু, অসমৰ বড়ো নতুন বছৰৰ উৎসৱ।")

E[87] = (
 "Deepor Beel, the wetland on the south-western edge of Guwahati, is a Ramsar site and a bird sanctuary where "
 "migratory waterfowl winter. Majuli is a river island, Sualkuchi a weaving town and Sonbeel a lake in the "
 "Barak valley, none of them a Ramsar wetland. "
 "Check: Deepor Beel, the Ramsar wetland near Guwahati.",
 "গুৱাহাটীৰ দক্ষিণ-পশ্চিম সীমাৰ জলাশয় দীপৰ বিল ৰামছাৰ স্থান আৰু চৰাই অভয়াৰণ্য, য'ত পৰিভ্ৰমী জলচৰে "
 "শীতকাল কটায়। মাজুলী নদী-দ্বীপ, শুৱালকুছি বোৱা নগৰ আৰু শোণবিল বৰাক উপত্যকাৰ হ্ৰদ, কোনোটোৱেই ৰামছাৰ "
 "জলাশয় নহয়। পৰীক্ষা: দীপৰ বিল, গুৱাহাটীৰ ওচৰৰ ৰামছাৰ জলাশয়।")

E[88] = (
 "Majuli is famous for its Sattras, the Vaishnavite monasteries founded in Sankardeva's tradition, where "
 "monks keep manuscripts, masks and music alive. Sualkuchi is a weaving town, Tezpur a north-bank town of "
 "temples and parks, and Silchar the Barak valley's city. "
 "Check: Majuli, the island of Sattras.",
 "মাজুলী নিজৰ সত্ৰসমূহৰ বাবে বিখ্যাত, শংকৰদেৱৰ পৰম্পৰাত প্ৰতিষ্ঠিত বৈষ্ণৱ মঠ, য'ত ভকতসকলে পুথি, মুখা "
 "আৰু সংগীত জীয়াই ৰাখে। শুৱালকুছি বোৱা নগৰ, টেজপুৰ মন্দিৰ আৰু উদ্যানৰ উত্তৰ-পাৰৰ নগৰ, আৰু শিলচৰ "
 "বৰাক উপত্যকাৰ চহৰ। পৰীক্ষা: মাজুলী, সত্ৰৰ দ্বীপ।")

E[89] = (
 "Srimanta Sankardeva founded the Vaishnavite movement of Assam in the sixteenth century and set up the "
 "Sattra and Namghar institutions that still organise religious life. Madhavdeva was his chief disciple, "
 "Chaitanya worked in Bengal and Ramananda in north India. "
 "Check: Srimanta Sankardeva, the founder of Assam's Vaishnavism.",
 "ষোড়শ শতিকাত শ্ৰীমন্ত শংকৰদেৱে অসমৰ বৈষ্ণৱ আন্দোলন প্ৰতিষ্ঠা কৰিছিল আৰু সত্ৰ আৰু নামঘৰ প্ৰতিষ্ঠান "
 "পাতিছিল যি এতিয়াও ধৰ্মীয় জীৱন পৰিচালনা কৰে। মাধৱদেৱ তেওঁৰ মুখ্য শিষ্য, চৈতন্য বংগত আৰু ৰামানন্দ "
 "উত্তৰ ভাৰতত কাম কৰিছিল। পৰীক্ষা: শ্ৰীমন্ত শংকৰদেৱ, অসমৰ বৈষ্ণৱ ধৰ্মৰ প্ৰতিষ্ঠাপক।")

E[90] = (
 "Manasa Puja, the worship of the serpent goddess Manasa, is observed in parts of Assam with songs from the "
 "Manasa mangal tradition. Bihu is a seasonal and agricultural festival, Durga Puja honours the goddess "
 "Durga, and Diwali is the festival of lights. "
 "Check: Manasa Puja, the serpent goddess festival of Assam.",
 "সৰ্প দেৱী মনসাৰ পূজা মনসা পূজা অসমৰ কিছুমান অংশত মনসা মঙ্গল পৰম্পৰাৰ গীতৰ সৈতে পালন কৰা হয়। বিহু "
 "ঋতুভিত্তিক আৰু কৃষিভিত্তিক উৎসৱ, দুৰ্গা পূজা দেৱী দুৰ্গাৰ, আৰু দীপাৱলী চাকিৰ উৎসৱ। "
 "পৰীক্ষা: মনসা পূজা, অসমৰ সৰ্প দেৱীৰ উৎসৱ।")

E[91] = (
 "Silchar, the headquarters of Cachar district, is the largest city and commercial centre of the Barak valley "
 "and the second city of Assam by population. Karimganj and Hailakandi are smaller valley towns, and Guwahati "
 "lies outside the valley altogether. "
 "Check: Silchar, the largest city of the Barak valley.",
 "কাছাৰ জিলাৰ সদৰ শিলচৰ বৰাক উপত্যকাৰ আটাইতকৈ ডাঙৰ চহৰ আৰু বাণিজ্যিক কেন্দ্ৰ আৰু জনসংখ্যাৰ হিচাপত অসমৰ "
 "দ্বিতীয় চহৰ। কৰিমগঞ্জ আৰু হাইলাকান্দি সৰু উপত্যকা নগৰ, আৰু গুৱাহাটী উপত্যকাৰ বাহিৰত। "
 "পৰীক্ষা: শিলচৰ, বৰাক উপত্যকাৰ আটাইতকৈ ডাঙৰ চহৰ।")

E[92] = (
 "Silchar is the headquarters of Cachar district and the seat of the district courts, the civil surgeon and "
 "the deputy commissioner for the valley. Karimganj and Hailakandi are the other two Barak valley district "
 "headquarters, and Dibrugarh is an Upper Assam district town. "
 "Check: Silchar, the Cachar district headquarters.",
 "শিলচৰ কাছাৰ জিলাৰ সদৰ আৰু জিলা ন্যায়ালয়, অসামৰিক শল্য চিকিৎসক আৰু উপায়ুক্তৰ আসন। কৰিমগঞ্জ আৰু "
 "হাইলাকান্দি বৰাক উপত্যকাৰ আন দুখন জিলাৰ সদৰ, আৰু ডিব্ৰুগড় উজনি অসমৰ জিলা নগৰ। "
 "পৰীক্ষা: শিলচৰ, কাছাৰ জিলাৰ সদৰ।")

E[93] = (
 "Karimganj, on the Bangladesh border in the Barak valley, is the main land trade point of Assam with "
 "Bangladesh through the Sutarkandi land customs station. Dibrugarh, Jorhat and Tezpur lie deep inside the "
 "state with no international border. "
 "Check: Karimganj, the Bangladesh trade town of Assam.",
 "বৰাক উপত্যকাত বাংলাদেশ সীমান্তত কৰিমগঞ্জ ছুটাৰকান্দি স্থল শুল্ক কেন্দ্ৰৰেদি বাংলাদেশৰ সৈতে অসমৰ মূল "
 "স্থল বাণিজ্য কেন্দ্ৰ। ডিব্ৰুগড়, যোৰহাট আৰু টেজপুৰ ৰাজ্যৰ ভিতৰত গভীৰত, আন্তৰ্জাতিক সীমান্ত নাই। "
 "পৰীক্ষা: কৰিমগঞ্জ, অসমৰ বাংলাদেশ বাণিজ্য নগৰ।")

E[94] = (
 "The Nagaon Paper Mill of Hindustan Paper Corporation stands at Jagiroad in Morigaon district, beside its "
 "captive power plant, and uses bamboo from the surrounding hills. Panchgram hosts the Cachar mill, Namrup the "
 "fertiliser plants and Bokajan the cement plant. "
 "Check: Nagaon Paper Mill, Jagiroad, Morigaon district.",
 "হিন্দুস্তান পেপাৰ কৰ্পোৰেশ্যনৰ নগাঁও পেপাৰ মিল মৰিগাঁও জিলাৰ জাগীৰোডত, তাৰ নিজা বিদ্যুৎ কেন্দ্ৰৰ কাষত, "
 "আৰু ওচৰৰ পাহাৰৰ বাঁহ ব্যৱহাৰ কৰে। পাঞ্চগ্ৰামত কাছাৰ মিল, নামৰূপত সাৰ কাৰখানা আৰু বোকাজানত চিমেণ্ট "
 "কাৰখানা। পৰীক্ষা: নগাঁও পেপাৰ মিল, জাগীৰোড, মৰিগাঁও জিলা।")

E[95] = (
 "Diphu is the administrative headquarters of Karbi Anglong district, with the Karbi Anglong Autonomous "
 "Council sitting there. Bokajan and Howraghat are its towns, Hamren heads the separate West Karbi Anglong "
 "district, and Silchar is in the Barak valley. "
 "Check: Diphu, the headquarters of Karbi Anglong.",
 "দিফু কাৰ্বি আংলং জিলাৰ প্ৰশাসনিক সদৰ, কাৰ্বি আংলং স্বায়ত্তশাসিত পৰিষদ তাতেই বহে। বোকাজান আৰু হাওৰাঘাট "
 "তাৰ নগৰ, হামৰেন সুকীয়া পশ্চিম কাৰ্বি আংলং জিলাৰ সদৰ, আৰু শিলচৰ বৰাক উপত্যকাত। "
 "পৰীক্ষা: দিফু, কাৰ্বি আংলঙৰ সদৰ।")

E[96] = (
 "The Digboi Refinery, set up in 1901 by the Assam Oil Company, is the oldest refinery in India and among the "
 "oldest in the world still running. Guwahati was built in 1962, Bongaigaon in 1972 and Numaligarh in 2000, "
 "so all three are far younger. Check: Digboi Refinery, 1901, the oldest in India.",
 "1901 চনত আছাম অইল কোম্পানীয়ে স্থাপন কৰা ডিগবৈ শোধনাগাৰ ভাৰতৰ আটাইতকৈ পুৰণি শোধনাগাৰ আৰু পৃথিৱীৰ "
 "এতিয়াও চলি থকা আটাইতকৈ পুৰণিৰ ভিতৰত। গুৱাহাটী 1962, বঙাইগাঁও 1972 আৰু নুমলীগড় 2000 চনত, গতিকে "
 "তিনিও বহু নৱজাতক। পৰীক্ষা: ডিগবৈ শোধনাগাৰ, 1901, ভাৰতত আটাইতকৈ পুৰণি।")

E[97] = (
 "The Assam Oil Company explored and developed the Digboi field from 1889 and built the refinery there in "
 "1901, before Oil India Limited took over the field in 1959. Indian Oil, GAIL and NTPC were created later "
 "and never ran Digboi. Check: the Assam Oil Company, the Digboi pioneer.",
 "আছাম অইল কোম্পানীয়ে 1889 চনৰ পৰা ডিগবৈ ক্ষেত্ৰ অন্বেষণ আৰু বিকশিত কৰিছিল আৰু 1901 চনত তাত শোধনাগাৰ "
 "বনাইছিল, 1959 চনত অইল ইণ্ডিয়া লিমিটেডে ক্ষেত্ৰটো অধিগ্ৰহণ কৰাৰ আগতে। ইণ্ডিয়ান অইল, গেইল আৰু এন টি পি "
 "চি পিছত সৃষ্টি হৈছিল আৰু ডিগবৈ চলোৱা নাছিল। পৰীক্ষা: আছাম অইল কোম্পানী, ডিগবৈৰ অগ্ৰণী।")

E[98] = (
 "Assam's natural gas is processed at Namrup, where the BVFCL urea plants and the Assam Petrochemicals units "
 "turn gas into fertiliser, methanol and formaldehyde. The sugar, jute and cement industries work on cane, "
 "fibre and limestone, not on gas. "
 "Check: the Namrup petrochemical and fertiliser complex, on natural gas.",
 "অসমৰ প্ৰাকৃতিক গেছ নামৰূপত প্ৰক্ৰিয়া কৰা হয়, য'ত বি ভি এফ চি এলৰ ইউৰিয়া কাৰখানা আৰু অসম পেট্ৰ'কেমিকেলছ "
 "এককে গেছক সাৰ, মিথানল আৰু ফৰ্মালডিহাইডলৈ ৰূপান্তৰ কৰে। চেনি, পাট আৰু চিমেণ্ট উদ্যোগে কুঁহিয়াৰ, আঁহ "
 "আৰু চূণশিলত কাম কৰে, গেছত নহয়। পৰীক্ষা: নামৰূপ পেট্ৰ'ৰসায়ন আৰু সাৰ কমপ্লেক্স, প্ৰাকৃতিক গেছত।")

E[99] = (
 "The Brahmaputra is the main river transport route of Assam, carrying barges, ferries and passenger vessels "
 "between Sadiya, Dibrugarh, Guwahati and Dhubri under National Waterway 2. The Barak serves the southern "
 "valley only, and the Dhansiri and Subansiri are too shallow for trade traffic. "
 "Check: the Brahmaputra, National Waterway 2, the trade route of Assam.",
 "ব্ৰহ্মপুত্ৰ অসমৰ মূল নদী পৰিবহণ পথ, ৰাষ্ট্ৰীয় জলপথ ২ ৰ অধীনত চাদিয়া, ডিব্ৰুগড়, গুৱাহাটী আৰু ধুবুৰীৰ "
 "মাজত বজৰা, ফেৰী আৰু যাত্ৰীবাহী জাহাজ চলায়। বৰাকে কেৱল দক্ষিণ উপত্যকাত সেৱা কৰে, আৰু ধনশিৰি ও "
 "সোৱণশিৰি বাণিজ্যিক পৰিবহণৰ বাবে অগভীৰ। পৰীক্ষা: ব্ৰহ্মপুত্ৰ, ৰাষ্ট্ৰীয় জলপথ ২, অসমৰ বাণিজ্য পথ।")

if __name__ == '__main__':
    print('entries', len(E))
