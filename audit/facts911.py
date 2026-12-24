"""Per-row facts for batch 911, the adre-grade-3 Indian and Assam economy bank (334 rows).

Each entry is the sentence that settles the row: what the answer is and why the other three choices do not fit. The
builder (audit/fix911.py) puts it in front of the answer, so the sentence stands on a fact instead of repeating the
question.
"""

FACTS = {
    0: ('Dadabhai Naoroji is called the father of Indian economics: he wrote "Poverty and Un-British Rule in India" in '
        '1901, worked out the drain of wealth from India to Britain, and made the first estimate of India\'s national '
        'income. Amartya Sen and Mahalanobis came later and worked on other problems.',
        'দাদাভাই নৌৰজীক ভাৰতীয় অৰ্থনীতিৰ পিতৃ বোলা হয় — তেওঁ ১৯০১ চনত "Poverty and Un-British Rule in India" লিখি '
        'ভাৰতৰ পৰা ব্ৰিটেইনলৈ ধনৰ শোষণ দেখুৱাইছিল আৰু ভাৰতৰ ৰাষ্ট্ৰীয় আয়ৰ প্ৰথম হিচাপ কৰিছিল।'),
    1: ('Dadabhai Naoroji wrote "Poverty and Un-British Rule in India", the book that set out the drain theory: the '
        'argument that Britain was taking out of India far more than it put in, through home charges, salaries and '
        'trade surpluses, and that this was why India stayed poor.',
        'দাদাভাই নৌৰজীয়ে "Poverty and Un-British Rule in India" লিখিছিল, য\'ত ধন-নিষ্কাশন তত্ত্ব আগবঢ়াইছিল — '
        'ব্ৰিটেইনে ঘৰুৱা খৰচ, দৰমহা আৰু বাণিজ্যৰ উদ্বৃত্তৰ জৰিয়তে ভাৰতৰ পৰা বেছি ধন লৈ গৈছিল।'),
    2: ('Dadabhai Naoroji made the first estimate of India\'s national income in 1868, adding up the output of '
        'agriculture and industry to put a figure on what the country produced in a year. V. K. R. V. Rao and the '
        'National Statistical Office made later, fuller estimates.',
        'দাদাভাই নৌৰজীয়ে ১৮৬৮ চনত ভাৰতৰ ৰাষ্ট্ৰীয় আয়ৰ প্ৰথম হিচাপ কৰিছিল — কৃষি আৰু উদ্যোগৰ উৎপাদন যোগ কৰি বছৰত '
        'দেশে কিমান উৎপন্ন কৰে তাৰ সংখ্যা দিছিল।'),
    3: ('The National Statistical Office prepares the National Accounts Statistics of India: it collects the output, '
        'income and expenditure figures of the whole economy and publishes the GDP, growth and per capita numbers. The '
        'RBI, the Finance Commission and NITI Aayog use them but do not compile them.',
        'ৰাষ্ট্ৰীয় পৰিসংখ্যা কাৰ্যালয়ে ভাৰতৰ ৰাষ্ট্ৰীয় হিচাপ পৰিসংখ্যা প্ৰস্তুত কৰে — সমগ্ৰ অৰ্থনীতিৰ উৎপাদন, আয় '
        'আৰু ব্যয়ৰ তথ্য সংগ্ৰহ কৰি জিডিপি, বৃদ্ধি আৰু মূৰৰ পিছত আয়ৰ সংখ্যা প্ৰকাশ কৰে।'),
    4: ('GDP measures the market value of all final goods and services produced inside a country\'s borders in a year. '
        'Final means the goods sold to the user, so the flour a baker buys is not counted again in the bread, and only '
        'production inside the country counts.',
        'জিডিপিয়ে এটা দেশৰ সীমাৰ ভিতৰত এটা বছৰত উৎপাদিত সকলো চূড়ান্ত বস্তু আৰু সেৱাৰ বজাৰ মূল্য জোখে। চূড়ান্ত মানে '
        'ব্যৱহাৰকাৰীলৈ যোৱা বস্তু, গতিকে বেকাৰিয়ে কিনা আটা পিছত পাউৰুটিত পুনৰ গণা নহয়।'),
    5: ('GNP equals GDP plus the net factor income from abroad: the wages, rent, interest and profit that Indians earn '
        'from other countries minus what foreigners earn inside India. GDP counts what is produced inside the country; '
        'GNP counts what the country\'s residents earn.',
        'জিএনপি = জিডিপি + বিদেশৰ পৰা পোৱা নিট ফলৰ আয় — বিদেশত ভাৰতীয়ই উপাৰ্জন কৰা মজুৰি, ভাড়া, সুত আৰু লাভৰ '
        'পৰা বিদেশীয়ে ভাৰতত উপাৰ্জন কৰা ৰাশি বাদ দিয়া।'),
    6: ('NNP is obtained by deducting depreciation from GNP: the machines, buildings and roads used up in producing the '
        'year\'s output wear out, and that wear is subtracted so the figure shows the net addition. NNP is also called '
        'national income at factor cost.',
        'এনএনপি = জিএনপি − অৱক্ষয়: বছৰৰ উৎপাদনত ব্যৱহৃত যন্ত্ৰ, ঘৰ আৰু ৰাস্তা ক্ষয় হয়, আৰু সেই ক্ষয় বাদ দিলে '
        'নিট যোগফল ওলায়। এনএনপিক কাৰক খৰচত ৰাষ্ট্ৰীয় আয়ো বোলা হয়।'),
    7: ('Per capita income is national income divided by population: the total income of the country shared out over '
        'the number of people, which gives the average income of one person. It is an average, so it does not show how '
        'unequally the income is actually spread.',
        'মূৰৰ পিছত আয় = ৰাষ্ট্ৰীয় আয় ÷ জনসংখ্যা — দেশৰ মুঠ আয় লোকসংখ্যাৰ ওপৰত ভগাই এজনৰ গড় আয়। ই গড়, গতিকে '
        'আয় কিমান অসমভাৱে বিয়পি আছে তাক নেদেখুৱায়।'),
    8: ('The service sector has the largest share in India\'s GDP, at over half of the total: trade, transport, '
        'banking, insurance, software and the public services together outgrow agriculture and industry. Agriculture, '
        'though it employs the most people, produces a much smaller share.',
        'ভাৰতৰ জিডিপিত আটাইতকৈ ডাঙৰ অংশ সেৱা খণ্ডৰ — মুঠৰ আধাতকৈ বেছি: বাণিজ্য, পৰিবহণ, বেংক, বীমা, চফ্টৱেৰ আৰু '
        'ৰাজহুৱা সেৱা একেলগে কৃষি আৰু উদ্যোগতকৈ আগবাঢ়িছে।'),
    9: ('Agriculture employs the largest share of India\'s workforce, close to half the workers, even though it '
        'produces less than a fifth of the GDP. That gap — many people producing a small share of output — is why farm '
        'incomes stay low.',
        'ভাৰতৰ শ্ৰমিক শক্তিৰ আটাইতকৈ ডাঙৰ অংশ কৃষিত নিয়োজিত — প্ৰায় আধা — যদিও ই জিডিপিৰ পঞ্চমাংশতকৈ কম উৎপন্ন '
        'কৰে। এই ব্যৱধানেই কৃষি আয় কম ৰখাৰ কাৰণ।'),
    10: ('The primary sector includes agriculture, forestry, fishing and mining: the activities that draw their '
         'product directly from nature — the soil, the forest, the water or the ground. Manufacturing, trade and '
         'banking belong to the secondary and tertiary sectors.',
         'প্ৰাথমিক খণ্ডত কৃষি, বন, মাছ ধৰা আৰু খনি আছে — যি কামে প্ৰকৃতিৰ পৰা পোনপটীয়াকৈ সামগ্ৰী লয়: মাটি, অৰণ্য, '
         'পানী বা ভূগৰ্ভ। উৎপাদন, বাণিজ্য আৰু বেংকিং দ্বিতীয় আৰু তৃতীয় খণ্ডৰ।'),
    11: ('The secondary sector includes manufacturing and construction: the activities that turn the raw material of '
         'the primary sector into finished goods — steel from ore, cloth from cotton, a house from cement and brick. '
         'Farming and banking sit outside it.',
         'দ্বিতীয় খণ্ডত উৎপাদন আৰু নিৰ্মাণ আছে — যি কামে প্ৰাথমিক খণ্ডৰ কেঁচা মাল সামগ্ৰীলৈ ৰূপান্তৰ কৰে: আকৰৰ পৰা '
         'ইস্পাত, কপাহৰ পৰা কাপোৰ, চিমেণ্ট-ইটাৰ পৰা ঘৰ।'),
    12: ('The tertiary sector includes services such as banking, trade, transport, education, health and tourism: the '
         'activities that do not make a good but provide something people need. Farming, mining and manufacturing '
         'belong to the other two sectors.',
         'তৃতীয় খণ্ডত বেংকিং, বাণিজ্য, পৰিবহণ, শিক্ষা, স্বাস্থ্য আৰু পৰ্যটনৰ দৰে সেৱা আছে — যি কামে বস্তু নবনায়, '
         'কিন্তু মানুহৰ প্ৰয়োজনীয় সেৱা দিয়ে।'),
    13: ('The Green Revolution in India was mainly associated with foodgrain production: high-yielding varieties of '
         'wheat and rice, with fertilizer, pesticide, tubewell water and assured prices, raised the harvest sharply in '
         'the 1960s and 1970s. Milk, fish and oilseeds had their own revolutions.',
         'ভাৰতৰ সেউজ বিপ্লৱ মূলতে খাদ্যশস্য উৎপাদনৰ লগত জড়িত — উচ্চ উৎপাদনশীল ঘেঁহু আৰু ধানৰ জাত, সাৰ, '
         'কীটনাশক, নলী-কুঁৱাৰ পানী আৰু নিশ্চিত মূল্যৰে ১৯৬০-৭০ৰ দশকত উৎপাদন বহুগুণ বঢ়াইছিল।'),
    14: ('M. S. Swaminathan is the scientist associated with the Green Revolution in India: he brought the '
         'high-yielding wheat and rice varieties from Mexico and the Philippines, adapted them to Indian fields and '
         'trained the scientists who carried the work forward.',
         'এম. এছ. স্বামীনাথন ভাৰতৰ সেউজ বিপ্লৱৰ লগত জড়িত বিজ্ঞানী — তেওঁ মেক্সিক\' আৰু ফিলিপাইনৰ পৰা উচ্চ '
         'উৎপাদনশীল ঘেঁহু-ধানৰ জাত আনিছিল, ভাৰতীয় পথাৰৰ লগত খাপ খুৱাইছিল আৰু বিজ্ঞানীক প্ৰশিক্ষণ দিছিল।'),
    15: ('The White Revolution in India is associated with milk production: the Operation Flood programme built a '
         'network of village dairy cooperatives that collected milk, chilled it and sold it in the cities, so '
         'producers got a steady price and consumers got clean milk.',
         'ভাৰতৰ শ্বেত বিপ্লৱ গাখীৰ উৎপাদনৰ লগত জড়িত — অপাৰেশ্যন ফ্লাড কাৰ্যসূচীয়ে গাঁৱৰ দুগ্ধ সমবায়ৰ জাল গঢ়ি '
         'গাখীৰ সংগ্ৰহ, শীতলীকৰণ আৰু চহৰত বিক্ৰী কৰিছিল।'),
    16: ('Verghese Kurien is called the father of the White Revolution in India: he led Operation Flood and the Amul '
         'cooperative at Anand in Gujarat, and showed that small dairy farmers working together could supply a whole '
         'country and keep the profit themselves.',
         'ভাৰ্গিজ কুৰিয়েনক ভাৰতৰ শ্বেত বিপ্লৱৰ পিতৃ বোলা হয় — তেওঁ অপাৰেশ্যন ফ্লাড আৰু গুজৰাটৰ আনন্দৰ আমুল '
         'সমবায় চলাইছিল, আৰু দেখুৱাইছিল যে সৰু দুগ্ধ খেতিয়ক একেলগে গোটেই দেশ যোগান ধৰিব পাৰে।'),
    17: ('The Blue Revolution is associated with fish production: the programme promoted fish farming in ponds, tanks '
         'and reservoirs, hatcheries for seed and cold chains for marketing, so that inland and marine fish output rose '
         'and fishing families earned more.',
         'নীলা বিপ্লৱ মাছ উৎপাদনৰ লগত জড়িত — কাৰ্যসূচীয়ে পুখুৰী, টেংকি আৰু জলাশয়ত মাছ পোহা, পোৱালিৰ হেচাৰি '
         'আৰু বজাৰৰ বাবে শীতল শৃংখল প্ৰচাৰ কৰিছিল।'),
    18: ('The Yellow Revolution is associated with oilseeds production: the Technology Mission on Oilseeds raised the '
         'output of mustard, groundnut, sunflower, soyabean and sesame, so that India could cut its imports of edible '
         'oil. Its name comes from the yellow flowers of the crops.',
         'হালধীয়া বিপ্লৱ তেলজাতীয় শস্যৰ উৎপাদনৰ লগত জড়িত — তেলজাতীয় শস্য মিছনে সৰিয়হ, বাদাম, সূৰ্যমুখী, '
         'চ\'য়াবিন আৰু তিলৰ উৎপাদন বঢ়াই ভোজ্য তেলৰ আমদানি কমাইছিল।'),
    19: ('The Golden Revolution is associated with horticulture and honey: it covers fruits, vegetables, flowers and '
         'bee-keeping, the high-value crops that give a farmer more income per hectare than grain. It is sometimes '
         'called the horticulture mission.',
         'সোণালী বিপ্লৱ উদ্যান-শস্য আৰু মৌ-পালনৰ লগত জড়িত — ফল, পাচলি, ফুল আৰু মৌপালন, যি ধান-ঘেঁহুতকৈ প্ৰতি '
         'হেক্টৰত বেছি আয় দিয়ে।'),
    20: ('The Reserve Bank of India was established in 1935 under the Reserve Bank of India Act of 1934, first as a '
         'shareholder bank, and it began work on 1 April 1935 in Calcutta. It was set up on the recommendation of the '
         'Hilton Young Commission.',
         'ভাৰতীয় ৰিজাৰ্ভ বেংক ১৯৩৫ চনত ৰিজাৰ্ভ বেংক অৱ ইণ্ডিয়া আইন ১৯৩৪ৰ অধীনত স্থাপিত হয় — প্ৰথমে শ্বেয়াৰহোল্ডাৰ '
         'বেংক হিচাপে — আৰু ১ এপ্ৰিল ১৯৩৫ত কলিকতাত কাম আৰম্ভ কৰে।'),
    21: ('The Reserve Bank of India was nationalised in 1949, two years after independence, so that the state took over '
         'the shares held by private holders and the bank became a public institution. Nationalisation gave the '
         'government full control of monetary policy.',
         'ভাৰতীয় ৰিজাৰ্ভ বেংক ১৯৪৯ চনত ৰাষ্ট্ৰীয়কৰণ হয় — স্বাধীনতাৰ দুবছৰ পিছত — যাতে ৰাষ্ট্ৰই ব্যক্তিগত '
         'শ্বেয়াৰহোল্ডাৰৰ অংশ লৈ বেংকক ৰাজহুৱা প্ৰতিষ্ঠান কৰে।'),
    22: ('The Reserve Bank of India is the custodian of India\'s foreign exchange reserves: it holds the dollars, gold '
         'and special drawing rights, manages them and uses them to steady the rupee. The Finance Ministry, SEBI and '
         'the State Bank do not hold the reserves.',
         'ভাৰতীয় ৰিজাৰ্ভ বেংক ভাৰতৰ বৈদেশিক মুদ্ৰা ভঁৰালৰ ৰক্ষক — ই ডলাৰ, সোণ আৰু বিশেষ অঙ্কন অধিকাৰ ৰাখে, '
         'পৰিচালনা কৰে আৰু টকা স্থিৰ ৰাখিবলৈ ব্যৱহাৰ কৰে।'),
    23: ('The Reserve Bank of India is called the banker\'s bank because every commercial bank keeps an account with '
         'it, borrows from it when short of cash and settles its dealings with other banks through it. It is also the '
         'lender of last resort in a crisis.',
         'ভাৰতীয় ৰিজাৰ্ভ বেংকক বেংকৰ বেংক বোলা হয়, কাৰণ প্ৰতিখন বাণিজ্যিক বেংকে ইয়াৰ লগত হিচাপ ৰাখে, নগদ কম '
         'হ\'লে ইয়াৰ পৰা ধাৰ লয় আৰু ইয়াৰ জৰিয়তে আন বেংকৰ লেনদেন মিটায়।'),
    24: ('NABARD, the National Bank for Agriculture and Rural Development, is the apex bank for agriculture and rural '
         'development: it gives long-term refinance to cooperatives, regional rural banks and rural infrastructure '
         'projects. It does not regulate the securities market or insurance.',
         'নাবাৰ্ড (ৰাষ্ট্ৰীয় কৃষি আৰু গ্ৰাম্য উন্নয়ন বেংক) কৃষি আৰু গ্ৰাম্য উন্নয়নৰ শীৰ্ষ বেংক — সমবায়, আঞ্চলিক '
         'গ্ৰাম্য বেংক আৰু গ্ৰাম্য আন্তঃগাঁথনি প্ৰকল্পক দীৰ্ঘম্যাদী পুনৰ্ধন দিয়ে।'),
    25: ('IDBI, the Industrial Development Bank of India, was set up as the apex institution for industrial finance: it '
         'gave long-term loans to new and expanding industries when commercial banks would not. NABARD serves '
         'agriculture and SEBI regulates the market.',
         'আইডিবিআই (ভাৰতীয় উদ্যোগ উন্নয়ন বেংক) উদ্যোগিক বিত্তৰ শীৰ্ষ প্ৰতিষ্ঠান হিচাপে স্থাপিত হয় — বাণিজ্যিক '
         'বেংকে নিদিয়া দীৰ্ঘম্যাদী ঋণ নতুন আৰু বিস্তৃত হৈ থকা উদ্যোগক দিছিল।'),
    26: ('SEBI, the Securities and Exchange Board of India, regulates the securities market: it supervises the stock '
         'exchanges, registers brokers and mutual funds, and acts against insider trading and price rigging. The RBI '
         'regulates banks and IRDAI regulates insurance.',
         'চেবি (ভাৰতীয় প্ৰতিভূতি আৰু বিনিময় পৰিষদ) প্ৰতিভূতি বজাৰ নিয়ন্ত্ৰণ কৰে — ষ্টক এক্সচেঞ্জ তদাৰক, ব্ৰ\'কাৰ '
         'আৰু মিউচুৱেল ফাণ্ড পঞ্জীয়ন, আৰু ইনছাইডাৰ ট্ৰেডিঙৰ বিৰুদ্ধে ব্যৱস্থা।'),
    27: ('IRDAI, the Insurance Regulatory and Development Authority of India, regulates the insurance sector: it '
         'licenses insurers and agents, sets the rules on premiums and claims, and protects policyholders. Banking is '
         'the RBI\'s field and the stock market is SEBI\'s.',
         'আইআৰডিএআই (ভাৰতীয় বীমা নিয়ন্ত্ৰণ আৰু উন্নয়ন প্ৰাধিকৰণ) বীমা খণ্ড নিয়ন্ত্ৰণ কৰে — বীমাকাৰী আৰু '
         'এজেণ্টক অনুজ্ঞাপত্ৰ, প্ৰিমিয়াম-দাবীৰ নিয়ম নিৰ্ধাৰণ আৰু গ্ৰাহক সুৰক্ষা।'),
    28: ('Inflation means a sustained rise in the general price level: month after month the same basket of goods and '
         'services costs more, so each rupee buys less. A rise in the price of one item, such as onions, is not '
         'inflation by itself.',
         'মুদ্ৰাস্ফীতি মানে সাধাৰণ মূল্যস্তৰৰ অৱিৰাম বৃদ্ধি — মাহৰ পিছত মাহ একেই সামগ্ৰীৰ ঝুৰিৰ মূল্য বাঢ়ে, '
         'গতিকে প্ৰতিটো টকাই কম কিনিব পাৰে। এটা সামগ্ৰীৰ মূল্য বৃদ্ধি নিজে মুদ্ৰাস্ফীতি নহয়।'),
    29: ('Deflation is a sustained fall in the general price level: prices keep dropping, buyers wait for them to drop '
         'further, demand shrinks and production and jobs are cut. It is the opposite of inflation, and it is not the '
         'same as disinflation, which is only a slower rise.',
         'মুদ্ৰাস্ফীতিৰ বিপৰীত অৱস্থা — মূল্যস্তৰ অৱিৰামে নামি যায়, ক্ৰেতাই আৰু নামিব বুলি অপেক্ষা কৰে, '
         'চাহিদা কমে আৰু উৎপাদন-নিয়োগ কৰ্তন হয়।'),
    30: ('The Consumer Price Index measures inflation in India at the retail level: it tracks the prices a household '
         'pays for food, fuel, housing, clothing and services, and the RBI uses its rate as the inflation target. The '
         'Wholesale Price Index tracks trade prices instead.',
         'ভাৰতত খুচুৰা স্তৰত মুদ্ৰাস্ফীতি উপভোক্তা মূল্য সূচকে জোখে — পৰিয়ালে খাদ্য, ইন্ধন, ঘৰ, কাপোৰ আৰু সেৱাৰ '
         'বাবে দিয়া মূল্য অনুসৰণ কৰে, আৰু আৰবিআইয়ে তাৰ হাৰক লক্ষ্য হিচাপে লয়।'),
    31: ('Monetary policy in India is framed by the Reserve Bank of India: its Monetary Policy Committee sets the repo '
         'rate and the money supply to keep inflation near four percent while supporting growth. Fiscal policy — '
         'taxing and spending — belongs to the government.',
         'ভাৰতত মুদ্ৰা নীতি ভাৰতীয় ৰিজাৰ্ভ বেংকে নিৰ্ধাৰণ কৰে — তাৰ মুদ্ৰা নীতি সমিতিয়ে ৰেপ\' হাৰ আৰু মুদ্ৰাৰ '
         'যোগান নিৰ্ধাৰণ কৰি মুদ্ৰাস্ফীতি চাৰি শতাংশৰ ওচৰত ৰাখে।'),
    32: ('The repo rate is the rate at which the RBI lends short-term money to commercial banks against government '
         'securities: a bank that is short of cash borrows at this rate, and the rate therefore sets the floor for all '
         'other lending. It is the RBI\'s main policy tool.',
         'ৰেপ\' হাৰ হ\'ল সেই হাৰ য\'ত আৰবিআইয়ে চৰকাৰী প্ৰতিভূতিৰ বিনিময়ত বাণিজ্যিক বেংকক স্বল্পম্যাদী ধন ধাৰ দিয়ে '
         '— নগদ কম থকা বেংকে এই হাৰত ধাৰ লয়, গতিকে ই আন সকলো ঋণৰ তলৰ সীমা নিৰ্ধাৰণ কৰে।'),
    33: ('The Cash Reserve Ratio is the minimum percentage of deposits that banks must keep with the RBI as cash: the '
         'money is locked up with the central bank and cannot be lent, so raising the CRR takes lending power out of '
         'the system. It earns no interest for the bank.',
         'নগদ সংচিতি অনুপাত (CRR) হ\'ল আমানতৰ সেই ন্যূনতম শতাংশ যি বেংকে নগদ ৰূপে আৰবিআইৰ ওচৰত ৰাখিব লাগে — সেই '
         'ধন কেন্দ্ৰীয় বেংকত আৱদ্ধ থাকে, ধাৰ দিব নোৱাৰি।'),
    34: ('The Statutory Liquidity Ratio is the minimum percentage of deposits that banks must keep in liquid assets '
         'such as government securities, cash and gold: the bank holds these itself rather than with the RBI, but they '
         'must be safe and easily sold. Raising the SLR also cuts lending.',
         'বিধিবদ্ধ তৰলতা অনুপাত (SLR) হ\'ল আমানতৰ সেই ন্যূনতম শতাংশ যি বেংকে চৰকাৰী প্ৰতিভূতি, নগদ আৰু সোণৰ দৰে '
         'তৰল সম্পদত ৰাখিব লাগে — আৰবিআইৰ ওচৰত নহয়, নিজৰ ওচৰত।'),
    35: ('A rise in the repo rate makes loans costlier: banks borrow from the RBI at a higher rate, so they raise the '
         'interest they charge on home, car and business loans, borrowing falls and demand in the economy cools. That '
         'is how the RBI fights inflation.',
         'ৰেপ\' হাৰ বঢ়ালে ঋণ মহংগ হয় — বেংকে আৰবিআইৰ পৰা বেছি হাৰত ধাৰ লয়, গতিকে ঘৰ, গাড়ী আৰু ব্যৱসায়িক ঋণৰ '
         'সুত বঢ়ায়, ধাৰ কমে আৰু অৰ্থনীতিৰ চাহিদা শীতল হয়।'),
    36: ('The reverse repo rate is the rate at which banks park their surplus funds with the RBI: a bank with spare '
         'cash lends it to the central bank and earns this rate. It sits below the repo rate and is used to absorb '
         'extra money from the system.',
         'ৰিভাৰ্ছ ৰেপ\' হাৰ হ\'ল সেই হাৰ য\'ত বেংকে নিজৰ অতিৰিক্ত ধন আৰবিআইৰ ওচৰত ৰাখে — অতিৰিক্ত নগদ থকা বেংকে '
         'কেন্দ্ৰীয় বেংকক ধাৰ দি এই হাৰত আয় কৰে।'),
    37: ('India\'s currency notes are issued by the Reserve Bank of India: the RBI prints the notes from two rupees '
         'upwards, and every note carries the promise to pay the bearer signed by the Governor. Coins and the one-rupee '
         'note come from the government.',
         'ভাৰতৰ নোট ভাৰতীয় ৰিজাৰ্ভ বেংকে জাৰি কৰে — আৰবিআইয়ে দুই টকাৰ পৰা ওপৰৰ নোট ছপায়, আৰু প্ৰতিখন নোটত '
         'গৱৰ্ণৰৰ স্বাক্ষৰ থাকে।'),
    38: ('One-rupee notes and all coins in India are issued by the Ministry of Finance: the government mints the coins '
         'and prints the one-rupee note, while the RBI issues every note of two rupees and above. That is why the '
         'one-rupee note has no Governor\'s signature.',
         'ভাৰতত এক টকাৰ নোট আৰু সকলো মুদ্ৰা বিত্ত মন্ত্ৰালয়ে জাৰি কৰে — চৰকাৰে মুদ্ৰা টপায় আৰু এক টকাৰ নোট ছপায়, '
         'আনহাতে দুই টকাৰ পৰা ওপৰৰ নোট আৰবিআইয়ে জাৰি কৰে।'),
    39: ('Before the 2000-rupee note was withdrawn from circulation in 2023, the largest denomination of Indian '
         'currency was 2000 rupees. The note was introduced in 2016 after demonetisation and withdrawn in May 2023, '
         'leaving 500 rupees as the highest note in circulation.',
         '২০২৩ চনত ২০০০ টকাৰ নোট প্ৰচলনৰ পৰা উঠাই লোৱাৰ আগতে ভাৰতীয় মুদ্ৰাৰ আটাইতকৈ ডাঙৰ মূল্য আছিল ২০০০ টকা — '
         '২০১৬ চনত আৰম্ভ হৈ ২০২৩ চনৰ মে\'ত উঠাই লোৱা হয়।'),
    40: ('The Indian currency is issued under the Minimum Reserve System: the RBI must hold at least 200 crore rupees '
         'of gold and foreign securities, of which 115 crore must be gold, as backing for all the notes it issues. '
         'This replaced the older proportional reserve system in 1957.',
         'ভাৰতীয় মুদ্ৰা ন্যূনতম সংচিতি পদ্ধতিৰ অধীনত জাৰি হয় — আৰবিআইয়ে কমেও ২০০ কোটি টকাৰ সোণ আৰু বিদেশী '
         'প্ৰতিভূতি ৰাখিব লাগে, তাৰ ভিতৰত ১১৫ কোটি সোণ হ\'ব লাগে।'),
    41: ('The Union Budget of India is presented every year on 1 February, so that the proposals can be debated and '
         'passed before the new financial year begins on 1 April. Before 2017 the date was the last day of February, '
         'and the Railway Budget came a day earlier.',
         'ভাৰতৰ কেন্দ্ৰীয় বাজেট প্ৰতি বছৰে ১ ফেব্ৰুৱাৰীত দাখিল কৰা হয়, যাতে নতুন বিত্তবৰ্ষ ১ এপ্ৰিলত আৰম্ভ হোৱাৰ '
         'আগতে প্ৰস্তাৱ আলোচনা আৰু গৃহীত হ\'ব পাৰে।'),
    42: ('Article 112 of the Constitution deals with the Annual Financial Statement, which is the Budget: it lays down '
         'that the government must place before Parliament a statement of its estimated receipts and expenditure for '
         'the coming year. Article 110 deals with Money Bills.',
         'সংবিধানৰ ১১২ নং অনুচ্ছেদই বাষিৰ্ক আৰ্থিক বিবৃতিৰ (বাজেট) কথা কয় — চৰকাৰে অহা বছৰৰ আনুমানিক আয় আৰু ব্যয়ৰ '
         'বিৱৰণ সংসদত দাখিল কৰিব লাগে।'),
    43: ('A Money Bill can be introduced only in the Lok Sabha, on the recommendation of the President: it deals with '
         'taxes, borrowing and the Consolidated Fund, and the Rajya Sabha may only make recommendations within fourteen '
         'days, which the Lok Sabha need not accept.',
         'ধন বিধেয়ক কেৱল লোকসভাত, ৰাষ্ট্ৰপতিৰ পৰামৰ্শতহে দাখিল কৰিব পাৰি — ই কৰ, ঋণ আৰু সংহত পুঁজিৰ বিষয়ে, আৰু '
         'ৰাজ্যসভাই চৈধ্য দিনৰ ভিতৰত কেৱল পৰামৰ্শহে দিব পাৰে।'),
    44: ('A direct tax is one whose burden cannot be shifted to another person: the person who earns the income or owns '
         'the property pays it and cannot pass it on. Income tax, corporate tax and property tax are direct; GST and '
         'customs are indirect.',
         'প্ৰত্যক্ষ কৰ হ\'ল এনে কৰ যাৰ ভাৰ আনলৈ ঠেলি দিব নোৱাৰি — যি আয় কৰে বা সম্পত্তিৰ মালিক তেৱেঁই দিয়ে আৰু '
         'আনলৈ দিব নোৱাৰে। আয়কৰ, নিগম কৰ আৰু সম্পত্তি কৰ প্ৰত্যক্ষ।'),
    45: ('Income tax is a direct tax: it is levied on the income a person earns and is deducted or paid by that same '
         'person, so the burden stays where it is placed and cannot be passed to a customer. GST, excise and customs '
         'are indirect taxes.',
         'আয়কৰ প্ৰত্যক্ষ কৰ — ই ব্যক্তিয়ে উপাৰ্জন কৰা আয়ৰ ওপৰত ধাৰ্য হয় আৰু সেই ব্যক্তিয়েই দিয়ে, গতিকে ভাৰ '
         'তেওঁৰ ওপৰতেই থাকে, গ্ৰাহকলৈ নাযায়।'),
    46: ('GST is an indirect tax: the seller collects it from the buyer and pays it to the government, so the burden '
         'falls on the final consumer and can be shifted along the chain. Income tax and corporate tax are direct, '
         'because they cannot be shifted.',
         'জিএছটি পৰোক্ষ কৰ — বিক্ৰেতাই ক্ৰেতাৰ পৰা সংগ্ৰহ কৰি চৰকাৰক দিয়ে, গতিকে ভাৰ চূড়ান্ত উপভোক্তাৰ ওপৰত '
         'পৰে আৰু শৃংখলৰ লগত ঠেলি দিব পাৰি।'),
    47: ('GST was introduced in India on 1 July 2017, replacing a jumble of central and state taxes — excise, service '
         'tax, VAT, octroi and others — with one tax on the supply of goods and services across the country.',
         'ভাৰতে ১ জুলাই ২০১৭ত জিএছটি আৰম্ভ কৰিছিল — কেন্দ্ৰীয় আৰু ৰাজ্যিক কৰবোৰ (আবকাৰ, সেৱা কৰ, ভেট, '
         'অক্ট্ৰ\'ই আদি) সলনি সমগ্ৰ দেশত সামগ্ৰী-সেৱাৰ যোগানৰ ওপৰত এটা কৰ।'),
    48: ('GST was introduced by the 101st Constitutional Amendment Act of 2016: it inserted Article 246A giving both '
         'Parliament and the states power to tax goods and services, and Article 279A creating the GST Council. The '
         'amendment was needed because taxation powers had to be shared.',
         'জিএছটি ২০১৬ চনৰ ১০১ সংখ্যক সংবিধান সংশোধনী আইনেৰে আৰম্ভ হয় — ই ২৪৬A অনুচ্ছেদ সুমুৱাই সংসদ আৰু ৰাজ্য '
         'দুয়োকে সামগ্ৰী-সেৱাৰ কৰৰ ক্ষমতা দিলে আৰু ২৭৯A ৰে জিএছটি পৰিষদ গঠন কৰিলে।'),
    49: ('GST is described as a destination-based tax: the tax on a good is collected where it is finally consumed, '
         'not where it is produced, so a shirt made in Tiruppur and sold in Guwahati pays its GST to Assam. That is why '
         'it is also called a consumption tax.',
         'জিএছটিক গন্তব্যস্থানভিত্তিক কৰ বোলা হয় — সামগ্ৰীৰ কৰ য\'ত চূড়ান্তভাৱে খৰচ হয় তাতেই সংগ্ৰহ হয়, য\'ত '
         'উৎপাদন হয় তাত নহয়। তিৰুপুৰত বনোৱা চাৰ্ট গুৱাহাটীত বিক্ৰী হ\'লে জিএছটি অসমে পায়।'),
    50: ('The GST Council recommends GST rates in India: it is a constitutional body of the Union Finance Minister and '
         'the state finance ministers, and it decides the slabs, the exemptions and the rules. Individual governments '
         'and the RBI do not set GST rates.',
         'ভাৰতত জিএছটিৰ হাৰৰ পৰামৰ্শ জিএছটি পৰিষদে দিয়ে — কেন্দ্ৰীয় বিত্তমন্ত্ৰী আৰু ৰাজ্যৰ বিত্তমন্ত্ৰীসকলৰ '
         'সাংবিধানিক সংস্থা, যিয়ে স্লেব, ৰেহাই আৰু নিয়ম নিৰ্ধাৰণ কৰে।'),
    51: ('The GST Council is chaired by the Union Finance Minister: the state finance ministers are its members, and '
         'decisions need a three-fourths majority, with the centre holding one third of the vote. That structure makes '
         'the council a joint forum of the centre and the states.',
         'জিএছটি পৰিষদৰ অধ্যক্ষ কেন্দ্ৰীয় বিত্তমন্ত্ৰী — ৰাজ্যৰ বিত্তমন্ত্ৰীসকল সদস্য, আৰু সিদ্ধান্তৰ বাবে '
         'তিনি-চতুৰ্থাংশ সংখ্যাগৰিষ্ঠতা লাগে; কেন্দ্ৰৰ এক-তৃতীয়াংশ ভোট।'),
    52: ('GST is levied on the supply of goods and services: the tax is charged at the point of sale of a good or the '
         'provision of a service, with input credit for the tax already paid on purchases. It is not levied on income, '
         'on land, or on imports alone.',
         'জিএছটি সামগ্ৰী আৰু সেৱাৰ যোগানৰ ওপৰত ধাৰ্য হয় — সামগ্ৰী বিক্ৰী বা সেৱা যোগানৰ সময়ত কৰ লগা হয়, আৰু '
         'কিনাৰ সময়ত দিয়া কৰৰ ইনপুট ক্ৰেডিট পোৱা যায়।'),
    53: ('India\'s Five Year Plans were inspired by the model of the Soviet Union, which had used central plans to '
         'build heavy industry quickly. The Planning Commission was set up in 1950 on that model, with targets for '
         'each sector; the American and Chinese models were not followed.',
         'ভাৰতৰ পঞ্চবাষিৰ্ক পৰিকল্পনা ছ\'ভিয়েট সংঘৰ আৰ্হিত অনুপ্ৰাণিত আছিল — যিয়ে কেন্দ্ৰীয় পৰিকল্পনাৰে দ্ৰুত '
         'ভাৰোদ্যোগ গঢ়িছিল। ১৯৫০ চনত সেই আৰ্হিতে পৰিকল্পনা আয়োগ গঠন হয়।'),
    54: ('The First Five Year Plan of India was launched in 1951, covering 1951-56, and it was drawn up just after '
         'independence when food shortages and the refugee inflow were the pressing problems. It was a moderate plan '
         'compared with the later ones.',
         'ভাৰতৰ প্ৰথম পঞ্চবাষিৰ্ক পৰিকল্পনা ১৯৫১ চনত (১৯৫১-৫৬) আৰম্ভ হৈছিল — স্বাধীনতাৰ অলপ পিছতে, যেতিয়া খাদ্যৰ '
         'নাটনি আৰু শৰণাৰ্থীৰ সোঁত জৰুৰী সমস্যা আছিল।'),
    55: ('The First Five Year Plan focused mainly on agriculture and irrigation: money went into canal and tubewell '
         'irrigation, fertilizer, community development and food production, because the country was importing food. '
         'Heavy industry was left for the Second Plan.',
         'প্ৰথম পঞ্চবাষিৰ্ক পৰিকল্পনাৰ মূল লক্ষ্য আছিল কৃষি আৰু জলসিঞ্চন — ধন খাল আৰু নলী-কুঁৱাৰ জলসিঞ্চন, সাৰ, '
         'সমাজ উন্নয়ন আৰু খাদ্য উৎপাদনত গৈছিল, কাৰণ দেশে খাদ্য আমদানি কৰি আছিল।'),
}
