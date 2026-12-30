#!/usr/bin/env python3
"""Recompute every visual-memory key from the figure itself: nets fold, symmetry axes, Euler trails, rotations."""
import json
import math
import re
import sys
from collections import defaultdict

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/visual-memory/question-001.json'
qs = json.load(open('/tmp/b1356.json', encoding='utf8'))


def body(s):
    return re.sub(r'\s+', ' ', re.sub(r'<g transform="[^"]+">|</g>', '', s.split('<g stroke')[1])).strip()


def tf(s):
    return re.findall(r'transform="([^"]+)"', s)


def rot(t):
    for x in t:
        m = re.match(r'rotate\((\d+)', x)
        if m:
            return int(m.group(1))
    return 0


def mirrored(t):
    return any('scale(-1 1)' in x for x in t)


# ---------- cube nets ----------
def cells(fig):
    out = set()
    for m in re.finditer(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)"', fig):
        x, y, w, h = map(int, m.groups())
        out.add((x // 20, y // 20))
    return out


def folds(cs):
    if len(cs) != 6:
        return False
    start = min(cs)
    ori = {start: ((0, 0, 1), (1, 0, 0), (0, 1, 0))}   # normal, east, north
    stack = [start]
    while stack:
        c = stack.pop()
        n, e, u = ori[c]
        for (dx, dy), (nn, ee, uu) in {
            (1, 0): (e, tuple(-v for v in n), u),
            (-1, 0): (tuple(-v for v in e), n, u),
            (0, 1): (u, e, tuple(-v for v in n)),
            (0, -1): (tuple(-v for v in u), e, n),
        }.items():
            nb = (c[0] + dx, c[1] + dy)
            if nb not in cs:
                continue
            if nb in ori:
                if ori[nb][0] != nn:
                    return False
                continue
            ori[nb] = (nn, ee, uu)
            stack.append(nb)
    if len(ori) != 6:
        return False
    return len({v[0] for v in ori.values()}) == 6


# ---------- symmetry ----------
def poly(fig):
    m = re.search(r'points="([^"]+)"', fig)
    if not m:
        return None
    return [tuple(map(float, p.split(','))) for p in m.group(1).split()]


def norm(pts):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return sorted((round(p[0] - cx, 4), round(p[1] - cy, 4)) for p in pts)


def same(a, b, tol=0.2):
    return len(a) == len(b) and all(abs(x[0] - y[0]) < tol and abs(x[1] - y[1]) < tol for x, y in zip(a, b))


def cyc_match(A, B, tol=0.12):
    n = len(A)
    for seq in (B, B[::-1]):
        for sh in range(n):
            if all(abs(A[i][0] - seq[(i + sh) % n][0]) < tol and abs(A[i][1] - seq[(i + sh) % n][1]) < tol
                   for i in range(n)):
                return True
    return False


def axes(pts):
    n = len(pts)
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    cands = [(x - cx, y - cy) for x, y in pts]
    cands += [((pts[i][0] + pts[(i + 1) % n][0]) / 2 - cx, (pts[i][1] + pts[(i + 1) % n][1]) / 2 - cy)
              for i in range(n)]
    dirs = []
    for dx, dy in cands:
        L = math.hypot(dx, dy)
        if L <= 1e-9:
            continue
        a = math.atan2(dy / L, dx / L) % math.pi
        if not any(abs(a - b) < 0.05 or abs(abs(a - b) - math.pi) < 0.05 for b in dirs):
            dirs.append(a)
    found = 0
    for a in dirs:
        ux, uy = math.cos(a), math.sin(a)
        ref = []
        for x, y in pts:
            vx, vy = x - cx, y - cy
            t = vx * ux + vy * uy
            px, py = cx + t * ux, cy + t * uy
            ref.append((2 * px - x, 2 * py - y))
        if cyc_match(pts, ref):
            found += 1
    return found


# ---------- Euler trail ----------
def euler_stats(fig):
    segs = []
    for m in re.finditer(r'x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', fig):
        segs.append(((float(m.group(1)), float(m.group(2))), (float(m.group(3)), float(m.group(4)))))

    def on_seg(p, a, b, eps=0.4):
        (px, py), (ax, ay), (bx, by) = p, a, b
        cross = (bx - ax) * (py - ay) - (by - ay) * (px - ax)
        if abs(cross) > eps * max(1.0, math.hypot(bx - ax, by - ay)):
            return False
        dot = (px - ax) * (bx - ax) + (py - ay) * (by - ay)
        L2 = (bx - ax) ** 2 + (by - ay) ** 2
        return eps < dot < L2 - eps

    def isect(a, b, c, d, eps=0.4):
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = a, b, c, d
        den = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx)
        if abs(den) < 1e-9:
            return None
        t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / den
        u = ((cx - ax) * (by - ay) - (cy - ay) * (bx - ax)) / den
        L1 = math.hypot(bx - ax, by - ay)
        L2 = math.hypot(dx - cx, dy - cy)
        if eps / L1 < t < 1 - eps / L1 and eps / L2 < u < 1 - eps / L2:
            return (ax + t * (bx - ax), ay + t * (by - ay))
        return None

    pts = []
    for a, b in segs:
        pts += [a, b]
    for i in range(len(segs)):
        for j in range(i + 1, len(segs)):
            p = isect(*segs[i], *segs[j])
            if p:
                pts.append(p)

    edges = set()
    for a, b in segs:
        cuts = [a, b]
        for p in pts:
            if on_seg(p, a, b) or p == a or p == b:
                cuts.append(p)
        cuts.sort(key=lambda q: (q[0] - a[0]) ** 2 + (q[1] - a[1]) ** 2)
        uniq = []
        for q in cuts:
            if not uniq or math.hypot(q[0] - uniq[-1][0], q[1] - uniq[-1][1]) > 0.5:
                uniq.append(q)
        for k in range(len(uniq) - 1):
            edges.add((uniq[k], uniq[k + 1]))

    adj = defaultdict(set)
    deg = defaultdict(int)
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
        deg[a] += 1
        deg[b] += 1
    if not adj:
        return False, 0, 0, [], 0
    seen, comps = set(), 0
    for v in adj:
        if v in seen:
            continue
        comps += 1
        st = [v]
        seen.add(v)
        while st:
            c = st.pop()
            for nb in adj[c]:
                if nb not in seen:
                    seen.add(nb)
                    st.append(nb)
    odd_pts = sorted(v for v in adj if deg[v] % 2)
    odd = len(odd_pts)
    return (comps == 1 and odd in (0, 2)), odd, comps, odd_pts, len(adj)


def odd_points(fig):
    return euler_stats(fig)[3]


def euler(fig):
    return euler_stats(fig)[0]


def main():
    res = {'net': [], 'sym': [], 'euler': [], 'rot': []}
    for i, q in enumerate(qs):
        en = q['q']['en']
        if 'nets will' in en:
            neg = 'NOT' in en
            for j, o in enumerate(q['options']):
                res['net'].append((i, j, folds(cells(o['fig'])) != neg))
        elif re.search(r'line[s]? of symmetry', en) and not q['options'][0]['en'].strip():
            n = int(re.search(r'exactly (\d+) line', en).group(1))
            for j, o in enumerate(q['options']):
                res['sym'].append((i, j, axes(poly(o['fig'])) == n))
        elif 'one stroke' in en and not q['options'][0]['en'].strip():
            neg = 'canNOT' in en or 'cannot' in en
            for j, o in enumerate(q['options']):
                res['euler'].append((i, j, euler(o['fig']) != neg))
        elif 'turned through' in en or 'same orientation' in en:
            req = 0 if 'same orientation' in en else int(re.search(r'through (\d+) degrees', en).group(1))
            gb = body(q['fig'])
            for j, o in enumerate(q['options']):
                ok = body(o['fig']) == gb and not mirrored(tf(o['fig'])) and rot(tf(o['fig'])) == req
                res['rot'].append((i, j, ok))

    bad = []
    for kind, rows in res.items():
        byq = defaultdict(list)
        for i, j, ok in rows:
            byq[i].append((j, ok))
        good = sum(1 for i, lst in byq.items() if sum(1 for j, ok in lst if ok) == 1
                   and [j for j, ok in lst if ok][0] == qs[i]['correct'])
        print(f'{kind:6} questions {len(byq):3}  rows {len(rows):3}  key matches the single valid option: {good}')
        for i, lst in byq.items():
            winners = [j for j, ok in lst if ok]
            if winners != [qs[i]['correct']]:
                bad.append((kind, i, winners, qs[i]['correct'], qs[i]['q']['en'][:70]))
    print('\nmismatch rows:', len(bad))
    for b in bad:
        print(' ', b)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
