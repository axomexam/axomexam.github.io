"""Batch 858 data, rows 0-24: passage, options, translations and reasoning."""
ROWS_A = [
 ("All the windows in the hall were shut, yet the floor was wet.",
  "হলটোৰ সকলো খিৰিকী বন্ধ আছিল, তথাপি মজিয়া তিতি আছিল।",
  ["The windows were open", "Water came from a source inside the hall",
   "It rained heavily outside", "The floor was dry"],
  ["খিৰিকীবোৰ খোলা আছিল", "পানী হলটোৰ ভিতৰৰ উৎসৰ পৰা আহিছিল",
   "বাহিৰত বৰ বৰষুণ হৈছিল", "মজিয়া শুকান আছিল"],
  "Water came from a source inside the hall",
  "With every window shut, rain from outside could not have reached the floor, so the water must have come "
  "from inside the hall. The open-window and dry-floor options contradict the passage, and outside rain is "
  "ruled out by the shut windows.",
  "সকলো খিৰিকী বন্ধ থকাত বাহিৰৰ বৰষুণে মজিয়াত নপৰে, সেয়ে পানী হলৰ ভিতৰৰ পৰা অহা হ'ব। খোলা খিৰিকী আৰু "
  "শুকান মজিয়াৰ বিকল্পই অনুচ্ছেদৰ বিৰোধী, আৰু বন্ধ খিৰিকীয়ে বাহিৰৰ বৰষুণক অস্বীকাৰ কৰে।"),
 ("Every student in the class passed, but only one student scored full marks.",
  "শ্ৰেণীৰ প্ৰতিজন ছাত্ৰ-ছাত্ৰীয়ে উত্তীৰ্ণ হ'ল, কিন্তু মাত্ৰ এজনেহে পূৰ্ণ নম্বৰ পালে।",
  ["Most students scored less than full marks", "Every student scored full marks",
   "No student passed", "The class had only one student"],
  ["বেছিভাগ ছাত্ৰ-ছাত্ৰীয়ে পূৰ্ণ নম্বৰতকৈ কম পালে", "প্ৰতিজন ছাত্ৰ-ছাত্ৰীয়ে পূৰ্ণ নম্বৰ পালে",
   "কোনো ছাত্ৰ-ছাত্ৰীয়ে উত্তীৰ্ণ নহ'ল", "শ্ৰেণীত মাত্ৰ এজন ছাত্ৰ আছিল"],
  "Most students scored less than full marks",
  "If only one student reached full marks while everyone passed, the rest passed with marks below the "
  "maximum. That rules out the option that everyone scored full marks and the option that nobody passed, and "
  "the passage never fixes the size of the class.",
  "মাত্ৰ এজনে পূৰ্ণ নম্বৰ পাই আৰু বাকী সকলো উত্তীৰ্ণ হোৱাৰ অৰ্থ, বাকীসকলে পূৰ্ণ নম্বৰতকৈ কম লৈ উত্তীৰ্ণ হৈছে। "
  "ই সকলে পূৰ্ণ নম্বৰ পোৱা আৰু কোনো উত্তীৰ্ণ নোহোৱা বিকল্প দুয়োটাকে অস্বীকাৰ কৰে, আৰু শ্ৰেণীৰ সংখ্যা অনুচ্ছেদত নাই।"),
 ("The shop was open, but the lights were off and the door was locked from outside.",
  "দোকানখন খোলা আছিল, কিন্তু পোহৰ বন্ধ আছিল আৰু দুৱাৰটো বাহিৰৰ পৰা তলা লগোৱা আছিল।",
  ["The shopkeeper was not inside the shop", "The shop was closed for the day",
   "The lights had been removed", "The shop had no customers"],
  ["দোকানীয়ে দোকানৰ ভিতৰত নাছিল", "দোকানখন দিনটোৰ বাবে বন্ধ আছিল",
   "পোহৰবোৰ আঁতৰাই লোৱা হৈছিল", "দোকানত কোনো গ্ৰাহক নাছিল"],
  "The shopkeeper was not inside the shop",
  "A door locked from the outside cannot be locked by a person still inside, so the shopkeeper must have been "
  "away. The passage says the shop was open, which rules out the closed-for-the-day option, and nothing is "
  "said about customers.",
  "বাহিৰৰ পৰা তলা লগোৱা দুৱাৰ ভিতৰত থকা মানুহে লগাব নোৱাৰে, সেয়ে দোকানী তাত নাছিল। অনুচ্ছেদত দোকান খোলা বুলি "
  "কোৱা হৈছে, সেয়ে দিনটোৰ বাবে বন্ধৰ বিকল্প ভুল, আৰু গ্ৰাহকৰ কথা একো নাই।"),
 ("Ravi reached the station at 9:05, but the train had already left at 9:00.",
  "ৰৱিয়ে 9:05 বজাত ষ্টেচনত উপনীত হ'ল, কিন্তু ৰে'লগাড়ীখনে 9:00 বজাতেই এৰি দিছিল।",
  ["Ravi was late for the train", "The train was late", "Ravi reached before the train left",
   "The train never came"],
  ["ৰৱি ৰে'লগাড়ীৰ বাবে দেৰি হৈছিল", "ৰে'লগাড়ীখন দেৰি হৈছিল", "ৰৱি ৰে'ল এৰাৰ আগতে উপনীত হৈছিল",
   "ৰে'লগাড়ীখন কেতিয়াও নাহিল"],
  "Ravi was late for the train",
  "The train left at nine and Ravi arrived five minutes after that, so he missed it by five minutes. The "
  "options about a late train, an early arrival and a train that never came each contradict one of the two "
  "times given.",
  "ৰে'ল ন বজাত এৰি গৈছিল আৰু ৰৱি পাঁচ মিনিট পিছতহে আহি পালে, সেয়ে তেওঁ পাঁচ মিনিটৰ বাবে ৰে'ল ধৰিব নোৱাৰিলে। "
  "দেৰি ৰে'ল, আগতে উপনীত হোৱা আৰু ৰে'ল নহা — এই তিনিওটা বিকল্পই দিয়া সময়ৰ সৈতে নিমিলে।"),
 ("The plant was watered daily, but it withered within a week.",
  "গছজোপাক দৈনিক পানী দিয়া হৈছিল, কিন্তু সপ্তাহৰ ভিতৰতে শুকাই গ'ল।",
  ["Water alone was not enough for the plant", "The plant was never watered",
   "Water harms every plant", "The plant was kept in sunlight"],
  ["গছজোপাৰ বাবে কেৱল পানীয়েই যথেষ্ট নাছিল", "গছজোপাক কেতিয়াও পানী দিয়া হোৱা নাছিল",
   "পানীয়ে প্ৰতিটো গছৰ ক্ষতি কৰে", "গছজোপাক ৰ'দত ৰখা হৈছিল"],
  "Water alone was not enough for the plant",
  "Since the plant was watered every day and still dried up, something other than water must have been "
  "missing, such as light, soil or drainage. The passage rules out the never-watered option, and the other two "
  "are sweeping claims the passage does not support.",
  "গছজোপাক প্ৰতিদিনে পানী দিও শুকাই যোৱাৰ অৰ্থ, পানীৰ বাহিৰে পোহৰ, মাটি বা নিষ্কাশনৰ দৰে আন কিবা এটাৰ অভাৱ "
  "আছিল। পানী নিদিয়াৰ বিকল্প অনুচ্ছেদে অস্বীকাৰ কৰে, আৰু বাকী দুয়োটা অতিৰঞ্জিত দাবী।"),
 ("The road was dry in the morning, but by evening it was covered with leaves.",
  "ৰাতিপুৱা পথ শুকান আছিল, কিন্তু সন্ধিয়া পৰা পাতৰে ঢাকি পেলালে।",
  ["A strong wind blew during the day", "It rained heavily during the day",
   "Someone swept the leaves onto the road", "The trees were cut down"],
  ["দিনটোত বতাহ জোৰে বলিছিল", "দিনটোত বৰ বৰষুণ হৈছিল",
   "কোনোবাই পাতবোৰ পথত বাঢ়ি পেলাইছিল", "গছবোৰ কাটি পেলোৱা হৈছিল"],
  "A strong wind blew during the day",
  "Leaves reach the road from the trees above, and a dry road that fills with leaves points to wind rather "
  "than rain. Heavy rain would have left the road wet, and nothing in the passage suggests sweeping or "
  "felling.",
  "ওপৰৰ গছৰ পৰাই পাত পথত পৰে, আৰু শুকান পথত পাত জমা হোৱাই বৰষুণৰ সলনি বতাহৰ সূচক। বৰ বৰষুণে পথ তিতা কৰি "
  "থলেহেঁতেন, আৰু বাঢ়ি পেলোৱা বা গছ কটাৰ কথা অনুচ্ছেদত নাই।"),
 ("All the guests arrived before noon, yet the lunch was served at 3 p.m.",
  "সকলো অতিথি দুপৰীয়াৰ আগতে আহি পালে, তথাপি দুপৰীয়াৰ আহাৰ 3 বজাত পৰিবেশন কৰা হ'ল।",
  ["There was a delay in preparing the food", "The guests arrived late",
   "The lunch was served before noon", "No guest came for lunch"],
  ["আহাৰ প্ৰস্তুত কৰাত পলম হৈছিল", "অতিথিসকল দেৰি আহিছিল",
   "দুপৰীয়াৰ আহাৰ দুপৰীয়াৰ আগতে পৰিবেশন কৰা হৈছিল", "দুপৰীয়াৰ আহাৰলৈ কোনো অতিথি অহা নাছিল"],
  "There was a delay in preparing the food",
  "Everyone was present from before noon, so the three-hour gap before the meal cannot be blamed on the "
  "guests; it points to the kitchen running behind. The late-arrival and early-lunch options contradict the "
  "passage, and the guests clearly did come.",
  "সকলোৱে দুপৰীয়াৰ আগতে উপস্থিত আছিল, সেয়ে আহাৰৰ আগৰ তিনি ঘণ্টাৰ ব্যৱধানৰ বাবে অতিথিক দোষ দিব নোৱাৰি; ই "
  "ৰন্ধা-বঢ়াত পলম হোৱাৰ সূচক। দেৰি অহা আৰু আগতে পৰিবেশনৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু অতিথি অহাই আছিল।"),
 ("Amit's shop sells only vegetables, but today he sold a large number of fruits.",
  "অমিতৰ দোকানত কেৱল পাচলি বিক্ৰী হয়, কিন্তু আজি তেওঁ বহু পৰিমাণে ফল বিক্ৰী কৰিলে।",
  ["Amit may have started selling fruits as well", "Amit has stopped selling vegetables",
   "Fruits are cheaper than vegetables", "Amit sold no vegetables today"],
  ["অমিতে ফলো বিক্ৰী কৰিবলৈ আৰম্ভ কৰি থাকিব পাৰে", "অমিতে পাচলি বিক্ৰী কৰা বন্ধ কৰি দিছে",
   "ফল পাচলিতকৈ সস্তা", "অমিতে আজি কোনো পাচলি বিক্ৰী কৰা নাই"],
  "Amit may have started selling fruits as well",
  "A shop that sells only vegetables could not have fruits on the counter unless something changed, and "
  "adding a line is the cautious reading. The passage does not say he stopped selling vegetables, says nothing "
  "about prices, and does not claim he sold no vegetables.",
  "কেৱল পাচলি বিক্ৰী কৰা দোকানত কিবা সলনি নোহোৱাকৈ ফল নাথাকে, আৰু নতুন সামগ্ৰী যোগ দিয়াটোৱেই সংযত অনুমান। "
  "পাচলি বিক্ৰী বন্ধ, মূল্যৰ তুলনা বা আজি পাচলি নবিক্ৰীৰ কথা অনুচ্ছেদত নাই।"),
 ("The bus was full, but every passenger had a seat.",
  "বাছখন ভৰি আছিল, কিন্তু প্ৰতিজন যাত্ৰীয়ে আসন পালে।",
  ["The bus had as many seats as passengers", "The bus had no seats",
   "Some passengers were standing", "The bus was empty"],
  ["বাছত যাত্ৰীৰ সংখ্যাৰ সমান আসন আছিল", "বাছত কোনো আসন নাছিল",
   "কিছু যাত্ৰীয়ে থিয় হৈ আছিল", "বাছখন খালী আছিল"],
  "The bus had as many seats as passengers",
  "A full bus in which nobody stands means the seats ran out exactly at the last passenger, so seats and "
  "passengers matched. The standing-passenger and empty-bus options contradict the passage, and it clearly had "
  "seats.",
  "ভৰা বাছত কোনেও থিয় নাথাকিলে বুঝা যায়, শেষ যাত্ৰীজনলৈকে ঠিক ঠাই আছিল, সেয়ে আসন আৰু যাত্ৰীৰ সংখ্যা সমান। "
  "থিয় হোৱা আৰু খালী বাছৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু বাছত আসন আছিলেই।"),
 ("Meera studied for six hours daily, yet her marks did not improve.",
  "মীৰাই দৈনিক ছয় ঘণ্টা পঢ়িছিল, তথাপি তাইৰ নম্বৰ বঢ়া নাছিল।",
  ["Her study method may not have been effective", "She studied for only one hour daily",
   "She did not appear for the examination", "Her marks fell sharply"],
  ["তাইৰ পঢ়াৰ পদ্ধতি কাৰ্যকৰী নাছিল", "তাই দৈনিক মাত্ৰ এঘণ্টা পঢ়িছিল",
   "তাই পৰীক্ষাত বহা নাছিল", "তাইৰ নম্বৰ বৰকৈ কমি গৈছিল"],
  "Her study method may not have been effective",
  "Long hours without better marks suggest the time was spent ineffectively rather than that too little was "
  "done. The one-hour and absent-from-exam options contradict the passage, and the passage says the marks did "
  "not rise, not that they crashed.",
  "দীঘল সময় পঢ়িও নম্বৰ নবঢ়াৰ অৰ্থ, সময় কম দিয়াৰ সলনি পঢ়াৰ ধৰণ ফলপ্ৰসূ নাছিল। এঘণ্টা পঢ়া আৰু পৰীক্ষাত নবহাৰ "
  "বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু অনুচ্ছেদত নম্বৰ নবঢ়াৰ কথা, কমি যোৱাৰ কথা নাই।"),
 ("The village had many wells, but people walked two kilometres for water.",
  "গাঁওখনত বহু কুঁৱা আছিল, কিন্তু মানুহে পানীৰ বাবে দুই কিলোমিটাৰ খোজ কাঢ়িছিল।",
  ["The wells had dried up or were unusable", "The village had only one well",
   "The people disliked their own village", "There was no water anywhere nearby"],
  ["কুঁৱাবোৰ শুকাই গৈছিল বা ব্যৱহাৰৰ অনুপযুক্ত আছিল", "গাঁওখনত মাত্ৰ এটা কুঁৱা আছিল",
   "মানুহে নিজৰ গাঁও অপছন্দ কৰিছিল", "ওচৰে-পাঁজৰে ক'তো পানী নাছিল"],
  "The wells had dried up or were unusable",
  "Nobody walks two kilometres past many wells unless those wells give no usable water, so dried or spoiled "
  "wells is the inference. The passage says many wells, not one, and it never says water was absent "
  "everywhere.",
  "বহু কুঁৱা থাকিও কোনেও দুই কিলোমিটাৰ নাখোজে, যদি সেই কুঁৱাবোৰে ব্যৱহাৰযোগ্য পানী নিদিয়ে, সেয়ে কুঁৱা শুকোৱা "
  "বা নষ্ট হোৱাটোৱেই সিদ্ধান্ত। অনুচ্ছেদত বহু কুঁৱাৰ কথা, আৰু ক'তো পানী নথকাৰ কথা নাই।"),
 ("The team practised in the morning, but the match was held at night.",
  "দলটোৱে ৰাতিপুৱা অনুশীলন কৰিছিল, কিন্তু খেল ৰাতি অনুষ্ঠিত হৈছিল।",
  ["The team had to adjust to playing under lights", "The team did not practise at all",
   "The match was cancelled", "The morning practice was longer than the match"],
  ["দলটোৱে পোহৰত খেলাৰ অভ্যাস কৰিবলগীয়া হৈছিল", "দলটোৱে একো অনুশীলন কৰা নাছিল",
   "খেলখন বাতিল কৰা হৈছিল", "ৰাতিপুৱাৰ অনুশীলন খেলতকৈ দীঘল আছিল"],
  "The team had to adjust to playing under lights",
  "Morning practice and a night match differ in light and in body rhythm, so the side had to adapt to "
  "conditions it had not trained in. The passage states that practice did happen and that the match was held, "
  "and it says nothing about the length of either.",
  "ৰাতিপুৱাৰ অনুশীলন আৰু ৰাতিৰ খেলৰ পোহৰ আৰু শৰীৰৰ গতি বেলেগ, সেয়ে দলে যাৰ বাবে সাজু হোৱা নাই তালৈ নিজকে "
  "খাপ খুৱাবলগীয়া হৈছিল। অনুচ্ছেদত অনুশীলন হোৱা আৰু খেল অনুষ্ঠিত হোৱাৰ কথা আছে, দৈৰ্ঘ্যৰ কথা নাই।"),
 ("The teacher praised Rohan, but Rohan had not spoken in class.",
  "শিক্ষকে ৰোহনক প্ৰশংসা কৰিলে, কিন্তু ৰোহনে শ্ৰেণীত কথা পতা নাছিল।",
  ["Rohan may have done good work outside class", "The teacher praised the wrong student",
   "Rohan never attended the class", "Rohan was punished by the teacher"],
  ["ৰোহনে শ্ৰেণীৰ বাহিৰত ভাল কাম কৰি থাকিব পাৰে", "শিক্ষকে ভুল ছাত্ৰক প্ৰশংসা কৰিলে",
   "ৰোহনে শ্ৰেণীত কেতিয়াও নাছিল", "শিক্ষকে ৰোহনক শাস্তি দিলে"],
  "Rohan may have done good work outside class",
  "Praise has to rest on something the teacher saw, and if it was not classroom speaking it was probably work "
  "done elsewhere, such as homework or a project. The passage says the teacher praised him, so the "
  "wrong-student and punishment options contradict it, and attendance is never questioned.",
  "প্ৰশংসাৰ আঁৰত শিক্ষকে দেখা কিবা এটা থাকিব লাগে, আৰু সেয়া শ্ৰেণীত কথা পতা নহ'লে গৃহকৰ্ম বা প্ৰকল্পৰ দৰে আন "
  "কাম হ'ব পাৰে। শিক্ষকে প্ৰশংসা কৰিছে বুলি কোৱা আছে, সেয়ে ভুল ছাত্ৰ আৰু শাস্তিৰ বিকল্প বিৰোধী, উপস্থিতিৰ প্ৰশ্ন নাই।"),
 ("The lights in the office were on all night, but no one was seen inside.",
  "কাৰ্যালয়ৰ পোহৰ ৰাতিটো জ্বলি আছিল, কিন্তু ভিতৰত কোনেও নেদেখিলে।",
  ["Someone may have forgotten to switch off the lights", "The office had no lights",
   "The office was closed for ever", "The lights were switched off at midnight"],
  ["কোনোবাই পোহৰ নুমুৱাবলৈ পাহৰি থাকিব পাৰে", "কাৰ্যালয়ত পোহৰ নাছিল",
   "কাৰ্যালয়খন চিৰদিনৰ বাবে বন্ধ হ'ল", "মাজনিশা পোহৰ নুমুৱাই দিয়া হৈছিল"],
  "Someone may have forgotten to switch off the lights",
  "Lights burning with nobody inside usually mean the last person out forgot the switch. The passage says the "
  "lights were on, so the no-lights and switched-off-at-midnight options fail, and one night's observation says "
  "nothing about the office closing for ever.",
  "ভিতৰত কোনেও নাথাকি পোহৰ জ্বলি থকাৰ অৰ্থ সাধাৰণতে, শেষত ওলোৱা মানুহজনে নুমুৱাবলৈ পাহৰিছিল। পোহৰ জ্বলি "
  "আছিল বুলি কোৱা আছে, সেয়ে পোহৰ নথকা আৰু মাজনিশা নুমুৱোৱা বিকল্প ভুল, আৰু এৰাতিৰ পৰ্যবেক্ষণে কাৰ্যালয় চিৰদিন বন্ধৰ কথা নকয়।"),
 ("The market was crowded, but the shops had few goods on display.",
  "বজাৰখন ভিৰেৰে ভৰা আছিল, কিন্তু দোকানবোৰত দেখুৱাবলৈ সামগ্ৰী কম আছিল।",
  ["The goods may have been sold out", "The market had no customers",
   "The shops were closed", "The goods were too heavy to display"],
  ["সামগ্ৰীবোৰ বিক্ৰী হৈ যাব পাৰে", "বজাৰত কোনো গ্ৰাহক নাছিল",
   "দোকানবোৰ বন্ধ আছিল", "সামগ্ৰী দেখুৱাবলৈ অতি গধুৰ আছিল"],
  "The goods may have been sold out",
  "A crowded market with empty shelves fits a day of heavy buying, which left little on display. The "
  "no-customers and closed-shop options contradict the crowd, and the passage gives no reason to think weight "
  "was the problem.",
  "ভিৰেৰে ভৰা বজাৰত তাক খালী থকাটো ভাল বিক্ৰীৰ দিনৰ সৈতে মিলে, যাৰ ফলত দেখুৱাবলৈ কম থাকিল। গ্ৰাহক নথকা আৰু "
  "দোকান বন্ধৰ বিকল্প ভিৰৰ সৈতে বিৰোধী, আৰু ওজনৰ কথা অনুচ্ছেদত নাই।"),
 ("Rita took an umbrella, but it did not rain.",
  "ৰীতাই ছাতি লৈ গৈছিল, কিন্তু বৰষুণ নহ'ল।",
  ["Rita expected rain", "Rita wanted to sell the umbrella", "It rained heavily",
   "Rita forgot her umbrella at home"],
  ["ৰীতাই বৰষুণ হোৱাৰ আশা কৰিছিল", "ৰীতাই ছাতি বিক্ৰী কৰিব বিচাৰিছিল", "বৰ বৰষুণ হৈছিল",
   "ৰীতাই ছাতি ঘৰতে পাহৰি গৈছিল"],
  "Rita expected rain",
  "An umbrella is carried when rain is thought likely, so carrying one shows her expectation even though the "
  "rain never came. The heavy-rain and forgot-at-home options contradict the passage, and it gives no hint of "
  "selling.",
  "বৰষুণ হোৱাৰ সম্ভাৱনা ভাবিলে ছাতি লোৱা হয়, সেয়ে বৰষুণ নহ'লেও ছাতি লৈ যোৱাই তাইৰ আশাৰ প্ৰমাণ। বৰ বৰষুণ আৰু "
  "ঘৰতে পাহৰাৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু বিক্ৰীৰ কোনো ইংগিত নাই।"),
 ("The library was silent, but a book had fallen on the floor.",
  "পুথিভঁৰাল নীৰৱ আছিল, কিন্তু এখন কিতাপ মজিয়াত পৰি আছিল।",
  ["The book fell without anyone noticing", "The library was full of noise",
   "Someone shouted in the library", "There were no books in the library"],
  ["কিতাপখন কোনেও নজনাকৈ পৰিছিল", "পুথিভঁৰালত হুলস্থুল আছিল",
   "কোনোবাই পুথিভঁৰালত চিঞৰিছিল", "পুথিভঁৰালত কোনো কিতাপ নাছিল"],
  "The book fell without anyone noticing",
  "In a silent room a falling book would normally be heard and picked up at once, so the book lying there "
  "means the fall went unnoticed. The noise and shouting options contradict the silence, and the passage "
  "mentions a book, so the library had books.",
  "নীৰৱ কোঠাত কিতাপ পৰিলে সাধাৰণতে শব্দ শুনি লগে লগে তুলি লোৱা হয়, সেয়ে কিতাপখন পৰি থকাৰ অৰ্থ পতনটো "
  "কাৰো মনত নপৰিল। হুলস্থুল আৰু চিঞৰৰ বিকল্প নীৰৱতাৰ বিৰোধী, আৰু কিতাপৰ উল্লেখ থকাত পুথিভঁৰালত কিতাপ আছিল।"),
 ("The train was on time, but the passengers were still waiting.",
  "ৰে'লগাড়ীখন সময়মতে আহিল, কিন্তু যাত্ৰীসকল এতিয়াও ৰৈ আছিল।",
  ["The passengers were waiting for a different train", "The train had been cancelled",
   "The passengers had already left", "The station was closed"],
  ["যাত্ৰীসকলে আন এখন ৰে'লৰ বাবে ৰৈ আছিল", "ৰে'লগাড়ীখন বাতিল কৰা হৈছিল",
   "যাত্ৰীসকল ইতিমধ্যে গুচি গৈছিল", "ষ্টেচন বন্ধ আছিল"],
  "The passengers were waiting for a different train",
  "If the train came on time and they did not board, their wait must be for some other service. The cancelled "
  "and already-left options contradict the passage, and a station where a train arrives is plainly open.",
  "ৰে'ল সময়মতে আহিল আৰু তেওঁলোকে নুবুৰালে, তেন্তে তেওঁলোকৰ ৰৈ থকা আন এখন ৰে'লৰ বাবেই। বাতিল আৰু গুচি যোৱাৰ "
  "বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু ৰে'ল অহা ষ্টেচন মুকলিয়েই।"),
 ("The field was green, but the farmer had not sown any seed.",
  "পথাৰখন সেউজীয়া আছিল, কিন্তু কৃষকে কোনো গুটি সিঁচা নাছিল।",
  ["The grass grew on its own", "The farmer sowed seeds secretly", "The field was covered with water",
   "The field had been harvested"],
  ["ঘাঁহ নিজে নিজে গজি উঠিছিল", "কৃষকে গোপনে গুটি সিঁচিছিল", "পথাৰখন পানীৰে ঢাকি আছিল",
   "পথাৰৰ শস্য চপোৱা হৈছিল"],
  "The grass grew on its own",
  "Green cover without sowing means vegetation came up by itself, as weeds and grass do. The secret-sowing "
  "option adds a fact the passage does not give, standing water would not make a field look green with "
  "plants, and a harvested field would not be green.",
  "নুসিঁচাকৈ সেউজীয়া হোৱাৰ অৰ্থ, ঘাঁহ-বনৰ দৰে উদ্ভিদ নিজে নিজে গজি উঠিছে। গোপনে সিঁচাৰ কথা অনুচ্ছেদত নাই, ৰৈ "
  "থকা পানীয়ে গছৰ সেউজীয়া ৰূপ নিদিয়ে, আৰু চপোৱা পথাৰ সেউজীয়া নাথাকে।"),
 ("The children were laughing, but the teacher was not present.",
  "ল'ৰা-ছোৱালীবোৰে হাঁহি আছিল, কিন্তু শিক্ষক উপস্থিত নাছিল।",
  ["The children were enjoying their free time", "The children were being punished",
   "The teacher was laughing with them", "The children were studying quietly"],
  ["ল'ৰা-ছোৱালীবোৰে মুক্ত সময় উপভোগ কৰি আছিল", "ল'ৰা-ছোৱালীবোৰক শাস্তি দিয়া হৈছিল",
   "শিক্ষকে তেওঁলোকৰ সৈতে হাঁহি আছিল", "ল'ৰা-ছোৱালীবোৰে মনে মনে পঢ়ি আছিল"],
  "The children were enjoying their free time",
  "Laughter with no teacher in the room points to a break being enjoyed rather than a lesson. The punishment "
  "and studying-quietly options do not fit laughter, and the passage says the teacher was absent.",
  "কোঠাত শিক্ষক নাথাকি হাঁহি থকাৰ অৰ্থ, পাঠৰ সলনি বিৰতি উপভোগ কৰা। শাস্তি আৰু মনে মনে পঢ়াৰ বিকল্প হাঁহিৰ "
  "সৈতে নিমিলে, আৰু শিক্ষক অনুপস্থিত বুলি কোৱা আছে।"),
 ("The road sign said 'Hospital ahead', but no building was visible.",
  "পথৰ চিনত লিখা আছিল 'আগত চিকিৎসালয়', কিন্তু কোনো ভৱন দেখা নগ'ল।",
  ["The hospital may be further ahead", "The sign was written by mistake",
   "The hospital had been demolished", "The road ended there"],
  ["চিকিৎসালয়খন আৰু কিছু আগত থাকিব পাৰে", "চিনখন ভুলকৈ লিখা হৈছিল",
   "চিকিৎসালয়খন ভাঙি পেলোৱা হৈছিল", "পথটো তাতে শেষ হৈছিল"],
  "The hospital may be further ahead",
  "A sign announcing something ahead does not promise that it is visible from the sign, so the building is "
  "probably beyond the bend or the rise. The mistaken-sign and demolished options read more into the passage "
  "than it says, and nothing suggests the road ends.",
  "আগত কিবা আছে বুলি জনোৱা চিনে চিনৰ পৰাই দেখা যাব বুলি নকয়, সেয়ে ভৱনটো ঘূৰণ বা ওখ ঠাইৰ পিছফালে থাকিব "
  "পাৰে। ভুল চিন আৰু ভাঙি পেলোৱাৰ বিকল্পই অনুচ্ছেদত নথকা কথা ধৰি লয়, আৰু পথ শেষ হোৱাৰ ইংগিত নাই।"),
 ("The festival was celebrated, but no fireworks were used.",
  "উৎসৱ পালন কৰা হ'ল, কিন্তু কোনো আতচবাজী ব্যৱহাৰ কৰা নহ'ল।",
  ["Fireworks are not essential to a celebration", "The festival was cancelled",
   "The fireworks were burnt before the festival", "The festival was celebrated twice"],
  ["আতচবাজী উদযাপনৰ অত্যাৱশ্যক অংশ নহয়", "উৎসৱ বাতিল কৰা হৈছিল",
   "উৎসৱৰ আগতেই আতচবাজী জ্বলোৱা হৈছিল", "উৎসৱ দুবাৰ পালন কৰা হৈছিল"],
  "Fireworks are not essential to a celebration",
  "The passage shows a festival going ahead with no fireworks at all, which proves that fireworks are not a "
  "necessary part of a celebration. The cancelled option contradicts the passage, and the twice-celebrated and "
  "burnt-earlier options add events the passage never mentions.",
  "অনুচ্ছেদে দেখুৱায়, আতচবাজী একেবাৰে নোহোৱাকৈও উৎসৱ আগবাঢ়ে, সেয়ে আতচবাজী উদযাপনৰ অত্যাৱশ্যক অংশ নহয়। "
  "বাতিলৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু দুবাৰ পালন বা আগতে জ্বলোৱাৰ কথা অনুচ্ছেদত নাই।"),
 ("The well was deep, but the bucket touched the water easily.",
  "কুঁৱাটো গভীৰ আছিল, কিন্তু বাল্টিটোৱে সহজেই পানী পালে।",
  ["The water level in the well was high", "The well had no water",
   "The bucket was very short", "The well was shallow"],
  ["কুঁৱাৰ পানীৰ স্তৰ ওখ আছিল", "কুঁৱাত পানী নাছিল",
   "বাল্টিটো অতি চুটি আছিল", "কুঁৱাটো অগভীৰ আছিল"],
  "The water level in the well was high",
  "A deep well normally means a long rope, so a bucket meeting water at once shows the water was standing high "
  "in it. The no-water and shallow-well options contradict the passage, and a short bucket would not reach "
  "deeper water.",
  "গভীৰ কুঁৱাত সাধাৰণতে দীঘল ৰছী লাগে, সেয়ে বাল্টিয়ে লগে লগে পানী পোৱাৰ অৰ্থ পানীৰ স্তৰ ওখ আছিল। পানী নথকা "
  "আৰু অগভীৰ কুঁৱাৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু চুটি বাল্টিয়ে গভীৰ পানী নাপায়।"),
 ("The school bell rang, but the students did not leave the classroom.",
  "বিদ্যালয়ৰ ঘণ্টা বাজিল, কিন্তু ছাত্ৰ-ছাত্ৰীয়ে শ্ৰেণীকোঠা এৰি নগ'ল।",
  ["The bell may not have been the closing bell", "The students did not hear the bell",
   "The school had no bell", "The classroom was empty"],
  ["ঘণ্টাটো ছুটীৰ ঘণ্টা নাছিল", "ছাত্ৰ-ছাত্ৰীয়ে ঘণ্টা শুনা নাছিল",
   "বিদ্যালয়ত ঘণ্টা নাছিল", "শ্ৰেণীকোঠা খালী আছিল"],
  "The bell may not have been the closing bell",
  "A bell rings for many reasons, and students stay put when it signals a period change rather than the end of "
  "the day, so that is the natural inference. The passage says the bell rang and the students were in the "
  "room, which rules out the other three.",
  "ঘণ্টা বহু কাৰণত বাজে, আৰু দিনৰ শেষৰ সলনি পাঠ সলোৱাৰ ঘণ্টা হ'লে ছাত্ৰ-ছাত্ৰী বহি থাকে, সেয়ে এয়েই স্বাভাৱিক "
  "সিদ্ধান্ত। ঘণ্টা বাজিছিল আৰু ছাত্ৰ-ছাত্ৰী কোঠাত আছিল বুলি কোৱাত বাকী তিনিওটা বিকল্প অস্বীকৃত হয়।"),
 ("The river was wide, but the bridge was narrow.",
  "নদীখন বহল আছিল, কিন্তু দলংখন চুটি-পাতল আছিল।",
  ["Crossing the bridge may take time", "The bridge was wider than the river",
   "There was no bridge over the river", "The river had dried up"],
  ["দলং পাৰ হ'বলৈ সময় লাগিব পাৰে", "দলংখন নদীতকৈ বহল আছিল",
   "নদীখনৰ ওপৰত কোনো দলং নাছিল", "নদীখন শুকাই গৈছিল"],
  "Crossing the bridge may take time",
  "A narrow bridge forces people and vehicles to go through in single file or slowly, so a crossing takes "
  "longer. The wider-bridge and no-bridge options contradict the passage, and a dried-up river would not need "
  "a bridge.",
  "পাতল দলঙে মানুহ আৰু বাহনক এশাৰীকৈ বা লেহেমীয়াকৈ যাবলৈ বাধ্য কৰে, সেয়ে পাৰ হ'বলৈ সময় বেছি লাগে। বহল দলং "
  "আৰু দলং নথকাৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু শুকান নদীৰ বাবে দলঙৰ প্ৰয়োজন নহয়।"),
 ("The shopkeeper smiled, but he refused to give a discount.",
  "দোকানীয়ে মিচিকিয়াই হাঁহিলে, কিন্তু ৰেহাই দিবলৈ অস্বীকাৰ কৰিলে।",
  ["His smile did not mean he would reduce the price", "The shopkeeper was angry",
   "The goods were free", "The shopkeeper gave a large discount"],
  ["তেওঁৰ হাঁহিৰ অৰ্থ মূল্য কমোৱা নাছিল", "দোকানী খঙাল আছিল",
   "সামগ্ৰী বিনামূলীয়া আছিল", "দোকানীয়ে ডাঙৰ ৰেহাই দিলে"],
  "His smile did not mean he would reduce the price",
  "A smile is politeness, not a promise about price, and here the refusal shows the two are separate. The "
  "angry and free-goods options contradict the passage, and it says plainly that no discount was given.",
  "হাঁহি ভদ্ৰতা, মূল্যৰ প্ৰতিশ্ৰুতি নহয়, আৰু ইয়াত অস্বীকাৰে দুয়োটা বেলেগ বুলি দেখুৱায়। খঙাল আৰু বিনামূলীয়া "
  "সামগ্ৰীৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু ৰেহাই নিদিয়াৰ কথা স্পষ্ট।"),
 ("The fan was running, but the room felt hot.",
  "ফেন চলি আছিল, কিন্তু কোঠাটো গৰম লাগিছিল।",
  ["The fan alone could not cool the room", "The fan was switched off",
   "The room had no fan", "The weather was cold"],
  ["কেৱল ফেনে কোঠা ঠাণ্ডা কৰিব পৰা নাছিল", "ফেনটো বন্ধ আছিল",
   "কোঠাত ফেন নাছিল", "বতৰ ঠাণ্ডা আছিল"],
  "The fan alone could not cool the room",
  "A fan moves air but cannot remove heat, so a room can stay hot even with the fan running. The switched-off "
  "and no-fan options contradict the passage, and the passage says the room felt hot, not cold.",
  "ফেনে বায়ু চলাচল কৰায় কিন্তু তাপ আঁতৰাই নিনিয়ে, সেয়ে ফেন চলি থকা সত্ত্বেও কোঠা গৰম থাকিব পাৰে। বন্ধ আৰু "
  "ফেন নথকাৰ বিকল্প অনুচ্ছেদৰ বিৰোধী, আৰু কোঠা গৰম লাগিছিল বুলি কোৱা আছে, ঠাণ্ডা নহয়।"),
]
