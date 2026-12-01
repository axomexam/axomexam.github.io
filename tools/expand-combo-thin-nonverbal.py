#!/usr/bin/env python3
"""Bring the four thin Combo non-verbal leaves up to 120 items.

Mirror/water images, paper folding and embedded figures already have enough
unique published items across the harder banks. Figure matrix has only 66, so
the remaining cells are generated as fresh 3 x 3 matrices with deterministic
answers.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys_path = os.path.join(ROOT, "tools")
import sys

sys.path.insert(0, sys_path)
import nv_shapes as S

spec = importlib.util.spec_from_file_location(
    "expand120", os.path.join(ROOT, "tools", "expand-combo-reasoning-120.py")
)
expand120 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(expand120)

TARGET = 120
COMBO = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "non-verbal-reasoning")

SOURCES = {
    "mirror-water-images": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/mirror-water-images",
        "assam-police/logical-reasoning/non-verbal-reasoning/mirror-water-image",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/mirror-water-image",
        "rrb-ntpc/reasoning/non-verbal-reasoning/mirror-water-image",
        "dhs-dme-technical/logical-reasoning/non-verbal-reasoning/mirror-water-image",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/mirror-water-image",
    ],
    "paper-folding-cutting": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/paper-folding-cutting",
        "assam-police/logical-reasoning/non-verbal-reasoning/paper-folding-cutting",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/paper-folding-cutting",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/paper-folding-cutting",
    ],
    "embedded-figures": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/embedded-figures",
        "assam-police/logical-reasoning/non-verbal-reasoning/embedded-figures",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/embedded-figures",
        "rrb-ntpc/reasoning/non-verbal-reasoning/embedded-figures",
        "dhs-dme-technical/logical-reasoning/non-verbal-reasoning/embedded-figures",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/embedded-figures",
    ],
    "figure-matrix": [],
}

AS_SHAPE = expand120.AS_SHAPE
Q_EN = "Study the 3 x 3 matrix and choose the figure that should replace the question mark."
Q_AS = "৩ × ৩ মেট্ৰিক্সটো অধ্যয়ন কৰি প্ৰশ্নবোধক চিহ্নৰ ঠাইত বহিবলগীয়া চিত্ৰটো বাছনি কৰক।"
SLOTS = [0, 1, 2, 3, 2, 1, 0, 3, 1, 2, 3, 0]

OUTER = {
    "star": S.star(),
    "diamond": S.DIAMOND,
    "hexagon": S.regular(6),
}
INNER = {
    "triangle": S.regular(3),
    "square": S.SQUARE,
    "pentagon": S.regular(5),
    "hexagon": S.regular(6),
}


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def has_fig(q):
    return bool(str(q.get("fig") or "").strip())


def valid(q):
    if not q.get("q", {}).get("en") or not q.get("q", {}).get("as"):
        return False
    if not q.get("explanation", {}).get("en") or not q.get("explanation", {}).get("as"):
        return False
    if not has_fig(q):
        return False
    opts = q.get("options") or []
    if len(opts) != 4 or not isinstance(q.get("correct"), int) or not 0 <= q["correct"] < 4:
        return False
    figs = []
    for opt in opts:
        if not isinstance(opt, dict) or not str(opt.get("fig") or "").strip():
            return False
        figs.append(opt["fig"])
    return len(set(figs)) == 4


def key_for(q):
    return (expand120.norm(q["q"]["en"]), expand120.norm(q["fig"]))


def descriptions_unique(q, leaf):
    tmp = copy.deepcopy(q)
    expand120.enrich_options(tmp, leaf)
    vals = [o["en"] for o in tmp["options"]]
    return len(set(vals)) == 4 and vals.count(vals[tmp["correct"]]) == 1


def merge_sources(leaf):
    items = []
    seen = set()
    for rel in SOURCES[leaf]:
        path = os.path.join(ROOT, "data", "exams", rel, "question-001.json")
        if not os.path.exists(path):
            continue
        for q in load(path):
            if not valid(q):
                continue
            k = key_for(q)
            if k in seen:
                continue
            if not descriptions_unique(q, leaf):
                continue
            seen.add(k)
            items.append(copy.deepcopy(q))
            if len(items) == TARGET:
                return items, seen
    return items, seen


def scale_pts(pts, factor=0.45):
    return [(50 + (x - 50) * factor, 50 + (y - 50) * factor) for x, y in pts]


def combo_tile(outer, inner):
    return S.poly(outer) + S.poly(scale_pts(inner))


def dots_tile(base, count):
    body = S.poly(base)
    for i in range(count):
        body += S.dot(28 + 18 * i, 82, 5)
    return body


def matrix(cells):
    parts = []
    for i, inner in enumerate(cells):
        r, c = divmod(i, 3)
        x, y = 2 + c * 32, 2 + r * 32
        if inner is None:
            parts.append(
                f'<rect x="{x}" y="{y}" width="30" height="30" fill="#f8fafc" '
                f'stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 3"/>'
            )
        else:
            parts.append(
                f'<rect x="{x}" y="{y}" width="30" height="30" fill="none" '
                f'stroke="{S.LIGHT}" stroke-width="1.2"/>'
            )
            parts.append(S.g(inner, f"translate({x} {y}) scale(0.3)"))
    return S.svg("".join(parts), 132)


def option_rows(correct, wrongs, slot):
    opts = [correct] + [w for w in wrongs if w != correct]
    if len(opts) != 4:
        raise ValueError("need four distinct options")
    picked = opts.pop(0)
    opts.insert(slot, picked)
    return opts


def add_matrix_rows(rows, outer_order, inner_order, variant):
    for blank in range(9):
        r, c = divmod(blank, 3)
        cells = [
            None if i == blank else combo_tile(outer_order[i // 3], inner_order[i % 3])
            for i in range(9)
        ]
        answer = combo_tile(outer_order[r], inner_order[c])
        wrongs = [
            combo_tile(outer_order[r], inner_order[(c + 1) % 3]),
            combo_tile(outer_order[(r + 1) % 3], inner_order[c]),
            combo_tile(outer_order[(r + 2) % 3], inner_order[(c + 2) % 3]),
        ]
        exp_en = (
            f"The outer shape is fixed for each row and the inner shape is fixed for each column: "
            f"row {r + 1} has a {variant['outer_names'][r]}, column {c + 1} has a "
            f"{variant['inner_names'][c]}. The missing cell therefore shows a "
            f"{variant['inner_names'][c]} inside a {variant['outer_names'][r]}."
        )
        exp_as = (
            f"প্ৰতিটো শাৰীত বাহিৰৰ আকৃতি একে থাকে আৰু প্ৰতিটো স্তম্ভত ভিতৰৰ আকৃতি একে থাকে: "
            f"{r + 1} নম্বৰ শাৰীত {AS_SHAPE[variant['outer_names'][r]]}, "
            f"{c + 1} নম্বৰ স্তম্ভত {AS_SHAPE[variant['inner_names'][c]]}। "
            f"সেয়ে অনুপস্থিত ঘৰত {AS_SHAPE[variant['outer_names'][r]]}ৰ ভিতৰত "
            f"{AS_SHAPE[variant['inner_names'][c]]} থাকিব।"
        )
        rows.append(
            {
                "stem": Q_EN,
                "stem_as": Q_AS,
                "fig": matrix(cells),
                "options": option_rows(answer, wrongs, SLOTS[len(rows) % len(SLOTS)]),
                "correct": SLOTS[len(rows) % len(SLOTS)],
                "exp_en": exp_en,
                "exp_as": exp_as,
            }
        )


def add_dot_rows(rows, base_order, base_names):
    for blank in range(9):
        r, c = divmod(blank, 3)
        cells = [None if i == blank else dots_tile(base_order[i // 3], i % 3 + 1) for i in range(9)]
        answer = dots_tile(base_order[r], c + 1)
        wrongs = [dots_tile(base_order[r], n) for n in (1, 2, 3, 4) if n != c + 1]
        dot_word = "dot" if c + 1 == 1 else "dots"
        exp_en = (
            f"The base shape is fixed for each row and the number of dots rises by one across each "
            f"row: row {r + 1} has a {base_names[r]}, and column {c + 1} has {c + 1} {dot_word}. "
            f"The missing cell therefore has {c + 1} {dot_word}."
        )
        exp_as = (
            f"প্ৰতিটো শাৰীত মূল আকৃতি একে থাকে আৰু বাওঁৰপৰা সোঁলৈ টোপোলাৰ সংখ্যা এটাকৈ বাঢ়ে: "
            f"{r + 1} নম্বৰ শাৰীত {AS_SHAPE[base_names[r]]}, {c + 1} নম্বৰ স্তম্ভত "
            f"{expand120.as_num(c + 1)} টা টোপোলা। সেয়ে অনুপস্থিত ঘৰত {expand120.as_num(c + 1)} টা টোপোলা থাকিব।"
        )
        rows.append(
            {
                "stem": Q_EN,
                "stem_as": Q_AS,
                "fig": matrix(cells),
                "options": option_rows(answer, wrongs, SLOTS[len(rows) % len(SLOTS)]),
                "correct": SLOTS[len(rows) % len(SLOTS)],
                "exp_en": exp_en,
                "exp_as": exp_as,
            }
        )


def row_to_item(row):
    return {
        "q": {"en": row["stem"], "as": row["stem_as"]},
        "fig": row["fig"],
        "options": [{"fig": fig if str(fig).lstrip().lower().startswith("<svg") else S.svg(fig)} for fig in row["options"]],
        "correct": row["correct"],
        "explanation": {"en": row["exp_en"], "as": row["exp_as"]},
    }


def add_shade_rows(rows, shape_order, shape_names):
    for blank in range(9):
        r, c = divmod(blank, 3)
        cells = [
            None if i == blank else S.poly(shape_order[i // 3], i % 3 == 1)
            for i in range(9)
        ]
        answer = S.poly(shape_order[r], c == 1)
        wrongs = [
            S.poly(shape_order[r], c != 1),
            S.poly(shape_order[(r + 1) % 3], c == 1),
            S.poly(shape_order[(r + 2) % 3], c != 1),
        ]
        exp_en = (
            f"Each row keeps one shape and the middle column is shaded: row {r + 1} has a "
            f"{shape_names[r]}, and column {c + 1} is {'shaded' if c == 1 else 'plain'}. "
            f"The missing cell is therefore {'shaded' if c == 1 else 'plain'}."
        )
        exp_as = (
            f"প্ৰতিটো শাৰীত এটা আকৃতি থাকে আৰু মাজৰ স্তম্ভটো ৰঙীন: {r + 1} নম্বৰ শাৰীত "
            f"{AS_SHAPE[shape_names[r]]}, {c + 1} নম্বৰ স্তম্ভটো "
            f"{'ৰঙীন' if c == 1 else 'ৰঙহীন'}। সেয়ে অনুপস্থিত ঘৰটো "
            f"{'ৰঙীন' if c == 1 else 'ৰঙহীন'}।"
        )
        rows.append(
            {
                "stem": Q_EN,
                "stem_as": Q_AS,
                "fig": matrix(cells),
                "options": option_rows(answer, wrongs, SLOTS[len(rows) % len(SLOTS)]),
                "correct": SLOTS[len(rows) % len(SLOTS)],
                "exp_en": exp_en,
                "exp_as": exp_as,
            }
        )


def generated_matrix_rows(seen):
    rows = []
    a_variants = [
        (["star", "diamond", "hexagon"], ["triangle", "square", "pentagon"]),
        (["hexagon", "star", "diamond"], ["square", "pentagon", "hexagon"]),
        (["diamond", "hexagon", "star"], ["pentagon", "triangle", "square"]),
    ]
    for outer_names, inner_names in a_variants:
        variant = {"outer_names": outer_names, "inner_names": inner_names}
        add_matrix_rows(rows, [OUTER[n] for n in outer_names], [INNER[n] for n in inner_names], variant)
    b_variants = [
        ["star", "diamond", "hexagon"],
        ["diamond", "hexagon", "star"],
        ["hexagon", "star", "diamond"],
        ["star", "hexagon", "diamond"],
        ["diamond", "star", "hexagon"],
        ["hexagon", "diamond", "star"],
    ]
    for base_names in b_variants:
        add_dot_rows(rows, [OUTER[n] for n in base_names], base_names)
    c_variants = [
        ["star", "diamond", "hexagon"],
        ["diamond", "hexagon", "star"],
        ["hexagon", "star", "diamond"],
        ["star", "hexagon", "diamond"],
        ["diamond", "star", "hexagon"],
        ["hexagon", "diamond", "star"],
    ]
    for shape_names in c_variants:
        add_shade_rows(rows, [OUTER[n] for n in shape_names], shape_names)
    out = []
    for row in rows:
        k = (expand120.norm(row["stem"]), expand120.norm(row["fig"]))
        if k in seen:
            continue
        seen.add(k)
        out.append(row_to_item(row))
    return out


def write_leaf(leaf, items):
    for n, q in enumerate(items, 1):
        q["id"] = f"{leaf}-{n:03d}"
        q.pop("leaf", None)
        expand120.enrich_options(q, leaf)
    if len(items) != TARGET:
        raise SystemExit(f"{leaf}: only {len(items)} items")
    seen = set()
    for q in items:
        k = key_for(q)
        if k in seen:
            raise SystemExit(f"{leaf}: duplicate {k}")
        seen.add(k)
        if not q["q"]["en"] or not q["q"]["as"]:
            raise SystemExit(f"{leaf}: missing stem")
        if not q["explanation"]["en"] or not q["explanation"]["as"]:
            raise SystemExit(f"{leaf}: missing explanation")
        if len(q["options"]) != 4:
            raise SystemExit(f"{leaf}: bad option count")
        if not 0 <= q["correct"] < 4:
            raise SystemExit(f"{leaf}: bad key")
        for opt in q["options"]:
            if not opt.get("en") or not opt.get("as"):
                raise SystemExit(f"{leaf}: empty option text")
    path = os.path.join(COMBO, leaf, "question-001.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(items, fh, ensure_ascii=False, indent=2)
    print(f"{leaf}: {len(items)} items")


def main():
    for leaf in ("mirror-water-images", "paper-folding-cutting", "embedded-figures"):
        items, seen = merge_sources(leaf)
        if len(items) < TARGET:
            raise SystemExit(f"{leaf}: only {len(items)} unique source items")
        write_leaf(leaf, items[:TARGET])

    items, seen = merge_sources("figure-matrix")
    extra = generated_matrix_rows(seen)
    items.extend(extra)
    write_leaf("figure-matrix", items[:TARGET])


if __name__ == "__main__":
    main()
