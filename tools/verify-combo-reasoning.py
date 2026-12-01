#!/usr/bin/env python3
"""Independent QA gate for the four analytical-reasoning banks."""

import json
import os
import re
import sys
from collections import Counter
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "analytical-reasoning")
LEAVES = ["arithmetic-reasoning", "puzzles", "seating-arrangement", "statement-conclusion"]
OPT = [
    "Only conclusion I follows.",
    "Only conclusion II follows.",
    "Both conclusions I and II follow.",
    "Neither conclusion I nor II follows.",
]
SC_ANSWER = {
    "sc_all_all_only_i": 0, "sc_all_all_only_ii": 1, "sc_all_no_only_i": 0,
    "sc_all_no_only_ii": 1, "sc_no_all_only_i": 0, "sc_no_all_only_ii": 1,
    "sc_some_all_only_i": 0, "sc_some_all_only_ii": 1, "sc_all_some_only_i": 0,
    "sc_all_some_only_ii": 1, "sc_some_not_only_i": 0, "sc_some_not_only_ii": 1,
    "sc_no_converse_only_i": 0, "sc_conditional_mt": 0, "sc_some_neither": 3,
    "sc_both": 2, "sc_neither": 3, "sc_person_mp": 0, "sc_conditional_mp": 0,
    "sc_conditional_inverse": 3,
}


def close(a, b):
    return abs(float(a) - float(b)) < 1e-9


def num_expected(kind, a):
    if kind == "arith_cost":
        n, c, m = a; return c // n * m
    if kind == "arith_ratio":
        total, x, y, z = a; return total * x / (x + y + z)
    if kind == "arith_average":
        return a[4] * 5 - sum(a[:4])
    if kind == "arith_percent":
        return a[0] * a[1] / 100
    if kind == "arith_work":
        return a[0] * a[1] / (a[0] + a[1])
    if kind == "arith_speed":
        return a[0] * a[1]
    if kind == "arith_si":
        return a[0] * a[1] * a[2] / 100
    if kind == "arith_profit":
        return a[0] * (100 + a[1]) / 100
    if kind == "arith_age":
        k, m, n = a; return n * (m - 1) / (k - m)
    if kind == "arith_tank":
        num, den, litres = a; return litres * den / (den - num)
    if kind == "arith_rank":
        return a[0] - a[1] + 1
    if kind == "arith_partnership" or kind == "arith_mixture":
        return a[2] * a[0] / (a[0] + a[1])
    if kind == "arith_pipes":
        x, y = a; return x * y / (y - x)
    if kind == "arith_boat":
        return (a[0] + a[1]) / 2
    if kind == "arith_analogy":
        return a[2] * (a[1] // a[0])
    if kind == "arith_data":
        return sum(a) / 5
    return None


def series_expected(seq):
    diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
    if len(set(diffs)) == 1:
        return seq[-1] + diffs[-1]
    if len({diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)}) == 1:
        return seq[-1] + diffs[-1] + (diffs[-1] - diffs[-2])
    if all(seq[i] == (i + 1) ** 2 for i in range(len(seq))):
        return (len(seq) + 1) ** 2
    if all(seq[i] == seq[0] * (2 ** i) for i in range(len(seq))):
        return seq[-1] * 2
    return None


def parse_pair(stem, word="between"):
    m = re.search(rf"{word} ([A-F]) and ([A-F])", stem)
    return (m.group(1), m.group(2)) if m else (None, None)


def puzzle_answer(kind, order, stem):
    if kind in ("puz_height_tallest", "puz_weight_heaviest", "puz_age_oldest",
                "puz_floor_top", "puz_rank_top", "puz_race_finish", "puz_queue_front",
                "puz_shelf_top"):
        return order[-1] if kind != "puz_race_finish" and kind != "puz_queue_front" else order[0]
    if kind in ("puz_height_shortest", "puz_weight_lightest", "puz_age_youngest",
                "puz_floor_bottom", "puz_rank_bottom"):
        return order[0]
    if kind in ("puz_floor_position", "puz_rank_position", "puz_shelf_position"):
        return order[2] if kind != "puz_shelf_position" else order[3]
    if kind in ("puz_floor_between", "puz_rank_between"):
        x, y = parse_pair(stem)
        return abs(order.index(x) - order.index(y)) - 1
    if kind == "puz_day_order":
        if "earliest" in stem: return order[0]
        if "latest" in stem or "last" in stem: return order[-1]
        if "third" in stem: return order[2]
        if "second" in stem: return order[1]
        if "fourth" in stem: return order[3]
    if kind == "puz_month_order":
        if "earliest" in stem: return order[0]
        if "latest" in stem or "last" in stem: return order[-1]
        if "third" in stem: return order[2]
        if "second" in stem: return order[1]
        if "fourth" in stem: return order[3]
    return None


def seat_answer(kind, order, stem):
    n = len(order)
    if kind == "seat_row_position": return order[2]
    if kind == "seat_row_left_end": return order[0]
    if kind == "seat_row_right_end": return order[-1]
    if kind == "seat_row_from_right": return order[-2]
    if kind in ("seat_row_between",):
        x, y = parse_pair(stem)
        return abs(order.index(x) - order.index(y)) - 1
    if kind == "seat_row_middle":
        x, y = parse_pair(stem)
        return order[(order.index(x) + order.index(y)) // 2]
    m = re.search(r"opposite ([A-F])", stem)
    if m:
        x = m.group(1)
    else:
        matches = re.findall(r"of ([A-F])", stem)
        if not matches:
            return None
        x = matches[-1]
    i = order.index(x)
    if kind == "seat_row_left": return order[i - 1]
    if kind == "seat_row_right": return order[i + 1]
    if kind == "seat_row_second_left": return order[i - 2]
    if kind == "seat_row_second_right": return order[i + 2]
    if kind == "seat_circle_center_left": return order[(i + 1) % n]
    if kind == "seat_circle_center_right": return order[(i - 1) % n]
    if kind == "seat_circle_center_opposite": return order[(i + 3) % n]
    if kind == "seat_circle_center_second_left": return order[(i + 2) % n]
    if kind == "seat_circle_center_second_right": return order[(i - 2) % n]
    if kind == "seat_circle_out_left": return order[(i - 1) % n]
    if kind == "seat_circle_out_right": return order[(i + 1) % n]
    if kind == "seat_circle_out_opposite": return order[(i + 3) % n]
    if kind == "seat_circle_out_second_left": return order[(i - 2) % n]
    if kind == "seat_circle_out_second_right": return order[(i + 2) % n]
    return None


def check_leaf(leaf):
    path = os.path.join(BASE, leaf, "question-001.json")
    bank = json.load(open(path, encoding="utf-8"))
    errors = []
    if len(bank) != 120:
        errors.append(f"{len(bank)} items")
    keys = Counter(q["correct"] for q in bank)
    if any(keys[k] != 30 for k in range(4)):
        errors.append(f"key spread {dict(keys)}")
    kinds = Counter(q["_kind"] for q in bank)
    for k, c in kinds.items():
        if c != 6:
            errors.append(f"{k}: {c} items")
    stems = [q["q"]["en"].strip().lower() for q in bank]
    if len(set(stems)) != len(stems):
        errors.append("duplicate stems")
    for q in bank:
        if q.get("difficulty") != "hard":
            errors.append(f"{q['id']}: difficulty")
        if not q.get("source"):
            errors.append(f"{q['id']}: no source")
        if not q["q"].get("en") or not q["q"].get("as"):
            errors.append(f"{q['id']}: stem language")
        if len(q["options"]) != 4:
            errors.append(f"{q['id']}: option count")
            continue
        if len({o["en"].strip().lower() for o in q["options"]}) != 4:
            errors.append(f"{q['id']}: duplicate options")
        if any(not o.get("en") or not o.get("as") for o in q["options"]):
            errors.append(f"{q['id']}: option language")
        if not q["explanation"].get("en") or not q["explanation"].get("as"):
            errors.append(f"{q['id']}: explanation")
        if not (0 <= q["correct"] < 4):
            errors.append(f"{q['id']}: key")
        if leaf == "arithmetic-reasoning":
            kind = q["_kind"]
            a = q["_args"]
            if kind == "arith_series":
                exp = series_expected(a[0])
            elif kind == "arith_fraction":
                vals = [Fraction(x) for x in a]
                exp = str(max(vals))
            elif kind == "arith_alpha":
                seq, ans = a
                step = ord(seq[1]) - ord(seq[0])
                exp = chr(ord(seq[-1]) + step)
            else:
                exp = num_expected(kind, a)
            got = q["options"][q["correct"]]["en"]
            if exp is None:
                errors.append(f"{q['id']}: cannot recompute {kind}")
            elif kind == "arith_fraction":
                if Fraction(got) != Fraction(exp):
                    errors.append(f"{q['id']}: {got} != {exp}")
            elif kind == "arith_alpha":
                if got != exp:
                    errors.append(f"{q['id']}: {got} != {exp}")
            else:
                try:
                    if not close(got, exp):
                        errors.append(f"{q['id']}: {got} != {exp}")
                except ValueError:
                    errors.append(f"{q['id']}: non-numeric {got}")
        elif leaf == "puzzles":
            exp = puzzle_answer(q["_kind"], q["_args"][0], q["q"]["en"])
            got = q["options"][q["correct"]]["en"]
            if exp is None or str(got) != str(exp):
                errors.append(f"{q['id']}: {got} != {exp}")
        elif leaf == "seating-arrangement":
            exp = seat_answer(q["_kind"], q["_args"][0], q["q"]["en"])
            got = q["options"][q["correct"]]["en"]
            if exp is None or str(got) != str(exp):
                errors.append(f"{q['id']}: {got} != {exp}")
        elif leaf == "statement-conclusion":
            exp = SC_ANSWER[q["_kind"]]
            got = q["options"][q["correct"]]["en"]
            if got != OPT[exp]:
                errors.append(f"{q['id']}: {got} != {OPT[exp]}")
    return bank, errors, kinds


def main():
    total = 0
    bad = []
    for leaf in LEAVES:
        bank, errors, kinds = check_leaf(leaf)
        total += len(bank)
        bad += [f"{leaf}: {e}" for e in errors]
        print(f"{leaf}: {len(bank)} items, {len(kinds)} kinds x 6, keys {[sum(1 for q in bank if q['correct']==k) for k in range(4)]}")
    if bad:
        print(f"FAIL ({len(bad)} issues)")
        for e in bad[:40]:
            print(" -", e)
        return 1
    print(f"OK: {total} analytical-reasoning items; keys, options, bilingual text, sources, kinds and recomputed answers clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
