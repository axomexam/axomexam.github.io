#!/usr/bin/env python3
"""Shared writer for the Assam Police Combo analytical-reasoning banks."""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "analytical-reasoning")
VERIFY = os.path.join(ROOT, "tools", "verification")
AS_DIGITS = str.maketrans("0123456789", "0123456789")


def as_num(x):
    return str(x).translate(AS_DIGITS)


def as_digits(text):
    return str(text).translate(AS_DIGITS)


def norm(s):
    return re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", str(s).lower()).strip()


def add(rows, q_en, q_as, correct, wrongs, exp_en, exp_as, kind, args, source):
    options = [str(correct)] + [str(w) for w in wrongs]
    if len(options) != 4 or len({norm(x) for x in options}) != 4:
        raise ValueError(f"bad options for {kind}: {options}")
    key = len(rows) % 4
    picked = options.pop(0)
    options.insert(key, picked)
    rows.append({
        "q": {"en": q_en, "as": as_digits(q_as)},
        "options": [{"en": o, "as": as_num(o)} for o in options],
        "correct": key,
        "explanation": {"en": exp_en, "as": as_digits(exp_as)},
        "source": source,
        "difficulty": "hard",
        "tags": ["analytical-reasoning", kind],
        "_kind": kind,
        "_args": args,
    })


def write_bank(leaf, rows, target=120):
    if len(rows) != target:
        raise ValueError(f"{leaf}: {len(rows)} rows, need {target}")
    stems = [norm(r["q"]["en"]) for r in rows]
    if len(set(stems)) != len(stems):
        raise ValueError(f"{leaf}: duplicate stems")
    for i, r in enumerate(rows, 1):
        r["id"] = f"{leaf}-{i:03d}"
    path = os.path.join(BASE, leaf, "question-001.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    manifest = {
        "leaf": leaf,
        "target": target,
        "items": [
            {
                "id": r["id"],
                "kind": r["_kind"],
                "args": r["_args"],
                "answer": r["options"][r["correct"]]["en"],
                "difficulty": r["difficulty"],
                "source": r["source"],
            }
            for r in rows
        ],
    }
    vpath = os.path.join(VERIFY, f"combo-analytical-{leaf}.json")
    with open(vpath, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    keys = [r["correct"] for r in rows]
    print(f"{leaf}: {len(rows)} questions, keys {[keys.count(k) for k in range(4)]}, kinds {len({r['_kind'] for r in rows})}")


def add_bi(rows, q_en, q_as, correct, wrongs, exp_en, exp_as, kind, args, source):
    """Add an item whose options are bilingual text pairs."""
    options = [correct] + list(wrongs)
    if len(options) != 4 or len({norm(e) for e, _ in options}) != 4:
        raise ValueError(f"bad bilingual options for {kind}: {options}")
    key = len(rows) % 4
    picked = options.pop(0)
    options.insert(key, picked)
    rows.append({
        "q": {"en": q_en, "as": as_digits(q_as)},
        "options": [{"en": e, "as": as_digits(a)} for e, a in options],
        "correct": key,
        "explanation": {"en": exp_en, "as": as_digits(exp_as)},
        "source": source,
        "difficulty": "hard",
        "tags": ["analytical-reasoning", kind],
        "_kind": kind,
        "_args": args,
    })
