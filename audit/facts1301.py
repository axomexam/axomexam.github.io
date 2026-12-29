"""Batch 1301, English grammar: the rule that decides each row and a note on the wrong forms."""

ROWS = {}

ROWS[0] = ('The choice between a and an follows the sound, not the letter, and honest begins with a vowel sound, so the article is an.',
 'a আৰু an ৰ নিৰ্বাচন আখৰ নহয় ধ্বনিত নিৰ্ভৰ কৰে, আৰু honest স্বৰধ্বনিৰে আৰম্ভ হয়, সেয়ে an লগা হয়।',
 'The is definite and this man is not identified, a would need a consonant sound and no article leaves the noun without its indefinite article.',
 'The নিৰ্দিষ্ট, a ৰ বাবে ব্যঞ্জনধ্বনি লাগে আৰু আৰ্টিকেল নহলে অনিৰ্দিষ্ট আৰ্টিকেল নোহোৱা হয়।')
ROWS[1] = ('Names of rivers take the definite article, so the Ganga is correct.',
 'নদীৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল লগা হয়, সেয়ে the Ganga শুদ্ধ।',
 'An and a are indefinite and fit a single unspecified thing, and no article would leave the river name bare, which English does not allow.',
 'An আৰু a অনিৰ্দিষ্ট, আৰু আৰ্টিকেল নহলে নদীৰ নাম খালি থাকিব, যি ইংৰাজীত নহয়।')
ROWS[2] = ('Unique begins with the consonant sound y, though the letter is a vowel, so the article is a.',
 'unique ৰ আৰম্ভণি y ব্যঞ্জনধ্বনি, আখৰ স্বৰ হলেও, সেয়ে a লগা হয়।',
 'An would follow the letter rather than the sound, the is definite and this painting is one of many, and no article omits the required article.',
 'An এ আখৰ চায়, the নিৰ্দিষ্ট আৰু চিত্ৰখন বহুতোৰ এটা, আৰু আৰ্টিকেল নহলে প্ৰয়োজনীয় আৰ্টিকেল নোহোৱা হয়।')
ROWS[3] = ('Child forms its plural by changing the vowel, giving children, an old plural that is not made with s.',
 'child ৰ বহুবচন স্বৰ সলনি হৈ children হয়, এয়া পুৰণি ৰীতি, s যোগেৰে নহয়।',
 'Childrens adds a second plural marker, childs and childes use the regular s ending on an irregular noun.',
 'Childrens ত দ্বিতীয়বাৰ বহুবচনৰ চিহ্ন, childs আৰু childes ত অনিয়মিত শব্দত নিয়মিত s লগোৱা হৈছে।')
ROWS[4] = ('Ox takes the old plural ending en, giving oxen.',
 'ox ৰ পুৰণি বহুবচন প্ৰত্যয় en, সেয়ে oxen হয়।',
 'Ox is the singular itself, oxes adds the regular ending to an irregular noun and oxs is not an English form at all.',
 'Ox একবচন নিজেই, oxes ত অনিয়মিত শব্দত নিয়মিত প্ৰত্যয় আৰু oxs ইংৰাজী ৰূপ নহয়।')
ROWS[5] = ('The abstract noun names the quality, and the quality of being strong is strength.',
 'ভাৱবাচক বিশেষ্যই গুণৰ নাম দিয়ে, আৰু strong হোৱাৰ গুণ হৈছে strength।',
 'Strengthen is a verb, stronger is a comparative adjective and strongly is an adverb, so none of them names the quality.',
 'Strengthen ক্ৰিয়া, stronger তুলনামূলক বিশেষণ আৰু strongly ক্ৰিয়া-বিশেষণ।')
ROWS[6] = ('Cattle are gathered in a herd, the collective noun used for cows and buffaloes.',
 'গৰু-ম’হৰ জাকক herd বোলা হয়, এয়া গৰুৰ বাবে ব্যৱহৃত সমষ্টিবাচক বিশেষ্য।',
 'Flock is for sheep or birds, pack for dogs or wolves and swarm for bees or insects.',
 'Flock ভেৰা বা চৰাইৰ, pack কুকুৰ বা গধুৰ জন্তুৰ আৰু swarm মৌমাখি বা পোকৰ।')
ROWS[7] = ('The relative pronoun who is the subject of won, so the nominative form is needed.',
 'সম্পৰ্ক সৰ্বনাম who ৰ ক্ৰিয়া won ৰ কৰ্তা, সেয়ে কৰ্তৃবাচক ৰূপ লাগে।',
 'Which is for things, whom is the object form and whose shows possession, so none of them can be the subject here.',
 'Which বস্তুৰ বাবে, whom কৰ্মবাচক আৰু whose অধিকাৰ দেখুৱায়।')
ROWS[8] = ('The girl is the object of met, so the object form whom is correct.',
 'girl হৈছে met ক্ৰিয়াৰ কৰ্ম, সেয়ে কৰ্মবাচক ৰূপ whom শুদ্ধ।',
 'Who is the subject form and would be used if the girl did the meeting, which is for things and what is interrogative.',
 'Who কৰ্তৃবাচক, which বস্তুৰ বাবে আৰু what প্ৰশ্নবাচক।')
ROWS[9] = ('The subject and the object are the same person, so the reflexive pronoun himself is required.',
 'কৰ্তা আৰু কৰ্ম একে ব্যক্তি, সেয়ে আত্মবাচক সৰ্বনাম himself লাগে।',
 'His is possessive, he is the subject form and him is the object form, none of which refers back to the subject.',
 'His অধিকাৰবাচক, he কৰ্তৃবাচক আৰু him কৰ্মবাচক, এটাও কৰ্তালৈ ঘূৰি নাযায়।')
ROWS[10] = ('Quickly tells how the action is done, which is the work of an adverb.',
 'quickly য়ে কাৰ্য কেনেকৈ হয় তাক কয়, যি ক্ৰিয়া-বিশেষণৰ কাম।',
 'A verb is an action word, a noun names a thing and an adjective describes a noun, so none of them describes an action.',
 'Verb কাৰ্যবাচক শব্দ, noun বস্তুৰ নাম আৰু adjective বিশেষ্যৰ গুণ।')
ROWS[11] = ('Brave describes the noun boy, so it is an adjective.',
 'brave এ boy বিশেষ্যটোৰ গুণ কয়, সেয়ে ই বিশেষণ।',
 'A noun names the boy, a verb states the action and an adverb would modify the verb, so none of those is describing the noun.',
 'Noun এ boy ৰ নাম, verb কাৰ্য কয় আৰু adverb ক্ৰিয়াৰ গুণ দিয়ে।')
ROWS[12] = ('News ends in s but takes a singular verb, so it is an uncountable noun, not a plural one.',
 'news ৰ শেষত s থাকিলেও একবচন ক্ৰিয়া লয়, সেয়ে ই অগণনবাচক বিশেষ্য, বহুবচন নহয়।',
 'A collective noun names a group of things, a plural countable noun would take a plural verb and a proper noun names a particular place or person.',
 'Collective noun দলৰ নাম, plural countable ত বহুবচন ক্ৰিয়া লাগে আৰু proper noun নিৰ্দিষ্ট নাম।')
ROWS[13] = ('News is uncountable and singular in grammar, so it takes is and the sentence the news is true is correct.',
 'news অগণন আৰু ব্যাকৰণত একবচন, সেয়ে is লয় আৰু The news is true শুদ্ধ।',
 'Were and are treat news as plural, and have true is not a grammatical verb phrase at all.',
 'Were আৰু are এ news ক বহুবচন ধৰে, আৰু have true ব্যাকৰণত শুদ্ধ নহয়।')
ROWS[14] = ('Milk is uncountable, so the quantifier is little, which means a small amount.',
 'দুধ অগণনবাচক, সেয়ে little ৰাশি ব্যৱহাৰ হয়, যাৰ অৰ্থ অলপ পৰিমাণ।',
 'Many, few and several all count separate things and cannot qualify an uncountable noun like milk.',
 'Many, few আৰু several এ গণন কৰা বস্তুৰ বাবে, অগণন দুধৰ লগত নাখাটে।')
ROWS[15] = ('Friends can be counted, so the quantifier is many.',
 'বন্ধুক গণিব পাৰি, সেয়ে many ৰাশি ব্যৱহাৰ হয়।',
 'Little and a little are for uncountable amounts and much is used with uncountable nouns, so none of them fits a countable plural.',
 'Little আৰু a little অগণনৰ বাবে আৰু much অগণন বিশেষ্যৰ লগত।')
ROWS[16] = ('A few means some, but not many, because the article a makes the phrase positive.',
 'a few ত a আৰ্টিকেল আছে, সেয়ে ই ধনাত্মক অৰ্থ দিয়ে: অলপ, কিন্তু বেছি নহয়।',
 'Almost none and none at all would be few without the article, which is negative, and a large number is the opposite meaning.',
 'Almost none আৰু none at all এ আৰ্টিকেল নোহোৱা few ৰ অৰ্থ, যি ঋণাত্মক, আৰু a large number ওলোটা অৰ্থ।')
ROWS[17] = ('Good is irregular, and its three degrees are good, better and best.',
 'good অনিয়মিত, যাৰ তিনি ৰূপ good, better আৰু best।',
 'Gooder and more good are not English forms, and better is the comparative rather than the superlative.',
 'Gooder আৰু more good ইংৰাজী ৰূপ নহয়, আৰু better তুলনামূলক ৰূপ।')
ROWS[18] = ('Long adjectives of three or more syllables take more for the comparative, so more beautiful is correct.',
 'তিনি বা তাতকৈ অধিক অক্ষৰৰ দীঘল বিশেষণে তুলনামূলক অৱস্থাত more লয়, সেয়ে more beautiful শুদ্ধ।',
 'Most beautiful is the superlative, and beautifuler and beautifuller wrongly add er to a long adjective.',
 'Most beautiful অতি উত্তম, আৰু beautifuler আৰু beautifuller ত দীঘল বিশেষণত er ভুলকৈ যোগ হৈছে।')
ROWS[19] = ('A superlative comparison of one mountain out of all takes the definite article the.',
 'সকলোৰ ভিতৰত এটা শিখৰৰ অতি উত্তম তুলনাত নিৰ্দিষ্ট আৰ্টিকেল the লগা হয়।',
 'An and a are indefinite, and dropping the article leaves the superlative without its required definite article.',
 'An আৰু a অনিৰ্দিষ্ট, আৰু আৰ্টিকেল নহলে অতি উত্তম ৰূপত প্ৰয়োজনীয় the নোহোৱা হয়।')
ROWS[20] = ('This points out a particular book, so it is a demonstrative adjective before the noun.',
 'this য়ে নিৰ্দিষ্ট কিতাপ এখনলৈ আঙুলিয়ায়, সেয়ে বিশেষ্যৰ আগত ই প্ৰদৰ্শক বিশেষণ।',
 'A relative pronoun joins clauses, a personal pronoun stands in place of a name and an interrogative pronoun asks a question, none of which points at this book.',
 'Relative pronoun উপবাক্য জোৰে, personal pronoun নামৰ ঠাই লয় আৰু interrogative pronoun প্ৰশ্ন সোধে।')
ROWS[21] = ('Mine is the possessive pronoun that stands alone for my book, without a following noun.',
 'mine হৈছে অধিকাৰবাচক সৰ্বনাম, যি পাছত বিশেষ্য নোলোৱাকৈ মোৰ কিতাপ বুজায়।',
 'Me is an object pronoun, my is a possessive adjective needing a noun after it and I is the subject form, so none can stand alone here.',
 'Me কৰ্মবাচক, my ৰ পাছত বিশেষ্য লাগে আৰু I কৰ্তৃবাচক।')
ROWS[22] = ('Each other is used for two persons or things, while one another is used for more than two.',
 'each other দুজন ব্যক্তি বা বস্তুৰ বাবে, আনহাতে one another দুতকৈ অধিকৰ বাবে।',
 'One another belongs to more than two people, themselves is reflexive and anyone is an indefinite pronoun, so none fits two people facing each other.',
 'One another দুতকৈ অধিকৰ, themselves আত্মবাচক আৰু anyone অনিৰ্দিষ্ট সৰ্বনাম।')
ROWS[23] = ('The feminine of hero is heroine, formed with the ending ine.',
 'hero ৰ স্ত্ৰীলিঙ্গ heroine, ine প্ৰত্যয়েৰে গঠিত।',
 'Heroin is the drug, and heroess and hera are not English words at all.',
 'Heroin হৈছে ড্ৰাগছৰ নাম, আৰু heroess আৰু hera ইংৰাজী শব্দ নহয়।')
ROWS[24] = ('The poor as a class takes the definite article before the adjective.',
 'শ্ৰেণী হিচাপে poor ৰ আগত নিৰ্দিষ্ট আৰ্টিকেল the লগা হয়।',
 'No article would leave the adjective without a noun, and an or a cannot stand before a plural class of people.',
 'আৰ্টিকেল নহলে বিশেষণত বিশেষ্য নাথাকিব, আৰু an বা a বহুবচন শ্ৰেণীৰ আগত নহয়।')
ROWS[25] = ('European begins with the consonant sound y, so the article is a despite the vowel letter.',
 'European ৰ আৰম্ভণি y ব্যঞ্জনধ্বনি, সেয়ে স্বৰ আখৰৰ দৰে দেখিলেও a লগে।',
 'An follows the letter rather than the sound, the is definite and this European is unspecified, and no article drops the required article.',
 'An এ আখৰ চায়, the নিৰ্দিষ্ট আৰু no article ত প্ৰয়োজনীয় আৰ্টিকেল নাই।')
ROWS[26] = ('River names take the definite article, so the Brahmaputra is correct.',
 'নদীৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল লগে, সেয়ে the Brahmaputra শুদ্ধ।',
 'An and a are indefinite, and no article leaves a bare river name, which English does not allow.',
 'An আৰু a অনিৰ্দিষ্ট, আৰু আৰ্টিকেল নহলে নদীৰ নাম খালি থাকিব।')
ROWS[27] = ('Phenomenon is a Greek loan whose plural is phenomena, with the ending a.',
 'phenomenon গ্ৰীক মূলৰ শব্দ, যাৰ বহুবচন phenomena, a প্ৰত্যয়েৰে।',
 'Phenomenons and phenomenas add an English plural to a Greek form, and phenomenon is the singular itself.',
 'Phenomenons আৰু phenomenas ত গ্ৰীক ৰূপত ইংৰাজী বহুবচন যোগ, আৰু phenomenon একবচন।')
ROWS[28] = ('Deer has the same form in the singular and the plural, so the plural is deer.',
 'deer ৰ একবচন আৰু বহুবচন একেই ৰূপ, সেয়ে বহুবচন deer।',
 'Deers adds a plural ending to an unchanging noun, and deeren and deeres are not English forms.',
 'Deers ত অপৰিৱৰ্তনশীল শব্দত বহুবচন প্ৰত্যয়, আৰু deeren আৰু deeres ইংৰাজী নহয়।')
ROWS[29] = ('The abstract noun for the quality of being brave is bravery.',
 'সাহসী হোৱাৰ গুণৰ ভাৱবাচক বিশেষ্য bravery।',
 'Brave is the adjective, bravely is the adverb and braveness is a rare coinage that is not the standard abstract noun.',
 'Brave বিশেষণ, bravely ক্ৰিয়া-বিশেষণ আৰু braveness প্ৰামাণিক ৰূপ নহয়।')
ROWS[30] = ('A group of ships is a fleet, the collective noun for vessels.',
 'জাহাজৰ জাকক fleet বোলা হয়, এয়া জাহাজৰ সমষ্টিবাচক বিশেষ্য।',
 'Swarm is for insects, flock for birds or sheep and herd for cattle, so none of them names a group of ships.',
 'Swarm পোকৰ, flock চৰাই বা ভেৰাৰ আৰু herd গৰুৰ।')
ROWS[31] = ('The question asks about the person who received the book, the object, so whom is correct.',
 'প্ৰশ্নই কিতাপ পোৱা ব্যক্তি, অৰ্থাৎ কৰ্ম, সুধিছে, সেয়ে whom শুদ্ধ।',
 'Who is the subject form, whose asks about possession and which asks about a thing.',
 'Who কৰ্তৃবাচক, whose অধিকাৰ সুধে আৰু which বস্তু সুধে।')
ROWS[32] = ('The roof belongs to the house, so the possessive relative whose is needed.',
 'চালিখন ঘৰটোৰ, সেয়ে অধিকাৰবাচক সম্পৰ্ক সৰ্বনাম whose লাগে।',
 'Whom is the object form, who is the subject form and which cannot show possession.',
 'Whom কৰ্মবাচক, who কৰ্তৃবাচক আৰু which এ অধিকাৰ নেদেখুৱায়।')
ROWS[33] = ('The subject is plural, so the reflexive pronoun is themselves.',
 'কৰ্তা বহুবচন, সেয়ে আত্মবাচক সৰ্বনাম themselves।',
 'Theirselves and themself are non-standard forms, and their is a possessive adjective that does not refer back to the subject.',
 'Theirselves আৰু themself অপ্ৰামাণিক, আৰু their অধিকাৰবাচক, যি কৰ্তালৈ ঘূৰি নাযায়।')
ROWS[34] = ('She and I are both subjects of went, so the subject form I is correct.',
 'She আৰু I দুয়ো went ৰ কৰ্তা, সেয়ে কৰ্তৃবাচক ৰূপ I শুদ্ধ।',
 'Me is the object form, mine is a possessive pronoun and myself is reflexive, none of which can be a subject beside she.',
 'Me কৰ্মবাচক, mine অধিকাৰবাচক আৰু myself আত্মবাচক।')
ROWS[35] = ('Many has the irregular comparative more, used before a plural noun.',
 'many ৰ অনিয়মিত তুলনামূলক ৰূপ more, বহুবচন বিশেষ্যৰ আগত ব্যৱহৃত।',
 'Much is for uncountable nouns, most is the superlative and many is the positive degree itself.',
 'Much অগণনৰ বাবে, most অতি উত্তম আৰু many ধনাত্মক ৰূপ নিজেই।')
ROWS[36] = ('Well is the adverb from good, and its superlative is best, the same as the adjective.',
 'well হৈছে good ৰ পৰা অহা ক্ৰিয়া-বিশেষণ, যাৰ অতি উত্তম ৰূপ best, বিশেষণৰ দৰেই।',
 'Better is the comparative, most well is not the standard form and wellest is not an English word.',
 'Better তুলনামূলক, most well প্ৰামাণিক নহয় আৰু wellest ইংৰাজী শব্দ নহয়।')
ROWS[37] = ('Different is followed by from in standard English, so different from his brother.',
 'প্ৰামাণিক ইংৰাজীত different ৰ পিছত from লগে, সেয়ে different from his brother।',
 'With and to are used after other adjectives, and than belongs to comparatives such as better than.',
 'With আৰু to আন বিশেষণৰ পিছত লগে, আৰু than তুলনামূলকৰ লগত।')
ROWS[38] = ('Until marks the point up to which the postponement lasts, so postponed until Monday.',
 'until য়ে কেতিয়ালৈকে স্থগিত থাকিব সেয়া কয়, সেয়ে postponed until Monday।',
 'At marks a point of time, on a day and in a month or year, none of which expresses the stretch up to Monday.',
 'At সময়ৰ বিন্দু, on দিন আৰু in মাহ বা বছৰ, এটাও সোমবাৰলৈকে সময় নকয়।')
ROWS[39] = ('Neither is paired with nor, the two forming the correlative conjunction neither nor.',
 'neither ৰ যোৰ nor, দুয়ো মিলি neither nor যুগ্ম সংযোগী অব্যয় গঠন কৰে।',
 'But and and are not paired with neither, and or belongs with either, as in either or.',
 'But আৰু and ৰ লগত neither নাযোৰে, আৰু or হৈছে either ৰ যোৰ।')
ROWS[40] = ('Either is singular, so it takes the singular verb is.',
 'either একবচন, সেয়ে একবচন ক্ৰিয়া is লয়।',
 'Are and were are plural verbs, and have cannot serve as the main verb of this sentence.',
 'Are আৰু were বহুবচন ক্ৰিয়া, আৰু have এই বাক্যৰ মূল ক্ৰিয়া হব নোৱাৰে।')
ROWS[41] = ('Yesterday fixes the action in the finished past, so the simple past met is correct.',
 'yesterday য়ে কাৰ্যক অতীতত সমাপ্ত কৰে, সেয়ে সৰল অতীত met শুদ্ধ।',
 'Meet is the present, have met is present perfect which does not take a finished past marker and had met needs an earlier past reference.',
 'Meet বৰ্তমান, have met বৰ্তমান পূৰ্ণ যি অতীত চিহ্নৰ লগত নাখাটে আৰু had met ৰ বাবে আৰু পূৰ্বৰ অতীত লাগে।')
ROWS[42] = ('The call interrupted an action already in progress, so the past continuous was watching is correct.',
 'ফোনে চলি থকা কাৰ্যত বাধা দিলে, সেয়ে অতীত চলমান was watching শুদ্ধ।',
 'Watched makes the two actions equal, has watched is present perfect and watches is present, none of which shows an action in progress.',
 'Watched এ দুয়ো কাৰ্য সমান কৰে, has watched বৰ্তমান পূৰ্ণ আৰু watches বৰ্তমান।')
ROWS[43] = ('In the active form the doer becomes the subject and the present perfect is kept, so the committee has submitted the report.',
 'কৰ্তৃবাচ্যত কৰ্তাই উদ্দেশ্য হয় আৰু বৰ্তমান পূৰ্ণ কাল থাকি যায়, সেয়ে the committee has submitted the report।',
 'The past simple changes the tense, the past perfect adds an earlier past and the present simple changes it to a habit.',
 'সৰল অতীতত কাল সলনি হয়, past perfect ত পূৰ্বৰ অতীত যোগ হয় আৰু present simple ত অভ্যাস বুজায়।')
ROWS[44] = ('A wh-question in indirect speech keeps the question word, changes asked for said and puts the verb in statement order with the tense shifted back.',
 'পৰোক্ষ উক্তিত wh-প্ৰশ্নত প্ৰশ্নবোধক শব্দ থাকে, said ৰ সলনি asked হয়, ক্ৰিয়া বিবৃতিমূলক ক্ৰমত আৰু কাল পিছলৈ যায়।',
 'Said instead of asked loses the questioning, the inverted order is wrong in a reported clause and am going keeps the original tense.',
 'Asked ৰ সলনি said ললে প্ৰশ্নভাৱ নাই, ওলোটা ক্ৰম ভুল আৰু am going ত মূল কাল থাকি যায়।')
ROWS[45] = ('Could is the polite form of can and is used for a courteous request.',
 'could হৈছে can ৰ নম্ৰ ৰূপ, ভদ্ৰ অনুৰোধত ব্যৱহৃত।',
 'Should expresses duty, must obligation and may permission, so none of them makes a polite request.',
 'Should কৰ্তব্য, must বাধ্যবাধকতা আৰু may অনুমতি।')
ROWS[46] = ('Everyone is singular in form but takes they in the tag, and the auxiliary have is positive, so the tag is negative: have not they, written haven not they.',
 'everyone ৰূপত একবচন কিন্তু টেগত they লয়, আৰু সহায়ক ক্ৰিয়া have ধনাত্মক, সেয়ে টেগ ঋণাত্মক হয়।',
 'Has not they mixes a singular auxiliary with a plural pronoun, have they is a positive tag after a positive statement and has not he ignores the they convention.',
 'Has not they ত একবচন সহায়ক আৰু বহুবচন সৰ্বনাম, have they ধনাত্মক টেগ আৰু has not he ত they ৰীতি এৰা হৈছে।')
ROWS[47] = ('The unreal condition if I were you takes would in the main clause, the second conditional.',
 'অবাস্তৱ চৰ্ত if I were you ৰ মূল বাক্যত would লগে, এয়া দ্বিতীয় চৰ্তবাচক।',
 'Will and can belong to real conditions, and shall is not used in this unreal pattern.',
 'Will আৰু can প্ৰকৃত চৰ্তৰ, আৰু shall এই অবাস্তৱ ৰূপত নলগে।')
ROWS[48] = ('With does as the auxiliary the main verb stays in the base form, so she does not know the answer.',
 'does সহায়ক ক্ৰিয়া হলে মূল ক্ৰিয়া মূল ৰূপত থাকে, সেয়ে she does not know the answer।',
 'Does not knows adds the third person s twice, do not knows uses the wrong auxiliary and not know leaves out the auxiliary.',
 'Does not knows ত -s দুবাৰ, do not knows ত ভুল সহায়ক আৰু not know ত সহায়ক ক্ৰিয়া নাই।')
ROWS[49] = ('A third person singular subject in the present simple takes the s form, so she goes.',
 'বৰ্তমান সৰলত তৃতীয় পুৰুষ একবচন কৰ্তাই s ৰূপ লয়, সেয়ে she goes।',
 'Go is the plural or first person form, gone is the past participle and going is the participle without an auxiliary.',
 'Go বহুবচন বা প্ৰথম পুৰুষ ৰূপ, gone past participle আৰু going সহায়ক নোহোৱা ৰূপ।')
ROWS[50] = ('They is plural, so the present continuous takes are.',
 'they বহুবচন, সেয়ে বৰ্তমান চলমানত are লগে।',
 'Was and were are past forms and is is singular, none of which fits a plural subject in the present.',
 'Was আৰু were অতীত ৰূপ আৰু is একবচন।')
ROWS[51] = ('Yesterday places the action in the finished past, so the simple past wrote is correct.',
 'yesterday য়ে কাৰ্য অতীতত সমাপ্ত কৰে, সেয়ে সৰল অতীত wrote শুদ্ধ।',
 'Write is present, written is the past participle and writes is the present third person form.',
 'Write বৰ্তমান, written past participle আৰু writes বৰ্তমান তৃতীয় পুৰুষ।')
ROWS[52] = ('For two hours shows an action that began in the past and still continues, which is the present perfect continuous have been reading.',
 'two hours য়ে অতীতত আৰম্ভ হৈ এতিয়াও চলি থকা কাৰ্য দেখুৱায়, যি present perfect continuous।',
 'Am read is not grammatical, was reading is past continuous without the present link and read is the simple past or present.',
 'Am read ব্যাকৰণত ভুল, was reading অতীত চলমান আৰু read সৰল ৰূপ।')
ROWS[53] = ('The three forms of go are go, went and gone, so the past participle is gone.',
 'go ৰ তিনি ৰূপ go, went আৰু gone, সেয়ে past participle gone।',
 'Went is the past tense, going is the present participle and goed is not an English form.',
 'Went অতীত কাল, going বৰ্তমান কৃদন্ত আৰু goed ইংৰাজী ৰূপ নহয়।')
ROWS[54] = ('By next year points to a time before which the work will be over, which is the future perfect will have completed.',
 'by next year য়ে ভৱিষ্যতৰ এটা সময়লৈ কাম শেষ হব বুলি কয়, যি future perfect।',
 'Completes is present, completed is past and will complete is the simple future that does not show completion by that time.',
 'Completes বৰ্তমান, completed অতীত আৰু will complete সৰল ভৱিষ্যত, যি সেই সময়লৈ সমাপ্তি নেদেখুৱায়।')
ROWS[55] = ('The condition is contrary to fact, so the subjunctive were is used after if I.',
 'চৰ্তটো সঁচা নহয়, সেয়ে if I ৰ পিছত subjunctive were ব্যৱহাৰ হয়।',
 'Was is the ordinary past, am is present and will be is future, none of which marks an unreal condition.',
 'Was সাধাৰণ অতীত, am বৰ্তমান আৰু will be ভৱিষ্যত, এটাও অবাস্তৱ চৰ্ত নেদেখুৱায়।')
ROWS[56] = ('The subject the letter receives the action of writing, so the sentence is in the passive voice.',
 'কৰ্তা the letter এ লিখাৰ কাৰ্য গ্ৰহণ কৰে, সেয়ে বাক্যটো কৰ্মবাচ্যত।',
 'Active voice would have the doer as subject, an interrogative asks a question and direct speech quotes the words.',
 'কৰ্তৃবাচ্যত কৰ্তাই উদ্দেশ্য হয়, প্ৰশ্নবাচকত প্ৰশ্ন সোধে আৰু প্ৰত্যক্ষ উক্তিত শব্দ উদ্ধৃত হয়।')
ROWS[57] = ('The object becomes the subject and the verb becomes is plus the past participle, giving a song is sung by her.',
 'কৰ্মই উদ্দেশ্য হয় আৰু ক্ৰিয়া is ৰ লগত past participle হয়, সেয়ে a song is sung by her।',
 'Was sung changes the tense, is sang uses the past tense instead of the participle and has sung leaves out been.',
 'Was sung ত কাল সলনি, is sang ত participle ৰ সলনি অতীত আৰু has sung ত been নাই।')
ROWS[58] = ('The reporting verb is past, so the present am is shifted back to was and the pronoun I becomes he.',
 'প্ৰতিবেদন ক্ৰিয়া অতীত, সেয়ে am বৰ্তমান was লৈ পিছলৈ যায় আৰু I সৰ্বনাম he হয়।',
 'Is busy keeps the original tense, has been busy uses the wrong perfect and I was busy keeps the first person pronoun.',
 'Is busy ত মূল কাল, has been busy ত ভুল পূৰ্ণ আৰু I was busy ত প্ৰথম পুৰুষ সৰ্বনাম থাকি যায়।')
ROWS[59] = ('A yes-no question becomes a clause with if, the tense shifts back and the pronoun changes to the speaker, so the indirect form is she asked me if I was coming.',
 'হয়-নহয় প্ৰশ্ন if ৰে উপবাক্য হয়, কাল পিছলৈ যায় আৰু সৰ্বনাম বক্তালৈ সলনি হয়।',
 'That replaces if, said me is not English for told me and told me that turns the question into a statement.',
 'That এ if ৰ ঠাই লয়, said me ইংৰাজীত নহয় আৰু told me that এ প্ৰশ্নক বিবৃতি কৰে।')
ROWS[60] = ('An imperative command in the negative becomes forbade in indirect speech, with the person and the to infinitive: the teacher forbade them to make a noise.',
 'প্ৰত্যক্ষ উক্তিত ঋণাত্মক আজ্ঞা পৰোক্ষত forbade ৰে হয়, ব্যক্তি আৰু to infinitive সহ: the teacher forbade them to make a noise।',
 'Said that do not keeps the imperative unchanged, told not make omits to and asked that they do not make turns the order into a request.',
 'Said that do not ত আজ্ঞা অলৰ্ত থাকি যায়, told not make ত to নাই আৰু asked that they do not make এ আজ্ঞাক অনুৰোধ কৰে।')
ROWS[61] = ('With neither nor the verb agrees with the nearer subject, and friends is plural, so are is correct.',
 'neither nor ত ক্ৰিয়া ওচৰৰ কৰ্তাৰ লগত মিলে, আৰু friends বহুবচন, সেয়ে are শুদ্ধ।',
 'Is and was are singular, and has would need a past participle after it.',
 'Is আৰু was একবচন, আৰু has ৰ পিছত past participle লাগে।')
ROWS[62] = ('The subject is the singular noun quality, not the plural apples, so the verb is is.',
 'উদ্দেশ্য একবচন বিশেষ্য quality, বহুবচন apples নহয়, সেয়ে ক্ৰিয়া is।',
 'Are and were follow the nearer plural noun, and have needs a participle, so none of them fits the singular head noun.',
 'Are আৰু were এ ওচৰৰ বহুবচন বিশেষ্য অনুসৰণ কৰে, আৰু have ৰ পিছত participle লাগে।')
ROWS[63] = ('Each is always singular, so each of the boys takes the singular verb was.',
 'each সদায় একবচন, সেয়ে each of the boys ৰ লগত একবচন ক্ৰিয়া was লগে।',
 'Are and were are plural, and have cannot be the main verb here.',
 'Are আৰু were বহুবচন, আৰু have ইয়াত মূল ক্ৰিয়া হব নোৱাৰে।')
ROWS[64] = ('The to in look forward to is a preposition, so it takes the gerund meeting.',
 'look forward to ৰ to পূৰ্বসৰ্গ, সেয়ে ইয়াৰ পিছত gerund meeting লগে।',
 'Meets is a finite verb, met is the past and meet is the bare infinitive, none of which follows a preposition.',
 'Meets সসীম ক্ৰিয়া, met অতীত আৰু meet নগ্ন infinitive, এটাও পূৰ্বসৰ্গৰ পিছত নলগে।')
ROWS[65] = ('In be used to the to is a preposition, so the gerund getting up follows.',
 'be used to ত to পূৰ্বসৰ্গ, সেয়ে gerund getting up লগে।',
 'Gets up is a finite verb, got up is the past and get up is the bare infinitive after a preposition.',
 'Gets up সসীম ক্ৰিয়া, got up অতীত আৰু get up পূৰ্বসৰ্গৰ পিছত infinitive।')
ROWS[66] = ('Would you mind is followed by the gerund, so opening the window is correct.',
 'would you mind ৰ পিছত gerund লগে, সেয়ে opening the window শুদ্ধ।',
 'Open and to open use the infinitive after this phrase, and opened is the past form.',
 'Open আৰু to open ত infinitive ব্যৱহাৰ হয়, আৰু opened অতীত ৰূপ।')
ROWS[67] = ('The infinitive is the base verb with to, so in I want to go it is to go.',
 'infinitive হৈছে to সহ মূল ক্ৰিয়া, সেয়ে I want to go ত to go।',
 'I is the subject pronoun, want is the finite verb and go is the bare stem without to.',
 'I কৰ্তৃবাচক সৰ্বনাম, want সসীম ক্ৰিয়া আৰু go হৈছে to নোহোৱা মূল ৰূপ।')
ROWS[68] = ('A gerund is the ing form used as a noun, and swimming is the subject of the sentence.',
 'gerund হৈছে বিশেষ্য হিচাপে ব্যৱহৃত ing ৰূপ, আৰু swimming বাক্যৰ উদ্দেশ্য।',
 'Is is the verb, good is an adjective and exercise is a noun, none of which is the ing form acting as subject.',
 'Is ক্ৰিয়া, good বিশেষণ আৰু exercise বিশেষ্য।')
ROWS[69] = ('The arrival is in the past and the finishing came before it, so the past perfect had is needed.',
 'আগমন অতীতত আৰু কাম সমাপ্তি তাৰ আগতে, সেয়ে past perfect had লাগে।',
 'Have and has are present forms and was cannot carry a past participle, so none shows the earlier of two past actions.',
 'Have আৰু has বৰ্তমান ৰূপ আৰু was এ past participle লব নোৱাৰে।')
ROWS[70] = ('Since morning marks a period still running, which is the present perfect continuous has been raining.',
 'since morning য়ে এতিয়াও চলি থকা সময় দেখুৱায়, যি present perfect continuous।',
 'Is and was give a simple tense, and have been does not agree with the singular it.',
 'Is আৰু was সৰল কাল দিয়ে, আৰু have been একবচন it ৰ লগত নিমিলে।')
ROWS[71] = ('May you live long expresses a wish, and a sentence that expresses a wish is optative.',
 'May you live long এ আশীৰ্বাদ প্ৰকাশ কৰে, আৰু ইচ্ছা প্ৰকাশক বাক্য optative।',
 'An interrogative asks a question, an exclamatory expresses sudden feeling with an exclamation and an assertive states a fact.',
 'Interrogative এ প্ৰশ্ন সোধে, exclamatory এ আকস্মিক ভাৱ আৰু assertive এ তথ্য কয়।')
ROWS[72] = ('The sentence begins with what and ends with an exclamation mark, expressing strong feeling, so it is exclamatory.',
 'বাক্যটো what ৰে আৰম্ভ আৰু বিস্ময় চিহ্নৰে শেষ, তীব্ৰ ভাৱ প্ৰকাশ কৰে, সেয়ে exclamatory।',
 'An interrogative would ask a question, an assertive would state a fact plainly and an imperative would give a command.',
 'Interrogative এ প্ৰশ্ন সুধিলেহেঁতেন, assertive এ তথ্য কৈছিল আৰু imperative এ আজ্ঞা দিলেহেঁতেন।')
ROWS[73] = ('Fond is followed by the preposition of, so fond of music is correct.',
 'fond ৰ পিছত of পূৰ্বসৰ্গ লগে, সেয়ে fond of music শুদ্ধ।',
 'In, at and on are not the preposition that fond takes, so none of them forms the standard phrase.',
 'In, at আৰু on fond ৰ লগত নলগে।')
ROWS[74] = ('Good at is the idiom used for skill in a subject, so good at English.',
 'বিষয়ত দক্ষতাৰ বাবে good at ৰীতি ব্যৱহৃত, সেয়ে good at English।',
 'With, in and on do not form this idiom, although good in can describe a field of behaviour, not a subject.',
 'With, in আৰু on এই ৰীতি গঠন নকৰে।')
ROWS[75] = ('On shows the book resting on the surface of the table.',
 'on য়ে কিতাপখন টেবুলৰ ওপৰত থকা দেখুৱায়।',
 'At marks a point, in means inside and into means movement to the inside, none of which fits a book on a surface.',
 'At বিন্দু, in ভিতৰত আৰু into ভিতৰলৈ গতি।')
ROWS[76] = ('Died of is used for a disease, so he died of cholera.',
 'ৰোগৰ ক্ষেত্ৰত died of ব্যৱহাৰ হয়, সেয়ে he died of cholera।',
 'From suits a cause such as hunger in some usage, with suits an instrument and by suits an agent, none of which is the standard for a disease.',
 'From আন কাৰণত, with সঁজুলি আৰু by কৰ্তাৰ বাবে, ৰোগৰ বাবে প্ৰামাণিক নহয়।')
ROWS[77] = ('Prefer is followed by to before the second item, so prefer tea to coffee.',
 'prefer ৰ পিছত দ্বিতীয় বস্তুৰ আগত to লগে, সেয়ে prefer tea to coffee।',
 'Than follows comparatives such as better, from marks separation and over is not used with prefer in this pattern.',
 'Than তুলনামূলকৰ পিছত, from পৃথকতা আৰু over এই ৰীতিত prefer ৰ লগত নলগে।')
ROWS[78] = ('Congratulate takes on before the occasion, so congratulated me on my success.',
 'congratulate ৰ পিছত উপলক্ষৰ আগত on লগে, সেয়ে congratulated me on my success।',
 'For, to and at are not the preposition that congratulate takes in this phrase.',
 'For, to আৰু at এই বাক্যাংশত congratulate ৰ লগত নলগে।')
ROWS[79] = ('Afraid is followed by of, so afraid of dogs.',
 'afraid ৰ পিছত of লগে, সেয়ে afraid of dogs।',
 'With, by and from are not used after afraid in standard English.',
 'With, by আৰু from প্ৰামাণিক ইংৰাজীত afraid ৰ পিছত নলগে।')
