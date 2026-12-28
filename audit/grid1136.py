"""Batch 1136: solve the 3x3 grid three ways and check the key against the rule that fits.

Rules seen in this file:
  R1  the figures (and their fill) repeat with a fixed shift, wrapping round the grid;
  R2  the number of marks in a cell grows with row and column;
  R3  a cell is the one beside it turned by 90 or 180 degrees.
Each row is checked with every rule that fits all eight visible cells; the key must be the only option
that every fitting rule allows.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import mirror1134 as M  # noqa: E402


def sig(shapes_):
    pts = [p for s in shapes_ for p in s[1]]
    if not pts:
        return ()
    ox = sum(p[0] for p in pts) / len(pts)
    oy = sum(p[1] for p in pts) / len(pts)
    out = []
    for s in shapes_:
        geo = tuple(sorted((round(x - ox), round(y - oy)) for x, y in s[1]))
        fill = s[2] if len(s) > 2 and isinstance(s[2], str) else 'fill'
        out.append((s[0], fill, geo, round(s[3], 1) if len(s) > 3 and isinstance(s[3], float) else None))
    return tuple(sorted(out, key=repr))


def rot(sg, k):
    """turn a figure by k quarter turns about its centre"""
    out = []
    for kind, fill, geo, extra in sg:
        pts = []
        for x, y in geo:
            for _ in range(k % 4):
                x, y = -y, x
            pts.append((x, y))
        out.append((kind, fill, tuple(sorted(pts)), extra))
    return tuple(sorted(out, key=repr))


def cells(svg):
    out = {}
    for m in re.finditer(r'<g transform="translate\(([\d.]+),([\d.]+)\)">(.*?)</g>', svg or '', re.S):
        out[(round(float(m.group(1))), round(float(m.group(2))))] = sig(M.shapes_of(m.group(3)))
    return out


def part(sg, which):
    if which == 'shape':
        return tuple(sorted((k, geo, ex) for k, f, geo, ex in sg))
    return tuple(sorted(f for k, f, geo, ex in sg))


def r_index(mat, mr, mc, which):
    """the cell follows the row, the column, or the parity of row+column / row-column"""
    rows, cols = len(mat), len(mat[0])
    for kind in ('row', 'col', 'parity', 'anti'):
        table = {}
        ok = True
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] is None:
                    continue
                key = {'row': r, 'col': c, 'parity': (r + c) % 2, 'anti': (r - c) % 2}[kind]
                val = part(mat[r][c], which)
                if key in table and table[key] != val:
                    ok = False
                    break
                table[key] = val
            if not ok:
                break
        if not ok or len(table) < 2:
            continue
        key = {'row': mr, 'col': mc, 'parity': (mr + mc) % 2, 'anti': (mr - mc) % 2}[kind]
        if key in table:
            yield kind, table[key]


def r_shift(mat, mr, mc, which):
    """the same figure repeats with a fixed shift, wrapping round the grid"""
    rows, cols = len(mat), len(mat[0])
    for dr in range(-2, 3):
        for dc in range(-2, 3):
            if dr == 0 and dc == 0:
                continue
            pairs, ok = 0, True
            for r in range(rows):
                for c in range(cols):
                    if mat[r][c] is None:
                        continue
                    r2, c2 = (r + dr) % rows, (c + dc) % cols
                    if mat[r2][c2] is None:
                        continue
                    pairs += 1
                    if part(mat[r2][c2], which) != part(mat[r][c], which):
                        ok = False
            if ok and pairs >= 3:
                src = mat[(mr + dr) % rows][(mc + dc) % cols]
                if src is not None:
                    yield 'shift %+d,%+d' % (dr, dc), part(src, which)


def r_count(mat, mr, mc):
    """the number of marks in a cell grows with the row and the column"""
    counts = {}
    for r in range(len(mat)):
        for c in range(len(mat[0])):
            if mat[r][c] is not None:
                counts[(r, c)] = len(mat[r][c])
    if len(counts) < 5 or len(set(counts.values())) < 2:
        return None
    vals = sorted(counts.items())
    for a in range(-3, 5):
        for b in range(-2, 3):
            for d in range(-2, 3):
                if all(a + b * r + d * c == n for (r, c), n in vals):
                    return a + b * mr + d * mc
    return None


def r_turn(mat, mr, mc):
    """a cell is its neighbour turned by a fixed quarter turn, along the row or the column"""
    rows, cols = len(mat), len(mat[0])
    picks = set()
    for k in (1, 2, 3):
        for dr, dc in ((0, 1), (1, 0)):
            pairs, ok = 0, True
            for r in range(rows):
                for c in range(cols):
                    r2, c2 = r + dr, c + dc
                    if not (0 <= r2 < rows and 0 <= c2 < cols):
                        continue
                    a, b = mat[r][c], mat[r2][c2]
                    if a is None or b is None:
                        continue
                    pairs += 1
                    if rot(a, k) != b:
                        ok = False
            if ok and pairs >= 3:
                if 0 <= mr - dr < rows and 0 <= mc - dc < cols and mat[mr - dr][mc - dc] is not None:
                    picks.add(rot(mat[mr - dr][mc - dc], k))
                if 0 <= mr + dr < rows and 0 <= mc + dc < cols and mat[mr + dr][mc + dc] is not None:
                    picks.add(rot(mat[mr + dr][mc + dc], 4 - k))
    return picks


def solve(q):
    """the empty cell, the rules that fit the grid, and the figure each rule demands"""
    grid = cells(q['fig'])
    xs = sorted({x for x, _ in grid})
    ys = sorted({y for _, y in grid})
    mat = [[grid.get((x, y)) for x in xs] for y in ys]
    missing = [(r, c) for r in range(len(ys)) for c in range(len(xs)) if mat[r][c] is None]
    if len(xs) != 3 or len(ys) != 3 or len(missing) != 1:
        return None
    mr, mc = missing[0]
    opts = [sig(M.shapes_of(M.inner(o['fig'])[0])) for o in q['options']]
    shapes = dict(r_index(mat, mr, mc, 'shape'))
    shapes.update(dict(r_shift(mat, mr, mc, 'shape')))
    fills = dict(r_index(mat, mr, mc, 'fill'))
    fills.update(dict(r_shift(mat, mr, mc, 'fill')))
    out = {'row': mr + 1, 'col': mc + 1, 'opts': opts, 'rules': [], 'shape_rules': [],
           'fill_rules': [], 'want': None}
    sh_vals = set(shapes.values())
    fl_vals = set(fills.values())
    if len(sh_vals) == 1 and len(fl_vals) <= 1:
        sh = next(iter(sh_vals))
        fl = next(iter(fl_vals)) if fl_vals else None
        out['shape_rules'] = sorted(shapes)
        varying = len({part(m, 'fill') for row in mat for m in row if m is not None}) > 1
        out['fill_rules'] = sorted(fills) if varying else []
        out['rules'] = out['shape_rules'] + out['fill_rules']
        out['want'] = (sh, fl)
    cnt = r_count(mat, mr, mc)
    if cnt is not None:
        out['rules'].append('count')
        out['count'] = cnt
    turns = r_turn(mat, mr, mc)
    if len(turns) == 1:
        out['rules'].append('turn')
        out['turn'] = next(iter(turns))
    return out


def main():
    qs = json.load(open(sys.argv[1], encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        grid = cells(q['fig'])
        xs = sorted({x for x, _ in grid})
        ys = sorted({y for _, y in grid})
        mat = [[grid.get((x, y)) for x in xs] for y in ys]
        missing = [(r, c) for r in range(len(ys)) for c in range(len(xs)) if mat[r][c] is None]
        if len(xs) != 3 or len(ys) != 3 or len(missing) != 1:
            bad.append((i, 'grid is %dx%d with %d empty cells' % (len(ys), len(xs), len(missing))))
            continue
        mr, mc = missing[0]
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        opts = [sig(M.shapes_of(M.inner(o['fig'])[0])) for o in q['options']]
        fams = {}
        shapes = dict(r_index(mat, mr, mc, 'shape'))
        shapes.update(dict(r_shift(mat, mr, mc, 'shape')))
        fills = dict(r_index(mat, mr, mc, 'fill'))
        fills.update(dict(r_shift(mat, mr, mc, 'fill')))
        sh_vals = set(shapes.values())
        fl_vals = set(fills.values())
        if len(sh_vals) == 1:
            fams['pattern'] = set()
            sh = next(iter(sh_vals))
            if len(fl_vals) <= 1:
                fl = next(iter(fl_vals)) if fl_vals else None
                for o in opts:
                    if part(o, 'shape') == sh and (fl is None or part(o, 'fill') == fl):
                        fams['pattern'].add(opts.index(o))
            else:
                bad.append((i, 'the grid settles the shapes but not the fills'))
                continue
        elif len(sh_vals) > 1:
            bad.append((i, 'the grid does not settle the shape: %d readings' % len(sh_vals)))
            continue
        cnt = r_count(mat, mr, mc)
        if cnt is not None:
            fams['count'] = {j for j, o in enumerate(opts) if len(o) == cnt}
        turns = r_turn(mat, mr, mc)
        if len(turns) == 1:
            fams['turn'] = {j for j, o in enumerate(opts) if o in turns}
        elif len(turns) > 1:
            bad.append((i, 'the turning rule points at %d different figures' % len(turns)))
            continue
        fams = {k: v for k, v in fams.items() if v}
        if not fams:
            bad.append((i, 'no rule points at an option'))
            continue
        allowed = set.intersection(*fams.values()) if len(fams) > 1 else next(iter(fams.values()))
        rules = sorted(fams)
        hits = sorted(allowed)
        dup = len(opts) - len(set(opts))
        if hits != [key]:
            bad.append((i, 'rules %s allow option(s) %s, key %d%s'
                        % (rules, hits, key, ', %d options are identical' % dup if dup else '')))
        elif dup:
            bad.append((i, '%d options are identical, so the row has more than one right answer' % dup))
    print('rows', len(qs), 'failing:', len(bad))
    for b in bad:
        print('  row %-2d %s' % b)


if __name__ == '__main__':
    main()
