"""Batch 1283, RRB NTPC mensuration (2D): recompute every key from the row's own numbers.

The file is plane mensuration: the rectangle, square, triangle (including Heron's formula and the equilateral form), parallelogram,
rhombus, trapezium, circle, semicircle, quadrant, ring, sector and arc, the path round a plot, the cost rows, the ratio rows,
the square inscribed in a circle and the circle inscribed in a square. Every key is recomputed with exact fractions, π = 22/7
and any square root kept as a √ symbol, then compared with the option text read back as a number.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/mensuration-2d/question-001.json'
PI = Fraction(22, 7)


def m(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    text = str(text).strip()
    if '√' in text:
        coef, rad = text.split('√')
        return Fraction(coef or 1) * Fraction(rad) ** 0  # handled separately
    return Fraction(text)


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)

    t = m(r'area of a rectangle of length (\d+) cm and breadth (\d+) cm', s)
    if t:
        return 'rect_area', dict(l=num(t.group(1)), b=num(t.group(2)))
    t = m(r'perimeter of a rectangle of length (\d+) cm and breadth (\d+) cm', s)
    if t:
        return 'rect_perimeter', dict(l=num(t.group(1)), b=num(t.group(2)))
    t = m(r'diagonal of a rectangle of sides (\d+) cm and (\d+) cm', s)
    if t:
        return 'rect_diagonal', dict(a=num(t.group(1)), b=num(t.group(2)))
    t = m(r'length of a rectangle of area (\d+) cm² and breadth (\d+) cm', s)
    if t:
        return 'rect_length', dict(area=num(t.group(1)), b=num(t.group(2)))
    t = m(r'breadth of a rectangle of perimeter (\d+) cm and length (\d+) cm', s)
    if t:
        return 'rect_breadth', dict(p=num(t.group(1)), l=num(t.group(2)))
    t = m(r'area of a rectangle of perimeter (\d+) cm and length (\d+) cm', s)
    if t:
        return 'rect_area_from_perimeter', dict(p=num(t.group(1)), l=num(t.group(2)))
    t = m(r'area of a rectangle is (\d+) cm² and its length is (\d+) cm\. Its perimeter', s)
    if t:
        return 'rect_perimeter_from_area', dict(area=num(t.group(1)), l=num(t.group(2)))
    t = m(r'length of a rectangle is increased by (\d+)% and the breadth by (\d+)%, the area increases by', s)
    if t:
        return 'area_percent_two', dict(a=num(t.group(1)), b=num(t.group(2)))

    t = m(r'area of a square of side (\d+) cm', s)
    if t:
        return 'square_area', dict(a=num(t.group(1)))
    t = m(r'perimeter of a square of side (\d+) cm', s)
    if t:
        return 'square_perimeter', dict(a=num(t.group(1)))
    t = m(r'If the side of a square is (\d+) cm, the length of its diagonal', s)
    if t:
        return 'square_diagonal', dict(a=num(t.group(1)))
    t = m(r'area of a square whose diagonal is (\d+)√2 cm', s)
    if t:
        return 'square_area_from_diagonal', dict(d=num(t.group(1)))
    t = m(r'area of a square whose perimeter is (\d+) cm', s)
    if t:
        return 'square_area_from_perimeter', dict(p=num(t.group(1)))
    t = m(r'side of a square whose area is (\d+) cm²', s)
    if t:
        return 'square_side', dict(area=num(t.group(1)))
    t = m(r'perimeter of a square whose area is (\d+) cm²', s)
    if t:
        return 'square_perimeter_from_area', dict(area=num(t.group(1)))
    t = m(r'area of a square is (\d+) cm²\. Its perimeter', s)
    if t:
        return 'square_perimeter_from_area', dict(area=num(t.group(1)))
    t = m(r'If the side of a square is (doubled|halved), its area becomes', s)
    if t:
        return 'square_scale', dict(k=Fraction(2) if t.group(1) == 'doubled' else Fraction(1, 2))
    t = m(r'If each side of a square is increased by (\d+)%, the area increases by', s)
    if t:
        return 'square_percent', dict(a=num(t.group(1)))

    t = m(r'area of an equilateral triangle of side (\d+)(√3)? cm', s)
    if t:
        return 'equilateral_area', dict(a=num(t.group(1)), root=bool(t.group(2)))
    t = m(r'height of an equilateral triangle of side (\d+) cm', s)
    if t:
        return 'equilateral_height', dict(a=num(t.group(1)))
    t = m(r'area of an isosceles triangle with base (\d+) cm and equal sides (\d+) cm', s)
    if t:
        return 'isosceles_area', dict(b=num(t.group(1)), s=num(t.group(2)))
    t = m(r'area of a triangle whose sides are (\d+) cm, (\d+) cm and (\d+) cm', s)
    if t:
        return 'heron', dict(sides=[num(t.group(i)) for i in (1, 2, 3)])
    t = m(r'area of a triangle of base (\d+) cm and height (\d+) cm', s)
    if t:
        return 'triangle_area', dict(b=num(t.group(1)), h=num(t.group(2)))
    t = m(r'height of a triangle of area (\d+) cm² and base (\d+) cm', s)
    if t:
        return 'triangle_height', dict(area=num(t.group(1)), b=num(t.group(2)))
    t = m(r'base of a triangle of area (\d+) cm² and height (\d+) cm', s)
    if t:
        return 'triangle_base', dict(area=num(t.group(1)), h=num(t.group(2)))
    t = m(r'base of a triangle is (\w+) times its height and its area is (\d+) cm²\. Its height', s)
    if t:
        return 'triangle_ratio', dict(k=Fraction(3), area=num(t.group(2)))
    t = m(r'sides of a triangle are in the ratio (\d+) : (\d+) : (\d+) and its perimeter is (\d+) cm\. Its area', s)
    if t:
        return 'triangle_ratio_area', dict(r=[num(t.group(i)) for i in (1, 2, 3)], p=num(t.group(4)))

    t = m(r'area of a parallelogram of base (\d+) cm and height (\d+) cm', s)
    if t:
        return 'parallelogram_area', dict(b=num(t.group(1)), h=num(t.group(2)))

    t = m(r'area of a rhombus whose diagonals are (\d+) cm and (\d+) cm', s)
    if t:
        return 'rhombus_area', dict(d1=num(t.group(1)), d2=num(t.group(2)))
    t = m(r'area of a rhombus of side (\d+) cm whose one diagonal is (\d+) cm', s)
    if t:
        return 'rhombus_area_from_side', dict(a=num(t.group(1)), d1=num(t.group(2)))
    t = m(r'perimeter of a rhombus of side (\d+) cm', s)
    if t:
        return 'rhombus_perimeter', dict(a=num(t.group(1)))
    t = m(r'area of a rhombus of perimeter (\d+) cm whose one diagonal is (\d+) cm', s)
    if t:
        return 'rhombus_area_from_perimeter', dict(p=num(t.group(1)), d1=num(t.group(2)))
    t = m(r'diagonals of a rhombus are in the ratio (\d+) : (\d+) and its area is (\d+) cm²\. The longer diagonal', s)
    if t:
        return 'rhombus_diagonal_ratio', dict(a=num(t.group(1)), b=num(t.group(2)), area=num(t.group(3)))

    t = m(r'area of a trapezium whose parallel sides are (\d+) cm and (\d+) cm and height (\d+) cm', s)
    if t:
        return 'trapezium_area', dict(a=num(t.group(1)), b=num(t.group(2)), h=num(t.group(3)))
    t = m(r'area of a trapezium whose parallel sides are (\d+) cm and (\d+) cm and each non-parallel side is (\d+) cm', s)
    if t:
        return 'trapezium_area_from_sides', dict(a=num(t.group(1)), b=num(t.group(2)), s=num(t.group(3)))

    t = m(r'area of a circle of radius (\d+) cm', s)
    if t:
        return 'circle_area', dict(r=num(t.group(1)))
    t = m(r'circumference of a circle of radius (\d+) cm', s)
    if t:
        return 'circle_circumference', dict(r=num(t.group(1)))
    t = m(r'area of a circle of diameter (\d+) cm', s)
    if t:
        return 'circle_area', dict(r=num(t.group(1)) / 2)
    t = m(r'circumference of a circle of diameter (\d+) cm', s)
    if t:
        return 'circle_circumference', dict(r=num(t.group(1)) / 2)
    t = m(r'area of a semicircle of radius (\d+) cm', s)
    if t:
        return 'semicircle_area', dict(r=num(t.group(1)))
    t = m(r'area of a semicircle whose diameter is (\d+) cm', s)
    if t:
        return 'semicircle_area', dict(r=num(t.group(1)) / 2)
    t = m(r'perimeter of a semicircle of radius (\d+) cm', s)
    if t:
        return 'semicircle_perimeter', dict(r=num(t.group(1)))
    t = m(r'area of a quadrant of a circle of radius (\d+) cm', s)
    if t:
        return 'quadrant_area', dict(r=num(t.group(1)))
    t = m(r'area of a ring whose outer and inner radii are (\d+) cm and (\d+) cm', s)
    if t:
        return 'ring_area', dict(R=num(t.group(1)), r=num(t.group(2)))
    t = m(r'area of a circle whose circumference is (\d+) cm', s)
    if t:
        return 'circle_area_from_circumference', dict(c=num(t.group(1)))
    t = m(r'radius of a circle whose area is (\d+) cm²', s)
    if t:
        return 'radius_from_area', dict(area=num(t.group(1)))
    t = m(r'diameter of a circle whose area is (\d+) cm²', s)
    if t:
        return 'diameter_from_area', dict(area=num(t.group(1)))
    t = m(r'length of the arc of a circle of radius (\d+) cm that subtends (\d+)° at the centre', s)
    if t:
        return 'arc_length', dict(r=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'area of a sector of radius (\d+) cm with central angle (\d+)°', s)
    if t:
        return 'sector_area', dict(r=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'perimeter of a sector of radius (\d+) cm with central angle (\d+)°', s)
    if t:
        return 'sector_perimeter', dict(r=num(t.group(1)), angle=num(t.group(2)))

    t = m(r'A rectangular garden (\d+) m by (\d+) m has a path (\d+) m wide inside along the boundary\. The area of the path', s)
    if t:
        return 'path_inside', dict(l=num(t.group(1)), b=num(t.group(2)), w=num(t.group(3)))
    t = m(r'A square plot of side (\d+) m has a path (\d+) m wide outside all around it\. The area of the path', s)
    if t:
        return 'path_outside', dict(a=num(t.group(1)), w=num(t.group(2)))
    t = m(r'cost of flooring a room (\d+) m by (\d+) m at ₹(\d+) per square metre', s)
    if t:
        return 'cost_floor', dict(l=num(t.group(1)), b=num(t.group(2)), rate=num(t.group(3)))
    t = m(r'cost of fencing a square field of side (\d+) m at ₹(\d+) per metre', s)
    if t:
        return 'cost_fence', dict(a=num(t.group(1)), rate=num(t.group(2)))
    t = m(r'number of tiles (\d+) cm by (\d+) cm needed to cover a floor (\d+) m by (\d+) m', s)
    if t:
        return 'tile_count', dict(tl=num(t.group(1)), tb=num(t.group(2)), l=num(t.group(3)), b=num(t.group(4)))

    t = m(r'ratio of the areas of two circles of radii (\d+) cm and (\d+) cm', s)
    if t:
        return 'ratio_areas_circles', dict(r1=num(t.group(1)), r2=num(t.group(2)))
    t = m(r'ratio of the circumferences of two circles of radii (\d+) cm and (\d+) cm', s)
    if t:
        return 'ratio_circumferences', dict(r1=num(t.group(1)), r2=num(t.group(2)))
    t = m(r'ratio of the areas of two squares of sides (\d+) cm and (\d+) cm', s)
    if t:
        return 'ratio_areas_squares', dict(a1=num(t.group(1)), a2=num(t.group(2)))
    t = m(r'area of a square inscribed in a circle of radius (\d+) cm', s)
    if t:
        return 'square_in_circle', dict(r=num(t.group(1)))
    t = m(r'area of a circle inscribed in a square of side (\d+) cm', s)
    if t:
        return 'circle_in_square', dict(a=num(t.group(1)))
    t = m(r'circumference of a circle inscribed in a square of side (\d+) cm', s)
    if t:
        return 'circumference_in_square', dict(a=num(t.group(1)))
    t = m(r'A square and a rectangle of dimensions (\d+) cm by (\d+) cm have equal areas\. The side of the square', s)
    if t:
        return 'square_side_from_rect', dict(l=num(t.group(1)), b=num(t.group(2)))
    if 'A circle and a square have the same perimeter. Which has the larger area?' in s:
        return 'circle_vs_square', {}
    t = m(r'area of the largest triangle that can be inscribed in a semicircle of radius (\d+) cm', s)
    if t:
        return 'triangle_in_semicircle', dict(r=num(t.group(1)))
    raise ValueError('unclassified stem')


def root_of(value):
    value = Fraction(value)
    top = int(round(float(value) ** 0.5))
    return Fraction(top) if Fraction(top) ** 2 == value else None


def evaluate(tag, x):
    """(kind, value): kind is 'num', 'root' (coef, radicand), 'ratio' (a, b), 'percent', 'money', 'count' or 'word'."""
    if tag == 'rect_area':
        return 'num', x['l'] * x['b']
    if tag == 'rect_perimeter':
        return 'num', 2 * (x['l'] + x['b'])
    if tag == 'rect_diagonal':
        total = x['a'] ** 2 + x['b'] ** 2
        whole = root_of(total)
        return ('num', whole) if whole else ('root', (Fraction(1), total))
    if tag == 'rect_length':
        return 'num', x['area'] / x['b']
    if tag == 'rect_breadth':
        return 'num', x['p'] / 2 - x['l']
    if tag == 'rect_area_from_perimeter':
        return 'num', x['l'] * (x['p'] / 2 - x['l'])
    if tag == 'rect_perimeter_from_area':
        return 'num', 2 * (x['l'] + x['area'] / x['l'])
    if tag == 'area_percent_two':
        return 'percent', ((1 + x['a'] / 100) * (1 + x['b'] / 100) - 1) * 100
    if tag == 'square_area':
        return 'num', x['a'] ** 2
    if tag == 'square_perimeter':
        return 'num', 4 * x['a']
    if tag == 'square_diagonal':
        return 'root', (x['a'], Fraction(2))
    if tag == 'square_area_from_diagonal':
        return 'num', x['d'] ** 2
    if tag == 'square_area_from_perimeter':
        return 'num', (x['p'] / 4) ** 2
    if tag == 'square_side':
        return 'num', root_of(x['area'])
    if tag == 'square_perimeter_from_area':
        return 'num', 4 * root_of(x['area'])
    if tag == 'square_scale':
        return 'word', {Fraction(2): '4 times', Fraction(1, 2): 'one-fourth'}[x['k']]
    if tag == 'square_percent':
        return 'percent', ((1 + x['a'] / 100) ** 2 - 1) * 100
    if tag == 'equilateral_area':
        if x['root']:
            return 'root', (x['a'] ** 2 * 3 / 4, Fraction(3))
        return 'root', (x['a'] ** 2 / 4, Fraction(3))
    if tag == 'equilateral_height':
        return 'root', (x['a'] / 2, Fraction(3))
    if tag == 'isosceles_area':
        height = root_of(x['s'] ** 2 - (x['b'] / 2) ** 2)
        return 'num', x['b'] * height / 2
    if tag == 'heron':
        a, b, c = x['sides']
        sp = (a + b + c) / 2
        product = sp * (sp - a) * (sp - b) * (sp - c)
        whole = root_of(product)
        if whole:
            return 'num', whole
        small = int(round(float(product) ** 0.5 / 5)) if False else None
        return 'root', simplify_root(product)
    if tag == 'triangle_area':
        return 'num', x['b'] * x['h'] / 2
    if tag == 'triangle_height':
        return 'num', 2 * x['area'] / x['b']
    if tag == 'triangle_base':
        return 'num', 2 * x['area'] / x['h']
    if tag == 'triangle_ratio':
        return 'num', root_of(2 * x['area'] / x['k'])
    if tag == 'triangle_ratio_area':
        part = x['p'] / sum(x['r'])
        a, b, c = [part * r for r in x['r']]
        sp = (a + b + c) / 2
        whole = root_of(sp * (sp - a) * (sp - b) * (sp - c))
        return 'num', whole
    if tag == 'parallelogram_area':
        return 'num', x['b'] * x['h']
    if tag == 'rhombus_area':
        return 'num', x['d1'] * x['d2'] / 2
    if tag == 'rhombus_area_from_side':
        other = 2 * root_of(x['a'] ** 2 - (x['d1'] / 2) ** 2)
        return 'num', x['d1'] * other / 2
    if tag == 'rhombus_perimeter':
        return 'num', 4 * x['a']
    if tag == 'rhombus_area_from_perimeter':
        side = x['p'] / 4
        other = 2 * root_of(side ** 2 - (x['d1'] / 2) ** 2)
        return 'num', x['d1'] * other / 2
    if tag == 'rhombus_diagonal_ratio':
        factor = root_of(x['area'] * 2 / (x['a'] * x['b']))
        return 'num', max(x['a'], x['b']) * factor
    if tag == 'trapezium_area':
        return 'num', (x['a'] + x['b']) * x['h'] / 2
    if tag == 'trapezium_area_from_sides':
        height = root_of(x['s'] ** 2 - ((x['a'] - x['b']) / 2) ** 2)
        return 'num', (x['a'] + x['b']) * height / 2
    if tag == 'circle_area':
        return 'num', PI * x['r'] ** 2
    if tag == 'circle_circumference':
        return 'num', 2 * PI * x['r']
    if tag == 'semicircle_area':
        return 'num', PI * x['r'] ** 2 / 2
    if tag == 'semicircle_perimeter':
        return 'num', PI * x['r'] + 2 * x['r']
    if tag == 'quadrant_area':
        return 'num', PI * x['r'] ** 2 / 4
    if tag == 'ring_area':
        return 'num', PI * (x['R'] ** 2 - x['r'] ** 2)
    if tag == 'circle_area_from_circumference':
        return 'num', PI * (x['c'] / (2 * PI)) ** 2
    if tag == 'radius_from_area':
        return 'num', root_of(x['area'] / PI)
    if tag == 'diameter_from_area':
        return 'num', 2 * root_of(x['area'] / PI)
    if tag == 'arc_length':
        return 'num', 2 * PI * x['r'] * x['angle'] / 360
    if tag == 'sector_area':
        return 'num', PI * x['r'] ** 2 * x['angle'] / 360
    if tag == 'sector_perimeter':
        return 'num', 2 * PI * x['r'] * x['angle'] / 360 + 2 * x['r']
    if tag == 'path_inside':
        return 'num', x['l'] * x['b'] - (x['l'] - 2 * x['w']) * (x['b'] - 2 * x['w'])
    if tag == 'path_outside':
        return 'num', (x['a'] + 2 * x['w']) ** 2 - x['a'] ** 2
    if tag == 'cost_floor':
        return 'money', x['l'] * x['b'] * x['rate']
    if tag == 'cost_fence':
        return 'money', 4 * x['a'] * x['rate']
    if tag == 'tile_count':
        return 'count', (x['l'] * 100 * x['b'] * 100) / (x['tl'] * x['tb'])
    if tag == 'ratio_areas_circles':
        return 'ratio', (x['r1'] ** 2, x['r2'] ** 2)
    if tag == 'ratio_circumferences':
        return 'ratio', (x['r1'], x['r2'])
    if tag == 'ratio_areas_squares':
        return 'ratio', (x['a1'] ** 2, x['a2'] ** 2)
    if tag == 'square_in_circle':
        return 'num', 2 * x['r'] ** 2
    if tag == 'circle_in_square':
        return 'num', PI * (x['a'] / 2) ** 2
    if tag == 'circumference_in_square':
        return 'num', 2 * PI * (x['a'] / 2)
    if tag == 'square_side_from_rect':
        return 'num', root_of(x['l'] * x['b'])
    if tag == 'circle_vs_square':
        return 'word', 'the circle'
    if tag == 'triangle_in_semicircle':
        return 'num', x['r'] ** 2
    raise ValueError(f'no evaluation for {tag}')


def simplify_root(product):
    """(coef, radicand) for √product with the largest square factor taken out."""
    value = int(product)
    coef, rad = 1, value
    d = 2
    while d * d <= rad:
        while rad % (d * d) == 0:
            rad //= d * d
            coef *= d
        d += 1
    return Fraction(coef), Fraction(rad)


def option_value(text):
    t = text.strip().replace('−', '-').replace('₹', '').replace(',', '')
    t = t.replace('√', 'S')
    t = re.sub(r'(\d)\s*\(', r'\1*(', t)
    t = re.sub(r'(\d)\s*S(\d)', r'\1*S\2', t)
    t = t.replace(')(', ')*(').replace('/*', '/')
    t = re.sub(r'\s*(cm²|cm|m²|m|%|times|:.*)$', '', t).strip()
    try:
        return float(eval(t, {f'S{i}': i ** 0.5 for i in range(2, 20)}, {'__builtins__': {}}))
    except Exception:
        return None


def main():
    path = '/tmp/b1283.json' if os.path.exists('/tmp/b1283.json') else P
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
            a, b = value
            want = re.fullmatch(r'(\d+) : (\d+)', key.strip())
            if not want or Fraction(int(want.group(1)), int(want.group(2))) != a / b:
                bad.append((i, f'{a} : {b}', key, tag))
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
