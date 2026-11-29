#!/usr/bin/env python3
"""Build the Assam Police Combo parts-of-speech bank (410 bilingual items)."""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "grammar", "parts-of-speech", "question-001.json")
SIDECAR = os.path.join(ROOT, "tools", "verification", "parts-of-speech.json")

# Reuse the curated DHS item pool and label/reason tables without running its writer.
src = open(os.path.join(ROOT, "tools", "gen-parts-of-speech.py"), encoding="utf-8").read()
head = src.split("existing = [q for q")[0]
ns = {}
exec(head, ns)
items = list(ns["items"])
POS = ns["POS"]
FAMILY = ns["FAMILY"]
REASON_EN = ns["REASON_EN"]
REASON_AS = ns["REASON_AS"]
POS_REASON_EN = ns["POS_REASON_EN"]
POS_REASON_AS = ns["POS_REASON_AS"]
options_for = ns["options_for"]
label_of = ns["label_of"]

# Small corrections to the source pool.
fixes = {
    ("We waited until the rain stopped.", "until"): ("We waited until noon.", "until"),
    ("poverty makes people helpless.", "poverty"): ("Poverty makes people helpless.", "poverty"),
    ("They searched nowhere.", "nowhere"): ("They went nowhere.", "nowhere"),
    ("Pacific is the largest ocean.", "Pacific"): ("The Pacific is the largest ocean.", "Pacific"),
}
fixed = []
for sentence, target, family, subtype in items:
    sentence, target = fixes.get((sentence, target), (sentence, target))
    fixed.append((sentence, target, family, subtype))
items = fixed

# Eight extra items so the deduplicated pool reaches 409 generated questions.
items += [
    ("The gardener watered the plants.", "gardener", "noun", "common_noun"),
    ("The committee met at noon.", "committee", "noun", "collective_noun"),
    ("She solved the puzzle quickly.", "quickly", "adverb", "manner_adverb"),
    ("The brave soldier fought well.", "brave", "adjective", "qualitative_adjective"),
    ("He will return tomorrow.", "tomorrow", "adverb", "time_adverb"),
    ("The cat slept under the table.", "under", "pos", "preposition"),
    ("The doctor examined the patient.", "doctor", "noun", "common_noun"),
    ("The jury listened carefully.", "carefully", "adverb", "manner_adverb"),
]

sample = json.load(open(OUT, encoding="utf-8"))[0]
sample["id"] = "parts-of-speech-001"

seen = set()
rows = []
for sentence, target, family, subtype in items:
    key = (re.sub(r"\s+", " ", sentence.strip().lower()), target.strip().lower())
    if key in seen:
        continue
    seen.add(key)
    rows.append((sentence, target, family, subtype))

assert len(rows) == 409, len(rows)

EN_LETTERS = ["A", "B", "C", "D"]


def make_options(family, subtype):
    picks, correct_en, correct_as = options_for(family, subtype)
    labels = [label_of(family, p) for p in picks]
    return labels, picks.index(subtype), correct_en, correct_as


def slot_for(i):
    # 409 generated slots: 102 each of 0/1/2 and 103 of 3; the sample adds one 0.
    if i < 408:
        return i % 4
    return 3


questions = [sample]
sidecar = [{"id": sample["id"], "kind": "sample", "family": "noun", "subtype": "common_noun",
            "sentence": "The teacher wrote on the blackboard.", "target": "teacher",
            "expected_en": sample["options"][sample["correct"]]["en"],
            "expected_as": sample["options"][sample["correct"]]["as"]}]
for i, (sentence, target, family, subtype) in enumerate(rows):
    labels, correct_local, correct_en, correct_as = make_options(family, subtype)
    slot = slot_for(i)
    ordered = labels[:]
    picked = ordered.pop(correct_local)
    ordered.insert(slot, picked)
    if family == "pos":
        reason_en = POS_REASON_EN[subtype]
        reason_as = POS_REASON_AS[subtype]
    else:
        reason_en = REASON_EN[subtype]
        reason_as = REASON_AS[subtype]
    qid = f"parts-of-speech-{i + 2:03d}"
    article = "an" if correct_en[0].lower() in "aeiou" else "a"
    questions.append({
        "id": qid,
        "q": {
            "en": f'In the sentence "{sentence}", identify the part of speech of the word "{target}".',
            "as": f'"{sentence}" বাক্যটোত "{target}" শব্দটোৰ শব্দভাগ চিনাক্ত কৰা।',
        },
        "options": [{"en": en, "as": as_} for en, as_ in ordered],
        "correct": slot,
        "explanation": {
            "en": f'"{target}" is {article} {correct_en.lower()} because {reason_en}.',
            "as": f'"{target}" এটা {correct_as}, কাৰণ {reason_as}।',
        },
    })
    sidecar.append({"id": qid, "kind": subtype, "family": family, "subtype": subtype,
                    "sentence": sentence, "target": target,
                    "expected_en": correct_en, "expected_as": correct_as})

assert len(questions) == 410, len(questions)
json.dump(questions, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(sidecar, open(SIDECAR, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

from collections import Counter
print("wrote", len(questions), "items")
print("key spread", Counter(q["correct"] for q in questions))
print("kinds", Counter(r[2] for r in rows))
