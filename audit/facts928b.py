"""Per-row facts for batch 928, part B: rows 40-79 of the parts-of-speech bank.

Rows 40-59 are the five noun kinds and rows 60-79 the seven pronoun kinds. Each row gives the test that separates the
keyed kind from the other options, then reads the sentence back.
"""

STEMS = {}
OPTIONS = {}

FACTS = {
    40: ("Dhaka names one particular city and is written with a capital letter, which is the mark of a proper noun. A "
         "common noun names a class, as city does for any city. Check: \"Dhaka is a big city\" puts the particular name "
         "beside the class word.",
         "Dhaka এ এটা নিৰ্দিষ্ট চহৰৰ নাম কয় আৰু ডাঙৰ আখৰেৰে লিখা হয়, যিটো ব্যক্তিবাচক বিশেষ্যৰ চিন। জাতিবাচক বিশেষ্যই "
         "শ্ৰেণীৰ নাম কয়, city ৰ দৰে। পৰীক্ষা: \"Dhaka is a big city\" ত নিৰ্দিষ্ট নাম আৰু শ্ৰেণী শব্দ কাষে কাষে আছে।"),
    41: ("City names no particular place; it is a class word that any town of that size can take, so it is a common "
         "noun. Dhaka in the same sentence is the proper noun. Check: \"Dhaka is a big city\" contrasts the name with "
         "the class.",
         "City য়ে কোনো নিৰ্দিষ্ট ঠাইৰ নাম নকয়; ই শ্ৰেণীৰ শব্দ, তেনে আকাৰৰ যিকোনো চহৰে ইয়াক ল'ব পাৰে, গতিকে ই জাতিবাচক "
         "বিশেষ্য। একে বাক্যৰ Dhaka ব্যক্তিবাচক। পৰীক্ষা: \"Dhaka is a big city\" ত নাম আৰু শ্ৰেণীৰ পাৰ্থক্য দেখায়।"),
    42: ("Flock names one group of birds taken together as a single unit, which is what a collective noun does. A "
         "common noun would name the birds one by one. Check: \"A flock of birds flew over the field\" counts the "
         "group, not each bird.",
         "Flock এ চৰাইৰ এটা গোটক একক হিচাপে কয়, যিটো সমষ্টিবাচক বিশেষ্যৰ কাম। জাতিবাচক বিশেষ্যই চৰাইবোৰ এটাই এটাইকৈ "
         "ক'লেহেঁতেন। পৰীক্ষা: \"A flock of birds flew over the field\" এ গোটটো গণে, প্ৰতিটো চৰাই নহয়।"),
    43: ("Honesty names a quality of mind that cannot be seen or touched, so it is an abstract noun. A material noun "
         "would name a substance, as gold does. Check: \"Honesty is the best policy\" speaks of a quality, not an "
         "object.",
         "Honesty য়ে মনৰ এটা গুণৰ নাম কয়, যাক দেখা বা স্পৰ্শ কৰা নাযায়, গতিকে ই গুণবাচক বিশেষ্য। বস্তুবাচক বিশেষ্যই "
         "পদাৰ্থৰ নাম ক'লেহেঁতেন, gold ৰ দৰে। পৰীক্ষা: \"Honesty is the best policy\" এ বস্তু নহয়, গুণৰ কথা কয়।"),
    44: ("Gold names the substance the ring is made of, not a particular piece of it, so it is a material noun. A "
         "collective noun would name a group. Check: \"This ring is made of gold\" puts gold after made of, the "
         "material slot.",
         "Gold এ আঙঠিটো যি পদাৰ্থৰে বনোৱা সেই পদাৰ্থৰ নাম কয়, তাৰ এটা নিৰ্দিষ্ট টুকুৰাৰ নহয়, গতিকে ই বস্তুবাচক বিশেষ্য। "
         "সমষ্টিবাচক বিশেষ্যই গোটৰ নাম ক'লেহেঁতেন। পৰীক্ষা: \"This ring is made of gold\" ত gold made of ৰ পিছত, অৰ্থাৎ "
         "পদাৰ্থৰ ঠাইত।"),
    45: ("Team names a group of players taken as one unit, so it is a collective noun. A common noun would name the "
         "players separately. Check: \"Our team won the match\" treats the whole side as one winner.",
         "Team এ খেলুৱৈৰ এটা গোটক একক হিচাপে কয়, গতিকে ই সমষ্টিবাচক বিশেষ্য। জাতিবাচক বিশেষ্যই খেলুৱৈসকলক পৃথকে "
         "পৃথকে ক'লেহেঁতেন। পৰীক্ষা: \"Our team won the match\" এ গোটেই দলটোক এজন বিজয়ী হিচাপে লয়।"),
    46: ("Beauty names a quality that the eye judges but the hand cannot hold, so it is an abstract noun. A material "
         "noun would name a substance. Check: \"The beauty of the valley amazed us\" speaks of a quality of the "
         "valley.",
         "Beauty য়ে এনে এটা গুণৰ নাম কয় যাক চকুৱে বিচাৰে কিন্তু হাতে ধৰিব নোৱাৰে, গতিকে ই গুণবাচক বিশেষ্য। বস্তুবাচক "
         "বিশেষ্যই পদাৰ্থৰ নাম ক'লেহেঁতেন। পৰীক্ষা: \"The beauty of the valley amazed us\" এ উপত্যকাৰ গুণৰ কথা কয়।"),
    47: ("Assam names one particular state and begins with a capital letter, so it is a proper noun. A common noun "
         "would name a class of places. Check: \"Assam is famous for tea\" puts a single name in the subject slot.",
         "Assam এ এটা নিৰ্দিষ্ট ৰাজ্যৰ নাম কয় আৰু ডাঙৰ আখৰেৰে আৰম্ভ হয়, গতিকে ই ব্যক্তিবাচক বিশেষ্য। জাতিবাচক বিশেষ্যই "
         "ঠাইৰ শ্ৰেণীৰ নাম ক'লেহেঁতেন। পৰীক্ষা: \"Assam is famous for tea\" ত কৰ্তাৰ ঠাইত এটাই নাম আছে।"),
    48: ("Student names any member of a class of learners, not one named person, so it is a common noun. A proper noun "
         "would name a particular learner. Check: \"Every student must attend the class\" applies to all of them "
         "equally.",
         "Student য়ে শিকাৰু শ্ৰেণীৰ যিকোনো সদস্যৰ নাম কয়, এজন নিৰ্দিষ্ট ব্যক্তিৰ নহয়, গতিকে ই জাতিবাচক বিশেষ্য। "
         "ব্যক্তিবাচক বিশেষ্যই এজন নিৰ্দিষ্ট শিকাৰুৰ নাম ক'লেহেঁতেন। পৰীক্ষা: \"Every student must attend the class\" "
         "সকলোৰে বাবে সমানে খাটে।"),
    49: ("Iron names the substance the gate is made of, so it is a material noun. An abstract noun would name a "
         "quality. Check: \"The gate is made of iron\" puts iron in the material slot after made of.",
         "Iron এ গেটখন যি পদাৰ্থৰে বনোৱা সেই পদাৰ্থৰ নাম কয়, গতিকে ই বস্তুবাচক বিশেষ্য। গুণবাচক বিশেষ্যই গুণৰ নাম "
         "ক'লেহেঁতেন। পৰীক্ষা: \"The gate is made of iron\" ত iron made of ৰ পিছত পদাৰ্থৰ ঠাইত আছে।"),
    50: ("Crowd names many people gathered and counted as one body, so it is a collective noun. A common noun would "
         "name the people one at a time. Check: \"A large crowd gathered in the market\" counts the gathering, not the "
         "persons.",
         "Crowd এ গোট খোৱা বহু মানুহক এটা গোট হিচাপে গণে, গতিকে ই সমষ্টিবাচক বিশেষ্য। জাতিবাচক বিশেষ্যই মানুহবোৰ এজন "
         "এজনকৈ ক'লেহেঁতেন। পৰীক্ষা: \"A large crowd gathered in the market\" এ সমাগম গণে, ব্যক্তিক নহয়।"),
    51: ("Childhood names a period of life, which has no shape or weight, so it is an abstract noun. A common noun "
         "would name a thing. Check: \"He spent his childhood in the village\" speaks of a stretch of time, not an "
         "object.",
         "Childhood য়ে জীৱনৰ এটা কালৰ নাম কয়, যাৰ আকৃতি বা ওজন নাই, গতিকে ই গুণবাচক বিশেষ্য। জাতিবাচক বিশেষ্যই বস্তুৰ "
         "নাম ক'লেহেঁতেন। পৰীক্ষা: \"He spent his childhood in the village\" এ সময়ৰ ছোৱালৰ কথা কয়, বস্তুৰ নহয়।"),
    52: ("Ganga names one particular river and takes a capital letter, so it is a proper noun. A common noun would say "
         "river. Check: \"The Ganga flows into the Bay of Bengal\" names a single river and a single bay.",
         "Ganga এ এখন নিৰ্দিষ্ট নদীৰ নাম কয় আৰু ডাঙৰ আখৰ লয়, গতিকে ই ব্যক্তিবাচক বিশেষ্য। জাতিবাচক বিশেষ্যই river "
         "কলেহেঁতেন। পৰীক্ষা: \"The Ganga flows into the Bay of Bengal\" ত এখন নদী আৰু এখন উপসাগৰৰ নাম আছে।"),
    53: ("Book names any one of a whole class of objects, so it is a common noun. A proper noun would name a titled "
         "work, as the Gitanjali. Check: \"She bought a new book\" leaves the particular book unnamed.",
         "Book এ এটা শ্ৰেণীৰ যিকোনো এখন বস্তুৰ নাম কয়, গতিকে ই জাতিবাচক বিশেষ্য। ব্যক্তিবাচক বিশেষ্যই নামযুক্ত গ্ৰন্থ "
         "ক'লেহেঁতেন, the Gitanjali ৰ দৰে। পৰীক্ষা: \"She bought a new book\" ত কোনখন কিতাপ তাৰ নাম নাই।"),
    54: ("Bunch names several grapes held together and treated as one, so it is a collective noun. A material noun "
         "would name the substance. Check: \"He gave me a bunch of grapes\" counts one group of grapes.",
         "Bunch এ একেলগে ধৰা কেইটামান আঙুৰক এটা হিচাপে কয়, গতিকে ই সমষ্টিবাচক বিশেষ্য। বস্তুবাচক বিশেষ্যই পদাৰ্থৰ নাম "
         "ক'লেহেঁতেন। পৰীক্ষা: \"He gave me a bunch of grapes\" এ আঙুৰৰ এটা গোট গণে।"),
    55: ("Freedom names a state of being that cannot be touched, so it is an abstract noun. A collective noun would "
         "name a group of people. Check: \"We fought for freedom\" names the state they fought for, not a body.",
         "Freedom য়ে এনে এটা অৱস্থাৰ নাম কয় যাক স্পৰ্শ কৰিব নোৱাৰি, গতিকে ই গুণবাচক বিশেষ্য। সমষ্টিবাচক বিশেষ্যই "
         "মানুহৰ গোটৰ নাম ক'লেহেঁতেন। পৰীক্ষা: \"We fought for freedom\" ত তেওঁলোকে যি অৱস্থাৰ বাবে যুজিলে তাৰ নাম আছে।"),
    56: ("Silver names the metal the cup is made of, so it is a material noun. An abstract noun would name a quality. "
         "Check: \"The cup is made of silver\" puts silver in the material slot.",
         "Silver এ কাপটো যি ধাতুৰে বনোৱা সেই ধাতুৰ নাম কয়, গতিকে ই বস্তুবাচক বিশেষ্য। গুণবাচক বিশেষ্যই গুণৰ নাম "
         "ক'লেহেঁতেন। পৰীক্ষা: \"The cup is made of silver\" ত silver পদাৰ্থৰ ঠাইত আছে।"),
    57: ("Teacher names any member of a profession, not one named person, so it is a common noun. A proper noun would "
         "name the particular teacher. Check: \"Our teacher is very kind\" names the role, not the person.",
         "Teacher য়ে এটা বৃত্তিৰ যিকোনো সদস্যৰ নাম কয়, এজন নিৰ্দিষ্ট ব্যক্তিৰ নহয়, গতিকে ই জাতিবাচক বিশেষ্য। "
         "ব্যক্তিবাচক বিশেষ্যই সেই শিক্ষকজনৰ নাম ক'লেহেঁতেন। পৰীক্ষা: \"Our teacher is very kind\" ত পদটোৰ নাম আছে, "
         "ব্যক্তিৰ নহয়।"),
    58: ("Monday names one particular day and is written with a capital letter, so it is a proper noun. A common noun "
         "would say day. Check: \"We have a holiday on Monday\" fixes one day of the week.",
         "Monday এ এটা নিৰ্দিষ্ট দিনৰ নাম কয় আৰু ডাঙৰ আখৰেৰে লিখা হয়, গতিকে ই ব্যক্তিবাচক বিশেষ্য। জাতিবাচক বিশেষ্যই "
         "day কলেহেঁতেন। পৰীক্ষা: \"We have a holiday on Monday\" এ সপ্তাহৰ এটা দিন নিৰ্ধাৰণ কৰে।"),
    59: ("Kindness names a quality shown in behaviour, which has no body or weight, so it is an abstract noun. A "
         "collective noun would name a group. Check: \"Kindness costs nothing\" speaks of a quality, not an object.",
         "Kindness য়ে আচৰণত দেখা গুণৰ নাম কয়, যাৰ শৰীৰ বা ওজন নাই, গতিকে ই গুণবাচক বিশেষ্য। সমষ্টিবাচক বিশেষ্যই "
         "গোটৰ নাম ক'লেহেঁতেন। পৰীক্ষা: \"Kindness costs nothing\" এ গুণৰ কথা কয়, বস্তুৰ নহয়।"),
    60: ("I stands for the speaker's own name and changes form with person, so it is a personal pronoun. A possessive "
         "pronoun would show ownership, and I never does. Check: \"I am a student\" puts the first person form in the "
         "subject slot.",
         "I য়ে কোৱাজনৰ নিজৰ নামৰ ঠাই লয় আৰু পুৰুষ অনুসৰি ৰূপ সলায়, গতিকে ই ব্যক্তিবাচক সৰ্বনাম। অধিকাৰবাচক সৰ্বনামে "
         "মালিকীস্বত্ব দেখুৱায়, I য়ে কেতিয়াও নকৰে। পৰীক্ষা: \"I am a student\" ত প্ৰথম পুৰুষ ৰূপ কৰ্তাৰ ঠাইত আছে।"),
    61: ("Mine shows that the book belongs to me and it stands alone without a noun after it, which is what a "
         "possessive pronoun does. My would need the noun, as my book. Check: \"This book is mine\" ends with the "
         "possessive form.",
         "Mine য়ে কিতাপখন মোৰ বুলি দেখুৱায় আৰু পিছত নাম নোলোৱাকৈ অকলে ৰয়, যিটো অধিকাৰবাচক সৰ্বনামৰ কাম। my ৰ লগত নাম "
         "লাগে, my book ৰ দৰে। পৰীক্ষা: \"This book is mine\" ত অধিকাৰবাচক ৰূপেৰে শেষ হয়।"),
    62: ("Himself refers back to the subject he, so the doer and the receiver are the same person, which makes it a "
         "reflexive pronoun. A personal pronoun would point to someone else. Check: \"He hurt himself\" turns the "
         "action back on he.",
         "Himself য়ে কৰ্তা he লৈ ঘূৰি যায়, গতিকে কৰোঁতা আৰু গ্ৰহণকৰ্তা একেই ব্যক্তি, সেয়ে ই আত্মবাচক সৰ্বনাম। "
         "ব্যক্তিবাচক সৰ্বনামে আন এজনক দেখালেহেঁতেন। পৰীক্ষা: \"He hurt himself\" ত কামটো he লৈ ঘূৰি যায়।"),
    63: ("This points out one particular thing near the speaker and stands alone as the subject, so it is a "
         "demonstrative pronoun. A demonstrative adjective would need a noun after it, as this house. Check: \"This is "
         "my house\" leaves the pronoun to carry the subject.",
         "This য়ে কওঁতাৰ ওচৰৰ এটা নিৰ্দিষ্ট বস্তু দেখুৱায় আৰু কৰ্তা হিচাপে অকলে ৰয়, গতিকে ই নিৰ্দেশক সৰ্বনাম। "
         "নিৰ্দেশক বিশেষণ হ'লে পিছত নাম লাগে, this house ৰ দৰে। পৰীক্ষা: \"This is my house\" ত কৰ্তা সৰ্বনামে কঢ়িয়ায়।"),
    64: ("Who asks a question about a person and stands at the head of the question, so it is an interrogative pronoun. "
         "A relative pronoun would join a clause to a noun instead of asking. Check: \"Who is at the door?\" expects an "
         "answer.",
         "Who য়ে ব্যক্তিৰ বিষয়ে প্ৰশ্ন সোধে আৰু প্ৰশ্নৰ আৰম্ভণিত ৰয়, গতিকে ই প্ৰশ্নবাচক সৰ্বনাম। সম্বন্ধবাচক সৰ্বনামে "
         "প্ৰশ্ন নসুধি উপবাক্য নামৰ লগত জোৰে। পৰীক্ষা: \"Who is at the door?\" এ উত্তৰ বিচাৰে।"),
    65: ("Who joins the clause came here to the noun man and describes which man is meant, so it is a relative pronoun. "
         "An interrogative pronoun would ask a question. Check: \"The man who came here is my uncle\" uses who as a "
         "link, not a question.",
         "Who য়ে came here উপবাক্যটো man নামৰ লগত জুৰি কোন মানুহ বুজাইছে দেখুৱায়, গতিকে ই সম্বন্ধবাচক সৰ্বনাম। "
         "প্ৰশ্নবাচক সৰ্বনামে প্ৰশ্ন সোধেহেঁতেন। পৰীক্ষা: \"The man who came here is my uncle\" ত who সংযোগ, প্ৰশ্ন নহয়।"),
    66: ("Someone stands for a person who is not named and cannot be identified, so it is an indefinite pronoun. A "
         "personal pronoun would point to a known person. Check: \"Someone has taken my pen\" leaves the taker "
         "unknown.",
         "Someone য়ে এনে ব্যক্তিক বুজায় যাৰ নাম নাই আৰু চিনাক্ত কৰিব নোৱাৰি, গতিকে ই অনিৰ্দিষ্ট সৰ্বনাম। "
         "ব্যক্তিবাচক সৰ্বনামে জনা ব্যক্তি দেখুৱায়। পৰীক্ষা: \"Someone has taken my pen\" ত ল'ৱাজনক অজ্ঞাত ৰাখে।"),
    67: ("They stands for the names of the people as the subject of are playing, so it is a personal pronoun. A "
         "reflexive pronoun would send the action back to the subject. Check: \"They are playing cricket\" uses the "
         "third person plural form as subject.",
         "They য়ে are playing ৰ কৰ্তা হিচাপে লোকসকলৰ নামৰ ঠাই লয়, গতিকে ই ব্যক্তিবাচক সৰ্বনাম। আত্মবাচক সৰ্বনামে কাম "
         "কৰ্তালৈ ঘূৰাই দিলেহেঁতেন। পৰীক্ষা: \"They are playing cricket\" ত তৃতীয় পুৰুষ বহুবচন কৰ্তা হিচাপে আছে।"),
    68: ("Yours shows that the pen belongs to you and it stands without a noun after it, so it is a possessive pronoun. "
         "Your would need the noun, as your pen. Check: \"This pen is yours\" ends with the possessive form alone.",
         "Yours য়ে কলমটো তোমাৰ বুলি দেখুৱায় আৰু পিছত নাম নোলোৱাকৈ ৰয়, গতিকে ই অধিকাৰবাচক সৰ্বনাম। your ৰ লগত নাম "
         "লাগে, your pen ৰ দৰে। পৰীক্ষা: \"This pen is yours\" ত অধিকাৰবাচক ৰূপ অকলে শেষত থাকে।"),
    69: ("Themselves refers back to the subject they, so the players and the people enjoying are the same, which makes "
         "it reflexive. A personal pronoun would point to others. Check: \"They enjoyed themselves at the party\" turns "
         "the action back on they.",
         "Themselves য়ে কৰ্তা they লৈ ঘূৰি যায়, গতিকে খেলুৱৈ আৰু আনন্দ লোৱাসকলে একেই, সেয়ে ই আত্মবাচক। "
         "ব্যক্তিবাচক সৰ্বনামে আনলৈ দেখালেহেঁতেন। পৰীক্ষা: \"They enjoyed themselves at the party\" ত কাম they লৈ ঘূৰে।"),
    70: ("Those points out several things at a distance and stands alone as the subject, so it is a demonstrative "
         "pronoun. A demonstrative adjective would need its noun, as those books. Check: \"Those are my books\" leaves "
         "the pronoun to stand for the things.",
         "Those য়ে দূৰত থকা কেইবাটাও বস্তু দেখুৱায় আৰু কৰ্তা হিচাপে অকলে ৰয়, গতিকে ই নিৰ্দেশক সৰ্বনাম। নিৰ্দেশক "
         "বিশেষণ হ'লে নাম লাগে, those books ৰ দৰে। পৰীক্ষা: \"Those are my books\" ত সৰ্বনামে বস্তুবোৰৰ ঠাই লয়।"),
    71: ("Whom asks a question about the object of the verb meet, so it is an interrogative pronoun in the objective "
         "form. A relative pronoun would link a clause instead of asking. Check: \"Whom did you meet?\" expects the "
         "name of a person.",
         "Whom য়ে meet ক্ৰিয়াৰ কৰ্মৰ বিষয়ে প্ৰশ্ন সোধে, গতিকে ই কৰ্মৰ ৰূপত থকা প্ৰশ্নবাচক সৰ্বনাম। সম্বন্ধবাচক "
         "সৰ্বনামে প্ৰশ্ন নসুধি উপবাক্য জোৰে। পৰীক্ষা: \"Whom did you meet?\" এ ব্যক্তিৰ নাম বিচাৰে।"),
    72: ("Which joins the clause I bought to the noun book and tells us what kind of book is meant, so it is a relative "
         "pronoun. An interrogative which would ask a question. Check: \"The book which I bought is costly\" uses which "
         "as a link.",
         "Which য়ে I bought উপবাক্যটো book নামৰ লগত জুৰি কেনে কিতাপ বুজাইছে দেখুৱায়, গতিকে ই সম্বন্ধবাচক সৰ্বনাম। "
         "প্ৰশ্নবাচক which এ প্ৰশ্ন সোধেহেঁতেন। পৰীক্ষা: \"The book which I bought is costly\" ত which সংযোগ হিচাপে আছে।"),
    73: ("Nobody stands for no person at all and names nobody in particular, so it is an indefinite pronoun. A "
         "personal pronoun would name or point to someone. Check: \"Nobody was present in the class\" leaves every "
         "person unnamed.",
         "Nobody য়ে কোনো ব্যক্তিক নুবুজাই আৰু নিৰ্দিষ্ট কাকো নকয়, গতিকে ই অনিৰ্দিষ্ট সৰ্বনাম। ব্যক্তিবাচক সৰ্বনামে "
         "কাকো এজনক দেখুৱালেহেঁতেন। পৰীক্ষা: \"Nobody was present in the class\" ত প্ৰত্যেককে অনামী ৰাখে।"),
    74: ("He stands for a male person already known as the subject of is, so it is a personal pronoun. A possessive "
         "pronoun would show ownership instead. Check: \"He is my elder brother\" puts the third person singular form "
         "in the subject slot.",
         "He য়ে জনা এজন পুৰুষৰ নামৰ ঠাই লৈ is ৰ কৰ্তা হয়, গতিকে ই ব্যক্তিবাচক সৰ্বনাম। অধিকাৰবাচক সৰ্বনামে "
         "মালিকীস্বত্ব দেখুৱালেহেঁতেন। পৰীক্ষা: \"He is my elder brother\" ত তৃতীয় পুৰুষ একবচন কৰ্তাৰ ঠাইত আছে।"),
    75: ("Ours shows that the house belongs to us and it stands without a noun after it, so it is a possessive pronoun. "
         "Our would need the noun, as our house. Check: \"That house is ours\" ends with the possessive form alone.",
         "Ours য়ে ঘৰটো আমাৰ বুলি দেখুৱায় আৰু পিছত নাম নোলোৱাকৈ ৰয়, গতিকে ই অধিকাৰবাচক সৰ্বনাম। our ৰ লগত নাম লাগে, "
         "our house ৰ দৰে। পৰীক্ষা: \"That house is ours\" ত অধিকাৰবাচক ৰূপ অকলে শেষত থাকে।"),
    76: ("Myself refers back to the subject I, so the doer and the person the work comes back to are the same, which "
         "makes it reflexive. A personal pronoun would point to another person. Check: \"I will do it myself\" turns "
         "the action back on I.",
         "Myself য়ে কৰ্তা I লৈ ঘূৰি যায়, গতিকে কৰোঁতা আৰু কাম ঘূৰি অহা ব্যক্তি একেই, সেয়ে ই আত্মবাচক। ব্যক্তিবাচক "
         "সৰ্বনামে আন ব্যক্তিক দেখুৱালেহেঁতেন। পৰীক্ষা: \"I will do it myself\" ত কাম I লৈ ঘূৰি যায়।"),
    77: ("That points out one thing at a distance and stands alone as the subject, so it is a demonstrative pronoun. A "
         "demonstrative adjective would need its noun, as that flower. Check: \"That is a beautiful flower\" leaves the "
         "pronoun to stand for the thing.",
         "That য়ে দূৰত থকা এটা বস্তু দেখুৱায় আৰু কৰ্তা হিচাপে অকলে ৰয়, গতিকে ই নিৰ্দেশক সৰ্বনাম। নিৰ্দেশক বিশেষণ "
         "হ'লে নাম লাগে, that flower ৰ দৰে। পৰীক্ষা: \"That is a beautiful flower\" ত সৰ্বনামে বস্তুটোৰ ঠাই লয়।"),
    78: ("That joins the clause won the prize to the noun boy, so here it is a relative pronoun, the same work who does "
         "for people. A demonstrative that would point at something instead. Check: \"This is the boy that won the "
         "prize\" needs the clause to identify the boy.",
         "That য়ে won the prize উপবাক্যটো boy নামৰ লগত জোৰে, গতিকে ইয়াত ই সম্বন্ধবাচক সৰ্বনাম, যিটো কাম who য়ে "
         "মানুহৰ বাবে কৰে। নিৰ্দেশক that এ বস্তু দেখুৱালেহেঁতেন। পৰীক্ষা: \"This is the boy that won the prize\" ত "
         "উপবাক্যই ল'ৰাটোক চিনাক্ত কৰে।"),
    79: ("Everyone stands for all the people without naming any of them, so it is an indefinite pronoun, and it takes "
         "a singular verb. A personal pronoun would name or point to particular people. Check: \"Everyone likes "
         "sweets\" applies to people in general.",
         "Everyone য়ে কাকো নাম নোলোৱাকৈ সকলো লোকক বুজায়, গতিকে ই অনিৰ্দিষ্ট সৰ্বনাম, আৰু ই একবচন ক্ৰিয়া লয়। "
         "ব্যক্তিবাচক সৰ্বনামে নিৰ্দিষ্ট লোক দেখুৱালেহেঁতেন। পৰীক্ষা: \"Everyone likes sweets\" এ সাধাৰণতে সকলোৰে "
         "বিষয়ে কয়।"),
}
