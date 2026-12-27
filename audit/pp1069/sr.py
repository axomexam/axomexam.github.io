"""Batch 1069: read a figure series panel by panel, find the step and say what comes next."""
import math
import re

SHAPES = re.compile(r'<polygon[^>]*points="([^"]+)"|<circle[^>]*cx="([\d.-]+)"[^>]*cy="([\d.-]+)"'
                    r'|<path[^>]*d="(M [^"]+)"|<line x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)"'
                    r'[^>]*stroke="#334155"')


def _num(v):
    return float(v)


def elements(inner):
    """Every drawn element of one panel, with the geometry the series can rest on."""
    out = []
    for m in SHAPES.finditer(inner):
        if m.group(1):
            pts = [tuple(_num(v) for v in t.split(',')) for t in m.group(1).split()]
            out.append({'kind': 'poly', 'pts': pts})
        elif m.group(2):
            out.append({'kind': 'dot', 'pts': [(_num(m.group(2)), _num(m.group(3)))]})
        elif m.group(4):
            d = m.group(4)
            nums = [float(v) for v in re.findall(r'[-\d.]+', d)]
            x1, y1, x2, y2 = nums[0], nums[1], nums[-2], nums[-1]
            out.append({'kind': 'arc', 'pts': [(x1, y1), (x2, y2)]})
        elif m.group(5):
            out.append({'kind': 'line', 'pts': [(_num(m.group(5)), _num(m.group(6))),
                                                (_num(m.group(7)), _num(m.group(8)))]})
    return out


def panels(fig):
    """The panels of a series in reading order, each a list of elements."""
    svgs = re.findall(r'<svg[^>]*>(.*?)</svg>', fig, re.S)
    if len(svgs) > 1:
        return [elements(x) for x in svgs]
    body = svgs[0] if svgs else fig
    groups = list(re.finditer(r'<g transform="translate\(([\d.]+),([\d.]+)\) scale\(([\d.]+)\)">(.*?)</g>', body, re.S))
    if len(groups) > 1:
        return [elements(m.group(4)) for m in groups]
    divs = sorted({float(m.group(1)) for m in re.finditer(
        r'<line x1="([\d.]+)" y1="16" x2="[\d.]+" y2="84"', body)})
    els = elements(body)
    if divs and els:
        bounds = [0.0] + divs + [1e9]
        out = []
        for a, b in zip(bounds, bounds[1:]):
            out.append([e for e in els if a <= sum(p[0] for p in e['pts']) / len(e['pts']) < b])
        return out
    return [els]


def apex_dir(pts):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    ax, ay = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
    return int(round(math.degrees(math.atan2(ay - cy, ax - cx)))) % 360


def desc(els, inner=''):
    d = {}
    polys = [e['pts'] for e in els if e['kind'] == 'poly']
    if polys:
        d['sides'] = len(polys[0])
        d['dir'] = apex_dir(polys[0])
    dots = [e for e in els if e['kind'] == 'dot']
    if dots:
        d['dots'] = len(dots)
    arcs = [e for e in els if e['kind'] == 'arc']
    if arcs:
        (x1, y1), (x2, y2) = arcs[0]['pts']
        d['chord'] = int(round(math.degrees(math.atan2(y2 - y1, x2 - x1)))) % 360
    m = re.search(r'rotate\((-?[\d.]+)', inner)
    if m:
        d['angle'] = int(round(float(m.group(1)))) % 360
    return d


def _live(panels, descs):
    """Drop the empty panel that holds only the question mark: it is not part of the series."""
    keep = [(p, d) for p, d in zip(panels, descs) if p]
    return [d for _, d in keep]


def panels_desc(fig):
    svgs = re.findall(r'<svg[^>]*>(.*?)</svg>', fig, re.S)
    if len(svgs) > 1:
        return _live([elements(x) for x in svgs], [desc(elements(x), x) for x in svgs])
    body = svgs[0] if svgs else fig
    groups = list(re.finditer(r'<g transform="translate\(([\d.]+),([\d.]+)\) scale\(([\d.]+)\)">(.*?)</g>', body, re.S))
    if len(groups) > 1:
        els = [elements(m.group(4)) for m in groups]
        return _live(els, [desc(e, m.group(4)) for e, m in zip(els, groups)])
    pl = panels(fig)
    return _live(pl, [desc(p) for p in pl])


def step_of(vals):
    d = [(vals[n + 1] - vals[n]) for n in range(len(vals) - 1)]
    if len(set(d)) == 1 and d[0] != 0:
        return d[0]
    return None


def expected(ds):
    for key in ('sides', 'dots'):
        if all(key in d for d in ds) and len({d[key] for d in ds}) > 1:
            s = step_of([d[key] for d in ds])
            if s is not None:
                return key, ds[-1][key] + s
    for key in ('dir', 'angle', 'chord'):
        if all(key in d for d in ds):
            vals = [d[key] for d in ds]
            diffs = [(vals[n + 1] - vals[n]) % 360 for n in range(len(vals) - 1)]
            if len(set(diffs)) == 1 and diffs[0] != 0:
                return key, (vals[-1] + diffs[0]) % 360
    return None, None


def solve(q):
    ds = panels_desc(q['fig'])
    if len(ds) < 2:
        return None, None, ds
    key, want = expected(ds)
    if key is None:
        return None, None, ds
    hits = []
    for j, o in enumerate(q['options']):
        d = desc(elements(o.get('fig', '')), o.get('fig', ''))
        if d.get(key) is None:
            continue
        if key in ('dir', 'angle', 'chord'):
            if abs(((d[key] - want + 180) % 360) - 180) <= 3:
                hits.append(j)
        elif d[key] == want:
            hits.append(j)
    return key, hits, ds
