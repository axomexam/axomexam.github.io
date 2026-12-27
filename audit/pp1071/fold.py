"""Batch 1071: unfold the punched sheet and read the hole pattern off the options.

Two layouts occur: a single panel carrying the sheet, its crease and the punch, and a strip of
panels (sheet + crease + fold arrow, folded stack + crease + fold arrow, ... , final stack + punch).
Panels are read in percentages of the sheet so the fold can be undone in reverse order.
"""
import re

CREASE = re.compile(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#94a3b8"')
ARROW = re.compile(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#f97316"')
PUNCH = re.compile(r'<circle[^>]*cx="([\d.]+)"[^>]*cy="([\d.]+)"[^>]*/>')
PANEL = re.compile(r'<polygon points="([^"]+)" fill="#f8fafc"')
RECT = re.compile(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)" fill="#f1f5f9"')
TEXT = re.compile(r'<text x="[\d.]+" y="126"[^>]*>(\d+)</text>')


def panels(fig):
    """Each drawn sheet/stack as (x, y, w, h), in order."""
    out = []
    for m in PANEL.finditer(fig):
        pts = [tuple(float(v) for v in t.split(',')) for t in m.group(1).split()]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        out.append((min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)))
    if out:
        return out
    for m in RECT.finditer(fig):
        x, y, w, h = (float(m.group(n)) for n in (1, 2, 3, 4))
        out.append((x, y, w, h))
    return out


def creases(fig, box=None):
    res = []
    for m in CREASE.finditer(fig):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        if box and not (box[0] - 2 <= x1 <= box[0] + box[2] + 2):
            continue
        res.append(('v', 50.0) if abs(x1 - x2) < 1e-6 else ('h', 50.0))
    return res


def crease_pos(fig, box):
    """The crease as a percentage of the given panel box."""
    for m in CREASE.finditer(fig):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        x0, y0, w, h = box
        if not (x0 - 2 <= min(x1, x2) <= x0 + w + 2):
            continue
        if abs(x1 - x2) < 1e-6:
            return 'v', round((x1 - x0) / w * 100)
        return 'h', round((y1 - y0) / h * 100)
    return None


def arrow_dir(fig, box):
    """Which way the fold goes: 'left'/'right'/'up'/'down' as the panel draws it."""
    x0, y0, w, h = box
    for m in ARROW.finditer(fig):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        if not (x0 - 2 <= min(x1, x2) <= x0 + w + 2):
            continue
        if abs(x1 - x2) > abs(y1 - y2):
            return 'left' if x2 < x1 else 'right'
        return 'up' if y2 < y1 else 'down'
    return None


def punch_pct(fig, box):
    x0, y0, w, h = box
    for m in PUNCH.finditer(fig):
        cx, cy = float(m.group(1)), float(m.group(2))
        if x0 - 12 <= cx <= x0 + w + 12 and y0 - 12 <= cy <= y0 + h + 12:
            return (round((cx - x0) / w * 100), round((cy - y0) / h * 100))
    return None


def stack_to_sheet(pct, at, stack_is_right):
    """A point given in percentages of the folded stack, moved back into the sheet it came from."""
    x, y = pct
    if at is None:
        return pct
    x = at + (100 - at) * x / 100 if stack_is_right else at * x / 100
    return (x, y)


def holes_from(boxes, creases_, dirs, punch, sheet_box=None):
    """Undo the folds in reverse: each crease mirrors the holes of the stack that was folded."""
    holes = [punch]
    if len(creases_) == 1:
        axis, at = creases_[0]
        if sheet_box and len(boxes) > 1:
            sheet = boxes[0]
            stack = boxes[-1]
            if axis == 'v':
                ratio = stack[2] / sheet[2] * 100
                right = abs(ratio - (100 - at)) < abs(ratio - at)
                holes = [stack_to_sheet(p, at, right) for p in holes]
            else:
                ratio = stack[3] / sheet[3] * 100
                low = abs(ratio - (100 - at)) < abs(ratio - at)
                holes = [(p[0], at + (100 - at) * p[1] / 100 if low else at * p[1] / 100) for p in holes]
        mirror = [(2 * at - x, y) if axis == 'v' else (x, 2 * at - y) for x, y in holes]
        holes = sorted({(int(round(a)), int(round(b))) for a, b in holes + mirror})
        return holes
    for n in range(len(creases_) - 1, -1, -1):
        axis, at = creases_[n]
        mirror = [(2 * at - x, y) if axis == 'v' else (x, 2 * at - y) for x, y in holes]
        holes = sorted({(int(round(a)), int(round(b))) for a, b in holes + mirror})
    return holes


def label_holes(text):
    n = re.search(r'(\d+)\s*hole', text)
    count = int(n.group(1)) if n else None
    pos = [(int(a), int(b)) for a, b in re.findall(r'(\d+)% across, (\d+)% down', text)]
    return count, pos


def read(fig):
    boxes = panels(fig)
    if not boxes:
        return None
    if len(boxes) == 1:
        box = boxes[0]
        cs, ds = creases(fig, box), []
        pt = punch_pct(fig, box)
        seq = [(crease_pos(fig, box), None)]
    else:
        sheet = boxes[0]
        cs = []
        for bb in boxes[:-1]:
            cp = crease_pos(fig, bb)
            if cp:
                cs.append(cp)
        ds = [d for d in (arrow_dir(fig, bb) for bb in boxes[:-1]) if d]
        pt = punch_pct(fig, boxes[-1])
    if pt is None or not cs:
        return None
    return {'holes': holes_from(boxes, cs, ds, pt, sheet_box=boxes[0]), 'creased': len(cs)}


def mirror_once(holes, axis, at=50):
    out = set(holes)
    for x, y in holes:
        out.add((100 - x, y) if axis == 'v' else (x, 100 - y))
    return sorted(out)


def solve(q):
    r = read(q['fig'])
    if not r:
        return None, None
    holes = r['holes']
    hits = []
    for j, o in enumerate(q['options']):
        count, pos = label_holes(o['en'])
        if count is not None and count != len(holes):
            continue
        if pos and sorted(pos) != sorted(holes):
            continue
        hits.append(j)
    return holes, hits
