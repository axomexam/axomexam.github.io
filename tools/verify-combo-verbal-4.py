#!/usr/bin/env python3
"""Independent verification for the four Assam Police Combo verbal banks."""

import json
import math
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(
    ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "verbal-reasoning"
)
VERIFY = os.path.join(ROOT, "tools", "verification")
LEAVES = ["number-alphabet-series", "coding-decoding", "analogy", "classification"]


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def shift(ch, k):
    return chr(ord("A") + (ord(ch) - 65 + k) % 26)


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def next_prime(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n


def atbash(word):
    return "".join(chr(ord("A") + 25 - (ord(ch) - 65)) for ch in word)


def positions(word):
    return "-".join(str(ord(ch) - 64) for ch in word)


def decode_positions(code):
    return "".join(chr(int(x) + 64) for x in code.split("-"))


def position_shift_word(word):
    return "".join(shift(ch, i + 1) for i, ch in enumerate(word))


SYN = {
    "happy": {"joyful"}, "brave": {"courageous"}, "begin": {"start"},
    "calm": {"peaceful"}, "rich": {"wealthy"}, "cold": {"chilly"},
    "silent": {"quiet"}, "difficult": {"hard"}, "ancient": {"old"},
    "rapid": {"swift"}, "quick": {"fast"}, "wise": {"intelligent"},
    "huge": {"enormous"}, "sad": {"unhappy"}, "small": {"tiny"},
    "hot": {"warm"}, "bright": {"luminous"}, "easy": {"simple"},
    "modern": {"new"}, "angry": {"furious"},
}
ANT = {
    "hot": {"cold"}, "fast": {"slow"}, "love": {"hate"}, "ancient": {"modern"},
    "brave": {"cowardly"}, "rich": {"poor"}, "tall": {"short"},
    "early": {"late"}, "happy": {"sad"}, "wise": {"foolish"},
    "big": {"small"}, "light": {"dark"}, "victory": {"defeat"},
    "increase": {"decrease"}, "friend": {"enemy"}, "strong": {"weak"},
    "wide": {"narrow"}, "begin": {"end"}, "clean": {"dirty"},
    "polite": {"rude"},
}
PART = {
    "wheel": {"car"}, "petal": {"flower"}, "leaf": {"tree"}, "toe": {"foot"},
    "handle": {"door"}, "chapter": {"book"}, "brick": {"wall"},
    "drop": {"rain"}, "member": {"team"}, "soldier": {"army"},
    "page": {"book"}, "finger": {"hand"}, "room": {"house"},
    "branch": {"tree"}, "key": {"keyboard"}, "scene": {"play"},
    "word": {"sentence"}, "grain": {"sand"}, "student": {"class"},
    "player": {"team"},
}
TOOL = {
    "carpenter": {"saw"}, "farmer": {"plough"}, "surgeon": {"scalpel"},
    "blacksmith": {"hammer"}, "barber": {"scissors"}, "doctor": {"stethoscope"},
    "fisherman": {"net"}, "artist": {"brush"}, "mason": {"trowel"},
    "plumber": {"pipe wrench"}, "tailor": {"needle"}, "painter": {"brush"},
    "gardener": {"spade"}, "chef": {"knife"}, "cobbler": {"awl"},
    "teacher": {"chalk"}, "soldier": {"gun"}, "writer": {"pen"},
    "electrician": {"pliers"}, "mechanic": {"spanner"},
}
YOUNG = {
    "cow": {"calf"}, "dog": {"puppy"}, "cat": {"kitten"}, "hen": {"chick"},
    "horse": {"foal"}, "sheep": {"lamb"}, "goat": {"kid"}, "lion": {"cub"},
    "tiger": {"cub"}, "deer": {"fawn"},
}
FEMALE = {
    "king": {"queen"}, "actor": {"actress"}, "lion": {"lioness"},
    "hero": {"heroine"}, "waiter": {"waitress"}, "host": {"hostess"},
    "prince": {"princess"}, "emperor": {"empress"}, "duke": {"duchess"},
    "god": {"goddess"},
}
CAPITAL = {
    "India": {"New Delhi"}, "Japan": {"Tokyo"}, "France": {"Paris"},
    "Australia": {"Canberra"}, "Canada": {"Ottawa"}, "Brazil": {"Brasilia"},
    "Egypt": {"Cairo"}, "Kenya": {"Nairobi"}, "Nepal": {"Kathmandu"},
    "Bhutan": {"Thimphu"},
}
KIND = {
    "fruit": {"apple", "mango"}, "flower": {"rose"}, "bird": {"sparrow"},
    "animal": {"tiger"}, "vegetable": {"carrot"}, "colour": {"red"},
    "shape": {"circle"}, "metal": {"iron"}, "nonmetal": {"oxygen"},
    "planet": {"Mars"}, "star": {"Sun"}, "river": {"Brahmaputra"},
    "mountain": {"Everest"}, "language": {"Assamese"}, "country": {"India"},
}
WORD_CAT = {
    "apple": "fruit", "mango": "fruit", "banana": "fruit", "carrot": "vegetable",
    "rose": "flower", "lotus": "flower", "lily": "flower", "neem": "tree",
    "sparrow": "bird", "crow": "bird", "parrot": "bird", "tiger": "animal",
    "lion": "animal", "elephant": "animal", "red": "colour", "blue": "colour",
    "green": "colour", "circle": "shape", "square": "shape", "triangle": "shape",
    "doctor": "profession", "teacher": "profession", "engineer": "profession",
    "hospital": "place", "chair": "furniture", "table": "furniture",
    "bed": "furniture", "spoon": "utensil", "car": "vehicle", "bus": "vehicle",
    "train": "vehicle", "kite": "toy", "pen": "stationery", "pencil": "stationery",
    "eraser": "stationery",
}
UNIT_Q = {
    "metre": "length", "centimetre": "length", "kilometre": "length",
    "kilogram": "mass", "litre": "volume", "millilitre": "volume",
    "gallon": "volume", "gram": "mass", "tonne": "mass", "second": "time",
    "minute": "time", "hour": "time", "rupee": "money", "paisa": "money",
    "dollar": "money", "degree": "angle", "radian": "angle", "gradian": "angle",
    "watt": "power", "kilowatt": "power", "horsepower": "power",
    "byte": "data", "kilobyte": "data", "megabyte": "data",
    "newton": "force", "dyne": "force", "pound-force": "force",
    "joule": "energy", "calorie": "energy", "kilowatt-hour": "energy",
}
PROF = {
    "doctor": "profession", "teacher": "profession", "engineer": "profession",
    "hospital": "place", "school": "place", "bank": "place",
    "carpenter": "profession", "tailor": "profession", "farmer": "profession",
    "workshop": "place", "kitchen": "place", "office": "place",
    "factory": "place", "chef": "profession", "pilot": "profession",
    "sailor": "profession", "driver": "profession", "airport": "place",
    "court": "place", "judge": "profession", "police station": "place",
    "post office": "place", "lawyer": "profession", "nurse": "profession",
    "architect": "profession", "library": "place", "laboratory": "place",
    "studio": "place", "scientist": "profession", "shop": "place",
    "market": "place", "mall": "place", "shopkeeper": "profession",
    "dentist": "profession", "pharmacist": "profession", "surgeon": "profession",
    "clinic": "place",
}


def check_rel(kind, a, b, c, ans):
    if kind == "synonym":
        return b in SYN.get(a, set()) and ans in SYN.get(c, set())
    if kind == "antonym":
        return b in ANT.get(a, set()) and ans in ANT.get(c, set())
    if kind == "partwhole":
        return b in PART.get(a, set()) and ans in PART.get(c, set())
    if kind == "worker":
        return b in TOOL.get(a, set()) and ans in TOOL.get(c, set())
    if kind == "animal":
        return b in YOUNG.get(a, set()) and ans in YOUNG.get(c, set())
    if kind == "male":
        return b in FEMALE.get(a, set()) and ans in FEMALE.get(c, set())
    if kind == "country":
        return b in CAPITAL.get(a, set()) and ans in CAPITAL.get(c, set())
    if kind == "category":
        return b in KIND.get(a, set()) and ans in KIND.get(c, set())
    raise ValueError(kind)


def check_class(kind, args, options, answer):
    if kind in ("class_prime", "class_square", "class_cube", "class_even",
                "class_multiple", "class_relation"):
        nums = args["nums"]
        if kind == "class_prime":
            bad = [n for n in nums if not is_prime(n)]
        elif kind == "class_square":
            bad = [n for n in nums if int(math.isqrt(n)) ** 2 != n]
        elif kind == "class_cube":
            bad = [n for n in nums if round(n ** (1 / 3)) ** 3 != n]
        elif kind == "class_even":
            bad = [n for n in nums if n % 2]
        elif kind == "class_multiple":
            k = args["k"]
            bad = [n for n in nums if n % k != 0]
        else:
            prop = args["prop"]
            if prop == "even":
                bad = [n for n in nums if n % 2]
            elif prop == "prime":
                bad = [n for n in nums if not is_prime(n)]
            else:
                k = args["k"]
                bad = [n for n in nums if n % k != 0]
        return len(bad) == 1 and str(bad[0]) == answer

    if kind == "class_letter":
        vowels = set("AEIOU")
        is_v = [x in vowels for x in options]
        return (sum(is_v) == 3 and not is_v[options.index(answer)]) or (
            sum(is_v) == 1 and is_v[options.index(answer)]
        )

    if kind == "class_word":
        cats = [WORD_CAT[x] for x in options]
        return cats.count(Counter(cats).most_common(1)[0][0]) == 3 and (
            WORD_CAT[answer] != Counter(cats).most_common(1)[0][0]
        )

    if kind == "class_unit":
        qs = [UNIT_Q[x] for x in options]
        return qs.count(Counter(qs).most_common(1)[0][0]) == 3 and (
            UNIT_Q[answer] != Counter(qs).most_common(1)[0][0]
        )

    if kind == "class_profession":
        ps = [PROF[x] for x in options]
        return ps.count(Counter(ps).most_common(1)[0][0]) == 3 and (
            PROF[answer] != Counter(ps).most_common(1)[0][0]
        )

    raise ValueError(kind)


def expected(kind, args):
    if kind == "series_ap":
        return args["seq"][-1] + args["d"]
    if kind == "series_diff2":
        seq = args["seq"]
        diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
        return seq[-1] + diffs[-1] + (diffs[-1] - diffs[-2])
    if kind == "series_gp":
        return args["seq"][-1] * args["r"]
    if kind == "series_alt":
        seq = args["seq"]
        return seq[-2] + (seq[2] - seq[0])
    if kind == "series_square":
        return args["n"] ** 2
    if kind == "series_cube":
        return args["n"] ** 3
    if kind == "series_formula":
        seq = args["seq"]
        d1 = seq[-1] - seq[-2]
        d2 = d1 - (seq[-2] - seq[-3])
        d3 = d2 - ((seq[-2] - seq[-3]) - (seq[-3] - seq[-4]))
        return seq[-1] + d1 + d2 + d3
    if kind == "series_prime":
        return next_prime(args["last"])
    if kind == "series_mult":
        return args["seq"][-1] * args["m"] + args["c"]
    if kind == "series_alpha":
        return shift(args["seq"][-1], args["step"])
    if kind == "series_mixed":
        seq = args["seq"]
        letter_step = ord(seq[1][0]) - ord(seq[0][0])
        num_step = int(seq[1][1:]) - int(seq[0][1:])
        return shift(seq[-1][0], letter_step) + str(int(seq[-1][1:]) + num_step)
    if kind == "coding_shift":
        return "".join(shift(ch, args["k"]) for ch in args["word"])
    if kind == "coding_atbash":
        return atbash(args["word"])
    if kind == "coding_reverse":
        return args["word"][::-1]
    if kind == "coding_firstlast":
        return args["word"][0] + args["word"][-1]
    if kind == "coding_sum":
        return sum(ord(ch) - 64 for ch in args["word"])
    if kind == "coding_position":
        return positions(args["word"])
    if kind == "coding_symbol":
        mapping = {"A": "@", "E": "#", "I": "$", "O": "%", "U": "&"}
        return "".join(mapping.get(ch, ch) for ch in args["word"])
    if kind == "coding_sentence":
        return args["t1"]
    if kind == "coding_number_to_letter":
        return args["word"]
    if kind == "coding_position_shift":
        return position_shift_word(args["word"])
    if kind == "analogy_number":
        base = int(args["c"])
        return base ** (3 if args["op"] == "cube" else 2)
    if kind == "analogy_letter":
        return shift(args["c"], args["step"])
    raise ValueError(kind)


def check_bank(leaf):
    bank = json.load(open(os.path.join(DATA, leaf, "question-001.json"), encoding="utf-8"))
    manifest = json.load(open(os.path.join(VERIFY, f"combo-verbal-{leaf}.json"), encoding="utf-8"))
    items = {x["id"]: x for x in manifest["items"]}
    issues = []
    keys = Counter()
    stems = set()
    for q in bank:
        qid = q.get("id", "?")
        opts = q.get("options") or []
        if len(opts) != 4:
            issues.append(f"{qid}: {len(opts)} options")
            continue
        if len({o["en"] for o in opts}) != 4:
            issues.append(f"{qid}: duplicate English options")
        if len({o["as"] for o in opts}) != 4:
            issues.append(f"{qid}: duplicate Assamese options")
        c = q.get("correct")
        if not isinstance(c, int) or not 0 <= c < 4:
            issues.append(f"{qid}: bad key {c!r}")
            continue
        keys[c] += 1
        key = norm(q["q"]["en"])
        if key in stems:
            issues.append(f"{qid}: duplicate stem")
        stems.add(key)
        for field, lang in (("q", "en"), ("q", "as"), ("explanation", "en"), ("explanation", "as")):
            if not (q.get(field) or {}).get(lang):
                issues.append(f"{qid}: empty {field}.{lang}")
        answer = opts[c]["en"]
        if answer.lower() not in q["explanation"]["en"].lower():
            issues.append(f"{qid}: answer {answer!r} missing from English explanation")
        if opts[c]["as"] not in q["explanation"]["as"]:
            issues.append(f"{qid}: answer {opts[c]['as']!r} missing from Assamese explanation")
        m = items.get(qid)
        if not m:
            issues.append(f"{qid}: missing manifest item")
            continue
        kind, args = m["kind"], m["args"]
        if kind.startswith("analogy_"):
            if kind == "analogy_number" or kind == "analogy_letter":
                exp = str(expected(kind, args))
                if answer != exp:
                    issues.append(f"{qid}: {kind} expected {exp}, got {answer}")
            else:
                rel = kind.replace("analogy_", "")
                if not check_rel(rel, args["a"], args["b"], args["c"], answer):
                    issues.append(f"{qid}: {kind} relation failed for {args}")
        elif kind.startswith("class_"):
            if not check_class(kind, args, [o["en"] for o in opts], answer):
                issues.append(f"{qid}: {kind} property failed for {args}")
        else:
            exp = str(expected(kind, args))
            if answer != exp:
                issues.append(f"{qid}: {kind} expected {exp}, got {answer}")

    if len(bank) != 100:
        issues.append(f"bank has {len(bank)} items, expected 100")
    if len(manifest["items"]) != 100:
        issues.append(f"manifest has {len(manifest['items'])} items")
    for slot in range(4):
        if keys[slot] != 25:
            issues.append(f"key {slot} has {keys[slot]} items, expected 25")
    return issues


def main():
    total = 0
    for leaf in LEAVES:
        issues = check_bank(leaf)
        if issues:
            print(f"FAIL {leaf}")
            for x in issues[:30]:
                print("  -", x)
            if len(issues) > 30:
                print(f"  ... {len(issues) - 30} more")
            total += len(issues)
        else:
            print(f"OK   {leaf}: 100 items, 4 options, balanced keys, answers recomputed")
    if total:
        sys.exit(1)
    print("OK: 4 verbal-reasoning banks x 100 = 400 bilingual items")


if __name__ == "__main__":
    main()
