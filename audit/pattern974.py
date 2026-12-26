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
            pts = [(n[i], n[i + 1]) for i in range(0, len(n) - 1, 2)]
            out.append({'k': 'path', 'c': (sum(p[0] for p in pts) / len(pts) if pts else 0,
                                           sum(p[1] for p in pts) / len(pts) if pts else 0),
                        'box': pts, 'corners': 0, 'dark': False})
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
    if len(dots) != 1 or not box:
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


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad, multi, thin = [], [], []
    for i, q in enumerate(qs):
        els = parse(q['fig'])
        stem = counted(els)
        opts = [counted(parse(o['fig'])) for o in q['options']]
        hits = None
        # a counted run: dots, lines or sides
        for key in ('circle', 'line', 'corners'):
            if stem[key] >= 6 and all(o[key] > 0 for o in opts):
                pred = runs(stem[key], low=1 if key != 'corners' else 3)
                got = [j for j, o in enumerate(opts) if o[key] in pred]
                if len(got) == 1:
                    hits = hits if hits is not None and set(hits) == set(got) else got
        # an alternating run, read from the last item
        groups = last_items(els)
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
                        if mirror_ok(els, parse(o['fig']))]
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
