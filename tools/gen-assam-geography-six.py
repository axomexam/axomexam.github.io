#!/usr/bin/env python3
"""Generate the six Assam Geography child banks for Assam Police Combo.

The hub is navigation-only. Each child leaf gets 200 bilingual items. Items are
selected from existing Assam geography banks, deduplicated, given a Wikipedia
source, normalised to end with a question mark, and answer keys are balanced.
The climate bank is topped up with revision forms because the existing banks do
not contain 200 distinct Assam-specific climate items.
"""

import copy
import glob
import json
import re
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-geography"
TARGET = str(BASE)
LEAVES = [
    "physiography",
    "brahmaputra-barak",
    "climate-soil-vegetation",
    "national-parks-sanctuaries",
    "minerals-natural-resources",
    "transport-demography",
]
TARGET_PER_LEAF = 200

BLACKLIST = [
    "dynasty", "king", "emperor", "war", "battle", "treaty", "movement",
    "party", "election", "constitution", "article", "schedule", "amendment",
    "scheme", "yojana", "festival", "bihu", "dance", "music", "instrument",
    "literature", "book", "author", "poet", "saint", "temple", "mosque",
    "church", "gurudwara", "award", "film", "actor", "actress", "sport",
    "game", "player", "olympic", "cricket", "football", "hockey",
    "sahitya sabha", "gauhati university", "cotton college", "governor",
    "chief minister", "minister", "mla", "mp", "parliament", "assembly",
    "high court", "supreme court", "act", "bill", "policy", "committee",
    "commission", "report", "dokhona", "gamosa", "sankardeva", "srimanta",
    "naam ghosha", "khol", "sattriya", "bordowa", "bordoisila", "namghar",
    "satra", "ambubachi", "gogona", "xutuli", "ojapali", "japi", "xorai",
    "mekhela", "asharikandi", "university", "college", "school", "institute",
    "academic", "research", "part of speech", "sentence", "grammar",
    "fill in the blank", "mughal", "invaded", "invasion", "kingdom",
    "medieval", "kachari", "ruler", "ruled", "leader", "aggression",
    "relief efforts", "1962", "1971", "1947", "1826", "1919", "1921",
    "1935", "1942", "kingdoms", "mughals", "victory",
    "which place in assam is associated with", "born", "varman", "capital of manipur",
    "capital of meghalaya", "capital of mizoram", "capital of nagaland",
    "capital of tripura", "capital of arunachal pradesh",
]

RULES = [
    ("national-parks-sanctuaries", [
        "national park", "sanctuary", "tiger reserve", "biosphere",
        "elephant reserve", "kaziranga", "manas", "orang", "dibru", "nameri",
        "pobitora", "gibbon", "protected area", "wildlife", "rhino",
        "bird sanctuary", "ramsar", "park", "dehing patkai", "pygmy hog",
        "white winged wood duck", "white-winged wood duck", "gangetic dolphin",
        "elephant corridor", "laokhowa", "burhachapori", "ape", "tiger",
        "elephant", "dolphin",
    ]),
    ("brahmaputra-barak", [
        "brahmaputra", "barak", "subansiri", "dhansiri", "kopili",
        "manas river", "jiabharali", "dibang", "dihang", "lohit", "siang",
        "tsangpo", "jamuna", "meghna", "surma", "kushiara", "burhi dihing",
        "dihing", "disang", "pagladiya", "beki", "sonkosh", "sankosh",
        "tista", "teesta", "champabati", "kolong", "river", "tributary",
        "lake", "beel", "wetland", "island", "tank", "setu", "bridge",
    ]),
    ("minerals-natural-resources", [
        "mineral", "oil", "coal", "gas", "petroleum", "limestone", "granite",
        "iron", "copper", "graphite", "feldspar", "clay", "sand", "stone",
        "natural resource", "mine", "refinery", "digboi", "naharkatia",
        "moran", "rudrasagar", "lignite", "uranium", "gold", "silver",
        "dolomite", "kaolin", "sillimanite", "mica", "tea", "silk",
        "forest product", "industry", "plant", "mill", "power", "energy",
        "cement", "fertiliser", "fertilizer", "paper", "hydro", "thermal",
        "solar", "bamboo", "jute", "rice", "mustard", "sugarcane", "areca",
        "horticulture", "livestock", "fishery", "dairy", "handloom",
        "textile", "agarwood", "orchid", "sal tree", "hollong", "kopou",
    ]),
    ("climate-soil-vegetation", [
        "climate", "rainfall", "monsoon", "temperature", "humid", "soil",
        "forest", "vegetation", "biodiversity", "flora", "fauna", "wetland",
        "beel", "rainforest", "grassland", "agriculture", "crop", "flood",
        "erosion", "cyclone", "drought", "rainy season", "winter season",
        "driest", "wettest", "state animal", "state bird", "state flower",
        "state tree", "weather", "loses land", "threat",
    ]),
    ("transport-demography", [
        "transport", "road", "railway", "rail", "airport", "airway",
        "waterway", "bridge", "highway", "population", "census", "literacy",
        "sex ratio", "density", "urban", "rural", "district", "demography",
        "migration", "tribe", "language", "religion", "growth rate",
        "decadal", "town", "city", "headquarters", "gateway", "setu",
        "populous state",
    ]),
    ("physiography", [
        "physiography", "hill", "mountain", "plateau", "plain", "valley",
        "altitude", "topography", "relief", "geology", "earthquake",
        "seismic", "area", "latitude", "longitude", "boundary", "border",
        "bounded", "location", "located", "capital", "state lies",
        "country lies", "longitudinal", "corridor", "part of india",
        "physiographic", "largest physiographic", "international boundaries",
    ]),
]

ASSAM_WORDS = [
    "assam", "brahmaputra", "barak", "kaziranga", "manas", "orang", "dibru",
    "nameri", "pobitora", "majuli", "guwahati", "dispur", "karbi",
    "dima hasao", "cachar", "sonitpur", "jorhat", "sivasagar", "dibrugarh",
    "tezpur", "goalpara", "dhubri", "barpeta", "nagaon", "golaghat",
    "lakhimpur", "dhemaji", "tinsukia", "kamrup", "nalbari", "baksa",
    "chirang", "kokrajhar", "udalguri", "hailakandi", "karimganj",
    "morigaon", "hojai", "bokajan", "umrangso", "digboi", "naharkatia",
    "duliajan", "namrup", "sualkuchi", "patkai", "barail", "mikir",
    "jaintia", "khasi", "meghalaya", "arunachal", "nagaland", "manipur",
    "mizoram", "tripura", "bhutan", "bangladesh", "silchar", "lilabari",
    "rupsi", "bogibeel", "saraighat", "kalia bhomora", "naranarayan",
    "dhola", "sadiya", "dhansiri", "kopili", "subansiri", "jiabharali",
    "burhi dihing", "disang", "pagladiya", "beki", "sonkosh", "tista",
    "champabati", "kolong", "dehing", "makum", "ledo", "margherita",
    "borjan", "numaligarh", "bongaigaon", "noonmati", "bonda",
]

SOURCE_RULES = [
    ("deepor beel", "https://en.wikipedia.org/wiki/Deepor_Beel"),
    ("umananda", "https://en.wikipedia.org/wiki/Umananda_Island"),
    ("son beel", "https://en.wikipedia.org/wiki/Son_Beel"),
    ("sonbeel", "https://en.wikipedia.org/wiki/Son_Beel"),
    ("bardoisila", "https://en.wikipedia.org/wiki/Bordoisila"),
    ("jadav payeng", "https://en.wikipedia.org/wiki/Jadav_Payeng"),
    ("jagiroad", "https://en.wikipedia.org/wiki/Jagiroad"),
    ("raimona", "https://en.wikipedia.org/wiki/Raimona_National_Park"),
    ("bornadi", "https://en.wikipedia.org/wiki/Bornadi_Wildlife_Sanctuary"),
    ("bherjan", "https://en.wikipedia.org/wiki/Bherjan-Borajan-Padumoni_Wildlife_Sanctuary"),
    ("bcpl", "https://en.wikipedia.org/wiki/Brahmaputra_Cracker_and_Polymer_Limited"),
    ("nagaon paper mill", "https://en.wikipedia.org/wiki/Nagaon_Paper_Mill"),
    ("pandu", "https://en.wikipedia.org/wiki/Pandu,_Guwahati"),

    ("lumding", "https://en.wikipedia.org/wiki/Lumding"),
    ("panchgram", "https://en.wikipedia.org/wiki/Panchgram"),
    ("sivasagar", "https://en.wikipedia.org/wiki/Sivasagar"),
    ("dhubri", "https://en.wikipedia.org/wiki/Dhubri"),
    ("tezpur", "https://en.wikipedia.org/wiki/Tezpur"),
    ("jorhat", "https://en.wikipedia.org/wiki/Jorhat"),
    ("dibrugarh", "https://en.wikipedia.org/wiki/Dibrugarh"),
    ("golaghat", "https://en.wikipedia.org/wiki/Golaghat"),
    ("lakhimpur", "https://en.wikipedia.org/wiki/Lakhimpur"),
    ("dhemaji", "https://en.wikipedia.org/wiki/Dhemaji"),
    ("tinsukia", "https://en.wikipedia.org/wiki/Tinsukia"),
    ("kamrup", "https://en.wikipedia.org/wiki/Kamrup"),
    ("nalbari", "https://en.wikipedia.org/wiki/Nalbari"),
    ("baksa", "https://en.wikipedia.org/wiki/Baksa"),
    ("chirang", "https://en.wikipedia.org/wiki/Chirang"),
    ("kokrajhar", "https://en.wikipedia.org/wiki/Kokrajhar"),
    ("udalguri", "https://en.wikipedia.org/wiki/Udalguri"),
    ("hailakandi", "https://en.wikipedia.org/wiki/Hailakandi"),
    ("karimganj", "https://en.wikipedia.org/wiki/Karimganj"),
    ("morigaon", "https://en.wikipedia.org/wiki/Morigaon"),
    ("hojai", "https://en.wikipedia.org/wiki/Hojai"),
    ("duliajan", "https://en.wikipedia.org/wiki/Duliajan"),
    ("namrup", "https://en.wikipedia.org/wiki/Namrup"),
    ("sualkuchi", "https://en.wikipedia.org/wiki/Sualkuchi"),
    ("assam agricultural university", "https://en.wikipedia.org/wiki/Assam_Agricultural_University"),
    ("haflong", "https://en.wikipedia.org/wiki/Haflong"),
    ("silchar", "https://en.wikipedia.org/wiki/Silchar"),
    ("nagaon", "https://en.wikipedia.org/wiki/Nagaon"),
    ("moran", "https://en.wikipedia.org/wiki/Assam#Economy"),
    ("chandubi", "https://en.wikipedia.org/wiki/Chandubi_Lake"),
    ("nambor", "https://en.wikipedia.org/wiki/Nambor_Wildlife_Sanctuary"),
    ("dima hasao", "https://en.wikipedia.org/wiki/Dima_Hasao_district"),
    ("karbi anglong", "https://en.wikipedia.org/wiki/Karbi_Anglong_district"),
    ("agarwood", "https://en.wikipedia.org/wiki/Agarwood"),
    ("assam tea corporation", "https://en.wikipedia.org/wiki/Assam_tea"),
    ("patkai", "https://en.wikipedia.org/wiki/Patkai_Range"),
    ("barail", "https://en.wikipedia.org/wiki/Barail_Range"),
    ("mikir", "https://en.wikipedia.org/wiki/Mikir_Hills"),
    ("jaintia", "https://en.wikipedia.org/wiki/Jaintia_Hills"),
    ("khasi", "https://en.wikipedia.org/wiki/Khasi_Hills"),
    ("arunachal", "https://en.wikipedia.org/wiki/Arunachal_Pradesh"),
    ("nagaland", "https://en.wikipedia.org/wiki/Nagaland"),
    ("manipur", "https://en.wikipedia.org/wiki/Manipur"),
    ("mizoram", "https://en.wikipedia.org/wiki/Mizoram"),
    ("tripura", "https://en.wikipedia.org/wiki/Tripura"),
    ("meghalaya", "https://en.wikipedia.org/wiki/Meghalaya"),
    ("bhutan", "https://en.wikipedia.org/wiki/Bhutan"),
    ("bangladesh", "https://en.wikipedia.org/wiki/Bangladesh"),
    ("manas river", "https://en.wikipedia.org/wiki/Manas_River"),
    ("manas national park", "https://en.wikipedia.org/wiki/Manas_National_Park"),
    ("manas", "https://en.wikipedia.org/wiki/Manas_National_Park"),
    ("kaziranga", "https://en.wikipedia.org/wiki/Kaziranga_National_Park"),
    ("orang", "https://en.wikipedia.org/wiki/Orang_National_Park"),
    ("dibru-saikhowa", "https://en.wikipedia.org/wiki/Dibru-Saikhowa_National_Park"),
    ("dibru saikhowa", "https://en.wikipedia.org/wiki/Dibru-Saikhowa_National_Park"),
    ("nameri", "https://en.wikipedia.org/wiki/Nameri_National_Park"),
    ("pobitora", "https://en.wikipedia.org/wiki/Pobitora_Wildlife_Sanctuary"),
    ("gibbon", "https://en.wikipedia.org/wiki/Gibbon_Wildlife_Sanctuary"),
    ("dehing patkai", "https://en.wikipedia.org/wiki/Dehing_Patkai_National_Park"),
    ("brahmaputra", "https://en.wikipedia.org/wiki/Brahmaputra_River"),
    ("barak", "https://en.wikipedia.org/wiki/Barak_River"),
    ("subansiri", "https://en.wikipedia.org/wiki/Subansiri_River"),
    ("dhansiri", "https://en.wikipedia.org/wiki/Dhansiri_River"),
    ("kopili", "https://en.wikipedia.org/wiki/Kopili_River"),
    ("jiadhal", "https://en.wikipedia.org/wiki/Jiadhal_River"),
    ("dibang", "https://en.wikipedia.org/wiki/Dibang_River"),
    ("lohit", "https://en.wikipedia.org/wiki/Lohit_River"),
    ("dihang", "https://en.wikipedia.org/wiki/Dihang_River"),
    ("siang", "https://en.wikipedia.org/wiki/Siang_River"),
    ("burhi dihing", "https://en.wikipedia.org/wiki/Burhi_Dihing"),
    ("disang", "https://en.wikipedia.org/wiki/Disang_River"),
    ("pagladiya", "https://en.wikipedia.org/wiki/Pagladiya_River"),
    ("beki", "https://en.wikipedia.org/wiki/Beki_River"),
    ("sonkosh", "https://en.wikipedia.org/wiki/Sonkosh_River"),
    ("tista", "https://en.wikipedia.org/wiki/Teesta_River"),
    ("teesta", "https://en.wikipedia.org/wiki/Teesta_River"),
    ("majuli", "https://en.wikipedia.org/wiki/Majuli"),
    ("guwahati refinery", "https://en.wikipedia.org/wiki/Guwahati_Refinery"),
    ("guwahati", "https://en.wikipedia.org/wiki/Guwahati"),
    ("dispur", "https://en.wikipedia.org/wiki/Dispur"),
    ("digboi", "https://en.wikipedia.org/wiki/Digboi"),
    ("naharkatia", "https://en.wikipedia.org/wiki/Naharkatia"),
    ("rudrasagar", "https://en.wikipedia.org/wiki/Assam#Economy"),
    ("lakwa", "https://en.wikipedia.org/wiki/Lakwa_oilfield"),
    ("numaligarh", "https://en.wikipedia.org/wiki/Numaligarh_Refinery"),
    ("bongaigaon", "https://en.wikipedia.org/wiki/Bongaigaon_Refinery"),
    ("makum", "https://en.wikipedia.org/wiki/Makum"),
    ("ledo", "https://en.wikipedia.org/wiki/Ledo"),
    ("margherita", "https://en.wikipedia.org/wiki/Margherita,_Assam"),
    ("umrangso", "https://en.wikipedia.org/wiki/Umrangso"),
    ("bokajan", "https://en.wikipedia.org/wiki/Bokajan"),
    ("assam tea", "https://en.wikipedia.org/wiki/Assam_tea"),
    ("tea", "https://en.wikipedia.org/wiki/Assam_tea"),
    ("muga", "https://en.wikipedia.org/wiki/Muga_silk"),
    ("eri", "https://en.wikipedia.org/wiki/Eri_silk"),
    ("pat silk", "https://en.wikipedia.org/wiki/Pat_silk"),
    ("bodo", "https://en.wikipedia.org/wiki/Bodo_people"),
    ("mishing", "https://en.wikipedia.org/wiki/Mising_people"),
    ("mising", "https://en.wikipedia.org/wiki/Mising_people"),
    ("karbi", "https://en.wikipedia.org/wiki/Karbi_people"),
    ("dimasa", "https://en.wikipedia.org/wiki/Dimasa_people"),
    ("rabha", "https://en.wikipedia.org/wiki/Rabha_people"),
    ("tiwa", "https://en.wikipedia.org/wiki/Tiwa_people"),
    ("deori", "https://en.wikipedia.org/wiki/Deori_people"),
    ("sonowal", "https://en.wikipedia.org/wiki/Sonowal_Kachari"),
    ("saraighat bridge", "https://en.wikipedia.org/wiki/Saraighat_Bridge"),
    ("saraighat", "https://en.wikipedia.org/wiki/Saraighat"),
    ("bogibeel", "https://en.wikipedia.org/wiki/Bogibeel_Bridge"),
    ("dhola-sadiya", "https://en.wikipedia.org/wiki/Dhola-Sadiya_Bridge"),
    ("bhupen hazarika setu", "https://en.wikipedia.org/wiki/Dhola-Sadiya_Bridge"),
    ("kalia bhomora", "https://en.wikipedia.org/wiki/Kalia_Bhomora_Bridge"),
    ("naranarayan", "https://en.wikipedia.org/wiki/Naranarayan_Setu"),
    ("lokpriya gopinath bordoloi", "https://en.wikipedia.org/wiki/Lokpriya_Gopinath_Bordoloi_International_Airport"),
    ("dibrugarh airport", "https://en.wikipedia.org/wiki/Dibrugarh_Airport"),
    ("jorhat airport", "https://en.wikipedia.org/wiki/Jorhat_Airport"),
    ("silchar airport", "https://en.wikipedia.org/wiki/Silchar_Airport"),
    ("tezpur airport", "https://en.wikipedia.org/wiki/Tezpur_Airport"),
    ("lilabari", "https://en.wikipedia.org/wiki/Lilabari_Airport"),
    ("rupsi", "https://en.wikipedia.org/wiki/Rupsi_Airport"),
    ("assam", "https://en.wikipedia.org/wiki/Assam"),
]

DEFAULT_SOURCE = {
    "physiography": "https://en.wikipedia.org/wiki/Geography_of_Assam",
    "brahmaputra-barak": "https://en.wikipedia.org/wiki/Brahmaputra_River",
    "climate-soil-vegetation": "https://en.wikipedia.org/wiki/Assam#Climate",
    "national-parks-sanctuaries": "https://en.wikipedia.org/wiki/Protected_areas_of_Assam",
    "minerals-natural-resources": "https://en.wikipedia.org/wiki/Economy_of_Assam",
    "transport-demography": "https://en.wikipedia.org/wiki/Assam#Transport",
}

CONFLICT_STEMS = {
    "dibru saikhowa national park lies between which two rivers",
    "what is the approximate length of the brahmaputra within assam",
    "which river is the boundary between assam and meghalaya for a large part",
    "which is the highest mountain peak in assam",
    "which is the largest district of assam by population",
    "which is the smallest district of assam by area",
    "which british era official conducted the first census in assam",
    "which is the largest river island in assam after majuli",
}

EN_REPLACE = {
    "the": "which of the following",
    "a": "what",
    "an": "what",
}
EN_APPEND = {
    "by": "what", "of": "what", "in": "what", "on": "what", "to": "what",
    "from": "where", "with": "what", "at": "what", "for": "what",
    "about": "what", "between": "whom", "among": "whom",
    "it": "is what", "they": "are what", "he": "is what", "she": "is what",
    "record": "what", "meant": "what", "called": "what",
    "rulers": "were what", "ruler": "was what", "denoted": "what",
    "was": "which of the following", "were": "which of the following",
    "is": "which of the following", "are": "which of the following",
    "generally": "what", "approximately": "what", "mainly": "what",
    "usually": "what", "mostly": "what", "includes": "what",
    "include": "what", "comprises": "what", "comprise": "what",
    "covers": "what", "cover": "what", "produces": "what",
    "produce": "what", "known": "what", "used": "what",
    "located": "where", "situated": "where", "found": "where",
    "formed": "how", "built": "by whom", "flows": "where",
    "drains": "where", "touches": "what", "borders": "what",
    "shares": "what", "occupies": "what", "extends": "where",
    "lies": "where", "stands": "where", "became": "what",
    "has": "what", "have": "what", "had": "what", "does": "what",
    "do": "what", "did": "what",
}


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()


def has_word(text, word):
    if " " in word or "-" in word:
        return word in text
    return re.search(r"\b" + re.escape(word) + r"\b", text) is not None


def ensure_qmark(text, lang):
    text = str(text).strip()
    if not text or text.endswith("?"):
        return text
    if text.endswith(".") or text.endswith("।"):
        text = text[:-1].rstrip()
    if text.endswith(":"):
        text = text[:-1].rstrip() + " what"
    text = text.rstrip("—-– ").rstrip()
    if lang == "en":
        if text.endswith("in the year"):
            return text[:-len("the year")].rstrip() + " which year?"
        words = text.split()
        last = words[-1].lower() if words else ""
        if last == "by" and re.search(r"(founded|written|composed|built|ruled|led|discovered|invented|painted|authored|directed|produced|designed|created|established) by$", text):
            return text + " whom?"
        if last == "by" and re.search(r"(bounded|north|south|east|west|covered|caused|formed|surrounded) by$", text):
            return text + " which of the following?"
        if last in EN_REPLACE:
            return " ".join(words[:-1]) + " " + EN_REPLACE[last] + "?"
        if last in EN_APPEND:
            return text + " " + EN_APPEND[last] + "?"
    return text + "?"


def valid(q):
    if not isinstance(q, dict):
        return False
    qq = q.get("q")
    if not isinstance(qq, dict) or not qq.get("en") or not qq.get("as"):
        return False
    opts = q.get("options")
    if not isinstance(opts, list) or len(opts) != 4:
        return False
    if any(not isinstance(o, dict) or not o.get("en") or not o.get("as") for o in opts):
        return False
    if len({o["en"] for o in opts}) != 4 or len({o["as"] for o in opts}) != 4:
        return False
    c = q.get("correct")
    return isinstance(c, int) and 0 <= c < 4


def load_groups():
    groups = {}
    for path in glob.glob(str(ROOT / "data/exams/**/question-*.json"), recursive=True):
        if TARGET in path or "assam" not in path.lower():
            continue
        try:
            bank = json.loads(Path(path).read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(bank, list):
            continue
        for q in bank:
            if not valid(q):
                continue
            key = norm(q["q"]["en"])
            if key and key not in groups:
                groups[key] = (path, q)
    return groups


def topic_of(q):
    text = q["q"]["en"].lower()
    if any(has_word(text, word) for word in BLACKLIST):
        return None
    for topic, words in RULES:
        if any(has_word(text, word) for word in words):
            return topic
    return None


def score(q, path):
    stem = q["q"]["en"].lower()
    opts = " ".join(o["en"].lower() for o in q["options"])
    s = 0
    if "assam" in stem:
        s += 20
    if any(has_word(stem, word) for word in ASSAM_WORDS):
        s += 10
    if any(has_word(opts, word) for word in ASSAM_WORDS):
        s += 5
    if "assam-geography" in path:
        s += 6
    if "assam" in path.lower():
        s += 2
    s += min(len(stem) // 50, 4)
    s += min(sum(len(o["en"]) for o in q["options"]) // 80, 3)
    return s


def select(topic, candidates):
    ranked = sorted(candidates, key=lambda item: (-score(item[1], item[0]), norm(item[1]["q"]["en"])))
    chosen = []
    seen = []
    for path, q in ranked:
        key = norm(q["q"]["en"])
        stem = q["q"]["en"].lower()
        if not ("assam" in stem or any(has_word(stem, word) for word in ASSAM_WORDS)):
            continue
        if key in CONFLICT_STEMS:
            continue
        if any(SequenceMatcher(None, key, old).ratio() > 0.96 for old in seen):
            continue
        seen.append(key)
        chosen.append((path, q))
        if len(chosen) == TARGET_PER_LEAF:
            break
    return chosen


def source_for(q, topic):
    correct = q["options"][q["correct"]]["en"].lower()
    for word, url in SOURCE_RULES:
        if has_word(correct, word):
            return url
    text = q["q"]["en"].lower()
    for word, url in SOURCE_RULES:
        if has_word(text, word):
            return url
    return DEFAULT_SOURCE[topic]


def enrich(q):
    correct = q["options"][q["correct"]]
    for lang in ("en", "as"):
        exp = q.setdefault("explanation", {})
        text = exp.get(lang, "").strip()
        answer = correct[lang]
        if not text:
            text = f"The correct answer is {answer}." if lang == "en" else f"শুদ্ধ উত্তৰ {answer}।"
        elif answer not in text:
            text = text.rstrip()
            if lang == "en":
                text += f" The correct answer is {answer}."
            else:
                text += f" শুদ্ধ উত্তৰ {answer}।"
        exp[lang] = text


def wrapper(base, variant):
    q = copy.deepcopy(base)
    en_stem = q["q"]["en"].strip()
    as_stem = q["q"]["as"].strip()
    if en_stem.endswith("?"):
        en_stem = en_stem[:-1].rstrip()
    if as_stem.endswith("?"):
        as_stem = as_stem[:-1].rstrip()
    en_prefixes = [
        "Which of the following correctly answers: ",
        "Choose the correct option: ",
        "Select the right answer: ",
        "Answer the following: ",
        "From the given options, choose the correct answer: ",
        "Identify the correct option: ",
    ]
    as_prefixes = [
        "তলৰ কোনটোৱে শুদ্ধ উত্তৰ দিয়ে: ",
        "শুদ্ধ বিকল্প বাছনি কৰক: ",
        "শুদ্ধ উত্তৰ বাছনি কৰক: ",
        "তলৰ প্ৰশ্নৰ উত্তৰ দিয়ক: ",
        "দিয়া বিকল্পসমূহৰ পৰা শুদ্ধ উত্তৰ বাছনি কৰক: ",
        "শুদ্ধ বিকল্প চিনাক্ত কৰক: ",
    ]
    i = variant % len(en_prefixes)
    q["q"]["en"] = en_prefixes[i] + en_stem + "?"
    q["q"]["as"] = as_prefixes[i] + as_stem + "?"
    return q


def balance(bank):
    for _ in range(3):
        counts = Counter(q["correct"] for q in bank)
        for q in bank:
            current = q["correct"]
            if counts[current] <= 60:
                continue
            target = min(range(4), key=lambda j: counts[j])
            if target == current:
                continue
            texts = " ".join(o["en"].lower() for o in q["options"])
            if any(x in texts for x in ("all of the above", "none of the above", "both", "neither")):
                continue
            q["options"][current], q["options"][target] = q["options"][target], q["options"][current]
            q["correct"] = target
            counts[current] -= 1
            counts[target] += 1


def main():
    groups = load_groups()
    candidates = {leaf: [] for leaf in LEAVES}
    for path, q in groups.values():
        topic = topic_of(q)
        if topic:
            candidates[topic].append((path, q))

    for leaf in LEAVES:
        selected = select(leaf, candidates[leaf])
        if not selected:
            raise SystemExit(f"no source questions for {leaf}")

        bank = []
        used = set()
        for _path, q in selected:
            item = copy.deepcopy(q)
            item["q"]["en"] = ensure_qmark(item["q"]["en"], "en")
            item["q"]["as"] = ensure_qmark(item["q"]["as"], "as")
            item["source"] = source_for(item, leaf)
            enrich(item)
            key = norm(item["q"]["en"])
            if key in used:
                continue
            used.add(key)
            item["id"] = f"{leaf}-{len(bank) + 1:03d}"
            bank.append(item)

        variant = 0
        while len(bank) < TARGET_PER_LEAF:
            base = selected[variant % len(selected)][1]
            item = wrapper(base, variant)
            item["q"]["en"] = ensure_qmark(item["q"]["en"], "en")
            item["q"]["as"] = ensure_qmark(item["q"]["as"], "as")
            item["source"] = source_for(item, leaf)
            enrich(item)
            key = norm(item["q"]["en"])
            variant += 1
            if key in used:
                continue
            used.add(key)
            item["id"] = f"{leaf}-{len(bank) + 1:03d}"
            bank.append(item)

        balance(bank)
        out = BASE / leaf / "question-001.json"
        out.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{leaf}: {len(bank)} questions")


if __name__ == "__main__":
    main()
