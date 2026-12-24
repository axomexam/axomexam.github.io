#!/usr/bin/env python3
"""Batch 841: rebuild the 19 slots that asked a fact the file already asked.

Rule R59: a duplicate is repaired in its own slot on a different fact from another
verified source, never removed. Every replacement fact below was confirmed on the
named Wikipedia article with audit/wp.py during this batch; the correct option keeps
the slot's existing index so the balanced A/B/C/D sequence is not disturbed.
"""
import json

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'current-affairs/assam-india-current-affairs/question-001.json')

# slot -> (stem en, stem as, correct en, correct as, distractors, exp en, exp as, article)
FIX = {
 32: ("Which bird is the state bird of Assam?", "অসমৰ ৰাজ্যিক চৰাই কোনটো?",
      "White-winged wood duck", "বগা ডেউকাৰ বনৰীয়া হাঁহ",
      [("Great hornbill", "ৰাজ ধনেশ"), ("House sparrow", "ঘৰ চিৰিকা"), ("Peacock", "ময়ূৰ")],
      "Assam's state bird is the white-winged wood duck, known in Assamese as deo hah, a rare duck of the "
      "state's forest wetlands. Wikipedia's article on the white-winged duck lists it as the state bird of Assam. "
      "The great hornbill, house sparrow and peacock are state birds of other states, not of Assam.",
      "অসমৰ ৰাজ্যিক চৰাই হৈছে বগা ডেউকাৰ বনৰীয়া হাঁহ, অসমীয়াত দেউহাঁহ, ৰাজ্যৰ বননি জলাশয়ৰ বিৰল হাঁহ। ৱিকিপিডিয়াৰ "
      "white-winged duck প্ৰবন্ধত ইয়াক অসমৰ ৰাজ্যিক চৰাই বুলি উল্লেখ আছে। ৰাজ ধনেশ, ঘৰ চিৰিকা আৰু ময়ূৰ আন ৰাজ্যৰ "
      "ৰাজ্যিক চৰাই, অসমৰ নহয়।",
      "White-winged duck"),
 34: ("What is the capital of Assam?", "অসমৰ ৰাজধানী কি?",
      "Dispur", "দিছপুৰ",
      [("Guwahati", "গুৱাহাটী"), ("Jorhat", "যোৰহাট"), ("Silchar", "শিলচৰ")],
      "Dispur is the capital of Assam; it was carved out of Guwahati in 1973 and holds the state secretariat, the "
      "Assam Legislative Assembly and the Raj Bhavan. Wikipedia's article on Dispur records it as the capital of "
      "Assam. Guwahati is the state's largest city and Jorhat and Silchar are other district headquarters, so none "
      "of them is the capital.",
      "অসমৰ ৰাজধানী দিছপুৰ; ১৯৭৩ চনত গুৱাহাটীৰ পৰা ইয়াক পৃথক কৰা হৈছিল আৰু ইয়াত ৰাজ্যিক সচিবালয়, অসম বিধানসভা "
      "আৰু ৰাজভৱন আছে। ৱিকিপিডিয়াৰ Dispur প্ৰবন্ধত ইয়াক অসমৰ ৰাজধানী বুলি উল্লেখ আছে। গুৱাহাটী ৰাজ্যৰ আটাইতকৈ "
      "ডাঙৰ নগৰ, যোৰহাট আৰু শিলচৰ অন্য জিলাৰ সদৰ, সেয়ে এওঁলোকৰ কোনোৱেই ৰাজধানী নহয়।",
      "Dispur"),
 111: ("Manas National Park of Assam was declared a UNESCO World Heritage Site in which year?",
       "অসমৰ মানাহ ৰাষ্ট্ৰীয় উদ্যান কোন বছৰত ইউনেস্কো বিশ্ব ঐতিহ্য স্থান ঘোষণা কৰা হৈছিল?",
       "1985", "1985",
       [("1974", "1974"), ("1992", "1992"), ("2003", "2003")],
       "Manas National Park, a tiger reserve and biosphere reserve on the Bhutan border, was inscribed as a UNESCO "
       "World Heritage Site in 1985, the same year as Kaziranga. Wikipedia's article on Manas National Park records "
       "the 1985 inscription. 1974 is when it became a tiger reserve, so the other years do not match the heritage "
       "listing.",
       "ভূটান সীমান্তৰ মানাহ ৰাষ্ট্ৰীয় উদ্যান, ব্যাঘ্ৰ সংৰক্ষণ আৰু জীৱমণ্ডল সংৰক্ষিত অঞ্চল, ১৯৮৫ চনত ইউনেস্কো বিশ্ব "
       "ঐতিহ্য স্থান হিচাপে তালিকাভুক্ত হয়, কাজিৰঙাৰ দৰেই একে বছৰত। ৱিকিপিডিয়াৰ Manas National Park প্ৰবন্ধত ১৯৮৫ "
       "চনৰ তালিকাভুক্তি উল্লেখ আছে। ১৯৭৪ চনত ই ব্যাঘ্ৰ সংৰক্ষিত অঞ্চল হয়, সেয়ে বাকী বছৰবোৰ মিলে না।".replace('না','নাই'),
       "Manas National Park"),
 123: ("Which is the largest river island in the world?", "পৃথিৱীৰ আটাইতকৈ ডাঙৰ নদীদ্বীপ কোনটো?",
       "Majuli", "মাজুলী",
       [("Umananda", "উমানন্দ"), ("Peacock Island", "ময়ূৰ দ্বীপ"), ("Srirangapatna", "শ্ৰীৰঙ্গপট্টন")],
       "Majuli, in the Brahmaputra in Assam, is the largest river island in the world and India's first island "
       "district. Wikipedia's article on Majuli records that status. Umananda and Peacock Island are small islands "
       "in the same river and Srirangapatna is a river island in Karnataka, so none of them is the largest.",
       "ব্ৰহ্মপুত্ৰৰ মাজত অৱস্থিত মাজুলী পৃথিৱীৰ আটাইতকৈ ডাঙৰ নদীদ্বীপ আৰু ভাৰতৰ প্ৰথম দ্বীপ জিলা। ৱিকিপিডিয়াৰ Majuli "
       "প্ৰবন্ধত এই কথা উল্লেখ আছে। উমানন্দ আৰু ময়ূৰ দ্বীপ একেই নদীৰ সৰু দ্বীপ, শ্ৰীৰঙ্গপট্টন কৰ্ণাটকৰ নদীদ্বীপ, "
       "সেয়ে কোনোৱেই আটাইতকৈ ডাঙৰ নহয়।",
       "Majuli"),
 126: ("Which Assamese leader was awarded the Bharat Ratna?", "কোন অসমীয়া নেতাক ভাৰতৰত্ন প্ৰদান কৰা হৈছিল?",
       "Gopinath Bordoloi", "গোপীনাথ বৰদলৈ",
       [("Bishnu Ram Medhi", "বিষ্ণুৰাম মেধি"), ("Sarat Chandra Sinha", "সৰৎ চন্দ্ৰ সিংহ"),
        ("Bimala Prasad Chaliha", "বিমলা প্ৰসাদ চলিহা")],
       "Gopinath Bordoloi, Assam's first Chief Minister and a leader of the freedom movement in the North East, was "
       "awarded the Bharat Ratna in 1999, and Wikipedia's article on him records the award. Bishnu Ram Medhi, Sarat "
       "Chandra Sinha and Bimala Prasad Chaliha were also Chief Ministers of Assam but none of them received the "
       "Bharat Ratna.",
       "গোপীনাথ বৰদলৈ, অসমৰ প্ৰথম মুখ্যমন্ত্ৰী আৰু উত্তৰ-পূবৰ স্বাধীনতা সংগ্ৰামৰ নেতা, ১৯৯৯ চনত ভাৰতৰত্ন লাভ কৰিছিল, "
       "আৰু ৱিকিপিডিয়াৰ তেওঁৰ প্ৰবন্ধত এই বঁটা উল্লেখ আছে। বিষ্ণুৰাম মেধি, সৰৎ চন্দ্ৰ সিংহ আৰু বিমলা প্ৰসাদ চলিহাও "
       "অসমৰ মুখ্যমন্ত্ৰী আছিল, কিন্তু তেওঁলোকৰ কোনেও ভাৰতৰত্ন পোৱা নাই।",
       "Gopinath Bordoloi"),
 127: ("Which Assamese artist was awarded the Bharat Ratna in 2019?",
       "কোন অসমীয়া শিল্পীক ২০১৯ চনত ভাৰতৰত্ন প্ৰদান কৰা হৈছিল?",
       "Bhupen Hazarika", "ভূপেন হাজৰিকা",
       [("Jyotiprasad Agarwala", "জ্যোতিপ্ৰসাদ আগৰৱালা"), ("Bishnu Prasad Rabha", "বিষ্ণুপ্ৰসাদ ৰাভা"),
        ("Parvati Prasad Baruva", "পাৰ্ৱতী প্ৰসাদ বৰুৱা")],
       "Bhupen Hazarika, the singer and film-maker known as Sudhakantha, received the Bharat Ratna in 2019, and "
       "Wikipedia's article on him records the award. Jyotiprasad Agarwala, Bishnu Prasad Rabha and Parvati Prasad "
       "Baruva are honoured as the state's cultural pioneers but none of them received the Bharat Ratna.",
       "সুধাকণ্ঠ নামেৰে জনাজাত গায়ক আৰু চলচ্চিত্ৰ নিৰ্মাতা ভূপেন হাজৰিকাই ২০১৯ চনত ভাৰতৰত্ন লাভ কৰিছিল, আৰু ৱিকিপিডিয়াৰ "
       "তেওঁৰ প্ৰবন্ধত এই বঁটা উল্লেখ আছে। জ্যোতিপ্ৰসাদ আগৰৱালা, বিষ্ণুপ্ৰসাদ ৰাভা আৰু পাৰ্ৱতী প্ৰসাদ বৰুৱা ৰাজ্যৰ "
       "সাংস্কৃতিক অগ্ৰণী হিচাপে সন্মানিত, কিন্তু তেওঁলোকৰ কোনেও ভাৰতৰত্ন পোৱা নাই।",
       "Bhupen Hazarika"),
 130: ("Bhupen Hazarika received which national film award in 1992?",
       "ভূপেন হাজৰিকাই ১৯৯২ চনত কোন ৰাষ্ট্ৰীয় চলচ্চিত্ৰ বঁটা লাভ কৰিছিল?",
       "Dadasaheb Phalke Award", "দাদাচাহেব ফাল্কে বঁটা",
       [("National Film Award for Best Music Direction", "শ্ৰেষ্ঠ সংগীত পৰিচালনাৰ ৰাষ্ট্ৰীয় চলচ্চিত্ৰ বঁটা"),
        ("National Film Award for Best Direction", "শ্ৰেষ্ঠ পৰিচালনাৰ ৰাষ্ট্ৰীয় চলচ্চিত্ৰ বঁটা"),
        ("National Film Award for Best Feature Film", "শ্ৰেষ্ঠ পূৰ্ণদৈৰ্ঘ্য চলচ্চিত্ৰৰ ৰাষ্ট্ৰীয় বঁটা")],
       "Bhupen Hazarika received the Dadasaheb Phalke Award in 1992 for his lifetime contribution to Indian cinema, "
       "as Wikipedia's article on him records. The other three are competitive National Film Awards given for a "
       "single film or a year's work, not a lifetime honour, so none of them is the 1992 award asked for here.",
       "ভূপেন হাজৰিকাই ভাৰতীয় চলচ্চিত্ৰলৈ জীৱনজোৰা অৱদানৰ বাবে ১৯৯২ চনত দাদাচাহেব ফাল্কে বঁটা লাভ কৰিছিল, ৱিকিপিডিয়াৰ "
       "তেওঁৰ প্ৰবন্ধত এই কথা উল্লেখ আছে। বাকী তিনিটা এখন চলচ্চিত্ৰ বা এটা বছৰৰ কামৰ বাবে দিয়া প্ৰতিযোগিতামূলক ৰাষ্ট্ৰীয় "
       "চলচ্চিত্ৰ বঁটা, জীৱনজোৰা সন্মান নহয়, সেয়ে ইয়াত সোধা ১৯৯২ চনৰ বঁটা সেইবোৰ নহয়।",
       "Bhupen Hazarika"),
 132: ("Chandrayaan-3 made its soft landing on the Moon on which date?",
       "চন্দ্ৰযান-৩ এ কোন তাৰিখে চন্দ্ৰত কোমল অৱতৰণ কৰিছিল?",
       "23 August 2023", "২৩ আগষ্ট ২০২৩",
       [("14 July 2023", "১৪ জুলাই ২০২৩"), ("2 September 2023", "২ ছেপ্টেম্বৰ ২০২৩"),
        ("15 August 2023", "১৫ আগষ্ট ২০২৩")],
       "Chandrayaan-3 landed near the lunar south pole on 23 August 2023, making India the first country to reach "
       "that region, and Wikipedia's article on Chandrayaan-3 records the date. 14 July 2023 is the launch date of "
       "the mission, so the other dates do not mark the landing.",
       "চন্দ্ৰযান-৩ এ ২৩ আগষ্ট ২০২৩ তাৰিখে চন্দ্ৰৰ দক্ষিণ মেৰুৰ ওচৰত অৱতৰণ কৰিছিল, যাৰ ফলত ভাৰত সেই অঞ্চলত উপনীত হোৱা "
       "প্ৰথম দেশ হৈছিল, আৰু ৱিকিপিডিয়াৰ Chandrayaan-3 প্ৰবন্ধত এই তাৰিখ উল্লেখ আছে। ১৪ জুলাই ২০২৩ অভিযানৰ উৎক্ষেপণ "
       "তাৰিখ, সেয়ে বাকী তাৰিখবোৰ অৱতৰণৰ নহয়।",
       "Chandrayaan-3"),
 133: ("Who is the President of India?", "ভাৰতৰ ৰাষ্ট্ৰপতি কোন?",
       "Droupadi Murmu", "দ্ৰৌপদী মুৰ্মু",
       [("Ram Nath Kovind", "ৰাম নাথ কোৱিন্দ"), ("Pranab Mukherjee", "প্ৰণৱ মুখাৰ্জী"),
        ("Venkaiah Naidu", "বেংকাইয়া নাইডু")],
       "Droupadi Murmu took office as President of India in July 2022, the first person from a tribal community to "
       "hold the post, and Wikipedia's article on her records the office. Ram Nath Kovind and Pranab Mukherjee are "
       "former Presidents and Venkaiah Naidu was Vice-President, so none of them holds the office now.",
       "দ্ৰৌপদী মুৰ্মুৱে ২০২২ চনৰ জুলাইত ভাৰতৰ ৰাষ্ট্ৰপতি হিচাপে কাৰ্যভাৰ গ্ৰহণ কৰিছিল, জনজাতি সম্প্ৰদায়ৰ পৰা এই পদত "
       "অধিষ্ঠিত প্ৰথম ব্যক্তি, আৰু ৱিকিপিডিয়াৰ তেওঁৰ প্ৰবন্ধত এই পদ উল্লেখ আছে। ৰাম নাথ কোৱিন্দ আৰু প্ৰণৱ মুখাৰ্জী "
       "পূৰ্বৰ ৰাষ্ট্ৰপতি, বেংকাইয়া নাইডু উপ-ৰাষ্ট্ৰপতি আছিল, সেয়ে তেওঁলোকৰ কোনেও এতিয়া এই পদত নাই।",
       "Droupadi Murmu"),
 188: ("Who is the Vice-President of India?", "ভাৰতৰ উপ-ৰাষ্ট্ৰপতি কোন?",
       "C. P. Radhakrishnan", "চি. পি. ৰাধাকৃষ্ণন",
       [("Jagdeep Dhankhar", "জগদীপ ধনখৰ"), ("Venkaiah Naidu", "বেংকাইয়া নাইডু"),
        ("Hamid Ansari", "হামিদ আনছাৰী")],
       "C. P. Radhakrishnan became Vice-President of India in September 2025, and Wikipedia's article on him records "
       "the office. Jagdeep Dhankhar, Venkaiah Naidu and Hamid Ansari are former holders of the post, so none of "
       "them is the current Vice-President.",
       "চি. পি. ৰাধাকৃষ্ণন ২০২৫ চনৰ ছেপ্টেম্বৰত ভাৰতৰ উপ-ৰাষ্ট্ৰপতি হৈছিল, আৰু ৱিকিপিডিয়াৰ তেওঁৰ প্ৰবন্ধত এই পদ উল্লেখ "
       "আছে। জগদীপ ধনখৰ, বেংকাইয়া নাইডু আৰু হামিদ আনছাৰী এই পদৰ পূৰ্বৰ অধিকাৰী, সেয়ে তেওঁলোকৰ কোনেও এতিয়া উপ-ৰাষ্ট্ৰপতি "
       "নহয়।",
       "C. P. Radhakrishnan"),
 214: ("The Assam Accord was signed in which year?", "অসম চুক্তি কোন বছৰত স্বাক্ষৰিত হৈছিল?",
       "1985", "1985",
       [("1979", "1979"), ("1990", "1990"), ("1972", "1972")],
       "The Assam Accord was signed in 1985 between the Government of India, the Government of Assam and the "
       "leaders of the Assam movement, and it set the cut-off date of 25 March 1971 for citizenship claims. "
       "Wikipedia's article on the Assam Accord records the 1985 signing. 1979 is when the movement's agitation "
       "began, so the other years are wrong.",
       "অসম চুক্তি ১৯৮৫ চনত ভাৰত চৰকাৰ, অসম চৰকাৰ আৰু অসম আন্দোলনৰ নেতাসকলৰ মাজত স্বাক্ষৰিত হৈছিল, আৰু ই নাগৰিকত্বৰ "
       "বাবে ২৫ মাৰ্চ ১৯৭১ তাৰিখ নিৰ্ধাৰণ কৰিছিল। ৱিকিপিডিয়াৰ Assam Accord প্ৰবন্ধত ১৯৮৫ চনৰ স্বাক্ষৰ উল্লেখ আছে। "
       "১৯৭৯ চনত আন্দোলন আৰম্ভ হৈছিল, সেয়ে বাকী বছৰবোৰ ভুল।",
       "Assam Accord"),
 217: ("Srimanta Sankardeva founded which religious tradition in Assam?",
       "শ্ৰীমন্ত শংকৰদেৱে অসমত কোন ধৰ্মীয় পৰম্পৰা প্ৰতিষ্ঠা কৰিছিল?",
       "Ekasarana dharma", "একশৰণ ধৰ্ম",
       [("Shaktism", "শাক্ত ধৰ্ম"), ("Shaivism", "শৈৱ ধৰ্ম"), ("Buddhism", "বৌদ্ধ ধৰ্ম")],
       "Srimanta Sankardeva founded Ekasarana dharma, the Vaishnavite tradition of devotion to a single God, and "
       "built the sattra and namghar institutions around it; Wikipedia's article on him records the tradition. "
       "Shaktism, Shaivism and Buddhism are older traditions of the region, not the one he founded.",
       "শ্ৰীমন্ত শংকৰদেৱে একশৰণ ধৰ্ম প্ৰতিষ্ঠা কৰিছিল, এক ঈশ্বৰৰ প্ৰতি ভক্তিৰ বৈষ্ণৱ পৰম্পৰা, আৰু তাৰ লগত সত্ৰ আৰু "
       "নামঘৰ প্ৰতিষ্ঠান গঢ়ি তুলিছিল; ৱিকিপিডিয়াৰ তেওঁৰ প্ৰবন্ধত এই পৰম্পৰা উল্লেখ আছে। শাক্ত, শৈৱ আৰু বৌদ্ধ ধৰ্ম "
       "অঞ্চলটোৰ পুৰণি পৰম্পৰা, তেওঁ প্ৰতিষ্ঠা কৰা ধৰ্ম নহয়।",
       "Srimanta Sankardeva"),
 227: ("In Tibet the Brahmaputra is known by which name?", "তিব্বতত ব্ৰহ্মপুত্ৰক কোন নামে জনা যায়?",
       "Yarlung Tsangpo", "য়ালুং চাংপো",
       [("Indus", "সিন্ধু"), ("Mekong", "মেকং"), ("Salween", "ছালৱিন")],
       "The Brahmaputra rises in the Chemayungdung glacier and is called the Yarlung Tsangpo in Tibet, then the Siang "
       "in Arunachal Pradesh and the Brahmaputra in Assam. Wikipedia's article on the Brahmaputra records the "
       "Yarlung Tsangpo name. The Indus, Mekong and Salween are separate rivers that also rise in Tibet.",
       "ব্ৰহ্মপুত্ৰ চেমায়ুংডুং হিমবাহৰ পৰা উৎপত্তি হৈ তিব্বতত য়ালুং চাংপো, অৰুণাচল প্ৰদেশত ছিয়াং আৰু অসমত ব্ৰহ্মপুত্ৰ "
       "নামে জনা যায়। ৱিকিপিডিয়াৰ Brahmaputra প্ৰবন্ধত য়ালুং চাংপো নাম উল্লেখ আছে। সিন্ধু, মেকং আৰু ছালৱিন তিব্বতৰ "
       "পৰা উৎপত্তি হোৱা অন্য নদী।",
       "Brahmaputra"),
 228: ("Dibru-Saikhowa in Assam is which kind of protected area?",
       "অসমৰ ডিব্ৰু-ছৈখোৱা কোন ধৰণৰ সংৰক্ষিত অঞ্চল?",
       "Biosphere reserve", "জীৱমণ্ডল সংৰক্ষিত অঞ্চল",
       [("National park only", "কেৱল ৰাষ্ট্ৰীয় উদ্যান"), ("Wildlife sanctuary only", "কেৱল বন্যপ্ৰাণী অভয়াৰণ্য"),
        ("Community reserve", "সম্প্ৰদায় সংৰক্ষিত অঞ্চল")],
       "Dibru-Saikhowa, in the flood plains of the Brahmaputra in upper Assam, is a biosphere reserve that also holds "
       "national park and tiger reserve status, and it is known for the feral horses of the river islands. "
       "Wikipedia's article on Dibru-Saikhowa National Park records the biosphere reserve status, so the narrower "
       "options in the list are incomplete.",
       "উজনি অসমৰ ব্ৰহ্মপুত্ৰৰ বানপীড়িত সমতলত অৱস্থিত ডিব্ৰু-ছৈখোৱা এটা জীৱমণ্ডল সংৰক্ষিত অঞ্চল, য'ত ৰাষ্ট্ৰীয় উদ্যান আৰু "
       "ব্যাঘ্ৰ সংৰক্ষিত অঞ্চলৰ মৰ্যাদাও আছে, আৰু নদীদ্বীপৰ বনৰীয়া ঘোঁৰাৰ বাবে জনাজাত। ৱিকিপিডিয়াৰ Dibru-Saikhowa "
       "National Park প্ৰবন্ধত জীৱমণ্ডল সংৰক্ষণৰ মৰ্যাদা উল্লেখ আছে, সেয়ে তালিকাৰ সৰু বিকল্পবোৰ অসম্পূৰ্ণ।",
       "Dibru-Saikhowa National Park"),
 229: ("The Kamakhya Temple near Guwahati is dedicated to which tradition?",
       "গুৱাহাটীৰ ওচৰৰ কামাখ্যা মন্দিৰ কোন পৰম্পৰাৰ সৈতে জড়িত?",
       "Shaktism", "শাক্ত ধৰ্ম",
       [("Shaivism", "শৈৱ ধৰ্ম"), ("Vaishnavism", "বৈষ্ণৱ ধৰ্ম"), ("Jainism", "জৈন ধৰ্ম")],
       "The Kamakhya Temple on Nilachal Hill is one of the oldest Shakti Peethas and the centre of the Ambubachi Mela, "
       "so it belongs to the Shakta tradition. Wikipedia's article on the Kamakhya Temple records its Shakti Peetha "
       "status. Shaivism, Vaishnavism and Jainism are separate traditions with their own shrines.",
       "নীলাচল পাহাৰৰ কামাখ্যা মন্দিৰ প্ৰাচীনতম শক্তি পীঠসমূহৰ এটা আৰু অম্বুবাচী মেলাৰ কেন্দ্ৰ, সেয়ে ই শাক্ত পৰম্পৰাৰ। "
       "ৱিকিপিডিয়াৰ Kamakhya Temple প্ৰবন্ধত ইয়াৰ শক্তি পীঠ মৰ্যাদা উল্লেখ আছে। শৈৱ, বৈষ্ণৱ আৰু জৈন ধৰ্ম নিজৰ নিজৰ "
       "মন্দিৰ থকা পৃথক পৰম্পৰা।",
       "Kamakhya Temple"),
 256: ("The Assam Sahitya Sabha was founded in which year?", "অসম সাহিত্য সভা কোন বছৰত প্ৰতিষ্ঠা হৈছিল?",
       "1917", "1917",
       [("1889", "1889"), ("1924", "1924"), ("1947", "1947")],
       "The Assam Sahitya Sabha, the state's premier literary body, was founded in 1917 and holds its annual "
       "conference in a different district each year. Wikipedia's article on the Assam Sahitya Sabha records the "
       "1917 founding. 1889 is the year Asamiya (Assamese) was restored in the courts, so the other years do not "
       "match.",
       "অসম সাহিত্য সভা, ৰাজ্যৰ আগশাৰীৰ সাহিত্য অনুষ্ঠান, ১৯১৭ চনত প্ৰতিষ্ঠা হৈছিল আৰু প্ৰতি বছৰে বেলেগ জিলাত ইয়াৰ "
       "বাৰ্ষিক অধিৱেশন হয়। ৱিকিপিডিয়াৰ Assam Sahitya Sabha প্ৰবন্ধত ১৯১৭ চনৰ প্ৰতিষ্ঠা উল্লেখ আছে। ১৮৮৯ চনত "
       "আদালতত অসমীয়া ভাষা পুনঃপ্ৰৱৰ্তন হৈছিল, সেয়ে বাকী বছৰবোৰ মিলে নাই।",
       "Assam Sahitya Sabha"),
 257: ("How many members does the Assam Legislative Assembly have?",
       "অসম বিধানসভাৰ সদস্য সংখ্যা কিমান?",
       "126", "১২৬",
       [("114", "১১৪"), ("140", "১৪০"), ("100", "১০০")],
       "The Assam Legislative Assembly has 126 elected members, and the state sends 14 members to the Lok Sabha and "
       "7 to the Rajya Sabha. Wikipedia's article on the Assam Legislative Assembly records the 126 seats. 114 and "
       "140 belong to other state assemblies, so they do not describe Assam's house.",
       "অসম বিধানসভাত ১২৬ জন নিৰ্বাচিত সদস্য আছে, আৰু ৰাজ্যই লোকসভালৈ ১৪ জন আৰু ৰাজ্যসভালৈ ৭ জন সদস্য পঠিয়ায়। "
       "ৱিকিপিডিয়াৰ Assam Legislative Assembly প্ৰবন্ধত ১২৬ খন আসন উল্লেখ আছে। ১১৪ আৰু ১৪০ অন্য ৰাজ্যৰ বিধানসভাৰ, "
       "সেয়ে সেইবোৰে অসমৰ সদন বুজোৱা নাই।",
       "Assam Legislative Assembly"),
 258: ("Which high court has jurisdiction over Assam?", "অসমৰ ওপৰত কোন উচ্চ ন্যায়ালয়ৰ অধিকাৰক্ষেত্ৰ আছে?",
       "Gauhati High Court", "গুৱাহাটী উচ্চ ন্যায়ালয়",
       [("Calcutta High Court", "কলিকতা উচ্চ ন্যায়ালয়"), ("Patna High Court", "পাটনা উচ্চ ন্যায়ালয়"),
        ("Meghalaya High Court", "মেঘালয় উচ্চ ন্যায়ালয়")],
       "The Gauhati High Court, established in 1948, is the high court for Assam and also serves Nagaland, Mizoram "
       "and Arunachal Pradesh through its benches. Wikipedia's article on the Gauhati High Court records that "
       "jurisdiction. The Calcutta, Patna and Meghalaya high courts belong to other states, so they do not cover "
       "Assam.",
       "১৯৪৮ চনত স্থাপিত গুৱাহাটী উচ্চ ন্যায়ালয় অসমৰ উচ্চ ন্যায়ালয়, আৰু ইয়াৰ খণ্ডপীঠৰ জৰিয়তে নাগালেণ্ড, মিজোৰাম আৰু "
       "অৰুণাচল প্ৰদেশো পৰিচালনা কৰে। ৱিকিপিডিয়াৰ Gauhati High Court প্ৰবন্ধত এই অধিকাৰক্ষেত্ৰ উল্লেখ আছে। কলিকতা, "
       "পাটনা আৰু মেঘালয় উচ্চ ন্যায়ালয় অন্য ৰাজ্যৰ, সেয়ে সেইবোৰে অসমক সামৰি নলয়।",
       "Gauhati High Court"),
 272: ("Orang National Park of Assam is now named after which leader?",
       "অসমৰ ওৰাং ৰাষ্ট্ৰীয় উদ্যান এতিয়া কোন নেতাৰ নামেৰে নামকৰণ কৰা হৈছে?",
       "Rajiv Gandhi", "ৰাজীৱ গান্ধী",
       [("Indira Gandhi", "ইন্দিৰা গান্ধী"), ("Jawaharlal Nehru", "জৱাহৰলাল নেহৰু"),
        ("Lal Bahadur Shastri", "লাল বাহাদুৰ শাস্ত্ৰী")],
       "Orang National Park, on the north bank of the Brahmaputra in Darrang and Sonitpur, was renamed Rajiv Gandhi "
       "Orang National Park in 1992 and is known for its rhino and pygmy hog population. Wikipedia's article on "
       "Orang National Park records the renaming. Indira Gandhi, Jawaharlal Nehru and Lal Bahadur Shastri have no "
       "park of this name in Assam.",
       "দৰং আৰু শোণিতপুৰত ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰে অৱস্থিত ওৰাং ৰাষ্ট্ৰীয় উদ্যানৰ নাম ১৯৯২ চনত ৰাজীৱ গান্ধী ওৰাং ৰাষ্ট্ৰীয় "
       "উদ্যান কৰা হৈছিল, আৰু ই গঁড় আৰু পিগমি হগৰ বাবে জনাজাত। ৱিকিপিডিয়াৰ Orang National Park প্ৰবন্ধত নাম সলনিৰ কথা "
       "উল্লেখ আছে। ইন্দিৰা গান্ধী, জৱাহৰলাল নেহৰু আৰু লাল বাহাদুৰ শাস্ত্ৰীৰ নামত অসমত এনে উদ্যান নাই।",
       "Orang National Park"),
}


def main():
    data = json.load(open(P, encoding='utf8'))
    done = 0
    for slot, (sen, sas, cen, cas, dist, een, eas, art) in FIX.items():
        q = data[slot]
        idx = q['correct']
        opts = [{'en': cen, 'as': cas}] + [{'en': d[0], 'as': d[1]} for d in dist]
        opts = opts[:1] + opts[1:]
        # keep the slot's index: move the correct option to idx, others fill the rest
        rest = [o for o in opts[1:]]
        final = rest[:idx] + [{'en': cen, 'as': cas}] + rest[idx:]
        q['q'] = {'en': sen, 'as': sas}
        q['options'] = final
        q['correct'] = idx
        q['explanation'] = {'en': een + f" The fact is recorded in Wikipedia's article on {art}.",
                            'as': eas + f" এই তথ্য ৱিকিপিডিয়াৰ {art} প্ৰবন্ধত পৰীক্ষা কৰা হৈছে।"}
        done += 1
    open(P, 'w', encoding='utf8').write(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print('slots rebuilt:', done)


if __name__ == '__main__':
    main()
