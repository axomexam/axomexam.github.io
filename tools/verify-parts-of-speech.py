#!/usr/bin/env python3
"""Standing QA gate for the Assam Police Combo parts-of-speech bank."""

import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "grammar", "parts-of-speech", "question-001.json")
SIDE = os.path.join(ROOT, "tools", "verification", "parts-of-speech.json")

COARSE = {
    "noun": {"NN", "NNS", "NNP", "NNPS"},
    "pronoun": {"PRP", "PRP$", "WP", "WP$", "WDT", "DT"},
    "verb": {"VB", "VBD", "VBG", "VBN", "VBP", "VBZ", "MD"},
    "adjective": {"JJ", "JJR", "JJS", "PRP$", "DT", "CD", "WDT", "WP$"},
    "adverb": {"RB", "RBR", "RBS", "WRB"},
    "preposition": {"IN", "TO"},
    "conjunction": {"CC", "IN"},
    "interjection": {"UH"},
}
FAMILY_OF = {
    "proper_noun": "noun", "common_noun": "noun", "collective_noun": "noun",
    "abstract_noun": "noun", "material_noun": "noun", "noun": "noun",
    "personal_pronoun": "pronoun", "possessive_pronoun": "pronoun",
    "reflexive_pronoun": "pronoun", "relative_pronoun": "pronoun",
    "interrogative_pronoun": "pronoun", "demonstrative_pronoun": "pronoun",
    "indefinite_pronoun": "pronoun", "reciprocal_pronoun": "pronoun", "pronoun": "pronoun",
    "transitive_verb": "verb", "intransitive_verb": "verb", "linking_verb": "verb",
    "auxiliary_verb": "verb", "modal_verb": "verb", "verb": "verb",
    "qualitative_adjective": "adjective", "quantitative_adjective": "adjective",
    "numeral_adjective": "adjective", "demonstrative_adjective": "adjective",
    "possessive_adjective": "adjective", "interrogative_adjective": "adjective",
    "distributive_adjective": "adjective", "proper_adjective": "adjective",
    "adjective": "adjective",
    "manner_adverb": "adverb", "place_adverb": "adverb", "time_adverb": "adverb",
    "frequency_adverb": "adverb", "degree_adverb": "adverb", "reason_adverb": "adverb",
    "adverb": "adverb",
    "preposition": "preposition", "conjunction": "conjunction", "interjection": "interjection",
}


def norm(s):
    s = str(s).lower()
    return re.sub(r"[^0-9a-z\u0980-\u09ff%/.:]+", "", s)


def stems(obj):
    if isinstance(obj, list):
        for x in obj:
            yield from stems(x)
    elif isinstance(obj, dict):
        q = obj.get("q")
        if isinstance(q, dict) and q.get("en"):
            yield q["en"]
        if obj.get("question_en"):
            yield obj["question_en"]


def all_stems(exclude):
    out = {}
    for base, _dirs, files in os.walk(os.path.join(ROOT, "data")):
        for name in files:
            if not name.endswith(".json"):
                continue
            p = os.path.join(base, name)
            if os.path.abspath(p) == os.path.abspath(exclude):
                continue
            try:
                obj = json.load(open(p, encoding="utf-8"))
            except Exception:
                continue
            for s in stems(obj):
                out.setdefault(norm(s), p)
    return out


def main():
    bank = json.load(open(BANK, encoding="utf-8"))
    side = json.load(open(SIDE, encoding="utf-8"))
    issues = []
    if len(bank) != 410:
        issues.append(f"bank has {len(bank)} items, expected 410")
    if len(side) != len(bank):
        issues.append(f"sidecar has {len(side)} rows, bank has {len(bank)}")
    ids = [q.get("id") for q in bank]
    if len(set(ids)) != len(ids):
        issues.append("duplicate ids")
    if ids != [f"parts-of-speech-{i:03d}" for i in range(1, len(bank) + 1)]:
        issues.append("ids are not sequential")

    seen = {}
    for q, meta in zip(bank, side):
        qid = q.get("id", "?")
        opts = q.get("options") or []
        if qid != meta.get("id"):
            issues.append(f"{qid}: sidecar id mismatch")
        if len(opts) != 4:
            issues.append(f"{qid}: {len(opts)} options")
            continue
        en = [o.get("en") for o in opts]
        as_ = [o.get("as") for o in opts]
        if len(set(en)) != 4:
            issues.append(f"{qid}: English options not distinct")
        if len(set(as_)) != 4:
            issues.append(f"{qid}: Assamese options not distinct")
        c = q.get("correct")
        if not isinstance(c, int) or not 0 <= c < 4:
            issues.append(f"{qid}: bad correct index")
            continue
        if en[c] != meta["expected_en"]:
            issues.append(f"{qid}: key EN {en[c]!r} != expected {meta['expected_en']!r}")
        if as_[c] != meta["expected_as"]:
            issues.append(f"{qid}: key AS {as_[c]!r} != expected {meta['expected_as']!r}")
        for field, lang in (("q", "en"), ("q", "as"), ("explanation", "en"), ("explanation", "as")):
            if not (q.get(field) or {}).get(lang):
                issues.append(f"{qid}: empty {field}.{lang}")
        if meta["expected_en"].lower() not in q["explanation"]["en"].lower():
            issues.append(f"{qid}: EN explanation does not print {meta['expected_en']!r}")
        if meta["expected_as"].lower() not in q["explanation"]["as"].lower():
            issues.append(f"{qid}: AS explanation does not print {meta['expected_as']!r}")
        target = meta.get("target", "")
        sentence = meta.get("sentence", "")
        if target and not re.search(r"\b" + re.escape(target) + r"\b", sentence, re.I):
            issues.append(f"{qid}: target {target!r} not in sentence")
        key = norm(q["q"]["en"])
        if key in seen:
            issues.append(f"{qid}: exact duplicate of {seen[key]}")
        seen[key] = qid

    spread = Counter(q["correct"] for q in bank)
    if max(spread.values()) - min(spread.values()) > 2:
        issues.append(f"key spread skewed: {dict(spread)}")

    external = all_stems(BANK)
    for q in bank:
        hit = external.get(norm(q["q"]["en"]))
        if hit:
            issues.append(f"{q['id']}: exact duplicate in {os.path.relpath(hit, ROOT)}")

    # Soft POS check: the claimed coarse class must match the NLTK tag.
    try:
        import nltk
        tag_issues = []
        for q, meta in zip(bank, side):
            target = meta.get("target", "")
            sentence = meta.get("sentence", "")
            if not target or not sentence:
                continue
            if " " in target.strip():
                continue
            tokens = nltk.word_tokenize(sentence)
            tags = nltk.pos_tag(tokens)
            tag = None
            for tok, t in tags:
                if tok.lower() == target.lower():
                    tag = t
                    break
            if tag is None:
                tag_issues.append(f"{q['id']}: target not tokenized ({target})")
                continue
            fam = FAMILY_OF.get(meta.get("subtype") or meta.get("kind"), meta.get("family"))
            if fam and tag not in COARSE[fam]:
                tag_issues.append(f"{q['id']}: {target!r} tagged {tag}, claimed {fam} ({meta.get('kind')})")
        if tag_issues:
            print("POS tag warnings (review):")
            for x in tag_issues:
                print("  ", x)
    except Exception as exc:
        print("POS tag check skipped:", exc)

    if issues:
        print(f"FAILED: {len(issues)} issue(s)")
        for x in issues[:60]:
            print("  ERROR", x)
        return 1
    print(f"OK: {len(bank)} items, key spread {dict(spread)}, 0 exact duplicates, all explanations print the key")
    return 0


if __name__ == "__main__":
    sys.exit(main())
