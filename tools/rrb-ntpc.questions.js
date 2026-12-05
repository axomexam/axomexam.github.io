#!/usr/bin/env node
"use strict";

/* ============================================================
   axomexam — tools/rrb-ntpc.questions.js

   One bilingual sample MCQ per RRB NTPC topic (CBT-1 & CBT-2). Every
   leaf sub-category declared in tools/rrb-ntpc.structure.js must have a
   key here; tools/build-rrb-ntpc.js writes each bank to
   data/exams/rrb-ntpc/<section>/<topic>/question-001.json (or
   .../<group>/<topic>/question-001.json for a grouped section).

   The owner replaces each bank with the full set later, one file per
   question (question-002.json, question-003.json ...), which the site
   discovers automatically.
   ============================================================ */

/* Small helper so each row stays readable. */
const Q = (en, as, options, correct, expEn, expAs) => ({
  q: { en, as },
  options: options.map((o) => ({ en: o[0], as: o[1] })),
  correct,
  explanation: { en: expEn, as: expAs },
});

const QUESTIONS = {
  /* ================= General Awareness → General Science ================= */
  "biology": Q(
    "Which organelle is known as the powerhouse of the cell?",
    "কোণটো অংগাণু কোষৰ শক্তি ঘৰ বুলি জনা যায়?",
    [["Mitochondria", "মাইটোকণ্ড্ৰিয়া"], ["Ribosome", "ৰাইব'জ'ম"], ["Nucleus", "নিউক্লিয়াছ"], ["Golgi body", "গলজি বডি"]],
    0,
    "Mitochondria produce ATP through cellular respiration, so they are called the powerhouse of the cell.",
    "মাইটোকণ্ড্ৰিয়াই কোষীয় শ্বসনৰ জৰিয়তে ATP উৎপাদন কৰে, গতিকে ইয়াক কোষৰ শক্তি ঘৰ বুলি কোৱা হয়।"
  ),
  "physics": Q(
    "The SI unit of force is:",
    "বলৰ SI একক হ'ল:",
    [["Newton", "নিউটন"], ["Joule", "জুল"], ["Watt", "ৱাট"], ["Pascal", "পাস্কেল"]],
    0,
    "Force is measured in newtons (N); 1 N = 1 kg·m/s².",
    "বল নিউটন (N) ত জোখা হয়; 1 N = 1 কি.গ্ৰা.·মি./ছে.²।"
  ),
  "chemistry": Q(
    "The chemical symbol of sodium is:",
    "ছ'ডিয়ামৰ ৰাসায়নিক সংকেত হ'ল:",
    [["Na", "Na"], ["So", "So"], ["Sd", "Sd"], ["S", "S"]],
    0,
    "Sodium takes its symbol Na from its Latin name natrium.",
    "ছ'ডিয়ামে ইয়াৰ লেটিন নাম natrium ৰ পৰা Na সংকেত লয়।"
  ),

  /* ================= General Awareness → General Studies ================= */
  "ancient-history": Q(
    "The Harappan civilisation was discovered first at which site?",
    "হৰপ্পা সভ্যতা প্ৰথমে কোন ঠাইত আৱিষ্কাৰ হৈছিল?",
    [["Harappa", "হৰপ্পা"], ["Mohenjo-daro", "মহেঞ্জোদাৰো"], ["Kalibangan", "কালীবংগন"], ["Lothal", "লোথাল"]],
    0,
    "Harappa in Punjab was the first site excavated (1921), giving the civilisation its name.",
    "পঞ্জাৱৰ হৰপ্পা প্ৰথম খনন কৰা ঠাই (1921), যাৰ পৰা সভ্যতাই নাম পাইছিল।"
  ),
  "medieval-history": Q(
    "The First Battle of Panipat was fought in the year:",
    "পানীপতৰ প্ৰথম যুদ্ধ কিমান চনত হৈছিল?",
    [["1526", "1526"], ["1556", "1556"], ["1761", "1761"], ["1600", "1600"]],
    0,
    "Babur defeated Ibrahim Lodi in 1526, founding the Mughal empire in India.",
    "বাবৰে 1526 চনত ইব্ৰাহিম লোদীক পৰাজিত কৰি ভাৰতত মোগল সাম্ৰাজ্য প্ৰতিষ্ঠা কৰিছিল।"
  ),
  "modern-history": Q(
    "The Indian National Congress was founded in:",
    "ভাৰতীয় জাতীয় কংগ্ৰেছ প্ৰতিষ্ঠা হৈছিল:",
    [["1885", "1885"], ["1857", "1857"], ["1905", "1905"], ["1920", "1920"]],
    0,
    "The INC was founded in 1885; A. O. Hume was its general secretary.",
    "ভাৰতীয় জাতীয় কংগ্ৰেছ 1885 চনত প্ৰতিষ্ঠা হয়; এ. অ'. হিউম ইয়াৰ সাধাৰণ সম্পাদক আছিল।"
  ),
  "indian-geography": Q(
    "Which is the longest river of India?",
    "ভাৰতৰ আটাইতকৈ দীঘল নদী কোনখন?",
    [["Ganga", "গংগা"], ["Brahmaputra", "ব্ৰহ্মপুত্ৰ"], ["Godavari", "গোদাবৰী"], ["Yamuna", "যমুনা"]],
    0,
    "The Ganga is the longest river flowing within India, about 2,525 km long.",
    "গংগা ভাৰতৰ ভিতৰত প্ৰৱাহিত আটাইতকৈ দীঘল নদী, প্ৰায় 2,525 কি.মি. দীঘল।"
  ),
  "world-geography": Q(
    "Which is the largest ocean on Earth?",
    "পৃথিৱীৰ আটাইতকৈ ডাঙৰ মহাসাগৰ কোনটো?",
    [["Pacific Ocean", "প্ৰশান্ত মহাসাগৰ"], ["Atlantic Ocean", "আটলান্টিক মহাসাগৰ"], ["Indian Ocean", "ভাৰত মহাসাগৰ"], ["Arctic Ocean", "উত্তৰ মহাসাগৰ"]],
    0,
    "The Pacific Ocean is the largest and deepest ocean on Earth.",
    "প্ৰশান্ত মহাসাগৰ পৃথিৱীৰ আটাইতকৈ ডাঙৰ আৰু গভীৰ মহাসাগৰ।"
  ),
  "constitution": Q(
    "The Constitution of India came into force on:",
    "ভাৰতৰ সংবিধান কেতিয়াৰ পৰা বলবৎ হয়?",
    [["26 January 1950", "26 জানুৱাৰী 1950"], ["15 August 1947", "15 আগষ্ট 1947"], ["26 November 1949", "26 নৱেম্বৰ 1949"], ["2 October 1950", "2 অক্টোবৰ 1950"]],
    0,
    "The Constitution was adopted on 26 November 1949 and came into force on 26 January 1950.",
    "সংবিধান 26 নৱেম্বৰ 1949 ত গ্ৰহণ কৰা হৈছিল আৰু 26 জানুৱাৰী 1950 ত বলবৎ হয়।"
  ),
  "governance": Q(
    "Who is the constitutional head of the Indian Union?",
    "ভাৰতীয় সংঘৰ সাংবিধানিক মুৰব্বী কোন?",
    [["President", "ৰাষ্ট্ৰপতি"], ["Prime Minister", "প্ৰধানমন্ত্ৰী"], ["Chief Justice", "প্ৰধান ন্যায়াধীশ"], ["Speaker", "অধ্যক্ষ"]],
    0,
    "The President is the constitutional head of state; the Prime Minister heads the government.",
    "ৰাষ্ট্ৰপতি ৰাষ্ট্ৰৰ সাংবিধানিক মুৰব্বী; প্ৰধানমন্ত্ৰীয়ে চৰকাৰৰ নেতৃত্ব দিয়ে।"
  ),
  "indian-economy": Q(
    "The Reserve Bank of India was established in:",
    "ভাৰতীয় ৰিজাৰ্ভ বেংক কেতিয়া স্থাপন হৈছিল?",
    [["1935", "1935"], ["1947", "1947"], ["1950", "1950"], ["1969", "1969"]],
    0,
    "The RBI was established on 1 April 1935 under the RBI Act, 1934.",
    "আৰ.বি.আই. 1935 চনৰ 1 এপ্ৰিলত আৰ.বি.আই. আইন, 1934 ৰ অধীনত স্থাপন হয়।"
  ),
  "assam-economy": Q(
    "Tea was first commercially grown in Assam at:",
    "অসমত চাহ প্ৰথমে বাণিজ্যিকভাৱে খেতি কৰা হৈছিল:",
    [["Chabua", "চাবুৱা"], ["Jorhat", "যোৰহাট"], ["Dibrugarh", "ডিব্ৰুগড়"], ["Tezpur", "তেজপুৰ"]],
    0,
    "The first commercial tea garden was set up at Chabua in Upper Assam in 1837.",
    "1837 চনত উজনি অসমৰ চাবুৱাত প্ৰথম বাণিজ্যিক চাহ বাগিচা স্থাপন কৰা হৈছিল।"
  ),

  /* ================= General Awareness → Static GK & Basics of Computers ================= */
  "art-culture": Q(
    "The classical dance form 'Bharatanatyam' originated in:",
    "'ভৰতনাট্যম' শাস্ত্ৰীয় নৃত্যৰ উৎপত্তি হৈছিল:",
    [["Tamil Nadu", "তামিলনাডু"], ["Kerala", "কেৰালা"], ["Odisha", "ওড়িশা"], ["Manipur", "মণিপুৰ"]],
    0,
    "Bharatanatyam is the classical dance form of Tamil Nadu.",
    "ভৰতনাট্যম তামিলনাডুৰ শাস্ত্ৰীয় নৃত্য পৰম্পৰা।"
  ),
  "organizations-institutions": Q(
    "The headquarters of the United Nations is located at:",
    "ৰাষ্ট্ৰসংঘৰ মুখ্য কাৰ্যালয় অৱস্থিত:",
    [["New York", "নিউয়ৰ্ক"], ["Geneva", "জেনেভা"], ["Paris", "পেৰিছ"], ["Vienna", "ভিয়েনা"]],
    0,
    "The UN headquarters is in New York City, USA.",
    "ৰাষ্ট্ৰসংঘৰ মুখ্য কাৰ্যালয় আমেৰিকাৰ নিউয়ৰ্ক চহৰত।"
  ),
  "space-defence": Q(
    "ISRO launched Chandrayaan-3 in the year:",
    "ইছৰ'ই চন্দ্ৰযান-3 কেতিয়া উৎক্ষেপণ কৰিছিল?",
    [["2023", "2023"], ["2019", "2019"], ["2022", "2022"], ["2021", "2021"]],
    0,
    "Chandrayaan-3 was launched on 14 July 2023 and soft-landed near the lunar south pole.",
    "চন্দ্ৰযান-3 2023 চনৰ 14 জুলাইত উৎক্ষেপণ কৰা হৈছিল আৰু চন্দ্ৰৰ দক্ষিণ মেৰুৰ ওচৰত অৱতৰণ কৰিছিল।"
  ),
  "miscellaneous-static-gk": Q(
    "The national animal of India is:",
    "ভাৰতৰ ৰাষ্ট্ৰীয় প্ৰাণী হ'ল:",
    [["Tiger", "বাঘ"], ["Lion", "সিংহ"], ["Elephant", "হাতী"], ["Peacock", "ময়ূৰ"]],
    0,
    "The Bengal tiger is the national animal of India.",
    "বেংগল বাঘ ভাৰতৰ ৰাষ্ট্ৰীয় প্ৰাণী।"
  ),
  "basic-computers": Q(
    "Which of the following is a volatile memory?",
    "তলৰ কোনটো এটা অস্থায়ী স্মৃতি?",
    [["RAM", "RAM"], ["ROM", "ROM"], ["Hard disk", "হাৰ্ড ডিস্ক"], ["Pen drive", "পেন ড্ৰাইভ"]],
    0,
    "RAM loses its contents when power is switched off, so it is volatile memory.",
    "বিদ্যুৎ বন্ধ হ'লে RAM ৰ সমল নোহোৱা হয়, গতিকে ই অস্থায়ী স্মৃতি।"
  ),

  /* ================= General Awareness → Current Affairs ================= */
  "national-international-news": Q(
    "The 'Bharat Mandapam' convention centre is located in:",
    "'ভাৰত মণ্ডপম' সন্মিলন কেন্দ্ৰ অৱস্থিত:",
    [["New Delhi", "নতুন দিল্লী"], ["Mumbai", "মুম্বাই"], ["Kolkata", "কলিকতা"], ["Chennai", "চেন্নাই"]],
    0,
    "Bharat Mandapam, at Pragati Maidan, New Delhi, hosted the G20 Summit in 2023.",
    "প্ৰগতি ময়দান, নতুন দিল্লীত অৱস্থিত ভাৰত মণ্ডপমে 2023 চনৰ জি-20 সন্মিলন আয়োজন কৰিছিল।"
  ),
  "appointments-obituaries": Q(
    "Who is the current Chief Justice of India (as per recent reports)?",
    "ভাৰতৰ বৰ্তমান প্ৰধান ন্যায়াধীশ কোন (শেহতীয়া তথ্য অনুসৰি)?",
    [["D. Y. Chandrachud", "ডি. ৱাই. চন্দ্ৰচূড়"], ["N. V. Ramana", "এন. ভি. ৰামানা"], ["S. A. Bobde", "এছ. এ. ব'বদে"], ["Ranjan Gogoi", "ৰঞ্জন গগৈ"]],
    0,
    "Justice D. Y. Chandrachud served as the 50th Chief Justice of India (2022–2024).",
    "ন্যায়াধীশ ডি. ৱাই. চন্দ্ৰচূড়ে ভাৰতৰ 50 সংখ্যক প্ৰধান ন্যায়াধীশ হিচাপে কাৰ্যনিৰ্বাহ কৰিছিল (2022–2024)।"
  ),
  "government-schemes-initiatives": Q(
    "The 'PM Kisan Samman Nidhi' scheme provides direct income support to:",
    "'পিএম কিষাণ সম্মান নিধি' আঁচনিয়ে পোনপটীয়া উপাৰ্জন সহায়তা আগবঢ়ায়:",
    [["Small and marginal farmers", "ক্ষুদ্ৰ আৰু প্ৰান্তীয় কৃষক"], ["Street vendors", "পথ বেপাৰী"], ["Industrial workers", "উদ্যোগিক শ্ৰমিক"], ["Senior citizens", "জ্যেষ্ঠ নাগৰিক"]],
    0,
    "PM-KISAN gives ₹6,000 per year in three instalments to eligible farmer families.",
    "পিএম-কিষাণে যোগ্য কৃষক পৰিয়ালক বছৰি ₹6,000 তিনিটা কিস্তিত প্ৰদান কৰে।"
  ),
  "sports": Q(
    "The Olympic Games are held once in every:",
    "অলিম্পিক ক্ৰীড়া প্ৰতি:",
    [["4 years", "4 বছৰত এবাৰ"], ["2 years", "2 বছৰত এবাৰ"], ["3 years", "3 বছৰত এবাৰ"], ["5 years", "5 বছৰত এবাৰ"]],
    0,
    "The Summer and Winter Olympics are each held every four years.",
    "গ্ৰীষ্মকালীন আৰু শীতকালীন অলিম্পিক প্ৰত্যেকটো চাৰি বছৰত এবাৰ অনুষ্ঠিত হয়।"
  ),
  "awards-books-indexes": Q(
    "The highest civilian award of India is:",
    "ভাৰতৰ সৰ্বোচ্চ অসামৰিক সন্মান হ'ল:",
    [["Bharat Ratna", "ভাৰত ৰত্ন"], ["Padma Vibhushan", "পদ্ম বিভূষণ"], ["Padma Bhushan", "পদ্ম ভূষণ"], ["Param Vir Chakra", "পৰম বীৰ চক্ৰ"]],
    0,
    "Bharat Ratna is the highest civilian honour of India.",
    "ভাৰত ৰত্ন ভাৰতৰ সৰ্বোচ্চ অসামৰিক সন্মান।"
  ),
  "science-tech-environment": Q(
    "Which gas is mainly responsible for global warming?",
    "কোন গেছে মূলতঃ গোলকীয় উষ্ণতা বৃদ্ধিৰ বাবে দায়ী?",
    [["Carbon dioxide", "কাৰ্বন ডাই-অক্সাইড"], ["Oxygen", "অক্সিজেন"], ["Nitrogen", "নাইট্ৰজেন"], ["Helium", "হিলিয়াম"]],
    0,
    "Carbon dioxide traps heat in the atmosphere and is the chief greenhouse gas.",
    "কাৰ্বন ডাই-অক্সাইডে বায়ুমণ্ডলত তাপ ধৰি ৰাখে আৰু প্ৰধান গ্ৰীণহাউছ গেছ।"
  ),

  /* ================= Mathematics ================= */
  "number-system": Q(
    "The smallest prime number is:",
    "আটাইতকৈ সৰু মৌলিক সংখ্যা হ'ল:",
    [["2", "2"], ["1", "1"], ["3", "3"], ["0", "0"]],
    0,
    "2 is the smallest prime number; 1 is neither prime nor composite.",
    "2 হ'ল আটাইতকৈ সৰু মৌলিক সংখ্যা; 1 মৌলিকো নহয় যৌগিকো নহয়।"
  ),
  "simplification-bodmas": Q(
    "Simplify: 8 + 4 × 2 − 6 ÷ 3",
    "সৰল কৰা: 8 + 4 × 2 − 6 ÷ 3",
    [["14", "14"], ["16", "16"], ["10", "10"], ["12", "12"]],
    0,
    "By BODMAS: 6÷3=2, 4×2=8, so 8+8−2=14.",
    "BODMAS অনুসৰি: 6÷3=2, 4×2=8, গতিকে 8+8−2=14।"
  ),
  "decimals-fractions": Q(
    "The decimal form of 3/4 is:",
    "3/4 ৰ দশমিক ৰূপ হ'ল:",
    [["0.75", "0.75"], ["0.34", "0.34"], ["0.5", "0.5"], ["0.43", "0.43"]],
    0,
    "3 ÷ 4 = 0.75.",
    "3 ÷ 4 = 0.75।"
  ),
  "surds-indices": Q(
    "The value of 2^5 is:",
    "2^5 ৰ মান হ'ল:",
    [["32", "32"], ["25", "25"], ["16", "16"], ["64", "64"]],
    0,
    "2^5 = 2 × 2 × 2 × 2 × 2 = 32.",
    "2^5 = 2 × 2 × 2 × 2 × 2 = 32।"
  ),
  "square-cube-root": Q(
    "The square root of 144 is:",
    "144 ৰ বৰ্গমূল হ'ল:",
    [["12", "12"], ["14", "14"], ["16", "16"], ["11", "11"]],
    0,
    "12 × 12 = 144, so √144 = 12.",
    "12 × 12 = 144, গতিকে √144 = 12।"
  ),
  "lcm-hcf": Q(
    "The LCM of 12 and 18 is:",
    "12 আৰু 18 ৰ ল.সা.গু. হ'ল:",
    [["36", "36"], ["72", "72"], ["6", "6"], ["216", "216"]],
    0,
    "LCM = (12 × 18) ÷ HCF(6) = 36.",
    "ল.সা.গু. = (12 × 18) ÷ গ.সা.গু.(6) = 36।"
  ),
  "percentage": Q(
    "If the price of an item rises by 25%, by what percent must consumption fall to keep the expenditure unchanged?",
    "এটা বস্তুৰ দাম 25% বৃদ্ধি হ'লে খৰচ একে ৰাখিবলৈ ব্যৱহাৰ কিমান শতাংশ কমাব লাগিব?",
    [["20%", "20%"], ["25%", "25%"], ["30%", "30%"], ["15%", "15%"]],
    0,
    "Reduction % = (rise ÷ (100 + rise)) × 100 = (25 ÷ 125) × 100 = 20%.",
    "হ্ৰাস % = (বৃদ্ধি ÷ (100 + বৃদ্ধি)) × 100 = (25 ÷ 125) × 100 = 20%।"
  ),
  "ratio-proportion": Q(
    "If a : b = 2 : 3 and b : c = 4 : 5, then a : c is:",
    "যদি a : b = 2 : 3 আৰু b : c = 4 : 5, তেন্তে a : c হ'ল:",
    [["8 : 15", "8 : 15"], ["2 : 5", "2 : 5"], ["3 : 5", "3 : 5"], ["6 : 5", "6 : 5"]],
    0,
    "a : b : c = 8 : 12 : 15, so a : c = 8 : 15.",
    "a : b : c = 8 : 12 : 15, গতিকে a : c = 8 : 15।"
  ),
  "partnership": Q(
    "A and B invest ₹5,000 and ₹4,000 for the same period. The profit ratio is:",
    "A আৰু B-এ একে সময়ৰ বাবে ₹5,000 আৰু ₹4,000 বিনিয়োগ কৰে। লাভৰ অনুপাত হ'ল:",
    [["5 : 4", "5 : 4"], ["4 : 5", "4 : 5"], ["25 : 16", "25 : 16"], ["1 : 1", "1 : 1"]],
    0,
    "For equal time, profit is shared in the ratio of investments, 5000 : 4000 = 5 : 4.",
    "সমান সময়ৰ বাবে লাভ বিনিয়োগৰ অনুপাতত ভগাই লোৱা হয়, 5000 : 4000 = 5 : 4।"
  ),
  "average": Q(
    "The average of 5, 10 and 15 is:",
    "5, 10 আৰু 15 ৰ গড় হ'ল:",
    [["10", "10"], ["15", "15"], ["12", "12"], ["30", "30"]],
    0,
    "Average = (5 + 10 + 15) ÷ 3 = 30 ÷ 3 = 10.",
    "গড় = (5 + 10 + 15) ÷ 3 = 30 ÷ 3 = 10।"
  ),
  "problems-on-ages": Q(
    "A father is twice as old as his son. If the son is 15, the father's age is:",
    "এজন পিতৃ তেওঁৰ পুত্ৰৰ দুগুণ বয়সীয়া। পুত্ৰ 15 বছৰীয়া হ'লে পিতৃৰ বয়স:",
    [["30 years", "30 বছৰ"], ["25 years", "25 বছৰ"], ["35 years", "35 বছৰ"], ["45 years", "45 বছৰ"]],
    0,
    "Father's age = 2 × 15 = 30 years.",
    "পিতৃৰ বয়স = 2 × 15 = 30 বছৰ।"
  ),
  "mixture-alligation": Q(
    "In what ratio must rice at ₹40/kg be mixed with rice at ₹50/kg to get a mixture at ₹44/kg?",
    "₹40/কি.গ্ৰা. আৰু ₹50/কি.গ্ৰা. চাউল কিমান অনুপাতত মিহলালে ₹44/কি.গ্ৰা.ৰ মিশ্ৰণ পোৱা যাব?",
    [["3 : 2", "3 : 2"], ["2 : 3", "2 : 3"], ["1 : 1", "1 : 1"], ["4 : 5", "4 : 5"]],
    0,
    "Alligation: (50−44) : (44−40) = 6 : 4 = 3 : 2.",
    "সংযোগ নিয়ম: (50−44) : (44−40) = 6 : 4 = 3 : 2।"
  ),
  "profit-loss-discount": Q(
    "An article bought for ₹400 is sold for ₹500. The profit percent is:",
    "₹400 ত কিনা এটা বস্তু ₹500 ত বিক্ৰী কৰা হয়। লাভৰ শতকৰা হাৰ:",
    [["25%", "25%"], ["20%", "20%"], ["15%", "15%"], ["30%", "30%"]],
    0,
    "Profit % = (100 ÷ 400) × 100 = 25%.",
    "লাভ % = (100 ÷ 400) × 100 = 25%।"
  ),
  "simple-interest": Q(
    "The simple interest on ₹2,000 at 5% per annum for 2 years is:",
    "₹2,000 ৰ ওপৰত বছৰি 5% হাৰে 2 বছৰৰ সৰল সুত হ'ল:",
    [["₹200", "₹200"], ["₹100", "₹100"], ["₹400", "₹400"], ["₹250", "₹250"]],
    0,
    "SI = (P × R × T) ÷ 100 = (2000 × 5 × 2) ÷ 100 = ₹200.",
    "সৰল সুত = (মূলধন × হাৰ × সময়) ÷ 100 = (2000 × 5 × 2) ÷ 100 = ₹200।"
  ),
  "compound-interest": Q(
    "The compound interest on ₹1,000 at 10% per annum for 2 years is:",
    "₹1,000 ৰ ওপৰত বছৰি 10% হাৰে 2 বছৰৰ চক্ৰবৃদ্ধি সুত হ'ল:",
    [["₹210", "₹210"], ["₹200", "₹200"], ["₹220", "₹220"], ["₹110", "₹110"]],
    0,
    "Amount = 1000 × (1.1)² = ₹1,210, so CI = ₹210.",
    "পৰিমাণ = 1000 × (1.1)² = ₹1,210, গতিকে চক্ৰবৃদ্ধি সুত = ₹210।"
  ),
  "time-work": Q(
    "A can finish a work in 10 days and B in 15 days. Working together, they finish it in:",
    "A এ 10 দিনত আৰু B এ 15 দিনত এটা কাম শেষ কৰে। একেলগে কাম কৰিলে তেওঁলোকে শেষ কৰিব:",
    [["6 days", "6 দিন"], ["12 days", "12 দিন"], ["5 days", "5 দিন"], ["25 days", "25 দিন"]],
    0,
    "Together rate = 1/10 + 1/15 = 1/6, so 6 days.",
    "একত্ৰিত হাৰ = 1/10 + 1/15 = 1/6, গতিকে 6 দিন।"
  ),
  "work-wages": Q(
    "A and B work together and earn ₹600. If their efficiencies are in ratio 2 : 1, A's share is:",
    "A আৰু B একেলগে কাম কৰি ₹600 উপাৰ্জন কৰে। তেওঁলোকৰ দক্ষতা 2 : 1 হ'লে A ৰ ভাগ:",
    [["₹400", "₹400"], ["₹200", "₹200"], ["₹300", "₹300"], ["₹500", "₹500"]],
    0,
    "Wages are shared in the ratio of work done: A = (2/3) × 600 = ₹400.",
    "মজুৰি কৰা কামৰ অনুপাতত ভগাই লোৱা হয়: A = (2/3) × 600 = ₹400।"
  ),
  "pipes-cisterns": Q(
    "Pipe A fills a tank in 6 hours and pipe B in 12 hours. Together they fill it in:",
    "A নলে 6 ঘণ্টাত আৰু B নলে 12 ঘণ্টাত এটা টেংকী ভৰায়। একেলগে ভৰাব:",
    [["4 hours", "4 ঘণ্টা"], ["3 hours", "3 ঘণ্টা"], ["9 hours", "9 ঘণ্টা"], ["18 hours", "18 ঘণ্টা"]],
    0,
    "Combined rate = 1/6 + 1/12 = 1/4, so 4 hours.",
    "সংযুক্ত হাৰ = 1/6 + 1/12 = 1/4, গতিকে 4 ঘণ্টা।"
  ),
  "time-speed-distance": Q(
    "A car travels 150 km in 3 hours. Its speed is:",
    "এখন গাড়ীয়ে 3 ঘণ্টাত 150 কি.মি. যায়। ইয়াৰ গতি:",
    [["50 km/h", "50 কি.মি./ঘ."], ["45 km/h", "45 কি.মি./ঘ."], ["60 km/h", "60 কি.মি./ঘ."], ["30 km/h", "30 কি.মি./ঘ."]],
    0,
    "Speed = Distance ÷ Time = 150 ÷ 3 = 50 km/h.",
    "গতি = দূৰত্ব ÷ সময় = 150 ÷ 3 = 50 কি.মি./ঘ.।"
  ),
  "problems-on-trains": Q(
    "A 120 m long train running at 36 km/h crosses a pole in:",
    "36 কি.মি./ঘ. গতিত ধাৱমান 120 মি. দীঘল ৰে'লগাড়ী এখনে এটা খুঁটা পাৰ হ'ব:",
    [["12 seconds", "12 ছেকেণ্ড"], ["10 seconds", "10 ছেকেণ্ড"], ["15 seconds", "15 ছেকেণ্ড"], ["20 seconds", "20 ছেকেণ্ড"]],
    0,
    "36 km/h = 10 m/s; time = 120 ÷ 10 = 12 seconds.",
    "36 কি.মি./ঘ. = 10 মি./ছে.; সময় = 120 ÷ 10 = 12 ছেকেণ্ড।"
  ),
  "boats-streams": Q(
    "A boat's speed in still water is 10 km/h and the stream is 2 km/h. Its downstream speed is:",
    "স্থিৰ পানীত এখন নাওৰ গতি 10 কি.মি./ঘ. আৰু সোঁত 2 কি.মি./ঘ.। সোঁতৰ দিশত গতি:",
    [["12 km/h", "12 কি.মি./ঘ."], ["8 km/h", "8 কি.মি./ঘ."], ["10 km/h", "10 কি.মি./ঘ."], ["20 km/h", "20 কি.মি./ঘ."]],
    0,
    "Downstream speed = boat + stream = 10 + 2 = 12 km/h.",
    "সোঁতৰ দিশত গতি = নাও + সোঁত = 10 + 2 = 12 কি.মি./ঘ.।"
  ),
  "race-circular-track": Q(
    "If two runners complete a circular track in 8 and 12 minutes, they meet again at the start after:",
    "দুজন দৌৰবিদে এটা বৃত্তাকাৰ পথ 8 আৰু 12 মিনিটত সম্পূৰ্ণ কৰে। তেওঁলোকে পুনৰ আৰম্ভণিত লগ পাব:",
    [["24 minutes", "24 মিনিট"], ["20 minutes", "20 মিনিট"], ["48 minutes", "48 মিনিট"], ["96 minutes", "96 মিনিট"]],
    0,
    "They meet at the start after LCM(8, 12) = 24 minutes.",
    "তেওঁলোকে ল.সা.গু.(8, 12) = 24 মিনিটৰ পিছত আৰম্ভণিত লগ পাব।"
  ),
  "elementary-algebra": Q(
    "If x + 5 = 12, then the value of x is:",
    "যদি x + 5 = 12, তেন্তে x ৰ মান:",
    [["7", "7"], ["17", "17"], ["5", "5"], ["12", "12"]],
    0,
    "x = 12 − 5 = 7.",
    "x = 12 − 5 = 7।"
  ),
  "quadratic-linear-equations": Q(
    "The roots of x² − 5x + 6 = 0 are:",
    "x² − 5x + 6 = 0 ৰ মূলবোৰ:",
    [["2 and 3", "2 আৰু 3"], ["1 and 6", "1 আৰু 6"], ["−2 and −3", "−2 আৰু −3"], ["5 and 6", "5 আৰু 6"]],
    0,
    "x² − 5x + 6 = (x − 2)(x − 3), so roots are 2 and 3.",
    "x² − 5x + 6 = (x − 2)(x − 3), গতিকে মূল 2 আৰু 3।"
  ),
  "mensuration-2d": Q(
    "The area of a rectangle 8 m long and 5 m wide is:",
    "8 মি. দীঘল আৰু 5 মি. বহল এটা আয়তক্ষেত্ৰৰ কালি:",
    [["40 m²", "40 মি.²"], ["26 m²", "26 মি.²"], ["13 m²", "13 মি.²"], ["80 m²", "80 মি.²"]],
    0,
    "Area = length × breadth = 8 × 5 = 40 m².",
    "কালি = দীঘ × প্ৰস্থ = 8 × 5 = 40 মি.²।"
  ),
  "mensuration-3d": Q(
    "The volume of a cube of side 4 cm is:",
    "4 ছে.মি. বাহুৰ এটা ঘনকৰ আয়তন:",
    [["64 cm³", "64 ছে.মি.³"], ["16 cm³", "16 ছে.মি.³"], ["48 cm³", "48 ছে.মি.³"], ["12 cm³", "12 ছে.মি.³"]],
    0,
    "Volume = side³ = 4³ = 64 cm³.",
    "আয়তন = বাহু³ = 4³ = 64 ছে.মি.³।"
  ),
  "geometry": Q(
    "The sum of the interior angles of a triangle is:",
    "এটা ত্ৰিভুজৰ অন্তঃকোণবোৰৰ যোগফল:",
    [["180°", "180°"], ["360°", "360°"], ["90°", "90°"], ["270°", "270°"]],
    0,
    "The three interior angles of any triangle always add up to 180°.",
    "যিকোনো ত্ৰিভুজৰ তিনিটা অন্তঃকোণৰ যোগফল সদায় 180°।"
  ),
  "coordinate-geometry": Q(
    "The distance of the point (3, 4) from the origin is:",
    "মূলবিন্দুৰ পৰা (3, 4) বিন্দুৰ দূৰত্ব:",
    [["5", "5"], ["7", "7"], ["1", "1"], ["12", "12"]],
    0,
    "Distance = √(3² + 4²) = √25 = 5.",
    "দূৰত্ব = √(3² + 4²) = √25 = 5।"
  ),
  "trigonometry": Q(
    "The value of sin 30° is:",
    "sin 30° ৰ মান:",
    [["1/2", "1/2"], ["1", "1"], ["√3/2", "√3/2"], ["0", "0"]],
    0,
    "sin 30° = 1/2, a standard trigonometric value.",
    "sin 30° = 1/2, এটা মানক ত্ৰিকোণমিতিক মান।"
  ),
  "height-distance": Q(
    "A tower casts a shadow equal to its height. The angle of elevation of the sun is:",
    "এটা টাৱাৰৰ ছাঁ ইয়াৰ উচ্চতাৰ সমান। সূৰ্যৰ উন্নতি কোণ:",
    [["45°", "45°"], ["30°", "30°"], ["60°", "60°"], ["90°", "90°"]],
    0,
    "tan θ = height ÷ shadow = 1, so θ = 45°.",
    "tan θ = উচ্চতা ÷ ছাঁ = 1, গতিকে θ = 45°।"
  ),
  "statistics": Q(
    "The median of 3, 7, 9, 5, 1 is:",
    "3, 7, 9, 5, 1 ৰ মধ্যমা:",
    [["5", "5"], ["7", "7"], ["9", "9"], ["3", "3"]],
    0,
    "Arranged: 1, 3, 5, 7, 9; the middle value is 5.",
    "সজোৱা: 1, 3, 5, 7, 9; মাজৰ মান 5।"
  ),
  "data-interpretation": Q(
    "In a bar graph, 1 unit represents 5 students. A bar of 6 units shows:",
    "এটা দণ্ডলেখত 1 এককে 5 জন ছাত্ৰক বুজায়। 6 এককৰ দণ্ডই দেখুৱায়:",
    [["30 students", "30 জন ছাত্ৰ"], ["11 students", "11 জন ছাত্ৰ"], ["6 students", "6 জন ছাত্ৰ"], ["56 students", "56 জন ছাত্ৰ"]],
    0,
    "6 units × 5 students per unit = 30 students.",
    "6 একক × প্ৰতি একক 5 জন = 30 জন ছাত্ৰ।"
  ),

  /* ================= Reasoning → Verbal Reasoning ================= */
  "analogy": Q(
    "Doctor : Hospital :: Teacher : ?",
    "ডাক্তৰ : চিকিৎসালয় :: শিক্ষক : ?",
    [["School", "বিদ্যালয়"], ["Book", "কিতাপ"], ["Student", "ছাত্ৰ"], ["Class", "শ্ৰেণী"]],
    0,
    "A doctor works in a hospital, so a teacher works in a school.",
    "ডাক্তৰে চিকিৎসালয়ত কাম কৰে, গতিকে শিক্ষকে বিদ্যালয়ত কাম কৰে।"
  ),
  "classification-odd-one-out": Q(
    "Find the odd one out: 3, 5, 7, 9, 11",
    "আঁতৰ বস্তুটো বিচাৰক: 3, 5, 7, 9, 11",
    [["9", "9"], ["3", "3"], ["5", "5"], ["11", "11"]],
    0,
    "All are prime numbers except 9, which is composite (3 × 3).",
    "9 ৰ বাহিৰে বাকীবোৰ মৌলিক সংখ্যা; 9 যৌগিক (3 × 3)।"
  ),
  "number-series": Q(
    "Find the next number: 2, 6, 12, 20, ?",
    "পৰৱৰ্তী সংখ্যা বিচাৰক: 2, 6, 12, 20, ?",
    [["30", "30"], ["24", "24"], ["28", "28"], ["36", "36"]],
    0,
    "Differences are 4, 6, 8, so next difference is 10; 20 + 10 = 30.",
    "পাৰ্থক্য 4, 6, 8, গতিকে পৰৱৰ্তী পাৰ্থক্য 10; 20 + 10 = 30।"
  ),
  "alphabet-series": Q(
    "Find the next letter: A, C, E, G, ?",
    "পৰৱৰ্তী আখৰ বিচাৰক: A, C, E, G, ?",
    [["I", "I"], ["H", "H"], ["J", "J"], ["K", "K"]],
    0,
    "The series skips one letter each time, so after G comes I.",
    "শৃংখলাই প্ৰতিবাৰ এটা আখৰ এৰি যায়, গতিকে G ৰ পিছত I।"
  ),
  "coding-decoding": Q(
    "If CAT is coded as 3-1-20, then DOG is coded as:",
    "যদি CAT ক 3-1-20 হিচাপে সংকেতিত কৰা হয়, তেন্তে DOG ক হিচাপে:",
    [["4-15-7", "4-15-7"], ["4-14-7", "4-14-7"], ["3-15-7", "3-15-7"], ["4-15-8", "4-15-8"]],
    0,
    "Each letter is replaced by its position: D=4, O=15, G=7.",
    "প্ৰতিটো আখৰ ইয়াৰ স্থানৰে সলনি হয়: D=4, O=15, G=7।"
  ),
  "blood-relations": Q(
    "Pointing to a man, a woman said, 'He is the son of my mother.' The man is her:",
    "এজন মানুহলৈ আঙুলিয়াই এগৰাকী মহিলাই ক'লে, 'তেওঁ মোৰ মাকৰ পুত্ৰ।' মানুহজন তাইৰ:",
    [["Brother", "ভাই"], ["Father", "পিতৃ"], ["Uncle", "খুৰা"], ["Cousin", "খুৰা-পুত্ৰ"]],
    0,
    "The son of her mother is her brother.",
    "তাইৰ মাকৰ পুত্ৰ হ'ল তাইৰ ভাই।"
  ),
  "direction-distance": Q(
    "A man walks 3 km north, then 4 km east. How far is he from the start?",
    "এজন মানুহে 3 কি.মি. উত্তৰলৈ, তাৰ পিছত 4 কি.মি. পূবলৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণিৰ পৰা কিমান দূৰত?",
    [["5 km", "5 কি.মি."], ["7 km", "7 কি.মি."], ["1 km", "1 কি.মি."], ["12 km", "12 কি.মি."]],
    0,
    "Distance = √(3² + 4²) = 5 km.",
    "দূৰত্ব = √(3² + 4²) = 5 কি.মি.।"
  ),
  "order-ranking": Q(
    "In a class of 30, Ravi is 10th from the top. His rank from the bottom is:",
    "30 জনীয়া এটা শ্ৰেণীত ৰবি ওপৰৰ পৰা 10ম। তলৰ পৰা তেওঁৰ স্থান:",
    [["21st", "21তম"], ["20th", "20তম"], ["19th", "19তম"], ["22nd", "22তম"]],
    0,
    "Rank from bottom = 30 − 10 + 1 = 21.",
    "তলৰ পৰা স্থান = 30 − 10 + 1 = 21।"
  ),
  "sitting-arrangement": Q(
    "Five friends sit in a row. If A sits at one end, how many arrangements are possible?",
    "পাঁচজন বন্ধুৱে এটা শাৰীত বহে। A এটা মূৰত বহিলে কিমানটা বিন্যাস সম্ভৱ?",
    [["24", "24"], ["120", "120"], ["48", "48"], ["60", "60"]],
    0,
    "A is fixed at one end; the other four can be arranged in 4! = 24 ways.",
    "A এটা মূৰত স্থিৰ; বাকী চাৰিজনক 4! = 24 ধৰণে সজাব পাৰি।"
  ),
  "puzzles": Q(
    "In a certain code, MONDAY is written as NPOEBZ. How is TUESDAY written?",
    "এটা সংকেতত MONDAY ক NPOEBZ লিখা হয়। TUESDAY ক লিখা হ'ব?",
    [["UVFTEBZ", "UVFTEBZ"], ["UVFTEAY", "UVFTEAY"], ["SVFTEBZ", "SVFTEBZ"], ["UVFTFBZ", "UVFTFBZ"]],
    0,
    "Each letter is shifted one step forward in the alphabet.",
    "প্ৰতিটো আখৰ বৰ্ণমালাত এখোজ আগুৱাই যায়।"
  ),
  "mathematical-operations": Q(
    "If '+' means '×', then 4 + 5 equals:",
    "যদি '+' ৰ অৰ্থ '×', তেন্তে 4 + 5 সমান:",
    [["20", "20"], ["9", "9"], ["1", "1"], ["45", "45"]],
    0,
    "With '+' meaning '×', 4 + 5 = 4 × 5 = 20.",
    "'+' ৰ অৰ্থ '×' হ'লে 4 + 5 = 4 × 5 = 20।"
  ),
  "inequality": Q(
    "If P > Q and Q > R, then which is true?",
    "যদি P > Q আৰু Q > R, তেন্তে কোনটো সত্য?",
    [["P > R", "P > R"], ["P < R", "P < R"], ["P = R", "P = R"], ["None", "একো নহয়"]],
    0,
    "From P > Q and Q > R it follows that P > R.",
    "P > Q আৰু Q > R ৰ পৰা P > R হয়।"
  ),
  "alphabet-test": Q(
    "How many letters are there between the 5th letter from the left and the 5th letter from the right in the English alphabet?",
    "ইংৰাজী বৰ্ণমালাত বাওঁফালৰ পৰা 5ম আখৰ আৰু সোঁফালৰ পৰা 5ম আখৰৰ মাজত কিমান আখৰ আছে?",
    [["16", "16"], ["15", "15"], ["17", "17"], ["18", "18"]],
    0,
    "5th from left is E, 5th from right is V; letters between E and V are 16.",
    "বাওঁফালৰ পৰা 5ম E, সোঁফালৰ পৰা 5ম V; E আৰু V ৰ মাজত 16 টা আখৰ।"
  ),
  "logical-sequence-words": Q(
    "Arrange in a meaningful order: 1. Seed 2. Flower 3. Fruit 4. Plant",
    "অৰ্থপূৰ্ণ ক্ৰমত সজাওক: 1. গুটি 2. ফুল 3. ফল 4. গছ",
    [["1, 4, 2, 3", "1, 4, 2, 3"], ["1, 2, 3, 4", "1, 2, 3, 4"], ["4, 1, 2, 3", "4, 1, 2, 3"], ["1, 4, 3, 2", "1, 4, 3, 2"]],
    0,
    "Seed → Plant → Flower → Fruit is the natural growth order.",
    "গুটি → গছ → ফুল → ফল হ'ল স্বাভাৱিক বৃদ্ধিৰ ক্ৰম।"
  ),
  "clock-calendar": Q(
    "The angle between the hands of a clock at 3 o'clock is:",
    "3 বজাত ঘড়ীৰ কাঁটাদুটাৰ মাজৰ কোণ:",
    [["90°", "90°"], ["60°", "60°"], ["120°", "120°"], ["180°", "180°"]],
    0,
    "Each hour mark is 30°; at 3 o'clock the hands are 3 × 30° = 90° apart.",
    "প্ৰতি ঘণ্টা চিহ্ন 30°; 3 বজাত কাঁটা দুটা 3 × 30° = 90° আঁতৰত।"
  ),
  "input-output": Q(
    "In a machine, if the input is 3, 6, 9, the output is 9, 36, 81. The rule is:",
    "এটা মেচিনত ইনপুট 3, 6, 9 হ'লে আউটপুট 9, 36, 81। নিয়মটো হ'ল:",
    [["Square the number", "সংখ্যাটোৰ বৰ্গ কৰা"], ["Multiply by 3", "3 ৰে পূৰণ কৰা"], ["Add 6", "6 যোগ কৰা"], ["Double the number", "সংখ্যাটো দুগুণ কৰা"]],
    0,
    "3²=9, 6²=36, 9²=81, so the rule is to square the input.",
    "3²=9, 6²=36, 9²=81, গতিকে নিয়মটো হ'ল ইনপুটৰ বৰ্গ কৰা।"
  ),

  /* ================= Reasoning → Analytical & Logical Reasoning ================= */
  "syllogism": Q(
    "All roses are flowers. Some flowers fade quickly. Therefore:",
    "সকলো গোলাপ ফুল। কিছু ফুল সোনকালে শুকাই যায়। গতিকে:",
    [["Some roses may fade quickly", "কিছু গোলাপ সোনকালে শুকাই যাব পাৰে"], ["All roses fade quickly", "সকলো গোলাপ সোনকালে শুকায়"], ["No rose fades", "কোনো গোলাপ নুশুকায়"], ["All flowers are roses", "সকলো ফুল গোলাপ"]],
    0,
    "Some roses may fade quickly is the only conclusion that possibly follows.",
    "কিছু গোলাপ সোনকালে শুকাই যাব পাৰে — এইটোৱে সম্ভৱপৰ সিদ্ধান্ত।"
  ),
  "venn-diagrams": Q(
    "Which relationship is best shown by two overlapping circles?",
    "দুটা ওপৰত ওপৰ পৰা পৰা বৃত্তই কোন সম্পৰ্ক সঠিকভাৱে দেখুৱায়?",
    [["Doctors and Men", "ডাক্তৰ আৰু পুৰুষ"], ["Cats and Animals", "মেকুৰী আৰু প্ৰাণী"], ["Men and Women", "পুৰুষ আৰু মহিলা"], ["Apples and Fruits", "আপেল আৰু ফল"]],
    0,
    "Some doctors are men and some men are doctors, so the circles partly overlap.",
    "কিছু ডাক্তৰ পুৰুষ আৰু কিছু পুৰুষ ডাক্তৰ, গতিকে বৃত্ত দুটা আংশিকভাৱে ওপৰত পৰে।"
  ),
  "statement-conclusions": Q(
    "Statement: All students are honest. Conclusion: Some honest persons are students.",
    "বিবৃতি: সকলো ছাত্ৰ সৎ। সিদ্ধান্ত: কিছু সৎ ব্যক্তি ছাত্ৰ।",
    [["Conclusion follows", "সিদ্ধান্ত সত্য"], ["Conclusion does not follow", "সিদ্ধান্ত অসত্য"], ["Cannot be determined", "নিৰ্ণয় কৰিব নোৱাৰি"], ["None", "একো নহয়"]],
    0,
    "If all students are honest, then at least some honest persons are students.",
    "সকলো ছাত্ৰ সৎ হ'লে অন্ততঃ কিছু সৎ ব্যক্তি ছাত্ৰ।"
  ),
  "statement-assumptions": Q(
    "Statement: 'Please use the lift.' Assumption: A lift exists in the building.",
    "বিবৃতি: 'অনুগ্ৰহ কৰি লিফ্ট ব্যৱহাৰ কৰক।' ধাৰণা: ভৱনত এটা লিফ্ট আছে।",
    [["Assumption is implicit", "ধাৰণাটো অন্তৰ্নিহিত"], ["Assumption is not implicit", "ধাৰণাটো অন্তৰ্নিহিত নহয়"], ["Cannot say", "ক'ব নোৱাৰি"], ["None", "একো নহয়"]],
    0,
    "The request implies a lift is available to use.",
    "অনুৰোধে বুজায় যে ব্যৱহাৰ কৰিবলৈ এটা লিফ্ট উপলব্ধ।"
  ),
  "statement-arguments": Q(
    "Statement: Should smoking be banned in public places? Argument: Yes, it harms passive smokers.",
    "বিবৃতি: ৰাজহুৱা স্থানত ধূমপান নিষিদ্ধ কৰা উচিত নেকি? যুক্তি: হয়, ই পৰোক্ষ ধূমপায়ীক ক্ষতি কৰে।",
    [["Argument is strong", "যুক্তিটো সবল"], ["Argument is weak", "যুক্তিটো দুৰ্বল"], ["Cannot say", "ক'ব নোৱাৰি"], ["None", "একো নহয়"]],
    0,
    "Protecting public health is a strong reason, so the argument is strong.",
    "ৰাজহুৱা স্বাস্থ্য ৰক্ষা কৰা এটা সবল কাৰণ, গতিকে যুক্তিটো সবল।"
  ),
  "statement-course-of-action": Q(
    "Problem: A city faces frequent power cuts. Course of action: Improve power generation and distribution.",
    "সমস্যা: এটা চহৰে সঘনে বিদ্যুৎ কটাৰ সন্মুখীন হয়। কাৰ্যপন্থা: বিদ্যুৎ উৎপাদন আৰু বিতৰণ উন্নত কৰা।",
    [["Course follows", "কাৰ্যপন্থা গ্ৰহণযোগ্য"], ["Course does not follow", "কাৰ্যপন্থা গ্ৰহণযোগ্য নহয়"], ["Cannot say", "ক'ব নোৱাৰি"], ["None", "একো নহয়"]],
    0,
    "Improving generation and distribution directly addresses the problem.",
    "উৎপাদন আৰু বিতৰণ উন্নত কৰিলে সমস্যাটোৰ পোনপটীয়া সমাধান হয়।"
  ),
  "cause-effect": Q(
    "I. Heavy rain. II. The match was cancelled. The relationship is:",
    "I. প্ৰবল বৰষুণ। II. খেলখন বাতিল হ'ল। সম্পৰ্কটো:",
    [["I is the cause and II the effect", "I কাৰণ আৰু II ফল"], ["II is the cause and I the effect", "II কাৰণ আৰু I ফল"], ["Both independent", "দুয়ো স্বতন্ত্ৰ"], ["None", "একো নহয়"]],
    0,
    "Heavy rain caused the match to be cancelled.",
    "প্ৰবল বৰষুণৰ বাবেই খেলখন বাতিল হৈছিল।"
  ),
  "assertion-reason": Q(
    "Assertion: Water boils at 100°C. Reason: At higher altitude the boiling point falls. Both are true and the reason:",
    "দাবী: পানী 100°C ত উতলি উঠে। কাৰণ: উচ্চ উচ্চতাত উতলনাংক কমে। দুয়ো সত্য আৰু কাৰণটো:",
    [["Explains the assertion", "দাবী ব্যাখ্যা কৰে"], ["Does not explain", "ব্যাখ্যা নকৰে"], ["Cannot say", "ক'ব নোৱাৰি"], ["None", "একো নহয়"]],
    0,
    "Both statements are true, though the reason gives extra context about altitude.",
    "দুয়োটা বিবৃতি সত্য, যদিও কাৰণে উচ্চতাৰ অতিৰিক্ত প্ৰসংগ দিয়ে।"
  ),
  "decision-making-data-sufficiency": Q(
    "Is x positive? I. x > 5. II. x < 10. Which statement is sufficient?",
    "x ধনাত্মক নেকি? I. x > 5। II. x < 10। কোনটো বিবৃতি পৰ্যাপ্ত?",
    [["Only I is sufficient", "কেৱল I পৰ্যাপ্ত"], ["Only II is sufficient", "কেৱল II পৰ্যাপ্ত"], ["Both needed", "দুয়ো প্ৰয়োজন"], ["Neither", "কোনোটো নহয়"]],
    0,
    "If x > 5, then x is certainly positive; statement II alone does not tell the sign.",
    "x > 5 হ'লে x নিশ্চিতভাৱে ধনাত্মক; কেৱল II য়ে চিন ক'ব নোৱাৰে।"
  ),

  /* ================= Reasoning → Non-Verbal Reasoning ================= */
  "counting-figures": Q(
    "How many triangles are there in a square with both diagonals drawn?",
    "দুয়ো কৰ্ণ অঁকা এটা বৰ্গত কিমানটা ত্ৰিভুজ থাকে?",
    [["8", "8"], ["4", "4"], ["6", "6"], ["12", "12"]],
    0,
    "Both diagonals divide the square into 4 small triangles plus 4 larger ones = 8.",
    "দুয়ো কৰ্ণই বৰ্গটোক 4 টা সৰু আৰু 4 টা ডাঙৰ ত্ৰিভুজত ভাগ কৰে = 8।"
  ),
  "mirror-water-image": Q(
    "The mirror image of the letter 'b' is:",
    "'b' আখৰৰ দাপোণৰ প্ৰতিবিম্ব:",
    [["d", "d"], ["p", "p"], ["q", "q"], ["b", "b"]],
    0,
    "A vertical mirror reverses left and right, turning 'b' into 'd'.",
    "উলম্ব দাপোণে বাওঁ-সোঁ ওলোটা কৰে, 'b' ক 'd' কৰে।"
  ),
  "paper-cutting-folding": Q(
    "A square paper is folded once and a corner is cut. When unfolded, the number of holes is:",
    "এখন বৰ্গাকাৰ কাগজ এবাৰ ভাঁজ কৰি এটা চুক কটা হয়। মেলিলে কিমানটা ফুটা থাকে?",
    [["2", "2"], ["1", "1"], ["4", "4"], ["3", "3"]],
    0,
    "One fold doubles the cut, so unfolding gives 2 holes.",
    "এটা ভাঁজে কাটটো দুগুণ কৰে, গতিকে মেলিলে 2 টা ফুটা পোৱা যায়।"
  ),
  "embedded-figures": Q(
    "An embedded figure question asks you to find:",
    "সংযোজিত চিত্ৰৰ প্ৰশ্নত বিচৰা হয়:",
    [["A hidden figure inside the main figure", "মূল চিত্ৰৰ ভিতৰত লুকাই থকা চিত্ৰ"], ["The area of the figure", "চিত্ৰৰ কালি"], ["The colour of the figure", "চিত্ৰৰ ৰং"], ["The number of colours", "ৰঙৰ সংখ্যা"]],
    0,
    "In embedded figures you identify a smaller shape hidden within the given figure.",
    "সংযোজিত চিত্ৰত দিয়া চিত্ৰৰ ভিতৰত লুকাই থকা সৰু আকৃতিটো চিনাক্ত কৰা হয়।"
  ),
  "pattern-completion": Q(
    "In pattern completion, the missing part of a design is:",
    "আৰ্হি সম্পূৰ্ণ কৰাত এটা নক্সাৰ অনুপস্থিত অংশ:",
    [["Filled in from the given options", "দিয়া বিকল্পৰ পৰা ভৰোৱা হয়"], ["Left blank", "খালী এৰা হয়"], ["Rotated", "ঘূৰোৱা হয়"], ["Coloured", "ৰঙ কৰা হয়"]],
    0,
    "Pattern completion asks you to choose the option that finishes the design.",
    "আৰ্হি সম্পূৰ্ণ কৰাত নক্সাটো সম্পূৰ্ণ কৰা বিকল্পটো বাছনি কৰিব লাগে।"
  ),
  "figure-series": Q(
    "In a figure series, the next figure is decided by:",
    "চিত্ৰ শৃংখলাত পৰৱৰ্তী চিত্ৰ নিৰ্ণয় কৰা হয়:",
    [["The pattern of change in the series", "শৃংখলাৰ পৰিৱৰ্তনৰ আৰ্হিৰ দ্বাৰা"], ["The colour only", "কেৱল ৰঙৰ দ্বাৰা"], ["The size only", "কেৱল আকাৰৰ দ্বাৰা"], ["Guesswork", "অনুমানৰ দ্বাৰা"]],
    0,
    "You follow the rule of change (rotation, addition, size) shown in the series.",
    "শৃংখলাত দেখুওৱা পৰিৱৰ্তনৰ নিয়ম (ঘূৰ্ণন, সংযোজন, আকাৰ) অনুসৰণ কৰা হয়।"
  ),
  "cube-dice": Q(
    "A standard die has how many dots on opposite faces adding to:",
    "এটা সাধাৰণ লুডুৰ বিপৰীত পৃষ্ঠৰ বিন্দুবোৰৰ যোগফল:",
    [["7", "7"], ["6", "6"], ["8", "8"], ["12", "12"]],
    0,
    "On a standard die, opposite faces always add up to 7.",
    "সাধাৰণ লুডুত বিপৰীত পৃষ্ঠৰ যোগফল সদায় 7 হয়।"
  ),
};

module.exports = { QUESTIONS };
