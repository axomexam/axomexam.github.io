"""Batch 1151: glosses for the acronym options and the rule for every vocabulary row."""

GLOSS = {
"World Human Organization": "বিশ্ব মানৱ সংস্থা (ভুল সম্প্ৰসাৰণ)",
"World Health Office": "বিশ্ব স্বাস্থ্য কাৰ্যালয় (ভুল সম্প্ৰসাৰণ)",
"World Health Organization": "বিশ্ব স্বাস্থ্য সংস্থা",
"World Housing Organization": "বিশ্ব আবাসন সংস্থা (ভুল সম্প্ৰসাৰণ)",
"North American Space Association": "উত্তৰ আমেৰিকান মহাকাশ সংস্থা (ভুল সম্প্ৰসাৰণ)",
"National Astronaut and Space Administration": "ৰাষ্ট্ৰীয় নভোচাৰী আৰু মহাকাশ প্ৰশাসন (ভুল সম্প্ৰসাৰণ)",
"National Aeronautics and Space Administration": "ৰাষ্ট্ৰীয় বিমানচালনা আৰু মহাকাশ প্ৰশাসন",
"National Air and Space Agency": "ৰাষ্ট্ৰীয় বায়ু আৰু মহাকাশ সংস্থা (ভুল সম্প্ৰসাৰণ)",
"Intelligence Quality": "বুদ্ধিমত্তাৰ গুণ (ভুল সম্প্ৰসাৰণ)",
"Intellectual Quotient": "বৌদ্ধিক ভাগফল (ভুল সম্প্ৰসাৰণ)",
"Intelligence Quotient": "বুদ্ধিমত্তা ভাগফল",
"Intelligent Question": "বুদ্ধিমান প্ৰশ্ন (ভুল সম্প্ৰসাৰণ)",
}

EXPL = {
0: ("Principal with -pal means the head of a school, and the sentence needs that person, so principal fits. Principle "
    "with -ple means a rule or belief, and the plural forms principals and principles cannot name one head of one school.",
    "Principal (-pal) ৰ অৰ্থ বিদ্যালয়ৰ মুৰব্বী, আৰু বাক্যই সেই ব্যক্তিজনক বিচাৰে, সেয়ে principal শুদ্ধ। Principle (-ple) ৰ "
    "অৰ্থ নিয়ম বা বিশ্বাস, আৰু principals আৰু principles বহুবচন হোৱা বাবে এজন মুৰব্বীক বুজাব নোৱাৰে।"),
1: ("A group of fish is a school, the word used for fish swimming together. A flock is used for birds or sheep, a pack for "
    "wolves or dogs and a herd for cattle, so none of those three is the word for a group of fish.",
    "মাছৰ দলক school বোলে, একেলগে সাঁতুৰি থকা মাছৰ বাবে এই শব্দ ব্যৱহাৰ হয়। flock চৰাই বা মেৰৰ, pack কুকুৰ-শিয়ালৰ আৰু "
    "herd গৰুৰ, সেয়ে এই তিনিওটাৰ এটাও মাছৰ দলৰ শব্দ নহয়।"),
2: ("The noun formed from the adjective strong is strength. Strongly is an adverb, stronger is the comparative adjective and "
    "strengthen is a verb, so only strength names the quality itself.",
    "strong বিশেষণৰ পৰা হোৱা বিশেষ্য strength। strongly ক্ৰিয়া বিশেষণ, stronger তুলনাত্মক বিশেষণ আৰু strengthen ক্ৰিয়া, "
    "সেয়ে গুণটোক কেৱল strength ই বুজায়।"),
3: ("'Ad hoc' is Latin for 'to this' and describes something arranged for one particular purpose only. 'Without reason', "
    "'permanently' and 'by law' each give a different sense, none of which is what the phrase means.",
    "'ad hoc' লেটিনত 'ইয়াৰ বাবে' আৰু কেৱল এটা নিৰ্দিষ্ট কামৰ বাবে কৰা ব্যৱস্থা বুজায়। 'কাৰণ নোহোৱাকৈ', 'স্থায়ীভাৱে' আৰু "
    "'আইনমতে' ৰ অৰ্থ সুকীয়া, এটাও এই বাক্যাংশৰ অৰ্থ নহয়।"),
4: ("The proverb is 'Birds of a feather flock together', meaning people of the same kind stay together, so flock completes "
    "it. Walk, fly and sing are all things birds do, but none of them completes this fixed saying.",
    "প্ৰবাদটো হ'ল 'Birds of a feather flock together', অৰ্থাৎ একে ধৰণৰ মানুহ একেলগে থাকে, সেয়ে flock ই বাক্যটো সম্পূৰ্ণ "
    "কৰে। walk, fly আৰু sing চৰাইৰ কাম, কিন্তু এই স্থিৰ প্ৰবাদটো ইহঁতে সম্পূৰ্ণ নকৰে।"),
5: ("Unequivocal is un- plus equivocal, that is 'not open to two meanings', so it means clear and definite. Rude, lengthy "
    "and doubtful describe quite different things, and doubtful is the opposite of what the word says.",
    "unequivocal হ'ল un- আৰু equivocal, অৰ্থাৎ 'দুটা অৰ্থৰ সুযোগ নাই', সেয়ে ই স্পষ্ট আৰু নিশ্চিত বুজায়। rude, lengthy আৰু "
    "doubtful এ বেলেগ কথা বুজায়, আৰু doubtful ই শব্দটোৰ ওলোটা অৰ্থ।"),
6: ("Brave, courageous and valiant all mean having no fear, so those three share one meaning. Timid means easily frightened, "
    "which is the opposite, and that makes it the odd word out.",
    "brave, courageous আৰু valiant ৰ অৰ্থ ভয় নথকা, সেয়ে এই তিনিওটাৰ অৰ্থ একে। timid ৰ অৰ্থ সহজে ভয় খোৱা, যি ইয়াৰ "
    "ওলোটা, সেয়ে সেয়েই বেলেগ শব্দ।"),
7: ("The root chron comes from Greek chronos, meaning time, as in chronology and chronic. Water, earth and life belong to "
    "other roots such as hydro, geo and bio, so time is the meaning here.",
    "chron মূল গ্ৰীক chronos ৰ পৰা আহিছে, যাৰ অৰ্থ সময়, যেনে chronology আৰু chronic। পানী, পৃথিৱী আৰু জীৱনৰ মূল আন "
    "শব্দত, যেনে hydro, geo আৰু bio, সেয়ে ইয়াত অৰ্থ সময়।"),
8: ("WHO is the World Health Organization, the United Nations agency for public health. The other three replace one word of "
    "the name (Human, Office, Housing), and none of those is part of the real title.",
    "WHO ৰ সম্পূৰ্ণ ৰূপ World Health Organization, ৰাষ্ট্ৰসংঘৰ ৰাজহুৱা স্বাস্থ্য সংস্থা। বাকী তিনিওটাই নামৰ এটা শব্দ সলনি "
    "কৰে (Human, Office, Housing), আৰু সেইবোৰৰ এটাও প্ৰকৃত নামৰ অংশ নহয়।"),
9: ("An adverb is formed from quick by adding -ly, giving quickly. Quicker is the comparative adjective, quickness is a noun "
    "and quicken is a verb, so only quickly tells how the action is done.",
    "quick ৰ পৰা -ly যোগ হৈ ক্ৰিয়া বিশেষণ quickly হয়। quicker তুলনাত্মক বিশেষণ, quickness বিশেষ্য আৰু quicken ক্ৰিয়া, সেয়ে "
    "কামটো কেনেকৈ হয় তাক কেৱল quickly ই কয়।"),
10: ("The verb prefer takes the preposition to before the second choice: prefer tea to coffee. 'Than' belongs to the "
     "comparative, 'over' is used with preference in American usage but not here, and 'from' does not fit at all.",
     "prefer ক্ৰিয়াৰ লগত দ্বিতীয় বাছনিৰ আগত to আহে: prefer tea to coffee। 'than' তুলনাত্মকৰ লগত, 'over' আমেৰিকান "
     "ব্যৱহাৰত কিন্তু ইয়াত নহয়, আৰু 'from' একেবাৰে নিমিলে।"),
11: ("Melancholy means a deep and lasting sadness, so sadness is its synonym. Fear, joy and anger name other feelings, and joy "
     "is the opposite of melancholy rather than its synonym.",
     "melancholy ৰ অৰ্থ গভীৰ আৰু দীঘলীয়া দুখ, সেয়ে sadness ইয়াৰ সমাৰ্থক। fear, joy আৰু anger এ আন অনুভূতি বুজায়, আৰু joy ই "
     "melancholy ৰ সমাৰ্থক নহয়, ওলোটা।"),
12: ("A person who repairs machines is a mechanic. An engineer designs machines, a plumber works on water pipes and a "
     "carpenter works with wood, so none of those three names the repairer of machines.",
     "যন্ত্ৰ মেৰামতি কৰা ব্যক্তিক mechanic বোলে। engineer এ যন্ত্ৰ ডিজাইন কৰে, plumber এ পানীৰ পাইপৰ কাম কৰে আৰু carpenter এ "
     "কাঠৰ কাম কৰে, সেয়ে এই তিনিওটাৰ এটাও যন্ত্ৰ মেৰামতি কৰাজনক নুবুজায়।"),
13: ("A place where money is coined is a mint. A vault is a strong room that stores money, a bank keeps accounts and a "
     "treasury holds public funds, but only the mint makes the coins themselves.",
     "টকা-মুদ্ৰা তৈয়াৰ কৰা ঠাইক mint বোলে। vault এ টকা ৰখা সুৰক্ষিত কোঠা, bank এ হিচাপ ৰাখে আৰু treasury এ ৰাজহুৱা ধন "
     "ৰাখে, কিন্তু মুদ্ৰা সজা কাম কেৱল mint ই কৰে।"),
14: ("To burn the candle at both ends means to work from early morning until late at night, so it means to overwork and "
     "exhaust oneself. Wasting money, sleeping late and celebrating are other ideas and do not match the image.",
     "'to burn the candle at both ends' ৰ অৰ্থ পুৱাৰ পৰা ৰাতিলৈকে কাম কৰা, সেয়ে ই অত্যধিক পৰিশ্ৰম আৰু ভাগৰি পৰা বুজায়। "
     "টকা অপচয়, দেৰিকৈ শোৱা আৰু উদযাপন আন কথা, ছবিটোৰ লগত নিমিলে।"),
15: ("To turn a deaf ear means to refuse to listen, that is to ignore what is said. Listening carefully is the opposite, "
     "becoming deaf is literal and agreeing is not implied, so ignore is the meaning.",
     "'to turn a deaf ear' ৰ অৰ্থ শুনিবলৈ অস্বীকাৰ কৰা, অৰ্থাৎ আওকাণ কৰা। মন দি শুনাটো ইয়াৰ ওলোটা, বধিৰ হোৱা আক্ষৰিক "
     "অৰ্থ আৰু সন্মতি ইয়াৰ লগত নাই, সেয়ে অৰ্থ আওকাণ কৰা।"),
16: ("'Run out of' means to use something until nothing is left, so 'we have run out of sugar' means no sugar remains. "
     "Entering, filling and running quickly describe other actions and do not match the particle 'out of'.",
     "'run out of' ৰ অৰ্থ কোনো বস্তু শেষ নোহোৱালৈকে ব্যৱহাৰ কৰা, সেয়ে 'আমাৰ চেনি শেষ হৈ গ'ল' বুজায়। সোমোৱা, ভৰোৱা আৰু "
     "বেগেৰে দৌৰা আন কাম, 'out of' ৰ লগত নিমিলে।"),
17: ("'Put up with' means to bear something unpleasant without complaining, that is to tolerate it. Building, placing and "
     "rejecting are the literal senses of 'put up' but not of the phrasal verb with 'with'.",
     "'put up with' ৰ অৰ্থ অসহ্য বস্তু অভিযোগ নকৰাকৈ সহ্য কৰা, অৰ্থাৎ tolerate। সজা, ৰখা আৰু নাকচ কৰা 'put up' ৰ আক্ষৰিক "
     "অৰ্থ, কিন্তু 'with' ৰ লগত হোৱা phrasal verb ৰ নহয়।"),
18: ("The greeting is 'You're welcome', the short form of 'you are welcome'. Yours and Your are possessive forms and You "
     "alone cannot carry the verb, so only the contraction completes the sentence.",
     "অভিবাদনটো 'You're welcome', অৰ্থাৎ 'you are welcome' ৰ চুটি ৰূপ। yours আৰু your অধিকাৰবাচক আৰু you অকলশৰীয়াকৈ "
     "ক্ৰিয়া ধৰিব নোৱাৰে, সেয়ে কেৱল চুটি ৰূপটোৱে বাক্য সম্পূৰ্ণ কৰে।"),
19: ("Stationary with -ary means standing still, which is what the car did. Stationery with -ery means paper and pens, "
     "'stationarry' is a misspelling and 'stational' is not a word.",
     "stationary (-ary) ৰ অৰ্থ স্থিৰ হৈ থকা, গাড়ীখনে তাকেই কৰিলে। stationery (-ery) ৰ অৰ্থ কাগজ-কলম, 'stationarry' ভুল "
     "বানান আৰু 'stational' শব্দই নহয়।"),
20: ("A group of birds is a flock. A pack is for wolves or dogs, a school for fish and a herd for cattle, so none of those "
     "three names a group of birds.",
     "চৰাইৰ দলক flock বোলে। pack কুকুৰ-শিয়ালৰ, school মাছৰ আৰু herd গৰুৰ, সেয়ে এই তিনিওটাৰ এটাও চৰাইৰ দলৰ নাম নহয়।"),
21: ("The adjective formed from the noun beauty is beautiful. Beautifully is an adverb, beautify is a verb and beauty is the "
     "noun itself, so only beautiful can describe a person or thing.",
     "beauty বিশেষ্যৰ পৰা হোৱা বিশেষণ beautiful। beautifully ক্ৰিয়া বিশেষণ, beautify ক্ৰিয়া আৰু beauty নিজেই বিশেষ্য, সেয়ে "
     "কেৱল beautiful ই ব্যক্তি বা বস্তু বৰ্ণাব পাৰে।"),
22: ("'Vice versa' means with the order reversed, that is the other way round. 'For example', 'in fact' and 'by chance' are "
     "different linking phrases, none of which describes a reversal.",
     "'vice versa' ৰ অৰ্থ ক্ৰম ওলোটাই, অৰ্থাৎ the other way round। 'for example', 'in fact' আৰু 'by chance' আন সংযোগী "
     "বাক্যাংশ, এটাও ওলোটাকৈ কোৱা বুজুৱা নাই।"),
23: ("The proverb is 'Too many cooks spoil the broth', meaning that too many people in charge ruin the work. Taste, food and "
     "soup carry the idea but none of them completes this fixed saying.",
     "প্ৰবাদটো 'Too many cooks spoil the broth', অৰ্থাৎ বেছি মানুহে দায়িত্ব ল'লে কাম নষ্ট হয়। taste, food আৰু soup এ ভাৱ "
     "বুজায় কিন্তু এই স্থিৰ প্ৰবাদটো ইহঁতে সম্পূৰ্ণ নকৰে।"),
24: ("Rhetoric is language that sounds impressive but carries little meaning, so 'grand but empty talk' is right. A short "
     "reply, written proof and honest speech are different things and none of them matches the word.",
     "rhetoric হ'ল প্ৰভাৱশালী শুনালেও অৰ্থ কম থকা ভাষা, সেয়ে 'grand but empty talk' শুদ্ধ। চুটি উত্তৰ, লিখিত প্ৰমাণ আৰু "
     "সৎ ভাষণ সুকীয়া বস্তু, এটাও শব্দটোৰ লগত নিমিলে।"),
25: ("A bird lives in a nest, and in the same way a bee lives in a hive, so the pair is bird to nest as bee to hive. A web "
     "belongs to a spider, a den to a lion and a burrow to a rabbit.",
     "চৰাই বাহত থাকে, একেদৰে মৌ-মাখি মৌচাকত থাকে, সেয়ে চৰাই:বাহ আৰু মৌ-মাখি:মৌচাক। web মকৰাৰ, den সিংহৰ আৰু burrow "
     "শহাপহুৰ।"),
26: ("Enormous, huge and vast all mean very large, so those three belong together. Tiny means very small, the opposite of "
     "the other three, and that makes it the odd word.",
     "enormous, huge আৰু vast ৰ অৰ্থ অতি ডাঙৰ, সেয়ে এই তিনিওটা একে শ্ৰেণীৰ। tiny ৰ অৰ্থ অতি সৰু, বাকী তিনিওটাৰ ওলোটা, "
     "সেয়ে সেয়েই বেলেগ শব্দ।"),
27: ("The root geo comes from Greek ge, meaning earth, as in geography and geology. Time, life and water belong to chron, bio "
     "and hydro, so earth is the meaning of geo.",
     "geo মূল গ্ৰীক ge ৰ পৰা আহিছে, যাৰ অৰ্থ পৃথিৱী, যেনে geography আৰু geology। সময়, জীৱন আৰু পানীৰ মূল chron, bio আৰু "
     "hydro, সেয়ে geo ৰ অৰ্থ পৃথিৱী।"),
28: ("NASA is the National Aeronautics and Space Administration, the American space agency. The other three change "
     "Aeronautics to Astronaut or Air and add or drop words, so they are not the real title.",
     "NASA ৰ সম্পূৰ্ণ ৰূপ National Aeronautics and Space Administration, আমেৰিকাৰ মহাকাশ সংস্থা। বাকী তিনিওটাই Aeronautics "
     "ক Astronaut বা Air কৰে আৰু শব্দ যোগ-বিয়োগ কৰে, সেয়ে সেইবোৰ প্ৰকৃত নাম নহয়।"),
29: ("The noun formed from the verb invite is invitation. Inviting is a participle, invited is the past form and inviter names "
     "the person who invites, so only invitation names the act itself.",
     "invite ক্ৰিয়াৰ পৰা হোৱা বিশেষ্য invitation। inviting participle, invited অতীত ৰূপ আৰু inviter এ আমন্ত্ৰণ কৰা "
     "ব্যক্তিক বুজায়, সেয়ে কামটোক কেৱল invitation ই বুজায়।"),
30: ("English fixes the phrase as 'married to someone'. 'For', 'by' and 'with' are not used with married in this sense, so "
     "only 'married to' is correct here.",
     "ইংৰাজীত 'married to someone' স্থিৰ। এই অৰ্থত 'for', 'by' আৰু 'with' married ৰ লগত নালাগে, সেয়ে ইয়াত কেৱল "
     "'married to' শুদ্ধ।"),
31: ("Tenacious describes someone who holds on and does not give up, so persistent is its synonym. Weak, lazy and careless "
     "describe the opposite kind of person and cannot replace it.",
     "tenacious এ এনে ব্যক্তিক বুজায় যি ধৰি থাকি এৰি নিদিয়ে, সেয়ে persistent সমাৰ্থক। weak, lazy আৰু careless এ ওলোটা "
     "ধৰণৰ ব্যক্তি বুজায়, সেয়ে সলনি কৰিব নোৱাৰে।"),
32: ("Vivid means bright, strong and full of life, so lively is the synonym here. Faint, dull and dark all describe "
     "something weak or dim, which is the opposite of vivid.",
     "vivid ৰ অৰ্থ উজ্জ্বল, প্ৰখৰ আৰু জীৱন্ত, সেয়ে ইয়াত lively সমাৰ্থক। faint, dull আৰু dark এ দুৰ্বল বা ম্লান বস্তু "
     "বুজায়, যি vivid ৰ ওলোটা।"),
33: ("An antonym is the opposite, and the opposite of praise is criticize, which is to find fault. Applaud, worship and "
     "admire all carry approval, so they are synonyms of praise rather than its opposite.",
     "antonym মানে ওলোটা, আৰু praise ৰ ওলোটা criticize, অৰ্থাৎ দোষ ধৰা। applaud, worship আৰু admire এ অনুমোদন বুজায়, সেয়ে "
     "সেইবোৰ praise ৰ সমাৰ্থক, ওলোটা নহয়।"),
34: ("A person who eats too much is a glutton. A gourmet enjoys fine food in small amounts, a miser hoards money and a "
     "spendthrift spends money wildly, so none of those three names the over-eater.",
     "অত্যধিক খোৱা ব্যক্তিক glutton বোলে। gourmet এ অলপ পৰিমাণে সুস্বাদু খাদ্য উপভোগ কৰে, miser এ টকা জমা ৰাখে আৰু "
     "spendthrift এ টকা অপচয় কৰে, সেয়ে এটাও অত্যধিক খোৱাজনক নুবুজায়।"),
35: ("To bite the dust means to fall in defeat, so 'to fail or be defeated' is right. Succeeding and running away are the "
     "opposite of the image, and eating dust is the literal reading, not the idiom.",
     "'to bite the dust' ৰ অৰ্থ পৰাজিত হৈ পৰা, সেয়ে 'to fail or be defeated' শুদ্ধ। জয়ী হোৱা আৰু পলাই যোৱা ছবিটোৰ "
     "ওলোটা, আৰু ধূলি খোৱা আক্ষৰিক অৰ্থ, বাগধাৰাৰ নহয়।"),
36: ("To add fuel to the fire means to make a bad situation worse, as pouring fuel makes a fire burn harder. Putting out the "
     "fire, helping someone and keeping quiet all do the opposite or something else.",
     "'to add fuel to the fire' ৰ অৰ্থ বেয়া পৰিস্থিতি আৰু বেয়া কৰা, যেনে ইন্ধন ঢালিলে জুই বেছি জ্বলে। জুই নুমুওৱা, "
     "সহায় কৰা আৰু মনে মনে থকা — এইবোৰে ওলোটা বা বেলেগ কাম বুজায়।"),
37: ("'Turned down' in this sentence means the application was refused, that is rejected. Reduced and increased are about "
     "size and accepted is the opposite of what happened to the application.",
     "এই বাক্যত 'turned down' ৰ অৰ্থ আবেদন নাকচ কৰা হ'ল, অৰ্থাৎ rejected। reduced আৰু increased আকাৰৰ কথা আৰু accepted "
     "আবেদনৰ লগত ঘটা ঘটনাৰ ওলোটা।"),
38: ("'Bring about' means to make something happen, so 'to cause to happen' is right. Carrying, preventing and delaying are "
     "other actions, and preventing is the opposite of bringing something about.",
     "'bring about' ৰ অৰ্থ কিবা ঘটোৱা, সেয়ে 'to cause to happen' শুদ্ধ। কঢ়িয়াই নিয়া, বাধা দিয়া আৰু পলম কৰা আন কাম, "
     "আৰু বাধা দিয়া ঘটোৱাৰ ওলোটা।"),
39: ("'Whether' introduces two possibilities, which is what the sentence needs before 'he will come'. 'Wether' is a castrated "
     "ram, 'whither' means to where and 'weather' means climate, so none of them fits.",
     "'whether' এ দুটা সম্ভাৱনা আগবঢ়ায়, 'he will come' ৰ আগত বাক্যই তাকেই বিচাৰে। 'wether' এটা ছাগ-মেৰ, 'whither' ৰ অৰ্থ "
     "ক'লৈ আৰু 'weather' ৰ অৰ্থ বতৰ, সেয়ে এটাও নিমিলে।"),
40: ("Advice with -ice is the noun meaning an opinion offered to someone, which is what 'good ___' needs. Advise with -ise "
     "is the verb, 'advices' is not used because advice is uncountable and advising is a participle.",
     "advice (-ice) বিশেষ্য, কাৰোবাক দিয়া পৰামৰ্শ, 'good ___' ৰ বাবে তাকেই লাগে। advise (-ise) ক্ৰিয়া, 'advices' "
     "ব্যৱহাৰ নহয় কাৰণ advice অগণনীয় আৰু advising participle।"),
41: ("A group of cattle is a herd. A pack is for wolves or dogs, a school for fish and a flock for birds or sheep, so none "
     "of those three names a group of cattle.",
     "গৰুৰ দলক herd বোলে। pack কুকুৰ-শিয়ালৰ, school মাছৰ আৰু flock চৰাই বা মেৰৰ, সেয়ে এই তিনিওটাৰ এটাও গৰুৰ দলৰ নাম "
     "নহয়।"),
42: ("The adverb formed from careful is carefully, made by adding -ly. Careful is the adjective, carefulness is a noun and "
     "careless is an adjective with the opposite meaning, so only carefully describes the action.",
     "careful ৰ পৰা -ly যোগ হৈ ক্ৰিয়া বিশেষণ carefully হয়। careful বিশেষণ, carefulness বিশেষ্য আৰু careless ওলোটা অৰ্থৰ "
     "বিশেষণ, সেয়ে কেৱল carefully ই কামটো বৰ্ণায়।"),
43: ("'Status quo' is Latin for 'the state in which' and means the existing state of affairs. A new plan, a legal order and "
     "a final decision are other things, and a new plan is the opposite of keeping the status quo.",
     "'status quo' লেটিনত 'যি অৱস্থাত' আৰু বৰ্তমান পৰিস্থিতি বুজায়। নতুন পৰিকল্পনা, আইনী আদেশ আৰু চূড়ান্ত সিদ্ধান্ত আন "
     "বস্তু, আৰু নতুন পৰিকল্পনা status quo ৰখাৰ ওলোটা।"),
44: ("The proverb is 'Actions speak louder than words', meaning what people do matters more than what they say. Promises, "
     "actions and money do not complete this fixed saying.",
     "প্ৰবাদটো 'Actions speak louder than words', অৰ্থাৎ মানুহে কৰা কামে কোৱাতকৈ বেছি গুৰুত্বপূৰ্ণ। promises, actions আৰু "
     "money এ এই স্থিৰ প্ৰবাদটো সম্পূৰ্ণ নকৰে।"),
45: ("Inadmissible is in- plus admissible, so it means not allowed to be received, and a court refuses such evidence. "
     "Important, unclear and acceptable each give a different sense, and acceptable is the opposite.",
     "inadmissible হ'ল in- আৰু admissible, অৰ্থাৎ গ্ৰহণ কৰিব নোৱাৰি, আদালতে এনে প্ৰমাণ নাকচ কৰে। important, unclear আৰু "
     "acceptable এ বেলেগ অৰ্থ দিয়ে, আৰু acceptable ই ওলোটা।"),
46: ("A book is made by an author, and in the same way a painting is made by an artist, so the pair is creator to work. A "
     "brush is a tool, a wall is a surface and a museum is a place, not the maker.",
     "কিতাপ লেখকে বনায়, একেদৰে চিত্ৰ শিল্পীয়ে বনায়, সেয়ে স্ৰষ্টা আৰু সৃষ্টিৰ যোৰ। brush সঁজুলি, wall পৃষ্ঠ আৰু museum "
     "ঠাই, নিৰ্মাতা নহয়।"),
47: ("Begin, start and commence all mean to set something going, so those three belong together. Finish means to bring "
     "something to an end, which is the opposite, and that makes it the odd word.",
     "begin, start আৰু commence ৰ অৰ্থ কিবা আৰম্ভ কৰা, সেয়ে এই তিনিওটা একে শ্ৰেণীৰ। finish ৰ অৰ্থ শেষ কৰা, যি ওলোটা, "
     "সেয়ে সেয়েই বেলেগ শব্দ।"),
48: ("The root scrib or script comes from Latin scribere, meaning to write, as in scribble and manuscript. Reading, drawing "
     "and speaking belong to other words, so write is the meaning here.",
     "scrib বা script মূল লেটিন scribere ৰ পৰা আহিছে, যাৰ অৰ্থ লিখা, যেনে scribble আৰু manuscript। পঢ়া, অঁকা আৰু কোৱা আন "
     "শব্দৰ, সেয়ে ইয়াত অৰ্থ লিখা।"),
49: ("IQ is the Intelligence Quotient, the score that compares mental age with actual age. The other three swap Quotient "
     "for Quality or Question, or Intelligence for Intellectual, so none of them is the real expansion.",
     "IQ ৰ সম্পূৰ্ণ ৰূপ Intelligence Quotient, মানসিক বয়স আৰু প্ৰকৃত বয়স তুলনা কৰা সংখ্যা। বাকী তিনিওটাই Quotient ৰ "
     "সলনি Quality বা Question, বা Intelligence ৰ সলনি Intellectual দিয়ে, সেয়ে এটাও প্ৰকৃত সম্প্ৰসাৰণ নহয়।"),
50: ("English says 'good at' a subject or a skill, so 'good at mathematics' is right. 'On', 'for' and 'in' are used with "
     "other adjectives and do not combine with good in this sense.",
     "ইংৰাজীত বিষয় বা দক্ষতাৰ লগত 'good at' কোৱা হয়, সেয়ে 'good at mathematics' শুদ্ধ। 'on', 'for' আৰু 'in' আন বিশেষণৰ "
     "লগত ব্যৱহাৰ হয়, এই অৰ্থত good ৰ লগত নালাগে।"),
}
