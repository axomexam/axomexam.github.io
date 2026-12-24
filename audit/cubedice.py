#!/usr/bin/env python3
"""Verifiers for the cube-and-dice bank.

Four question families, each with its own check:
  * standard die      - opposite faces add to 7;
  * two views         - the numbers seen next to X in either view are all adjacent to X, so the one number left
                        over among 1..6 is opposite X;
  * painted cube      - cut into n^3 unit cubes the counts are 8 corners, 12(n-2) edges, 6(n-2)^2 faces, (n-2)^3
                        hidden;
  * net of a cube     - the printed numbers sit on the squares of a polyomino; folding the polyomino assigns a 3D
                        normal to every square and two squares are opposite when their normals are opposite.
"""
import math
import re

WORDS = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six'}


def numbers(text):
    return [int(n) for n in re.findall(r'\b([1-6])\b', text)]


def standard(stem):
    m = re.search(r'standard die shows (\d)', stem)
    if not m:
        return None
    n = int(m.group(1))
    return 7 - n


def two_views(stem):
    m = re.search(r'show ([\d,\s]+and [\d,\s]+?) in the first view and ([\d,\s]+and [\d,\s]+?) in the second', stem)
    if not m:
        return None
    seen = numbers(m.group(1)) + numbers(m.group(2))
    target = numbers(stem.split('opposite')[-1])
    if not target:
        return None
    t = target[0]
    left = [x for x in range(1, 7) if x != t and x not in seen]
    return left[0] if len(left) == 1 else None


def painted(stem):
    m = re.search(r'cube of side (\d+) units.*?cut into (\d+) unit cubes', stem)
    if not m:
        return None
    n = int(m.group(1))
    if 'at least one face' in stem:
        return n ** 3 - max(n - 2, 0) ** 3
    faces = re.search(r'(three|two|one|no) faces? painted', stem)
    if not faces:
        return None
    k = {'three': 3, 'two': 2, 'one': 1, 'no': 0}[faces.group(1)]
    if n < 2:
        return 8 if k == 3 else 0
    return {3: 8, 2: 12 * (n - 2), 1: 6 * (n - 2) ** 2, 0: (n - 2) ** 3}[k]


def net_cells(svg):
    """The printed numbers on the net, snapped to the square grid they sit on."""
    out = []
    for m in re.finditer(r'<text[^>]*x="([\d.]+)"[^>]*y="([\d.]+)"[^>]*>(\d)</text>', svg):
        out.append((float(m.group(1)), float(m.group(2)), int(m.group(3))))
    if len(out) != 6:
        out = []
        for m in re.finditer(r'<text[^>]*>(\d)</text>', svg):
            tag = m.group(0)
            x = re.search(r'x="([\d.]+)"', tag)
            y = re.search(r'y="([\d.]+)"', tag)
            if x and y:
                out.append((float(x.group(1)), float(y.group(1)), int(m.group(1))))
    return out


def net_pairs(svg):
    """The three opposite pairs the net folds into, as {number: its opposite}."""
    cells = net_cells(svg)
    if len(cells) != 6:
        return None
    xs = sorted({round(c[0]) for c in cells})
    ys = sorted({round(c[1]) for c in cells})
    step = min([b - a for a, b in zip(xs, xs[1:])] + [b - a for a, b in zip(ys, ys[1:])] or [0])
    if not step:
        return None
    grid = {(round((x - xs[0]) / step), round((y - ys[0]) / step)): v for x, y, v in cells}
    if len(grid) != 6:
        return None
    start = next(iter(grid))
    frames = {start: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    todo = [start]
    while todo:
        cell = todo.pop()
        r, d, n = frames[cell]
        for (di, dj), (nr, nd, nn) in (
                ((1, 0), ((-n[0], -n[1], -n[2]), d, r)),
                ((-1, 0), (n, d, (-r[0], -r[1], -r[2]))),
                ((0, 1), (r, (-n[0], -n[1], -n[2]), d)),
                ((0, -1), (r, n, (-d[0], -d[1], -d[2])))):
            nb = (cell[0] + di, cell[1] + dj)
            if nb in grid and nb not in frames:
                frames[nb] = (nr, nd, nn)
                todo.append(nb)
    if len(frames) != 6:
        return None
    normals = {grid[c]: f[2] for c, f in frames.items()}
    if len({tuple(-x for x in v) for v in normals.values()} | set(normals.values())) != 6:
        return None
    return {v: w for v, nv in normals.items() for w, nw in normals.items()
            if nw == tuple(-x for x in nv)}


def net_opposite(svg, target):
    cells = net_cells(svg)
    if len(cells) != 6:
        return None, 'no readable numbers on the net'
    xs = sorted({round(c[0]) for c in cells})
    ys = sorted({round(c[1]) for c in cells})
    step = min([b - a for a, b in zip(xs, xs[1:])] + [b - a for a, b in zip(ys, ys[1:])] or [0])
    if not step:
        return None, 'numbers do not sit on a grid'
    grid = {}
    for x, y, v in cells:
        grid[(round((x - xs[0]) / step), round((y - ys[0]) / step))] = v
    if len(grid) != 6:
        return None, 'two numbers share a square'
    start = next(iter(grid))
    frames = {start: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    todo = [start]
    while todo:
        cell = todo.pop()
        r, d, n = frames[cell]
        for (di, dj), (nr, nd, nn) in (
                ((1, 0), ((-n[0], -n[1], -n[2]), d, r)),
                ((-1, 0), (n, d, (-r[0], -r[1], -r[2]))),
                ((0, 1), (r, (-n[0], -n[1], -n[2]), d)),
                ((0, -1), (r, n, (-d[0], -d[1], -d[2])))):
            nb = (cell[0] + di, cell[1] + dj)
            if nb in grid and nb not in frames:
                frames[nb] = (nr, nd, nn)
                todo.append(nb)
    if len(frames) != 6:
        return None, 'the net is not one connected piece'
    normals = {grid[c]: f[2] for c, f in frames.items()}
    if len({tuple(-x for x in v) for v in normals.values()} | set(normals.values())) != 6:
        return None, 'the net does not fold into a cube'
    t = target
    if t not in normals:
        return None, 'the asked number is not on the net'
    want = tuple(-x for x in normals[t])
    for v, nrm in normals.items():
        if nrm == want:
            return v, ''
    return None, 'no opposite face'


def _fold_normals(cells):
    """Normal of every square of a hexomino once folded, or None when it does not close into a cube."""
    cells = sorted(cells)
    frames = {cells[0]: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    todo = [cells[0]]
    while todo:
        cell = todo.pop()
        r, d, n = frames[cell]
        for (di, dj), (nr, nd, nn) in (
                ((1, 0), ((-n[0], -n[1], -n[2]), d, r)),
                ((-1, 0), (n, d, (-r[0], -r[1], -r[2]))),
                ((0, 1), (r, (-n[0], -n[1], -n[2]), d)),
                ((0, -1), (r, n, (-d[0], -d[1], -d[2])))):
            nb = (cell[0] + di, cell[1] + dj)
            if nb in cells and nb not in frames:
                frames[nb] = (nr, nd, nn)
                todo.append(nb)
    if len(frames) != len(cells):
        return None
    normals = {c: f[2] for c, f in frames.items()}
    if len(set(normals.values())) != len(cells):
        return None
    return normals


def net_pairs_any(svg):
    """Opposite pairs of a net whose squares carry letters or colours instead of digits."""
    squares = []
    for m in re.finditer(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg):
        x, y, w, h = (float(m.group(i)) for i in range(1, 5))
        if abs(w - h) < 2 and w > 20:
            squares.append((x, y, w))
    if len(squares) != 6:
        return None
    step = min(min(s[2] for s in squares), 46)
    xs = sorted({round(s[0]) for s in squares})
    ys = sorted({round(s[1]) for s in squares})
    ox, oy = xs[0], ys[0]
    cells = {(round((s[0] - ox) / step), round((s[1] - oy) / step)): s for s in squares}
    labels = {}
    for m in re.finditer(r'<text([^>]*)>([^<>]+)</text>', svg):
        attrs, body = m.group(1), m.group(2).strip()
        tx = re.search(r'x="([\d.]+)"', attrs)
        ty = re.search(r'y="([\d.]+)"', attrs)
        if not (tx and ty) or not body:
            continue
        x, y = float(tx.group(1)), float(ty.group(1))
        for cell, (sx, sy, w) in cells.items():
            if sx <= x <= sx + w and sy <= y <= sy + w:
                labels[cell] = body
    if len(labels) != 6:
        return None
    normals = _fold_normals(cells.keys())
    if not normals:
        return None
    face = {labels[c]: normals[c] for c in cells if c in labels}
    return {a: b for a, na in face.items() for b, nb in face.items() if nb == tuple(-v for v in na)}


def opposite_by_elimination(seen_with):
    """`seen_with` maps a face to the set of faces drawn next to it; the face left over is the opposite one."""
    out = {}
    universe = set()
    for t, near in seen_with.items():
        universe |= near | {t}
    for t, near in seen_with.items():
        left = [x for x in universe if x != t and x not in near]
        out[t] = left[0] if len(left) == 1 else None
    return out
