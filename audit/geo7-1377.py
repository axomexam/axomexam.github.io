"""World geography, batch 1377, rows 240-279, with the desert stem typos repaired."""
R = {}
T = {}
S = {}
X = {}
N = {}

N[262] = ("The Mojave desert lies mainly in", "মোজাভে মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত")
N[263] = ("The Thar desert lies mainly in", "থৰ মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত")
N[264] = ("The Namib desert lies mainly in", "নামিব মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত")
N[266] = ("The Patagonian desert lies mainly in", "পেটাগনিয়ান মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত")

S[259] = (
 "The Arabian desert lies mainly in",
 "আৰব মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত",
 [("Egypt", "মিচৰ"), ("Saudi Arabia", "চৌদি আৰব"), ("Iran", "ইৰাণ"), ("India", "ভাৰত")],
 1)

S[260] = (
 "The Dasht-e Lut desert lies mainly in",
 "দশত-এ-লুত মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত",
 [("Iran", "ইৰাণ"), ("Iraq", "ইৰাক"), ("Egypt", "মিচৰ"), ("India", "ভাৰত")],
 0)

S[261] = (
 "The Taklamakan desert lies mainly in",
 "তাকলামাকান মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত",
 [("China", "চীন"), ("Chile", "চিলি"), ("Mongolia", "মংগোলিয়া"), ("India", "ভাৰত")],
 0)

S[265] = (
 "The Simpson desert lies mainly in",
 "চিম্পছন মৰুভূমি প্ৰধানকৈ ইয়াত অৱস্থিত",
 [("Namibia", "নামিবিয়া"), ("Australia", "অষ্ট্ৰেলিয়া"), ("India", "ভাৰত"),
  ("the United States", "আমেৰিকা যুক্তৰাষ্ট্ৰ")],
 1)

R[240] = (
 "The Thames rises in the Cotswolds, runs about 346 kilometres through Oxford and London and reaches the North Sea at "
 "its estuary. Russia, Pakistan and China have other rivers, so the United Kingdom is the answer. "
 "Check: the river Thames flows mainly through the United Kingdom.",
 "টেমছ কটছৱল্ডছত ওপজে, অক্সফৰ্ড আৰু লণ্ডনৰ মাজেৰে প্ৰায় 346 কিলোমিটাৰ বয় আৰু ইয়াৰ মোহনাত উত্তৰ সাগৰত পৰে। "
 "ৰাছিয়া, পাকিস্তান আৰু চীনৰ আন নদী আছে, গতিকে সংযুক্ত ৰাজ্যই উত্তৰ। পৰীক্ষা: টেমছ নদী প্ৰধানকৈ সংযুক্ত ৰাজ্যৰ "
 "মাজেৰে বৈ যায়।")

R[241] = (
 "The Huang He, the Yellow river, runs about 5,464 kilometres across northern China and carries so much silt that it "
 "is called the cradle of Chinese civilisation. Egypt, the Congo and the United States have other rivers, so China is "
 "the answer. Check: the river Huang He flows mainly through China.",
 "হুৱাং হে, হালধীয়া নদী, উত্তৰ চীনজুৰি প্ৰায় 5,464 কিলোমিটাৰ বয় আৰু ইমান পলস কঢ়িয়ায় যে ইয়াক চীনা সভ্যতাৰ "
 "দোলনা বোলা হয়। মিচৰ, কংগো আৰু আমেৰিকা যুক্তৰাষ্ট্ৰৰ আন নদী আছে, গতিকে চীনেই উত্তৰ। পৰীক্ষা: হুৱাং হে নদী "
 "প্ৰধানকৈ চীনৰ মাজেৰে বৈ যায়।")

R[242] = (
 "The Colorado runs about 2,330 kilometres from the Rocky Mountains to the Gulf of California and cut the Grand "
 "Canyon. Brazil, Nigeria and Venezuela have other rivers, so the United States is the answer. "
 "Check: the river Colorado flows mainly through the United States.",
 "কলোৰাডো ৰকি পৰ্বতমালাৰ পৰা কেলিফৰ্ণিয়া উপসাগৰলৈ প্ৰায় 2,330 কিলোমিটাৰ বয় আৰু গ্ৰেণ্ড কেনিয়ন কাটি উলিয়াইছে। "
 "ব্ৰাজিল, নাইজেৰিয়া আৰু ভেনিজুৱেলাৰ আন নদী আছে, গতিকে আমেৰিকা যুক্তৰাষ্ট্ৰই উত্তৰ। পৰীক্ষা: কলোৰাডো নদী "
 "প্ৰধানকৈ আমেৰিকা যুক্তৰাষ্ট্ৰৰ মাজেৰে বৈ যায়।")

R[243] = (
 "The Orinoco runs about 2,140 kilometres across Venezuela and its delta opens into the Atlantic opposite Trinidad. "
 "China, Australia and Canada have other rivers, so Venezuela is the answer. "
 "Check: the river Orinoco flows mainly through Venezuela.",
 "অৰিনোকো ভেনিজুৱেলাজুৰি প্ৰায় 2,140 কিলোমিটাৰ বয় আৰু ইয়াৰ বদ্বীপ ট্ৰিনিদাদৰ সন্মুখত এটলাণ্টিকত মুকলি হয়। চীন, "
 "অষ্ট্ৰেলিয়া আৰু কানাডাৰ আন নদী আছে, গতিকে ভেনিজুৱেলাই উত্তৰ। পৰীক্ষা: অৰিনোকো নদী প্ৰধানকৈ ভেনিজুৱেলাৰ মাজেৰে "
 "বৈ যায়।")

R[244] = (
 "The Mackenzie runs about 1,738 kilometres from Great Slave Lake to the Arctic Ocean and is the longest river in "
 "Canada. The United States, Germany and Iraq have other rivers, so Canada is the answer. "
 "Check: the river Mackenzie flows mainly through Canada.",
 "মেকেঞ্জি গ্ৰেট স্লেভ হ্ৰদৰ পৰা উত্তৰ মহাসাগৰলৈ প্ৰায় 1,738 কিলোমিটাৰ বয় আৰু কানাডাৰ আটাইতকৈ দীঘল নদী। আমেৰিকা "
 "যুক্তৰাষ্ট্ৰ, জাৰ্মানী আৰু ইৰাকৰ আন নদী আছে, গতিকে কানাডাই উত্তৰ। পৰীক্ষা: মেকেঞ্জি নদী প্ৰধানকৈ কানাডাৰ মাজেৰে "
 "বৈ যায়।")

R[245] = (
 "The Euphrates rises in Turkey, runs about 2,800 kilometres through Syria and Iraq and joins the Tigris at the "
 "Shatt al-Arab. Russia, France and India have other rivers, so Iraq is the answer. "
 "Check: the river Euphrates flows mainly through Iraq.",
 "ইউফ্ৰেটিছ তুৰ্কীত ওপজে, চিৰিয়া আৰু ইৰাকৰ মাজেৰে প্ৰায় 2,800 কিলোমিটাৰ বয় আৰু শাত আল-আৰবত টাইগ্ৰিছৰ সৈতে "
 "মেলে। ৰাছিয়া, ফ্ৰান্স আৰু ভাৰতৰ আন নদী আছে, গতিকে ইৰাকেই উত্তৰ। পৰীক্ষা: ইউফ্ৰেটিছ নদী প্ৰধানকৈ ইৰাকৰ মাজেৰে "
 "বৈ যায়।")

R[246] = (
 "The Ob runs about 3,650 kilometres across western Siberia from the Altai to the Arctic Ocean. India, the United "
 "Kingdom and Pakistan have other rivers, so Russia is the answer. "
 "Check: the river Ob flows mainly through Russia.",
 "অব পশ্চিম ছাইবেৰিয়াজুৰি আল্টাইৰ পৰা উত্তৰ মহাসাগৰলৈ প্ৰায় 3,650 কিলোমিটাৰ বয়। ভাৰত, যুক্তৰাজ্য আৰু পাকিস্তানৰ "
 "আন নদী আছে, গতিকে ৰাছিয়াই উত্তৰ। পৰীক্ষা: অব নদী প্ৰধানকৈ ৰাছিয়াৰ মাজেৰে বৈ যায়।")

R[247] = (
 "The Yenisei runs about 3,487 kilometres from Mongolia to the Arctic and with its tributaries drains a huge part of "
 "Siberia. Pakistan, China and Egypt have other rivers, so Russia is the answer. "
 "Check: the river Yenisei flows mainly through Russia.",
 "য়েনিছেই মংগোলিয়াৰ পৰা উত্তৰ মহাসাগৰলৈ প্ৰায় 3,487 কিলোমিটাৰ বয় আৰু উপনদীসহ ছাইবেৰিয়াৰ বিশাল অংশ নিষ্কাশন "
 "কৰে। পাকিস্তান, চীন আৰু মিচৰৰ আন নদী আছে, গতিকে ৰাছিয়াই উত্তৰ। পৰীক্ষা: য়েনিছেই নদী প্ৰধানকৈ ৰাছিয়াৰ মাজেৰে "
 "বৈ যায়।")

R[248] = (
 "Everest stands on the Nepal and China border, with the summit ridge shared, and the south face rises from Nepal. "
 "Australia, Argentina and Ecuador have their own high peaks, so Nepal is the answer. "
 "Check: Mount Everest is located in Nepal.",
 "এভাৰেষ্ট নেপাল আৰু চীনৰ সীমাত, শিখৰৰ শৈলশ্ৰেণী দুয়োৰে মাজত, আৰু দক্ষিণ মুখ নেপালৰ পৰা উঠিছে। অষ্ট্ৰেলিয়া, "
 "আৰ্জেণ্টিনা আৰু ইকুৱেডৰৰ নিজা ওখ শৃংগ আছে, গতিকে নেপালেই উত্তৰ। পৰীক্ষা: মাউণ্ট এভাৰেষ্ট নেপালত অৱস্থিত।")

R[249] = (
 "K2 rises 8,611 metres in the Karakoram range of Gilgit-Baltistan, so it stands in Pakistan. Antarctica, the United "
 "States and Nepal have other peaks, so Pakistan is the answer. "
 "Check: K2 is located in Pakistan.",
 "কে2 গিলগিট-বালতিস্তানৰ কাৰাকোৰাম শৃংখলত 8,611 মিটাৰ ওখ, গতিকে ই পাকিস্তানত। এণ্টাৰ্কটিকা, আমেৰিকা যুক্তৰাষ্ট্ৰ "
 "আৰু নেপালৰ আন শৃংগ আছে, গতিকে পাকিস্তানেই উত্তৰ। পৰীক্ষা: কে2 পাকিস্তানত অৱস্থিত।")

R[250] = (
 "Kilimanjaro rises 5,895 metres in northern Tanzania near the Kenyan border, so it stands in Tanzania. Indonesia, "
 "Russia and Pakistan have other peaks, so Tanzania is the answer. "
 "Check: Mount Kilimanjaro is located in Tanzania.",
 "কিলিমাঞ্জাৰো কেনিয়াৰ সীমাৰ ওচৰত উত্তৰ তাঞ্জানিয়াত 5,895 মিটাৰ ওখ, গতিকে ই তাঞ্জানিয়াত। ইণ্ডোনেছিয়া, ৰাছিয়া "
 "আৰু পাকিস্তানৰ আন শৃংগ আছে, গতিকে তাঞ্জানিয়াই উত্তৰ। পৰীক্ষা: মাউণ্ট কিলিমাঞ্জাৰো তাঞ্জানিয়াত অৱস্থিত।")

R[251] = (
 "Aconcagua rises 6,961 metres in Mendoza province, so it stands in Argentina near the Chilean border. Ecuador, Japan "
 "and Tanzania have other peaks, so Argentina is the answer. Check: Aconcagua is located in Argentina.",
 "আকনকাগুয়া মেণ্ডোজা প্ৰদেশত 6,961 মিটাৰ ওখ, গতিকে ই চিলিৰ সীমাৰ ওচৰত আৰ্জেণ্টিনাত। ইকুৱেডৰ, জাপান আৰু তাঞ্জানিয়াৰ "
 "আন শৃংগ আছে, গতিকে আৰ্জেণ্টিনাই উত্তৰ। পৰীক্ষা: আকনকাগুয়া আৰ্জেণ্টিনাত অৱস্থিত।")

R[252] = (
 "Denali rises 6,190 metres in the Alaska Range, so it stands in the United States. Nepal, Australia and Argentina "
 "have other peaks, so the United States is the answer. Check: Denali is located in the United States.",
 "ডেনালি আলাস্কা শৃংখলত 6,190 মিটাৰ ওখ, গতিকে ই আমেৰিকা যুক্তৰাষ্ট্ৰত। নেপাল, অষ্ট্ৰেলিয়া আৰু আৰ্জেণ্টিনাৰ আন "
 "শৃংগ আছে, গতিকে আমেৰিকা যুক্তৰাষ্ট্ৰই উত্তৰ। পৰীক্ষা: ডেনালি আমেৰিকা যুক্তৰাষ্ট্ৰত অৱস্থিত।")

R[253] = (
 "Elbrus rises 5,642 metres in the Caucasus of Kabardino-Balkaria, so it stands in Russia. Pakistan, Antarctica and "
 "the United States have other peaks, so Russia is the answer. Check: Mount Elbrus is located in Russia.",
 "এলব্ৰুছ কাবাৰ্ডিন'-বালকাৰিয়াৰ ককেছাছত 5,642 মিটাৰ ওখ, গতিকে ই ৰাছিয়াত। পাকিস্তান, এণ্টাৰ্কটিকা আৰু আমেৰিকা "
 "যুক্তৰাষ্ট্ৰৰ আন শৃংগ আছে, গতিকে ৰাছিয়াই উত্তৰ। পৰীক্ষা: মাউণ্ট এলব্ৰুছ ৰাছিয়াত অৱস্থিত।")

R[254] = (
 "Fuji rises 3,776 metres on Honshu, so it stands in Japan, and it is climbed by thousands every summer. Tanzania, "
 "Indonesia and Russia have other peaks, so Japan is the answer. Check: Mount Fuji is located in Japan.",
 "ফুজি হনশুত 3,776 মিটাৰ ওখ, গতিকে ই জাপানত, আৰু প্ৰতি গ্ৰীষ্মত হাজাৰ হাজাৰ লোকে ইয়াক উঠে। তাঞ্জানিয়া, ইণ্ডোনেছিয়া "
 "আৰু ৰাছিয়াৰ আন শৃংগ আছে, গতিকে জাপানেই উত্তৰ। পৰীক্ষা: মাউণ্ট ফুজি জাপানত অৱস্থিত।")

R[255] = (
 "Kosciuszko rises 2,228 metres in the Snowy Mountains, so it stands in Australia. Argentina, Ecuador and Japan have "
 "other peaks, so Australia is the answer. Check: Mount Kosciuszko is located in Australia.",
 "কচিয়ুচকো স্ন'ৱি মাউণ্টেইনছত 2,228 মিটাৰ ওখ, গতিকে ই অষ্ট্ৰেলিয়াত। আৰ্জেণ্টিনা, ইকুৱেডৰ আৰু জাপানৰ আন শৃংগ আছে, "
 "গতিকে অষ্ট্ৰেলিয়াই উত্তৰ। পৰীক্ষা: মাউণ্ট কচিয়ুচকো অষ্ট্ৰেলিয়াত অৱস্থিত।")

R[256] = (
 "The Vinson Massif rises 4,892 metres in the Ellsworth Mountains of Antarctica, so it stands there. The United "
 "States, Nepal and Australia have other peaks, so Antarctica is the answer. "
 "Check: the Vinson Massif is located in Antarctica.",
 "ভিনছন মাছিফ এণ্টাৰ্কটিকাৰ এলছৱৰ্থ পৰ্বতমালাত 4,892 মিটাৰ ওখ, গতিকে ই তাতেই আছে। আমেৰিকা যুক্তৰাষ্ট্ৰ, নেপাল আৰু "
 "অষ্ট্ৰেলিয়াৰ আন শৃংগ আছে, গতিকে এণ্টাৰ্কটিকাই উত্তৰ। পৰীক্ষা: ভিনছন মাছিফ এণ্টাৰ্কটিকাত অৱস্থিত।")

R[257] = (
 "Puncak Jaya rises 4,884 metres in the Sudirman range of Papua, so it stands in Indonesia and carries a small "
 "glacier. Russia, Pakistan and Antarctica have other peaks, so Indonesia is the answer. "
 "Check: Puncak Jaya is located in Indonesia.",
 "পুঞ্চক জায়া পাপুৱাৰ সুদিৰমান শৃংখলত 4,884 মিটাৰ ওখ, গতিকে ই ইণ্ডোনেছিয়াত আৰু তাত সৰু হিমবাহ আছে। ৰাছিয়া, "
 "পাকিস্তান আৰু এণ্টাৰ্কটিকাৰ আন শৃংগ আছে, গতিকে ইণ্ডোনেছিয়াই উত্তৰ। পৰীক্ষা: পুঞ্চক জায়া ইণ্ডোনেছিয়াত অৱস্থিত।")

R[258] = (
 "Chimborazo rises 6,263 metres in the Ecuadorian Andes, so it stands in Ecuador, and its summit is the farthest "
 "point from the Earth's centre. Japan, Tanzania and Indonesia have other peaks, so Ecuador is the answer. "
 "Check: Chimborazo is located in Ecuador.",
 "চিম্বোৰাজো ইকুৱেডৰৰ এণ্ডিজত 6,263 মিটাৰ ওখ, গতিকে ই ইকুৱেডৰত, আৰু ইয়াৰ শিখৰ পৃথিৱীৰ কেন্দ্ৰৰ পৰা আটাইতকৈ দূৰৰ "
 "বিন্দু। জাপান, তাঞ্জানিয়া আৰু ইণ্ডোনেছিয়াৰ আন শৃংগ আছে, গতিকে ইকুৱেডৰেই উত্তৰ। পৰীক্ষা: চিম্বোৰাজো ইকুৱেডৰত "
 "অৱস্থিত।")

R[259] = (
 "The Arabian desert covers about 2.3 million square kilometres of the peninsula, and Saudi Arabia holds its largest "
 "share. Egypt, Iran and India have their own deserts, so Saudi Arabia is the answer. "
 "Check: the Arabian desert lies mainly in Saudi Arabia.",
 "আৰব মৰুভূমিয়ে উপদ্বীপৰ প্ৰায় 23 লাখ বৰ্গ কিলোমিটাৰ ঢাকে, আৰু ইয়াৰ আটাইতকৈ ডাঙৰ অংশ চৌদি আৰবত। মিচৰ, ইৰাণ আৰু "
 "ভাৰতৰ নিজা মৰুভূমি আছে, গতিকে চৌদি আৰবেই উত্তৰ। পৰীক্ষা: আৰব মৰুভূমি প্ৰধানকৈ চৌদি আৰবত অৱস্থিত।")

R[260] = (
 "The Dasht-e Lut covers about 51,800 square kilometres of south eastern Iran and holds the hottest land surface "
 "temperature ever measured. Iraq, Egypt and India have their own deserts, so Iran is the answer. "
 "Check: the Dasht-e Lut desert lies mainly in Iran.",
 "দশত-এ-লুত দক্ষিণ-পূব ইৰাণৰ প্ৰায় 51,800 বৰ্গ কিলোমিটাৰ ঢাকে আৰু এতিয়ালৈকে জোখা আটাইতকৈ উষ্ণ ভূমিপৃষ্ঠৰ "
 "তাপমাত্ৰা ইয়াতেই। ইৰাক, মিচৰ আৰু ভাৰতৰ নিজা মৰুভূমি আছে, গতিকে ইৰাণেই উত্তৰ। পৰীক্ষা: দশত-এ-লুত মৰুভূমি "
 "প্ৰধানকৈ ইৰাণত অৱস্থিত।")

R[261] = (
 "The Taklamakan covers about 337,000 square kilometres in the Tarim basin of Xinjiang, so it lies in China. Chile, "
 "Mongolia and India have their own deserts, so China is the answer. "
 "Check: the Taklamakan desert lies mainly in China.",
 "তাকলামাকান জিনচিয়াঙৰ তাৰিম অৱবাহিকাত প্ৰায় 3,37,000 বৰ্গ কিলোমিটাৰ ঢাকে, গতিকে ই চীনত। চিলি, মংগোলিয়া আৰু "
 "ভাৰতৰ নিজা মৰুভূমি আছে, গতিকে চীনেই উত্তৰ। পৰীক্ষা: তাকলামাকান মৰুভূমি প্ৰধানকৈ চীনত অৱস্থিত।")

R[262] = (
 "The Mojave covers about 124,000 square kilometres across southern California, Nevada, Utah and Arizona, so it lies "
 "in the United States. Chile, Botswana and Mongolia have their own deserts, so the United States is the answer. "
 "Check: the Mojave desert lies mainly in the United States.",
 "মোজাভে দক্ষিণ কেলিফৰ্ণিয়া, নেভাডা, উটাহ আৰু এৰিজোনাজুৰি প্ৰায় 1,24,000 বৰ্গ কিলোমিটাৰ ঢাকে, গতিকে ই আমেৰিকা "
 "যুক্তৰাষ্ট্ৰত। চিলি, বৎচোৱানা আৰু মংগোলিয়াৰ নিজা মৰুভূমি আছে, গতিকে আমেৰিকা যুক্তৰাষ্ট্ৰই উত্তৰ। পৰীক্ষা: "
 "মোজাভে মৰুভূমি প্ৰধানকৈ আমেৰিকা যুক্তৰাষ্ট্ৰত অৱস্থিত।")

R[263] = (
 "The Thar, also called the Great Indian desert, covers about 200,000 square kilometres of Rajasthan and Sindh, so it "
 "lies mainly in India. The United States, Chile and Botswana have their own deserts, so India is the answer. "
 "Check: the Thar desert lies mainly in India.",
 "থৰ, যাক মহান ভাৰতীয় মৰুভূমিও বোলা হয়, ৰাজস্থান আৰু সিন্ধুৰ প্ৰায় 2,00,000 বৰ্গ কিলোমিটাৰ ঢাকে, গতিকে ই "
 "প্ৰধানকৈ ভাৰতত। আমেৰিকা যুক্তৰাষ্ট্ৰ, চিলি আৰু বৎচোৱানাৰ নিজা মৰুভূমি আছে, গতিকে ভাৰতেই উত্তৰ। পৰীক্ষা: থৰ "
 "মৰুভূমি প্ৰধানকৈ ভাৰতত অৱস্থিত।")

R[264] = (
 "The Namib runs about 2,000 kilometres along the Atlantic coast of Namibia and is thought to be the oldest desert. "
 "India, the United States and Chile have their own deserts, so Namibia is the answer. "
 "Check: the Namib desert lies mainly in Namibia.",
 "নামিব নামিবিয়াৰ এটলাণ্টিক উপকূলৰ কাষেৰে প্ৰায় 2,000 কিলোমিটাৰ বিস্তৃত আৰু ইয়াক আটাইতকৈ পুৰণি মৰুভূমি বুলি "
 "ধৰা হয়। ভাৰত, আমেৰিকা যুক্তৰাষ্ট্ৰ আৰু চিলিৰ নিজা মৰুভূমি আছে, গতিকে নামিবিয়াই উত্তৰ। পৰীক্ষা: নামিব মৰুভূমি "
 "প্ৰধানকৈ নামিবিয়াত অৱস্থিত।")

R[265] = (
 "The Simpson desert covers about 176,500 square kilometres of the Northern Territory, South Australia and "
 "Queensland, so it lies in Australia. Namibia, India and the United States have their own deserts, so Australia is "
 "the answer. Check: the Simpson desert lies mainly in Australia.",
 "চিম্পছন মৰুভূমিয়ে উত্তৰ অঞ্চল, দক্ষিণ অষ্ট্ৰেলিয়া আৰু কুইন্সলেণ্ডৰ প্ৰায় 1,76,500 বৰ্গ কিলোমিটাৰ ঢাকে, গতিকে ই "
 "অষ্ট্ৰেলিয়াত। নামিবিয়া, ভাৰত আৰু আমেৰিকা যুক্তৰাষ্ট্ৰৰ নিজা মৰুভূমি আছে, গতিকে অষ্ট্ৰেলিয়াই উত্তৰ। পৰীক্ষা: "
 "চিম্পছন মৰুভূমি প্ৰধানকৈ অষ্ট্ৰেলিয়াত অৱস্থিত।")

R[266] = (
 "The Patagonian desert covers about 673,000 square kilometres of southern Argentina, so it lies there and is the "
 "eighth largest desert. Australia, Namibia and India have their own deserts, so Argentina is the answer. "
 "Check: the Patagonian desert lies mainly in Argentina.",
 "পেটাগনিয়ান মৰুভূমিয়ে দক্ষিণ আৰ্জেণ্টিনাৰ প্ৰায় 6,73,000 বৰ্গ কিলোমিটাৰ ঢাকে, গতিকে ই তাতেই আৰু ই অষ্টম বৃহত্তম "
 "মৰুভূমি। অষ্ট্ৰেলিয়া, নামিবিয়া আৰু ভাৰতৰ নিজা মৰুভূমি আছে, গতিকে আৰ্জেণ্টিনাই উত্তৰ। পৰীক্ষা: পেটাগনিয়ান "
 "মৰুভূমি প্ৰধানকৈ আৰ্জেণ্টিনাত অৱস্থিত।")

R[267] = (
 "Lake Baikal lies in southern Siberia between Irkutsk and Buryatia, so it is found in Russia. Kenya, Peru and Canada "
 "have other great lakes, so Russia is the answer. Check: Lake Baikal is found in Russia.",
 "বৈকাল হ্ৰদ দক্ষিণ ছাইবেৰিয়াত ইৰ্কুটস্ক আৰু বুৰিয়াটিয়াৰ মাজত, গতিকে ই ৰাছিয়াত পোৱা যায়। কেনিয়া, পেৰু আৰু "
 "কানাডাৰ আন ডাঙৰ হ্ৰদ আছে, গতিকে ৰাছিয়াই উত্তৰ। পৰীক্ষা: বৈকাল হ্ৰদ ৰাছিয়াত পোৱা যায়।")

R[268] = (
 "Lake Geneva, Lac Leman, lies between Switzerland and France, with the larger share and the city of Geneva on the "
 "Swiss side. Chad, Australia and Canada have other lakes, so Switzerland is the answer. "
 "Check: Lake Geneva is found in Switzerland.",
 "জেনেভা হ্ৰদ, লাক লেমান, ছুইজাৰলেণ্ড আৰু ফ্ৰান্সৰ মাজত, ডাঙৰ অংশ আৰু জেনেভা চহৰ ছুইছ ফালে। চাদ, অষ্ট্ৰেলিয়া আৰু "
 "কানাডাৰ আন হ্ৰদ আছে, গতিকে ছুইজাৰলেণ্ডেই উত্তৰ। পৰীক্ষা: জেনেভা হ্ৰদ ছুইজাৰলেণ্ডত পোৱা যায়।")

R[269] = (
 "Lake Ladoga lies near St Petersburg in north western Russia and is the largest lake in Europe. Kenya, Peru and "
 "Canada have other lakes, so Russia is the answer. Check: Lake Ladoga is found in Russia.",
 "লাডোগা হ্ৰদ উত্তৰ-পশ্চিম ৰাছিয়াত ছেইণ্ট পিটাৰ্ছবাৰ্গৰ ওচৰত আৰু ইউৰোপৰ আটাইতকৈ ডাঙৰ হ্ৰদ। কেনিয়া, পেৰু আৰু "
 "কানাডাৰ আন হ্ৰদ আছে, গতিকে ৰাছিয়াই উত্তৰ। পৰীক্ষা: লাডোগা হ্ৰদ ৰাছিয়াত পোৱা যায়।")

R[270] = (
 "Great Bear Lake lies on the Arctic circle in the Northwest Territories and is the largest lake entirely inside "
 "Canada. Switzerland, Chad and Australia have other lakes, so Canada is the answer. "
 "Check: Great Bear Lake is found in Canada.",
 "গ্ৰেট বিয়েৰ হ্ৰদ উত্তৰ-পশ্চিম অঞ্চলত আৰ্কটিক বৃত্তৰ ওপৰত আৰু সম্পূৰ্ণ কানাডাৰ ভিতৰত থকা আটাইতকৈ ডাঙৰ হ্ৰদ। "
 "ছুইজাৰলেণ্ড, চাদ আৰু অষ্ট্ৰেলিয়াৰ আন হ্ৰদ আছে, গতিকে কানাডাই উত্তৰ। পৰীক্ষা: গ্ৰেট বিয়েৰ হ্ৰদ কানাডাত পোৱা "
 "যায়।")

R[271] = (
 "Great Slave Lake lies in the Northwest Territories and is the deepest lake in North America at 614 metres. Russia, "
 "Kenya and Peru have other lakes, so Canada is the answer. Check: Great Slave Lake is found in Canada.",
 "গ্ৰেট স্লেভ হ্ৰদ উত্তৰ-পশ্চিম অঞ্চলত আৰু 614 মিটাৰ গভীৰতাৰে উত্তৰ আমেৰিকাৰ আটাইতকৈ গভীৰ হ্ৰদ। ৰাছিয়া, কেনিয়া "
 "আৰু পেৰুৰ আন হ্ৰদ আছে, গতিকে কানাডাই উত্তৰ। পৰীক্ষা: গ্ৰেট স্লেভ হ্ৰদ কানাডাত পোৱা যায়।")

R[272] = (
 "Lake Titicaca lies on the Peru and Bolivia border at 3,812 metres, with the larger part and the port of Puno on "
 "the Peruvian side. Canada, Switzerland and Chad have other lakes, so Peru is the answer. "
 "Check: Lake Titicaca is found in Peru.",
 "টিটিকাকা হ্ৰদ পেৰু আৰু বলিভিয়াৰ সীমাত 3,812 মিটাৰ উচ্চতাত, ডাঙৰ অংশ আৰু পুন' বন্দৰ পেৰুৰ ফালে। কানাডা, "
 "ছুইজাৰলেণ্ড আৰু চাদৰ আন হ্ৰদ আছে, গতিকে পেৰুৱেই উত্তৰ। পৰীক্ষা: টিটিকাকা হ্ৰদ পেৰুত পোৱা যায়।")

R[273] = (
 "Lake Eyre lies in the arid interior of South Australia and is usually a dry salt pan, filling only in rare floods. "
 "Canada, Russia and Kenya have other lakes, so Australia is the answer. "
 "Check: Lake Eyre is found in Australia.",
 "আয়াৰ হ্ৰদ দক্ষিণ অষ্ট্ৰেলিয়াৰ শুকান অভ্যন্তৰত আৰু সাধাৰণতে শুকান নিমখৰ সমতল, কেৱল বিৰল বানত ভৰে। কানাডা, "
 "ৰাছিয়া আৰু কেনিয়াৰ আন হ্ৰদ আছে, গতিকে অষ্ট্ৰেলিয়াই উত্তৰ। পৰীক্ষা: আয়াৰ হ্ৰদ অষ্ট্ৰেলিয়াত পোৱা যায়।")

R[274] = (
 "Lake Turkana lies in the Great Rift Valley of northern Kenya and is the largest desert lake in the world. Peru, "
 "Canada and Switzerland have other lakes, so Kenya is the answer. "
 "Check: Lake Turkana is found in Kenya.",
 "টুৰ্কানা হ্ৰদ উত্তৰ কেনিয়াৰ মহান খাদ উপত্যকাত আৰু পৃথিৱীৰ আটাইতকৈ ডাঙৰ মৰুভূমিৰ হ্ৰদ। পেৰু, কানাডা আৰু "
 "ছুইজাৰলেণ্ডৰ আন হ্ৰদ আছে, গতিকে কেনিয়াই উত্তৰ। পৰীক্ষা: টুৰ্কানা হ্ৰদ কেনিয়াত পোৱা যায়।")

R[275] = (
 "Lake Chad is the largest lake of the Sahel and lies where Chad, Niger, Nigeria and Cameroon meet, shrinking greatly "
 "since the 1960s. Volta, Tana and Turkana are smaller or lie elsewhere, so Lake Chad is the answer. "
 "Check: the largest lake of the Sahel is Lake Chad.",
 "চাদ হ্ৰদ চাহেলৰ আটাইতকৈ ডাঙৰ হ্ৰদ আৰু চাদ, নাইজাৰ, নাইজেৰিয়া আৰু কেমেৰুনৰ মিলনত, 1960 চনৰ দশকৰ পৰা বহু সৰু "
 "হৈ গৈছে। ভল্টা, তানা আৰু টুৰ্কানা সৰু বা আন ঠাইত, গতিকে চাদ হ্ৰদেই উত্তৰ। পৰীক্ষা: চাহেলৰ আটাইতকৈ ডাঙৰ হ্ৰদ "
 "চাদ হ্ৰদ।")

R[276] = (
 "The Strait of Gibraltar carries the flow between the Atlantic and the Mediterranean, with Spain to the north and "
 "Morocco to the south. The other pairs describe Hormuz, the Dardanelles and Suez, so the Mediterranean Sea and the "
 "Atlantic Ocean is the answer. Check: the Strait of Gibraltar connects the Mediterranean Sea and the Atlantic Ocean.",
 "জিব্ৰাল্টাৰ জলসন্ধিয়ে এটলাণ্টিক আৰু ভূমধ্য সাগৰৰ মাজৰ সোঁত কঢ়িয়ায়, উত্তৰে স্পেইন আৰু দক্ষিণে মৰক্কো। আন "
 "যোৰবোৰে হৰমুজ, দাৰ্দানেলছ আৰু চুয়েজ বুজায়, গতিকে ভূমধ্য সাগৰ আৰু আটলাণ্টিক মহাসাগৰেই উত্তৰ। পৰীক্ষা: "
 "জিব্ৰাল্টাৰ জলসন্ধিয়ে ভূমধ্য সাগৰ আৰু আটলাণ্টিক মহাসাগৰ সংযোগ কৰে।")

R[277] = (
 "The Bering Strait runs between Chukotka and Alaska and links the Pacific to the Arctic, so it connects Asia and "
 "North America. England and France meet at Dover, Hormuz links the Persian Gulf to the Gulf of Oman, and the "
 "Atlantic and Pacific meet at Panama, so Asia and North America is the answer. "
 "Check: the Bering Strait connects Asia and North America.",
 "বেৰিং জলসন্ধি চুকোটকা আৰু আলাস্কাৰ মাজেৰে যায় আৰু প্ৰশান্তক উত্তৰ মহাসাগৰৰ সৈতে যোড়ে, গতিকে ই এছিয়া আৰু "
 "উত্তৰ আমেৰিকা সংযোগ কৰে। ইংলেণ্ড আৰু ফ্ৰান্স ডোভাৰত মেলে, হৰমুজে পাৰ্চী উপসাগৰক ওমান উপসাগৰৰ সৈতে যোড়ে, আৰু "
 "এটলাণ্টিক আৰু প্ৰশান্ত পানামাত মেলে, গতিকে এছিয়া আৰু উত্তৰ আমেৰিকাই উত্তৰ। পৰীক্ষা: বেৰিং জলসন্ধিয়ে এছিয়া "
 "আৰু উত্তৰ আমেৰিকা সংযোগ কৰে।")

R[278] = (
 "The Strait of Malacca runs between the Malay Peninsula and Sumatra and carries shipping between the Indian and "
 "Pacific oceans. Gibraltar, Suez and the Bosphorus link other waters, so the Indian Ocean and the Pacific Ocean is "
 "the answer. Check: the Strait of Malacca connects the Indian Ocean and the Pacific Ocean.",
 "মালাক্কা জলসন্ধি মালয় উপদ্বীপ আৰু চুমাত্ৰাৰ মাজেৰে যায় আৰু হিন্দ আৰু প্ৰশান্ত মহাসাগৰৰ মাজৰ জাহাজ কঢ়িয়ায়। "
 "জিব্ৰাল্টাৰ, চুয়েজ আৰু বসফৰাছে আন পানী যোড়ে, গতিকে হিন্দ মহাসাগৰ আৰু প্ৰশান্ত মহাসাগৰেই উত্তৰ। পৰীক্ষা: "
 "মালাক্কা জলসন্ধিয়ে হিন্দ মহাসাগৰ আৰু প্ৰশান্ত মহাসাগৰ সংযোগ কৰে।")

R[279] = (
 "The Suez Canal cuts through Egypt from Port Said on the Mediterranean to Suez on the Red Sea, so it connects those "
 "two waters. The other pairs describe Bering, Dover and Hormuz, so the Mediterranean Sea and the Red Sea is the "
 "answer. Check: the Suez Canal connects the Mediterranean Sea and the Red Sea.",
 "চুয়েজ খালে ইজিপ্তৰ মাজেৰে ভূমধ্য সাগৰৰ পৰ্ট ছাইদৰ পৰা লোহিত সাগৰৰ চুয়েজলৈ কাটি যায়, গতিকে ই সেই দুয়ো পানী "
 "সংযোগ কৰে। আন যোৰবোৰে বেৰিং, ডোভাৰ আৰু হৰমুজ বুজায়, গতিকে ভূমধ্য সাগৰ আৰু লোহিত সাগৰেই উত্তৰ। পৰীক্ষা: চুয়েজ "
 "খালে ভূমধ্য সাগৰ আৰু লোহিত সাগৰ সংযোগ কৰে।")

X[243] = ("Its basin also drains the land below Angel Falls.")
T[243] = ("ইয়াৰ অৱবাহিকাই এঞ্জেল জলপ্ৰপাতৰ পানীও কঢ়িয়ায়।")
X[246] = ("Its estuary is the long Gulf of Ob.")
T[246] = ("ইয়াৰ মোহনা অৱ উপসাগৰ, উত্তৰ মহাসাগৰৰ এটা দীঘল খাঁ‌ই।")
X[247] = ("It is often taken as the divide between western and eastern Siberia.")
T[247] = ("ইয়াক পশ্চিম আৰু পূব ছাইবেৰিয়াৰ মাজৰ বিভাজক বুলি ধৰা হয়।")
X[248] = ("Its height was first worked out in 1852 by the Great Trigonometrical Survey.")
T[248] = ("ইয়াৰ উচ্চতা 1852 চনত মহান ত্ৰিকোণমিতিক জৰীপে প্ৰথম নিৰ্ণয় কৰিছিল।")
X[249] = ("It is the second highest mountain in the world.")
T[249] = ("ই পৃথিৱীৰ দ্বিতীয় আটাইতকৈ ওখ পৰ্বত আৰু ইয়াৰ আৰোহণ অতি কঠিন।")
X[250] = ("It is a free standing volcano with three summits.")
T[250] = ("ই তিনি শিখৰযুক্ত অকলশৰীয়া আগ্নেয়গিৰি আৰু ইয়াৰ শিখৰত বৰফ আছে।")
X[251] = ("It is the highest peak outside Asia.")
T[251] = ("ই এছিয়াৰ বাহিৰৰ আটাইতকৈ ওখ শৃংগ আৰু ইয়াৰ ওপৰত সদায় বৰফ থাকে।")
X[252] = ("Its name means the high one in the Athabaskan language.")
T[252] = ("ইয়াৰ নাম আথাবাস্কান ভাষাত ওখ বুলি বুজায় আৰু শীতত ইয়াৰ ওপৰত বৰফ থাকে।")
X[253] = ("Its two summits are old volcanic domes.")
T[253] = ("ইয়াৰ দুয়ো শিখৰ পুৰণি আগ্নেয় গম্বুজ আৰু ওপৰত বৰফ থাকে।")
X[254] = ("Its last eruption was in 1707.")
T[254] = ("ইয়াৰ শেষ অগ্ন্যুৎপাত 1707 চনত হৈছিল।")
X[255] = ("It is named after a Polish general who fought for freedom.")
T[255] = ("ইয়াৰ নাম স্বাধীনতাৰ বাবে যুঁজা এজন প'লিছ সেনাপতিৰ পৰা আহিছে আৰু ইয়াক সহজে উঠিব পাৰি।")
X[256] = ("It was first climbed in 1966.")
T[256] = ("ইয়াক প্ৰথম 1966 চনত আৰোহণ কৰা হৈছিল।")
X[257] = ("It is the highest peak on any island.")
T[257] = ("ই যিকোনো দ্বীপৰ আটাইতকৈ ওখ শৃংগ।")
X[258] = ("It was long thought to be the highest peak in the Andes.")
T[258] = ("বহু দিনলৈ ইয়াক এণ্ডিজৰ আটাইতকৈ ওখ শৃংগ বুলি ভবা হৈছিল।")
X[259] = ("It holds the Rub al Khali, the empty quarter of sand.")
T[259] = ("ইয়াৰ ভিতৰত ৰুব আল খালি, বালিৰ ৰিক্ত অংশ আছে।")
X[260] = ("Its sand has reached about 70 degrees Celsius, the hottest on record.")
T[260] = ("ইয়াৰ বালি প্ৰায় 70 ডিগ্ৰী চেলচিয়াছ পাইছে, যি ৰেকৰ্ড।")
X[261] = ("Its name is said to mean you can go in but never come out.")
T[261] = ("ইয়াৰ নামৰ অৰ্থ বুলি কোৱা হয় সোমাব পাৰি কিন্তু ওলাব নোৱাৰি।")
X[262] = ("It holds Death Valley and the Joshua tree forests.")
T[262] = ("ইয়াৰ ভিতৰত ডেথ ভেলি আৰু জছুৱা গছৰ অৰণ্য আছে।")
X[264] = ("Its dunes at Sossusvlei are among the tallest in the world.")
T[264] = ("ছছুছভ্লেইৰ ইয়াৰ বালিৰ টিলা পৃথিৱীৰ আটাইতকৈ ওখবোৰৰ এটা।")
X[265] = ("It holds the Big Red dunes and is crossed only by rough tracks.")
T[265] = ("ইয়াৰ ভিতৰত বিগ ৰেড টিলা আছে আৰু কেৱল কেঁচা পথেৰে পাৰ হয়।")
X[266] = ("It lies in the rain shadow of the Andes.")
T[266] = ("ই এণ্ডিজৰ বৰষুণৰ ছাঁ‌ত অৱস্থিত।")
X[267] = ("It is also the oldest lake in the world.")
T[267] = ("ই পৃথিৱীৰ আটাইতকৈ পুৰণি হ্ৰদো।")
X[268] = ("It is the largest lake in western Europe.")
T[268] = ("ই পশ্চিম ইউৰোপৰ আটাইতকৈ ডাঙৰ হ্ৰদ।")
X[269] = ("It drains into the Baltic through the Neva river.")
T[269] = ("ই নেভা নদীৰ মাজেৰে বাল্টিক সাগৰলৈ যায়।")
X[270] = ("It is named after the bears seen along its shores.")
T[270] = ("ইয়াৰ পাৰত দেখা পোৱা ভালুকৰ পৰা ইয়াৰ নাম আহিছে।")
X[271] = ("It is named after the Slavey people of the region.")
T[271] = ("ই এই অঞ্চলৰ স্লেভি লোকসকলৰ নামেৰে নামাকৰণ কৰা।")
X[272] = ("It is the highest large lake used for shipping.")
T[272] = ("ই জাহাজ চলোৱা আটাইতকৈ ওখ ডাঙৰ হ্ৰদ।")
X[273] = ("It is the lowest point in Australia.")
T[273] = ("ই অষ্ট্ৰেলিয়াৰ আটাইতকৈ নীচ বিন্দু।")
X[274] = ("Its water is alkaline and holds crocodiles and Nile perch.")
T[274] = ("ইয়াৰ পানী ক্ষাৰীয় আৰু তাত কুমিৰ আৰু নীল পাৰ্চ মাছ আছে।")
X[275] = ("It has shrunk greatly since the 1960s.")
T[275] = ("1960 চনৰ দশকৰ পৰা ই বহু সৰু হৈ গৈছে।")
