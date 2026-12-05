#!/usr/bin/env python3
"""Build the three remaining Assam Police Combo verbal-reasoning banks.

Each leaf gets 100 bilingual items, split into ten question types.  Answers
are computed here and re-computed by verify-combo-verbal-3.py from the
metadata stored in tools/verification/.
"""

from combo_verbal_bank import add, as_num, num_opt, word_opt, write_bank

# ---------------------------------------------------------------------------
# Blood relations
# ---------------------------------------------------------------------------

REL_AS = {
    "father": "পিতৃ",
    "mother": "মাতৃ",
    "son": "পুত্ৰ",
    "daughter": "কন্যা",
    "husband": "স্বামী",
    "wife": "পত্নী",
    "brother": "ভাই",
    "sister": "ভগ্নী",
    "grandfather": "ককা",
    "grandmother": "আইতা",
    "uncle": "খুৰা/মামা",
    "aunt": "পেহী/মাহী",
    "nephew": "ভতিজা/ভাগিনা",
    "niece": "ভতিজী/ভাগিনী",
    "cousin": "সম্পৰ্কীয় ভাই/ভগ্নী",
    "grandson": "নাতি",
    "granddaughter": "নাতিনী",
    "son-in-law": "জোঁৱাই",
    "daughter-in-law": "বোৱাৰী",
    "father-in-law": "শহুৰ",
    "mother-in-law": "শাহু",
}

REL_WRONGS = {
    "father": ["uncle", "brother", "grandfather"],
    "mother": ["aunt", "sister", "grandmother"],
    "grandfather": ["father", "uncle", "brother"],
    "grandmother": ["mother", "aunt", "sister"],
    "brother": ["cousin", "uncle", "father"],
    "sister": ["cousin", "aunt", "mother"],
    "uncle": ["father", "brother", "cousin"],
    "aunt": ["mother", "sister", "cousin"],
    "nephew": ["son", "brother", "cousin"],
    "niece": ["daughter", "sister", "cousin"],
    "cousin": ["brother", "sister", "uncle"],
    "grandson": ["son", "nephew", "brother"],
    "granddaughter": ["daughter", "niece", "sister"],
    "son-in-law": ["father-in-law", "nephew", "brother"],
    "daughter-in-law": ["mother-in-law", "niece", "sister"],
    "father-in-law": ["father", "uncle", "brother"],
    "mother-in-law": ["mother", "aunt", "sister"],
}

LETTERS = [
    ("A", "B", "C", "D"),
    ("P", "Q", "R", "S"),
    ("X", "Y", "Z", "W"),
    ("M", "N", "O", "K"),
    ("D", "E", "F", "G"),
    ("J", "K", "L", "H"),
    ("S", "T", "U", "V"),
    ("G", "H", "I", "J"),
    ("V", "W", "X", "Y"),
    ("B", "C", "D", "E"),
]


def br(rows, q_en, q_as, ans, exp_en, exp_as, kind, args):
    add(
        rows,
        "In a family, " + q_en,
        "এখন পৰিয়ালত, " + q_as,
        word_opt(ans, REL_AS[ans]),
        [word_opt(w, REL_AS[w]) for w in REL_WRONGS[ans]],
        exp_en,
        exp_as,
        (kind, args),
    )


def gen_blood():
    rows = []

    # 1. Parent of two siblings.
    for i, (a, b, c, _d) in enumerate(LETTERS):
        parent = "father" if i % 2 == 0 else "mother"
        sib = "sister" if i % 4 < 2 else "brother"
        br(
            rows,
            f"{a} is the {parent} of {b}. {b} is the {sib} of {c}. How is {a} related to {c}?",
            f"{a} হৈছে {b} ৰ {REL_AS[parent]}। {b} হৈছে {c} ৰ {REL_AS[sib]}। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?",
            parent,
            f"{b} is {c}'s {sib}, so both are children of {a}. Therefore {a} is {c}'s {parent}.",
            f"{b} হৈছে {c} ৰ {REL_AS[sib]}, সেয়ে দুয়ো {a} ৰ সন্তান। সেয়ে {a} হৈছে {c} ৰ {REL_AS[parent]}।",
            "br_parent",
            {"g": parent},
        )

    # 2. Grandparent through one middle generation.
    for i, (a, b, c, _d) in enumerate(LETTERS):
        p1 = "father" if i % 2 == 0 else "mother"
        p2 = "father" if (i // 2) % 2 == 0 else "mother"
        ans = "grandfather" if p1 == "father" else "grandmother"
        br(
            rows,
            f"{a} is the {p1} of {b}. {b} is the {p2} of {c}. How is {a} related to {c}?",
            f"{a} হৈছে {b} ৰ {REL_AS[p1]}। {b} হৈছে {c} ৰ {REL_AS[p2]}। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?",
            ans,
            f"{a} is {b}'s {p1} and {b} is {c}'s {p2}, so {a} is {c}'s {ans}.",
            f"{a} হৈছে {b} ৰ {REL_AS[p1]} আৰু {b} হৈছে {c} ৰ {REL_AS[p2]}, সেয়ে {a} হৈছে {c} ৰ {REL_AS[ans]}।",
            "br_grandparent",
            {"g": p1},
        )

    # 3. Brother or sister from shared parents.
    for i, (a, b, c, _d) in enumerate(LETTERS):
        child = "son" if i % 2 == 0 else "daughter"
        parent = "mother" if i % 3 == 0 else "father"
        cgender = "daughter" if i % 2 == 0 else "son"
        ans = "brother" if child == "son" else "sister"
        br(
            rows,
            f"{a} is the {child} of {b}. {b} is the {parent} of {c}. {c} is the {cgender} of {b}. How is {a} related to {c}?",
            f"{a} হৈছে {b} ৰ {REL_AS[child]}। {b} হৈছে {c} ৰ {REL_AS[parent]}। {c} হৈছে {b} ৰ {REL_AS[cgender]}। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?",
            ans,
            f"{a} and {c} are both children of {b}, so {a} is {c}'s {ans}.",
            f"{a} আৰু {c} দুয়ো {b} ৰ সন্তান, সেয়ে {a} হৈছে {c} ৰ {REL_AS[ans]}।",
            "br_sibling",
            {"g": child},
        )

    # 4. Uncle or aunt.
    for i, (a, b, c, _d) in enumerate(LETTERS):
        arole = "brother" if i % 2 == 0 else "sister"
        brole = "father" if i % 3 == 0 else "mother"
        ans = "uncle" if arole == "brother" else "aunt"
        br(
            rows,
            f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. How is {a} related to {c}?",
            f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?",
            ans,
            f"{a} is {b}'s {arole} and {b} is {c}'s {brole}, so {a} is {c}'s {ans}.",
            f"{a} হৈছে {b} ৰ {REL_AS[arole]} আৰু {b} হৈছে {c} ৰ {REL_AS[brole]}, সেয়ে {a} হৈছে {c} ৰ {REL_AS[ans]}।",
            "br_uncle",
            {"g": arole},
        )

    # 5. Nephew or niece.
    for i, (a, b, c, _d) in enumerate(LETTERS):
        arole = "brother" if i % 2 == 0 else "sister"
        brole = "father" if i % 3 == 0 else "mother"
        cgender = "son" if i % 2 == 0 else "daughter"
        ans = "nephew" if cgender == "son" else "niece"
        br(
            rows,
            f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. {c} is the {cgender} of {b}. How is {c} related to {a}?",
            f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {c} হৈছে {b} ৰ {REL_AS[cgender]}। {c} ৰ সৈতে {a} ৰ সম্পৰ্ক কি?",
            ans,
            f"{a} is {b}'s {arole} and {b} is {c}'s {brole}, so {c} is {a}'s {ans}.",
            f"{a} হৈছে {b} ৰ {REL_AS[arole]} আৰু {b} হৈছে {c} ৰ {REL_AS[brole]}, সেয়ে {c} হৈছে {a} ৰ {REL_AS[ans]}।",
            "br_nephew",
            {"g": cgender},
        )

    # 6. Cousins through siblings.
    for i, (a, b, c, d) in enumerate(LETTERS):
        arole = "son" if i % 2 == 0 else "daughter"
        brole = "brother" if i % 3 == 0 else "sister"
        crole = "father" if i % 4 < 2 else "mother"
        br(
            rows,
            f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. {c} is the {crole} of {d}. How is {a} related to {d}?",
            f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {c} হৈছে {d} ৰ {REL_AS[crole]}। {a} ৰ সৈতে {d} ৰ সম্পৰ্ক কি?",
            "cousin",
            f"{a} is {b}'s child; {b} and {c} are siblings; {d} is {c}'s child. Therefore {a} and {d} are cousins.",
            f"{a} হৈছে {b} ৰ সন্তান; {b} আৰু {c} ভাই-ভগ্নী; {d} হৈছে {c} ৰ সন্তান। সেয়ে {a} আৰু {d} সম্পৰ্কীয় ভাই-ভগ্নী।",
            "br_cousin",
            {},
        )

    # 7. Grandchild.
    for i, (a, b, c, _d) in enumerate(LETTERS):
        arole = "son" if i % 2 == 0 else "daughter"
        brole = "daughter" if i % 3 == 0 else "son"
        ans = "grandson" if arole == "son" else "granddaughter"
        br(
            rows,
            f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. How is {a} related to {c}?",
            f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?",
            ans,
            f"{a} is {b}'s {arole} and {b} is {c}'s {brole}, so {a} is {c}'s {ans}.",
            f"{a} হৈছে {b} ৰ {REL_AS[arole]} আৰু {b} হৈছে {c} ৰ {REL_AS[brole]}, সেয়ে {a} হৈছে {c} ৰ {REL_AS[ans]}।",
            "br_grandchild",
            {"g": arole},
        )

    # 8. In-laws.
    for i, (a, b, c, _d) in enumerate(LETTERS):
        if i < 3:
            ans = "son-in-law"
            q_en = f"{a} is the husband of {b}. {b} is the daughter of {c}. How is {a} related to {c}?"
            q_as = f"{a} হৈছে {b} ৰ স্বামী। {b} হৈছে {c} ৰ কন্যা। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?"
            exp_en = f"{a} is {b}'s husband and {b} is {c}'s daughter, so {a} is {c}'s son-in-law."
            exp_as = f"{a} হৈছে {b} ৰ স্বামী আৰু {b} হৈছে {c} ৰ কন্যা, সেয়ে {a} হৈছে {c} ৰ জোঁৱাই।"
            kind = "br_inlaw"
            args = {"t": "son"}
        elif i < 6:
            ans = "daughter-in-law"
            q_en = f"{a} is the wife of {b}. {b} is the son of {c}. How is {a} related to {c}?"
            q_as = f"{a} হৈছে {b} ৰ পত্নী। {b} হৈছে {c} ৰ পুত্ৰ। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?"
            exp_en = f"{a} is {b}'s wife and {b} is {c}'s son, so {a} is {c}'s daughter-in-law."
            exp_as = f"{a} হৈছে {b} ৰ পত্নী আৰু {b} হৈছে {c} ৰ পুত্ৰ, সেয়ে {a} হৈছে {c} ৰ বোৱাৰী।"
            kind = "br_inlaw"
            args = {"t": "daughter"}
        elif i < 8:
            ans = "father-in-law"
            q_en = f"{a} is the father of {b}. {b} is the husband of {c}. How is {a} related to {c}?"
            q_as = f"{a} হৈছে {b} ৰ পিতৃ। {b} হৈছে {c} ৰ স্বামী। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?"
            exp_en = f"{a} is {b}'s father and {b} is {c}'s husband, so {a} is {c}'s father-in-law."
            exp_as = f"{a} হৈছে {b} ৰ পিতৃ আৰু {b} হৈছে {c} ৰ স্বামী, সেয়ে {a} হৈছে {c} ৰ শহুৰ।"
            kind = "br_inlaw"
            args = {"t": "father"}
        else:
            ans = "mother-in-law"
            q_en = f"{a} is the mother of {b}. {b} is the wife of {c}. How is {a} related to {c}?"
            q_as = f"{a} হৈছে {b} ৰ মাতৃ। {b} হৈছে {c} ৰ পত্নী। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?"
            exp_en = f"{a} is {b}'s mother and {b} is {c}'s wife, so {a} is {c}'s mother-in-law."
            exp_as = f"{a} হৈছে {b} ৰ মাতৃ আৰু {b} হৈছে {c} ৰ পত্নী, সেয়ে {a} হৈছে {c} ৰ শাহু।"
            kind = "br_inlaw"
            args = {"t": "mother"}
        br(rows, q_en, q_as, ans, exp_en, exp_as, kind, args)

    # 9. Three-generation chains.
    for i, (a, b, c, d) in enumerate(LETTERS):
        if i < 4:
            arole = "brother" if i % 2 == 0 else "sister"
            brole = "daughter" if i % 2 == 0 else "son"
            crole = "wife" if i % 2 == 0 else "husband"
            ans = "father" if crole == "wife" else "mother"
            br(
                rows,
                f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. {c} is the {crole} of {d}. How is {d} related to {a}?",
                f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {c} হৈছে {d} ৰ {REL_AS[crole]}। {a} ৰ সৈতে {d} ৰ সম্পৰ্ক কি?",
                ans,
                f"{b} is {c}'s {brole} and {c} is {d}'s {crole}, so {d} is {b}'s {ans}. Since {a} is {b}'s {arole}, {d} is also {a}'s {ans}.",
                f"{b} হৈছে {c} ৰ {REL_AS[brole]} আৰু {c} হৈছে {d} ৰ {REL_AS[crole]}, সেয়ে {d} হৈছে {b} ৰ {REL_AS[ans]}। {a} হৈছে {b} ৰ {REL_AS[arole]}, সেয়ে {d} হৈছে {a} ৰো {REL_AS[ans]}।",
                "br_complex",
                {"t": "parent", "g": ans},
            )
        elif i < 8:
            arole = "son" if i % 2 == 0 else "daughter"
            brole = "brother" if i % 2 == 0 else "sister"
            crole = "son" if i % 2 == 0 else "daughter"
            ans = "grandfather" if i % 2 == 0 else "grandmother"
            br(
                rows,
                f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. {c} is the {crole} of {d}. How is {d} related to {a}?",
                f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {c} হৈছে {d} ৰ {REL_AS[crole]}। {a} ৰ সৈতে {d} ৰ সম্পৰ্ক কি?",
                ans,
                f"{b} and {c} are siblings; {c} is {d}'s child, so {d} is {b}'s parent. Since {a} is {b}'s child, {d} is {a}'s {ans}.",
                f"{b} আৰু {c} ভাই-ভগ্নী; {c} হৈছে {d} ৰ সন্তান, সেয়ে {d} হৈছে {b} ৰ পিতৃ-মাতৃ। {a} হৈছে {b} ৰ সন্তান, সেয়ে {d} হৈছে {a} ৰ {REL_AS[ans]}।",
                "br_complex",
                {"t": "grand", "g": ans},
            )
        else:
            arole = "brother" if i % 2 == 0 else "sister"
            brole = "daughter" if i % 2 == 0 else "son"
            crole = "wife" if i % 2 == 0 else "husband"
            ans = "father" if crole == "wife" else "mother"
            br(
                rows,
                f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. {c} is the {crole} of {d}. How is {d} related to {a}?",
                f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {c} হৈছে {d} ৰ {REL_AS[crole]}। {a} ৰ সৈতে {d} ৰ সম্পৰ্ক কি?",
                ans,
                f"{b} is {c}'s {brole} and {c} is {d}'s {crole}, so {d} is {b}'s {ans}. Since {a} is {b}'s {arole}, {d} is also {a}'s {ans}.",
                f"{b} হৈছে {c} ৰ {REL_AS[brole]} আৰু {c} হৈছে {d} ৰ {REL_AS[crole]}, সেয়ে {d} হৈছে {b} ৰ {REL_AS[ans]}। {a} হৈছে {b} ৰ {REL_AS[arole]}, সেয়ে {d} হৈছে {a} ৰো {REL_AS[ans]}।",
                "br_complex",
                {"t": "parent", "g": ans},
            )

    # 10. Uncle/aunt and cousin chains.
    for i, (a, b, c, d) in enumerate(LETTERS):
        arole = "son" if i % 2 == 0 else "daughter"
        brole = "sister" if i % 2 == 0 else "brother"
        crole = "father" if i % 2 == 0 else "mother"
        if i < 5:
            ans = "uncle" if crole == "father" else "aunt"
            br(
                rows,
                f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. {c} is the {crole} of {d}. How is {c} related to {a}?",
                f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {c} হৈছে {d} ৰ {REL_AS[crole]}। {a} ৰ সৈতে {c} ৰ সম্পৰ্ক কি?",
                ans,
                f"{a} is {b}'s child; {b} and {c} are siblings; therefore {c} is {a}'s {ans}.",
                f"{a} হৈছে {b} ৰ সন্তান; {b} আৰু {c} ভাই-ভগ্নী; সেয়ে {c} হৈছে {a} ৰ {REL_AS[ans]}।",
                "br_complex2",
                {"t": "uncle", "g": crole},
            )
        else:
            br(
                rows,
                f"{a} is the {arole} of {b}. {b} is the {brole} of {c}. {c} is the {crole} of {d}. How is {d} related to {a}?",
                f"{a} হৈছে {b} ৰ {REL_AS[arole]}। {b} হৈছে {c} ৰ {REL_AS[brole]}। {c} হৈছে {d} ৰ {REL_AS[crole]}। {a} ৰ সৈতে {d} ৰ সম্পৰ্ক কি?",
                "cousin",
                f"{a} is {b}'s child; {b} and {c} are siblings; {d} is {c}'s child. Therefore {a} and {d} are cousins.",
                f"{a} হৈছে {b} ৰ সন্তান; {b} আৰু {c} ভাই-ভগ্নী; {d} হৈছে {c} ৰ সন্তান। সেয়ে {a} আৰু {d} সম্পৰ্কীয় ভাই-ভগ্নী।",
                "br_complex2",
                {"t": "cousin"},
            )

    return rows


# ---------------------------------------------------------------------------
# Direction sense
# ---------------------------------------------------------------------------

DIR_AS = {
    "north": "উত্তৰ",
    "south": "দক্ষিণ",
    "east": "পূৱ",
    "west": "পশ্চিম",
}
OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}
RIGHT = {"north": "east", "east": "south", "south": "west", "west": "north"}
LEFT = {v: k for k, v in RIGHT.items()}
ORDER = ["north", "east", "south", "west"]


def dist_opt(n):
    return (f"{n} km", f"{as_num(n)} কিমি")


def dir_opt(d):
    return word_opt(d, DIR_AS[d])


def turn(d, side):
    return RIGHT[d] if side == "right" else LEFT[d]


def rotate(d, degrees, cw=True):
    steps = (degrees // 90) * (1 if cw else -1)
    return ORDER[(ORDER.index(d) + steps) % 4]


def net_turn(a1, cw1, a2, cw2):
    net = (a1 if cw1 else -a1) + (a2 if cw2 else -a2)
    net %= 360
    if net > 180:
        net -= 360
    return net


def gen_direction():
    rows = []

    # 1. Same direction: distances add.
    pairs = [(3, 4), (5, 7), (6, 9), (8, 5), (4, 11), (7, 8), (9, 6), (12, 5), (10, 7), (13, 8)]
    dirs = ["north", "south", "east", "west", "north", "east", "south", "west", "north", "east"]
    for i, ((x, y), d) in enumerate(zip(pairs, dirs)):
        ans = x + y
        add(
            rows,
            f"A man walks {x} km {d} and then {y} km {d}. How far is he from the starting point?",
            f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ আৰু তাৰ পিছত {as_num(y)} কিমি {DIR_AS[d]}লৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত?",
            dist_opt(ans),
            [dist_opt(ans + 2), dist_opt(ans - 2), dist_opt(ans + 5)],
            f"Both legs are in the same direction, so the distance is {x} + {y} = {ans} km.",
            f"দুয়োটা পদক্ষেপ একে দিশত, সেয়ে দূৰত্ব {as_num(x)} + {as_num(y)} = {as_num(ans)} কিমি।",
            ("dir_sum", {"x": x, "y": y}),
        )

    # 2. Opposite directions: distances subtract.
    pairs = [(12, 5), (15, 6), (18, 7), (20, 9), (14, 8), (16, 9), (22, 7), (25, 10), (19, 6), (24, 11)]
    dirs = ["north", "south", "east", "west", "north", "east", "south", "west", "north", "east"]
    for (x, y), d in zip(pairs, dirs):
        ans = x - y
        add(
            rows,
            f"A man walks {x} km {d} and then {y} km {OPPOSITE[d]}. How far is he from the starting point?",
            f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ আৰু তাৰ পিছত {as_num(y)} কিমি {DIR_AS[OPPOSITE[d]]}লৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত?",
            dist_opt(ans),
            [dist_opt(x + y), dist_opt(ans + 3), dist_opt(ans - 2)],
            f"The second leg is opposite to the first, so the distance is {x} - {y} = {ans} km.",
            f"দ্বিতীয় পদক্ষেপ প্ৰথমটোৰ বিপৰীত দিশত, সেয়ে দূৰত্ব {as_num(x)} - {as_num(y)} = {as_num(ans)} কিমি।",
            ("dir_diff", {"x": x, "y": y}),
        )

    # 3. Right-angle distance using Pythagorean triples.
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17),
               (7, 24, 25), (12, 16, 20), (10, 24, 26), (20, 21, 29), (9, 40, 41)]
    dirs = ["north", "east", "south", "west", "north", "east", "south", "west", "north", "east"]
    for (x, y, c), d in zip(triples, dirs):
        d2 = RIGHT[d]
        add(
            rows,
            f"A man walks {x} km {d} and then {y} km {d2}. How far is he from the starting point?",
            f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ আৰু তাৰ পিছত {as_num(y)} কিমি {DIR_AS[d2]}লৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত?",
            dist_opt(c),
            [dist_opt(c + 1), dist_opt(c - 1), dist_opt(x + y)],
            f"The two legs are perpendicular, so distance = sqrt({x}² + {y}²) = sqrt({x*x + y*y}) = {c} km.",
            f"দুয়োটা পদক্ষেপ লম্ব, সেয়ে দূৰত্ব = বৰ্গমূল({as_num(x)}² + {as_num(y)}²) = বৰ্গমূল({as_num(x*x + y*y)}) = {as_num(c)} কিমি।",
            ("dir_pyth", {"x": x, "y": y}),
        )

    # 4. Final walking direction after a turn.
    starts = ["north", "east", "south", "west", "north", "south", "east", "west", "north", "east"]
    sides = ["right", "left", "right", "left", "left", "right", "left", "right", "right", "left"]
    for i, (d, side) in enumerate(zip(starts, sides)):
        ans = turn(d, side)
        x = 4 + i
        y = 3 + (i % 5)
        add(
            rows,
            f"A man walks {x} km {d}, then turns {side} and walks {y} km. Which direction is he walking now?",
            f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ খোজ কাঢ়ে, তাৰ পিছত {('সোঁফালে' if side == 'right' else 'বাওঁফালে')} ঘূৰি {as_num(y)} কিমি খোজ কাঢ়ে। এতিয়া তেওঁ কোন দিশলৈ আগবাঢ়িছে?",
            dir_opt(ans),
            [dir_opt(x) for x in ORDER if x != ans][:3],
            f"Facing {d}, a {side} turn takes him to {ans}.",
            f"{DIR_AS[d]}লৈ মুখ কৰি থাকোঁতে {('সোঁফালে' if side == 'right' else 'বাওঁফালে')} ঘূৰিলে তেওঁ {DIR_AS[ans]}লৈ যায়।",
            ("dir_turn", {"d": d, "side": side}),
        )

    # 5. Three legs: two cancel, distance is the middle leg.
    vals = [(3, 4), (5, 8), (6, 9), (7, 10), (4, 12), (8, 5), (9, 6), (10, 7), (12, 4), (11, 8)]
    dirs = ["north", "south", "east", "west", "north", "south", "east", "west", "north", "east"]
    for (x, y), d in zip(vals, dirs):
        back = OPPOSITE[d]
        side = RIGHT[d]
        add(
            rows,
            f"A man walks {x} km {d}, then {y} km {side}, and then {x} km {back}. How far is he from the starting point?",
            f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ, তাৰ পিছত {as_num(y)} কিমি {DIR_AS[side]}লৈ, আৰু তাৰ পিছত {as_num(x)} কিমি {DIR_AS[back]}লৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত?",
            dist_opt(y),
            [dist_opt(x), dist_opt(x + y), dist_opt(y + 2)],
            f"The first and third legs cancel, so the net displacement is {y} km {side}.",
            f"প্ৰথম আৰু তৃতীয় পদক্ষেপে এটা আনটো বাতিল কৰে, সেয়ে মুঠ সৰণ {as_num(y)} কিমি {DIR_AS[side]}।",
            ("dir_three_dist", {"x": x, "y": y, "d": d}),
        )

    # 6. Three legs: direction from start.
    vals = [(4, 6), (6, 9), (5, 12), (8, 7), (9, 5), (7, 10), (10, 4), (12, 8), (6, 11), (11, 6)]
    dirs = ["north", "south", "east", "west", "north", "south", "east", "west", "north", "east"]
    for (x, y), d in zip(vals, dirs):
        back = OPPOSITE[d]
        side = RIGHT[d]
        add(
            rows,
            f"A man walks {x} km {d}, then {y} km {side}, and then {x} km {back}. In which direction is he from the starting point?",
            f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ, তাৰ পিছত {as_num(y)} কিমি {DIR_AS[side]}লৈ, আৰু তাৰ পিছত {as_num(x)} কিমি {DIR_AS[back]}লৈ খোজ কাঢ়ে। আৰম্ভণি স্থানৰ পৰা তেওঁ কোন দিশত?",
            dir_opt(side),
            [dir_opt(x) for x in ORDER if x != side][:3],
            f"The first and third legs cancel, leaving a displacement of {y} km towards {side}.",
            f"প্ৰথম আৰু তৃতীয় পদক্ষেপ বাতিল হয়, বাকী থাকে {as_num(y)} কিমি {DIR_AS[side]}লৈ সৰণ।",
            ("dir_three_dir", {"x": x, "y": y, "d": d}),
        )

    # 7. Distance between two people walking perpendicularly.
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (7, 24, 25),
               (9, 12, 15), (12, 16, 20), (10, 24, 26), (20, 21, 29), (9, 40, 41)]
    dirs = ["north", "east", "south", "west", "north", "east", "south", "west", "north", "east"]
    for (x, y, c), d in zip(triples, dirs):
        d2 = RIGHT[d]
        add(
            rows,
            f"A man walks {x} km {d}. Another man walks {y} km {d2} from the same point. What is the distance between them?",
            f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ খোজ কাঢ়ে। আন এজনে একে স্থানৰ পৰা {as_num(y)} কিমি {DIR_AS[d2]}লৈ খোজ কাঢ়ে। তেওঁলোকৰ মাজত দূৰত্ব কিমান?",
            dist_opt(c),
            [dist_opt(c + 1), dist_opt(c - 1), dist_opt(x + y)],
            f"Their paths are perpendicular, so distance = sqrt({x}² + {y}²) = {c} km.",
            f"তেওঁলোকৰ পথ লম্ব, সেয়ে দূৰত্ব = বৰ্গমূল({as_num(x)}² + {as_num(y)}²) = {as_num(c)} কিমি।",
            ("dir_pyth", {"x": x, "y": y}),
        )

    # 8. Shadow direction at sunrise or sunset.
    shadow_cases = [
        ("sunrise", True, "সূৰ্যোদয়", "north"),
        ("sunset", False, "সূৰ্যাস্ত", "east"),
        ("dawn", True, "ভোৰ", "south"),
        ("dusk", False, "গধূলি", "west"),
        ("sunrise", True, "সূৰ্যোদয়", "east"),
        ("sunset", False, "সূৰ্যাস্ত", "north"),
        ("dawn", True, "ভোৰ", "west"),
        ("dusk", False, "গধূলি", "south"),
        ("sunrise", True, "সূৰ্যোদয়", "south"),
        ("sunset", False, "সূৰ্যাস্ত", "west"),
    ]
    for time_word, sunrise, time_as, d in shadow_cases:
        ans = "west" if sunrise else "east"
        add(
            rows,
            f"At {time_word}, a man is facing {d}. Which direction is his shadow?",
            f"{time_as}ৰ সময়ত এজন মানুহে {DIR_AS[d]}লৈ মুখ কৰি আছে। তেওঁৰ ছাঁ কোন দিশত পৰিব?",
            dir_opt(ans),
            [dir_opt(x) for x in ORDER if x != ans][:3],
            f"At {time_word} the sun is in the {'east' if sunrise else 'west'}, so the shadow falls towards the {ans}.",
            f"{time_as}ৰ সময়ত সূৰ্য {'পূৱ' if sunrise else 'পশ্চিম'}ত থাকে, সেয়ে ছাঁ {DIR_AS[ans]}লৈ পৰে।",
            ("dir_shadow", {"sunrise": sunrise}),
        )

    # 9. Two successive turns.
    turns = [(90, True, 180, False), (90, False, 90, False), (180, True, 90, True),
             (90, True, 90, True), (270, True, 90, False), (180, False, 90, True),
             (90, False, 180, True), (270, False, 90, True), (180, True, 270, False),
             (90, True, 270, True)]
    starts = ["north", "east", "south", "west", "north", "south", "east", "west", "north", "east"]
    for d, (a1, cw1, a2, cw2) in zip(starts, turns):
        ans = rotate(rotate(d, a1, cw1), a2, cw2)
        net = net_turn(a1, cw1, a2, cw2)
        if net == 0:
            exp_en = f"Starting from {d}, the two turns cancel, so he still faces {ans}."
            exp_as = f"{DIR_AS[d]}ৰ পৰা দুয়োটা ঘূৰণে এটা আনটো বাতিল কৰে, সেয়ে তেওঁ এতিয়াও {DIR_AS[ans]}লৈ মুখ কৰি আছে।"
        else:
            word = "clockwise" if net > 0 else "anticlockwise"
            word_as = "ঘড়ীৰ দিশে" if net > 0 else "ঘড়ীৰ বিপৰীত দিশে"
            exp_en = f"Starting from {d}, the two turns give a net rotation of {abs(net)}° {word}, so he faces {ans}."
            exp_as = f"{DIR_AS[d]}ৰ পৰা দুয়োটা ঘূৰণৰ মুঠ ঘূৰণ {as_num(abs(net))}° {word_as}, সেয়ে তেওঁ {DIR_AS[ans]}লৈ মুখ কৰি আছে।"
        add(
            rows,
            f"A man is facing {d}. He turns {a1}° {'clockwise' if cw1 else 'anticlockwise'} and then {a2}° {'clockwise' if cw2 else 'anticlockwise'}. Which direction is he facing now?",
            f"এজন মানুহে {DIR_AS[d]}লৈ মুখ কৰি আছে। তেওঁ {as_num(a1)}° {'ঘড়ীৰ দিশে' if cw1 else 'ঘড়ীৰ বিপৰীত দিশে'} ঘূৰে আৰু তাৰ পিছত {as_num(a2)}° {'ঘড়ীৰ দিশে' if cw2 else 'ঘড়ীৰ বিপৰীত দিশে'} ঘূৰে। এতিয়া তেওঁ কোন দিশলৈ মুখ কৰি আছে?",
            dir_opt(ans),
            [dir_opt(x) for x in ORDER if x != ans][:3],
            exp_en,
            exp_as,
            ("dir_turns", {"d": d, "a1": a1, "cw1": cw1, "a2": a2, "cw2": cw2}),
        )

    # 10. Four legs returning or leaving a net displacement.
    vals = [(4, 3), (6, 5), (8, 7), (5, 9), (7, 4), (9, 8), (10, 6), (12, 5), (6, 11), (8, 13)]
    for i, (x, y) in enumerate(vals):
        d = ["north", "south", "east", "west", "north", "south", "east", "west", "north", "east"][i]
        back = OPPOSITE[d]
        side = RIGHT[d]
        side_back = OPPOSITE[side]
        if i % 2 == 0:
            ans = 0
            q = f"A man walks {x} km {d}, {y} km {side}, {x} km {back} and {y} km {side_back}. How far is he from the starting point?"
            qa = f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ, {as_num(y)} কিমি {DIR_AS[side]}লৈ, {as_num(x)} কিমি {DIR_AS[back]}লৈ আৰু {as_num(y)} কিমি {DIR_AS[side_back]}লৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত?"
            exp = f"The four legs form a closed rectangle, so he returns to the starting point: 0 km."
            expa = f"চাৰিওটা পদক্ষেপে এটা বন্ধ আয়ত গঠন কৰে, সেয়ে তেওঁ আৰম্ভণি স্থানলৈ ঘূৰি আহে: 0 কিমি।"
        else:
            ans = abs(x - y)
            q = f"A man walks {x} km {d}, {y} km {side}, {x} km {back} and {x} km {side_back}. How far is he from the starting point?"
            qa = f"এজন মানুহে {as_num(x)} কিমি {DIR_AS[d]}লৈ, {as_num(y)} কিমি {DIR_AS[side]}লৈ, {as_num(x)} কিমি {DIR_AS[back]}লৈ আৰু {as_num(x)} কিমি {DIR_AS[side_back]}লৈ খোজ কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত?"
            exp = f"The vertical legs cancel; the net horizontal displacement is |{y} - {x}| = {ans} km."
            expa = f"উলম্ব পদক্ষেপবোৰ বাতিল হয়; অনুভূমিক মুঠ সৰণ |{as_num(y)} - {as_num(x)}| = {as_num(ans)} কিমি।"
        add(
            rows,
            q,
            qa,
            dist_opt(ans),
            [dist_opt(ans + 2), dist_opt(ans + 4), dist_opt(x + y)],
            exp,
            expa,
            ("dir_net", {"x": x, "y": y, "mode": "closed" if i % 2 == 0 else "open"}),
        )

    return rows


# ---------------------------------------------------------------------------
# Ranking and ordering
# ---------------------------------------------------------------------------

NAMES = [
    ("Ravi", "ৰবি"), ("Sita", "সীতা"), ("Amit", "অমিত"), ("Meena", "মীনা"),
    ("Raj", "ৰাজ"), ("Kavita", "কবিতা"), ("Sunil", "সুনিল"), ("Anita", "অনিতা"),
    ("Vikram", "বিক্ৰম"), ("Priya", "প্ৰিয়া"),
]


def nm(i):
    return NAMES[i % len(NAMES)]


def ordinal(n):
    n = int(n)
    if 10 <= n % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def nw(ans, cands):
    out = []
    for c in cands:
        if c != ans and c > 0 and c not in out:
            out.append(c)
    step = 1
    while len(out) < 3:
        for c in (ans + step, ans - step):
            if c > 0 and c != ans and c not in out:
                out.append(c)
                if len(out) == 3:
                    break
        step += 1
    return [num_opt(c) for c in out[:3]]


def gen_ranking():
    rows = []

    # 1. Total from top and bottom ranks.
    for i in range(10):
        a, a_as = nm(i)
        top = 6 + i
        bottom = 14 + 2 * i
        ans = top + bottom - 1
        add(
            rows,
            f"In a class, {a} is {ordinal(top)} from the top and {ordinal(bottom)} from the bottom. How many students are in the class?",
            f"এখন শ্ৰেণীত {a_as} ওপৰৰ পৰা {as_num(top)}তম আৰু তলৰ পৰা {as_num(bottom)}তম। শ্ৰেণীত মুঠ কিমান ছাত্ৰ আছে?",
            num_opt(ans),
            nw(ans, [ans + 1, ans - 1, top + bottom]),
            f"Total = {top} + {bottom} - 1 = {ans} students.",
            f"মুঠ = {as_num(top)} + {as_num(bottom)} - 1 = {as_num(ans)} জন ছাত্ৰ।",
            ("rank_total", {"top": top, "bottom": bottom}),
        )

    # 2. Top rank from total and bottom rank.
    for i in range(10):
        a, a_as = nm(i + 1)
        total = 30 + 3 * i
        bottom = 5 + i
        ans = total - bottom + 1
        add(
            rows,
            f"In a class of {total} students, {a} is {ordinal(bottom)} from the bottom. What is {a}'s rank from the top?",
            f"{as_num(total)} জন ছাত্ৰৰ শ্ৰেণীত {a_as} তলৰ পৰা {as_num(bottom)}তম। ওপৰৰ পৰা {a_as}ৰ স্থান কিমান?",
            num_opt(ans),
            nw(ans, [ans + 2, ans - 2, bottom]),
            f"Rank from top = {total} - {bottom} + 1 = {ans}.",
            f"ওপৰৰ পৰা স্থান = {as_num(total)} - {as_num(bottom)} + 1 = {as_num(ans)}।",
            ("rank_top", {"total": total, "bottom": bottom}),
        )

    # 3. Bottom rank from total and top rank.
    for i in range(10):
        a, a_as = nm(i + 2)
        total = 35 + 2 * i
        top = 6 + i
        ans = total - top + 1
        add(
            rows,
            f"In a class of {total} students, {a} is {ordinal(top)} from the top. What is {a}'s rank from the bottom?",
            f"{as_num(total)} জন ছাত্ৰৰ শ্ৰেণীত {a_as} ওপৰৰ পৰা {as_num(top)}তম। তলৰ পৰা {a_as}ৰ স্থান কিমান?",
            num_opt(ans),
            nw(ans, [ans + 2, ans - 1, top]),
            f"Rank from bottom = {total} - {top} + 1 = {ans}.",
            f"তলৰ পৰা স্থান = {as_num(total)} - {as_num(top)} + 1 = {as_num(ans)}।",
            ("rank_bottom", {"total": total, "top": top}),
        )

    # 4. Number between two ranks.
    for i in range(10):
        a, a_as = nm(i)
        b, b_as = nm(i + 1)
        t1 = 4 + i
        t2 = t1 + 3 + i
        ans = t2 - t1 - 1
        add(
            rows,
            f"In a class, {a} is {ordinal(t1)} from the top and {b} is {ordinal(t2)} from the top. How many students are between them?",
            f"এখন শ্ৰেণীত {a_as} ওপৰৰ পৰা {as_num(t1)}তম আৰু {b_as} ওপৰৰ পৰা {as_num(t2)}তম। তেওঁলোকৰ মাজত কিমান ছাত্ৰ আছে?",
            num_opt(ans),
            nw(ans, [ans + 1, ans + 2, t2 - t1]),
            f"Students between = {t2} - {t1} - 1 = {ans}.",
            f"মাজত থকা ছাত্ৰ = {as_num(t2)} - {as_num(t1)} - 1 = {as_num(ans)}।",
            ("rank_between", {"t1": t1, "t2": t2}),
        )

    # 5. New top rank after interchange.
    for i in range(10):
        a, a_as = nm(i + 2)
        b, b_as = nm(i + 3)
        t1 = 5 + i
        t2 = 8 + i
        add(
            rows,
            f"In a class, {a} is {ordinal(t1)} from the top and {b} is {ordinal(t2)} from the top. If they interchange their positions, what is {a}'s new rank from the top?",
            f"এখন শ্ৰেণীত {a_as} ওপৰৰ পৰা {as_num(t1)}তম আৰু {b_as} ওপৰৰ পৰা {as_num(t2)}তম। তেওঁলোকে স্থান সলনি কৰিলে {a_as}ৰ নতুন স্থান ওপৰৰ পৰা কিমান হ'ব?",
            num_opt(t2),
            nw(t2, [t1, t2 + 1, t2 - 1]),
            f"After the interchange, {a} takes {b}'s old position, which is {ordinal(t2)} from the top.",
            f"স্থান সলনি কৰাৰ পিছত {a_as} এ {b_as}ৰ পুৰণি স্থান পায়, যি ওপৰৰ পৰা {as_num(t2)}তম।",
            ("rank_swap_top", {"t1": t1, "t2": t2}),
        )

    # 6. New rank after students above leave.
    for i in range(10):
        a, a_as = nm(i + 4)
        top = 10 + i
        k = 2 + (i % 4)
        ans = top - k
        add(
            rows,
            f"In a class, {a} is {ordinal(top)} from the top. If {k} students above {a} leave the class, what is {a}'s new rank from the top?",
            f"এখন শ্ৰেণীত {a_as} ওপৰৰ পৰা {as_num(top)}তম। যদি {a_as}ৰ ওপৰৰ {as_num(k)} জন ছাত্ৰ শ্ৰেণী এৰি যায়, তেন্তে {a_as}ৰ নতুন স্থান ওপৰৰ পৰা কিমান হ'ব?",
            num_opt(ans),
            nw(ans, [top + k, ans + 1, ans - 1]),
            f"When {k} students above leave, {a} moves up by {k}: {top} - {k} = {ans}.",
            f"{as_num(k)} জন ওপৰৰ ছাত্ৰ আঁতৰিলে {a_as} {as_num(k)} স্থান ওপৰলৈ যায়: {as_num(top)} - {as_num(k)} = {as_num(ans)}।",
            ("rank_leave", {"top": top, "k": k}),
        )

    # 7. Rank below a given rank.
    for i in range(10):
        a, a_as = nm(i + 5)
        b, b_as = nm(i + 6)
        top = 6 + i
        k = 2 + (i % 5)
        total = top + k + 5
        ans = top + k
        add(
            rows,
            f"In a class of {total} students, {a} is {ordinal(top)} from the top. {b} is {k} places below {a}. What is {b}'s rank from the top?",
            f"{as_num(total)} জন ছাত্ৰৰ শ্ৰেণীত {a_as} ওপৰৰ পৰা {as_num(top)}তম। {b_as} {a_as}ৰ {as_num(k)} স্থান তলত। ওপৰৰ পৰা {b_as}ৰ স্থান কিমান?",
            num_opt(ans),
            nw(ans, [top - k, ans + 1, ans - 1]),
            f"{b}'s rank = {a}'s rank + {k} = {top} + {k} = {ans}.",
            f"{b_as}ৰ স্থান = {a_as}ৰ স্থান + {as_num(k)} = {as_num(top)} + {as_num(k)} = {as_num(ans)}।",
            ("rank_below", {"top": top, "k": k}),
        )

    # 8. Middle position in a row.
    for i in range(10):
        total = 21 + 2 * i
        ans = (total + 1) // 2
        add(
            rows,
            f"In a row of {total} students, what is the position of the student exactly in the middle?",
            f"{as_num(total)} জন ছাত্ৰৰ শাৰীত ঠিক মাজত থকা ছাত্ৰৰ স্থান কিমান?",
            num_opt(ans),
            nw(ans, [ans + 1, ans - 1, total - ans]),
            f"For an odd number {total}, the middle position is ({total} + 1) / 2 = {ans}.",
            f"অযুগ্ম সংখ্যা {as_num(total)} ৰ বাবে মাজৰ স্থান ({as_num(total)} + 1) / 2 = {as_num(ans)}।",
            ("rank_middle", {"total": total}),
        )

    # 9. Total in a row from left and right ranks.
    for i in range(10):
        a, a_as = nm(i + 7)
        left = 4 + i
        right = 9 + i
        ans = left + right - 1
        add(
            rows,
            f"In a row, {a} is {ordinal(left)} from the left and {ordinal(right)} from the right. How many students are in the row?",
            f"এখন শাৰীত {a_as} বাওঁফালৰ পৰা {as_num(left)}তম আৰু সোঁফালৰ পৰা {as_num(right)}তম। শাৰীত মুঠ কিমান ছাত্ৰ আছে?",
            num_opt(ans),
            nw(ans, [ans + 1, ans - 1, left + right]),
            f"Total = {left} + {right} - 1 = {ans} students.",
            f"মুঠ = {as_num(left)} + {as_num(right)} - 1 = {as_num(ans)} জন ছাত্ৰ।",
            ("rank_row_total", {"left": left, "right": right}),
        )

    # 10. New bottom rank after interchange.
    for i in range(10):
        a, a_as = nm(i + 8)
        b, b_as = nm(i + 9)
        total = 30 + 2 * i
        t1 = 5 + i
        t2 = 8 + i
        ans = total - t2 + 1
        add(
            rows,
            f"In a class of {total} students, {a} is {ordinal(t1)} from the top and {b} is {ordinal(t2)} from the top. If they interchange their positions, what is {a}'s new rank from the bottom?",
            f"{as_num(total)} জন ছাত্ৰৰ শ্ৰেণীত {a_as} ওপৰৰ পৰা {as_num(t1)}তম আৰু {b_as} ওপৰৰ পৰা {as_num(t2)}তম। তেওঁলোকে স্থান সলনি কৰিলে তলৰ পৰা {a_as}ৰ নতুন স্থান কিমান হ'ব?",
            num_opt(ans),
            nw(ans, [total - t1 + 1, ans + 1, ans - 1]),
            f"After the interchange, {a} is {ordinal(t2)} from the top. Rank from bottom = {total} - {t2} + 1 = {ans}.",
            f"স্থান সলনি কৰাৰ পিছত {a_as} ওপৰৰ পৰা {as_num(t2)}তম। তলৰ পৰা স্থান = {as_num(total)} - {as_num(t2)} + 1 = {as_num(ans)}।",
            ("rank_swap_bottom", {"total": total, "t1": t1, "t2": t2}),
        )

    return rows


if __name__ == "__main__":
    write_bank("blood-relations", gen_blood())
    write_bank("direction-sense", gen_direction())
    write_bank("ranking-ordering", gen_ranking())
