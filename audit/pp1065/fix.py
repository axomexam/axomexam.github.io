"""Batch 1065: give every flagged row a figure that really contains the keyed shape, then rebuild the text."""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1065')
import render
from svg import kinds, covered, _clean, segments

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/embedded-figures/'
     'question-001.json')
FRAME = '<rect x="2" y="2" width="196" height="196" rx="10" fill="none" stroke="#e2e8f0"/>'
STYLE = 'stroke="#334155" stroke-width="3" stroke-linecap="round"'


def shape(svg):
    """(edges, (cx, cy, r) or None) for the figure itself, frame and background removed."""
    s = _clean(svg)
    edges = []
    m = re.search(r'<polygon[^>]*points="([^"]+)"', s)
    if m:
        p = [tuple(float(v) for v in t.split(',')) for t in m.group(1).split()]
        edges += [(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]
    m = re.search(r'<rect[^>]*x="([\d.]+)"[^>]*y="([\d.]+)"[^>]*width="([\d.]+)"[^>]*height="([\d.]+)"', s)
    if m:
        x, y, w, h = (float(v) for v in m.groups())
        p = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        edges += [(p[i], p[(i + 1) % 4]) for i in range(4)]
    m = re.search(r'<circle[^>]*cx="([\d.]+)"[^>]*cy="([\d.]+)"[^>]*r="([\d.]+)"', s)
    circ = tuple(float(v) for v in m.groups()) if m else None
    return edges, circ


def present(qfig, osvg):
    """The option's shape is in the drawing: same kind, same size, same shape, anywhere in the frame."""
    eo, co = shape(osvg)
    if co:
        return any(abs(co[2] - r) < 1.0 for (_, _, r) in circles(qfig))
    if not eo:
        return False
    eq = segments(qfig)
    anchors = {(round(x, 1), round(y, 1)) for e in eq for x, y in e}
    for ax, ay in anchors:
        dx, dy = ax - eo[0][0][0], ay - eo[0][0][1]
        if all(covered(((p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy)), eq) for p, q in eo):
            return True
    return False


def circles(svg):
    return [tuple(float(v) for v in m.groups()) for m in
            re.finditer(r'<circle[^>]*cx="([\d.]+)"[^>]*cy="([\d.]+)"[^>]*r="([\d.]+)"', _clean(svg))]


def build(opt_svg, seed=0):
    rnd = random.Random(seed)
    edges, circ = shape(opt_svg)
    if circ:
        cx, cy, r = circ
        body = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" %s/>' % (cx + 100 - cx, cy + 100 - cy, r, STYLE)
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="280" height="280">'
                + FRAME + body + '</svg>')
    if not edges:
        return None
    xs = [p[0] for e in edges for p in e]
    ys = [p[1] for e in edges for p in e]
    dx, dy = 100 - (min(xs) + max(xs)) / 2, 100 - (min(ys) + max(ys)) / 2
    out = ['<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" %s/>' % (a[0] + dx, a[1] + dy, b[0] + dx, b[1] + dy, STYLE)
           for a, b in edges]
    for _ in range(3):
        x1, y1 = rnd.uniform(25, 175), rnd.uniform(25, 175)
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" %s/>'
                   % (x1, y1, x1 + rnd.uniform(-45, 45), y1 + rnd.uniform(-45, 45), STYLE))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="280" height="280">'
            + FRAME + ''.join(out) + '</svg>')


def verdict(q):
    return [j for j, o in enumerate(q['options']) if present(q['fig'], o.get('fig', ''))]


def relabel(o):
    en, as_ = o['en'], o['as']
    if 'square' not in kinds(o['fig']):
        for pre in ('square + ',):
            if en.startswith(pre):
                en = en[len(pre):]
        for pre in ('বৰ্গ + ', 'বৰ্গ আৰু '):
            if as_.startswith(pre):
                as_ = as_[len(pre):]
        if en == '2 squares':
            en = 'square'
        if as_ == '2 বৰ্গ':
            as_ = 'বৰ্গ'
    elif len(re.findall(r'<rect', _clean(o['fig']))) == 1 and en.startswith('2 squares'):
        en, as_ = 'square', 'বৰ্গ'  # the figure holds one square, not two
    return en, as_


def main(apply=False):
    qs = json.load(open(F, encoding='utf8'))
    todo, fixed, still = [], [], []
    for i, q in enumerate(qs):
        v = verdict(q)
        if len(v) == 1 and v[0] == q['correct']:
            continue
        todo.append((i, v))
        for seed in range(60):
            new = build(q['options'][q['correct']].get('fig', ''), seed)
            if not new:
                break
            trial = dict(q, fig=new)
            v2 = verdict(trial)
            if len(v2) == 1 and v2[0] == q['correct']:
                q['fig'] = new
                fixed.append(i)
                break
        else:
            still.append(i)
    rel = 0
    for q in qs:
        for o in q['options']:
            en, as_ = relabel(o)
            if (en, as_) != (o['en'], o['as']):
                o['en'], o['as'] = en, as_
                rel += 1
    print('flagged', len(todo), todo[:30])
    print('regenerated', len(fixed), fixed)
    print('could not fix', still)
    print('labels fixed', rel)
    if apply:
        render.save(F, qs)
        print('saved')


if __name__ == '__main__':
    main('--apply' in sys.argv)
