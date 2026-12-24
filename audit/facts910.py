"""Per-row facts for batch 910, the adre-grade-3 environment and pollution bank (377 rows).

Each entry is the sentence that settles the row: what the answer is, and why the other three choices do not fit. The
builder (audit/fix910.py) puts it in front of the answer, so every explanation stands on a fact rather than on a
restatement of the question.
"""

FACTS = {
    0: ('The environment is everything that surrounds a living thing, and it is made of two parts: the living part, '
        'such as plants, animals and microbes, and the non-living part, such as air, water, soil and sunlight. Only one '
        'of the four choices names both parts together, and the others each name a fragment of it.',
        'পৰিৱেশ হ\'ল এটা জীৱক আগুৰি থকা সকলো বস্তু — জীৱিত অংশ যেনে উদ্ভিদ, প্ৰাণী আৰু অনুজীৱ, আৰু নিৰ্জীৱ অংশ যেনে '
        'বায়ু, পানী, মাটি আৰু সূৰ্যৰ পোহৰ। চাৰিটা বিকল্পৰ ভিতৰত এটাই দুয়োটা অংশ একেলগে কয়, বাকী তিনিটাই কেৱল এটা '
        'অংশৰ নাম লয়।'),
    1: ('The earth has three zones — the lithosphere of rock, the hydrosphere of water and the atmosphere of air — and '
        'the biosphere is the thin belt where all three meet and living things can exist. A zone with no life is not the '
        'biosphere, and rock or water alone is only one part of it.',
        'পৃথিৱীৰ তিনিটা মণ্ডল — শিলৰ শিলামণ্ডল, পানীৰ জলমণ্ডল আৰু বায়ুৰ বায়ুমণ্ডল — আৰু জীৱমণ্ডল হ\'ল সেই পাতল '
        'বলয় য\'ত তিনিওটা মিলি জীৱন সম্ভৱ হয়। জীৱন নথকা অঞ্চল জীৱমণ্ডল নহয়, আৰু কেৱল শিল বা পানী তাৰ এটা অংশহে।'),
    2: ('Abiotic means without life, so the abiotic part of the environment is the non-living part: air, water, soil, '
        'light and temperature. Plants, animals and microbes are living, so they belong to the biotic part and cannot '
        'be the abiotic component.',
        'অজৈৱ মানে জীৱনহীন, গতিকে পৰিৱেশৰ অজৈৱ অংশ হ\'ল নিৰ্জীৱ অংশ — বায়ু, পানী, মাটি, পোহৰ আৰু উষ্ণতা। উদ্ভিদ, '
        'প্ৰাণী আৰু অনুজীৱ জীৱিত, গতিকে সেয়া জৈৱ অংশত পৰে।'),
    3: ('Biotic means living, so the biotic part of the environment is every living thing: plants, animals and '
        'microbes, together with their remains. Air, water and soil carry no life of their own, so they are the abiotic '
        'part and not this one.',
        'জৈৱ মানে জীৱিত, গতিকে পৰিৱেশৰ জৈৱ অংশ হ\'ল প্ৰতিটো জীৱ — উদ্ভিদ, প্ৰাণী আৰু অনুজীৱ। বায়ু, পানী আৰু মাটিত '
        'নিজস্ব জীৱন নাই, গতিকে সেয়া অজৈৱ অংশ।'),
    4: ('An ecosystem is a working unit in which the living things of a place and its non-living surroundings — soil, '
        'water, air and sunlight — act on one another. A group of plants alone, or a rock alone, has no exchange of '
        'energy and matter, so it is not an ecosystem.',
        'পৰিৱেশ তন্ত্ৰ হ\'ল এটা কাৰ্যকৰী একক, য\'ত এখন ঠাইৰ জীৱবোৰে মাটি, পানী, বায়ু আৰু সূৰ্যৰ পোহৰৰ লগত '
        'পৰস্পৰে ক্ৰিয়া কৰে। কেৱল উদ্ভিদ বা কেৱল শিল ল\'লে শক্তি আৰু পদাৰ্থৰ আদান-প্ৰদান নহয়, গতিকে সেয়া পৰিৱেশ '
        'তন্ত্ৰ নহয়।'),
    5: ('Natural ecosystems are made by nature without human help: forests, grasslands, rivers, lakes and oceans. A '
        'forest grows on its own from seed and soil, while a city, a factory and a dam are all built and kept going by '
        'people, so they are not natural.',
        'প্ৰাকৃতিক পৰিৱেশ তন্ত্ৰ মানুহৰ সহায় নোহোৱাকৈ প্ৰকৃতিয়ে গঢ়ে — অৰণ্য, ঘাঁহনি, নদী, বিল আৰু সাগৰ। অৰণ্য '
        'নিজেই বীজ আৰু মাটিৰ পৰা গজে, কিন্তু নগৰ, কাৰখানা আৰু বান্ধ মানুহে সাজি ৰাখে, গতিকে সেয়া প্ৰাকৃতিক নহয়।'),
    6: ('An artificial ecosystem is one that people create and maintain, such as a cropland, a garden, an aquarium or a '
        'fish pond. A cropland needs ploughing, sowing, watering and weeding every season; a forest, a river and a '
        'desert look after themselves and are natural.',
        'কৃত্ৰিম পৰিৱেশ তন্ত্ৰ মানুহে সৃষ্টি কৰি ৰখা তন্ত্ৰ — পথাৰ, বাৰী, একুৱেৰিয়াম বা মাছৰ পুখুৰী। পথাৰত '
        'হাল বোৱা, সিঁচা, পানী দিয়া আৰু নিৰাই দিয়া লাগে; অৰণ্য, নদী আৰু মৰুভূমি নিজেই চলি থাকে।'),
    7: ('Producers are the green plants, because they carry chlorophyll and make their own food from sunlight, water '
        'and carbon dioxide. Animals, insects and microbes cannot make food in this way, so they are consumers or '
        'decomposers and not producers.',
        'উৎপাদক হ\'ল সেউজীয়া উদ্ভিদ, কাৰণ সিহঁতত ক্ল\'ৰোফিল থাকে আৰু সূৰ্যৰ পোহৰ, পানী আৰু কাৰ্বন ডাইঅক্সাইডৰ পৰা '
        'নিজেই খাদ্য বনায়। প্ৰাণী, পতংগ আৰু অনুজীৱে এইদৰে খাদ্য বনাব নোৱাৰে, গতিকে সিহঁত উপভোক্তা বা বিয়োজক।'),
    8: ('Consumers are the animals, because they cannot make their own food and must eat plants or other animals. '
        'Green plants are producers and microbes are decomposers, so neither of them is a consumer in this sense.',
        'উপভোক্তা হ\'ল প্ৰাণী, কাৰণ সিহঁতে নিজৰ খাদ্য বনাব নোৱাৰে আৰু উদ্ভিদ বা আন প্ৰাণী খাব লাগে। সেউজীয়া '
        'উদ্ভিদ উৎপাদক আৰু অনুজীৱ বিয়োজক, গতিকে সেয়া উপভোক্তা নহয়।'),
    9: ('Decomposers are the organisms that break dead plants and animals down into simple substances and return them '
        'to the soil — bacteria and fungi do most of this work. Producers make food and consumers eat it, but neither '
        'breaks dead matter down.',
        'বিয়োজক হ\'ল সেই জীৱ যিয়ে মৃত উদ্ভিদ আৰু প্ৰাণী ভাঙি সরল পদাৰ্থলৈ ৰূপান্তৰ কৰি মাটিত ঘূৰাই দিয়ে — বেছিভাগ '
        'কাম বেক্টেৰিয়া আৰু ভেঁকুৰে কৰে। উৎপাদকে খাদ্য বনায় আৰু উপভোক্তাই খায়, কিন্তু মৃত পদাৰ্থ ভাঙে নাই।'),
    10: ('A food chain is the line along which energy passes from the plant that makes the food to the animal that eats '
         'it and on to the animal that eats that one. It shows the transfer of energy, not of soil, water or air.',
         'খাদ্য শৃংখল হ\'ল সেই শাৰী যেদি শক্তি খাদ্য বনোৱা উদ্ভিদৰ পৰা খোৱা প্ৰাণীলৈ আৰু তাৰ পৰা তাক খোৱা '
         'প্ৰাণীলৈ যায়। ই শক্তিৰ হস্তান্তৰ দেখুৱায়, মাটি, পানী বা বায়ুৰ নহয়।'),
    11: ('Energy in a food chain always moves one way: from the producers, which trap sunlight, to the consumers that '
         'eat them, and then to the next consumer. It never runs backwards, because an animal cannot pass energy back '
         'into a plant.',
         'খাদ্য শৃংখলত শক্তি সদায় এটা দিশে যায় — সূৰ্যৰ পোহৰ ধৰি ৰখা উৎপাদকৰ পৰা তাক খোৱা উপভোক্তালৈ, আৰু তাৰ '
         'পিছত পৰৱৰ্তী উপভোক্তালৈ। ই কেতিয়াও উভতি নাযায়।'),
    12: ('The sun is the ultimate source of energy in every ecosystem, because green plants can trap sunlight and turn '
         'it into food, and every other living thing depends on that food. Soil, water and wind carry energy about but '
         'do not create it.',
         'প্ৰতিটো পৰিৱেশ তন্ত্ৰৰ শক্তিৰ মূল উৎস সূৰ্য, কাৰণ সেউজীয়া উদ্ভিদে সূৰ্যৰ পোহৰ ধৰি খাদ্যলৈ ৰূপান্তৰ কৰে '
         'আৰু বাকী সকলো জীৱ সেই খাদ্যৰ ওপৰত নিৰ্ভৰ কৰে।'),
    13: ('The ten percent law says that only about one tenth of the energy at one step of a food chain passes to the '
         'next step, the rest being lost as heat. Raymond Lindeman put this law forward in 1942, and it explains why '
         'food chains are short.',
         'দহ শতাংশ নিয়মে কয় যে খাদ্য শৃংখলৰ এটা স্তৰৰ শক্তিৰ প্ৰায় দহ ভাগৰ এভাগহে পৰৱৰ্তী স্তৰলৈ যায়, বাকীখিনি '
         'তাপ হৈ হেৰায়। ৰেমণ্ড লিণ্ডমেনে ১৯৪২ চনত এই নিয়ম আগবঢ়াইছিল।'),
    14: ('A food web is what several food chains make when they cross, because most animals eat more than one kind of '
         'food and are eaten by more than one predator. A single chain is one line through that web, not the web '
         'itself.',
         'বহুতো খাদ্য শৃংখল ইটোৱে সিটো কটাৰ পৰা যি জালৰ সৃষ্টি হয় সেয়াই খাদ্য জাল, কাৰণ বেছিভাগ প্ৰাণীয়ে এধৰণৰ '
         'বেছি খাদ্য খায় আৰু এটাতকৈ বেছি চিকাৰীয়ে ধৰে।'),
    15: ('The pyramid of energy is always upright, because energy is lost as heat at every step, so each higher level '
         'holds less energy than the one below it. It can never be inverted, which is why it is drawn broad at the '
         'bottom and narrow at the top.',
         'শক্তিৰ পিৰামিড সদায় ঊৰ্ধ্বমুখী, কাৰণ প্ৰতিটো স্তৰত শক্তি তাপ হৈ হেৰায়, গতিকে ওপৰৰ স্তৰত তলৰতকৈ কম শক্তি '
         'থাকে। ই কেতিয়াও ওলোটা হ\'ব নোৱাৰে।'),
    16: ('Biodiversity is the variety of living things — of species, of the genes inside them, and of the ecosystems '
         'they form. It is not the variety of rocks, rivers or climate, which are the non-living setting for that '
         'variety.',
         'জৈৱবৈচিত্ৰ্য হ\'ল জীৱবোৰৰ বৈচিত্ৰ্য — প্ৰজাতিৰ, সিহঁতৰ ভিতৰৰ জিনৰ, আৰু সিহঁতে গঢ়া পৰিৱেশ তন্ত্ৰৰ। ই শিল, '
         'নদী বা জলবায়ুৰ বৈচিত্ৰ্য নহয়।'),
    17: ('A mega-diverse country is one that holds a very large share of the world\'s species, and India is one of '
         'seventeen such countries, with about eight percent of all recorded species on about two percent of the '
         'world\'s land. No other country in the choices is counted among the seventeen.',
         'মেগা-বৈচিত্ৰ্যপূৰ্ণ দেশ হ\'ল সেই দেশ য\'ত বিশ্বৰ প্ৰজাতিৰ খুব ডাঙৰ অংশ আছে; ভাৰত সোতৰখন এনে দেশৰ এটা, '
         'বিশ্বৰ দুই শতাংশ ভূমিত আটাইবোৰ প্ৰজাতিৰ আঠ শতাংশৰ ওচৰা-উচৰি আছে।'),
    18: ('A biodiversity hotspot is a region that is very rich in species found nowhere else, and that has already lost '
         'most of its original vegetation. Both parts matter: richness alone, or a threat alone, does not make a '
         'hotspot.',
         'জৈৱবৈচিত্ৰ্যৰ হটস্পট হ\'ল এনে অঞ্চল য\'ত আন ক\'তো নোপোৱা প্ৰজাতিৰ প্ৰাচুৰ্য আছে আৰু যাৰ মূল উদ্ভিদৰ '
         'বেছিভাগ ইতিমধ্যে হেৰাইছে। দুয়োটা চৰ্ত একেলগে লাগে।'),
    19: ('India has four biodiversity hotspots: the Himalayas, the Indo-Burma region, the Western Ghats and Sundaland, '
         'of which the Western Ghats run down the west coast behind the coastal plain. The Thar desert, the Ganga plain '
         'and the Deccan plateau are not hotspots.',
         'ভাৰতত চাৰিটা জৈৱবৈচিত্ৰ্যৰ হটস্পট আছে — হিমালয়, ইন্দো-বাৰ্মা অঞ্চল, পশ্চিম ঘাট আৰু চুণ্ডালেণ্ড; তাৰ ভিতৰত '
         'পশ্চিম ঘাট পশ্চিম উপকূলৰ কাষেৰে দক্ষিণলৈ নামিছে।'),
    20: ('The Indo-Burma hotspot covers the hill country where India meets Myanmar, so it takes in the whole of '
         'north-east India including Assam. The Western Ghats lie in the south-west and the Sundarbans are coastal '
         'mangroves, so neither is the north-eastern hotspot.',
         'ইন্দো-বাৰ্মা হটস্পটে ভাৰত আৰু ম্যানমাৰৰ সংযোগস্থলৰ পাহাৰীয়া অঞ্চল সামৰে, গতিকে অসমকে ধৰি সমগ্ৰ '
         'উত্তৰ-পূব ভাৰত ইয়াত পৰে। পশ্চিম ঘাট দক্ষিণ-পশ্চিমত।'),
    21: ('The Eastern Himalayas are called the cradle of biodiversity in India because their slopes rise from the '
         'tropical plains to the snow line in a short distance, giving many climates and habitats side by side. The '
         'Western Ghats, the Sundarbans and the Thar lie outside that belt.',
         'পূব হিমালয়ক ভাৰতৰ জৈৱবৈচিত্ৰ্যৰ ওচৰা-উচৰি বুলি কোৱা হয়, কাৰণ তাৰ ঢাপ অলপ দূৰতে কৰ্কটীয় সমতলৰ পৰা '
         'বৰফৰ ৰেখালৈ উঠে, গতিকে বহুতো জলবায়ু আৰু বাসস্থান কাষে কাষে থাকে।'),
    22: ('Extinction means that the last member of a species has died, so the species has gone from the earth for ever. '
         'A fall in numbers, a move to a new place or a protected status are all short of that, because the species '
         'still exists.',
         'বিলুপ্তি মানে এটা প্ৰজাতিৰ শেষ জীৱটোও মৰি গ\'ল, গতিকে প্ৰজাতিটো পৃথিৱীৰ পৰা চিৰদিনলৈ হেৰাল। সংখ্যা কমি '
         'যোৱা, নতুন ঠাইলৈ যোৱা বা সুৰক্ষিত মৰ্যাদা পোৱা — এইবোৰ বিলুপ্তি নহয়।'),
    23: ('The Great Indian Bustard is critically endangered: fewer than a few hundred survive, mostly in the grasslands '
         'of Rajasthan and Gujarat, where power lines and lost grassland keep pressing on them. The other three '
         'choices are common or only near-threatened species.',
         'ভাৰতীয় মালাধন (গ্ৰেট ইণ্ডিয়ান বাষ্টাৰ্ড) অতি সংকটাপন্ন — কেইশতাধিকহে বাকী, বেছিভাগ ৰাজস্থান আৰু '
         'গুজৰাটৰ ঘাঁহনিত, য\'ত বিদ্যুৎ লাইন আৰু ঘাঁহনি হেৰোৱাই হেঁচা দি আছে।'),
    24: ('The one-horned rhinoceros is found mainly in the tall grassland and swamps of the Brahmaputra valley, and '
         'Kaziranga in Assam holds by far the largest number of them. Africa has its own two-horned rhinos, but the '
         'one-horned animal is an Indian and Nepalese species.',
         'এশিঙীয়া গঁড় মূলতে ব্ৰহ্মপুত্ৰ উপত্যকাৰ ওখ ঘাঁহনি আৰু জলাহত পোৱা যায়, আৰু অসমৰ কাজিৰঙাত আটাইতকৈ বেছি '
         'সংখ্যাত আছে। আফ্ৰিকাত দুশিঙীয়া গঁড় আছে, কিন্তু এশিঙীয়া ভাৰত-নেপালৰ প্ৰজাতি।'),
    25: ('Kaziranga National Park in Assam is famous for the greater one-horned rhinoceros, and it holds about '
         'two-thirds of the world population of the animal. It is also a tiger reserve and a World Heritage Site, but '
         'the rhino is what it is known for.',
         'অসমৰ কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যান এশিঙীয়া গঁড়ৰ বাবে বিখ্যাত, আৰু বিশ্বৰ প্ৰায় দুই-তৃতীয়াংশ গঁড় ইয়াতে '
         'আছে। ই বাঘ সংৰক্ষিত বনাঞ্চল আৰু বিশ্ব ঐতিহ্য ক্ষেত্ৰও।'),
    26: ('Kaziranga was declared a UNESCO World Heritage Site in 1985 for its grassland and wetland habitats and for '
         'the rhino, tiger, wild buffalo and swamp deer that live in them. A biosphere reserve, a Ramsar site and a '
         'tiger reserve are different kinds of recognition.',
         'কাজিৰঙাক ১৯৮৫ চনত ইউনেস্ক\'ৰ বিশ্ব ঐতিহ্য ক্ষেত্ৰ ঘোষণা কৰা হৈছিল, তাৰ ঘাঁহনি, জলাহ আৰু গঁড়, বাঘ, '
         'ম\'হ, দল-হৰিণাৰ বাবে। বায়\'স্ফেয়াৰ ৰিজাৰ্ভ বা ৰামছাৰ স্থান সুকীয়া স্বীকৃতি।'),
    27: ('Project Tiger was launched in 1973 to save the tiger by protecting its habitat in special reserves, and '
         'Kaziranga and Manas were among the first nine reserves. The years 1972 and 1986 belong to the Wildlife Act '
         'and the Environment Act, not to this project.',
         'বাঘ সুৰক্ষাৰ বাবে ১৯৭৩ চনত প্ৰজেক্ট টাইগাৰ আৰম্ভ হৈছিল, বিশেষ সংৰক্ষিত বনাঞ্চলত তাৰ বাসস্থান ৰক্ষা কৰি। '
         '১৯৭২ আৰু ১৯৮৬ চন বন্যপ্ৰাণী আইন আৰু পৰিৱেশ আইনৰ।'),
    28: ('Project Elephant was launched in 1992 to protect elephants, their corridors and their habitat, and Assam is '
         'one of the leading elephant states. Project Tiger, which came first, was launched in 1973 and deals with a '
         'different animal.',
         'হাতী, তাৰ কৰিডৰ আৰু বাসস্থান ৰক্ষাৰ বাবে ১৯৯২ চনত প্ৰজেক্ট এলিফেণ্ট আৰম্ভ হৈছিল, আৰু অসম হাতীৰ '
         'প্ৰধান ৰাজ্যবোৰৰ এটা। প্ৰজেক্ট টাইগাৰ ১৯৭৩ চনৰ।'),
    29: ('The Wildlife (Protection) Act was passed in 1972 and it is the law that set up national parks, sanctuaries '
         'and the schedules that list protected species. The Environment (Protection) Act is later, 1986, and the '
         'water and air acts are 1974 and 1981.',
         '১৯৭২ চনত বন্যপ্ৰাণী (সংৰক্ষণ) আইন গৃহীত হৈছিল, আৰু এই আইনেই ৰাষ্ট্ৰীয় উদ্যান, অভয়াৰণ্য আৰু সুৰক্ষিত '
         'প্ৰজাতিৰ তালিকা সৃষ্টি কৰিছিল। পৰিৱেশ আইন ১৯৮৬ চনৰ।'),
    30: ('The Environment (Protection) Act was passed in 1986, after the Bhopal gas tragedy showed that one umbrella '
         'law was needed to cover air, water, soil and hazardous waste together. The Wildlife Act of 1972 and the '
         'water and air acts of 1974 and 1981 came earlier and cover narrower ground.',
         'ভোপাল গেছ দুৰ্ঘটনাই দেখুওৱাৰ পিছত, বায়ু, পানী, মাটি আৰু বিপজ্জনক আৱৰ্জনা একেলগে সামৰিবলৈ ১৯৮৬ চনত '
         'পৰিৱেশ (সংৰক্ষণ) আইন গৃহীত হয়।'),
    31: ('The Water (Prevention and Control of Pollution) Act was passed in 1974, and it created the Central and State '
         'Pollution Control Boards with power to test and stop water pollution. The Air Act came seven years later, in '
         '1981, and deals with a different kind of pollution.',
         '১৯৭৪ চনত জল (প্ৰদূষণ নিয়ন্ত্ৰণ আৰু প্ৰতিৰোধ) আইন গৃহীত হয়, আৰু এই আইনেই কেন্দ্ৰীয় আৰু ৰাজ্যিক প্ৰদূষণ '
         'নিয়ন্ত্ৰণ পৰিষদ সৃষ্টি কৰিলে। বায়ু আইন ১৯৮১ চনৰ।'),
    32: ('The Air (Prevention and Control of Pollution) Act was passed in 1981, and it gives the pollution boards power '
         'to set standards for emissions and to declare air pollution control areas. The Water Act of 1974 is its '
         'counterpart for rivers and lakes.',
         '১৯৮১ চনত বায়ু (প্ৰদূষণ নিয়ন্ত্ৰণ আৰু প্ৰতিৰোধ) আইন গৃহীত হয়, যিয়ে প্ৰদূষণ পৰিষদক নিৰ্গমনৰ মান নিৰ্ধাৰণ '
         'আৰু বায়ু প্ৰদূষণ নিয়ন্ত্ৰণ অঞ্চল ঘোষণা কৰাৰ ক্ষমতা দিয়ে।'),
    33: ('The Central Pollution Control Board is the apex body: it sets national standards, coordinates the State '
         'Pollution Control Boards and advises the central government. A state board, a municipal corporation and the '
         'forest department each work under it or beside it.',
         'কেন্দ্ৰীয় প্ৰদূষণ নিয়ন্ত্ৰণ পৰিষদ হ\'ল শীৰ্ষ সংস্থা — ই জাতীয় মান নিৰ্ধাৰণ কৰে, ৰাজ্যিক পৰিষদবোৰৰ '
         'সমন্বয় ৰাখে আৰু কেন্দ্ৰীয় চৰকাৰক পৰামৰ্শ দিয়ে।'),
    34: ('Pollution is the addition of harmful substances or energy to air, water, soil or sound at a level that harms '
         'living things. The key words are harmful and at a harmful level: a natural substance in the wrong amount, '
         'such as sewage in a river, is pollution too.',
         'প্ৰদূষণ হ\'ল বায়ু, পানী, মাটি বা শব্দত ক্ষতিকৰ পদাৰ্থ বা শক্তি এনে পৰিমাণে যোগ কৰা যিয়ে জীৱক ক্ষতি কৰে। '
         'মূল কথা — ক্ষতিকৰ আৰু ক্ষতিকৰ পৰিমাণে।'),
    35: ('Carbon monoxide is the most common air pollutant by quantity in city air, because it comes from every vehicle '
         'engine and every open fire that burns fuel without enough oxygen. It is colourless and odourless, and it '
         'binds to haemoglobin in the blood.',
         'পৰিমাণৰ হিচাপে নগৰৰ বায়ুত আটাইতকৈ বেছি পোৱা বায়ু প্ৰদূষক হ\'ল কাৰ্বন মনоксид, কাৰণ প্ৰতিখন গাড়ীৰ '
         'ইঞ্জিন আৰু কম অক্সিজেনত জ্বলা প্ৰতিখন জুইৰ পৰা ই ওলায়।'),
    36: ('Carbon dioxide is the gas most responsible for the present global warming, because burning coal, oil and gas '
         'pours billions of tonnes of it into the air each year and it traps heat for a long time. Methane and nitrous '
         'oxide are also greenhouse gases but are released in far smaller amounts.',
         'বৰ্তমানৰ গোলকীয় উষ্ণতা বৃদ্ধিৰ বাবে আটাইতকৈ বেছি দায়ী গেছ হ\'ল কাৰ্বন ডাইঅক্সাইড, কাৰণ কয়লা, তেল আৰু '
         'গেছ জ্বলোৱাৰ পৰা বছৰি কোটি কোটি টন ই বায়ুত ওলায়।'),
    37: ('Methane is a greenhouse gas: it is released by paddy fields, cattle, landfills and coal mines, and molecule '
         'for molecule it traps far more heat than carbon dioxide. Oxygen and nitrogen are the main gases of the air '
         'but neither traps heat.',
         'মিথেন এটা গ্ৰীণহাউছ গেছ — ধাননি, গৰু-ম\'হ, আৱৰ্জনাৰ ভৰল আৰু কয়লা খনিয়ে ইয়াক এৰি দিয়ে, আৰু অণুৰ হিচাপত '
         'ই কাৰ্বন ডাইঅক্সাইডতকৈ বহুগুণ তাপ ধৰি ৰাখে।'),
    38: ('The greenhouse effect itself is natural: gases in the air hold some of the heat that the earth gives off and '
         'keep the planet warm enough for life. The problem is the enhanced greenhouse effect, caused by the extra '
         'gases that human activity adds.',
         'গ্ৰীণহাউছ প্ৰভাৱ নিজেই প্ৰাকৃতিক — বায়ুৰ গেছে পৃথিৱীয়ে এৰি দিয়া তাপৰ কিছু অংশ ধৰি ৰাখি গ্ৰহটো জীৱনৰ '
         'বাবে উমলৈ ৰাখে। সমস্যা হ\'ল মানুহে যোগ কৰা অতিৰিক্ত গেছেৰে বঢ়া প্ৰভাৱ।'),
    39: ('Global warming melts glaciers and polar ice, and the melted water raises the level of the sea, which drowns '
         'low coasts and islands. A fall in sea level, colder winters or more rain alone are not the main result of a '
         'warmer earth.',
         'গোলকীয় উষ্ণতা বৃদ্ধিয়ে হিমবাহ আৰু মেৰুৰ বৰফ গলায়, আৰু গলা পানীয়ে সাগৰৰ পৃষ্ঠ ওপৰলৈ তোলে, যাৰ ফলত '
         'নিচু উপকূল আৰু দ্বীপ ডুব যায়।'),
}
