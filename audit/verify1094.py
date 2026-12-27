"""Batch 1094: recompute every key in the non-verbal reasoning file from the figure data."""
import json
import re
import sys

P = ('data/exams/assam-police-si/logical-reasoning/non-verbal-reasoning/question-001.json')
COLOURS = {'#dc2626': 'Red', '#16a34a': 'Green', '#7c3aed': 'Purple', '#2563eb': 'Blue',
           '#f59e0b': 'Orange', '#eab308': 'Yellow', '#0ea5e9': 'Blue', '#f8fafc': 'White',
           '#f97316': 'Orange', '#facc15': 'Yellow'}


def opt_symbol(o):
    fig = o.get('fig') or ''
    m = re.search(r'>([^<>]{1,6})</text>', fig)
    if m and m.group(1).strip():
        return m.group(1).strip()
    m = re.search(r'fill="(#[0-9a-fA-F]{6})"', fig)
    if m:
        return COLOURS.get(m.group(1).lower(), m.group(1))
    return None


def positions(fig):
    """Three faces per dice position, with the symbol on each face."""
    faces = [(p, None) for p in re.findall(r'<polygon points="([^"]+)"', fig)]
    out = []
    for i, (pts, _) in enumerate(faces):
        nums = [tuple(map(float, p.split(','))) for p in pts.split()]
        cx = sum(p[0] for p in nums) / 4.0
        cy = sum(p[1] for p in nums) / 4.0
        out.append([(cx, cy), None])
    return out


def dice_positions(fig):
    """Split a dice figure into positions (one die per ~110 px of width) and read each face."""
    polys = re.findall(r'<polygon points="([^"]+)"[^>]*fill="([^"]+)"', fig)
    texts = [(float(x), float(y), t) for x, y, t in
             re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]+)</text>', fig)]
    circles = [(float(x), float(y)) for x, y in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)"', fig)]
    faces = []
    for pts, fill in polys:
        nums = [tuple(map(float, p.split(','))) for p in pts.split()]
        faces.append({'cx': sum(p[0] for p in nums) / 4.0, 'cy': sum(p[1] for p in nums) / 4.0,
                      'pts': nums, 'fill': fill, 'label': None, 'pips': 0})
    for x, y, t in texts:
        if float(y) > 100:          # the small position captions under each die
            continue
        best = min(faces, key=lambda f: (f['cx'] - x) ** 2 + (f['cy'] - y) ** 2)
        best['label'] = t.strip()
    for x, y in circles:
        best = min(faces, key=lambda f: (f['cx'] - x) ** 2 + (f['cy'] - y) ** 2)
        best['pips'] += 1
    for f in faces:
        if f['label'] is None:
            if f['pips']:
                f['label'] = str(f['pips'])
            else:
                f['label'] = COLOURS.get(f['fill'].lower(), f['fill'])
    # group faces into dice by x position
    faces.sort(key=lambda f: f['cx'])
    dice, cur, last = [], [], None
    for f in faces:
        if last is not None and f['cx'] - last > 60:
            dice.append(cur)
            cur = []
        cur.append(f['label'])
        last = f['cx']
    if cur:
        dice.append(cur)
    return dice


def opposite_from_dice(dice, target, universe):
    seen = set()
    for d in dice:
        if target in d:
            seen.update(x for x in d if x != target)
    others = universe - seen - {target}
    return others.pop() if len(others) == 1 else None


def cube_count(n, k, kind):
    if kind == 'exactly':
        return {3: 8, 2: 12 * (n - 2), 1: 6 * (n - 2) ** 2, 0: (n - 2) ** 3}[k]
    if kind == 'atleast':
        if k == 1:
            return n ** 3 - (n - 2) ** 3
        return n ** 3 - (n - 2) ** 3 - 6 * (n - 2) ** 2
    if kind == 'atmost':
        return (n - 2) ** 3 + 6 * (n - 2) ** 2
    raise ValueError(kind)


def cube_three_colour(n, what):
    if what.startswith('all three'):
        return 8
    if what.startswith('exactly two'):
        return 12 * (n - 2)
    if what.startswith('only one'):
        return 6 * (n - 2) ** 2
    raise ValueError(what)


def fold_net(fig):
    """Return {symbol: opposite symbol} by folding the six squares of the net."""
    cells = {}
    for x, y, w, h in re.findall(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)"', fig):
        cells[(int(x), int(y))] = None
    # the outer frame is the first rect; drop anything touching the 2 px border
    cells = {k: v for k, v in cells.items() if k != (2, 2)}
    for x, y, t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]+)</text>', fig):
        x, y = float(x), float(y)
        best = min(cells, key=lambda c: (c[0] + 23 - x) ** 2 + (c[1] + 23 - y) ** 2)
        cells[best] = t.strip()
    if any(v is None for v in cells.values()):
        fills = re.findall(r'<rect x="(\d+)" y="(\d+)" width="46" height="46" fill="(#[0-9a-fA-F]{6})"', fig)
        for x, y, f in fills:
            key = (int(x), int(y))
            if key in cells and cells[key] is None:
                cells[key] = COLOURS.get(f.lower(), f)
    start = next(iter(cells))
    basis = {start: ((0, 0, 1), (1, 0, 0), (0, 1, 0))}
    todo = [start]
    while todo:
        c = todo.pop()
        n, e, s = basis[c]
        for d, (dr, dc) in ((('E'), (0, 1)), (('W'), (0, -1)), (('S'), (1, 0)), (('N'), (-1, 0))):
            nb = (c[0] + dc * 46, c[1] + dr * 46)
            if nb not in cells or nb in basis:
                continue
            if d == 'E':
                basis[nb] = (e, (-n[0], -n[1], -n[2]), s)
            elif d == 'W':
                basis[nb] = ((-e[0], -e[1], -e[2]), n, s)
            elif d == 'S':
                basis[nb] = (s, e, (-n[0], -n[1], -n[2]))
            else:
                basis[nb] = ((-s[0], -s[1], -s[2]), e, n)
            todo.append(nb)
    pairs = {}
    for c, (n, _, _) in basis.items():
        for c2, (n2, _, _) in basis.items():
            if c != c2 and n == (-n2[0], -n2[1], -n2[2]):
                pairs[cells[c]] = cells[c2]
    return pairs


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]
        sym = opt_symbol(key)
        exp = None
        if i <= 17:
            target = re.search(r'opposite to (\w+)\?', stem).group(1)
            dice = dice_positions(q['fig'])
            universe = {opt_symbol(o) for o in q['options']} | {target}
            exp = opposite_from_dice(dice, target, universe)
        elif i <= 53:
            n = int(re.search(r'into (\d+) ×', stem).group(1))
            m = re.search(r'exactly (\d+) face|at least (\d+) face|at most (\d+) face', stem)
            kind = 'exactly' if m.group(1) else 'atleast' if m.group(2) else 'atmost'
            k = int(m.group(1) or m.group(2) or m.group(3))
            exp = str(cube_count(n, k, kind))
        elif i <= 61:
            n = int(re.search(r'into (\d+) ×', stem).group(1))
            what = re.search(r'(all three colours|exactly two colours|only one colour)', stem).group(1)
            exp = str(cube_three_colour(n, what))
        elif i <= 69:
            target = re.search(r'opposite to (\w+)\?', stem).group(1)
            pairs = {k.upper(): v for k, v in fold_net(q['fig']).items()}
            exp = pairs.get(target.upper())
        elif i == 70:
            exp = 'mirror'
            sym = 'mirror' if re.search(r'translate\(100,0\) scale\(-1,1\)', key['fig']) else 'wrong'
            others = [j for j, o in enumerate(q['options'])
                      if re.search(r'translate\(100,0\) scale\(-1,1\)', o['fig'])]
            if len(others) != 1:
                exp = 'not unique'
            sym = str(q['correct']) if others == [q['correct']] else 'wrong'
            exp = str(q['correct'])
        elif i == 71:
            others = [j for j, o in enumerate(q['options'])
                      if re.search(r'translate\(0,100\) scale\(1,-1\)', o['fig'])]
            exp = str(q['correct'])
            sym = str(q['correct']) if others == [q['correct']] else 'wrong'
        else:
            counts = [len(re.findall(r'<circle', o['fig'])) for o in q['options']]
            exp = str(max(counts))
            sym = str(len(re.findall(r'<circle', key['fig'])))
        ok = str(exp).upper() == str(sym).upper()
        if not ok:
            bad.append((i, exp, sym, q['correct']))
    print('rows', len(qs), 'mismatch', len(bad))
    for b in bad:
        print('  row', b[0], 'expected', b[1], 'key figure', b[2], 'index', b[3])


if __name__ == '__main__':
    sys.exit(main())
