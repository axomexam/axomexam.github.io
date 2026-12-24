"""Per-row facts for batch 914, the adre-grade-3 President, Prime Minister, Governor and Chief Minister bank (204 rows).

Each entry is the sentence that settles the row: the fact the answer rests on and why the other three choices fail. The
builder (audit/fix914.py) puts it in front of the answer.
"""

FACTS = {
    0: ('The President is the constitutional head of the Indian Union: the Constitution vests the executive power of the '
        'Union in the President under Article 53, and every order of the government is issued in the President\'s name. '
        'The Prime Minister heads the government but is not the constitutional head.',
        'ভাৰতৰ সাংবিধানিক মুৰব্বী ৰাষ্ট্ৰপতি — সংবিধানে ৫৩ নং অনুচ্ছেদৰ অধীনত সংঘৰ কাৰ্যবাহী ক্ষমতা ৰাষ্ট্ৰপতিৰ '
        'ওপৰত ন্যস্ত কৰে, আৰু চৰকাৰৰ প্ৰতিটো আদেশ ৰাষ্ট্ৰপতিৰ নামেৰে ওলায়।'),
    1: ('The President is called the first citizen of India: the office stands at the top of the order of precedence, '
        'above the Vice President, the Prime Minister and the Chief Justice, so the President is the first citizen of '
        'the republic.',
        'ৰাষ্ট্ৰপতিক ভাৰতৰ প্ৰথম নাগৰিক বোলা হয় — তেওঁৰ পদ অগ্ৰাধিকাৰ ক্ৰমৰ আটাইতকৈ ওপৰত, উপৰাষ্ট্ৰপতি, '
        'প্ৰধানমন্ত্ৰী আৰু প্ৰধান ন্যায়াধীশৰ ওপৰত।'),
    2: ('Article 52 provides that there shall be a President of India: the article creates the office, and Articles 53 to '
        '62 lay down the executive power, the election, the term, the qualifications and the removal of the President.',
        '৫২ নং অনুচ্ছেদই ব্যৱস্থা কৰে যে ভাৰতৰ এজন ৰাষ্ট্ৰপতি থাকিব — অনুচ্ছেদই পদটো সৃষ্টি কৰে, আৰু ৫৩ ৰ পৰা ৬২ '
        'নং অনুচ্ছেদই কাৰ্যবাহী ক্ষমতা, নিৰ্বাচন, কাৰ্যকাল, অৰ্হতা আৰু অপসাৰণ নিৰ্ধাৰণ কৰে।'),
    3: ('The executive power of the Union is vested in the President: Article 53 says the executive power of the Union '
        'shall be vested in the President and exercised by him directly or through officers subordinate to him, in '
        'accordance with the Constitution.',
        'সংঘৰ কাৰ্যবাহী ক্ষমতা ৰাষ্ট্ৰপতিৰ ওপৰত ন্যস্ত — ৫৩ নং অনুচ্ছেদই কয় যে সংঘৰ কাৰ্যবাহী ক্ষমতা ৰাষ্ট্ৰপতিৰ '
        'হাতত থাকিব আৰু তেওঁ পোনপটীয়াকৈ বা অধীনস্থ বিষয়াৰ জৰিয়তে সংবিধান অনুসৰি ব্যৱহাৰ কৰিব।'),
    4: ('The President of India is elected by an electoral college: the college is made up of the elected members of '
        'both Houses of Parliament and the elected members of the Legislative Assemblies of the states, and it is not '
        'the people voting directly.',
        'ভাৰতৰ ৰাষ্ট্ৰপতিক নিৰ্বাচক মণ্ডলীয়ে নিৰ্বাচন কৰে — মণ্ডলীত সংসদৰ দুয়ো সদনৰ নিৰ্বাচিত সদস্য আৰু ৰাজ্যৰ '
        'বিধানসভাৰ নিৰ্বাচিত সদস্য থাকে, জনসাধাৰণে প্ৰত্যক্ষভাৱে ভোট নিদিয়ে।'),
    5: ('The electoral college for the election of the President is formed by the elected MPs and the elected MLAs of '
        'the states: Article 54 says the elected members of both Houses and the elected members of the state Legislative '
        'Assemblies take part. Nominated members and MLCs do not vote.',
        'ৰাষ্ট্ৰপতি নিৰ্বাচনৰ নিৰ্বাচক মণ্ডলী নিৰ্বাচিত সাংসদ আৰু ৰাজ্যৰ নিৰ্বাচিত বিধায়কসকলৰে গঠিত — ৫৪ নং '
        'অনুচ্ছেদই কয় যে দুয়ো সদনৰ নিৰ্বাচিত সদস্য আৰু ৰাজ্য বিধানসভাৰ নিৰ্বাচিত সদস্যই ভাগ লয়।'),
    6: ('Article 54 deals with the election of the President: the article says the President shall be elected by the '
        'members of an electoral college consisting of the elected members of both Houses of Parliament and the elected '
        'members of the Legislative Assemblies of the states.',
        '৫৪ নং অনুচ্ছেদ ৰাষ্ট্ৰপতিৰ নিৰ্বাচনৰ সৈতে জড়িত — অনুচ্ছেদই কয় যে সংসদৰ দুয়ো সদনৰ নিৰ্বাচিত সদস্য আৰু '
        'ৰাজ্যৰ বিধানসভাৰ নিৰ্বাচিত সদস্যৰে গঠিত নিৰ্বাচক মণ্ডলীয়ে ৰাষ্ট্ৰপতিক নিৰ্বাচন কৰিব।'),
    7: ('The election of the President is held in accordance with the system of proportional representation by means of '
        'the single transferable vote: Article 55 requires that method, with secret ballot, so that the vote of every '
        'legislator is counted by value and transferred to the next preference.',
        'ৰাষ্ট্ৰপতিৰ নিৰ্বাচন একক হস্তান্তৰযোগ্য ভোটৰ জৰিয়তে আনুপাতিক প্ৰতিনিধিত্বৰ পদ্ধতি অনুসৰি হয় — ৫৫ নং '
        'অনুচ্ছেদই গোপন ভোটেৰে সেই পদ্ধতি বিচাৰে।'),
    8: ('The term of office of the President of India is five years: Article 56 says the President shall hold office for '
        'a term of five years from the date on which he enters upon his office, and he may be re-elected any number of '
        'times.',
        'ভাৰতৰ ৰাষ্ট্ৰপতিৰ কাৰ্যকাল পাঁচ বছৰ — ৫৬ নং অনুচ্ছেদই কয় যে ৰাষ্ট্ৰপতিয়ে কাৰ্যভাৰ গ্ৰহণৰ তাৰিখৰ পৰা পাঁচ '
        'বছৰ পদত থাকিব, আৰু যিকোনো সংখ্যকবাৰ পুনৰ নিৰ্বাচিত হ\'ব পাৰে।'),
    9: ('Article 56 provides that the President shall hold office for five years: the article fixes the term and also '
        'lists the ways the office ends — resignation to the Vice President, removal by impeachment or death.',
        '৫৬ নং অনুচ্ছেদই ব্যৱস্থা কৰে যে ৰাষ্ট্ৰপতি পাঁচ বছৰ পদত থাকিব — অনুচ্ছেদই কাৰ্যকাল নিৰ্ধাৰণ কৰে আৰু '
        'উপৰাষ্ট্ৰপতিক লিখি দিয়া পদত্যাগ, অভিশংসনেৰে অপসাৰণ বা মৃত্যুকে ধৰি পদ শেষ হোৱাৰ উপায়বোৰো কয়।'),
    10: ('Article 58 deals with the qualifications for election as President: the candidate must be a citizen of India, '
        'must have completed thirty-five years of age, and must be qualified for election as a member of the House of '
        'the People.',
        '৫৮ নং অনুচ্ছেদ ৰাষ্ট্ৰপতি হিচাপে নিৰ্বাচনৰ অৰ্হতাৰ সৈতে জড়িত — প্ৰাৰ্থী ভাৰতৰ নাগৰিক হ\'ব লাগে, বয়স '
        'পঁয়ত্ৰিশ বছৰ পূৰ হ\'ব লাগে, আৰু লোকসভাৰ সদস্য হিচাপে নিৰ্বাচিত হোৱাৰ অৰ্হতা থাকিব লাগে।'),
    11: ('The minimum age to become the President of India is 35 years: Article 58 fixes thirty-five as the age, the '
        'same as for a member of the Lok Sabha, and the candidate must also be qualified for election to that House.',
        'ভাৰতৰ ৰাষ্ট্ৰপতি হ\'বলৈ ন্যূনতম বয়স ৩৫ বছৰ — ৫৮ নং অনুচ্ছেদই পঁয়ত্ৰিশ বছৰ নিৰ্ধাৰণ কৰে, লোকসভাৰ সদস্যৰ '
        'বাবে যিমান, আৰু প্ৰাৰ্থী সেই সদনলৈ নিৰ্বাচিত হোৱাৰ অৰ্হতাও থাকিব লাগে।'),
    12: ('Article 61 provides for the impeachment of the President: the article lays down the procedure — a charge '
        'preferred by either House, a fourteen-day notice, and a resolution passed by a two-thirds majority of the total '
        'membership of each House.',
        '৬১ নং অনুচ্ছেদই ৰাষ্ট্ৰপতিৰ অভিশংসনৰ ব্যৱস্থা কৰে — অনুচ্ছেদই পদ্ধতি নিৰ্ধাৰণ কৰে: যিকোনো সদনে অভিযোগ '
        'উত্থাপন, চৈধ্য দিনৰ জাননী, আৰু প্ৰতিখন সদনৰ মুঠ সদস্যৰ তিনি-দুই অংশ সংখ্যাগৰিষ্ঠতাৰে গৃহীত প্ৰস্তাৱ।'),
    13: ('The President can be impeached for violation of the Constitution: Article 61 allows removal on that one ground '
        'only, and the charge must be proved in both Houses by a two-thirds majority, so a policy disagreement is not a '
        'ground.',
        'সংবিধান উলংঘাৰ বাবে ৰাষ্ট্ৰপতিক অভিশংসন কৰিব পাৰি — ৬১ নং অনুচ্ছেদই কেৱল সেই এটা কাৰণতে অপসাৰণৰ অনুমতি '
        'দিয়ে, আৰু অভিযোগ দুয়ো সদনত তিনি-দুই অংশ সংখ্যাগৰিষ্ঠতাৰে প্ৰমাণিত হ\'ব লাগে।'),
    14: ('Article 60 provides for the oath of the President: the article prescribes the form in which the Chief Justice '
        'of India, or in his absence the senior-most judge of the Supreme Court, administers the oath to the '
        'President-elect.',
        '৬০ নং অনুচ্ছেদই ৰাষ্ট্ৰপতিৰ শপতৰ ব্যৱস্থা কৰে — অনুচ্ছেদই সেই ৰূপ নিৰ্ধাৰণ কৰে য\'ত ভাৰতৰ প্ৰধান ন্যায়াধীশে, '
        'তেওঁৰ অনুপস্থিতিত উচ্চতম ন্যায়ালয়ৰ জ্যেষ্ঠতম ন্যায়াধীশে নতুন ৰাষ্ট্ৰপতিক শপত দিয়ে।'),
    15: ('The Chief Justice of India administers the oath of office to the President: Article 60 provides that the Chief '
        'Justice, or in his absence the senior-most judge of the Supreme Court available, administers the oath before '
        'the President enters upon office.',
        'ভাৰতৰ প্ৰধান ন্যায়াধীশে ৰাষ্ট্ৰপতিক কাৰ্যভাৰৰ শপত দিয়ে — ৬০ নং অনুচ্ছেদই কয় যে প্ৰধান ন্যায়াধীশে, তেওঁৰ '
        'অনুপস্থিতিত উচ্চতম ন্যায়ালয়ৰ জ্যেষ্ঠতম ন্যায়াধীশে কাৰ্যভাৰ লোৱাৰ আগতে শপত দিয়ে।'),
    16: ('Article 72 deals with the pardoning power of the President: the President may grant pardon, reprieve, respite '
        'or remission of punishment, or suspend, remit or commute a sentence, in all cases of court martial, offences '
        'against Union laws and death sentences.',
        '৭২ নং অনুচ্ছেদ ৰাষ্ট্ৰপতিৰ ক্ষমা প্ৰদানৰ ক্ষমতাৰ সৈতে জড়িত — ৰাষ্ট্ৰপতিয়ে ক্ষমা, অৱকাশ, বিৰতি বা '
        'দণ্ড লাঘৱ কৰিব পাৰে, বা দণ্ড স্থগিত, মাৰ্জনা বা পৰিৱৰ্তন কৰিব পাৰে।'),
    17: ('Article 74 provides that the Council of Ministers shall aid and advise the President: the article says there '
        'shall be a Council of Ministers with the Prime Minister at the head to aid and advise the President, who shall '
        'act in accordance with that advice.',
        '৭৪ নং অনুচ্ছেদই ব্যৱস্থা কৰে যে মন্ত্ৰী পৰিষদে ৰাষ্ট্ৰপতিক সহায় আৰু পৰামৰ্শ দিব — অনুচ্ছেদই কয় যে '
        'প্ৰধানমন্ত্ৰীৰ নেতৃত্বত মন্ত্ৰী পৰিষদ থাকিব, আৰু ৰাষ্ট্ৰপতিয়ে সেই পৰামৰ্শ অনুসৰি কাম কৰিব।'),
    18: ('The advice tendered by the Council of Ministers to the President is binding: after the 42nd and 44th '
        'Amendments the President must act on the advice, and may return it only once for reconsideration, after which '
        'the advice is binding again.',
        'মন্ত্ৰী পৰিষদে ৰাষ্ট্ৰপতিক দিয়া পৰামৰ্শ বাধ্যতামূলক — ৪২ আৰু ৪৪ সংখ্যক সংশোধনীৰ পিছত ৰাষ্ট্ৰপতিয়ে সেই '
        'পৰামৰ্শ অনুসৰি কাম কৰিব লাগে, আৰু এবাৰহে পুনৰ্বিচাৰৰ বাবে ঘূৰাই দিব পাৰে।'),
    19: ('Article 75 deals with the appointment of the Prime Minister: the article says the Prime Minister shall be '
        'appointed by the President, and the other Ministers shall be appointed by the President on the advice of the '
        'Prime Minister.',
        '৭৫ নং অনুচ্ছেদ প্ৰধানমন্ত্ৰী নিয়োগৰ সৈতে জড়িত — অনুচ্ছেদই কয় যে ৰাষ্ট্ৰপতিয়ে প্ৰধানমন্ত্ৰীক নিয়োগ কৰিব, '
        'আৰু প্ৰধানমন্ত্ৰীৰ পৰামৰ্শত অন্য মন্ত্ৰীসকলক নিয়োগ কৰিব।'),
    20: ('The President appoints the Prime Minister of India: Article 75(1) gives the President that power, and the '
        'President normally appoints the leader of the party or coalition that commands a majority in the Lok Sabha.',
        'ভাৰতৰ প্ৰধানমন্ত্ৰীক ৰাষ্ট্ৰপতিয়ে নিয়োগ কৰে — ৭৫(১) নং অনুচ্ছেদই ৰাষ্ট্ৰপতিক সেই ক্ষমতা দিয়ে, আৰু '
        'ৰাষ্ট্ৰপতিয়ে সাধাৰণতে লোকসভাত সংখ্যাগৰিষ্ঠতা থকা দল বা মিত্ৰজোঁটৰ নেতাক নিয়োগ কৰে।'),
    21: ('The Prime Minister is normally the leader of the majority party in the Lok Sabha: the President appoints the '
        'person who can command the confidence of the House, so in practice the leader of the majority party or '
        'coalition becomes Prime Minister.',
        'প্ৰধানমন্ত্ৰী সাধাৰণতে লোকসভাৰ সংখ্যাগৰিষ্ঠ দলৰ নেতা — ৰাষ্ট্ৰপতিয়ে সদনৰ বিশ্বাস লাভ কৰিব পৰা ব্যক্তিক '
        'নিয়োগ কৰে, গতিকে বাস্তৱত সংখ্যাগৰিষ্ঠ দল বা মিত্ৰজোঁটৰ নেতাই প্ৰধানমন্ত্ৰী হয়।'),
    22: ('The Prime Minister is the head of the Union Council of Ministers: Article 74 puts the Prime Minister at the '
        'head of the council, and he or she allocates portfolios, presides over cabinet meetings and coordinates the '
        'ministries.',
        'প্ৰধানমন্ত্ৰী সংঘ মন্ত্ৰী পৰিষদৰ মুৰব্বী — ৭৪ নং অনুচ্ছেদই প্ৰধানমন্ত্ৰীক পৰিষদৰ মুৰব্বী কৰে, আৰু তেওঁ '
        'বিভাগ বিতৰণ কৰে, কেবিনেট সভাত সভাপতিত্ব কৰে আৰু মন্ত্ৰালয়ৰ সমন্বয় ৰাখে।'),
    23: ('The Council of Ministers is collectively responsible to the Lok Sabha: Article 75(3) says the council holds '
        'office as long as it enjoys the confidence of the House of the People, so a defeat on a no-confidence motion '
        'ends the government.',
        'মন্ত্ৰী পৰিষদ লোকসভাৰ ওচৰত যুটীয়াভাৱে জবাবদিহি — ৭৫(৩) নং অনুচ্ছেদই কয় যে পৰিষদে লোকসভাৰ বিশ্বাস '
        'থকালৈ পদত থাকে, গতিকে অনাস্থা প্ৰস্তাৱত পৰাজয় হ\'লে চৰকাৰ শেষ হয়।'),
    24: ('The strength of the Council of Ministers shall not exceed 15 percent of the strength of the Lok Sabha: Article '
        '75(1A), inserted by the 91st Amendment, caps the council at fifteen percent of the House, so the ministry '
        'cannot be swollen beyond that.',
        'মন্ত্ৰী পৰিষদৰ সংখ্যা লোকসভাৰ সদস্য সংখ্যাৰ ১৫ শতাংশতকৈ বেছি হ\'ব নোৱাৰে — ৯১ সংখ্যক সংশোধনীয়ে সুমুৱা '
        '৭৫(১ক) নং অনুচ্ছেদই পৰিষদক সদনৰ পোন্ধৰ শতাংশত সীমাবদ্ধ কৰে।'),
    25: ('The 15 percent cap on the Council of Ministers was introduced by the 91st Amendment: the amendment of 2003 '
        'limited the council to fifteen percent of the Lok Sabha and the state councils to fifteen percent of the '
        'assembly, to stop very large ministries.',
        'মন্ত্ৰী পৰিষদৰ ১৫ শতাংশ সীমা ৯১ সংখ্যক সংশোধনীয়ে আৰম্ভ কৰিছিল — ২০০৩ চনৰ সংশোধনীয়ে পৰিষদক লোকসভাৰ '
        'পোন্ধৰ শতাংশত আৰু ৰাজ্যৰ পৰিষদক বিধানসভাৰ পোন্ধৰ শতাংশত সীমাবদ্ধ কৰিছিল।'),
    26: ('Jawaharlal Nehru was the first Prime Minister of India: he took office on 15 August 1947 and served until '
        '1964, winning three general elections, and he was also the first person to hold the office in the interim '
        'government of 1946.',
        'জৱাহৰলাল নেহৰু ভাৰতৰ প্ৰথম প্ৰধানমন্ত্ৰী — তেওঁ ১৫ আগষ্ট ১৯৪৭ত কাৰ্যভাৰ লৈ ১৯৬৪ চনলৈ কাম কৰিছিল, তিনিটা '
        'সাধাৰণ নিৰ্বাচনত জিকিছিল।'),
    27: ('Dr. Rajendra Prasad was the first President of India: he was elected in 1950 and served two full terms until '
        '1962, and before that he was the permanent Chairman of the Constituent Assembly that framed the Constitution.',
        'ড° ৰাজেন্দ্ৰ প্ৰসাদ ভাৰতৰ প্ৰথম ৰাষ্ট্ৰপতি — তেওঁ ১৯৫০ চনত নিৰ্বাচিত হৈ ১৯৬২ চনলৈ দুটা পূৰ্ণ কাৰ্যকাল '
        'কাম কৰিছিল।'),
    28: ('Pratibha Patil was the first woman President of India: she was elected in 2007 and served until 2012, and '
        'before that she was the Governor of Rajasthan. The first woman Prime Minister was Indira Gandhi.',
        'প্ৰতিভা পাটিল ভাৰতৰ প্ৰথম মহিলা ৰাষ্ট্ৰপতি — তেওঁ ২০০৭ চনত নিৰ্বাচিত হৈ ২০১২ চনলৈ কাম কৰিছিল, আৰু তাৰ '
        'আগতে ৰাজস্থানৰ ৰাজ্যপাল আছিল।'),
    29: ('Indira Gandhi was the first woman Prime Minister of India: she held the office from 1966 to 1977 and again '
        'from 1980 to 1984, and she was the daughter of Jawaharlal Nehru, the first Prime Minister.',
        'ইন্দিৰা গান্ধী ভাৰতৰ প্ৰথম মহিলা প্ৰধানমন্ত্ৰী — তেওঁ ১৯৬৬ ৰ পৰা ১৯৭৭ লৈ আৰু পুনৰ ১৯৮০ ৰ পৰা ১৯৮৪ লৈ '
        'পদত আছিল।'),
    30: ('Dr. S. Radhakrishnan was the first Vice President of India: he held the office from 1952 to 1962 and was then '
        'elected President in 1962, and he was a philosopher who taught at Oxford before entering public life.',
        'ড° এছ. ৰাধাকৃষ্ণন ভাৰতৰ প্ৰথম উপৰাষ্ট্ৰপতি — তেওঁ ১৯৫২ ৰ পৰা ১৯৬২ লৈ পদত আছিল আৰু তাৰ পিছত ১৯৬২ চনত '
        'ৰাষ্ট্ৰপতি নিৰ্বাচিত হয়।'),
    31: ('Article 63 provides that there shall be a Vice President of India: the article creates the office, and '
        'Articles 64 to 71 deal with his role as Chairman of the Rajya Sabha, his election, term, removal and the '
        'discharge of the President\'s functions.',
        '৬৩ নং অনুচ্ছেদই ব্যৱস্থা কৰে যে ভাৰতৰ এজন উপৰাষ্ট্ৰপতি থাকিব — অনুচ্ছেদই পদটো সৃষ্টি কৰে, আৰু ৬৪ ৰ পৰা '
        '৭১ নং অনুচ্ছেদই ৰাজ্যসভাৰ সভাপতি হিচাপে তেওঁৰ ভূমিকা, নিৰ্বাচন, কাৰ্যকাল আৰু অপসাৰণ নিৰ্ধাৰণ কৰে।'),
    32: ('The Vice President of India is the ex-officio Chairman of the Rajya Sabha: Article 64 makes the Vice President '
        'the Chairman of the Council of States by virtue of the office, so he presides over the Rajya Sabha without '
        'being a member of it.',
        'ভাৰতৰ উপৰাষ্ট্ৰপতি ৰাজ্যসভাৰ পদাধিকাৰী সভাপতি — ৬৪ নং অনুচ্ছেদই উপৰাষ্ট্ৰপতিক পদৰ বলতে ৰাজ্য পৰিষদৰ '
        'সভাপতি কৰে, গতিকে তেওঁ সদস্য নোহোৱাকৈয়ে ৰাজ্যসভাত সভাপতিত্ব কৰে।'),
    33: ('The Vice President is elected by the members of both Houses of Parliament: Article 66 provides an electoral '
        'college of the elected and nominated members of the Rajya Sabha and the Lok Sabha, so the state assemblies do '
        'not take part.',
        'উপৰাষ্ট্ৰপতিক সংসদৰ দুয়ো সদনৰ সদস্যসকলে নিৰ্বাচন কৰে — ৬৬ নং অনুচ্ছেদই ৰাজ্যসভা আৰু লোকসভাৰ নিৰ্বাচিত '
        'আৰু মনোনীত সদস্যৰ নিৰ্বাচক মণ্ডলীৰ ব্যৱস্থা কৰে, গতিকে ৰাজ্য বিধানসভাই ভাগ নলয়।'),
    34: ('The term of office of the Vice President of India is five years: Article 67 says the Vice President holds '
        'office for five years from the date of entering upon it, though he may resign earlier or be removed by a '
        'resolution of the Rajya Sabha.',
        'ভাৰতৰ উপৰাষ্ট্ৰপতিৰ কাৰ্যকাল পাঁচ বছৰ — ৬৭ নং অনুচ্ছেদই কয় যে উপৰাষ্ট্ৰপতিয়ে কাৰ্যভাৰ গ্ৰহণৰ পৰা পাঁচ '
        'বছৰ পদত থাকিব।'),
    35: ('Article 153 provides for the Governor of a State: the article says there shall be a Governor for each state, '
        'and by the 7th Amendment the same person may be appointed Governor of two or more states.',
        '১৫৩ নং অনুচ্ছেদই ৰাজ্যৰ ৰাজ্যপালৰ ব্যৱস্থা কৰে — অনুচ্ছেদই কয় যে প্ৰতিখন ৰাজ্যৰ বাবে এজন ৰাজ্যপাল থাকিব, '
        'আৰু সপ্তম সংশোধনীৰে এজন ব্যক্তিক দুই বা ততোধিক ৰাজ্যৰ ৰাজ্যপাল কৰিব পাৰি।'),
    36: ('The Governor of a State is appointed by the President: Article 155 says the Governor shall be appointed by the '
        'President by warrant under his hand and seal, and in practice the President acts on the advice of the Union '
        'government.',
        'ৰাজ্যৰ ৰাজ্যপালক ৰাষ্ট্ৰপতিয়ে নিয়োগ কৰে — ১৫৫ নং অনুচ্ছেদই কয় যে ৰাষ্ট্ৰপতিয়ে নিজৰ হস্তাক্ষৰ আৰু '
        'মোহৰেৰে ৱাৰেণ্টৰ জৰিয়তে ৰাজ্যপাল নিয়োগ কৰিব।'),
    37: ('The Governor holds office during the pleasure of the President: Article 156 says the Governor shall hold '
        'office during the pleasure of the President, which means the Union government can ask for his removal at any '
        'time without giving a reason.',
        'ৰাজ্যপাল ৰাষ্ট্ৰপতিৰ সন্তুষ্টি থকালৈ পদত থাকে — ১৫৬ নং অনুচ্ছেদই কয় যে ৰাজ্যপাল ৰাষ্ট্ৰপতিৰ সন্তুষ্টি '
        'থকালৈ পদত থাকিব, যাৰ অৰ্থ সংঘ চৰকাৰে যিকোনো সময়ত কাৰণ নিদিয়াকৈ অপসাৰণ বিচাৰিব পাৰে।'),
    38: ('The normal term of office of a Governor is five years: Article 156 says the Governor shall hold office for a '
        'term of five years from the date of entering upon office, but he holds it during the President\'s pleasure, so '
        'he may leave earlier.',
        'ৰাজ্যপালৰ সাধাৰণ কাৰ্যকাল পাঁচ বছৰ — ১৫৬ নং অনুচ্ছেদই কয় যে ৰাজ্যপালে কাৰ্যভাৰ গ্ৰহণৰ পৰা পাঁচ বছৰ পদত '
        'থাকিব, কিন্তু ৰাষ্ট্ৰপতিৰ সন্তুষ্টি থকালৈ, গতিকে আগতীয়াকৈও এৰিব পাৰে।'),
    39: ('The minimum age to become a Governor is 35 years: Article 157 requires that a person must be a citizen of '
        'India and must have completed thirty-five years of age to be appointed Governor of a state.',
        'ৰাজ্যপাল হ\'বলৈ ন্যূনতম বয়স ৩৫ বছৰ — ১৫৭ নং অনুচ্ছেদই বিচাৰে যে ব্যক্তি ভাৰতৰ নাগৰিক হ\'ব লাগে আৰু বয়স '
        'পঁয়ত্ৰিশ বছৰ পূৰ হ\'ব লাগে।'),
    40: ('The 7th Amendment allows the same person to be Governor of two or more States: the amendment of 1956 changed '
        'Article 153 so that a single Governor may be appointed for two or more states, which is how one Governor '
        'serves several north-eastern states.',
        'সপ্তম সংশোধনীয়ে এজন ব্যক্তিক দুই বা ততোধিক ৰাজ্যৰ ৰাজ্যপাল হ\'বলৈ দিয়ে — ১৯৫৬ চনৰ সংশোধনীয়ে ১৫৩ নং '
        'অনুচ্ছেদ সলনি কৰি এজন ৰাজ্যপালক দুই বা ততোধিক ৰাজ্যৰ বাবে নিয়োগৰ সুযোগ দিলে।'),
    41: ('Article 154 provides that the executive power of a State is vested in the Governor: the article says the '
        'executive power of the state shall be vested in the Governor and exercised by him directly or through '
        'officers subordinate to him.',
        '১৫৪ নং অনুচ্ছেদই ব্যৱস্থা কৰে যে ৰাজ্যৰ কাৰ্যবাহী ক্ষমতা ৰাজ্যপালৰ ওপৰত ন্যস্ত — অনুচ্ছেদই কয় যে ৰাজ্যৰ '
        'কাৰ্যবাহী ক্ষমতা ৰাজ্যপালৰ হাতত থাকিব আৰু তেওঁ পোনপটীয়াকৈ বা অধীনস্থ বিষয়াৰ জৰিয়তে ব্যৱহাৰ কৰিব।'),
    42: ('Article 164 deals with the appointment of the Chief Minister: the article says the Chief Minister shall be '
        'appointed by the Governor, and the other Ministers shall be appointed by the Governor on the advice of the '
        'Chief Minister.',
        '১৬৪ নং অনুচ্ছেদ মুখ্যমন্ত্ৰী নিয়োগৰ সৈতে জড়িত — অনুচ্ছেদই কয় যে ৰাজ্যপালে মুখ্যমন্ত্ৰীক নিয়োগ কৰিব, আৰু '
        'মুখ্যমন্ত্ৰীৰ পৰামৰ্শত অন্য মন্ত্ৰীসকলক নিয়োগ কৰিব।'),
    43: ('The Governor appoints the Chief Minister of a State: Article 164(1) gives the Governor that power, and he '
        'appoints the leader of the party or coalition with a majority in the Legislative Assembly.',
        'ৰাজ্যৰ মুখ্যমন্ত্ৰীক ৰাজ্যপালে নিয়োগ কৰে — ১৬৪(১) নং অনুচ্ছেদই ৰাজ্যপালক সেই ক্ষমতা দিয়ে, আৰু তেওঁ '
        'বিধানসভাত সংখ্যাগৰিষ্ঠতা থকা দল বা মিত্ৰজোঁটৰ নেতাক নিয়োগ কৰে।'),
    44: ('The Chief Minister is the head of the State Government: the Chief Minister leads the council of ministers, '
        'allocates portfolios and is the channel through which the Governor receives the advice of the ministers, while '
        'the Governor is only the constitutional head.',
        'মুখ্যমন্ত্ৰী ৰাজ্য চৰকাৰৰ মুৰব্বী — মুখ্যমন্ত্ৰীয়ে মন্ত্ৰী পৰিষদ চলায়, বিভাগ বিতৰণ কৰে, আৰু ৰাজ্যপালে '
        'মন্ত্ৰীসকলৰ পৰামৰ্শ যি জৰিয়তে পায় সেই পথ, আনহাতে ৰাজ্যপাল কেৱল সাংবিধানিক মুৰব্বী।'),
    45: ('The Chief Minister is normally the leader of the majority party in the State Legislative Assembly: the '
        'Governor appoints the person who can command the confidence of the Assembly, so the majority leader becomes '
        'Chief Minister.',
        'মুখ্যমন্ত্ৰী সাধাৰণতে ৰাজ্য বিধানসভাৰ সংখ্যাগৰিষ্ঠ দলৰ নেতা — ৰাজ্যপালে বিধানসভাৰ বিশ্বাস লাভ কৰিব পৰা '
        'ব্যক্তিক নিয়োগ কৰে, গতিকে সংখ্যাগৰিষ্ঠ দলৰ নেতাই মুখ্যমন্ত্ৰী হয়।'),
    46: ('Article 163 provides that the Council of Ministers of a State shall aid and advise the Governor: the article '
        'says there shall be a council of ministers with the Chief Minister at the head to aid and advise the '
        'Governor, except in matters where he acts in his discretion.',
        '১৬৩ নং অনুচ্ছেদই ব্যৱস্থা কৰে যে ৰাজ্যৰ মন্ত্ৰী পৰিষদে ৰাজ্যপালক সহায় আৰু পৰামৰ্শ দিব — অনুচ্ছেদই কয় '
        'যে মুখ্যমন্ত্ৰীৰ নেতৃত্বত মন্ত্ৰী পৰিষদ থাকিব, তেওঁৰ বিবেকাধীন বিষয়ৰ বাহিৰে।'),
    47: ('Article 161 deals with the pardoning power of the Governor: the Governor may grant pardons, reprieves, '
        'respites and remissions of punishment for offences against laws relating to matters to which the executive '
        'power of the state extends. A death sentence is outside his power.',
        '১৬১ নং অনুচ্ছেদ ৰাজ্যপালৰ ক্ষমা প্ৰদানৰ ক্ষমতাৰ সৈতে জড়িত — ৰাজ্যপালে ৰাজ্যৰ কাৰ্যবাহী ক্ষমতাৰ ভিতৰৰ '
        'বিষয়ৰ আইনৰ অপৰাধত ক্ষমা, অৱকাশ, বিৰতি আৰু লাঘৱ কৰিব পাৰে।'),
    48: ('The President is the supreme commander of the armed forces: Article 53(2) says the supreme command of the '
        'Defence Forces of the Union shall be vested in the President and exercised by him in accordance with law, '
        'though the actual command lies with the service chiefs.',
        'ৰাষ্ট্ৰপতি সশস্ত্ৰ বাহিনীৰ সৰ্বোচ্চ অধিনায়ক — ৫৩(২) নং অনুচ্ছেদই কয় যে সংঘৰ প্ৰতিৰক্ষা বাহিনীৰ সৰ্বোচ্চ '
        'অধিনায়কত্ব ৰাষ্ট্ৰপতিৰ ওপৰত ন্যস্ত থাকিব, যদিও প্ৰকৃত অধিনায়কত্ব বাহিনী প্ৰধানসকলৰ হাতত।'),
    49: ('The President appoints the Chief Justice of India: Article 124 says the Chief Justice and the other judges of '
        'the Supreme Court shall be appointed by the President, and by convention the senior-most judge of the Court is '
        'appointed Chief Justice.',
        'ভাৰতৰ প্ৰধান ন্যায়াধীশক ৰাষ্ট্ৰপতিয়ে নিয়োগ কৰে — ১২৪ নং অনুচ্ছেদই কয় যে উচ্চতম ন্যায়ালয়ৰ প্ৰধান '
        'ন্যায়াধীশ আৰু আন ন্যায়াধীশসকলক ৰাষ্ট্ৰপতিয়ে নিয়োগ কৰিব।'),
    50: ('The President appoints the Chief Election Commissioner: Article 324 says the Election Commission shall consist '
        'of the Chief Election Commissioner and other commissioners, appointed by the President, and the CEC can be '
        'removed only like a Supreme Court judge.',
        'প্ৰধান নিৰ্বাচন আয়ুক্তক ৰাষ্ট্ৰপতিয়ে নিয়োগ কৰে — ৩২৪ নং অনুচ্ছেদই কয় যে নিৰ্বাচন আয়োগ ৰাষ্ট্ৰপতিয়ে '
        'নিয়োগ কৰা প্ৰধান নিৰ্বাচন আয়ুক্ত আৰু আন আয়ুক্তসকলৰে গঠিত হ\'ব।'),
}
