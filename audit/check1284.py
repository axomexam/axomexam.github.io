"""Batch 1284, RRB NTPC mensuration (3D): recompute every key from the row's own numbers.

The file is solid mensuration: the cube (volume, surface, diagonal, side from volume, volume from surface), the cuboid (volume,
total and lateral surface, height from the base area), the cylinder (curved and total surface, volume, height, radius, capacity in
litres), the cone (curved and total surface, slant height, volume), the sphere and the hemisphere (surface, volume, radius from
volume), the scaling rows, the cutting and ratio rows and the largest sphere inside a cube. Every key is recomputed with exact
fractions and π = 22/7, and each option text is read back as a number before the comparison.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/mensuration-3d/question-001.json'
PI = Fraction(22, 7)


def m(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    return Fraction(str(text).strip())


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)

    t = m(r'edge of a cube is (\d+) cm, its volume', s)
    if t:
        return 'cube_volume', dict(a=num(t.group(1)))
    t = m(r'volume of a cube of side (\d+) cm', s)
    if t:
        return 'cube_volume', dict(a=num(t.group(1)))
    t = m(r'volume of a cubical box of side (\d+) cm', s)
    if t:
        return 'cube_volume', dict(a=num(t.group(1)))
    t = m(r'volume of a cube of edge ([\d.]+) cm', s)
    if t:
        return 'cube_volume', dict(a=num(t.group(1)))
    t = m(r'volume of a cube whose edge is (\d+) m', s)
    if t:
        return 'cube_volume', dict(a=num(t.group(1)))
    t = m(r'total surface area of a cube of side (\d+) cm', s)
    if t:
        return 'cube_surface', dict(a=num(t.group(1)))
    t = m(r'surface area of a cube of side (\d+) cm', s)
    if t:
        return 'cube_surface', dict(a=num(t.group(1)))
    t = m(r'volume of a cube whose surface area is (\d+) cm²', s)
    if t:
        return 'cube_volume_from_surface', dict(s=num(t.group(1)))
    t = m(r'volume of a cube whose total surface area is (\d+) cm²', s)
    if t:
        return 'cube_volume_from_surface', dict(s=num(t.group(1)))
    t = m(r'surface area of a cube whose volume is (\d+) cm³', s)
    if t:
        return 'cube_surface_from_volume', dict(v=num(t.group(1)))
    t = m(r'side of a cube whose volume is (\d+) cm³', s)
    if t:
        return 'cube_side_from_volume', dict(v=num(t.group(1)))
    t = m(r'diagonal of a cube of side (\d+)(√3)? cm', s)
    if t:
        return 'cube_diagonal', dict(a=num(t.group(1)), root=bool(t.group(2)))
    t = m(r'volume of a cube whose volume equals its surface area numerically', s)
    if t:
        return 'cube_volume_equals_surface', {}

    t = m(r'total surface area of a cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)
    if t:
        return 'cuboid_surface', dict(d=[num(t.group(i)) for i in (1, 2, 3)])
    t = m(r'lateral surface area of a cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)
    if t:
        return 'cuboid_lateral', dict(d=[num(t.group(i)) for i in (1, 2, 3)])
    t = m(r'volume of a cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)
    if t:
        return 'cuboid_volume', dict(d=[num(t.group(i)) for i in (1, 2, 3)])
    t = m(r'volume of a cuboid of dimensions ([\d.]+) m × (\d+) m × (\d+) m', s)
    if t:
        return 'cuboid_volume', dict(d=[num(t.group(i)) for i in (1, 2, 3)])
    t = m(r'volume of a cuboid whose base area is (\d+) cm² and height (\d+) cm', s)
    if t:
        return 'cuboid_volume_base', dict(base=num(t.group(1)), h=num(t.group(2)))
    t = m(r'height of a cuboid of volume (\d+) cm³ whose base area is (\d+) cm²', s)
    if t:
        return 'cuboid_height', dict(v=num(t.group(1)), base=num(t.group(2)))
    t = m(r'height of a cuboid of volume (\d+) cm³ whose base is (\d+) cm × (\d+) cm', s)
    if t:
        return 'cuboid_height', dict(v=num(t.group(1)), base=num(t.group(2)) * num(t.group(3)))

    t = m(r'curved surface area of a cylinder of radius (\d+) cm and height (\d+) cm', s)
    if t:
        return 'cylinder_curved', dict(r=num(t.group(1)), h=num(t.group(2)))
    t = m(r'total surface area of a cylinder of radius (\d+) cm and height (\d+) cm', s)
    if t:
        return 'cylinder_total', dict(r=num(t.group(1)), h=num(t.group(2)))
    t = m(r'volume of a cylinder of radius ([\d.]+) cm and height (\d+) cm', s)
    if t:
        return 'cylinder_volume', dict(r=num(t.group(1)), h=num(t.group(2)))
    t = m(r'volume of a cylinder of diameter (\d+) cm and height (\d+) cm', s)
    if t:
        return 'cylinder_volume', dict(r=num(t.group(1)) / 2, h=num(t.group(2)))
    t = m(r'curved surface area of a cylinder of diameter (\d+) cm and height (\d+) cm', s)
    if t:
        return 'cylinder_curved', dict(r=num(t.group(1)) / 2, h=num(t.group(2)))
    t = m(r'height of a cylinder of volume (\d+) cm³ and radius (\d+) cm', s)
    if t:
        return 'cylinder_height', dict(v=num(t.group(1)), r=num(t.group(2)))
    t = m(r'radius of a cylinder of volume (\d+) cm³ and height (\d+) cm', s)
    if t:
        return 'cylinder_radius', dict(v=num(t.group(1)), h=num(t.group(2)))
    t = m(r'cylindrical vessel of radius (\d+) cm and height (\d+) cm is full of water\. Its capacity in litres', s)
    if t:
        return 'cylinder_capacity_litres', dict(r=num(t.group(1)), h=num(t.group(2)))

    t = m(r'curved surface area of a cone of radius (\d+) cm and slant height (\d+) cm', s)
    if t:
        return 'cone_curved', dict(r=num(t.group(1)), l=num(t.group(2)))
    t = m(r'total surface area of a cone of radius (\d+) cm and slant height (\d+) cm', s)
    if t:
        return 'cone_total', dict(r=num(t.group(1)), l=num(t.group(2)))
    t = m(r'slant height of a cone of radius (\d+) cm and height (\d+) cm', s)
    if t:
        return 'cone_slant', dict(r=num(t.group(1)), h=num(t.group(2)))
    t = m(r'volume of a cone of radius ([\d.]+) cm and height (\d+) cm', s)
    if t:
        return 'cone_volume', dict(r=num(t.group(1)), h=num(t.group(2)))

    t = m(r'surface area of a sphere of radius ([\d.]+) cm', s)
    if t:
        return 'sphere_surface', dict(r=num(t.group(1)))
    t = m(r'surface area of a sphere of diameter (\d+) cm', s)
    if t:
        return 'sphere_surface', dict(r=num(t.group(1)) / 2)
    t = m(r'volume of a sphere of radius ([\d.]+) cm', s)
    if t:
        return 'sphere_volume', dict(r=num(t.group(1)))
    t = m(r'volume of a sphere of diameter (\d+) cm', s)
    if t:
        return 'sphere_volume', dict(r=num(t.group(1)) / 2)
    t = m(r'surface area of a sphere whose volume is (\d+)π cm³', s)
    if t:
        return 'sphere_surface_from_volume', dict(v=num(t.group(1)))
    t = m(r'radius of a sphere whose volume is (\d+) cm³', s)
    if t:
        return 'sphere_radius_from_volume', dict(v=num(t.group(1)))
    t = m(r'volume of a hemisphere of radius ([\d.]+) cm', s)
    if t:
        return 'hemisphere_volume', dict(r=num(t.group(1)))
    t = m(r'curved surface area of a hemisphere of radius (\d+) cm', s)
    if t:
        return 'hemisphere_curved', dict(r=num(t.group(1)))
    t = m(r'total surface area of a hemisphere of radius (\d+) cm', s)
    if t:
        return 'hemisphere_total', dict(r=num(t.group(1)))
    t = m(r'If the radius of a sphere is (doubled|tripled), its volume becomes', s)
    if t:
        return 'sphere_volume_scale', dict(k=Fraction(2) if t.group(1) == 'doubled' else Fraction(3))
    t = m(r'If the radius of a sphere is (doubled|tripled), its surface area becomes', s)
    if t:
        return 'sphere_surface_scale', dict(k=Fraction(2) if t.group(1) == 'doubled' else Fraction(3))
    t = m(r'If the radius of a cylinder is doubled and its height is halved, its volume becomes', s)
    if t:
        return 'cylinder_scale', {}
    t = m(r'If the radius of a cone is doubled and its height is kept the same, its volume becomes', s)
    if t:
        return 'cone_scale', {}

    t = m(r'number of cubes of side (\d+) cm that can be cut from a cube of side (\d+) cm', s)
    if t:
        return 'cubes_from_cube', dict(small=num(t.group(1)), big=num(t.group(2)))
    t = m(r'number of cubes of side (\d+) cm that can be cut from a cuboid (\d+) cm × (\d+) cm × (\d+) cm', s)
    if t:
        return 'cubes_from_cuboid', dict(small=num(t.group(1)), d=[num(t.group(i)) for i in (2, 3, 4)])
    t = m(r'A cuboidal tank ([\d.]+) m × ([\d.]+) m × ([\d.]+) m is full of water\. Its capacity in litres', s)
    if t:
        return 'tank_litres', dict(d=[num(t.group(i)) for i in (1, 2, 3)])
    t = m(r'number of spherical bullets of radius (\d+) cm that can be made from a sphere of radius (\d+) cm', s)
    if t:
        return 'bullets', dict(small=num(t.group(1)), big=num(t.group(2)))
    t = m(r'A cylinder and a cone have the same base radius and the same height\. The ratio of their volumes', s)
    if t:
        return 'ratio_cylinder_cone', {}
    t = m(r'A cone, a hemisphere and a cylinder have the same base and the same height\. The ratio of their volumes', s)
    if t:
        return 'ratio_cone_hemisphere_cylinder', {}
    t = m(r'volume of the largest sphere that can be carved from a cube of side (\d+) cm', s)
    if t:
        return 'sphere_in_cube', dict(a=num(t.group(1)))
    raise ValueError('unclassified stem')


def root_of(value):
    value = Fraction(value)
    top = int(round(float(value) ** 0.5))
    return Fraction(top) if Fraction(top) ** 2 == value else None


def cube_root(value):
    value = Fraction(value)
    top = int(round(float(value) ** (1 / 3)))
    for cand in (top - 1, top, top + 1):
        if cand > 0 and Fraction(cand) ** 3 == value:
            return Fraction(cand)
    return None


def evaluate(tag, x):
    """(kind, value): kind is 'num' (a Fraction), 'root' (coef, radicand), 'ratio' (a, b, c) or 'word'."""
    if tag == 'cube_volume':
        return 'num', x['a'] ** 3
    if tag == 'cube_surface':
        return 'num', 6 * x['a'] ** 2
    if tag == 'cube_volume_from_surface':
        side = root_of(x['s'] / 6)
        return 'num', side ** 3
    if tag == 'cube_surface_from_volume':
        return 'num', 6 * cube_root(x['v']) ** 2
    if tag == 'cube_side_from_volume':
        return 'num', cube_root(x['v'])
    if tag == 'cube_diagonal':
        if x['root']:
            return 'num', x['a'] * 3
        return 'root', (x['a'], Fraction(3))
    if tag == 'cube_volume_equals_surface':
        return 'word', '6 units'
    if tag == 'cuboid_surface':
        d = x['d']
        return 'num', 2 * (d[0] * d[1] + d[1] * d[2] + d[2] * d[0])
    if tag == 'cuboid_lateral':
        d = x['d']
        return 'num', 2 * d[2] * (d[0] + d[1])
    if tag == 'cuboid_volume':
        d = x['d']
        return 'num', d[0] * d[1] * d[2]
    if tag == 'cuboid_volume_base':
        return 'num', x['base'] * x['h']
    if tag == 'cuboid_height':
        return 'num', x['v'] / x['base']
    if tag == 'cylinder_curved':
        return 'num', 2 * PI * x['r'] * x['h']
    if tag == 'cylinder_total':
        return 'num', 2 * PI * x['r'] * (x['r'] + x['h'])
    if tag == 'cylinder_volume':
        return 'num', PI * x['r'] ** 2 * x['h']
    if tag == 'cylinder_height':
        return 'num', x['v'] / (PI * x['r'] ** 2)
    if tag == 'cylinder_radius':
        return 'num', root_of(x['v'] / (PI * x['h']))
    if tag == 'cylinder_capacity_litres':
        return 'num', PI * x['r'] ** 2 * x['h'] / 1000
    if tag == 'cone_curved':
        return 'num', PI * x['r'] * x['l']
    if tag == 'cone_total':
        return 'num', PI * x['r'] * (x['r'] + x['l'])
    if tag == 'cone_slant':
        return 'num', root_of(x['r'] ** 2 + x['h'] ** 2)
    if tag == 'cone_volume':
        return 'num', PI * x['r'] ** 2 * x['h'] / 3
    if tag == 'sphere_surface':
        return 'num', 4 * PI * x['r'] ** 2
    if tag == 'sphere_volume':
        return 'num', 4 * PI * x['r'] ** 3 / 3
    if tag == 'sphere_surface_from_volume':
        radius = cube_root(x['v'] * 3 / 4)
        return 'num', 4 * PI * radius ** 2
    if tag == 'sphere_radius_from_volume':
        return 'num', cube_root(x['v'] * 3 / (4 * PI))
    if tag == 'hemisphere_volume':
        return 'num', 2 * PI * x['r'] ** 3 / 3
    if tag == 'hemisphere_curved':
        return 'num', 2 * PI * x['r'] ** 2
    if tag == 'hemisphere_total':
        return 'num', 3 * PI * x['r'] ** 2
    if tag == 'sphere_volume_scale':
        return 'word', f'{x["k"] ** 3} times'
    if tag == 'sphere_surface_scale':
        return 'word', f'{x["k"] ** 2} times'
    if tag == 'cylinder_scale':
        return 'word', '2 times'
    if tag == 'cone_scale':
        return 'word', '4 times'
    if tag == 'cubes_from_cube':
        return 'num', (x['big'] / x['small']) ** 3
    if tag == 'cubes_from_cuboid':
        d = x['d']
        return 'num', d[0] * d[1] * d[2] / x['small'] ** 3
    if tag == 'tank_litres':
        d = x['d']
        return 'num', d[0] * d[1] * d[2] * 1000
    if tag == 'bullets':
        return 'num', (x['big'] / x['small']) ** 3
    if tag == 'ratio_cylinder_cone':
        return 'ratio', (Fraction(3), Fraction(1), None)
    if tag == 'ratio_cone_hemisphere_cylinder':
        return 'ratio', (Fraction(1), Fraction(2), Fraction(3))
    if tag == 'sphere_in_cube':
        return 'num', 4 * PI * (x['a'] / 2) ** 3 / 3
    raise ValueError(f'no evaluation for {tag}')


def option_value(text):
    t = text.strip().replace('−', '-').replace(',', '')
    t = re.sub(r'√(\d+)', r'*S\1', t)
    t = re.sub(r'(\d)\s*π', r'\1*P', t)
    t = t.replace('π', 'P')
    t = re.sub(r'(\d)\s*\(', r'\1*(', t)
    t = t.replace(')(', ')*(').replace('/*', '/')
    t = re.sub(r'\s*(cm³|cm²|cm|m³|m²|m|litres|litre|units|unit)$', '', t).strip()
    try:
        env = {'P': float(PI), '__builtins__': {}}
        env.update({f'S{i}': i ** 0.5 for i in range(2, 20)})
        return float(eval(t, env))
    except Exception:
        return None


def main():
    path = '/tmp/b1284.json' if os.path.exists('/tmp/b1284.json') else P
    qs = json.load(open(path, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem, key = q['q']['en'], q['options'][q['correct']]['en']
        try:
            tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}', stem[:70]))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        kind, value = evaluate(tag, x)
        if kind == 'word':
            if value != key.strip():
                bad.append((i, value, key, tag))
        elif kind == 'ratio':
            parts = [p for p in value if p is not None]
            want = re.fullmatch(r'\s*(\d+)\s*:\s*(\d+)\s*(?::\s*(\d+)\s*)?', key)
            if not want:
                bad.append((i, value, key, tag))
            else:
                got = [Fraction(int(g)) for g in want.groups() if g]
                if got != parts:
                    bad.append((i, value, key, tag))
        elif kind == 'root':
            coef, rad = value
            want = option_value(key)
            if want is None or abs(float(coef) * float(rad) ** 0.5 - want) > 0.02:
                bad.append((i, f'{coef}√{rad}', key, tag))
        else:
            want = option_value(key)
            if want is None or abs(float(value) - want) > max(0.02, 0.002 * abs(want)):
                bad.append((i, float(value), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()
