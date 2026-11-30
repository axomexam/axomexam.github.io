#!/usr/bin/env python3
"""Expand the three non-spelling vocabulary banks to 400+ items each."""

import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "vocabulary")
LEAVES = ["synonyms-antonyms", "idioms-phrases", "one-word-substitution"]

DONORS = {
    "synonyms-antonyms": [
        "data/exams/adre-grade-3/general-english/vocabulary/synonyms/question-001.json",
        "data/exams/adre-grade-3/general-english/vocabulary/antonyms/question-001.json",
        "data/exams/dhs-dme-technical/general-english/vocabulary/synonyms/question-001.json",
        "data/exams/dhs-dme-technical/general-english/vocabulary/antonyms/question-001.json",
        "data/exams/adre-grade-4/general-english/vocabulary/synonyms-antonyms/question-001.json",
        "data/exams/assam-police/general-english/vocabulary/synonyms-antonyms/question-001.json",
    ],
    "idioms-phrases": [
        "data/exams/adre-grade-3/general-english/vocabulary/idioms-phrases/question-001.json",
        "data/exams/dhs-dme-technical/general-english/vocabulary/idioms-phrases/question-001.json",
        "data/exams/adre-grade-4/general-english/vocabulary/idioms-phrases/question-001.json",
        "data/exams/assam-police/general-english/vocabulary/idioms-phrases/question-001.json",
    ],
    "one-word-substitution": [
        "data/exams/adre-grade-3/general-english/vocabulary/one-word-substitution/question-001.json",
        "data/exams/dhs-dme-technical/general-english/vocabulary/one-word-substitution/question-001.json",
        "data/exams/adre-grade-4/general-english/vocabulary/one-word-substitution/question-001.json",
        "data/exams/assam-police/general-english/vocabulary/one-word-substitution/question-001.json",
    ],
}

COUNTS = {"syn": 126, "ant": 125, "idioms": 251, "oneword": 251}


def norm(s):
    return re.sub(r"[^a-z0-9\u0980-\u09ff]+", "", str(s).lower())


def quoted(s):
    for a, b in (("'", "'"), ('"', '"'), ("‘", "’"), ("“", "”")):
        i, j = s.find(a), s.rfind(b)
        if i != -1 and j > i:
            return s[i + 1:j].strip().lower()
    return None


def syn_kind(stem):
    low = stem.lower()
    if "opposite" in low or "antonym" in low:
        return "ant"
    if "synonym" in low or "similar in meaning" in low or "closest in meaning" in low:
        return "syn"
    return None


def clean_exp(text):
    text = re.sub(r"[^.!?।]*\boption\s*[A-D]\b[^.!?।]*[.!?।]?", "", text, flags=re.I)
    text = re.sub(r"[^.!?।]*বিকল্প\s*[A-D][^.!?।]*[।.!?]?", "", text)
    return re.sub(r"\s+", " ", text).strip()


def strip_key(text):
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r'\s*The correct answer is "[^"]*"\.\s*$', "", text).strip()
        text = re.sub(r'\s*শুদ্ধ উত্তৰ "[^"]*"।\s*$', "", text).strip()
    return text


def valid(item):
    if not isinstance(item, dict):
        return False
    q = item.get("q", {})
    if not q.get("en") or not q.get("as"):
        return False
    opts = item.get("options", [])
    if len(opts) != 4 or not all(o.get("en") and o.get("as") for o in opts):
        return False
    if len({norm(o["en"]) for o in opts}) != 4:
        return False
    if len({o["as"].strip() for o in opts}) != 4:
        return False
    k = item.get("correct")
    if not isinstance(k, int) or not 0 <= k < 4:
        return False
    e = item.get("explanation", {})
    if not e.get("en") or not e.get("as"):
        return False
    if re.search(r"option\s*[A-D]|বিকল্প\s*[A-D]", e["en"] + e["as"], re.I):
        return False
    return True


def load_items(path):
    try:
        b = json.load(open(os.path.join(ROOT, path), encoding="utf-8"))
    except Exception:
        return []
    return b if isinstance(b, list) else []


def rekey(item, slot):
    opts = item["options"]
    k = item["correct"]
    correct = opts[k]
    others = [o for i, o in enumerate(opts) if i != k]
    out = others.copy()
    out.insert(slot, correct)
    return out


def build_item(leaf, item, slot):
    opts = rekey(item, slot)
    correct = opts[slot]
    exp = item["explanation"]
    en = clean_exp(strip_key(exp["en"])) + f' The correct answer is "{correct["en"]}".'
    as_ = clean_exp(strip_key(exp["as"])) + f' শুদ্ধ উত্তৰ "{correct["as"]}"।'
    return {
        "q": {"en": item["q"]["en"], "as": item["q"]["as"]},
        "options": [{"en": o["en"], "as": o["as"]} for o in opts],
        "correct": slot,
        "explanation": {"en": en, "as": as_},
    }


def current_keys(leaf, base):
    if leaf == "synonyms-antonyms":
        sets = {"syn": set(), "ant": set()}
        for q in base:
            k = syn_kind(q["q"]["en"])
            t = quoted(q["q"]["en"])
            if k and t:
                sets[k].add(norm(t))
        return sets
    if leaf == "idioms-phrases":
        return {norm(quoted(q["q"]["en"]) or q["q"]["en"]) for q in base}
    return {norm(q["options"][q["correct"]]["en"]) for q in base}


def donor_key(leaf, item):
    if leaf == "synonyms-antonyms":
        k = syn_kind(item["q"]["en"])
        t = quoted(item["q"]["en"])
        return (k, norm(t)) if k and t else None
    if leaf == "idioms-phrases":
        t = quoted(item["q"]["en"])
        return norm(t) if t else None
    return norm(item["options"][item["correct"]]["en"])


def collect(leaf, kind, n, used):
    out = []
    for path in DONORS[leaf]:
        for item in load_items(path):
            if not valid(item):
                continue
            if leaf == "synonyms-antonyms" and syn_kind(item["q"]["en"]) != kind:
                continue
            key = donor_key(leaf, item)
            if leaf == "synonyms-antonyms" and key:
                key = key[1]
            if not key or key in used:
                continue
            used.add(key)
            out.append(item)
            if len(out) == n:
                return out
    raise SystemExit(f"{leaf}/{kind}: only found {len(out)} of {n}")


def main():
    for leaf in LEAVES:
        path = os.path.join(DATA, leaf, "question-001.json")
        bank = json.load(open(path, encoding="utf-8"))[:150]
        used = current_keys(leaf, bank)
        if leaf == "synonyms-antonyms":
            picks = collect(leaf, "syn", COUNTS["syn"], used["syn"])
            picks += collect(leaf, "ant", COUNTS["ant"], used["ant"])
        elif leaf == "idioms-phrases":
            picks = collect(leaf, "idioms", COUNTS["idioms"], used)
        else:
            picks = collect(leaf, "oneword", COUNTS["oneword"], used)

        slots = [0] * 63 + [1] * 63 + [2] * 62 + [3] * 63
        random.Random("expand-" + leaf).shuffle(slots)
        for item, slot in zip(picks, slots):
            new = build_item(leaf, item, slot)
            new["id"] = f"{leaf}-{len(bank)+1:03d}"
            bank.append(new)
        assert len(bank) == 401, (leaf, len(bank))
        json.dump(bank, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(leaf, len(bank))


if __name__ == "__main__":
    main()
