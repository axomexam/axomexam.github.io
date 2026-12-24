#!/usr/bin/env python3
"""Check a mirror / water image question from the drawing.

A mirror image is a left-to-right flip, a water image a top-to-bottom flip. The figures are drawn as a glyph or a few
shapes inside one transform, so the flip a picture has actually had can be read straight off its matrix: negative x
scale means a mirror, negative y scale means a water image, both negative means the figure was turned half round. The
checker demands that exactly one option carries the flip the stem asks for, over the same content as the given figure,
and that the key points at it.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
from figmatrix import _xform, _shapes


def content(fig):
    """What is drawn: the glyph, or the shapes, ignoring the flip."""
    texts = re.findall(r'<text[^>]*>([^<]+)</text>', fig)
    if texts:
        return ('text', ''.join(texts))
    shapes = _shapes(fig)
    return ('shapes', tuple(sorted((s['kind'], s['sides'], round(s['fill'] != 'none')) for s in shapes)))


def variant(fig):
    """Which flip the drawing has had, read from the transform matrix."""
    best = None
    for m in re.findall(r'<g transform="([^"]+)"', fig):
        mm, _ = _xform(m)
        det = mm[0][0] * mm[1][1] - mm[0][1] * mm[1][0]
        if abs(abs(det) - 1) > 1e-6:
            continue
        a, d = mm[0][0], mm[1][1]
        if a < 0 and d > 0:
            best = 'mirror'
        elif a > 0 and d < 0:
            best = 'water'
        elif a < 0 and d < 0:
            best = 'turned'
    return best or 'same'


# Glyphs that look the same after a flip: m = left-right, w = top-bottom, t = half turn.
SYM = {'H': 'mwt', 'I': 'mwt', 'O': 'mwt', 'X': 'mwt', 'S': 't', 'Z': 't', 'N': 't',
       'M': 'm', 'W': 'm', 'T': 'm', 'U': 'm', 'V': 'm', 'Y': 'm', 'A': 'm',
       'C': 'w', 'D': 'w', 'E': 'w', 'K': 'w', 'B': 'w'}


def distinct_pictures(vs, glyph):
    """How many different pictures the four options really draw."""
    sym = SYM.get(glyph, '')
    def key(v):
        if v == 'same':
            return 'same'
        if v == 'mirror' and 'm' in sym:
            return 'same'
        if v == 'water' and 'w' in sym:
            return 'same'
        if v == 'turned':
            if 't' in sym:
                return 'same'
            if 'm' in sym:
                return 'water'
            if 'w' in sym:
                return 'mirror'
        return v
    return len({key(v) for v in vs})


def required(stem):
    s = stem.lower()
    if 'water image' in s:
        return 'water'
    if 'mirror image' in s:
        return 'mirror'
    return None


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    ok = bad = amb = 0
    for i, q in enumerate(d):
        want = required(q['q']['en'])
        base = content(q['fig'])
        vs = [variant(o['fig']) for o in q['options']]
        cs = [content(o['fig']) for o in q['options']]
        hits = [j for j in range(4) if vs[j] == want and cs[j] == base]
        if not hits:
            bad += 1
            print(f'[{i}] no option is the {want} image of the figure (variants {vs})')
        elif q['correct'] not in hits:
            bad += 1
            print(f'[{i}] key {q["correct"]} is {vs[q["correct"]]}, the {want} image is {hits}')
        elif len(hits) > 1:
            amb += 1
            print(f'[{i}] {len(hits)} options are the {want} image: {hits}')
        elif len({(cs[j], vs[j]) for j in range(4)}) < 4 or (
                base[0] == 'text' and distinct_pictures(vs, base[1]) < 4):
            amb += 1
            print(f'[{i}] two options draw the same picture: {list(zip(cs, vs))}')
        else:
            ok += 1
    print(f'unique: {ok} | wrong: {bad} | ambiguous: {amb} of {len(d)}')


if __name__ == '__main__':
    main()
