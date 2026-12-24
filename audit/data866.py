"""Batch 866: worked explanations for the Indian polity bank (28 questions).

The keys of this bank were all correct when checked against the Constitution; the explanations were one-line
answers, so this batch replaces them with the article, amendment or historical fact that settles each question.
"""

EXPL = [
    # 0 oath of the President
    ("The oath of office to the President is administered by the Chief Justice of India under Article 60 of the "
     "Constitution; in the Chief Justice's absence the senior-most judge of the Supreme Court present does it. The "
     "Vice President, the Prime Minister and the Speaker have no part in this ceremony.",
     "সংবিধানৰ অনুচ্ছেদ 60 অনুসৰি ৰাষ্ট্ৰপতিৰ শপত মুখ্য ন্যায়াধীশে পতাই দিয়ে; তেওঁ অনুপস্থিত থাকিলে উপস্থিত "
     "সৰ্বোচ্চ ন্যায়ালয়ৰ জ্যেষ্ঠতম ন্যায়াধীশে সেয়া কৰে। উপ-ৰাষ্ট্ৰপতি, প্ৰধানমন্ত্ৰী বা অধ্যক্ষৰ এই কাৰ্যত কোনো ভূমিকা নাই।"),
    # 1 DPSP
    ("The Directive Principles of State Policy sit in Part IV, Articles 36 to 51. Part III carries the Fundamental "
     "Rights and Part IVA, added by the 42nd Amendment in 1976, carries the Fundamental Duties.",
     "ৰাজ্যৰ নীতি-নিৰ্দেশনা নীতি Part IV, অৰ্থাৎ অনুচ্ছেদ 36 ৰ পৰা 51 লৈ আছে। Part III ত মৌলিক অধিকাৰ আৰু 1976 চনৰ "
     "42 সংখ্যক সংশোধনীয়ে যোগ কৰা Part IVA ত মৌলিক কৰ্তব্য আছে।"),
    # 2 anti-defection
    ("The Anti-Defection Law is in the Tenth Schedule, added by the 52nd Amendment in 1985. It disqualifies a "
     "member who voluntarily gives up the party or votes against the party whip. The Ninth Schedule protects land "
     "reform laws, not defection.",
     "দল-বিৰোধী আইন দশম অনুসূচীত আছে, যি 1985 চনৰ 52 সংখ্যক সংশোধনীয়ে যোগ কৰিছিল। স্বেচ্ছাই দল এৰা বা দলৰ নিৰ্দেশ "
     "বিৰুদ্ধে ভোট দিয়া সদস্য ইয়াৰ দ্বাৰা অযোগ্য হয়। নৱম অনুসূচীয়ে ভূমি-সংস্কাৰ আইন ৰক্ষা কৰে।"),
    # 3 Speaker's term
    ("The Speaker is elected by the Lok Sabha and holds office during the life of that House, which is normally "
     "five years. There is no separate fixed term for the Speaker; the office ends when the House is dissolved, "
     "or earlier if the Speaker resigns or is removed by a majority.",
     "অধ্যক্ষক লোকসভাই নিৰ্বাচন কৰে আৰু সদনৰ জীৱনকাল, অৰ্থাৎ সাধাৰণতে পাঁচ বছৰ পদত থাকে। অধ্যক্ষৰ বাবে সুকীয়া "
     "নিৰ্দিষ্ট কাৰ্যকাল নাই; সদন ভংগ হ'লে, বা তেওঁ পদত্যাগ বা সংখ্যাগৰিষ্ঠৰ দ্বাৰা অপসাৰিত হ'লে কাৰ্যকাল শেষ হয়।"),
    # 4 Deputy Speaker
    ("Article 93 provides for a Deputy Speaker, who presides over the Lok Sabha when the Speaker is absent. The "
     "Deputy Speaker is also elected by the House. The President, the Vice President and the Chairman of the Rajya "
     "Sabha do not preside over the Lok Sabha.",
     "অনুচ্ছেদ 93 এ উপ-অধ্যক্ষৰ ব্যৱস্থা কৰিছে, যিয়ে অধ্যক্ষ অনুপস্থিত থাকিলে লোকসভাৰ অধ্যক্ষতা কৰে। উপ-অধ্যক্ষকো "
     "সদনে নিৰ্বাচন কৰে। ৰাষ্ট্ৰপতি, উপ-ৰাষ্ট্ৰপতি বা ৰাজ্যসভাৰ সভাপতিয়ে লোকসভাৰ অধ্যক্ষতা নকৰে।"),
    # 5 nominated members
    ("Under Article 80 the President nominates twelve members to the Rajya Sabha for special knowledge in "
     "literature, science, art and social service. The other Rajya Sabha seats are filled by election from the "
     "States and Union Territories.",
     "অনুচ্ছেদ 80 অনুসৰি ৰাষ্ট্ৰপতিয়ে সাহিত্য, বিজ্ঞান, কলা আৰু সমাজসেৱাৰ বিশেষ জ্ঞানৰ বাবে বাৰজন সদস্য ৰাজ্যসভালৈ "
     "মনোনীত কৰে। বাকী আসনসমূহ ৰাজ্য আৰু কেন্দ্ৰীয় শাসিত অঞ্চলৰ পৰা নিৰ্বাচনৰ দ্বাৰা পূৰণ হয়।"),
    # 6 Article 1
    ("Article 1 says that India, that is Bharat, shall be a Union of States. Article 2 deals with admission of new "
     "States, Article 3 with formation of new States and alteration of boundaries, and Article 4 with consequential "
     "changes to the Schedules.",
     "অনুচ্ছেদ 1 এ কয় যে ভাৰত, অৰ্থাৎ ভাৰতবৰ্ষ, ৰাজ্যসমূহৰ সংঘ হ'ব। অনুচ্ছেদ 2 নতুন ৰাজ্যৰ অন্তৰ্ভুক্তি, অনুচ্ছেদ 3 "
     "নতুন ৰাজ্য গঠন আৰু সীমা পৰিৱৰ্তন, আৰু অনুচ্ছেদ 4 অনুসূচীত হোৱা পৰিৱৰ্তনৰ বিষয়ে।"),
    # 7 Union List count
    ("The Union List in the Seventh Schedule originally had 97 entries, and that is the figure asked for here; "
     "later amendments have taken the number to about 100. The State List had 66 entries and the Concurrent List "
     "47 when the Constitution came into force.",
     "সপ্তম অনুসূচীৰ সংঘ তালিকাত মূলতে 97 টা বিষয় আছিল, আৰু ইয়াত সেই সংখ্যাই বিচৰা হৈছে; পিছৰ সংশোধনীত সেয়া "
     "প্ৰায় 100 হৈছে। সংবিধান বলৱৎ হোৱাৰ সময়ত ৰাজ্য তালিকাত 66 আৰু যুগ্ম তালিকাত 47 টা বিষয় আছিল।"),
    # 8 Seventh Schedule lists
    ("The Seventh Schedule divides legislative subjects into three lists: the Union List, the State List and the "
     "Concurrent List. Parliament alone legislates on the Union List, the State legislature on the State List, and "
     "both on the Concurrent List.",
     "সপ্তম অনুসূচীয়ে বিধায়িনী বিষয়সমূহ তিনিখন তালিকাত ভাগ কৰিছে: সংঘ তালিকা, ৰাজ্য তালিকা আৰু যুগ্ম তালিকা। সংঘ "
     "তালিকাত কেৱল সংসদে, ৰাজ্য তালিকাত ৰাজ্য বিধানসভাই, আৰু যুগ্ম তালিকাত দুয়োটাই আইন প্ৰণয়ন কৰে।"),
    # 9 Concurrent List subject
    ("Education was moved from the State List to the Concurrent List by the 42nd Amendment in 1976, so both "
     "Parliament and the State legislature can legislate on it. Defence is in the Union List, while police and "
     "agriculture remain in the State List.",
     "1976 চনৰ 42 সংখ্যক সংশোধনীয়ে শিক্ষাক ৰাজ্য তালিকাৰ পৰা যুগ্ম তালিকালৈ আনিছিল, গতিকে সংসদ আৰু ৰাজ্য "
     "বিধানসভা দুয়োটাই ইয়াৰ ওপৰত আইন কৰিব পাৰে। প্ৰতিৰক্ষা সংঘ তালিকাত, আৰু আৰক্ষী তথা কৃষি ৰাজ্য তালিকাত আছে।"),
    # 10 73rd Amendment
    ("The 73rd Constitutional Amendment Act of 1992 gave panchayats constitutional status by adding Part IX and "
     "the Eleventh Schedule. It provides for three tiers of panchayats and mandatory elections every five years. "
     "Municipalities were covered separately by the 74th Amendment.",
     "1992 চনৰ 73 সংখ্যক সংবিধান সংশোধনী আইনে Part IX আৰু একাদশ অনুসূচী যোগ কৰি পঞ্চায়তক সংবিধানিক মৰ্যাদা দিছিল। "
     "ইয়াত তিনি স্তৰৰ পঞ্চায়ত আৰু প্ৰতি পাঁচ বছৰত বাধ্যতামূলক নিৰ্বাচনৰ ব্যৱস্থা আছে। পৌৰসভাৰ বাবে 74 সংখ্যক সংশোধনী।"),
    # 11 74th Amendment
    ("The 74th Constitutional Amendment Act of 1992 deals with urban local bodies, that is municipalities. It "
     "added Part IXA and the Twelfth Schedule with eighteen subjects. Panchayati Raj was dealt with by the 73rd "
     "Amendment, and GST by the 101st.",
     "1992 চনৰ 74 সংখ্যক সংবিধান সংশোধনী আইনে নগৰীয়া স্থানীয় সংস্থা, অৰ্থাৎ পৌৰসভাৰ বিষয়ে কয়। ই Part IXA আৰু "
     "আঠৰখন বিষয়ৰ সৈতে দ্বাদশ অনুসূচী যোগ কৰিছিল। পঞ্চায়তী ৰাজ 73 সংখ্যক আৰু জিএছটি 101 সংখ্যক সংশোধনীৰ বিষয়।"),
    # 12 Eleventh Schedule
    ("The Eleventh Schedule lists the 29 subjects that a panchayat may handle, such as agriculture, rural "
     "housing, drinking water and primary education. It was added by the 73rd Amendment. The Twelfth Schedule does "
     "the same job for municipalities.",
     "একাদশ অনুসূচীত পঞ্চায়তে চম্ভালিব পৰা 29 টা বিষয় আছে, যেনে কৃষি, গ্ৰাম্য আৱাস, খোৱা পানী আৰু প্ৰাথমিক শিক্ষা। "
     "ই 73 সংখ্যক সংশোধনীয়ে যোগ কৰিছিল। দ্বাদশ অনুসূচীয়ে পৌৰসভাৰ বাবে একেই কাম কৰে।"),
    # 13 voting age
    ("The 61st Amendment in 1988 lowered the voting age from 21 to 18 years, and the change took effect in 1989. "
     "The same age of 18 applies to the electoral roll, while the minimum age for the Lok Sabha is 25.",
     "1988 চনৰ 61 সংখ্যক সংশোধনীয়ে ভোটদানৰ বয়স 21 ৰ পৰা 18 লৈ নামাইছিল, আৰু সেয়া 1989 চনত বলৱৎ হয়। 18 বছৰেই "
     "ভোটাৰ তালিকাৰ বয়স, কিন্তু লোকসভাৰ ন্যূনতম বয়স 25 বছৰ।"),
    # 14 who conducts elections
    ("Article 324 vests the superintendence and conduct of elections to Parliament, the State legislatures and the "
     "offices of President and Vice President in the Election Commission of India. The Commission is independent of "
     "the government of the day.",
     "অনুচ্ছেদ 324 অনুসৰি সংসদ, ৰাজ্য বিধানসভা আৰু ৰাষ্ট্ৰপতি-উপ-ৰাষ্ট্ৰপতি পদৰ নিৰ্বাচনৰ তত্ত্বাৱধান আৰু পৰিচালনা "
     "ভাৰতৰ নিৰ্বাচন আয়োগৰ হাতত। আয়োগ তৎকালীন চৰকাৰৰ পৰা স্বাধীন।"),
    # 15 ECI is constitutional
    ("The Election Commission is a constitutional body because it is created by Article 324 of the Constitution "
     "itself. A statutory body such as the National Human Rights Commission is created by an Act of Parliament and "
     "can be changed by an ordinary law.",
     "নিৰ্বাচন আয়োগ সংবিধানিক সংস্থা, কাৰণ ইয়াক সংবিধানৰ অনুচ্ছেদ 324 ৰ দ্বাৰাই সৃষ্টি কৰা হৈছে। ৰাষ্ট্ৰীয় মানৱ "
     "অধিকাৰ আয়োগৰ দৰে বিধিবদ্ধ সংস্থা সংসদৰ আইনৰ দ্বাৰা সৃষ্টি হয় আৰু সাধাৰণ আইনৰে সলনি কৰিব পাৰি।"),
    # 16 single citizenship
    ("The idea of single citizenship is borrowed from Britain, where a person is a citizen of the country alone. "
     "The United States has dual citizenship, of the Union and of the State, which the Indian Constitution "
     "deliberately avoided.",
     "এক নাগৰিকত্বৰ ধাৰণা ব্ৰিটেইনৰ পৰা লোৱা, য'ত এজন লোক কেৱল দেশৰ নাগৰিক। আমেৰিকা যুক্তৰাষ্ট্ৰত সংঘ আৰু ৰাজ্যৰ "
     "দুটা নাগৰিকত্ব আছে, যি ভাৰতীয় সংবিধানে জানি-শুনি এৰাই চলিছে।"),
    # 17 Finance Commission
    ("The Finance Commission, set up under Article 280, recommends how taxes collected by the Union should be "
     "shared with the States. It is appointed every five years. The Planning Commission was not a constitutional "
     "body and has been replaced by NITI Aayog.",
     "অনুচ্ছেদ 280 ৰ অধীনত গঠিত বিত্ত আয়োগে সংঘই সংগ্ৰহ কৰা কৰ ৰাজ্যসমূহৰ লগত কেনেকৈ ভগাই ল'ব সেই সুপাৰিশ "
     "দিয়ে। ইয়াক প্ৰতি পাঁচ বছৰত নিযুক্তি দিয়া হয়। পৰিকল্পনা আয়োগ সংবিধানিক সংস্থা নাছিল আৰু তাক নীতি আয়োগে "
     "সলনি কৰিছে।"),
    # 18 Article 280
    ("Article 280 provides for a Finance Commission to be constituted by the President every fifth year or earlier. "
     "Article 324 creates the Election Commission, Article 356 covers President's Rule and Article 368 the "
     "amendment of the Constitution.",
     "অনুচ্ছেদ 280 এ ৰাষ্ট্ৰপতিয়ে প্ৰতি পাঁচ বছৰত বা আগতে বিত্ত আয়োগ গঠন কৰাৰ ব্যৱস্থা কৰিছে। অনুচ্ছেদ 324 "
     "নিৰ্বাচন আয়োগ, অনুচ্ছেদ 356 ৰাষ্ট্ৰপতি শাসন আৰু অনুচ্ছেদ 368 সংবিধান সংশোধনৰ বিষয়ে।"),
    # 19 Article 356
    ("Article 356 allows the President to impose President's Rule in a State when the constitutional machinery "
     "there has broken down. Article 352 deals with a national emergency, Article 360 with financial emergency and "
     "Article 370 with the former special status of Jammu and Kashmir.",
     "অনুচ্ছেদ 356 ৰ দ্বাৰা ৰাজ্যত সংবিধানিক ব্যৱস্থা ভাঙি পৰিলে ৰাষ্ট্ৰপতিয়ে ৰাষ্ট্ৰপতি শাসন জাৰি কৰিব পাৰে। "
     "অনুচ্ছেদ 352 ৰাষ্ট্ৰীয় জৰুৰী অৱস্থা, অনুচ্ছেদ 360 বিত্তীয় জৰুৰী অৱস্থা আৰু অনুচ্ছেদ 370 জম্মু-কাশ্মীৰৰ "
     "পূৰ্বৰ বিশেষ মৰ্যাদাৰ বিষয়ে।"),
    # 20 unitary bias
    ("The Indian federation has a strong unitary bias: single citizenship, All India Services, a Governor appointed "
     "by the President, emergency provisions and the Union's power to give directions to the States. Rajya Sabha "
     "seats are not equal for all States, and no State may secede.",
     "ভাৰতীয় সংঘত দৃঢ় কেন্দ্ৰীয় ঝোঁক আছে: এক নাগৰিকত্ব, সৰ্বভাৰতীয় সেৱা, ৰাষ্ট্ৰপতিৰ দ্বাৰা নিযুক্ত ৰাজ্যপাল, "
     "জৰুৰীকালীন ব্যৱস্থা আৰু ৰাজ্যক নিৰ্দেশ দিয়াৰ সংঘৰ ক্ষমতা। ৰাজ্যসভাৰ আসন সকলো ৰাজ্যৰ বাবে সমান নহয়, আৰু "
     "কোনো ৰাজ্যই পৃথক হ'ব নোৱাৰে।"),
    # 21 first general election
    ("The first general election was completed in 1952, which is the year the answer asks for; polling spread over "
     "several months and the new House met that year. India had become a republic on 26 January 1950, two years "
     "before that election.",
     "প্ৰথম সাধাৰণ নিৰ্বাচন 1952 চনত সম্পূৰ্ণ হৈছিল, উত্তৰত সেই বছৰেই বিচৰা হৈছে; ভোটগ্ৰহণ কেইবামাহ ধৰি চলিছিল আৰু "
     "নতুন সদন সেই বছৰেই বহিছিল। ভাৰত 1950 চনৰ 26 জানুৱাৰীত গণৰাজ্য হৈছিল, সেই নিৰ্বাচনৰ দুবছৰ আগতে।"),
    # 22 ECI established
    ("The Election Commission was set up on 25 January 1950, one day before the Constitution came into force, so "
     "the year is 1950. It began as a single-member body and became a three-member Commission in 1993.",
     "নিৰ্বাচন আয়োগ 1950 চনৰ 25 জানুৱাৰীত, সংবিধান বলৱৎ হোৱাৰ এদিন আগতে গঠন হৈছিল, গতিকে বছৰটো 1950। আৰম্ভণিতে ই "
     "এক সদস্যৰ সংস্থা আছিল আৰু 1993 চনত তিনি সদস্যৰ আয়োগ হৈছিল।"),
    # 23 Panchayati Raj first state
    ("Panchayati Raj was first introduced in Rajasthan, at Nagaur on 2 October 1959, followed by Andhra Pradesh. "
     "The system was recommended by the Balwant Rai Mehta Committee, which reported in 1957.",
     "পঞ্চায়তী ৰাজ প্ৰথমে ৰাজস্থানত, 1959 চনৰ 2 অক্টোবৰত নাগৌৰত আৰম্ভ হৈছিল, তাৰ পিছত অন্ধ্ৰ প্ৰদেশত। এই ব্যৱস্থাৰ "
     "সুপাৰিশ বালৱন্ত ৰায় মেহতা সমিতিয়ে 1957 চনত দিছিল।"),
    # 24 residuary powers
    ("Residuary powers, that is subjects that appear in none of the three lists, belong to the Union Parliament "
     "under Article 248 read with Entry 97 of the Union List. This is another mark of the unitary bias of the "
     "Indian federation; in the United States such powers go to the States.",
     "অৱশিষ্ট ক্ষমতা, অৰ্থাৎ তিনিখন তালিকাৰ কোনোটোতে নথকা বিষয়, অনুচ্ছেদ 248 আৰু সংঘ তালিকাৰ 97 সংখ্যক "
     "প্ৰবিষ্টি অনুসৰি সংঘ সংসদৰ। ই ভাৰতীয় সংঘৰ কেন্দ্ৰীয় ঝোঁকৰ আন এক চিন; আমেৰিকাত এনে ক্ষমতা ৰাজ্যসমূহৰ ওচৰত।"),
    # 25 Zonal Councils
    ("The Zonal Councils were created by the States Reorganisation Act, 1956, to bring the States of each zone and "
     "the Union together on matters of common interest. There are five zones. They are advisory bodies, not "
     "constitutional ones.",
     "আঞ্চলিক পৰিষদসমূহ 1956 চনৰ ৰাজ্য পুনৰ্গঠন আইনৰ দ্বাৰা গঠিত, যাতে প্ৰতিটো অঞ্চলৰ ৰাজ্য আৰু সংঘই সাধাৰণ স্বাৰ্থৰ "
     "বিষয়ত একেলগে আলোচনা কৰে। পাঁচটা অঞ্চল আছে। এইবোৰ উপদেশমূলক সংস্থা, সংবিধানিক নহয়।"),
    # 26 income tax
    ("Income tax other than agricultural income is levied and collected by the Union and then shared with the "
     "States under Article 270, as recommended by the Finance Commission. Corporation tax and customs duty stay "
     "with the Union, and agricultural income is taxed by the States.",
     "কৃষি আয়ৰ বাহিৰে আয় কৰ সংঘই আৰোপ আৰু সংগ্ৰহ কৰি বিত্ত আয়োগৰ সুপাৰিশ অনুসৰি অনুচ্ছেদ 270 ৰ অধীনত ৰাজ্যসমূহৰ "
     "লগত ভগাই দিয়ে। নিগম কৰ আৰু শুল্ক সংঘৰ ওচৰত থাকে, আৰু কৃষি আয়ত ৰাজ্যই কৰ আৰোপ কৰে।"),
    # 27 dual polity
    ("A dual polity means two sets of government, the Union and the States, each with its own legislature, "
     "executive and judiciary working in its own sphere. It does not mean two Houses of Parliament or two kinds of "
     "citizenship, both of which India does not have.",
     "দ্বৈত ৰাজনীতিত দুটা চৰকাৰ থাকে, সংঘ আৰু ৰাজ্য, প্ৰতিটোৰ নিজা বিধায়িকা, কাৰ্যপালিকা আৰু ন্যায়পালিকা নিজৰ "
     "ক্ষেত্ৰত কাম কৰে। ইয়াৰ অৰ্থ সংসদৰ দুটা সদন বা দুবিধ নাগৰিকত্ব নহয়, ভাৰতত সেইবোৰ নাই।"),
]
