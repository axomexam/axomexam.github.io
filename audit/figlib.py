"""Canonical reading of the small SVG figures used by the non-verbal banks."""
import re
import xml.etree.ElementTree as ET

NS = '{http://www.w3.org/2000/svg}'


def canon(e, keep_rotate=True):
    tag = e.tag.replace(NS, '')
    at = {k: v for k, v in e.attrib.items() if k != 'xmlns'}
    tr = at.pop('transform', None)
    if tr and (keep_rotate or 'rotate' not in tr):
        at['transform'] = tr
    at = {k: (v if k == 'transform' else re.sub(r'[\d.]+', 'N', v)) for k, v in sorted(at.items())}
    return tag + '(' + ','.join(f'{k}={v}' for k, v in at.items()) + ')[' + \
        ''.join(canon(c, keep_rotate) for c in e) + ']'


def content(g):
    """Canonical content of a cell or option group: its children only, so the inherited
    stroke styling of the wrapper is ignored."""
    return ''.join(canon(c) for c in g)


def grid(svg):
    """[(row, col, dashed, element)] for a 3x3 pattern figure."""
    root = ET.fromstring(svg)
    g = root.find(NS + 'g')
    kids = list(g)
    out = []
    i = 0
    while i < len(kids):
        e = kids[i]
        if e.tag == NS + 'rect' and e.get('width') == '30':
            inner = kids[i + 1] if i + 1 < len(kids) and kids[i + 1].tag == NS + 'g' else None
            out.append((int(round((float(e.get('y')) - 2) / 32)), int(round((float(e.get('x')) - 2) / 32)),
                        e.get('stroke-dasharray') is not None, inner))
            i += 2 if inner is not None else 1
        else:
            i += 1
    return out


def option_content(svg):
    root = ET.fromstring(svg)
    g = root.find(NS + 'g')
    return content(g)


def svgs(html):
    """Every <svg> element inside a figure block, in order."""
    return [ET.fromstring(m) for m in re.findall(r'<svg.*?</svg>', html, re.S)]


def rotation(el):
    """The rotate() angle of a figure, or None."""
    g = el.find(NS + 'g')
    for ch in g.iter():
        m = re.match(r'rotate\((-?[\d.]+)', ch.get('transform') or '')
        if m:
            return int(float(m.group(1)))
    return None


def with_rotation(el, angle):
    """Canonical content of a figure with its rotate() angle replaced."""
    g = el.find(NS + 'g')
    s = content(g)
    return re.sub(r'transform=rotate\(-?[\d.]+', f'transform=rotate({angle}', s)
