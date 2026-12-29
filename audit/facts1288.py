"""Row-by-row sources and reasoning for batch 1288, DHS/DME Assam history (80 questions).

Each entry carries the fact that decides the row, the contrast that names what the three wrong options would claim, the finished
statement used in the Check line, and the page sentence the fact rests on. The English and Assamese sides carry the same claim.
"""

ROWS = {}

ROWS[0] = dict(
    f='The Jaintia kingdom came to an end in 1835, and its last ruler was Rajendra Singh Syiem Sutnga, who reigned from 1832 to 1835 before the British annexed the kingdom',
    fa='জয়ন্তীয়া ৰাজ্য 1835 চনত অন্ত পৰে, আৰু ইয়াৰ শেষ ৰজা আছিল ৰাজেন্দ্ৰ সিং স্যম সুতংগা, যিয়ে 1832 ৰ পৰা 1835 লৈ ৰাজত্ব কৰিছিল',
    w='Purandar Singha was an Ahom king, Naranarayan a Koch king and Govinda Chandra the Kachari raja of Cachar, so none of them sat on the Jaintia throne',
    wa='পুৰন্দৰ সিংহ আছিল আহোম ৰজা, নৰনাৰায়ণ কছ ৰজা আৰু গোবিন্দ চন্দ্ৰ কাছাৰী ৰজা, গতিকে তেওঁলোকৰ কোনেও জয়ন্তীয়াৰ সিংহাসনত বহা নাছিল',
    c='the last ruler of the Jaintia kingdom was Rajendra Singh, and the kingdom ended in 1835',
    ca='জয়ন্তীয়া ৰাজ্যৰ শেষ ৰজা ৰাজেন্দ্ৰ সিং, আৰু ৰাজ্যখন 1835 চনত অন্ত পৰে',
    t='Jaintia Kingdom', u='https://en.wikipedia.org/wiki/Jaintia_Kingdom',
    q='|year_end = 1835 ... #Rajendra Singh Syiem Sutnga (1832–1835)')

ROWS[1] = dict(
    f='Govinda Chandra, the last raja of Cachar, died without a natural heir, and on that ground the British annexed his territory under the doctrine of lapse and added it to Assam as Cachar district',
    fa='কাছাৰৰ শেষ ৰজা গোবিন্দ চন্দ্ৰৰ স্বাভাৱিক উত্তৰাধিকাৰী নাছিল, সেই কাৰণতে ইংৰাজে ডক্ট্ৰিন অৱ লেপছৰ অধীনত তেওঁৰ ৰাজ্য দখল কৰি অসমৰ কাছাৰ জিলা হিচাপে সংযুক্ত কৰে',
    w='Tularam Senapati ruled the North Cachar hills, Rajendra Singh the Jaintia kingdom and Purandar Singha the Ahom kingdom, so the annexation of Cachar turns on none of them',
    wa='তুলাৰাম সেনাপতি উত্তৰ কাছাৰ পাহাৰত, ৰাজেন্দ্ৰ সিং জয়ন্তীয়াত আৰু পুৰন্দৰ সিংহ আহোম ৰাজ্যত ৰাজত্ব কৰিছিল, গতিকে কাছাৰৰ সংযোগ তেওঁলোকৰ লগত জড়িত নহয়',
    c='Cachar was annexed after the death of its last raja Govinda Chandra, who left no natural heir',
    ca='কাছাৰৰ শেষ ৰজা গোবিন্দ চন্দ্ৰৰ মৃত্যুৰ পিছত, তেওঁ কোনো স্বাভাৱিক উত্তৰাধিকাৰী নেৰাকৈ, কাছাৰ সংযুক্ত হয়',
    t='Cachar district', u='https://en.wikipedia.org/wiki/Cachar_district',
    q='Because he died without a natural heir, his territories were annexed by the British under doctrine of lapse, adding it as the Cachar district of Assam.')

ROWS[2] = dict(
    f='Piyoli Barua was hanged at Jorhat on 26 February 1858 together with Maniram Dewan, both convicted of taking part in the revolt against British rule in Assam',
    fa='পিয়লি বৰুৱাক 1858 চনৰ 26 ফেব্ৰুৱাৰীত যোৰহাটত মণিৰাম দেৱানৰ সৈতে ফাঁচী দিয়া হয়, দুয়োজনকে ইংৰাজৰ বিৰুদ্ধে বিদ্ৰোহত অংশ লোৱাৰ অভিযোগত দোষী সাব্যস্ত কৰা হৈছিল',
    w='Kanaklata Barua fell in 1942, Kushal Konwar was hanged in 1943 and Gomdhar Konwar was tried in 1828, so none of them shared the gallows of 26 February 1858',
    wa='কনকলতা বৰুৱা 1942 চনত, কুশল কোঁৱৰ 1943 চনত ফাঁচী হৈছিল আৰু গমধৰ কোঁৱৰক 1828 চনত বিচাৰ কৰা হৈছিল, গতিকে তেওঁলোকৰ কোনেও 1858 চনৰ 26 ফেব্ৰুৱাৰীৰ ফাঁচীত নাছিল',
    c='Piyoli Barua was hanged with Maniram Dewan at Jorhat on 26 February 1858',
    ca='পিয়লি বৰুৱাক 1858 চনৰ 26 ফেব্ৰুৱাৰীত যোৰহাটত মণিৰাম দেৱানৰ সৈতে ফাঁচী দিয়া হয়',
    t='পিয়লি বৰুৱা (Assamese Wikipedia)', u='https://as.wikipedia.org/wiki/পিয়লি_বৰুৱা',
    q='১৮৫৮ চনৰ ২৬ ফেব্ৰুৱাৰীত যোৰহাটত ইংৰাজ চৰকাৰে বিদ্ৰোহৰ অভিযোগত পিয়লি বৰুৱা আৰু মণিৰামক ফাঁচী দিয়ে।')

ROWS[3] = dict(
    f='The All Assam Students Union was formed on 8 August 1967 and later became the organisation that led the Assam Movement of 1979 to 1985',
    fa='সৰ্ব অসম ছাত্ৰ সন্থা 1967 চনৰ 8 আগষ্টত গঠন হয় আৰু পিছত 1979 ৰ পৰা 1985 লৈ চলা অসম আন্দোলনৰ নেতৃত্ব দিয়ে',
    w='1979 is the year the Assam Movement began, 1985 the year of the Assam Accord and 1972 the year Mizoram became a union territory, so none of them is the founding year of the students union',
    wa='বাকী তিনিটা বছৰ — অসম আন্দোলন আৰম্ভ হোৱা, অসম চুক্তি স্বাক্ষৰিত হোৱা আৰু মিজোৰাম কেন্দ্ৰীয় শাসিত অঞ্চল হোৱা বছৰ — ছাত্ৰ সন্থাৰ জন্মবৰ্ষ নহয়',
    c='the All Assam Students Union was formed on 8 August 1967',
    ca='সৰ্ব অসম ছাত্ৰ সন্থা 1967 চনৰ 8 আগষ্টত গঠন হয়',
    t="All Assam Students' Union", u='https://en.wikipedia.org/wiki/All_Assam_Students%27_Union',
    q='formation = {{Start date and age|1967|8|8|df=yes}}')

ROWS[4] = dict(
    f='Gopinath Bordoloi headed the first ministry of Assam, taking office as Chief Minister on 11 February 1946 and holding the post until 1950',
    fa='গোপীনাথ বৰদলৈয়ে অসমৰ প্ৰথম মন্ত্ৰীসভাৰ নেতৃত্ব দিয়ে, 1946 চনৰ 11 ফেব্ৰুৱাৰীত মুখ্যমন্ত্ৰী হিচাপে কাৰ্যভাৰ গ্ৰহণ কৰি 1950 লৈকে সেই পদত থাকে',
    w='Nabin Chandra Bordoloi and Prasanna Kumar Baruah were Congress figures of the same years and Raja Prabhat Chandra Barua a raja of undivided Assam, but none of them held the first chief ministership',
    wa='নবীন চন্দ্ৰ বৰদলৈ আৰু প্ৰসন্ন কুমাৰ বৰুৱা সেই সময়ৰ কংগ্ৰেছৰ ব্যক্তি আছিল আৰু ৰজা প্ৰভাত চন্দ্ৰ বৰুৱা অসমৰ এজন ৰজা আছিল, কিন্তু তেওঁলোকৰ কোনেও প্ৰথম মুখ্যমন্ত্ৰীৰ পদ নাপালে',
    c='Gopinath Bordoloi was the first Chief Minister of Assam, from 11 February 1946',
    ca='গোপীনাথ বৰদলৈয়ে 1946 চনৰ 11 ফেব্ৰুৱাৰীৰ পৰা অসমৰ প্ৰথম মুখ্যমন্ত্ৰী হিচাপে কাৰ্যভাৰ গ্ৰহণ কৰে',
    t='Gopinath Bordoloi', u='https://en.wikipedia.org/wiki/Gopinath_Bordoloi',
    q='order = 1st | office = Chief Minister of Assam | term_start = 11 February 1946 | predecessor = Office Established')

ROWS[5] = dict(
    f='Kanaklata Barua was shot by the Assam police on 20 September 1942 while leading a procession to hoist the national flag at Gohpur, in the Quit India Movement of that year',
    fa='কনকলতা বৰুৱাক 1942 চনৰ 20 ছেপ্টেম্বৰত গহপুৰত জাতীয় পতাকা উৰুৱাবলৈ যোৱা শোভাযাত্ৰাৰ আগত থাকি অসম আৰক্ষীয়ে গুলীয়ায়, সেয়া আছিল সেই বছৰৰ ভাৰত ত্যাগ আন্দোলন',
    w='The Non-Cooperation movement belongs to 1920 to 1922, the Civil Disobedience movement to 1930 to 1932 and the Swadeshi movement to 1905, so none of them is the movement in which she died',
    wa='অসহযোগ আন্দোলন 1920 ৰ পৰা 1922, আইন অমান্য আন্দোলন 1930 ৰ পৰা 1932 আৰু স্বদেশী আন্দোলন 1905 চনৰ, গতিকে তেওঁ যি আন্দোলনত প্ৰাণ দিছিল সেয়া এইবোৰৰ কোনোটো নহয়',
    c='Kanaklata Barua was killed on 20 September 1942 during the Quit India Movement',
    ca='কনকলতা বৰুৱা 1942 চনৰ 20 ছেপ্টেম্বৰত ভাৰত ত্যাগ আন্দোলনত শ্বহীদ হয়',
    t='Kanaklata Barua', u='https://en.wikipedia.org/wiki/Kanaklata_Barua',
    q='while leading a procession bearing the National Flag during the Quit India Movement of 1942')

ROWS[6] = dict(
    f='Kushal Konwar was hanged at Jorhat jail on 15 June 1943 after the Sarupathar case, in which sleepers were removed from a line near Sarupathar and a military train carrying Allied soldiers derailed',
    fa='কুশল কোঁৱৰক 1943 চনৰ 15 জুনত যোৰহাট কাৰাগাৰত ফাঁচী দিয়া হয়, শৰুপথাৰৰ গোচৰৰ পিছত, যত শৰুপথাৰৰ ওচৰত ৰে লাইনৰ পটা খুলি সৈনিক কঢ়িয়াই নিয়া ৰে গাড়ী লুটিয়াই দিয়া হৈছিল',
    w='The Battle of Saraighat belongs to 1671, the Patharughat firing to 1894 and the Phulaguri Dhawa to 1861, so none of them is the incident for which he was tried in 1943',
    wa='শৰাইঘাটৰ যুদ্ধ 1671 চনৰ, পথৰুঘাটৰ গুলীচালনা 1894 চনৰ আৰু ফুলগুৰি ধাৱা 1861 চনৰ, গতিকে 1943 চনত তেওঁক যি গোচৰত বিচাৰ কৰা হৈছিল সেয়া এইবোৰৰ কোনোটো নহয়',
    c='Kushal Konwar was hanged on 15 June 1943 in the Sarupathar train derailment case',
    ca='কুশল কোঁৱৰক 1943 চনৰ 15 জুনত শৰুপথাৰ ৰে লাইন লুটিয়োৱা গোচৰত ফাঁচী দিয়া হয়',
    t='Kushal Konwar', u='https://en.wikipedia.org/wiki/Kushal_Konwar',
    q='A military train passing by derailed ... At dawn on 15 June 1943 at 4:30 am, Kushal Konwar was hanged in Jorhat Jail.')

ROWS[7] = dict(
    f='Tarun Ram Phukan, the Congress leader of Assam who chaired the reception committee of the 1926 Pandu session, was popularly known by the title Deshbhakta',
    fa='অসমৰ কংগ্ৰেছ নেতা তৰুণ ৰাম ফুকন, যিয়ে 1926 চনৰ পাণ্ডু অধিৱেশনৰ অভ্যৰ্থনা সমিতিৰ সভাপতিত্ব কৰিছিল, দেশভক্ত উপাধিৰে জনপ্ৰিয় আছিল',
    w='Maniram Dewan is remembered as the first Assamese tea planter, Kushal Konwar as the martyr of 1943 and Gopinath Bordoloi as the first chief minister, so the title Deshbhakta belongs to Phukan alone',
    wa='মণিৰাম দেৱান প্ৰথম অসমীয়া চাহ খেতিয়ক, কুশল কোঁৱৰ 1943 চনৰ শ্বহীদ আৰু গোপীনাথ বৰদলৈ প্ৰথম মুখ্যমন্ত্ৰী হিচাপে স্মৰণীয়, গতিকে দেশভক্ত উপাধি কেৱল ফুকনৰ',
    c='Tarun Ram Phukan was known as Deshbhakta',
    ca='তৰুণ ৰাম ফুকন দেশভক্ত নামেৰে জনাজাত আছিল',
    t='Tarun Ram Phukan', u='https://en.wikipedia.org/wiki/Tarun_Ram_Phukan',
    q='He was popularly known as Deshbhakta.')

ROWS[8] = dict(
    f='The Indian National Congress held its 1926 session at Pandu near Guwahati, with Tarun Ram Phukan as chairman of the reception committee, and this was the first Congress session held in Assam',
    fa='ভাৰতীয় জাতীয় কংগ্ৰেছে 1926 চনৰ অধিৱেশন গুৱাহাটীৰ ওচৰৰ পাণ্ডুত পাতিছিল, অভ্যৰ্থনা সমিতিৰ সভাপতি আছিল তৰুণ ৰাম ফুকন, আৰু এইটোৱেই আছিল অসমত অনা প্ৰথম কংগ্ৰেছ অধিৱেশন',
    w='Sivasagar, Jorhat and Dibrugarh are Assam towns with no Congress session of 1926, so the session met at Pandu',
    wa='শিৱসাগৰ, যোৰহাট আৰু ডিব্ৰুগড়ত 1926 চনত কোনো কংগ্ৰেছ অধিৱেশন হোৱা নাই, গতিকে অধিৱেশনখন পাণ্ডুতহে বহিছিল',
    c='the 1926 session of the Indian National Congress in Assam was held at Pandu near Guwahati',
    ca='অসমত 1926 চনৰ কংগ্ৰেছ অধিৱেশন গুৱাহাটীৰ ওচৰৰ পাণ্ডুত অনুষ্ঠিত হয়',
    t='Tarun Ram Phukan', u='https://en.wikipedia.org/wiki/Tarun_Ram_Phukan',
    q='became the Chairman of the Reception Committee, Pandu Session of the Indian National Congress in 1926')

ROWS[9] = dict(
    f='The Dubi copperplate inscription was issued by Bhaskaravarman of the Varman dynasty, and with the Nidhanpur grant it is one of the two records that carry the dynastic line of the Varmans',
    fa='দুবি তাম্ৰশাসন বৰ্মন বংশৰ ভাস্কৰবৰ্মনে জাৰি কৰিছিল, আৰু নিধনপুৰ তাম্ৰশাসনৰ সৈতে এইখনেই বৰ্মন বংশাৱলী বহন কৰা দুখন অভিলেখৰ এখন',
    w='The Koch, Mughal and Ahom dynasties are later powers and none of them issued a grant naming the Varman kings, so the Dubi record belongs to the Varman line',
    wa='কছ, মোগল আৰু আহোম ৰাজবংশ পিছৰ শক্তি, তেওঁলোকৰ কোনেও বৰ্মন ৰজাৰ নাম লোৱা তাম্ৰশাসন জাৰি কৰা নাই, গতিকে দুবি অভিলেখ বৰ্মন বংশৰ',
    c='the Dubi copperplate inscription belongs to the Varman dynasty of Kamarupa',
    ca='দুবি তাম্ৰশাসন কমৰূপৰ বৰ্মন ৰাজবংশৰ',
    t='Varman dynasty', u='https://en.wikipedia.org/wiki/Varman_dynasty',
    q='in Dubi and Nidhanpur copperplate inscriptions issued by Bhaskaravarman')

ROWS[10] = dict(
    f='Ratnapala, who ruled from about 920 to 960, is one of the kings of the Pala dynasty of Kamarupa, which followed the Mlechchha line in the tenth century',
    fa='প্ৰায় 920 ৰ পৰা 960 লৈ ৰাজত্ব কৰা ৰত্ন পাল কমৰূপৰ পাল ৰাজবংশৰ এজন ৰজা, যি দশম শতিকাত ম্লেচ্ছ বংশৰ পিছত আহে',
    w='Sukapha founded the Ahom kingdom in 1228, Naranarayan ruled the Koch kingdom and Rudra Singha was an Ahom king of the eighteenth century, so none of them is a Pala king',
    wa='সুকাফাই 1228 চনত আহোম ৰাজ্য প্ৰতিষ্ঠা কৰে, নৰনাৰায়ণে কছ ৰাজ্য শাসন কৰে আৰু ৰুদ্ৰ সিংহ অষ্টাদশ শতিকাৰ আহোম ৰজা, গতিকে তেওঁলোকৰ কোনেও পাল ৰজা নহয়',
    c='Ratnapala was a Pala king of Kamarupa',
    ca='ৰত্ন পাল কমৰূপৰ পাল ৰজা আছিল',
    t='Pala dynasty (Kamarupa)', u='https://en.wikipedia.org/wiki/Pala_dynasty_%28Kamarupa%29',
    q='leader2 = Ratna Pala | year_leader2 = c920 – c960')

ROWS[11] = dict(
    f='The Ahom language belongs to the Tai group of the Tai-Kadai family, the same branch as the Shan and Khamti speech, which is why Ahom priests kept Tai texts long after the spoken language died out',
    fa='আহোম ভাষা তাই-কাদাই পৰিয়ালৰ তাই শাখাৰ, শান আৰু খামটি ভাষাৰ সৈতে একে শাখাৰ, সেই কাৰণেই কোৱা ভাষা লুপ্ত হোৱাৰ পিছতো আহোম পুৰোহিতসকলে তাই ভাষাৰ পুথি ৰাখিছিল',
    w='Indo-Aryan is the family of Assamese and Bengali, Dravidian covers Tamil and Telugu, and Austroasiatic covers Khasi and Santali, so none of them is the family of the Ahom language',
    wa='ইন্দো-আৰ্য হৈছে অসমীয়া আৰু বঙালীৰ পৰিয়াল, দ্ৰাবিড় তামিল আৰু তেলেগুৰ, আৰু অষ্ট্ৰ’এছিয়াটিক খাচী আৰু সাঁওতালিৰ, গতিকে আহোম ভাষাৰ পৰিয়াল এইবোৰৰ কোনোটো নহয়',
    c='the Ahom language belongs to the Tai-Kadai family',
    ca='আহোম ভাষা তাই-কাদাই পৰিয়ালৰ',
    t='Ahom language', u='https://en.wikipedia.org/wiki/Ahom_language',
    q='family_color = Kradai | fam2 = Tai languages | fam3 = Southwestern Tai ... Ahom language belongs to Southwestern Tai in north east India')

ROWS[12] = dict(
    f='The Ahom royal line rested on four priestly lineages, the Deodhai, the Mohan, the Bailung and the Chiring Phukan, and the Deodhai, Bailung and Mohan were the priests who kept the Ahom rites and chronicles',
    fa='আহোম ৰাজবংশ চাৰিটা পুৰোহিত বংশৰ ওপৰত থিয় আছিল — দেউধাই, মোহন, বাইলুং আৰু চিৰিং ফুকন — আৰু দেউধাই, বাইলুং আৰু মোহনেই আহোম ৰীতি-নীতি আৰু বুৰঞ্জী ৰখা পুৰোহিত আছিল',
    w='The Satradhikars head Vaishnava satras, the Paiks are the militia labourers of the state and the Borphukans are its governors, so none of them is a priestly lineage of the Ahom court',
    wa='সত্ৰাধিকাৰসকলে বৈষ্ণৱ সত্ৰ চলায়, পাইকসকল ৰাজ্যৰ শ্ৰমিক সৈনিক আৰু বৰফুকনসকল শাসনকৰ্তা, গতিকে তেওঁলোকৰ কোনেও আহোম ৰাজসভাৰ পুৰোহিত বংশ নহয়',
    c='the Ahom priestly lineages that kept the religion and the chronicles were the Deodhai, the Bailung and the Mohan',
    ca='আহোম ধৰ্ম আৰু বুৰঞ্জী ৰখা পুৰোহিত বংশ আছিল দেউধাই, বাইলুং আৰু মোহন',
    t='Ahom kingdom', u='https://en.wikipedia.org/wiki/Ahom_kingdom',
    q='four priestly lineages—the Deodhai, the Mohan, the Bailung and the Chiring Phukan')

ROWS[13] = dict(
    f='In the Ahom paik system the adult male workers were enrolled in four-member groups called got, and four such paiks formed the smallest unit of the militia labour organisation',
    fa='আহোম পাইক প্ৰথাত প্ৰাপ্তবয়স্ক পুৰুষ শ্ৰমিকসকলক চাৰিজনীয়া গোটত ভৰ্তি কৰা হৈছিল, যাক গোট বোলা হৈছিল, আৰু চাৰিজন পাইকে ৰাজ্যৰ শ্ৰমিক-সৈনিক সংগঠনৰ আটাইতকৈ সৰু একক গঠন কৰিছিল',
    w='One hundred, ten and twenty are the sizes of larger units of the same organisation, so they answer the number in a got wrongly',
    wa='এশ, দহ আৰু বিশ হৈছে একেই সংগঠনৰ ডাঙৰ এককৰ সংখ্যা, গতিকে সেইবোৰে গোটৰ সংখ্যা ভুলকৈ দিয়ে',
    c="four paiks formed a got in the Ahom paik system",
    ca='আহোম পাইক প্ৰথাত চাৰিজন পাইকে এটা গোট গঠন কৰিছিল',
    t='Paik system', u='https://en.wikipedia.org/wiki/Paiks',
    q='The paiks were organized into four-member groups called gots.')

ROWS[14] = dict(
    f='A khel in the Ahom administration was a professional group of paiks organised by the service they owed the state, and the paik system was reorganized on this professional khel basis in 1609',
    fa='আহোম শাসনত খেল আছিল পাইকসকলৰ বৃত্তিভিত্তিক গোট, তেওঁলোকে ৰাজ্যক দিবলগীয়া সেৱাৰ ওপৰত ভিত্তি কৰি গঠিত, আৰু 1609 চনত পাইক প্ৰথাক এই বৃত্তিভিত্তিক খেলৰ আধাৰত পুনৰ্গঠিত কৰা হয়',
    w='Religion alone, the caste order of Bengal and a British district are not what the Ahom khel was built on, because the khel grouped households by the service they rendered',
    wa='কেৱল ধৰ্ম, বংগৰ জাতি-ব্যৱস্থা বা ব্ৰিটিছ জিলা — এইবোৰৰ ওপৰত আহোম খেল গঠিত নহয়, কাৰণ খেলে পৰিয়ালবোৰক তেওঁলোকৰ সেৱাৰ ভিত্তিত গোট খুৱাইছিল',
    c='a khel was a group based on the occupation or service owed to the Ahom state',
    ca='খেল আছিল আহোম ৰাজ্যক দিবলগীয়া বৃত্তি বা সেৱাৰ আধাৰত গঠিত গোট',
    t='Ahom kingdom', u='https://en.wikipedia.org/wiki/Ahom_kingdom',
    q='The Paik system was reorganized in 1609 under the professional khel system, replacing the kinship-based phoid system')

ROWS[15] = dict(
    f='The Ahom king was called Swargadeo, and in the Ahom language the same office was Chao-Pha, the title borne by the descendant of Sukapha who ruled the kingdom',
    fa='আহোম ৰজাক স্বৰ্গদেউ বোলা হৈছিল, আৰু আহোম ভাষাত সেই একেই পদ আছিল চাও-ফা, যি সুকাফাৰ উত্তৰাধিকাৰীয়ে ধাৰণ কৰা উপাধি আছিল',
    w='Maharana is a Rajput title, Nawab a Mughal office and Sultan a Turko-Afghan title, so none of them is the Tai title of the Ahom king',
    wa='মহাৰাণা ৰাজপুত উপাধি, নৱাব মোগল পদ আৰু সুলতান তুৰ্কো-আফগান উপাধি, গতিকে এইবোৰৰ কোনোটোৱেই আহোম ৰজাৰ তাই উপাধি নহয়',
    c='the Ahom king bore the Tai title Swargadeo, that is Chao-Pha',
    ca='আহোম ৰজাৰ তাই উপাধি আছিল স্বৰ্গদেউ, অৰ্থাৎ চাও-ফা',
    t='Ahom kingdom', u='https://en.wikipedia.org/wiki/Ahom_kingdom',
    q='The Ahom kingdom was ruled by a king, called Swargadeo (Ahom language: Chao-Pha)')

ROWS[16] = dict(
    f='Suhungmung was the first Ahom king to take a Hindu title, Swarganarayana, which marked a move towards an inclusive polity and opened the way for the Swargadeo style of the later kings',
    fa='সুহুংমুং প্ৰথম আহোম ৰজা যিয়ে হিন্দু উপাধি স্বৰ্গনাৰায়ণ গ্ৰহণ কৰিছিল, যিয়ে সহনশীল ৰাজনীতিত প্ৰৱেশ সূচায় আৰু পিছৰ ৰজাসকলৰ স্বৰ্গদেউ ধাৰণাৰ পথ মুকলি কৰে',
    w='Pratap Singha, Jayadhwaj Singha and Sukapha ruled in other generations and none of their records carries the first Hindu title, so the claim belongs to Suhungmung',
    wa='প্ৰতাপ সিংহ, জয়ধ্বজ সিংহ আৰু সুকাফা অন্য সময়ৰ ৰজা আৰু তেওঁলোকৰ অভিলেখত প্ৰথম হিন্দু উপাধিৰ কথা নাই, গতিকে এই দাবী সুহুংমুঙৰ',
    c='Suhungmung was the first Ahom king to adopt a Hindu title',
    ca='সুহুংমুং প্ৰথম আহোম ৰজা যিয়ে হিন্দু উপাধি গ্ৰহণ কৰিছিল',
    t='Suhungmung', u='https://en.wikipedia.org/wiki/Suhungmung',
    q='He was the first Ahom king to adopt a Hindu title, Swarganarayana, indicating a move towards an inclusive polity')

ROWS[17] = dict(
    f='Suhungmung is also known as Dihingia Raja, the name recorded in his own title line as Dihingia Roja Suhungmung, after the Dihing region where he first made his mark',
    fa='সুহুংমুংক দিহিংগীয়া ৰজা বুলিও জনা যায়, তেওঁৰ উপাধি শাৰীত নামটো দিহিংগীয়া ৰজা সুহুংমুং হিচাপে আছে, দিহিং অঞ্চলৰ পৰা যি নাম আহে',
    w='Lora Raja belongs to Sulikphaa, Burha Raja to an aged king and Bamuni Konwar to Sudangpha, so none of them is the second name of Suhungmung',
    wa='লৰা ৰজা সুলিকফাৰ, বুঢ়া ৰজা এজন বৃদ্ধ ৰজাৰ আৰু বামুণী কোঁৱৰ সুদাংফাৰ, গতিকে এইবোৰৰ কোনোটোৱেই সুহুংমুঙৰ দ্বিতীয় নাম নহয়',
    c='Suhungmung was also known as Dihingia Raja',
    ca='সুহুংমুং দিহিংগীয়া ৰজা নামেৰেও জনাজাত আছিল',
    t='Suhungmung', u='https://en.wikipedia.org/wiki/Suhungmung',
    q='full_name = Dihingia Roja Suhungmung')

ROWS[18] = dict(
    f='The Battle of Samdhara was fought against the Mughals with Pratap Singha as the Ahom commander, so the battle falls inside his reign and not inside those of Sukapha or the nineteenth-century kings',
    fa='শামধৰাৰ যুদ্ধ মোগলৰ বিৰুদ্ধে হৈছিল আৰু আহোম সেনাপতি আছিল প্ৰতাপ সিংহ, গতিকে যুদ্ধখন তেওঁৰ ৰাজত্বকালৰ, সুকাফা বা উনবিংশ শতিকাৰ ৰজাসকলৰ নহয়',
    w='Sukapha ruled in the thirteenth century, while Purandar Singha and Chandrakanta Singha ruled in the nineteenth, so none of them commanded at Samdhara',
    wa='সুকাফা ত্ৰয়োদশ শতিকাৰ, আনহাতে পুৰন্দৰ সিংহ আৰু চন্দ্ৰকান্ত সিংহ উনবিংশ শতিকাৰ, গতিকে তেওঁলোকৰ কোনেও শামধৰাত সেনাপতি নাছিল',
    c='the Battle of Samdhara was fought in the reign of Pratap Singha',
    ca='শামধৰাৰ যুদ্ধ প্ৰতাপ সিংহৰ ৰাজত্বকালত হৈছিল',
    t='Battle of Samdhara', u='https://en.wikipedia.org/wiki/Battle_of_Samdhara',
    q='commander1 = Pratap Singha')

ROWS[19] = dict(
    f='Badan Chandra Borphukan, the governor of Guwahati, went to Burma and pleaded with King Bodawpaya, and the Burmese armies that entered Assam from 1817 came at his invitation',
    fa='গুৱাহাটীৰ শাসনকৰ্তা বদন চন্দ্ৰ বৰফুকনে বাৰ্মালৈ গৈ ৰজা বদৌপয়াৰ ওচৰত আবেদন জনায়, আৰু 1817 চনৰ পৰা অসমত সোমোৱা বাৰ্মী সেনাবাহিনী তেওঁৰ আমন্ত্ৰণতহে আহিছিল',
    w='Maniram Dewan, Lachit Borphukan and Purnananda Buragohain were an 1857 plotter, a seventeenth-century general and the minister Badan Chandra opposed, so none of them called in the Burmese',
    wa='মণিৰাম দেৱান 1857 চনৰ ষড়যন্ত্ৰকাৰী, লাচিত বৰফুকন সপ্তদশ শতিকাৰ সেনাপতি আৰু পূৰ্ণানন্দ বুঢ়াগোহাঁই বদন চন্দ্ৰৰ প্ৰতিদ্বন্দ্বী মন্ত্ৰী, গতিকে তেওঁলোকৰ কোনেও বাৰ্মীসকলক মতা নাই',
    c='Badan Chandra Borphukan invited the Burmese into Assam',
    ca='বদন চন্দ্ৰ বৰফুকনে বাৰ্মীসকলক অসমলৈ মাতিছিল',
    t='Burmese invasions of Assam', u='https://en.wikipedia.org/wiki/Burmese_invasions_of_Assam',
    q='Badan Chandra Borphukan met the envoy of Burmese King Bodawpaya ... The envoy, after hearing his plea took him to Burma')

ROWS[20] = dict(
    f='Three Burmese invasions of Assam took place between 1817 and 1826, and together they brought the Ahom kingdom under the control of the Konbaung dynasty of Burma',
    fa='1817 ৰ পৰা 1826 ৰ ভিতৰত অসমলৈ তিনি বাৰ বাৰ্মী আক্ৰমণ হয়, আৰু এইবোৰৰ ফলত আহোম ৰাজ্য বাৰ্মাৰ কোংবাং বংশৰ অধীনলৈ যায়',
    w='One, two and five are not the number of invasions the record gives, because the page counts three campaigns in that nine-year span',
    wa='এক, দুই আৰু পাঁচ — অভিলেখে দিয়া আক্ৰমণৰ সংখ্যা নহয়, কাৰণ পৃষ্ঠাখনে সেই ন বছৰত তিনিটা অভিযান গণনা কৰে',
    c='there were three major Burmese invasions of Assam between 1817 and 1826',
    ca='1817 ৰ পৰা 1826 ৰ ভিতৰত অসমলৈ তিনিটা প্ৰধান বাৰ্মী আক্ৰমণ হয়',
    t='Burmese invasions of Assam', u='https://en.wikipedia.org/wiki/Burmese_invasions_of_Assam',
    q='There were three Burmese invasions of Assam between 1817 and 1826')

ROWS[21] = dict(
    f='The first Burmese invasion of Assam took place in 1817, the opening campaign of the three that ran until the Treaty of Yandabo in 1826',
    fa='অসমলৈ প্ৰথম বাৰ্মী আক্ৰমণ 1817 চনত হয়, যি 1826 চনৰ য়াণ্ডাবু সন্ধিলৈকে চলা তিনিটা অভিযানৰ প্ৰথমটো আছিল',
    w='1824 is the year of the second campaign, 1826 the year of the Treaty of Yandabo and 1833 the year Upper Assam was restored to Purandar Singha, so none of them is the first invasion',
    wa='1824 দ্বিতীয় অভিযানৰ বছৰ, 1826 য়াণ্ডাবু সন্ধিৰ আৰু 1833 পুৰন্দৰ সিংহক ওপৰ অসম ঘূৰাই দিয়াৰ বছৰ, গতিকে এইবোৰৰ কোনোটোৱেই প্ৰথম আক্ৰমণ নহয়',
    c='the first Burmese invasion of Assam took place in 1817',
    ca='অসমলৈ প্ৰথম বাৰ্মী আক্ৰমণ 1817 চনত হয়',
    t='Burmese invasions of Assam', u='https://en.wikipedia.org/wiki/Burmese_invasions_of_Assam',
    q='Burmese invasions of Assam between 1817 and 1826 ... There were three Burmese invasions of Assam between 1817 and 1826')

ROWS[22] = dict(
    f='By the Treaty of Yandabo of 1826 the Burmese ceded Assam to the British, and British control then spread over the province in stages rather than at one stroke',
    fa='1826 চনৰ য়াণ্ডাবু সন্ধিৰে বাৰ্মীয়ে অসম ইংৰাজক এৰি দিয়ে, আৰু ইয়াৰ পিছত ব্ৰিটিছ শাসন এটা ধাপত নহয়, ক্ৰমে সমগ্ৰ ৰাজ্যত বিয়পি পৰে',
    w='Panipat and Plassey are battles fought far from Assam and the Permanent Settlement of 1793 concerns Bengal revenue, so none of them is the arrangement under which Assam passed to the British',
    wa='পানীপত আৰু পলাশীৰ যুদ্ধ অসমৰ পৰা বহু দূৰত হৈছিল আৰু 1793 চনৰ স্থায়ী বন্দোবস্ত বংগৰ ৰাজহৰ বিষয়, গতিকে এইবোৰৰ কোনোটোৱেই অসম ইংৰাজৰ হাতলৈ যোৱা ব্যৱস্থা নহয়',
    c='Assam passed to British control under the Treaty of Yandabo and the arrangements that followed it',
    ca='য়াণ্ডাবু সন্ধি আৰু তাৰ পিছৰ ব্যৱস্থাৰ জৰিয়তে অসম ব্ৰিটিছ শাসনলৈ যায়',
    t='Treaty of Yandabo', u='https://en.wikipedia.org/wiki/Treaty_of_Yandabo',
    q='Cede to the British Assam, Manipur, Rakhine (Arakan), and the Tanintharyi (Tenasserim) coast.')

ROWS[23] = dict(
    f='Upper Assam was restored to Purandar Singha in April 1833, when his second reign began under British oversight and lasted until September 1838',
    fa='1833 চনৰ এপ্ৰিলত ওপৰ অসম পুৰন্দৰ সিংহক ঘূৰাই দিয়া হয়, তেওঁৰ দ্বিতীয় ৰাজত্ব ব্ৰিটিছৰ তত্ত্বাৱধানত আৰম্ভ হৈ 1838 চনৰ ছেপ্টেম্বৰলৈ চলে',
    w='1826 is the year of the Treaty of Yandabo, 1874 the year Shillong became the provincial capital and 1838 the year his reign ended, so the restoration falls in 1833',
    wa='1826 য়াণ্ডাবু সন্ধিৰ, 1874 শ্বিলং প্ৰদেশৰ ৰাজধানী হোৱা বছৰ আৰু 1838 তেওঁৰ ৰাজত্ব শেষ হোৱা বছৰ, গতিকে পুনৰুদ্ধাৰ 1833 চনত',
    c='Upper Assam was restored to Purandar Singha in 1833',
    ca='1833 চনত ওপৰ অসম পুৰন্দৰ সিংহক ঘূৰাই দিয়া হয়',
    t='Purandar Singha', u='https://en.wikipedia.org/wiki/Purandar_Singha',
    q='reign1 = April 1833 – September 1838')

ROWS[24] = dict(
    f='The British finally annexed Upper Assam in 1838, when the second reign of Purandar Singha ended in September and the Ahom monarchy was abolished',
    fa='1838 চনত ইংৰাজে ওপৰ অসম চূড়ান্তভাৱে সংযুক্ত কৰে, যেতিয়া পুৰন্দৰ সিংহৰ দ্বিতীয় ৰাজত্ব ছেপ্টেম্বৰত শেষ হয় আৰু আহোম ৰাজতন্ত্ৰ বিলুপ্ত কৰা হয়',
    w='1833 is the year his second reign began, 1826 the year of the treaty and 1858 the year of the Sepoy revolt, so the annexation is 1838',
    wa='1833 তেওঁৰ দ্বিতীয় ৰাজত্বৰ আৰম্ভণি, 1826 সন্ধিৰ বছৰ আৰু 1858 চিপাহী বিদ্ৰোহৰ, গতিকে সংযোগ 1838 চনত',
    c='Upper Assam was annexed by the British in 1838',
    ca='1838 চনত ইংৰাজে ওপৰ অসম সংযুক্ত কৰে',
    t='Purandar Singha', u='https://en.wikipedia.org/wiki/Purandar_Singha',
    q='reign1 = April 1833 – September 1838 | successor1 = Monarchy abolished')

ROWS[25] = dict(
    f='Udayaditya Singha was the Ahom king when the Battle of Saraighat was fought in 1671, and he appears among the Ahom commanders of that battle against Ram Singh',
    fa='1671 চনত শৰাইঘাটৰ যুদ্ধ হোৱাৰ সময়ত আহোম ৰজা আছিল উদয়াদিত্য সিংহ, আৰু ৰাম সিংহৰ বিৰুদ্ধে সেই যুদ্ধৰ আহোম সেনাপতিসকলৰ তালিকাত তেওঁ আছে',
    w='Siva Singha and Rudra Singha ruled in the eighteenth century and Pratap Singha in the early seventeenth, so none of them sat on the throne in 1671',
    wa='শিৱ সিংহ আৰু ৰুদ্ৰ সিংহ অষ্টাদশ শতিকাৰ আৰু প্ৰতাপ সিংহ সপ্তদশ শতিকাৰ আৰম্ভণিৰ, গতিকে 1671 চনত তেওঁলোকৰ কোনেও সিংহাসনত নাছিল',
    c='Udayaditya Singha was the Ahom king at the Battle of Saraighat in 1671',
    ca='1671 চনৰ শৰাইঘাট যুদ্ধত আহোম ৰজা আছিল উদয়াদিত্য সিংহ',
    t='Battle of Saraighat', u='https://en.wikipedia.org/wiki/Battle_of_Saraighat',
    q='Udayaditya Singha ... commander2 = Ram Singh I')

ROWS[26] = dict(
    f='The Umananda temple stands on Umananda island in the Brahmaputra at Guwahati, and the same island is also called Peacock Island',
    fa='উমানন্দ মন্দিৰ গুৱাহাটীত ব্ৰহ্মপুত্ৰ নদীৰ উমানন্দ দ্বীপত আছে, আৰু সেই দ্বীপক ময়ূৰ দ্বীপ বুলিও কোৱা হয়',
    w='Majuli is a river island far upstream and Dibru-Saikhowa is a national park in eastern Assam, so neither of them carries the temple',
    wa='মাজুলী বহু ওপৰত থকা এখন নদী দ্বীপ আৰু ডিব্ৰু-শৈখোৱা পূব অসমৰ ৰাষ্ট্ৰীয় উদ্যান, গতিকে মন্দিৰ দুয়োখনতে নাই',
    c='the Umananda temple stands on Peacock Island in the Brahmaputra near Guwahati',
    ca='উমানন্দ মন্দিৰ গুৱাহাটীৰ ওচৰত ব্ৰহ্মপুত্ৰৰ ময়ূৰ দ্বীপত আছে',
    t='Umananda Temple', u='https://en.wikipedia.org/wiki/Umananda_Temple',
    q='is a Shiva temple located on the Umananda Island (Peacock Island) in the middle of the river Brahmaputra')

ROWS[27] = dict(
    f='The Umananda temple was built by Garhgayan Sandikai Borphukan on the orders of Gadadhar Singha, so the reconstruction of the shrine belongs to his reign',
    fa='উমানন্দ মন্দিৰ গঢ়া হৈছিল গড়গঞা সন্দিকৈ বৰফুকনে গদাধৰ সিংহৰ আদেশত, গতিকে মন্দিৰৰ পুনৰ্নিৰ্মাণ তেওঁৰ ৰাজত্বকালৰ',
    w='Purandar Singha ruled in the nineteenth century, Sukapha in the thirteenth and David Scott was a British official, so none of them ordered the building of the shrine',
    wa='পুৰন্দৰ সিংহ উনবিংশ শতিকাৰ, সুকাফা ত্ৰয়োদশ শতিকাৰ আৰু ডেভিড স্কট এজন ব্ৰিটিছ বিষয়া, গতিকে তেওঁলোকৰ কোনেও মন্দিৰ নিৰ্মাণৰ আদেশ দিয়া নাই',
    c='the Umananda temple was built on the orders of Gadadhar Singha',
    ca='উমানন্দ মন্দিৰ গদাধৰ সিংহৰ আদেশত নিৰ্মাণ হয়',
    t='Umananda Temple', u='https://en.wikipedia.org/wiki/Umananda_Temple',
    q='Constructed by Garhgayan Sandikai Borphukan on the orders of Gadadhar Singha')

ROWS[28] = dict(
    f='The Hayagriva Madhava temple stands at Hajo in Kamrup district and its deity is Vishnu as Hayagriva, so the shrine belongs to Hajo and not to the eastern towns',
    fa='হয়গ্ৰীৱ মাধৱ মন্দিৰ কমৰূপ জিলাৰ হাজোত, ইয়াৰ দেৱতা হয়গ্ৰীৱ ৰূপী বিষ্ণু, গতিকে মন্দিৰখন হাজোৰ, পূবৰ নগৰবোৰৰ নহয়',
    w='Jorhat, Tezpur and Sivasagar have their own temples, but the Hayagriva Madhava shrine is recorded at Hajo in the Kamrup district',
    wa='যোৰহাট, তেজপুৰ আৰু শিৱসাগৰত নিজৰ মন্দিৰ আছে, কিন্তু হয়গ্ৰীৱ মাধৱ মন্দিৰ কমৰূপ জিলাৰ হাজোত থকা বুলি অভিলেখ আছে',
    c='the Hayagriva Madhava temple is at Hajo',
    ca='হয়গ্ৰীৱ মাধৱ মন্দিৰ হাজোত',
    t='Hayagriva Madhava Temple', u='https://en.wikipedia.org/wiki/Hayagriva_Madhava_Temple',
    q='district = Kamrup | location = Hajo | deity = Vishnu as Hayagriva')

ROWS[29] = dict(
    f='The ruins of Dah Parvatiya, the site the exam calls Da-Parbatia, carry door-frame carvings whose style and river-goddess figures place them in the Gupta or post-Gupta early medieval period',
    fa='দহ পাৰ্বতীয়াৰ ভগ্নাৱশেষ, পৰীক্ষাত যাক দ-পাৰ্বতীয়া বোলা হয়, ইয়াৰ দুৱাৰ-চৌকাঠৰ খোদাই আৰু নদী-দেৱীৰ মূৰ্তিয়ে ইয়াক গুপ্ত বা গুপ্তোত্তৰ প্ৰাচীন মধ্য যুগৰ কৰে',
    w='The Ahom, Mughal and British periods are centuries later than these carvings, so none of them is the period of the door-frame',
    wa='আহোম, মোগল আৰু ব্ৰিটিছ কাল এই খোদাইতকৈ শতিকাবহু পিছৰ, গতিকে এইবোৰৰ কোনোটোৱেই দুৱাৰ-চৌকাঠৰ কাল নহয়',
    c='the Dah Parvatiya door-frame belongs to the Gupta or post-Gupta period',
    ca='দহ পাৰ্বতীয়াৰ দুৱাৰ-চৌকাঠ গুপ্ত বা গুপ্তোত্তৰ কালৰ',
    t='Dah Parvatiya', u='https://en.wikipedia.org/wiki/Dah_Parvatiya',
    q='is seen in North India, in the temples of the Bhumra and Nachha Kuthara which belonged to the Gupta period')

ROWS[30] = dict(
    f='Dah Parvatiya, the Da-Parbatia of the exam, is a village in Sonitpur district beside Tezpur, and its ruined temple is the site the question names',
    fa='দহ পাৰ্বতীয়া, পৰীক্ষাৰ দ-পাৰ্বতীয়া, সোনিতপুৰ জিলাৰ তেজপুৰৰ কাষৰ এখন গাঁও, আৰু তাৰ ভগ্ন মন্দিৰেই প্ৰশ্নই কোৱা স্থান',
    w='Silchar, Dibrugarh and Goalpara lie in other districts, so none of them is the town beside the ruins',
    wa='শিলচৰ, ডিব্ৰুগড় আৰু গোৱালপাৰা অন্য জিলাত, গতিকে এইবোৰৰ কোনোটোৱেই ভগ্নাৱশেষৰ কাষৰ নগৰ নহয়',
    c='Dah Parvatiya is near Tezpur',
    ca='দহ পাৰ্বতীয়া তেজপুৰৰ ওচৰত',
    t='Dah Parvatiya', u='https://en.wikipedia.org/wiki/Dah_Parvatiya',
    q='location = Dah Parvatiya village, Tezpur | district = Sonitpur')

ROWS[31] = dict(
    f='Sir Muhammad Saleh Akbar Hydari took office as Governor of Assam on 4 May 1947 and held the post until 28 December 1948, so he was the governor in place when India became independent',
    fa='ছাৰ মহম্মদ চালেহ আকবৰ হাইদৰীয়ে 1947 চনৰ 4 মে’ত অসমৰ ৰাজ্যপাল হিচাপে কাৰ্যভাৰ গ্ৰহণ কৰি 1948 চনৰ 28 ডিচেম্বৰলৈকে সেই পদত থাকে, গতিকে ভাৰত স্বাধীন হোৱাৰ সময়ত তেৱেঁই ৰাজ্যপাল আছিল',
    w='Gopinath Bordoloi was the first chief minister, Bishnuram Medhi his successor in that office and Fakhruddin Ali Ahmed later became President of India, so none of them was the first governor',
    wa='গোপীনাথ বৰদলৈ প্ৰথম মুখ্যমন্ত্ৰী, বিশ্বনাথ মেধি সেই পদৰ উত্তৰাধিকাৰী আৰু ফখৰুদ্দিন আলি আহমেদ পিছত ভাৰতৰ ৰাষ্ট্ৰপতি হৈছিল, গতিকে তেওঁলোকৰ কোনেও প্ৰথম ৰাজ্যপাল নহয়',
    c='Sir Akbar Hydari was the Governor of Assam from 4 May 1947',
    ca='ছাৰ আকবৰ হাইদৰী 1947 চনৰ 4 মে’ৰ পৰা অসমৰ ৰাজ্যপাল আছিল',
    t='Muhammad Saleh Akbar Hydari', u='https://en.wikipedia.org/wiki/Muhammad_Saleh_Akbar_Hydari',
    q='office = Governor of Assam | term_start = 4 May 1947 | term_end = 28 December 1948')

ROWS[32] = dict(
    f='Nagaland was carved out of Assam and became a separate state on 1 December 1963, with Kohima as its capital',
    fa='নাগালেণ্ড অসমৰ পৰা পৃথক হৈ 1963 চনৰ 1 ডিচেম্বৰত স্বতন্ত্ৰ ৰাজ্য হয়, ইয়াৰ ৰাজধানী কোহিমা',
    w='1972 is the year Meghalaya and Mizoram were reorganised, 1987 the year Mizoram became a state and 1947 the year of Independence, so none of them is the year of Nagaland',
    wa='1972 মেঘালয় আৰু মিজোৰাম পুনৰ্গঠনৰ বছৰ, 1987 মিজোৰাম ৰাজ্য হোৱা বছৰ আৰু 1947 স্বাধীনতাৰ, গতিকে এইবোৰৰ কোনোটোৱেই নাগালেণ্ডৰ বছৰ নহয়',
    c='Nagaland became a separate state on 1 December 1963',
    ca='1963 চনৰ 1 ডিচেম্বৰত নাগালেণ্ড পৃথক ৰাজ্য হয়',
    t='Nagaland', u='https://en.wikipedia.org/wiki/Nagaland',
    q='before_was = Part of Assam | formation_date2 = 1 December 1963')

ROWS[33] = dict(
    f='Meghalaya became a full state on 21 January 1972, when the autonomous state of the same name was raised to statehood and Shillong became its capital',
    fa='মেঘালয় 1972 চনৰ 21 জানুৱাৰীত পূৰ্ণ ৰাজ্য হয়, যেতিয়া একে নামৰ স্বায়ত্তশাসিত ৰাজ্যক ৰাজ্যৰ মৰ্যাদা দিয়া হয় আৰু শ্বিলং ইয়াৰ ৰাজধানী হয়',
    w='1970 is the year of the autonomous state, 1963 the year of Nagaland, 1986 the year of the Mizo accord and 1972 alone is the year of full statehood for Meghalaya',
    wa='1970 স্বায়ত্তশাসিত ৰাজ্যৰ বছৰ, 1963 নাগালেণ্ডৰ, 1986 মিজো চুক্তিৰ আৰু মেঘালয়ৰ পূৰ্ণ ৰাজ্যত্বৰ বছৰ 1972',
    c='Meghalaya became a full state on 21 January 1972',
    ca='1972 চনৰ 21 জানুৱাৰীত মেঘালয় পূৰ্ণ ৰাজ্য হয়',
    t='Meghalaya', u='https://en.wikipedia.org/wiki/Meghalaya',
    q='before_was = Part of Undivided Assam | formation_date4 = 21 January 1972')

ROWS[34] = dict(
    f='Pragjyotishpura, the ancient capital name of Kamarupa, is identified with the area of present-day Guwahati, and the ruins near the city are labelled as those of Pragjyotishpura',
    fa='কমৰূপৰ প্ৰাচীন ৰাজধানীৰ নাম প্ৰাগজ্যোতিষপুৰ বৰ্তমান গুৱাহাটী অঞ্চলৰ সৈতে চিনাক্ত কৰা হয়, আৰু নগৰৰ ওচৰৰ ভগ্নাৱশেষ প্ৰাগজ্যোতিষপুৰৰ বুলি লিখা আছে',
    w='Sivasagar, Jorhat and Dibrugarh are Ahom capitals and towns of the eastern valley, so none of them is the ancient Pragjyotishpura',
    wa='শিৱসাগৰ, যোৰহাট আৰু ডিব্ৰুগড় আহোম ৰাজধানী আৰু পূব উপত্যকাৰ নগৰ, গতিকে এইবোৰৰ কোনোটোৱেই প্ৰাচীন প্ৰাগজ্যোতিষপুৰ নহয়',
    c='Pragjyotishpura is identified with present-day Guwahati',
    ca='প্ৰাগজ্যোতিষপুৰ বৰ্তমান গুৱাহাটীৰ সৈতে চিনাক্ত কৰা হয়',
    t='Pragjyotishpura', u='https://en.wikipedia.org/wiki/Pragjyotishpura',
    q='Ruins of Pragjyotishpura (Guwahati), Kamarupa')

ROWS[35] = dict(
    f='Naraka and his son Bhagadatta, the mythical kings of Pragjyotisha, are mentioned in the Mahabharata and the Ramayana, and the epic carries the first mention of the kingdom',
    fa='প্ৰাগজ্যোতিষৰ পৌৰাণিক ৰজা নৰক আৰু তেওঁৰ পুত্ৰ ভগদত্তৰ উল্লেখ মহাভাৰত আৰু ৰামায়ণত আছে, আৰু ৰাজ্যখনৰ প্ৰথম উল্লেখ এই মহাকাব্যতে পোৱা যায়',
    w='The Iliad, the Aeneid and the Shahnama are Greek, Latin and Persian epics with no Assam material, so none of them carries Naraka and Bhagadatta',
    wa='ইলিয়াড, এনিড আৰু শাহনামা গ্ৰীক, লেটিন আৰু পাৰ্চী মহাকাব্য, তাত অসমৰ কথা নাই, গতিকে নাৰায়ণ-ভগদত্তৰ উল্লেখ এইবোৰত নাই',
    c='Naraka and Bhagadatta of ancient Assam are mentioned in the Mahabharata',
    ca='প্ৰাচীন অসমৰ নৰক আৰু ভগদত্তৰ উল্লেখ মহাভাৰতত আছে',
    t='Narakasura', u='https://en.wikipedia.org/wiki/Narakasura',
    q='Pragjyotisha and Pragjyotishapura ... are mentioned for the first time in the Mahabharata and the Ramayana in connection with the mythical kings Naraka, his son Bhagadatta')

ROWS[36] = dict(
    f='Bhagadatta of Pragjyotisha fought for the Kauravas in the Kurukshetra war, riding his elephant Supratika, and he was succeeded by his son Vajradatta',
    fa='প্ৰাগজ্যোতিষৰ ভগদত্তে সুপ্ৰতীক হাতীৰ পিঠিত উঠি কুৰুক্ষেত্ৰ যুদ্ধত কৌৰৱৰ পক্ষে যুঁজিছিল, আৰু তেওঁৰ পিছত পুত্ৰ বজ্ৰদত্তে ৰাজত্ব কৰে',
    w='The Pandava side was led by the five brothers, the Greek side has no place in the epic and the option of taking no part contradicts the record, so the Kauravas are the side',
    wa='পাণ্ডৱ পক্ষৰ নেতৃত্ব পাঁচ ভাইৰ, গ্ৰীক পক্ষৰ মহাকাব্যত কোনো স্থান নাই আৰু অংশ নোলোৱাৰ কথা অভিলেখৰ বিৰোধী, গতিকে পক্ষ কৌৰৱ',
    c='Bhagadatta fought on the Kaurava side in the Kurukshetra war',
    ca='ভগদত্তে কুৰুক্ষেত্ৰ যুদ্ধত কৌৰৱৰ পক্ষে যুঁজিছিল',
    t='Bhagadatta', u='https://en.wikipedia.org/wiki/Bhagadatta',
    q='Riding on his elephant Supratika, he fought for the Kauravas in the Kurukshetra War.')

ROWS[37] = dict(
    f='The Madan Kamdev remains are an archaeological site at Baihata Chariali in the Kamrup region, and the page describes them as a site of the Kamrup kingdom',
    fa='মদন কামদেৱৰ ভগ্নাৱশেষ কমৰূপ অঞ্চলৰ বৈহাটা চৰিয়ালিৰ এটা প্ৰত্নতাত্ত্বিক স্থান, আৰু পৃষ্ঠাখনে ইয়াক কমৰূপ ৰাজ্যৰ স্থান বুলি বৰ্ণনা কৰে',
    w='Karimganj, Tinsukia and Sivasagar lie in the Barak valley and upper Assam, so none of them is the district of the site',
    wa='কৰিমগঞ্জ, তিনিচুকীয়া আৰু শিৱসাগৰ বৰাক উপত্যকা আৰু ওপৰ অসমত, গতিকে এইবোৰৰ কোনোটোৱেই স্থানটোৰ জিলা নহয়',
    c='the Madan Kamdev remains are in Kamrup, near Baihata Chariali',
    ca='মদন কামদেৱৰ ভগ্নাৱশেষ কমৰূপত, বৈহাটা চৰিয়ালিৰ ওচৰত',
    t='Madan Kamdev', u='https://en.wikipedia.org/wiki/Madan_Kamdev',
    q='location = Baihata Chariali | region = Kamrup | part_of = Kamrup Kingdom')

ROWS[38] = dict(
    f='The Kamakhya temple stands on Nilachal Hill at Guwahati, which is why the hill and the shrine are named together in every account of the temple',
    fa='কামাখ্যা মন্দিৰ গুৱাহাটীৰ নীলাচল পাহাৰত, সেই কাৰণেই মন্দিৰৰ প্ৰতিটো বিৱৰণত পাহাৰ আৰু মন্দিৰ একেলগে উল্লেখ হয়',
    w='Sandhyachal, Chitrakoot and the Navagraha hill are separate hills, and the temple is recorded on Nilachal alone',
    wa='সন্ধ্যাচল, চিত্ৰকূট আৰু নৱগ্ৰহ পাহাৰ পৃথক পাহাৰ, আৰু মন্দিৰ কেৱল নীলাচলত থকা বুলি অভিলেখ আছে',
    c='the Kamakhya temple is on Nilachal Hill',
    ca='কামাখ্যা মন্দিৰ নীলাচল পাহাৰত',
    t='Kamakhya Temple', u='https://en.wikipedia.org/wiki/Kamakhya_Temple',
    q='location = Nilachal Hill, Guwahati | deity = Kamakhya | festival = Ambubachi Mela')

ROWS[39] = dict(
    f='The Ambubachi Mela is the annual gathering held at the Kamakhya temple in Guwahati, and the temple page lists it as the festival of the shrine',
    fa='অম্বুবাচী মেলা গুৱাহাটীৰ কামাখ্যা মন্দিৰত প্ৰতি বছৰে অনুষ্ঠিত হয়, আৰু মন্দিৰৰ পৃষ্ঠাত ইয়াক মন্দিৰৰ উৎসৱ বুলি লিখা আছে',
    w='The Siva Dol of Sivasagar, the Hayagriva Madhava temple of Hajo and the Umananda temple have their own festivals, so the Ambubachi Mela is not theirs',
    wa='শিৱসাগৰৰ শিৱদ’ল, হাজোৰ হয়গ্ৰীৱ মাধৱ আৰু উমানন্দ মন্দিৰৰ নিজৰ উৎসৱ আছে, গতিকে অম্বুবাচী মেলা সেইবোৰৰ নহয়',
    c='the Ambubachi Mela is held at the Kamakhya temple',
    ca='অম্বুবাচী মেলা কামাখ্যা মন্দিৰত অনুষ্ঠিত হয়',
    t='Ambubachi Mela', u='https://en.wikipedia.org/wiki/Ambubachi_Mela',
    q='Annual Hindu mela (gathering) held at Kamakhya Temple in Guwahati, Assam')

ROWS[40] = dict(
    f='Sulikphaa bore the name Lora Raja Ratnadhwaj Singha, and the page records Lora Raja in his full name line, so the epithet belongs to him alone',
    fa='সুলিকফাৰ নাম আছিল লৰা ৰজা ৰত্নধ্বজ সিংহ, আৰু পৃষ্ঠাখনে তেওঁৰ পূৰ্ণ নামৰ শাৰীত লৰা ৰজা লিখিছে, গতিকে উপাধিটো কেৱল তেওঁৰ',
    w='Rudra Singha, Pratap Singha and Suhungmung ruled at other times and carry other epithets, so none of them is Lora Raja',
    wa='ৰুদ্ৰ সিংহ, প্ৰতাপ সিংহ আৰু সুহুংমুং অন্য সময়ৰ ৰজা আৰু তেওঁলোকৰ অন্য উপাধি, গতিকে তেওঁলোকৰ কোনেও লৰা ৰজা নহয়',
    c='Lora Raja was the name of Sulikphaa, that is Ratnadhwaj Singha',
    ca='লৰা ৰজা সুলিকফাৰ, অৰ্থাৎ ৰত্নধ্বজ সিংহৰ নাম',
    t='Sulikpha', u='https://en.wikipedia.org/wiki/Sulikpha',
    q='full_name = Lora Raja Ratnadhwaj Singha')

ROWS[41] = dict(
    f='Gadadhar Singha belonged to the Tungkhungia house, the branch recorded in his own infobox as his house, and that house gave the Ahom kingdom its later kings',
    fa='গদাধৰ সিংহ টুংখুংগীয়া বংশৰ, তেওঁৰ তথ্যপেটিত তেওঁৰ ৰাজবংশ এইদৰেই লিখা আছে, আৰু সেই বংশই পিছৰ আহোম ৰজাসকল দিছিল',
    w='The Koch, Chutia and Mughal houses are other dynasties of the region, so none of them is the clan of Gadadhar Singha',
    wa='কছ, চুতীয়া আৰু মোগল বংশ এই অঞ্চলৰ অন্য ৰাজবংশ, গতিকে এইবোৰৰ কোনোটোৱেই গদাধৰ সিংহৰ বংশ নহয়',
    c='Gadadhar Singha belonged to the Tungkhungia clan',
    ca='গদাধৰ সিংহ টুংখুংগীয়া বংশৰ আছিল',
    t='Gadadhar Singha', u='https://en.wikipedia.org/wiki/Gadadhar_Singha',
    q='house = Tungkhungia')

ROWS[42] = dict(
    f='The Tungkhungia line of Ahom kings begins with Gadadhar Singha, whose reign from 1681 to 1696 opens the house that the Tungkhungia page sets out',
    fa='আহোম ৰজাসকলৰ টুংখুংগীয়া শাৰী গদাধৰ সিংহৰ পৰা আৰম্ভ হয়, 1681 ৰ পৰা 1696 লৈ তেওঁৰ ৰাজত্বই সেই বংশ আৰম্ভ কৰে যি টুংখুংগীয়া পৃষ্ঠাত সজাই দিয়া আছে',
    w='Pratap Singha and Rudra Singha belong to other branches and Sukapha founded the dynasty itself, so the founder of this house is Gadadhar Singha',
    wa='প্ৰতাপ সিংহ আৰু ৰুদ্ৰ সিংহ অন্য শাখাৰ আৰু সুকাফাই ৰাজবংশই প্ৰতিষ্ঠা কৰিছিল, গতিকে এই বংশৰ প্ৰতিষ্ঠাপক গদাধৰ সিংহ',
    c='the Tungkhungia dynasty of Ahom kings was founded by Gadadhar Singha',
    ca='আহোম ৰজাসকলৰ টুংখুংগীয়া বংশ গদাধৰ সিংহই প্ৰতিষ্ঠা কৰে',
    t='Tungkhungia Ahom kings', u='https://en.wikipedia.org/wiki/Tungkhungia_Ahom_kings',
    q='GS = Gadadhar Singha (1681–1696)')

ROWS[43] = dict(
    f='Sudangpha, who ruled from 1397 to 1407, is the king the chronicles call Bamuni Konwar, because he was born in a Brahmin household and brought up there before he came to the throne',
    fa='1397 ৰ পৰা 1407 লৈ ৰাজত্ব কৰা সুদাংফাকেই বুৰঞ্জীয়ে বামুণী কোঁৱৰ বোলে, কাৰণ তেওঁ ব্ৰাহ্মণ পৰিয়ালত জন্ম গ্ৰহণ কৰি তাতেই ডাঙৰ-দীঘল হৈছিল',
    w='Lora Raja is Sulikphaa, Dihingia Raja is Suhungmung and Tipam Raja is Suklenmung, so the epithet Bamuni Konwar belongs to Sudangpha',
    wa='লৰা ৰজা সুলিকফা, দিহিংগীয়া ৰজা সুহুংমুং আৰু টিপাম ৰজা সুকলেংমুং, গতিকে বামুণী কোঁৱৰ উপাধি সুদাংফাৰ',
    c='Bamuni Konwar is the name of the Ahom king Sudangpha',
    ca='বামুণী কোঁৱৰ আহোম ৰজা সুদাংফাৰ নাম',
    t='Ahom dynasty', u='https://en.wikipedia.org/wiki/Ahom_dynasty',
    q='Sudangpha (Bamuni Konwar) (1397–1407)')

ROWS[44] = dict(
    f='Captain Welsh led the British contingent sent to Assam, and after the expulsion of the Barkandazes from Guwahati his troops turned on the Moamoria rebels and captured Rangpur in March 1794',
    fa='কেপ্তেইন ৱেলছে অসমলৈ পঠিওৱা ব্ৰিটিছ সৈন্যদলৰ নেতৃত্ব দিছিল, গুৱাহাটীৰ পৰা বৰকন্দাজসকলক খেদি পঠিওৱাৰ পিছত তেওঁৰ সৈন্যই মোৱামৰীয়া বিদ্ৰোহীসকলৰ বিৰুদ্ধে অভিযান চলাই 1794 চনৰ মাৰ্চত ৰংপুৰ দখল কৰে',
    w='David Scott was a British officer of a later decade, Raja Ram Singh a Mughal commander of 1671 and Mir Jumla a Mughal general of 1662, so none of them suppressed the Moamoria rising',
    wa='ডেভিড স্কট পিছৰ দশকৰ ব্ৰিটিছ বিষয়া, ৰজা ৰাম সিং 1671 চনৰ মোগল সেনাপতি আৰু মীৰ জুমলা 1662 চনৰ মোগল সেনাপতি, গতিকে তেওঁলোকৰ কোনেও মোৱামৰীয়া বিদ্ৰোহ দমন কৰা নাই',
    c='Captain Welsh suppressed the first phase of the Moamoria rebellion',
    ca='কেপ্তেইন ৱেলছে মোৱামৰীয়া বিদ্ৰোহৰ প্ৰথম পৰ্যায় দমন কৰে',
    t='Moamoria rebellions', u='https://en.wikipedia.org/wiki/Moamoria_rebellions',
    q='Captain Welsh captured Rangpur in March 1794 ... they directed their operation towards the Moamoria rebels')

ROWS[45] = dict(
    f='Captain Welsh reached Assam in November 1792 and met Gaurinath Singha on the way to Guwahati, so the British expedition belongs to the reign of that king',
    fa='কেপ্তেইন ৱেলছ 1792 চনৰ নৱেম্বৰত অসমত উপস্থিত হয় আৰু গুৱাহাটীলৈ যোৱাৰ পথত গৌৰীনাথ সিংহৰ লগত সাক্ষাৎ কৰে, গতিকে ব্ৰিটিছ অভিযান সেই ৰজাৰ ৰাজত্বকালৰ',
    w='Sukapha, Siva Singha and Rudra Singha ruled in other centuries, so none of them was on the throne when Welsh arrived',
    wa='সুকাফা, শিৱ সিংহ আৰু ৰুদ্ৰ সিংহ অন্য শতিকাৰ, গতিকে ৱেলছ অহাৰ সময়ত তেওঁলোকৰ কোনেও সিংহাসনত নাছিল',
    c='Captain Welsh was sent to Assam during the reign of Gaurinath Singha',
    ca='গৌৰীনাথ সিংহৰ ৰাজত্বকালত কেপ্তেইন ৱেলছক অসমলৈ পঠিওৱা হয়',
    t='Ahom kingdom', u='https://en.wikipedia.org/wiki/Ahom_kingdom',
    q='360 sepoys led by Captain Welsh sailed to Guwahati from Krishnanaryan on 16 November 1792, meeting Gaurinath Singha along the way')

ROWS[46] = dict(
    f='The Moamoria rebels were the adherents of the Vaishnavite Mayamara Satra, and the rising began as a power struggle between that satra and the Ahom king',
    fa='মোৱামৰীয়া বিদ্ৰোহীসকল বৈষ্ণৱ মায়ামৰা সত্ৰৰ অনুগামী আছিল, আৰু বিদ্ৰোহখন সেই সত্ৰ আৰু আহোম ৰজাৰ মাজৰ ক্ষমতা-সংঘৰ্ষ হিচাপে আৰম্ভ হয়',
    w='Kamalabari, Auniati and Dakhinpat are other Vaishnavite satras of Majuli whose disciples did not lead this rising, so the Mayamara satra is the one meant',
    wa='কমলাবাৰী, আউনীআটী আৰু দক্ষিণপাট মাজুলীৰ অন্য বৈষ্ণৱ সত্ৰ, তেওঁলোকৰ শিষ্যই এই বিদ্ৰোহৰ নেতৃত্ব দিয়া নাই, গতিকে মায়ামৰা সত্ৰই ইয়াত বুজোৱা হৈছে',
    c='the Moamoria rebels followed the Mayamara satra',
    ca='মোৱামৰীয়া বিদ্ৰোহীসকলে মায়ামৰা সত্ৰ অনুসৰণ কৰিছিল',
    t='Moamoria rebellions', u='https://en.wikipedia.org/wiki/Moamoria_rebellions',
    q='the adherents of the Vaishnavite Mayamara Satra')

ROWS[47] = dict(
    f='Shillong became the headquarters of Assam in 1874, when the province was made a chief commissioner province and the new administration chose the hill station',
    fa='1874 চনত শ্বিলং অসমৰ সদৰ হয়, যেতিয়া অসমক মুখ্য আয়ুক্তৰ প্ৰদেশ কৰা হয় আৰু নতুন শাসনে পাহাৰীয়া নগৰখন বাছনি কৰে',
    w='1826 is the year of the Treaty of Yandabo, 1858 the year of the Sepoy revolt and 1905 the year of the partition of Bengal, so the capital moved in 1874',
    wa='1826 য়াণ্ডাবু সন্ধিৰ, 1858 চিপাহী বিদ্ৰোহৰ আৰু 1905 বংগ বিভাজনৰ বছৰ, গতিকে ৰাজধানী 1874 চনত যায়',
    c='Shillong became the capital of Assam in 1874',
    ca='1874 চনত শ্বিলং অসমৰ ৰাজধানী হয়',
    t='Shillong', u='https://en.wikipedia.org/wiki/Shillong',
    q='In 1874, with the formation of Assam as the Chief Commissioner\'s Province, Shillong was chosen as the headquarters of the new administration')

ROWS[48] = dict(
    f='When Meghalaya became a state on 21 January 1972, Shillong passed to it and Assam moved its capital to Dispur in Guwahati, so the new capital dates from 1972',
    fa='1972 চনৰ 21 জানুৱাৰীত মেঘালয় ৰাজ্য হোৱাৰ লগে লগে শ্বিলং মেঘালয়লৈ যায় আৰু অসমে ৰাজধানী গুৱাহাটীৰ দিছপুৰলৈ লৈ যায়, গতিকে নতুন ৰাজধানী 1972 চনৰ',
    w='1963 is the year of Nagaland, 1985 the year of the Assam Accord and 1947 the year of Independence, so none of them is the year Dispur became the capital',
    wa='1963 নাগালেণ্ডৰ, 1985 অসম চুক্তিৰ আৰু 1947 স্বাধীনতাৰ বছৰ, গতিকে দিছপুৰ ৰাজধানী হোৱা বছৰ এইবোৰৰ কোনোটো নহয়',
    c='Dispur became the capital of Assam in 1972',
    ca='1972 চনত দিছপুৰ অসমৰ ৰাজধানী হয়',
    t='Shillong', u='https://en.wikipedia.org/wiki/Shillong',
    q='Meghalaya on 21 January 1972, when Shillong became the Meghalaya\'s capital, and Assam moved its capital to Dispur in Guwahati')

ROWS[49] = dict(
    f='The Assam Accord was signed in 1985 between the Government of India and the leaders of the Assam Movement, and it closed the agitation that had run since 1979',
    fa='1985 চনত ভাৰত চৰকাৰ আৰু অসম আন্দোলনৰ নেতাসকলৰ মাজত অসম চুক্তি স্বাক্ষৰিত হয়, যিয়ে 1979 চনৰ পৰা চলি অহা আন্দোলনৰ অন্ত পেলায়',
    w='1979 is the year the agitation began, 1991 and 2000 fall after the accord, so none of them is the year of the agreement',
    wa='1979 আন্দোলন আৰম্ভ হোৱা বছৰ, 1991 আৰু 2000 চুক্তিৰ পিছৰ, গতিকে এইবোৰৰ কোনোটোৱেই চুক্তিৰ বছৰ নহয়',
    c='the Assam Accord was signed in 1985',
    ca='1985 চনত অসম চুক্তি স্বাক্ষৰিত হয়',
    t='Assam Accord', u='https://en.wikipedia.org/wiki/Assam_Accord',
    q='1985 agreement between the Indian government and the Assam Movement')

ROWS[50] = dict(
    f='The Assam Movement, also called the Anti-Foreigners Agitation, ran from 1979 to 1985 and demanded that the government detect, disenfranchise and deport illegal aliens',
    fa='অসম আন্দোলন, যাক বিদেশী বিতাড়ন আন্দোলন বুলিও কোৱা হয়, 1979 ৰ পৰা 1985 লৈ চলে আৰু চৰকাৰে অবৈধ অনুপ্ৰৱেশকাৰীক চিনাক্ত কৰি ভোটাধিকাৰৰ পৰা বঞ্চিত কৰি বিতাড়ন কৰাৰ দাবী জনায়',
    w='1962 is the year of the Chinese war, 1985 the year the movement ended and 1947 the year of Independence, so the agitation began in 1979',
    wa='1962 চীন যুদ্ধৰ বছৰ, 1985 আন্দোলন শেষ হোৱা বছৰ আৰু 1947 স্বাধীনতাৰ, গতিকে আন্দোলন 1979 চনত আৰম্ভ হয়',
    c='the Assam Movement began in 1979',
    ca='অসম আন্দোলন 1979 চনত আৰম্ভ হয়',
    t='Assam Movement', u='https://en.wikipedia.org/wiki/Assam_Movement',
    q='was a popular uprising in Assam, India, from 1979 to 1985')

ROWS[51] = dict(
    f='Prafulla Kumar Mahanta was named president of the All Assam Students Union in 1979, and he led the agitation that the union ran against illegal immigration until 1985',
    fa='প্ৰফুল্ল কুমাৰ মহন্ত 1979 চনত সৰ্ব অসম ছাত্ৰ সন্থাৰ সভাপতি হয়, আৰু 1985 লৈকে সংগঠনে চলোৱা অবৈধ অনুপ্ৰৱেশৰ বিৰুদ্ধে আন্দোলনৰ নেতৃত্ব দিয়ে',
    w='Tarun Gogoi and Bishnuram Medhi were Congress chief ministers of later and earlier years and Gopinath Bordoloi was the first chief minister, so none of them was AASU president in 1985',
    wa='তৰুণ গগৈ আৰু বিশ্বনাথ মেধি ক্ৰমে পিছৰ আৰু আগৰ কংগ্ৰেছ মুখ্যমন্ত্ৰী আৰু গোপীনাথ বৰদলৈ প্ৰথম মুখ্যমন্ত্ৰী, গতিকে তেওঁলোকৰ কোনেও 1985 চনত সৰ্ব অসম ছাত্ৰ সন্থাৰ সভাপতি নাছিল',
    c='Prafulla Kumar Mahanta was the AASU president at the time of the Assam Accord',
    ca='অসম চুক্তিৰ সময়ত সৰ্ব অসম ছাত্ৰ সন্থাৰ সভাপতি আছিল প্ৰফুল্ল কুমাৰ মহন্ত',
    t='Prafulla Kumar Mahanta', u='https://en.wikipedia.org/wiki/Prafulla_Kumar_Mahanta',
    q='in 1979 he was named the president of the All Assam Students\' Union (AASU) ... agitation ... that lasted until 1985')

ROWS[52] = dict(
    f='Mizoram was separated from Assam and became a union territory in 1972, the same reorganisation that made Meghalaya a state, and it became a full state only in 1987',
    fa='মিজোৰাম অসমৰ পৰা পৃথক হৈ 1972 চনত কেন্দ্ৰীয় শাসিত অঞ্চল হয়, সেই একেই পুনৰ্গঠনত মেঘালয় ৰাজ্য হয়, আৰু মিজোৰাম 1987 চনতহে পূৰ্ণ ৰাজ্য হয়',
    w='1986 is the year of the Mizo accord, 1963 the year of Nagaland and 1947 the year of Independence, so the union territory dates from 1972',
    wa='1986 মিজো চুক্তিৰ বছৰ, 1963 নাগালেণ্ডৰ আৰু 1947 স্বাধীনতাৰ, গতিকে কেন্দ্ৰীয় শাসিত অঞ্চল 1972 চনৰ',
    c='Mizoram became a union territory in 1972',
    ca='1972 চনত মিজোৰাম কেন্দ্ৰীয় শাসিত অঞ্চল হয়',
    t='Mizoram', u='https://en.wikipedia.org/wiki/Mizoram',
    q='Mizoram became a union territory in 1972 ... paved the way for statehood on 20 February 1987')

ROWS[53] = dict(
    f='Arunachal Pradesh was known as the North-East Frontier Agency, NEFA, before it became a union territory in 1972 and a state in 1987',
    fa='অৰুণাচল প্ৰদেশ 1972 চনত কেন্দ্ৰীয় শাসিত অঞ্চল আৰু 1987 চনত ৰাজ্য হোৱাৰ আগতে উত্তৰ-পূব সীমান্ত সংস্থা, অৰ্থাৎ নেফা নামেৰে জনাজাত আছিল',
    w='Eastern Bengal and Assam was a province of 1905, the Lushai Hills are in Mizoram and the Cachar plains are in the Barak valley, so none of them is the old name of Arunachal',
    wa='পূব বংগ আৰু অসম 1905 চনৰ প্ৰদেশ, লুশাই পাহাৰ মিজোৰামত আৰু কাছাৰ সমতল বৰাক উপত্যকাত, গতিকে এইবোৰৰ কোনোটোৱেই অৰুণাচলৰ পুৰণি নাম নহয়',
    c='Arunachal Pradesh was known as the North-East Frontier Agency before 1972',
    ca='1972 চনৰ আগতে অৰুণাচল প্ৰদেশ উত্তৰ-পূব সীমান্ত সংস্থা নামেৰে জনাজাত আছিল',
    t='North-East Frontier Agency', u='https://en.wikipedia.org/wiki/North-East_Frontier_Agency',
    q='Former political division of India (1914–1972) ... North-East Frontier Tracts / NEFA')

ROWS[54] = dict(
    f='Sir Muhammad Saadulla was the first Prime Minister of Assam under the Government of India Act of 1935, holding the office from 1937 to 1946',
    fa='ছাৰ মহম্মদ সাদুল্লা 1935 চনৰ ভাৰত শাসন আইনৰ অধীনত অসমৰ প্ৰথম প্ৰধানমন্ত্ৰী, 1937 ৰ পৰা 1946 লৈ সেই পদত থাকে',
    w='Gopinath Bordoloi became chief minister in 1946, Bishnuram Medhi succeeded him and Bimala Prasad Chaliha came later, so none of them was the first prime minister of 1937',
    wa='গোপীনাথ বৰদলৈ 1946 চনত মুখ্যমন্ত্ৰী হয়, বিশ্বনাথ মেধি তেওঁৰ উত্তৰাধিকাৰী আৰু বিৰলা প্ৰসাদ চলিহা পিছত আহে, গতিকে তেওঁলোকৰ কোনেও 1937 চনৰ প্ৰথম প্ৰধানমন্ত্ৰী নহয়',
    c='Sir Muhammad Saadulla was the first Prime Minister of Assam under the Act of 1935',
    ca='1935 চনৰ আইনৰ অধীনত অসমৰ প্ৰথম প্ৰধানমন্ত্ৰী আছিল ছাৰ মহম্মদ সাদুল্লা',
    t='Muhammed Saadulah', u='https://en.wikipedia.org/wiki/Muhammed_Saadulah',
    q='Prime Minister of Assam from 1937 to 1946')

ROWS[55] = dict(
    f='Sylhet was transferred from Assam to East Pakistan after the Sylhet referendum of 1947, in which the district voted to join East Bengal, and only the Karimganj subdivision stayed in India',
    fa='1947 চনৰ ছিলেট গণভোটৰ পিছত ছিলেট অসমৰ পৰা পূব পাকিস্তানলৈ যায়, যত জিলাখনে পূব বংগত যোগ দিবলৈ ভোট দিয়ে, আৰু কেৱল কৰিমগঞ্জ মহকুমা ভাৰতত থাকে',
    w='The Treaty of Yandabo belongs to 1826, the Assam Accord to 1985 and the partition of Bengal to 1905, so none of them is the arrangement that moved Sylhet',
    wa='য়াণ্ডাবু সন্ধি 1826 চনৰ, অসম চুক্তি 1985 চনৰ আৰু বংগ বিভাজন 1905 চনৰ, গতিকে ছিলেট যোৱা ব্যৱস্থা এইবোৰৰ কোনোটো নহয়',
    c='Sylhet went to East Pakistan after the Sylhet referendum of 1947',
    ca='1947 চনৰ ছিলেট গণভোটৰ পিছত ছিলেট পূব পাকিস্তানলৈ যায়',
    t='1947 Sylhet referendum', u='https://en.wikipedia.org/wiki/1947_Sylhet_referendum',
    q='District of Sylhet, Assam Province ... date = 6 July 1947 ... the rest of Sylhet District joins the Pakistan')

ROWS[56] = dict(
    f='Fakhruddin Ali Ahmed, born in Delhi to an Assamese family of Guwahati, was President of India from 1974 to 1977, the only person from Assam to hold the office',
    fa='গুৱাহাটীৰ অসমীয়া পৰিয়ালত জন্ম গ্ৰহণ কৰা ফখৰুদ্দিন আলি আহমেদ 1974 ৰ পৰা 1977 লৈ ভাৰতৰ ৰাষ্ট্ৰপতি আছিল, অসমৰ পৰা এই পদত অধিষ্ঠিত একমাত্ৰ ব্যক্তি',
    w='Tarun Gogoi and Bishnuram Medhi were chief ministers of Assam and Gopinath Bordoloi the first chief minister, so none of them became President of India',
    wa='তৰুণ গগৈ আৰু বিশ্বনাথ মেধি অসমৰ মুখ্যমন্ত্ৰী আছিল আৰু গোপীনাথ বৰদলৈ প্ৰথম মুখ্যমন্ত্ৰী, গতিকে তেওঁলোকৰ কোনেও ভাৰতৰ ৰাষ্ট্ৰপতি হোৱা নাই',
    c='Fakhruddin Ali Ahmed was the President of India from Assam',
    ca='ফখৰুদ্দিন আলি আহমেদ অসমৰ পৰা ভাৰতৰ ৰাষ্ট্ৰপতি হৈছিল',
    t='Fakhruddin Ali Ahmed', u='https://en.wikipedia.org/wiki/Fakhruddin_Ali_Ahmed',
    q='President of India from 1974 to 1977')

ROWS[57] = dict(
    f='The Danava dynasty is recorded as the first legendary line of rulers in Pragjyotisha, and the page marks its status as legendary rather than historical',
    fa='দানৱ বংশ প্ৰাগজ্যোতিষৰ প্ৰথম পৌৰাণিক ৰাজশাৰী হিচাপে লিখা আছে, আৰু পৃষ্ঠাখনে ইয়াৰ স্থিতি ঐতিহাসিক নহয়, পৌৰাণিক বুলি দেখুৱায়',
    w='The Mlechchha, Pala and Varman dynasties are historical lines that came later, so none of them is the earliest legendary line of Pragjyotisha',
    wa='ম্লেচ্ছ, পাল আৰু বৰ্মন ৰাজবংশ পিছত অহা ঐতিহাসিক শাৰী, গতিকে এইবোৰৰ কোনোটোৱেই প্ৰাগজ্যোতিষৰ প্ৰাচীনতম পৌৰাণিক শাৰী নহয়',
    c='the Danava dynasty is the earliest legendary ruling line of Pragjyotisha',
    ca='দানৱ বংশ প্ৰাগজ্যোতিষৰ প্ৰাচীনতম পৌৰাণিক ৰাজশাৰী',
    t='Danava dynasty', u='https://en.wikipedia.org/wiki/Danava_dynasty',
    q='The Danava dynasty was the first legendary line of rulers in Pragjyotisha ... status = Legendary')

ROWS[58] = dict(
    f='Mahiranga Danava is named as the first king of the legendary Danava line of Pragjyotisha, and the page carries him in the leader line of that dynasty',
    fa='মহিৰঙ্গ দানৱক প্ৰাগজ্যোতিষৰ পৌৰাণিক দানৱ শাৰীৰ প্ৰথম ৰজা বুলি লিখা আছে, আৰু পৃষ্ঠাখনে তেওঁক সেই বংশৰ নেতাৰ শাৰীত ৰাখিছে',
    w='Bhagadatta belongs to the later Bhauma line, Narakasura founded that line and Banasura is a different asura king, so the first Danava king is Mahiranga',
    wa='ভগদত্ত পিছৰ ভৌম শাৰীৰ, নৰকাসুৰে সেই শাৰী প্ৰতিষ্ঠা কৰে আৰু বাণাসুৰ অন্য এজন অসুৰ ৰজা, গতিকে প্ৰথম দানৱ ৰজা মহিৰঙ্গ',
    c='Mahiranga Danava was the first king of the Danava dynasty',
    ca='মহিৰঙ্গ দানৱ দানৱ বংশৰ প্ৰথম ৰজা আছিল',
    t='Danava dynasty', u='https://en.wikipedia.org/wiki/Danava_dynasty',
    q='leader1 = Mahiranga')

ROWS[59] = dict(
    f='Narakasura, also called Naraka, is recorded as the founding ruler of the legendary Bhauma dynasty of Pragjyotisha, and the dynasty is named after him in the page',
    fa='নৰকাসুৰ, যাক নৰক বুলিও কোৱা হয়, প্ৰাগজ্যোতিষৰ পৌৰাণিক ভৌম বংশৰ প্ৰতিষ্ঠাপক ৰজা বুলি লিখা আছে, আৰু পৃষ্ঠাত বংশটো তেওঁৰ নামেৰেই পৰিচিত',
    w='Bhagadatta is his son, Mahiranga belongs to the earlier Danava line and Ghatakasura is another asura figure, so the founder of the Bhauma line is Naraka',
    wa='ভগদত্ত তেওঁৰ পুত্ৰ, মহিৰঙ্গ আগৰ দানৱ শাৰীৰ আৰু ঘটকাসুৰ অন্য এজন অসুৰ, গতিকে ভৌম শাৰীৰ প্ৰতিষ্ঠাপক নৰক',
    c='Narakasura founded the Bhauma dynasty of ancient Kamarupa',
    ca='প্ৰাচীন কমৰূপৰ ভৌম বংশ নৰকাসুৰে প্ৰতিষ্ঠা কৰে',
    t='Narakasura', u='https://en.wikipedia.org/wiki/Narakasura',
    q='the legendary progenitor of all three dynasties of Pragjyotisha-Kamarupa, and the founding ruler of the legendary Bhauma dynasty of Pragjyotisha')

ROWS[60] = dict(
    f='Bhagadatta is recorded as the son of Narakasura, and the page lists him in the children line of Naraka before his own son Vajradatta succeeded him',
    fa='ভগদত্তক নৰকাসুৰৰ পুত্ৰ বুলি লিখা আছে, আৰু পৃষ্ঠাখনে তেওঁক নৰকৰ সন্তানৰ শাৰীত ৰাখিছে, তেওঁৰ পিছত পুত্ৰ বজ্ৰদত্তে ৰাজত্ব কৰে',
    w='Pushpadatta, Mahabhaga and Vajradatta are other names of the line, with Vajradatta the son of Bhagadatta himself, so the son of Naraka is Bhagadatta',
    wa='পুষ্পদত্ত, মহাভাগ আৰু বজ্ৰদত্ত এই শাৰীৰ অন্য নাম, বজ্ৰদত্ত নিজে ভগদত্তৰ পুত্ৰ, গতিকে নৰকৰ পুত্ৰ ভগদত্ত',
    c='Bhagadatta was the son of Narakasura who fought in the Mahabharata war',
    ca='মহাভাৰত যুদ্ধত যুঁজা নৰকাসুৰৰ পুত্ৰ আছিল ভগদত্ত',
    t='Narakasura', u='https://en.wikipedia.org/wiki/Narakasura',
    q='children = Bhagadatta (son)')

ROWS[61] = dict(
    f='Bhaskaravarman of the Varman dynasty was the contemporary and ally of Emperor Harshavardhana, and the page records the alliance that the two kings formed after Shashanka killed Harsha brother',
    fa='বৰ্মন বংশৰ ভাস্কৰবৰ্মন সম্ৰাট হৰ্ষবৰ্ধনৰ সমসাময়িক আৰু মিত্ৰ আছিল, শশাঙ্কই হৰ্ষৰ ভাতৃক হত্যা কৰাৰ পিছত দুয়ো ৰজাই যি মিত্ৰতা গঢ়ে, পৃষ্ঠাখনে সেয়া লিপিবদ্ধ কৰিছে',
    w='Pushyavarman founded the line, Susthitavarman and Sthitavarman ruled before Bhaskaravarman, so none of them is the king tied to Harsha',
    wa='পুষ্যমিত্ৰই শাৰী প্ৰতিষ্ঠা কৰে, সুস্থিতবৰ্মন আৰু স্থিতবৰ্মন ভাস্কৰবৰ্মনৰ আগতে ৰাজত্ব কৰে, গতিকে তেওঁলোকৰ কোনেও হৰ্ষৰ লগত জড়িত ৰজা নহয়',
    c='Bhaskaravarman was the contemporary and ally of Harshavardhana',
    ca='ভাস্কৰবৰ্মন হৰ্ষবৰ্ধনৰ সমসাময়িক আৰু মিত্ৰ আছিল',
    t='Bhaskaravarman', u='https://en.wikipedia.org/wiki/Bhaskaravarman',
    q='After Shashanka killed Harshavardhana\'s brother and successor, Rajyavardhana, Bhaskaravarman sent ... Alliance with Harsha')

ROWS[62] = dict(
    f='The Mlechchha dynasty, also called the Salastambha line, followed the Varman dynasty in Kamarupa, and its own page carries the Varman dynasty as the power it replaced',
    fa='ম্লেচ্ছ বংশ, যাক শালস্তম্ভ শাৰীও বোলা হয়, কমৰূপত বৰ্মন বংশৰ পিছত আহে, আৰু ইয়াৰ পৃষ্ঠাত বৰ্মন বংশই ইয়াৰ পূৰ্বৱৰ্তী শক্তি বুলি লিখা আছে',
    w='The Pala line came after the Mlechchhas, while the Koch and Kachari kingdoms belong to later medieval Assam, so the dynasty after the Varmans is the Mlechchha',
    wa='পাল শাৰী ম্লেচ্ছসকলৰ পিছত আহে, আনহাতে কছ আৰু কাছাৰী ৰাজ্য পিছৰ মধ্য যুগৰ অসমৰ, গতিকে বৰ্মনসকলৰ পিছৰ বংশ ম্লেচ্ছ',
    c='the Mlechchha dynasty ruled Kamarupa after the Varman dynasty',
    ca='বৰ্মন বংশৰ পিছত কমৰূপত ম্লেচ্ছ বংশে ৰাজত্ব কৰে',
    t='Mlechchha dynasty', u='https://en.wikipedia.org/wiki/Mlechchha_dynasty',
    q='p1 = Varman dynasty | s1 = Pala dynasty (Kamarupa) | year_start = 650 CE')

ROWS[63] = dict(
    f='The Pala dynasty of Kamarupa succeeded the Mlechchha line, and its page carries the Mlechchha dynasty as the power it replaced around the year 900',
    fa='কমৰূপৰ পাল বংশ ম্লেচ্ছ শাৰীৰ পিছত আহে, আৰু ইয়াৰ পৃষ্ঠাত প্ৰায় 900 চনৰ ভিতৰত ম্লেচ্ছ বংশই ইয়াৰ পূৰ্বৱৰ্তী শক্তি বুলি লিখা আছে',
    w='The Varman line came before the Mlechchhas, while the Ahom and Koch dynasties belong to later centuries, so the dynasty after the Mlechchhas is the Pala',
    wa='বৰ্মন শাৰী ম্লেচ্ছসকলৰ আগতে, আনহাতে আহোম আৰু কছ ৰাজবংশ পিছৰ শতিকাৰ, গতিকে ম্লেচ্ছসকলৰ পিছৰ বংশ পাল',
    c='the Pala dynasty succeeded the Mlechchha dynasty in Kamarupa',
    ca='কমৰূপত ম্লেচ্ছ বংশৰ পিছত পাল বংশ আহে',
    t='Pala dynasty (Kamarupa)', u='https://en.wikipedia.org/wiki/Pala_dynasty_%28Kamarupa%29',
    q='p1 = Mlechchha dynasty | year_start = 900 CE')

ROWS[64] = dict(
    f='Lauhitya is the ancient name of the Brahmaputra, and the page that records the name places the river Lohitya beyond Gauhati in the same sense as the Brahmaputra',
    fa='লৌহিত্য ব্ৰহ্মপুত্ৰৰ প্ৰাচীন নাম, আৰু নামটো লিপিবদ্ধ কৰা পৃষ্ঠাই গুৱাহাটীৰ সিপাৰে যি নদী লৌহিত্য বুলি কয়, সেয়া ব্ৰহ্মপুত্ৰই',
    w='The Kosi and Gandak flow in Bihar and the Saryu in Uttar Pradesh, so none of them is the old name of the Brahmaputra in Assam',
    wa='কোশী আৰু গণ্ডক বিহাৰত আৰু সৰযূ উত্তৰ প্ৰদেশত বৈ যায়, গতিকে এইবোৰৰ কোনোটোৱেই অসমত ব্ৰহ্মপুত্ৰৰ পুৰণি নাম নহয়',
    c='the old name of the Brahmaputra in ancient Assam was Lauhitya',
    ca='প্ৰাচীন অসমত ব্ৰহ্মপুত্ৰৰ পুৰণি নাম আছিল লৌহিত্য',
    t='Chandra dynasty', u='https://en.wikipedia.org/wiki/Chandra_dynasty',
    q='his victorious army went beyond the Lohitya (Brahmaputra) river to the north of Gauhati')

ROWS[65] = dict(
    f='In 1206 the Turko-Afghan Bakhtiyar Khalji passed through Kamarupa on his way against Tibet, and the page calls this the first of the Turko-Afghan invasions of the region',
    fa='1206 চনত তুৰ্কো-আফগান বখতিয়াৰ খলজী তিব্বত অভিযানৰ পথত কমৰূপৰ মাজেৰে যায়, আৰু পৃষ্ঠাখনে ইয়াক এই অঞ্চললৈ তুৰ্কো-আফগান আক্ৰমণৰ প্ৰথমটো বুলি কয়',
    w='Qutb-ud-din Aibak stayed in Delhi, Mir Jumla came in 1662 and Iltutmish ruled Bengal after Bakhtiyar, so the leader of the 1206 march was Bakhtiyar Khalji',
    wa='কুতুবউদ্দিন আইবকে দিল্লীত থাকিছিল, মীৰ জুমলা 1662 চনত আহে আৰু ইলতুৎমিশ বখতিয়াৰৰ পিছত বংগ শাসন কৰে, গতিকে 1206 চনৰ অভিযানৰ নেতা বখতিয়াৰ খলজী',
    c='the first Muslim invasion of Kamarupa around 1206 was led by Muhammad bin Bakhtiyar Khalji',
    ca='1206 চনৰ ভিতৰত কমৰূপলৈ প্ৰথম মুছলমান আক্ৰমণৰ নেতৃত্ব দিছিল মহম্মদ বিন বখতিয়াৰ খলজীয়ে',
    t='Kamarupa', u='https://en.wikipedia.org/wiki/Kamarupa',
    q='In 1206 the Turko Afghan Bakhtiyar Khalji passed through Kamarupa against Tibet which ended in disaster, the first of many Turko-Afghan invasions.')

ROWS[66] = dict(
    f='After the decline of the Pala dynasty the Kamata kingdom emerged in western Kamarupa, and the Kamata page carries the Pala dynasty as the power it replaced',
    fa='পাল বংশৰ পতনৰ পিছত পশ্চিম কমৰূপত কমতা ৰাজ্যৰ উদ্ভৱ হয়, আৰু কমতাৰ পৃষ্ঠাত পাল বংশই ইয়াৰ পূৰ্বৱৰ্তী শক্তি বুলি লিখা আছে',
    w='The Chutiya, Ahom and Kachari kingdoms arose in eastern and central Assam, so the kingdom that followed the Palas in the west was Kamata',
    wa='চুতীয়া, আহোম আৰু কাছাৰী ৰাজ্য পূব আৰু মধ্য অসমত গঢ়ি উঠে, গতিকে পশ্চিমত পালসকলৰ পিছত অহা ৰাজ্য কমতা',
    c='the Kamata kingdom emerged in western Kamarupa after the Pala dynasty',
    ca='পাল বংশৰ পিছত পশ্চিম কমৰূপত কমতা ৰাজ্য গঢ়ি উঠে',
    t='Kamata Kingdom', u='https://en.wikipedia.org/wiki/Kamata_Kingdom',
    q='p1 = Pala dynasty (Kamarupa)')

ROWS[67] = dict(
    f='The Koch dynasty was established by Biswa Singha, whose reign began in 1515 and whose line then ruled the Kamata country from Koch Bihar and Koch Hajo',
    fa='কছ ৰাজবংশ বিশ্ব সিংহই প্ৰতিষ্ঠা কৰে, তেওঁৰ ৰাজত্ব 1515 চনত আৰম্ভ হয় আৰু তাৰ পিছত তেওঁৰ বংশই কছ বিহাৰ আৰু কছ হাজোৰ পৰা কমতা দেশ শাসন কৰে',
    w='Parikshit Narayan and Naranarayan were later Koch rulers, and Chilarai was the general and brother of Naranarayan, so the founder is Biswa Singha',
    wa='পৰীক্ষিত নাৰায়ণ আৰু নৰনাৰায়ণ পিছৰ কছ ৰজা, আৰু চিলাৰায় নৰনাৰায়ণৰ সেনাপতি আৰু ভাতৃ, গতিকে প্ৰতিষ্ঠাপক বিশ্ব সিংহ',
    c='the Koch kingdom was founded by Biswa Singha',
    ca='কছ ৰাজ্য বিশ্ব সিংহই প্ৰতিষ্ঠা কৰে',
    t='Koch dynasty', u='https://en.wikipedia.org/wiki/Koch_dynasty',
    q='event_start = Established by Biswa Singha | year_start = 1515')

ROWS[68] = dict(
    f='Chilarai was the name taken by Sukladhwaja, the Koch commander-in-chief and brother of Naranarayan, so both names belong to the same man',
    fa='চিলাৰায় আছিল সুক্লধ্বজৰ নাম, যি কছ ৰাজ্যৰ সেনাপতি আৰু নৰনাৰায়ণৰ ভাতৃ, গতিকে দুয়োখন নাম একেজন মানুহৰ',
    w='Biswa Singha founded the dynasty and Naranarayan ruled after him, so neither of those names is the general known as Chilarai',
    wa='বিশ্ব সিংহই বংশ প্ৰতিষ্ঠা কৰে আৰু নৰনাৰায়ণে তেওঁৰ পিছত ৰাজত্ব কৰে, গতিকে সেই নামবোৰৰ কোনোটোৱেই চিলাৰায় বুলি জনাজাত সেনাপতিৰ নহয়',
    c='Chilarai and Sukladhwaj are the same Koch general',
    ca='চিলাৰায় আৰু সুক্লধ্বজ একেই কছ সেনাপতি',
    t='Chilarai', u='https://en.wikipedia.org/wiki/Chilarai',
    q='birth_name = Sukladhwaja | rank = Commander-in-Chief')

ROWS[69] = dict(
    f='The Kamakhya temple was rebuilt in its present form by Naranarayana, the Koch king who ruled from 1540 to 1586, after his father Biswa Singha had the site rediscovered',
    fa='কামাখ্যা মন্দিৰ বৰ্তমান ৰূপত পুনৰ্নিৰ্মাণ কৰে কছ ৰজা নৰনাৰায়ণে, যিয়ে 1540 ৰ পৰা 1586 লৈ ৰাজত্ব কৰিছিল, তেওঁৰ পিতৃ বিশ্ব সিংহই স্থানটো পুনৰ আৱিষ্কাৰ কৰাৰ পিছত',
    w='Biswa Singha rediscovered the site, Chilarai was the general and Parikshit Narayan ruled later, so the rebuilding belongs to Naranarayan',
    wa='বিশ্ব সিংহই স্থানটো পুনৰ আৱিষ্কাৰ কৰে, চিলাৰায় সেনাপতি আছিল আৰু পৰীক্ষিত নাৰায়ণ পিছত ৰাজত্ব কৰে, গতিকে পুনৰ্নিৰ্মাণ নৰনাৰায়ণৰ',
    c='the Kamakhya temple was rebuilt during the reign of the Koch king Naranarayan',
    ca='কছ ৰজা নৰনাৰায়ণৰ ৰাজত্বকালত কামাখ্যা মন্দিৰ পুনৰ্নিৰ্মাণ হয়',
    t='Kamakhya Temple', u='https://en.wikipedia.org/wiki/Kamakhya_Temple',
    q='rebuilt in its present form by his son Naranarayana (1540–86)')

ROWS[70] = dict(
    f='The Chutiya kingdom of Assam lay in the eastern part of the valley around Sadiya, and the page gives Sadhaya or Sadiya as its common name',
    fa='অসমৰ চুতীয়া ৰাজ্য উপত্যকাৰ পূব অংশত, সদিয়াৰ আশে-পাশে আছিল, আৰু পৃষ্ঠাখনে সাধয়া বা সদিয়া ইয়াৰ সাধাৰণ নাম বুলি দিছে',
    w='North Bengal, western Assam and the Barak valley are other regions of the province, so none of them is the seat of the Chutiya kingdom',
    wa='উত্তৰ বংগ, পশ্চিম অসম আৰু বৰাক উপত্যকা প্ৰদেশৰ অন্য অঞ্চল, গতিকে এইবোৰৰ কোনোটোৱেই চুতীয়া ৰাজ্যৰ স্থান নহয়',
    c='the Chutiya kingdom was in eastern Assam around Sadiya',
    ca='চুতীয়া ৰাজ্য পূব অসমত, সদিয়াৰ আশে-পাশে আছিল',
    t='Chutia kingdom', u='https://en.wikipedia.org/wiki/Chutia_kingdom',
    q='common_name = Sadhaya or Sadiya')

ROWS[71] = dict(
    f='The Kachari kingdom of Assam is also called the Dimasa kingdom, and its page carries Dimapur, Maibang and Khaspur as its capitals in turn',
    fa='অসমৰ কাছাৰী ৰাজ্যক দিমাছা ৰাজ্যও বোলা হয়, আৰু ইয়াৰ পৃষ্ঠাত দিমাপুৰ, মাইবাং আৰু খাসপুৰ ক্ৰমে ৰাজধানী হিচাপে লিখা আছে',
    w='The Koch, Kamata and Chutiya kingdoms are separate states of the same centuries, so none of them is the other name of the Kachari kingdom',
    wa='কছ, কমতা আৰু চুতীয়া ৰাজ্য একেই শতিকাৰ পৃথক ৰাজ্য, গতিকে এইবোৰৰ কোনোটোৱেই কাছাৰী ৰাজ্যৰ অন্য নাম নহয়',
    c='the Kachari kingdom of Assam is also known as the Dimasa kingdom',
    ca='অসমৰ কাছাৰী ৰাজ্যক দিমাছা ৰাজ্য বুলিও জনা যায়',
    t='Dimasa Kingdom', u='https://en.wikipedia.org/wiki/Dimasa_Kingdom',
    q='capital = Dimapur, Maibang, Khaspur')

ROWS[72] = dict(
    f='Dimapur was the early capital of the Dimasa kingdom, the city that the page places as its first capital in the thirteenth century before Maibang and Khaspur',
    fa='দিমাপুৰ দিমাছা ৰাজ্যৰ প্ৰাৰম্ভিক ৰাজধানী আছিল, পৃষ্ঠাখনে ত্ৰয়োদশ শতিকাত মাইবাং আৰু খাসপুৰৰ আগতে ইয়াক প্ৰথম ৰাজধানী বুলি ৰাখিছে',
    w='Rangpur was the Ahom capital, Sadiya the Chutiya seat and Charaideo the first Ahom royal burial place, so none of them is the early Dimasa capital',
    wa='ৰংপুৰ আহোম ৰাজধানী, সদিয়া চুতীয়াৰ স্থান আৰু চৰাইদেউ আহোম ৰজাৰ প্ৰথম সমাধিস্থল, গতিকে এইবোৰৰ কোনোটোৱেই দিমাছাৰ প্ৰাৰম্ভিক ৰাজধানী নহয়',
    c='the early capital of the Kachari or Dimasa kingdom was Dimapur',
    ca='কাছাৰী বা দিমাছা ৰাজ্যৰ প্ৰাৰম্ভিক ৰাজধানী আছিল দিমাপুৰ',
    t='Dimapur', u='https://en.wikipedia.org/wiki/Dimapur',
    q='In the 13th century, the city was the capital of the Dimasa Kingdom.')

ROWS[73] = dict(
    f='Pragjyotisha is mentioned for the first time in the Mahabharata and the Ramayana, in passages that name Naraka, Bhagadatta and Vajradatta of the kingdom',
    fa='প্ৰাগজ্যোতিষৰ প্ৰথম উল্লেখ মহাভাৰত আৰু ৰামায়ণত, যি অংশত ৰাজ্যখনৰ নৰক, ভগদত্ত আৰু বজ্ৰদত্তৰ নাম আছে',
    w='The Vedas and the Puranas carry other material, and the option that limits the mention to the Ramayana alone leaves out the Mahabharata passage, so the epic meant here is the Mahabharata',
    wa='বেদ আৰু পুৰাণত অন্য বিষয় আছে, আৰু কেৱল ৰামায়ণ বুলি কোৱা বিকল্পই মহাভাৰতৰ অংশ এৰি দিয়ে, গতিকে ইয়াত বুজোৱা মহাকাব্য মহাভাৰত',
    c='the earliest mention of Pragjyotisha is found in the Mahabharata',
    ca='প্ৰাগজ্যোতিষৰ প্ৰাচীনতম উল্লেখ মহাভাৰতত পোৱা যায়',
    t='Narakasura', u='https://en.wikipedia.org/wiki/Narakasura',
    q='Pragjyotisha and Pragjyotishapura ... are mentioned for the first time in the Mahabharata and the Ramayana')

ROWS[74] = dict(
    f='The kingdom of Kamarupa was based around Assam and covered a large part of present north-east India, so the historical kingdom answers to Assam and its adjoining areas',
    fa='কমৰূপ ৰাজ্য অসমক কেন্দ্ৰ কৰি আছিল আৰু বৰ্তমানৰ উত্তৰ-পূব ভাৰতৰ বহু অংশ সামৰি লৈছিল, গতিকে ঐতিহাসিক ৰাজ্যখন অসম আৰু ইয়াৰ চুবুৰীয়া অঞ্চলৰ সৈতে মিলে',
    w='Gujarat, Kerala and Odisha lie far to the west and south, so none of them is the region the kingdom covered',
    wa='গুজৰাট, কেৰালা আৰু ওড়িশা বহু দূৰ পশ্চিম আৰু দক্ষিণত, গতিকে এইবোৰৰ কোনোটোৱেই ৰাজ্যই সামৰা অঞ্চল নহয়',
    c='the historical kingdom of Kamarupa corresponds to Assam and its adjoining areas',
    ca='ঐতিহাসিক কমৰূপ ৰাজ্য অসম আৰু ইয়াৰ চুবুৰীয়া অঞ্চলৰ সৈতে মিলে',
    t='Kamarupa', u='https://en.wikipedia.org/wiki/Kamarupa',
    q='Kingdom based around Assam (350-1140)')

ROWS[75] = dict(
    f='The Harsha-charita, the biography that describes Bhaskaravarman and his court, was written by Banabhatta, the poet of Harshavardhana',
    fa='ভাস্কৰবৰ্মন আৰু তেওঁৰ ৰাজসভাৰ বিৱৰণ দিয়া হৰ্ষচৰিত ৰচনা কৰিছিল হৰ্ষবৰ্ধনৰ কবি বাণভট্টই',
    w='Hiuen Tsang was the Chinese pilgrim who left his own account, while Bhasa and Kalidasa wrote plays, so the author of the Harsha-charita is Banabhatta',
    wa='হিউয়েন চাঙ আছিল চীনা পৰিব্ৰাজক, তেওঁ নিজৰ বিৱৰণ লিখিছিল, ভাস আৰু কালিদাসে নাটক লিখিছিল, গতিকে হৰ্ষচৰিতৰ ৰচয়িতা বাণভট্ট',
    c='the Harsha-charita was written by Banabhatta',
    ca='হৰ্ষচৰিত বাণভট্টই ৰচনা কৰিছিল',
    t='Harshacharita', u='https://en.wikipedia.org/wiki/Harshacharita',
    q='Biography of Indian emperor Harsha by Banabhatta')

ROWS[76] = dict(
    f='Bhaskaravarman ruled from Pragjyotishpura, the capital the Kamarupa page lists first, and Xuanzang described the city when he visited the court around 643',
    fa='ভাস্কৰবৰ্মনে প্ৰাগজ্যোতিষপুৰৰ পৰা ৰাজত্ব কৰিছিল, কমৰূপৰ পৃষ্ঠাই ইয়াক প্ৰথম ৰাজধানী বুলি দিছে, আৰু 643 চনৰ ভিতৰত ৰাজসভালৈ অহা হিউয়েন চাঙে নগৰখনৰ বৰ্ণনা দিছে',
    w='Garhgaon and Charaideo are Ahom capitals and Dimapur a Dimasa capital, so none of them is the capital of Bhaskaravarman',
    wa='গড়গাঁও আৰু চৰাইদেউ আহোম ৰাজধানী আৰু দিমাপুৰ দিমাছা ৰাজধানী, গতিকে এইবোৰৰ কোনোটোৱেই ভাস্কৰবৰ্মনৰ ৰাজধানী নহয়',
    c="Bhaskaravarman's capital was Pragjyotishpur",
    ca='ভাস্কৰবৰ্মনৰ ৰাজধানী আছিল প্ৰাগজ্যোতিষপুৰ',
    t='Kamarupa', u='https://en.wikipedia.org/wiki/Kamarupa',
    q='capital = Pragjyotishpura ... Chinese pilgrim Xuanzang visited Bhaskaravarman\'s court around 643 CE')

ROWS[77] = dict(
    f='The name Pragjyotisha is tied to astronomy and astrology, because the city had Navagraha worship and a tradition of research on the planets, which is the reading the page gives for the origin of the name',
    fa='প্ৰাগজ্যোতিষ নাম জ্যোতিৰ্বিজ্ঞান আৰু ফলিত জ্যোতিষৰ সৈতে জড়িত, কাৰণ নগৰত নৱগ্ৰহ উপাসনা আৰু গ্ৰহ-গৱেষণাৰ পৰম্পৰা আছিল, নামৰ উৎস সম্পৰ্কে পৃষ্ঠাই এই ব্যাখ্যাই দিয়ে',
    w='Tea cultivation, silk and sea trade are economic activities of later periods, so none of them explains the name of the ancient city',
    wa='চাহ খেতি, পাট আৰু সাগৰীয় বাণিজ্য পিছৰ সময়ৰ অৰ্থনৈতিক কাম, গতিকে এইবোৰৰ কোনোটোৱেই প্ৰাচীন নগৰৰ নামৰ ব্যাখ্যা নহয়',
    c='the name Pragjyotisha is associated with astrology and astronomy',
    ca='প্ৰাগজ্যোতিষ নাম জ্যোতিষ আৰু জ্যোতিৰ্বিজ্ঞানৰ সৈতে জড়িত',
    t='Pragjyotishpura', u='https://en.wikipedia.org/wiki/Pragjyotishpura',
    q='its connection with ancient research on astronomy and astrology lends weight to the origin of its name')

ROWS[78] = dict(
    f='Suhungmung was the first Ahom king to take a Hindu name, Swarganarayana, and in his reign the Ahom kingdom became multi-ethnic in character and greatly expanded',
    fa='সুহুংমুং প্ৰথম আহোম ৰজা যিয়ে হিন্দু নাম স্বৰ্গনাৰায়ণ লৈছিল, আৰু তেওঁৰ ৰাজত্বত আহোম ৰাজ্য বহুজাতিক ৰূপ লৈ বহুলভাৱে বিস্তাৰ লাভ কৰে',
    w='Sukapha founded the kingdom, Pratap Singha and Suklenmung ruled later, so the first Hindu name belongs to Suhungmung',
    wa='সুকাফাই ৰাজ্য প্ৰতিষ্ঠা কৰে, প্ৰতাপ সিংহ আৰু সুকলেংমুং পিছত ৰাজত্ব কৰে, গতিকে প্ৰথম হিন্দু নাম সুহুংমুঙৰ',
    c='Suhungmung was the first Ahom king to assume a Hindu name and expand the kingdom',
    ca='সুহুংমুং প্ৰথম আহোম ৰজা যিয়ে হিন্দু নাম লৈ ৰাজ্য বিস্তাৰ কৰিছিল',
    t='Ahom kingdom', u='https://en.wikipedia.org/wiki/Ahom_kingdom',
    q='Suhungmung in the 16th century and became multi-ethnic in character ... He was the first Ahom king to adopt a Hindu title, Swarganarayana')

ROWS[79] = dict(
    f='Suklenmung established his capital at Garhgaon, which stayed the Ahom capital until the Tungkhungia kings, and the Buranjis call him Garhgaiya roja for that reason',
    fa='সুকলেংমুঙে নিজৰ ৰাজধানী গড়গাঁৱত স্থাপন কৰে, যি টুংখুংগীয়া ৰজাসকলৰ সময়লৈকে আহোম ৰাজধানী হৈ থাকে, সেই কাৰণেই বুৰঞ্জীয়ে তেওঁক গড়গঞা ৰজা বোলে',
    w='Gadadhar Singha founded the Tungkhungia house, Suhungmung ruled earlier and Pramatta Singha later, so the king who built the Garhgaon capital is Suklenmung',
    wa='গদাধৰ সিংহই টুংখুংগীয়া বংশ প্ৰতিষ্ঠা কৰে, সুহুংমুং আগতে আৰু প্ৰমত্ত সিংহ পিছত ৰাজত্ব কৰে, গতিকে গড়গাঁও ৰাজধানী সজা ৰজা সুকলেংমুং',
    c='Suklenmung established the Ahom capital at Garhgaon',
    ca='সুকলেংমুঙে আহোম ৰাজধানী গড়গাঁৱত স্থাপন কৰে',
    t='Suklenmung', u='https://en.wikipedia.org/wiki/Suklenmung',
    q='Since he established his capital at Garhgaon ... he is also called the Garhgaiya roja in the Buranjis')

# MORE
