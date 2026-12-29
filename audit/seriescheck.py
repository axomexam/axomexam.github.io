#!/usr/bin/env python3
"""Check figure series keys by replaying the rule of each row.

A row is a strip of four panels and four option figures. For each panel the checker reads what is drawn
(dots, open circles, straight lines, polygons, half discs), works out the arithmetic rule that carries one
panel to the next, applies it to the last panel, and then asks which options match the result. A sound row
has exactly one matching option and it is the key.

Usage: seriescheck.py <data file> [--verbose]
"""
import json
import math
import re
import sys

NUM = r'(-?\d+(?:\.\d+)?)'


def arc_bulge(d):
    m = re.search(rf'M {NUM} {NUM} A {NUM} {NUM} {NUM} {NUM} {NUM} {NUM} {NUM}', d)
    if not m:
        return None
    x1, y1, rx, ry, xrot, laf, sweep, x2, y2 = (float(v) for v in m.groups())
    chord = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return round((chord - 90 if sweep == 1 else chord + 90) % 360, 1)


def read(svg):
    """everything drawn inside one panel or one option"""
    out = {'dots': 0, 'rings': [], 'lines': [], 'polys': [], 'arcs': []}
    for m in re.finditer(rf'<circle[^>]*cx="{NUM}"[^>]*cy="{NUM}"[^>]*r="{NUM}"', svg):
        r = float(m.group(3))
        if abs(r - 6) < 0.01:
            out['dots'] += 1
        else:
            out['rings'].append(round(r, 1))
    for m in re.finditer(rf'<line[^>]*x1="{NUM}"[^>]*y1="{NUM}"[^>]*x2="{NUM}"[^>]*y2="{NUM}"', svg):
        x1, y1, x2, y2 = (float(v) for v in m.groups())
        out['lines'].append((round(math.degrees(math.atan2(y2 - y1, x2 - x1)) % 180, 1),
                             round(math.hypot(x2 - x1, y2 - y1), 1)))
    for m in re.finditer(r'<polygon[^>]*points="([^"]+)"', svg):
        pts = [tuple(float(v) for v in p.split(',')) for p in m.group(1).split()]
        n = len(pts)
        cx = sum(p[0] for p in pts) / n
        cy = sum(p[1] for p in pts) / n
        out['polys'].append({
            'n': n,
            'rad': sorted(round(math.hypot(p[0] - cx, p[1] - cy), 1) for p in pts),
            'ang': sorted(round(math.degrees(math.atan2(p[1] - cy, p[0] - cx)) % 360) for p in pts)})
    for m in re.finditer(r'<path[^>]*d="([^"]+)"', svg):
        b = arc_bulge(m.group(1))
        if b is not None:
            out['arcs'].append(b)
    return out


def panels(svg):
    return [read(m.group(4)) for m in
            re.finditer(r'<g transform="translate\(([\d.]+),([\d.]+)\) scale\(([\d.]+)\)">(.*?)</g>', svg)]


def rot_gap(a, b):
    """smallest rotation carrying the angle set a onto b"""
    best = None
    for x in a:
        d = (b[0] - x) % 360
        err = max(min(abs((y + d - z + 180) % 360 - 180) for z in b) for y in a)
        if best is None or err < best[1]:
            best = (d, err)
    return best


def same_poly(p, q, tol=3):
    if p['n'] != q['n'] or p['rad'] != q['rad']:
        return False
    d, err = rot_gap(p['ang'], q['ang'])
    return err <= tol


def predict(panels_):
    """apply the arithmetic rule of the strip to its last panel"""
    p0 = panels_[0]
    counts = {k: len(p0[k]) if k != 'dots' else p0['dots'] for k in ('dots', 'rings', 'lines', 'polys', 'arcs')}
    last = panels_[-1]
    prev = panels_[-2]
    out = {'dots': 0, 'rings': [], 'lines': [], 'polys': [], 'arcs': []}
    if counts['dots']:
        seq = [p['dots'] for p in panels_]
        out['dots'] = seq[-1] + (seq[-1] - seq[-2] if len(set(seq)) > 1 else 0)
    if counts['rings']:
        seq = [p['rings'][0] for p in panels_]
        out['rings'] = [round(seq[-1] + (seq[-1] - seq[-2] if len(set(seq)) > 1 else 0), 1)]
    if counts['lines']:
        seq = [len(p['lines']) for p in panels_]
        n = seq[-1] + (seq[-1] - seq[-2] if len(set(seq)) > 1 else 0)
        if n == 1:
            a0 = last['lines'][0][0]
            step = ((a0 - prev['lines'][0][0]) % 180) if counts['lines'] == 1 else 0
            out['lines'] = [((a0 + step) % 180, last['lines'][0][1])]
        else:
            out['lines'] = [(None, None)] * n
    if counts['polys']:
        a, b = last['polys'][0], prev['polys'][0]
        if a['n'] != b['n'] or a['rad'] != b['rad']:
            seq = [p['polys'][0]['n'] for p in panels_]
            out['polys'] = [{'n': seq[-1] + (seq[-1] - seq[-2] if len(set(seq)) > 1 else 0),
                             'rad': None, 'ang': None}]
        else:
            d, _ = rot_gap(b['ang'], a['ang'])
            out['polys'] = [{'n': a['n'], 'rad': a['rad'],
                             'ang': sorted((x + d) % 360 for x in a['ang'])}]
    if counts['arcs']:
        seq = [p['arcs'][0] for p in panels_]
        step = round((seq[-1] - seq[-2]) % 360)
        out['arcs'] = [round((seq[-1] + step) % 360, 1)]
    return out


def matches(want, got):
    if want['dots'] and got['dots'] != want['dots']:
        return False
    if want['rings'] and (not got['rings'] or abs(got['rings'][0] - want['rings'][0]) > 0.6):
        return False
    if want['lines']:
        if len(got['lines']) != len(want['lines']):
            return False
        wa = want['lines'][0][0]
        if wa is not None and abs(((got['lines'][0][0] - wa + 90) % 180) - 90) > 4:
            return False
    if want['polys']:
        if len(got['polys']) != len(want['polys']):
            return False
        w, g = want['polys'][0], got['polys'][0]
        if w['n'] != g['n']:
            return False
        if w['rad'] is not None and w['rad'] != g['rad']:
            return False
        if w['ang'] is not None:
            n = len(w['ang'])
            def shift_ok(k):
                for i in range(n):
                    d = abs((w['ang'][i] - g['ang'][(i + k) % n] + 180) % 360 - 180)
                    if d > 4:
                        return False
                return True
            if not any(shift_ok(k) for k in range(n)):
                return False
    if want['arcs']:
        if not got['arcs'] or abs(((got['arcs'][0] - want['arcs'][0] + 180) % 360) - 180) > 8:
            return False
    return True


def main():
    path = sys.argv[1]
    verbose = '--verbose' in sys.argv
    rows = json.load(open(path, encoding='utf8'))
    good, bad = 0, []
    for i, row in enumerate(rows):
        ps = panels(row['fig'])
        want = predict(ps)
        cand = [j for j, o in enumerate(row['options']) if matches(want, read(o['fig']))]
        if cand == [row['correct']]:
            good += 1
        else:
            bad.append((i, row['correct'], cand, want))
    print(f'{path}\n  rows {len(rows)}  rule picks exactly the key: {good}')
    for i, key, cand, want in bad:
        print(f'  row {i}: key {key}, matching options {cand}, predicted {want}')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
