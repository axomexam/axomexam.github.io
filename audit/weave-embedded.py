"""Rebuild the regenerated embedded-figures drawings so the key shape is woven in.

The plain fallback drew the key shape floating inside a seven- or eight-sided frame,
which gives the answer away. This version extends two of the shape's sides out to the
frame, so the shape is built from lines that carry on past it, and adds one or two
open chords. A layout is accepted only when the key shape is still the single option
shape that closes.

    python3 audit/weave-embedded.py <file.json> [--write]
"""
import importlib.util
import json
import math
import random
import re
import subprocess
import sys

sys.path.insert(0, 'audit')
import fig_shapes as F

_spec = importlib.util.spec_from_file_location('fix_embedded', 'audit/fix-embedded.py')
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)


def ray_to_frame(p, q, frame):
    """Where the ray from p through q leaves the frame polygon."""
    best = None
    dx, dy = q[0] - p[0], q[1] - p[1]
    for i in range(len(frame)):
        a, b = frame[i], frame[(i + 1) % len(frame)]
        ex, ey = b[0] - a[0], b[1] - a[1]
        den = dx * ey - dy * ex
        if abs(den) < 1e-9:
            continue
        t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den
        u = ((a[0] - p[0]) * dy - (a[1] - p[1]) * dx) / den
        if t > 0.05 and 0 <= u <= 1:
            if best is None or t < best[0]:
                best = (t, (p[0] + t * dx, p[1] + t * dy))
    return best[1] if best else None


def build(target, seed):
    rnd = random.Random(seed)
    inner = L.poly_pts(L.POLY[target])
    cx = sum(p[0] for p in inner) / len(inner)
    cy = sum(p[1] for p in inner) / len(inner)
    inner = [(50 + (x - cx) * 0.55, 50 + (y - cy) * 0.55) for x, y in inner]
    n = rnd.choice([7, 8])
    frame = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.1, 0.1)
        r = rnd.uniform(41, 47)
        frame.append((50 + r * math.cos(a), 50 + r * math.sin(a)))

    segs = [(inner[i], inner[(i + 1) % len(inner)]) for i in range(len(inner))]
    segs += [(frame[i], frame[(i + 1) % len(frame)]) for i in range(len(frame))]

    # carry two of the shape's sides out to the frame, and one through it
    for k in rnd.sample(range(len(inner)), 2):
        p, q = inner[k], inner[(k + 1) % len(inner)]
        far = ray_to_frame(q, (2 * q[0] - p[0], 2 * q[1] - p[1]), frame)
        if far:
            segs.append((q, far))
    k = rnd.randrange(len(inner))
    p, q = inner[k], inner[(k + 1) % len(inner)]
    far = ray_to_frame(q, (2 * q[0] - p[0], 2 * q[1] - p[1]), frame)
    near = ray_to_frame(p, (2 * p[0] - q[0], 2 * p[1] - q[1]), frame)
    if far and near:
        segs.append((near, far))
    return segs


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    old = json.loads(subprocess.run(['git', 'show', 'HEAD:' + path], capture_output=True, text=True).stdout)
    rebuilt = 0
    for i, q in enumerate(qs):
        if not q.get('fig') or q['fig'] == old[i].get('fig'):
            continue
        names = [o['en'].strip().lower() for o in q['options']]
        key = names[q['correct']]
        for seed in range(400):
            segs = build(key, seed)
            if len(segs) < len(L.poly_pts(L.POLY[key])) + 9:
                continue
            svg = L.render_fig(segs)
            got = F.shapes(svg)
            if got == {key} | F.CLOSURE.get(key, set()) and [l for l in names if l in got] == [key]:
                q['fig'] = svg
                rebuilt += 1
                break
        else:
            print('%3d kept the plain layout' % i)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('woven', rebuilt)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
