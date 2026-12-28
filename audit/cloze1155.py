"""Batch 1155: why each cloze blank takes the word it takes."""

EXPL = {
0: ("'Famous for' is the fixed phrase for a place known for something, and the gap needs an adjective after 'is'. 'Foolish', "
    "'foreign' and 'fragile' are adjectives too, but none of them is used with 'for its tea gardens'.",
    "'Famous for' অৰ্থাৎ কিবা এটাৰ বাবে বিখ্যাত, আৰু 'is' ৰ পিছত বিশেষণ লাগে। 'Foolish', 'foreign' আৰু 'fragile' বিশেষণ "
    "হলেও 'for its tea gardens' ৰ লগত ব্যৱহাৰ নহয়।"),
1: ("The subject 'the state' is third person singular and the sentence states a general fact, so the present simple takes -s: "
    "'produces'. 'Produce' goes with a plural subject, 'produced' puts the fact in the past and 'producing' needs a helper verb.",
    "'The state' তৃতীয় পুৰুষ একবচন আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'produces'। 'Produce' বহুবচন "
    "কৰ্তাৰ লগত, 'produced' অতীত কালত আৰু 'producing' ৰ লগত সহায়ক ক্ৰিয়া লাগে।"),
2: ("'Climate' is the weather pattern of a region over the years, which is what 'with heavy rainfall and high humidity' "
    "describes. 'Climb' is a verb, 'climax' means the peak of a story and 'clime' is a poetic word for a land.",
    "'Climate' অৰ্থাৎ বছৰজুৰি এটা অঞ্চলৰ বতৰৰ ধৰণ, যি 'heavy rainfall and high humidity' ৰ পৰা বুজা যায়। 'Climb' ক্ৰিয়া, "
    "'climax' কাহিনীৰ চৰম সীমা আৰু 'clime' কবিতাত ব্যৱহৃত দেশবাচক শব্দ।"),
3: ("Tea needs heavy 'rainfall', the rain that falls over the region, and the passage pairs it with humidity. 'Snowfall' does "
    "not occur in Assam's plains, while 'sunshine' and 'wind' alone cannot make a place humid.",
    "চাহৰ বাবে প্ৰচুৰ 'rainfall' অৰ্থাৎ বৰষুণ লাগে, আৰু অনুচ্ছেদে ইয়াক আৰ্দ্ৰতাৰ লগত জুৰিছে। অসমৰ সমতলত 'snowfall' নহয়, "
    "আৰু অকল 'sunshine' বা 'wind' ৰ পৰা আৰ্দ্ৰতা নহয়।"),
4: ("'Suitable for' means fit for a purpose, and the sentence says the climate is fit for tea. 'Possible' would need a "
    "different structure, 'visible' means able to be seen and 'terrible' gives the opposite sense to the passage.",
    "'Suitable for' অৰ্থাৎ কাম এটাৰ বাবে উপযুক্ত, আৰু বাক্যই কয় যে জলবায়ু চাহৰ বাবে উপযুক্ত। 'Possible' ৰ বেলেগ গঠন লাগে, "
    "'visible' অৰ্থাৎ দেখা যায় আৰু 'terrible' অনুচ্ছেদৰ অৰ্থৰ বিপৰীত।"),
5: ("'Workers' are the people who work, and the next sentence says 'they pluck the leaves'. 'Walkers', 'writers' and "
    "'winners' are people too, but none of them is the word for the labour in a tea garden.",
    "'Workers' অৰ্থাৎ শ্ৰমিকসকল, আৰু পিছৰ বাক্যই কয় 'they pluck the leaves'। 'Walkers', 'writers' আৰু 'winners' ৰ মানুহক "
    "বুজায় যদিও চাহ বাগিচাৰ শ্ৰমিকৰ শব্দ নহয়।"),
6: ("After 'they' the verb stays in its plain present form, so 'pluck' is right, and plucking is the first of the two things "
    "the workers do. 'Plucks' belongs to a singular subject, 'plucked' to the past and 'plucking' to a progressive.",
    "'They' ৰ পিছত ক্ৰিয়াৰ সাধাৰণ বৰ্তমান ৰূপ 'pluck' হয়, আৰু শ্ৰমিকসকলে কৰা প্ৰথম কামেই চিঙা। 'Plucks' একবচন কৰ্তাৰ, "
    "'plucked' অতীতৰ আৰু 'plucking' ঘটমান অৱস্থাৰ।"),
7: ("The two verbs are joined by 'and' and must share the same form, so the second is 'send' like 'pluck'. 'Sends' is "
    "singular, 'sent' is past and 'sending' would break the parallel with 'pluck'.",
    "দুটা ক্ৰিয়া 'and' ৰে জোৰা লগা, সেয়ে ৰূপ একে হ'ব লাগে, অৰ্থাৎ 'pluck' ৰ দৰে 'send'। 'Sends' একবচন, 'sent' অতীত আৰু "
    "'sending' য়ে 'pluck' ৰ সমান্তৰালতা ভাঙে।"),
8: ("Tea is 'packed' before it is sold, so the past participle of the passive 'is ... and sold' is needed. 'Picked' is close "
    "in meaning but the sentence already covers plucking, and 'pecked' and 'parked' are unrelated words.",
    "চাহ বিক্ৰীৰ আগতে 'packed' অৰ্থাৎ পেকিং কৰা হয়, সেয়ে 'is ... and sold' ৰ নিষ্ক্ৰিয় গঠনত অতীত কৃদন্ত লাগে। 'Picked' "
    "অৰ্থত ওচৰ যদিও চিঙাৰ কথা আগতেই কৈছে, আৰু 'pecked' তথা 'parked' অসম্পৰ্কিত।"),
9: ("'Around the world' is the fixed phrase for all over the world. 'Across' would need 'across the world' with a different "
    "sense of crossing, 'along' means beside and 'among' needs a plural group of things, not 'the world'.",
    "'Around the world' অৰ্থাৎ গোটেই বিশ্ব — এইটোৱেই স্থিৰ বাকভংগী। 'Across' ৰ অৰ্থ পাৰ হোৱা, 'along' অৰ্থাৎ কাষেদি আৰু "
    "'among' ৰ লগত বহুবচন গোট লাগে, 'the world' নহয়।"),
10: ("The gap is the subject of 'earns', so a noun is needed, and the tea business that earns foreign exchange is the "
     "'industry'. 'Industrious' is an adjective, 'industrial' describes a kind of activity and 'industrialist' is a person.",
     "ৰিক্ত ঠাই 'earns' ৰ কৰ্তা, সেয়ে বিশেষ্য লাগে, আৰু বিদেশী মুদ্ৰা অৰ্জন কৰা চাহ ব্যৱসায়েই 'industry'। 'Industrious' "
     "বিশেষণ, 'industrial' এক ধৰণৰ কাম আৰু 'industrialist' এজন ব্যক্তি।"),
11: ("Foreign 'exchange' is the money a country earns from exports, which is what the sentence names. 'Change' is a different "
     "noun, 'charge' is a fee and 'challenge' is a difficulty, so none of them fits 'foreign'.",
     "Foreign 'exchange' অৰ্থাৎ ৰপ্তানিৰ পৰা অৰ্জিত বৈদেশিক মুদ্ৰা, বাক্যই তাকেই কয়। 'Change' আন বিশেষ্য, 'charge' মাচুল "
     "আৰু 'challenge' অসুবিধা, সেয়ে এটাও 'foreign' ৰ লগত নাখায়।"),
12: ("'Low wages' is the standard phrase for pay that is too small, and the passage lists it as a problem. 'Slow' describes "
     "speed, 'grow' is a verb and 'glow' is a light, so only 'low' can qualify wages.",
     "'Low wages' অৰ্থাৎ কম মজুৰি — এইটোৱেই প্ৰচলিত বাকভংগী, আৰু অনুচ্ছেদে ইয়াক সমস্যা হিচাপে কয়। 'Slow' গতিৰ, 'grow' "
     "ক্ৰিয়া আৰু 'glow' পোহৰ, সেয়ে কেৱল 'low' য়ে মজুৰিৰ বিশেষণ হয়।"),
13: ("'Climate change' is the fixed term for the long-term shift in weather, and it is the second problem named. 'Chance', "
     "'charge' and 'chain' are nouns that do not go with 'climate' in this sense.",
     "'Climate change' অৰ্থাৎ জলবায়ুৰ দীৰ্ঘম্যাদী পৰিৱৰ্তন — এইটোৱেই স্থিৰ পৰিভাষা, আৰু ইয়াৰ দ্বিতীয় সমস্যা। 'Chance', "
     "'charge' আৰু 'chain' এনে বিশেষ্য যি এই অৰ্থত 'climate' ৰ লগত নাখায়।"),
14: ("'Is taking steps' is the present progressive of a government action going on now, so 'taking' is right. 'Making', "
     "'doing' and 'giving' do not combine with 'steps' in this idiom.",
     "'Is taking steps' অৰ্থাৎ চৰকাৰে এতিয়া পদক্ষেপ লৈ আছে — এই ঘটমান বৰ্তমানত 'taking' হয়। 'Making', 'doing' আৰু "
     "'giving' এই বাকভংগীত 'steps' ৰ লগত নাখায়।"),
15: ("'Living conditions' means the conditions in which people live, which is what the sentence wants to improve. 'Leaving', "
     "'loving' and 'lifting' are other -ing forms that cannot qualify 'conditions' here.",
     "'Living conditions' অৰ্থাৎ মানুহে জীয়াই থকা পৰিৱেশ, যাক উন্নত কৰাৰ কথা বাক্যই কয়। 'Leaving', 'loving' আৰু 'lifting' "
     "আন -ing ৰূপ, যি ইয়াত 'conditions' ৰ বিশেষণ নহয়।"),
16: ("The gap is the subject of 'will make', so it needs a noun, and good 'management' is what strengthens an industry. "
     "'Managing' is a participle, 'manager' is one person and 'managed' is a past verb.",
     "ৰিক্ত ঠাই 'will make' ৰ কৰ্তা, সেয়ে বিশেষ্য লাগে, আৰু ভাল 'management' অৰ্থাৎ পৰিচালনাই উদ্যোগ সবল কৰে। 'Managing' "
     "কৃদন্ত, 'manager' এজন ব্যক্তি আৰু 'managed' অতীত ক্ৰিয়া।"),
17: ("'One of the largest rivers' is the usual way of ranking a river by size, and the Brahmaputra is among the biggest in "
     "Asia. 'Longest' would rank it by length, 'highest' is for mountains and 'deepest' for depth, so largest fits the sense.",
     "'One of the largest rivers' অৰ্থাৎ আকাৰত আটাইতকৈ ডাঙৰবোৰৰ এটা, আৰু ব্ৰহ্মপুত্ৰ এছিয়াৰ অন্যতম ডাঙৰ নদী। 'Longest' "
     "দৈৰ্ঘ্যৰ, 'highest' পৰ্বতৰ আৰু 'deepest' গভীৰতাৰ, সেয়ে 'largest' খাপ খায়।"),
18: ("'It' is the river, a third person singular subject, and the sentence describes what the river does, so the present "
     "simple is 'enters'. 'Enter' is plural, 'entered' is past and 'entering' needs 'is' before it.",
     "'It' অৰ্থাৎ নদী, তৃতীয় পুৰুষ একবচন কৰ্তা, আৰু বাক্যই নদীয়ে কৰা কাম কয়, সেয়ে বৰ্তমান কালত 'enters' হয়। 'Enter' "
     "বহুবচন, 'entered' অতীত আৰু 'entering' ৰ আগত 'is' লাগে।"),
19: ("'Flows through the state' means it runs from one side of the state to the other, which is the sense of 'through'. "
     "'Threw' is a past verb, 'thorough' is an adjective meaning complete and 'though' is a conjunction.",
     "'Flows through the state' অৰ্থাৎ ৰাজ্যখনৰ মাজেদি বৈ যায়, যি 'through' ৰ অৰ্থ। 'Threw' অতীত ক্ৰিয়া, 'thorough' "
     "অৰ্থাৎ সম্পূৰ্ণ (বিশেষণ) আৰু 'though' সংযোগ অব্যয়।"),
20: ("The river is the singular subject and the sentence states a general fact, so the verb takes -s: 'supports'. 'Support' "
     "is for a plural subject, 'supported' is past and 'supporting' would need an auxiliary verb.",
     "নদী একবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'supports'। 'Support' বহুবচন কৰ্তাৰ, 'supported' "
     "অতীত আৰু 'supporting' ৰ লগত সহায়ক ক্ৰিয়া লাগে।"),
21: ("'Often' marks a repeated event in the present, so the present simple with -s is needed: 'overflows'. 'Overflow' is "
     "plural, 'overflowing' needs 'is' and 'overflowed' would put the yearly flood in the past.",
     "'Often' ৰ পৰা বৰ্তমান কালৰ পুনৰাবৃত্তি বুজা যায়, সেয়ে -s ৰে বৰ্তমান ৰূপ 'overflows' লাগে। 'Overflow' বহুবচনৰ, "
     "'overflowing' ৰ আগত 'is' লাগে আৰু 'overflowed' য়ে বাৰ্ষিক বানক অতীতলৈ ঠেলে।"),
22: ("The gap is the object of 'causes', so a noun is needed, and an overflowing river causes 'floods'. 'Flood' is singular, "
     "'flooding' is the process and 'flooded' is a past verb or participle.",
     "ৰিক্ত ঠাই 'causes' ৰ কৰ্ম, সেয়ে বিশেষ্য লাগে, আৰু উপচি পৰা নদীয়ে 'floods' অৰ্থাৎ বানপানী আনে। 'Flood' একবচন, "
     "'flooding' প্ৰক্ৰিয়া আৰু 'flooded' অতীত ক্ৰিয়া বা কৃদন্ত।"),
23: ("People build on 'higher ground' so that the water stays below them, and the comparative is needed because the ground is "
     "compared with the flooded land. 'High' is the plain form, 'highest' the superlative and 'highly' an adverb.",
     "মানুহে 'higher ground' অৰ্থাৎ ওখ মাটিত ঘৰ সাজে যাতে পানী তলত থাকে, আৰু বানপানীত ডুবা মাটিৰ লগত তুলনা হোৱা বাবে "
     "তুলনামূলক ৰূপ লাগে। 'High' সাধাৰণ, 'highest' অতি উত্তম আৰু 'highly' ক্ৰিয়া বিশেষণ।"),
24: ("'Boats' is a plural subject and the sentence is a general statement, so the plain present 'carry' is right. 'Carries' "
     "goes with a singular subject, 'carried' is past and 'carrying' would need 'are'.",
     "'Boats' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ কথা কয়, সেয়ে সাধাৰণ বৰ্তমান 'carry' হয়। 'Carries' একবচন কৰ্তাৰ, 'carried' "
     "অতীত আৰু 'carrying' ৰ আগত 'are' লাগে।"),
25: ("'Famous for its islands' means the river is well known for them, and Majuli is the example given. 'Foolish', 'foreign' "
     "and 'fragile' cannot describe a river's reputation in this phrase.",
     "'Famous for its islands' অৰ্থাৎ দ্বীপৰ বাবে বিখ্যাত, আৰু মাজুলী তাৰ উদাহৰণ। 'Foolish', 'foreign' আৰু 'fragile' য়ে এই "
     "বাকভংগীত নদীৰ খ্যাতি বুজাব নোৱাৰে।"),
26: ("'Despite the floods' means in spite of them, which is the contrast the sentence needs before 'remains the source of "
     "life'. 'Because' would give a reason, 'Unless' a condition and 'Although' needs a clause, not a noun phrase.",
     "'Despite the floods' অৰ্থাৎ বানপানীৰ সত্ত্বেও, যি 'remains the source of life' ৰ আগত প্ৰয়োজনীয় বিপৰীত ভাব। 'Because' "
     "কাৰণ দিয়ে, 'Unless' চৰ্ত দিয়ে আৰু 'Although' ৰ লগত উপবাক্য লাগে, বিশেষ্য পদবন্ধ নহয়।"),
27: ("The river is the 'source of life', the place from which life comes, which is the point of the paragraph. 'Sauce' is "
     "food, 'course' is a direction or a dish and 'cause' is a reason, so source is the noun here.",
     "নদী হৈছে 'source of life' অৰ্থাৎ জীৱনৰ উৎস, যাৰ পৰা জীৱন আহে, আৰু এইটোৱেই অনুচ্ছেদৰ মূল কথা। 'Sauce' খাদ্য, "
     "'course' দিশ বা খাদ্যৰ অংশ আৰু 'cause' কাৰণ, সেয়ে ইয়াত 'source' বিশেষ্য।"),
28: ("'Irrigation' is the supply of water to farmland through channels, which the river makes possible beside drinking water. "
     "'Irritation' is annoyance, 'irrigate' is the verb and 'irritating' an adjective.",
     "'Irrigation' অৰ্থাৎ খালেৰে খেতি-পথাৰলৈ পানী যোগোৱা, যি খোৱা পানীৰ লগতে নদীয়ে সম্ভৱ কৰে। 'Irritation' বিৰক্তি, "
     "'irrigate' ক্ৰিয়া আৰু 'irritating' বিশেষণ।"),
29: ("'Is building embankments' is the present progressive of work in progress, so 'building' is needed after 'is'. 'Build' "
     "and 'builds' are finite forms and 'built' would make it a finished past action.",
     "'Is building embankments' অৰ্থাৎ এতিয়া বান্ধ সজা কাম চলি আছে, সেয়ে 'is' ৰ পিছত 'building' লাগে। 'Build' আৰু "
     "'builds' সমাপিকা ৰূপ আৰু 'built' য়ে কামটো অতীতত শেষ হোৱা বুজায়।"),
30: ("The gap is the object of 'control', so a noun is needed, and embankments are built to control 'floods'. 'Flood' is "
     "singular, 'flooding' is the process and 'flooded' is a participle, so the plural noun is right.",
     "ৰিক্ত ঠাই 'control' ৰ কৰ্ম, সেয়ে বিশেষ্য লাগে, আৰু বান্ধ 'floods' অৰ্থাৎ বানপানী নিয়ন্ত্ৰণৰ বাবে সজা হয়। 'Flood' "
     "একবচন, 'flooding' প্ৰক্ৰিয়া আৰু 'flooded' কৃদন্ত, সেয়ে বহুবচন বিশেষ্যই শুদ্ধ।"),
31: ("'Must' is a modal and is always followed by the plain verb, so 'keep' is correct. 'Kept' is past, 'keeps' carries a "
     "singular -s and 'keeping' cannot follow a modal.",
     "'Must' এটা সহায়ক ক্ৰিয়া আৰু ইয়াৰ পিছত সদায় ক্ৰিয়াৰ সাধাৰণ ৰূপ আহে, সেয়ে 'keep' শুদ্ধ। 'Kept' অতীত, 'keeps' ত "
     "একবচনৰ -s আছে আৰু 'keeping' সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
32: ("'Pollution' is a singular subject and the sentence states a general fact, so the verb takes -s: 'harms'. 'Harm' is "
     "plural, 'harmed' is past and 'harming' needs 'is' before it.",
     "'Pollution' একবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'harms'। 'Harm' বহুবচন, 'harmed' অতীত "
     "আৰু 'harming' ৰ আগত 'is' লাগে।"),
33: ("'A clean river benefits everyone' is a general truth with a singular subject, so the -s form is right. 'Benefit' is "
     "plural, 'benefited' is past and 'benefiting' would need an auxiliary.",
     "'A clean river benefits everyone' এটা সাধাৰণ সত্য আৰু কৰ্তা একবচন, সেয়ে -s ৰূপ শুদ্ধ। 'Benefit' বহুবচন, 'benefited' "
     "অতীত আৰু 'benefiting' ৰ লগত সহায়ক ক্ৰিয়া লাগে।"),
34: ("The gap stands before the noun 'event' and describes it, so an adjective is needed, and a fair is a 'joyful' event. "
     "'Joy' is the noun, 'enjoy' a verb and 'joyfully' an adverb, so none of them can qualify 'event'.",
     "ৰিক্ত ঠাই 'event' বিশেষ্যৰ আগত আৰু তাক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু মেলা এটা 'joyful' অনুষ্ঠান। 'Joy' বিশেষ্য, "
     "'enjoy' ক্ৰিয়া আৰু 'joyfully' ক্ৰিয়া বিশেষণ, সেয়ে এটাও 'event' ৰ বিশেষণ নহয়।"),
35: ("'People' is a plural subject, so the plain present 'come' is used for a regular happening. 'Comes' carries a singular "
     "-s, 'came' shifts the fair to the past and 'coming' would need 'are'.",
     "'People' বহুবচন কৰ্তা, সেয়ে নিয়মীয়া ঘটনাৰ বাবে সাধাৰণ বৰ্তমান 'come' ব্যৱহাৰ হয়। 'Comes' ত একবচনৰ -s, 'came' য়ে "
     "মেলাক অতীতলৈ নিয়ে আৰু 'coming' ৰ আগত 'are' লাগে।"),
36: ("The gap describes 'clothes', so an adjective is required, and 'colourful clothes' means bright clothes. 'Colour' is the "
     "noun, 'coloured' means having a colour and 'colouring' is the act of adding colour.",
     "ৰিক্ত ঠাই 'clothes' ক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু 'colourful clothes' অৰ্থাৎ ৰঙীন কাপোৰ। 'Colour' বিশেষ্য, "
     "'coloured' অৰ্থাৎ ৰং দিয়া আৰু 'colouring' ৰং কৰাৰ কাম।"),
37: ("'Shopkeepers' is plural and the sentence describes what they regularly do, so the plain present 'sell' is right. "
     "'Sells' is singular, 'sold' is past and 'selling' would need 'are'.",
     "'Shopkeepers' বহুবচন আৰু বাক্যই তেওঁলোকে নিয়মীয়াকৈ কৰা কাম কয়, সেয়ে সাধাৰণ বৰ্তমান 'sell' শুদ্ধ। 'Sells' একবচন, "
     "'sold' অতীত আৰু 'selling' ৰ আগত 'are' লাগে।"),
38: ("'Children' is a plural subject, so the plain present 'run' is used for what they do at the fair. 'Runs' is singular, "
     "'ran' is past and 'running' needs 'are' before it.",
     "'Children' বহুবচন কৰ্তা, সেয়ে মেলাত তেওঁলোকে কৰা কামৰ বাবে সাধাৰণ বৰ্তমান 'run' ব্যৱহাৰ হয়। 'Runs' একবচন, 'ran' অতীত "
     "আৰু 'running' ৰ আগত 'are' লাগে।"),
39: ("'The fair' is a singular subject and the sentence states a general fact, so the verb takes -s: 'offers'. 'Offer' is "
     "plural, 'offered' is past and 'offering' would need 'is'.",
     "'The fair' একবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'offers'। 'Offer' বহুবচন, 'offered' অতীত "
     "আৰু 'offering' ৰ আগত 'is' লাগে।"),
40: ("'Farmers' is a plural subject, so the plain present 'bring' is needed, and it matches the general description of the "
     "fair. 'Brings' is singular, 'brought' is past and 'bringing' would need 'are'.",
     "'Farmers' বহুবচন কৰ্তা, সেয়ে সাধাৰণ বৰ্তমান 'bring' লাগে, আৰু ই মেলাৰ সাধাৰণ বৰ্ণনাৰ লগত মিলে। 'Brings' একবচন, "
     "'brought' অতীত আৰু 'bringing' ৰ আগত 'are' লাগে।"),
41: ("The gap needs a noun after 'a good', and 'opportunity' is the chance to meet old friends. 'Opportune' is an adjective, "
     "'opportunist' is a person and 'opportunely' an adverb, so only the noun fits.",
     "ৰিক্ত ঠাইত 'a good' ৰ পিছত বিশেষ্য লাগে, আৰু 'opportunity' অৰ্থাৎ পুৰণি বন্ধুক লগ পোৱাৰ সুযোগ। 'Opportune' বিশেষণ, "
     "'opportunist' ব্যক্তি আৰু 'opportunely' ক্ৰিয়া বিশেষণ, সেয়ে কেৱল বিশেষ্য খাপ খায়।"),
42: ("The place where a fair is held is the 'fairground', and the sentence says it must be kept clean. 'Fair' is the event "
     "itself, 'ground' is the earth and 'fairly' is an adverb meaning justly.",
     "মেলা বহা ঠাইক 'fairground' অৰ্থাৎ মেলা চোতাল বোলা হয়, আৰু বাক্যই কয় যে ইয়াক পৰিষ্কাৰ ৰাখিব লাগে। 'Fair' মেলা, "
     "'ground' মাটি আৰু 'fairly' ন্যায্যভাৱে বুজোৱা ক্ৰিয়া বিশেষণ।"),
43: ("'Litter' is an uncountable singular subject and the sentence states a general fact, so the verb takes -s: 'spoils'. "
     "'Spoil' is plural, 'spoiled' is past and 'spoiling' needs 'is'.",
     "'Litter' একবচন কৰ্তা (অগণনীয়) আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'spoils'। 'Spoil' বহুবচন, "
     "'spoiled' অতীত আৰু 'spoiling' ৰ আগত 'is' লাগে।"),
44: ("'Volunteers' is plural, so the plain present 'spread' is right, and 'spread' is the same in all forms except the "
     "-s one. 'Spreads' is singular, 'spreading' needs 'are' and 'spreaded' is not an English form.",
     "'Volunteers' বহুবচন, সেয়ে সাধাৰণ বৰ্তমান 'spread' শুদ্ধ, আৰু 'spread' ৰ -s ৰ বাহিৰে আন ৰূপ একেই। 'Spreads' একবচন, "
     "'spreading' ৰ আগত 'are' লাগে আৰু 'spreaded' ইংৰাজীত নাই।"),
45: ("'The fair' is a singular subject, so the present simple takes -s: 'creates', and the sentence states a general effect. "
     "'Create' is plural, 'created' is past and 'creating' would need 'is'.",
     "'The fair' একবচন কৰ্তা, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'creates', আৰু বাক্যই সাধাৰণ প্ৰভাৱ কয়। 'Create' বহুবচন, "
     "'created' অতীত আৰু 'creating' ৰ আগত 'is' লাগে।"),
46: ("The subject 'it' is singular and refers to the fair, so the verb takes -s: 'boosts'. 'Boost' is plural, 'boosted' is "
     "past and 'boosting' would need 'is'.",
     "'It' একবচন কৰ্তা আৰু ই মেলাক বুজায়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'boosts'। 'Boost' বহুবচন, 'boosted' অতীত আৰু 'boosting' "
     "ৰ আগত 'is' লাগে।"),
47: ("'Everyone' takes a singular verb even though it means many people, so 'looks' is right. 'Look' would go with 'they', "
     "'looked' is past and 'looking' needs 'is'.",
     "'Everyone' ৰ অৰ্থ বহুতো মানুহ যদিও ক্ৰিয়া একবচন হয়, সেয়ে 'looks' শুদ্ধ। 'Look' 'they' ৰ লগত, 'looked' অতীত আৰু "
     "'looking' ৰ আগত 'is' লাগে।"),
48: ("The gap describes 'part', so an adjective is needed, and 'a vital part' means an essential part of village culture. "
     "'Vitality' is the noun, 'vitally' an adverb and 'vitals' a plural noun for organs.",
     "ৰিক্ত ঠাই 'part' ক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু 'a vital part' অৰ্থাৎ গ্ৰাম্য সংস্কৃতিৰ অত্যাৱশ্যক অংগ। "
     "'Vitality' বিশেষ্য, 'vitally' ক্ৰিয়া বিশেষণ আৰু 'vitals' অংগবাচক বহুবচন বিশেষ্য।"),
49: ("'Such fairs' is a plural subject, so the plain present 'keep' is used for a general truth. 'Keeps' is singular, "
     "'kept' is past and 'keeping' would need 'are'.",
     "'Such fairs' বহুবচন কৰ্তা, সেয়ে সাধাৰণ সত্যৰ বাবে সাধাৰণ বৰ্তমান 'keep' ব্যৱহাৰ হয়। 'Keeps' একবচন, 'kept' অতীত আৰু "
     "'keeping' ৰ আগত 'are' লাগে।"),
50: ("'They' is plural and refers to the fairs, so the plain present 'bring' is needed. 'Brings' is singular, 'brought' is "
     "past and 'bringing' would need 'are'.",
     "'They' বহুবচন আৰু মেলাসমূহক বুজায়, সেয়ে সাধাৰণ বৰ্তমান 'bring' লাগে। 'Brings' একবচন, 'brought' অতীত আৰু 'bringing' ৰ "
     "আগত 'are' লাগে।"),
51: ("The gap follows 'are' and describes 'trees', so an adjective is needed, and trees are 'essential' to the environment. "
     "'Essence' is the noun, 'essentially' an adverb and 'essentiality' the abstract noun, so only the adjective fits.",
     "ৰিক্ত ঠাই 'are' ৰ পিছত আৰু 'trees' ক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু গছ পৰিৱেশৰ বাবে 'essential' অৰ্থাৎ "
     "অপৰিহাৰ্য। 'Essence' বিশেষ্য, 'essentially' ক্ৰিয়া বিশেষণ আৰু 'essentiality' ভাৱবাচক বিশেষ্য, সেয়ে কেৱল বিশেষণ খাপ খায়।"),
52: ("'They' is plural and the sentence states a general fact about trees, so the plain present 'absorb' is right. 'Absorbs' "
     "is singular, 'absorbed' is past and 'absorbing' would need 'are'.",
     "'They' বহুবচন আৰু বাক্যই গছৰ সাধাৰণ গুণ কয়, সেয়ে সাধাৰণ বৰ্তমান 'absorb' শুদ্ধ। 'Absorbs' একবচন, 'absorbed' অতীত আৰু "
     "'absorbing' ৰ আগত 'are' লাগে।"),
53: ("'Their roots' is a plural subject, so the plain present 'hold' is used for what roots do. 'Holds' is singular, 'held' "
     "is past and 'holding' would need 'are'.",
     "'Their roots' বহুবচন কৰ্তা, সেয়ে শিপাই কৰা কামৰ বাবে সাধাৰণ বৰ্তমান 'hold' ব্যৱহাৰ হয়। 'Holds' একবচন, 'held' অতীত আৰু "
     "'holding' ৰ আগত 'are' লাগে।"),
54: ("'Trees' is a plural subject and the sentence describes a general fact, so the plain present 'provide' is right. "
     "'Provides' is singular, 'provided' is past and 'providing' would need 'are'.",
     "'Trees' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'provide' শুদ্ধ। 'Provides' একবচন, 'provided' অতীত "
     "আৰু 'providing' ৰ আগত 'are' লাগে।"),
55: ("After 'they also' the verb stays in its plain present form, so 'give' is right. 'Gives' is singular, 'gave' is past "
     "and 'given' is a past participle that cannot stand alone here.",
     "'They also' ৰ পিছত ক্ৰিয়াৰ সাধাৰণ বৰ্তমান ৰূপ 'give' হয়। 'Gives' একবচন, 'gave' অতীত আৰু 'given' অতীত কৃদন্ত যি ইয়াত "
     "অকলশৰে থাকিব নোৱাৰে।"),
56: ("The sentence turns against the good points just listed, so the linker of contrast 'However' is needed. 'Therefore' and "
     "'Moreover' add to the argument, 'Otherwise' gives an alternative and 'Because' gives a reason.",
     "বাক্যই আগত কোৱা ভাল দিশৰ বিপৰীতে কথা কয়, সেয়ে বিপৰীত ভাবৰ সংযোগী 'However' লাগে। 'Therefore' আৰু 'Moreover' য়ে "
     "যুক্তি যোগ কৰে, 'Otherwise' বিকল্প দিয়ে আৰু 'Because' কাৰণ দিয়ে।"),
57: ("'Deforestation' is a singular subject, so the present simple takes -s: 'changes', and the sentence states a general "
     "effect. 'Change' is plural, 'changed' is past and 'changing' would need 'is'.",
     "'Deforestation' একবচন কৰ্তা, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'changes', আৰু বাক্যই সাধাৰণ প্ৰভাৱ কয়। 'Change' বহুবচন, "
     "'changed' অতীত আৰু 'changing' ৰ আগত 'is' লাগে।"),
58: ("The subject 'it' refers to deforestation and is singular, so the verb takes -s: 'harms'. 'Harm' is plural, 'harmed' is "
     "past and 'harming' would need 'is'.",
     "'It' য়ে বন কটা বুজায় আৰু একবচন, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'harms'। 'Harm' বহুবচন, 'harmed' অতীত আৰু 'harming' ৰ আগত "
     "'is' লাগে।"),
59: ("'Must' is a modal and takes the plain verb after it, so 'plant' is correct. 'Plants' carries a singular -s, 'planted' "
     "is past and 'planting' cannot follow a modal.",
     "'Must' সহায়ক ক্ৰিয়া আৰু ইয়াৰ পিছত সাধাৰণ ক্ৰিয়াৰ ৰূপ আহে, সেয়ে 'plant' শুদ্ধ। 'Plants' ত একবচনৰ -s, 'planted' অতীত "
     "আৰু 'planting' সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
60: ("'Should' is a modal, so the verb after it stays plain: 'participate'. 'Participates' is singular, 'participated' is past "
     "and 'participating' cannot follow a modal.",
     "'Should' সহায়ক ক্ৰিয়া, সেয়ে ইয়াৰ পিছত ক্ৰিয়াৰ সাধাৰণ ৰূপ 'participate' হয়। 'Participates' একবচন, 'participated' অতীত "
     "আৰু 'participating' সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
61: ("'Is ... strict laws' is the present progressive of an action going on, so the -ing form 'making' is needed after 'is'. "
     "'Make' and 'makes' are finite forms and 'made' would put the action in the past.",
     "'Is ... strict laws' চলি থকা কামৰ ঘটমান বৰ্তমান, সেয়ে 'is' ৰ পিছত -ing ৰূপ 'making' লাগে। 'Make' আৰু 'makes' সমাপিকা "
     "ৰূপ আৰু 'made' য়ে কামটো অতীতলৈ নিয়ে।"),
62: ("The gap follows 'a' and is the object of 'has', so a singular noun is needed: 'duty'. 'Duties' is plural, 'dutiful' an "
     "adjective and 'dutifully' an adverb.",
     "ৰিক্ত ঠাই 'a' ৰ পিছত আৰু 'has' ৰ কৰ্ম, সেয়ে একবচন বিশেষ্য লাগে: 'duty'। 'Duties' বহুবচন, 'dutiful' বিশেষণ আৰু "
     "'dutifully' ক্ৰিয়া বিশেষণ।"),
63: ("'A small action' is a single act that has a big effect, which is the sense the sentence needs after 'a small'. 'Act' is "
     "the deed itself, 'acting' is the art of performing and 'acted' is a past verb.",
     "'A small action' অৰ্থাৎ সৰু কাৰ্য যাৰ প্ৰভাৱ ডাঙৰ, আৰু 'a small' ৰ পিছত এই অৰ্থটোৱেই লাগে। 'Act' কামটো, 'acting' "
     "অভিনয়ৰ কলা আৰু 'acted' অতীত ক্ৰিয়া।"),
64: ("The subject 'it' refers to planting a tree and is singular, so the verb takes -s: 'takes'. 'Take' is plural, 'took' is "
     "past and 'taking' would need 'is'.",
     "'It' য়ে গছ ৰোপণ কৰাক বুজায় আৰু একবচন, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'takes'। 'Take' বহুবচন, 'took' অতীত আৰু 'taking' ৰ "
     "আগত 'is' লাগে।"),
65: ("'Trees' is a plural subject and the sentence states a general fact, so the plain present 'keep' is right. 'Keeps' is "
     "singular, 'kept' is past and 'keeping' would need 'are'.",
     "'Trees' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'keep' শুদ্ধ। 'Keeps' একবচন, 'kept' অতীত আৰু "
     "'keeping' ৰ আগত 'are' লাগে।"),
66: ("The gap describes 'earth' before the noun, so an adjective is needed, and a green earth is a 'healthy' one. 'Health' is "
     "the noun, 'healthily' an adverb and 'healthier' a comparative that needs something to compare with.",
     "ৰিক্ত ঠাই বিশেষ্যৰ আগত 'earth' ক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু সেউজ পৃথিৱী 'healthy' অৰ্থাৎ স্বাস্থ্যকৰ। "
     "'Health' বিশেষ্য, 'healthily' ক্ৰিয়া বিশেষণ আৰু 'healthier' তুলনামূলক ৰূপ যাৰ লগত তুলনা লাগে।"),
67: ("'Act now' means act at this moment, which is the urgency the sentence carries. 'Know' and 'knew' are verbs of knowing, "
     "'no' is a negative word and none of them can stand as the time word here.",
     "'Act now' অৰ্থাৎ এতিয়াই কাম কৰা, যি বাক্যৰ খৰধৰ ভাব। 'Know' আৰু 'knew' জনাৰ ক্ৰিয়া, 'no' নঞৰ্থক শব্দ, আৰু এটাও ইয়াত "
     "সময়বাচক শব্দ হ'ব নোৱাৰে।"),
68: ("The gap is the object of 'is a' and must be a noun, and a library is a 'treasure' of knowledge, a store of it. "
     "'Treasurer' is the person who keeps money, 'treasured' is a past verb and 'treasuring' a participle.",
     "ৰিক্ত ঠাই 'is a' ৰ কৰ্ম আৰু বিশেষ্য লাগে, আৰু পুথিভঁৰাল জ্ঞানৰ 'treasure' অৰ্থাৎ ভঁৰাল। 'Treasurer' ধন ৰখীয়া "
     "ব্যক্তি, 'treasured' অতীত ক্ৰিয়া আৰু 'treasuring' কৃদন্ত।"),
69: ("'It' refers to the library and is singular, so the present simple takes -s: 'offers'. 'Offer' is plural, 'offered' is "
     "past and 'offering' would need 'is'.",
     "'It' য়ে পুথিভঁৰালক বুজায় আৰু একবচন, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'offers'। 'Offer' বহুবচন, 'offered' অতীত আৰু "
     "'offering' ৰ আগত 'is' লাগে।"),
70: ("'Students' is a plural subject and the sentence states a general fact, so the plain present 'go' is right. 'Goes' is "
     "singular, 'went' is past and 'going' would need 'are'.",
     "'Students' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'go' শুদ্ধ। 'Goes' একবচন, 'went' অতীত আৰু "
     "'going' ৰ আগত 'are' লাগে।"),
71: ("The gap describes 'atmosphere', so an adjective is needed, and a 'quiet' atmosphere helps concentration. 'Quite' means "
     "fairly, 'quit' is a verb and 'quilt' is a bed cover, so none of them describes an atmosphere.",
     "ৰিক্ত ঠাই 'atmosphere' ক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু 'quiet' অৰ্থাৎ নীৰৱ পৰিৱেশে মনোযোগ বঢ়ায়। 'Quite' "
     "অৰ্থাৎ বৰ, 'quit' ক্ৰিয়া আৰু 'quilt' কম্বল, সেয়ে এটাও পৰিৱেশৰ বিশেষণ নহয়।"),
72: ("'Must' is a modal and takes the plain verb after it, so 'maintain' is right. 'Maintains' is singular, 'maintained' is "
     "past and 'maintaining' cannot follow a modal.",
     "'Must' সহায়ক ক্ৰিয়া আৰু ইয়াৰ পিছত সাধাৰণ ক্ৰিয়া আহে, সেয়ে 'maintain' শুদ্ধ। 'Maintains' একবচন, 'maintained' অতীত আৰু "
     "'maintaining' সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
73: ("'Should' is a modal, so the verb after it stays plain: 'handle'. 'Handles' is singular, 'handled' is past and "
     "'handling' cannot follow a modal.",
     "'Should' সহায়ক ক্ৰিয়া, সেয়ে ইয়াৰ পিছত ক্ৰিয়াৰ সাধাৰণ ৰূপ 'handle' হয়। 'Handles' একবচন, 'handled' অতীত আৰু "
     "'handling' সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
74: ("'On time' is the fixed phrase for punctually, which is what returning books needs. 'In time' means before it is too "
     "late, 'at time' is not used and 'by time' needs 'the' before it.",
     "'On time' অৰ্থাৎ সময়মতে — এইটোৱেই স্থিৰ বাকভংগী, যি পুথি ঘূৰাই দিয়াৰ বাবে লাগে। 'In time' অৰ্থাৎ অলপ পলম হ'লেও "
     "আগে, 'at time' ব্যৱহাৰ নহয় আৰু 'by time' ৰ আগত 'the' লাগে।"),
75: ("'The librarian' is a singular subject, so the present simple takes -s: 'manages'. 'Manage' is plural, 'managed' is past "
     "and 'managing' would need 'is'.",
     "'The librarian' একবচন কৰ্তা, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'manages'। 'Manage' বহুবচন, 'managed' অতীত আৰু 'managing' ৰ "
     "আগত 'is' লাগে।"),
76: ("'Libraries' is a plural subject and the sentence states a general fact, so the plain present 'keep' is right. 'Keeps' "
     "is singular, 'kept' is past and 'keeping' would need 'are'.",
     "'Libraries' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'keep' শুদ্ধ। 'Keeps' একবচন, 'kept' অতীত আৰু "
     "'keeping' ৰ আগত 'are' লাগে।"),
77: ("'Many libraries' is a plural subject, so the plain present 'provide' is needed for what they do now. 'Provides' is "
     "singular, 'provided' is past and 'providing' would need 'are'.",
     "'Many libraries' বহুবচন কৰ্তা, সেয়ে এতিয়া কৰা কামৰ বাবে সাধাৰণ বৰ্তমান 'provide' লাগে। 'Provides' একবচন, 'provided' "
     "অতীত আৰু 'providing' ৰ আগত 'are' লাগে।"),
78: ("'Online catalogues' is a plural subject, so the plain present 'make' is right. 'Makes' is singular, 'made' is past and "
     "'making' would need 'are'.",
     "'Online catalogues' বহুবচন কৰ্তা, সেয়ে সাধাৰণ বৰ্তমান 'make' শুদ্ধ। 'Makes' একবচন, 'made' অতীত আৰু 'making' ৰ আগত "
     "'are' লাগে।"),
79: ("'Reading in a library' is a singular subject, so the present simple takes -s: 'develops'. 'Develop' is plural, "
     "'developed' is past and 'developing' would need 'is'.",
     "'Reading in a library' একবচন কৰ্তা, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'develops'। 'Develop' বহুবচন, 'developed' অতীত আৰু "
     "'developing' ৰ আগত 'is' লাগে।"),
80: ("The subject 'it' is singular and refers to reading, so the verb takes -s: 'improves'. 'Improve' is plural, 'improved' is "
     "past and 'improving' would need 'is'.",
     "'It' একবচন আৰু পঢ়াক বুজায়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'improves'। 'Improve' বহুবচন, 'improved' অতীত আৰু 'improving' ৰ "
     "আগত 'is' লাগে।"),
81: ("The gap describes 'resource', so an adjective is needed, and a 'valuable' resource is one of great worth. 'Value' is the "
     "noun or verb, 'valued' is a past form and 'valuably' an adverb.",
     "ৰিক্ত ঠাই 'resource' ক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু 'valuable' অৰ্থাৎ বহুমূলীয়া সম্পদ। 'Value' বিশেষ্য বা ক্ৰিয়া, "
     "'valued' অতীত ৰূপ আৰু 'valuably' ক্ৰিয়া বিশেষণ।"),
82: ("'It' refers to the library and is singular, so the verb takes -s: 'serves'. 'Serve' is plural, 'served' is past and "
     "'serving' would need 'is'.",
     "'It' য়ে পুথিভঁৰালক বুজায় আৰু একবচন, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'serves'। 'Serve' বহুবচন, 'served' অতীত আৰু 'serving' ৰ "
     "আগত 'is' লাগে।"),
83: ("'Must' is a modal and takes the plain verb after it, so 'protect' is correct. 'Protects' is singular, 'protected' is "
     "past and 'protecting' cannot follow a modal.",
     "'Must' সহায়ক ক্ৰিয়া আৰু ইয়াৰ পিছত সাধাৰণ ক্ৰিয়া আহে, সেয়ে 'protect' শুদ্ধ। 'Protects' একবচন, 'protected' অতীত আৰু "
     "'protecting' সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
84: ("'They are ... of learning' needs a plural noun after 'are', and libraries are called 'temples' of learning. 'Temple' is "
     "singular, 'templed' an adjective and 'templing' is not a word in use.",
     "'They are ... of learning' ৰ 'are' ৰ পিছত বহুবচন বিশেষ্য লাগে, আৰু পুথিভঁৰালক জ্ঞানৰ 'temples' অৰ্থাৎ মন্দিৰ বোলা হয়। "
     "'Temple' একবচন, 'templed' বিশেষণ আৰু 'templing' প্ৰচলিত শব্দ নহয়।"),
85: ("The passage that follows is about clouds, rain, puddles and umbrellas, so the day was 'rainy'. 'Sunny' contradicts the "
     "dark clouds, and 'windy' and 'cloudy' do not explain the rain that the next sentences describe.",
     "পৰৱৰ্তী অনুচ্ছেদত ডাৱৰ, বৰষুণ, পানী জমা হোৱা আৰু ছাতিৰ কথা, সেয়ে দিনটো 'rainy' অৰ্থাৎ বৰষুণীয়া আছিল। 'Sunny' য়ে "
     "ক'লা ডাৱৰৰ লগত নিমিলে, আৰু 'windy' তথা 'cloudy' য়ে পৰৱৰ্তী বাক্যৰ বৰষুণ ব্যাখ্যা নকৰে।"),
86: ("The story is told in the past, and 'since morning' marks an action that had already gone on before that past moment, so "
     "the past perfect 'had covered' is needed. 'Has' and 'have covered' are present perfects and 'covering' has no helper.",
     "কাহিনীটো অতীত কালত কোৱা হৈছে, আৰু 'since morning' য়ে সেই অতীত সময়ৰ আগৰে পৰা চলি থকা কাম বুজায়, সেয়ে অতীত "
     "পূৰ্ণাঙ্ক 'had covered' লাগে। 'Has' আৰু 'have covered' বৰ্তমান পূৰ্ণাঙ্ক আৰু 'covering' ৰ লগত সহায়ক ক্ৰিয়া নাই।"),
87: ("The narration is in the past, as 'and raincoats' with the following 'laughed' shows, so the past 'carried' is needed. "
     "'Carry' and 'carries' are present forms and 'carrying' would need 'were'.",
     "বৰ্ণনা অতীত কালত, যি পিছৰ 'laughed' ৰ পৰা স্পষ্ট, সেয়ে অতীত ৰূপ 'carried' লাগে। 'Carry' আৰু 'carries' বৰ্তমান কালৰ "
     "আৰু 'carrying' ৰ আগত 'were' লাগে।"),
88: ("'And laughed' is a past verb, and the two verbs are joined, so the first must also be past: 'jumped'. 'Jump' and 'jumps' "
     "are present forms and 'jumping' would need 'were'.",
     "'And laughed' অতীত ক্ৰিয়া, আৰু দুয়ো ক্ৰিয়া জোৰা লগা, সেয়ে প্ৰথমটোও অতীত হ'ব লাগে: 'jumped'। 'Jump' আৰু 'jumps' "
     "বৰ্তমান কালৰ আৰু 'jumping' ৰ আগত 'were' লাগে।"),
89: ("The sentence reports what the rain did that day, so the past 'washed' is needed. 'Wash' and 'washes' are present forms "
     "and 'washing' would need 'was'.",
     "বাক্যই সেই দিনা বৰষুণে কৰা কাম কয়, সেয়ে অতীত ৰূপ 'washed' লাগে। 'Wash' আৰু 'washes' বৰ্তমান কালৰ আৰু 'washing' ৰ "
     "আগত 'was' লাগে।"),
90: ("The second verb shares the subject 'the rain' and must match the past 'washed', so 'cleaned' is right. 'Clean' and "
     "'cleans' are present forms and 'cleaning' would need 'was'.",
     "দ্বিতীয় ক্ৰিয়াৰ কৰ্তাও 'the rain' আৰু ই অতীত 'washed' ৰ লগত মিলিব লাগে, সেয়ে 'cleaned' শুদ্ধ। 'Clean' আৰু 'cleans' "
     "বৰ্তমান কালৰ আৰু 'cleaning' ৰ আগত 'was' লাগে।"),
91: ("'Were ... because' needs an adjective to describe the farmers, and they were 'happy' that their crops got water. "
     "'Happily' is an adverb, 'happiness' a noun and 'happen' a verb.",
     "'Were ... because' ৰ মাজত কৃষকসকলক বৰ্ণনা কৰা বিশেষণ লাগে, আৰু শস্যলৈ পানী পোৱাত তেওঁলোক 'happy' অৰ্থাৎ সুখী আছিল। "
     "'Happily' ক্ৰিয়া বিশেষণ, 'happiness' বিশেষ্য আৰু 'happen' ক্ৰিয়া।"),
92: ("The paragraph narrates a past day, so the past 'caused' is needed for the traffic jams. 'Cause' and 'causes' are present "
     "forms and 'causing' would need 'was'.",
     "অনুচ্ছেদে অতীতৰ এটা দিন বৰ্ণায়, সেয়ে যান-জঁটৰ বাবে অতীত ৰূপ 'caused' লাগে। 'Cause' আৰু 'causes' বৰ্তমান কালৰ আৰু "
     "'causing' ৰ আগত 'was' লাগে।"),
93: ("'Slowly' describes how the buses and cars moved on that past day, so the past 'moved' is right. 'Move' and 'moves' are "
     "present forms and 'moving' would need 'were'.",
     "'Slowly' য়ে সেই অতীত দিনা বাছ-গাড়ীয়ে কেনেকৈ গতি কৰিছিল কয়, সেয়ে অতীত 'moved' শুদ্ধ। 'Move' আৰু 'moves' বৰ্তমান "
     "কালৰ আৰু 'moving' ৰ আগত 'were' লাগে।"),
94: ("'Were ... and had to be closed' is a past passive, so the past participle 'flooded' is needed. 'Flood' and 'floods' are "
     "present forms and 'flooding' cannot follow 'were' in this sense.",
     "'Were ... and had to be closed' অতীত নিষ্ক্ৰিয় গঠন, সেয়ে অতীত কৃদন্ত 'flooded' লাগে। 'Flood' আৰু 'floods' বৰ্তমান "
     "কালৰ আৰু 'flooding' এই অৰ্থত 'were' ৰ পিছত নাহে।"),
95: ("The workers acted on that past day, so the past 'cleared' is needed for the drains. 'Clear' and 'clears' are present "
     "forms and 'clearing' would need 'were'.",
     "শ্ৰমিকসকলে সেই অতীত দিনাই কাম কৰিছিল, সেয়ে নৰ্দমাৰ বাবে অতীত ৰূপ 'cleared' লাগে। 'Clear' আৰু 'clears' বৰ্তমান কালৰ "
     "আৰু 'clearing' ৰ আগত 'were' লাগে।"),
96: ("'Were advised to' is followed by the plain verb, so 'stay' is right. 'Stays' is singular, 'stayed' is past and "
     "'staying' cannot follow 'to' in this pattern.",
     "'Were advised to' ৰ পিছত ক্ৰিয়াৰ সাধাৰণ ৰূপ আহে, সেয়ে 'stay' শুদ্ধ। 'Stays' একবচন, 'stayed' অতীত আৰু 'staying' এই "
     "গঠনত 'to' ৰ পিছত নাহে।"),
97: ("'By evening' fixes a point in the past story, so the past 'stopped' is needed for the rain. 'Stop' and 'stops' are "
     "present forms and 'stopping' would need 'was'.",
     "'By evening' য়ে অতীত কাহিনীৰ এটা সময় নিৰ্ধাৰণ কৰে, সেয়ে বৰষুণৰ বাবে অতীত 'stopped' লাগে। 'Stop' আৰু 'stops' বৰ্তমান "
     "কালৰ আৰু 'stopping' ৰ আগত 'was' লাগে।"),
98: ("'Blew' is the past of 'blow', and the sentence describes the breeze after the rain in the past story. 'Blow' and 'blows' "
     "are present forms and 'blowing' would need 'was'.",
     "'Blew' হৈছে 'blow' ৰ অতীত ৰূপ, আৰু বাক্যই অতীত কাহিনীত বৰষুণৰ পিছৰ বতাহ বৰ্ণায়। 'Blow' আৰু 'blows' বৰ্তমান কালৰ আৰু "
     "'blowing' ৰ আগত 'was' লাগে।"),
99: ("The whole paragraph is in the past, so 'enjoyed' is needed for what everyone did that evening. 'Enjoy' and 'enjoys' are "
     "present forms and 'enjoying' would need 'were'.",
     "গোটেই অনুচ্ছেদ অতীত কালত, সেয়ে সেই সন্ধিয়া সকলোৱে কৰা কামৰ বাবে 'enjoyed' লাগে। 'Enjoy' আৰু 'enjoys' বৰ্তমান কালৰ "
     "আৰু 'enjoying' ৰ আগত 'were' লাগে।"),
100: ("'Had ...' is the past perfect, so the past participle 'refreshed' is needed after it. 'Refresh' and 'refreshes' are "
      "present forms and 'refreshing' cannot follow 'had' in this sense.",
      "'Had ...' অতীত পূৰ্ণাঙ্ক, সেয়ে ইয়াৰ পিছত অতীত কৃদন্ত 'refreshed' লাগে। 'Refresh' আৰু 'refreshes' বৰ্তমান কালৰ আৰু "
      "'refreshing' এই অৰ্থত 'had' ৰ পিছত নাহে।"),
101: ("'Brought ... to nature' needs a noun, and the rain brought 'life' back to nature. 'Live' is a verb, 'lives' is the "
      "plural of life or a verb form and 'living' is an adjective or gerund.",
      "'Brought ... to nature' ৰ মাজত বিশেষ্য লাগে, আৰু বৰষুণে প্ৰকৃতিলৈ 'life' অৰ্থাৎ জীৱন ঘূৰাই আনে। 'Live' ক্ৰিয়া, "
      "'lives' জীৱনৰ বহুবচন বা ক্ৰিয়াৰ ৰূপ আৰু 'living' বিশেষণ বা কৃদন্ত।"),
102: ("'Last summer' places the journey in the past, so the past 'took' is needed. 'Take' and 'takes' are present forms and "
      "'taking' would need 'was'.",
      "'Last summer' য়ে যাত্ৰাটো অতীতলৈ নিয়ে যায়, সেয়ে অতীত ৰূপ 'took' লাগে। 'Take' আৰু 'takes' বৰ্তমান কালৰ আৰু 'taking' ৰ "
      "আগত 'was' লাগে।"),
103: ("The journey is narrated in the past, so the train 'left' the station at six. 'Leave' and 'leaves' are present forms and "
      "'leaving' would need 'was'.",
      "যাত্ৰাৰ বৰ্ণনা অতীত কালত, সেয়ে ৰে'লখনে ছয় বজাত ষ্টেচন এৰিছিল: 'left'। 'Leave' আৰু 'leaves' বৰ্তমান কালৰ আৰু 'leaving' ৰ "
      "আগত 'was' লাগে।"),
104: ("'Last summer' and the whole account are in the past, so 'found' is needed for getting a seat. 'Find' and 'finds' are "
      "present forms and 'finding' would need 'was'.",
      "'Last summer' আৰু গোটেই বৰ্ণনা অতীত কালত, সেয়ে আসন পোৱাৰ বাবে 'found' লাগে। 'Find' আৰু 'finds' বৰ্তমান কালৰ আৰু "
      "'finding' ৰ আগত 'was' লাগে।"),
105: ("'Was ... with passengers' is a past passive, so the past participle 'crowded' is needed. 'Crowd' and 'crowds' are present "
      "forms and 'crowding' cannot follow 'was' here.",
      "'Was ... with passengers' অতীত নিষ্ক্ৰিয় গঠন, সেয়ে অতীত কৃদন্ত 'crowded' লাগে। 'Crowd' আৰু 'crowds' বৰ্তমান কালৰ আৰু "
      "'crowding' ইয়াত 'was' ৰ পিছত নাহে।"),
106: ("The vendors sold tea during that past journey, so the past 'sold' is right. 'Sell' and 'sells' are present forms and "
      "'selling' would need 'were'.",
      "সেই অতীত যাত্ৰাত বিক্ৰেতাই চাহ বিক্ৰী কৰিছিল, সেয়ে অতীত 'sold' শুদ্ধ। 'Sell' আৰু 'sells' বৰ্তমান কালৰ আৰু 'selling' ৰ "
      "আগত 'were' লাগে।"),
107: ("The fields rushed past as the train moved, which happened in the past story, so 'rushed' is needed. 'Rush' and 'rushes' "
      "are present forms and 'rushing' would need 'were'.",
      "ৰে'ল আগবাঢ়ি যোৱাৰ লগে লগে পথাৰবোৰ পিছলৈ গুচি গৈছিল, যি অতীত কাহিনীত ঘটিছিল, সেয়ে 'rushed' লাগে। 'Rush' আৰু 'rushes' "
      "বৰ্তমান কালৰ আৰু 'rushing' ৰ আগত 'were' লাগে।"),
108: ("The narrator is describing the past journey, so 'crossed' is needed for the stations passed on the way. 'Cross' and "
      "'crosses' are present forms and 'crossing' would need 'were'.",
      "বৰ্ণনাকাৰীয়ে অতীত যাত্ৰাৰ কথা কৈছে, সেয়ে বাটত পোৱা ষ্টেচনৰ বাবে 'crossed' লাগে। 'Cross' আৰু 'crosses' বৰ্তমান কালৰ "
      "আৰু 'crossing' ৰ আগত 'were' লাগে।"),
109: ("'At one station' in a past narration takes the past 'bought' for the tea. 'Buy' and 'buys' are present forms and "
      "'buying' would need 'was'.",
      "অতীত বৰ্ণনাত 'At one station' ৰ লগত চাহৰ বাবে অতীত 'bought' লাগে। 'Buy' আৰু 'buys' বৰ্তমান কালৰ আৰু 'buying' ৰ আগত "
      "'was' লাগে।"),
110: ("The tunnel was passed during the past journey, so 'passed' is needed. 'Pass' and 'passes' are present forms and "
      "'passing' would need 'was'.",
      "অতীত যাত্ৰাত সুৰংগটো পাৰ হৈছিল, সেয়ে 'passed' লাগে। 'Pass' আৰু 'passes' বৰ্তমান কালৰ আৰু 'passing' ৰ আগত 'was' লাগে।"),
111: ("The children shouted during the past journey, so the past 'shouted' is right. 'Shout' and 'shouts' are present forms "
      "and 'shouting' would need 'were'.",
      "শিশুসকলে সেই অতীত যাত্ৰাত চিঞৰিছিল, সেয়ে অতীত 'shouted' শুদ্ধ। 'Shout' আৰু 'shouts' বৰ্তমান কালৰ আৰু 'shouting' ৰ "
      "আগত 'were' লাগে।"),
112: ("The old man told the narrator about the places during that past journey, so the past 'told' is needed. 'Tell' and "
      "'tells' are present forms and 'telling' would need 'was'.",
      "বৃদ্ধ লোকে সেই অতীত যাত্ৰাত বৰ্ণনাকাৰীক ঠাইবোৰৰ কথা কৈছিল, সেয়ে অতীত 'told' লাগে। 'Tell' আৰু 'tells' বৰ্তমান কালৰ "
      "আৰু 'telling' ৰ আগত 'was' লাগে।"),
113: ("The arrival at Guwahati happened in the past story, so the past 'arrived' is right. 'Arrive' and 'arrives' are present "
      "forms and 'arriving' would need 'were'.",
      "গুৱাহাটীত উপনীত হোৱা ঘটনাটো অতীত কাহিনীৰ, সেয়ে অতীত 'arrived' শুদ্ধ। 'Arrive' আৰু 'arrives' বৰ্তমান কালৰ আৰু "
      "'arriving' ৰ আগত 'were' লাগে।"),
114: ("The journey gave the memories in the past, so the past 'gave' is needed. 'Give' and 'gives' are present forms and "
      "'giving' would need 'was'.",
      "যাত্ৰাই স্মৃতিবোৰ অতীতত দিছিল, সেয়ে অতীত 'gave' লাগে। 'Give' আৰু 'gives' বৰ্তমান কালৰ আৰু 'giving' ৰ আগত 'was' লাগে।"),
115: ("The narrator is now stating his wish for the future, so the present 'hope' is right after 'I'. 'Hopes' is singular, "
      "'hoped' is past and 'hoping' would need 'am'.",
      "বৰ্ণনাকাৰীয়ে এতিয়া ভৱিষ্যতৰ ইচ্ছা প্ৰকাশ কৰিছে, সেয়ে 'I' ৰ পিছত বৰ্তমান 'hope' শুদ্ধ। 'Hopes' একবচন, 'hoped' অতীত "
      "আৰু 'hoping' ৰ আগত 'am' লাগে।"),
116: ("'Than' marks a comparison, so the comparative 'better' is needed. 'Good' is the plain form, 'best' the superlative and "
      "'well' an adverb, none of which goes with 'than'.",
      "'Than' য়ে তুলনা বুজায়, সেয়ে তুলনামূলক ৰূপ 'better' লাগে। 'Good' সাধাৰণ, 'best' অতি উত্তম আৰু 'well' ক্ৰিয়া বিশেষণ, "
      "এটাও 'than' ৰ লগত নাখায়।"),
117: ("'Train journeys' is a plural subject and the sentence states a general fact, so the plain present 'help' is right. "
      "'Helps' is singular, 'helped' is past and 'helping' would need 'do'.",
      "'Train journeys' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'help' শুদ্ধ। 'Helps' একবচন, 'helped' "
      "অতীত আৰু 'helping' ৰ লগত 'do' লাগে।"),
118: ("'They' is plural and refers to the journeys, so the plain present 'connect' is needed. 'Connects' is singular, "
      "'connected' is past and 'connecting' would need 'are'.",
      "'They' বহুবচন আৰু যাত্ৰাসমূহক বুজায়, সেয়ে সাধাৰণ বৰ্তমান 'connect' লাগে। 'Connects' একবচন, 'connected' অতীত আৰু "
      "'connecting' ৰ আগত 'are' লাগে।"),
119: ("The gap describes 'part', so an adjective is needed, and the postman is an 'important' part of village life. 'Importance' "
      "is the noun, 'importantly' an adverb and 'import' means bringing goods in.",
      "ৰিক্ত ঠাই 'part' ক বৰ্ণনা কৰে, সেয়ে বিশেষণ লাগে, আৰু ডাকপিয়ন গাঁৱৰ জীৱনৰ 'important' অৰ্থাৎ গুৰুত্বপূৰ্ণ অংগ। "
      "'Importance' বিশেষ্য, 'importantly' ক্ৰিয়া বিশেষণ আৰু 'import' সামগ্ৰী অনা।"),
120: ("'He' is a third person singular subject and the sentence states his daily routine, so the verb takes -s: 'delivers'. "
      "'Deliver' is plural, 'delivered' is past and 'delivering' would need 'is'.",
      "'He' তৃতীয় পুৰুষ একবচন কৰ্তা আৰু বাক্যই তেওঁৰ দৈনন্দিন কাম কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'delivers'। 'Deliver' বহুবচন, "
      "'delivered' অতীত আৰু 'delivering' ৰ আগত 'is' লাগে।"),
121: ("'He' is singular and the sentence describes a habit, so the present simple takes -s: 'goes'. 'Go' is plural, 'went' is "
      "past and 'going' would need 'is'.",
      "'He' একবচন আৰু বাক্যই অভ্যাস বৰ্ণায়, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'goes'। 'Go' বহুবচন, 'went' অতীত আৰু 'going' ৰ আগত "
      "'is' লাগে।"),
122: ("'People' is a plural subject and the sentence states a general fact, so the plain present 'wait' is right. 'Waits' is "
      "singular, 'waited' is past and 'waiting' would need 'are'.",
      "'People' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'wait' শুদ্ধ। 'Waits' একবচন, 'waited' অতীত আৰু "
      "'waiting' ৰ আগত 'are' লাগে।"),
123: ("'He often' marks a repeated action by a singular subject, so the present simple takes -s: 'brings'. 'Bring' is plural, "
      "'brought' is past and 'bringing' would need 'is'.",
      "'He often' য়ে একবচন কৰ্তাৰ পুনৰাবৃত্ত কাম বুজায়, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'brings'। 'Bring' বহুবচন, 'brought' "
      "অতীত আৰু 'bringing' ৰ আগত 'is' লাগে।"),
124: ("'He' is singular and 'sometimes' marks a habit, so the verb takes -s: 'carries'. 'Carry' is plural, 'carried' is past and "
      "'carrying' would need 'is'.",
      "'He' একবচন আৰু 'sometimes' য়ে অভ্যাস বুজায়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'carries'। 'Carry' বহুবচন, 'carried' অতীত আৰু "
      "'carrying' ৰ আগত 'is' লাগে।"),
125: ("'Must' is a modal and takes the plain verb after it, so 'check' is correct. 'Checks' is singular, 'checked' is past and "
      "'checking' cannot follow a modal.",
      "'Must' সহায়ক ক্ৰিয়া আৰু ইয়াৰ পিছত সাধাৰণ ক্ৰিয়া আহে, সেয়ে 'check' শুদ্ধ। 'Checks' একবচন, 'checked' অতীত আৰু "
      "'checking' সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
126: ("'Can' is a modal, so the verb after it stays plain: 'create'. 'Creates' is singular, 'created' is past and 'creating' "
      "cannot follow a modal.",
      "'Can' সহায়ক ক্ৰিয়া, সেয়ে ইয়াৰ পিছত ক্ৰিয়াৰ সাধাৰণ ৰূপ 'create' হয়। 'Creates' একবচন, 'created' অতীত আৰু 'creating' "
      "সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
127: ("'The postman' is a singular subject, so the present simple takes -s: 'wears'. 'Wear' is plural, 'wore' is past and "
      "'wearing' would need 'is'.",
      "'The postman' একবচন কৰ্তা, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'wears'। 'Wear' বহুবচন, 'wore' অতীত আৰু 'wearing' ৰ আগত "
      "'is' লাগে।"),
128: ("'He is ... by everyone' is a passive with a past participle, and 'respected' is that participle. 'Respect' and 'respects' "
      "are finite forms and 'respecting' is a participle, not the passive form needed.",
      "'He is ... by everyone' অতীত কৃদন্তৰে গঠিত নিষ্ক্ৰিয় বাক্য, আৰু 'respected' সেই কৃদন্ত। 'Respect' আৰু 'respects' সমাপিকা "
      "ৰূপ আৰু 'respecting' কৃদন্ত, যি ইয়াত নিষ্ক্ৰিয় ৰূপ নহয়।"),
129: ("'Children' is a plural subject and the sentence states a general fact, so the plain present 'greet' is right. 'Greets' "
      "is singular, 'greeted' is past and 'greeting' would need 'are'.",
      "'Children' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'greet' শুদ্ধ। 'Greets' একবচন, 'greeted' অতীত "
      "আৰু 'greeting' ৰ আগত 'are' লাগে।"),
130: ("'He' is singular and the sentence describes his habit, so the verb takes -s: 'brings'. 'Bring' is plural, 'brought' is "
      "past and 'bringing' would need 'is'.",
      "'He' একবচন আৰু বাক্যই তেওঁৰ অভ্যাস বৰ্ণায়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'brings'। 'Bring' বহুবচন, 'brought' অতীত আৰু "
      "'bringing' ৰ আগত 'is' লাগে।"),
131: ("'Is ... but important' needs an adjective to describe the work, and tiring work is exhausting work. 'Tired' describes a "
      "person who is exhausted, 'tire' is a verb and 'tires' its singular form.",
      "'Is ... but important' ৰ মাজত কামটো বৰ্ণনা কৰা বিশেষণ লাগে, আৰু 'tiring' অৰ্থাৎ ক্লান্তিকৰ কাম। 'Tired' য়ে ক্লান্ত "
      "ব্যক্তিক বুজায়, 'tire' ক্ৰিয়া আৰু 'tires' তাৰ একবচন ৰূপ।"),
132: ("'He' is singular and the sentence states a general fact, so the verb takes -s: 'helps'. 'Help' is plural, 'helped' is "
      "past and 'helping' would need 'is'.",
      "'He' একবচন আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'helps'। 'Help' বহুবচন, 'helped' অতীত আৰু 'helping' ৰ "
      "আগত 'is' লাগে।"),
133: ("The gap follows 'the only' and must be a singular noun, and the postman is the 'link' to the outside world. 'Links' is "
      "plural or a verb form, 'linked' is a past verb and 'linking' a participle.",
      "ৰিক্ত ঠাই 'the only' ৰ পিছত আৰু একবচন বিশেষ্য লাগে, আৰু ডাকপিয়ন বাহিৰৰ পৃথিৱীৰ লগত 'link' অৰ্থাৎ সংযোগ। 'Links' বহুবচন "
      "বা ক্ৰিয়াৰ ৰূপ, 'linked' অতীত ক্ৰিয়া আৰু 'linking' কৃদন্ত।"),
134: ("'Should' is a modal, so the verb after it stays plain: 'value'. 'Values' is singular, 'valued' is past and 'valuing' "
      "cannot follow a modal.",
      "'Should' সহায়ক ক্ৰিয়া, সেয়ে ইয়াৰ পিছত ক্ৰিয়াৰ সাধাৰণ ৰূপ 'value' হয়। 'Values' একবচন, 'valued' অতীত আৰু 'valuing' "
      "সহায়ক ক্ৰিয়াৰ পিছত নাহে।"),
135: ("'His dedication' is a singular subject and the sentence states a general fact, so the verb takes -s: 'deserves'. "
      "'Deserve' is plural, 'deserved' is past and 'deserving' would need 'is'.",
      "'His dedication' একবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'deserves'। 'Deserve' বহুবচন, "
      "'deserved' অতীত আৰু 'deserving' ৰ আগত 'is' লাগে।"),
136: ("'Last week' puts the match in the past, so the past 'took' is needed after 'match'. 'Take' and 'takes' are present forms "
      "and 'taking' would need 'was'.",
      "'Last week' য়ে খেলখন অতীতলৈ নিয়ে যায়, সেয়ে 'match' ৰ পিছত অতীত 'took' লাগে। 'Take' আৰু 'takes' বৰ্তমান কালৰ আৰু "
      "'taking' ৰ আগত 'was' লাগে।"),
137: ("The match report is in the past, so 'played' is needed for what the team did. 'Play' and 'plays' are present forms and "
      "'playing' would need 'was'.",
      "খেলৰ বিৱৰণ অতীত কালত, সেয়ে দলে কৰা কামৰ বাবে 'played' লাগে। 'Play' আৰু 'plays' বৰ্তমান কালৰ আৰু 'playing' ৰ আগত "
      "'was' লাগে।"),
138: ("The captain won the toss in that past match, and 'and chose' confirms the past, so 'won' is right. 'Win' and 'wins' are "
      "present forms and 'winning' would need 'was'.",
      "কেপ্তেইনে সেই অতীত খেলত টছ জিকিছিল, আৰু 'and chose' য়ে অতীত নিশ্চিত কৰে, সেয়ে 'won' শুদ্ধ। 'Win' আৰু 'wins' বৰ্তমান "
      "কালৰ আৰু 'winning' ৰ আগত 'was' লাগে।"),
139: ("The opening batsmen batted at the start of that past innings, so the past 'batted' is needed. 'Bat' and 'bats' are present "
      "forms and 'batting' would need 'were'.",
      "আৰম্ভণিৰ বেটছমেনে সেই অতীত ইনিংছত বেটিং কৰিছিল, সেয়ে অতীত 'batted' লাগে। 'Bat' আৰু 'bats' বৰ্তমান কালৰ আৰু 'batting' ৰ "
      "আগত 'were' লাগে।"),
140: ("'And built' is a past verb joined to the first, so the first must also be past: 'scored'. 'Score' and 'scores' are present "
      "forms and 'scoring' would need 'were'.",
      "'And built' অতীত ক্ৰিয়া আৰু প্ৰথমটোৰ লগত জোৰা লগা, সেয়ে প্ৰথমটোও অতীত হ'ব লাগে: 'scored'। 'Score' আৰু 'scores' "
      "বৰ্তমান কালৰ আৰু 'scoring' ৰ আগত 'were' লাগে।"),
141: ("The crowd cheered when the boundary was hit in that past match, so the past 'cheered' is right. 'Cheer' and 'cheers' are "
      "present forms and 'cheering' would need 'was'.",
      "সেই অতীত খেলত চাৰি মৰা সময়ত দৰ্শকে উল্লাস কৰিছিল, সেয়ে অতীত 'cheered' শুদ্ধ। 'Cheer' আৰু 'cheers' বৰ্তমান কালৰ আৰু "
      "'cheering' ৰ আগত 'was' লাগে।"),
142: ("'After twenty overs' looks back from a later past moment, so the past perfect 'had scored' is needed. 'Has' and 'have "
      "scored' are present perfects and 'scoring' has no helper.",
      "'After twenty overs' য়ে পিছৰ এটা অতীত সময়ৰ পৰা পিছলৈ চায়, সেয়ে অতীত পূৰ্ণাঙ্ক 'had scored' লাগে। 'Has' আৰু 'have "
      "scored' বৰ্তমান পূৰ্ণাঙ্ক আৰু 'scoring' ৰ লগত সহায়ক ক্ৰিয়া নাই।"),
143: ("The bowlers faced the rival team during that past match, so the past 'faced' is needed. 'Face' and 'faces' are present "
      "forms and 'facing' would need 'were'.",
      "বলাৰসকলে সেই অতীত খেলত প্ৰতিদ্বন্দ্বী দলৰ সন্মুখীন হৈছিল, সেয়ে অতীত 'faced' লাগে। 'Face' আৰু 'faces' বৰ্তমান কালৰ আৰু "
      "'facing' ৰ আগত 'were' লাগে।"),
144: ("The wickets fell during the past match, so the past 'took' is needed for the bowlers' action. 'Take' and 'takes' are "
      "present forms and 'taking' would need 'were'.",
      "সেই অতীত খেলত ৱিকেট পৰিছিল, সেয়ে বলাৰসকলৰ কামৰ বাবে অতীত 'took' লাগে। 'Take' আৰু 'takes' বৰ্তমান কালৰ আৰু 'taking' ৰ "
      "আগত 'were' লাগে।"),
145: ("The match remained exciting until the last over of that past game, so the past 'remained' is right. 'Remain' and "
      "'remains' are present forms and 'remaining' would need 'was'.",
      "সেই অতীত খেলৰ শেষ অভাৰলৈকে খেলখন ৰোমাঞ্চকৰ আছিল, সেয়ে অতীত 'remained' শুদ্ধ। 'Remain' আৰু 'remains' বৰ্তমান কালৰ আৰু "
      "'remaining' ৰ আগত 'was' লাগে।"),
146: ("The result is reported in the past, so 'won' is needed for our team's five-run victory. 'Win' and 'wins' are present "
      "forms and 'winning' would need 'was'.",
      "ফলাফল অতীত কালত কোৱা হৈছে, সেয়ে পাঁচ ৰানত জয়ৰ বাবে 'won' লাগে। 'Win' আৰু 'wins' বৰ্তমান কালৰ আৰু 'winning' ৰ আগত "
      "'was' লাগে।"),
147: ("The players celebrated after that past win, so the past 'celebrated' is right. 'Celebrate' and 'celebrates' are present "
      "forms and 'celebrating' would need 'were'.",
      "খেলুৱৈসকলে সেই অতীত জয়ৰ পিছত উদযাপন কৰিছিল, সেয়ে অতীত 'celebrated' শুদ্ধ। 'Celebrate' আৰু 'celebrates' বৰ্তমান কালৰ "
      "আৰু 'celebrating' ৰ আগত 'were' লাগে।"),
148: ("The principal congratulated the team after the match in the past, so the past 'congratulated' is needed. "
      "'Congratulate' and 'congratulates' are present forms and 'congratulating' would need 'was'.",
      "অধ্যক্ষই অতীতৰ খেলৰ পিছত দলক অভিনন্দন জনাইছিল, সেয়ে অতীত 'congratulated' লাগে। 'Congratulate' আৰু 'congratulates' "
      "বৰ্তমান কালৰ আৰু 'congratulating' ৰ আগত 'was' লাগে।"),
149: ("Everyone enjoyed the spirit of the game on that past day, so the past 'enjoyed' is right. 'Enjoy' and 'enjoys' are "
      "present forms and 'enjoying' would need 'was'.",
      "সেই অতীত দিনা সকলে খেলৰ মনোভাৱ উপভোগ কৰিছিল, সেয়ে অতীত 'enjoyed' শুদ্ধ। 'Enjoy' আৰু 'enjoys' বৰ্তমান কালৰ আৰু "
      "'enjoying' ৰ আগত 'was' লাগে।"),
150: ("'Such matches' is a plural subject and the sentence states a general truth, so the plain present 'teach' is right. "
      "'Teaches' is singular, 'taught' is past and 'teaching' would need 'do'.",
      "'Such matches' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'teach' শুদ্ধ। 'Teaches' একবচন, 'taught' "
      "অতীত আৰু 'teaching' ৰ লগত 'do' লাগে।"),
151: ("'They also' is plural and the sentence states a general truth, so the plain present 'show' is needed. 'Shows' is "
      "singular, 'showed' is past and 'showing' would need 'do'.",
      "'They also' বহুবচন আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'show' লাগে। 'Shows' একবচন, 'showed' অতীত আৰু "
      "'showing' ৰ লগত 'do' লাগে।"),
152: ("'Sports' is a plural subject and the sentence states a general truth, so the plain present 'play' is right. 'Plays' is "
      "singular, 'played' is past and 'playing' would need 'do'.",
      "'Sports' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'play' শুদ্ধ। 'Plays' একবচন, 'played' অতীত আৰু "
      "'playing' ৰ লগত 'do' লাগে।"),
153: ("'Last Sunday' places the visit in the past, so the past 'visited' is needed. 'Visit' and 'visits' are present forms and "
      "'visiting' would need 'were'.",
      "'Last Sunday' য়ে ভ্ৰমণটো অতীতলৈ নিয়ে যায়, সেয়ে অতীত 'visited' লাগে। 'Visit' আৰু 'visits' বৰ্তমান কালৰ আৰু 'visiting' ৰ "
      "আগত 'were' লাগে।"),
154: ("The tickets were bought at the gate on that past day, so the past 'bought' is right. 'Buy' and 'buys' are present forms "
      "and 'buying' would need 'were'.",
      "সেই অতীত দিনা গেটত টিকট কিনা হৈছিল, সেয়ে অতীত 'bought' শুদ্ধ। 'Buy' আৰু 'buys' বৰ্তমান কালৰ আৰু 'buying' ৰ আগত 'were' "
      "লাগে।"),
155: ("The guide took the visitors round during that past visit, so the past 'took' is needed. 'Take' and 'takes' are present "
      "forms and 'taking' would need 'was'.",
      "গাইডে সেই অতীত ভ্ৰমণত দৰ্শনকাৰীক ঘূৰাই লৈ গৈছিল, সেয়ে অতীত 'took' লাগে। 'Take' আৰু 'takes' বৰ্তমান কালৰ আৰু 'taking' ৰ "
      "আগত 'was' লাগে।"),
156: ("The lion was seen during that past visit, so the past 'saw' is right. 'See' and 'sees' are present forms and 'seeing' "
      "would need 'were'.",
      "সেই অতীত ভ্ৰমণত সিংহটো দেখা গৈছিল, সেয়ে অতীত 'saw' শুদ্ধ। 'See' আৰু 'sees' বৰ্তমান কালৰ আৰু 'seeing' ৰ আগত 'were' লাগে।"),
157: ("'Swung' is the past of 'swing', and the monkeys did it during that past visit. 'Swing' and 'swings' are present forms and "
      "'swinging' would need 'were'.",
      "'Swung' হৈছে 'swing' ৰ অতীত ৰূপ, আৰু বান্দৰবোৰে সেই অতীত ভ্ৰমণত তেনে কৰিছিল। 'Swing' আৰু 'swings' বৰ্তমান কালৰ আৰু "
      "'swinging' ৰ আগত 'were' লাগে।"),
158: ("The children laughed at the elephant during that past visit, so the past 'laughed' is needed. 'Laugh' and 'laughs' are "
      "present forms and 'laughing' would need 'were'.",
      "শিশুসকলে সেই অতীত ভ্ৰমণত হাতীটো দেখি হাঁহিছিল, সেয়ে অতীত 'laughed' লাগে। 'Laugh' আৰু 'laughs' বৰ্তমান কালৰ আৰু "
      "'laughing' ৰ আগত 'were' লাগে।"),
159: ("The peacock was spotted during that past visit, so the past 'spotted' is right. 'Spot' and 'spots' are present forms and "
      "'spotting' would need 'were'.",
      "সেই অতীত ভ্ৰমণত ময়ূৰটো লক্ষ্য কৰা গৈছিল, সেয়ে অতীত 'spotted' শুদ্ধ। 'Spot' আৰু 'spots' বৰ্তমান কালৰ আৰু 'spotting' ৰ "
      "আগত 'were' লাগে।"),
160: ("'The zoo' is a singular subject and the sentence states a general fact, so the verb takes -s: 'houses'. 'House' is "
      "plural, 'housed' is past and 'housing' would need 'is'.",
      "'The zoo' একবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'houses'। 'House' বহুবচন, 'housed' অতীত আৰু "
      "'housing' ৰ আগত 'is' লাগে।"),
161: ("'It' refers to the zoo and is singular, so the present simple takes -s: 'works'. 'Work' is plural, 'worked' is past and "
      "'working' would need 'is'.",
      "'It' য়ে চিৰিয়াখানাক বুজায় আৰু একবচন, সেয়ে বৰ্তমান কালত -s যোগ হয়: 'works'। 'Work' বহুবচন, 'worked' অতীত আৰু 'working' "
      "ৰ আগত 'is' লাগে।"),
162: ("'The staff' is a collective subject and the sentence describes a routine, so the plain present 'feed' is used. 'Feeds' is "
      "singular, 'fed' is past and 'feeding' would need 'are'.",
      "'The staff' সমষ্টিবাচক কৰ্তা আৰু বাক্যই নিত্যকৰ্ম বৰ্ণায়, সেয়ে সাধাৰণ বৰ্তমান 'feed' ব্যৱহাৰ হয়। 'Feeds' একবচন, 'fed' "
      "অতীত আৰু 'feeding' ৰ আগত 'are' লাগে।"),
163: ("'They' is plural and refers to the staff, so the plain present 'give' is needed. 'Gives' is singular, 'gave' is past and "
      "'giving' would need 'are'.",
      "'They' বহুবচন আৰু কৰ্মচাৰীসকলক বুজায়, সেয়ে সাধাৰণ বৰ্তমান 'give' লাগে। 'Gives' একবচন, 'gave' অতীত আৰু 'giving' ৰ আগত "
      "'are' লাগে।"),
164: ("The notice forbids feeding, so the modal of obligation 'must' is needed before 'not feed'. 'Might' and 'could' express "
      "possibility and 'would' a condition, none of which gives a rule.",
      "জাননীয়ে খুৱাই দিয়া নিষেধ কৰিছে, সেয়ে 'not feed' ৰ আগত বাধ্যবাধকতাৰ সহায়ক ক্ৰিয়া 'must' লাগে। 'Might' আৰু 'could' "
      "সম্ভাৱনা আৰু 'would' চৰ্ত বুজায়, এটাও নিয়ম নিদিয়ে।"),
165: ("'A notice' is a singular subject and the sentence states what it does, so the verb takes -s: 'reminds'. 'Remind' is "
      "plural, 'reminded' is past and 'reminding' would need 'is'.",
      "'A notice' একবচন কৰ্তা আৰু বাক্যই ইয়াৰ কাম কয়, সেয়ে ক্ৰিয়াত -s যোগ হয়: 'reminds'। 'Remind' বহুবচন, 'reminded' অতীত "
      "আৰু 'reminding' ৰ আগত 'is' লাগে।"),
166: ("The lunch was eaten on that past day, so the past 'ate' is right. 'Eat' and 'eats' are present forms and 'eating' would "
      "need 'were'.",
      "সেই অতীত দিনা দুপৰীয়াৰ ভোজন খোৱা হৈছিল, সেয়ে অতীত 'ate' শুদ্ধ। 'Eat' আৰু 'eats' বৰ্তমান কালৰ আৰু 'eating' ৰ আগত "
      "'were' লাগে।"),
167: ("'In the evening' closes the past narration, so the past 'returned' is needed. 'Return' and 'returns' are present forms "
      "and 'returning' would need 'were'.",
      "'In the evening' য়ে অতীত বৰ্ণনা সামৰে, সেয়ে অতীত 'returned' লাগে। 'Return' আৰু 'returns' বৰ্তমান কালৰ আৰু 'returning' "
      "ৰ আগত 'were' লাগে।"),
168: ("The visit taught the children during that past day, so the past 'taught' is right. 'Teach' and 'teaches' are present "
      "forms and 'teaching' would need 'was'.",
      "সেই অতীত দিনা ভ্ৰমণে শিশুসকলক শিকাইছিল, সেয়ে অতীত 'taught' শুদ্ধ। 'Teach' আৰু 'teaches' বৰ্তমান কালৰ আৰু 'teaching' ৰ "
      "আগত 'was' লাগে।"),
169: ("'Zoos' is a plural subject and the sentence states a general truth, so the plain present 'play' is right. 'Plays' is "
      "singular, 'played' is past and 'playing' would need 'do'.",
      "'Zoos' বহুবচন কৰ্তা আৰু বাক্যই সাধাৰণ সত্য কয়, সেয়ে সাধাৰণ বৰ্তমান 'play' শুদ্ধ। 'Plays' একবচন, 'played' অতীত আৰু "
      "'playing' ৰ লগত 'do' লাগে।"),









}
