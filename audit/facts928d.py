"""Per-row facts for batch 928, part D: rows 120-159 of the parts-of-speech bank.

The closing forty mix the fixed preposition after an adjective or verb, the conjunction that fits the sense, and the
identify-the-word rows. Each row names the collocation or the joining work that decides it.
"""

STEMS = {}
OPTIONS = {}

FACTS = {
    120: ("Fond always takes of before the thing that is liked, so the blank needs of. At, in and for do not follow "
          "fond in standard English. Check: \"fond of music\" keeps the fixed pair together.",
          "Fond ৰ পিছত সদায় ভাল পোৱা বস্তুৰ আগত of লাগে, গতিকে ৰিক্ত ঠাইত of। মান্য ইংৰাজীত fond ৰ পিছত at, in বা "
          "for নাহে। পৰীক্ষা: \"fond of music\" ত স্থিৰ যোৰটো একেলগে থাকে।"),
    121: ("Good at marks a skill or a subject, so good at Mathematics is correct. Good for would mean useful for, and "
          "good of would describe a person's kindness. Check: \"good at Mathematics\" names the subject of the skill.",
          "Good at য়ে দক্ষতা বা বিষয় দেখুৱায়, গতিকে good at Mathematics শুদ্ধ। good for মানে উপকাৰী, good of য়ে "
          "ব্যক্তিৰ দয়ালুতা কয়। পৰীক্ষা: \"good at Mathematics\" ত দক্ষতাৰ বিষয়টোৰ নাম আছে।"),
    122: ("Died of names the disease a person dies from, so died of cholera is correct. Died from is used for "
          "accidents and injuries, and died for means for a cause. Check: \"died of cholera\" keeps the disease after "
          "the verb.",
          "Died of য়ে যি ৰোগত মৃত্যু হয় তাৰ নাম কয়, গতিকে died of cholera শুদ্ধ। died from দুৰ্ঘটনা আৰু আঘাতৰ বাবে "
          "ব্যৱহাৰ হয়, died for মানে কাৰণৰ বাবে। পৰীক্ষা: \"died of cholera\" ত ক্ৰিয়াৰ পিছত ৰোগটো থাকে।"),
    123: ("Suffering from names the illness a person has, so suffering from fever is correct. Suffering with is used "
          "for a lasting condition such as a bad back. Check: \"suffering from fever\" puts the illness after from.",
          "Suffering from য়ে ব্যক্তিৰ ৰোগৰ নাম কয়, গতিকে suffering from fever শুদ্ধ। suffering with দীৰ্ঘদিনীয়া "
          "অৱস্থাৰ বাবে, যেনে কঁকালৰ বিষ। পৰীক্ষা: \"suffering from fever\" ত ৰোগটো from ৰ পিছত থাকে।"),
    124: ("Waiting for takes the person or thing expected, so waiting for the bus is correct. Waiting on means "
          "serving someone, and waiting at would need a place. Check: \"waiting for the bus\" names what is expected.",
          "Waiting for য়ে অপেক্ষা কৰা ব্যক্তি বা বস্তু লয়, গতিকে waiting for the bus শুদ্ধ। waiting on মানে কাৰোবাৰ "
          "সেৱা কৰা, waiting at ৰ লগত ঠাই লাগে। পৰীক্ষা: \"waiting for the bus\" ত যি বস্তুৰ অপেক্ষা তাক কয়।"),
    125: ("Afraid of names what frightens the person, so afraid of the dog is correct. Afraid from and afraid at are "
          "not used, and afraid for would mean worried about someone's safety. Check: \"afraid of the dog\" keeps the "
          "cause of the fear after of.",
          "Afraid of য়ে যি বস্তুৱে ভয় খুৱায় তাৰ নাম কয়, গতিকে afraid of the dog শুদ্ধ। afraid from আৰু afraid at "
          "ব্যৱহাৰ নহয়, afraid for মানে কাৰোবাৰ নিৰাপত্তাৰ চিন্তা। পৰীক্ষা: \"afraid of the dog\" ত ভয়ৰ কাৰণ of ৰ "
          "পিছত।"),
    126: ("Apologised for names the fault, so apologised for his mistake is correct. Apologised to takes the person "
          "and could also fit only if a person were named. Check: \"apologized for his mistake\" puts the fault after "
          "for.",
          "Apologised for য়ে দোষৰ নাম কয়, গতিকে apologised for his mistake শুদ্ধ। apologised to য়ে ব্যক্তি লয় আৰু "
          "ব্যক্তিৰ নাম থাকিলেহে খাপ খায়। পৰীক্ষা: \"apologized for his mistake\" ত দোষটো for ৰ পিছত থাকে।"),
    127: ("Bound for names the destination of a train, so bound for Delhi is correct. Bound to would mean certain to "
          "do something. Check: \"The train is bound for Delhi\" puts the place of arrival after for.",
          "Bound for য়ে ৰেলৰ গন্তব্যস্থানৰ নাম কয়, গতিকে bound for Delhi শুদ্ধ। bound to মানে নিশ্চিতভাৱে কিবা কৰিব। "
          "পৰীক্ষা: \"The train is bound for Delhi\" ত উপনীত হোৱা ঠাইখন for ৰ পিছত থাকে।"),
    128: ("And joins came and sat, two actions by one subject, which is the work of a conjunction. A preposition would "
          "need an object and could not hold two verbs together. Check: \"He came and sat beside me\" carries two "
          "verbs under one subject.",
          "And য়ে came আৰু sat, এজন কৰ্তাৰ দুটা কাম জোৰে, যিটো সংযোগী অব্যয়ৰ কাম। পদান্বয়ী অব্যয় হ'লে কৰ্ম লাগে আৰু "
          "দুটা ক্ৰিয়া ধৰি ৰাখিব নোৱাৰে। পৰীক্ষা: \"He came and sat beside me\" ত এটা কৰ্তাৰ তলত দুটা ক্ৰিয়া আছে।"),
    129: ("Although introduces a clause that concedes something and sets it against the main clause, so it is a "
          "subordinating conjunction. A preposition would need a noun phrase, as despite his tiredness. Check: "
          "\"Although he was tired, he continued working\" sets the two halves against each other.",
          "Although য়ে এটা কথা স্বীকাৰ কৰি মূল উপবাক্যৰ বিপৰীতে ৰখা উপবাক্য আৰম্ভ কৰে, গতিকে ই অধীনতাসূচক সংযোগী "
          "অব্যয়। পদান্বয়ী অব্যয় হ'লে নামবাক্যাংশ লাগে, despite his tiredness ৰ দৰে। পৰীক্ষা: \"Although he was "
          "tired, he continued working\" ত দুয়ো অংশ পৰস্পৰৰ বিপৰীতে ৰয়।"),
    130: ("In shows the relation between the rising sun and the east, and it takes east as its object, so it is a "
          "preposition. A conjunction would join clauses instead. Check: \"The sun rises in the east\" answers the "
          "question where.",
          "In এ উদীয়মান সূৰ্য আৰু পূৱৰ মাজৰ সম্পৰ্ক দেখুৱায় আৰু east কৰ্ম হিচাপে লয়, গতিকে ই পদান্বয়ী অব্যয়। "
          "সংযোগী অব্যয়ে উপবাক্য জুৰিলেহেঁতেন। পৰীক্ষা: \"The sun rises in the east\" এ ক'ত বুলি প্ৰশ্নৰ উত্তৰ দিয়ে।"),
    131: ("Hurrah stands apart with an exclamation mark and expresses joy at the win, so it is an interjection. It has "
          "no grammatical link to the clause after it. Check: \"Hurrah! We won the match\" keeps the feeling separate "
          "from the news.",
          "Hurrah য়ে বিস্ময়বোধক চিহ্নৰ সৈতে পৃথক ৰৈ জয়ৰ আনন্দ প্ৰকাশ কৰে, গতিকে ই আবেগসূচক অব্যয়। পিছৰ উপবাক্যৰ "
          "লগত ইয়াৰ ব্যাকৰণগত সম্পৰ্ক নাই। পৰীক্ষা: \"Hurrah! We won the match\" ত অনুভৱ আৰু বাতৰি সুকীয়া।"),
    132: ("Neatly answers how she writes, and it ends in -ly, so it is the adverb in that sentence. She and writes "
          "are the subject and the verb, and answers is the object. Check: \"She writes her answers neatly\" has one "
          "word left over that tells the manner.",
          "Neatly য়ে তাই কেনেকৈ লিখে তাৰ উত্তৰ দিয়ে আৰু শেষত -ly আছে, গতিকে সেই বাক্যৰ ক্ৰিয়া-বিশেষণ ইয়েই। She আৰু "
          "writes কৰ্তা আৰু ক্ৰিয়া, answers কৰ্ম। পৰীক্ষা: \"She writes her answers neatly\" ত ধৰণ কোৱা এটা শব্দ বাছি "
          "থাকে।"),
    133: ("Brave describes the boy, telling what kind of boy he is, so it is the adjective in the sentence. Saved is "
          "the verb and child is its object. Check: \"The brave boy saved the child\" has one word that describes the "
          "noun.",
          "Brave য়ে ল'ৰাটোক বৰ্ণনা দি তেওঁ কেনে ল'ৰা কয়, গতিকে সেই বাক্যৰ বিশেষণ ইয়েই। saved ক্ৰিয়া আৰু child তাৰ "
          "কৰ্ম। পৰীক্ষা: \"The brave boy saved the child\" ত নাম বৰ্ণনা কৰা এটা শব্দ আছে।"),
    134: ("Rina names one particular girl and takes a capital letter, so it is the proper noun in the sentence. Dress "
          "is a common noun and bought is the verb. Check: \"Rina bought a new dress\" puts a single name at the head "
          "of the sentence.",
          "Rina য়ে এজনী নিৰ্দিষ্ট ছোৱালীৰ নাম কয় আৰু ডাঙৰ আখৰ লয়, গতিকে সেই বাক্যৰ ব্যক্তিবাচক বিশেষ্য ইয়েই। "
          "dress জাতিবাচক বিশেষ্য আৰু bought ক্ৰিয়া। পৰীক্ষা: \"Rina bought a new dress\" ত বাক্যৰ আৰম্ভণিত এটাই নাম।"),
    135: ("But joins two clauses that pull against each other, rich and not happy, so it is the conjunction needed. A "
          "preposition cannot hold two full clauses. Check: \"He is rich but he is not happy\" balances the two "
          "statements.",
          "But য়ে পৰস্পৰৰ বিপৰীত দুটা উপবাক্য জোৰে, ধনী আৰু সুখী নহয়, গতিকে ইয়েই প্ৰয়োজনীয় সংযোগী অব্যয়। পদান্বয়ী "
          "অব্যয়ে দুটা সম্পূৰ্ণ উপবাক্য ধৰিব নোৱাৰে। পৰীক্ষা: \"He is rich but he is not happy\" ত দুয়ো কথাৰ ভাৰসাম্য "
          "ৰয়।"),
    136: ("Or joins two clauses where the second is the consequence of not doing the first, so or is the conjunction. "
          "And would join them as two separate facts. Check: \"Work hard or you will fail\" makes failing the "
          "alternative to working.",
          "Or য়ে দুটা উপবাক্য জোৰে য'ত প্ৰথমটো নকৰিলে দ্বিতীয়টো ঘটে, গতিকে or সংযোগী অব্যয়। and য়ে দুটা পৃথক কথা "
          "হিচাপে জুৰিলেহেঁতেন। পৰীক্ষা: \"Work hard or you will fail\" ত পৰিশ্ৰম নকৰাটোৱে ব্যৰ্থতাক বিকল্প কৰে।"),
    137: ("So introduces the result of her being ill, so it is the conjunction for consequence. Because would give the "
          "reason instead of the result. Check: \"She was ill, so she did not attend the class\" puts cause first and "
          "result second.",
          "So য়ে তাই অসুস্থ হোৱাৰ ফল আৰম্ভ কৰে, গতিকে ই ফলৰ সংযোগী অব্যয়। because য়ে ফলৰ সলনি কাৰণ দিলেহেঁতেন। "
          "পৰীক্ষা: \"She was ill, so she did not attend the class\" ত কাৰণ আগত আৰু ফল পিছত।"),
    138: ("Because introduces the reason he stayed at home, so it is the conjunction for cause. So would give the "
          "result instead of the reason. Check: \"I stayed at home because it was raining\" puts the rain as the "
          "cause.",
          "Because য়ে তেওঁ ঘৰত থকাৰ কাৰণ আৰম্ভ কৰে, গতিকে ই কাৰণৰ সংযোগী অব্যয়। so য়ে কাৰণৰ সলনি ফল দিলেহেঁতেন। "
          "পৰীক্ষা: \"I stayed at home because it was raining\" ত বৰষুণক কাৰণ হিচাপে ৰাখে।"),
    139: ("Oh stands alone with an exclamation mark and expresses regret, so it is the interjection in the sentence. "
          "What is a pronoun here and a pity is a noun phrase. Check: \"Oh! What a pity\" keeps the cry apart from the "
          "remark.",
          "Oh য়ে বিস্ময়বোধক চিহ্নৰ সৈতে অকলে ৰৈ খেদ প্ৰকাশ কৰে, গতিকে সেই বাক্যৰ আবেগসূচক অব্যয় ইয়েই। what ইয়াত "
          "সৰ্বনাম আৰু a pity নামবাক্যাংশ। পৰীক্ষা: \"Oh! What a pity\" ত চিঞৰ আৰু মন্তব্য সুকীয়া।"),
    140: ("After shows the relation between the running dog and the cat and takes the cat as its object, so it is the "
          "preposition in the sentence. Ran is the verb and dog is the subject. Check: \"The dog ran after the cat\" "
          "answers the question after what.",
          "After এ দৌৰি যোৱা কুকুৰ আৰু মেকুৰীৰ মাজৰ সম্পৰ্ক দেখুৱায় আৰু the cat কৰ্ম হিচাপে লয়, গতিকে সেই বাক্যৰ "
          "পদান্বয়ী অব্যয় ইয়েই। ran ক্ৰিয়া আৰু dog কৰ্তা। পৰীক্ষা: \"The dog ran after the cat\" এ কাৰ পিছত বুলি "
          "উত্তৰ দিয়ে।"),
    141: ("Born in takes the place of birth, so born in a small village is correct. Born at would need a point such as "
          "a time, and born on would need a date. Check: \"He was born in a small village\" names the place.",
          "Born in য়ে জন্মস্থান লয়, গতিকে born in a small village শুদ্ধ। born at ৰ লগত সময়ৰ বিন্দু লাগে, born on ৰ "
          "লগত তাৰিখ। পৰীক্ষা: \"He was born in a small village\" ত ঠাইখনৰ নাম আছে।"),
    142: ("By names the doer of a passive verb, so painted by Rabindranath Tagore is correct. With would name the "
          "tool, as painted with a brush. Check: \"The picture was painted by Rabindranath Tagore\" puts the painter "
          "after by.",
          "By য়ে কৰ্মবাচ্য ক্ৰিয়াৰ কৰোঁতাক নাম কয়, গতিকে painted by Rabindranath Tagore শুদ্ধ। with য়ে সঁজুলিৰ নাম "
          "কয়, painted with a brush ৰ দৰে। পৰীক্ষা: \"The picture was painted by Rabindranath Tagore\" ত চিত্ৰকৰজন by ৰ "
          "পিছত।"),
    143: ("Slow comes after is and describes the train, so it is an adjective, and here it is a subject complement. "
          "An adverb would describe how something moves, as slowly. Check: \"The train is slow\" describes the train "
          "itself.",
          "Slow য়ে is ৰ পিছত আহি ৰেলখনৰ বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ, ইয়াত কৰ্তাৰ পূৰক। ক্ৰিয়া-বিশেষণ হ'লে গতিৰ ধৰণ "
          "ক'লেহেঁতেন, slowly ৰ দৰে। পৰীক্ষা: \"The train is slow\" এ ৰেলখনৰ নিজৰ বৰ্ণনা দিয়ে।"),
    144: ("Fast answers how he runs, so it is an adverb here, and the same form serves as an adjective elsewhere. The "
          "verb runs decides it. Check: \"He runs fast\" describes the running, not the runner.",
          "Fast য়ে তেওঁ কেনেকৈ দৌৰে তাৰ উত্তৰ দিয়ে, গতিকে ইয়াত ক্ৰিয়া-বিশেষণ, আৰু একেই ৰূপে আন ঠাইত বিশেষণৰ কাম "
          "কৰে। runs ক্ৰিয়াই ইয়াক নিৰ্ণয় কৰে। পৰীক্ষা: \"He runs fast\" এ দৌৰাটোৰ বৰ্ণনা দিয়ে, দৌৰাকৰ্তাৰ নহয়।"),
    145: ("Water names a substance and is the subject of is, so it is a noun, and more exactly a material noun. "
          "Essential is the adjective that describes it. Check: \"Water is essential for life\" puts the naming word "
          "in the subject slot.",
          "Water য়ে পদাৰ্থৰ নাম কয় আৰু is ৰ কৰ্তা, গতিকে ই বিশেষ্য, আৰু সঠিকভাৱে বস্তুবাচক বিশেষ্য। essential য়ে তাৰ "
          "বৰ্ণনা দিয়া বিশেষণ। পৰীক্ষা: \"Water is essential for life\" ত নামবাচক শব্দ কৰ্তাৰ ঠাইত।"),
    146: ("The blank is the subject of is, and a male person is meant, so the personal pronoun He fills it. Him is the "
          "object form and cannot be a subject. Check: \"He is a good boy\" puts the subject form before the verb.",
          "ৰিক্ত ঠাই is ৰ কৰ্তা, আৰু এজন পুৰুষ ব্যক্তি বুজাইছে, গতিকে ব্যক্তিবাচক সৰ্বনাম He পৰে। him কৰ্মৰ ৰূপ, কৰ্তা "
          "হ'ব নোৱাৰে। পৰীক্ষা: \"He is a good boy\" ত কৰ্তাৰ ৰূপ ক্ৰিয়াৰ আগত থাকে।"),
    147: ("The blank follows is and shows ownership of the pen without naming it again, so the possessive pronoun mine "
          "fits. My would need a noun after it. Check: \"This pen is mine\" ends with the possessive pronoun.",
          "ৰিক্ত ঠাই is ৰ পিছত আহি কলমটোৰ মালিকীস্বত্ব দেখুৱায়, কলমটোৰ নাম নোলোৱাকৈ, গতিকে অধিকাৰবাচক সৰ্বনাম mine "
          "খাপ খায়। my ৰ পিছত নাম লাগে। পৰীক্ষা: \"This pen is mine\" ত অধিকাৰবাচক সৰ্বনামেৰে শেষ হয়।"),
    148: ("Honest begins with a vowel sound because the h is silent, so the indefinite article is an. A would clash "
          "with the vowel sound. Check: \"an honest man\" joins the article to the sound, not the letter.",
          "Honest ৰ আৰম্ভণি স্বৰধ্বনি, কাৰণ h নীৰৱ, গতিকে অনিৰ্দিষ্ট আৰ্টিকল an। a লগালে স্বৰধ্বনিৰ লগত সংঘৰ্ষ হয়। "
          "পৰীক্ষা: \"an honest man\" ত আৰ্টিকল আখৰৰ নহয়, ধ্বনিৰ লগত মিলে।"),
    149: ("Happily answers how they lived, and it ends in -ly, so it is an adverb of manner. An adjective would "
          "describe the people. Check: \"They lived happily ever after\" describes the living.",
          "Happily য়ে তেওঁলোকে কেনেকৈ আছিল তাৰ উত্তৰ দিয়ে, আৰু শেষত -ly আছে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। বিশেষণ "
          "হ'লে লোকসকলৰ বৰ্ণনা দিলেহেঁতেন। পৰীক্ষা: \"They lived happily ever after\" এ থকাৰ ধৰণৰ বৰ্ণনা দিয়ে।"),
    150: ("Quick comes before the noun reply and describes it, so it is an adjective. The adverb would be quickly, as "
          "in replied quickly. Check: \"a quick reply\" sits beside the noun it describes.",
          "Quick য়ে reply নামৰ আগত আহি তাক বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। ক্ৰিয়া-বিশেষণ হ'লে quickly হ'লহেঁতেন, "
          "replied quickly ৰ দৰে। পৰীক্ষা: \"a quick reply\" ত শব্দটো নিজে বৰ্ণনা কৰা নামৰ কাষত ৰয়।"),
    151: ("Until introduces the clause that marks the end of the waiting and joins it to the main clause, so it is a "
          "conjunction. A preposition would need a noun, as until the evening. Check: \"We waited until the rain "
          "stopped\" carries a full clause after until.",
          "Until য়ে অপেক্ষাৰ সমাপ্তি নিৰ্ধাৰণ কৰা উপবাক্য আৰম্ভ কৰি মূল উপবাক্যৰ লগত জোৰে, গতিকে ই সংযোগী অব্যয়। "
          "পদান্বয়ী অব্যয় হ'লে নাম লাগে, until the evening ৰ দৰে। পৰীক্ষা: \"We waited until the rain stopped\" ত "
          "until ৰ পিছত সম্পূৰ্ণ উপবাক্য আছে।"),
    152: ("On shows the relation between the book and the table and takes the table as its object, so it is a "
          "preposition. Put is the verb and book is its object. Check: \"She put the book on the table\" answers the "
          "question where.",
          "On এ কিতাপ আৰু মেজৰ মাজৰ সম্পৰ্ক দেখুৱায় আৰু the table কৰ্ম হিচাপে লয়, গতিকে ই পদান্বয়ী অব্যয়। put ক্ৰিয়া "
          "আৰু book তাৰ কৰ্ম। পৰীক্ষা: \"She put the book on the table\" এ ক'ত বুলি প্ৰশ্নৰ উত্তৰ দিয়ে।"),
    153: ("Shh stands alone with an exclamation mark and asks for silence, so it is an interjection. The sentence after "
          "it is a separate statement. Check: \"Shh! The baby is sleeping\" keeps the warning apart from the reason.",
          "Shh য়ে বিস্ময়বোধক চিহ্নৰ সৈতে অকলে ৰৈ নীৰৱতা বিচাৰে, গতিকে ই আবেগসূচক অব্যয়। ইয়াৰ পিছৰ বাক্যটো সুকীয়া "
          "কথন। পৰীক্ষা: \"Shh! The baby is sleeping\" ত সকীয়নী আৰু কাৰণ সুকীয়া।"),
    154: ("Neither stands for no one of the two boys, without naming them, so it is an indefinite pronoun, and it "
          "takes a singular verb was. Check: \"Neither of the boys was present\" leaves both boys unnamed.",
          "Neither য়ে দুজন ল'ৰাৰ কোনো এজনকো নুবজাই, নাম নোলোৱাকৈ, গতিকে ই অনিৰ্দিষ্ট সৰ্বনাম, আৰু একবচন ক্ৰিয়া was "
          "লয়। পৰীক্ষা: \"Neither of the boys was present\" ত দুয়ো ল'ৰাক অনামী ৰাখে।"),
    155: ("Slowly answers how the old man walked, so it is an adverb of manner. An adjective would describe the man "
          "himself. Check: \"The old man walked slowly\" describes the walking.",
          "Slowly য়ে বৃদ্ধজনে কেনেকৈ খোজ কাঢ়িলে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। বিশেষণ হ'লে মানুহজনৰ "
          "নিজৰ বৰ্ণনা দিলেহেঁতেন। পৰীক্ষা: \"The old man walked slowly\" এ খোজ কঢ়াৰ বৰ্ণনা দিয়ে।"),
    156: ("Busy takes with before the work that keeps a person occupied, so busy with his work is correct. Busy in "
          "would need an activity, and busy at would need a place or a task point. Check: \"busy with his work\" keeps "
          "the fixed pair together.",
          "Busy ৰ পিছত ব্যক্তিক ব্যস্ত ৰখা কামৰ আগত with লাগে, গতিকে busy with his work শুদ্ধ। busy in ৰ লগত কামৰ "
          "প্ৰকাৰ লাগে, busy at ৰ লগত ঠাই বা কামৰ বিন্দু। পৰীক্ষা: \"busy with his work\" ত স্থিৰ যোৰটো একেলগে থাকে।"),
    157: ("Careful comes after be and describes the person being addressed, so it is an adjective. An adverb would "
          "describe how the crossing is done, as cross carefully. Check: \"Be careful while crossing the road\" "
          "describes the reader.",
          "Careful য়ে be ৰ পিছত আহি সম্বোধিত ব্যক্তিক বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। ক্ৰিয়া-বিশেষণ হ'লে পাৰ হোৱাৰ ধৰণ "
          "ক'লেহেঁতেন, cross carefully ৰ দৰে। পৰীক্ষা: \"Be careful while crossing the road\" এ পাঠকক বৰ্ণনা দিয়ে।"),
    158: ("Red describes the pen and tells which one is wanted, so it is the adjective in the sentence. Give is the "
          "verb and pen is its object. Check: \"Give me the red pen\" has one word that colours the noun.",
          "Red য়ে কলমটোক বৰ্ণনা দি কোনটো বিচৰা হৈছে কয়, গতিকে সেই বাক্যৰ বিশেষণ ইয়েই। give ক্ৰিয়া আৰু pen তাৰ কৰ্ম। "
          "পৰীক্ষা: \"Give me the red pen\" ত নামত ৰং দিয়া এটা শব্দ আছে।"),
    159: ("Neither works with nor as the fixed pair neither ... nor, so the blank needs nor. Or would pair with "
          "either, as either ... or. Check: \"He is neither rich nor famous\" rejects both qualities.",
          "Neither ৰ লগত nor স্থিৰ যোৰ neither ... nor, গতিকে ৰিক্ত ঠাইত nor। or য়ে either ৰ লগত যোৰ হয়, either ... "
          "or ৰ দৰে। পৰীক্ষা: \"He is neither rich nor famous\" এ দুয়ো গুণকে নাকচ কৰে।"),
}
