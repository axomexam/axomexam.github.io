"""Per-row facts for batch 928, part C: rows 80-119 of the parts-of-speech bank.

Rows 80-99 are the six adjective kinds and rows 100-119 the five adverb kinds. The test for each row is the question the
word answers, and the check reads the sentence back.
"""

STEMS = {}
OPTIONS = {}

FACTS = {
    80: ("Beautiful answers what kind of garden she has, which is the test for an adjective of quality. An adjective "
         "of quantity would answer how much, and number would answer how many. Check: \"a beautiful garden\" tells us "
         "the sort of garden, not its amount.",
         "Beautiful য়ে তাই কেনে বাগান আছে তাৰ উত্তৰ দিয়ে, যিটো গুণবাচক বিশেষণৰ পৰীক্ষা। পৰিমাণবাচক বিশেষণে কিমান "
         "বুলি ক'লেহেঁতেন, সংখ্যাবাচকে কিমানটা। পৰীক্ষা: \"a beautiful garden\" এ কেনে বাগান কয়, পৰিমাণ নহয়।"),
    81: ("Some answers how much water there is, and water cannot be counted, which makes some an adjective of "
         "quantity. An adjective of number needs a countable noun, as five pots. Check: \"some water\" measures an "
         "amount rather than a count.",
         "Some য়ে কিমান পানী আছে তাৰ উত্তৰ দিয়ে, আৰু পানী গণিব নোৱাৰি, সেয়ে some পৰিমাণবাচক বিশেষণ। সংখ্যাবাচক "
         "বিশেষণৰ বাবে গণনীয় নাম লাগে, five pots ৰ দৰে। পৰীক্ষা: \"some water\" এ সংখ্যা নহয়, পৰিমাণ জোখে।"),
    82: ("Five answers how many pencils he has, which is exactly the work of an adjective of number. An adjective of "
         "quantity would be wrong because pencils can be counted one by one. Check: \"five pencils\" gives a count, "
         "not an amount.",
         "Five য়ে তেওঁৰ কিমান ডাল পেঞ্চিল আছে তাৰ উত্তৰ দিয়ে, যিটো সংখ্যাবাচক বিশেষণৰ কাম। পৰিমাণবাচক বিশেষণ ভুল "
         "হ'ব, কাৰণ পেঞ্চিল এডাল এডালকৈ গণিব পাৰি। পৰীক্ষা: \"five pencils\" এ সংখ্যা দিয়ে, পৰিমাণ নহয়।"),
    83: ("This points out which particular book is meant and stands before the noun, so it is a demonstrative "
         "adjective. A demonstrative pronoun would stand alone, as this is useful. Check: \"This book is very useful\" "
         "keeps the noun after the word.",
         "This য়ে কোনখন নিৰ্দিষ্ট কিতাপ বুজাইছে দেখুৱায় আৰু নামৰ আগত ৰয়, গতিকে ই নিৰ্দেশক বিশেষণ। নিৰ্দেশক সৰ্বনাম "
         "অকলে ৰ'লহেঁতেন, this is useful ৰ দৰে। পৰীক্ষা: \"This book is very useful\" ত শব্দৰ পিছত নাম থাকে।"),
    84: ("My answers whose father he is and stands before the noun, so it is a possessive adjective. A possessive "
         "pronoun would stand alone, as the father is mine. Check: \"My father is a doctor\" puts the owner's word "
         "beside the noun.",
         "My য়ে তেওঁৰ কোন পিতৃ তাৰ উত্তৰ দিয়ে আৰু নামৰ আগত ৰয়, গতিকে ই অধিকাৰবাচক বিশেষণ। অধিকাৰবাচক সৰ্বনাম অকলে "
         "ৰ'লহেঁতেন, the father is mine ৰ দৰে। পৰীক্ষা: \"My father is a doctor\" ত মালিকৰ শব্দ নামৰ কাষত ৰয়।"),
    85: ("Which asks a question and stands before the noun pen, so it is an interrogative adjective. An interrogative "
         "pronoun would stand alone, as which is yours. Check: \"Which pen do you want?\" needs the noun to complete "
         "the question.",
         "Which য়ে প্ৰশ্ন সোধে আৰু pen নামৰ আগত ৰয়, গতিকে ই প্ৰশ্নবাচক বিশেষণ। প্ৰশ্নবাচক সৰ্বনাম অকলে ৰ'লহেঁতেন, "
         "which is yours ৰ দৰে। পৰীক্ষা: \"Which pen do you want?\" ত প্ৰশ্ন সম্পূৰ্ণ কৰিবলৈ নাম লাগে।"),
    86: ("Intelligent answers what kind of boy he is, so it is an adjective of quality. Quantity and number would "
         "answer how much or how many. Check: \"an intelligent boy\" describes the boy's mind, not an amount.",
         "Intelligent য়ে তেওঁ কেনে ল'ৰা তাৰ উত্তৰ দিয়ে, গতিকে ই গুণবাচক বিশেষণ। পৰিমাণ আৰু সংখ্যাবাচকে কিমান বা "
         "কিমানটা ক'লেহেঁতেন। পৰীক্ষা: \"an intelligent boy\" এ ল'ৰাটোৰ বুদ্ধিৰ বৰ্ণনা দিয়ে, পৰিমাণৰ নহয়।"),
    87: ("Little answers how much milk there is, and milk is uncountable, so it is an adjective of quantity. An "
         "adjective of number would need a countable noun. Check: \"little milk\" measures the amount in the glass.",
         "Little য়ে কিমান গাখীৰ আছে তাৰ উত্তৰ দিয়ে, আৰু গাখীৰ অগণনীয়, গতিকে ই পৰিমাণবাচক বিশেষণ। সংখ্যাবাচক বিশেষণৰ "
         "বাবে গণনীয় নাম লাগে। পৰীক্ষা: \"little milk\" এ গিলাচত থকা পৰিমাণ জোখে।"),
    88: ("Third answers which position he took in the race, so it is an adjective of number, the ordinal kind. "
         "Quantity would answer how much. Check: \"He stood third in the race\" gives a place in a series, which is a "
         "number.",
         "Third য়ে দৌৰত তেওঁ কোন স্থান পালে তাৰ উত্তৰ দিয়ে, গতিকে ই সংখ্যাবাচক বিশেষণ, ক্ৰমবাচক ধৰণৰ। পৰিমাণবাচকে "
         "কিমান ক'লেহেঁতেন। পৰীক্ষা: \"He stood third in the race\" এ শ্ৰেণীত স্থান দিয়ে, যিটো সংখ্যা।"),
    89: ("Those points out which boys are meant and stands before the noun, so it is a demonstrative adjective. A "
         "pronoun would stand alone, as those are mine. Check: \"Those boys are my friends\" keeps boys after the "
         "word.",
         "Those য়ে কোনবোৰ ল'ৰা বুজাইছে দেখুৱায় আৰু নামৰ আগত ৰয়, গতিকে ই নিৰ্দেশক বিশেষণ। সৰ্বনাম অকলে ৰ'লহেঁতেন, "
         "those are mine ৰ দৰে। পৰীক্ষা: \"Those boys are my friends\" ত শব্দৰ পিছত boys থাকে।"),
    90: ("Their answers whose house it is and stands before the noun, so it is a possessive adjective. A possessive "
         "pronoun would stand alone, as the house is theirs. Check: \"Their house is near the school\" puts the "
         "owners' word beside the noun.",
         "Their য়ে ঘৰটো কাৰ তাৰ উত্তৰ দিয়ে আৰু নামৰ আগত ৰয়, গতিকে ই অধিকাৰবাচক বিশেষণ। অধিকাৰবাচক সৰ্বনাম অকলে "
         "ৰ'লহেঁতেন, the house is theirs ৰ দৰে। পৰীক্ষা: \"Their house is near the school\" ত মালিকৰ শব্দ নামৰ কাষত।"),
    91: ("Whose asks a question about the owner and stands before the noun bag, so it is an interrogative adjective. "
         "A possessive adjective would state the owner instead of asking. Check: \"Whose bag is this?\" needs the noun "
         "to ask about a particular bag.",
         "Whose য়ে মালিকৰ বিষয়ে প্ৰশ্ন সোধে আৰু bag নামৰ আগত ৰয়, গতিকে ই প্ৰশ্নবাচক বিশেষণ। অধিকাৰবাচক বিশেষণে সুধি "
         "নথৈ মালিক ক'লেহেঁতেন। পৰীক্ষা: \"Whose bag is this?\" ত নিৰ্দিষ্ট মোনাৰ কথা সুধিবলৈ নাম লাগে।"),
    92: ("Honest answers what kind of girl she is, so it is an adjective of quality, and it takes an because the h is "
         "silent. Quantity would answer how much. Check: \"an honest girl\" describes her character.",
         "Honest য়ে তাই কেনে ছোৱালী তাৰ উত্তৰ দিয়ে, গতিকে ই গুণবাচক বিশেষণ, আৰু h নীৰৱ হোৱা বাবে an লয়। "
         "পৰিমাণবাচকে কিমান ক'লেহেঁতেন। পৰীক্ষা: \"an honest girl\" এ তাইৰ চৰিত্ৰৰ বৰ্ণনা দিয়ে।"),
    93: ("Enough answers how much rice there is for everyone, so it is an adjective of quantity. An adjective of "
         "number would need a countable noun, as enough plates. Check: \"enough rice\" measures an amount that "
         "satisfies all.",
         "Enough য়ে সকলোৰে বাবে কিমান চাউল আছে তাৰ উত্তৰ দিয়ে, গতিকে ই পৰিমাণবাচক বিশেষণ। সংখ্যাবাচক বিশেষণৰ বাবে "
         "গণনীয় নাম লাগে, enough plates ৰ দৰে। পৰীক্ষা: \"enough rice\" এ সকলোৰে বাবে পৰ্যাপ্ত পৰিমাণ জোখে।"),
    94: ("Many answers how many students were absent, so it is an adjective of number. Quantity would be wrong because "
         "students can be counted. Check: \"Many students were absent\" gives a count of people.",
         "Many য়ে কিমান ছাত্ৰ অনুপস্থিত আছিল তাৰ উত্তৰ দিয়ে, গতিকে ই সংখ্যাবাচক বিশেষণ। পৰিমাণবাচক ভুল হ'ব, কাৰণ "
         "ছাত্ৰক গণিব পাৰি। পৰীক্ষা: \"Many students were absent\" এ মানুহৰ সংখ্যা দিয়ে।"),
    95: ("That points out which house is meant and stands before the noun, so it is a demonstrative adjective. A "
         "pronoun would stand alone, as that is old. Check: \"That house is very old\" keeps the noun after the word.",
         "That য়ে কোনটো ঘৰ বুজাইছে দেখুৱায় আৰু নামৰ আগত ৰয়, গতিকে ই নিৰ্দেশক বিশেষণ। সৰ্বনাম অকলে ৰ'লহেঁতেন, that "
         "is old ৰ দৰে। পৰীক্ষা: \"That house is very old\" ত শব্দৰ পিছত নাম থাকে।"),
    96: ("Our answers whose school it is and stands before the noun, so it is a possessive adjective. A possessive "
         "pronoun would stand alone, as the school is ours. Check: \"Our school is very big\" puts the owners' word "
         "beside the noun.",
         "Our য়ে বিদ্যালয়খন আমাৰ বুলি উত্তৰ দিয়ে আৰু নামৰ আগত ৰয়, গতিকে ই অধিকাৰবাচক বিশেষণ। অধিকাৰবাচক সৰ্বনাম "
         "অকলে ৰ'লহেঁতেন, the school is ours ৰ দৰে। পৰীক্ষা: \"Our school is very big\" ত মালিকৰ শব্দ নামৰ কাষত।"),
    97: ("What asks a question about time and stands before the noun time, so it is an interrogative adjective. An "
         "interrogative pronoun would stand alone, as what is this. Check: \"What time is it?\" needs the noun to ask "
         "about the hour.",
         "What য়ে সময়ৰ বিষয়ে প্ৰশ্ন সোধে আৰু time নামৰ আগত ৰয়, গতিকে ই প্ৰশ্নবাচক বিশেষণ। প্ৰশ্নবাচক সৰ্বনাম অকলে "
         "ৰ'লহেঁতেন, what is this ৰ দৰে। পৰীক্ষা: \"What time is it?\" ত ঘণ্টাৰ কথা সুধিবলৈ নাম লাগে।"),
    98: ("Sweet answers what kind of mango it is, so it is an adjective of quality. Very only strengthens it and does "
         "not change its class. Check: \"This mango is very sweet\" describes the taste of the fruit.",
         "Sweet য়ে কেনে আম তাৰ উত্তৰ দিয়ে, গতিকে ই গুণবাচক বিশেষণ। very য়ে কেৱল জোৰ বঢ়ায়, শ্ৰেণী নসলায়। পৰীক্ষা: "
         "\"This mango is very sweet\" এ ফলটোৰ সোৱাদৰ বৰ্ণনা দিয়ে।"),
    99: ("Several answers how many books he has read, so it is an adjective of number. Quantity would need an "
         "uncountable noun. Check: \"several books\" gives a count, even though the exact figure is not stated.",
         "Several য়ে তেওঁ কিমান কিতাপ পঢ়িছে তাৰ উত্তৰ দিয়ে, গতিকে ই সংখ্যাবাচক বিশেষণ। পৰিমাণবাচকৰ বাবে অগণনীয় নাম "
         "লাগে। পৰীক্ষা: \"several books\" এ সংখ্যা দিয়ে, যদিও সঠিক অংক নাই।"),
    100: ("Quickly answers how she finished the work, which is the test for an adverb of manner. An adverb of time "
          "would answer when. Check: \"She finished the work quickly\" describes the way the work was done.",
          "Quickly য়ে তাই কেনেকৈ কাম শেষ কৰিলে তাৰ উত্তৰ দিয়ে, যিটো ধৰণবাচক ক্ৰিয়া-বিশেষণৰ পৰীক্ষা। সময়বাচকে কেতিয়া "
          "বুলি ক'লেহেঁতেন। পৰীক্ষা: \"She finished the work quickly\" এ কাম কৰাৰ ধৰণৰ বৰ্ণনা দিয়ে।"),
    101: ("Yesterday answers when he came here, so it is an adverb of time. An adverb of place would answer where. "
          "Check: \"He came here yesterday\" fixes the day of the visit.",
          "Yesterday য়ে তেওঁ কেতিয়া ইয়ালৈ আহিছিল তাৰ উত্তৰ দিয়ে, গতিকে ই সময়বাচক ক্ৰিয়া-বিশেষণ। স্থানবাচকে ক'ত "
          "বুলি ক'লেহেঁতেন। পৰীক্ষা: \"He came here yesterday\" এ ভ্ৰমণৰ দিন নিৰ্ধাৰণ কৰে।"),
    102: ("Here answers where the person should come, so it is an adverb of place. An adverb of time would answer "
          "when. Check: \"Please come here\" points to a position near the speaker.",
          "Here য়ে ব্যক্তিজন ক'ত অহা উচিত তাৰ উত্তৰ দিয়ে, গতিকে ই স্থানবাচক ক্ৰিয়া-বিশেষণ। সময়বাচকে কেতিয়া বুলি "
          "ক'লেহেঁতেন। পৰীক্ষা: \"Please come here\" এ কওঁতাৰ ওচৰৰ স্থান দেখুৱায়।"),
    103: ("Always answers how often he speaks the truth, so it is an adverb of frequency. An adverb of manner would "
          "answer how he speaks. Check: \"He always speaks the truth\" states a habit that never fails.",
          "Always য়ে তেওঁ কিমান সঘনে সঁচা কথা কয় তাৰ উত্তৰ দিয়ে, গতিকে ই পুনৰাবৃত্তিবাচক ক্ৰিয়া-বিশেষণ। ধৰণবাচকে "
          "কেনেকৈ কয় বুলি ক'লেহেঁতেন। পৰীক্ষা: \"He always speaks the truth\" এ কেতিয়াও নেৰা অভ্যাস কয়।"),
    104: ("Very answers to what extent the tea is hot, so it is an adverb of degree. It strengthens the adjective hot "
          "rather than describing the way anything is done. Check: \"The tea is very hot\" raises the force of hot.",
          "Very য়ে চাহ কিমান তপত তাৰ মাত্ৰাৰ উত্তৰ দিয়ে, গতিকে ই মাত্ৰাবাচক ক্ৰিয়া-বিশেষণ। ই hot বিশেষণৰ জোৰ বঢ়ায়, "
          "কাম কৰাৰ ধৰণ নকয়। পৰীক্ষা: \"The tea is very hot\" এ hot ৰ তীব্ৰতা বঢ়ায়।"),
    105: ("Slowly answers how the tortoise walks, so it is an adverb of manner. An adverb of frequency would answer "
          "how often. Check: \"The tortoise walks slowly\" describes the walk itself.",
          "Slowly য়ে কাছটোৱে কেনেকৈ খোজ কাঢ়ে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ। পুনৰাবৃত্তিবাচকে কিমান "
          "সঘনে বুলি ক'লেহেঁতেন। পৰীক্ষা: \"The tortoise walks slowly\" এ খোজ কঢ়াৰ বৰ্ণনা দিয়ে।"),
    106: ("Everywhere answers where I looked for my keys, so it is an adverb of place. An adverb of time would answer "
          "when. Check: \"I looked everywhere for my keys\" names the whole area of the search.",
          "Everywhere য়ে মই চাবি ক'ত বিচাৰিলো তাৰ উত্তৰ দিয়ে, গতিকে ই স্থানবাচক ক্ৰিয়া-বিশেষণ। সময়বাচকে কেতিয়া বুলি "
          "ক'লেহেঁতেন। পৰীক্ষা: \"I looked everywhere for my keys\" এ সন্ধানৰ গোটেই ঠাই কয়।"),
    107: ("Sometimes answers how often she visits us, so it is an adverb of frequency. An adverb of place would answer "
          "where. Check: \"She sometimes visits us\" gives the rate of the visits, not the place.",
          "Sometimes য়ে তাই কিমান সঘনে আমাক দেখা কৰে তাৰ উত্তৰ দিয়ে, গতিকে ই পুনৰাবৃত্তিবাচক ক্ৰিয়া-বিশেষণ। "
          "স্থানবাচকে ক'ত বুলি ক'লেহেঁতেন। পৰীক্ষা: \"She sometimes visits us\" এ ভ্ৰমণৰ হাৰ দিয়ে, ঠাই নহয়।"),
    108: ("Quite answers to what extent she is clever, so it is an adverb of degree. It modifies the adjective clever "
          "and does not describe an action. Check: \"She is quite clever\" lowers the force of clever a little.",
          "Quite য়ে তাই কিমান বুদ্ধিমতী তাৰ মাত্ৰাৰ উত্তৰ দিয়ে, গতিকে ই মাত্ৰাবাচক ক্ৰিয়া-বিশেষণ। ই clever বিশেষণ "
          "সলনি কৰে, কামৰ বৰ্ণনা নিদিয়ে। পৰীক্ষা: \"She is quite clever\" এ clever ৰ জোৰ অলপ কমায়।"),
    109: ("Well answers how she sings, so it is an adverb of manner, and it is the adverb that goes with the verb sing "
          "where good would be wrong. Check: \"She sings well\" describes the singing, not the singer.",
          "Well য়ে তাই কেনেকৈ গায় তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ, আৰু sing ক্ৰিয়াৰ লগত যি ক্ৰিয়া-"
          "বিশেষণ যায় সেয়াই well, good ভুল হ'ব। পৰীক্ষা: \"She sings well\" এ গোৱাটোৰ বৰ্ণনা দিয়ে।"),
    110: ("Outside answers where the children are playing, so it is an adverb of place. A preposition would need a "
          "noun after it, as outside the house. Check: \"The children are playing outside\" ends on the word.",
          "Outside য়ে ল'ৰা-ছোৱালীবোৰে ক'ত খেলি আছে তাৰ উত্তৰ দিয়ে, গতিকে ই স্থানবাচক ক্ৰিয়া-বিশেষণ। পদান্বয়ী অব্যয় "
          "হ'লে পিছত নাম লাগে, outside the house ৰ দৰে। পৰীক্ষা: \"The children are playing outside\" ত শব্দটোৰ পিছত "
          "একো নাই।"),
    111: ("Never answers how often he tells a lie, and the answer is not at all, so it is an adverb of frequency. "
          "Manner would answer how. Check: \"He never tells a lie\" states the rate as zero.",
          "Never য়ে তেওঁ কিমান সঘনে মিছা কয় তাৰ উত্তৰ দিয়ে, উত্তৰটো একেবাৰেই নহয়, গতিকে ই পুনৰাবৃত্তিবাচক ক্ৰিয়া-"
          "বিশেষণ। ধৰণবাচকে কেনেকৈ বুলি ক'লেহেঁতেন। পৰীক্ষা: \"He never tells a lie\" এ হাৰ শূন্য বুলি কয়।"),
    112: ("Too answers to what extent the box is heavy, and it means more than can be carried, so it is an adverb of "
          "degree. Check: \"The box is too heavy to carry\" measures the excess that stops the carrying.",
          "Too য়ে বাকচটো কিমান গধুৰ তাৰ মাত্ৰাৰ উত্তৰ দিয়ে, আৰু অৰ্থ নিব পৰাতকৈ বেছি, গতিকে ই মাত্ৰাবাচক ক্ৰিয়া-"
          "বিশেষণ। পৰীক্ষা: \"The box is too heavy to carry\" এ নিব নোৱৰা অতিৰিক্ততাক জোখে।"),
    113: ("Tomorrow answers when we will meet, so it is an adverb of time. An adverb of place would answer where. "
          "Check: \"We will meet tomorrow\" fixes the day of the meeting.",
          "Tomorrow য়ে আমি কেতিয়া লগ পাম তাৰ উত্তৰ দিয়ে, গতিকে ই সময়বাচক ক্ৰিয়া-বিশেষণ। স্থানবাচকে ক'ত বুলি "
          "ক'লেহেঁতেন। পৰীক্ষা: \"We will meet tomorrow\" এ লগ পোৱাৰ দিন নিৰ্ধাৰণ কৰে।"),
    114: ("Hard answers how he works, so it is an adverb of manner, and here it means with effort. Note that hardly "
          "would mean almost not at all. Check: \"He works hard\" describes the effort in the work.",
          "Hard য়ে তেওঁ কেনেকৈ কাম কৰে তাৰ উত্তৰ দিয়ে, গতিকে ই ধৰণবাচক ক্ৰিয়া-বিশেষণ, ইয়াত অৰ্থ পৰিশ্ৰমেৰে। মন "
          "কৰক, hardly মানে প্ৰায় নহয়। পৰীক্ষা: \"He works hard\" এ কামৰ পৰিশ্ৰমৰ বৰ্ণনা দিয়ে।"),
    115: ("Usually answers how often I get up early, so it is an adverb of frequency. An adverb of time would answer "
          "when. Check: \"I usually get up early\" gives the habit's rate, not a single day.",
          "Usually য়ে মই কিমান সঘনে ৰাতিপুৱা সোনকালে উঠো তাৰ উত্তৰ দিয়ে, গতিকে ই পুনৰাবৃত্তিবাচক ক্ৰিয়া-বিশেষণ। "
          "সময়বাচকে কেতিয়া বুলি ক'লেহেঁতেন। পৰীক্ষা: \"I usually get up early\" এ অভ্যাসৰ হাৰ দিয়ে, এটা দিন নহয়।"),
    116: ("Almost answers to what extent the work is finished, so it is an adverb of degree. It modifies finished and "
          "stops just short of complete. Check: \"He has almost finished the work\" measures how near the end he is.",
          "Almost য়ে কামটো কিমান পৰিমাণে শেষ তাৰ উত্তৰ দিয়ে, গতিকে ই মাত্ৰাবাচক ক্ৰিয়া-বিশেষণ। ই finished সলনি "
          "কৰি সম্পূৰ্ণৰ কিছু আগতে ৰয়। পৰীক্ষা: \"He has almost finished the work\" এ শেষৰ কিমান ওচৰত আছে জোখে।"),
    117: ("Early answers when she arrived, so it is an adverb of time. The phrase in the morning confirms the time "
          "sense. Check: \"She arrived early in the morning\" places the arrival at a time of day.",
          "Early য়ে তাই কেতিয়া আহিল তাৰ উত্তৰ দিয়ে, গতিকে ই সময়বাচক ক্ৰিয়া-বিশেষণ। in the morning বাক্যাংশই সময়ৰ "
          "অৰ্থ নিশ্চিত কৰে। পৰীক্ষা: \"She arrived early in the morning\" এ অহাটো দিনৰ এটা সময়ত ৰাখে।"),
    118: ("There answers where the book is lying, so it is an adverb of place. An adverb of time would answer when. "
          "Check: \"The book is lying there\" points to a position.",
          "There য়ে কিতাপখন ক'ত পৰি আছে তাৰ উত্তৰ দিয়ে, গতিকে ই স্থানবাচক ক্ৰিয়া-বিশেষণ। সময়বাচকে কেতিয়া বুলি "
          "ক'লেহেঁতেন। পৰীক্ষা: \"The book is lying there\" এ এটা স্থান দেখুৱায়।"),
    119: ("Rarely answers how often he goes to the market, so it is an adverb of frequency. An adverb of place would "
          "answer where. Check: \"He rarely goes to the market\" gives the rate as very low.",
          "Rarely য়ে তেওঁ কিমান সঘনে বজাৰলৈ যায় তাৰ উত্তৰ দিয়ে, গতিকে ই পুনৰাবৃত্তিবাচক ক্ৰিয়া-বিশেষণ। স্থানবাচকে "
          "ক'ত বুলি ক'লেহেঁতেন। পৰীক্ষা: \"He rarely goes to the market\" এ হাৰ অতি কম বুলি কয়।"),
}
