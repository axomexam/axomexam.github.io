#!/usr/bin/env python3
"""Expand the nine new Assam Police Combo reasoning topics to 120 items each.

The existing Combo bank is kept first, then unique items are pulled from the
harder published banks (DHS/DME technical, RRB NTPC, ADRE Grade III/IV and
Assam Police AB & UB). Non-verbal picture options get a short bilingual
description so the answer line never shows only A/B/C/D.
"""

import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMBO = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning")
TARGET = 120
AS_DIGITS = str.maketrans("0123456789", "0123456789")
EN_LETTERS = "ABCD"

VERBAL = {
    "clock-calendar": [
        "assam-police-combo/logical-reasoning/verbal-reasoning/clock-calendar",
        "dhs-dme-technical/logical-reasoning/verbal-reasoning/clock-calendar",
        "rrb-ntpc/reasoning/verbal-reasoning/clock-calendar",
        "adre-grade-3/logical-reasoning/verbal-reasoning/clock-calendar",
        "adre-grade-4/logical-reasoning/verbal-reasoning/clock-calendar",
        "assam-police/logical-reasoning/verbal-reasoning/clock-calendar",
    ],
    "mathematical-operations": [
        "assam-police-combo/logical-reasoning/verbal-reasoning/mathematical-operations",
        "dhs-dme-technical/logical-reasoning/verbal-reasoning/mathematical-operations",
        "rrb-ntpc/reasoning/verbal-reasoning/mathematical-operations",
        "adre-grade-3/logical-reasoning/verbal-reasoning/mathematical-operations",
        "adre-grade-4/logical-reasoning/verbal-reasoning/mathematical-operations",
        "assam-police/logical-reasoning/verbal-reasoning/mathematical-operations",
    ],
    "word-formation-dictionary": [
        "assam-police-combo/logical-reasoning/verbal-reasoning/word-formation-dictionary",
        "adre-grade-3/logical-reasoning/verbal-reasoning/word-formation-dictionary",
        "adre-grade-4/logical-reasoning/verbal-reasoning/word-formation-dictionary",
        "assam-police/logical-reasoning/verbal-reasoning/word-formation-dictionary",
    ],
}

NON_VERBAL = {
    "counting-figures": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/counting-figures",
        "dhs-dme-technical/logical-reasoning/non-verbal-reasoning/counting-figures",
        "rrb-ntpc/reasoning/non-verbal-reasoning/counting-figures",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/counting-figures",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/counting-figures",
        "assam-police/logical-reasoning/non-verbal-reasoning/counting-figures",
    ],
    "cubes-dice": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/cubes-dice",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/cubes-dice",
        "assam-police/logical-reasoning/non-verbal-reasoning/cubes-dice",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/cubes-dice",
    ],
    "figure-analogy": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-analogy",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-analogy",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-analogy",
        "assam-police/logical-reasoning/non-verbal-reasoning/figure-analogy",
    ],
    "figure-classification": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-classification",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-classification",
        "assam-police/logical-reasoning/non-verbal-reasoning/figure-classification",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-classification",
    ],
    "figure-series": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-series",
        "dhs-dme-technical/logical-reasoning/non-verbal-reasoning/figure-series",
        "rrb-ntpc/reasoning/non-verbal-reasoning/figure-series",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-series",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-series",
        "assam-police/logical-reasoning/non-verbal-reasoning/figure-series",
    ],
    "pattern-completion": [
        "assam-police-combo/logical-reasoning/non-verbal-reasoning/pattern-completion",
        "dhs-dme-technical/logical-reasoning/non-verbal-reasoning/pattern-completion",
        "rrb-ntpc/reasoning/non-verbal-reasoning/pattern-completion",
        "adre-grade-3/logical-reasoning/non-verbal-reasoning/pattern-completion",
        "adre-grade-4/logical-reasoning/non-verbal-reasoning/pattern-completion",
        "assam-police/logical-reasoning/non-verbal-reasoning/pattern-completion",
    ],
}

AS_SHAPE = {
    "triangle": "ত্ৰিভুজ", "square": "বৰ্গ", "rectangle": "আয়ত",
    "circle": "বৃত্ত", "dot": "বিন্দু", "pentagon": "পঞ্চভুজ",
    "hexagon": "ষড়ভুজ", "octagon": "অষ্টভুজ", "quadrilateral": "চতুৰ্ভুজ",
    "diamond": "হীৰা", "star": "তাৰকা", "line": "ৰেখা", "oval": "উপবৃত্ত",
    "curved shape": "বক্ৰ আকৃতি", "zigzag": "ভাঁজ ৰেখা", "figure": "আকৃতি",
}
AS_DIR = {"up": "ওপৰমুৱা", "down": "তলমুৱা", "left": "বাওঁমুৱা", "right": "সোঁমুৱা"}


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def as_num(s):
    return str(s).translate(AS_DIGITS)


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def key_for(q, non_verbal):
    stem = norm(q.get("q", {}).get("en", ""))
    if non_verbal:
        return (stem, norm(q.get("fig", "")))
    return (stem,)


def points(attrs):
    m = re.search(r'points="([^"]+)"', attrs)
    if not m:
        return []
    out = []
    for pair in m.group(1).split():
        if "," in pair:
            x, y = pair.split(",", 1)
            try:
                out.append((float(x), float(y)))
            except ValueError:
                pass
    return out


AS_CORNER = {
    "top-left": "ওপৰ-বাওঁফালে", "top-right": "ওপৰ-সোঁফালে",
    "bottom-left": "তল-বাওঁফালে", "bottom-right": "তল-সোঁফালে",
}


def parse_transform(svg):
    m = re.search(r'<g[^>]*transform="([^"]+)"', svg)
    if not m:
        return lambda x, y: (x, y)
    tf = m.group(1)
    tm = re.search(r'translate\(([-\d.]+)[ ,]+([-\d.]+)\)', tf)
    sm = re.search(r'scale\(([-\d.]+)[ ,]+([-\d.]+)\)', tf)
    tx, ty = (float(tm.group(1)), float(tm.group(2))) if tm else (0.0, 0.0)
    sx, sy = (float(sm.group(1)), float(sm.group(2))) if sm else (1.0, 1.0)
    return lambda x, y: (x * sx + tx, y * sy + ty)


def corner_label(vertex, pts):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    xmid = (min(xs) + max(xs)) / 2
    ymid = (min(ys) + max(ys)) / 2
    x = "left" if vertex[0] <= xmid else "right"
    y = "top" if vertex[1] <= ymid else "bottom"
    return f"{y}-{x}"


def polygon_name(pts):
    n = len(pts)
    if n == 10:
        return "star"
    if n == 3:
        for i in range(3):
            v = pts[i]
            a, b = pts[(i + 1) % 3], pts[(i + 2) % 3]
            v1 = (a[0] - v[0], a[1] - v[1])
            v2 = (b[0] - v[0], b[1] - v[1])
            if (abs(v1[0]) < 1 and abs(v2[1]) < 1) or (abs(v1[1]) < 1 and abs(v2[0]) < 1):
                return f"right triangle with the right angle at {corner_label(v, pts)}"
        ys = [p[1] for p in pts]
        xs = [p[0] for p in pts]
        if ys.count(min(ys)) == 1:
            return "triangle pointing up"
        if ys.count(max(ys)) == 1:
            return "triangle pointing down"
        if xs.count(min(xs)) == 1:
            return "triangle pointing left"
        if xs.count(max(xs)) == 1:
            return "triangle pointing right"
        return "triangle"
    if n == 4:
        xs = sorted({round(p[0], 1) for p in pts})
        ys = sorted({round(p[1], 1) for p in pts})
        if len(xs) == 2 and len(ys) == 2:
            return "square" if abs((xs[1] - xs[0]) - (ys[1] - ys[0])) < 3 else "rectangle"
        return "diamond"
    return {5: "pentagon", 6: "hexagon", 8: "octagon"}.get(n, f"{n}-sided polygon")


def shape_info(tag, attrs, tf):
    if tag == "rect":
        m = re.search(r'x="([-\d.]+)"[^>]*y="([-\d.]+)"[^>]*width="([-\d.]+)"[^>]*height="([-\d.]+)"', attrs)
        if not m:
            return None
        x, y, w, h = map(float, m.groups())
        if w > 180 or h > 180:
            return None
        pts = [tf(x, y), tf(x + w, y), tf(x + w, y + h), tf(x, y + h)]
        return ("square" if abs(w - h) < 2 else "rectangle", pts, False)
    if tag == "circle":
        m = re.search(r'cx="([-\d.]+)"[^>]*cy="([-\d.]+)"[^>]*r="([-\d.]+)"', attrs)
        if not m:
            return None
        cx, cy, r = map(float, m.groups())
        return ("dot" if r <= 8 else "circle", [tf(cx, cy)], r <= 8)
    if tag == "polygon":
        raw = points(attrs)
        if not raw:
            return None
        return (polygon_name([tf(x, y) for x, y in raw]), [tf(x, y) for x, y in raw], False)
    if tag == "line":
        m = re.search(r'x1="([-\d.]+)"[^>]*y1="([-\d.]+)"[^>]*x2="([-\d.]+)"[^>]*y2="([-\d.]+)"', attrs)
        if not m:
            return None
        x1, y1, x2, y2 = map(float, m.groups())
        return ("line", [tf(x1, y1), tf(x2, y2)], False)
    if tag == "ellipse":
        m = re.search(r'cx="([-\d.]+)"[^>]*cy="([-\d.]+)"', attrs)
        if not m:
            return None
        return ("oval", [tf(float(m.group(1)), float(m.group(2)))], False)
    if tag == "polyline":
        raw = points(attrs)
        return ("zigzag", [tf(x, y) for x, y in raw], False) if raw else None
    return ("curved shape", [], False)


def describe(svg, lang="en"):
    if not svg:
        return ""
    text = re.findall(r"<text[^>]*>([^<]+)</text>", svg)
    if text:
        value = text[0].strip()
        return as_num(value) if lang == "as" else value
    tf = parse_transform(svg)
    infos = []
    for tag, attrs in re.findall(r"<(circle|rect|polygon|line|ellipse|polyline|path)\b([^>]*)>", svg):
        info = shape_info(tag, attrs, tf)
        if info:
            infos.append(info)
    lines = [i for i in infos if i[0] == "line"]
    polys = [i for i in infos if i[0].startswith("triangle")]
    if len(lines) == 1 and len(polys) == 1 and len(infos) == 2:
        (x1, y1), (x2, y2) = lines[0][1]
        pts = polys[0][1]
        apex = max(pts, key=lambda p: (p[0] - x1) ** 2 + (p[1] - y1) ** 2)
        dx, dy = apex[0] - x2, apex[1] - y2
        direction = ("right" if dx > 0 else "left") if abs(dx) >= abs(dy) else ("down" if dy > 0 else "up")
        return f"Arrow pointing {direction}" if lang == "en" else f"{AS_DIR[direction]} কাঁড়"
    if not infos:
        return "figure"
    parts = [i[0] for i in infos]
    shaded = any(
        (lambda f: bool(f) and f.group(1).lower() not in {"none", "white", "#fff", "#ffffff", "#f8fafc"})(re.search(r'fill="([^"]+)"', a))
        for t, a in re.findall(r"<(circle|rect|polygon|line|ellipse|polyline|path)\b([^>]*)>", svg)
        if not (t == "circle" and (lambda r: bool(r) and float(r.group(1)) <= 8)(re.search(r'r="([\d.]+)"', a)))
    )
    dot_pos = ""
    dots = [i for i in infos if i[0] == "dot"]
    solids = [i for i in infos if i[0] != "dot" and i[1]]
    if len(dots) == 1 and solids:
        xs = [p[0] for i in solids for p in i[1]]
        ys = [p[1] for i in solids for p in i[1]]
        xmid = (min(xs) + max(xs)) / 2
        ymid = (min(ys) + max(ys)) / 2
        dx, dy = dots[0][1][0]
        dot_pos = ("top-" if dy <= ymid else "bottom-") + ("left" if dx <= xmid else "right")
    counts = Counter(parts)
    if lang == "en":
        labels = []
        for name, n in counts.items():
            if name.startswith("triangle pointing"):
                base, direction = name.rsplit(" ", 1)
                labels.append(f"{n} {base}{'' if n == 1 else 's'} pointing {direction}" if n > 1 else name)
            elif name.startswith("right triangle"):
                labels.append(name if n == 1 else f"{n} right triangles")
            else:
                labels.append(f"{n} {name}{'' if n == 1 else 's'}" if n > 1 else name)
        out = " + ".join(labels)
        if dot_pos:
            out += f" with the dot at {dot_pos}"
        return ("Shaded " + out) if shaded else out
    labels = []
    for name, n in counts.items():
        if name.startswith("right triangle with the right angle at "):
            corner = name.rsplit(" ", 1)[1]
            label = f"সমকোণী ত্ৰিভুজ (সমকোণ {AS_CORNER.get(corner, '')})"
        elif name.startswith("triangle pointing"):
            direction = name.rsplit(" ", 1)[1]
            label = f"{as_num(n)} ত্ৰিভুজ" if n > 1 else "ত্ৰিভুজ"
            label += " " + AS_DIR.get(direction, "")
        elif name.endswith("-sided polygon"):
            sides = name.split("-")[0]
            label = f"{as_num(sides)} বাহুৰ বহুভুজ"
        else:
            base = AS_SHAPE.get(name, "আকৃতি")
            label = f"{as_num(n)} {base}" if n > 1 else base
        labels.append(label)
    out = " আৰু ".join(labels)
    if dot_pos:
        out += f" (বিন্দু {AS_CORNER.get(dot_pos, '')})"
    return ("ছায়াযুক্ত " + out) if shaded else out


def transform_tag(svg):
    """Name the reflection/rotation an option picture uses, if any."""
    text = str(svg)
    if re.search(r"scale\(\s*-1(?:\.0+)?\s*[, ]\s*-1", text):
        return ("rotated 180 degrees (both axes reversed)", "180° ঘূৰোৱা (দুয়োটা অক্ষ ওলোটা)")
    if re.search(r"scale\(\s*-1(?:\.0+)?\s*[, ]\s*1(?:\.0+)?\s*\)", text):
        return ("mirror image (left-right reversed)", "দাপোণ প্ৰতিবিম্ব (বাওঁ-সোঁ ওলোটা)")
    if re.search(r"scale\(\s*1(?:\.0+)?\s*[, ]\s*-1(?:\.0+)?\s*\)", text):
        return ("water image (top-bottom reversed)", "পানী প্ৰতিবিম্ব (ওপৰ-তল ওলোটা)")
    if re.search(r"rotate\(\s*180", text):
        return ("rotated 180 degrees", "180° ঘূৰোৱা")
    if re.search(r"rotate\(\s*270|rotate\(\s*-90", text):
        return ("rotated 90 degrees anticlockwise", "90° ঘড়ীৰ বিপৰীত দিশে ঘূৰোৱা")
    if re.search(r"rotate\(\s*90", text):
        return ("rotated 90 degrees clockwise", "90° ঘড়ীৰ দিশে ঘূৰোৱা")
    return ("same orientation as the given figure", "দিয়া চিত্ৰৰ দৰেই একে অৱস্থান")


def paper_hole_label(cx, cy, lang):
    dx, dy = cx - 50, cy - 50
    if abs(dx) <= 5 and abs(dy) <= 5:
        return "centre" if lang == "en" else "কেন্দ্ৰত"
    if abs(dx) <= 5:
        if lang == "en":
            return "below centre" if dy > 0 else "above centre"
        return "কেন্দ্ৰৰ তলত" if dy > 0 else "কেন্দ্ৰৰ ওপৰত"
    if abs(dy) <= 5:
        if lang == "en":
            return "right of centre" if dx > 0 else "left of centre"
        return "কেন্দ্ৰৰ সোঁফালে" if dx > 0 else "কেন্দ্ৰৰ বাওঁফালে"
    vertical = "top" if dy < 0 else "bottom"
    horizontal = "left" if dx < 0 else "right"
    if lang == "en":
        return f"{vertical}-{horizontal}"
    return {
        "top-left": "ওপৰ-বাওঁফালে", "top-right": "ওপৰ-সোঁফালে",
        "bottom-left": "তল-বাওঁফালে", "bottom-right": "তল-সোঁফালে",
    }[f"{vertical}-{horizontal}"]


def describe_paper_holes(svg, lang="en"):
    n = len(re.findall(r'<circle\b', str(svg)))
    if not n:
        return describe(svg, lang)
    if lang == "en":
        return f"{n} hole{'' if n == 1 else 's'}"
    return f"{as_num(n)} টা ফুটা"


def paper_square(svg):
    for attrs in re.findall(r"<rect\b([^>]*)>", str(svg)):
        if "rx=" in attrs:
            continue
        m = re.search(r'x="([-\d.]+)"[^>]*y="([-\d.]+)"[^>]*width="([-\d.]+)"[^>]*height="([-\d.]+)"', attrs)
        if not m:
            continue
        x, y, w, h = map(float, m.groups())
        if w >= 40 and h >= 40:
            return x, y, w, h
    return 0.0, 0.0, 100.0, 100.0


def describe_paper_holes_detail(svg, lang="en"):
    x0, y0, w, h = paper_square(svg)
    coords = []
    for cx, cy in re.findall(r'<circle[^>]*cx="([-\d.]+)"[^>]*cy="([-\d.]+)"', str(svg)):
        cx, cy = float(cx), float(cy)
        coords.append((round((cx - x0) / w * 100), round((cy - y0) / h * 100)))
    if not coords:
        return describe_paper_holes(svg, lang)
    coords.sort(key=lambda p: (p[1], p[0]))
    n = len(coords)
    if lang == "en":
        places = "; ".join(f"{x}% across, {y}% down" for x, y in coords)
        return f"{n} hole{'' if n == 1 else 's'} — {places}"
    places = "; ".join(f"{as_num(x)}% আগুৱাই, {as_num(y)}% তলত" for x, y in coords)
    return f"{as_num(n)} টা ফুটা — {places}"


def enrich_options(q, leaf):
    stem = q.get("q", {}).get("en", "").lower()
    unit = next((u for u in ("triangle", "square", "rectangle", "circle") if u in stem), "figure")
    unit_as = {"triangle": "ত্ৰিভুজ", "square": "বৰ্গ", "rectangle": "আয়ত", "circle": "বৃত্ত", "figure": "আকৃতি"}[unit]
    opts = q.get("options") or []
    for i, opt in enumerate(opts):
        if not isinstance(opt, dict):
            opt = {"fig": str(opt)}
            opts[i] = opt
        opt.setdefault("option", EN_LETTERS[i])
        if opt.get("fig"):
            if leaf == "paper-folding-cutting":
                en = describe_paper_holes(opt["fig"], "en")
                as_ = describe_paper_holes(opt["fig"], "as")
            else:
                en = describe(opt["fig"], "en")
                as_ = describe(opt["fig"], "as")
            if leaf == "counting-figures" and en.isdigit():
                n = int(en)
                en = f"{n} {unit}{'' if n == 1 else 's'}"
                as_ = f"{as_num(n)} টা {unit_as}"
            elif leaf == "cubes-dice" and en:
                if en.isdigit():
                    en, as_ = f"Number {en}", f"সংখ্যা {as_num(en)}"
                elif len(en) == 1 and en.isalpha():
                    en, as_ = f"Letter {en}", f"আখৰ {en}"
            elif leaf == "figure-matrix":
                if " + dot with the dot at " in en:
                    en = en.split(" + dot with the dot at ")[0] + " + 1 dot"
                if " আৰু বিন্দু (বিন্দু " in as_:
                    as_ = as_.split(" আৰু বিন্দু (বিন্দু ")[0] + " আৰু 1 টা বিন্দু"
            if leaf == "mirror-water-images" and en:
                tag_en, tag_as = transform_tag(opt["fig"])
                if not tag_en.startswith("same orientation"):
                    en = f"{en} — {tag_en}"
                    as_ = f"{as_} — {tag_as}"
                elif re.fullmatch(r"[A-Za-z0-9]", en.strip()):
                    en = f"{en} upright"
                    as_ = f"{as_} পোন"
            opt["en"], opt["as"] = en, as_
    if leaf == "paper-folding-cutting":
        vals = [o.get("en", "") for o in opts]
        for opt in opts:
            if vals.count(opt.get("en", "")) > 1:
                opt["en"] = describe_paper_holes_detail(opt["fig"], "en")
                opt["as"] = describe_paper_holes_detail(opt["fig"], "as")
    if leaf == "embedded-figures" and opts:
        correct_en = opts[q["correct"]]["en"]
        correct_as = opts[q["correct"]]["as"]
        exp = q.setdefault("explanation", {})
        exp["en"] = re.sub(
            r"\b(square|triangle|rectangle|pentagon|hexagon|heptagon|octagon|nonagon|decagon|rhombus|parallelogram|trapezium|diamond|star|\d+-sided (?:figure|polygon))\b",
            correct_en, exp.get("en", ""), count=1,
        )
        exp["as"] = re.sub(
            r"(বৰ্গ|ত্ৰিভুজ|আয়ত|পঞ্চভুজ|ষড়ভুজ|ৰম্বাছ|সামান্তৰিক|ট্ৰেপিজিয়াম|হীৰা|তাৰকা)",
            correct_as, exp.get("as", ""), count=1,
        )
        exp["as"] = re.sub(
            r"\b(square|triangle|rectangle|pentagon|hexagon|heptagon|octagon|nonagon|decagon|rhombus|parallelogram|trapezium|diamond|star|\d+-sided (?:figure|polygon))\b",
            correct_as, exp["as"], count=1,
        )


def validate(leaf, items):
    if len(items) != TARGET:
        raise SystemExit(f"{leaf}: {len(items)} items, need {TARGET}")
    seen = set()
    for q in items:
        if not q.get("q", {}).get("en") or not q.get("q", {}).get("as"):
            raise SystemExit(f"{leaf}: missing bilingual stem")
        if not q.get("explanation", {}).get("en") or not q.get("explanation", {}).get("as"):
            raise SystemExit(f"{leaf}: missing bilingual explanation")
        opts = q.get("options") or []
        if len(opts) != 4:
            raise SystemExit(f"{leaf}: {q.get('id')} has {len(opts)} options")
        if not isinstance(q.get("correct"), int) or not 0 <= q["correct"] < 4:
            raise SystemExit(f"{leaf}: bad key in {q.get('id')}")
        for opt in opts:
            if not isinstance(opt, dict):
                raise SystemExit(f"{leaf}: non-dict option in {q.get('id')}")
            if not opt.get("en") or not opt.get("as"):
                raise SystemExit(f"{leaf}: empty option text in {q.get('id')}")
        k = key_for(q, bool(q.get("fig")))
        if k in seen:
            raise SystemExit(f"{leaf}: duplicate {k}")
        seen.add(k)


def expand(leaf, sources, non_verbal):
    items = []
    seen = set()
    for rel in sources:
        path = os.path.join(ROOT, "data", "exams", rel, "question-001.json")
        if not os.path.exists(path):
            continue
        for q in load(path):
            k = key_for(q, non_verbal)
            if k in seen:
                continue
            seen.add(k)
            items.append(q)
            if len(items) == TARGET:
                break
        if len(items) == TARGET:
            break
    if len(items) < TARGET:
        raise SystemExit(f"{leaf}: only {len(items)} unique items")
    for n, q in enumerate(items, 1):
        q["id"] = f"{leaf}-{n:03d}"
        q.pop("leaf", None)
        if non_verbal:
            enrich_options(q, leaf)
    validate(leaf, items)
    out = os.path.join(COMBO, "verbal-reasoning" if not non_verbal else "non-verbal-reasoning", leaf, "question-001.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(items, fh, ensure_ascii=False, indent=2)
    print(f"{leaf}: {len(items)} items")


def enrich_existing(leaf):
    path = os.path.join(COMBO, "non-verbal-reasoning", leaf, "question-001.json")
    items = load(path)
    for q in items:
        enrich_options(q, leaf)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(items, fh, ensure_ascii=False, indent=2)
    print(f"{leaf}: {len(items)} items (descriptions only)")


def main():
    for leaf, sources in VERBAL.items():
        expand(leaf, sources, False)
    for leaf, sources in NON_VERBAL.items():
        expand(leaf, sources, True)
    for leaf in ["mirror-water-images", "paper-folding-cutting", "embedded-figures", "figure-matrix"]:
        enrich_existing(leaf)


if __name__ == "__main__":
    main()
