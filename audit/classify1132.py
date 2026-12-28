"""Batch 1132: measure the four figures of an odd-one-out row and test the claim the row makes.

Every panel is read as a set of drawn shapes (a ring with a dot is two shapes, four dots are four
shapes), so a claim about dots, nesting or size can be tested on the drawing itself.
"""
import json
import math
import re
import sys

PANELS = [(15, 115), (125, 225), (235, 335), (345, 445)]
LETTERS = 'ABCD'


def raw(svg):
    out = []
    for m in re.finditer(r'<path d="([^"]+)"([^/]*)/>', svg or ''):
        d, rest = m.groups()
        start = re.match(r'\s*M\s*([-\d.]+)[ ,]+([-\d.]+)', d)
        nums = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', d)]
        pts = [(float(start.group(1)), float(start.group(2)))] if start else []
        if re.search(r'[AQC]', d) and len(nums) >= 2:
            pts.append((nums[-2], nums[-1]))
        elif len(nums) >= 4:
            pts += [(nums[i], nums[i + 1]) for i in range(2, len(nums) - 1, 2)]
        out.append(('curve' if re.search(r'[AQC]', d) else 'polyline', pts, 'none'))
    for m in re.finditer(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"([^/]*)/>', svg or ''):
        x1, y1, x2, y2, rest = m.groups()
        if 'e2e8f0' in rest:
            continue
        out.append(('line', [(float(x1), float(y1)), (float(x2), float(y2))], 'none'))
    for m in re.finditer(r'<polyline points="([^"]+)"([^/]*)/>', svg or ''):
        pts = [(float(a), float(b)) for a, b in (p.split(',') for p in m.group(1).split())]
        out.append(('polyline', pts, 'none'))
    for m in re.finditer(r'<polygon points="([^"]+)"([^/]*)/>', svg or ''):
        pts = [(float(a), float(b)) for a, b in (p.split(',') for p in m.group(1).split())]
        out.append(('polygon', pts, 'none' if 'fill="none"' in m.group(2) else 'fill'))
    for m in re.finditer(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([-\d.]+)"([^/]*)/>', svg or ''):
        x, y, r, rest = m.groups()
        out.append(('circle', [(float(x), float(y))], 'none' if 'fill="none"' in rest else 'fill', float(r)))
    for m in re.finditer(r'<ellipse cx="([-\d.]+)" cy="([-\d.]+)" rx="([-\d.]+)" ry="([-\d.]+)"([^/]*)/>', svg or ''):
        x, y, rx, ry, rest = m.groups()
        out.append(('oval', [(float(x), float(y))], 'none' if 'fill="none"' in rest else 'fill',
                    (float(rx), float(ry))))
    for m in re.finditer(r'<rect x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="([-\d.]+)"([^/]*)/>', svg or ''):
        if 'e2e8f0' in m.group(5):
            continue
        x, y, w, h, rest = m.groups()
        out.append(('rect', [(float(x), float(y)), (float(x) + float(w), float(y) + float(h))],
                    'none' if 'fill="none"' in rest else 'fill'))
    return out


def centre(shape):
    pts = shape[1]
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def panels(svg):
    grouped = [[] for _ in PANELS]
    for s in raw(svg):
        cx = centre(s)[0]
        for k, (lo, hi) in enumerate(PANELS):
            if lo <= cx <= hi:
                grouped[k].append(s)
                break
    return grouped


def sides(pts):
    out = []
    for p in pts:
        if not out or math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 1e-6:
            out.append(p)
    if len(out) > 1 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) < 1e-6:
        out.pop()
    return len(out)


def convex(pts):
    n = sides(pts)
    if n < 3:
        return True
    sign = 0
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        x3, y3 = pts[(i + 2) % n]
        cross = (x2 - x1) * (y3 - y2) - (y2 - y1) * (x3 - x2)
        if abs(cross) < 1e-9:
            continue
        s = 1 if cross > 0 else -1
        if sign == 0:
            sign = s
        elif s != sign:
            return False
    return True


def mirrors(pts):
    """does the outline map onto itself under a reflection about an axis through its centre"""
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    for deg in (0, 22.5, 45, 67.5, 90, 112.5, 135, 157.5):
        c, s = math.cos(math.radians(2 * deg)), math.sin(math.radians(2 * deg))
        ok = True
        for (x, y) in pts:
            dx, dy = x - cx, y - cy
            rx, ry = dx * c + dy * s, dx * s - dy * c
            if not any(math.hypot(cx + rx - q[0], cy + ry - q[1]) < 2.0 for q in pts):
                ok = False
                break
        if ok:
            return True
    return False


def regular(pts):
    n = sides(pts)
    if n < 3:
        return False
    lens = []
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        lens.append(math.hypot(x2 - x1, y2 - y1))
    if (max(lens) - min(lens)) >= 1.0:
        return False
    angs = []
    for i in range(n):
        a, b, c = pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        v1 = (a[0] - b[0], a[1] - b[1])
        v2 = (c[0] - b[0], c[1] - b[1])
        ang = math.degrees(math.acos(max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) /
                                                 (math.hypot(*v1) * math.hypot(*v2))))))
        angs.append(ang)
    return (max(angs) - min(angs)) < 3.0


def direction(pts):
    n = len(pts)
    if n == 3:                                   # arrow head: the tip is the vertex opposite the longest side
        best, tip = -1, 0
        for i in range(3):
            a, b, c = pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3]
            ln = math.hypot(b[0] - a[0], b[1] - a[1])
            if ln > best:
                best, tip = ln, (i + 2) % 3
        cx = sum(p[0] for p in pts) / 3.0
        cy = sum(p[1] for p in pts) / 3.0
        ax, ay = pts[tip]
        return int(round((math.degrees(math.atan2(ay - cy, ax - cx)) % 360) / 45)) % 8
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    ax, ay = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
    return int(round((math.degrees(math.atan2(ay - cy, ax - cx)) % 360) / 45)) % 8


def sig(panel):
    d = {'count': len(panel), 'dots': 0, 'filled': 0, 'outline': 0, 'kind': None, 'n': None,
         'w': 0, 'h': 0, 'convex': None, 'mirror': None, 'regular': None, 'dir': None,
         'r': None, 'closed': None, 'xs': [], 'ys': [], 'curved': False, 'oval_r': None}
    big = None
    for s in panel:
        pts = s[1]
        w = max(p[0] for p in pts) - min(p[0] for p in pts)
        h = max(p[1] for p in pts) - min(p[1] for p in pts)
        if s[0] == 'circle':
            if s[3] < 15:
                d['dots'] += 1
                d['xs'].append(pts[0][0])
                d['ys'].append(pts[0][1])
                continue
            d['r'] = max(d['r'] or 0, s[3])
            d['filled' if s[2] == 'fill' else 'outline'] += 1
            d['kind'] = d['kind'] or 'circle'
            d['closed'] = True
            d['convex'] = True
            d['mirror'] = True
        elif s[0] == 'oval':
            d['filled' if s[2] == 'fill' else 'outline'] += 1
            d['kind'] = 'oval'
            d['oval_r'] = s[3]
            d['closed'] = True
            d['mirror'] = True
        else:
            d['outline' if s[2] == 'none' else 'filled'] += 1
            d['closed'] = s[0] != 'polyline'
            if s[0] == 'rect':
                d['kind'] = d['kind'] or 'rect'
                d['n'] = 4
                d['convex'] = True
                d['regular'] = True
                d['mirror'] = True
                d['dir'] = 0
            elif s[0] == 'polygon':
                d['kind'] = d['kind'] or 'polygon'
                d['n'] = sides(pts)
                d['convex'] = convex(pts)
                d['regular'] = regular(pts)
                d['mirror'] = mirrors(pts)
                d['dir'] = direction(pts)
            elif s[0] == 'curve':
                d['kind'] = d['kind'] or 'curve'
                d['curved'] = True
            else:
                d['kind'] = d['kind'] or 'polyline'
        if big is None or w * h > big[0] * big[1]:
            big = (w, h)
    if big:
        d['w'], d['h'] = round(big[0]), round(big[1])
    if d['r']:
        d['w'] = d['h'] = round(2 * d['r'])
    if d.get('oval_r'):
        d['w'], d['h'] = round(2 * d['oval_r'][0]), round(2 * d['oval_r'][1])
    return d


def test(text, s):
    t = text.lower()
    if 'arrow' in t:
        if 'pointing up' in t:
            return s['dir'] == 6
        if 'pointing down' in t:
            return s['dir'] == 2
        if 'pointing left' in t:
            return s['dir'] in (3, 4, 5)
        if 'pointing right' in t:
            return s['dir'] in (0, 1, 7)
        if 'vertical' in t:
            return s['h'] > s['w']
        if 'horizontal' in t:
            return s['w'] > s['h']
    pairs = [
        ('filled', lambda: s['filled'] > 0 and s['outline'] == 0),
        ('empty', lambda: s['outline'] > 0 and s['filled'] == 0),
        ('circle', lambda: s['kind'] in ('circle', 'oval')),
        ('square', lambda: s['kind'] == 'rect' or (s['n'] == 4 and s['regular'])),
        ('triangle', lambda: s['n'] == 3),
        ('pentagon', lambda: s['n'] == 5),
        ('hexagon', lambda: s['n'] == 6),
        ('quadrilateral', lambda: s['n'] == 4),
        ('even number of sides', lambda: s['n'] is not None and s['n'] % 2 == 0),
        ('odd number of sides', lambda: s['n'] is not None and s['n'] % 2 == 1),
        ('polygon', lambda: s['n'] is not None),
        ('with a dot', lambda: s['dots'] > 0),
        ('without a dot', lambda: s['dots'] == 0),
        ('two dots', lambda: s['dots'] == 2),
        ('three dots', lambda: s['dots'] == 3),
        ('four dots', lambda: s['dots'] == 4),
        ('five dots', lambda: s['dots'] == 5),
        ('single dot', lambda: s['dots'] == 1),
        ('convex', lambda: s['convex'] is True),
        ('star', lambda: s['convex'] is False),
        ('symmetric', lambda: s['mirror'] is True),
        ('regular', lambda: s['regular'] is True),
        ('parallelogram', lambda: s['n'] == 4 and s['mirror'] is False),
        ('right-angled', lambda: s['n'] == 3 and s['mirror'] is False),
        ('curved', lambda: s['kind'] in ('circle', 'oval', 'curve')),
        ('straight', lambda: s['n'] is not None),
        ('open', lambda: s['closed'] is False),
        ('closed', lambda: s['closed'] is True),
        ('shape inside', lambda: s['count'] >= 2 and s['dots'] == 0),
        ('single shape', lambda: s['count'] == 1 and s['dots'] == 0),
        ('small', lambda: max(s['w'], s['h']) <= 45),
        ('large', lambda: max(s['w'], s['h']) >= 55),
        ('short', lambda: max(s['w'], s['h']) <= 20),
        ('long', lambda: max(s['w'], s['h']) >= 25),
        ('diamond', lambda: s['n'] == 4 and s['dir'] in (1, 3, 5, 7)),
        ('corners', lambda: s['n'] is not None),
        ('vertical line', lambda: s['dots'] > 1 and max(s['xs']) - min(s['xs']) < 4),
        ('horizontal line', lambda: s['dots'] > 1 and max(s['ys']) - min(s['ys']) < 4),
    ]
    for name, fn in pairs:
        if name in t:
            return fn()
    return None


def parse(text):
    m = re.search(r'Figures ([A-D]{2,3}) (?:are|have) (.*?), while figure ([A-D]) (?:is|has) (.*?)\.?$', text)
    if not m:
        return None, None, None
    return m.group(1), m.group(3), (m.group(2), m.group(4))


def main():
    path = sys.argv[1]
    qs = json.load(open(path, encoding='utf8'))
    fails = []
    for i, q in enumerate(qs):
        sigs = [sig(p) for p in panels(q['fig'])]
        same, odd, claims = parse(q['explanation']['en'])
        if not same:
            fails.append((i, 'the sentence does not name the four figures', None))
            continue
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        prob = []
        for L in same:
            if test(claims[0], sigs[LETTERS.index(L)]) is not True:
                prob.append('%s fails "%s"' % (L, claims[0]))
        if test(claims[1], sigs[LETTERS.index(odd)]) is not True:
            prob.append('%s does not fit "%s"' % (odd, claims[1]))
        for L in same:
            if test(claims[1], sigs[LETTERS.index(L)]) is not False:
                prob.append('%s also fits "%s"' % (L, claims[1]))
        if LETTERS[key] != odd:
            prob.append('key %s but odd named %s' % (LETTERS[key], odd))
        if prob:
            fails.append((i, '; '.join(prob), claims))
    print('rows', len(qs), 'failing the claim test:', len(fails))
    for f in fails:
        print('  row %-2d %s' % (f[0], f[1]))


if __name__ == '__main__':
    main()


def odd_feature(sigs):
    """the features on which exactly one of the four differs from the other three"""
    feats = {
        'fill': lambda s: 'filled' if s['filled'] and not s['outline'] else 'empty' if s['outline'] and not s['filled'] else 'mixed',
        'parity': lambda s: (s['n'] % 2) if s['n'] else None,
        'sides': lambda s: s['n'],
        'kind': lambda s: s['kind'],
        'dots': lambda s: s['dots'],
        'width': lambda s: s['w'] or None,
        'length': lambda s: max(s['w'], s['h']) or None,
        'dir': lambda s: s['dir'],
        'convex': lambda s: s['convex'],
        'mirror': lambda s: s['mirror'],
        'regular': lambda s: s['regular'],
        'closed': lambda s: s['closed'],
        'nest': lambda s: s['count'],
        'dotline': lambda s: ('v' if max(s['ys']) - min(s['ys']) > max(s['xs']) - min(s['xs']) else 'h')
        if s['dots'] > 1 else None,
    }
    out = []
    for name, fn in feats.items():
        vals = [fn(s) for s in sigs]
        for k, v in enumerate(vals):
            if v is None:
                continue
            others = [vals[j] for j in range(len(vals)) if j != k]
            if None in others or not others:
                continue
            if all(o == others[0] for o in others) and others[0] != v:
                out.append((name, k, others[0], v))
    return out


def shape_key(s, ox, oy):
    """geometry of one drawn shape, shifted by the centre of the whole figure"""
    pts = s[1]
    geo = tuple((round(x - ox), round(y - oy)) for x, y in pts)
    return (s[0], s[2], geo, round(s[3], 1) if len(s) > 3 and isinstance(s[3], float) else s[3] if len(s) > 3 else None)


def same_pic(option_svg, panel_shapes):
    def keys(shapes):
        if not shapes:
            return []
        cx = sum(centre(s)[0] for s in shapes) / len(shapes)
        cy = sum(centre(s)[1] for s in shapes) / len(shapes)
        return [shape_key(s, cx, cy) for s in shapes]
    a = keys(raw(option_svg))
    b = keys(panel_shapes)
    if len(a) != len(b) or not a:
        return False
    pool = list(b)
    for k in a:
        hit = None
        for cand in pool:
            if cand[0] != k[0] or cand[1] != k[1] or cand[3] != k[3]:
                continue
            if len(cand[2]) == len(k[2]) and all(
                    math.hypot(p[0] - q[0], p[1] - q[1]) < 2.0 for p, q in zip(cand[2], k[2])):
                hit = cand
                break
        if hit is None:
            return False
        pool.remove(hit)
    return True


def key_check(q):
    sigs = [sig(p) for p in panels(q['fig'])]
    feats = odd_feature(sigs)
    odds = {k for _, k, _, _ in feats}
    if len(odds) != 1:
        return ['the odd figure is not unique: ' + str(sorted(odds))]
    odd = odds.pop()
    key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
    prob = []
    if key != odd:
        prob.append('key is %s but the odd figure is %s' % (LETTERS[key], LETTERS[odd]))
    hits = [j for j, o in enumerate(q['options']) if same_pic(o.get('fig', ''), panels(q['fig'])[odd])]
    if hits != [key]:
        prob.append('options showing the odd figure: %s' % hits)
    return prob
