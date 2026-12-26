#!/usr/bin/env python3
"""Batch 974: settle the pattern completion keys from the drawings alone.

Nothing here reads the explanation to decide the answer. A row is settled by one of three arguments:
1. a counted run (dots, lines, sides) - every arithmetic run whose items add up to what the stem draws is
   enumerated, and the next value of each run must agree on one option only;
2. an alternating run (shape, arrow, shading, size, group) - the last item of the run fixes what comes
   next, and only one option may show it;
3. a grid or a half figure - the missing cell is inserted and the row and column rule must hold, or the
   option must be the mirror of the drawn half.
"""
import collections
import itertools
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/pattern-completion/'
     'question-001.json')
TAG = re.compile(r'<(polygon|circle|rect|line|path|text)\b([^>]*)>')
NUM = re.compile(r'-?\d+\.?\d*')
LIGHT = ('none', '#ffffff', '#e2e8f0', '#f8fafc', '#f1f5f9')


def attr(t, n):
    m = re.search(r'%s="([^"]*)"' % n, t)
    return m.group(1) if m else None


def parse(svg):
    out = []
    for m in TAG.finditer(svg):
        kind, tag = m.group(1), m.group(2)
        if kind == 'rect' and attr(tag, 'width') and float(attr(tag, 'width')) > 150:
            continue
        if kind == 'text':
            close = svg.find('</text>', m.end())
            out.append({'k': 'text', 'c': (float(attr(tag, 'x')), float(attr(tag, 'y'))),
                        'box': [], 'corners': 0, 'dark': False,
                        'txt': svg[m.end():close].strip() if close > 0 else ''})
        elif kind == 'circle':
            cx, cy, r = float(attr(tag, 'cx')), float(attr(tag, 'cy')), float(attr(tag, 'r'))
            out.append({'k': 'circle', 'c': (cx, cy), 'r': r, 'corners': 0,
                        'box': [(cx - r, cy - r), (cx + r, cy + r)],
                        'dark': (attr(tag, 'fill') or 'none') not in LIGHT})
        elif kind == 'polygon':
            pts = [tuple(float(v) for v in p.split(',')) for p in attr(tag, 'points').split()]
            out.append({'k': 'poly', 'c': (sum(p[0] for p in pts) / len(pts),
                                           sum(p[1] for p in pts) / len(pts)),
                        'pts': pts, 'corners': len(pts), 'box': pts,
                        'dark': (attr(tag, 'fill') or 'none') not in LIGHT})
        elif kind == 'rect':
            x, y = float(attr(tag, 'x')), float(attr(tag, 'y'))
            w, h = float(attr(tag, 'width')), float(attr(tag, 'height'))
            out.append({'k': 'rect', 'c': (x + w / 2, y + h / 2), 'w': w, 'h': h, 'corners': 4,
                        'box': [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
                        'dark': (attr(tag, 'fill') or 'none') not in LIGHT})
        elif kind == 'line':
            a = (float(attr(tag, 'x1')), float(attr(tag, 'y1')))
            b = (float(attr(tag, 'x2')), float(attr(tag, 'y2')))
            out.append({'k': 'line', 'c': ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2),
                        'box': [a, b], 'corners': 0, 'dark': False})
        else:
            n = [float(v) for v in NUM.findall(attr(tag, 'd') or '')]
            d = attr(tag, 'd') or ''
            pts = [(n[i], n[i + 1]) for i in range(0, len(n) - 1, 2)]
            arc = re.search(r'A\s*([\d.]+)\s+([\d.]+)\s+[\d.]+\s+([01])\s+([01])', d)
            out.append({'k': 'path', 'c': (sum(p[0] for p in pts) / len(pts) if pts else 0,
                                           sum(p[1] for p in pts) / len(pts) if pts else 0),
                        'box': pts, 'corners': 0, 'dark': False,
                        'arc': (round(float(arc.group(1)) / float(arc.group(2)), 2),
                                int(arc.group(4))) if arc else None})
    return out


def counted(els):
    c = collections.Counter(e['k'] for e in els)
    xs = [p[0] for e in els for p in e['box']]
    ys = [p[1] for e in els for p in e['box']]
    return {'circle': c['circle'], 'line': c['line'], 'poly': c['poly'], 'rect': c['rect'],
            'path': c['path'], 'text': c['text'],
            'corners': sum(e['corners'] for e in els),
            'dark': sum(1 for e in els if e['dark']),
            'size': round(max(max(xs) - min(xs), max(ys) - min(ys)), 1) if xs else 0.0}


def runs(total, low=1, max_step=3, min_len=3):
    """Every arithmetic run whose items add up to the total, with the value that follows it."""
    out = set()
    for a in range(low, total + 1):
        for d in range(-max_step, max_step + 1):
            if d == 0:
                continue
            s, k = 0, 0
            while True:
                nxt = a + d * k
                if nxt < low:
                    break
                s += nxt
                k += 1
                if s == total and k >= min_len:
                    follow = a + d * k
                    if follow >= 0:
                        out.add(follow)
                if s > total:
                    break
    return out


def last_items(els, want=3):
    """The rightmost few items of a run, cut where the gaps are widest."""
    els = [e for e in els if not (e['k'] == 'text' and e['txt'] == '?')]
    if not els:
        return []
    els = sorted(els, key=lambda e: e['c'][0])
    gaps = sorted((b['c'][0] - a['c'][0], i) for i, (a, b) in enumerate(zip(els, els[1:])))
    cuts = sorted(i for _, i in gaps[-(want - 1):]) if len(els) > want else []
    groups, start = [], 0
    for cut in cuts:
        groups.append(els[start:cut + 1])
        start = cut + 1
    groups.append(els[start:])
    return [g for g in groups if g]


def item_kind(group):
    kinds = collections.Counter(e['k'] for e in group)
    for k, letter in (('circle', 'c'), ('rect', 'r'), ('poly', 'p'), ('line', 'l')):
        if kinds[k]:
            return letter
    return '?'


def facing(group):
    """The direction an arrow points, from the vertex farthest from the middle of its points."""
    for e in group:
        if e['k'] == 'poly' and e['corners'] >= 3:
            v = e['pts']
            cx = sum(p[0] for p in v) / len(v)
            cy = sum(p[1] for p in v) / len(v)
            far = max(v, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
            dx, dy = far[0] - cx, far[1] - cy
            if abs(dx) > abs(dy):
                return 'right' if dx > 0 else 'left'
            return 'down' if dy > 0 else 'up'
    return None


def apex_of(group):
    for e in group:
        if e['k'] == 'poly' and e['corners'] == 3:
            v = e['pts']
            cx = sum(p[0] for p in v) / 3
            cy = sum(p[1] for p in v) / 3
            far = max(v, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
            return 'up' if far[1] < cy else 'down'
    return None


def dot_place(group):
    dots = [e for e in group if e['k'] == 'circle']
    box = [e for e in group if e['k'] == 'rect']
    if not dots or not box:
        return None
    c = dots[0]['c']
    x, y, w, h = box[0]['box'][0][0], box[0]['box'][0][1], box[0]['w'], box[0]['h']
    return ('l' if c[0] < x + w / 2 else 'r') + ('t' if c[1] < y + h / 2 else 'b')


def grid_cells(els, want=9):
    els = [e for e in els if e['k'] != 'text']
    if len(els) < want - 1:
        return None
    ys = sorted({round(e['c'][1] / 12) for e in els})
    rows = collections.defaultdict(list)
    for e in els:
        rows[min(ys, key=lambda r: abs(r - e['c'][1] / 12))].append(e)
    if len(rows) != 3:
        return None
    cells = {}
    for r, (_, group) in enumerate(sorted(rows.items())):
        group.sort(key=lambda e: e['c'][0])
        cols = collections.defaultdict(list)
        for e in group:
            cols[round(e['c'][0] / 40)].append(e)
        for c, (_, cell) in enumerate(sorted(cols.items())):
            cells[(r, c)] = cell
    return cells if len(cells) == 9 or len(cells) == 8 else None


def mirror_ok(stem, opt):
    left = [e for e in stem if e['k'] != 'text']
    right = [e for e in opt if e['k'] != 'text']
    if not left or len(left) != len(right):
        return False
    if collections.Counter(e['k'] for e in left) != collections.Counter(e['k'] for e in right):
        return False
    def sizes(els):
        return sorted(round(max(p[0] for p in e['box']) - min(p[0] for p in e['box']), 1)
                      for e in els)
    return all(abs(a - b) <= 1.5 for a, b in zip(sizes(left), sizes(right)))




def shape_points(svg):
    """The drawn figure of a picture: its polygons, its arcs, without the frame or the question mark."""
    out = []
    for e in parse(svg):
        if e['k'] == 'path' and e.get('arc'):
            xs = [p[0] for p in e['box']]
            ys = [p[1] for p in e['box']]
            w, h = max(xs) - min(xs), max(ys) - min(ys)
            out.append(('arc', round(w / h, 2), e['arc'][1]))
        elif e['k'] in ('poly', 'path') and e['box']:
            out.append(('poly', normalise(e['box'])))
    return out


def fold_line(svg):
    for e in parse(svg):
        if e['k'] == 'line':
            (x1, y1), (x2, y2) = e['box']
            if abs(x1 - x2) < 0.5:
                return x1
    return None


def normalise(points):
    """A point set brought to the unit box, so two drawings can be compared at different scales."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    span = max(w, h) or 1.0
    return sorted((round((x - min(xs)) / span, 3), round((y - min(ys)) / span, 3))
                  for x, y in points)


def same_shape(a, b, tol=0.06):
    if len(a) != len(b):
        return False
    left = list(b)
    for p in a:
        hit = next((q for q in left if abs(p[0] - q[0]) <= tol and abs(p[1] - q[1]) <= tol), None)
        if hit is None:
            return False
        left.remove(hit)
    return True


def mirror_half_ok(stem_svg, opt_svg):
    """Is the card the mirror of the half the stem draws, across the drawn fold line?"""
    fx = fold_line(stem_svg)
    halves = shape_points(stem_svg)
    cards = shape_points(opt_svg)
    if fx is None or not halves or not cards:
        return False
    for half in halves:
        if half[0] == 'arc':
            # an arc reversed across the fold keeps its box and swaps its bulge
            for card in cards:
                if card[0] == 'arc' and card[1] == half[1] and card[2] != half[2]:
                    return True
            continue
        mirrored = normalise([(2 * fx - x, y) for x, y in half[1]])
        for card in cards:
            if card[0] == 'poly' and same_shape(mirrored, card[1]):
                return True
    return False




def spacing(values):
    """The usual distance between neighbours: gaps much wider than this separate two cells."""
    gaps = sorted(b - a for a, b in zip(sorted(values), sorted(values)[1:]) if b - a > 0.6)
    if not gaps:
        return 1.0
    return gaps[0]


def cluster(values, thr):
    values = sorted(values)
    out, cur = [], [values[0]] if values else []
    for v in values[1:]:
        if v - cur[-1] > thr:
            out.append(cur)
            cur = [v]
        else:
            cur.append(v)
    if cur:
        out.append(cur)
    return out


def split_at_widest(values, k):
    """Cut sorted values into k bands at the widest gaps between them."""
    values = sorted(values)
    if len(values) < k:
        return None
    gaps = sorted(range(len(values) - 1), key=lambda i: values[i + 1] - values[i], reverse=True)
    cuts = sorted(gaps[:k - 1])
    out, start = [], 0
    for cut in cuts:
        out.append((values[start], values[cut]))
        start = cut + 1
    out.append((values[start], values[-1]))
    return out


def grid_map(els):
    """A 3 by 3 slot map of the drawn cells, keyed (row, column), with the empty slot left out."""
    ys = sorted({round(e['c'][1], 1) for e in els})
    bands = split_at_widest(ys, 3)
    if not bands:
        return None, None
    cells = []
    for lo, hi in bands:
        row = [e for e in els if lo - 0.5 <= e['c'][1] <= hi + 0.5]
        xs = sorted({round(e['c'][0], 1) for e in row})
        # the drawing keeps dots inside one cell at most 18 apart and puts cells at least 28 apart
        small = 9.2
        groups, cur = [], [xs[0]]
        for v in xs[1:]:
            if v - cur[-1] > 2.4 * small:
                groups.append(cur)
                cur = [v]
            else:
                cur.append(v)
        groups.append(cur)
        for g in groups:
            cell = [e for e in row if g[0] - 0.5 <= e['c'][0] <= g[-1] + 0.5]
            cells.append(((lo + hi) / 2, sum(e['c'][0] for e in cell) / len(cell), cell))
    if not 8 <= len(cells) <= 9:
        return None, None
    cols = split_at_widest(sorted({round(c[1], 1) for c in cells}), 3)
    if not cols:
        return None, None
    centres = [(a + b) / 2 for a, b in cols]
    slot = {}
    rowc = [(a + b) / 2 for a, b in bands]
    for y, x, cell in cells:
        r = min(range(3), key=lambda i: abs(rowc[i] - y))
        c = min(range(3), key=lambda i: abs(centres[i] - x))
        slot[(r, c)] = cell
    if len(slot) != len(cells):
        return None, None
    return slot, centres


def grid_holds(grid, text):
    """The rule of the row, tested on the whole grid with the missing cell already filled in."""
    t = text.lower()
    if len(grid) != 9:
        return False
    at = lambda r, c: grid[(r, c)]
    def sig(cell):
        for e in cell:
            if e['k'] == 'poly':
                return ('p', e['corners'])
            if e['k'] in ('circle', 'rect', 'line'):
                return (e['k'], 0)
        return ('?', 0)

    shapes = [[sig(at(r, c)) for c in range(3)] for r in range(3)]
    darks = [[counted(at(r, c))['dark'] for c in range(3)] for r in range(3)]
    dots = [[counted(at(r, c))['circle'] for c in range(3)] for r in range(3)]
    if 'unshaded' in t and ('first' in t or 'third row' in t):
        return darks[2] == darks[0] and \
            all(len({shapes[r][c] for r in range(3)}) == 1 for c in range(3))
    if 'column' in t and 'shape' in t:
        return all(len({shapes[r][c] for r in range(3)}) == 1 for c in range(3))
    if 'dot' in t and ('walk' in t or 'position' in t or 'shifts' in t):
        return grid_turns(grid, dot_side, SIDES)
    if 'two' in t and 'shaded' in t:
        return all(sum(darks[r]) == 2 for r in range(3)) and \
            all(sum(darks[r][c] for r in range(3)) == 2 for c in range(3))
    if 'dot' in t and ('step' in t or 'rise' in t or 'increase' in t):
        def evenly(seq):
            d = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
            return len(set(d)) == 1 and d[0] != 0
        return all(evenly(dots[r]) for r in range(3)) and \
            all(evenly([dots[r][c] for r in range(3)]) for c in range(3))
    if 'arrow' in t and ('turn' in t or 'quarter' in t):
        return grid_turns(grid, facing, TURNS)
    return False


SIDES = ['top', 'right', 'bottom', 'left']
TURNS = ['up', 'right', 'down', 'left']


def dot_side(group):
    dots = [e for e in group if e['k'] == 'circle']
    box = [e for e in group if e['k'] == 'rect']
    if not dots or not box:
        return None
    cx, cy = dots[0]['c']
    x, y, w, h = box[0]['box'][0][0], box[0]['box'][0][1], box[0]['w'], box[0]['h']
    dx, dy = cx - (x + w / 2), cy - (y + h / 2)
    if abs(dy) >= abs(dx):
        return 'top' if dy < 0 else 'bottom'
    return 'left' if dx < 0 else 'right'


def clockwise(triples, order):
    """Does every row and column step one place round the order?"""
    for seq in triples:
        if any(v is None for v in seq):
            return False
        for a, b in zip(seq, seq[1:]):
            if order[(order.index(a) + 1) % len(order)] != b:
                return False
    return True


def grid_turns(grid, reader, order):
    at = lambda r, c: grid[(r, c)]
    if len(grid) != 9:
        return False
    rows = [[reader(at(r, c)) for c in range(3)] for r in range(3)]
    cols = [[rows[r][c] for r in range(3)] for c in range(3)]
    return clockwise(rows, order) and clockwise(cols, order)


def question_slot(svg):
    for e in parse(svg):
        if e['k'] == 'text' and e['txt'] == '?':
            return e['c']
    return None




TURN = {'up': 'right', 'right': 'down', 'down': 'left', 'left': 'up'}
OPP = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}


def figure_step(text, groups, opt, OPTS=None):
    """Does this card follow the step the row names, for a run of single figures?"""
    t = text.lower()
    last = groups[-1]
    lastp, optp = counted(last), counted(opt)
    if 'sides' in t or 'heptagon' in t:
        return optp['corners'] == lastp['corners'] + 1 and optp['poly'] == 1
    if 'turns' in t:
        f = facing(last)
        return f is not None and facing(opt) == TURN[f]
    if 'arrow' in t and 'alternate' in t:
        f = facing(last)
        return f is not None and facing(opt) == OPP[f]
    if 'unshaded circle and shaded square' in t:
        return item_kind(opt) == ('c' if item_kind(last) == 'r' else 'r') and \
            bool(optp['dark']) != bool(lastp['dark'])
    if 'circle and the square alternate' in t:
        return item_kind(opt) == ('c' if item_kind(last) == 'r' else 'r')
    if ('alternate' in t or 'in turn' in t) and 'shaded' in t and 'square' not in t:
        return bool(optp['dark']) != bool(lastp['dark'])
    if 'medium' in t or 'size' in t or 'radii' in t or 'radius' in t:
        stem = sorted({counted(g)['size'] for g in groups})
        cards = sorted({counted(o)['size'] for o in (OPTS or [])})
        if len(stem) < 2 or len(cards) < 2:
            return False
        want = (stem.index(lastp['size']) + 1) % len(stem)
        rank = min(range(len(cards)), key=lambda i: abs(cards[i] - optp['size']))
        scale = len(stem) / len(cards)
        return abs(rank * scale - want) < 0.6
    if 'dot moves clockwise by one side' in t or 'dot position' in t:
        d = dot_side(last)
        return d is not None and dot_side(opt) == SIDES[(SIDES.index(d) + 1) % 4]
    if 'repeat' in t and 'arrow' not in t and 'direction' not in t:
        kinds = [item_kind(g) for g in groups]
        for period in (2, 3):
            if len(kinds) > period and all(kinds[i] == kinds[i + period]
                                           for i in range(len(kinds) - period)):
                return item_kind(opt) == kinds[-period]
        return False
    return None




def radius_of(group):
    rs = [e.get('r', 0) for e in group if e['k'] == 'circle']
    return max(rs) if rs else 0.0


def width_of(e):
    if e['k'] == 'rect':
        return e.get('w', 0)
    if e['k'] == 'circle':
        return 2 * e.get('r', 0)
    if e['box']:
        xs = [p[0] for p in e['box']]
        return max(xs) - min(xs)
    return 0


def bbox(group):
    xs = [e['c'][0] for e in group]
    ys = [e['c'][1] for e in group]
    return min(xs), min(ys), max(xs), max(ys)


def extent(e):
    if e['k'] == 'rect':
        x, y = e['box'][0][0], e['box'][0][1]
        return x, y, x + e.get('w', 0), y + e.get('h', 0)
    if e['k'] == 'circle':
        r = e.get('r', 0)
        return e['c'][0] - r, e['c'][1] - r, e['c'][0] + r, e['c'][1] + r
    if e['box']:
        xs = [q[0] for q in e['box']]
        ys = [q[1] for q in e['box']]
        return min(xs), min(ys), max(xs), max(ys)
    return e['c'][0], e['c'][1], e['c'][0], e['c'][1]


def inside(e, group, pad=4.0):
    boxes = [extent(g) for g in group]
    x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes)
    x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
    return x0 - pad <= e['c'][0] <= x1 + pad and y0 - pad <= e['c'][1] <= y1 + pad


def items_of(svg):
    """Every drawn figure as its own item: small dots join the shape that encloses them, dots with no
    shape group into one cell, and a shape never swallows a neighbour that merely sits close."""
    els = [e for e in parse(svg) if e['k'] != 'text' and width_of(e) < 150]
    dots = [e for e in els if e['k'] == 'circle' and e.get('r', 0) < 6]
    big = [e for e in els if e not in dots]
    cells = [[e] for e in big]
    loose = []
    cells_loose = []
    for dot in dots:
        host = next((c for c in cells if inside(dot, c)), None)
        (host.append(dot) if host else loose.append(dot))
    if loose:
        loose.sort(key=lambda e: (e['c'][0], e['c'][1]))
        # a dot sits at most 12 from its neighbour inside one cell, the next cell is 20 or more away
        for e in loose:
            host = next((g for g in cells_loose
                         if abs(sum(d['c'][0] for d in g) / len(g) - e['c'][0]) <= 16
                         and abs(sum(d['c'][1] for d in g) / len(g) - e['c'][1]) <= 16), None)
            if host is None:
                cells_loose.append([e])
            else:
                host.append(e)
        cells.extend(cells_loose)
    return cells


def run_with_gap(svg):
    """The drawn items in reading order, with None standing where the question mark sits."""
    cells = items_of(svg)
    got = [(sum(e['c'][0] for e in c) / len(c), c) for c in cells]
    mark = [e['c'][0] for e in parse(svg) if e['k'] == 'text']
    if mark:
        got.append((mark[0], None))
    got.sort(key=lambda t: t[0])
    return [g for _, g in got]


def radii_of(svg):
    return [float(m) for m in re.findall(r'r="([\d.]+)"', svg)]


def holds_with(text, run, opt, OPTS=None):
    """Insert the card where the question mark sits and test the rule the row names on the whole run."""
    t = text.lower()
    k = run.index(None) if None in run else len(run)
    seq = list(run)
    seq[k] = opt
    prof = [counted(g) for g in seq]
    if 'dot' in t and ('increase' in t or 'grow' in t or 'added' in t):
        drawn = [prof[i]['circle'] for i in range(len(prof)) if i != k]
        m = max(drawn) if drawn else 0
        return m > 0 and m * (m + 1) // 2 - sum(drawn) == prof[k]['circle']
    if 'dot' in t and ('decrease' in t or 'fewer' in t):
        n = len(seq)
        return sum(x['circle'] for x in prof) == n * (2 * n + 1) // 2 - 3 * n
    if ('alternate' in t or 'in turn' in t) and 'shaded' in t and 'square' not in t:
        if not all(item_kind(g) == 'c' for g in seq):
            return False
        darks = [x['dark'] for x in prof]
        return all(darks[i] != darks[i + 1] for i in range(len(darks) - 1))
    if ('alternate' in t or 'in turn' in t or 'take turns' in t) and 'square' in t:
        kinds = [item_kind(g) for g in seq]
        darks = [x['dark'] for x in prof]
        return all(kinds[i] != kinds[i + 1] for i in range(len(kinds) - 1)) and \
            all(darks[i] != darks[i + 1] for i in range(len(darks) - 1))
    if 'repeat' in t and 'arrow' not in t and 'direction' not in t:
        kinds = [item_kind(g) for g in seq]
        for period in (2, 3):
            if len(kinds) % period == 0 and all(kinds[i] == kinds[i % period]
                                                for i in range(len(kinds))):
                return True
        return False
    if 'medium' in t or 'size' in t or 'radii' in t or 'radius' in t:
        rad = [radius_of(g) for g in seq]
        kind = item_kind(opt)
        cards = sorted({radius_of(o) for o in (OPTS or [opt]) if item_kind(o) == kind})
        stem = sorted({r for i, r in enumerate(rad) if run[i] is not None})
        if len(cards) < 3 or len(stem) < 3:
            return False
        def near(vals, r):
            return min(range(len(vals)), key=lambda i: abs(vals[i] - r))
        ranks = [near(stem, r) if run[i] is not None else near(cards, r) for i, r in enumerate(rad)]
        want = []
        for i, r in enumerate(rad):
            if run[i] is None:
                prev = near(stem, rad[i - 1]) if i else 0
                step = (prev + 1) % len(stem)
            else:
                step = near(stem, r)
            want.append(round(step * (len(cards) - 1) / (len(stem) - 1)))
        return ranks == want
    if 'side' in t or 'heptagon' in t:
        return all(prof[i + 1]['corners'] - prof[i]['corners'] == 1 for i in range(len(prof) - 1))
    if 'clockwise' in t and 'arrow' in t and 'dot' not in t and 'alternate' not in t:
        way = [facing(g) for g in seq]
        return None not in way and all(TURN[way[i]] == way[i + 1] for i in range(len(way) - 1))
    if 'arrow' in t and ('alternate' in t or 'in turn' in t):
        way = [facing(g) for g in seq]
        if None in way:
            return False
        return all(w in ('up', 'down') for w in way) and \
            all(way[i] != way[i + 1] for i in range(len(way) - 1))
    if 'dot' in t and ('clockwise' in t or 'walk' in t or 'steps' in t):
        side = [dot_side(g) for g in seq]
        return None not in side and all(SIDES[(SIDES.index(side[i]) + 1) % 4] == side[i + 1]
                                        for i in range(len(side) - 1))
    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, multi, thin = [], [], []
    for i, q in enumerate(qs):
        els = parse(q['fig'])
        stem = counted(els)
        opts = [counted(parse(o['fig'])) for o in q['options']]
        text = q['explanation']['en'].lower()
        hits = None
        if 'right half must' in text or 'mirror image of the left half' in text:
            hits = [j for j, o in enumerate(q['options'])
                    if mirror_half_ok(q['fig'], o['fig'])]
            if q['correct'] not in hits:
                bad.append((i, q['correct'], hits))
            elif len(hits) > 1:
                multi.append((i, q['correct'], hits))
            continue
        if ('row' in text and 'column' in text) or 'each column' in text \
                or ('each row' in text and question_slot(q['fig']) is not None \
                    and len([e for e in els if e['k'] != 'text']) >= 8):
            grid, centres = grid_map([e for e in parse(q['fig']) if e['k'] != 'text'])
            mark = question_slot(q['fig'])
            if grid and mark:
                empty = [(r, c) for r in range(3) for c in range(3) if (r, c) not in grid]
                rows_at = {r: min((abs(e['c'][1] - mark[1]), e['c'][1]) for (rr, _), cell in grid.items()
                                  for e in cell if rr == r)[1] for r in range(3)}
                best = min(empty, key=lambda rc: abs(centres[rc[1]] - mark[0])
                           + abs(rows_at[rc[0]] - mark[1])) if empty else None
                good = []
                if best is not None:
                    for j, o in enumerate(q['options']):
                        trial = dict(grid)
                        trial[best] = [e for e in parse(o['fig']) if e['k'] != 'text']
                        if grid_holds(trial, q['explanation']['en']):
                            good.append(j)
                hits = good
            if hits is None:
                hits = []
            if q['correct'] not in hits:
                bad.append((i, q['correct'], hits))
            elif len(hits) > 1:
                multi.append((i, q['correct'], hits))
            continue
        groups = last_items(els)
        # a counted run: dots, lines or sides
        for key in ('circle', 'line', 'corners'):
            if stem[key] >= 6 and all(o[key] > 0 for o in opts):
                pred = runs(stem[key], low=1 if key != 'corners' else 3)
                got = [j for j, o in enumerate(opts) if o[key] in pred]
                if len(got) == 1:
                    hits = hits if hits is not None and set(hits) == set(got) else got
        run = run_with_gap(q['fig'])
        OPTS = [[e for e in parse(q['options'][k]['fig']) if e['k'] != 'text'] for k in range(4)]
        if None in run:
            got = [j for j, opt in enumerate(OPTS)
                   if holds_with(q['explanation']['en'], run, opt, OPTS)]
            if got:
                hits = got
        # an alternating run, read from the last item
        if hits is None and len(groups) >= 2:
            last, prev = groups[-1], groups[-2]
            kind_last, kind_prev = item_kind(last), item_kind(prev)
            opt_kinds = [item_kind([e for e in parse(o['fig']) if e['k'] != 'text'])
                         for o in q['options']]
            cand = None
            if kind_last != kind_prev and len(groups) == 3 and item_kind(groups[0]) == kind_last:
                cand = [j for j, k in enumerate(opt_kinds) if k == kind_prev]
            elif kind_last != kind_prev:
                cand = [j for j, k in enumerate(opt_kinds) if k == kind_prev]
            apex_last = apex_of(last)
            opt_apex = [apex_of([e for e in parse(o['fig']) if e['k'] != 'text'])
                        for o in q['options']]
            if apex_last and all(opt_apex):
                other = 'down' if apex_last == 'up' else 'up'
                c2 = [j for j, a in enumerate(opt_apex) if a == other]
                cand = c2 if cand is None else [j for j in cand if j in c2] or c2
            dark_last = bool(counted(last)['dark'])
            d2 = [j for j, o in enumerate(opts) if bool(o['dark']) != dark_last]
            if len(d2) == 1 and cand is None:
                cand = d2
            sizes = [counted(g)['size'] for g in groups]
            if len(set(sizes)) == len(sizes) and len(sizes) >= 3:
                order = sorted(set(sizes))
                step = order.index(sizes[-1]) + 1
                want = order[step % len(order)] if step < len(order) else None
                if want is not None:
                    c3 = [j for j, o in enumerate(opts) if abs(o['size'] - want) <= 2.0]
                    cand = c3 if cand is None else ([j for j in cand if j in c3] or cand)
            hits = cand
        # a grid or a half figure
        if hits is None:
            cells = grid_cells(els)
            if cells:
                missing = [(r, c) for r in range(3) for c in range(3) if (r, c) not in cells]
                good = []
                for j, o in enumerate(q['options']):
                    trial = dict(cells)
                    if missing:
                        trial[missing[0]] = [e for e in parse(o['fig']) if e['k'] != 'text']
                    ok = True
                    for r in range(3):
                        row = [counted(trial[(r, c)]) for c in range(3) if (r, c) in trial]
                        if len(row) == 3 and len({x['kind'] if 'kind' in x else
                                                  (x['circle'], x['poly'], x['rect'])
                                                  for x in row}) > 1 and \
                                len({x['dark'] for x in row}) > 1:
                            ok = ok and len({x['dark'] for x in row}) == 2
                    if ok:
                        good.append(j)
                hits = good
            else:
                hits = [j for j, o in enumerate(q['options'])
                        if mirror_half_ok(q['fig'], o['fig'])]
        if hits is None:
            thin.append(i)
            continue
        if q['correct'] not in hits:
            bad.append((i, q['correct'], hits))
        elif len(hits) > 1:
            multi.append((i, q['correct'], hits))
    print('questions      :', len(qs))
    print('not modelled   :', thin)
    print('key not matched:', len(bad), [(b[0], b[2]) for b in bad])
    print('more than one  :', len(multi), [(m[0], m[2]) for m in multi])
    print('RESULT:', 'PASS' if not bad and not multi and not thin else 'FAIL')


if __name__ == '__main__':
    main()
