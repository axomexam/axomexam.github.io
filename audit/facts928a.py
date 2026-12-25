"""Per-row facts for batch 928, part A: rows 0-39 of the parts-of-speech bank.

Each row names the word, the test that decides its part of speech, what the neighbouring word class would require, and
a check that reads the sentence back.
"""

STEMS = {}
OPTIONS = {}

FACTS = {
    0: ("Beautifully ends in -ly and answers the question how she sings, which is the work of an adverb. An adjective "
        "would have to describe the singer, as beautiful singer does. Check: \"She sings beautifully\" tells us how the "
        "action is done.",
        "Beautifully ৰ শেষত -ly আছে আৰু তাই কেনেকৈ গায় তাৰ উত্তৰ দিয়ে, যিটো ক্ৰিয়া-বিশেষণৰ কাম। বিশেষণ হ'লে গায়কজনক "
        "বৰ্ণনা কৰিলেহেঁতেন, beautiful singer ৰ দৰে। পৰীক্ষা: \"She sings beautifully\" এ কামটো কেনেকৈ হয় কয়।"),
    1: ("Play names the action the children do, and it carries the tense of the sentence, so it is a verb. A noun would "
        "need an article, as in a play. Check: \"The children play in the park\" uses play as the doing word.",
        "Play এ ল'ৰা-ছোৱালীয়ে কৰা কামটো কয়, আৰু বাক্যৰ কাল ইয়াৰ পৰাই হয়, গতিকে ই ক্ৰিয়া। বিশেষ্য হ'লে আৰ্টিকল "
        "লাগিলহেঁতেন, a play ৰ দৰে। পৰীক্ষা: \"The children play in the park\" ত play কামবাচক শব্দ।"),
    2: ("Talented comes before the noun singer and describes what kind of singer she is, so it is an adjective. An "
        "adverb would modify the verb, as sings talentedly would. Check: \"a talented singer\" puts the word next to "
        "the noun it describes.",
        "Talented singer নামৰ আগত আহি তাই কেনে গায়ক তাৰ বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। ক্ৰিয়া-বিশেষণ হ'লে ক্ৰিয়াৰ লগত "
        "লাগিলহেঁতেন। পৰীক্ষা: \"a talented singer\" ত শব্দটো নিজে বৰ্ণনা কৰা নামৰ কাষত ৰয়।"),
    3: ("On links the cat to the mat and shows the relation of place between them, which is what a preposition does. A "
        "conjunction would join two clauses, and there is only one clause here. Check: \"The cat sat on the mat\" tells "
        "us where the cat sat.",
        "On এ মেকুৰীটো আৰু মেটখনৰ মাজত সম্পৰ্ক স্থাপন কৰি স্থান দেখুৱায়, যিটো পদান্বয়ী অব্যয়ৰ কাম। সংযোগী অব্যয়ে দুটা "
        "উপবাক্য জোৰে, ইয়াত এটাহে উপবাক্য। পৰীক্ষা: \"The cat sat on the mat\" এ মেকুৰী ক'ত বহিছিল কয়।"),
    4: ("And joins two nouns, he and his brother, as one subject, which is the joining work of a conjunction. A "
        "preposition would need an object after it and would change the meaning. Check: \"He and his brother went out\" "
        "has one subject made of two people.",
        "And এ he আৰু his brother দুটা নাম জুৰি এটা কৰ্তা বনায়, যিটো সংযোগী অব্যয়ৰ কাম। পদান্বয়ী অব্যয় হ'লে পিছত "
        "কৰ্ম লাগে আৰু অৰ্থ সলনি হয়। পৰীক্ষা: \"He and his brother went out\" ত দুজনৰ পৰা এটা কৰ্তা হয়।"),
    5: ("Alas stands outside the sentence and carries only the speaker's sorrow, with no grammatical link to the words "
        "after it, so it is an interjection. A noun would need a place in the sentence. Check: \"Alas! He failed the "
        "exam\" keeps the feeling apart from the statement.",
        "Alas বাক্যৰ বাহিৰত ৰৈ কেৱল কোৱাজনৰ দুখ প্ৰকাশ কৰে, পিছৰ শব্দৰ লগত ব্যাকৰণগত সম্পৰ্ক নাই, গতিকে ই "
        "আবেগসূচক অব্যয়। বিশেষ্য হ'লে বাক্যত ঠাই লাগে। পৰীক্ষা: \"Alas! He failed the exam\" ত অনুভৱ আৰু কথন সুকীয়া "
        "হৈ থাকে।"),
    6: ("Tall comes before the noun man and tells what kind of man he was, so it is an adjective. An adverb would "
        "answer how the action was done. Check: \"a tall man\" describes the noun directly.",
        "Tall man নামৰ আগত আহি তেওঁ কেনে মানুহ আছিল তাৰ বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। ক্ৰিয়া-বিশেষণ হ'লে কাম কেনেকৈ "
        "হৈছিল ক'লেহেঁতেন। পৰীক্ষা: \"a tall man\" এ নামটোৰ পোনপটীয়া বৰ্ণনা দিয়ে।"),
    7: ("Bitterly ends in -ly and answers how the baby cried, which makes it an adverb of manner. An adjective would "
        "describe the baby rather than the crying. Check: \"The baby cried bitterly\" tells us the way of the crying.",
        "Bitterly ৰ শেষত -ly আছে আৰু কেঁচুৱাটোৱে কেনেকৈ কান্দিলে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। "
        "বিশেষণ হ'লে কন্দাটো নহয়, কেঁচুৱাটোৰ বৰ্ণনা দিলেহেঁতেন। পৰীক্ষা: \"The baby cried bitterly\" এ কন্দাৰ ধৰণ কয়।"),
    8: ("Football names the game they are playing, and it comes after the verb as its object, so it is a noun. A verb "
        "is already present in are playing. Check: \"They are playing football\" needs football as the thing played.",
        "Football এ তেওঁলোকে খেলা খেলটোৰ নাম কয় আৰু ক্ৰিয়াৰ পিছত কৰ্ম হিচাপে আহে, গতিকে ই বিশেষ্য। ক্ৰিয়া ইতিমধ্যে "
        "are playing ত আছে। পৰীক্ষা: \"They are playing football\" ত খেলা বস্তুটো হিচাপে football লাগে।"),
    9: ("Very does not describe a noun here; it makes the adjective intelligent stronger, so it works as an adverb of "
        "degree. An adjective before another adjective would be unusual. Check: \"She is very intelligent\" shows very "
        "raising the force of intelligent.",
        "Very য়ে ইয়াত নাম বৰ্ণনা নকৰে; intelligent বিশেষণৰ তীব্ৰতা বঢ়ায়, গতিকে ই মাত্ৰাবাচক ক্ৰিয়া-বিশেষণ। বিশেষণৰ "
        "আগত আন বিশেষণ সাধাৰণতে নাহে। পৰীক্ষা: \"She is very intelligent\" ত very য়ে intelligent ৰ জোৰ বঢ়ায়।"),
    10: ("Interesting comes before the noun story and says what kind of story it is, so it is an adjective. An adverb "
         "would tell how something was done. Check: \"an interesting story\" places the word as the noun's "
         "description.",
         "Interesting story নামৰ আগত আহি কেনে কাহিনী তাৰ বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। ক্ৰিয়া-বিশেষণ হ'লে কাম কেনেকৈ "
         "হৈছিল ক'লেহেঁতেন। পৰীক্ষা: \"an interesting story\" ত শব্দটো নামৰ বৰ্ণনা হিচাপে ৰয়।"),
    11: ("Slowly ends in -ly and answers how he walked, so it is an adverb of manner. An adjective would describe the "
         "man himself, as a slow man. Check: \"He walked slowly towards the door\" describes the walking.",
         "Slowly ৰ শেষত -ly আছে আৰু তেওঁ কেনেকৈ খোজ কাঢ়িলে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। বিশেষণ হ'লে "
         "মানুহজনৰ বৰ্ণনা দিলেহেঁতেন, a slow man ৰ দৰে। পৰীক্ষা: \"He walked slowly towards the door\" এ খোজ কঢ়াটোৰ "
         "বৰ্ণনা দিয়ে।"),
    12: ("Honesty names a quality rather than a person or thing, and it is the subject of pays, so it is a noun. It is "
         "in fact an abstract noun. Check: \"Honesty pays in the long run\" puts the quality in the subject slot.",
         "Honesty য়ে ব্যক্তি বা বস্তু নহয়, এটা গুণৰ নাম কয়, আৰু pays ৰ কৰ্তা, গতিকে ই বিশেষ্য। আচলতে ই গুণবাচক "
         "বিশেষ্য। পৰীক্ষা: \"Honesty pays in the long run\" ত গুণটো কৰ্তাৰ ঠাইত ৰয়।"),
    13: ("Wow stands alone with an exclamation mark and expresses the speaker's surprise, so it is an interjection. It "
         "has no grammatical link to the sentence that follows. Check: \"Wow! That is amazing\" keeps the feeling "
         "separate from the statement.",
         "Wow য়ে বিস্ময়বোধক চিহ্নৰ সৈতে অকলে ৰৈ কোৱাজনৰ আচৰিত ভাব প্ৰকাশ কৰে, গতিকে ই আবেগসূচক অব্যয়। পিছৰ বাক্যৰ "
         "লগত ইয়াৰ ব্যাকৰণগত সম্পৰ্ক নাই। পৰীক্ষা: \"Wow! That is amazing\" ত অনুভৱ আৰু কথন সুকীয়া।"),
    14: ("Clearly ends in -ly and answers how the teacher explained the lesson, so it is an adverb of manner. An "
         "adjective would describe the teacher or the lesson. Check: \"The teacher explained the lesson clearly\" "
         "describes the explaining.",
         "Clearly ৰ শেষত -ly আছে আৰু শিক্ষকে পাঠটো কেনেকৈ বুজাইছিল তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। "
         "বিশেষণ হ'লে শিক্ষক বা পাঠৰ বৰ্ণনা দিলেহেঁতেন। পৰীক্ষা: \"The teacher explained the lesson clearly\" এ "
         "বুজোৱাটোৰ বৰ্ণনা দিয়ে।"),
    15: ("She stands in place of a name as the subject of is, and it points back to a person already known, so it is a "
         "pronoun. A noun would name the sister instead of replacing her. Check: \"She is my sister\" puts the "
         "substitute word in the subject slot.",
         "She য়ে is ৰ কৰ্তা হিচাপে নামৰ ঠাই লয় আৰু জনা ব্যক্তি এজনীক দেখায়, গতিকে ই সৰ্বনাম। বিশেষ্য হ'লে ভনীজনীৰ "
         "নাম ক'লেহেঁতেন, ঠাই নললেহেঁতেন। পৰীক্ষা: \"She is my sister\" ত ঠাই-লোৱা শব্দটো কৰ্তাৰ ঠাইত ৰয়।"),
    16: ("Brave comes before the noun soldier and tells what kind of soldier he is, so it is an adjective. An adverb "
         "would answer how he fought. Check: \"a brave soldier\" describes the noun it stands beside.",
         "Brave soldier নামৰ আগত আহি তেওঁ কেনে সৈনিক তাৰ বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। ক্ৰিয়া-বিশেষণ হ'লে তেওঁ কেনেকৈ "
         "যুজিছিল ক'লেহেঁতেন। পৰীক্ষা: \"a brave soldier\" এ কাষৰ নামটোৰ বৰ্ণনা দিয়ে।"),
    17: ("Outside answers where the boys are playing, so it is an adverb of place. A preposition would need a noun "
         "after it, as outside the house. Check: \"The boys are playing outside\" ends with the word, so nothing "
         "follows it.",
         "Outside য়ে ল'ৰাবোৰে ক'ত খেলি আছে তাৰ উত্তৰ দিয়ে, গতিকে ই স্থানবাচক ক্ৰিয়া-বিশেষণ। পদান্বয়ী অব্যয় হ'লে "
         "পিছত নাম লাগে, outside the house ৰ দৰে। পৰীক্ষা: \"The boys are playing outside\" ত শব্দটোৰ পিছত একো নাই।"),
    18: ("Close here tells us to do something, and it takes the object the door, so it is a verb in the imperative. An "
         "adjective would describe a noun, as a close call. Check: \"Please close the door\" gives a command with an "
         "object.",
         "Close য়ে ইয়াত কিবা কৰিবলৈ কয় আৰু the door কৰ্ম লয়, গতিকে ই অনুজ্ঞাৰ ক্ৰিয়া। বিশেষণ হ'লে নামৰ বৰ্ণনা "
         "দিলেহেঁতেন, a close call ৰ দৰে। পৰীক্ষা: \"Please close the door\" ত কৰ্মসহ আদেশ দিয়ে।"),
    19: ("Lovely comes before the noun voice and describes it, so it works as an adjective. Although it ends in -ly, "
         "the ending does not make every word an adverb. Check: \"a lovely voice\" describes the noun, and lovesomely "
         "is not a word.",
         "Lovely voice নামৰ আগত আহি তাক বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। শেষত -ly থাকিলেও সেই শেষে প্ৰতিটো শব্দক ক্ৰিয়া-"
         "বিশেষণ নকৰে। পৰীক্ষা: \"a lovely voice\" এ নামটো বৰ্ণনা দিয়ে, আৰু lovesomely শব্দই নাই।"),
    20: ("Late answers when the train arrived, so it is an adverb of time. An adjective would describe a noun, as a "
         "late train. Check: \"The train arrived late\" tells us the time of arrival.",
         "Late য়ে ৰেল কেতিয়া আহিল তাৰ উত্তৰ দিয়ে, গতিকে ই সময়বাচক ক্ৰিয়া-বিশেষণ। বিশেষণ হ'লে নামৰ বৰ্ণনা দিলেহেঁতেন, "
         "a late train ৰ দৰে। পৰীক্ষা: \"The train arrived late\" এ অহাৰ সময় কয়।"),
    21: ("Yesterday answers when we went to the museum, so it is an adverb of time. A noun would need an article, as "
         "in the yesterday that we spent. Check: \"We went to the museum yesterday\" fixes the time of the visit.",
         "Yesterday য়ে আমি সংগ্ৰহালয়লৈ কেতিয়া গৈছিলো তাৰ উত্তৰ দিয়ে, গতিকে ই সময়বাচক ক্ৰিয়া-বিশেষণ। বিশেষ্য হ'লে "
         "আৰ্টিকল লাগিলহেঁতেন। পৰীক্ষা: \"We went to the museum yesterday\" এ ভ্ৰমণৰ সময় নিৰ্ধাৰণ কৰে।"),
    22: ("Than introduces the second half of the comparison taller than his brother, so it is a conjunction. A "
         "preposition cannot carry a whole clause with its own subject. Check: \"He is taller than his brother\" joins "
         "two parts of one comparison.",
         "Than য়ে taller than his brother তুলনাটোৰ দ্বিতীয় অংশ আৰম্ভ কৰে, গতিকে ই সংযোগী অব্যয়। পদান্বয়ী অব্যয়ে "
         "নিজৰ কৰ্তাসহ উপবাক্য ল'ব নোৱাৰে। পৰীক্ষা: \"He is taller than his brother\" এ তুলনাৰ দুয়ো অংশ জোৰে।"),
    23: ("Reads carries the present tense and the third person ending -s, and it takes books as its object, so it is a "
         "verb. A noun would need a determiner before it. Check: \"She reads books daily\" uses reads as the action.",
         "Reads য়ে বৰ্তমান কাল আৰু তৃতীয় পুৰুষৰ -s লয়, আৰু books কৰ্ম হিচাপে লয়, গতিকে ই ক্ৰিয়া। বিশেষ্য হ'লে আগত "
         "নিৰ্ধাৰক লাগিলহেঁতেন। পৰীক্ষা: \"She reads books daily\" ত reads কাম হিচাপে আছে।"),
    24: ("Sweetly ends in -ly and answers how the little girl sang, so it is an adverb of manner. An adjective would "
         "describe the girl, as a sweet girl. Check: \"The little girl sang sweetly\" describes the singing.",
         "Sweetly ৰ শেষত -ly আছে আৰু সৰু ছোৱালীজনীয়ে কেনেকৈ গালে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। "
         "বিশেষণ হ'লে ছোৱালীজনীৰ বৰ্ণনা দিলেহেঁতেন। পৰীক্ষা: \"The little girl sang sweetly\" এ গোৱাটোৰ বৰ্ণনা দিয়ে।"),
    25: ("Honest comes before the noun man and tells what kind of man he is, so it is an adjective. Note that it takes "
         "an, because the h is silent. Check: \"an honest man\" describes the noun beside it.",
         "Honest man নামৰ আগত আহি তেওঁ কেনে মানুহ তাৰ বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। মন কৰক, ই an লয়, কাৰণ h টো "
         "নীৰৱ। পৰীক্ষা: \"an honest man\" এ কাষৰ নামটোৰ বৰ্ণনা দিয়ে।"),
    26: ("Quickly ends in -ly and answers how he finished his work, so it is an adverb of manner. It sits between the "
         "subject and the verb, which is a normal place for an adverb. Check: \"He quickly finished his work\" "
         "describes the finishing.",
         "Quickly ৰ শেষত -ly আছে আৰু তেওঁ কেনেকৈ কাম শেষ কৰিলে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। ই কৰ্তা "
         "আৰু ক্ৰিয়াৰ মাজত ৰয়, যি ক্ৰিয়া-বিশেষণৰ সাধাৰণ ঠাই। পৰীক্ষা: \"He quickly finished his work\" এ শেষ কৰাটোৰ "
         "বৰ্ণনা দিয়ে।"),
    27: ("We stands in place of the names of the speakers as the subject of are going, so it is a personal pronoun. A "
         "noun would name the people instead. Check: \"We are going to school\" uses the substitute word as subject.",
         "We য়ে are going ৰ কৰ্তা হিচাপে কোৱাসকলৰ নামৰ ঠাই লয়, গতিকে ই ব্যক্তিবাচক সৰ্বনাম। বিশেষ্য হ'লে লোকসকলৰ "
         "নাম ক'লেহেঁতেন। পৰীক্ষা: \"We are going to school\" ত ঠাই-লোৱা শব্দটো কৰ্তা।"),
    28: ("In links the pen to the box and shows the relation of place between them, so it is a preposition. A "
         "conjunction would join two clauses, and this sentence has one. Check: \"The pen is in the box\" tells us "
         "where the pen is.",
         "In এ কলমটো আৰু বাকচটোৰ মাজত সম্পৰ্ক স্থাপন কৰি স্থান দেখুৱায়, গতিকে ই পদান্বয়ী অব্যয়। সংযোগী অব্যয়ে দুটা "
         "উপবাক্য জোৰে, এই বাক্যত এটাহে। পৰীক্ষা: \"The pen is in the box\" এ কলম ক'ত আছে কয়।"),
    29: ("Because introduces the reason he was absent and carries its own clause, so it is a subordinating conjunction. "
         "A preposition would need a noun, as because of illness. Check: \"He was absent because he was ill\" joins "
         "reason to result.",
         "Because য়ে তেওঁ অনুপস্থিত থকাৰ কাৰণ আৰম্ভ কৰে আৰু নিজৰ উপবাক্য লয়, গতিকে ই অধীনতাসূচক সংযোগী অব্যয়। "
         "পদান্বয়ী অব্যয় হ'লে নাম লাগে, because of illness ৰ দৰে। পৰীক্ষা: \"He was absent because he was ill\" এ "
         "কাৰণ আৰু ফল জোৰে।"),
    30: ("Ouch stands alone with an exclamation mark and expresses sudden pain, so it is an interjection. It has no "
         "grammatical link to the sentence that follows. Check: \"Ouch! That hurts badly\" keeps the cry apart from the "
         "statement.",
         "Ouch য়ে বিস্ময়বোধক চিহ্নৰ সৈতে অকলে ৰৈ হঠাতে হোৱা বিষ প্ৰকাশ কৰে, গতিকে ই আবেগসূচক অব্যয়। পিছৰ বাক্যৰ "
         "লগত ইয়াৰ ব্যাকৰণগত সম্পৰ্ক নাই। পৰীক্ষা: \"Ouch! That hurts badly\" ত চিঞৰ আৰু কথন সুকীয়া।"),
    31: ("Children is the plural of child and it is the subject of are, so it is a noun, and a common noun because it "
         "names a class rather than a particular person. Check: \"The children are happy\" puts the naming word in the "
         "subject slot.",
         "Children হ'ল child ৰ বহুবচন আৰু are ৰ কৰ্তা, গতিকে ই বিশেষ্য, আৰু জাতিবাচক বিশেষ্য কাৰণ ই এটা শ্ৰেণীৰ নাম "
         "কয়, নিৰ্দিষ্ট ব্যক্তিৰ নহয়। পৰীক্ষা: \"The children are happy\" ত নামবাচক শব্দটো কৰ্তাৰ ঠাইত ৰয়।"),
    32: ("Carefully ends in -ly and answers how you should drive, so it is an adverb of manner. An adjective would "
         "describe the road or the driver. Check: \"Drive carefully on this road\" describes the driving itself.",
         "Carefully ৰ শেষত -ly আছে আৰু কেনেকৈ গাড়ী চলাব লাগে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। বিশেষণ "
         "হ'লে পথ বা চালকৰ বৰ্ণনা দিলেহেঁতেন। পৰীক্ষা: \"Drive carefully on this road\" এ চলোৱাটোৰ বৰ্ণনা দিয়ে।"),
    33: ("But joins two contrasted qualities, poor and honest, so it is a coordinating conjunction. A preposition would "
         "need an object and would break the balance. Check: \"He is poor but honest\" keeps the two adjectives level.",
         "But য়ে poor আৰু honest দুটা বিপৰীত গুণ জোৰে, গতিকে ই সমন্বয়ী সংযোগী অব্যয়। পদান্বয়ী অব্যয় হ'লে কৰ্ম লাগে "
         "আৰু ভাৰসাম্য ভাঙে। পৰীক্ষা: \"He is poor but honest\" ত দুয়ো বিশেষণ সমান ভাৰত থাকে।"),
    34: ("They stands in place of the names of the people as the subject of have done, so it is a personal pronoun. A "
         "noun would name the people. Check: \"They have done their work\" uses the substitute word as subject.",
         "They য়ে have done ৰ কৰ্তা হিচাপে লোকসকলৰ নামৰ ঠাই লয়, গতিকে ই ব্যক্তিবাচক সৰ্বনাম। বিশেষ্য হ'লে লোকসকলৰ "
         "নাম ক'লেহেঁতেন। পৰীক্ষা: \"They have done their work\" ত ঠাই-লোৱা শব্দটো কৰ্তা।"),
    35: ("Golden comes before the noun hair and describes its colour, so it works as an adjective. A noun would name a "
         "thing, as gold does when it stands alone. Check: \"golden hair\" describes the noun it stands before.",
         "Golden hair নামৰ আগত আহি তাৰ ৰঙৰ বৰ্ণনা দিয়ে, গতিকে ই বিশেষণ। বিশেষ্য হ'লে বস্তুৰ নাম ক'লেহেঁতেন, gold ৰ দৰে "
         "অকলে থকা কালত। পৰীক্ষা: \"golden hair\" এ আগত থকা নামটোৰ বৰ্ণনা দিয়ে।"),
    36: ("Often answers how frequently she visits her grandmother, so it is an adverb of frequency. An adjective would "
         "describe a noun rather than a habit. Check: \"She often visits her grandmother\" tells us the frequency of "
         "the visits.",
         "Often য়ে তাই কিমান সঘনে আইতাকক দেখা কৰে তাৰ উত্তৰ দিয়ে, গতিকে ই পুনৰাবৃত্তিবাচক ক্ৰিয়া-বিশেষণ। বিশেষণ হ'লে "
         "অভ্যাস নহয়, নামৰ বৰ্ণনা দিলেহেঁতেন। পৰীক্ষা: \"She often visits her grandmother\" এ ভ্ৰমণৰ সঘনতা কয়।"),
    37: ("Below shows the place of the cat in relation to the table, and it has the table as its object, so it is a "
         "preposition. An adverb would stand alone, as the cat is below. Check: \"The cat is hiding below the table\" "
         "keeps a noun after below.",
         "Below এ মেকুৰীটোৰ স্থান মেজখনৰ সাপেক্ষে দেখুৱায় আৰু the table কৰ্ম হিচাপে লয়, গতিকে ই পদান্বয়ী অব্যয়। "
         "ক্ৰিয়া-বিশেষণ হ'লে অকলে ৰ'লহেঁতেন। পৰীক্ষা: \"The cat is hiding below the table\" ত below ৰ পিছত নাম আছে।"),
    38: ("Sing names the action the birds do and carries the present tense, so it is a verb. A noun would need a "
         "determiner, as in a sing is not English. Check: \"Birds sing in the morning\" uses sing as the doing word.",
         "Sing এ চৰাইবোৰে কৰা কামটো কয় আৰু বৰ্তমান কাল কঢ়িয়ায়, গতিকে ই ক্ৰিয়া। বিশেষ্য হ'লে নিৰ্ধাৰক লাগিলহেঁতেন। "
         "পৰীক্ষা: \"Birds sing in the morning\" ত sing কামবাচক শব্দ।"),
    39: ("These stands before the noun mangoes and points out which ones, so it is a demonstrative adjective. A "
         "pronoun would stand alone, as in these are sweet. Check: \"These mangoes are sweet\" keeps the noun right "
         "after the word.",
         "These mangoes নামৰ আগত আহি কোনবোৰ তাৰ নিৰ্দেশ দিয়ে, গতিকে ই নিৰ্দেশক বিশেষণ। সৰ্বনাম হ'লে অকলে ৰ'লহেঁতেন, "
         "these are sweet ৰ দৰে। পৰীক্ষা: \"These mangoes are sweet\" ত শব্দটোৰ ঠিক পিছত নাম থাকে।"),
}
