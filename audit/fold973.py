#!/usr/bin/env python3
"""Batch 973: check the paper folding keys by unfolding the punch.

The stem draws a square sheet, one or two crease lines and a punched hole on the folded sheet. Unfolding
means reflecting the hole across each crease in turn, so the sheet must end with 2 holes for one fold and
4 for two. Every option is read in its own frame, the holes are brought to sheet-relative coordinates, and
the key must be the only option whose holes are exactly the unfolded set.
"""
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/paper-folding-cutting/'
     'question-001.json')
RECT = re.compile(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"([^/>]*)')
CIRC = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"')
LINE = re.compile(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"')
TOL = 0.045


def read(svg):
    """The sheet, the creases and the holes of one drawing, in sheet-relative units."""
    rects = [(float(a), float(b), float(c), float(d)) for a, b, c, d, _ in RECT.findall(svg)]
    sheets = [r for r in rects if r[2] > 60 and abs(r[2] - r[3]) < 0.5]
    if not sheets:
        return None
    x, y, w, h = max(sheets, key=lambda r: r[2])
    creases = []
    for x1, y1, x2, y2 in LINE.findall(svg):
        x1, y1, x2, y2 = map(float, (x1, y1, x2, y2))
        if abs(x1 - x2) < 0.5:
            creases.append(('v', x1))
        elif abs(y1 - y2) < 0.5:
            creases.append(('h', y1))
        else:
            creases.append(('d', (x1, y1, x2, y2)))
    holes = [((float(cx) - x) / w, (float(cy) - y) / h) for cx, cy, _ in CIRC.findall(svg)]
    return {'x': x, 'y': y, 'w': w, 'h': h, 'creases': creases, 'holes': holes}


def mirror_point(p, axis, pos, sheet):
    px, py = p[0] * sheet['w'] + sheet['x'], p[1] * sheet['h'] + sheet['y']
    if axis == 'v':
        qx, qy = 2 * pos - px, py
    elif axis == 'h':
        qx, qy = px, 2 * pos - py
    else:
        x1, y1, x2, y2 = pos
        dx, dy = x2 - x1, y2 - y1
        t = ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)
        fx, fy = x1 + t * dx, y1 + t * dy
        qx, qy = 2 * fx - px, 2 * fy - py
    return ((qx - sheet['x']) / sheet['w'], (qy - sheet['y']) / sheet['h'])


def unfold(holes, creases, sheet):
    pts = list(holes)
    for axis, pos in creases:
        pts += [mirror_point(p, axis, pos, sheet) for p in list(pts)]
    uniq = []
    for p in pts:
        if not any(abs(p[0] - q[0]) < 1e-3 and abs(p[1] - q[1]) < 1e-3 for q in uniq):
            uniq.append(p)
    return sorted(round(v, 3) for p in uniq for v in p)


def key_of(svg):
    got = read(svg)
    if not got:
        return None
    return sorted(round(v, 3) for p in got['holes'] for v in p)


def points(flat):
    return [(flat[i], flat[i + 1]) for i in range(0, len(flat) - 1, 2)]


def near(p, q):
    return abs(p[0] - q[0]) <= TOL and abs(p[1] - q[1]) <= TOL


def match(a, b):
    """True when the two drawings carry the same set of holes, in any order."""
    if a is None or b is None or len(a) != len(b):
        return False
    left = points(b)
    for p in points(a):
        hit = next((q for q in left if near(p, q)), None)
        if hit is None:
            return False
        left.remove(hit)
    return True


def shapes(svg):
    """Every cut piece of a drawing, in sheet-relative units."""
    got = read(svg)
    if not got:
        return None
    out = []
    for pts in re.findall(r'<polygon points="([^"]*)"', svg):
        v = [(round((float(a) - got['x']) / got['w'], 3), round((float(b) - got['y']) / got['h'], 3))
             for a, b in (pair.split(',') for pair in pts.split())]
        if len(v) < 3:
            continue
        out.append(tuple(v))
    return out


def unfold_shapes(pieces, creases, sheet):
    out = list(pieces)
    for axis, pos in creases:
        out += [tuple(mirror_point(p, axis, pos, sheet) for p in piece) for piece in list(out)]
    return out


def same_piece(a, b):
    if len(a) != len(b):
        return False
    left = list(b)
    for p in a:
        hit = next((q for q in left if near(p, q)), None)
        if hit is None:
            return False
        left.remove(hit)
    return True


def same_shapes(want, got):
    if want is None or got is None or len(want) != len(got):
        return False
    left = list(got)
    for w in want:
        hit = next((g for g in left if same_piece(w, g)), None)
        if hit is None:
            return False
        left.remove(hit)
    return True


def numeric(opt):
    body = re.sub(r'<[^>]+>', '', opt['fig']).strip()
    return int(body) if body.isdigit() else None


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, multi, thin = [], [], []
    for i, q in enumerate(qs):
        stem = read(q['fig'])
        if not stem or not (stem['holes'] or shapes(q['fig'])):
            thin.append(i)
            continue
        nums = [numeric(o) for o in q['options']]
        if all(n is not None for n in nums):
            count = len(points(unfold(stem['holes'], stem['creases'], stem))) if stem['holes'] else 0
            hits = [j for j, n in enumerate(nums) if n == count]
        elif shapes(q['fig']):
            want = unfold_shapes(shapes(q['fig']), stem['creases'], stem)
            hits = [j for j, o in enumerate(q['options'])
                    if same_shapes(want, shapes(o['fig']))]
        else:
            want = unfold(stem['holes'], stem['creases'], stem)
            hits = [j for j, o in enumerate(q['options']) if match(want, key_of(o['fig']))]
        if q['correct'] not in hits:
            bad.append((i, len(stem['creases']), q['correct'], hits))
        elif len(hits) > 1:
            multi.append((i, q['correct'], hits))
    print('questions        :', len(qs))
    print('stem not read    :', thin)
    print('key not the fold :', len(bad), bad)
    print('more than one    :', len(multi), multi)
    print('RESULT:', 'PASS' if not bad and not multi and not thin else 'FAIL')


if __name__ == '__main__':
    main()
