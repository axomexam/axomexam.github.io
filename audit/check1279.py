"""Batch 1279, RRB NTPC coordinate geometry: recompute every key from the row's own numbers.

The whole file is the two formulas, distance = √(Δx² + Δy²) and midpoint = the coordinate means, with the slope as Δy/Δx,
the section formula for a ratio, the centroid as the coordinate means of three points, the intercepts read off the line, the
quadrant from the signs, and the area from half the base times the height (or the determinant for a general triangle).
"""
import ast
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/coordinate-geometry/question-001.json'
NUM = r'(-?\d+(?:\.\d+)?)'


def rx(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    text = str(text).strip().replace('−', '-').replace(',', '')
    if re.match(r'^-?\d+ \d+/\d+$', text):
        whole, rest = text.split(' ')
        value = Fraction(int(whole))
        n1, d1 = rest.split('/')
        return value + (Fraction(int(n1), int(d1)) if value >= 0 else -Fraction(int(n1), int(d1)))
    return Fraction(text)


def self_num(text):
    """A coordinate that may be a letter, in which case it is unknown."""
    text = str(text).strip()
    return num(text) if re.match(r'^-?\d+(\.\d+)?$', text) else None


def point(text):  # noqa: D103
    m = re.match(r'^\((.+), (.+)\)$', text.replace('−', '-'))
    return (num(m.group(1)), num(m.group(2)))


def root(value):
    value = Fraction(value)
    if value < 0:
        raise ValueError('negative under the root')
    top = int(round(float(value) ** 0.5))
    if Fraction(top) ** 2 == value:
        return Fraction(top)
    return abs(value) ** Fraction(1, 2)


PT = r'\((-?\d+(?:\.\d+)?), (-?\d+(?:\.\d+)?)\)'


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem).replace('−', '-')

    # ---- two points that carry letters rather than numbers ----------------
    m = rx(r'distance of the point \(a, b\) from the origin', s)
    if m:
        return 'symbolic_origin_distance', {}
    m = rx(r'distance between the points \(a, 0\) and \(0, b\)', s)
    if m:
        return 'symbolic_pair_distance', {}
    if 'coordinates of the origin' in s:
        return 'origin_point', {}

    # ---- plain facts about axes and quadrants -----------------------------
    if 'slope of a horizontal line' in s:
        return 'horizontal_slope', {}
    if 'slope of a vertical line' in s:
        return 'vertical_slope', {}
    if 'point on the x-axis satisfies' in s.lower():
        return 'x_axis_relation', {}
    if 'equation of the y-axis' in s:
        return 'y_axis_line', {}
    m = rx(r'point ' + PT + r' lies on', s)
    if m:
        px, py = num(m.group(1)), num(m.group(2))
        return 'axis_point', dict(px=px, py=py)
    m = rx(r'quadrant in which the point ' + PT + r' lies', s)
    if m:
        px, py = num(m.group(1)), num(m.group(2))
        return 'quadrant', dict(px=px, py=py)
    m = rx(r'point ' + PT + r' lies in quadrant', s)
    if m:
        px, py = num(m.group(1)), num(m.group(2))
        return 'quadrant', dict(px=px, py=py)
    m = rx(r'abscissa of the point ' + PT, s)
    if m:
        px, py = num(m.group(1)), num(m.group(2))
        return 'abscissa', dict(px=px, py=py)
    m = rx(r'ordinate of the point ' + PT, s)
    if m:
        px, py = num(m.group(1)), num(m.group(2))
        return 'ordinate', dict(px=px, py=py)
    m = rx(r'distance of the point ' + PT + r' from the (x|y)-axis', s)
    if m:
        return 'axis_distance', dict(px=num(m.group(1)), py=num(m.group(2)), axis=m.group(3))
    m = rx(r'coordinates of a point on the (x|y)-axis at a distance (\d+) from the origin', s)
    if m:
        return 'axis_point_at_distance', dict(axis=m.group(1), d=num(m.group(2)))

    # ---- distances --------------------------------------------------------
    m = rx(r'distance of the point ' + PT + r' from the origin', s)
    if m:
        return 'origin_distance', dict(px=num(m.group(1)), py=num(m.group(2)))
    m = rx(r'distance between the points ' + PT + r' and ' + PT, s)
    if m:
        p1 = (num(m.group(1)), num(m.group(2)))
        p2 = (num(m.group(3)), num(m.group(4)))
        return 'pair_distance', dict(p1=p1, p2=p2)
    m = rx(r'distance between \((-?[\dx.]+), (-?[\dyk.]+)\) and \((-?[\dx.]+), (-?[\dyk.]+)\) is (\d+), the '
           r'(?:positive )?value of (x|y|k)', s)
    if m:
        a = [self_num(m.group(1)), self_num(m.group(2))]
        b = [self_num(m.group(3)), self_num(m.group(4))]
        return 'solve_distance', dict(a=a, b=b, d=num(m.group(5)), find=m.group(6))
    m = rx(r'value of x for which the distance between \(([^)]*)\) and \(([^)]*)\) is (\d+)', s)
    if m:
        a = [self_num(g.strip()) for g in m.group(1).split(',')]
        b = [self_num(g.strip()) for g in m.group(2).split(',')]
        return 'solve_distance', dict(a=a, b=b, d=num(m.group(3)), find='x')

    # ---- midpoints, sections, centroids ----------------------------------
    m = rx(r'midpoint of the (?:line segment|segment) joining ' + PT + r' and ' + PT, s)
    if m:
        p1 = (num(m.group(1)), num(m.group(2)))
        p2 = (num(m.group(3)), num(m.group(4)))
        return 'midpoint', dict(p1=p1, p2=p2)
    m = rx(r'\(([^)]*)\) is the midpoint of the segment joining \(([^)]*)\) and \(x, y\)', s)
    if m:
        mid, p1 = point('(' + m.group(1) + ')'), point('(' + m.group(2) + ')')
        return 'other_end', dict(mid=mid, p1=p1)
    m = rx(r'midpoint of the segment joining \(x, (\d+)\) and \(([^)]*)\) is \(([^)]*)\)', s)
    if m:
        p1y, p2, mid = num(m.group(1)), point('(' + m.group(2) + ')'), point('(' + m.group(3) + ')')
        return 'solve_midpoint_x', dict(p1=(None, p1y), p2=p2, mid=mid)
    m = rx(r'point that divides the segment joining ' + PT + r' and ' + PT + r' (?:internally )?in the ratio (\d+) : (\d+)', s)
    if m:
        p1 = (num(m.group(1)), num(m.group(2)))
        p2 = (num(m.group(3)), num(m.group(4)))
        return 'section', dict(p1=p1, p2=p2, m1=num(m.group(5)), m2=num(m.group(6)))
    m = rx(r'centroid of the triangle with vertices ' + PT + r', ' + PT + r' and ' + PT, s)
    if m:
        pts = [(num(m.group(1)), num(m.group(2))), (num(m.group(3)), num(m.group(4))),
               (num(m.group(5)), num(m.group(6)))]
        return 'centroid', dict(pts=pts)

    # ---- slope ------------------------------------------------------------
    m = rx(r'slope of the line (?:passing through|joining) ' + PT + r' and ' + PT, s)
    if m:
        p1 = (num(m.group(1)), num(m.group(2)))
        p2 = (num(m.group(3)), num(m.group(4)))
        return 'slope', dict(p1=p1, p2=p2)
    m = rx(r'slope of the line joining \((-?[\d.]+), (-?[\d.]+)\) and \((-?[\d.]+), (-?[\dky.]+)\) is (\d+), the value '
           r'of (k|y)', s)
    if m:
        x1, y1, x2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        slope = num(m.group(5))
        return 'solve_slope', dict(x1=x1, y1=y1, x2=x2, slope=slope, find=m.group(6))
    m = rx(r'slope of a line perpendicular to a line of slope (\d+(?:/\d+)?)', s)
    if m:
        return 'perpendicular_slope', dict(slope=num(m.group(1)))
    m = rx(r'slope of a line parallel to a line of slope (\d+(?:/\d+)?)', s)
    if m:
        return 'parallel_slope', dict(slope=num(m.group(1)))
    m = rx(r'slope of the line y = (-?\d+)x', s)
    if m:
        return 'line_slope_form', dict(slope=num(m.group(1)))
    m = rx(r'slope of the line (\d+)x \+ (\d+)?y = (\d+)', s)
    if m:
        a, b, c = num(m.group(1)), num(m.group(2) or 1), num(m.group(3))
        return 'line_slope_standard', dict(a=a, b=b, c=c)

    # ---- intercepts -------------------------------------------------------
    m = rx(r'x-intercept of the line (\d+)x \+ (\d+)y = (\d+)', s)
    if m:
        a, b, c = [num(m.group(i)) for i in (1, 2, 3)]
        return 'x_intercept', dict(a=a, b=b, c=c)
    m = rx(r'y-intercept of the line (\d+)x \+ (\d+)y = (\d+)', s)
    if m:
        a, b, c = [num(m.group(i)) for i in (1, 2, 3)]
        return 'y_intercept', dict(a=a, b=b, c=c)
    m = rx(r'x-intercept of the line y = (-?\d+)x ([-+] \d+)', s)
    if m:
        slope = num(m.group(1))
        const = num(m.group(2).replace('+ ', '').replace('- ', '-'))
        return 'x_intercept_form', dict(slope=slope, const=const)

    # ---- lines from a slope and a point ----------------------------------
    m = rx(r'equation of the line with slope (-?\d+) passing through \(0, (-?\d+)\)', s)
    if m:
        return 'line_from_slope_intercept', dict(slope=num(m.group(1)), c=num(m.group(2)))
    m = rx(r'equation of the line through \(0, 0\) with slope (-?\d+)', s)
    if m:
        return 'line_through_origin', dict(slope=num(m.group(1)))

    # ---- areas ------------------------------------------------------------
    m = rx(r'area of the right triangle cut off by the line x/(\d+) \+ y/(\d+) = 1', s)
    if m:
        return 'intercept_area', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'area of the triangle with vertices ' + PT + r', ' + PT + r' and ' + PT, s)
    if m:
        pts = [(num(m.group(1)), num(m.group(2))), (num(m.group(3)), num(m.group(4))),
               (num(m.group(5)), num(m.group(6)))]
        return 'triangle_area', dict(pts=pts)
    m = rx(r'points \(([^)]*)\), \(([^)]*)\) and \(0, y\) form a right triangle of area (\d+)', s)
    if m:
        p1, p2 = point('(' + m.group(1) + ')'), point('(' + m.group(2) + ')')
        return 'solve_area', dict(p1=p1, p2=p2, area=num(m.group(3)))

    # ---- collinearity -----------------------------------------------------
    m = rx(r'points \(([^)]*)\), \(([^)]*)\) and \((\d+), y\) are collinear', s)
    if m:
        p1, p2 = point('(' + m.group(1) + ')'), point('(' + m.group(2) + ')')
        return 'collinear', dict(p1=p1, p2=p2, x=num(m.group(3)))
    raise ValueError('unclassified stem')


def value_of(text):
    text = ' '.join(text.split()).replace('−', '-')
    if text in ('undefined', 'infinite'):
        return ('word', text)
    m = re.match(r'^\((.+), (.+)\)$', text)
    if m:
        return ('point', (num(m.group(1)), num(m.group(2))))
    text = text.replace(',', '')
    text = re.sub(r' sq units$', '', text)
    if re.match(r'^-?\d+(\.\d+)?$', text):
        return ('num', num(text))
    if re.match(r'^-?\d+/\d+$', text):
        return ('num', num(text))
    return ('word', text)


def evaluate(tag, x):
    """The value this row works out, as a number, a point or a word."""
    if tag == 'origin_distance':
        got = root(x['px'] ** 2 + x['py'] ** 2)
    if tag == 'pair_distance':
        got = root((x['p1'][0] - x['p2'][0]) ** 2 + (x['p1'][1] - x['p2'][1]) ** 2)
    if tag == 'midpoint':
        got = ((x['p1'][0] + x['p2'][0]) / 2, (x['p1'][1] + x['p2'][1]) / 2)
    if tag == 'other_end':
        got = (2 * x['mid'][0] - x['p1'][0], 2 * x['mid'][1] - x['p1'][1])
    if tag == 'section':
        m1, m2 = x['m1'], x['m2']
        got = ((m1 * x['p2'][0] + m2 * x['p1'][0]) / (m1 + m2), (m1 * x['p2'][1] + m2 * x['p1'][1]) / (m1 + m2))
    if tag == 'centroid':
        pts = x['pts']
        got = (sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3)
    if tag == 'slope':
        got = (x['p2'][1] - x['p1'][1]) / (x['p2'][0] - x['p1'][0])
    if tag == 'solve_slope':
        got = x['y1'] + x['slope'] * (x['x2'] - x['x1'])
    if tag == 'perpendicular_slope':
        got = -1 / x['slope']
    if tag == 'parallel_slope':
        got = x['slope']
    if tag == 'line_slope_form':
        got = x['slope']
    if tag == 'line_slope_standard':
        got = -x['a'] / x['b']
    if tag == 'x_intercept':
        got = x['c'] / x['a']
    if tag == 'y_intercept':
        got = x['c'] / x['b']
    if tag == 'x_intercept_form':
        got = -x['const'] / x['slope']
    if tag == 'intercept_area':
        got = x['a'] * x['b'] / 2
    if tag == 'triangle_area':
        (x1, y1), (x2, y2), (x3, y3) = x['pts']
        got = abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2
    if tag == 'solve_area':
        got = 2 * x['area'] / abs(x['p2'][0] - x['p1'][0])
    if tag == 'collinear':
        got = x['p2'][1] + (x['x'] - x['p2'][0]) * (x['p2'][1] - x['p1'][1]) / (x['p2'][0] - x['p1'][0])
    if tag == 'solve_distance':
        a, b, d = x['a'], x['b'], x['d']
        if a[0] is None:
            got = b[0] + root(d ** 2 - (b[1] - a[1]) ** 2)
        elif a[1] is None:
            got = b[1] + root(d ** 2 - (b[0] - a[0]) ** 2)
        elif b[0] is None:
            got = a[0] + root(d ** 2 - (b[1] - a[1]) ** 2)
        else:
            got = a[1] + root(d ** 2 - (b[0] - a[0]) ** 2)
    if tag == 'solve_midpoint_x':
        got = 2 * x['mid'][0] - x['p2'][0]
    if tag == 'axis_distance':
        got = abs(x['px'] if x['axis'] == 'y' else x['py'])
    if tag == 'axis_point_at_distance':
        return_value = ((x['d'], 0) if x['axis'] == 'x' else (0, x['d']))
        got = return_value
    if tag == 'abscissa':
        got = x['px']
    if tag == 'ordinate':
        got = x['py']
    if tag == 'quadrant':
        px, py = x['px'], x['py']
        got = {(1, 1): 'I', (-1, 1): 'II', (-1, -1): 'III', (1, -1): 'IV'}[(1 if px > 0 else -1, 1 if py > 0 else -1)]
    if tag == 'axis_point':
        got = 'x-axis' if x['py'] == 0 else 'y-axis'
    if tag == 'symbolic_origin_distance':
        got = '√(a² + b²)'
    if tag == 'symbolic_pair_distance':
        got = '√(a² + b²)'
    if tag == 'origin_point':
        got = (0, 0)
    if tag == 'horizontal_slope':
        got = 0
    if tag == 'vertical_slope':
        got = 'undefined'
    if tag == 'x_axis_relation':
        got = 'y = 0'
    if tag == 'y_axis_line':
        got = 'x = 0'
    if tag == 'line_from_slope_intercept':
        got = f"y = {x['slope']}x + {x['c']}"
    if tag == 'line_through_origin':
        got = f"y = {x['slope']}x"

    return got


def main():
    qs = json.load(open('/tmp/b1279.json' if os.path.exists('/tmp/b1279.json') else P, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem, key = q['q']['en'], q['options'][q['correct']]['en']
        try:
            tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        got = evaluate(tag, x)
        want = value_of(key)
        if got is None:
            bad.append((i, 'no computation', key, tag))
        elif isinstance(got, tuple) and want[0] == 'point':
            if tuple(got) != tuple(want[1]):
                bad.append((i, got, key, tag))
        elif isinstance(got, str):
            norm = lambda t: re.sub(r'([-+])1x', r'\1x', str(t).replace(' ', '').replace('−', '-').replace('the', ''))
            if norm(got) != norm(want[1]):
                bad.append((i, got, key, tag))
        else:
            if want[0] != 'num' or abs(Fraction(got) - want[1]) > Fraction(1, 100):
                bad.append((i, got, key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()
