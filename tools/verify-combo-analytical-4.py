#!/usr/bin/env python3
"""Independent checks for the six analytical-reasoning banks."""

import importlib.util
import itertools
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "analytical-reasoning")
VERIFY = os.path.join(ROOT, "tools", "verification")
LEAVES = ["syllogism", "statement-conclusion", "venn-diagrams", "seating-arrangement", "puzzles", "arithmetic-reasoning"]

spec = importlib.util.spec_from_file_location("gen_analytical", os.path.join(ROOT, "tools", "gen-combo-analytical-4.py"))
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)


def load(leaf):
    return json.load(open(os.path.join(DATA, leaf, "question-001.json"), encoding="utf-8"))


def load_manifest(leaf):
    return json.load(open(os.path.join(VERIFY, f"combo-analytical-{leaf}.json"), encoding="utf-8"))


def check_shape(leaf, bank, target=100):
    assert len(bank) == target, f"{leaf}: {len(bank)} items"
    keys = [q["correct"] for q in bank]
    for k in range(4):
        assert keys.count(k) == 25, f"{leaf}: key {k} occurs {keys.count(k)}"
    seen = set()
    for q in bank:
        assert q["id"].startswith(leaf + "-")
        assert q["q"]["en"] and q["q"]["as"]
        assert len(q["options"]) == 4
        assert len({o["en"] for o in q["options"]}) == 4
        assert len({o["as"] for o in q["options"]}) == 4
        assert q["explanation"]["en"] and q["explanation"]["as"]
        assert q["q"]["en"] not in seen
        seen.add(q["q"]["en"])


# ---------------------------------------------------------------------------
# Syllogism: parse the printed statements, then check every option by model.
# ---------------------------------------------------------------------------

def parse_syllogism(sentence):
    s = sentence.strip().rstrip(".")
    m = re.match(r"(All|No|Some) (.+?) (are not|are) (.+)$", s)
    if not m:
        raise ValueError(sentence)
    q, x, rel, y = m.groups()
    kind = {"All": "all", "No": "no"}.get(q)
    if kind is None:
        kind = "some_not" if rel == "are not" else "some"
    return kind, x, y


def holds(kind, xm, ym):
    if kind == "all":
        return (xm & ~ym) == 0
    if kind == "no":
        return (xm & ym) == 0
    if kind == "some":
        return (xm & ym) != 0
    if kind == "some_not":
        return (xm & ~ym) != 0
    raise ValueError(kind)


def entails(premises, conclusion, domain=4):
    terms = sorted({t for s in premises for t in s[1:]} | set(conclusion[1:]))
    full = (1 << domain) - 1
    for masks in itertools.product(range(full + 1), repeat=len(terms)):
        m = dict(zip(terms, masks))
        if all(holds(k, m[x], m[y]) for k, x, y in premises):
            if not holds(conclusion[0], m[conclusion[1]], m[conclusion[2]]):
                return False
    return True


def verify_syllogism(bank):
    for q in bank:
        stem = q["q"]["en"]
        body = stem.split("Statements:", 1)[1].split("Which conclusion follows?", 1)[0]
        premises = [parse_syllogism(x) for x in re.findall(r"[^.]+\.", body)]
        assert len(premises) == 2, (q["id"], premises)
        following = []
        for i, o in enumerate(q["options"]):
            if entails(premises, parse_syllogism(o["en"])):
                following.append(i)
        assert len(following) == 1, (q["id"], following, [o["en"] for o in q["options"]])
        assert following[0] == q["correct"], (q["id"], following, q["correct"])


# ---------------------------------------------------------------------------
# Statement-conclusion: the answer category is fixed by the template.
# ---------------------------------------------------------------------------

SC_KEY = {
    "all_x_a": "Only conclusion I follows.",
    "all_x_not_b": "Only conclusion II follows.",
    "no_x_a": "Only conclusion I follows.",
    "some_all": "Both conclusions I and II follow.",
    "all_some": "Both conclusions I and II follow.",
    "all_x_b": "Neither conclusion I nor II follows.",
    "some_x_a": "Neither conclusion I nor II follows.",
    "no_x_a_rev": "Only conclusion II follows.",
    "if_p_then_q_p": "Only conclusion I follows.",
    "if_p_then_q_q": "Neither conclusion I nor II follows.",
}


def verify_statement(bank, manifest):
    for q, meta in zip(bank, manifest["items"]):
        typ = meta["args"]["t"]
        assert "Conclusions:" in q["q"]["en"]
        assert q["options"][q["correct"]]["en"] == SC_KEY[typ], (q["id"], typ, q["options"][q["correct"]]["en"])
        # Every item must actually print both conclusions.
        assert "I." in q["q"]["en"] and "II." in q["q"]["en"]


# ---------------------------------------------------------------------------
# Venn: the printed categories and the key must match the stored pattern.
# ---------------------------------------------------------------------------

def verify_venn(bank, manifest):
    for q, meta in zip(bank, manifest["items"]):
        pat = meta["args"]["pattern"]
        triple = meta["args"]["triple"]
        for name in triple:
            assert name in q["q"]["en"], (q["id"], name)
        expected = gen.VENN_PATTERNS[pat]["en"]
        assert q["options"][q["correct"]]["en"] == expected, (q["id"], expected, q["options"][q["correct"]]["en"])
        assert len(set(triple)) == 3


# ---------------------------------------------------------------------------
# Seating: independently re-solve every clue set.
# ---------------------------------------------------------------------------

def seat_ok(clue, perm):
    k = clue[0]
    pos = {p: i for i, p in enumerate(perm)}
    if k == "endL":
        return pos[clue[1]] == 0
    if k == "endR":
        return pos[clue[1]] == len(perm) - 1
    if k == "immL":
        return pos[clue[1]] + 1 == pos[clue[2]]
    if k == "immR":
        return pos[clue[1]] == pos[clue[2]] + 1
    if k == "secL":
        return pos[clue[1]] + 2 == pos[clue[2]]
    if k == "secR":
        return pos[clue[1]] == pos[clue[2]] + 2
    if k == "between":
        a, b, c = pos[clue[1]], pos[clue[2]], pos[clue[3]]
        return min(b, c) < a < max(b, c)
    if k == "notEnd":
        return pos[clue[1]] not in (0, len(perm) - 1)
    if k == "leftOf":
        return pos[clue[1]] < pos[clue[2]]
    if k == "rightOf":
        return pos[clue[1]] > pos[clue[2]]
    if k == "position":
        return pos[clue[1]] == clue[2] - 1
    if k == "notAdj":
        return abs(pos[clue[1]] - pos[clue[2]]) > 1
    raise ValueError(k)


def verify_seating(bank, manifest):
    for q, meta in zip(bank, manifest["items"]):
        args = meta["args"]
        n = args["n"]
        clues = [tuple(c) for c in args["clues"]]
        sols = [p for p in itertools.permutations(gen.PEOPLE[:n], n) if all(seat_ok(c, p) for c in clues)]
        assert len(sols) == 1, (q["id"], len(sols))
        perm = list(sols[0])
        assert perm == args["perm"], (q["id"], perm, args["perm"])
        typ = args["type"]
        if typ == 1:
            ans = perm[n // 2]
        elif typ == 2:
            ans = perm[0]
        elif typ == 3:
            ans = perm[-1]
        elif typ == 4:
            x = re.search(r"immediately to the right of ([A-F])\?", q["q"]["en"]).group(1)
            ans = perm[perm.index(x) + 1]
        elif typ == 5:
            x = re.search(r"immediately to the left of ([A-F])\?", q["q"]["en"]).group(1)
            ans = perm[perm.index(x) - 1]
        elif typ == 6:
            x = re.search(r"second to the right of ([A-F])\?", q["q"]["en"]).group(1)
            ans = perm[perm.index(x) + 2]
        elif typ == 7:
            x = re.search(r"second to the left of ([A-F])\?", q["q"]["en"]).group(1)
            ans = perm[perm.index(x) - 2]
        elif typ == 8:
            m = re.search(r"Who sits between ([A-F]) and ([A-F])\?", q["q"]["en"])
            x, y = m.group(1), m.group(2)
            ans = perm[perm.index(x) + 1]
        elif typ == 9:
            x = re.search(r"What is ([A-F])'s position", q["q"]["en"]).group(1)
            ans = f"{gen.ord_en(perm.index(x) + 1)} from the left"
        elif typ == 10:
            ans = f"{perm[0]} and {perm[-1]}"
        else:
            raise ValueError(typ)
        assert q["options"][q["correct"]]["en"] == ans, (q["id"], typ, ans, q["options"][q["correct"]]["en"])


# ---------------------------------------------------------------------------
# Puzzles: re-solve the comparison clues and check the requested position.
# ---------------------------------------------------------------------------

def verify_puzzles(bank, manifest):
    for q, meta in zip(bank, manifest["items"]):
        args = meta["args"]
        clues = [tuple(c) for c in args["clues"]]
        sols = []
        for perm in itertools.permutations(gen.PUZZLE_PEOPLE):
            pos = {p: i for i, p in enumerate(perm)}
            if all(pos[a] < pos[b] for a, b in clues):
                sols.append(list(perm))
        assert len(sols) == 1, (q["id"], len(sols))
        assert sols[0] == args["order"], (q["id"], sols[0], args["order"])
        idx = gen.PUZZLE_ASK[args["ask"]][2]
        ans = args["order"][idx]
        assert q["options"][q["correct"]]["en"] == ans, (q["id"], ans, q["options"][q["correct"]]["en"])


# ---------------------------------------------------------------------------
# Arithmetic reasoning: recompute every answer from its stored parameters.
# ---------------------------------------------------------------------------

def arith_value(typ, p):
    if typ == 1:
        return p["b"] * p["unit"]
    if typ == 2:
        return p["a"] * p["k"]
    if typ == 3:
        return 5 * p["avg"] - sum(p["nums"])
    if typ == 4:
        return p["N"] * p["p"] // 100
    if typ == 5:
        return p["x"] * p["y"] // (p["x"] + p["y"])
    if typ == 6:
        return p["s"] * p["t"]
    if typ == 7:
        return p["P"] * p["R"] * p["T"] // 100
    if typ == 8:
        return p["CP"] * (100 + p["p"]) // 100
    if typ == 9:
        return p["n"] * (p["m"] - 1) // (p["k"] - p["m"])
    if typ == 10:
        return p["C"]
    raise ValueError(typ)


def arith_text(unit, ans):
    return {
        "money": f"Rs {ans}",
        "number": str(ans),
        "days": f"{ans} days",
        "km": f"{ans} km",
        "years": f"{ans} years",
        "litres": f"{ans} litres",
    }[unit]


def verify_arithmetic(bank, manifest):
    for q, meta in zip(bank, manifest["items"]):
        args = meta["args"]
        typ = args["type"]
        ans = arith_value(typ, args["params"])
        assert ans == args["answer"], (q["id"], ans, args["answer"])
        assert q["options"][q["correct"]]["en"] == arith_text(args["unit"], ans), (
            q["id"], q["options"][q["correct"]]["en"], arith_text(args["unit"], ans)
        )



def main():
    for leaf in LEAVES:
        bank = load(leaf)
        manifest = load_manifest(leaf)
        check_shape(leaf, bank)
        if leaf == "syllogism":
            verify_syllogism(bank)
        elif leaf == "statement-conclusion":
            verify_statement(bank, manifest)
        elif leaf == "venn-diagrams":
            verify_venn(bank, manifest)
        elif leaf == "seating-arrangement":
            verify_seating(bank, manifest)
        elif leaf == "puzzles":
            verify_puzzles(bank, manifest)
        elif leaf == "arithmetic-reasoning":
            verify_arithmetic(bank, manifest)
        print(f"OK {leaf}: 100 items")
    print("OK: 6 analytical-reasoning banks x 100 = 600 bilingual items")


if __name__ == "__main__":
    main()
