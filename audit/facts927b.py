"""Per-row facts for batch 927, part B: rows 60-109 of the articles-and-determiners bank.

Part B is the quantifier half. Two questions decide each row: is the noun countable, and is the sentence positive,
negative or a question? Each sentence answers both, then reads the finished sentence back as its own check.
"""

STEMS = {}
OPTIONS = {}

FACTS = {
    60: ("Milk is an uncountable noun and the sentence is a plain positive statement, so the quantifier is some. Any "
         "belongs in a question or a negative. Check: \"I have some milk in the fridge\" states a fact, not a "
         "question.",
         "Milk অগণনীয় নাম আৰু বাক্যটো সৰল ইতিবাচক, গতিকে some লগে। any প্ৰশ্ন বা নঞৰ্থক বাক্যতহে যায়। পৰীক্ষা: \"I "
         "have some milk in the fridge\" এ প্ৰশ্ন নহয়, তথ্য কয়।"),
    61: ("Questions with a countable plural take any, so do you have any questions is correct. Some would expect a "
         "yes. Check: \"Do you have any questions?\" asks without assuming the answer.",
         "গণনীয় বহুবচনৰ প্ৰশ্নত any লগে, গতিকে do you have any questions শুদ্ধ। some লগালে হয় বুলি আশা কৰা হয়। "
         "পৰীক্ষা: \"Do you have any questions?\" এ উত্তৰ নিশ্চিত নকৰাকৈ সোধে।"),
    62: ("The verb is negative, isn't, so the quantifier must be any. Some cannot stand in a negative sentence. "
         "Check: \"There isn't any sugar left\" keeps the negative verb and any together.",
         "ক্ৰিয়া নঞৰ্থক, isn't, গতিকে any লাগে। some নঞৰ্থক বাক্যত নচলে। পৰীক্ষা: \"There isn't any sugar left\" ত "
         "নঞৰ্থক ক্ৰিয়া আৰু any একেলগে থাকে।"),
    63: ("An offer expects a yes, and offers take some even in question form, so would you like some tea is right. Any "
         "would sound like a doubt. Check: \"Would you like some tea?\" is the polite offer, not a real enquiry.",
         "প্ৰস্তাৱে হয় বুলি আশা কৰে, আৰু প্ৰস্তাৱত প্ৰশ্ন ৰূপতেও some লগে, গতিকে some tea শুদ্ধ। any লগালে সন্দেহ "
         "শুনায়। পৰীক্ষা: \"Would you like some tea?\" নম্ৰ প্ৰস্তাৱ, সঁচা সোধা নহয়।"),
    64: ("The verb didn't is negative, so any is required. Some is barred from negative sentences. Check: \"She didn't "
         "eat any food\" keeps the negation and any in the same clause.",
         "ক্ৰিয়া didn't নঞৰ্থক, গতিকে any লাগে। some নঞৰ্থক বাক্যত নিষিদ্ধ। পৰীক্ষা: \"She didn't eat any food\" ত "
         "নঞৰ্থকতা আৰু any একে উপবাক্যত থাকে।"),
    65: ("Help is uncountable and the sentence is positive, so some fits. This is the plain statement case. Check: \"I "
         "need some help with this work\" asks for a quantity without naming one.",
         "Help অগণনীয় আৰু বাক্যটো ইতিবাচক, গতিকে some মিলে। এইটো সৰল বিবৃতিৰ উদাহৰণ। পৰীক্ষা: \"I need some help with "
         "this work\" এ পৰিমাণ নকৈ কিছু সহায় বিচাৰে।"),
    66: ("This is a yes-no question over an uncountable noun, so any is the quantifier. Some would presume the milk is "
         "there. Check: \"Is there any milk in the jug?\" asks before knowing.",
         "এইটো অগণনীয় নামৰ ওপৰত হয়-নহয় প্ৰশ্ন, গতিকে any লাগে। some লগালে গাখীৰ আছে বুলি ধৰি লয়। পৰীক্ষা: \"Is "
         "there any milk in the jug?\" এ নজনাকৈ সোধে।"),
    67: ("News is uncountable and the sentence is positive, so some is right. The adjective good does not change the "
         "countability. Check: \"She has some good news for you\" treats news as one mass.",
         "News অগণনীয় আৰু বাক্যটো ইতিবাচক, গতিকে some শুদ্ধ। good বিশেষণে গণনীয়তা নসলে। পৰীক্ষা: \"She has some good "
         "news for you\" এ news ক এটা সমষ্টি হিচাপে লয়।"),
    68: ("Advice is uncountable and never takes a plural, so some is the quantifier here. Many would be wrong with it. "
         "Check: \"He gave me some useful advice\" names an amount, not a number of advices.",
         "Advice অগণনীয় আৰু কেতিয়াও বহুবচন নহয়, গতিকে ইয়াত some লগে। many ইয়াৰ লগত ভুল হ'ব। পৰীক্ষা: \"He gave me "
         "some useful advice\" এ সংখ্যা নহয়, পৰিমাণ কয়।"),
    69: ("The verb aren't is negative and oranges is a countable plural, so any is required. Check: \"There aren't any "
         "oranges in the basket\" keeps the negative verb and any together.",
         "ক্ৰিয়া aren't নঞৰ্থক আৰু oranges গণনীয় বহুবচন, গতিকে any লাগে। পৰীক্ষা: \"There aren't any oranges in the "
         "basket\" ত নঞৰ্থক ক্ৰিয়া আৰু any একেলগে।"),
    70: ("Money is uncountable, so the question word is how much, not how many. Countability decides the pair. Check: "
         "\"How much money do you have?\" asks for an amount.",
         "Money অগণনীয়, গতিকে প্ৰশ্ন শব্দ how much, how many নহয়। গণনীয়তাই যোৰটো নিৰ্ণয় কৰে। পৰীক্ষা: \"How much "
         "money do you have?\" এ পৰিমাণ সোধে।"),
    71: ("Students is a countable plural, so the question word is how many. Much belongs with uncountable nouns only. "
         "Check: \"How many students are there in the class?\" counts people.",
         "Students গণনীয় বহুবচন, গতিকে how many লাগে। much কেৱল অগণনীয় নামৰ লগত। পৰীক্ষা: \"How many students are "
         "there in the class?\" এ মানুহ গণে।"),
    72: ("Water is uncountable and the verb isn't is negative, so much is the right quantifier. Many would count "
         "water. Check: \"There isn't much water in the bottle\" speaks of a small amount.",
         "Water অগণনীয় আৰু ক্ৰিয়া isn't নঞৰ্থক, গতিকে much শুদ্ধ। many এ পানী গণিব বিচাৰে। পৰীক্ষা: \"There isn't "
         "much water in the bottle\" এ কম পৰিমাণ কয়।"),
    73: ("Friends is a countable plural, so many is the quantifier. Much cannot modify a plural count noun. Check: "
         "\"He has many friends in the city\" counts people one by one.",
         "Friends গণনীয় বহুবচন, গতিকে many লাগে। much এ বহুবচন গণনীয় নাম সলাব নোৱাৰে। পৰীক্ষা: \"He has many friends "
         "in the city\" এ মানুহ এজন এজনকৈ গণে।"),
    74: ("Time is uncountable and the verb doesn't is negative, so much fits. Many would be wrong before time. Check: "
         "\"She doesn't have much time\" measures an amount of time.",
         "Time অগণনীয় আৰু ক্ৰিয়া doesn't নঞৰ্থক, গতিকে much মিলে। time ৰ আগত many ভুল হ'ব। পৰীক্ষা: \"She doesn't "
         "have much time\" এ সময়ৰ পৰিমাণ জোখে।"),
    75: ("People is a countable plural, and a sentence begins with a capital, so Many is right. Much would treat people "
         "as a mass. Check: \"Many people were injured\" counts the injured one by one.",
         "People গণনীয় বহুবচন, আৰু বাক্যৰ আৰম্ভণিত ডাঙৰ আখৰ পৰে, গতিকে Many শুদ্ধ। much এ মানুহক সমষ্টি কৰি দিয়ে। "
         "পৰীক্ষা: \"Many people were injured\" এ আহতসকলক এজন এজনকৈ গণে।"),
    76: ("Sugar is uncountable, so the question takes how much. Many would be wrong with sugar. Check: \"How much sugar "
         "do you need?\" asks for a quantity by weight or spoon.",
         "Sugar অগণনীয়, গতিকে প্ৰশ্নত how much লগে। sugar ৰ লগত many ভুল হ'ব। পৰীক্ষা: \"How much sugar do you "
         "need?\" এ ওজন বা চামুচেৰে পৰিমাণ সোধে।"),
    77: ("Cars is a countable plural, so many follows too. Too many is the fixed phrase for an excess of countable "
         "things. Check: \"There are too many cars on the road\" counts vehicles.",
         "Cars গণনীয় বহুবচন, গতিকে many লগে। too many গণনীয় বস্তুৰ আধিক্যৰ স্থিৰ বাক্যাংশ। পৰীক্ষা: \"There are too "
         "many cars on the road\" এ যানবাহন গণে।"),
    78: ("Few without a means hardly any, which matches the loneliness in the sentence, so few is right. A few would "
         "mean some, and the man would not be lonely. Check: \"He has few friends, so he is lonely\" agrees with "
         "itself.",
         "a নোহোৱা few মানে প্ৰায় নাই, যি বাক্যৰ অকলশৰীয়া অৱস্থাৰ লগত মিলে, গতিকে few শুদ্ধ। a few মানে কিছু, তেতিয়া "
         "তেওঁ অকলশৰীয়া নহ'লহেঁতেন। পৰীক্ষা: \"He has few friends, so he is lonely\" আত্মসঙ্গত।"),
    79: ("A few means some, a small but real number, which fits friends he meets often. Few alone would say hardly "
         "any. Check: \"I have a few friends and we meet often\" shows the friends exist and are met.",
         "a few মানে কিছু, সৰু কিন্তু সঁচা সংখ্যা, যি সঘনে লগা বন্ধুৰ লগত মিলে। অকল few লগালে প্ৰায় নাই বুলি কয়। "
         "পৰীক্ষা: \"I have a few friends and we meet often\" এ বন্ধুসকল থকা আৰু লগা বুজায়।"),
    80: ("The few means all of the small number there is, and the relative clause he had points to that whole group, so "
         "The few is right. A few would leave some friends outside. Check: \"The few friends he had helped him\" "
         "covers all of them.",
         "The few মানে যি অলপ আছে সেই সকলো, আৰু he had সম্বন্ধীয় উপবাক্যই সেই গোটটো দেখায়, গতিকে The few শুদ্ধ। a few "
         "লগালে কিছু বন্ধু বাদ পৰিলহেঁতেন। পৰীক্ষা: \"The few friends he had helped him\" এ সকলোকে সামৰে।"),
    81: ("Only signals a small positive number, and a few carries that sense, so only a few people came is right. Few "
         "alone would make only redundant. Check: \"Only a few people came to the party\" states a small turnout.",
         "Only এ সৰু ইতিবাচক সংখ্যা দেখায়, আৰু a few য়ে সেই অৰ্থ কঢ়িয়ায়, গতিকে only a few শুদ্ধ। অকল few লগালে "
         "only অতিক্ৰম হ'ব। পৰীক্ষা: \"Only a few people came to the party\" এ কম উপস্থিতি কয়।"),
    82: ("The second clause says the language is very rare, so the first must mean hardly any people, which is Few "
         "without a. A few would contradict the rarity. Check: both halves of the sentence say the same thing.",
         "দ্বিতীয় উপবাক্যই ভাষাটো বিৰল বুলি কয়, গতিকে প্ৰথমে প্ৰায় নাই বুলি কোৱা লাগে, অৰ্থাৎ a নোহোৱা Few। a few "
         "লগালে বিৰলতাৰ লগত বিৰোধ হ'ব। পৰীক্ষা: বাক্যৰ দুয়ো অংশ একেই কথা কয়।"),
    83: ("A little means some, a small but sufficient amount, and the clause so we could drink shows it was enough. "
         "Little alone would mean not enough. Check: \"There was a little water in the pot\" agrees with drinking it.",
         "a little মানে কিছু, সৰু কিন্তু পৰ্যাপ্ত পৰিমাণ, আৰু so we could drink উপবাক্যই পৰ্যাপ্ততা দেখায়। অকল little "
         "লগালে নপৰ্যাপ্ত বুজায়। পৰীক্ষা: \"There was a little water in the pot\" এ পানী খোৱাৰ লগত মিলে।"),
    84: ("The clause so we were thirsty shows the water was not enough, and little alone carries that negative sense. "
         "A little would contradict the thirst. Check: \"There was little water, so we were thirsty\" is consistent.",
         "so we were thirsty উপবাক্যই পানী নপৰ্যাপ্ত বুলি দেখায়, আৰু অকল little য়ে সেই নঞৰ্থক অৰ্থ কঢ়িয়ায়। a little "
         "লগালে পিয়াহৰ লগত বিৰোধ হ'ব। পৰীক্ষা: \"There was little water, so we were thirsty\" সঙ্গত।"),
    85: ("The little means all of the small amount that existed, and the clause he had defines it, so The little money "
         "is right. A little would leave some money unspent. Check: \"The little money he had was spent on books\" "
         "uses it all.",
         "The little মানে যি অলপ আছিল সেই সকলো, আৰু he had উপবাক্যই তাক নিৰ্ধাৰণ কৰে, গতিকে The little শুদ্ধ। a little "
         "লগালে কিছু ধন বাকী থাকিলহেঁতেন। পৰীক্ষা: \"The little money he had was spent on books\" এ সকলো খৰচ কৰে।"),
    86: ("A request for some water takes a little, because the speaker wants a small amount, not none. Little alone "
         "would refuse the water. Check: \"Give me a little water, I am thirsty\" asks for a drink.",
         "কিছু পানী বিচৰাত a little লগে, কাৰণ কোৱাজনে অলপ বিচাৰে, একো নহয়। অকল little লগালে পানী নিদিয়ে। পৰীক্ষা: "
         "\"Give me a little water, I am thirsty\" এ পানী খাবলৈ বিচাৰে।"),
    87: ("Little alone means hardly any, which matches very poor in the next clause. A little would mean he still has "
         "some money. Check: \"He has little money left; he is very poor\" keeps both halves in step.",
         "অকল little মানে প্ৰায় নাই, যি পিছৰ very poor ৰ লগত মিলে। a little লগালে এতিয়াও কিছু ধন আছে বুজায়। পৰীক্ষা: "
         "\"He has little money left; he is very poor\" ত দুয়ো অংশ মিলে।"),
    88: ("Each of the two picks the members one at a time and takes a singular verb, so each is present is correct. "
         "Both would need the plural are. Check: \"Each of the two boys is present today\" has is, not are.",
         "Each of the two এ সদস্যসকলক এজন এজনকৈ লয় আৰু একবচন ক্ৰিয়া লয়, গতিকে is present শুদ্ধ। both লগালে বহুবচন "
         "are লাগিলহেঁতেন। পৰীক্ষা: \"Each of the two boys is present today\" ত is আছে, are নহয়।"),
    89: ("Every day means on each day without exception, so every is the word. Each day would stress the days one by "
         "one. Check: \"I go to the gym every day\" describes a habit that never skips.",
         "Every day মানে প্ৰতিদিনে ব্যতিক্ৰম নোহোৱাকৈ, গতিকে every শুদ্ধ। each day এ দিনবোৰ এটা এটাকৈ জোৰ দিয়ে। "
         "পৰীক্ষা: \"I go to the gym every day\" এ কেতিয়াও নেৰা অভ্যাস কয়।"),
    90: ("Each of the students takes a singular verb, so was given is right. The prize goes to the members one by one. "
         "Check: \"Each of the students was given a prize\" has was, which each demands.",
         "Each of the students এ একবচন ক্ৰিয়া লয়, গতিকে was given শুদ্ধ। পুৰস্কাৰ সদস্যসকলক এজন এজনকৈ যায়। পৰীক্ষা: "
         "\"Each of the students was given a prize\" ত was আছে, যি each এ বিচাৰে।"),
    91: ("Every Sunday means on all Sundays as a routine, and every takes a singular noun, so every Sunday is right. "
         "Each Sunday would single out the days. Check: \"He comes to see us every Sunday\" describes a regular visit.",
         "Every Sunday মানে নিত্যকৰ্ম হিচাপে সকলো দেওবাৰে, আৰু every য়ে একবচন নাম লয়, গতিকে every Sunday শুদ্ধ। each "
         "Sunday এ দিনবোৰ পৃথক কৰে। পৰীক্ষা: \"He comes to see us every Sunday\" এ নিয়মীয়া ভ্ৰমণ কয়।"),
    92: ("Every morning is the fixed phrase for all mornings, with a singular noun after every. Each would separate "
         "the mornings. Check: \"Every morning I wake up early\" states a daily habit.",
         "Every morning সকলো ৰাতিপুৱাৰ স্থিৰ বাক্যাংশ, every ৰ পিছত একবচন নাম। each এ ৰাতিপুৱাবোৰ পৃথক কৰে। পৰীক্ষা: "
         "\"Every morning I wake up early\" এ দৈনিক অভ্যাস কয়।"),
    93: ("The verb is is singular and the noun is two answers, so the pair must be neither, which takes one of two and "
         "a singular verb. Either would say one of them is correct. Check: \"Neither of the two answers is correct\" "
         "rejects both.",
         "ক্ৰিয়া is একবচন আৰু নাম দুটা উত্তৰ, গতিকে neither লাগে, যি দুটাৰ এটাক লয় আৰু একবচন ক্ৰিয়া লয়। either লগালে "
         "এটা শুদ্ধ বুলি ক'লহেঁতেন। পৰীক্ষা: \"Neither of the two answers is correct\" এ দুয়োটাকে নাকচ কৰে।"),
    94: ("Either of the two means one or the other, which is what a free choice offers, so either is right. Neither "
         "would forbid both books. Check: \"You can take either of the two books\" allows one of them.",
         "Either of the two মানে এটা বা আনটো, যি মুক্ত বাছনি দিয়ে, গতিকে either শুদ্ধ। neither লগালে দুয়ো কিতাপ "
         "নিষিদ্ধ হ'লহেঁতেন। পৰীক্ষা: \"You can take either of the two books\" এ এটাৰ অনুমতি দিয়ে।"),
    95: ("The verb lives is singular and the sentence denies both brothers, so neither is the word. Either would "
         "affirm one of them. Check: \"Neither of my two brothers lives here\" denies both.",
         "ক্ৰিয়া lives একবচন আৰু বাক্যই দুয়ো ভাইক নাকচ কৰে, গতিকে neither লাগে। either লগালে এজনক স্বীকাৰ কৰিলেহেঁতেন। "
         "পৰীক্ষা: \"Neither of my two brothers lives here\" এ দুয়োকে নাকচ কৰে।"),
    96: ("Take either of these two roads offers a choice between two, so either is correct. Neither would close both "
         "roads. Check: \"Take either of these two roads\" leaves the choice to the traveller.",
         "Take either of these two roads এ দুটাৰ মাজত বাছনি দিয়ে, গতিকে either শুদ্ধ। neither লগালে দুয়ো পথ বন্ধ "
         "হ'লহেঁতেন। পৰীক্ষা: \"Take either of these two roads\" এ বাছনি যাত্ৰীৰ হাতত এৰে।"),
    97: ("The singular verb is and the denial of both boys call for neither. The two-ness is stated by of the two "
         "boys. Check: \"Neither of the two boys is my friend\" uses is with neither.",
         "একবচন ক্ৰিয়া is আৰু দুয়ো ল'ৰাক নাকচ কৰাটোৱে neither বিচাৰে। দুটাতা of the two boys এ কয়। পৰীক্ষা: "
         "\"Neither of the two boys is my friend\" ত neither ৰ লগত is আছে।"),
    98: ("Both the boys are playing has a plural verb, and both points at the two together, so Both is right. All "
         "would need more than two. Check: \"Both the boys are playing in the field\" keeps both before the and the "
         "plural are.",
         "Both the boys are playing ত বহুবচন ক্ৰিয়া, আৰু both য়ে দুয়োটাকে একেলগে দেখায়, গতিকে Both শুদ্ধ। all ৰ বাবে "
         "দুটাতকৈ বেছি লাগে। পৰীক্ষা: \"Both the boys are playing in the field\" ত both আৰু বহুবচন are আছে।"),
    99: ("All the students passed covers a whole class of more than two, so All is right. Both would limit it to two. "
         "Check: \"All the students passed the examination\" speaks of the entire class.",
         "All the students passed এ দুটাতকৈ বেছি গোটেই শ্ৰেণীক সামৰে, গতিকে All শুদ্ধ। both এ দুটালৈ সীমাবদ্ধ কৰিলেহেঁতেন। "
         "পৰীক্ষা: \"All the students passed the examination\" এ গোটেই শ্ৰেণীক কয়।"),
    100: ("Both of them names two people together, so both fits. All of them would need three or more. Check: \"I like "
          "both of them\" is used when there are exactly two.",
          "Both of them এ দুজনক একেলগে কয়, গতিকে both মিলে। all of them ৰ বাবে তিনি বা বেছি লাগে। পৰীক্ষা: \"I like "
          "both of them\" ঠিক দুজন থাকিলে ব্যৱহাৰ হয়।"),
    101: ("All of us were present covers a group of any size and takes the plural were, so All is right. Both would "
          "mean only two of us. Check: \"All of us were present in the meeting\" includes everyone.",
          "All of us were present যিকোনো আকাৰৰ গোট সামৰে আৰু বহুবচন were লয়, গতিকে All শুদ্ধ। both লগালে আমি দুজনহে "
          "বুজালোহেঁতেন। পৰীক্ষা: \"All of us were present in the meeting\" এ সকলোকে সামৰে।"),
    102: ("Book here is singular and near the speaker, so the demonstrative is this. These needs a plural, and that "
          "points away. Check: \"This book here is mine\" pairs the singular this with here.",
          "Book here একবচন আৰু কওঁতাৰ ওচৰত, গতিকে this লগে। these ৰ বাবে বহুবচন লাগে, that এ দূৰলৈ দেখায়। পৰীক্ষা: "
          "\"This book here is mine\" ত একবচন this আৰু here মিলে।"),
    103: ("Books over there is plural and far, so those is the demonstrative. These would bring them near, and that "
          "would be singular. Check: \"Those books over there are old\" matches plural with far.",
          "Books over there বহুবচন আৰু দূৰত, গতিকে those লগে। these এ ওচৰলৈ আনে, that একবচন হয়। পৰীক্ষা: \"Those "
          "books over there are old\" ত বহুবচন আৰু দূৰত্ব মিলে।"),
    104: ("The verb are and the meaning my friends near me call for these, the plural near demonstrative. Those would "
          "point away. Check: \"These are my friends\" introduces people who are present.",
          "ক্ৰিয়া are আৰু ওচৰৰ মোৰ বন্ধুৰ অৰ্থই these বিচাৰে, ওচৰৰ বহুবচন নিৰ্দেশক। those এ দূৰলৈ দেখায়। পৰীক্ষা: "
          "\"These are my friends\" এ ওচৰত থকা লোকসকলক পৰিচয় দিয়ে।"),
    105: ("House is singular and across the street, so the far singular demonstrative that is right. This would put "
          "the house beside the speaker. Check: \"That house across the street is big\" pairs that with across.",
          "House একবচন আৰু ৰাস্তাৰ সিপাৰে, গতিকে দূৰৰ একবচন that শুদ্ধ। this লগালে ঘৰটো কওঁতাৰ কাষত পৰিলহেঁতেন। "
          "পৰীক্ষা: \"That house across the street is big\" ত that আৰু across মিলে।"),
    106: ("Shoes is plural and near me, so these is the demonstrative. Those would point to a distance. Check: \"These "
          "shoes near me are mine\" matches plural with near.",
          "Shoes বহুবচন আৰু মোৰ ওচৰত, গতিকে these লগে। those এ দূৰলৈ দেখায়। পৰীক্ষা: \"These shoes near me are mine\" "
          "ত বহুবচন আৰু ওচৰত্ব মিলে।"),
    107: ("The owner is she, so the possessive adjective must be the feminine her. His would change the person. Check: "
          "\"She lost her pen yesterday\" keeps the subject and the possessive on the same person.",
          "গৰাকী তাই, গতিকে অধিকাৰবাচক বিশেষণ feminine her হ'ব। his লগালে ব্যক্তি সলনি হয়। পৰীক্ষা: \"She lost her pen "
          "yesterday\" ত কৰ্তা আৰু অধিকাৰবাচক একেই ব্যক্তিৰ।"),
    108: ("The owner is the dog, a thing, so the possessive is its, written without an apostrophe. It's would mean it "
          "is. Check: \"The dog wagged its tail\" has the possessive, not a contraction.",
          "গৰাকী কুকুৰ, এটা বস্তু, গতিকে অধিকাৰবাচক its, এপ'ষ্ট্ৰফি নোহোৱাকৈ। it's মানে it is। পৰীক্ষা: \"The dog "
          "wagged its tail\" ত অধিকাৰবাচক আছে, সংক্ষিপ্ত ৰূপ নহয়।"),
    109: ("The owner is the students, a plural, so the possessive is their. Its would be singular and wrong. Check: "
          "\"The students did their homework\" agrees the plural owner with their.",
          "গৰাকী the students, বহুবচন, গতিকে অধিকাৰবাচক their। its একবচন হ'ব আৰু ভুল। পৰীক্ষা: \"The students did "
          "their homework\" ত বহুবচন গৰাকী আৰু their মিলে।"),
}
