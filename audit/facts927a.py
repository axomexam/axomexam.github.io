"""Per-row facts for batch 927, part A: rows 0-59 of the articles-and-determiners bank.

Part A is the a/an half and the first "the" rows. The rule for a/an is the sound of the next word, not its spelling, so
each sentence names the sound and the letter, then reads the finished sentence back as its own check.
"""

STEMS = {}           # no stem changes in this part
OPTIONS = {}         # no option changes either

FACTS = {
    0: ("The word after the blank is elephant, which begins with the vowel sound e, so the indefinite article must be "
        "an. A would put a consonant article before a vowel sound. Check: read it back as \"I saw an elephant at the "
        "zoo\" and the sound joins smoothly.",
        "ৰিক্ত ঠাইৰ পিছৰ শব্দটো elephant, যাৰ আৰম্ভণি স্বৰধ্বনি e, গতিকে অনিৰ্দিষ্ট আৰ্টিকল an হ'ব। a লগালে স্বৰধ্বনিৰ "
        "আগত ব্যঞ্জন আৰ্টিকল পৰে। পৰীক্ষা: \"I saw an elephant at the zoo\" বুলি পঢ়ি চাওক, ধ্বনি মিলে।"),
    1: ("Honest begins with a written h that is never spoken, so the first sound is the vowel o and the article is an. "
        "This is the silent-h group, like hour and heir. Check: say \"an honest girl\" aloud; no h is heard, so the "
        "vowel article is right.",
        "Honest ৰ h লিখা হয় কিন্তু উচ্চাৰণ নহয়, গতিকে প্ৰথম ধ্বনি স্বৰ o আৰু আৰ্টিকল an। এইটো নীম h ৰ শ্ৰেণী, hour "
        "আৰু heir ৰ দৰে। পৰীক্ষা: \"an honest girl\" উচ্চাৰণ কৰক; h শুনা নাযায়, গতিকে স্বৰ আৰ্টিকল শুদ্ধ।"),
    2: ("University is written with a u but spoken with the consonant sound yoo, as in you, so it takes a and not an. "
        "The letter is a vowel but the sound is not. Check: \"a university student\" keeps the yoo sound after a "
        "consonant article.",
        "University ত u লিখা হয় কিন্তু you ৰ দৰে ব্যঞ্জন ধ্বনি yoo উচ্চাৰিত হয়, গতিকে a লগে, an নহয়। আখৰ স্বৰ কিন্তু "
        "ধ্বনি নহয়। পৰীক্ষা: \"a university student\" ত a ৰ পিছত yoo ধ্বনি থাকে।"),
    3: ("Hour is spoken as our, with the h silent, so the first sound is the vowel ou and the article is an. The "
        "spelling hides the sound. Check: read \"an hour\" and note that the article joins the vowel directly.",
        "Hour ক our ৰ দৰে উচ্চাৰণ কৰা হয়, h নীম, গতিকে প্ৰথম ধ্বনি স্বৰ ou আৰু আৰ্টিকল an। বানানে ধ্বনি লুকুৱায়। "
        "পৰীক্ষা: \"an hour\" পঢ়ি চাওক, আৰ্টিকলে পোনে পোনে স্বৰধ্বনিৰ লগত মিলে।"),
    4: ("Umbrella starts with the short vowel u, as in up, so the indefinite article is an. The u here is a true vowel "
        "sound, unlike the yoo of university. Check: \"an umbrella\" flows without a glottal stop between the words.",
        "Umbrella ৰ আৰম্ভণি চুটি স্বৰ u, up ৰ দৰে, গতিকে অনিৰ্দিষ্ট আৰ্টিকল an। ইয়াৰ u প্ৰকৃত স্বৰধ্বনি, university ৰ "
        "yoo ৰ দৰে নহয়। পৰীক্ষা: \"an umbrella\" ত মাজত বাধা নোপজাকৈ মিলে।"),
    5: ("European begins with the consonant sound yoo, as in you-rope, so it takes a even though it is written with an "
        "e. The sound rule beats the spelling rule every time. Check: \"a European\" keeps a single consonant sound "
        "before the noun.",
        "European ৰ আৰম্ভণি ব্যঞ্জন ধ্বনি yoo, গতিকে e ৰে লিখা হ'লেও a লগে। ধ্বনিৰ নিয়মেই বানানৰ নিয়মতকৈ প্ৰধান। "
        "পৰীক্ষা: \"a European\" ত নামৰ আগত এটাই ব্যঞ্জন ধ্বনি থাকে।"),
    6: ("MBA is read letter by letter as em-bee-ay, so the first sound is the vowel e and the article is an. "
        "Abbreviations follow the sound of their first letter. Check: say \"an MBA degree\" and the em sound follows "
        "the article.",
        "MBA ক em-bee-ay বুলি আখৰে আখৰে পঢ়া হয়, গতিকে প্ৰথম ধ্বনি স্বৰ e আৰু আৰ্টিকল an। চমু ৰূপে প্ৰথম আখৰৰ ধ্বনি "
        "অনুসৰণ কৰে। পৰীক্ষা: \"an MBA degree\" ত আৰ্টিকলৰ পিছত em ধ্বনি আহে।"),
    7: ("Useful is spoken with the consonant sound yoo, so it takes a, not an. The u is written but the sound is that "
        "of you. Check: read \"a useful book\" and hear that no vowel sound opens the adjective.",
        "Useful ক yoo ব্যঞ্জন ধ্বনিৰে উচ্চাৰণ কৰা হয়, গতিকে a লগে, an নহয়। u লিখা হয় কিন্তু ধ্বনি you ৰ দৰে। পৰীক্ষা: "
        "\"a useful book\" পঢ়ক, বিশেষণৰ আৰম্ভণিত স্বৰধ্বনি নাই।"),
    8: ("One-eyed is spoken with the w sound of won, so it takes a. The letter o is misleading here, exactly as in "
        "one, once and only in sound. Check: \"a one-eyed man\" begins with the consonant w after the article.",
        "One-eyed ক won ৰ w ধ্বনিৰে উচ্চাৰণ কৰে, গতিকে a লগে। ইয়াত o আখৰে বিভ্ৰান্ত কৰে, one আৰু once ৰ দৰেই। "
        "পৰীক্ষা: \"a one-eyed man\" ত আৰ্টিকলৰ পিছত ব্যঞ্জন w আহে।"),
    9: ("Heir is spoken as air, with the h silent, so the first sound is the vowel air and the article is an. The h is "
        "written only for history. Check: \"an heir to a fortune\" joins the article to the vowel directly.",
        "Heir ক air ৰ দৰে উচ্চাৰণ কৰে, h নীম, গতিকে প্ৰথম ধ্বনি স্বৰ air আৰু আৰ্টিকল an। h কেৱল ইতিহাসৰ বাবে লিখা "
        "হয়। পৰীক্ষা: \"an heir to a fortune\" ত আৰ্টিকল পোনে পোনে স্বৰৰ লগত মিলে।"),
    10: ("SDO is read as es-dee-oh, so the first sound is the vowel e and the article is an. Initialisms take the "
         "article of their first letter's sound. Check: say \"an SDO\" and the es sound follows without effort.",
         "SDO ক es-dee-oh বুলি পঢ়া হয়, গতিকে প্ৰথম ধ্বনি স্বৰ e আৰু আৰ্টিকল an। আদ্যক্ষৰী ৰূপে প্ৰথম আখৰৰ ধ্বনিৰ "
         "আৰ্টিকল লয়। পৰীক্ষা: \"an SDO\" ত es ধ্বনি সহজে মিলে।"),
    11: ("Unique starts with the consonant sound yoo, as in you-neek, so it takes a. The written u does not make a "
         "vowel sound here. Check: \"a unique person\" keeps one consonant sound before the noun.",
         "Unique ৰ আৰম্ভণি ব্যঞ্জন ধ্বনি yoo, গতিকে a লগে। ইয়াত লিখা u এ স্বৰধ্বনি নকৰে। পৰীক্ষা: \"a unique person\" "
         "ত নামৰ আগত এটাই ব্যঞ্জন ধ্বনি থাকে।"),
    12: ("Old begins with the vowel sound o, so the article is an. Nothing in the spelling misleads here. Check: read "
         "\"an old car\" and note that the article and the adjective join smoothly.",
         "Old ৰ আৰম্ভণি স্বৰধ্বনি o, গতিকে আৰ্টিকল an। ইয়াত বানানে বিভ্ৰান্ত নকৰে। পৰীক্ষা: \"an old car\" পঢ়ি চাওক, "
         "আৰ্টিকল আৰু বিশেষণ মসৃণভাৱে মিলে।"),
    13: ("Engineer starts with the vowel sound e, so the article is an. A would clash with the vowel. Check: say \"an "
         "engineer\" aloud; the n of an carries over to the e, which is why the article is needed.",
         "Engineer ৰ আৰম্ভণি স্বৰধ্বনি e, গতিকে আৰ্টিকল an। a লগালে স্বৰৰ লগত সংঘৰ্ষ হয়। পৰীক্ষা: \"an engineer\" "
         "উচ্চাৰণ কৰক; an ৰ n ক e লৈকে যায়, সেয়ে এই আৰ্টিকল লাগে।"),
    14: ("MP is read as em-pee, so the first sound is the vowel e and the article is an. The abbreviation decides by "
         "sound, not by the letter M. Check: \"an MP from our district\" begins with the em sound.",
         "MP ক em-pee বুলি পঢ়া হয়, গতিকে প্ৰথম ধ্বনি স্বৰ e আৰু আৰ্টিকল an। চমু ৰূপে M আখৰেৰে নহয়, ধ্বনিৰে নিৰ্ণয় "
         "কৰে। পৰীক্ষা: \"an MP from our district\" ৰ আৰম্ভণি em ধ্বনি।"),
    15: ("FBI is read as ef-bee-eye, so the first sound is the vowel e and the article is an. F is a consonant letter "
         "with a vowel name. Check: say \"an FBI agent\" and hear the ef sound after the article.",
         "FBI ক ef-bee-eye বুলি পঢ়া হয়, গতিকে প্ৰথম ধ্বনি স্বৰ e আৰু আৰ্টিকল an। F ব্যঞ্জন আখৰ কিন্তু তাৰ নাম "
         "স্বৰেৰে আৰম্ভ হয়। পৰীক্ষা: \"an FBI agent\" ত আৰ্টিকলৰ পিছত ef ধ্বনি শুনা যায়।"),
    16: ("UFO is usually spoken as yoo-ef-oh, so the first sound is the consonant y and the article is a. Read letter "
         "by letter it would take an, which is why the sound matters. Check: \"a UFO\" keeps the yoo sound.",
         "UFO ক সাধাৰণতে yoo-ef-oh বুলি উচ্চাৰণ কৰে, গতিকে প্ৰথম ধ্বনি ব্যঞ্জন y আৰু আৰ্টিকল a। আখৰে আখৰে পঢ়িলে an "
         "লাগিলহেঁতেন, সেয়ে ধ্বনিয়েই গুৰুত্বপূৰ্ণ। পৰীক্ষা: \"a UFO\" ত yoo ধ্বনি থাকে।"),
    17: ("Uncle begins with the short vowel u, as in un-, so the article is an. This u is a true vowel sound, unlike "
         "the yoo of university. Check: \"an uncle of mine\" flows with no consonant between article and noun.",
         "Uncle ৰ আৰম্ভণি চুটি স্বৰ u, গতিকে আৰ্টিকল an। এই u প্ৰকৃত স্বৰধ্বনি, university ৰ yoo ৰ দৰে নহয়। পৰীক্ষা: "
         "\"an uncle of mine\" ত আৰ্টিকল আৰু নামৰ মাজত ব্যঞ্জন নাই।"),
    18: ("X-ray is read as ex-ray, so the first sound is the vowel e and the article is an. The letter X has a vowel "
         "name. Check: say \"an X-ray of my chest\" and the ex sound follows the article naturally.",
         "X-ray ক ex-ray বুলি পঢ়া হয়, গতিকে প্ৰথম ধ্বনি স্বৰ e আৰু আৰ্টিকল an। X আখৰৰ নাম স্বৰেৰে আৰম্ভ হয়। "
         "পৰীক্ষা: \"an X-ray of my chest\" ত আৰ্টিকলৰ পিছত ex ধ্বনি স্বাভাৱিকভাৱে আহে।"),
    19: ("The phrase is the fixed expression an only child, where only begins with the vowel o, so the article is an. "
         "The meaning is a child with no brothers or sisters. Check: \"an only child\" is the standard form in every "
         "dictionary.",
         "এই বাক্যাংশই স্থিৰ প্ৰবাদ an only child, যত only ৰ আৰম্ভণি স্বৰ o, গতিকে আৰ্টিকল an। অৰ্থ এজন ভাই-ভনীহীন "
         "সন্তান। পৰীক্ষা: \"an only child\" অভিধানত থকা মান্য ৰূপ।"),
    20: ("Apple begins with the vowel sound a, so the article is an. A would put a consonant article before a vowel "
         "sound. Check: read \"an apple in the morning\" and the article blends into the noun.",
         "Apple ৰ আৰম্ভণি স্বৰধ্বনি a, গতিকে আৰ্টিকল an। a লগালে স্বৰধ্বনিৰ আগত ব্যঞ্জন আৰ্টিকল পৰে। পৰীক্ষা: \"an "
         "apple in the morning\" পঢ়ক, আৰ্টিকল নামৰ লগত মিলি যায়।"),
    21: ("Orange begins with the vowel sound o, so the article is an. This is the plain vowel-letter case with nothing "
         "to mislead. Check: say \"an orange\" and hear the single consonant n joining the vowel.",
         "Orange ৰ আৰম্ভণি স্বৰধ্বনি o, গতিকে আৰ্টিকল an। এইটো সৰল স্বৰ আখৰৰ উদাহৰণ, বিভ্ৰান্তি নাই। পৰীক্ষা: \"an "
         "orange\" উচ্চাৰণ কৰক, এটাই ব্যঞ্জন n স্বৰৰ লগত মিলে।"),
    22: ("Boy begins with the consonant sound b, so the article is a. An would be wrong before a consonant sound. "
         "Check: read \"a boy of ten years\" and note the clear consonant after the article.",
         "Boy ৰ আৰম্ভণি ব্যঞ্জন ধ্বনি b, গতিকে আৰ্টিকল a। ব্যঞ্জন ধ্বনিৰ আগত an ভুল হ'ব। পৰীক্ষা: \"a boy of ten "
         "years\" পঢ়ক, আৰ্টিকলৰ পিছত স্পষ্ট ব্যঞ্জন আছে।"),
    23: ("Horse begins with the spoken consonant h, so the article is a. This h is pronounced, unlike the h of hour. "
         "Check: say \"a horse\" and hear the h clearly after the article.",
         "Horse ৰ উচ্চাৰিত ব্যঞ্জন h ৰে আৰম্ভণি, গতিকে আৰ্টিকল a। এই h উচ্চাৰিত, hour ৰ h ৰ দৰে নহয়। পৰীক্ষা: \"a "
         "horse\" উচ্চাৰণ কৰক, আৰ্টিকলৰ পিছত h স্পষ্ট।"),
    24: ("Historical begins with the spoken h, so the article is a. Only a small group of words keep a silent h. "
         "Check: read \"a historical event\" and the h is heard, which rules out an.",
         "Historical ৰ উচ্চাৰিত h ৰে আৰম্ভণি, গতিকে আৰ্টিকল a। অলপ শব্দতহে h নীম থাকে। পৰীক্ষা: \"a historical "
         "event\" পঢ়ক, h শুনা যায়, সেয়ে an অসম্ভৱ।"),
    25: ("The dog has already been mentioned as a dog, so the second mention takes the definite article the. A would "
         "start a new unknown dog. Check: read both sentences together and the second the points back to the first "
         "noun.",
         "Dog ইতিমধ্যে প্ৰথম বাক্যত উল্লেখ হৈছে, গতিকে দ্বিতীয়বাৰ উল্লেখত নিৰ্দিষ্ট আৰ্টিকল the পৰে। a লগালে নতুন "
         "অজ্ঞাত কুকুৰ বুজায়। পৰীক্ষা: দুয়ো বাক্য একেলগে পঢ়ক, দ্বিতীয় the য়ে প্ৰথম নামলৈ দেখায়।"),
    26: ("The sun is one of a kind, and a unique object takes the definite article. There is no second sun for a to "
         "refer to. Check: \"the sun rises in the east\" names the only sun we have.",
         "সূৰ্য একমাত্ৰ, আৰু একমাত্ৰ বস্তুৱে নিৰ্দিষ্ট আৰ্টিকল লয়। a য়ে দেখাবলৈ দ্বিতীয় সূৰ্য নাই। পৰীক্ষা: \"the sun "
         "rises in the east\" এ আমাৰ একমাত্ৰ সূৰ্যকে কয়।"),
    27: ("Best is a superlative, and a superlative takes the definite article because only one student can be best. A "
         "or an would leave the comparison open. Check: \"the best student in the class\" points to a single person.",
         "Best হ'ল উচ্চতম ৰূপ, আৰু উচ্চতম ৰূপে নিৰ্দিষ্ট আৰ্টিকল লয়, কাৰণ এজনেই শ্ৰেষ্ঠ হ'ব পাৰে। a বা an লগালে "
         "তুলনা খোলা থাকে। পৰীক্ষা: \"the best student in the class\" এ এজনকে দেখায়।"),
    28: ("First is an ordinal, and ordinals take the definite article because the order fixes one member. A would mean "
         "any one of several firsts. Check: \"the first to arrive\" names the single earliest person.",
         "First হ'ল ক্ৰমবাচক, আৰু ক্ৰমবাচকে নিৰ্দিষ্ট আৰ্টিকল লয়, কাৰণ ক্ৰমে এজনকে নিৰ্ধাৰণ কৰে। a লগালে কেইবাজনো "
         "প্ৰথমৰ এজন বুজায়। পৰীক্ষা: \"the first to arrive\" এ আটাইতকৈ আগত অহা এজনকে কয়।"),
    29: ("The moon is unique in our sky, so it takes the definite article. There is no other moon for an indefinite "
         "article to point at. Check: \"the moon is bright tonight\" refers to the one moon we see.",
         "আমাৰ আকাশত চন্দ্ৰ একমাত্ৰ, গতিকে নিৰ্দিষ্ট আৰ্টিকল লয়। অনিৰ্দিষ্ট আৰ্টিকলে দেখাবলৈ আন চন্দ্ৰ নাই। পৰীক্ষা: "
         "\"the moon is bright tonight\" এ আমি দেখা একমাত্ৰ চন্দ্ৰকে বুজায়।"),
    30: ("Rivers take the definite article before their names, so the Ganga is correct. Names of rivers, seas and "
         "ranges behave this way. Check: \"the Ganga is a holy river\" keeps the before the proper name.",
         "নদীৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকল পৰে, গতিকে the Ganga শুদ্ধ। নদী, সাগৰ আৰু পৰ্বতমালাৰ নামে এনেকুৱা আচৰণ "
         "কৰে। পৰীক্ষা: \"the Ganga is a holy river\" ত নামৰ আগত the থাকে।"),
    31: ("Musical instruments take the definite article when someone plays them, so it is play the guitar. The "
         "instrument is a known, specific one. Check: \"I play the guitar\" matches the standard pattern for "
         "instruments.",
         "কোনোৱে বজোৱা বাদ্যযন্ত্ৰই নিৰ্দিষ্ট আৰ্টিকল লয়, গতিকে play the guitar হয়। যন্ত্ৰটো নিৰ্দিষ্ট। পৰীক্ষা: \"I "
         "play the guitar\" এ বাদ্যযন্ত্ৰৰ মান্য আৰ্হি মানে।"),
    32: ("Mountain ranges take the definite article, so the Himalayas is right. A single peak would take no article. "
         "Check: \"the Himalayas are in the north\" keeps the before the range name.",
         "পৰ্বতমালাৰ নামে নিৰ্দিষ্ট আৰ্টিকল লয়, গতিকে the Himalayas শুদ্ধ। অকলশৰীয়া শৃংগই আৰ্টিকল নলয়। পৰীক্ষা: "
         "\"the Himalayas are in the north\" ত পৰ্বতমালাৰ নামৰ আগত the আছে।"),
    33: ("Richest is a superlative, so the definite article is required. The comparison picks out one man from the "
         "town. Check: \"the richest man in town\" points to a single person, as a superlative must.",
         "Richest উচ্চতম ৰূপ, গতিকে নিৰ্দিষ্ট আৰ্টিকল লাগে। তুলনাই চহৰৰ পৰা এজনকে বাছি লয়। পৰীক্ষা: \"the richest "
         "man in town\" এ এজনকে দেখায়, উচ্চতম ৰূপে যেনেকৈ লাগে।"),
    34: ("The earth is unique, so it takes the definite article like the sun and the moon. There is only one earth to "
         "speak of. Check: \"the earth is round\" names that single body.",
         "পৃথিৱী একমাত্ৰ, গতিকে সূৰ্য আৰু চন্দ্ৰৰ দৰেই নিৰ্দিষ্ট আৰ্টিকল লয়। ক'বলৈ এটাই পৃথিৱী আছে। পৰীক্ষা: \"the "
         "earth is round\" এ সেই এটাই গ্ৰহকে কয়।"),
    35: ("Bays and seas take the definite article with their names, so the Bay of Bengal is correct. The name is a "
         "fixed geographical phrase. Check: \"the Bay of Bengal is to the east\" keeps the before the name.",
         "উপসাগৰ আৰু সাগৰৰ নামে নিৰ্দিষ্ট আৰ্টিকল লয়, গতিকে the Bay of Bengal শুদ্ধ। নামটো স্থিৰ ভৌগোলিক "
         "বাক্যাংশ। পৰীক্ষা: \"the Bay of Bengal is to the east\" ত নামৰ আগত the আছে।"),
    36: ("An adjective used as a class of people takes the definite article, so the poor means poor people in general. "
         "The rich, the old and the young follow the same pattern. Check: \"help the poor\" speaks of a whole group.",
         "শ্ৰেণী বুজোৱা বিশেষণে নিৰ্দিষ্ট আৰ্টিকল লয়, গতিকে the poor মানে সাধাৰণতে দুখীয়া মানুহ। the rich, the old, "
         "the young একেই আৰ্হি। পৰীক্ষা: \"help the poor\" এ গোটেই শ্ৰেণীক কয়।"),
    37: ("The comparative correlative the more, the merrier uses the twice, once before each comparative. Dropping "
         "either the breaks the fixed pattern. Check: both halves of \"the more, the merrier\" carry the.",
         "তুলনামূলক সহসম্বন্ধী the more, the merrier ত the দুবাৰ লাগে, প্ৰতিটো তুলনামূলক ৰূপৰ আগত এবাৰ। যিকোনো এটা "
         "বাদ দিলে আৰ্হি ভাঙে। পৰীক্ষা: \"the more, the merrier\" ৰ দুয়ো অংশতে the আছে।"),
    38: ("When two things are compared, the comparative takes the definite article, so the better of the two is right. "
         "Better alone would leave the pair unstated. Check: \"the better of the two\" fixes the comparison to two "
         "people.",
         "দুটা বস্তু তুলনা কৰিলে তুলনামূলক ৰূপে নিৰ্দিষ্ট আৰ্টিকল লয়, গতিকে the better of the two শুদ্ধ। অকল better "
         "লগালে যোৰটো অনিৰ্দিষ্ট থাকে। পৰীক্ষা: \"the better of the two\" এ তুলনা দুজনলৈ বান্ধে।"),
    39: ("Go to school means attend school for study, so the noun is used for its purpose and takes no article. Go to "
         "the school would mean the building. Check: \"He goes to school every day\" describes a pupil's routine.",
         "Go to school মানে পঢ়িবলৈ স্কুললৈ যোৱা, গতিকে নামটো তাৰ উদ্দেশ্যত ব্যৱহৃত আৰু আৰ্টিকল নালাগে। go to the "
         "school মানে ঘৰটো। পৰীক্ষা: \"He goes to school every day\" এ ছাত্ৰৰ নিত্যকৰ্ম কয়।"),
    40: ("Meals take no article, so have breakfast is correct. The meal is a routine event, not a countable object "
         "here. Check: \"I had breakfast at 8 o'clock\" names the meal without any article.",
         "ভোজনৰ নামে আৰ্টিকল নলয়, গতিকে have breakfast শুদ্ধ। ইয়াত ভোজন নিত্যৰ ঘটনা, গণনাযোগ্য বস্তু নহয়। পৰীক্ষা: "
         "\"I had breakfast at 8 o'clock\" ত কোনো আৰ্টিকল নাই।"),
    41: ("Languages take no article, so speak French is correct. English, Assamese and Hindi follow the same rule. "
         "Check: \"She speaks French\" needs nothing before the language name.",
         "ভাষাৰ নামে আৰ্টিকল নলয়, গতিকে speak French শুদ্ধ। English, Assamese, Hindi একেই নিয়ম। পৰীক্ষা: \"She speaks "
         "French\" ত ভাষাৰ নামৰ আগত একো নালাগে।"),
    42: ("Games take no article, so play cricket is correct. The game is named as an activity, not as an object. "
         "Check: \"He plays cricket\" matches the pattern of play football and play chess.",
         "খেলৰ নামে আৰ্টিকল নলয়, গতিকে play cricket শুদ্ধ। খেলটো কাৰ্য হিচাপে কয়, বস্তু হিচাপে নহয়। পৰীক্ষা: \"He "
         "plays cricket\" এ play football, play chess ৰ আৰ্হি মানে।"),
    43: ("Honesty is an abstract noun, and abstract nouns in a general sense take no article. A or the would make it "
         "particular. Check: \"Honesty is the best policy\" speaks of honesty in general.",
         "Honesty গুণবাচক নাম, আৰু সাধাৰণ অৰ্থত গুণবাচক নামে আৰ্টিকল নলয়। a বা the লগালে বিশেষ হৈ যায়। পৰীক্ষা: "
         "\"Honesty is the best policy\" এ সাধাৰণ অৰ্থত সততাক কয়।"),
    44: ("In bed means resting or sleeping, so the noun is used for its purpose and takes no article. In the bed would "
         "point at a piece of furniture. Check: \"The child is in bed\" describes a state, not a place.",
         "In bed মানে জিৰণি বা টোপনি, গতিকে নামটো উদ্দেশ্যত ব্যৱহৃত আৰু আৰ্টিকল নালাগে। in the bed এ আসবাবটো "
         "দেখায়। পৰীক্ষা: \"The child is in bed\" এ অৱস্থা কয়, ঠাই নহয়।"),
    45: ("Diseases take no article in this pattern, so suffering from malaria is correct. The illness is named in "
         "general, not as a particular attack. Check: \"He is suffering from malaria\" has no article before the "
         "disease.",
         "এই আৰ্হিত ৰোগৰ নামে আৰ্টিকল নলয়, গতিকে suffering from malaria শুদ্ধ। ৰোগটো সাধাৰণভাৱে কয়। পৰীক্ষা: \"He "
         "is suffering from malaria\" ত ৰোগৰ আগত আৰ্টিকল নাই।"),
    46: ("By bus names a means of transport, and such phrases take no article. By the bus would point at one vehicle. "
         "Check: \"He went home by bus\" follows by train, by car and by air.",
         "By bus এ যাতায়াতৰ মাধ্যম কয়, এনে বাক্যাংশত আৰ্টিকল নপৰে। by the bus এ এখনে গাড়ী দেখায়। পৰীক্ষা: \"He "
         "went home by bus\" এ by train, by car, by air ৰ আৰ্হি মানে।"),
    47: ("A plural day name used for a regular habit takes no article, so on Sundays is correct. On the Sundays would "
         "point at particular Sundays. Check: \"We go to the temple on Sundays\" describes a weekly routine.",
         "নিত্য অভ্যাসৰ বাবে ব্যৱহৃত বহুবচন দিনৰ নামে আৰ্টিকল নলয়, গতিকে on Sundays শুদ্ধ। on the Sundays এ "
         "নিৰ্দিষ্ট দেওবাৰবোৰ দেখায়। পৰীক্ষা: \"We go to the temple on Sundays\" এ সাপ্তাহিক নিত্যকৰ্ম কয়।"),
    48: ("Music is an abstract noun used in general, so it takes no article. The music would point at a particular "
         "piece. Check: \"He likes music\" speaks of music as a whole.",
         "Music গুণবাচক নাম, সাধাৰণ অৰ্থত ব্যৱহৃত, গতিকে আৰ্টিকল নলয়। the music এ নিৰ্দিষ্ট সুৰ দেখায়। পৰীক্ষা: "
         "\"He likes music\" এ গোটেই সংগীতক কয়।"),
    49: ("Football is a game, and games take no article in play football. The game is an activity here. Check: \"Let's "
         "play football\" matches the pattern of play cricket and play hockey.",
         "Football খেল, আৰু play football ত খেলৰ নামে আৰ্টিকল নলয়। ইয়াত খেলটো কাৰ্য। পৰীক্ষা: \"Let's play "
         "football\" এ play cricket, play hockey ৰ আৰ্হি মানে।"),
    50: ("Go to work means go to one's job, so the noun is used for its purpose and takes no article. Go to the work "
         "would mean a particular task. Check: \"He goes to work by train\" describes a daily routine.",
         "Go to work মানে কামলৈ যোৱা, গতিকে নামটো উদ্দেশ্যত ব্যৱহৃত আৰু আৰ্টিকল নালাগে। go to the work এ "
         "নিৰ্দিষ্ট কাম দেখায়। পৰীক্ষা: \"He goes to work by train\" এ দৈনিক নিত্যকৰ্ম কয়।"),
    51: ("School subjects take no article, so good at mathematics is correct. The subject is named as a field of "
         "study. Check: \"He is good at mathematics\" matches good at physics and good at English.",
         "বিষয়ৰ নামে আৰ্টিকল নলয়, গতিকে good at mathematics শুদ্ধ। বিষয়টো অধ্যয়নৰ ক্ষেত্ৰ হিচাপে কয়। পৰীক্ষা: \"He "
         "is good at mathematics\" এ good at physics, good at English ৰ আৰ্হি মানে।"),
    52: ("A proper name such as Assam University takes no article, because the name itself is already definite. The "
         "would be wrong before it. Check: \"He studies at Assam University\" needs nothing before the name.",
         "Assam University ৰ দৰে নিজনামে আৰ্টিকল নলয়, কাৰণ নামটোৱেই নিৰ্দিষ্ট। তাৰ আগত the ভুল। পৰীক্ষা: \"He studies "
         "at Assam University\" ত নামৰ আগত একো নালাগে।"),
    53: ("The phrase a day means per day, a rate rather than a single day, so the indefinite article is used. Five "
         "hundred rupees a day is the standard form. Check: \"He earns 500 rupees a day\" reads as a daily rate.",
         "a day মানে প্ৰতিদিনে, এদিন নহয় হাৰ, গতিকে অনিৰ্দিষ্ট আৰ্টিকল ব্যৱহাৰ হয়। five hundred rupees a day মান্য "
         "ৰূপ। পৰীক্ষা: \"He earns 500 rupees a day\" এ দৈনিক হাৰ কয়।"),
    54: ("Twice a day means twice in each day, so the indefinite article carries the per sense. The definite article "
         "would point at one known day. Check: \"Take this medicine twice a day\" is the standard medical phrase.",
         "Twice a day মানে দিনে দুবাৰ, গতিকে অনিৰ্দিষ্ট আৰ্টিকলে প্ৰতি ৰ অৰ্থ কঢ়িয়ায়। নিৰ্দিষ্ট আৰ্টিকলে এটা "
         "জনা দিন দেখায়। পৰীক্ষা: \"Take this medicine twice a day\" মান্য চিকিৎসা বাক্যাংশ।"),
    55: ("An exclamation over a singular countable noun uses a or an, so what a beautiful garden is correct. The noun "
         "is one of many. Check: \"What a beautiful garden!\" keeps a before the adjective and noun.",
         "একবচন গণনাযোগ্য নামৰ আচৰিতধৰ্মী বাক্যত a বা an লগে, গতিকে what a beautiful garden শুদ্ধ। নামটো বহুতৰ "
         "এটা। পৰীক্ষা: \"What a beautiful garden!\" ত বিশেষণৰ আগত a আছে।"),
    56: ("Such a nice person follows the same pattern: such a before a singular countable noun. The article belongs "
         "after such. Check: \"Such a nice person!\" reads correctly with a in that position.",
         "Such a nice person একেই আৰ্হি: একবচন গণনাযোগ্য নামৰ আগত such a। আৰ্টিকল such ৰ পিছত আহে। পৰীক্ষা: \"Such "
         "a nice person!\" ত a ইয়াৰ ঠাইত শুদ্ধ।"),
    57: ("Only son begins with the vowel o, so the article is an, as in the fixed phrase an only son. The meaning is "
         "the single son of his father. Check: \"an only son\" is the standard form, like an only child.",
         "Only son ৰ আৰম্ভণি স্বৰ o, গতিকে আৰ্টিকল an, an only son স্থিৰ বাক্যাংশত যেনেকৈ। অৰ্থ পিতৃৰ একমাত্ৰ পুত্ৰ। "
         "পৰীক্ষা: \"an only son\" মান্য ৰূপ, an only child ৰ দৰেই।"),
    58: ("MA is read as em-ay, so the first sound is the vowel e and the article is an. Degrees read as letters follow "
         "their first letter's sound. Check: \"an MA in English\" begins with the em sound.",
         "MA ক em-ay বুলি পঢ়া হয়, গতিকে প্ৰথম ধ্বনি স্বৰ e আৰু আৰ্টিকল an। আখৰেৰে পঢ়া ডিগ্ৰীয়ে প্ৰথম আখৰৰ ধ্বনি "
         "মানি চলে। পৰীক্ষা: \"an MA in English\" ৰ আৰম্ভণি em ধ্বনি।"),
    59: ("New begins with the consonant sound n, so the article is a even though umbrella later needs an. The article "
         "follows the very next word. Check: \"a new umbrella\" keeps a before new and no article before umbrella.",
         "New ৰ আৰম্ভণি ব্যঞ্জন ধ্বনি n, গতিকে আৰ্টিকল a, পিছত umbrella ৰ বাবে an লাগিলহেঁতেন যদিও। আৰ্টিকলে পিছৰ "
         "শব্দটোকেই মানে। পৰীক্ষা: \"a new umbrella\" ত a new ৰ আগত, umbrella ৰ আগত একো নাই।"),
}
