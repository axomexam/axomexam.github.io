"""Per-row facts for batch 927, part C: rows 110-158 of the articles-and-determiners bank.

Part C is the pronoun and quantity half. Each sentence names the rule that decides the row, shows what the wrong choice
would say instead, and reads the finished sentence back as its own check.
"""

STEMS = {}
OPTIONS = {}

FACTS = {
    110: ("The subject is I, so the possessive adjective must be my before the noun mother. Mine is a pronoun and "
          "cannot stand before a noun. Check: \"I met my mother in the market\" keeps I and my on the same person.",
          "কৰ্তা I, গতিকে mother নামৰ আগত অধিকাৰবাচক বিশেষণ my হ'ব। mine সৰ্বনাম, নামৰ আগত নহয়। পৰীক্ষা: \"I met my "
          "mother in the market\" ত I আৰু my একেই ব্যক্তিৰ।"),
    111: ("The speaker is addressing Dad, so the car belongs to the person spoken to and the word is your. My would "
          "mean the speaker's own car. Check: \"Dad, is this your car?\" asks the father about his own car.",
          "কোৱাজনে Dad ক সম্বোধন কৰিছে, গতিকে গাড়ীখনে সম্বোধিত ব্যক্তিৰ আৰু শব্দটো your। my লগালে কোৱাজনৰ নিজৰ "
          "গাড়ী বুজায়। পৰীক্ষা: \"Dad, is this your car?\" এ পিতৃক তেওঁৰ গাড়ীৰ কথা সোধে।"),
    112: ("The subject is we, so the possessive adjective is our before country. Ours is a pronoun and would stand "
          "alone. Check: \"We love our country very much\" agrees we with our.",
          "কৰ্তা we, গতিকে country ৰ আগত our। ours সৰ্বনাম, অকলে ৰয়। পৰীক্ষা: \"We love our country very much\" ত we "
          "আৰু our মিলে।"),
    113: ("Ravi is a male name, so the possessive adjective is his. Her would change the person to a female. Check: "
          "\"Ravi broke his leg while playing\" keeps the owner male throughout.",
          "Ravi পুৰুষ নাম, গতিকে his। her লগালে ব্যক্তি নাৰী হৈ যায়। পৰীক্ষা: \"Ravi broke his leg while playing\" ত "
          "গৰাকী পুৰুষেই থাকে।"),
    114: ("Enough comes before the noun it measures, so he has enough money is correct. Much would ask a question of "
          "amount. Check: \"He has enough money to buy a car\" states sufficiency.",
          "Enough এ জুখি লোৱা নামৰ আগত আহে, গতিকে enough money শুদ্ধ। much এ পৰিমাণৰ প্ৰশ্ন সোধে। পৰীক্ষা: \"He has "
          "enough money to buy a car\" এ পৰ্যাপ্ততা কয়।"),
    115: ("Time is uncountable and the sentence affirms sufficiency, so enough is the word. Few would count time. "
          "Check: \"There is enough time left before the exam\" says no hurry is needed.",
          "Time অগণনীয় আৰু বাক্যই পৰ্যাপ্ততা কয়, গতিকে enough শুদ্ধ। few এ সময় গণিব বিচাৰে। পৰীক্ষা: \"There is "
          "enough time left before the exam\" এ খৰধৰ নালাগে বুলি কয়।"),
    116: ("Books is a countable plural and the number is more than two but not large, so several fits. Much would be "
          "wrong with a plural noun. Check: \"I have read several books on this topic\" counts a few books.",
          "Books গণনীয় বহুবচন আৰু সংখ্যা দুটাতকৈ বেছি কিন্তু সৰু, গতিকে several মিলে। বহুবচন নামৰ লগত much ভুল। "
          "পৰীক্ষা: \"I have read several books on this topic\" এ কেইখনমান কিতাপ গণে।"),
    117: ("Chairs is a countable plural, so several is the quantifier. A little would treat chairs as a mass. Check: "
          "\"There are several chairs in the room\" counts them.",
          "Chairs গণনীয় বহুবচন, গতিকে several লগে। a little এ চকীবোৰক সমষ্টি কৰি দিয়ে। পৰীক্ষা: \"There are several "
          "chairs in the room\" এ চকীবোৰ গণে।"),
    118: ("Another is an plus other, one more of the same kind, and it stands before the singular one, so another one "
          "is right. The other needs a known pair. Check: \"Please show me another one\" asks for a second shirt.",
          "Another মানে an + other, একেই ধৰণৰ আৰু এটা, আৰু একবচন one ৰ আগত ৰয়, গতিকে another one শুদ্ধ। the other ৰ "
          "বাবে জনা যোৰ লাগে। পৰীক্ষা: \"Please show me another one\" এ দ্বিতীয় চাৰ্ট বিচাৰে।"),
    119: ("There are exactly two pens, one red and one blue, so the second takes the other. Another would mean a third "
          "pen. Check: \"One is red and the other is blue\" uses up both pens.",
          "ঠিক দুটা কলম, এটা ৰঙা এটা নীলা, গতিকে দ্বিতীয়টোৱে the other লয়। another লগালে তৃতীয় কলম বুজায়। পৰীক্ষা: "
          "\"One is red and the other is blue\" এ দুয়ো কলম শেষ কৰে।"),
    120: ("The blank is the subject of stayed and no noun follows it, so the plural pronoun others is needed. Other "
          "is an adjective and would need a noun. Check: \"Some students left, but others stayed\" stands alone.",
          "ৰিক্ত ঠাই stayed ৰ কৰ্তা আৰু পিছত নাম নাই, গতিকে বহুবচন সৰ্বনাম others লাগে। other বিশেষণ, নাম লাগে। "
          "পৰীক্ষা: \"Some students left, but others stayed\" অকলে ৰয়।"),
    121: ("A noun follows the blank, students, so the adjective form other is used before it. Others is a pronoun and "
          "cannot take a noun. Check: \"Where are the other students?\" has other plus students.",
          "ৰিক্ত ঠাইৰ পিছত students নাম আছে, গতিকে বিশেষণ ৰূপ other লগে। others সৰ্বনাম, নাম ল'ব নোৱাৰে। পৰীক্ষা: "
          "\"Where are the other students?\" ত other আৰু students আছে।"),
    122: ("The blank ends the sentence with no noun after it, and it means one more, so the singular pronoun another "
          "is right. The other would need a known pair. Check: \"Please show me another\" asks for a different one.",
          "ৰিক্ত ঠাই বাক্যৰ শেষত, পিছত নাম নাই, আৰু অৰ্থ আৰু এটা, গতিকে একবচন সৰ্বনাম another শুদ্ধ। the other ৰ "
          "বাবে জনা যোৰ লাগে। পৰীক্ষা: \"Please show me another\" এ বেলেগ এটা বিচাৰে।"),
    123: ("People is a countable plural and the sentence reports a large number, so a lot of fits. Much would be wrong "
          "with a plural noun. Check: \"There are a lot of people in the park\" counts a crowd.",
          "People গণনীয় বহুবচন আৰু বাক্যই ডাঙৰ সংখ্যা কয়, গতিকে a lot of মিলে। বহুবচন নামৰ লগত much ভুল। পৰীক্ষা: "
          "\"There are a lot of people in the park\" এ ভিৰ গণে।"),
    124: ("Interest is uncountable, and a lot of serves both kinds of noun, so a lot of interest is correct. Many "
          "would count an uncountable noun. Check: \"She has a lot of interest in music\" measures an amount.",
          "Interest অগণনীয়, আৰু a lot of য়ে দুয়ো ধৰণৰ নামতে চলে, গতিকে a lot of interest শুদ্ধ। many এ অগণনীয় "
          "নাম গণিব বিচাৰে। পৰীক্ষা: \"She has a lot of interest in music\" এ পৰিমাণ জোখে।"),
    125: ("The verb is is singular and the phrase the number of takes a singular verb, so The number of students is "
          "forty is right. A number of would take the plural are. Check: the is matches is in this sentence.",
          "ক্ৰিয়া is একবচন আৰু the number of য়ে একবচন ক্ৰিয়া লয়, গতিকে The number of students is forty শুদ্ধ। a "
          "number of লগালে বহুবচন are লাগিলহেঁতেন। পৰীক্ষা: ইয়াত the য়ে is ৰ লগত মিলে।"),
    126: ("The verb were is plural, and a number of takes a plural verb, so A number of students were absent is right. "
          "The number of would need was. Check: the plural were settles the choice.",
          "ক্ৰিয়া were বহুবচন, আৰু a number of য়ে বহুবচন ক্ৰিয়া লয়, গতিকে A number of students were absent শুদ্ধ। the "
          "number of লগালে was লাগিলহেঁতেন। পৰীক্ষা: বহুবচন were য়েই বাছনি নিৰ্ণয় কৰে।"),
    127: ("Time is uncountable and the clause so don't worry shows there is more than enough, so plenty of fits. A few "
          "would count time. Check: \"There is plenty of time\" supports the reassurance.",
          "Time অগণনীয় আৰু so don't worry উপবাক্যই পৰ্যাপ্ততকৈ বেছি দেখায়, গতিকে plenty of মিলে। a few এ সময় গণিব "
          "বিচাৰে। পৰীক্ষা: \"There is plenty of time\" এ আশ্বাসক সমৰ্থন কৰে।"),
    128: ("Patience is uncountable and the amount is large, so a great deal of is the phrase. Many would be wrong "
          "before an uncountable noun. Check: \"He has a great deal of patience\" measures an amount.",
          "Patience অগণনীয় আৰু পৰিমাণ ডাঙৰ, গতিকে a great deal of লগে। অগণনীয় নামৰ আগত many ভুল। পৰীক্ষা: \"He has "
          "a great deal of patience\" এ পৰিমাণ জোখে।"),
    129: ("Water is uncountable and the sentence compares two amounts, so less is the word. Fewer belongs with "
          "countable plurals. Check: \"There is less water in the glass than before\" compares amounts.",
          "Water অগণনীয় আৰু বাক্যই দুটা পৰিমাণ তুলনা কৰে, গতিকে less শুদ্ধ। fewer গণনীয় বহুবচনৰ লগত। পৰীক্ষা: "
          "\"There is less water in the glass than before\" এ পৰিমাণ তুলনা কৰে।"),
    130: ("Students is a countable plural, so the comparative is fewer. Less would be wrong before a plural count "
          "noun. Check: \"There are fewer students today than yesterday\" counts people.",
          "Students গণনীয় বহুবচন, গতিকে তুলনামূলক ৰূপ fewer। বহুবচন গণনীয় নামৰ আগত less ভুল। পৰীক্ষা: \"There are "
          "fewer students today than yesterday\" এ মানুহ গণে।"),
    131: ("Money is uncountable, so the comparison uses less. Fewer would count money. Check: \"He has less money "
          "than I have\" compares two amounts of money.",
          "Money অগণনীয়, গতিকে তুলনাত less লগে। fewer এ ধন গণিব বিচাৰে। পৰীক্ষা: \"He has less money than I have\" এ "
          "ধনৰ দুটা পৰিমাণ তুলনা কৰে।"),
    132: ("Chairs is a countable plural, so fewer is the comparative. Less would treat chairs as a mass. Check: "
          "\"There are fewer chairs here than there\" counts the chairs.",
          "Chairs গণনীয় বহুবচন, গতিকে fewer। less এ চকীবোৰক সমষ্টি কৰি দিয়ে। পৰীক্ষা: \"There are fewer chairs here "
          "than there\" এ চকীবোৰ গণে।"),
    133: ("The verb is was, singular, and the meaning is not any of the food, so None fits. No would need a noun after "
          "it. Check: \"None of the food was wasted\" keeps the singular was with none.",
          "ক্ৰিয়া was একবচন, আৰু অৰ্থ খাদ্যৰ একো নহয়, গতিকে None মিলে। no ৰ পিছত নাম লাগে। পৰীক্ষা: \"None of the "
          "food was wasted\" ত none ৰ লগত একবচন was থাকে।"),
    134: ("The blank stands at the head of the subject and means not one of my friends, so None is right. No would "
          "need to sit directly before a noun. Check: \"None of my friends came to help me\" denies every one.",
          "ৰিক্ত ঠাই কৰ্তাৰ আৰম্ভণিত আৰু অৰ্থ মোৰ বন্ধুৰ এজনো নহয়, গতিকে None শুদ্ধ। no নামৰ পোনে পোনে আগত লাগে। "
          "পৰীক্ষা: \"None of my friends came to help me\" এ প্ৰত্যেককে নাকচ কৰে।"),
    135: ("Most before a plural noun without the means the greater part of a group in general, so Most students is "
          "right. The most would be a superlative. Check: \"Most students like cricket in this school\" speaks of the "
          "majority.",
          "Most এ the নোহোৱাকৈ বহুবচন নামৰ আগত থকাৰ অৰ্থ সাধাৰণতে গোটৰ বেছিভাগ, গতিকে Most students শুদ্ধ। the most "
          "উচ্চতম ৰূপ হ'ব। পৰীক্ষা: \"Most students like cricket in this school\" এ সংখ্যাগৰিষ্ঠতা কয়।"),
    136: ("Half of takes the verb of the noun after of, and milk is uncountable and singular, so Half of the milk was "
          "spoiled is right. Check: the singular was agrees with the uncountable milk.",
          "Half of এ of ৰ পিছৰ নামৰ ক্ৰিয়া লয়, আৰু milk অগণনীয় একবচন, গতিকে Half of the milk was spoiled শুদ্ধ। "
          "পৰীক্ষা: একবচন was য়ে অগণনীয় milk ৰ লগত মিলে।"),
    137: ("The blank replaces the singular noun pen after the adjective red, so the prop-word one is used. Ones would "
          "be plural. Check: \"I like the red one\" stands for the red pen.",
          "ৰিক্ত ঠাইৱে red বিশেষণৰ পিছত একবচন নাম pen ক প্ৰতিনিধিত্ব কৰে, গতিকে one লগে। ones বহুবচন হ'ব। পৰীক্ষা: "
          "\"I like the red one\" এ ৰঙা কলমটো বুজায়।"),
    138: ("Shoes is plural, so the prop-word must be plural ones after bigger. One would be singular and clash. "
          "Check: \"Show me bigger ones\" stands for bigger shoes.",
          "Shoes বহুবচন, গতিকে bigger ৰ পিছত বহুবচন ones লাগে। one একবচন হৈ বিৰোধ কৰিব। পৰীক্ষা: \"Show me bigger "
          "ones\" এ ডাঙৰ জোতাবোৰ বুজায়।"),
    139: ("The blank stands for a singular thing identified by on the table, so the prop-word one is used. Ones would "
          "need a plural. Check: \"Give me the one on the table\" replaces a singular noun.",
          "ৰিক্ত ঠাইৱে on the table ৰে চিনাক্ত একবচন বস্তু বুজায়, গতিকে one লগে। ones ৰ বাবে বহুবচন লাগে। পৰীক্ষা: "
          "\"Give me the one on the table\" এ একবচন নামৰ ঠাই লয়।"),
    140: ("The blank is the subject of is and stands for one of the two cars, so the singular one is right. Ones "
          "would take a plural verb. Check: \"One is white and the other is black\" uses the pair pattern.",
          "ৰিক্ত ঠাই is ৰ কৰ্তা আৰু দুখন গাড়ীৰ এখন বুজায়, গতিকে একবচন one শুদ্ধ। ones য়ে বহুবচন ক্ৰিয়া ল'ব। "
          "পৰীক্ষা: \"One is white and the other is black\" এ যোৰৰ আৰ্হি ব্যৱহাৰ কৰে।"),
    141: ("The verb don't is negative, so the quantifier is any. Some cannot stand in a negative sentence. Check: \"I "
          "don't have any money with me\" keeps the negation and any together.",
          "ক্ৰিয়া don't নঞৰ্থক, গতিকে any লগে। some নঞৰ্থক বাক্যত নচলে। পৰীক্ষা: \"I don't have any money with me\" ত "
          "নঞৰ্থকতা আৰু any একেলগে।"),
    142: ("Books is a countable plural in a positive statement, so some is right. Any would belong in a question or a "
          "negative. Check: \"She has some books in her bag\" states a fact.",
          "Books গণনীয় বহুবচন, ইতিবাচক বাক্যত, গতিকে some শুদ্ধ। any প্ৰশ্ন বা নঞৰ্থকতহে। পৰীক্ষা: \"She has some "
          "books in her bag\" এ তথ্য কয়।"),
    143: ("Brothers is a countable plural, so the question word is how many. Much would be wrong before a plural "
          "count noun. Check: \"How many brothers do you have?\" counts people.",
          "Brothers গণনীয় বহুবচন, গতিকে how many। বহুবচন গণনীয় নামৰ আগত much ভুল। পৰীক্ষা: \"How many brothers do "
          "you have?\" এ মানুহ গণে।"),
    144: ("Milk is uncountable and the sentence is positive, so some is the quantifier. Any would need a question or "
          "a negative. Check: \"There is some milk in the jug\" states what is there.",
          "Milk অগণনীয় আৰু বাক্য ইতিবাচক, গতিকে some। any ৰ বাবে প্ৰশ্ন বা নঞৰ্থক লাগে। পৰীক্ষা: \"There is some "
          "milk in the jug\" এ যি আছে তাক কয়।"),
    145: ("Intelligent begins with the vowel sound i, so the article is an. A would put a consonant article before a "
          "vowel sound. Check: \"He is an intelligent boy\" joins the article to the vowel.",
          "Intelligent ৰ আৰম্ভণি স্বৰধ্বনি i, গতিকে আৰ্টিকল an। a লগালে স্বৰধ্বনিৰ আগত ব্যঞ্জন আৰ্টিকল পৰে। পৰীক্ষা: "
          "\"He is an intelligent boy\" ত আৰ্টিকল স্বৰৰ লগত মিলে।"),
    146: ("A group of islands takes the definite article with its name, so The Andamans is right. No article would be "
          "wrong before a named group. Check: \"The Andamans are beautiful islands\" keeps the before the name.",
          "দ্বীপপুঞ্জৰ গোটে নামৰ লগত নিৰ্দিষ্ট আৰ্টিকল লয়, গতিকে The Andamans শুদ্ধ। নামযুক্ত গোটৰ আগত আৰ্টিকল "
          "নোহোৱা ভুল। পৰীক্ষা: \"The Andamans are beautiful islands\" ত নামৰ আগত the আছে।"),
    147: ("The verb is is singular and the sentence denies both girls, so Neither is the word. Either would affirm one "
          "of them. Check: \"Neither of the two girls is my cousin\" denies both.",
          "ক্ৰিয়া is একবচন আৰু বাক্যই দুয়ো ছোৱালীক নাকচ কৰে, গতিকে Neither। either এ এজনীক স্বীকাৰ কৰিলেহেঁতেন। "
          "পৰীক্ষা: \"Neither of the two girls is my cousin\" এ দুয়োকে নাকচ কৰে।"),
    148: ("Little without a means hardly any patience, which explains the quick anger in the next clause. A little "
          "would mean some patience. Check: \"She has little patience, so she gets angry quickly\" is consistent.",
          "a নোহোৱা little মানে প্ৰায় ধৈৰ্য নাই, যি পিছৰ খৰধৰা খং ব্যাখ্যা কৰে। a little মানে কিছু ধৈৰ্য। পৰীক্ষা: "
          "\"She has little patience, so she gets angry quickly\" সঙ্গত।"),
    149: ("Apples is a countable plural and the basket holds some, so a few fits. Few alone would mean hardly any "
          "apples. Check: \"There are a few apples in the basket\" says some are there.",
          "Apples গণনীয় বহুবচন আৰু ঝাৰীত কিছু আছে, গতিকে a few মিলে। অকল few মানে প্ৰায় নাই। পৰীক্ষা: \"There are a "
          "few apples in the basket\" এ কিছু আছে বুলি কয়।"),
    150: ("Money is uncountable and the amount earned each month is large, so a lot of fits. Many would be wrong "
          "before money. Check: \"He earns a lot of money every month\" measures an amount.",
          "Money অগণনীয় আৰু মাহিলি উপাৰ্জন ডাঙৰ, গতিকে a lot of মিলে। money ৰ আগত many ভুল। পৰীক্ষা: \"He earns a "
          "lot of money every month\" এ পৰিমাণ জোখে।"),
    151: ("Idea is a singular countable noun and the meaning is not any idea, so no stands directly before it. None "
          "would need of. Check: \"I have no idea about this plan\" puts no before the noun.",
          "Idea একবচন গণনীয় নাম আৰু অৰ্থ একো ধাৰণা নাই, গতিকে no পোনে পোনে আগত ৰয়। none ৰ লগত of লাগে। পৰীক্ষা: "
          "\"I have no idea about this plan\" ত no নামৰ আগত আছে।"),
    152: ("Books is a countable plural in a positive statement, so some is the quantifier. Any would need a negative "
          "or a question. Check: \"There are some books on the table\" states what is there.",
          "Books গণনীয় বহুবচন, ইতিবাচক বাক্যত, গতিকে some। any ৰ বাবে নঞৰ্থক বা প্ৰশ্ন লাগে। পৰীক্ষা: \"There are "
          "some books on the table\" এ যি আছে তাক কয়।"),
    153: ("The verb was is singular and the meaning is not one of them, so None is right. No would need a noun "
          "directly after it. Check: \"None of them was ready to go\" keeps none with the singular was.",
          "ক্ৰিয়া was একবচন আৰু অৰ্থ সিহঁতৰ কোনো নহয়, গতিকে None শুদ্ধ। no ৰ পিছত পোনে পোনে নাম লাগে। পৰীক্ষা: "
          "\"None of them was ready to go\" ত none ৰ লগত একবচন was আছে।"),
    154: ("The sentence is a yes-no question over an uncountable noun, so any is the quantifier. Some would presume "
          "the tea is there. Check: \"Is there any tea in the pot?\" asks before knowing.",
          "বাক্যটো অগণনীয় নামৰ হয়-নহয় প্ৰশ্ন, গতিকে any। some লগালে চাহ আছে বুলি ধৰি লয়। পৰীক্ষা: \"Is there any "
          "tea in the pot?\" এ নজনাকৈ সোধে।"),
    155: ("Sugar is uncountable and the sentence is a positive report of a purchase, so some is right. Any would need "
          "a negative or a question. Check: \"She bought some sugar from the shop\" states the purchase.",
          "Sugar অগণনীয় আৰু বাক্যটো কিনাৰ ইতিবাচক বিৱৰণ, গতিকে some শুদ্ধ। any ৰ বাবে নঞৰ্থক বা প্ৰশ্ন লাগে। "
          "পৰীক্ষা: \"She bought some sugar from the shop\" এ কিনাটো কয়।"),
    156: ("Little without a means hardly any hope, which is the sense of a hopeless case. A little would give some "
          "hope. Check: \"There is little hope of his recovery\" reads as almost no hope.",
          "a নোহোৱা little মানে প্ৰায় আশা নাই, যি নৈৰাশ্যৰ অৰ্থ। a little লগালে কিছু আশা থাকিলহেঁতেন। পৰীক্ষা: "
          "\"There is little hope of his recovery\" প্ৰায় আশা নাই বুলি পঢ়া যায়।"),
    157: ("Hours is a countable plural and the work needs some of them, so a few fits. Few alone would say hardly any "
          "hours are needed. Check: \"I need a few hours to finish this work\" asks for some hours.",
          "Hours গণনীয় বহুবচন আৰু কামৰ বাবে কিছু লাগে, গতিকে a few মিলে। অকল few মানে প্ৰায় ঘণ্টাই নালাগে। পৰীক্ষা: "
          "\"I need a few hours to finish this work\" এ কিছু ঘণ্টা বিচাৰে।"),
    158: ("Interesting begins with the vowel sound i, so the article is an. A would clash with the vowel. Check: \"He "
          "told me an interesting story\" joins the article to the vowel sound.",
          "Interesting ৰ আৰম্ভণি স্বৰধ্বনি i, গতিকে an। a লগালে স্বৰৰ লগত সংঘৰ্ষ হয়। পৰীক্ষা: \"He told me an "
          "interesting story\" ত আৰ্টিকল স্বৰধ্বনিৰ লগত মিলে।"),
}
