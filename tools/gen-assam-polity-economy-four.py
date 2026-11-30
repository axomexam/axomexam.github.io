#!/usr/bin/env python3
"""Build the four Assam Polity & Economy child banks (200 items each)."""

import glob
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-polity-economy"
TARGET = "assam-police-combo/assam-history-geography-polity-economy/assam-polity-economy"
LEAVES = [
    "legislature-executive",
    "panchayati-raj-autonomous-councils",
    "government-schemes-budget",
    "tea-oil-silk",
]

BLACK = [
    r"fill in the blank", r"improve the sentence", r"feminine form", r"\barticle\b",
    r"synonym", r"antonym", r"spelling", r"\bvoice\b", r"narration",
    r"my father", r"my mother", r"speaker is a (man|woman)",
    r"none of these", r"all of the above", r"both a and b", r"cannot be determined",
    r"which of the following is not", r"assertion", r"match the following",
    r"correct sequence", r"chronological",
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
    r"\bfilm\b", r"festival", r"\bdance\b", r"\bsong\b", r"literature",
    r"\baward\b", r"\bborn\b", r"biography", r"\bbook\b", r"novel", r"poem",
    r"satriya", r"bihu", r"temple", r"monastery", r"xatra",
    r"published", r"newspaper", r"journal", r"magazine", r"1846",
    r"american baptist", r"first published",
    r"in the sentence", r"the word .* is a", r"proper noun", r"read the passage",
    r"which sentence comes immediately after", r"according to the passage",
    r"anglo indian", r"anglo-indian", r"helium-filled case",
    r"original constitution of india was kept", r"main plantation crop",
    r"repatriated families", r"barak valley focuses on", r"2025 budget emphasised",
    r"monitored through", r"which sentence", r"passage",
    r"arrange the sentences", r"which pair of sentences", r"correct order",
    r"2026 assembly election", r"passed away in september 2026",
    r"asset monetisation pipeline", r"served as the governor of assam and other states",
    r"fifty five hundred", r"fiftheen",
    r"first to hold panchayat elections under the 73rd",
    r"coined the concept of gram sabha", r"head of a gram panchayat",
    r"tex-ramps", r"most similar to assam", r"largest producer of tea in assam among",
    r"cash crop", r"\bjute\b", r"\brice\b", r"paddy", r"horticulture", r"barak valley",
    r"known as what", r"provides direct employment to a large number",
    r"president vice president governor and ministers are all", r"is known as", r"tea auction centre in assam is known as",
    r"largest tea garden in assam",
]

RULES = {
    "legislature-executive": [
        "assam legislative assembly", "assam assembly", "assam governor",
        "governor of assam", "chief minister of assam", "assam chief minister",
        "assam lok sabha", "assam rajya sabha", "dispur", "assam budget",
        "legislative assembly", "lok sabha", "rajya sabha", "governor",
        "chief minister", "council of ministers", "speaker", "deputy speaker",
        "parliament", "constituency", "mla", "assembly", "president",
        "election commission", "advocate general", "chief secretary",
        "cabinet", "opposition", "capital", "finance minister",
    ],
    "panchayati-raj-autonomous-councils": [
        "panchayat", "panchayats", "panchayati", "panchayati raj", "73rd", "74th", "autonomous council", "sixth schedule",
        "bodoland territorial", "bodoland", "btc", "btr",
        "karbi anglong autonomous", "dima hasao autonomous",
        "mising autonomous", "rabha hasong", "tiwa autonomous",
        "deori autonomous", "sonowal kachari autonomous",
        "thengal kachari autonomous", "bodo kachari autonomous",
        "village council", "gram sabha", "gram panchayat", "zilla parishad",
        "panchayat samiti", "scheduled area", "district council", "tribal belt",
    ],
    "government-schemes-budget": [
        "scheme", "yojana", "mission", "abhiyan", "budget", "finance commission",
        "subsidy", "pension", "insurance", "scholarship", "ration", "gst",
        "tax", "revenue", "expenditure", "fiscal", "gdp", "economic survey",
        "assam budget", "orunodoi", "atal amrit", "assam skill",
        "atmanirbhar asom", "cm special scholarship", "welfare",
        "beneficiary", "allocation", "outlay", "fund",
    ],
    "tea-oil-silk": [
        "tea", "tea garden", "tea tribe", "tea auction", "oil", "refinery",
        "petroleum", "natural gas", "coal", "silk", "muga", "eri", "pat silk",
        "sericulture", "handloom", "textile", "sualkuchi", "digboi",
        "numaligarh", "bongaigaon", "namrup", "ongc", "oil india", "crude",
    ],
}

STRONG = {
    "legislature-executive": {
        "assam legislative assembly", "assam assembly", "assam governor",
        "governor of assam", "chief minister of assam", "assam chief minister",
        "assam lok sabha", "assam rajya sabha", "dispur", "assam budget",
        "legislative assembly", "lok sabha", "rajya sabha", "chief minister",
        "council of ministers", "speaker", "deputy speaker", "parliament",
        "mla", "election commission", "advocate general", "finance minister",
    },
    "panchayati-raj-autonomous-councils": {
        "panchayat", "panchayats", "panchayati", "panchayati raj", "73rd",
        "74th", "autonomous council", "sixth schedule", "bodoland territorial",
        "bodoland", "btc", "btr", "karbi anglong autonomous",
        "dima hasao autonomous", "mising autonomous", "rabha hasong",
        "tiwa autonomous", "deori autonomous", "sonowal kachari autonomous",
        "thengal kachari autonomous", "bodo kachari autonomous",
        "village council", "gram sabha", "gram panchayat", "zilla parishad",
        "panchayat samiti", "scheduled area", "district council", "tribal belt",
    },
    "government-schemes-budget": {
        "scheme", "yojana", "mission", "abhiyan", "budget", "finance commission",
        "gst", "economic survey", "orunodoi", "atal amrit", "assam skill",
        "atmanirbhar asom", "cm special scholarship", "subsidy", "pension",
        "scholarship", "ration",
    },
    "tea-oil-silk": {
        "tea", "tea garden", "tea tribe", "tea auction", "refinery",
        "petroleum", "natural gas", "silk", "muga", "eri", "pat silk",
        "sericulture", "handloom", "sualkuchi", "digboi", "numaligarh",
        "bongaigaon", "namrup", "ongc", "oil india",
    },
}

INST = {
    "legislature-executive": [
        "legislative assembly", "lok sabha", "rajya sabha", "governor",
        "chief minister", "council of ministers", "speaker", "deputy speaker",
        "parliament", "constituency", "mla", "assembly", "president",
        "election commission", "advocate general", "chief secretary",
        "cabinet", "opposition", "capital", "finance minister",
    ],
    "panchayati-raj-autonomous-councils": [
        "panchayat", "panchayats", "panchayati", "panchayati raj", "73rd", "74th", "autonomous council", "sixth schedule",
        "btc", "btr", "bodoland territorial", "village council", "gram sabha",
        "gram panchayat", "zilla parishad", "panchayat samiti",
        "scheduled area", "district council", "tribal belt",
    ],
    "government-schemes-budget": [
        "scheme", "yojana", "mission", "abhiyan", "budget", "finance commission",
        "subsidy", "pension", "insurance", "scholarship", "ration", "gst",
        "tax", "revenue", "expenditure", "fiscal", "gdp", "economic survey",
        "allocation", "outlay", "fund", "welfare", "beneficiary",
    ],
    "tea-oil-silk": [
        "tea", "oil", "refinery", "petroleum", "natural gas", "coal", "silk",
        "muga", "eri", "pat silk", "sericulture", "handloom", "textile",
        "sualkuchi", "digboi", "numaligarh", "bongaigaon", "namrup", "ongc",
        "oil india", "crude",
    ],
}

ANSWER_SRC = [
    ("legislative assembly", "State_legislative_assemblies_of_India"),
    ("lok sabha", "Lok_Sabha"),
    ("rajya sabha", "Rajya_Sabha"),
    ("governor", "Governor_(India)"),
    ("chief minister", "Chief_minister_(India)"),
    ("president", "President_of_India"),
    ("panchayat", "Panchayati_raj_in_India"),
    ("gram panchayat", "Gram_panchayat"),
    ("gram sabha", "Gram_sabha"),
    ("zilla parishad", "Zilla_Parishad"),
    ("panchayat samiti", "Panchayat_Samiti"),
    ("municipalities", "Seventy-fourth_Amendment_of_the_Constitution_of_India"),
    ("73rd amendment", "Seventy-third_Amendment_of_the_Constitution_of_India"),
    ("muga", "Muga_silk"),
    ("eri", "Eri_silk"),
    ("pat silk", "Pat_silk"),
    ("digboi", "Digboi"),
    ("numaligarh", "Numaligarh_Refinery"),
    ("bongaigaon", "Bongaigaon_Refinery"),
    ("tea", "Assam_tea"),
    ("orunodoi", "Orunodoi"),
    ("atal amrit", "Government_of_Assam"),
]

SRC = [
    ("assam legislative assembly", "Assam_Legislative_Assembly"),
    ("assam assembly", "Assam_Legislative_Assembly"),
    ("speaker of the assam", "Assam_Legislative_Assembly"),
    ("deputy speaker of the assam", "Assam_Legislative_Assembly"),
    ("governor of assam", "Governor_of_Assam"),
    ("assam governor", "Governor_of_Assam"),
    ("chief minister of assam", "List_of_chief_ministers_of_Assam"),
    ("assam chief minister", "List_of_chief_ministers_of_Assam"),
    ("assam lok sabha", "Elections_in_Assam"),
    ("assam rajya sabha", "Elections_in_Assam"),
    ("dispur", "Dispur"),
    ("shillong", "Shillong"),
    ("assam budget", "Government_of_Assam"),
    ("bodoland territorial", "Bodoland_Territorial_Region"),
    ("bodoland", "Bodoland_Territorial_Region"),
    ("btc", "Bodoland_Territorial_Council"),
    ("btr", "Bodoland_Territorial_Region"),
    ("karbi anglong autonomous", "Karbi_Anglong_Autonomous_Council"),
    ("dima hasao autonomous", "Dima_Hasao_Autonomous_Council"),
    ("mising autonomous", "Mising_Autonomous_Council"),
    ("rabha hasong", "Rabha_Hasong_Autonomous_Council"),
    ("tiwa autonomous", "Tiwa_Autonomous_District_Council"),
    ("deori autonomous", "Deori_Autonomous_Council"),
    ("sonowal kachari autonomous", "Sonowal_Kachari_Autonomous_Council"),
    ("thengal kachari autonomous", "Thengal_Kachari_Autonomous_Council"),
    ("sixth schedule", "Sixth_Schedule_to_the_Constitution_of_India"),
    ("gram sabha", "Gram_sabha"),
    ("gram panchayat", "Gram_panchayat"),
    ("zilla parishad", "Zilla_Parishad"),
    ("panchayat samiti", "Panchayat_Samiti"),
    ("73rd", "Seventy-third_Amendment_of_the_Constitution_of_India"),
    ("74th", "Seventy-fourth_Amendment_of_the_Constitution_of_India"),
    ("panchayat", "Panchayati_raj_in_India"),
    ("assam budget", "Government_of_Assam"),
    ("assam micro finance", "Government_of_Assam"),
    ("assam skill", "Government_of_Assam"),
    ("nijut moina", "Government_of_Assam"),
    ("mission basundhara", "Government_of_Assam"),
    ("atmanirbhar assam", "Government_of_Assam"),
    ("svayem", "Government_of_Assam"),
    ("cm special scholarship", "Government_of_Assam"),
    ("mukhyamantri", "Government_of_Assam"),
    ("assam government", "Government_of_Assam"),
    ("orunodoi", "Orunodoi"),
    ("atal amrit", "Government_of_Assam"),
    ("ayushman bharat", "Ayushman_Bharat"),
    ("pm kisan", "PM_Kisan_Yojana"),
    ("mgnrega", "Mahatma_Gandhi_National_Rural_Employment_Guarantee_Act"),
    ("fasal bima", "Pradhan_Mantri_Fasal_Bima_Yojana"),
    ("awas yojana", "Pradhan_Mantri_Awas_Yojana"),
    ("ujjwala", "Pradhan_Mantri_Ujjwala_Yojana"),
    ("jal jeevan", "Jal_Jeevan_Mission"),
    ("swachh bharat", "Swachh_Bharat_Mission"),
    ("skill india", "Skill_India"),
    ("digital india", "Digital_India"),
    ("make in india", "Make_in_India"),
    ("startup india", "Startup_India"),
    ("stand up india", "Standup_India"),
    ("mudra", "Micro_Units_Development_and_Refinance_Agency_Bank"),
    ("saubhagya", "Saubhagya_scheme"),
    ("finance commission", "Finance_Commission_of_India"),
    ("gst", "Goods_and_Services_Tax_(India)"),
    ("economic survey", "Economic_Survey_of_India"),
    ("niti aayog", "NITI_Aayog"),
    ("tea auction", "Guwahati_Tea_Auction_Centre"),
    ("tea garden", "Assam_tea"),
    ("tea tribe", "Assam_tea"),
    ("assam tea", "Assam_tea"),
    ("tea", "Assam_tea"),
    ("muga", "Muga_silk"),
    ("eri silk", "Eri_silk"),
    ("pat silk", "Pat_silk"),
    ("sualkuchi", "Sualkuchi"),
    ("sericulture", "Sericulture"),
    ("silk", "Assam_silk"),
    ("digboi", "Digboi"),
    ("numaligarh", "Numaligarh_Refinery"),
    ("bongaigaon", "Bongaigaon_Refinery"),
    ("namrup", "Namrup"),
    ("oil india", "Oil_India"),
    ("ongc", "ONGC"),
    ("refinery", "Oil_India"),
    ("petroleum", "Oil_India"),
    ("natural gas", "Assam#Economy"),
    ("coal", "Makum"),
    ("edible oils", "List_of_schemes_of_the_government_of_India"),
    ("oil", "Oil_India"),
    ("union budget", "Union_budget_of_India"),
    ("income tax", "Income_Tax_Act,_1961"),
    ("scheme", "List_of_schemes_of_the_government_of_India"),
    ("yojana", "List_of_schemes_of_the_government_of_India"),
    ("mission", "List_of_schemes_of_the_government_of_India"),
    ("budget", "Union_budget_of_India"),
    ("assam", "Government_of_Assam"),
    ("speaker", "Speaker_of_the_Lok_Sabha"),
    ("deputy speaker", "Deputy_Speaker_of_the_Lok_Sabha"),
    ("rajya sabha", "Rajya_Sabha"),
    ("lok sabha", "Lok_Sabha"),
    ("parliament", "Parliament_of_India"),
    ("governor", "Governor_(India)"),
    ("chief minister", "Chief_minister_(India)"),
    ("council of ministers", "Union_Council_of_Ministers"),
    ("president", "President_of_India"),
    ("election commission", "Election_Commission_of_India"),
    ("advocate general", "Advocate_general_(India)"),
    ("legislative assembly", "State_legislative_assemblies_of_India"),
]

FALLBACK = {
    "legislature-executive": "Politics_of_Assam",
    "panchayati-raj-autonomous-councils": "Panchayati_raj_in_India",
    "government-schemes-budget": "Government_of_Assam",
    "tea-oil-silk": "Assam#Economy",
}


def clean(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def has(text, word):
    if " " in word or "-" in word:
        return word in text
    return re.search(r"\b" + re.escape(word) + r"\b", text) is not None


def any_match(text, patterns):
    return any(re.search(p, text) for p in patterns)


def assign(text):
    if any_match(text, BLACK):
        return None, 0
    scores = {}
    for topic, keys in RULES.items():
        scores[topic] = sum((2 if k in STRONG[topic] else 1) for k in keys if has(text, k))
        if not any(has(text, k) for k in INST[topic]):
            scores[topic] = 0
    if "orunodoi" in text and any(x in text for x in ("published", "journal", "newspaper", "1846", "baptist")):
        scores["government-schemes-budget"] = 0
    topic = max(scores, key=scores.get)
    if scores[topic] < 2:
        return None, 0
    ordered = sorted(scores.values(), reverse=True)
    if len(ordered) > 1 and ordered[0] == ordered[1]:
        return None, 0
    return topic, scores[topic]


def source_for(text, answer, topic):
    ans = clean(answer)
    for key, slug in ANSWER_SRC:
        if has(ans, key):
            return "https://en.wikipedia.org/wiki/" + slug
    blob = text + " " + ans
    for key, slug in SRC:
        if has(blob, key):
            return "https://en.wikipedia.org/wiki/" + slug
    return "https://en.wikipedia.org/wiki/" + FALLBACK[topic]


def is_assam(text):
    terms = [
        "assam", "bodoland", "karbi anglong", "dima hasao", "mising", "rabha",
        "tiwa", "deori", "sonowal kachari", "thengal kachari", "bodo kachari",
        "dispur", "guwahati", "sualkuchi", "digboi", "numaligarh", "bongaigaon",
        "namrup", "duliajan", "jorhat", "dibrugarh", "sivasagar", "golaghat",
        "kokrajhar", "haflong", "diphu", "gogamukh", "orunodoi", "atal amrit",
        "muga", "eri", "pat silk",
    ]
    return any(has(text, t) for t in terms)


def fix_stem(stem):
    stem = re.sub(r"\s+", " ", stem.strip())
    stem = re.sub(r"\s+as of 20\d\d\s*$", "", stem, flags=re.I)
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


def load():
    paths = []
    for p in glob.glob(str(ROOT / "data/exams/**/question-*.json"), recursive=True):
        if TARGET in p:
            continue
        if not any(x in p for x in ("assam", "adre", "dhs-dme", "rrb-ntpc")):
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
            topic, score = assign(text)
            if not topic:
                continue
            answer = oen[correct]
            if any(x in answer.lower() for x in ("colonial", "plantation economy", "rice and jute")):
                continue
            if "highest gst slab" in text:
                continue
            if "tea" in text and "oilseed" in text:
                continue
            out.append({"path": path, "topic": topic, "score": score, "item": item, "answer": answer, "text": text})
    return out


def quality(c):
    exp = str(c["item"].get("explanation", {}).get("en", ""))
    return len(exp) + (10 if is_assam(c["text"]) else 0) + c["score"]


def select(cands, topic, n=200):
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
            "panchayati-raj", "government-schemes", "assam-economy",
            "indian-assam-economy", "polity-constitution", "general-knowledge/polity",
        )) else 0
        return (1 if is_assam(c["text"]) else 0, dedicated, quality(c))

    uniq.sort(key=rank, reverse=True)
    out, counts = [], Counter()
    for c in uniq:
        ans = clean(c["answer"])
        if counts[ans] >= 2:
            continue
        out.append(c)
        counts[ans] += 1
        if len(out) == n:
            return out
    for c in uniq:
        if c not in out:
            out.append(c)
        if len(out) == n:
            break
    return out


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
        chosen = select(cands, topic, 200)
        if len(chosen) < 200:
            raise SystemExit(f"{topic}: only {len(chosen)} candidates")
        bank = []
        for idx, c in enumerate(chosen, 1):
            src = c["item"]
            opts = [{"en": o["en"].strip(), "as": o["as"].strip()} for o in src["options"]]
            answer_en = opts[src["correct"]]["en"]
            answer_as = opts[src["correct"]]["as"]
            exp = src.get("explanation") or {}
            bank.append({
                "id": f"{topic}-{idx:03d}",
                "q": {"en": fix_stem(src["q"]["en"]), "as": fix_stem(src["q"]["as"])},
                "options": opts,
                "correct": src["correct"],
                "explanation": {
                    "en": fix_exp(str(exp.get("en", "")), answer_en, "en"),
                    "as": fix_exp(str(exp.get("as", "")), answer_as, "as"),
                },
                "source": source_for(c["text"], answer_en, topic),
            })
        bank = hard_order(balance(bank))
        out = BASE / topic / "question-001.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        spread = Counter(item["correct"] for item in bank)
        print(f"{topic}: {len(bank)} items, key spread {dict(sorted(spread.items()))}")
        print("  first:", bank[0]["q"]["en"][:110], "->", bank[0]["options"][bank[0]["correct"]]["en"][:50])
        print("  last: ", bank[-1]["q"]["en"][:110], "->", bank[-1]["options"][bank[-1]["correct"]]["en"][:50])


if __name__ == "__main__":
    build()
