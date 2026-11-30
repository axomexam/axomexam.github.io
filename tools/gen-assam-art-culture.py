#!/usr/bin/env python3
"""Build the five Assam Art & Culture child banks (150 items each)."""

import glob
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-art-culture"
TARGET = "assam-police-combo/assam-history-geography-polity-economy/assam-art-culture"
LEAVES = [
    "bihu-ethnic-festivals",
    "folk-dances",
    "literature-awardees",
    "sankardeva-madhabdeva",
    "satriya-culture",
]

BLACK = [
    r"fill in the blank", r"improve the sentence", r"feminine form", r"\barticle\b",
    r"synonym", r"antonym", r"spelling", r"\bvoice\b", r"narration",
    r"my father", r"my mother", r"speaker is a (man|woman)",
    r"none of these", r"all of the above", r"both a and b", r"cannot be determined",
    r"which of the following is not", r"assertion", r"match the following",
    r"correct sequence", r"chronological", r"arrange the sentences", r"correct order",
    r"paragraph", r"passage", r"reading comprehension", r"precis", r"which sentence",
    r"comes first", r"comes last", r"pair of sentences",
    r"community feast of bhogali bihu is held in a temporary thatched structure",
    r"month that begins after bhogali bihu", r"father of assamese literature",
    r"head of a namghar called", r"how many borgeet are traditionally attributed to sankardeva and madhavdeva",
    r"\bahom\b", r"\bmughal\b", r"\bbritish\b", r"colonial", r"\bking\b",
    r"dynasty", r"revolt", r"freedom", r"saraighat", r"kamarupa", r"chutiya",
    r"governor general", r"viceroy", r"doctrine of lapse", r"\bsati\b",
    r"subsidiary alliance", r"anglo burmese", r"cabinet mission", r"cripps mission",
    r"simon commission", r"round table", r"partition",
    r"uttar pradesh", r"andhra pradesh", r"\bdelhi\b", r"maharashtra", r"odisha",
    r"telangana", r"\bbihar\b", r"rajasthan", r"kerala", r"tamil nadu",
    r"karnataka", r"gujarat", r"west bengal", r"madhya pradesh", r"\bpunjab\b",
    r"haryana", r"himachal", r"uttarakhand", r"\bgoa\b", r"tripura", r"manipur",
    r"meghalaya", r"mizoram", r"nagaland", r"arunachal", r"sikkim",
    r"plateau", r"wildlife", r"national park", r"sanctuary", r"\bsoil\b",
    r"climate", r"rainfall", r"\blake\b", r"hill station", r"\briver\b",
    r"tributary", r"mountain", r"glacier", r"forest", r"biodiversity",
    r"earthquake", r"flood", r"erosion", r"wetland", r"\bbeel\b",
    r"reserve bank", r"\brbi\b", r"constitution", r"parliament",
    r"legislative assembly", r"panchayat", r"chief minister", r"governor",
    r"election", r"budget", r"gst", r"scheme", r"yojana",
    r"declared a district", r"\bisland\b", r"district in which year", r"university of health", r"health sciences",
]

ASSAM = [
    "assam", "assamese", "axomiya", "bihu", "sankardeva", "sankaradeva",
    "madhabdeva", "madhavdeva", "sattra", "satra", "sattriya", "namghar",
    "majuli", "bodo", "mising", "mishing", "karbi", "rabha", "tiwa", "deori",
    "garo", "dimasa", "sonowal", "thengal", "moran", "motak", "kamakhya",
    "ahom", "bordowa", "barpeta", "goalpara", "darrang", "sonitpur",
    "sivasagar", "jorhat", "dibrugarh", "golaghat", "nagaon", "kokrajhar",
    "udalguri", "baksa", "chirang", "nalbari", "kamrup", "nowgong",
    "lakhimpur", "dhemaji", "tinsukia", "hailakandi", "karimganj", "cachar",
    "haflong", "diphu", "gogamukh", "sualkuchi", "tezpur", "guwahati",
]

RULES = {
    "bihu-ethnic-festivals": {
        "strong": [
            "bihu", "bohag bihu", "rongali", "kati bihu", "kongali",
            "magh bihu", "bhogali", "uruka", "meji", "bhelaghar",
            "goru bihu", "manuh bihu", "husori", "ali ai ligang",
            "ali-ai-ligang", "me dam me phi", "me-dam-me-phi", "bwisagu",
            "bathou", "wangala", "losar", "ambubachi", "jonbeel",
            "raas mahotsav", "rash mahotsav", "dehing patkai",
            "tea festival", "majuli festival", "rongker", "chomangkan",
            "hapsa hatarnai",
        ],
        "weak": ["festival", "mela", "carnival", "new year", "harvest", "community feast", "pitha", "sankranti", "celebration"],
    },
    "folk-dances": {
        "strong": [
            "bagurumba", "jhumur", "bhortal", "ojapali", "deodhani",
            "dhuliya", "bohua", "gumrag", "banjar", "mahout",
            "kali nritya", "bihu dance", "folk dance", "nritya",
            "sutradhara", "khuliya bhaoriya", "nimso kerung", "farkanti",
            "nakcheng", "chomangkan", "kherai", "mayur dance", "karam dance",
        ],
        "weak": ["dance", "performed", "community", "traditional"],
    },
    "literature-awardees": {
        "strong": [
            "jnanpith", "sahitya akademi", "assam sahitya sabha",
            "assamese literature", "writer", "poet", "novelist", "author",
            "book", "novel", "poem", "award", "padma", "bharat ratna",
            "bezbaroa", "madhava kandali", "hemchandra", "padmanath",
            "lakshminath", "jyoti prasad", "bishnu prasad", "ambikagiri",
            "nalinibala", "syed abdul malik", "homen borgohain",
            "indira goswami", "mamoni", "nilmani phukan", "birendra kumar",
            "harekrishna deka", "charyapada", "saptakanda",
        ],
        "weak": ["literature", "sahitya", "academy", "awardee", "recipient", "language"],
    },
    "sankardeva-madhabdeva": {
        "strong": [
            "sankardeva", "sankaradeva", "madhabdeva", "madhavdeva",
            "ekasarana", "ekasarana dharma", "kirtan ghosha", "kirtan ghosa",
            "gunamala", "borgeet", "brajavali", "chihna yatra",
            "damodardeva", "harideva", "nar narayan", "bordowa",
            "patbausi", "bheladonga",
        ],
        "weak": ["vaishnavism", "bhakti", "disciple", "saint", "prayer", "devotional"],
    },
    "satriya-culture": {
        "strong": [
            "sattriya", "sattra", "satra", "satras", "sattras",
            "satradhikar", "namghar", "kirtan ghar", "manikut",
            "gayan bayan", "kharman", "mask", "majuli", "kamalabari",
            "auniati", "dakshinpat", "garamur", "bengenaati", "samaguri",
            "manuscript", "raas", "bhaona", "ankia naat", "monastery",
        ],
        "weak": ["culture", "tradition", "temple", "dance", "vaishnavite"],
    },
}

ANSWER_SRC = [
    ("bohag bihu", "Bohag_Bihu"),
    ("kati bihu", "Kati_Bihu"),
    ("magh bihu", "Magh_Bihu"),
    ("ali ai ligang", "Ali_A:y%C3%A9_L%C3%ADgang"),
    ("me dam me phi", "Me-Dam-Me-Phi"),
    ("bwisagu", "Bwisagu"),
    ("bathou", "Bathouism"),
    ("wangala", "Wangala"),
    ("losar", "Losar"),
    ("ambubachi", "Ambubachi_Mela"),
    ("gamosa", "Gamosa"),
    ("auniati", "Auniati_Satra"),
    ("dakhinpat", "Dakhinpat_Satra"),
    ("kamalabari", "Majuli"),
    ("garamur", "Majuli"),
    ("bengenaati", "Majuli"),
    ("samaguri", "Mask_Art_of_Assam"),
    ("jonbeel", "Jonbeel_Mela"),
    ("raas", "Raslila"),
    ("bagurumba", "Bagurumba"),
    ("jhumur", "Jhumur"),
    ("bhortal", "Folk_dances_of_Assam"),
    ("ojapali", "Ojapali"),
    ("deodhani", "Folk_dances_of_Assam"),
    ("gumrag", "Folk_dances_of_Assam"),
    ("sattriya", "Sattriya"),
    ("bhaona", "Bhaona"),
    ("ankia naat", "Ankia_Naat"),
    ("sankardeva", "Srimanta_Sankardeva"),
    ("sankaradeva", "Srimanta_Sankardeva"),
    ("madhabdeva", "Madhavdev"),
    ("madhavdeva", "Madhavdev"),
    ("kirtan ghosha", "Kirtan_Ghosha"),
    ("namghar", "Namghar"),
    ("sattra", "Sattra"),
    ("majuli", "Majuli"),
    ("assam sahitya sabha", "Assam_Sahitya_Sabha"),
    ("jnanpith", "Jnanpith_Award"),
    ("sahitya akademi", "Sahitya_Akademi"),
    ("lakshminath", "Lakshminath_Bezbaroa"),
    ("bezbaroa", "Lakshminath_Bezbaroa"),
    ("birendra kumar", "Birendra_Kumar_Bhattacharya"),
    ("indira goswami", "Indira_Goswami"),
    ("mamoni", "Indira_Goswami"),
    ("nilmani phukan", "Nilmani_Phukan"),
    ("homen borgohain", "Homen_Borgohain"),
    ("jyoti prasad", "Jyoti_Prasad_Agarwala"),
    ("bishnu prasad", "Bishnu_Prasad_Rabha"),
    ("ambikagiri", "Ambikagiri_Raichoudhury"),
    ("nalinibala", "Nalinibala_Devi"),
    ("padmanath", "Padmanath_Gohain_Baruah"),
    ("hemchandra", "Hemchandra_Barua"),
    ("madhava kandali", "Madhava_Kandali"),
    ("charyapada", "Charyapada"),
    ("saptakanda", "Saptakanda_Ramayana"),
]

FALLBACK = {
    "bihu-ethnic-festivals": "Bihu",
    "folk-dances": "Folk_dances_of_Assam",
    "literature-awardees": "Assamese_literature",
    "sankardeva-madhabdeva": "Srimanta_Sankardeva",
    "satriya-culture": "Sattriya",
}


AS_FIX = {
    "ভোৰতাল": "ভৰতাল",
    "দেৱদানী": "দেওধনী",
}


def as_fix(text):
    for bad, good in AS_FIX.items():
        text = text.replace(bad, good)
    return text


def clean(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def has(text, word):
    if " " in word or "-" in word:
        return word in text
    return re.search(r"\b" + re.escape(word) + r"\b", text) is not None


def assign(text, answer):
    if any(re.search(p, text) for p in BLACK):
        return None, 0
    ans = clean(answer)
    if any(x in ans for x in ("river", "erosion", "district", "island", "wildlife", "national park", "soil", "climate")):
        return None, 0
    if not any(has(text, a) for a in ASSAM):
        return None, 0
    scores = {}
    for topic, rules in RULES.items():
        scores[topic] = sum(3 for k in rules["strong"] if has(text, k))
        scores[topic] += sum(1 for k in rules["weak"] if has(text, k))
    if re.search(r"\b(dance|dances|nritya)\b", text):
        scores["folk-dances"] += 2
        scores["satriya-culture"] += 1
        scores["bihu-ethnic-festivals"] -= 1
    if re.search(r"\bsattriya\b", text):
        scores["satriya-culture"] += 3
        scores["folk-dances"] -= 2
    if re.search(r"\bbihu\b", text) and not re.search(r"\b(dance|dances|nritya)\b", text):
        scores["bihu-ethnic-festivals"] += 2
        scores["folk-dances"] -= 2
    if "bihu dance" in text:
        scores["folk-dances"] += 4
        scores["bihu-ethnic-festivals"] -= 2
    if re.search(r"\b(sankardeva|sankaradeva|madhabdeva|madhavdeva|kirtan ghosha|gunamala|borgeet|brajavali)\b", text):
        scores["sankardeva-madhabdeva"] += 5
    topic = max(scores, key=scores.get)
    ordered = sorted(scores.values(), reverse=True)
    if scores[topic] >= 3 and not (len(ordered) > 1 and ordered[0] == ordered[1]):
        return topic, scores[topic]
    if re.search(r"\b(sankardeva|sankaradeva|madhabdeva|madhavdeva|kirtan ghosha|gunamala|borgeet|brajavali|chihna yatra)\b", text):
        return "sankardeva-madhabdeva", 2
    if re.search(r"\b(sattriya|sattra|satra|satras|namghar|manikut|gayan bayan|satradhikar)\b", text):
        return "satriya-culture", 2
    if re.search(r"\b(dance|dances|nritya)\b", text) and not re.search(r"\bsattriya\b", text):
        return "folk-dances", 2
    if re.search(r"\bbihu\b", text):
        return "bihu-ethnic-festivals", 2
    if re.search(r"\b(jnanpith|sahitya|writer|poet|novel|author|award)\b", text):
        return "literature-awardees", 2
    return None, 0


def source_for(text, answer, topic):
    ans = clean(answer)
    blob = text + " " + ans
    for key, slug in ANSWER_SRC:
        if has(blob, key):
            return "https://en.wikipedia.org/wiki/" + slug
    return "https://en.wikipedia.org/wiki/" + FALLBACK[topic]


def is_assam(text):
    return any(has(text, a) for a in ASSAM)


def fix_stem(stem):
    stem = re.sub(r"\s+", " ", stem.strip())
    if stem.endswith("."):
        stem = stem[:-1].rstrip() + "?"
    elif not stem.endswith("?"):
        stem += "?"
    return stem


def fix_exp(exp, answer, lang):
    exp = exp.strip()
    if not exp:
        return exp
    if lang == "en":
        if answer.lower() not in exp.lower():
            exp = exp.rstrip(".") + f". The correct answer is {answer}."
        if not exp.endswith("."):
            exp += "."
    else:
        if answer not in exp:
            exp = exp.rstrip("।") + f"। শুদ্ধ উত্তৰ {answer}।"
        if not exp.endswith("।"):
            exp += "।"
    return exp


def load_manual():
    path = Path(__file__).resolve().parent / "art-culture-manual.json"
    if not path.exists():
        return []
    out = []
    for item in json.loads(path.read_text(encoding="utf-8")):
        topic = item["topic"]
        opts = item["options"]
        answer = opts[item["correct"]]["en"]
        out.append({
            "path": "manual",
            "topic": topic,
            "score": 99,
            "item": item,
            "answer": answer,
            "text": clean(item["q"]["en"]),
        })
    return out


def load():
    paths = []
    for p in glob.glob(str(ROOT / "data/exams/**/question-*.json"), recursive=True):
        if TARGET in p:
            continue
        paths.append(p)
    out = []
    for path in paths:
        try:
            bank = json.loads(Path(path).read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(bank, list):
            continue
        for item in bank:
            if not isinstance(item, dict):
                continue
            q, opts, correct = item.get("q"), item.get("options"), item.get("correct")
            if not isinstance(q, dict) or not isinstance(opts, list) or len(opts) != 4:
                continue
            if not isinstance(correct, int) or correct < 0 or correct >= 4:
                continue
            en, as_ = str(q.get("en", "")).strip(), str(q.get("as", "")).strip()
            if not en or not as_ or len(en) < 15 or len(en) > 260:
                continue
            oen = [str(o.get("en", "")).strip() if isinstance(o, dict) else "" for o in opts]
            oas = [str(o.get("as", "")).strip() if isinstance(o, dict) else "" for o in opts]
            if any(not x for x in oen + oas) or len({x.lower() for x in oen}) < 4:
                continue
            text = clean(en)
            answer = oen[correct]
            topic, score = assign(text, answer)
            if not topic:
                continue
            out.append({"path": path, "topic": topic, "score": score, "item": item, "answer": answer, "text": text})
    return out + load_manual()


def quality(c):
    exp = str(c["item"].get("explanation", {}).get("en", ""))
    return len(exp) + (10 if is_assam(c["text"]) else 0) + c["score"]


def select(cands, topic, n=150):
    arr = [c for c in cands if c["topic"] == topic]
    seen, uniq = set(), []
    for c in sorted(arr, key=quality, reverse=True):
        key = clean(c["item"]["q"]["en"])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(c)

    def rank(c):
        path = c["path"]
        dedicated = 1 if any(x in path for x in (
            "assam-culture", "assam-folk-culture", "assamese-literature",
            "assam-culture-festivals", "art-culture",
        )) else 0
        return (1 if is_assam(c["text"]) else 0, dedicated, quality(c))

    uniq.sort(key=rank, reverse=True)
    return uniq[:n]


def balance(bank):
    for i, item in enumerate(bank):
        target = i % 4
        c = item["correct"]
        if c != target:
            item["options"][c], item["options"][target] = item["options"][target], item["options"][c]
            item["correct"] = target
    return bank


def hard_order(bank):
    def score(item):
        text = item["q"]["en"].lower()
        return len(re.findall(r"[a-z]+", text)) + 3 * sum(
            1 for w in ("which of the following", "correct", "main", "reason", "describe", "explain", "how many", "not", "except", "statement")
            if w in text
        )

    groups = {}
    for item in bank:
        key = " ".join(clean(item["q"]["en"]).split()[:4])
        groups.setdefault(key, []).append(item)
    for g in groups.values():
        g.sort(key=score, reverse=True)
    ordered_groups = sorted(groups.values(), key=lambda g: score(g[0]), reverse=True)
    out, depth = [], 0
    while len(out) < len(bank):
        for g in ordered_groups:
            if depth < len(g):
                out.append(g[depth])
        depth += 1
    return out


def build():
    cands = load()
    print("candidates:", len(cands))
    for topic in LEAVES:
        chosen = select(cands, topic, 150)
        print(f"{topic}: {len(chosen)} selected")
        if len(chosen) < 150:
            continue
        bank = []
        for idx, c in enumerate(chosen, 1):
            src = c["item"]
            opts = [{"en": o["en"].strip(), "as": as_fix(o["as"].strip())} for o in src["options"]]
            answer_en = opts[src["correct"]]["en"]
            answer_as = opts[src["correct"]]["as"]
            exp = src.get("explanation") or {}
            bank.append({
                "id": f"{topic}-{idx:03d}",
                "q": {"en": fix_stem(src["q"]["en"]), "as": fix_stem(as_fix(src["q"]["as"]))},
                "options": opts,
                "correct": src["correct"],
                "explanation": {
                    "en": fix_exp(str(exp.get("en", "")), answer_en, "en"),
                    "as": fix_exp(as_fix(str(exp.get("as", ""))), answer_as, "as"),
                },
                "source": source_for(c["text"], answer_en, topic),
            })
        bank = hard_order(balance(bank))
        out = BASE / topic / "question-001.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        spread = Counter(item["correct"] for item in bank)
        print(f"{topic}: {len(bank)} items, key spread {dict(sorted(spread.items()))}")


if __name__ == "__main__":
    build()
