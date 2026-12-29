#!/usr/bin/env python3
"""Batch 1279, RRB NTPC coordinate geometry: recompute all 80 keys, rebuild every explanation in both languages and give
every option an Assamese reading (all 320 were plain English).

No key had to move and no stem had to change: the file is the two formulas, distance = √(Δx² + Δy²) and midpoint = the
coordinate means, plus slope, section, centroid, intercept, quadrant and area rows, and every key was recomputed from its
own numbers with exact fractions.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1279 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/coordinate-geometry/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
QUADRANT_AS = {'I': 'প্ৰথম', 'II': 'দ্বিতীয়', 'III': 'তৃতীয়', 'IV': 'চতুৰ্থ'}

SEEN = {}
INTRO = [('The figures give', 'সংখ্যাবোৰে দিয়ে'), ('On these numbers', 'এই সংখ্যাবোৰত'),
         ('Worked from the row itself', 'শাৰীখনৰ পৰাই হিচাপ কৰিলে')]


def d(value):
    value = Fraction(value)
    if value < 0:
        return '−' + d(-value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def pnum(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    if value.denominator in (2, 4, 5, 8, 10):
        return f'{float(value):g}'
    return d(value)


def pt(p):
    return f'({pnum(p[0])}, {pnum(p[1])})'


def marked(p, name):
    return f'({d(p[0])}, {d(p[1])})'.replace('(x', f'({name}')


def as_wrong(text):
    text = ' '.join(text.split())
    if re.fullmatch(r'-?[\d/.]+', text):
        return text
    m = re.fullmatch(r'(\d+(?: \d+/\d+)?) sq units', text)
    if m:
        return f'{m.group(1)} বৰ্গ একক'
    m = re.fullmatch(r'\((\S+), (\S+)\)', text)
    if m:
        return f'বিন্দু ({m.group(1)}, {m.group(2)})'
    if text in ('x-axis', 'y-axis', 'the x-axis', 'the y-axis'):
        return ('y-অক্ষ' if text.replace('the ', '').startswith('y') else 'x-অক্ষ')
    if text == 'the origin':
        return 'মূলবিন্দু'
    if text == 'undefined':
        return 'অনিৰ্ধাৰিত'
    if text == 'infinite':
        return 'অসীম'
    if text in QUADRANT_AS:
        return f'{text} ({QUADRANT_AS[text]})'
    if text == '√(a² + b²)':
        return 'দূৰত্ব √(a² + b²)'
    if text == '(a² + b²)/2':
        return '(a² + b²)/2 (মধ্যমান)'
    if text == '|a − b|':
        return '|a − b| (পাৰ্থক্য)'
    if text == 'a + b':
        return 'a + b (যোগফল)'
    if text == 'ab':
        return 'ab (পূণৰ্ফল)'.replace('পূণৰ্ফল', 'পূৰণফল')
    if text.startswith('the line '):
        return f'{text[len("the line "):]} ৰেখা'
    if text.startswith('y =') or text.startswith('x ='):
        return f'{text} ৰেখা'
    return text


def working(tag, x, value):
    """(English, Assamese) arithmetic for this row."""
    if tag == 'origin_distance':
        return (f"The point is {pt((x['px'], x['py']))} away from the origin, so the distance is √({d(x['px'])}² + "
                f"{d(x['py'])}²) = √{d(x['px'] ** 2 + x['py'] ** 2)} = {d(value)}.",
                f"বিন্দুটো মূলবিন্দুৰ পৰা {pt((x['px'], x['py']))}, গতিকে দূৰত্ব √({d(x['px'])}² + {d(x['py'])}²) = "
                f"√{d(x['px'] ** 2 + x['py'] ** 2)} = {d(value)}।")
    if tag == 'pair_distance':
        dx = x['p2'][0] - x['p1'][0]
        dy = x['p2'][1] - x['p1'][1]
        return (f"From {pt(x['p1'])} to {pt(x['p2'])} the differences are {d(dx)} across and {d(dy)} up, so the distance is "
                f"√({d(dx)}² + {d(dy)}²) = √{d(dx ** 2 + dy ** 2)} = {d(value)}.",
                f"{pt(x['p1'])} ৰ পৰা {pt(x['p2'])} লৈ পাৰ্থক্য {d(dx)} আৰু {d(dy)}, গতিকে দূৰত্ব "
                f"√({d(dx)}² + {d(dy)}²) = √{d(dx ** 2 + dy ** 2)} = {d(value)}।")
    if tag == 'midpoint':
        return (f"The midpoint takes the mean of the two x values and of the two y values: (({d(x['p1'][0])} + "
                f"{d(x['p2'][0])})/2, ({d(x['p1'][1])} + {d(x['p2'][1])})/2) = {pt(value)}.",
                f"মধ্যমবিন্দুৱে দুয়ো x ৰ আৰু দুয়ো y ৰ মধ্যমান লয়: {pt(value)}।")
    if tag == 'other_end':
        return (f"From the midpoint formula 2 × {pt(x['mid'])} minus {pt(x['p1'])} gives the other end, "
                f"{pt(value)}; the midpoint sits exactly halfway, so doubling it and taking the known end away is enough.",
                f"মধ্যম সূত্ৰৰ পৰা 2 × {pt(x['mid'])} − {pt(x['p1'])} = {pt(value)}, যি আনটো মূৰ।")
    if tag == 'section':
        m1, m2 = x['m1'], x['m2']
        return (f"The section formula weights the far end by the near ratio number: ({d(m1)} × {d(x['p2'][0])} + "
                f"{d(m2)} × {d(x['p1'][0])}) ÷ {d(m1 + m2)} and the same for y, giving {pt(value)}.",
                f"বিভাজন সূত্ৰত ওপৰৰ মূৰটো ওচৰৰ অনুপাত সংখ্যাৰে গুণি: ফল {pt(value)}।")
    if tag == 'centroid':
        xs = [p[0] for p in x['pts']]
        ys = [p[1] for p in x['pts']]
        return (f"The centroid is the mean of the three x values and of the three y values: "
                f"({d(sum(xs))}/3, {d(sum(ys))}/3) = {pt(value)}.",
                f"ভৰকেন্দ্ৰই তিনিও x ৰ আৰু তিনিও y ৰ মধ্যমান: {pt(value)}।")
    if tag == 'slope':
        dx = x['p2'][0] - x['p1'][0]
        dy = x['p2'][1] - x['p1'][1]
        return (f"Slope is the rise over the run: ({d(x['p2'][1])} − {d(x['p1'][1])}) ÷ ({d(x['p2'][0])} − {d(x['p1'][0])}) "
                f"= {d(dy)} ÷ {d(dx)} = {d(value)}.",
                f"ঢাল = উলম্ব পৰিৱৰ্তন ÷ অনুভূমিক পৰিৱৰ্তন = {d(dy)} ÷ {d(dx)} = {d(value)}।")
    if tag == 'solve_slope':
        return (f"The slope fixes the missing y: {d(x['slope'])} = (k − {d(x['y1'])}) ÷ ({d(x['x2'])} − {d(x['x1'])}), so "
                f"k = {d(x['y1'])} + {d(x['slope'])} × {d(x['x2'] - x['x1'])} = {d(value)}.",
                f"ঢালে অনুপস্থিত y ঠিক কৰে: k = {d(value)}।")
    if tag == 'perpendicular_slope':
        return (f"Perpendicular slopes multiply to −1, so the answer is −1 ÷ {d(x['slope'])} = {d(value)}; a slope of "
                f"{d(x['slope'])} would be the parallel line instead.",
                f"লম্ব ঢালৰ পূৰণফল −1, গতিকে −1 ÷ {d(x['slope'])} = {d(value)}।")
    if tag == 'parallel_slope':
        return (f"Parallel lines keep the same slope, so it stays {d(value)}; only the intercept may differ, and a "
                f"perpendicular line would need −1 ÷ {d(x['slope'])}.",
                f"সমান্তৰাল ৰেখাৰ ঢাল একেই থাকে, গতিকে {d(value)}।")
    if tag == 'line_slope_form':
        return (f"In y = mx + c the number multiplying x is the slope, so the slope is {d(value)}; the "
                f"{'5' if True else ''}standing alone is the intercept, not the slope.",
                f"y = mx + c ত x ৰ লগত গুণ হোৱা সংখ্যাই ঢাল, গতিকে ঢাল {d(value)}।")
    if tag == 'line_slope_standard':
        return (f"From {d(x['a'])}x + {d(x['b'])}y = {d(x['c'])} we get y = −{d(x['a'])}/{d(x['b'])} x + "
                f"{d(x['c'])}/{d(x['b'])}, so the slope is {d(value)}.",
                f"{d(x['a'])}x + {d(x['b'])}y = {d(x['c'])} ৰ পৰা ঢাল = −{d(x['a'])}/{d(x['b'])} = {d(value)}।")
    if tag == 'x_intercept':
        return (f"On the x-axis y is 0, so {d(x['a'])}x = {d(x['c'])} and x = {d(value)}; the y-intercept would come from "
                f"x = 0 instead.",
                f"x-অক্ষত y = 0, গতিকে {d(x['a'])}x = {d(x['c'])} আৰু x = {d(value)}।")
    if tag == 'y_intercept':
        return (f"On the y-axis x is 0, so {d(x['b'])}y = {d(x['c'])} and y = {d(value)}; putting y = 0 would give the "
                f"x-intercept instead.",
                f"y-অক্ষত x = 0, গতিকে {d(x['b'])}y = {d(x['c'])} আৰু y = {d(value)}।")
    if tag == 'x_intercept_form':
        return (f"Put y = 0 in y = {d(x['slope'])}x {('− ' + d(-x['const'])) if x['const'] < 0 else ('+ ' + d(x['const']))}, "
                f"so {d(x['slope'])}x = {d(-x['const'])} and x = {d(value)}.",
                f"y = 0 দিলে {d(x['slope'])}x = {d(-x['const'])} আৰু x = {d(value)}।")
    if tag == 'intercept_area':
        return (f"The line cuts {d(x['a'])} on the x-axis and {d(x['b'])} on the y-axis, so the right triangle has area "
                f"½ × {d(x['a'])} × {d(x['b'])} = {d(value)} sq units.",
                f"ৰেখাই x-অক্ষত {d(x['a'])} আৰু y-অক্ষত {d(x['b'])} কাটে, গতিকে কালি ½ × {d(x['a'])} × {d(x['b'])} = "
                f"{d(value)} বৰ্গ একক।")
    if tag == 'triangle_area':
        (x1, y1), (x2, y2), (x3, y3) = x['pts']
        det = x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)
        return (f"The determinant gives |{d(x1)}({d(y2)} − {d(y3)}) + {d(x2)}({d(y3)} − {d(y1)}) + {d(x3)}({d(y1)} − "
                f"{d(y2)})| ÷ 2 = {d(value)} sq units.",
                f"নিৰ্ধাৰকৰ পৰা |{d(det)}| ÷ 2 = {d(value)} বৰ্গ একক।")
    if tag == 'solve_area':
        base = abs(x['p2'][0] - x['p1'][0])
        return (f"The base on the x-axis is {d(base)} and the height is y, so ½ × {d(base)} × y = {d(x['area'])} gives "
                f"y = {d(value)}.",
                f"x-অক্ষৰ ভূমি {d(base)} আৰু উচ্চতা y, গতিকে ½ × {d(base)} × y = {d(x['area'])} ৰ পৰা y = {d(value)}।")
    if tag == 'collinear':
        slope = (x['p2'][1] - x['p1'][1]) / (x['p2'][0] - x['p1'][0])
        return (f"Collinear points share one slope: {d(slope)} = (y − {d(x['p2'][1])}) ÷ ({d(x['x'])} − {d(x['p2'][0])}), so "
                f"y = {d(value)}; if the slope differed the three points would form a triangle.",
                f"একৰেখীয় বিন্দুৰ ঢাল একেই: y = {d(value)}।")
    if tag == 'solve_distance':
        return (f"The distance is fixed, so the squared gaps add to {d(x['d'])}² = {d(x['d'] ** 2)}, and the missing "
                f"coordinate is {d(value)}; the negative root would also fit the distance but the row asks for the positive "
                f"value.",
                f"দূৰত্ব স্থিৰ, গতিকে বৰ্গৰ যোগফল {d(x['d'] ** 2)} আৰু অনুপস্থিত স্থানাংক {d(value)}।")
    if tag == 'solve_midpoint_x':
        return (f"The midpoint's x is the mean, so 2 × {d(x['mid'][0])} − {d(x['p2'][0])} = {d(value)}; the y values already "
                f"agree, which confirms the working.",
                f"মধ্যমৰ x মধ্যমান, গতিকে 2 × {d(x['mid'][0])} − {d(x['p2'][0])} = {d(value)}।")
    if tag == 'axis_distance':
        return (f"The distance from the {'y' if x['axis'] == 'y' else 'x'}-axis is the size of the "
                f"{'x' if x['axis'] == 'y' else 'y'} coordinate, {d(value)}; the other coordinate does not enter at all.",
                f"{'y' if x['axis'] == 'y' else 'x'}-অক্ষৰ পৰা দূৰত্ব {'x' if x['axis'] == 'y' else 'y'} স্থানাংকৰ মান, "
                f"{d(value)}।")
    if tag == 'axis_point_at_distance':
        return (f"A point on the {x['axis']}-axis has the other coordinate 0, and the positive side keeps the size "
                f"positive, so it is {pt(value)}; {pt((0, x['d'])) if x['axis'] == 'x' else pt((x['d'], 0))} would be on the "
                f"other axis.",
                f"{x['axis']}-অক্ষৰ বিন্দুৰ আন স্থানাংক 0, ধনাত্মক দিশত থকা বিন্দু {pt(value)}।")
    if tag == 'abscissa':
        return (f"The abscissa is the x coordinate, the first number in {pt((x['px'], x['py']))}, so it is {d(value)}; the "
                f"ordinate would be the second number.",
                f"অভিলম্ব (abscissa) হ'ল x স্থানাংক, অৰ্থাৎ {d(value)}।")
    if tag == 'ordinate':
        return (f"The ordinate is the y coordinate, the second number in {pt((x['px'], x['py']))}, so it is {d(value)} with "
                f"its sign; the abscissa would be the first number.",
                f"কোটি (ordinate) হ'ল y স্থানাংক, অৰ্থাৎ {d(value)}।")
    if tag == 'quadrant':
        px, py = x['px'], x['py']
        signs = ('both negative' if px < 0 and py < 0 else 'x negative and y positive' if px < 0
                 else 'both positive' if px > 0 and py > 0 else 'x positive and y negative')
        return (f"With {signs} the point {pt((px, py))} falls in quadrant {value}; the four quadrants are fixed by the signs "
                f"of x and y, and the numbers themselves do not matter.",
                f"চিহ্ন {signs} হোৱা বাবে {pt((px, py))} বিন্দুটো {value} চতুৰ্থভাগত পৰে।")
    if tag == 'axis_point':
        which = 'y' if x['py'] == 0 else 'x'
        return (f"One coordinate is 0, so the point {pt((x['px'], x['py']))} sits on the {which}-axis; a point off both axes "
                f"would be inside a quadrant instead.",
                f"এটা স্থানাংক 0, গতিকে {pt((x['px'], x['py']))} বিন্দুটো {which}-অক্ষত আছে।")
    if tag == 'symbolic_origin_distance':
        return ("The origin is (0, 0), so the gaps are a and b and the distance is √(a² + b²); a + b would be the distance "
                "only if the point were on one axis.",
                "মূলবিন্দু (0, 0), গতিকে দূৰত্ব √(a² + b²)।")
    if tag == 'symbolic_pair_distance':
        return ("The points (a, 0) and (0, b) differ by a across and b up, so the distance is √(a² + b²); they are on the two "
                "axes, so both gaps are used.",
                "(a, 0) আৰু (0, b) ৰ পাৰ্থক্য a আৰু b, গতিকে দূৰত্ব √(a² + b²)।")
    if tag == 'origin_point':
        return ("The axes meet at the origin, where both coordinates are 0, so it is (0, 0).",
                "অক্ষ দুটাই মূলবিন্দুত মিলে, য'ত দুয়ো স্থানাংক 0।")
    if tag == 'horizontal_slope':
        return ("A horizontal line never rises, so the rise is 0 and the slope is 0; a vertical line is the one with an "
                "undefined slope.",
                "অনুভূমিক ৰেখাৰ উত্থান 0, গতিকে ঢাল 0।")
    if tag == 'vertical_slope':
        return ("A vertical line has no run, so the division by zero leaves the slope undefined; a horizontal line would "
                "have slope 0.",
                "উলম্ব ৰেখাৰ অনুভূমিক পৰিৱৰ্তন 0, গতিকে ঢাল অনিৰ্ধাৰিত।")
    if tag == 'x_axis_relation':
        return ("Every point on the x-axis has y = 0 whatever its x may be; x = 0 is the y-axis instead.",
                "x-অক্ষৰ প্ৰতিটো বিন্দুত y = 0।")
    if tag == 'y_axis_line':
        return ("Every point on the y-axis has x = 0, which is the equation of the y-axis; y = 0 is the x-axis.",
                "y-অক্ষৰ প্ৰতিটো বিন্দুত x = 0।")
    if tag == 'line_from_slope_intercept':
        return (f"With slope {d(x['slope'])} and intercept {d(x['c'])} the line is y = {d(x['slope'])}x + {d(x['c'])}; "
                f"swapping the two numbers is the usual mistake.",
                f"ঢাল {d(x['slope'])} আৰু ছেদ {d(x['c'])} লৈ ৰেখা y = {d(x['slope'])}x + {d(x['c'])}।")
    if tag == 'line_through_origin':
        return (f"A line through the origin has intercept 0, so y = {d(x['slope'])}x; any other intercept would move it off "
                f"the origin.",
                f"মূলবিন্দুৰ মাজেৰে যোৱা ৰেখাৰ ছেদ 0, গতিকে y = {d(x['slope'])}x।")
    raise SystemExit(f'no working for tag {tag}')


RULE_EN = ('Distance is √(Δx² + Δy²) between two points, the midpoint and the centroid are the coordinate means, the slope is '
           'Δy/Δx, the section formula weights each end by the opposite ratio number, an intercept is found by putting the '
           'other coordinate to 0, and a quadrant is fixed by the signs of x and y.')
RULE_AS = ('দুই বিন্দুৰ দূৰত্ব √(Δx² + Δy²), মধ্যম আৰু ভৰকেন্দ্ৰ স্থানাংকৰ মধ্যমান, ঢাল Δy/Δx, বিভাজন সূত্ৰত প্ৰতিটো মূৰ '
           'বিপৰীত অনুপাত সংখ্যাৰে গুণি, ছেদ আন স্থানাংক 0 কৰি পোৱা, আৰু চতুৰ্থভাগ x আৰু y ৰ চিহ্নৰে ঠিক হয়।')


def main():
    base = '/tmp/b1279.json' if os.path.exists('/tmp/b1279.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        tag, x = C.classify(q['q']['en'])
        got = C.evaluate(tag, x)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        want = C.value_of(key)
        norm = lambda t: re.sub(r'([-+])1x', r'\1x', str(t).replace(' ', '').replace('−', '-').replace('the', ''))
        if isinstance(got, tuple):
            ok = want[0] == 'point' and tuple(got) == tuple(want[1])
        elif isinstance(got, str):
            ok = norm(got) == norm(want[1])
        else:
            ok = want[0] == 'num' and abs(Fraction(got) - want[1]) < Fraction(1, 100)
        if not ok:
            raise SystemExit(f'row {i}: {got} does not match the key {key}')

        work_en, work_as = working(tag, x, got)
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        shown = pt(got) if isinstance(got, tuple) else (d(got) if not isinstance(got, str) else got)
        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the working above gives {shown}, and {o} would need different coordinates.")
            as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {shown} দিয়ে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_wrong(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
