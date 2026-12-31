#!/usr/bin/env python3
"""Check a fold-and-punch pattern row against the fold its own stem describes.

    python3 audit/pcf_check.py <file.json> [--fix]

Two drawings are in play. A stem that shows the folded paper carries the punch in the folded frame, so the
cell is read off the folded grid and placed on the sheet's top-left block. A stem that shows the whole
sheet carries the punch where it was made, and the crease is the centre line the stem names.
"""
import json
import re
import sys

CENTRES = {4: [14.0, 38.0, 62.0, 86.0], 6: [10.0, 26.0, 42.0, 58.0, 74.0, 90.0]}
RECT = re.compile(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"')
HOLE = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"')


def holes(fig):
    return sorted({(round(float(x), 1), round(float(y), 1)) for x, y, _ in HOLE.findall(fig or '')})


def rect(fig):
    m = RECT.search(fig or '')
    return tuple(float(g) for g in m.groups()) if m else None


def grid_n(q):
    vals = set()
    for f in [q.get('fig')] + [o.get('fig') for o in q['options']]:
        for x, y in holes(f):
            vals |= {x, y}
    if vals & {10.0, 26.0, 42.0, 58.0, 74.0, 90.0} and not vals <= {14.0, 38.0, 62.0, 86.0}:
        return 6
    return 4


def cells(fig, n):
    cs = CENTRES[n]
    out = set()
    for x, y in holes(fig):
        if x in cs and y in cs:
            out.add((cs.index(x) + 1, cs.index(y) + 1))
    return out


def fold_axes(text):
    t = text.lower()
    both = 'and then once from top to bottom' in t or 'twice' in t and 'in half' in t
    if 'both creases' in t:
        return ['v', 'h']
    if 'from left to right and then once from top to bottom' in t:
        return ['v', 'h']
    if 'vertical centre line' in t:
        return ['v']
    if 'horizontal centre line' in t:
        return ['h']
    if 'folded once' in t or 'folded in half once' in t or 'folded once.' in t:
        return ['v']
    if both:
        return ['v', 'h']
    return ['v']


def orbit(cellset, n, axes):
    out = set(cellset)
    for ax in axes:
        add = set()
        for c, r in out:
            add.add((n + 1 - c, r) if ax == 'v' else (c, n + 1 - r))
        out |= add
    return out


def expected(q):
    n = grid_n(q)
    stem = q.get('fig') or ''
    r = rect(stem)
    if r and r[2] < 96:
        # the stem draws the folded paper, so the punch is read in the folded frame
        k = n // 2
        folded = set()
        for x, y in holes(stem):
            c = max(1, min(k, 1 + int((x - r[0]) / (r[2] / k))))
            rr = max(1, min(k, 1 + int((y - r[1]) / (r[3] / k))))
            folded.add((c, rr))
        return orbit(folded, n, ['v', 'h']), n
    stem_cells = cells(stem, n)
    if not stem_cells:
        return None, n
    return orbit(stem_cells, n, fold_axes(q['q']['en'])), n


def main(path, fix=False):
    qs = json.load(open(path, encoding='utf8'))
    bad, fixed = [], 0
    for i, q in enumerate(qs):
        if 'fig' not in q or not q.get('fig'):
            continue
        if not any(holes(o.get('fig')) for o in q['options']):
            continue
        if all(o.get('en', '').isdigit() for o in q['options'] if o.get('en')):
            continue
        want, n = expected(q)
        if want is None:
            bad.append((i, 'unreadable stem', holes(q['fig'])))
            continue
        opts = [cells(o.get('fig'), n) for o in q['options']]
        hits = [j for j, c in enumerate(opts) if c == want]
        if not hits:
            bad.append((i, 'no option matches', sorted(want), [sorted(o) for o in opts]))
            continue
        if len(hits) > 1:
            bad.append((i, 'more than one option matches', hits))
            continue
        if hits[0] != q['correct']:
            bad.append((i, 'key on %s, pattern on %s' % (q['correct'], hits[0]), sorted(want)))
            if fix:
                q['correct'] = hits[0]
                fixed += 1
    if fix:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('rows checked', sum(1 for q in qs if q.get('fig')), 'problems', len(bad), 'keys moved', fixed)
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--fix' in sys.argv)
