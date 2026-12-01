#!/usr/bin/env python3
"""Shared writer for the Assam Police Combo Elementary Mathematics banks.

Each leaf keeps the one sample item already on the page as question 001 and
appends the generated items after it, so no existing content is lost. Answers
are computed in Python; `verify` metadata is written beside the bank so the
independent verifier can recompute every key without trusting the writer.

Usage from a generator:
    from combo_bank import add, write_bank
    rows = []
    add(rows, "Find the LCM of 12 and 18.", "১২ আৰু ১৮ ৰ ল.সা.গু. নিৰ্ণয় কৰা।",
        "36", ["24", "32", "72"],
        "LCM(12, 18) = 36.", "ল.সা.গু.(১২, ১৮) = ৩৬।",
        ("lcm", [12, 18]))
    write_bank("hcf-lcm", rows)
"""

import json
import os
import re
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "elementary-mathematics")
VERIFY = os.path.join(ROOT, "tools", "verification")

AS_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")

# A fixed, balanced key order: each slot takes 1/4 of a full cycle, and no
# window of four repeats a slot, so a topic can never skew to one letter.
SLOTS = [0, 1, 2, 3, 2, 3, 0, 1, 3, 0, 1, 2, 1, 2, 3, 0]


def as_num(x):
    return str(x).translate(AS_DIGITS)


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def frac(n, d):
    f = Fraction(n, d)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"

def num_str(x):
    """Exact, compact string for a Fraction/int: integer, terminating decimal, or n/d."""
    f = Fraction(x)
    if f.denominator == 1:
        return str(f.numerator)
    d = f.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        from decimal import Decimal
        s = format(Decimal(f.numerator) / Decimal(f.denominator), "f")
        return s.rstrip("0").rstrip(".")
    return f"{f.numerator}/{f.denominator}"


def pct_str(x):
    return num_str(x) + "%"


def dists(x, prefix="", suffix="", pct=False):
    """Three plausible, distinct wrong options around the correct value."""
    v = Fraction(x)
    if pct:
        cands = [v + 1, v - 1, v + 2, v - 2, v + 5, v - 5, v * 2, v / 2]
    else:
        step = Fraction(max(1, abs(v) // 10)) if v.denominator == 1 else max(Fraction(1), abs(v) / 10)
        cands = [v + step, v - step, v + 2 * step, v - 2 * step, v * 2, v / 2]
    out = []
    for c in cands:
        if c <= 0:
            continue
        s = f"{prefix}{num_str(c)}{suffix}"
        if s != f"{prefix}{num_str(v)}{suffix}" and s not in out:
            out.append(s)
        if len(out) == 3:
            break
    for c in [v + 3, v - 3, v + 7, v - 7, v + 11, v - 11, v + 13, v - 13]:
        if len(out) == 3:
            break
        if c <= 0:
            continue
        s = f"{prefix}{num_str(c)}{suffix}"
        if s != f"{prefix}{num_str(v)}{suffix}" and s not in out:
            out.append(s)
    if len(out) < 3:
        raise ValueError(f"cannot build distractors for {x}")
    return out


def add(rows, en, as_, correct, dists, exp_en, exp_as, verify):
    """Append one item. `dists` must give at least three distinct wrong values."""
    correct = str(correct)
    uniq = []
    for d in dists:
        d = str(d)
        if d != correct and d not in uniq:
            uniq.append(d)
    if len(uniq) < 3:
        raise ValueError(f"need 3 distinct distractors for {correct!r}, got {dists!r}")
    rows.append({
        "en": en, "as": as_, "correct": correct, "dists": uniq[:3],
        "exp_en": exp_en, "exp_as": exp_as, "verify": verify,
    })


SOURCE_BY_LEAF = {
    "percentage": "https://en.wikipedia.org/wiki/Percentage",
    "profit-loss": "https://en.wikipedia.org/wiki/Profit_and_loss",
    "discount": "https://en.wikipedia.org/wiki/Discounting",
    "partnership": "https://en.wikipedia.org/wiki/Partnership",
}

RATIO_PROPORTION_KINDS = {
    "ratio_prop", "ratio_third", "ratio_mean", "ratio_compare",
    "ratio_add", "ratio_age", "ratio_work", "ratio_speed",
}
MIXTURE_KINDS = {
    "mix_alligation", "mix_alligation_amount", "mix_alligation_profit",
    "mix_total", "mix_profit", "mix_price",
}


def source_for(leaf, kind):
    if leaf == "simple-compound-interest":
        if kind.startswith("si_"):
            return "https://en.wikipedia.org/wiki/Simple_interest"
        if kind.startswith("ci_"):
            return "https://en.wikipedia.org/wiki/Compound_interest"
        return "https://en.wikipedia.org/wiki/Interest"
    if leaf == "ratio-proportion":
        if kind == "ratio_map":
            return "https://en.wikipedia.org/wiki/Scale_(map)"
        if kind in RATIO_PROPORTION_KINDS:
            return "https://en.wikipedia.org/wiki/Proportionality_(mathematics)"
        return "https://en.wikipedia.org/wiki/Ratio"
    if leaf == "mixture-alligation":
        if kind in MIXTURE_KINDS:
            return "https://en.wikipedia.org/wiki/Alligation"
        return "https://en.wikipedia.org/wiki/Mixture"
    if leaf == "work-wages":
        if kind in {"work_wage", "work_share", "work_daily", "work_wages",
                    "work_wages_daily", "work_wages_three", "work_wages_three_c"}:
            return "https://en.wikipedia.org/wiki/Wage"
        return "https://en.wikipedia.org/wiki/Work_(human_activity)"
    if leaf == "pipes-cisterns":
        return "https://en.wikipedia.org/wiki/Cistern"
    if leaf == "time-speed-distance":
        if kind in {"tsd_opposite", "tsd_same", "tsd_speed_ratio",
                    "tsd_overtake", "tsd_circular"}:
            return "https://en.wikipedia.org/wiki/Relative_velocity"
        return "https://en.wikipedia.org/wiki/Speed"
    if leaf == "boats-streams":
        if kind in {"boat_time_ratio", "boat_distance_ratio"}:
            return "https://en.wikipedia.org/wiki/Relative_velocity"
        return "https://en.wikipedia.org/wiki/Boat"
    if leaf == "problems-on-ages":
        return "https://en.wikipedia.org/wiki/Elementary_algebra"
    if leaf == "algebra-data-interpretation":
        if kind in {"alg_sequence", "alg_sum_sequence"}:
            return "https://en.wikipedia.org/wiki/Arithmetic_progression"
        if kind == "alg_avg":
            return "https://en.wikipedia.org/wiki/Average"
        if kind.startswith("di_"):
            return "https://en.wikipedia.org/wiki/Table_(information)"
        return "https://en.wikipedia.org/wiki/Elementary_algebra"
    if leaf == "area-perimeter-2d":
        if kind in {"area_triangle", "perimeter_equilateral"}:
            return "https://en.wikipedia.org/wiki/Triangle"
        if kind in {"area_rectangle", "perimeter_rectangle", "rectangle_diagonal",
                    "area_rectangle_path"}:
            return "https://en.wikipedia.org/wiki/Rectangle"
        if kind in {"area_square", "perimeter_square", "area_square_diagonal",
                    "area_square_perimeter"}:
            return "https://en.wikipedia.org/wiki/Square"
        if kind in {"area_circle", "circumference_circle", "area_circle_diameter",
                    "area_semicircle", "perimeter_semicircle", "area_ring"}:
            return "https://en.wikipedia.org/wiki/Circle"
        if kind == "area_parallelogram":
            return "https://en.wikipedia.org/wiki/Parallelogram"
        if kind == "area_trapezium":
            return "https://en.wikipedia.org/wiki/Trapezoid"
        if kind in {"area_rhombus", "perimeter_rhombus"}:
            return "https://en.wikipedia.org/wiki/Rhombus"
        return "https://en.wikipedia.org/wiki/Area"
    if leaf == "surface-area-volume-3d":
        if kind.startswith("cube_"):
            return "https://en.wikipedia.org/wiki/Cube"
        if kind.startswith("cuboid_"):
            return "https://en.wikipedia.org/wiki/Cuboid"
        if kind.startswith("cylinder_"):
            return "https://en.wikipedia.org/wiki/Cylinder"
        if kind.startswith("sphere_"):
            return "https://en.wikipedia.org/wiki/Sphere"
        if kind.startswith("cone_"):
            return "https://en.wikipedia.org/wiki/Cone"
        if kind.startswith("hemisphere_"):
            return "https://en.wikipedia.org/wiki/Hemisphere"
        return "https://en.wikipedia.org/wiki/Volume"
    return SOURCE_BY_LEAF.get(leaf, "https://en.wikipedia.org/wiki/Percentage")


def write_bank(leaf, rows, target=120):
    path = os.path.join(DATA, leaf, "question-001.json")
    existing = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
    sample = existing[0] if existing else None

    questions = []
    seen = set()
    if sample:
        questions.append(sample)
        seen.add(norm(sample["q"]["en"]))

    verify_items = []
    n = len(questions)
    for r in rows:
        if n >= target:
            break
        key = norm(r["en"])
        if key in seen:
            continue
        seen.add(key)
        n += 1
        slot = SLOTS[(n - 1) % len(SLOTS)]
        ordered = list(r["dists"])
        ordered.insert(slot, r["correct"])
        options = [{"en": o, "as": as_num(o)} for o in ordered]
        qid = f"{leaf}-{n:03d}"
        kind, args = r["verify"]
        exp_en = r["exp_en"].rstrip()
        if r["correct"] not in exp_en:
            exp_en += f" Correct answer: {r['correct']}."
        exp_as = r["exp_as"].rstrip()
        if as_num(r["correct"]) not in exp_as:
            exp_as += f" শুদ্ধ উত্তৰ: {r['correct']}।"
        questions.append({
            "id": qid,
            "q": {"en": r["en"], "as": as_num(r["as"])},
            "options": options,
            "correct": slot,
            "explanation": {"en": exp_en, "as": as_num(exp_as)},
            "source": source_for(leaf, kind),
            "difficulty": "hard",
            "tags": [leaf, kind],
            "_kind": kind,
            "_args": list(args),
        })
        verify_items.append({"id": qid, "kind": kind, "args": args, "answer": r["correct"]})

    if len(questions) < target:
        raise ValueError(f"{leaf}: only {len(questions)} questions, need {target}")

    json.dump(questions, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    os.makedirs(VERIFY, exist_ok=True)
    manifest = os.path.join(VERIFY, f"combo-maths-{leaf}.json")
    json.dump({"leaf": leaf, "target": target, "items": verify_items},
              open(manifest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{leaf}: {len(questions)} questions ({len(verify_items)} generated + sample)")
