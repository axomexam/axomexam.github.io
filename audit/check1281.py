"""Batch 1281, RRB NTPC geometry: recompute every key from the row's own numbers.

The file is plane geometry with a few solids: the angle sum of a triangle and of a quadrilateral, the exterior-angle theorem,
the regular polygon formulas (interior 180(n-2)/n, exterior 360/n), Pythagoras, the areas of triangle, equilateral triangle,
rectangle, square, parallelogram, trapezium, rhombus, circle, semicircle and quadrant, the circumference and diagonal forms,
the number of diagonals n(n-3)/2, the triangle inequality, the angle-ratio rows, and the cube and cuboid volume and surface
area. Every key is recomputed with exact arithmetic, roots kept as √ symbols.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/geometry/question-001.json'
PI = Fraction(22, 7)


def rx(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    return Fraction(str(text).strip().replace('−', '-'))


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem).replace('−', '-')

    m = rx(r'In any triangle, the three interior angles always add up to', s)
    if m:
        return 'triangle_sum', {}
    if 'Each interior angle of an equilateral triangle' in s:
        return 'equilateral_angle', {}
    m = rx(r'Two angles of a triangle are (\d+)° and (\d+)°\. The third angle is', s)
    if m:
        return 'third_angle', dict(a=num(m.group(1)), b=num(m.group(2)))
    if 'The exterior angle of a triangle equals' in s:
        return 'exterior_rule', {}
    if 'In a right triangle, the two acute angles are' in s:
        return 'acute_pair', {}
    m = rx(r'hypotenuse of a right triangle with legs (\d+) cm and (\d+) cm', s)
    if m:
        return 'hypotenuse', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'area of a triangle with base (\d+) cm and height (\d+) cm', s)
    if m:
        return 'triangle_area', dict(b=num(m.group(1)), h=num(m.group(2)))
    m = rx(r'area of an equilateral triangle of side (\d+) cm', s)
    if m:
        return 'equilateral_area', dict(a=num(m.group(1)))
    if 'sum of the interior angles of a quadrilateral' in s:
        return 'quad_sum', {}
    m = rx(r'measure of each interior angle of a regular hexagon', s)
    if m:
        return 'interior_angle', dict(n=Fraction(6))
    m = rx(r'Each interior angle of a regular (pentagon|octagon)', s)
    if m:
        return 'interior_angle', dict(n=Fraction(5) if m.group(1) == 'pentagon' else Fraction(8))
    m = rx(r'Each exterior angle of a regular (hexagon|pentagon)', s)
    if m:
        return 'exterior_angle', dict(n=Fraction(6) if m.group(1) == 'hexagon' else Fraction(5))
    m = rx(r'number of sides of a regular polygon whose each exterior angle is (\d+)°', s)
    if m:
        return 'sides_from_exterior', dict(angle=num(m.group(1)))
    m = rx(r'number of sides of a regular polygon whose each interior angle is (\d+)°', s)
    if m:
        return 'sides_from_interior', dict(angle=num(m.group(1)))
    m = rx(r'If each interior angle of a regular polygon is (\d+)°, the number of sides is', s)
    if m:
        return 'sides_from_interior', dict(angle=num(m.group(1)))
    m = rx(r'perimeter of a rectangle of length (\d+) cm and breadth (\d+) cm', s)
    if m:
        return 'rectangle_perimeter', dict(l=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'area of a rectangle of length (\d+) cm and breadth (\d+) cm', s)
    if m:
        return 'rectangle_area', dict(l=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'diagonal of a rectangle of sides (\d+) cm and (\d+) cm', s)
    if m:
        return 'rectangle_diagonal', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'perimeter of a square of side (\d+) cm', s)
    if m:
        return 'square_perimeter', dict(a=num(m.group(1)))
    m = rx(r'area of a square of side (\d+) cm', s)
    if m:
        return 'square_area', dict(a=num(m.group(1)))
    m = rx(r'diagonal of a square of side (\d+) cm', s)
    if m:
        return 'square_diagonal', dict(a=num(m.group(1)))
    m = rx(r'area of a square whose perimeter is (\d+) cm', s)
    if m:
        return 'square_area_from_perimeter', dict(p=num(m.group(1)))
    m = rx(r'circumference of a circle of radius (\d+) cm', s)
    if m:
        return 'circumference', dict(r=num(m.group(1)))
    m = rx(r'area of a circle of radius (\d+) cm', s)
    if m:
        return 'circle_area', dict(r=num(m.group(1)))
    m = rx(r'area of a circle of diameter (\d+) cm', s)
    if m:
        return 'circle_area', dict(r=num(m.group(1)) / 2)
    m = rx(r'If the radius of a circle is (doubled|tripled), its area becomes', s)
    if m:
        return 'area_scale', dict(k=Fraction(2) if m.group(1) == 'doubled' else Fraction(3))
    m = rx(r'area of a parallelogram with base (\d+) cm and height (\d+) cm', s)
    if m:
        return 'parallelogram_area', dict(b=num(m.group(1)), h=num(m.group(2)))
    m = rx(r'area of a trapezium with parallel sides (\d+) cm and (\d+) cm and height (\d+) cm', s)
    if m:
        return 'trapezium_area', dict(a=num(m.group(1)), b=num(m.group(2)), h=num(m.group(3)))
    m = rx(r'area of a rhombus whose diagonals are (\d+) cm and (\d+) cm', s)
    if m:
        return 'rhombus_area', dict(d1=num(m.group(1)), d2=num(m.group(2)))
    m = rx(r'Two angles of a quadrilateral are (\d+)° and (\d+)° and a third is (\d+)°\. The fourth angle is', s)
    if m:
        return 'fourth_angle', dict(a=num(m.group(1)), b=num(m.group(2)), c=num(m.group(3)))
    if 'In a parallelogram, the opposite angles are' in s:
        return 'opposite_angles', {}
    if 'In a parallelogram, the adjacent angles are' in s:
        return 'adjacent_angles', {}
    if 'Each angle of a rectangle is' in s:
        return 'rectangle_angle', {}
    if 'The diagonals of a rectangle are' in s:
        return 'rectangle_diagonals', {}
    if 'The diagonals of a rhombus are' in s:
        return 'rhombus_diagonals', {}
    if 'sum of the exterior angles of any polygon' in s:
        return 'exterior_sum', {}
    m = rx(r'number of diagonals of an? (hexagon|pentagon|octagon|decagon)', s)
    if m:
        return 'diagonals', dict(n={'hexagon': Fraction(6), 'pentagon': Fraction(5), 'octagon': Fraction(8),
                                    'decagon': Fraction(10)}[m.group(1)])
    m = rx(r'If two sides of a triangle are (\d+) cm and (\d+) cm, the third side must be', s)
    if m:
        return 'triangle_inequality', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'A triangle with sides (\d+) cm, (\d+) cm and (\d+) cm is', s)
    if m:
        return 'triangle_kind', dict(sides=[num(m.group(i)) for i in (1, 2, 3)])
    m = rx(r'The angles of a triangle are in the ratio (\d+) : (\d+) : (\d+)\. The (largest|smallest) angle is', s)
    if m:
        return 'angle_ratio', dict(r=[num(m.group(i)) for i in (1, 2, 3)], which=m.group(4))
    m = rx(r'volume of a cube of side (\d+) cm', s)
    if m:
        return 'cube_volume', dict(a=num(m.group(1)))
    m = rx(r'total surface area of a cube of side (\d+) cm', s)
    if m:
        return 'cube_surface', dict(a=num(m.group(1)))
    m = rx(r'volume of a cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)
    if m:
        return 'cuboid_volume', dict(dims=[num(m.group(i)) for i in (1, 2, 3)])
    if 'In an isosceles triangle, the base angles are' in s:
        return 'isosceles_base', {}
    m = rx(r'equal sides of an isosceles right triangle are (\d+) cm each, the hypotenuse is', s)
    if m:
        return 'isosceles_right_hypotenuse', dict(a=num(m.group(1)))
    m = rx(r'perimeter of an equilateral triangle of side (\d+) cm', s)
    if m:
        return 'equilateral_perimeter', dict(a=num(m.group(1)))
    m = rx(r'area of a rectangle is (\d+) cm² and its length is (\d+) cm\. Its breadth is', s)
    if m:
        return 'rectangle_breadth', dict(area=num(m.group(1)), l=num(m.group(2)))
    m = rx(r'perimeter of a square is (\d+) cm\. Its area is', s)
    if m:
        return 'square_area_from_perimeter', dict(p=num(m.group(1)))
    m = rx(r'radius of a circle whose circumference is (\d+) cm', s)
    if m:
        return 'radius_from_circumference', dict(c=num(m.group(1)))
    m = rx(r'area of a semicircle of radius (\d+) cm', s)
    if m:
        return 'semicircle_area', dict(r=num(m.group(1)))
    m = rx(r'area of a quadrant of a circle of radius (\d+) cm', s)
    if m:
        return 'quadrant_area', dict(r=num(m.group(1)))
    m = rx(r'total surface area of a cuboid (\d+) cm × (\d+) cm × (\d+) cm', s)
    if m:
        return 'cuboid_surface', dict(dims=[num(m.group(i)) for i in (1, 2, 3)])
    m = rx(r'volume of a cube whose surface area is (\d+) cm²', s)
    if m:
        return 'cube_volume_from_surface', dict(s=num(m.group(1)))
    raise ValueError('unclassified stem')


def root_of(value):
    value = Fraction(value)
    top = int(round(float(value) ** 0.5))
    return Fraction(top) if Fraction(top) ** 2 == value else None


def evaluate(tag, x):
    """(kind, value) where kind is 'num', 'root' (k√n), or a word."""
    if tag == 'triangle_sum':
        return ('num', Fraction(180))
    if tag == 'equilateral_angle':
        return ('num', Fraction(60))
    if tag == 'third_angle':
        return ('num', Fraction(180) - x['a'] - x['b'])
    if tag == 'exterior_rule':
        return ('word', 'the sum of the two interior opposite angles')
    if tag == 'acute_pair':
        return ('word', 'complementary')
    if tag == 'hypotenuse':
        total = x['a'] ** 2 + x['b'] ** 2
        whole = root_of(total)
        return ('root', (whole, Fraction(1))) if whole else ('root', (Fraction(1), total))
    if tag == 'triangle_area':
        return ('num', x['b'] * x['h'] / 2)
    if tag == 'equilateral_area':
        return ('root', (x['a'] ** 2 / 4, Fraction(3)))
    if tag == 'quad_sum':
        return ('num', Fraction(360))
    if tag == 'interior_angle':
        return ('num', 180 * (x['n'] - 2) / x['n'])
    if tag == 'exterior_angle':
        return ('num', 360 / x['n'])
    if tag == 'sides_from_exterior':
        return ('num', 360 / x['angle'])
    if tag == 'sides_from_interior':
        return ('num', 360 / (180 - x['angle']))
    if tag == 'rectangle_perimeter':
        return ('num', 2 * (x['l'] + x['b']))
    if tag == 'rectangle_area':
        return ('num', x['l'] * x['b'])
    if tag == 'rectangle_diagonal':
        total = x['a'] ** 2 + x['b'] ** 2
        whole = root_of(total)
        return ('root', (whole, Fraction(1))) if whole else ('root', (Fraction(1), total))
    if tag == 'square_perimeter':
        return ('num', 4 * x['a'])
    if tag == 'square_area':
        return ('num', x['a'] ** 2)
    if tag == 'square_diagonal':
        return ('root', (x['a'], Fraction(2)))
    if tag == 'square_area_from_perimeter':
        return ('num', (x['p'] / 4) ** 2)
    if tag == 'circumference':
        return ('num', 2 * PI * x['r'])
    if tag == 'circle_area':
        return ('num', PI * x['r'] ** 2)
    if tag == 'area_scale':
        return ('word', f'{x["k"] ** 2} times')
    if tag == 'parallelogram_area':
        return ('num', x['b'] * x['h'])
    if tag == 'trapezium_area':
        return ('num', (x['a'] + x['b']) * x['h'] / 2)
    if tag == 'rhombus_area':
        return ('num', x['d1'] * x['d2'] / 2)
    if tag == 'fourth_angle':
        return ('num', 360 - x['a'] - x['b'] - x['c'])
    if tag == 'opposite_angles':
        return ('word', 'equal')
    if tag == 'adjacent_angles':
        return ('word', 'supplementary')
    if tag == 'rectangle_angle':
        return ('num', Fraction(90))
    if tag == 'rectangle_diagonals':
        return ('word', 'equal and bisect each other')
    if tag == 'rhombus_diagonals':
        return ('word', 'perpendicular bisectors of each other')
    if tag == 'exterior_sum':
        return ('num', Fraction(360))
    if tag == 'diagonals':
        return ('num', x['n'] * (x['n'] - 3) / 2)
    if tag == 'triangle_inequality':
        return ('word', f'between {int(x["b"] - x["a"])} cm and {int(x["a"] + x["b"])} cm')
    if tag == 'triangle_kind':
        a, b, c = sorted(x['sides'])
        if a ** 2 + b ** 2 == c ** 2:
            return ('word', 'right-angled')
        return ('word', 'acute-angled' if a ** 2 + b ** 2 > c ** 2 else 'obtuse-angled')
    if tag == 'angle_ratio':
        total = sum(x['r'])
        part = max(x['r']) if x['which'] == 'largest' else min(x['r'])
        return ('num', 180 * part / total)
    if tag == 'cube_volume':
        return ('num', x['a'] ** 3)
    if tag == 'cube_surface':
        return ('num', 6 * x['a'] ** 2)
    if tag == 'cuboid_volume':
        d = x['dims']
        return ('num', d[0] * d[1] * d[2])
    if tag == 'isosceles_base':
        return ('word', 'equal')
    if tag == 'isosceles_right_hypotenuse':
        return ('root', (x['a'], Fraction(2)))
    if tag == 'equilateral_perimeter':
        return ('num', 3 * x['a'])
    if tag == 'rectangle_breadth':
        return ('num', x['area'] / x['l'])
    if tag == 'radius_from_circumference':
        return ('num', x['c'] / (2 * PI))
    if tag == 'semicircle_area':
        return ('num', PI * x['r'] ** 2 / 2)
    if tag == 'quadrant_area':
        return ('num', PI * x['r'] ** 2 / 4)
    if tag == 'cuboid_surface':
        d = x['dims']
        return ('num', 2 * (d[0] * d[1] + d[1] * d[2] + d[2] * d[0]))
    if tag == 'cube_volume_from_surface':
        side = root_of(x['s'] / 6)
        return ('num', side ** 3)
    raise ValueError(f'no evaluation for {tag}')


UNIT_RE = re.compile(r'^(\d+(?: \d+/\d+)?)?(√\d+)? (\d+)?(√\d+)? ?(cm²|cm³|cm|°)$')


def parse_option(text):
    text = ' '.join(text.split()).replace('−', '-')
    m = re.match(r'^(\d+)?(√(\d+))? ?(cm²|cm³|cm|°)$', text)
    if m:
        coef = Fraction(int(m.group(1))) if m.group(1) else Fraction(1)
        rad = Fraction(int(m.group(3))) if m.group(3) else Fraction(1)
        return ('root' if m.group(3) else 'num', coef, rad, m.group(4))
    if re.match(r'^\d+$', text):
        return ('num', Fraction(text), Fraction(1), '')
    m = re.match(r'^(\d+) times$', text)
    if m:
        return ('word', text, Fraction(1), '')
    return ('word', text, Fraction(1), '')


def main():
    qs = json.load(open('/tmp/b1281.json' if os.path.exists('/tmp/b1281.json') else P, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem, key = q['q']['en'], q['options'][q['correct']]['en']
        try:
            tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        kind, value = evaluate(tag, x)
        want = parse_option(key)
        if kind == 'word':
            if str(value) != str(want[1]):
                bad.append((i, value, key, tag))
        elif kind == 'root':
            coef, rad = value
            if want[0] == 'root':
                if want[1] != coef or want[2] != rad:
                    bad.append((i, f'{coef}√{rad}', key, tag))
            elif want[0] == 'num':
                if rad == 1 and want[1] == coef:
                    pass
                else:
                    bad.append((i, f'{coef}√{rad}', key, tag))
            else:
                bad.append((i, f'{coef}√{rad}', key, tag))
        else:
            if want[0] == 'num':
                if abs(Fraction(value) - want[1]) > Fraction(1, 100):
                    bad.append((i, float(value), key, tag))
            elif want[0] == 'root':
                if want[2] * want[1] ** 2 != value:
                    bad.append((i, float(value), key, tag))
            else:
                bad.append((i, float(value), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()
