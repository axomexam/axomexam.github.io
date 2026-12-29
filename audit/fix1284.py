#!/usr/bin/env python3
"""Batch 1284, RRB NTPC mensuration (3D): recompute all 80 keys, rebuild every explanation in both languages and give every
option an Assamese reading (all 320 were plain English).

All 80 keys stood when each row was recomputed with exact fractions and π = 22/7. One stem needed a repair: row 74 gave a
sphere of volume 36π cm³ and asked for its surface, which is 36π cm², so the answer was printed in the stem. The volume is
changed to 288π cm³, which gives r = 6 and a surface of 144π cm², and the keyed option follows.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1284 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/mensuration-3d/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
UNITS = {'cm³': 'ঘন ছে.মি.', 'cm²': 'বৰ্গ ছে.মি.', 'cm': 'ছে.মি.', 'm³': 'ঘন মি.', 'm²': 'বৰ্গ মি.', 'm': 'মি.'}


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


def dec(value):
    """A decimal only when the fraction is a terminating one, else the fraction itself."""
    value = C.Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    denom = value.denominator
    while denom % 2 == 0:
        denom //= 2
    while denom % 5 == 0:
        denom //= 5
    if denom != 1:
        return n(value)
    text = f'{float(value):.6f}'.rstrip('0').rstrip('.')
    return text


def as_option(text):
    text = ' '.join(text.split())
    m = re.fullmatch(r'(\d+) : (\d+)(?: : (\d+))?', text)
    if m:
        return ' : '.join(g for g in m.groups() if g)
    m = re.fullmatch(r'([\d.]+) times', text)
    if m:
        return f'{m.group(1)} গুণ'
    m = re.fullmatch(r'([\d./]+)(√\d+)? (cm³|cm²|cm|m³|m²|m)', text)
    if m:
        return f'{m.group(1)}{m.group(2) or ""} {UNITS[m.group(3)]}'
    m = re.fullmatch(r'([\d.]+)π (cm³|cm²|cm)', text)
    if m:
        return f'{m.group(1)}π {UNITS[m.group(2)]}'
    m = re.fullmatch(r'([\d.]+) (litres|litre)', text)
    if m:
        return f'{m.group(1)} লিটাৰ'
    m = re.fullmatch(r'(\d+) (units|unit)', text)
    if m:
        return f'{m.group(1)} একক'
    if text == 'unchanged':
        return 'অপৰিৱৰ্তিত'
    if text == 'half':
        return 'আধা'
    return text


def working(tag, x, key):
    """(English, Assamese) working for this row, following the row's own numbers."""
    if tag == 'cube_volume':
        return (f"Volume = side³ = {n(x['a'])}³ = {key}; 6 × side² would be the surface area, a different quantity.",
                f"আয়তন = বাহু³ = {n(x['a'])}³ = {key}।")
    if tag == 'cube_surface':
        return (f"A cube has six equal square faces, so the surface is 6 × {n(x['a'])}² = {key}; side³ would be the volume.",
                f"ছয়োখন মুখ সমান বৰ্গ, গতিকে পৃষ্ঠকালি = 6 × {n(x['a'])}² = {key}।")
    if tag == 'cube_volume_from_surface':
        side = C.root_of(x['s'] / 6)
        return (f"6a² = {n(x['s'])} gives a² = {n(x['s'] / 6)} and a = {n(side)} cm, so the volume is {n(side)}³ = {key}.",
                f"6a² = {n(x['s'])} ৰ পৰা a = {n(side)} ছে.মি., গতিকে আয়তন = {key}।")
    if tag == 'cube_surface_from_volume':
        side = C.cube_root(x['v'])
        return (f"The side is ∛{n(x['v'])} = {n(side)} cm, so the surface is 6 × {n(side)}² = {key}.",
                f"বাহু = ∛{n(x['v'])} = {n(side)} ছে.মি., গতিকে পৃষ্ঠকালি = {key}।")
    if tag == 'cube_side_from_volume':
        return (f"The side is the cube root of the volume: ∛{n(x['v'])} = {key}; halving the volume would not halve the "
                f"side.",
                f"বাহু = ∛{n(x['v'])} = {key}।")
    if tag == 'cube_diagonal':
        if x['root']:
            return (f"The diagonal of a cube is a√3 = {n(x['a'])}√3 × √3 = {key}, since the side is {n(x['a'])}√3 and "
                    f"√3 × √3 = 3.", f"কৰ্ণ = a√3 = {n(x['a'])}√3 × √3 = {key}।")
        return (f"The diagonal of a cube is a√3 = {n(x['a'])}√3, from √(a² + a² + a²); a√2 would be the diagonal of a "
                f"square face.", f"ঘনকৰ কৰ্ণ = a√3 = {n(x['a'])}√3।")
    if tag == 'cube_volume_equals_surface':
        return ('Setting a³ = 6a² and dividing by a² gives a = 6, so the cube of side 6 units has volume 216 and surface '
                '216; any other side breaks the equality.',
                'a³ = 6a² ৰ পৰা a = 6, গতিকে 6 একক বাহুৰ ঘনকৰ আয়তন আৰু পৃষ্ঠকালি সমান।')
    if tag == 'cuboid_surface':
        d = x['d']
        return (f"Total surface = 2(lb + bh + hl) = 2({n(d[0] * d[1])} + {n(d[1] * d[2])} + {n(d[2] * d[0])}) = {key}; "
                f"l × b × h would be the volume.",
                f"পৃষ্ঠকালি = 2(lb + bh + hl) = {key}।")
    if tag == 'cuboid_lateral':
        d = x['d']
        return (f"The four side faces give 2h(l + b) = 2 × {n(d[2])} × ({n(d[0])} + {n(d[1])}) = {key}; the top and bottom "
                f"are left out of a lateral area.", f"পাৰ্শ্ব পৃষ্ঠকালি = 2h(l + b) = {key}।")
    if tag == 'cuboid_volume':
        d = x['d']
        return (f"Volume = l × b × h = {n(d[0])} × {n(d[1])} × {n(d[2])} = {key}; the sum of the three dimensions would be a "
                f"length.", f"আয়তন = l × b × h = {n(d[0])} × {n(d[1])} × {n(d[2])} = {key}।")
    if tag == 'cuboid_volume_base':
        return (f"Volume = base area × height = {n(x['base'])} × {n(x['h'])} = {key}.",
                f"আয়তন = ভূমিৰ কালি × উচ্চতা = {n(x['base'])} × {n(x['h'])} = {key}।")
    if tag == 'cuboid_height':
        return (f"Height = volume ÷ base area = {n(x['v'])} ÷ {n(x['base'])} = {key}.",
                f"উচ্চতা = আয়তন ÷ ভূমিৰ কালি = {n(x['v'])} ÷ {n(x['base'])} = {key}।")
    if tag == 'cylinder_curved':
        return (f"Curved surface = 2πrh = 2 × 22/7 × {n(x['r'])} × {n(x['h'])} = {key}; the two circular ends are not part of "
                f"it.", f"বক্ৰ পৃষ্ঠকালি = 2πrh = 2 × 22/7 × {n(x['r'])} × {n(x['h'])} = {key}।")
    if tag == 'cylinder_total':
        return (f"Total surface = 2πr(r + h) = 2 × 22/7 × {n(x['r'])} × ({n(x['r'])} + {n(x['h'])}) = {key}; the curved "
                f"surface alone would leave out the two ends.",
                f"মুঠ পৃষ্ঠকালি = 2πr(r + h) = {key}।")
    if tag == 'cylinder_volume':
        return (f"Volume = πr²h = 22/7 × {n(x['r'])}² × {n(x['h'])} = {key}; 2πrh would be the curved surface.",
                f"আয়তন = πr²h = 22/7 × {n(x['r'])}² × {n(x['h'])} = {key}।")
    if tag == 'cylinder_height':
        return (f"πr² = 22/7 × {n(x['r'])}² = {n(C.PI * x['r'] ** 2)} cm², so the height is {n(x['v'])} ÷ "
                f"{n(C.PI * x['r'] ** 2)} = {key}.",
                f"ভূমিৰ কালি {n(C.PI * x['r'] ** 2)} বৰ্গ ছে.মি., গতিকে উচ্চতা = {key}।")
    if tag == 'cylinder_radius':
        return (f"πh = 22/7 × {n(x['h'])} = {n(C.PI * x['h'])}, so r² = {n(x['v'])} ÷ {n(C.PI * x['h'])} = "
                f"{n(x['v'] / (C.PI * x['h']))} and r = {key}.",
                f"r² = {n(x['v'] / (C.PI * x['h']))}, গতিকে r = {key}।")
    if tag == 'cylinder_capacity_litres':
        return (f"The volume is 22/7 × {n(x['r'])}² × {n(x['h'])} = {n(C.PI * x['r'] ** 2 * x['h'])} cm³, and 1000 cm³ make "
                f"a litre, so the capacity is {key}.",
                f"আয়তন {n(C.PI * x['r'] ** 2 * x['h'])} ঘন ছে.মি., 1000 ঘন ছে.মি. = 1 লিটাৰ, গতিকে {key}।")
    if tag == 'cone_curved':
        return (f"Curved surface = πrl = 22/7 × {n(x['r'])} × {n(x['l'])} = {key}; πr² would be the base and 2πrh belongs to "
                f"a cylinder.", f"বক্ৰ পৃষ্ঠকালি = πrl = 22/7 × {n(x['r'])} × {n(x['l'])} = {key}।")
    if tag == 'cone_total':
        return (f"Total surface = πr(r + l) = 22/7 × {n(x['r'])} × ({n(x['r'])} + {n(x['l'])}) = {key}; the curved part "
                f"alone would leave out the base.", f"মুঠ পৃষ্ঠকালি = πr(r + l) = {key}।")
    if tag == 'cone_slant':
        return (f"The slant height is the hypotenuse of the triangle on the radius and height: √({n(x['r'])}² + "
                f"{n(x['h'])}²) = {key}; the height itself is shorter.", f"হেলনীয়া উচ্চতা = √({n(x['r'])}² + {n(x['h'])}²) = {key}।")
    if tag == 'cone_volume':
        return (f"Volume = ⅓πr²h = ⅓ × 22/7 × {n(x['r'])}² × {n(x['h'])} = {key}; a cylinder of the same base and height "
                f"would be three times this.", f"আয়তন = ⅓πr²h = {key}।")
    if tag == 'sphere_surface':
        return (f"Surface = 4πr² = 4 × 22/7 × {n(x['r'])}² = {key}; (4/3)πr³ would be the volume.",
                f"পৃষ্ঠকালি = 4πr² = 4 × 22/7 × {n(x['r'])}² = {key}।")
    if tag == 'sphere_volume':
        return (f"Volume = (4/3)πr³ = (4/3) × 22/7 × {n(x['r'])}³ = {key}; 4πr² would be the surface.",
                f"আয়তন = (4/3)πr³ = {key}।")
    if tag == 'sphere_surface_from_volume':
        radius = C.cube_root(x['v'] * 3 / 4)
        return (f"(4/3)πr³ = {n(x['v'])}π gives r³ = {n(radius ** 3)} and r = {n(radius)} cm, so the surface is 4π × "
                f"{n(radius)}² = {key}.",
                f"r = {n(radius)} ছে.মি., গতিকে পৃষ্ঠকালি = 4π × {n(radius)}² = {key}।")
    if tag == 'sphere_radius_from_volume':
        return (f"(4/3) × 22/7 × r³ = {n(x['v'])} gives r³ = {n(x['v'] * 3 / (4 * C.PI))} and r = {key}.",
                f"r³ = {n(x['v'] * 3 / (4 * C.PI))}, গতিকে r = {key}।")
    if tag == 'hemisphere_volume':
        return (f"A hemisphere is half the sphere: (2/3)πr³ = (2/3) × 22/7 × {n(x['r'])}³ = {key}; the full sphere would be "
                f"twice this.", f"অৰ্ধগোলক = (2/3)πr³ = {key}।")
    if tag == 'hemisphere_curved':
        return (f"The curved surface of a hemisphere is half the sphere's surface: 2πr² = 2 × 22/7 × {n(x['r'])}² = {key}.",
                f"বক্ৰ পৃষ্ঠকালি = 2πr² = {key}।")
    if tag == 'hemisphere_total':
        return (f"The total adds the flat circular face to the curved part: 3πr² = 3 × 22/7 × {n(x['r'])}² = {key}; 2πr² "
                f"alone is the curved surface.", f"মুঠ পৃষ্ঠকালি = 3πr² = {key}।")
    if tag == 'sphere_volume_scale':
        return (f"Volume goes with the cube of the radius, so multiplying r by {n(x['k'])} multiplies the volume by "
                f"{n(x['k'])}³ = {key}; the surface would only grow {n(x['k'] ** 2)} times.",
                f"আয়তন r³ ৰ লগত, গতিকে {n(x['k'])} গুণ r ৰ বাবে আয়তন {n(x['k'] ** 3)} গুণ = {key}।")
    if tag == 'sphere_surface_scale':
        return (f"Surface goes with the square of the radius, so multiplying r by {n(x['k'])} multiplies the surface by "
                f"{n(x['k'])}² = {key}; the volume would grow {n(x['k'] ** 3)} times.",
                f"পৃষ্ঠকালি r² ৰ লগত, গতিকে {key}।")
    if tag == 'cylinder_scale':
        return ('Volume = πr²h, so doubling r multiplies it by 4 and halving h divides it by 2, leaving 4 ÷ 2 = 2 times; '
                'the surface would not follow the same rule.',
                'আয়তন = πr²h, গতিকে r দুগুণে 4 আৰু h আধাই 2 ৰে হৰণ, ফল 2 গুণ।')
    if tag == 'cone_scale':
        return ('Volume = ⅓πr²h, so doubling the radius multiplies the volume by 4 while the height stays the same; doubling '
                'the height instead would be needed for 2 times.',
                'আয়তন = ⅓πr²h, গতিকে r দুগুণ হ\'লে আয়তন 4 গুণ।')
    if tag == 'cubes_from_cube':
        return (f"Each small cube takes {n(x['small'])}³ = {n(x['small'] ** 3)} cm³ and the big one holds {n(x['big'])}³ = "
                f"{n(x['big'] ** 3)} cm³, so {n(x['big'] ** 3)} ÷ {n(x['small'] ** 3)} = {key} cubes fit.",
                f"সৰু ঘনক {n(x['small'] ** 3)} ঘন ছে.মি., ডাঙৰ {n(x['big'] ** 3)}, গতিকে {key} টা।")
    if tag == 'cubes_from_cuboid':
        d = x['d']
        return (f"The cuboid holds {n(d[0])} × {n(d[1])} × {n(d[2])} = {n(d[0] * d[1] * d[2])} cm³ and each cube "
                f"{n(x['small'] ** 3)} cm³, so {key} cubes fit.",
                f"আয়তঘন {n(d[0] * d[1] * d[2])} ঘন ছে.মি., প্ৰতিটো ঘনক {n(x['small'] ** 3)}, গতিকে {key} টা।")
    if tag == 'tank_litres':
        d = x['d']
        return (f"The volume is {n(d[0])} × {n(d[1])} × {n(d[2])} = {n(d[0] * d[1] * d[2])} m³, and a cubic metre holds "
                f"1000 litres, so the capacity is {key}.",
                f"আয়তন {n(d[0] * d[1] * d[2])} ঘন মি., 1 ঘন মি. = 1000 লিটাৰ, গতিকে {key}।")
    if tag == 'bullets':
        return (f"Each small sphere is ({n(x['small'])} ÷ {n(x['big'])})³ of the big one, so the count is "
                f"({n(x['big'])} ÷ {n(x['small'])})³ = {key}; the ratio of the radii has to be cubed.",
                f"গণনা = ({n(x['big'])} ÷ {n(x['small'])})³ = {key}।")
    if tag == 'ratio_cylinder_cone':
        return ('With the same base and height the cylinder is πr²h and the cone is ⅓πr²h, so the ratio is 3 : 1; the cone '
                'is the smaller of the two.', 'একে ভূমি আৰু উচ্চতাৰ বাবে চিলিণ্ডৰ : শংকু = 3 : 1।')
    if tag == 'ratio_cone_hemisphere_cylinder':
        return ('With r = h the cone is ⅓πr³, the hemisphere ⅔πr³ and the cylinder πr³, so the ratio is 1 : 2 : 3; the '
                'hemisphere sits between the other two.',
                'শংকু : অৰ্ধগোলক : চিলিণ্ডৰ = ⅓ : ⅔ : 1 = 1 : 2 : 3।')
    if tag == 'sphere_in_cube':
        return (f"The largest sphere has diameter equal to the side, so r = {n(x['a'] / 2)} cm and the volume is "
                f"(4/3) × 22/7 × {n(x['a'] / 2)}³ = {key}; the cube's own volume is larger.",
                f"r = {n(x['a'] / 2)} ছে.মি., গতিকে আয়তন = {key}।")
    raise SystemExit(f'no working for tag {tag}')


RULE_EN = ('These rows use the solid formulas: cube a³, 6a² and a√3, cuboid l × b × h and 2(lb + bh + hl), cylinder 2πrh, '
           '2πr(r + h) and πr²h, cone πrl, πr(r + l) and ⅓πr²h with l = √(r² + h²), sphere 4πr² and (4/3)πr³, hemisphere 2πr², '
           '3πr² and (2/3)πr³, all with π = 22/7. A cubic metre holds 1000 litres and a litre is 1000 cm³.')
RULE_AS = ('এই শাৰীবোৰত ঘন জ্যামিতিৰ সূত্ৰ ব্যৱহাৰ হয়: ঘনক a³, 6a² আৰু a√3; আয়তঘন l × b × h আৰু 2(lb + bh + hl); চিলিণ্ডৰ '
           '2πrh, 2πr(r + h) আৰু πr²h; শংকুৰ πrl, πr(r + l) আৰু ⅓πr²h য\'ত l = √(r² + h²); গোলকৰ 4πr² আৰু (4/3)πr³; '
           'অৰ্ধগোলকৰ 2πr², 3πr² আৰু (2/3)πr³ — π = 22/7। এঘন মিটাৰত 1000 লিটাৰ আৰু এঘন ছে.মি.ত 1 মিলিলিটাৰ।')


def main():
    base = '/tmp/b1284.json' if os.path.exists('/tmp/b1284.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    row = qs[74]
    if 'volume is 36π cm³' not in row['q']['en']:
        raise SystemExit('row 74: the volume text is not where it was expected')
    row['q']['en'] = row['q']['en'].replace('volume is 36π cm³', 'volume is 288π cm³')
    row['q']['as'] = row['q']['as'].replace('36π', '288π')
    if ' '.join(row['options'][1]['en'].split()) != '36π cm²':
        raise SystemExit('row 74: the keyed option is not where it was expected')
    row['options'][1]['en'] = '144π cm²'

    for i, q in enumerate(qs):
        tag, x = C.classify(q['q']['en'])
        kind, value = C.evaluate(tag, x)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        if kind == 'word':
            if value != key:
                raise SystemExit(f'row {i}: {value} does not match the key {key}')
        elif kind == 'ratio':
            parts = [p for p in value if p is not None]
            want = re.fullmatch(r'\s*(\d+)\s*:\s*(\d+)\s*(?::\s*(\d+)\s*)?', key)
            if not want or [C.Fraction(int(g)) for g in want.groups() if g] != parts:
                raise SystemExit(f'row {i}: {value} does not match the key {key}')
        elif kind == 'root':
            coef, rad = value
            want = C.option_value(key)
            if want is None or abs(float(coef) * float(rad) ** 0.5 - want) > 0.02:
                raise SystemExit(f'row {i}: {coef}√{rad} does not match the key {key}')
        else:
            want = C.option_value(key)
            if want is None or abs(float(value) - want) > max(0.02, 0.002 * abs(want)):
                raise SystemExit(f'row {i}: {float(value)} does not match the key {key}')

        work_en, work_as = working(tag, x, key)
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the formula above gives {key}, and {o} would come from a different formula "
                      f"or from the same formula with one measurement misused.")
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
