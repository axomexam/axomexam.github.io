#!/usr/bin/env python3
"""Build 150-item vocabulary banks for the Assam Police Combo book."""

import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "vocabulary")
TOOLS = os.path.join(ROOT, "tools")

LEAVES = ["spelling-correction", "synonyms-antonyms", "idioms-phrases", "one-word-substitution"]


def load_ns(name, marker):
    path = os.path.join(TOOLS, name)
    src = open(path, encoding="utf-8").read().split(marker)[0]
    ns = {}
    exec(src, ns)
    return ns


def dedupe(rows, key):
    seen, out = set(), []
    for r in rows:
        k = norm(key(r))
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def pick(rows, n):
    step = len(rows) / n
    out, used = [], set()
    for i in range(n):
        j = int(i * step)
        while j in used:
            j += 1
        if j >= len(rows):
            j = next(k for k in range(len(rows)) if k not in used)
        used.add(j)
        out.append(rows[j])
    return out


def strip_key(text, pattern):
    prev = None
    while prev != text:
        prev = text
        text = re.sub(pattern, "", text).strip()
    return text


def clean_exp(text):
    text = re.sub(r"[^.!?।]*\boption\s*[A-D]\b[^.!?।]*[.!?।]?", "", text, flags=re.I)
    text = re.sub(r"[^.!?।]*বিকল্প\s*[A-D][^.!?।]*[।.!?]?", "", text)
    return re.sub(r"\s+", " ", text).strip()


def slots_for(lef):
    rng = random.Random(lef)
    arr = [0] * 38 + [1] * 36 + [2] * 38 + [3] * 37
    rng.shuffle(arr)
    return arr


def norm(s):
    return re.sub(r"[^a-z0-9\u0980-\u09ff]+", "", str(s).lower())


NOUNS = [
    "table", "river", "pencil", "window", "garden", "bicycle", "mountain",
    "kitchen", "umbrella", "telephone", "basket", "carpet", "bridge",
    "forest", "bottle", "chair", "road", "village", "engine", "island",
]

IDIOM_GROUPS = [
    {"Speak plainly", "Say plainly"},
    {"At the last moment", "Just in time"},
    {"With barely enough money", "Live with little money"},
    {"Hear a rumour of", "Learn by gossip"},
    {"Start a conversation", "Start an activity"},
    {"Imitate someone", "Do the same"},
    {"Die", "Die while working"},
    {"A troublesome situation", "In a difficult situation"},
    {"Give orders firmly", "Act firmly"},
    {"Honest and open", "Honest and just"},
    {"A cause of quarrel", "A subject of dispute"},
    {"Fail to impress", "Make a poor impression"},
    {"A false discovery", "A troublesome situation"},
]

ONE_CONFLICT = {
    "flock": {"herd"}, "herd": {"flock"},
    "geographer": {"geologist"}, "geologist": {"geographer", "seismologist"},
    "seismologist": {"geologist"},
    "astronomer": {"cosmologist"}, "cosmologist": {"astronomer"},
    "archaeologist": {"palaeontologist"}, "palaeontologist": {"archaeologist"},
    "pharmacist": {"chemist"}, "chemist": {"pharmacist"},
    "optician": {"oculist"}, "oculist": {"optician"},
    "vegetarian": {"vegan"}, "vegan": {"vegetarian"},
    "swarm": {"colony"}, "colony": {"swarm"},
    "myth": {"legend", "fable"}, "legend": {"myth", "fable"}, "fable": {"myth", "legend"},
    "pride": {"pack"}, "pack": {"pride", "gang"}, "gang": {"pack"},
    "bank": {"vault"}, "vault": {"bank"},
}

SPELL_SKIP = {
    "laborious", "installment", "counsellor", "honourable",
    "favourite", "neighbour", "endeavour", "woollen",
    "guerrilla", "rhyme", "receive",
}

SYN_SKIP = {"forget", "ancient", "early", "peace", "proud", "regular", "tall", "brave", "popular", "fail"}
IDIOM_SKIP = {"a mare's nest"}


def spelling_rows():
    ns = load_ns("gen-vocab-spelling.py", 'append("spelling"')
    rows = [r for r in ns["rows"] if r["correct"][0] not in SPELL_SKIP]
    rows = dedupe(rows, lambda r: r["stem"])
    return pick(rows, 149)


def syn_ant_rows():
    ns = load_ns("gen-vocab-syn-ant.py", 'append("synonyms"')
    table = []
    for w, s, a in ns["ROWS"]:
        if w in SYN_SKIP:
            continue
        if w == "skillful":
            w = "skilful"
        if a == "criticize":
            a = "criticise"
        table.append((w, s, a))
    syn_rows = []
    ant_rows = []
    for i, (w, s, a) in enumerate(table):
        for kind, correct, exp in (
            ("syn", s, f"'{w}' means '{s}'."),
            ("ant", a, f"'{w}' is opposite in meaning to '{a}'."),
        ):
            ds = []
            for k in range(3):
                cand = NOUNS[(i * 3 + k * 7 + (0 if kind == "syn" else 5)) % len(NOUNS)]
                if cand not in ds:
                    ds.append(cand)
            if kind == "syn":
                syn_rows.append({
                    "stem": f"Choose the word closest in meaning to '{w}'.",
                    "stem_as": f"'{w}' শব্দৰ সমাৰ্থক শব্দ বাছনি কৰা।",
                    "correct": (s, s),
                    "dists": [(d, d) for d in ds],
                    "exp_en": exp,
                    "exp_as": f"'{w}' ৰ অৰ্থ '{s}'।",
                })
            else:
                ant_rows.append({
                    "stem": f"Choose the word opposite in meaning to '{w}'.",
                    "stem_as": f"'{w}' শব্দৰ বিপৰীত শব্দ বাছনি কৰা।",
                    "correct": (a, a),
                    "dists": [(d, d) for d in ds],
                    "exp_en": exp,
                    "exp_as": f"'{w}' ৰ বিপৰীত অৰ্থ '{a}'।",
                })
    return pick(dedupe(syn_rows, lambda r: r["stem"]), 75) + pick(dedupe(ant_rows, lambda r: r["stem"]), 74)


def idiom_rows():
    ns = load_ns("gen-vocab-idioms.py", 'append("idioms-phrases"')
    table = ns["ROWS"]
    meanings = [m for _, m in table]
    rows = []
    for i, (idiom, meaning) in enumerate(table):
        if norm(idiom) in {norm(x) for x in IDIOM_SKIP} or norm(idiom) == norm("to let the cat out of the bag"):
            continue
        blocked = {meaning}
        for g in IDIOM_GROUPS:
            if meaning in g:
                blocked |= g
        others = [m for m in meanings if m not in blocked]
        ds = []
        for k in range(3):
            cand = others[(i * 7 + k * 13) % len(others)]
            if cand not in ds:
                ds.append(cand)
        if len(ds) < 3:
            continue
        rows.append({
            "stem": f"What is the meaning of the idiom '{idiom}'?",
            "stem_as": f"'{idiom}' idiom ৰ অৰ্থ কি?",
            "correct": (meaning, meaning),
            "dists": [(d, d) for d in ds],
            "exp_en": f"The idiom '{idiom}' means: {meaning}.",
            "exp_as": f"'{idiom}' idiom ৰ অৰ্থ: {meaning}।",
        })
    return pick(dedupe(rows, lambda r: r["stem"]), 149)


def oneword_rows():
    ns = load_ns("gen-vocab-oneword.py", 'append("one-word-substitution"')
    table = [r for r in ns["ROWS"] if r[1] not in {"garment factory", "tea factory"}]
    words = [w for _, w in table]
    rows = []
    for i, (phrase, word) in enumerate(table):
        if norm(phrase) == norm("a person who writes books"):
            continue
        blocked = {word} | ONE_CONFLICT.get(word, set())
        others = [w for w in words if w not in blocked]
        ds = []
        for k in range(3):
            cand = others[(i * 7 + k * 13) % len(others)]
            if cand not in ds:
                ds.append(cand)
        if len(ds) < 3:
            continue
        rows.append({
            "stem": f"Choose the one word for: {phrase}.",
            "stem_as": f"এটা শব্দত প্ৰকাশ কৰা: {phrase}।",
            "correct": (word, word),
            "dists": [(d, d) for d in ds],
            "exp_en": f"'{phrase}' is expressed by the word '{word}'.",
            "exp_as": f"'{phrase}' ৰ বাবে '{word}' শব্দ ব্যৱহাৰ হয়।",
        })
    return pick(dedupe(rows, lambda r: r["stem"]), 149)


BUILDERS = {
    "spelling-correction": spelling_rows,
    "synonyms-antonyms": syn_ant_rows,
    "idioms-phrases": idiom_rows,
    "one-word-substitution": oneword_rows,
}


def main():
    for leaf in LEAVES:
        path = os.path.join(DATA, leaf, "question-001.json")
        sample = json.load(open(path, encoding="utf-8"))[0]
        sample["id"] = f"{leaf}-001"
        sample["explanation"]["en"] = clean_exp(strip_key(sample["explanation"]["en"], r'\s*The correct answer is "[^"]*"\.\s*$'))
        sample["explanation"]["as"] = clean_exp(strip_key(sample["explanation"]["as"], r'\s*শুদ্ধ উত্তৰ "[^"]*"।\s*$'))
        sample["explanation"]["en"] = sample["explanation"]["en"].rstrip() + f' The correct answer is "{sample["options"][sample["correct"]]["en"]}".'
        sample["explanation"]["as"] = sample["explanation"]["as"].rstrip() + f' শুদ্ধ উত্তৰ "{sample["options"][sample["correct"]]["as"]}"।'
        rows = BUILDERS[leaf]()
        slots = slots_for(leaf)
        bank = [sample]
        seen = {norm(sample["q"]["en"])}
        for i, r in enumerate(rows):
            if norm(r["stem"]) in seen:
                continue
            seen.add(norm(r["stem"]))
            slot = slots[i]
            opts = [r["correct"]] + list(r["dists"])
            correct = opts.pop(0)
            opts.insert(slot, correct)
            bank.append({
                "id": f"{leaf}-{len(bank)+1:03d}",
                "q": {"en": r["stem"], "as": r["stem_as"]},
                "options": [{"en": e, "as": a} for e, a in opts],
                "correct": slot,
                "explanation": {
                    "en": clean_exp(r["exp_en"]).rstrip() + f' The correct answer is "{correct[0]}".',
                    "as": clean_exp(r["exp_as"]).rstrip() + f' শুদ্ধ উত্তৰ "{correct[1]}"।',
                },
            })
        assert len(bank) == 150, (leaf, len(bank))
        json.dump(bank, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(leaf, len(bank))


if __name__ == "__main__":
    main()
