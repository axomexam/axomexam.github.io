"""World history, batch 1378, rows 240-279, with twelve repeats and both stem-year flags repaired."""
R = {}
T = {}
X = {}
S = {}
N = {}

N[251] = ("The treaty that ended the American Revolutionary War was signed in",
          "আমেৰিকান স্বাধীনতা যুদ্ধ শেষ কৰা সন্ধিত ইয়াত স্বাক্ষৰ হৈছিল")

S[240] = ("The Assyrian civilisation flourished in", "অচিৰীয় সভ্যতা ইয়াত বিকশিত হৈছিল",
 [("the Andes", "এণ্ডিজ"), ("northern Mesopotamia", "উত্তৰ মেছ'পটেমিয়া"),
  ("the Aegean region", "এজিয়ান অঞ্চল"), ("central Mexico", "মধ্য মেক্সিকো")], 1)
S[245] = ("The Olmec civilisation flourished in", "অলমেক সভ্যতা ইয়াত বিকশিত হৈছিল",
 [("the land between the Tigris and the Euphrates", "টাইগ্ৰিছ আৰু ইউফ্ৰেটিছৰ মাজৰ ভূমি"),
  ("the Gulf coast of Mexico", "মেক্সিকোৰ উপসাগৰীয় উপকূল"),
  ("the valley of the Yellow River", "হালধীয়া নদীৰ উপত্যকা"), ("the Andes", "এণ্ডিজ")], 1)
S[247] = ("The Norte Chico civilisation flourished in", "নৰ্তে চিক' সভ্যতা ইয়াত বিকশিত হৈছিল",
 [("the Aegean region", "এজিয়ান অঞ্চল"), ("the coast of Peru", "পেৰুৰ উপকূল"),
  ("Anatolia", "আনাতলিয়া"), ("central Mexico", "মধ্য মেক্সিকো")], 1)
S[253] = ("The Treaty of Karlowitz was signed in", "কাৰ্ল'ভিৎজ সন্ধিত ইয়াত স্বাক্ষৰ হৈছিল",
 [("1699", "1699"), ("1713", "1713"), ("1648", "1648"), ("1494", "1494")], 0)
S[255] = ("The Treaty of Ghent was signed in", "ঘেণ্ট সন্ধিত ইয়াত স্বাক্ষৰ হৈছিল",
 [("1814", "1814"), ("1815", "1815"), ("1783", "1783"), ("1713", "1713")], 0)
S[259] = ("The Treaty of Amsterdam was signed in", "এমষ্টাৰডাম সন্ধিত ইয়াত স্বাক্ষৰ হৈছিল",
 [("1992", "1992"), ("1997", "1997"), ("2001", "2001"), ("2004", "2004")], 1)
S[262] = ("The Pala empire was founded by", "পাল সাম্ৰাজ্য ইয়াৰ দ্বাৰা প্ৰতিষ্ঠিত হৈছিল",
 [("Harshavardhana", "হৰ্ষবৰ্ধন"), ("Gopala", "গোপাল"),
  ("Pulakeshin II", "পুলকেশিন দ্বিতীয়"), ("Rajendra Chola", "ৰাজেন্দ্ৰ চোল")], 1)
S[263] = ("The Maratha empire was founded by", "মাৰাঠা সাম্ৰাজ্য ইয়াৰ দ্বাৰা প্ৰতিষ্ঠিত হৈছিল",
 [("Bajirao I", "বাজিৰাও প্ৰথম"), ("Sambhaji", "সম্ভাজী"),
  ("Shivaji", "শিৱাজী"), ("Balaji Vishwanath", "বালাজী বিশ্বনাথ")], 2)
S[265] = ("The Vijayanagara empire was founded by", "বিজয়নগৰ সাম্ৰাজ্য ইয়াৰ দ্বাৰা প্ৰতিষ্ঠিত হৈছিল",
 [("Krishnadevaraya", "কৃষ্ণদেৱৰায়"), ("Harihara and Bukka", "হৰিহৰ আৰু বুক্কা"),
  ("Rama Raya", "ৰাম ৰায়"), ("Devaraya II", "দেৱৰায় দ্বিতীয়")], 1)
S[269] = ("The Sikh empire was founded by", "শিখ সাম্ৰাজ্য ইয়াৰ দ্বাৰা প্ৰতিষ্ঠিত হৈছিল",
 [("Guru Gobind Singh", "গুৰু গোবিন্দ সিং"), ("Banda Singh Bahadur", "বন্দা সিং বাহাদুৰ"),
  ("Ranjit Singh", "ৰণজিৎ সিং"), ("Dalip Singh", "দলিপ সিং")], 2)
S[272] = ("The Spanish-American War was fought during", "স্পেনিছ-আমেৰিকান যুদ্ধ ইয়াৰ সময়ত হৈছিল",
 [("1861 to 1865", "1861 ৰপৰা 1865 লৈ"), ("1898", "1898"),
  ("1899 to 1902", "1899 ৰপৰা 1902 লৈ"), ("1853 to 1856", "1853 ৰপৰা 1856 লৈ")], 1)
S[275] = ("The Vietnam War was fought during", "ভিয়েটনাম যুদ্ধ ইয়াৰ সময়ত হৈছিল",
 [("1950 to 1953", "1950 ৰপৰা 1953 লৈ"), ("1955 to 1975", "1955 ৰপৰা 1975 লৈ"),
  ("1965 to 1975", "1965 ৰপৰা 1975 লৈ"), ("1946 to 1954", "1946 ৰপৰা 1954 লৈ")], 1)
S[278] = ("The Spanish Civil War was fought during", "স্পেনিছ গৃহযুদ্ধ ইয়াৰ সময়ত হৈছিল",
 [("1870 to 1871", "1870 ৰপৰা 1871 লৈ"), ("1914 to 1918", "1914 ৰপৰা 1918 লৈ"),
  ("1936 to 1939", "1936 ৰপৰা 1939 লৈ"), ("1939 to 1945", "1939 ৰপৰা 1945 লৈ")], 2)

R[240] = (
 "Assyria grew up around the cities of Assur and Nineveh in northern Mesopotamia, and its armies and libraries made "
 "it the great power of the ancient Near East. The Andes, the Aegean and Mexico belong to other civilisations, so "
 "northern Mesopotamia is the answer. Check: the Assyrian civilisation flourished in northern Mesopotamia.",
 "অচিৰিয়া উত্তৰ মেছ'পটেমিয়াৰ আছুৰ আৰু নিনেভেহ চহৰৰ চাৰিওফালে গঢ় লৈছিল, আৰু ইয়াৰ সেনা আৰু পুথিভঁৰালে ইয়াক "
 "প্ৰাচীন নিকট পূবৰ মহাশক্তি কৰিছিল। এণ্ডিজ, এজিয়ান আৰু মেক্সিকো আন সভ্যতাৰ, গতিকে উত্তৰ মেছ'পটেমিয়াই উত্তৰ। "
 "পৰীক্ষা: অচিৰীয় সভ্যতা উত্তৰ মেছ'পটেমিয়াত বিকশিত হৈছিল।")

R[241] = (
 "Egyptian civilisation grew along the Nile, whose yearly flood left fresh soil and made farming possible in a desert, "
 "as Herodotus wrote. The Iranian plateau, the Aegean and Anatolia are other regions, so the valley of the Nile is "
 "the answer. Check: the Egyptian civilisation flourished in the valley of the Nile.",
 "মিচৰীয় সভ্যতা নীল নদীৰ কাষেৰে গঢ় লৈছিল, যাৰ বছৰেকীয়া বানে নতুন মাটি এৰি মৰুভূমিত খেতি সম্ভৱ কৰিছিল, হেৰ'ড'টাছে "
 "লিখাৰ দৰে। ইৰানী মালভূমি, এজিয়ান আৰু আনাতলিয়া আন অঞ্চল, গতিকে নীল নদীৰ উপত্যকাই উত্তৰ। পৰীক্ষা: মিচৰীয় সভ্যতা "
 "নীল নদীৰ উপত্যকাত বিকশিত হৈছিল।")

R[242] = (
 "Chinese civilisation began in the loess plain of the Yellow River, where millet and later wheat were farmed and the "
 "Shang and Zhou states rose. Southern Mesopotamia, Italy and north west India are other homes, so the valley of the "
 "Yellow River is the answer. Check: the Chinese civilisation flourished in the valley of the Yellow River.",
 "চীনা সভ্যতা হালধীয়া নদীৰ লোছ সমতলত আৰম্ভ হৈছিল, য'ত কোদো আৰু পিছত ঘেঁহু খেতি কৰা হৈছিল আৰু ছাং আৰু জৌ ৰাজ্য "
 "উঠিছিল। দক্ষিণ মেছ'পটেমিয়া, ইটালী আৰু উত্তৰ-পশ্চিম ভাৰত আন ঠাই, গতিকে হালধীয়া নদীৰ উপত্যকাই উত্তৰ। পৰীক্ষা: "
 "চীনা সভ্যতা হালধীয়া নদীৰ উপত্যকাত বিকশিত হৈছিল।")

R[243] = (
 "Greek civilisation grew round the Aegean, in the city states of the Greek mainland, the islands and the coast of "
 "Asia Minor. Anatolia, Mesoamerica and Mesopotamia are other regions, so the Aegean region is the answer. "
 "Check: the Greek civilisation flourished in the Aegean region.",
 "গ্ৰীক সভ্যতা এজিয়ানৰ চাৰিওফালে, গ্ৰীক মূল ভূখণ্ডৰ নগৰ ৰাষ্ট্ৰ, দ্বীপ আৰু এছিয়া মাইনৰৰ উপকূলত গঢ় লৈছিল। আনাতলিয়া, "
 "মেছোআমেৰিকা আৰু মেছ'পটেমিয়া আন অঞ্চল, গতিকে এজিয়ান অঞ্চলেই উত্তৰ। পৰীক্ষা: গ্ৰীক সভ্যতা এজিয়ান অঞ্চলত বিকশিত "
 "হৈছিল।")

R[244] = (
 "Roman civilisation began in Latium on the Italian peninsula, and from Rome it spread over the Mediterranean world. "
 "North west India, Mexico and the Nile belong to other cultures, so the Italian peninsula is the answer. "
 "Check: the Roman civilisation flourished in the Italian peninsula.",
 "ৰোমান সভ্যতা ইটালীয় উপদ্বীপৰ লাটিয়ামত আৰম্ভ হৈ ৰোমৰ পৰা ভূমধ্য জগতজুৰি বিয়পিছিল। উত্তৰ-পশ্চিম ভাৰত, মেক্সিকো "
 "আৰু নীল আন সংস্কৃতিৰ, গতিকে ইটালীয় উপদ্বীপেই উত্তৰ। পৰীক্ষা: ৰোমান সভ্যতা ইটালীয় উপদ্বীপত বিকশিত হৈছিল।")

R[245] = (
 "The Olmec built their towns and carved the giant stone heads on the Gulf coast of Mexico from about 1200 BCE, and "
 "they are called the mother culture of Mesoamerica. Mesopotamia, China and the Andes are other regions, so the Gulf "
 "coast of Mexico is the answer. Check: the Olmec civilisation flourished in the Gulf coast of Mexico.",
 "অলমেকে প্ৰায় 1200 খ্ৰীষ্টপূৰ্বৰ পৰা মেক্সিকোৰ উপসাগৰীয় উপকূলত নিজৰ নগৰ সাজি বিশাল শিলৰ মূৰ খোদাই কৰিছিল, আৰু "
 "তেওঁলোকক মেছোআমেৰিকাৰ মাতৃ সংস্কৃতি বোলা হয়। মেছ'পটেমিয়া, চীন আৰু এণ্ডিজ আন অঞ্চল, গতিকে মেক্সিকোৰ উপসাগৰীয় "
 "উপকূলেই উত্তৰ। পৰীক্ষা: অলমেক সভ্যতা মেক্সিকোৰ উপসাগৰীয় উপকূলত বিকশিত হৈছিল।")

R[246] = (
 "The Aztecs built their capital Tenochtitlan on a lake island in the valley of central Mexico and ruled an empire "
 "tributary to it. The Nile, Iran and the Aegean belong to other peoples, so central Mexico is the answer. "
 "Check: the Aztec civilisation flourished in central Mexico.",
 "আজটেকসকলে মধ্য মেক্সিকোৰ উপত্যকাৰ হ্ৰদৰ দ্বীপত টেনোচটিটলান ৰাজধানী সাজি তাক কৰ দিয়া সাম্ৰাজ্য শাসন কৰিছিল। নীল, "
 "ইৰাণ আৰু এজিয়ান আন লোকৰ, গতিকে মধ্য মেক্সিকোৱেই উত্তৰ। পৰীক্ষা: আজটেক সভ্যতা মধ্য মেক্সিকোত বিকশিত হৈছিল।")

R[247] = (
 "The Norte Chico or Caral civilisation raised platform mounds and irrigation canals on the coast of Peru before "
 "3000 BCE, the oldest urban culture of the Americas. The Aegean, Anatolia and Mexico are other regions, so the coast "
 "of Peru is the answer. Check: the Norte Chico civilisation flourished on the coast of Peru.",
 "নৰ্তে চিক' অৰ্থাৎ কাৰাল সভ্যতাই 3000 খ্ৰীষ্টপূৰ্বৰ আগতে পেৰুৰ উপকূলত মঞ্চ টিলা আৰু জলসিঞ্চন খাল সাজিছিল, "
 "আমেৰিকাৰ আটাইতকৈ পুৰণি নগৰীয়া সংস্কৃতি। এজিয়ান, আনাতলিয়া আৰু মেক্সিকো আন অঞ্চল, গতিকে পেৰুৰ উপকূলেই উত্তৰ। "
 "পৰীক্ষা: নৰ্তে চিক' সভ্যতা পেৰুৰ উপকূলত বিকশিত হৈছিল।")

R[248] = (
 "The Persian empire and its culture centred on the Iranian plateau, with Persepolis, Susa and Ecbatana among its "
 "cities. The Aegean, Anatolia and Mesoamerica are other regions, so the Iranian plateau is the answer. "
 "Check: the Persian civilisation flourished in the Iranian plateau.",
 "পাৰ্ছীয় সাম্ৰাজ্য আৰু ইয়াৰ সংস্কৃতি ইৰানী মালভূমিত কেন্দ্ৰীভূত আছিল, পাৰ্ছেপলিছ, ছুছা আৰু একবাটানা ইয়াৰ চহৰ। "
 "এজিয়ান, আনাতলিয়া আৰু মেছোআমেৰিকা আন অঞ্চল, গতিকে ইৰানী মালভূমিয়েই উত্তৰ। পৰীক্ষা: পাৰ্ছীয় সভ্যতা ইৰানী "
 "মালভূমিত বিকশিত হৈছিল।")

R[249] = (
 "The Sumerians lived in southern Mesopotamia, between the lower Tigris and Euphrates, and built the first cities, "
 "temples and writing there. Italy, north west India and Mexico are other homes, so southern Mesopotamia is the "
 "answer. Check: the Sumerian civilisation flourished in southern Mesopotamia.",
 "চুমেৰীয়াসকলে নিম্ন টাইগ্ৰীছ আৰু ইউফ্ৰেটিছৰ মাজত দক্ষিণ মেছ'পটেমিয়াত বাস কৰিছিল, আৰু তাতেই প্ৰথম চহৰ, মন্দিৰ আৰু "
 "লিখন গঢ়িছিল। ইটালী, উত্তৰ-পশ্চিম ভাৰত আৰু মেক্সিকো আন ঠাই, গতিকে দক্ষিণ মেছ'পটেমিয়াই উত্তৰ। পৰীক্ষা: চুমেৰীয় "
 "সভ্যতা দক্ষিণ মেছ'পটেমিয়াত বিকশিত হৈছিল।")

R[250] = (
 "The Hittites ruled from Hattusa in central Anatolia and fought Egypt at Kadesh about 1274 BCE, the first recorded "
 "treaty. Mesoamerica, Mesopotamia and the Andes are other regions, so Anatolia is the answer. "
 "Check: the Hittite civilisation flourished in Anatolia.",
 "হিট্টীয়াসকলে মধ্য আনাতলিয়াৰ হাট্টুচাৰ পৰা শাসন কৰিছিল আৰু প্ৰায় 1274 খ্ৰীষ্টপূৰ্বত কাদেশত মিচৰৰ সৈতে যুঁজিছিল, "
 "প্ৰথম লিখিত সন্ধি। মেছোআমেৰিকা, মেছ'পটেমিয়া আৰু এণ্ডিজ আন অঞ্চল, গতিকে আনাতলিয়াই উত্তৰ। পৰীক্ষা: হিট্টীয় সভ্যতা "
 "আনাতলিয়াত বিকশিত হৈছিল।")

R[251] = (
 "The Treaty of Paris of 1783 recognised American independence, fixed the border at the Mississippi and gave "
 "fishing rights off Newfoundland. 1957, 1713 and 1905 are other treaty years, so 1783 is the answer. "
 "Check: the treaty that ended the American Revolutionary War was signed in 1783.",
 "1783 চনৰ পেৰিছ সন্ধিয়ে আমেৰিকাৰ স্বাধীনতা স্বীকাৰ কৰিছিল, সীমা মিচিচিপিত নিৰ্ধাৰণ কৰিছিল আৰু নিউফাউণ্ডলেণ্ডৰ "
 "ওচৰত মাছ ধৰাৰ অধিকাৰ দিছিল। 1957, 1713 আৰু 1905 আন সন্ধিৰ বছৰ, গতিকে 1783েই উত্তৰ। পৰীক্ষা: আমেৰিকান "
 "স্বাধীনতা যুদ্ধ শেষ কৰা সন্ধিত 1783 চনত স্বাক্ষৰ হৈছিল।")

R[252] = (
 "Spain and Portugal signed the Treaty of Tordesillas in 1494 and drew a line down the Atlantic, dividing the "
 "non-European world between them. 1992, 1815 and 1783 are other years, so 1494 is the answer. "
 "Check: the Treaty of Tordesillas was signed in 1494.",
 "স্পেইন আৰু পৰ্তুগালে 1494 চনত টৰ্ডেছিলাছ সন্ধিত স্বাক্ষৰ কৰি এটলাণ্টিকত এডাল ৰেখা টানি ইউৰোপৰ বাহিৰৰ জগত "
 "দুয়োৰে মাজত ভাগ কৰিছিল। 1992, 1815 আৰু 1783 আন বছৰ, গতিকে 1494েই উত্তৰ। পৰীক্ষা: টৰ্ডেছিলাছ সন্ধিত 1494 চনত "
 "স্বাক্ষৰ হৈছিল।")

R[253] = (
 "The Treaty of Karlowitz of 1699 took Hungary and Transylvania from the Ottoman empire and gave them to the "
 "Habsburgs, the first great Ottoman retreat. 1713, 1648 and 1494 are other years, so 1699 is the answer. "
 "Check: the Treaty of Karlowitz was signed in 1699.",
 "1699 চনৰ কাৰ্ল'ভিৎজ সন্ধিয়ে অট'মান সাম্ৰাজ্যৰ পৰা হাংগেৰী আৰু ট্ৰান্সিলভেনিয়া লৈ হাবছবাৰ্গক দিছিল, অট'মানৰ "
 "প্ৰথম ডাঙৰ প্ৰত্যাৱৰ্তন। 1713, 1648 আৰু 1494 আন বছৰ, গতিকে 1699েই উত্তৰ। পৰীক্ষা: কাৰ্ল'ভিৎজ সন্ধিত 1699 চনত "
 "স্বাক্ষৰ হৈছিল।")

R[254] = (
 "The Treaty of Utrecht of 1713 ended the war of the Spanish Succession and gave Britain Gibraltar and Hudson Bay "
 "trading rights. 1905, 1923 and 1648 are other years, so 1713 is the answer. "
 "Check: the Treaty of Utrecht was signed in 1713.",
 "1713 চনৰ ইউট্ৰেখ্ট সন্ধিয়ে স্পেনিছ উত্তৰাধিকাৰ যুদ্ধ অন্ত কৰিছিল আৰু ব্ৰিটেইনক জিব্ৰাল্টাৰ আৰু হাডছন উপসাগৰৰ "
 "বাণিজ্যিক অধিকাৰ দিছিল। 1905, 1923 আৰু 1648 আন বছৰ, গতিকে 1713েই উত্তৰ। পৰীক্ষা: ইউট্ৰেখ্ট সন্ধিত 1713 চনত "
 "স্বাক্ষৰ হৈছিল।")

R[255] = (
 "The Treaty of Ghent of 1814 ended the war between Britain and the United States, and news of it reached New "
 "Orleans after Jackson's victory there. 1815, 1783 and 1713 are other years, so 1814 is the answer. "
 "Check: the Treaty of Ghent was signed in 1814.",
 "1814 চনৰ ঘেণ্ট সন্ধিয়ে ব্ৰিটেইন আৰু আমেৰিকা যুক্তৰাষ্ট্ৰৰ মাজৰ যুদ্ধ অন্ত কৰিছিল, আৰু নিউ অৰ্লিন্সত জেকছনৰ "
 "বিজয়ৰ পিছতহে তাৰ বাতৰি তাত উপনীত হৈছিল। 1815, 1783 আৰু 1713 আন বছৰ, গতিকে 1814েই উত্তৰ। পৰীক্ষা: ঘেণ্ট "
 "সন্ধিত 1814 চনত স্বাক্ষৰ হৈছিল।")

R[256] = (
 "The Treaty of Sevres of 1920 took the Arab provinces and much of Anatolia from the Ottoman sultan, and the treaty "
 "never came fully into force. 1494, 1992 and 1815 are other years, so 1920 is the answer. "
 "Check: the Treaty of Sevres was signed in 1920.",
 "1920 চনৰ ছেভ্ৰেছ সন্ধিয়ে অট'মান চুলতানৰ পৰা আৰব প্ৰদেশ আৰু আনাতলিয়াৰ বহু অংশ লৈছিল, আৰু সন্ধিটো সম্পূৰ্ণৰূপে "
 "কাৰ্যকৰী হোৱা নাই। 1494, 1992 আৰু 1815 আন বছৰ, গতিকে 1920েই উত্তৰ। পৰীক্ষা: ছেভ্ৰেছ সন্ধিত 1920 চনত স্বাক্ষৰ "
 "হৈছিল।")

R[257] = (
 "The Treaty of Lausanne of 1923 replaced Sevres, fixed the borders of modern Turkey and settled a population "
 "exchange with Greece. 1648, 1842 and 1920 are other years, so 1923 is the answer. "
 "Check: the Treaty of Lausanne was signed in 1923.",
 "1923 চনৰ ল'জান সন্ধিয়ে ছেভ্ৰেছৰ ঠাই লৈ আধুনিক তুৰ্কীৰ সীমা নিৰ্ধাৰণ কৰিছিল আৰু গ্ৰীচৰ সৈতে জনসংখ্যা বিনিময় "
 "স্থিৰ কৰিছিল। 1648, 1842 আৰু 1920 আন বছৰ, গতিকে 1923েই উত্তৰ। পৰীক্ষা: ল'জান সন্ধিত 1923 চনত স্বাক্ষৰ হৈছিল।")

R[258] = (
 "The Treaty of Rome of 1957 set up the European Economic Community, the forerunner of the European Union. 1713, "
 "1905 and 1923 are other years, so 1957 is the answer. Check: the Treaty of Rome was signed in 1957.",
 "1957 চনৰ ৰোম সন্ধিয়ে ইউৰোপীয় অৰ্থনৈতিক সম্প্ৰদায় প্ৰতিষ্ঠা কৰিছিল, যি ইউৰোপীয় সংঘৰ পূৰ্বসূৰী। 1713, 1905 "
 "আৰু 1923 আন বছৰ, গতিকে 1957েই উত্তৰ। পৰীক্ষা: ৰোম সন্ধিত 1957 চনত স্বাক্ষৰ হৈছিল।")

R[259] = (
 "The Treaty of Amsterdam of 1997 widened the powers of the European Union and prepared the ground for the euro. "
 "1992 is Maastricht, 2001 Nice and 2004 the great enlargement, so 1997 is the answer. "
 "Check: the Treaty of Amsterdam was signed in 1997.",
 "1997 চনৰ এমষ্টাৰডাম সন্ধিয়ে ইউৰোপীয় সংঘৰ ক্ষমতা বহলাই ইউৰ'ৰ বাবে মাটি সাজিছিল। 1992 মাছট্ৰিখ্ট, 2001 নীচ "
 "আৰু 2004 ডাঙৰ সম্প্ৰসাৰণ, গতিকে 1997েই উত্তৰ। পৰীক্ষা: এমষ্টাৰডাম সন্ধিত 1997 চনত স্বাক্ষৰ হৈছিল।")

R[260] = (
 "The Treaty of Nanjing of 1842 ended the first Opium War, gave Britain Hong Kong and opened five ports to foreign "
 "trade. 1920, 1494 and 1992 are other years, so 1842 is the answer. "
 "Check: the Treaty of Nanjing was signed in 1842.",
 "1842 চনৰ নানজিং সন্ধিয়ে প্ৰথম আফিং যুদ্ধ অন্ত কৰি ব্ৰিটেইনক হংকং দিছিল আৰু পাঁচখন বন্দৰ বিদেশী বাণিজ্যলৈ "
 "মুকলি কৰিছিল। 1920, 1494 আৰু 1992 আন বছৰ, গতিকে 1842েই উত্তৰ। পৰীক্ষা: নানজিং সন্ধিত 1842 চনত স্বাক্ষৰ হৈছিল।")

R[261] = (
 "The Treaty of Portsmouth of 1905, signed in New Hampshire with Roosevelt as host, ended the Russo-Japanese War. "
 "1923, 1648 and 1842 are other years, so 1905 is the answer. Check: the Treaty of Portsmouth was signed in 1905.",
 "1905 চনৰ পৰ্টছমাউথ সন্ধি, নিউ হেম্পশ্বায়াৰত ৰুজভেল্টৰ আয়োজকত্বত স্বাক্ষৰিত, ৰাছ'-জাপান যুদ্ধ অন্ত কৰিছিল। "
 "1923, 1648 আৰু 1842 আন বছৰ, গতিকে 1905েই উত্তৰ। পৰীক্ষা: পৰ্টছমাউথ সন্ধিত 1905 চনত স্বাক্ষৰ হৈছিল।")

R[262] = (
 "Gopala founded the Pala dynasty in Bengal about 750 CE, and his heirs ruled Bihar and Bengal and supported the "
 "Buddhist monasteries. Harsha, Pulakeshin II and Rajendra Chola ruled other empires, so Gopala is the answer. "
 "Check: the Pala empire was founded by Gopala.",
 "গোপালে প্ৰায় 750 খ্ৰীষ্টাব্দত বংগত পাল ৰাজবংশ প্ৰতিষ্ঠা কৰিছিল, আৰু তেওঁৰ উত্তৰাধিকাৰীয়ে বিহাৰ আৰু বংগ শাসন "
 "কৰি বৌদ্ধ বিহাৰসমূহক সহায় কৰিছিল। হৰ্ষ, পুলকেশিন দ্বিতীয় আৰু ৰাজেন্দ্ৰ চোলে আন সাম্ৰাজ্য শাসন কৰিছিল, গতিকে "
 "গোপালেই উত্তৰ। পৰীক্ষা: পাল সাম্ৰাজ্য গোপালে প্ৰতিষ্ঠা কৰিছিল।")

R[263] = (
 "Shivaji was crowned at Raigad in 1674 and built the Maratha state out of the hill forts of the western Ghats. "
 "Bajirao I, Sambhaji and Balaji Vishwanath came later or served under him, so Shivaji is the answer. "
 "Check: the Maratha empire was founded by Shivaji.",
 "শিৱাজী 1674 চনত ৰায়গড়ত মুকুট পিন্ধি পশ্চিম ঘাটৰ পাহাৰীয়া দুৰ্গৰ পৰা মাৰাঠা ৰাজ্য গঢ়িছিল। বাজিৰাও প্ৰথম, "
 "সম্ভাজী আৰু বালাজী বিশ্বনাথ পিছত আহিছিল বা তেওঁৰ অধীনত কাম কৰিছিল, গতিকে শিৱাজীয়েই উত্তৰ। পৰীক্ষা: মাৰাঠা "
 "সাম্ৰাজ্য শিৱাজীয়ে প্ৰতিষ্ঠা কৰিছিল।")

R[264] = (
 "Genghis Khan was proclaimed ruler of the united Mongol tribes in 1206, which is counted the founding of the Mongol "
 "empire. Shivaji founded the Marathas, Cyrus Persia and Babur the Mughals, so Genghis Khan is the answer. "
 "Check: the Mongol empire was founded by Genghis Khan.",
 "চেঙ্গিজ খানক 1206 চনত একত্ৰিত মংগোল জনজাতিৰ শাসক ঘোষণা কৰা হৈছিল, যি মংগোল সাম্ৰাজ্য প্ৰতিষ্ঠা হিচাপে গণ্য হয়। "
 "শিৱাজীয়ে মাৰাঠা, চাইৰাছে পাৰ্ছিয়া আৰু বাবৰে মোগল প্ৰতিষ্ঠা কৰিছিল, গতিকে চেঙ্গিজ খানেই উত্তৰ। পৰীক্ষা: "
 "মংগোল সাম্ৰাজ্য চেঙ্গিজ খানে প্ৰতিষ্ঠা কৰিছিল।")

R[265] = (
 "Harihara and Bukka founded Vijayanagara on the Tungabhadra in 1336, and its ruins at Hampi are a World Heritage "
 "site. Krishnadevaraya, Rama Raya and Devaraya II ruled it later, so Harihara and Bukka is the answer. "
 "Check: the Vijayanagara empire was founded by Harihara and Bukka.",
 "হৰিহৰ আৰু বুক্কাই 1336 চনত তুংগভদ্ৰাৰ পাৰত বিজয়নগৰ প্ৰতিষ্ঠা কৰিছিল, আৰু হাম্পীত ইয়াৰ ভগ্নাৱশেষ বিশ্ব ঐতিহ্য। "
 "কৃষ্ণদেৱৰায়, ৰাম ৰায় আৰু দেৱৰায় দ্বিতীয়ে পিছত শাসন কৰিছিল, গতিকে হৰিহৰ আৰু বুক্কাই উত্তৰ। পৰীক্ষা: "
 "বিজয়নগৰ সাম্ৰাজ্য হৰিহৰ আৰু বুক্কাই প্ৰতিষ্ঠা কৰিছিল।")

R[266] = (
 "Chandragupta I took the title of maharajadhiraja about 320 CE and began the Gupta line that ruled the Ganges "
 "plain. Genghis Khan, Shivaji and Cyrus founded other empires, so Chandragupta I is the answer. "
 "Check: the Gupta empire was founded by Chandragupta I.",
 "চন্দ্ৰগুপ্ত প্ৰথমে প্ৰায় 320 খ্ৰীষ্টাব্দত মহাৰাজাধিৰাজ উপাধি লৈ গংগা সমতল শাসন কৰা গুপ্ত ৰাজবংশ আৰম্ভ কৰিছিল। "
 "চেঙ্গিজ খান, শিৱাজী আৰু চাইৰাছে আন সাম্ৰাজ্য প্ৰতিষ্ঠা কৰিছিল, গতিকে চন্দ্ৰগুপ্ত প্ৰথমেই উত্তৰ। পৰীক্ষা: গুপ্ত "
 "সাম্ৰাজ্য চন্দ্ৰগুপ্ত প্ৰথমে প্ৰতিষ্ঠা কৰিছিল।")

R[267] = (
 "Pachacuti became Inca ruler in 1438 and began the conquests that made Cusco the centre of an Andean empire. Osman "
 "founded the Ottomans, Charlemagne the Franks' empire and Chandragupta I the Guptas, so Pachacuti is the answer. "
 "Check: the Inca empire was founded by Pachacuti.",
 "পাছাকুটি 1438 চনত ইনকা শাসক হৈ কুছক'ক এণ্ডিয়ান সাম্ৰাজ্যৰ কেন্দ্ৰ কৰা বিজয়বোৰ আৰম্ভ কৰিছিল। অচমানে অট'মান, "
 "চাৰ্লমেইনে ফ্ৰেংকish সাম্ৰাজ্য আৰু চন্দ্ৰগুপ্ত প্ৰথমে গুপ্ত প্ৰতিষ্ঠা কৰিছিল, গতিকে পাছাকুটিয়েই উত্তৰ। পৰীক্ষা: "
 "ইনকা সাম্ৰাজ্য পাছাকুটিয়ে প্ৰতিষ্ঠা কৰিছিল।")

R[268] = (
 "Vijayalaya took Thanjavur about 850 CE and founded the Chola line, which later ruled the sea routes to south east "
 "Asia. Augustus, Chandragupta Maurya and Pachacuti founded other states, so Vijayalaya is the answer. "
 "Check: the Chola empire was founded by Vijayalaya.",
 "বিজয়ালয়ে প্ৰায় 850 খ্ৰীষ্টাব্দত থাঞ্জাৱুৰ দখল কৰি চোল ৰাজবংশ প্ৰতিষ্ঠা কৰিছিল, যি পিছত দক্ষিণ-পূব এছিয়ালৈ "
 "যোৱা সাগৰীয় পথ শাসন কৰিছিল। অগাষ্টাছ, চন্দ্ৰগুপ্ত মৌৰ্য আৰু পাছাকুটিয়ে আন ৰাজ্য প্ৰতিষ্ঠা কৰিছিল, গতিকে "
 "বিজয়ালয়েই উত্তৰ। পৰীক্ষা: চোল সাম্ৰাজ্য বিজয়ালয়ে প্ৰতিষ্ঠা কৰিছিল।")

R[269] = (
 "Ranjit Singh took Lahore in 1799 and built the Sikh empire in the Punjab, with a European trained army and his own "
 "mint. Guru Gobind Singh led the Sikhs earlier, Banda Singh Bahadur rose after him and Dalip Singh was the last "
 "ruler, so Ranjit Singh is the answer. Check: the Sikh empire was founded by Ranjit Singh.",
 "ৰণজিৎ সিঙে 1799 চনত লাহোৰ দখল কৰি পাঞ্জাবত শিখ সাম্ৰাজ্য গঢ়িছিল, ইউৰোপীয় প্ৰশিক্ষণপ্ৰাপ্ত সেনা আৰু নিজা "
 "টকা-সিক্কাৰে। গুৰু গোবিন্দ সিং আগতে শিখৰ নেতৃত্ব দিছিল, বন্দা সিং বাহাদুৰ তেওঁৰ পিছত উঠিছিল আৰু দলিপ সিং শেষ "
 "শাসক আছিল, গতিকে ৰণজিৎ সিংহেই উত্তৰ। পৰীক্ষা: শিখ সাম্ৰাজ্য ৰণজিৎ সিঙে প্ৰতিষ্ঠা কৰিছিল।")

R[270] = (
 "England and France fought the Hundred Years War from 1337 to 1453, over the French crown and Gascony, and France "
 "won at Castillon. 1904 to 1905 is the Russo-Japanese war, 1914 to 1918 the First World War and 1980 to 1988 the "
 "Iran-Iraq war, so 1337 to 1453 is the answer. Check: the Hundred Years' War was fought from 1337 to 1453.",
 "ইংলেণ্ড আৰু ফ্ৰান্সে ফ্ৰান্সৰ মুকুট আৰু গাস্কনীৰ বাবে 1337 ৰ পৰা 1453 লৈ শ বছৰীয়া যুদ্ধ কৰিছিল, আৰু কাষ্টিলনত "
 "ফ্ৰান্সে জিকিছিল। 1904 ৰপৰা 1905 ৰাছ'-জাপান, 1914 ৰপৰা 1918 প্ৰথম বিশ্বযুদ্ধ আৰু 1980 ৰপৰা 1988 ইৰাক-ইৰান "
 "যুদ্ধ, গতিকে 1337 ৰপৰা 1453 উত্তৰ। পৰীক্ষা: শ বছৰীয়া যুদ্ধ 1337 ৰপৰা 1453 লৈ হৈছিল।")

R[271] = (
 "The Thirty Years War ran from 1618 to 1648, began as a religious quarrel in Bohemia and ended with the peace of "
 "Westphalia. 1870 to 1871 is the Franco-Prussian war, 1939 to 1945 the Second World War and 1337 to 1453 the "
 "Hundred Years War, so 1618 to 1648 is the answer. Check: the Thirty Years' War was fought from 1618 to 1648.",
 "ত্ৰিশ বছৰীয়া যুদ্ধ 1618 ৰ পৰা 1648 লৈ চলিছিল, ব'হেমিয়াত ধৰ্মীয় বিবাদ হিচাপে আৰম্ভ হৈ ৱেষ্টফেলিয়াৰ শান্তিৰে "
 "শেষ হৈছিল। 1870 ৰপৰা 1871 ফ্ৰাংক'-প্ৰুছিয়ান, 1939 ৰপৰা 1945 দ্বিতীয় বিশ্বযুদ্ধ আৰু 1337 ৰপৰা 1453 শ বছৰীয়া "
 "যুদ্ধ, গতিকে 1618 ৰপৰা 1648 উত্তৰ। পৰীক্ষা: ত্ৰিশ বছৰীয়া যুদ্ধ 1618 ৰপৰা 1648 লৈ হৈছিল।")

R[272] = (
 "The United States fought Spain in 1898 and took Cuba, Puerto Rico and the Philippines in a war of a few months. "
 "1861 to 1865 is the Civil War, 1899 to 1902 the Boer war and 1853 to 1856 the Crimean war, so 1898 is the answer. "
 "Check: the Spanish-American War was fought in 1898.",
 "আমেৰিকা যুক্তৰাষ্ট্ৰই 1898 চনত স্পেইনৰ সৈতে যুঁজি কেইমাহমানৰ যুদ্ধত কিউবা, পুৱেৰ্ট' ৰিক' আৰু ফিলিপাইনছ "
 "লৈছিল। 1861 ৰপৰা 1865 গৃহযুদ্ধ, 1899 ৰপৰা 1902 ব'য়াৰ যুদ্ধ আৰু 1853 ৰপৰা 1856 ক্ৰিমিয়ান যুদ্ধ, গতিকে 1898েই "
 "উত্তৰ। পৰীক্ষা: স্পেনিছ-আমেৰিকান যুদ্ধ 1898 চনত হৈছিল।")

R[273] = (
 "The First World War ran from 1914 to 1918, from Sarajevo to the armistice at Compiegne. 1980 to 1988 is the "
 "Iran-Iraq war, 1853 to 1856 the Crimean and 1861 to 1865 the American Civil War, so 1914 to 1918 is the answer. "
 "Check: the First World War was fought from 1914 to 1918.",
 "প্ৰথম বিশ্বযুদ্ধ 1914 ৰ পৰা 1918 লৈ, ছাৰায়েভ'ৰ পৰা ক'ম্পিয়েনৰ যুদ্ধবিৰতিলৈ চলিছিল। 1980 ৰপৰা 1988 ইৰাক-ইৰান "
 "যুদ্ধ, 1853 ৰপৰা 1856 ক্ৰিমিয়ান আৰু 1861 ৰপৰা 1865 আমেৰিকান গৃহযুদ্ধ, গতিকে 1914 ৰপৰা 1918 উত্তৰ। পৰীক্ষা: "
 "প্ৰথম বিশ্বযুদ্ধ 1914 ৰপৰা 1918 লৈ হৈছিল।")

R[274] = (
 "The Second World War ran from 1939 to 1945, from the invasion of Poland to the surrender of Japan. 1337 to 1453 is "
 "the Hundred Years War, 1904 to 1905 the Russo-Japanese and 1914 to 1918 the First World War, so 1939 to 1945 is "
 "the answer. Check: the Second World War was fought from 1939 to 1945.",
 "দ্বিতীয় বিশ্বযুদ্ধ 1939 ৰ পৰা 1945 লৈ, প'লেণ্ড আক্ৰমণৰ পৰা জাপানৰ আত্মসমৰ্পণলৈ চলিছিল। 1337 ৰপৰা 1453 শ "
 "বছৰীয়া যুদ্ধ, 1904 ৰপৰা 1905 ৰাছ'-জাপান আৰু 1914 ৰপৰা 1918 প্ৰথম বিশ্বযুদ্ধ, গতিকে 1939 ৰপৰা 1945 উত্তৰ। "
 "পৰীক্ষা: দ্বিতীয় বিশ্বযুদ্ধ 1939 ৰপৰা 1945 লৈ হৈছিল।")

R[275] = (
 "The Vietnam War ran from about 1955, when the north began to support the insurgency, to 1975, when Saigon fell. "
 "1950 to 1953 is Korea, 1965 to 1975 only the American combat years and 1946 to 1954 the French war, so 1955 to "
 "1975 is the answer. Check: the Vietnam War was fought from 1955 to 1975.",
 "ভিয়েটনাম যুদ্ধ প্ৰায় 1955 চনৰ পৰা, যেতিয়া উত্তৰে বিদ্ৰোহীক সহায় কৰিবলৈ ধৰিছিল, 1975 চনলৈ, ছাইগন পৰালৈ "
 "চলিছিল। 1950 ৰপৰা 1953 কোৰিয়া, 1965 ৰপৰা 1975 কেৱল আমেৰিকান যুদ্ধৰ বছৰ আৰু 1946 ৰপৰা 1954 ফৰাছী যুদ্ধ, "
 "গতিকে 1955 ৰপৰা 1975 উত্তৰ। পৰীক্ষা: ভিয়েটনাম যুদ্ধ 1955 ৰপৰা 1975 লৈ হৈছিল।")

R[276] = (
 "The Crimean War ran from 1853 to 1856 between Russia and Britain, France and the Ottomans, and it is remembered "
 "for Florence Nightingale's nursing. 1861 to 1865 is the Civil War, 1899 to 1902 the Boer war and 1950 to 1953 "
 "Korea, so 1853 to 1856 is the answer. Check: the Crimean War was fought from 1853 to 1856.",
 "ক্ৰিমিয়ান যুদ্ধ 1853 ৰ পৰা 1856 লৈ ৰাছিয়া আৰু ব্ৰিটেইন, ফ্ৰান্স তথা অট'মানসকলৰ মাজত হৈছিল, আৰু ফ্ল'ৰেন্স "
 "নাইটিংগেলৰ নাৰ্ছিঙৰ বাবে স্মৰণীয়। 1861 ৰপৰা 1865 গৃহযুদ্ধ, 1899 ৰপৰা 1902 ব'য়াৰ আৰু 1950 ৰপৰা 1953 কোৰিয়া, "
 "গতিকে 1853 ৰপৰা 1856 উত্তৰ। পৰীক্ষা: ক্ৰিমিয়ান যুদ্ধ 1853 ৰপৰা 1856 লৈ হৈছিল।")

R[277] = (
 "Japan and Russia fought from 1904 to 1905, and the Japanese victories at Mukden and Tsushima shocked Europe. 1914 "
 "to 1918 is the First World War, 1980 to 1988 the Iran-Iraq war and 1853 to 1856 the Crimean, so 1904 to 1905 is "
 "the answer. Check: the Russo-Japanese War was fought from 1904 to 1905.",
 "জাপান আৰু ৰাছিয়া 1904 ৰ পৰা 1905 লৈ যুঁজিছিল, আৰু মুকডেন আৰু ছুছিমাৰ জাপানী বিজয়ে ইউৰোপক চমকিত কৰিছিল। "
 "1914 ৰপৰা 1918 প্ৰথম বিশ্বযুদ্ধ, 1980 ৰপৰা 1988 ইৰাক-ইৰান আৰু 1853 ৰপৰা 1856 ক্ৰিমিয়ান, গতিকে 1904 ৰপৰা "
 "1905 উত্তৰ। পৰীক্ষা: ৰাছ'-জাপান যুদ্ধ 1904 ৰপৰা 1905 লৈ হৈছিল।")

R[278] = (
 "The Spanish Civil War ran from 1936 to 1939, ended with Franco's victory and was a rehearsal for the wider war. "
 "1870 to 1871 is the Franco-Prussian war, 1914 to 1918 the First World War and 1939 to 1945 the Second, so 1936 to "
 "1939 is the answer. Check: the Spanish Civil War was fought from 1936 to 1939.",
 "স্পেনিছ গৃহযুদ্ধ 1936 ৰ পৰা 1939 লৈ চলি ফ্ৰাংক'ৰ বিজয়েৰে শেষ হৈছিল, আৰু ই ডাঙৰ যুদ্ধৰ পূৰ্বাভ্যাস আছিল। 1870 "
 "ৰপৰা 1871 ফ্ৰাংক'-প্ৰুছিয়ান, 1914 ৰপৰা 1918 প্ৰথম বিশ্বযুদ্ধ আৰু 1939 ৰপৰা 1945 দ্বিতীয়, গতিকে 1936 ৰপৰা "
 "1939 উত্তৰ। পৰীক্ষা: স্পেনিছ গৃহযুদ্ধ 1936 ৰপৰা 1939 লৈ হৈছিল।")

R[279] = (
 "The Boer War ran from 1899 to 1902 between Britain and the Boer republics of southern Africa, and it saw the first "
 "concentration camps. 1950 to 1953 is Korea, 1618 to 1648 the Thirty Years War and 1870 to 1871 the "
 "Franco-Prussian, so 1899 to 1902 is the answer. Check: the Boer War was fought from 1899 to 1902.",
 "ব'য়াৰ যুদ্ধ 1899 ৰ পৰা 1902 লৈ ব্ৰিটেইন আৰু দক্ষিণ আফ্ৰিকাৰ ব'য়াৰ প্ৰজাতন্ত্ৰৰ মাজত হৈছিল, আৰু তাতেই প্ৰথম "
 "বন্দী শিবিৰ দেখিছিল। 1950 ৰপৰা 1953 কোৰিয়া, 1618 ৰপৰা 1648 ত্ৰিশ বছৰীয়া আৰু 1870 ৰপৰা 1871 "
 "ফ্ৰাংক'-প্ৰুছিয়ান, গতিকে 1899 ৰপৰা 1902 উত্তৰ। পৰীক্ষা: ব'য়াৰ যুদ্ধ 1899 ৰপৰা 1902 লৈ হৈছিল।")

T[243] = ("নগৰ ৰাষ্ট্ৰবোৰে নিজা আইন, মুদ্ৰা আৰু সেনা ৰাখিছিল।")
T[244] = ("ৰোমে পথ, আইন আৰু লেটিন ভাষা সাম্ৰাজ্যজুৰি বিয়পাইছিল।")
T[246] = ("তেওঁলোকে ভচনৰ ভাষাত লিখন আৰু শস্যৰ বাবে হ্ৰদৰ পানী ব্যৱহাৰ কৰিছিল।")
T[248] = ("ৰাজপথ আৰু ডাক ব্যৱস্থা সাম্ৰাজ্যৰ মূল শক্তি আছিল।")
T[250] = ("তেওঁলোকে লোহাৰ অস্ত্ৰ আৰু ৰথ ব্যৱহাৰত আগশাৰী আছিল।")
T[253] = ("ইয়াৰ পিছত অট'মান সাম্ৰাজ্যৰ ইউৰোপত বিস্তাৰ ৰৈ গৈছিল।")
T[254] = ("সন্ধিৰ পিছত ইউট্ৰেখ্ট চহৰ ইউৰোপৰ কূটনীতিৰ কেন্দ্ৰ হৈছিল।")
T[258] = ("ছয়খন ৰাষ্ট্ৰই ইয়াত স্বাক্ষৰ কৰি সাধাৰণ বজাৰ গঢ়িছিল।")
T[259] = ("ইয়াৰ পিছত সংঘই পূব ইউৰোপৰ দেশবোৰক সদস্য কৰি লৈছিল।")
T[261] = ("দুয়ো ৰাষ্ট্ৰই সন্ধিৰ পিছত শান্তি বজাই ৰাখিছিল।")
T[267] = ("ইনকাসকলে পাহাৰৰ ঢালত খাপ খাপে খেতিৰ মাটি সাজিছিল।")
