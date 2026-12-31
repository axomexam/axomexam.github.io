"""appointments-obituaries rows 0-31: who holds the office, and two rows repaired."""

# row 0 asked for the "current" Chief Justice but its key and options were a 2024 snapshot
STEM = {0: "Who was the Chief Justice of India immediately before Justice Sanjiv Khanna?"}
# row 13 carried the 2021 winner as the key for a 2026 election that the TVK won
KEY = {13: 'Vijay'}

R = {
0: ("The Chief Justice of India immediately before Justice Sanjiv Khanna was D. Y. Chandrachud, who retired in "
    "November 2024 after a two-year term. N. V. Ramana came earlier, so the predecessor here is D. Y. Chandrachud. "
    "Check: 'D. Y. Chandrachud preceded Sanjiv Khanna as Chief Justice.'",
    "সঞ্জীৱ খান্নাৰ ঠিক আগৰ ভাৰতৰ প্ৰধান ন্যায়াধীশ ডি. ৱাই. চন্দ্ৰচূড়, ২০২৪ চনৰ "
    "নৱেম্বৰত অৱসৰ লোৱা। "
    "পৰীক্ষা: 'সঞ্জীৱ খান্নাৰ আগে ডি. ৱাই. চন্দ্ৰচূড় প্ৰধান ন্যায়াধীশ আছিল।'"),
1: ("General Dhiraj Seth took charge as the Chief of the Army Staff in June 2026, the four-star officer who "
    "succeeded General Upendra Dwivedi. General Manoj Pande had retired earlier, so the name here is General "
    "Dhiraj Seth. Check: 'General Dhiraj Seth became the Chief of the Army Staff in June 2026.'",
    "জেনেৰেল ধীৰাজ শেঠে ২০২৬ চনৰ জুনত সেনাবাহিনীৰ প্ৰধান হিচাপে দায়িত্ব লয়, "
    "জেনেৰেল উপেন্দ্ৰ দ্বিবেদীৰ উত্তৰাধিকাৰী। "
    "পৰীক্ষা: 'জেনেৰেল ধীৰাজ শেঠ ২০২৬ জুনত সেনাবাহিনীৰ প্ৰধান হয়।'"),
2: ("Air Marshal Ashutosh Dixit assumed the office of Vice Chief of the Air Staff in July 2026, the post that "
    "handles the day-to-day running of the force. The Chief of the Air Staff holds a different chair, so the name "
    "here is Air Marshal Ashutosh Dixit. Check: 'Air Marshal Ashutosh Dixit became Vice Chief of the Air Staff.'",
    "এয়াৰ মাৰ্শাল অশুতোষ দীক্ষিতে ২০২৬ চনৰ জুলাইত বিমান বাহিনীৰ উপ-প্ৰধানৰ "
    "দায়িত্ব লয়। "
    "পৰীক্ষা: 'এয়াৰ মাৰ্শাল অশুতোষ দীক্ষিত বিমান বাহিনীৰ উপ-প্ৰধান হয়।'"),
3: ("Nitin Nabin was elected the National President of the Bharatiya Janata Party, the Chhattisgarh leader who "
    "took over from J. P. Nadda. The party's organisational president is a full-time post, so the name here is "
    "Nitin Nabin. Check: 'Nitin Nabin became the BJP National President.'",
    "নিতিন নবীন ভাৰতীয় জনতা পাৰ্টিৰ ৰাষ্ট্ৰীয় সভাপতি হিচাপে নিৰ্বাচিত হয়, "
    "জে. পি. নাড্ডাৰ পৰা দায়িত্ব লোৱা ছত্তীশগড়ৰ নেতা। "
    "পৰীক্ষা: 'নিতিন নবীন বি.জে.পি.ৰ ৰাষ্ট্ৰীয় সভাপতি হয়।'"),
4: ("V. D. Satheesan was elected the Chief Minister of Kerala in May 2026, the Congress leader who formed the "
    "ministry after the result. Pinarayi Vijayan had held the post, so the name here is V. D. Satheesan. "
    "Check: 'V. D. Satheesan became the Chief Minister of Kerala.'",
    "ভি. ডি. সত্যেশান ২০২৬ চনৰ মে'ত কেৰালাৰ মুখ্যমন্ত্ৰী হিচাপে নিৰ্বাচিত হয়, "
    "ফলাফলৰ পিছত মন্ত্ৰালয় গঠন কৰা কংগ্ৰেছ নেতা। "
    "পৰীক্ষা: 'ভি. ডি. সত্যেশান কেৰালাৰ মুখ্যমন্ত্ৰী হয়।'"),
5: ("D. K. Shivakumar took over as the Chief Minister of Karnataka from Siddaramaiah, the power-sharing arrangement "
    "that the Congress had agreed. B. S. Yediyurappa belongs to the BJP, so the name here is D. K. Shivakumar. "
    "Check: 'D. K. Shivakumar took over from Siddaramaiah.'",
    "ডি. কে. শিৱকুমাৰে সিদ্ধৰামাইয়াৰ পৰা কৰ্ণাটকৰ মুখ্যমন্ত্ৰীৰ দায়িত্ব লয়, "
    "কংগ্ৰেছে ঠিক কৰা ক্ষমতা ভাগ-বাটোৱাৰাৰ অনুসৰি। "
    "পৰীক্ষা: 'ডি. কে. শিৱকুমাৰে সিদ্ধৰামাইয়াৰ পৰা দায়িত্ব লয়।'"),
6: ("Samrat Choudhary replaced Nitish Kumar as Bihar's Chief Minister, the BJP leader who took the chair in April "
    "2026. Tejashwi Yadav leads the opposition instead, so the name here is Samrat Choudhary. "
    "Check: 'Samrat Choudhary replaced Nitish Kumar as Chief Minister.'",
    "সম্ৰাট চৌধাৰীয়ে নীতিশ কুমাৰৰ সলনি বিহাৰৰ মুখ্যমন্ত্ৰী হয়, ২০২৬ চনৰ এপ্ৰিলত "
    "পদ লোৱা বি.জে.পি. নেতা। "
    "পৰীক্ষা: 'সম্ৰাট চৌধাৰীয়ে নীতিশ কুমাৰৰ সলনি মুখ্যমন্ত্ৰী হয়।'"),
7: ("Justice Surya Kant is serving as the Chief Justice of India in 2026, having taken office in November 2025 "
    "after Justice Sanjiv Khanna. D. Y. Chandrachud retired earlier, so the name here is Justice Surya Kant. "
    "Check: 'Justice Surya Kant is the Chief Justice of India in 2026.'",
    "২০২৬ চনত ভাৰতৰ প্ৰধান ন্যায়াধীশ হিচাপে কৰ্মৰত ন্যায়াধীশ সূৰ্য কান্ত, "
    "২০২৫ চনৰ নৱেম্বৰত দায়িত্ব লোৱা। "
    "পৰীক্ষা: 'ন্যায়াধীশ সূৰ্য কান্ত ২০২৬ চনত ভাৰতৰ প্ৰধান ন্যায়াধীশ।'"),
8: ("C. P. Radhakrishnan holds the office of Vice President of India, elected in September 2025 after the term of "
    "Jagdeep Dhankhar. The President holds a different office, so the name here is C. P. Radhakrishnan. "
    "Check: 'C. P. Radhakrishnan is the Vice President of India.'",
    "চি. পি. ৰাধাকৃষ্ণণ ভাৰতৰ উপ-ৰাষ্ট্ৰপতি, ২০২৫ চনৰ ছেপ্তেম্বৰত নিৰ্বাচিত। "
    "পৰীক্ষা: 'চি. পি. ৰাধাকৃষ্ণণ ভাৰতৰ উপ-ৰাষ্ট্ৰপতি।'"),
9: ("Rekha Gupta is the Chief Minister of Delhi, the BJP leader who took office in February 2025 after the "
    "assembly election. Atishi held the post before her, so the name here is Rekha Gupta. "
    "Check: 'Rekha Gupta is the Chief Minister of Delhi.'",
    "ৰেখা গুপ্তা দিল্লীৰ মুখ্যমন্ত্ৰী, ২০২৫ চনৰ ফেব্ৰুৱাৰীত পদ লোৱা বি.জে.পি. "
    "নেতা। "
    "পৰীক্ষা: 'ৰেখা গুপ্তা দিল্লীৰ মুখ্যমন্ত্ৰী।'"),
10: ("Varsha Ashok Aglawe became the first woman Director General of the Geological Survey of India, the survey "
     "that maps the country's rocks and minerals. A woman headed ISRO's projects elsewhere, so the name here is "
     "Varsha Ashok Aglawe. Check: 'Varsha Ashok Aglawe became the first woman DG of the Geological Survey of India.'",
     "বৰ্ষা অশোক আগলাৱে ভাৰতীয় ভূতাত্ত্বিক সৰ্বেক্ষণৰ প্ৰথম মহিলা সঞ্চালক "
     "প্ৰধান হন। "
     "পৰীক্ষা: 'বৰ্ষা অশোক আগলাৱে ভূতাত্ত্বিক সৰ্বেক্ষণৰ প্ৰথম মহিলা সঞ্চালক প্ৰধান হয়।'"),
11: ("Nitish Kumar took charge as the Chief Minister of Bihar after the NDA's 2025 election victory, the ninth time "
     "he held the post. Samrat Choudhary took over from him in 2026, so the name here is Nitish Kumar. "
     "Check: 'Nitish Kumar became Chief Minister after the 2025 Bihar election.'",
     "এন.ডি.এ.ৰ ২০২৫ নিৰ্বাচনী জয়ৰ পিছত নীতিশ কুমাৰে বিহাৰৰ মুখ্যমন্ত্ৰী হিচাপে "
     "দায়িত্ব লয়। "
     "পৰীক্ষা: '২০২৫ বিহাৰ নিৰ্বাচনৰ পিছত নীতিশ কুমাৰ মুখ্যমন্ত্ৰী হয়।'"),
12: ("Suvendu Adhikari was elected the Chief Minister of West Bengal in the 2026 election, the first BJP leader to "
     "hold the chair. Mamata Banerjee had led the state before, so the name here is Suvendu Adhikari. "
     "Check: 'Suvendu Adhikari became the Chief Minister of West Bengal.'",
     "সুবেন্দু অধিকাৰী ২০২৬ নিৰ্বাচনত পশ্চিম বংগৰ মুখ্যমন্ত্ৰী নিৰ্বাচিত হয়, পদ "
     "লোৱা প্ৰথম বি.জে.পি. নেতা। "
     "পৰীক্ষা: 'সুবেন্দু অধিকাৰী পশ্চিম বংগৰ মুখ্যমন্ত্ৰী হয়।'"),
13: ("Vijay became the Chief Minister of Tamil Nadu following the 2026 assembly election, the actor whose Tamilaga "
     "Vettri Kazhagam won in its first contest. M. K. Stalin had held the post since 2021, so the name here is "
     "Vijay. Check: 'Vijay became the Chief Minister of Tamil Nadu in 2026.'",
     "২০২৬ বিধানসভা নিৰ্বাচনৰ পিছত বিজয় তামিলনাডুৰ মুখ্যমন্ত্ৰী হয়, যাৰ তামিলগা "
     "বেট্ৰি কাজগমে প্ৰথম নিৰ্বাচনতে জিকে। "
     "পৰীক্ষা: 'বিজয় ২০২৬ চনত তামিলনাডুৰ মুখ্যমন্ত্ৰী হয়।'"),
14: ("Himanta Biswa Sarma was appointed the Chief Minister of Assam in the 2026 election, the BJP leader who "
     "retained the state for the NDA. Tarun Gogoi led the Congress years earlier, so the name here is Himanta "
     "Biswa Sarma. Check: 'Himanta Biswa Sarma continued as the Chief Minister of Assam.'",
     "২০২৬ নিৰ্বাচনত হিমন্ত বিশ্ব শৰ্মা অসমৰ মুখ্যমন্ত্ৰী হিচাপে নিযুক্ত হয়, "
     "এন.ডি.এ.ৰ হৈ ৰাজ্য ধৰি ৰখা বি.জে.পি. নেতা। "
     "পৰীক্ষা: 'হিমন্ত বিশ্ব শৰ্মা অসমৰ মুখ্যমন্ত্ৰী হৈ থাকে।'"),
15: ("N. Rangaswamy was elected the Chief Minister of Puducherry in 2026, the NR Congress leader who formed the "
     "ministry with its ally. V. Narayanasamy had held the post earlier, so the name here is N. Rangaswamy. "
     "Check: 'N. Rangaswamy became the Chief Minister of Puducherry.'",
     "এন. ৰংগস্বামী ২০২৬ চনত পণ্ডিচেৰীৰ মুখ্যমন্ত্ৰী নিৰ্বাচিত হয়, মিত্ৰৰ সৈতে "
     "মন্ত্ৰালয় গঠন কৰা এন.আৰ. কংগ্ৰেছ নেতা। "
     "পৰীক্ষা: 'এন. ৰংগস্বামী পণ্ডিচেৰীৰ মুখ্যমন্ত্ৰী হয়।'"),
16: ("Gyanesh Kumar was appointed the Chief Election Commissioner of India, the officer who took charge of the "
     "commission before the 2026 state elections. Rajiv Kumar had retired earlier, so the name here is Gyanesh "
     "Kumar. Check: 'Gyanesh Kumar became the Chief Election Commissioner.'",
     "জ্ঞানেশ কুমাৰ ভাৰতৰ মুখ্য নিৰ্বাচন আয়ুক্ত হিচাপে নিযুক্ত হয়, ২০২৬ ৰাজ্যিক "
     "নিৰ্বাচনৰ আগে আয়োগৰ দায়িত্ব লোৱা বিষয়া। "
     "পৰীক্ষা: 'জ্ঞানেশ কুমাৰ মুখ্য নিৰ্বাচন আয়ুক্ত হয়।'"),
17: ("Arvind Panagariya was appointed the Chairman of the 16th Finance Commission, the panel that recommends the "
     "share of taxes going to the states. N. K. Singh chaired the fifteenth, so the name here is Arvind "
     "Panagariya. Check: 'Arvind Panagariya chairs the 16th Finance Commission.'",
     "অৰবিন্দ পাণাগড়িয়া ষোড়শ বিত্ত আয়োগৰ অধ্যক্ষ হিচাপে নিযুক্ত হয়, ৰাজ্যলৈ "
     "যোৱা কৰৰ অংশ সুপাৰিশ কৰা আয়োগ। "
     "পৰীক্ষা: 'অৰবিন্দ পাণাগড়িয়া ষোড়শ বিত্ত আয়োগৰ অধ্যক্ষ।'"),
18: ("Ajit Doval continues as India's National Security Adviser for a third term, the post he has held since 2014. "
     "The Foreign Secretary handles diplomacy instead, so the name here is Ajit Doval. "
     "Check: 'Ajit Doval continues as National Security Adviser.'",
     "অজিত ডোভাল তৃতীয়বাৰৰ বাবে ভাৰতৰ ৰাষ্ট্ৰীয় সুৰক্ষা উপদেষ্টা হিচাপে অব্যাহত "
     "আছে, ২০১৪ চনৰ পৰা থকা পদত। "
     "পৰীক্ষা: 'অজিত ডোভাল ৰাষ্ট্ৰীয় সুৰক্ষা উপদেষ্টা হিচাপে অব্যাহত।'"),
19: ("Vikram Misri took charge as the Foreign Secretary of India in 2024, the diplomat who had served in China and "
     "as Deputy NSA. Harsh Vardhan Shringla held the post earlier, so the name here is Vikram Misri. "
     "Check: 'Vikram Misri became the Foreign Secretary in 2024.'",
     "বিক্ৰম মিছৰীয়ে ২০২৪ চনত ভাৰতৰ বিদেশ সচিব হিচাপে দায়িত্ব লয়, চীনত "
     "কাম কৰা কূটনীতিবিদ। "
     "পৰীক্ষা: 'বিক্ৰম মিছৰী ২০২৪ চনত বিদেশ সচিব হয়।'"),
20: ("Ravi Agrawal heads the Central Board of Direct Taxes, the board that administers income tax. The indirect "
     "tax board has another chairman, so the name here is Ravi Agrawal. "
     "Check: 'Ravi Agrawal heads the Central Board of Direct Taxes.'",
     "ৰবি আগৰৱালে প্ৰত্যক্ষ কৰৰ কেন্দ্ৰীয় পৰিষদৰ মুৰব্বী, আয়কৰ প্ৰশাসন কৰা "
     "পৰিষদ। "
     "পৰীক্ষা: 'ৰবি আগৰৱালে প্ৰত্যক্ষ কৰৰ কেন্দ্ৰীয় পৰিষদৰ মুৰব্বী।'"),
21: ("Anil Kumar Lahoti heads the Telecom Regulatory Authority of India, the regulator that sets the tariff rules "
     "for calls and data. The telecom ministry frames policy instead, so the name here is Anil Kumar Lahoti. "
     "Check: 'Anil Kumar Lahoti heads TRAI.'",
     "অনিল কুমাৰ লাহোতীয়ে ভাৰতীয় দূৰসংযোগ নিয়ন্ত্ৰণ কৰ্তৃপক্ষৰ মুৰব্বী, কল আৰু "
     "ডেটাৰ শুল্ক নিয়ম নিৰ্ধাৰণ কৰা নিয়ন্ত্ৰক। "
     "পৰীক্ষা: 'অনিল কুমাৰ লাহোতীয়ে ট্ৰাইৰ মুৰব্বী।'"),
22: ("Satyaki Acharya was appointed the Chairman of the Railway Board of India, the officer who heads the board "
     "under the Railways Ministry. Jaya Verma Sinha had served as chairperson earlier, so the name here is Satyaki "
     "Acharya. Check: 'Satyaki Acharya chairs the Railway Board.'",
     "সত্যকী আচাৰ্যই ভাৰতৰ ৰে'লৱে বৰ্ডৰ অধ্যক্ষ হিচাপে নিযুক্ত হয়, ৰে'ল "
     "মন্ত্ৰালয়ৰ অধীনৰ বৰ্ডৰ মুৰব্বী। "
     "পৰীক্ষা: 'সত্যকী আচাৰ্য ৰে'লৱে বৰ্ডৰ অধ্যক্ষ।'"),
23: ("Sanjay Kumar Agarwal took charge as the Chairman of the Central Board of Indirect Taxes and Customs, the board "
     "that collects GST and customs duty. The direct tax board has another head, so the name here is Sanjay Kumar "
     "Agarwal. Check: 'Sanjay Kumar Agarwal chairs the CBIC.'",
     "সঞ্জয় কুমাৰ আগৰৱালে পৰোক্ষ কৰ আৰু শুল্কৰ কেন্দ্ৰীয় পৰিষদৰ অধ্যক্ষ "
     "হিচাপে দায়িত্ব লয়, জি.এছ.টি. আৰু শুল্ক সংগ্ৰহ কৰা পৰিষদ। "
     "পৰীক্ষা: 'সঞ্জয় কুমাৰ আগৰৱালে চি.বি.আই.চি.ৰ অধ্যক্ষ।'"),
24: ("Tuhin Kanta Pandey was appointed the Chairman of the Securities and Exchange Board of India, the market "
     "regulator that oversees the exchanges. The RBI governs banks instead, so the name here is Tuhin Kanta Pandey. "
     "Check: 'Tuhin Kanta Pandey chairs SEBI.'",
     "তুহিন কান্ত পাণ্ডে ভাৰতীয় চিকিউৰিটিজ আৰু এক্সচেঞ্জ বৰ্ডৰ অধ্যক্ষ হিচাপে "
     "নিযুক্ত হয়, বজাৰ নিয়ন্ত্ৰক। "
     "পৰীক্ষা: 'তুহিন কান্ত পাণ্ডে ছেবিৰ অধ্যক্ষ।'"),
25: ("Sanjay Malhotra is serving as the Governor of the Reserve Bank of India, the officer who took charge in "
     "December 2024 after Shaktikanta Das. The SEBI chief holds another post, so the name here is Sanjay "
     "Malhotra. Check: 'Sanjay Malhotra is the Governor of the RBI.'",
     "সঞ্জয় মলহোত্ৰা ভাৰতীয় ৰিজাৰ্ভ বেংকৰ গৱৰ্নৰ, ২০২৪ চনৰ ডিচেম্বৰত শক্তিকান্ত "
     "দাসৰ পিছত দায়িত্ব লোৱা। "
     "পৰীক্ষা: 'সঞ্জয় মলহোত্ৰা আৰ.বি.আই.ৰ গৱৰ্নৰ।'"),
26: ("B. V. R. Subrahmanyam took charge as the Chief Executive Officer of NITI Aayog, the officer who runs the "
     "policy think tank's secretariat. The Vice Chairman chairs the body instead, so the name here is B. V. R. "
     "Subrahmanyam. Check: 'B. V. R. Subrahmanyam is the CEO of NITI Aayog.'",
     "বি. ভি. আৰ. সুব্ৰহ্মণ্যমে নীতি আয়োগৰ মুখ্য কাৰ্যবাহী বিষয়া হিচাপে দায়িত্ব "
     "লয়। "
     "পৰীক্ষা: 'বি. ভি. আৰ. সুব্ৰহ্মণ্যম নীতি আয়োগৰ মুখ্য কাৰ্যবাহী বিষয়া।'"),
27: ("V. Narayanan was appointed the Chairman of the Indian Space Research Organisation, the rocket scientist who "
     "took charge in January 2025. S. Somanath had led ISRO before, so the name here is V. Narayanan. "
     "Check: 'V. Narayanan chairs ISRO.'",
     "ভি. নাৰায়ণন ভাৰতীয় মহাকাশ গৱেষণা সংস্থাৰ অধ্যক্ষ হিচাপে নিযুক্ত হয়, "
     "২০২৫ চনৰ জানুৱাৰীত দায়িত্ব লোৱা ৰকেট বিজ্ঞানী। "
     "পৰীক্ষা: 'ভি. নাৰায়ণন ইছৰ'ৰ অধ্যক্ষ।'"),
28: ("Samir V. Kamat took charge as the Chairman of the Defence Research and Development Organisation, the "
     "metallurgist who leads the defence labs. ISRO builds launch vehicles instead, so the name here is Samir V. "
     "Kamat. Check: 'Samir V. Kamat chairs the DRDO.'",
     "সমীৰ ভি. কমত প্ৰতিৰক্ষা গৱেষণা আৰু উন্নয়ন সংস্থাৰ অধ্যক্ষ হিচাপে দায়িত্ব "
     "লয়, প্ৰতিৰক্ষা পৰীক্ষাগাৰ চলোৱা ধাতুবিদ। "
     "পৰীক্ষা: 'সমীৰ ভি. কমত ডি.আৰ.ডি.অ.ৰ অধ্যক্ষ।'"),
29: ("Vijaya Kishore Rahatkar was appointed the Chairperson of the National Commission for Women, the body that "
     "hears complaints of discrimination against women. The NHRC handles wider rights, so the name here is Vijaya "
     "Kishore Rahatkar. Check: 'Vijaya Kishore Rahatkar chairs the National Commission for Women.'",
     "বিজয়া কিশোৰ ৰাহাটকাৰ ৰাষ্ট্ৰীয় মহিলা আয়োগৰ অধ্যক্ষ হিচাপে নিযুক্ত হয়, "
     "মহিলাৰ বিৰুদ্ধে বৈষম্যৰ অভিযোগ শুনা সংস্থা। "
     "পৰীক্ষা: 'বিজয়া কিশোৰ ৰাহাটকাৰ ৰাষ্ট্ৰীয় মহিলা আয়োগৰ অধ্যক্ষ।'"),
30: ("Justice Prakash Shrivastava heads the National Green Tribunal, the court that hears environmental disputes. "
     "The Supreme Court hears constitutional matters instead, so the name here is Justice Prakash Shrivastava. "
     "Check: 'Justice Prakash Shrivastava heads the NGT.'",
     "ন্যায়াধীশ প্ৰকাশ শ্ৰীবাস্তৱে ৰাষ্ট্ৰীয় সেউজ ন্যায়াধিকৰণৰ মুৰব্বী, পৰিৱেশ "
     "বিবাদ শুনা ন্যায়ালয়। "
     "পৰীক্ষা: 'ন্যায়াধীশ প্ৰকাশ শ্ৰীবাস্তৱ এন.জি.টি.ৰ মুৰব্বী।'"),
31: ("V. Anantha Nageswaran was appointed the Chief Economic Adviser to the Government of India, the economist who "
     "writes the Economic Survey. The RBI Governor sets interest rates instead, so the name here is V. Anantha "
     "Nageswaran. Check: 'V. Anantha Nageswaran is the Chief Economic Adviser.'",
     "ভি. অনন্ত নাগেশ্বৰণ ভাৰত চৰকাৰৰ মুখ্য অৰ্থনৈতিক উপদেষ্টা হিচাপে নিযুক্ত "
     "হয়, অৰ্থনৈতিক সমীক্ষা লিখা অৰ্থনীতিবিদ। "
     "পৰীক্ষা: 'ভি. অনন্ত নাগেশ্বৰণ মুখ্য অৰ্থনৈতিক উপদেষ্টা।'"),
}
