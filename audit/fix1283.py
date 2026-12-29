#!/usr/bin/env python3
"""Batch 1283, RRB NTPC mensuration (2D): recompute all 80 keys, rebuild every explanation in both languages and give every
option an Assamese reading (all 320 were plain English).

No key had to move and no stem needed repair: all 80 keys stood when every row was recomputed from its own numbers with exact
fractions, π = 22/7 and the square roots kept as √ symbols. Each explanation is rebuilt from the row's own arithmetic.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1283 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/mensuration-2d/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
UNITS = {'cm²': 'বৰ্গ ছে.মি.', 'cm': 'ছে.মি.', 'm²': 'বৰ্গ মি.', 'm': 'মি.'}


def n(value):
    value = C.Fraction(value)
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
    if text in ('the circle', 'the square', 'both equal', 'cannot be determined'):
        return {'the circle': 'বৃত্তটো', 'the square': 'বৰ্গটো', 'both equal': 'দুয়ো সমান',
                'cannot be determined': 'নিৰ্ণয় কৰিব নোৱাৰি'}[text]
    m = re.fullmatch(r'(\d+) times', text)
    if m:
        return f'{m.group(1)} গুণ'
    if text in ('one-half', 'one-fourth', 'double', 'unchanged'):
        return {'one-half': 'আধা', 'one-fourth': 'এক-চতুৰ্থাংশ', 'double': 'দুগুণ', 'unchanged': 'অপৰিৱৰ্তিত'}[text]
    m = re.fullmatch(r'₹(\d+)', text)
    if m:
        return f'₹{m.group(1)}'
    m = re.fullmatch(r'(\d+)%', text)
    if m:
        return f'{m.group(1)}%'
    m = re.fullmatch(r'(\d+) : (\d+)', text)
    if m:
        return f'{m.group(1)} : {m.group(2)}'
    m = re.fullmatch(r'([\d.]+)?(√\d+)?(?:/(√\d+))? ?(cm²|cm|m²|m)', text)
    if m and (m.group(1) or m.group(2)):
        body = (m.group(1) or '') + (m.group(2) or '') + ('/' + m.group(3) if m.group(3) else '')
        return f'{body} {UNITS[m.group(4)]}'
    return text


def working(tag, x, key):
    """(English, Assamese) working for this row, following the row's own numbers."""
    if tag == 'rect_area':
        return (f"Area = length × breadth = {n(x['l'])} × {n(x['b'])} = {key}; the perimeter 2(l + b) would be a length, not "
                f"an area.", f"কালি = দীঘ × প্ৰস্থ = {n(x['l'])} × {n(x['b'])} = {key}।")
    if tag == 'rect_perimeter':
        return (f"Perimeter = 2(l + b) = 2 × ({n(x['l'])} + {n(x['b'])}) = {key}; l × b would be the area inside.",
                f"পৰিসীমা = 2(l + b) = 2 × ({n(x['l'])} + {n(x['b'])}) = {key}।")
    if tag == 'rect_diagonal':
        return (f"The diagonal is the hypotenuse of the right triangle on the two sides: √({n(x['a'])}² + {n(x['b'])}²) = "
                f"√{n(x['a'] ** 2 + x['b'] ** 2)} = {key}; adding the sides would not be a length along the rectangle.",
                f"কৰ্ণ = √({n(x['a'])}² + {n(x['b'])}²) = {key}।")
    if tag == 'rect_length':
        return (f"Length = area ÷ breadth = {n(x['area'])} ÷ {n(x['b'])} = {key}; the perimeter cannot be read off the area.",
                f"দীঘ = কালি ÷ প্ৰস্থ = {n(x['area'])} ÷ {n(x['b'])} = {key}।")
    if tag == 'rect_breadth':
        return (f"Half the perimeter is l + b = {n(x['p'])} ÷ 2 = {n(x['p'] / 2)}, so b = {n(x['p'] / 2)} − {n(x['l'])} = "
                f"{key}; dividing the whole perimeter by two is the step that matters.",
                f"অৰ্ধ-পৰিসীমা = {n(x['p'] / 2)}, গতিকে প্ৰস্থ = {n(x['p'] / 2)} − {n(x['l'])} = {key}।")
    if tag == 'rect_area_from_perimeter':
        return (f"Half the perimeter gives l + b = {n(x['p'] / 2)}, so b = {n(x['p'] / 2)} − {n(x['l'])} = "
                f"{n(x['p'] / 2 - x['l'])} and the area is {n(x['l'])} × {n(x['p'] / 2 - x['l'])} = {key}.",
                f"প্ৰস্থ = {n(x['p'] / 2 - x['l'])}, কালি = {n(x['l'])} × {n(x['p'] / 2 - x['l'])} = {key}।")
    if tag == 'rect_perimeter_from_area':
        return (f"Breadth = area ÷ length = {n(x['area'])} ÷ {n(x['l'])} = {n(x['area'] / x['l'])}, so the perimeter is "
                f"2({n(x['l'])} + {n(x['area'] / x['l'])}) = {key}.",
                f"প্ৰস্থ = {n(x['area'] / x['l'])}, গতিকে পৰিসীমা = {key}।")
    if tag == 'area_percent_two':
        return (f"Area = l × b, so the new area is ({n(1 + x['a'] / 100)} × {n(1 + x['b'] / 100)}) = "
                f"{n((1 + x['a'] / 100) * (1 + x['b'] / 100))} of the old, an increase of {key}; adding the two percentages "
                f"would miss the extra {n(x['a'] * x['b'] / 100)}% they make together.",
                f"নতুন কালি = ({n(1 + x['a'] / 100)} × {n(1 + x['b'] / 100)}) গুণ, গতিকে বৃদ্ধি {key}।")
    if tag == 'square_area':
        return (f"Area = side² = {n(x['a'])}² = {key}; 4 × side would be the perimeter.",
                f"কালি = বাহু² = {n(x['a'])}² = {key}।")
    if tag == 'square_perimeter':
        return (f"Perimeter = 4 × side = 4 × {n(x['a'])} = {key}; side² would be the area.",
                f"পৰিসীমা = 4 × বাহু = 4 × {n(x['a'])} = {key}।")
    if tag == 'square_diagonal':
        return (f"The diagonal of a square is a√2 = {n(x['a'])}√2, from √(a² + a²); twice the side would be too long.",
                f"বৰ্গৰ কৰ্ণ = a√2 = {n(x['a'])}√2।")
    if tag == 'square_area_from_diagonal':
        return (f"Area = diagonal² ÷ 2 = ({n(x['d'])}√2)² ÷ 2 = {n(2 * x['d'] ** 2)} ÷ 2 = {key}; the diagonal squared is "
                f"twice the area, not the area.",
                f"কালি = কৰ্ণ² ÷ 2 = ({n(x['d'])}√2)² ÷ 2 = {key}।")
    if tag == 'square_area_from_perimeter':
        return (f"The side is {n(x['p'])} ÷ 4 = {n(x['p'] / 4)} cm, so the area is {n(x['p'] / 4)}² = {key}.",
                f"বাহু = {n(x['p'] / 4)} ছে.মি., গতিকে কালি = {key}।")
    if tag == 'square_side':
        return (f"The side is √{n(x['area'])} = {key}, since the square of the side is the area; halving the area would "
                f"halve the side only if the area were a square of that half.",
                f"বাহু = √{n(x['area'])} = {key}।")
    if tag == 'square_perimeter_from_area':
        return (f"The side is √{n(x['area'])} = {n(C.root_of(x['area']))} cm, so the perimeter is 4 × "
                f"{n(C.root_of(x['area']))} = {key}.",
                f"বাহু = √{n(x['area'])} = {n(C.root_of(x['area']))}, গতিকে পৰিসীমা = {key}।")
    if tag == 'square_scale':
        return ('Area goes with the square of the side, so doubling the side multiplies the area by 4 and halving it leaves '
                'one-fourth; the perimeter would only double or halve.',
                'কালি বাহুৰ বৰ্গৰ লগত বাঢ়ে, গতিকে বাহু দুগুণ হ\'লে কালি 4 গুণ আৰু আধা হ\'লে এক-চতুৰ্থাংশ হয়।')
    if tag == 'square_percent':
        return (f"Each side becomes {n(1 + x['a'] / 100)} times as long, so the area becomes "
                f"{n((1 + x['a'] / 100) ** 2)} times, an increase of {key}; the side grows only {n(x['a'])}%.",
                f"বাহু {n(1 + x['a'] / 100)} গুণ হ'লে কালি {n((1 + x['a'] / 100) ** 2)} গুণ হয়, গতিকে বৃদ্ধি {key}।")
    if tag == 'equilateral_area':
        side = n(x['a']) + ('√3' if x['root'] else '')
        return (f"Area = (√3/4)a² = (√3/4) × ({side})² = {key}; the √3/4 factor is what turns the square on the side into "
                f"the triangle.",
                f"কালি = (√3/4)a² = (√3/4) × ({side})² = {key}।")
    if tag == 'equilateral_height':
        return (f"The height splits the triangle into two right triangles with hypotenuse {n(x['a'])} and base "
                f"{n(x['a'] / 2)}, so h = √({n(x['a'])}² − {n(x['a'] / 2)}²) = {key}; the side itself would be longer than "
                f"the height.",
                f"উচ্চতা = √({n(x['a'])}² − {n(x['a'] / 2)}²) = {key}।")
    if tag == 'isosceles_area':
        half = x['b'] / 2
        return (f"The height drops on the middle of the base, so h = √({n(x['s'])}² − {n(half)}²) = "
                f"{n(C.root_of(x['s'] ** 2 - half ** 2))} cm and the area is ½ × {n(x['b'])} × "
                f"{n(C.root_of(x['s'] ** 2 - half ** 2))} = {key}.",
                f"উচ্চতা = √({n(x['s'])}² − {n(half)}²), গতিকে কালি = {key}।")
    if tag == 'heron':
        a, b, c = x['sides']
        sp = (a + b + c) / 2
        return (f"With s = ({n(a)} + {n(b)} + {n(c)}) ÷ 2 = {n(sp)}, Heron gives √({n(sp)} × {n(sp - a)} × {n(sp - b)} × "
                f"{n(sp - c)}) = {key}; using the perimeter instead of the semi-perimeter is the usual slip.",
                f"s = {n(sp)} লৈ হেৰনৰ সূত্ৰে কালি = √({n(sp)} × {n(sp - a)} × {n(sp - b)} × {n(sp - c)}) = {key}।")
    if tag == 'triangle_area':
        return (f"Area = ½ × base × height = ½ × {n(x['b'])} × {n(x['h'])} = {key}; without the half it would be the "
                f"rectangle round the triangle.",
                f"কালি = ½ × ভূমি × উচ্চতা = ½ × {n(x['b'])} × {n(x['h'])} = {key}।")
    if tag == 'triangle_height':
        return (f"From area = ½ × base × height, height = 2 × {n(x['area'])} ÷ {n(x['b'])} = {key}.",
                f"উচ্চতা = 2 × {n(x['area'])} ÷ {n(x['b'])} = {key}।")
    if tag == 'triangle_base':
        return (f"Base = 2 × area ÷ height = 2 × {n(x['area'])} ÷ {n(x['h'])} = {key}.",
                f"ভূমি = 2 × {n(x['area'])} ÷ {n(x['h'])} = {key}।")
    if tag == 'triangle_ratio':
        return (f"With base = 3h the area is ½ × 3h × h = 1.5h² = {n(x['area'])}, so h² = {n(x['area'] / C.Fraction(3, 2))} "
                f"and h = {key}; the base would be three times this.",
                f"½ × 3h × h = {n(x['area'])} ৰ পৰা h = {key}।")
    if tag == 'triangle_ratio_area':
        part = x['p'] / sum(x['r'])
        a, b, c = [part * r for r in x['r']]
        return (f"The sides are {n(a)} cm, {n(b)} cm and {n(c)} cm, a right triangle, so the area is ½ × {n(a)} × {n(b)} = "
                f"{key}; using the perimeter in Heron's formula would be wrong.",
                f"বাহু {n(a)}, {n(b)}, {n(c)} — সমকোণী, গতিকে কালি = ½ × {n(a)} × {n(b)} = {key}।")
    if tag == 'parallelogram_area':
        return (f"Area = base × height = {n(x['b'])} × {n(x['h'])} = {key}; the slanting side is longer than the height "
                f"and is not used.",
                f"কালি = ভূমি × উচ্চতা = {n(x['b'])} × {n(x['h'])} = {key}।")
    if tag == 'rhombus_area':
        return (f"Area = ½ × d₁ × d₂ = ½ × {n(x['d1'])} × {n(x['d2'])} = {key}; the product of the diagonals alone would be "
                f"twice the area.", f"কালি = ½ × d₁ × d₂ = {key}।")
    if tag == 'rhombus_area_from_side':
        half = C.root_of(x['a'] ** 2 - (x['d1'] / 2) ** 2)
        return (f"The diagonals cut at right angles, so the other half-diagonal is √({n(x['a'])}² − {n(x['d1'] / 2)}²) = "
                f"{n(half)}, the other diagonal is {n(2 * half)}, and the area is ½ × {n(x['d1'])} × {n(2 * half)} = {key}.",
                f"আনটো কৰ্ণ = {n(2 * half)}, কালি = ½ × {n(x['d1'])} × {n(2 * half)} = {key}।")
    if tag == 'rhombus_perimeter':
        return (f"All four sides are equal, so the perimeter is 4 × {n(x['a'])} = {key}; side² would be the area.",
                f"চাৰিও বাহু সমান, গতিকে পৰিসীমা = 4 × {n(x['a'])} = {key}।")
    if tag == 'rhombus_area_from_perimeter':
        side = x['p'] / 4
        half = C.root_of(side ** 2 - (x['d1'] / 2) ** 2)
        return (f"The side is {n(x['p'])} ÷ 4 = {n(side)} cm, so the other half-diagonal is √({n(side)}² − "
                f"{n(x['d1'] / 2)}²) = {n(half)} and the area is ½ × {n(x['d1'])} × {n(2 * half)} = {key}.",
                f"বাহু {n(side)} ছে.মি., আনটো কৰ্ণ {n(2 * half)}, কালি = {key}।")
    if tag == 'rhombus_diagonal_ratio':
        factor = C.root_of(x['area'] * 2 / (x['a'] * x['b']))
        return (f"With the diagonals 3x and 4x the area is ½ × 3x × 4x = 6x² = {n(x['area'])}, so x = {n(factor)} and the "
                f"longer diagonal is 4x = {key}; the shorter one is 3x.",
                f"6x² = {n(x['area'])} ৰ পৰা x = {n(factor)}, গতিকে ডাঙৰ কৰ্ণ 4x = {key}।")
    if tag == 'trapezium_area':
        return (f"Area = ½ × (sum of the parallel sides) × height = ½ × ({n(x['a'])} + {n(x['b'])}) × {n(x['h'])} = {key}.",
                f"কালি = ½ × ({n(x['a'])} + {n(x['b'])}) × {n(x['h'])} = {key}।")
    if tag == 'trapezium_area_from_sides':
        height = C.root_of(x['s'] ** 2 - ((x['a'] - x['b']) / 2) ** 2)
        return (f"The difference of the parallel sides is {n(x['a'] - x['b'])} cm, so each overhang is "
                f"{n((x['a'] - x['b']) / 2)} cm and the height is √({n(x['s'])}² − {n((x['a'] - x['b']) / 2)}²) = "
                f"{n(height)}; the area is then ½ × ({n(x['a'])} + {n(x['b'])}) × {n(height)} = {key}.",
                f"উচ্চতা = √({n(x['s'])}² − {n((x['a'] - x['b']) / 2)}²) = {n(height)}, গতিকে কালি = {key}।")
    if tag == 'circle_area':
        return (f"Area = πr² = 22/7 × {n(x['r'])}² = {key}; 2πr would be the circumference, a length not an area.",
                f"কালি = πr² = 22/7 × {n(x['r'])}² = {key}।")
    if tag == 'circle_circumference':
        return (f"Circumference = 2πr = 2 × 22/7 × {n(x['r'])} = {key}; πr² would be the area.",
                f"পৰিধি = 2πr = 2 × 22/7 × {n(x['r'])} = {key}।")
    if tag == 'semicircle_area':
        return (f"A semicircle is half the circle, so the area is ½ × 22/7 × {n(x['r'])}² = {key}; the arc length πr is a "
                f"length, not an area.",
                f"অৰ্ধবৃত্তৰ কালি = ½ × 22/7 × {n(x['r'])}² = {key}।")
    if tag == 'semicircle_perimeter':
        return (f"The boundary is the arc plus the diameter: πr + 2r = {n(C.PI * x['r'])} + {n(2 * x['r'])} = {key}; the arc "
                f"alone leaves out the straight edge.",
                f"পৰিসীমা = πr + 2r = {n(C.PI * x['r'])} + {n(2 * x['r'])} = {key}।")
    if tag == 'quadrant_area':
        return (f"A quadrant is a quarter of the circle, so the area is ¼ × 22/7 × {n(x['r'])}² = {key}; half the circle "
                f"would be twice this.",
                f"চতুৰ্থাংশৰ কালি = ¼ × 22/7 × {n(x['r'])}² = {key}।")
    if tag == 'ring_area':
        return (f"The ring is the difference of the two circles: 22/7 × ({n(x['R'])}² − {n(x['r'])}²) = {key}; adding the "
                f"two areas instead of subtracting them would count the inner circle twice.",
                f"বলয়ৰ কালি = 22/7 × ({n(x['R'])}² − {n(x['r'])}²) = {key}।")
    if tag == 'circle_area_from_circumference':
        return (f"The circumference {n(x['c'])} gives r = {n(x['c'])} ÷ (2 × 22/7) = {n(x['c'] / (2 * C.PI))} cm, so the "
                f"area is 22/7 × {n(x['c'] / (2 * C.PI))}² = {key}.",
                f"r = {n(x['c'] / (2 * C.PI))} ছে.মি., গতিকে কালি = {key}।")
    if tag == 'radius_from_area':
        return (f"πr² = {n(x['area'])} gives r² = {n(x['area'] / C.PI)} and r = {key}; the diameter would be twice this.",
                f"πr² = {n(x['area'])} ৰ পৰা r = {key}।")
    if tag == 'diameter_from_area':
        return (f"πr² = {n(x['area'])} gives r = {n(C.root_of(x['area'] / C.PI))} cm, so the diameter is 2r = {key}.",
                f"r = {n(C.root_of(x['area'] / C.PI))} ছে.মি., গতিকে ব্যাস = {key}।")
    if tag == 'arc_length':
        return (f"The arc is the same fraction of the circumference as the angle is of 360°: ({n(x['angle'])}/360) × "
                f"2 × 22/7 × {n(x['r'])} = {key}; the whole circumference would be six times this.",
                f"চাপ = ({n(x['angle'])}/360) × 2 × 22/7 × {n(x['r'])} = {key}।")
    if tag == 'sector_area':
        return (f"The sector is ({n(x['angle'])}/360) of the circle: ({n(x['angle'])}/360) × 22/7 × {n(x['r'])}² = {key}.",
                f"বৃত্তখণ্ডৰ কালি = ({n(x['angle'])}/360) × 22/7 × {n(x['r'])}² = {key}।")
    if tag == 'sector_perimeter':
        return (f"The boundary is the arc plus the two radii: ({n(x['angle'])}/360) × 2 × 22/7 × {n(x['r'])} + "
                f"2 × {n(x['r'])} = {key}; the arc alone leaves out the two straight sides.",
                f"পৰিসীমা = চাপ + 2r = {key}।")
    if tag == 'path_inside':
        return (f"The inner rectangle is ({n(x['l'])} − {n(2 * x['w'])}) by ({n(x['b'])} − {n(2 * x['w'])}), so the path is "
                f"{n(x['l'] * x['b'])} − {n((x['l'] - 2 * x['w']) * (x['b'] - 2 * x['w']))} = {key}; subtracting the width "
                f"once instead of twice on each side is the usual slip.",
                f"ভিতৰৰ আয়ত = ({n(x['l'])} − {n(2 * x['w'])}) × ({n(x['b'])} − {n(2 * x['w'])}), গতিকে পথৰ কালি = {key}।")
    if tag == 'path_outside':
        return (f"The outer square has side {n(x['a'])} + 2 × {n(x['w'])} = {n(x['a'] + 2 * x['w'])} m, so the path is "
                f"{n((x['a'] + 2 * x['w']) ** 2)} − {n(x['a'] ** 2)} = {key}.",
                f"বাহিৰৰ বৰ্গৰ বাহু = {n(x['a'] + 2 * x['w'])} মি., গতিকে পথৰ কালি = {key}।")
    if tag == 'cost_floor':
        return (f"The floor is {n(x['l'])} × {n(x['b'])} = {n(x['l'] * x['b'])} m², so the cost is "
                f"{n(x['l'] * x['b'])} × ₹{n(x['rate'])} = {key}.",
                f"মজিয়া {n(x['l'] * x['b'])} বৰ্গ মি., গতিকে খৰচ = {key}।")
    if tag == 'cost_fence':
        return (f"The perimeter is 4 × {n(x['a'])} = {n(4 * x['a'])} m, so the cost is {n(4 * x['a'])} × ₹{n(x['rate'])} = "
                f"{key}; the area is not fenced.",
                f"পৰিসীমা = {n(4 * x['a'])} মি., গতিকে খৰচ = {key}।")
    if tag == 'tile_count':
        return (f"The floor is {n(x['l'])} × {n(x['b'])} m² = {n(x['l'] * x['b'] * 10000)} cm² and each tile is "
                f"{n(x['tl'])} × {n(x['tb'])} = {n(x['tl'] * x['tb'])} cm², so {n(x['l'] * x['b'] * 10000)} ÷ "
                f"{n(x['tl'] * x['tb'])} = {key} tiles are needed.",
                f"মজিয়া {n(x['l'] * x['b'] * 10000)} বৰ্গ ছে.মি., টাইল {n(x['tl'] * x['tb'])} বৰ্গ ছে.মি., গতিকে {key} টাইল।")
    if tag == 'ratio_areas_circles':
        return (f"Area goes with r², so the ratio is {n(x['r1'])}² : {n(x['r2'])}² = {key}; the radii themselves give the "
                f"ratio of the circumferences.",
                f"কালি r² ৰ লগত, গতিকে অনুপাত {n(x['r1'])}² : {n(x['r2'])}² = {key}।")
    if tag == 'ratio_circumferences':
        return (f"The circumference goes with r, so the ratio is {n(x['r1'])} : {n(x['r2'])} = {key}; the areas would be in "
                f"the ratio of the squares.", f"পৰিধি r ৰ লগত, গতিকে অনুপাত {key}।")
    if tag == 'ratio_areas_squares':
        return (f"Area goes with the square of the side, so the ratio is {n(x['a1'])}² : {n(x['a2'])}² = {key}; the sides "
                f"themselves are in the ratio {n(x['a1'])} : {n(x['a2'])}.",
                f"কালি বাহুৰ বৰ্গৰ লগত, গতিকে অনুপাত {key}।")
    if tag == 'square_in_circle':
        return (f"The diagonal of the inscribed square is the diameter 2r = {n(2 * x['r'])} cm, so the area is "
                f"diagonal² ÷ 2 = {n((2 * x['r']) ** 2)} ÷ 2 = {key}; the circle's own area is larger.",
                f"বৰ্গৰ কৰ্ণ = 2r = {n(2 * x['r'])} ছে.মি., গতিকে কালি = কৰ্ণ² ÷ 2 = {key}।")
    if tag == 'circle_in_square':
        return (f"The circle touches all four sides, so its diameter is the side {n(x['a'])} cm and r = "
                f"{n(x['a'] / 2)}; the area is 22/7 × {n(x['a'] / 2)}² = {key}.",
                f"বৃত্তৰ ব্যাস = বাহু {n(x['a'])} ছে.মি., r = {n(x['a'] / 2)}, গতিকে কালি = {key}।")
    if tag == 'circumference_in_square':
        return (f"The inscribed circle has diameter {n(x['a'])} cm, so its circumference is 22/7 × {n(x['a'])} = {key}; the "
                f"square's perimeter 4 × {n(x['a'])} is longer.",
                f"বৃত্তৰ ব্যাস {n(x['a'])} ছে.মি., গতিকে পৰিধি = {key}।")
    if tag == 'square_side_from_rect':
        return (f"The rectangle's area is {n(x['l'])} × {n(x['b'])} = {n(x['l'] * x['b'])} cm², so the square's side is "
                f"√{n(x['l'] * x['b'])} = {key}.",
                f"আয়তৰ কালি {n(x['l'] * x['b'])} বৰ্গ ছে.মি., গতিকে বৰ্গৰ বাহু = {key}।")
    if tag == 'circle_vs_square':
        return ('For the same perimeter the circle encloses more area, because the circle is the shape that holds the most '
                'area for a given boundary; a square of perimeter 44 has area 121 while a circle of the same perimeter has '
                'about 154.',
                'একে পৰিসীমাৰ বাবে বৃত্তই আটাইতকৈ বেছি কালি ধৰে, গতিকে বৃত্তৰ কালি ডাঙৰ।')
    if tag == 'triangle_in_semicircle':
        return (f"The largest triangle on the diameter has its apex at the top of the semicircle, so its base is 2r = "
                f"{n(2 * x['r'])} and its height is r = {n(x['r'])}; the area is ½ × {n(2 * x['r'])} × {n(x['r'])} = {key}.",
                f"আটাইতকৈ ডাঙৰ ত্ৰিভুজৰ ভূমি 2r আৰু উচ্চতা r, গতিকে কালি = {key}।")
    raise SystemExit(f'no working for tag {tag}')


RULE_EN = ('These rows use the plane mensuration formulas: rectangle l × b and 2(l + b), square a², 4a and a√2, triangle '
           '½ × base × height and Heron √(s(s − a)(s − b)(s − c)) with s the semi-perimeter, the equilateral (√3/4)a² and '
           'a√3/2, parallelogram b × h, rhombus ½d₁d₂, trapezium ½(a + b)h, circle πr² and 2πr with π = 22/7, and the sector '
           'and arc as the same fraction of the whole as the angle is of 360°.')
RULE_AS = ('এই শাৰীবোৰত সমতল জ্যামিতিৰ সূত্ৰ ব্যৱহাৰ হয়: আয়ত l × b আৰু 2(l + b), বৰ্গ a², 4a আৰু a√2, ত্ৰিভুজ ½ × ভূমি × উচ্চতা '
           'আৰু s অৰ্ধ-পৰিসীমা লৈ হেৰনৰ √(s(s − a)(s − b)(s − c)), সমবাহুৰ (√3/4)a² আৰু a√3/2, সমান্তৰিক b × h, ৰম্বাছ '
           '½d₁d₂, ট্ৰেপিজিয়াম ½(a + b)h, বৃত্ত πr² আৰু 2πr (π = 22/7), আৰু বৃত্তখণ্ড আৰু চাপ কোণৰ 360° ৰ অনুপাত অনুসৰি।')


def main():
    base = '/tmp/b1283.json' if os.path.exists('/tmp/b1283.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        tag, x = C.classify(q['q']['en'])
        kind, value = C.evaluate(tag, x)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        if kind == 'word':
            if value != key:
                raise SystemExit(f'row {i}: {value} does not match the key {key}')
        elif kind == 'ratio':
            a, b = value
            want = re.fullmatch(r'(\d+) : (\d+)', key)
            if not want or C.Fraction(int(want.group(1)), int(want.group(2))) != a / b:
                raise SystemExit(f'row {i}: {a} : {b} does not match the key {key}')
        else:
            want = C.option_value(key)
            numeric = float(value[0]) * float(value[1]) ** 0.5 if kind == 'root' else float(value)
            if want is None or abs(numeric - want) > max(0.02, 0.002 * abs(want)):
                raise SystemExit(f'row {i}: {numeric} does not match the key {key}')

        work_en, work_as = working(tag, x, key)
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the formula above gives {key}, and {o} would come from a different formula "
                      f"or from one measurement used in place of another.")
            as_.append(f"'{o}' উত্তৰ নহয়, কাৰণ ওপৰৰ সূত্ৰই {key} দিয়ে; {o} পাবলৈ হ'লে আন সূত্ৰ বা আন জোখ ব্যৱহাৰ কৰিব "
                       f"লাগিলহেঁতেন আৰু তেতিয়া শাৰীৰ সংখ্যাবোৰৰ লগত মিল নাথাকিলহেঁতেন।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
