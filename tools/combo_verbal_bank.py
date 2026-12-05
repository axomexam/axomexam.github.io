#!/usr/bin/env python3
"""Shared writer for the Assam Police Combo verbal-reasoning banks.

Each leaf gets 100 items. Numeric and coding answers are computed in Python;
word-based analogy and classification items carry a relation tag so the
independent verifier can check the key against the same rule.

Usage from a generator:
    from combo_verbal_bank import add, write_bank, num_opt, code_opt, word_opt
    rows = []
    add(rows, "Find the next term: ...", "পৰৱৰ্তী পদ নিৰ্ণয় কৰা: ...",
        num_opt(42), [num_opt(36), num_opt(40), num_opt(45)],
        "The difference is 6, so 36 + 6 = 42.",
        "পাৰ্থক্য 6, সেয়ে 36 + 6 = 42।",
        ("series_ap", {"seq": [6, 12, 18, 24, 30, 36], "d": 6}))
    write_bank("number-alphabet-series", rows)
"""

import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(
    ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "verbal-reasoning"
)
DATA_ANALYTICAL = os.path.join(
    ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "analytical-reasoning"
)
ANALYTICAL_LEAVES = {"syllogism", "statement-conclusion", "venn-diagrams", "seating-arrangement", "puzzles", "arithmetic-reasoning"}
VERIFY = os.path.join(ROOT, "tools", "verification")

AS_DIGITS = str.maketrans("0123456789", "0123456789")
TARGET = 100


def as_num(x):
    return str(x).translate(AS_DIGITS)


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def _slots(seed):
    slots = [0] * 25 + [1] * 25 + [2] * 25 + [3] * 25
    random.Random(seed).shuffle(slots)
    return slots


SLOTS = {
    "number-alphabet-series": _slots(101),
    "coding-decoding": _slots(202),
    "analogy": _slots(303),
    "classification": _slots(404),
    "blood-relations": _slots(505),
    "direction-sense": _slots(606),
    "ranking-ordering": _slots(707),
    "syllogism": _slots(808),
    "statement-conclusion": _slots(909),
    "venn-diagrams": _slots(1010),
    "seating-arrangement": _slots(1111),
    "puzzles": _slots(1212),
    "arithmetic-reasoning": _slots(1313),
}


def num_opt(n):
    return (str(n), as_num(n))


def code_opt(s):
    return (str(s), str(s))


def word_opt(en, as_):
    return (str(en), str(as_))


def add(rows, q_en, q_as, correct, wrongs, exp_en, exp_as, verify):
    """Append one item. `correct` and every wrong are (English, Assamese)."""
    if len(wrongs) != 3:
        raise ValueError(f"need exactly 3 wrong options, got {len(wrongs)}")
    options = [correct] + list(wrongs)
    if len({o[0] for o in options}) != 4:
        raise ValueError(f"English options are not distinct: {options}")
    if len({o[1] for o in options}) != 4:
        raise ValueError(f"Assamese options are not distinct: {options}")
    rows.append(
        {
            "q_en": q_en,
            "q_as": q_as,
            "options": options,
            "exp_en": exp_en,
            "exp_as": exp_as,
            "verify": verify,
        }
    )


def write_bank(leaf, rows, target=TARGET):
    if len(rows) < target:
        raise ValueError(f"{leaf}: only {len(rows)} rows, need {target}")
    rows = rows[:target]
    slots = SLOTS[leaf]
    questions = []
    verify_items = []
    seen = set()
    for i, row in enumerate(rows, 1):
        key = norm(row["q_en"])
        if key in seen:
            raise ValueError(f"{leaf}: duplicate stem {row['q_en']!r}")
        seen.add(key)
        slot = slots[i - 1]
        wrongs = list(row["options"][1:])
        ordered = wrongs[:]
        ordered.insert(slot, row["options"][0])
        options = [{"en": o[0], "as": o[1]} for o in ordered]
        qid = f"{leaf}-{i:03d}"
        questions.append(
            {
                "id": qid,
                "q": {"en": row["q_en"], "as": row["q_as"]},
                "options": options,
                "correct": slot,
                "explanation": {"en": row["exp_en"], "as": row["exp_as"]},
            }
        )
        kind, args = row["verify"]
        verify_items.append(
            {"id": qid, "kind": kind, "args": args, "answer": row["options"][0][0]}
        )

    data_dir = DATA_ANALYTICAL if leaf in ANALYTICAL_LEAVES else DATA
    path = os.path.join(data_dir, leaf, "question-001.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(questions, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    os.makedirs(VERIFY, exist_ok=True)
    prefix = "combo-analytical" if leaf in ANALYTICAL_LEAVES else "combo-verbal"
    manifest = os.path.join(VERIFY, f"{prefix}-{leaf}.json")
    json.dump(
        {"leaf": leaf, "target": target, "items": verify_items},
        open(manifest, "w", encoding="utf-8"),
        ensure_ascii=False,
        indent=1,
    )
    print(f"{leaf}: {len(questions)} questions written")
