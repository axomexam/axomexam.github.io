"""All 34 rows of the animal-zoology bank: one written explanation per row."""

R = {
0: ("The national animal of India is the tiger, Panthera tigris, chosen in 1972 and protected since 1973 under Project "
    "Tiger. The elephant is the national heritage animal, the peacock the national bird and the Gangetic dolphin the "
    "national aquatic animal, so none of them holds the title. "
    "Check: 'The tiger is India's national animal.'",
    "ভাৰতৰ ৰাষ্ট্ৰীয় প্ৰাণী বাঘ, পেন্থেৰা টাইগ্ৰিছ, 1972 চনত বাছনি কৰা আৰু 1973 চনৰ পৰা প্ৰজেক্ট টাইগাৰৰ অধীনত "
    "সংৰক্ষিত। হাতী ৰাষ্ট্ৰীয় ঐতিহ্য প্ৰাণী আৰু ময়ূৰ ৰাষ্ট্ৰীয় চৰাই।"),
1: ("The only ape found in India is the hoolock gibbon, the tailless ape of the forests of Assam, Arunachal and "
    "Meghalaya that swings through the canopy with its long arms. Monkeys such as the rhesus and langur have tails and "
    "are not apes, which is why the gibbon alone fills the gap. "
    "Check: 'The hoolock gibbon is India's only ape.'",
    "ভাৰতত পোৱা একমাত্ৰ এপ হ\'ল\'কল গিবন, অসম, অৰুণাচল আৰু মেঘালয়ৰ বনৰ নেজহীন এপ যি দীঘল বাহুৰে গছৰ ডালেৰে "
    "দোল খায়। ৰিছুছ আৰু লাংগুৰ বান্দৰ, এপ নহয়।"),
2: ("The largest land animal is the African elephant, which can weigh six tonne and stand four metre at the shoulder. "
    "The blue whale is larger but lives in the sea, the giraffe is the tallest but not the heaviest and the "
    "hippopotamus is heavy yet smaller than the elephant. "
    "Check: 'The elephant is the largest land animal.'",
    "আটাইতকৈ ডাঙৰ স্থলচৰ প্ৰাণী আফ্ৰিকান হাতী, যি ছয় টন ওজনৰ হ\'ব পাৰে আৰু কান্ধত চাৰি মিটাৰ ওখ। নীলা তিমি "
    "ইয়াতকৈ ডাঙৰ কিন্তু সাগৰত থাকে আৰু জিৰাফ আটাইতকৈ ওখ।"),
3: ("The largest mammal in the world is the blue whale, which reaches about thirty metre and one hundred and fifty "
    "tonne, the biggest animal that has ever lived. The elephant is the largest land mammal, the giraffe the tallest "
    "and the hippopotamus a heavy river mammal, so none of them is the largest overall. "
    "Check: 'The blue whale is the largest mammal.'",
    "পৃথিৱীৰ আটাইতকৈ ডাঙৰ স্তন্যপায়ী নীলা তিমি, প্ৰায় ত্ৰিশ মিটাৰ দীঘল আৰু দেড়শ টন ওজনৰ, এতিয়ালৈকে জীৱিত "
    "আটাইতকৈ ডাঙৰ প্ৰাণী। হাতী আটাইতকৈ ডাঙৰ স্থলচৰ স্তন্যপায়ী।"),
4: ("The animal known as the ship of the desert is the camel, because it crosses sand for days carrying loads with "
    "little water, storing fat in its hump and conserving water in its body. The horse and the donkey need water too "
    "often and the elephant drinks enormous amounts, so none of them suits the desert. "
    "Check: 'The camel is the ship of the desert.'",
    "মৰুভূমিৰ জাহাজ বুলি জনাজাত প্ৰাণী উট, কাৰণ ই কম পানীৰে দিনৰ দিনৰ বুকুৱে বালিৰ মাজেৰে বোজা কঢ়িয়ায়, "
    "কুঁজত চৰ্বি সাঁচি শৰীৰত পানী ৰাখে।"),
5: ("The study of animals is called zoology, the branch of biology that covers animal structure, classification, "
    "behaviour and distribution. Botany studies plants, ecology the relation of organisms to surroundings and "
    "taxonomy naming and grouping, so none of them is the study of animals. "
    "Check: 'Zoology is the study of animals.'",
    "প্ৰাণীৰ অধ্যয়নক প্ৰাণীবিজ্ঞান বা জ\'ল\'জী বোলে, জীৱবিজ্ঞানৰ সেই শাখা যি প্ৰাণীৰ গঠন, শ্ৰেণীবিভাগ, আচৰণ "
    "আৰু বিস্তাৰ সামৰে। উদ্ভিদবিজ্ঞানে উদ্ভিদ অধ্যয়ন কৰে।"),
6: ("The largest ocean animal is the blue whale, because it is bigger than any fish, shark or octopus in the sea and "
    "grows to about thirty metre. The dolphin is far smaller, the octopus is an invertebrate of a few metre and the "
    "shark, though large, is much shorter than the whale. "
    "Check: 'The blue whale is the largest sea animal.'",
    "সাগৰৰ আটাইতকৈ ডাঙৰ প্ৰাণী নীলা তিমি, কাৰণ ই সাগৰৰ যিকোনো মাছ, হাংগৰ বা অক্ট\'পাছতকৈ ডাঙৰ আৰু প্ৰায় ত্ৰিশ "
    "মিটাৰলৈ বাঢ়ে।"),
7: ("The mammal that lays eggs is the platypus, the Australian monotreme that lays leathery eggs and then feeds the "
    "hatchlings milk. The kangaroo carries its young in a pouch, the bat flies and the dolphin swims, but all three "
    "give birth to live young, so none of them lays eggs. "
    "Check: 'The platypus is an egg-laying mammal.'",
    "কণী পৰা স্তন্যপায়ী প্লেটিপাছ, অষ্ট্ৰেলিয়াৰ মন\'ট্ৰিম যি চামৰাৰ দৰে কণী পাৰি পিছত পোৱালিক গাখীৰ খুৱায়। "
    "কেংগেৰুৱে পোৱালি মোনত লৈ ফুৰে।"),
8: ("The flying mammal is the bat, because its forelimbs are stretched into a wing of skin and it is the only mammal "
    "capable of true flight. Birds fly too but are not mammals, and the squirrel only glides, so none of the others "
    "combines flight with being a mammal. Check: 'The bat is a flying mammal.'",
    "উৰিব পৰা স্তন্যপায়ী বাদুলি, কাৰণ তাৰ আগঠেং ছালৰ ডেউকালৈ প্ৰসাৰিত আৰু ই আচল উৰণ কৰিব পৰা একমাত্ৰ "
    "স্তন্যপায়ী। চৰাইও উৰে কিন্তু স্তন্যপায়ী নহয়।"),
9: ("The one-horned rhinoceros of Assam is mainly found in Kaziranga National Park, the flood-plain grassland on the "
    "Brahmaputra that holds most of the world population of the species. The Sundarbans has tigers, Gir has Asiatic "
    "lions and Corbett has tigers, so none of them is the rhino's home. "
    "Check: 'Kaziranga holds the one-horned rhino.'",
    "অসমৰ এশিঙীয়া গঁড় মূলতঃ কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যানত পোৱা যায়, ব্ৰহ্মপুত্ৰৰ বানপীড়িত তৃণভূমি য\'ত এই "
    "প্ৰজাতিৰ বিশ্বৰ বেছিভাগ গঁড় আছে।"),
10: ("The five-kingdom classification was proposed by R. H. Whittaker in 1969, dividing life into Monera, Protista, "
     "Fungi, Plantae and Animalia. Linnaeus gave two kingdoms, Aristotle a simple two-way division and Darwin worked "
     "on evolution rather than classification, so none of them is the author. "
     "Check: 'Whittaker gave five kingdoms.'",
     "পাঁচ ৰাজ্যৰ শ্ৰেণীবিভাগ আৰ. এইচ. হুইটেকেৰে 1969 চনত দিছিল, জীৱনক ম\'নেৰা, প্ৰ\'টিষ্টা, ভেঁকুৰ, উদ্ভিদ "
     "আৰু প্ৰাণী ৰাজ্যত ভাগ কৰি।"),
11: ("The father of modern biology and taxonomy is often regarded as Aristotle, whose writings classified animals by "
     "form and habit and who first studied them systematically. Linnaeus gave the two-part naming system but came much "
     "later, and Darwin, though central to biology, worked on evolution. "
     "Check: 'Aristotle is called the father of biology.'",
     "আধুনিক জীৱবিজ্ঞান আৰু শ্ৰেণীবিভাগৰ পিতৃ হিচাপে প্ৰায়ে এৰিষ্ট\'টলক ধৰা হয়, যাৰ লেখাই প্ৰাণীক ৰূপ আৰু "
     "অভ্যাস অনুসৰি শ্ৰেণীবিভাগ কৰিছিল। লিনিয়াছ বহু পিছত আহিছিল।"),
12: ("Kaziranga is famous for the one-horned rhinoceros, the species that makes the park a World Heritage Site and "
     "that numbers over two thousand there. Polar bears live in the Arctic, Asiatic lions in Gir and penguins in the "
     "southern hemisphere, so none of them is what the park protects. "
     "Check: 'Kaziranga protects the one-horned rhino.'",
     "কাজিৰঙা এশিঙীয়া গঁড়ৰ বাবে বিখ্যাত, সেই প্ৰজাতিৰ বাবেই উদ্যানখন বিশ্ব ঐতিহ্য ক্ষেত্ৰ আৰু তাত দুই হাজাৰৰো "
     "বেছি গঁড় আছে।"),
13: ("The golden langur is found mainly in Assam, in the forests of Chakrashila and along the Manas, besides adjoining "
     "Bhutan. Its golden coat and long tail make it easy to identify, and it is one of the primates whose range is "
     "almost entirely on the Assam-Bhutan border. "
     "Check: 'The golden langur lives in Assam.'",
     "সোণালী লাংগুৰ মূলতঃ অসমত পোৱা যায়, চক্ৰশীলা আৰু মানাহৰ কাষৰ বনত, লগতে ভূটানৰ সীমাত। তাৰ সোণালী বৰণ "
     "আৰু দীঘল নেজে তাক সহজে চিনি পোৱাত সহায় কৰে।"),
14: ("The state animal of Assam is the one-horned rhinoceros, the species that appears on the state emblem and gives "
     "Assam its identity in wildlife. The tiger is the national animal, the elephant the national heritage animal and "
     "a deer is not the state symbol, so none of them is Assam's own choice. "
     "Check: 'Assam's state animal is the rhino.'",
     "অসমৰ ৰাজ্যিক প্ৰাণী এশিঙীয়া গঁড়, সেই প্ৰজাতি যি ৰাজ্যিক চিহ্নত আছে আৰু বন্যপ্ৰাণীৰ ক্ষেত্ৰত অসমক "
     "পৰিচয় দিয়ে।"),
15: ("The state bird of Assam is the white-winged wood duck, the rare forest duck of the flood-plain wetlands that is "
     "also called the Deo haah. The peacock is the national bird, so it cannot be the state's, and other common ducks "
     "do not carry the title. Check: 'The white-winged wood duck is Assam's state bird.'",
     "অসমৰ ৰাজ্যিক চৰাই বগা-ডেউকা কাঠৰ হাঁ‌হ, বানপীড়িত জলাশয়ৰ দুৰ্লভ বনৰ হাঁ‌হ যাক দেও হাঁ‌হ বুলিও কোৱা হয়। "
     "ময়ূৰ ৰাষ্ট্ৰীয় চৰাই।"),
16: ("The group in which the notochord is confined to the tail of the larva and lost in adult life is Urochordata, "
     "the tunicates, whose free-swimming tadpole larva carries the notochord in its tail only. Vertebrata keep the "
     "notochord as a backbone, Hemichordata have a different structure and Cephalochordata keep it along the whole "
     "body. Check: 'Urochordata keep the notochord in the larval tail.'",
     "যি গোটত ন\'ট\'কৰ্ড কেৱল ল\'তাৰ নেজত থাকে আৰু পৰিপক্ব অৱস্থাত হেৰাই যায় সেয়া য়ুৰ\'ক\'ৰ্ডাটা, টিউনিকেট, "
     "যাৰ সাঁতুৰিব পৰা ল\'তাই নেজত ন\'ট\'কৰ্ড ধৰি ৰাখে।"),
17: ("Tube feet worked by the water vascular system are characteristic of Echinodermata, the phylum of starfish, sea "
     "urchins and sea cucumbers. Mollusca move with a muscular foot, Arthropoda with jointed legs and Annelida with "
     "bristles, so none of them has the water vascular system. "
     "Check: 'Echinoderms move with tube feet.'",
     "জল-সংবহন তন্ত্ৰই চলোৱা নলী-পদ ইকাইন\'ডাৰ্মাটাৰ বৈশিষ্ট্য, তাৰামাছ, সাগৰৰ অৰ্চিন আৰু সাগৰৰ কেকুৰাৰ পৰ্ব। "
     "ম\'লাছ্কা পেশীযুক্ত ভৰিৰে চলে।"),
18: ("Animals in which the coelom is lined partly by mesoderm and partly by endoderm are pseudocoelomates, the group "
     "that includes roundworms. True coelomates have a lining wholly of mesoderm, acoelomates have no cavity and "
     "diploblastic animals have only two layers, so none of them fits the partial lining. "
     "Check: 'A partly mesodermal lining means pseudocoelomate.'",
     "যি প্ৰাণীত গহ্বৰৰ আৱৰণ আংশিক মেছ\'ডাৰ্ম আৰু আংশিক এণ্ড\'ডাৰ্মেৰে গঠিত সেয়া ছিউড\'ছিল\'মেট, যাৰ ভিতৰত "
     "গ\'লকৃমি পৰে।"),
19: ("The phylum characterised by a mantle, a muscular foot and usually a shell is Mollusca, the group of snails, "
     "clams, squids and octopuses. Arthropoda has a chitin exoskeleton, Echinodermata tube feet and Annelida segments "
     "with bristles, so none of them is built round a mantle. "
     "Check: 'Molluscs have a mantle and a muscular foot.'",
     "আৱৰণ, পেশীযুক্ত ভৰি আৰু প্ৰায়ে খোলাৰে বৈশিষ্ট্যপূৰ্ণ পৰ্ব ম\'লাছ্কা, শামুক, ছিপ, স্কুইড আৰু অক্ট\'পাছৰ "
     "গোট।"),
20: ("The water vascular system with tube feet is characteristic of Echinodermata, because sea water circulates "
     "through canals in the body and extends the tube feet for movement and feeding. Mollusca, Porifera and "
     "Coelenterata have other systems, so none of them shows this arrangement. "
     "Check: 'Water vascular system means Echinodermata.'",
     "নলী-পদ থকা জল-সংবহন তন্ত্ৰ ইকাইন\'ডাৰ্মাটাৰ বৈশিষ্ট্য, কাৰণ সাগৰৰ পানী শৰীৰৰ নলীেদি ঘূৰি নলী-পদ "
     "প্ৰসাৰিত কৰি গতি আৰু খাদ্য গ্ৰহণত সহায় কৰে।"),
21: ("The largest phylum in the animal kingdom is Arthropoda, with jointed legs and a chitin exoskeleton, making up "
     "more than eighty per cent of all animal species. Mollusca is the second largest, Chordata includes the "
     "vertebrates and Annelida the segmented worms, so none of them comes close in number. "
     "Check: 'Arthropoda is the largest phylum.'",
     "প্ৰাণী জগতৰ আটাইতকৈ ডাঙৰ পৰ্ব আৰ্থ্ৰ\'প\'ডা, জোৰা লাগা ভৰি আৰু কাইটিনৰ বহিঃকংকাল থকা, গোটেই প্ৰাণী "
     "প্ৰজাতিৰ আশী শতাংশৰো বেছি।"),
22: ("The warm-blooded animal here is the pigeon, because it keeps a constant body temperature whatever the weather. "
     "Fish, frogs and snakes are cold-blooded and their temperature follows the surroundings, which is why only the "
     "bird among these holds its own heat. Check: 'A pigeon is warm-blooded.'",
     "এইবোৰৰ ভিতৰত উষ্ণ ৰক্তৰ প্ৰাণী পাৰ, কাৰণ পৰিৱেশ যিয়েই নহওক ই শৰীৰৰ উষ্ণতা স্থিৰ ৰাখে। মাছ, ভেকুলী আৰু "
     "সাপ শীতল ৰক্তৰ।"),
23: ("The heart of a fish has two chambers, one atrium that receives blood from the body and one ventricle that pumps "
     "it to the gills, with a single circulation. Three chambers belong to amphibians, four to birds and mammals, and "
     "one chamber is not a heart at all. "
     "Check: 'A fish heart has two chambers.'",
     "মাছৰ হৃদযন্ত্ৰত দুটা কোঠালি, এটা অলিন্দ যি শৰীৰৰ পৰা তেজ লয় আৰু এটা নিলয় যি ফুললৈ পাম্প কৰে, একেই "
     "সংবহন। উভচৰত তিনি আৰু চৰাই-স্তন্যপায়ীত চাৰিটা।"),
24: ("The respiratory pigment present in the blood of earthworm is haemoglobin, because the worm carries the pigment "
     "dissolved in its blood rather than inside red cells. Haemocyanin is blue and belongs to molluscs and some "
     "arthropods, and chlorophyll, being a plant pigment, is not found in animal blood. "
     "Check: 'Earthworm blood carries haemoglobin.'",
     "কেঁচুৰ তেজত থকা শ্বসন ৰঞ্জক হিম\'গ্ল\'বিন, কাৰণ কেঁচুৱে ৰঞ্জকটো ৰক্তকোষৰ ভিতৰত নহয় তেজত দ্ৰৱীভূত "
     "অৱস্থাত কঢ়িয়ায়।"),
25: ("The group of vertebrates with a three-chambered heart is Amphibia, the frogs, toads and salamanders whose two "
     "atria and one ventricle mix some oxygenated and deoxygenated blood. Fish have two chambers, reptiles mostly "
     "three with a partly divided ventricle and birds and mammals four. "
     "Check: 'Amphibians have three chambers.'",
     "তিনি কোঠালিৰ হৃদযন্ত্ৰ থকা মেৰুদণ্ডী গোট উভচৰ, ভেকুলী, ভেকুলী-জাতীয় আৰু ছালামেণ্ডাৰ যাৰ দুটা অলিন্দ আৰু "
     "এটা নিলয় থাকে।"),
26: ("The animal that shows external fertilisation is the frog, because eggs and sperm are shed into water and the "
     "union happens outside the body. Cows, hens and humans all fertilise internally, since the egg is met by the "
     "sperm inside the female body, so none of them fits. "
     "Check: 'Frogs fertilise outside the body.'",
     "বাহ্যিক নিষেচন দেখুওৱা প্ৰাণী ভেকুলী, কাৰণ কণী আৰু শুক্ৰাণু পানীলৈ এৰি দিয়া হয় আৰু মিলন শৰীৰৰ বাহিৰত "
     "হয়। গৰু, কুকুৰা আৰু মানুহত নিষেচন ভিতৰত হয়।"),
27: ("The excretory unit of an insect is the Malpighian tubule, the thread-like tube that draws wastes from the body "
     "fluid into the gut for removal with the faeces. The nephron is the unit of a vertebrate kidney, the flame cell "
     "belongs to flatworms and the green gland to crustaceans. "
     "Check: 'Insects excrete through Malpighian tubules.'",
     "পতংগৰ নিষ্কাশন একক মালপিজিয়ান নলী, সূতাৰ দৰে নলী যি শৰীৰৰ তৰলৰ পৰা আৱৰ্জনা অন্ত্ৰলৈ টানি মলৰ সৈতে "
     "উলিয়াই দিয়ে। নেফ্ৰ\'ন মেৰুদণ্ডীৰ বৃক্কৰ একক।"),
28: ("The marsupial mammal among these is the kangaroo, because it gives birth to a tiny young that crawls into the "
     "mother's pouch and finishes development there. The whale is a placental mammal, the bat a flying placental "
     "mammal and the elephant a placental mammal, so none of them has a pouch. "
     "Check: 'The kangaroo is a marsupial.'",
     "এইবোৰৰ ভিতৰত মাৰ্চুপিয়েল স্তন্যপায়ী কেংগেৰু, কাৰণ ই অতি সৰু পোৱালি জন্ম দিয়ে যি মাকৰ মোনত সোমাই "
     "বিকাশ সম্পূৰ্ণ কৰে।"),
29: ("The animal group in which the body is radially symmetrical and the mouth is surrounded by tentacles is "
     "Coelenterata, the jellyfish, corals and hydra that have only two body layers. Arthropoda and Mollusca are "
     "bilaterally symmetrical and Echinodermata is radially symmetrical in the adult but only as a larva shows "
     "bilateral symmetry. Check: 'Coelenterates are radially symmetrical.'",
     "যি প্ৰাণী গোটত শৰীৰ অৰীয় সমমিতিৰ আৰু মুখ চাৰিওফালে স্পৰ্শক থাকে সেয়া ছিলেণ্টেৰাটা, জেলীফিছ, পোৱাল আৰু "
     "হাইড্ৰা যাৰ কেৱল দুটা শৰীৰ স্তৰ।"),
30: ("A marine animal that moves by hundreds of small tube feet powered by the water vascular system is a sea "
     "urchin or starfish, both echinoderms. The system works by pumping water into the tube feet so that they extend "
     "and grip, which is also why the animal can cling to rock in surf. "
     "Check: 'Tube feet are powered by the water vascular system.'",
     "শতাধিক সৰু নলী-পদেৰে চলা সাগৰীয় প্ৰাণী সাগৰৰ অৰ্চিন বা তাৰামাছ, দুয়ো ইকাইন\'ডাৰ্ম। এই তন্ত্ৰই পানী "
     "নলী-পদলৈ পাম্প কৰি তাক প্ৰসাৰিত কৰি ধৰি ৰখাত সহায় কৰে।"),
31: ("Among reptiles a four-chambered heart with two separate ventricles is found in crocodiles, because their "
     "ventricles are completely divided and oxygenated and deoxygenated blood do not mix. Snakes, lizards and turtles "
     "have a three-chambered heart with a partly divided ventricle, so none of them matches. "
     "Check: 'Crocodiles have four chambers.'",
     "সৰীসৃপৰ ভিতৰত দুটা পৃথক নিলয় থকা চাৰি কোঠালিৰ হৃদযন্ত্ৰ কুমিৰত, কাৰণ তাৰ নিলয় সম্পূৰ্ণ বিভক্ত আৰু "
     "অক্সিজেনযুক্ত আৰু অক্সিজেনহীন তেজ নিমিলে।"),
32: ("In a sea squirt the notochord is present only in the larval tail, which is why the group is placed among the "
     "chordates as Urochordata. Cephalochordata keep the notochord along the whole body, Vertebrata replace it with a "
     "backbone and Echinodermata are not chordates at all. "
     "Check: 'A sea squirt is a urochordate.'",
     "সাগৰৰ স্কাৰ্টত ন\'ট\'কৰ্ড কেৱল ল\'তাৰ নেজত থাকে, সেই কাৰণেই গোটটো কৰ্ডাটাৰ ভিতৰত য়ুৰ\'ক\'ৰ্ডাটা হিচাপে "
     "ৰখা হয়।"),
33: ("A flatworm has no body cavity between the gut and the body wall, so it is an acoelomate animal. "
     "Pseudocoelomates such as roundworms have a cavity not fully lined by mesoderm, coelomates such as earthworms "
     "have one fully lined, and diploblastic animals have only two layers rather than a cavity. "
     "Check: 'A flatworm is an acoelomate.'",
     "চেপেটা কৃমিৰ অন্ত্ৰ আৰু শৰীৰ বেৰৰ মাজত কোনো গহ্বৰ নাথাকে, গতিকে ই এছিল\'মেট প্ৰাণী। ঠোঁটকৃমিৰ দৰে "
     "ছিউড\'ছিল\'মেটত আংশিক আৱৰণযুক্ত গহ্বৰ থাকে।"),
}
