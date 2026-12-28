"""Batch 1134: read the reflection of each option and check it against the stem.

Every option wraps the same drawing in a <g transform>:
  translate(100,0) scale(-1,1)  left-right reflection  (mirror image)
  translate(0,100) scale(1,-1)  top-bottom reflection  (water image)
  translate(100,100) scale(-1,-1) half turn
  no transform                  the drawing unchanged
The answer has to be the option that carries the reflection the stem asks for, and the drawing must
really change under that reflection, otherwise the unchanged option would be right as well.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import analogy1131 as A  # noqa: E402

def path_shapes(svg):
    """a <path> as a point list, sampling the arcs so a mirrored sector really differs"""
    out = []
    for m in re.finditer(r'<path d="([^"]+)"([^/]*)/>', svg or ''):
        d = m.group(1)
        fill = 'none' if 'fill="none"' in m.group(2) else 'fill'
        toks = re.findall(r'[MLAZmlaz]|-?\d+(?:\.\d+)?', d)
        cur = None
        pts = []
        i = 0
        origin = None
        while i < len(toks):
            tok = toks[i]
            if tok in 'MmLl':
                cur = (float(toks[i + 1]), float(toks[i + 2]))
                origin = cur
                pts.append(cur)
                i += 3
            elif tok in 'Ll':
                cur = (float(toks[i + 1]), float(toks[i + 2]))
                pts.append(cur)
                i += 3
            elif tok in 'Aa':
                rx, ry, rot, laf, sf, x, y = [float(v) for v in toks[i + 1:i + 8]]
                end = (x, y)
                cx, cy = origin if origin else cur
                if abs(math.hypot(cur[0] - cx, cur[1] - cy) - rx) < 1.5 and abs(math.hypot(end[0] - cx, end[1] - cy) - rx) < 1.5:
                    a0 = math.atan2(cur[1] - cy, cur[0] - cx)
                    a1 = math.atan2(end[1] - cy, end[0] - cx)
                    sweep = sf
                    while sweep and a1 <= a0:
                        a1 += 2 * math.pi
                    while not sweep and a1 >= a0:
                        a1 -= 2 * math.pi
                    for k in range(1, 7):
                        a = a0 + (a1 - a0) * k / 7.0
                        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
                pts.append(end)
                cur = end
                i += 8
            else:
                i += 1
        if pts:
            out.append(('P', pts, fill))
    return out


KINDS = {'translate(100,0) scale(-1,1)': 'mirror', 'translate(0,100) scale(1,-1)': 'water',
         'translate(100,100) scale(-1,-1)': 'half', 'none': 'same'}


def strip_guides(svg):
    """drop the frame and the dashed mirror line that only the given figure carries"""
    svg = re.sub(r'<rect x="2" y="2"[^>]*/>', '', svg or '')
    svg = re.sub(r'<line[^>]*stroke-dasharray[^>]*/>', '', svg)
    return svg


def inner(svg):
    """the drawing inside the transform group, if there is one"""
    m = re.search(r'<g transform="([^"]+)">(.*)</g>', svg or '')
    if m:
        return m.group(2), KINDS.get(m.group(1), '?')
    body = svg or ''
    body = re.sub(r'^.*?<svg[^>]*>', '', body, flags=re.S)
    body = body.replace('</svg>', '')
    return body, 'same'


def shapes_of(svg):
    return A.prims(svg) + path_shapes(svg)


def key_of(shapes_):
    pts = [p for s in shapes_ for p in s[1]]
    if not pts:
        return ()
    ox = sum(p[0] for p in pts) / len(pts)
    oy = sum(p[1] for p in pts) / len(pts)
    out = []
    for s in shapes_:
        geo = tuple((round(x - ox), round(y - oy)) for x, y in s[1])
        out.append((s[0], s[2], geo, round(s[3], 1) if len(s) > 3 and isinstance(s[3], float) else None))
    return tuple(sorted(out, key=repr))


def flip(shapes_, sx, sy):
    out = []
    for s in shapes_:
        pts = [(sx * x, sy * y) for x, y in s[1]]
        out.append((s[0], pts, s[2]) + tuple(s[3:]))
    return out


def main():
    qs = json.load(open(sys.argv[1], encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        want = 'mirror' if 'mirror image' in q['q']['en'] else 'water'
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got = []
        contents = []
        for j, o in enumerate(q['options']):
            body, kind = inner(strip_guides(o['fig']))
            got.append(kind)
            contents.append(key_of(shapes_of(body)))
        key_kind = got[key]
        prob = []
        if key_kind != want:
            prob.append('key carries %s, stem asks for %s (options %s)' % (key_kind, want, got))
        if got.count(want) != 1:
            prob.append('%s appears %d times' % (want, got.count(want)))
        if len(set(contents)) != 1:
            prob.append('the four options do not carry the same drawing')
        base = shapes_of(inner(strip_guides(q['fig']))[0])
        if key_of(base) != contents[0]:
            prob.append('the given figure differs from the option drawing')
        if want == 'mirror' and key_of(flip(base, -1, 1)) == key_of(base):
            prob.append('the drawing is symmetric left-right, so the unchanged option is right too')
        if want == 'water' and key_of(flip(base, 1, -1)) == key_of(base):
            prob.append('the drawing is symmetric top-bottom, so the unchanged option is right too')
        if prob:
            bad.append((i, '; '.join(prob)))
    print('rows', len(qs), 'failing:', len(bad))
    for b in bad:
        print('  row %-2d %s' % b)


if __name__ == '__main__':
    main()
