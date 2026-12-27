"""Batch 1130: find the drawn lines that carry the key figure and describe them in words."""
import math
import sys

sys.path.insert(0, 'audit')
import geom1130 as G  # noqa: E402

FRAC_EN = {0.125: 'an eighth', 0.25: 'a quarter', 0.375: 'three eighths', 0.5: 'half',
           0.625: 'five eighths', 0.75: 'three quarters', 0.875: 'seven eighths',
           0.2: 'a fifth', 0.4: 'two fifths', 0.6: 'three fifths', 0.8: 'four fifths'}
FRAC_AS = {0.125: 'এক-অষ্টমাংশ', 0.25: 'এক-চতুৰ্থাংশ', 0.375: 'তিনি-অষ্টমাংশ', 0.5: 'আধা',
           0.625: 'পাঁচ-অষ্টমাংশ', 0.75: 'তিনি-চতুৰ্থাংশ', 0.875: 'সাত-অষ্টমাংশ',
           0.2: 'এক-পঞ্চমাংশ', 0.4: 'দুই-পঞ্চমাংশ', 0.6: 'তিনি-পঞ্চমাংশ', 0.8: 'চাৰি-পঞ্চমাংশ'}
CELL_EN = {0: 'left', 1: 'middle', 2: 'right'}
ROW_EN = {0: 'top', 1: 'middle', 2: 'bottom'}
CELL_AS = {0: 'বাওঁ', 1: 'মধ্য', 2: 'সোঁ'}
ROW_AS = {0: 'ওপৰ', 1: 'মধ্য', 2: 'তল'}


def match(option_svg, segs):
    """return the drawn segments the key figure closes on, or [] if it does not close"""
    edges = G.poly_edges(option_svg)
    if not edges:
        return []
    p0, p1 = edges[0]
    for a, b in segs:
        for src, dst in ((a, b), (b, a)):
            ol = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
            ml = math.hypot(dst[0] - src[0], dst[1] - src[1])
            if ol < 1e-9 or ml < ol - G.TOL:
                continue
            s = ml / ol
            ang = math.atan2(dst[1] - src[1], dst[0] - src[0]) - math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            ca, sa = math.cos(ang), math.sin(ang)

            def T(p):
                x, y = p[0] - p0[0], p[1] - p0[1]
                return (src[0] + s * (x * ca - y * sa), src[1] + s * (x * sa + y * ca))

            used = []
            for e in edges:
                hit = None
                for seg in segs:
                    if G.on_segment(seg[0], T(e[0]), seg[1]) and G.on_segment(seg[0], T(e[1]), seg[1]):
                        hit = seg
                        break
                if hit is None:
                    used = []
                    break
                if hit not in used:
                    used.append(hit)
            if used:
                return used
    return []


def frac(v, table):
    key = min(table, key=lambda k: abs(k - v))
    return table[key] if abs(key - v) < 0.07 else '%.1f' % v


def cell(v, table):
    return table[0 if v < 66 else 1 if v < 133 else 2]


def describe(seg, lang):
    (x1, y1), (x2, y2) = seg
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    if abs(dx) > 3 * abs(dy):
        if lang == 'en':
            return 'the horizontal line %s of the way down' % frac(my / 200, FRAC_EN)
        return 'ওপৰৰ পৰা %s অংশ তলৰ আনুভূমিক ৰেখা' % frac(my / 200, FRAC_AS)
    if abs(dy) > 3 * abs(dx):
        if lang == 'en':
            return 'the vertical line %s of the way across' % frac(mx / 200, FRAC_EN)
        return 'বাওঁফালৰ পৰা %s অংশ সোঁফালৰ উলম্ব ৰেখা' % frac(mx / 200, FRAC_AS)
    if lang == 'en':
        return 'the sloping line from (%s across, %s down) to (%s across, %s down)' % (
            frac(x1 / 200, FRAC_EN), frac(y1 / 200, FRAC_EN), frac(x2 / 200, FRAC_EN), frac(y2 / 200, FRAC_EN))
    return '(%s সোঁফালে, %s তলত) ৰ পৰা (%s সোঁফালে, %s তলত) লৈ যোৱা হেলনীয়া ৰেখা' % (
        frac(x1 / 200, FRAC_AS), frac(y1 / 200, FRAC_AS), frac(x2 / 200, FRAC_AS), frac(y2 / 200, FRAC_AS))


def join(parts, lang):
    if lang == 'en':
        return parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
    return ', '.join(parts[:-1] + ['আৰু ' + parts[-1]]) if len(parts) > 1 else parts[0]
