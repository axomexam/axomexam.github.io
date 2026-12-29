#!/usr/bin/env python3
"""Batch 1281, RRB NTPC geometry: recompute all 80 keys, rebuild every explanation in both languages and give every option
an Assamese reading (all 320 were plain English).

No key had to move and no stem needed repair. Each row is the standard plane-geometry formula — the angle sums, the regular
polygon interior and exterior angles, Pythagoras, the area forms of the triangle, rectangle, square, parallelogram, trapezium,
rhombus and circle, the diagonals n(n-3)/2, the triangle inequality, the angle ratios, and the cube and cuboid volume and
surface area — recomputed with exact fractions and the square roots kept as √ symbols.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1281 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/geometry/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
AS_TEXT = {
    'the sum of the two interior opposite angles': 'দুয়ো অন্তঃবিপৰীত কোণৰ যোগফল',
    'the difference of the two interior opposite angles': 'দুয়ো অন্তঃবিপৰীত কোণৰ পাৰ্থক্য',
    'half the sum of the interior angles': 'অন্তঃকোণবোৰৰ যোগফলৰ আধা',
    'the third interior angle': 'তৃতীয় অন্তঃকোণ',
    'supplementary': 'পৰিপূৰক',
    'complementary': 'সমপূৰক',
    'equal': 'সমান',
    'unequal': 'অসমান',
    'obtuse': 'স্থূলকোণ',
    'right angles': 'সমকোণ',
    'parallel': 'সমান্তৰাল',
    'perpendicular': 'লম্ব',
    'equal and bisect each other': 'সমান আৰু পৰস্পৰক দ্বিখণ্ডিত কৰে',
    'equal and perpendicular': 'সমান আৰু লম্ব',
    'perpendicular bisectors of each other': 'পৰস্পৰৰ লম্ব দ্বিখণ্ডক',
    'depends on the number of sides': 'বাহুৰ সংখ্যাৰ ওপৰত নিৰ্ভৰ কৰে',
    'unchanged': 'অপৰিৱৰ্তিত',
    'equilateral': 'সমবাহু',
    'isosceles': 'সমদ্বিবাহু',
    'right-angled': 'সমকোণী',
    'acute-angled': 'সূক্ষ্মকোণী',
    'obtuse-angled': 'স্থূলকোণী',
}
UNITS = {'cm²': 'বৰ্গ ছে.মি.', 'cm³': 'ঘন ছে.মি.', 'cm': 'ছে.মি.', '°': 'ডিগ্ৰী'}


def n(value):
    value = Fraction(value)
    if value < 0:
        return '−' + n(-value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def as_option(text):
    text = ' '.join(text.split())
    if re.fullmatch(r'\d+', text):
        return text
    if text in AS_TEXT:
        return AS_TEXT[text]
    m = re.fullmatch(r'(\d+) times', text)
    if m:
        return f'{m.group(1)} গুণ'
    m = re.fullmatch(r'(between|greater than|less than) (\d+) cm(?: and (\d+) cm)?', text)
    if m:
        if m.group(1) == 'between':
            return f'{m.group(2)} ছে.মি. আৰু {m.group(3)} ছে.মি. ৰ মাজত'
        return f'{m.group(2)} ছে.মি. তকৈ ' + ('বেছি' if m.group(1) == 'greater than' else 'কম')
    m = re.fullmatch(r'exactly (\d+) cm', text)
    if m:
        return f'ঠিক {m.group(1)} ছে.মি.'
    m = re.fullmatch(r'(\d+(?:\.\d+)?)?(√\d+)? ?(cm²|cm³|cm|°)', text)
    if m:
        return f'{m.group(1) or ""}{m.group(2) or ""} {UNITS[m.group(3)]}'
    return text


def working(tag, x, value):
    """(English, Assamese) working for this row, following the row's own numbers."""
    if tag == 'triangle_sum':
        return ('The three angles of any triangle add to two right angles, that is 180°, whatever the shape of the triangle; '
                'a quadrilateral would reach 360°.',
                'যিকোনো ত্ৰিভুজৰ তিনিওটা কোণৰ যোগফল দুটা সমকোণ, অৰ্থাৎ 180°, ত্ৰিভুজৰ আকৃতি যিয়েই নহওক।')
    if tag == 'equilateral_angle':
        return ('All three angles of an equilateral triangle are equal and their sum is 180°, so each is 180° ÷ 3 = 60°; an '
                'isosceles triangle with only two equal angles does not give 60° for all three.',
                'সমবাহু ত্ৰিভুজৰ তিনিওটা কোণ সমান আৰু যোগফল 180°, গতিকে প্ৰতিটো 180° ÷ 3 = 60°।')
    if tag == 'third_angle':
        return (f"The three angles add to 180°, so the third is 180° − {n(x['a'])}° − {n(x['b'])}° = {n(value)}°; the given "
                f"two are subtracted from the total, not added.",
                f"তিনিওটা কোণৰ যোগফল 180°, গতিকে তৃতীয়টো 180° − {n(x['a'])}° − {n(x['b'])}° = {n(value)}°।")
    if tag == 'exterior_rule':
        return ('An exterior angle of a triangle is the angle between one side produced and the next side, and it equals the '
                'sum of the two interior angles facing it; the difference, or half the angle sum, would be too small.',
                'ত্ৰিভুজৰ বাহিৰ কোণ সন্নিহিত নহয় এনে দুয়ো অন্তঃকোণৰ যোগফলৰ সমান।')
    if tag == 'acute_pair':
        return ('The right angle already takes 90°, so the two acute angles share the other 90° and are complementary; '
                'supplementary angles would add to 180° and leave nothing for the right angle.',
                'সমকোণে 90° লৈ লয়, গতিকে দুয়ো সূক্ষ্মকোণে বাকী 90° ভগাই লয়, অৰ্থাৎ তেওঁলোক সমপূৰক।')
    if tag == 'hypotenuse':
        total = x['a'] ** 2 + x['b'] ** 2
        return (f"By Pythagoras the hypotenuse is √({n(x['a'])}² + {n(x['b'])}²) = √{n(total)} = {n(value[0])} cm; adding "
                f"the two legs instead would give {n(x['a'] + x['b'])} cm, which is longer than the hypotenuse can be.",
                f"পাইথাগোৰাছৰ সূত্ৰে অতিভুজ √({n(x['a'])}² + {n(x['b'])}²) = √{n(total)} = {n(value[0])} ছে.মি.।")
    if tag == 'triangle_area':
        return (f"Area = ½ × base × height = ½ × {n(x['b'])} × {n(x['h'])} = {n(value)} cm²; forgetting the half gives "
                f"{n(x['b'] * x['h'])} cm², the area of the rectangle round the triangle.",
                f"কালি = ½ × ভূমি × উচ্চতা = ½ × {n(x['b'])} × {n(x['h'])} = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'equilateral_area':
        return (f"Area = (√3/4)a² = (√3/4) × {n(x['a'])}² = {n(value[0])}√3 cm²; using a² without the √3/4 factor would "
                f"give the square on the side, not the triangle.",
                f"কালি = (√3/4)a² = (√3/4) × {n(x['a'])}² = {n(value[0])}√3 বৰ্গ ছে.মি.।")
    if tag == 'quad_sum':
        return ('A quadrilateral splits into two triangles, and each triangle carries 180°, so the four angles add to '
                '2 × 180° = 360°; 180° is the triangle total.',
                'চতুৰ্ভুজ দুটা ত্ৰিভুজত ভাগ হয়, প্ৰতিটোত 180°, গতিকে চাৰিওটা কোণৰ যোগফল 360°।')
    if tag == 'interior_angle':
        return (f"The angle sum of an n-sided polygon is (n − 2) × 180°, so each interior angle of a regular one is "
                f"({n(x['n'])} − 2) × 180° ÷ {n(x['n'])} = {n(value)}°; dividing by n is what makes it the single angle.",
                f"n বাহুৰ বহুভুজৰ কোণৰ যোগফল (n − 2) × 180°, গতিকে প্ৰতিটো অন্তঃকোণ {n(value)}°।")
    if tag == 'exterior_angle':
        return (f"The exterior angles of any polygon add to 360°, so a regular {n(x['n'])}-gon has 360° ÷ {n(x['n'])} = "
                f"{n(value)}° at each corner; the interior angle would be 180° minus this.",
                f"বহুভুজৰ বাহিৰ কোণবোৰৰ যোগফল 360°, গতিকে 360° ÷ {n(x['n'])} = {n(value)}°।")
    if tag == 'sides_from_exterior':
        return (f"The exterior angles add to 360°, so the number of sides is 360 ÷ {n(x['angle'])} = {n(value)}; a larger "
                f"exterior angle would mean fewer sides.",
                f"বাহিৰ কোণৰ যোগফল 360°, গতিকে বাহুৰ সংখ্যা 360 ÷ {n(x['angle'])} = {n(value)}।")
    if tag == 'sides_from_interior':
        return (f"Each exterior angle is 180° − {n(x['angle'])}° = {n(180 - x['angle'])}°, and the sides number "
                f"360 ÷ {n(180 - x['angle'])} = {n(value)}; the interior angle itself is not divided into 360.",
                f"প্ৰতিটো বাহিৰ কোণ 180° − {n(x['angle'])}° = {n(180 - x['angle'])}°, গতিকে বাহু = {n(value)}।")
    if tag == 'rectangle_perimeter':
        return (f"Perimeter = 2(l + b) = 2 × ({n(x['l'])} + {n(x['b'])}) = {n(value)} cm; l × b = {n(x['l'] * x['b'])} cm² "
                f"would be the area, not the boundary.",
                f"পৰিসীমা = 2(l + b) = 2 × ({n(x['l'])} + {n(x['b'])}) = {n(value)} ছে.মি.।")
    if tag == 'rectangle_area':
        return (f"Area = length × breadth = {n(x['l'])} × {n(x['b'])} = {n(value)} cm²; the perimeter would be "
                f"{n(2 * (x['l'] + x['b']))} cm.",
                f"কালি = দীঘ × প্ৰস্থ = {n(x['l'])} × {n(x['b'])} = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'rectangle_diagonal':
        total = x['a'] ** 2 + x['b'] ** 2
        return (f"The diagonal is the hypotenuse of the right triangle on the two sides: √({n(x['a'])}² + {n(x['b'])}²) = "
                f"√{n(total)} = {n(value[0])} cm.",
                f"কৰ্ণ = √({n(x['a'])}² + {n(x['b'])}²) = √{n(total)} = {n(value[0])} ছে.মি.।")
    if tag == 'square_perimeter':
        return (f"Perimeter = 4 × side = 4 × {n(x['a'])} = {n(value)} cm; side² = {n(x['a'] ** 2)} cm² is the area.",
                f"পৰিসীমা = 4 × বাহু = 4 × {n(x['a'])} = {n(value)} ছে.মি.।")
    if tag == 'square_area':
        return (f"Area = side² = {n(x['a'])}² = {n(value)} cm²; 4 × side = {n(4 * x['a'])} cm is the perimeter.",
                f"কালি = বাহু² = {n(x['a'])}² = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'square_diagonal':
        return (f"The diagonal of a square is a√2 = {n(x['a'])}√2 cm, from √(a² + a²); using 2a would treat the diagonal as "
                f"twice the side, which it is not.",
                f"বৰ্গৰ কৰ্ণ = a√2 = {n(x['a'])}√2 ছে.মি.।")
    if tag == 'square_area_from_perimeter':
        return (f"The side is {n(x['p'])} ÷ 4 = {n(x['p'] / 4)} cm, so the area is {n(x['p'] / 4)}² = {n(value)} cm²; the "
                f"perimeter itself is a length, not an area.",
                f"বাহু = {n(x['p'])} ÷ 4 = {n(x['p'] / 4)} ছে.মি., গতিকে কালি {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'circumference':
        return (f"Circumference = 2πr = 2 × 22/7 × {n(x['r'])} = {n(value)} cm; πr² = {n(C.PI * x['r'] ** 2)} cm² would be "
                f"the area.",
                f"পৰিধি = 2πr = 2 × 22/7 × {n(x['r'])} = {n(value)} ছে.মি.।")
    if tag == 'circle_area':
        return (f"Area = πr² = 22/7 × {n(x['r'])}² = {n(value)} cm²; the circumference 2πr would be a length in cm, not an "
                f"area in cm².",
                f"কালি = πr² = 22/7 × {n(x['r'])}² = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'area_scale':
        return (f"Area goes with the square of the radius, so multiplying the radius by {n(x['k'])} multiplies the area by "
                f"{n(x['k'])}² = {n(x['k'] ** 2)} times; the circumference would only grow {n(x['k'])} times.",
                f"কালি ব্যাসাৰ্ধৰ বৰ্গৰ লগত বাঢ়ে, গতিকে ব্যাসাৰ্ধ {n(x['k'])} গুণ হ'লে কালি {n(x['k'] ** 2)} গুণ হয়।")
    if tag == 'parallelogram_area':
        return (f"Area = base × height = {n(x['b'])} × {n(x['h'])} = {n(value)} cm²; the height is measured across, not "
                f"along the slanting side.",
                f"কালি = ভূমি × উচ্চতা = {n(x['b'])} × {n(x['h'])} = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'trapezium_area':
        return (f"Area = ½ × (sum of the parallel sides) × height = ½ × ({n(x['a'])} + {n(x['b'])}) × {n(x['h'])} = "
                f"{n(value)} cm²; the half is what separates a trapezium from a parallelogram.",
                f"কালি = ½ × (সমান্তৰাল বাহুৰ যোগফল) × উচ্চতা = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'rhombus_area':
        return (f"Area = ½ × d₁ × d₂ = ½ × {n(x['d1'])} × {n(x['d2'])} = {n(value)} cm²; the product of the diagonals alone "
                f"would be twice the area.",
                f"কালি = ½ × d₁ × d₂ = ½ × {n(x['d1'])} × {n(x['d2'])} = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'fourth_angle':
        return (f"The four angles of a quadrilateral add to 360°, so the fourth is 360° − {n(x['a'])}° − {n(x['b'])}° − "
                f"{n(x['c'])}° = {n(value)}°.",
                f"চতুৰ্ভুজৰ চাৰিওটা কোণৰ যোগফল 360°, গতিকে চতুৰ্থটো {n(value)}°।")
    if tag == 'opposite_angles':
        return ('A parallelogram has two pairs of opposite angles, and each pair is equal because the sides are parallel; '
                'adjacent angles, not opposite ones, are supplementary.',
                'সমান্তৰাল বাহুৰ বাবে সমান্তৰিকৰ বিপৰীত কোণবোৰ সমান।')
    if tag == 'adjacent_angles':
        return ('Neighbouring angles of a parallelogram lie between the same pair of parallel lines, so they add to 180° and '
                'are supplementary; opposite angles are the equal ones.',
                'সমান্তৰিকৰ সন্নিহিত কোণবোৰৰ যোগফল 180°, গতিকে পৰিপূৰক।')
    if tag == 'rectangle_angle':
        return ('A rectangle is defined by four right angles, so each angle is 90°; the equal diagonals are a consequence of '
                'this, not the cause.',
                'আয়তৰ চাৰিওটা কোণ সমকোণ, গতিকে প্ৰতিটো 90°।')
    if tag == 'rectangle_diagonals':
        return ('In a rectangle the two diagonals are equal and each bisects the other, because the opposite sides are equal; '
                'they are perpendicular only in a rhombus.',
                'আয়তৰ কৰ্ণ দুটা সমান আৰু পৰস্পৰক দ্বিখণ্ডিত কৰে।')
    if tag == 'rhombus_diagonals':
        return ('The diagonals of a rhombus cut each other at right angles and halve each other, though they are equal only '
                'when the rhombus is a square.',
                'ৰম্বাছৰ কৰ্ণ দুটাই পৰস্পৰক সমকোণত দ্বিখণ্ডিত কৰে।')
    if tag == 'exterior_sum':
        return ('Walking once round any polygon turns through one full revolution, so the exterior angles add to 360° '
                'whatever the number of sides; the interior sum does depend on the sides.',
                'যিকোনো বহুভুজৰ বাহিৰ কোণবোৰৰ যোগফল 360°, বাহুৰ সংখ্যা যিয়েই নহওক।')
    if tag == 'diagonals':
        return (f"A polygon with n sides has n(n − 3)/2 diagonals, so {n(x['n'])}({n(x['n'])} − 3)/2 = {n(value)}; each "
                f"vertex joins to all but itself and its two neighbours.",
                f"n বাহুৰ বহুভুজৰ কৰ্ণ = n(n − 3)/2 = {n(value)}।")
    if tag == 'triangle_inequality':
        return (f"The third side must be more than the difference {n(x['a'] + x['b'])} − {n(x['b'])} = {n(x['a'])} cm and "
                f"less than the sum {n(x['a'] + x['b'])} cm, so it lies between {n(x['b'] - x['a'])} cm and "
                f"{n(x['a'] + x['b'])} cm; a side equal to the sum would flatten the triangle.",
                f"তৃতীয় বাহু পাৰ্থক্যতকৈ ডাঙৰ আৰু যোগফলতকৈ সৰু হ'ব লাগে, গতিকে {n(x['b'] - x['a'])} ছে.মি. আৰু "
                f"{n(x['a'] + x['b'])} ছে.মি. ৰ মাজত।")
    if tag == 'triangle_kind':
        a, b, c = sorted(x['sides'])
        return (f"The longest side squared is {n(c)}² = {n(c ** 2)} and the other two give {n(a)}² + {n(b)}² = "
                f"{n(a ** 2 + b ** 2)}, so the two are equal and the angle opposite the longest side is a right angle.",
                f"{n(c)}² = {n(c ** 2)} আৰু {n(a)}² + {n(b)}² = {n(a ** 2 + b ** 2)}, দুয়ো সমান, গতিকে ত্ৰিভুজ সমকোণী।")
    if tag == 'angle_ratio':
        total = sum(x['r'])
        part = max(x['r']) if x['which'] == 'largest' else min(x['r'])
        return (f"The three angles share 180° in the ratio {n(x['r'][0])} : {n(x['r'][1])} : {n(x['r'][2])}, so one part is "
                f"180° ÷ {n(total)} = {n(Fraction(180, 1) / total)}° and the {x['which']} angle is {n(part)} × "
                f"{n(Fraction(180, 1) / total)}° = {n(value)}°.",
                f"কোণবোৰ {n(x['r'][0])} : {n(x['r'][1])} : {n(x['r'][2])} অনুপাতত 180° ভগাই লয়, গতিকে {x['which']} কোণ "
                f"{n(value)}°।")
    if tag == 'cube_volume':
        return (f"Volume = side³ = {n(x['a'])}³ = {n(value)} cm³; 6 × side² = {n(6 * x['a'] ** 2)} cm² is the surface "
                f"area, not the volume.",
                f"আয়তন = বাহু³ = {n(x['a'])}³ = {n(value)} ঘন ছে.মি.।")
    if tag == 'cube_surface':
        return (f"A cube has six equal square faces, so the total surface area is 6 × {n(x['a'])}² = {n(value)} cm²; side³ "
                f"would be the volume.",
                f"ঘনকৰ ছয়োখন মুখ সমান বৰ্গ, গতিকে পৃষ্ঠকালি 6 × {n(x['a'])}² = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'cuboid_volume':
        d = x['dims']
        return (f"Volume = l × b × h = {n(d[0])} × {n(d[1])} × {n(d[2])} = {n(value)} cm³; the sum of the three dimensions "
                f"would be a length, not a volume.",
                f"আয়তন = l × b × h = {n(d[0])} × {n(d[1])} × {n(d[2])} = {n(value)} ঘন ছে.মি.।")
    if tag == 'isosceles_base':
        return ('An isosceles triangle has two equal sides, and the angles opposite them — the base angles — are equal too; '
                'they are supplementary only when each is 90°.',
                'সমদ্বিবাহু ত্ৰিভুজৰ সমান বাহুৰ বিপৰীত কোণ, অৰ্থাৎ ভূমি কোণবোৰ সমান।')
    if tag == 'isosceles_right_hypotenuse':
        return (f"The two equal legs are {n(x['a'])} cm each, so the hypotenuse is √({n(x['a'])}² + {n(x['a'])}²) = "
                f"{n(x['a'])}√2 cm; twice the leg would be the sum, not the hypotenuse.",
                f"অতিভুজ = √({n(x['a'])}² + {n(x['a'])}²) = {n(x['a'])}√2 ছে.মি.।")
    if tag == 'equilateral_perimeter':
        return (f"All three sides are equal, so the perimeter is 3 × {n(x['a'])} = {n(value)} cm; the area would need the "
                f"√3 factor and a square.",
                f"তিনিও বাহু সমান, গতিকে পৰিসীমা 3 × {n(x['a'])} = {n(value)} ছে.মি.।")
    if tag == 'rectangle_breadth':
        return (f"Breadth = area ÷ length = {n(x['area'])} ÷ {n(x['l'])} = {n(value)} cm; the perimeter is a different "
                f"quantity and cannot be read off the area.",
                f"প্ৰস্থ = কালি ÷ দীঘ = {n(x['area'])} ÷ {n(x['l'])} = {n(value)} ছে.মি.।")
    if tag == 'radius_from_circumference':
        return (f"Circumference = 2πr, so r = {n(x['c'])} ÷ (2 × 22/7) = {n(value)} cm; the diameter would be "
                f"{n(2 * value)} cm.",
                f"পৰিধি = 2πr, গতিকে r = {n(x['c'])} ÷ (2 × 22/7) = {n(value)} ছে.মি.।")
    if tag == 'semicircle_area':
        return (f"A semicircle is half the circle, so the area is ½ × 22/7 × {n(x['r'])}² = {n(value)} cm²; the arc length "
                f"πr would be a length, not an area.",
                f"অৰ্ধবৃত্তৰ কালি = ½ × 22/7 × {n(x['r'])}² = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'quadrant_area':
        return (f"A quadrant is a quarter of the circle, so the area is ¼ × 22/7 × {n(x['r'])}² = {n(value)} cm²; half the "
                f"circle would be twice this.",
                f"চতুৰ্থাংশৰ কালি = ¼ × 22/7 × {n(x['r'])}² = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'cuboid_surface':
        d = x['dims']
        return (f"Total surface area = 2(lb + bh + hl) = 2({n(d[0] * d[1])} + {n(d[1] * d[2])} + {n(d[2] * d[0])}) = "
                f"{n(value)} cm²; l × b × h = {n(d[0] * d[1] * d[2])} cm³ would be the volume.",
                f"পৃষ্ঠকালি = 2(lb + bh + hl) = {n(value)} বৰ্গ ছে.মি.।")
    if tag == 'cube_volume_from_surface':
        return (f"6a² = {n(x['s'])} gives a² = {n(x['s'] / 6)} and a = {n(value ** Fraction(1, 3))} cm, so the volume is "
                f"a³ = {n(value)} cm³.",
                f"6a² = {n(x['s'])} ৰ পৰা a = {n(value ** Fraction(1, 3))} ছে.মি., গতিকে আয়তন {n(value)} ঘন ছে.মি.।")
    raise SystemExit(f'no working for tag {tag}')


RULE_EN = ('These rows are the standard formulas: the angles of a triangle add to 180° and of a quadrilateral to 360°, the '
           'exterior angles of any polygon to 360°, a regular polygon has interior 180(n − 2)/n and exterior 360/n, Pythagoras '
           'gives the hypotenuse as √(a² + b²), a triangle has ½ × base × height and an equilateral one (√3/4)a², a circle has '
           'πr² and 2πr, a polygon has n(n − 3)/2 diagonals, and a cube has a³ and 6a².')
RULE_AS = ('এই শাৰীবোৰত প্ৰামাণিক সূত্ৰ ব্যৱহাৰ হয়: ত্ৰিভুজৰ কোণৰ যোগফল 180°, চতুৰ্ভুজৰ 360°, বহুভুজৰ বাহিৰ কোণৰ যোগফল 360°, '
           'সুষম বহুভুজৰ অন্তঃকোণ 180(n − 2)/n আৰু বাহিৰ কোণ 360/n, পাইথাগোৰাছে অতিভুজ √(a² + b²) দিয়ে, ত্ৰিভুজৰ কালি '
           '½ × ভূমি × উচ্চতা আৰু সমবাহুৰ (√3/4)a², বৃত্তৰ কালি πr² আৰু পৰিধি 2πr, বহুভুজৰ কৰ্ণ n(n − 3)/2, আৰু ঘনকৰ আয়তন '
           'a³ আৰু পৃষ্ঠকালি 6a²।')


def main():
    base = '/tmp/b1281.json' if os.path.exists('/tmp/b1281.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        tag, x = C.classify(q['q']['en'])
        kind, value = C.evaluate(tag, x)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        want = C.parse_option(key)
        if kind == 'word':
            if str(value) != str(want[1]):
                raise SystemExit(f'row {i}: {value} does not match the key {key}')
        elif kind == 'root':
            coef, rad = value
            ok = ((want[0] == 'root' and want[1] == coef and want[2] == rad)
                  or (rad == 1 and want[0] == 'num' and want[1] == coef))
            if not ok:
                raise SystemExit(f'row {i}: {coef}√{rad} does not match the key {key}')
        else:
            if want[0] != 'num' or abs(Fraction(value) - want[1]) > Fraction(1, 100):
                raise SystemExit(f'row {i}: {value} does not match the key {key}')

        work_en, work_as = working(tag, x, value)
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the formula above gives {key}, and {o} would need a different measurement "
                      f"or a different formula.")
            as_.append(f"'{o}' উত্তৰ নহয়, কাৰণ ওপৰৰ সূত্ৰই {key} দিয়ে; {o} পাবলৈ হ'লে জোখ বা সূত্ৰ আনটো হ'ব লাগিলহেঁতেন, "
                       f"আৰু তেতিয়া শাৰীৰ সংখ্যাবোৰৰ লগত মিল নাথাকিলহেঁতেন।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
