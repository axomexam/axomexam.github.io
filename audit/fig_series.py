"""Decode the SVG figures of the figure-series file and solve each row from its own series.

A figure is reduced to a descriptor: the base shape (kind, side count, radius), its fill and
rotation, and the corner of the marker dot if the figure carries one. The first three figures
of the series fix the rule, the rule gives the fourth figure, and the key must be the option
that carries it. Five rules occur in this file: constant rotation, a dot stepping round the
corners, alternating shading, one extra side per step, and two figures alternating.
"""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/figure-series/question-001.json'

CORNERS = [(70.0, 28.0), (70.0, 74.0), (30.0, 74.0), (30.0, 28.0)]


def _attrs(text):
    return dict(re.findall(r'([a-zA-Z-]+)="([^"]*)"', text))


def figures(html):
    """one descriptor per svg, in the order printed"""
    out = []
    for svg in re.findall(r'<svg.*?</svg>', html, re.S):
        rot = re.search(r'rotate\((-?[\d.]+)', svg)
        rot = float(rot.group(1)) % 360 if rot else 0.0
        parts = [(tag, _attrs(a)) for tag, a in
                 re.findall(r'<(polygon|circle|rect|line|path|ellipse)\b([^>]*)>', svg)]
        base, dot, fill = None, None, 'none'
        for tag, at in parts:
            if tag == 'circle' and at.get('fill', 'none') != 'none' and dot is None:
                dot = (float(at['cx']), float(at['cy']))
            elif base is None:
                if tag == 'polygon':
                    # the point set identifies the shape; the turn is carried by the transform
                    pts = tuple(sorted(at.get('points', '').split()))
                    base = ('poly', len(pts), pts)
                elif tag == 'circle':
                    base = ('circle', round(float(at.get('r', 0)), 1))
                else:
                    base = (tag, 0)
                fill = at.get('fill', 'none')
        out.append({'rot': rot, 'base': base, 'fill': fill, 'dot': dot})
    return out


def _same(a, b):
    return (a['rot'] == b['rot'] and a['base'] == b['base']
            and a['fill'] == b['fill'] and a['dot'] == b['dot'])


def rules(series):
    """every rule the first three figures support, as (name, expected descriptor)"""
    a, b, c = series
    found = []
    body_fixed = a['base'] == b['base'] == c['base'] and a['dot'] == b['dot'] == c['dot']
    if body_fixed and a['fill'] == b['fill'] == c['fill']:
        step = round((b['rot'] - a['rot']) % 360, 3)
        if step and round((c['rot'] - b['rot']) % 360, 3) == step:
            found.append(('turns %g degrees at every step' % step,
                          dict(c, rot=round((c['rot'] + step) % 360, 3))))
    if a['base'] == b['base'] == c['base'] and a['dot'] and b['dot'] and c['dot'] \
            and a['rot'] == b['rot'] == c['rot'] and a['fill'] == b['fill'] == c['fill']:
        seq = [a['dot'], b['dot'], c['dot']]
        for start in range(4):
            cyc = [CORNERS[(start + k) % 4] for k in range(4)]
            for off in range(4):
                if [cyc[(off + k) % 4] for k in range(3)] == seq:
                    found.append(('the dot steps one corner clockwise',
                                  dict(c, dot=cyc[(off + 3) % 4])))
    if a['base'] == b['base'] == c['base'] and a['dot'] == b['dot'] == c['dot'] \
            and a['rot'] == b['rot'] == c['rot']:
        if a['fill'] == c['fill'] and b['fill'] != a['fill']:
            found.append(('the shading alternates', dict(c, fill=b['fill'])))
    if a['base'][0] == b['base'][0] == c['base'][0] == 'poly' \
            and a['rot'] == b['rot'] == c['rot'] and a['fill'] == b['fill'] == c['fill'] \
            and a['dot'] == b['dot'] == c['dot']:
        d1, d2 = b['base'][1] - a['base'][1], c['base'][1] - b['base'][1]
        if d1 == d2 and d1:
            # the next shape is a regular polygon with one more side, so only the count can be fixed
            found.append(('one more side at every step',
                          dict(c, base=('poly', c['base'][1] + d1, None)), False))
    if _same(a, c):
        found.append(('the two figures alternate', dict(b)))
    return found


def solve(q):
    """(rule name, key index) or (None, reason)"""
    if 'fig' not in q:
        return None, 'text-only row, no figure'
    series = figures(q['fig'])
    if len(series) != 3:
        return None, 'series has %d figures' % len(series)
    opts = []
    for o in q['options']:
        f = figures(o['fig'])
        opts.append(f[0] if len(f) == 1 else None)
    answers = {}
    for rule in rules(series):
        name, want = rule[0], rule[1]
        strict = rule[2] if len(rule) > 2 else True

        def fits(f):
            if not f or f['rot'] != want['rot'] or f['fill'] != want['fill'] \
                    or f['dot'] != want['dot'] or f['base'][0] != want['base'][0]:
                return False
            return f['base'] == want['base'] if strict else f['base'][1] == want['base'][1]

        hits = [j for j, f in enumerate(opts) if fits(f)]
        if len(hits) == 1:
            answers.setdefault(hits[0], name)
    if len(answers) == 1:
        j, name = next(iter(answers.items()))
        return (name, j), None
    if not answers:
        return None, 'no rule gives a single option'
    return None, 'rules disagree: %s' % answers


def main():
    d = json.load(open(P, encoding='utf8'))
    qs = d['questions'] if isinstance(d, dict) else d
    bad, unsolved = [], []
    for i, q in enumerate(qs):
        res, err = solve(q)
        if err:
            unsolved.append((i, err))
            continue
        name, j = res
        if j != q['correct']:
            bad.append((i, name, j, q['correct']))
    print('rows %d  mismatch %d  unsolved %d' % (len(qs), len(bad), len(unsolved)))
    for b in bad:
        print('  MISMATCH row %d: %s -> option %d, key %d' % b)
    for u in unsolved:
        print('  UNSOLVED row %d: %s' % u)


if __name__ == '__main__':
    main()
