#!/usr/bin/env python3
"""Batch 971: check the figure series keys from the drawings.

A picture holds three panels in a row and a fourth panel carrying the question mark. Each panel is one
figure, sometimes wrapped in a rotate transform. The checker reads every panel into a small numeric
profile - how many polygons, circles, lines, filled shapes and corners it holds, at what angle it is
turned, and how large it is - and then asks which profile continues the arithmetic the three panels
start. An option is right when it is the only one continuing the progression.
"""
import json
import math
import re
import sys

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-series/'
     'question-001.json')
PANEL = re.compile(r'<rect x="(\d+)" y="\d+" width="(11\d|1\d\d)" height="1\d\d" rx="8"')
ROT = re.compile(r'rotate\((-?[\d.]+) ')
FILLS = ('#475569', '#334155')


def panels(svg):
    marks = [(m.start(), int(m.group(1))) for m in PANEL.finditer(svg)]
    out = []
    for i, (pos, x) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(svg)
        out.append((x, svg[pos:end]))
    out.sort()
    return [body for _, body in out]


def profile(body):
    """Which elements a panel carries, how many corners it shows, at what angle, and how large."""
    body = re.sub(r'<rect x="[\d.]+" y="[\d.]+" width="(?:108|110)" height="(?:108|110)"[^>]*/>',
                  '', body)
    polys = re.findall(r'<polygon points="([^"]+)"([^/>]*)', body)
    circles = re.findall(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([-\d.]+)"([^/>]*)', body)
    lines = re.findall(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"', body)
    polys_lines = re.findall(r'<polyline points="([^"]+)"', body)
    rects = re.findall(r'<rect x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)"'
                       r'([^/>]*)', body)
    paths = re.findall(r'<path d="', body)
    text = [int(t) for t in re.findall(r'<text[^>]*>(\d+)</text>', body)]
    def shaded(attrs):
        m = re.search(r'fill="([^"]*)"', attrs)
        return bool(m) and m.group(1) not in ('none', '#ffffff', '')
    filled = len([1 for _, attrs in polys if shaded(attrs)])
    filled += len([1 for *_, attrs in circles if shaded(attrs)])
    filled += len([1 for *_, attrs in rects if shaded(attrs)])
    polys = polys + [(pts, '') for pts in polys_lines]
    corners = sum(len(p.split()) for p, _ in polys)
    pts = []
    for p_, _ in polys:
        pts.extend(tuple(float(v) for v in pair.split(',')) for pair in p_.split())
    for cx, cy, r, _ in circles:
        pts.append((float(cx) - float(r), float(cy) - float(r)))
        pts.append((float(cx) + float(r), float(cy) + float(r)))
    for x1, y1, x2, y2 in lines:
        pts.extend([(float(x1), float(y1)), (float(x2), float(y2))])
    for x, y, w, h, _ in rects:
        pts.extend([(float(x), float(y)), (float(x) + float(w), float(y) + float(h))])
    size = 0.0
    if pts:
        xs = [q[0] for q in pts]
        ys = [q[1] for q in pts]
        size = round(max(max(xs) - min(xs), max(ys) - min(ys)), 1)
    angles = [float(a) % 360 for a in ROT.findall(body)]
    kind = 'C' if circles else ('R' if rects else ('P%d' % corners if corners else ('L' if lines
            else '?')))
    dotang = None
    if rects and circles:
        small = min(circles, key=lambda c: float(c[2]))
        rx, ry, rw, rh = (float(v) for v in rects[0][:4])
        cx0, cy0 = rx + rw / 2, ry + rh / 2
        dotang = round(math.degrees(math.atan2(float(small[1]) - cy0,
                                               float(small[0]) - cx0)) % 360, 1)
    elif len(circles) > 1:
        big = max(circles, key=lambda c: float(c[2]))
        small = [c for c in circles if c is not big]
        if small and pts:
            xs = [q[0] for q in pts]
            ys = [q[1] for q in pts]
            cx0 = (min(xs) + max(xs)) / 2
            cy0 = (min(ys) + max(ys)) / 2
            dotang = round(math.degrees(math.atan2(float(small[0][1]) - cy0,
                                                   float(small[0][0]) - cx0)) % 360, 1)
    elif circles and rects == [] and len(circles) == 1:
        dotang = None
    apex = None
    if corners == 3 and polys:
        v = [tuple(float(x) for x in pair.split(',')) for pair in polys[0][0].split()]
        cx0 = sum(q[0] for q in v) / 3
        cy0 = sum(q[1] for q in v) / 3
        far = max(v, key=lambda q: (q[0] - cx0) ** 2 + (q[1] - cy0) ** 2)
        apex = -1.0 if far[1] < cy0 else 1.0
    hand = None
    if lines:
        x1, y1, x2, y2 = (float(v) for v in lines[0])
        hand = round(math.degrees(math.atan2(y2 - y1, x2 - x1)) % 360, 1)
    return {'poly': len(polys), 'circle': len(circles), 'line': len(lines), 'path': len(paths),
            'rect': len(rects), 'number': text[0] if text else None, 'filled': filled,
            'corners': corners, 'angle': angles[0] if angles else None, 'hand': hand,
            'dotang': dotang, 'apex': apex, 'kind': kind,
            'size': size, 'has_q': '?' in body}


KEYS = ('poly', 'circle', 'line', 'path', 'rect', 'number', 'filled', 'corners', 'angle',
        'hand', 'dotang', 'apex', 'size')
CYCLE = ('poly', 'circle', 'line', 'path', 'rect', 'filled', 'corners', 'apex')


def step(a, b, k):
    """The signed move from a to b, taken the short way round for an angle."""
    d = b - a
    if k in ('angle', 'hand', 'dotang'):
        d = (d + 180.0) % 360.0 - 180.0
    return d


def progression(series):
    """The feature values the next panel must carry, read from the panels before it."""
    kinds = [s['kind'] for s in series]
    pred = {'kind': None}
    for p in (2, 3, 4):
        if len(kinds) > p and all(kinds[i] == kinds[i + p] for i in range(len(kinds) - p)):
            pred['kind'] = kinds[-p]
            break
    for k in KEYS:
        vals = [s[k] for s in series[-3:]]
        if any(v is None for v in vals):
            continue
        if k == 'size':
            counts = [s['poly'] + s['circle'] + s['rect'] + s['line'] + s['path'] for s in series]
            if len(set(counts)) != 1:
                continue
            if vals[0] < vals[1] < vals[2]:
                pred['grow'] = vals[2]
                continue
            if vals[0] > vals[1] > vals[2]:
                pred['shrink'] = vals[2]
                continue
        d1, d2 = step(vals[0], vals[1], k), step(vals[1], vals[2], k)
        if abs(d1 - d2) < 1e-6 and abs(d1) > 1e-9:
            v = vals[2] + d1
            pred[k] = v % 360.0 if k in ('angle', 'hand', 'dotang') else v
        elif (k in CYCLE and len(set(vals)) == 2 and vals[0] == vals[2]
              and len(set(s['kind'] for s in series)) == 1):
            pred[k] = vals[1]
    if pred.get('kind') is None:
        pred.pop('kind', None)
    return pred


def check(pred, prof, tol=0.6):
    if 'kind' in pred and prof['kind'] != pred['kind']:
        return False
    if 'grow' in pred and not prof['size'] > pred['grow']:
        return False
    if 'shrink' in pred and not prof['size'] < pred['shrink']:
        return False
    for k, v in pred.items():
        if k in ('kind', 'grow', 'shrink'):
            continue
        got = prof[k]
        if got is None:
            return False
        if abs(got - v) > (tol if k == 'size' else 1e-6):
            return False
    return bool(pred)


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, multi, thin = [], [], []
    for i, q in enumerate(qs):
        pans = [p for p in panels(q['fig'])]
        series = [profile(p) for p in pans if not profile(p)['has_q']]
        pred = progression(series)
        if not pred:
            thin.append(i)
            continue
        hits = [j for j, o in enumerate(q['options'])
                if check(pred, profile(panels(o['fig'])[0]))]
        if q['correct'] not in hits:
            bad.append((i, sorted(pred), q['correct'], hits))
        elif len(hits) > 1:
            multi.append((i, sorted(pred), q['correct'], hits))
    print('questions        :', len(qs))
    print('no progression   :', len(thin), thin)
    print('key not matched  :', len(bad), [(r[0], r[3]) for r in bad])
    print('more than one    :', len(multi), [(r[0], r[3]) for r in multi])
    print('RESULT:', 'PASS' if not bad and not multi and not thin else 'FAIL')


if __name__ == '__main__':
    main()
