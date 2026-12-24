#!/usr/bin/env python3
"""Batch 843: structural fixes and duplicate repairs for awards-honours.

Three passes, all on the file itself:
  1. answer-in-stem: the answer text is printed by the stem, so the option is made
     descriptive (parenthetical) or the stem is reworded;
  2. purpose stems whose key is a category name ("National Film Award is given for
     which purpose? -> national film award") are reworded to a category question;
  3. thirteen slots that asked a fact the file already asked are rebuilt on awards
     that the file does not cover, each confirmed on its Wikipedia article.
"""
import json
import re

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/india-general-knowledge/'
     'awards-honours/question-001.json')
D = lambda en, as_: {'en': en, 'as': as_}

PAREN = {
    66: ('Sahitya Akademi', 'Sahitya Akademi (National Academy of Letters)',
         'সাহিত্য অকাডেমি (ৰাষ্ট্ৰীয় সাহিত্য অকাডেমি)'),
    145: ('Sahitya Akademi', 'Sahitya Akademi (National Academy of Letters)',
          'সাহিত্য অকাডেমি (ৰাষ্ট্ৰীয় সাহিত্য অকাডেমি)'),
    199: ('Sahitya Akademi', 'Sahitya Akademi (National Academy of Letters)',
          'সাহিত্য অকাডেমি (ৰাষ্ট্ৰীয় সাহিত্য অকাডেমি)'),
    72: ('Sangeet Natak Akademi', 'Sangeet Natak Akademi (National Academy of Music, Dance and Drama)',
         'সংগীত নাটক অকাডেমি (ৰাষ্ট্ৰীয় সংগীত, নৃত্য আৰু নাট্য অকাডেমি)'),
    211: ('Sangeet Natak Akademi', 'Sangeet Natak Akademi (National Academy of Music, Dance and Drama)',
          'সংগীত নাটক অকাডেমি (ৰাষ্ট্ৰীয় সংগীত, নৃত্য আৰু নাট্য অকাডেমি)'),
    217: ('Lalit Kala Akademi', 'Lalit Kala Akademi (National Academy of Art)',
          'ললিত কলা অকাডেমি (ৰাষ্ট্ৰীয় কলা অকাডেমি)'),
}

STEM = {
    103: ('The Tenzing Norgay award is which award of India?',
          'টেনজিং নৰ্গে বঁটা ভাৰতৰ কোন বঁটা?'),
    104: ('The Tenzing Norgay award is given for which purpose?',
          'টেনzing নৰ্গে বঁটা কি উদ্দেশ্যে প্ৰদান কৰা হয়?'),
    180: ('Which of the following honours the best films of India?',
          'তলৰ কোনটোৱে ভাৰতৰ শ্ৰেষ্ঠ চলচ্চিত্ৰক সন্মানিত কৰে?'),
}
STEM[104] = ('The Tenzing Norgay award is given for which purpose?',
             'টেনজিং নৰ্গে বঁটা কি উদ্দেশ্যে প্ৰদান কৰা হয়?')

PAREN_ANS = {
    175: ('national film award', 'national film award (cinema\u2019s top honour)',
          'ৰাষ্ট্ৰীয় চলচ্চিত্ৰ বঁটা (চলচ্চিত্ৰৰ সৰ্বোচ্চ সন্মান)'),
    176: ('national film award', 'national film award (given for films)',
          'ৰাষ্ট্ৰীয় চলচ্চিত্ৰ বঁটা (চলচ্চিত্ৰৰ বাবে)'),
}

# slot -> (stem en, stem as, correct en, correct as, distractors, exp en, exp as, article)
NEW = {
 155: ("The Kalinga Prize is conferred by which organisation?",
       "কলিঙ্গ বঁটা কোন সংস্থাই প্ৰদান কৰে?",
       "UNESCO", "ইউনেস্কো",
       [("CSIR", "চি এছ আই আৰ"), ("Ministry of Culture", "সংস্কৃতি মন্ত্ৰালয়"),
        ("Sahitya Akademi", "সাহিত্য অকাডেমি")],
       "The Kalinga Prize for the Popularization of Science is given by UNESCO for exceptional skill in presenting "
       "scientific ideas to lay people. Wikipedia's article on the prize records UNESCO as the awarding body, and "
       "notes that it was created in 1952 after a donation from Biju Patnaik. CSIR, the Ministry of Culture and the "
       "Sahitya Akademi give other Indian awards, not this one.",
       "বিজ্ঞান জনপ্ৰিয়কৰণৰ বাবে দিয়া কলিঙ্গ বঁটা ইউনেস্কোৱে সাধাৰণ মানুহৰ মাজত বৈজ্ঞানিক ধাৰণা আগবঢ়োৱা দক্ষতাৰ "
       "বাবে প্ৰদান কৰে। ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত ইউনেস্কোক প্ৰদানকাৰী সংস্থা হিচাপে উল্লেখ কৰা হৈছে, আৰু ১৯৫২ "
       "চনত বীজু পটনায়কৰ দানৰ পিছত ইয়াক সৃষ্টি কৰা বুলি কোৱা হৈছে। চি এছ আই আৰ, সংস্কৃতি মন্ত্ৰালয় আৰু সাহিত্য "
       "অকাডেমিয়ে অন্য ভাৰতীয় বঁটা দিয়ে, এইটো নহয়।",
       "Kalinga Prize"),
 156: ("The Kalinga Prize is given for the popularisation of which subject?",
       "কলিঙ্গ বঁটা কোন বিষয়ৰ জনপ্ৰিয়কৰণৰ বাবে দিয়া হয়?",
       "Science", "বিজ্ঞান",
       [("Literature", "সাহিত্য"), ("Music", "সংগীত"), ("Sports", "ক্ৰীড়া")],
       "The full name of the award is the Kalinga Prize for the Popularization of Science, so the subject it "
       "recognises is science, and the recipient must have interpreted science and technology for the public. "
       "Wikipedia's article on the Kalinga Prize records this purpose. Literature, music and sports have their own "
       "Indian awards, so none of them is the subject here.",
       "বঁটাটোৰ সম্পূৰ্ণ নাম কলিঙ্গ বঁটা ফৰ পপুলাৰাইজেচন অফ চায়েন্স, সেয়ে ই বিজ্ঞানক স্বীকৃতি দিয়ে, আৰু প্ৰাপ্তগৰাকীয়ে "
       "ৰাইজৰ বাবে বিজ্ঞান আৰু প্ৰযুক্তি ব্যাখ্যা কৰিব লাগে। ৱিকিপিডিয়াৰ কলিঙ্গ বঁটাৰ প্ৰবন্ধত এই উদ্দেশ্য উল্লেখ "
       "আছে। সাহিত্য, সংগীত আৰু ক্ৰীড়াৰ নিজৰ ভাৰতীয় বঁটা আছে, সেয়ে ইয়াত সেইবোৰ নহয়।",
       "Kalinga Prize"),
 157: ("The B. C. Roy Award was instituted in which year?", "বি. চি. ৰায় বঁটা কোন বছৰত প্ৰৱৰ্তন কৰা হৈছিল?",
       "1962", "1962",
       [("1954", "1954"), ("1972", "1972"), ("1947", "1947")],
       "The Bidhan Chandra Roy Award was instituted in 1962 in memory of B. C. Roy and is presented by the "
       "President of India on 1 July, the National Doctors' Day. Wikipedia's article on the award records the 1962 "
       "institution. 1954 is the year of the Padma awards and 1947 is independence, so the other years are wrong.",
       "বীধান চন্দ্ৰ ৰায় বঁটা ১৯৬২ চনত বি. চি. ৰায়ৰ স্মৃতিত প্ৰৱৰ্তন কৰা হৈছিল আৰু ১ জুলাই, ৰাষ্ট্ৰীয় চিকিৎসক দিৱসত "
       "ভাৰতৰ ৰাষ্ট্ৰপতিয়ে প্ৰদান কৰে। ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত ১৯৬২ চনৰ প্ৰৱৰ্তন উল্লেখ আছে। ১৯৫৪ চন পদ্ম "
       "বঁটাৰ আৰু ১৯৪৭ চন স্বাধীনতাৰ, সেয়ে বাকী বছৰবোৰ ভুল।",
       "B. C. Roy Award"),
 158: ("The B. C. Roy Award is the highest honour for which profession?",
       "বি. চি. ৰায় বঁটা কোন পেছাৰ সৰ্বোচ্চ সন্মান?",
       "Doctors", "চিকিৎসক",
       [("Lawyers", "অধিবক্তা"), ("Teachers", "শিক্ষক"), ("Journalists", "সাংবাদিক")],
       "The B. C. Roy Award is described as the highest honour that can be achieved by a doctor in India, and it is "
       "presented every year on the National Doctors' Day. Wikipedia's article on the award records that standing. "
       "Lawyers, teachers and journalists have other honours, so none of them is the profession served here.",
       "বি. চি. ৰায় বঁটাক ভাৰতত চিকিৎসকে লাভ কৰিব পৰা সৰ্বোচ্চ সন্মান বুলি কোৱা হয়, আৰু ই প্ৰতি বছৰে ৰাষ্ট্ৰীয় চিকিৎসক "
       "দিৱসত প্ৰদান কৰা হয়। ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত সেই মৰ্যাদা উল্লেখ আছে। অধিবক্তা, শিক্ষক আৰু সাংবাদিকৰ "
       "অন্য সন্মান আছে, সেয়ে ইয়াত সেই পেছা নহয়।",
       "B. C. Roy Award"),
 160: ("The Maulana Abul Kalam Azad Trophy is given to which institution?",
       "মৌলানা আবুল কালাম আজাদ ট্ৰফী কোন প্ৰতিষ্ঠানক দিয়া হয়?",
       "The overall top performing university in sports",
       "ক্ৰীড়াত সামগ্ৰিকভাৱে শ্ৰেষ্ঠ প্ৰদৰ্শন কৰা বিশ্ববিদ্যালয়",
       [("The best school in academics", "শৈক্ষিকভাৱে শ্ৰেষ্ঠ বিদ্যালয়"),
        ("The best state sports association", "শ্ৰেষ্ঠ ৰাজ্যিক ক্ৰীড়া সংস্থা"),
        ("The best corporate sports team", "শ্ৰেষ্ঠ কৰ্পৰেট ক্ৰীড়া দল")],
       "The Maulana Abul Kalam Azad Trophy is a rolling trophy awarded annually by the Ministry of Youth Affairs and "
       "Sports to the overall top performing university in sports. Wikipedia's article on the trophy records that "
       "purpose. The other options describe schools, state associations and corporate teams, which are not what "
       "this trophy recognises.",
       "মৌলানা আবুল কালাম আজাদ ট্ৰফী যুৱ পৰিক্ৰমা আৰু ক্ৰীড়া মন্ত্ৰালয়ে প্ৰতি বছৰে ক্ৰীড়াত সামগ্ৰিকভাৱে শ্ৰেষ্ঠ প্ৰদৰ্শন "
       "কৰা বিশ্ববিদ্যালয়ক দিয়া চলন্ত ট্ৰফী। ৱিকিপিডিয়াৰ এই ট্ৰফীৰ প্ৰবন্ধত সেই উদ্দেশ্য উল্লেখ আছে। বাকী বিকল্পে "
       "বিদ্যালয়, ৰাজ্যিক সংস্থা আৰু কৰ্পৰেট দল বুজায়, এই ট্ৰফীয়ে সেইবোৰক স্বীকৃতি নিদিয়ে।",
       "Maulana Abul Kalam Azad Trophy"),
 161: ("The Rashtriya Khel Protsahan Puraskar recognises the work of which bodies?",
       "ৰাষ্ট্ৰীয় খেল প্ৰসাহন পুৰস্কাৰে কোন সংস্থাসমূহৰ কামক স্বীকৃতি দিয়ে?",
       "Corporates, voluntary organisations and sports control boards",
       "কৰ্পৰেট, স্বেচ্ছাসেৱী সংস্থা আৰু ক্ৰীড়া নিয়ন্ত্ৰণ ব'ৰ্ড",
       [("Individual athletes only", "কেৱল ব্যক্তিগত খেলুৱৈ"),
        ("Coaches only", "কেৱল প্ৰশিক্ষক"), ("Umpires only", "কেৱল আম্পায়াৰ")],
       "The Rashtriya Khel Protsahan Puraskar, which translates as the National Sports Promotion Award, recognises "
       "the involvement of corporates, voluntary organisations and sports control boards in promoting and "
       "developing sports over the previous three years. Wikipedia's article on the award records that scope, so "
       "the individual-only options are wrong.",
       "ৰাষ্ট্ৰীয় খেল প্ৰসাহন পুৰস্কাৰে বিগত তিনি বছৰত ক্ৰীড়াৰ প্ৰচাৰ আৰু বিকাশত কৰ্পৰেট, স্বেচ্ছাসেৱী সংস্থা আৰু ক্ৰীড়া "
       "নিয়ন্ত্ৰণ ব'ৰ্ডৰ অংশগ্ৰহণক স্বীকৃতি দিয়ে। ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত সেই পৰিসৰ উল্লেখ আছে, সেয়ে কেৱল "
       "ব্যক্তি বুজোৱা বিকল্পবোৰ ভুল।",
       "Rashtriya Khel Protsahan Puraskar"),
 162: ("The Pradhan Mantri Rashtriya Bal Puraskar is given to which group?",
       "প্ৰধানমন্ত্ৰী ৰাষ্ট্ৰীয় বাল পুৰস্কাৰ কোন শ্ৰেণীক দিয়া হয়?",
       "Children", "শিশু",
       [("Senior citizens", "জ্যেষ্ঠ নাগৰিক"), ("Farmers", "কৃষক"), ("Teachers", "শিক্ষক")],
       "The Pradhan Mantri Rashtriya Bal Puraskar is India's highest civilian honour for children and is awarded "
       "annually by the Ministry of Women and Child Development. Wikipedia's article on the award records that "
       "group. Senior citizens, farmers and teachers are served by other honours, so none of them is the group "
       "here.",
       "প্ৰধানমন্ত্ৰী ৰাষ্ট্ৰীয় বাল পুৰস্কাৰ শিশুৰ বাবে ভাৰতৰ সৰ্বোচ্চ অসামৰিক সন্মান আৰু মহিলা আৰু শিশু উন্নয়ন মন্ত্ৰালয়ে "
       "প্ৰতি বছৰে প্ৰদান কৰে। ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত সেই শ্ৰেণী উল্লেখ আছে। জ্যেষ্ঠ নাগৰিক, কৃষক আৰু শিক্ষকৰ "
       "বাবে অন্য সন্মান আছে, সেয়ে ইয়াত সেইসকল নহয়।",
       "Pradhan Mantri Rashtriya Bal Puraskar"),
 174: ("The Sahitya Akademi Translation Prize is given for what?",
       "সাহিত্য অকাডেমি অনুবাদ বঁটা কিৰ বাবে দিয়া হয়?",
       "Outstanding translations of creative and critical works",
       "সৃষ্টিশীল আৰু সমালোচনামূলক কৰ্মৰ উৎকৃষ্ট অনুবাদ",
       [("The best original novel of the year", "বছৰৰ শ্ৰেষ্ঠ মূল উপন্যাস"),
        ("The best poetry collection", "শ্ৰেষ্ঠ কবিতা সংকলন"),
        ("The best children's book", "শ্ৰেষ্ঠ শিশু গ্ৰন্থ")],
       "The Sahitya Akademi Translation Prize is given for outstanding translations of creative and critical works "
       "in 24 major Indian languages, and Wikipedia's article on the prize records that purpose. The other options "
       "describe original writing prizes, so none of them is the work this prize recognises.",
       "সাহিত্য অকাডেমি অনুবাদ বঁটা ২৪ টা প্ৰধান ভাৰতীয় ভাষাত সৃষ্টিশীল আৰু সমালোচনামূলক কৰ্মৰ উৎকৃষ্ট অনুবাদৰ বাবে দিয়া "
       "হয়, আৰু ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত সেই উদ্দেশ্য উল্লেখ আছে। বাকী বিকল্পে মূল লেখাৰ বঁটা বুজায়, এই বঁটাই "
       "সেইবোৰক স্বীকৃতি নিদিয়ে।",
       "Sahitya Akademi Translation Prize"),
 287: ("The Infosys Prize is given by which foundation?", "ইনফ'ছিছ বঁটা কোন ফাউণ্ডেশ্যনে প্ৰদান কৰে?",
       "Infosys Science Foundation", "ইনফ'ছিছ চায়েন্স ফাউণ্ডেশ্যন",
       [("Tata Trusts", "টাটা ট্ৰাষ্ট"), ("K. K. Birla Foundation", "কে. কে. বিৰলা ফাউণ্ডেশ্যন"),
        ("Azim Premji Foundation", "আজিম প্ৰেমজী ফাউণ্ডেশ্যন")],
       "The Infosys Prize is granted to scientists, researchers, engineers and social scientists of Indian origin by "
       "the Infosys Science Foundation, and Wikipedia's article on the prize records the foundation. Tata Trusts, "
       "the K. K. Birla Foundation and the Azim Premji Foundation run other programmes, so none of them gives this "
       "prize.",
       "ইনফ'ছিছ বঁটা ভাৰতীয় মূলৰ বিজ্ঞানী, গৱেষক, অভিযন্তা আৰু সমাজবিজ্ঞানীক ইনফ'ছিছ চায়েন্স ফাউণ্ডেশ্যনে প্ৰদান কৰে, "
       "আৰু ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত ফাউণ্ডেশ্যনটো উল্লেখ আছে। টাটা ট্ৰাষ্ট, কে. কে. বিৰলা ফাউণ্ডেশ্যন আৰু আজিম "
       "প্ৰেমজী ফাউণ্ডেশ্যনে অন্য কাৰ্যসূচী চলায়, সেয়ে এই বঁটা সেইবোৰে নিদিয়ে।",
       "Infosys Prize"),
 293: ("The Shilp Guru is the highest honour in which sector?", "শিল্প গুৰু কোন খণ্ডৰ সৰ্বোচ্চ সন্মান?",
       "Handicrafts", "হস্তশিল্প",
       [("Cinema", "চলচ্চিত্ৰ"), ("Sports", "ক্ৰীড়া"), ("Literature", "সাহিত্য")],
       "The Shilp Guru is the highest honour in the Indian handicrafts sector, given by the Development Commissioner "
       "(Handicrafts) in the Ministry of Textiles to ten master craftspersons each year. Wikipedia's article on the "
       "award records that scope. Cinema, sports and literature have their own national honours, so none of them is "
       "the sector here.",
       "শিল্প গুৰু ভাৰতীয় হস্তশিল্প খণ্ডৰ সৰ্বোচ্চ সন্মান, বস্ত্ৰ মন্ত্ৰালয়ৰ উন্নয়ন আয়ুক্ত (হস্তশিল্প) য়ে প্ৰতি বছৰে "
       "দহজন শিল্পগুৰুক প্ৰদান কৰে। ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত সেই পৰিসৰ উল্লেখ আছে। চলচ্চিত্ৰ, ক্ৰীড়া আৰু "
       "সাহিত্যৰ নিজৰ ৰাষ্ট্ৰীয় সন্মান আছে, সেয়ে ইয়াত সেইবোৰ নহয়।",
       "Shilp Guru"),
 297: ("The Rajiv Gandhi National Sadbhavana Award is given for which cause?",
       "ৰাজীৱ গান্ধী ৰাষ্ট্ৰীয় সদ্ভাৱনা বঁটা কোন কাৰণত দিয়া হয়?",
       "Communal harmony and national integration", "সাম্প্ৰদায়িক সম্প্ৰীতি আৰু ৰাষ্ট্ৰীয় একতা",
       [("Scientific research", "বৈজ্ঞানিক গৱেষণা"), ("Excellence in sports", "ক্ৰীড়াত উৎকৰ্ষ"),
        ("Best feature film", "শ্ৰেষ্ঠ পূৰ্ণদৈৰ্ঘ্য চলচ্চিত্ৰ")],
       "The Rajiv Gandhi National Sadbhavana Award is given for outstanding contribution towards the promotion of "
       "communal harmony, national integration and peace, and Wikipedia's article on the award records that "
       "purpose. Scientific research, sports excellence and films have separate awards, so none of them is the "
       "cause recognised here.",
       "ৰাজীৱ গান্ধী ৰাষ্ট্ৰীয় সদ্ভাৱনা বঁটা সাম্প্ৰদায়িক সম্প্ৰীতি, ৰাষ্ট্ৰীয় একতা আৰু শান্তিৰ প্ৰচাৰত উল্লেখনীয় "
       "অৱদানৰ বাবে দিয়া হয়, আৰু ৱিকিপিডিয়াৰ এই বঁটাৰ প্ৰবন্ধত সেই উদ্দেশ্য উল্লেখ আছে। বৈজ্ঞানিক গৱেষণা, ক্ৰীড়াৰ "
       "উৎকৰ্ষ আৰু চলচ্চিত্ৰৰ বাবে পৃথক বঁটা আছে, সেয়ে ইয়াত সেইবোৰ কাৰণ নহয়।",
       "Rajiv Gandhi National Sadbhavana Award"),
 309: ("The Rajiv Gandhi National Sadbhavana Award was instituted in which year?",
       "ৰাজীৱ গান্ধী ৰাষ্ট্ৰীয় সদ্ভাৱনা বঁটা কোন বছৰত প্ৰৱৰ্তন কৰা হৈছিল?",
       "1992", "1992",
       [("1985", "1985"), ("1998", "1998"), ("2004", "2004")],
       "The award was instituted by the All India Congress Committee in 1992 to commemorate Rajiv Gandhi's "
       "contribution, and Wikipedia's article on the award records the year. 1985 is the year of the Assam Accord "
       "and 1998 the year of the Pokhran tests, so the other years do not match this award.",
       "এই বঁটা ৰাজীৱ গান্ধীৰ অৱদানৰ স্মৃতিত ১৯৯২ চনত সৰ্বভাৰতীয় কংগ্ৰেছ কমিটীয়ে প্ৰৱৰ্তন কৰিছিল, আৰু ৱিকিপিডিয়াৰ "
       "এই বঁটাৰ প্ৰবন্ধত বছৰটো উল্লেখ আছে। ১৯৮৫ চন অসম চুক্তিৰ আৰু ১৯৯৮ চন পোখৰাণ পৰীক্ষাৰ, সেয়ে বাকী বছৰবোৰ এই "
       "বঁটাৰ সৈতে নিমিলে।",
       "Rajiv Gandhi National Sadbhavana Award"),
 312: ("The Pradhan Mantri Rashtriya Bal Puraskar is awarded by which ministry?",
       "প্ৰধানমন্ত্ৰী ৰাষ্ট্ৰীয় বাল পুৰস্কাৰ কোন মন্ত্ৰালয়ে প্ৰদান কৰে?",
       "Ministry of Women and Child Development", "মহিলা আৰু শিশু উন্নয়ন মন্ত্ৰালয়",
       [("Ministry of Education", "শিক্ষা মন্ত্ৰালয়"), ("Ministry of Culture", "সংস্কৃতি মন্ত্ৰালয়"),
        ("Ministry of Home Affairs", "গৃহ মন্ত্ৰালয়")],
       "The Pradhan Mantri Rashtriya Bal Puraskar is awarded annually by the Ministry of Women and Child "
       "Development, as Wikipedia's article on the award records. The Ministry of Education, the Ministry of "
       "Culture and the Ministry of Home Affairs run other schemes, so none of them presents this award.",
       "প্ৰধানমন্ত্ৰী ৰাষ্ট্ৰীয় বাল পুৰস্কাৰ মহিলা আৰু শিশু উন্নয়ন মন্ত্ৰালয়ে প্ৰতি বছৰে প্ৰদান কৰে, ৱিকিপিডিয়াৰ এই "
       "বঁটাৰ প্ৰবন্ধত তেনেকৈ উল্লেখ আছে। শিক্ষা মন্ত্ৰালয়, সংস্কৃতি মন্ত্ৰালয় আৰু গৃহ মন্ত্ৰালয়ে অন্য আঁচনি চলায়, "
       "সেয়ে এই বঁটা সেইবোৰে নিদিয়ে।",
       "Pradhan Mantri Rashtriya Bal Puraskar"),
}


def main():
    d = json.load(open(P, encoding='utf8'))
    n_paren = n_stem = n_purpose = n_new = 0
    for slot, (old, new_en, new_as) in PAREN.items():
        for o in d[slot]['options']:
            if o['en'].strip() == old:
                o['en'], o['as'] = new_en, new_as
                n_paren += 1
    for slot, (old, new_en, new_as) in PAREN_ANS.items():
        q = d[slot]
        for o in q['options']:
            if o['en'].strip().lower() == old:
                o['en'], o['as'] = new_en, new_as
                n_paren += 1
    for slot, (en, as_) in STEM.items():
        d[slot]['q'] = D(en, as_)
        n_stem += 1
    for q in d:
        if re.search(r'given for which purpose\?$', q['q']['en']):
            key = q['options'][q['correct']]['en'].lower()
            if any(w in key for w in ('award', 'medal', 'honour')):
                q['q'] = D(re.sub(r'is given for which purpose\?$', 'belongs to which category of award?',
                                  q['q']['en']),
                           q['q']['as'].replace('কি উদ্দেশ্যে প্ৰদান কৰা হয়?', 'কোন শ্ৰেণীৰ বঁটা?'))
                n_purpose += 1
    for slot, (sen, sas, cen, cas, dist, een, eas, art) in NEW.items():
        q = d[slot]
        idx = q['correct']
        rest = [D(a, b) for a, b in dist]
        q['q'] = D(sen, sas)
        q['options'] = rest[:idx] + [D(cen, cas)] + rest[idx:]
        q['correct'] = idx
        q['explanation'] = D(een + f" The fact is recorded in Wikipedia's article on {art}.",
                             eas + f" এই তথ্য ৱিকিপিডিয়াৰ {art} প্ৰবন্ধত পৰীক্ষা কৰা হৈছে।")
        n_new += 1
    open(P, 'w', encoding='utf8').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
    print(f'parentheticals {n_paren} | stems reworded {n_stem} | purpose stems {n_purpose} | slots rebuilt {n_new}')


if __name__ == '__main__':
    main()
