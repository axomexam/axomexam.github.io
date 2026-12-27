"""Batch 1135: recompute the holes of a folded sheet and check them against the four options.

The drawing holds the stages side by side: the sheet outline, a dashed crease, an orange arrow for the
direction the loose part is folded, and a red dot for the punch in the last stage. Unfolding is the
reverse: each crease mirrors the holes already found, and a mirrored hole only exists if it lands on
the paper that was there before that fold.
"""
import json
import re
import sys

TOL = 4.5  # per cent


def stage_shapes(svg):
    svg = svg or ''
    tokens = re.finditer(
        r'<polygon points="([^"]+)"([^/]*)/>|<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"([^/]*)/>'
        r'|<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"([^/]*)/>|<text x="([\d.]+)" y="([\d.]+)"[^>]*>(\d+)</text>',
        svg)
    polys, lines, circles = [], [], []
    for m in tokens:
        if m.group(1):
            pts = [tuple(float(v) for v in p.split(',')) for p in m.group(1).split()]
            style = m.group(2)
            if '#e2e8f0' in style or '#f97316' in style:
                continue          # the card border and the arrow heads
            polys.append((pts, style))
        elif m.group(3):
            lines.append(((float(m.group(3)), float(m.group(4))), (float(m.group(5)), float(m.group(6))), m.group(7)))
        elif m.group(8):
            circles.append(((float(m.group(8)), float(m.group(9))), float(m.group(10)), m.group(11)))
    return polys, lines, circles


def bbox(pts):
    return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))


def centroid(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def side_of(p, crease):
    (x1, y1), (x2, y2) = crease
    return (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)


def clip(pts, crease, keep_away_from):
    """keep the part of the polygon that stays put; the arrow tail marks the part that moves"""
    sign = -1 if side_of(keep_away_from, crease) > 0 else 1
    out = []
    for i, cur in enumerate(pts):
        nxt = pts[(i + 1) % len(pts)]
        fc, fn = sign * side_of(cur, crease), sign * side_of(nxt, crease)
        if fc >= 0:
            out.append(cur)
        if (fc > 0 > fn) or (fc < 0 < fn):
            t = fc / (fc - fn)
            out.append((cur[0] + t * (nxt[0] - cur[0]), cur[1] + t * (nxt[1] - cur[1])))
    return out


def reflect(p, crease):
    (x1, y1), (x2, y2) = crease
    dx, dy = x2 - x1, y2 - y1
    L = dx * dx + dy * dy
    t = ((p[0] - x1) * dx + (p[1] - y1) * dy) / L
    foot = (x1 + t * dx, y1 + t * dy)
    return (2 * foot[0] - p[0], 2 * foot[1] - p[1])


def on_edge(p, poly, tol=0.6):
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = (dx * dx + dy * dy) ** 0.5
        if L < 1e-6:
            continue
        dist = abs(dx * (p[1] - a[1]) - dy * (p[0] - a[0])) / L
        t_ = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (L * L)
        if dist <= tol and -0.02 <= t_ <= 1.02:
            return True
    return False


def inside(p, poly):
    x, y = p
    n, c = len(poly), False
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y):
            xi = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < xi:
                c = not c
    return c


def crosses_bb(line, bb, pad=2.0):
    """does the segment touch the box (either end inside, or it spans the box)"""
    (x1, y1), (x2, y2) = line
    lo_x, lo_y, hi_x, hi_y = bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad
    if abs(x2 - x1) < 1e-6:                 # vertical
        return lo_x <= x1 <= hi_x and max(y1, y2) >= lo_y and min(y1, y2) <= hi_y
    if abs(y2 - y1) < 1e-6:                 # horizontal
        return lo_y <= y1 <= hi_y and max(x1, x2) >= lo_x and min(x1, x2) <= hi_x
    for t_ in [i / 20.0 for i in range(21)]:
        x, y = x1 + (x2 - x1) * t_, y1 + (y2 - y1) * t_
        if lo_x <= x <= hi_x and lo_y <= y <= hi_y:
            return True
    return False


def read_row(q):
    polys, lines, circles = stage_shapes(q['fig'])
    if len(polys) < 2 or not circles:
        return None, 'cannot read the stages'
    stages = sorted(polys, key=lambda s: bbox(s[0])[0])
    sheet = stages[0][0]
    sheet_bb = bbox(sheet)
    creases = [(l[0], l[1]) for l in lines if 'dasharray' in l[2]]
    arrows = [l for l in lines if '#f97316' in l[2] and 'dasharray' not in l[2]]
    punch = [c[0] for c in circles if '#dc2626' in c[2]]
    if not punch:
        return None, 'no punch dot'
    poly = sheet
    before = [list(sheet)]
    folds = []
    for k, (poly_k, _) in enumerate(stages[:-1]):
        stage_bb = bbox(poly_k)
        region_bb = bbox(before[-1])
        off = (region_bb[0] - stage_bb[0], region_bb[1] - stage_bb[1])
        mine_c = [c for c in creases if crosses_bb(c, stage_bb)]
        mine_a = [a for a in arrows if crosses_bb((a[0], a[1]), stage_bb)]
        if len(mine_c) != 1 or len(mine_a) != 1:
            return None, 'stage %d holds %d creases and %d arrows' % (k + 1, len(mine_c), len(mine_a))
        best, a = mine_c[0], mine_a[0]
        vx, vy = best[1][0] - best[0][0], best[1][1] - best[0][1]
        if abs(vx) > abs(vy):
            d = 'left' if a[1][0] < a[0][0] else 'right'
        else:
            d = 'up' if a[1][1] < a[0][1] else 'down'
        crease = ((best[0][0] + off[0], best[0][1] + off[1]), (best[1][0] + off[0], best[1][1] + off[1]))
        folds.append((crease, d, (a[0][0] + off[0], a[0][1] + off[1])))
        poly = clip(poly, crease, folds[-1][2])
        if len(poly) < 3:
            return None, 'fold %d leaves no paper' % (k + 1)
        before.append(list(poly))
    # the punch marks are drawn on the folded stack, which is the surviving part moved aside
    stack_bb = bbox(stages[-1][0])
    region_bb = bbox(before[-1])
    off = (region_bb[0] - stack_bb[0], region_bb[1] - stack_bb[1])
    holes = [(p[0] + off[0], p[1] + off[1]) for p in punch]
    for i in range(len(folds) - 1, -1, -1):
        crease = folds[i][0]
        add = []
        for h in holes:
            r = reflect(h, crease)
            if inside(r, before[i]) or on_edge(r, before[i]):
                add.append(r)
        holes += add
    x0, y0, x1, y1 = sheet_bb
    out = sorted({(round((x - x0) / (x1 - x0) * 100, 1), round((y - y0) / (y1 - y0) * 100, 1)) for x, y in holes})
    last = analyse(q) if False else None
    return out, None


def analyse(q):
    """the folds as words and numbers, the punch in stack fractions, and the holes"""
    polys, lines, circles = stage_shapes(q['fig'])
    stages = sorted(polys, key=lambda s: bbox(s[0])[0])
    sheet = stages[0][0]
    sheet_bb = bbox(sheet)
    creases = [(l[0], l[1]) for l in lines if 'dasharray' in l[2]]
    arrows = [l for l in lines if '#f97316' in l[2] and 'dasharray' not in l[2]]
    punch = [c[0] for c in circles if '#dc2626' in c[2]]
    poly = sheet
    before = [list(sheet)]
    folds = []
    for k, (poly_k, _) in enumerate(stages[:-1]):
        stage_bb = bbox(poly_k)
        region_bb = bbox(before[-1])
        off = (region_bb[0] - stage_bb[0], region_bb[1] - stage_bb[1])
        mine_c = [c for c in creases if crosses_bb(c, stage_bb)]
        mine_a = [a for a in arrows if crosses_bb((a[0], a[1]), stage_bb)]
        best, a = mine_c[0], mine_a[0]
        vx, vy = best[1][0] - best[0][0], best[1][1] - best[0][1]
        crease = ((best[0][0] + off[0], best[0][1] + off[1]), (best[1][0] + off[0], best[1][1] + off[1]))
        rx0, ry0, rx1, ry1 = region_bb
        if abs(vx) < 3 and abs(vy) > 3:
            axis = 'vertical'
            pct = round((crease[0][0] - rx0) / (rx1 - rx0) * 100)
            d = 'right onto the left' if a[1][0] < a[0][0] else 'left onto the right'
        elif abs(vy) < 3 and abs(vx) > 3:
            axis = 'horizontal'
            pct = round((crease[0][1] - ry0) / (ry1 - ry0) * 100)
            d = 'bottom onto the top' if a[1][1] < a[0][1] else 'top onto the bottom'
        else:
            axis = 'diagonal'
            pct = None
            d = 'diagonal'
        folds.append({'axis': axis, 'pct': pct, 'dir': d})
        poly = clip(poly, crease, (a[0][0] + off[0], a[0][1] + off[1]))
        before.append(list(poly))
    stack_bb = bbox(stages[-1][0])
    region_bb = bbox(before[-1])
    off = (region_bb[0] - stack_bb[0], region_bb[1] - stack_bb[1])
    fx = [(round((p[0] - stack_bb[0]) / (stack_bb[2] - stack_bb[0]) * 100),
           round((p[1] - stack_bb[1]) / (stack_bb[3] - stack_bb[1]) * 100)) for p in punch]
    holes, _ = read_row(q)
    return {'folds': folds, 'punch': fx, 'holes': holes}


def option_holes(opt):
    svg = opt['fig'] or ''
    box = None
    for m in re.finditer(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"([^/]*)/>', svg):
        if 'stroke="#cbd5e1"' in m.group(5) or 'fill="#ffffff"' in m.group(5):
            box = (float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)))
            break
    if box is None:
        box = (14.0, 14.0, 72.0, 72.0)
    out = []
    for m in re.finditer(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"([^/]*)/>', svg):
        cx, cy = float(m.group(1)), float(m.group(2))
        out.append((round((cx - box[0]) / box[2] * 100, 1), round((cy - box[1]) / box[3] * 100, 1)))
    return sorted(set(out))


def same(a, b):
    if len(a) != len(b):
        return False
    used = set()
    for p in a:
        j = next((k for k, q in enumerate(b) if k not in used and abs(p[0] - q[0]) <= TOL and abs(p[1] - q[1]) <= TOL), None)
        if j is None:
            return False
        used.add(j)
    return True


def main():
    qs = json.load(open(sys.argv[1], encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        holes, err = read_row(q)
        if err:
            bad.append((i, err))
            continue
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        hits = [j for j, o in enumerate(q['options']) if same(holes, option_holes(o))]
        if hits != [key]:
            bad.append((i, 'computed %s, options matching %s, key %d' % (holes, hits, key)))
    print('rows', len(qs), 'failing:', len(bad))
    for b in bad:
        print('  row %-2d %s' % b)


if __name__ == '__main__':
    main()
