"""Batch 1133: measure the turn between the boxes of a series and check the answer against it."""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import analogy1131 as A  # noqa: E402

DIRS = ['right', 'down-right', 'down', 'down-left', 'left', 'up-left', 'up', 'up-right']


def panels(svg):
    """split the drawing at its vertical dividers"""
    xs = sorted(float(x) for x in re.findall(r'<line x1="([\d.]+)" y1="16"[^>]*y2="84"', svg or ''))
    edges = [0.0] + xs + [10000.0]
    groups = [[] for _ in range(len(edges) - 1)]
    for s in A.prims(svg):
        cx = sum(p[0] for p in s[1]) / len(s[1])
        for k in range(len(edges) - 1):
            if edges[k] <= cx <= edges[k + 1]:
                groups[k].append(s)
                break
    return groups


def tip(shape_list):
    """direction of the arrow in one box"""
    tris = [s for s in shape_list if s[0] == 'P' and len(s[1]) == 3]
    if not tris:
        return None
    pts = tris[0][1]
    best, t = -1, 0
    for i in range(3):
        a, b = pts[i], pts[(i + 1) % 3]
        ln = math.hypot(b[0] - a[0], b[1] - a[1])
        if ln > best:
            best, t = ln, (i + 2) % 3
    cx = sum(p[0] for p in pts) / 3.0
    cy = sum(p[1] for p in pts) / 3.0
    ax, ay = pts[t]
    return int(round((math.degrees(math.atan2(ay - cy, ax - cx)) % 360) / 45)) % 8


def step(a, b):
    return (b - a) % 8


def check(q):
    ps = panels(q['fig'])
    dirs = [tip(p) for p in ps]
    if any(d is None for d in dirs):
        return None
    steps = {step(dirs[i], dirs[i + 1]) for i in range(len(dirs) - 1)}
    if len(steps) != 1:
        return ('inconsistent', dirs, sorted(steps))
    s = steps.pop()
    nxt = (dirs[-1] + s) % 8
    hits = [j for j, o in enumerate(q['options']) if tip(A.option_prims(o)) == nxt]
    return ('ok', dirs, s, nxt, hits)


def main():
    qs = json.load(open(sys.argv[1], encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        r = check(q)
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        if r is None or r[0] != 'ok':
            bad.append((i, 'cannot read the series', r))
            continue
        _, dirs, s, nxt, hits = r
        if hits != [key]:
            bad.append((i, 'step %d, boxes %s, next %s, options %s, key %s'
                        % (s, [DIRS[d] for d in dirs], DIRS[nxt], hits, key), None))
    print('rows', len(qs), 'failing:', len(bad))
    for b in bad:
        print('  row %-2d %s' % (b[0], b[1]))


if __name__ == '__main__':
    main()
