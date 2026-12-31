"""Make every embedded-figures row close exactly one of its four option shapes.

Repairs, cheapest first:

1. If the key's shape is not in the figure at all, re-point the key to a shape the
   figure does hold (the most specific one on offer).
2. Replace any other option whose shape also closes in the figure with a shape the
   figure does not hold. If too few free labels are left, prune strokes from the
   figure first so that fewer option shapes close.

    python3 audit/fix-embedded.py <file.json> [--write]
"""
import json
import math
import random
import re
import sys

sys.path.insert(0, 'audit')
import fig_shapes as F

LABELS = ['triangle', 'square', 'rectangle', 'rhombus', 'trapezium', 'pentagon', 'hexagon', 'parallelogram']
AS = {'triangle': 'ত্ৰিভুজ', 'square': 'বৰ্গ', 'rectangle': 'আয়ত', 'rhombus': 'ৰম্বাছ',
      'trapezium': 'ট্ৰেপিজিয়াম', 'pentagon': 'পঞ্চভুজ', 'hexagon': 'ষড়ভুজ', 'parallelogram': 'সামান্তৰিক'}
# most specific first: a square beats a rectangle beats a parallelogram
PRIORITY = ['square', 'rectangle', 'rhombus', 'trapezium', 'pentagon', 'hexagon', 'triangle', 'parallelogram']
POLY = {
    'triangle': '11.0,11.0 89.0,11.0 89.0,89.0',
    'square': '11.0,11.0 89.0,11.0 89.0,89.0 11.0,89.0',
    'rectangle': '11.0,30.5 89.0,30.5 89.0,69.5 11.0,69.5',
    'rhombus': '50.0,11.0 74.8,50.0 50.0,89.0 25.2,50.0',
    'trapezium': '24.0,24.0 76.0,24.0 89.0,76.0 11.0,76.0',
    'pentagon': '50.0,11.0 88.0,39.5 72.8,89.0 27.2,89.0 12.0,39.5',
    'hexagon': '50.0,11.0 85.3,31.4 85.3,68.6 50.0,89.0 14.7,68.6 14.7,31.4',
    'parallelogram': '11.0,24.4 59.8,24.4 89.0,75.6 40.2,75.6',
}
OPT_HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="64" height="64" '
            'role="img" aria-label="figure"><g stroke="#0f172a" stroke-width="3" stroke-linejoin="round" '
            'stroke-linecap="round" fill="none">')
FIG_HEAD = OPT_HEAD.replace('width="64" height="64"', 'width="96" height="96"')
LINE = '<line x1="%g" y1="%g" x2="%g" y2="%g"/>'


def render_fig(segs):
    return FIG_HEAD + ''.join(LINE % (s[0][0], s[0][1], s[1][0], s[1][1]) for s in segs) + '</g></svg>'


def render_opt(label):
    return OPT_HEAD + '<polygon points="%s" fill="none"/></g></svg>' % POLY[label]


def raw(svg):
    out = []
    for m in re.finditer(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"', svg or ''):
        x1, y1, x2, y2 = map(float, m.groups())
        out.append(((x1, y1), (x2, y2)))
    return out


def prune(segs, target, names):
    """Drop strokes until the only option shape left is `target`."""
    keep = list(segs)
    for _ in range(len(segs) + 1):
        got = F.shapes(render_fig(keep))
        hit = sorted(set(names) & got)
        if hit == [target]:
            return keep, True
        if target not in got:
            return keep, False
        best = None
        for idx in range(len(keep)):
            trial = keep[:idx] + keep[idx + 1:]
            tgot = F.shapes(render_fig(trial))
            if target not in tgot:
                continue
            score = len(set(names) & tgot)
            if best is None or score < best[0]:
                best = (score, idx)
        if best is None or best[0] >= len(hit):
            return keep, False
        keep = keep[:best[1]] + keep[best[1] + 1:]
    return keep, False


def poly_pts(spec):
    return [tuple(map(float, p.split(','))) for p in spec.split()]


def synth(target, seed):
    """Target shape inside an irregular 7- or 8-sided frame: only the target closes."""
    rnd = random.Random(seed)
    inner = poly_pts(POLY[target])
    cx = sum(p[0] for p in inner) / len(inner)
    cy = sum(p[1] for p in inner) / len(inner)
    inner = [(50 + (x - cx) * 0.62, 50 + (y - cy) * 0.62) for x, y in inner]
    n = rnd.choice([7, 8])
    outer = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.12, 0.12)
        r = rnd.uniform(40, 47)
        outer.append((50 + r * math.cos(a), 50 + r * math.sin(a)))
    segs = [(inner[i], inner[(i + 1) % len(inner)]) for i in range(len(inner))]
    segs += [(outer[i], outer[(i + 1) % len(outer)]) for i in range(len(outer))]
    return segs


def regenerate(q, key, log):
    for seed in range(200):
        segs = synth(key, seed)
        got = F.shapes(render_fig(segs))
        if got == {key} | F.CLOSURE.get(key, set()):
            q['fig'] = render_fig(segs)
            log.append('figure regenerated')
            return True
    return False


def fix_row(q, log):
    names = [o['en'].strip().lower() for o in q['options']]
    key = names[q['correct']]
    got = F.shapes(q['fig'])
    if key not in got:
        cands = [l for l in PRIORITY if l in names and l in got]
        if not cands:
            if not regenerate(q, key, log):
                return False
            return fix_row(q, log) if len(log) < 6 else False
        new_key = cands[0]
        q['correct'] = names.index(new_key)
        log.append('key %s -> %s' % (key, new_key))
        key = new_key

    for _ in range(4):
        got = F.shapes(q['fig'])
        hit = [l for l in names if l in got]
        extra = [l for l in hit if l != key]
        if not extra:
            return True
        spare = [l for l in LABELS if l not in got and l not in names]
        if not spare:
            keep, ok = prune(raw(q['fig']), key, names)
            if not ok:
                if not regenerate(q, key, log):
                    return False
                continue
            q['fig'] = render_fig(keep)
            log.append('pruned strokes')
            continue
        for old, new in zip(extra, spare):
            idx = names.index(old)
            q['options'][idx]['en'] = new
            q['options'][idx]['as'] = AS[new]
            q['options'][idx]['fig'] = render_opt(new)
            log.append('option %s -> %s' % (old, new))
            names[idx] = new
    return [l for l in names if l in F.shapes(q['fig'])] == [key]


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    fixed = failed = 0
    for i, q in enumerate(qs):
        if not q.get('fig'):
            continue
        names = [o['en'].strip().lower() for o in q['options']]
        if sorted(set(names) & F.shapes(q['fig'])) == [names[q['correct']]]:
            continue
        log = []
        if fix_row(q, log):
            fixed += 1
            print('%3d fixed: %s' % (i, '; '.join(log)))
        else:
            failed += 1
            print('%3d FAILED: %s' % (i, '; '.join(log)))
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('fixed', fixed, 'failed', failed)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
