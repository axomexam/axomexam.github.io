import json

P = 'data/exams/adre-grade-3/history/world-history/question-001.json'
d = json.load(open(P, encoding='utf8'))


def D(en, as_):
    return {'en': en, 'as': as_}


def put(i, stem, stem_as, key, key_as, others, exp, exp_as):
    q = d[i]
    idx = q['correct']
    rest = [D(a, b) for a, b in others]
    q['q'] = D(stem, stem_as)
    q['options'] = rest[:idx] + [D(key, key_as)] + rest[idx:]
    q['correct'] = idx
    q['explanation'] = D(exp, exp_as)


# ---- "first code of laws" is Ur-Nammu's, not Hammurabi's ----
put(10,
    "Which Babylonian king issued the famous code of laws carved on a stone stele?",
    "কোন বেবিলনীয় ৰজাই শিলৰ স্তম্ভত খোদিত বিখ্যাত আইন সংহিতা প্ৰকাশ কৰিছিল?",
    "Hammurabi", "হাম্মুৰাবি",
    [("Nebuchadnezzar", "নেবুচাদনেজাৰ"), ("Ramses", "ৰামচেছ"), ("Cyrus", "চাইৰাছ")],
    "Hammurabi of Babylon issued his code around 1750 BCE and had it carved on a stele now in the Louvre, with "
    "282 case laws. Nebuchadnezzar built Babylon later, Ramses ruled Egypt and Cyrus founded the Persian empire, "
    "so the stele of laws belongs to Hammurabi.",
    "বেবিলনৰ হাম্মুৰাবিয়ে প্ৰায় 1750 খ্ৰীষ্টপূৰ্বত নিজৰ সংহিতা প্ৰকাশ কৰি লুভ্ৰ সংগ্ৰহালয়ত থকা স্তম্ভত 282 টা "
    "গোচৰ-আইন খোদিত কৰিছিল। নেবুচাদনেজাৰে পিছত বেবিলন সাজিছিল, ৰামচেছে মিচৰ শাসন কৰিছিল আৰু চাইৰাছে পাৰ্ছি "
    "সাম্ৰাজ্য প্ৰতিষ্ঠা কৰিছিল, সেয়ে আইনৰ স্তম্ভ হাম্মুৰাবিৰ।")

# ---- duplicates ----
put(295,
    "Who founded the Lyceum, the school in Athens where he taught?",
    "এথেন্সত তেওঁ পঢ়োৱা লাইচিয়াম বিদ্যালয় কোনে প্ৰতিষ্ঠা কৰিছিল?",
    "Aristotle", "এৰিষ্ট'টল",
    [("Socrates", "ছক্ৰেটিছ"), ("Plato", "প্লেটো"), ("Diogenes", "ডায়োজিনিছ")],
    "Aristotle founded the Lyceum at Athens in 335 BCE and taught there while walking, which gave his school the "
    "name Peripatetic. Socrates taught in the market place, Plato founded the Academy and Diogenes was a Cynic, "
    "so the Lyceum belongs to Aristotle.",
    "এৰিষ্ট'টলে 335 খ্ৰীষ্টপূৰ্বত এথেন্সত লাইচিয়াম প্ৰতিষ্ঠা কৰি খোজ কাঢ়ি থাকোঁতে তাত পঢ়াইছিল, যাৰ পৰা তেওঁৰ "
    "বিদ্যালয়ৰ নাম পেৰিপেটেটিক হয়। ছক্ৰেটিছে বজাৰত পঢ়াইছিল, প্লেটোৱে একাডেমী প্ৰতিষ্ঠা কৰিছিল আৰু ডায়োজিনিছ "
    "ছিনিক আছিল, সেয়ে লাইচিয়াম এৰিষ্ট'টলৰ।")
put(339,
    "Which Byzantine emperor codified Roman law in the sixth century?",
    "কোন বাইজেণ্টাইন সম্ৰাটে ষষ্ঠ শতিকাত ৰোমান আইন সংহিতাবদ্ধ কৰিছিল?",
    "Justinian", "জাষ্টিনিয়ান",
    [("Constantine", "কনষ্টেণ্টাইন"), ("Theodosius", "থিয়ডোচিয়াছ"), ("Heraclius", "হেৰাক্লিয়াছ")],
    "Justinian, who ruled from Constantinople in the sixth century, ordered the compilation of Roman law that is "
    "known as the Corpus Juris Civilis and still shapes civil law codes. Constantine moved the capital, "
    "Theodosius made Christianity the state religion and Heraclius fought Persia, so the law code is Justinian's.",
    "ষষ্ঠ শতিকাত কনষ্টেণ্টিনোপলৰ পৰা শাসন কৰা জাষ্টিনিয়ানে ৰোমান আইন সংহিতাবদ্ধ কৰাৰ আদেশ দিয়ে, যি কৰ্পাছ "
    "জুৰিছ ছিভিলিছ নামে জনা যায় আৰু এতিয়াও দেৱানী আইনত প্ৰভাৱ ৰাখে। কনষ্টেণ্টাইনে ৰাজধানী স্থানান্তৰ কৰে, "
    "থিয়ডোচিয়াছে খ্ৰীষ্টান ধৰ্ম ৰাষ্ট্ৰধৰ্ম কৰে আৰু হেৰাক্লিয়াছে পাৰ্ছিয়াৰ সৈতে যুঁজে, সেয়ে আইন সংহিতা "
    "জাষ্টিনিয়ানৰ।")
put(87,
    "Which Greek city-state trained its boys from the age of seven for war?",
    "কোন গ্ৰীক নগৰ-ৰাষ্ট্ৰই সাত বছৰ বয়সৰ পৰাই ল'ৰাবোৰক যুদ্ধৰ বাবে প্ৰশিক্ষণ দিছিল?",
    "Sparta", "স্পাৰ্টা",
    [("Athens", "এথেন্স"), ("Thebes", "থীবিছ"), ("Corinth", "কৰিন্থ")],
    "Sparta took boys from their families at seven and put them through the agoge, a harsh military training that "
    "made its army the strongest in Greece. Athens stressed letters and debate, Thebes and Corinth were ordinary "
    "city-states, so the military training of boys belongs to Sparta.",
    "স্পাৰ্টাই সাত বছৰ বয়সতে ল'ৰাবোৰক পৰিয়ালৰ পৰা আঁতৰাই আগগে নামৰ কঠোৰ সামৰিক প্ৰশিক্ষণ দিছিল, যাৰ ফলত "
    "ইয়াৰ সেনা গ্ৰীচৰ আটাইতকৈ শক্তিশালী হয়। এথেন্সে সাহিত্য আৰু বিতৰ্কক গুৰুত্ব দিছিল, থীবিছ আৰু কৰিন্থ "
    "সাধাৰণ নগৰ-ৰাষ্ট্ৰ আছিল, সেয়ে ল'ৰাৰ সামৰিক প্ৰশিক্ষণ স্পাৰ্টাৰ।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('4 more rows repaired')
