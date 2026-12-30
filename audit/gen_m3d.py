#!/usr/bin/env python3
"""Explanations for the mensuration 3D rows, written from each row's own dimensions."""
import json
import math
import re

P = 'data/exams/dhs-dme-technical/numerical-aptitude/algebra-geometry/mensuration-3d/question-001.json'
PI = 22 / 7
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'


def show(x):
    if isinstance(x, str):
        return x
    if abs(x - round(x)) < 5e-3:
        return str(int(round(x)))
    return f'{x:.2f}'.rstrip('0').rstrip('.')


def numkey(s):
    return re.sub(r'[^0-9.]', '', s.split(' ')[0])


def near(a, b):
    try:
        return abs(float(a) - float(b)) < 0.5
    except ValueError:
        return a == b


def cand_text(cands, opt):
    """What this wrong option actually is, or None when it is no quantity of the solid."""
    k = numkey(opt)
    for v, what in cands.items():
        if near(k, v):
            return what
    return None



AS_WHAT = {
    'the total surface area': 'মুঠ পৃষ্ঠকালি',
    'the volume': 'আয়তন',
    'the area of one face': 'এটা মুখৰ কালি',
    'four faces only': 'মাত্ৰ চাৰিটা মুখ',
    'the total length of the twelve edges': 'বাৰটা ধাৰৰ মুঠ দীঘ',
    'the perimeter of one face': 'এটা মুখৰ পৰিসীমা',
    'the curved surface area': 'বক্ৰ পৃষ্ঠকালি',
    'the area of one end': 'এটা মূৰৰ কালি',
    'the area of one circular end': 'এটা বৃত্তাকাৰ মূৰৰ কালি',
    'the circumference of the base': 'ভূমিৰ পৰিধি',
    'the circumference': 'পৰিধি',
    'the area of the base': 'ভূমিৰ কালি',
    'the area of one great circle': 'এটা মহাবৃত্তৰ কালি',
    'a hemisphere surface': 'অৰ্ধগোলকৰ পৃষ্ঠ',
    'the surface area': 'পৃষ্ঠকালি',
    'the surface of the whole sphere': 'সম্পূৰ্ণ গোলকৰ পৃষ্ঠ',
    'the curved surface only, without the flat circular face': 'মাত্ৰ বক্ৰ পৃষ্ঠ, সমতল বৃত্তাকাৰ মুখ নোহোৱাকৈ',
    'one circle only': 'মাত্ৰ এটা বৃত্ত',
    'a volume, not an area': 'আয়তন, কালি নহয়',
    'the volume of the whole sphere': 'সম্পূৰ্ণ গোলকৰ আয়তন',
    'half the sphere volume': 'গোলকৰ আধা আয়তন',
    'the volume of a hemisphere': 'অৰ্ধগোলকৰ আয়তন',
    'the volume of a cylinder of the same radius and height': 'একেই ব্যাসাৰ্ধ আৰু উচ্চতাৰ চিলিণ্ডাৰৰ আয়তন',
    'half of the cylinder volume': 'চিলিণ্ডাৰৰ আধা আয়তন',
    'twice the curved surface area': 'বক্ৰ পৃষ্ঠকালিৰ দুগুণ',
    'the base area times the height, forgetting the third': 'ভূমিৰ কালি × উচ্চতা, তৃতীয়াংশ পাহৰি',
    'a half instead of a third': 'তৃতীয়াংশৰ সলনি আধা',
    'the base area only': 'মাত্ৰ ভূমিৰ কালি',
    'the base times the length, forgetting the half': 'ভূমি × দীঘ, আধা পাহৰি',
    'the area of the triangular base only': 'মাত্ৰ ত্ৰিভুজীয় ভূমিৰ কালি',
    'a quarter instead of a half': 'আধাৰ সলনি চাৰিভাগৰ এভাগ',
    'the sum of base and height times the length': 'ভূমি আৰু উচ্চতাৰ যোগ × দীঘ',
    'the factor for the radius itself': 'ব্যাসাৰ্ধৰ নিজৰ গুণক',
    'the factor for the surface area': 'পৃষ্ঠকালিৰ গুণক',
    'the cube of the factor plus the factor': 'গুণকৰ ঘন যোগ গুণক',
    'the square of the ratio, which is the surface rule': 'অনুপাতৰ বৰ্গ, যি পৃষ্ঠৰ নিয়ম',
    'the ratio of the radii themselves': 'ব্যাসাৰ্ধৰ নিজৰ অনুপাত',
    'twice the right number': 'শুদ্ধ সংখ্যাৰ দুগুণ',
    'the diagonal of one face, not of the solid': 'এটা মুখৰ কৰ্ণ, ঘনবস্তুৰ নহয়',
    'three times the side': 'বাহুৰ তিনিগুণ',
    'the square of the side times √3': 'বাহুৰ বৰ্গ × √3',
    'the sum of the three dimensions': 'তিনিওটা মাপৰ যোগফল',
    'the diagonal of the base only': 'মাত্ৰ ভূমিৰ কৰ্ণ',
    'twice the sum of the three dimensions': 'তিনিওটা মাপৰ যোগফলৰ দুগুণ',
    'only half of the surface area': 'পৃষ্ঠকালিৰ মাত্ৰ আধা',
    'half the volume': 'আধা আয়তন',
    'the same number with the wrong unit': 'একেই সংখ্যা, কিন্তু ভুল একক',
}
KIND = {'the volume': 'vol', 'the volume of the whole sphere': 'vol', 'the volume of a hemisphere': 'vol',
        'the volume of a cylinder of the same radius and height': 'vol', 'half the sphere volume': 'vol',
        'half of the cylinder volume': 'vol', 'half the volume': 'vol', 'a volume, not an area': 'vol',
        'the total surface area': 'area', 'the curved surface area': 'area', 'the area of one face': 'area',
        'four faces only': 'area', 'the area of one end': 'area', 'the area of one circular end': 'area',
        'the area of the base': 'area', 'the area of one great circle': 'area', 'a hemisphere surface': 'area',
        'the surface area': 'area', 'the surface of the whole sphere': 'area',
        'the curved surface only, without the flat circular face': 'area', 'one circle only': 'area',
        'twice the curved surface area': 'area', 'the area of the triangular base only': 'area',
        'the base area only': 'area', 'only half of the surface area': 'area',
        'the total length of the twelve edges': 'len', 'the perimeter of one face': 'len',
        'the circumference of the base': 'len', 'the circumference': 'len',
        'the diagonal of one face, not of the solid': 'len', 'three times the side': 'len',
        'the sum of the three dimensions': 'len', 'the diagonal of the base only': 'len',
        'twice the sum of the three dimensions': 'len'}
UNIT = {'vol': 'cm³', 'area': 'cm²', 'len': 'cm'}

OUT = {}
for i, q in enumerate(qs):
    s = q['q']['en']
    key = q['options'][q['correct']]['en']
    wrongs = [(j, q['options'][j]['en']) for j in range(4) if j != q['correct']]
    if (m := re.search(r'diagonal of a cube of side (\d+) cm', s)):
        a = int(m.group(1))
        val = f'{a}√3'
        cands = {f'{a}√2': 'the diagonal of one face, not of the solid', f'{3 * a}': 'three times the side',
                 f'{a * a}√3': 'the square of the side times √3'}
        en = (f'A cube of side {a} cm has its space diagonal at side × √3 = {a}√3 cm, because the diagonal of the '
              f'base is {a}√2 and the height is {a}, so the square of the space diagonal is {a * a} × 2 + {a * a} = '
              f'{3 * a * a}. ')
        as_ = (f'{a} ছেমি বাহুৰ ঘনকৰ কৰ্ণ = বাহু × √3 = {a}√3 ছেমি, কাৰণ ভূমিৰ কৰ্ণ {a}√2 আৰু উচ্চতা {a}, '
               f'গতিকে কৰ্ণৰ বৰ্গ = {a * a} × 2 + {a * a} = {3 * a * a}। ')
    elif (m := re.search(r'diagonal of a cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)):
        l, b, h = map(int, m.groups())
        d = math.sqrt(l * l + b * b + h * h)
        val = show(d)
        cands = {l + b + h: 'the sum of the three dimensions', math.sqrt(l * l + b * b): 'the diagonal of the base only',
                 2 * (l + b + h): 'twice the sum of the three dimensions'}
        en = (f'The space diagonal of a cuboid is √(l² + b² + h²) = √({l * l} + {b * b} + {h * h}) = √{l * l + b * b + h * h} '
              f'= {show(d)} cm, which is longer than the base diagonal √({l * l} + {b * b}) = {show(math.sqrt(l * l + b * b))} '
              f'because the height is added to the square. ')
        as_ = (f'আয়তঘনকৰ কৰ্ণ = √(l² + b² + h²) = √({l * l} + {b * b} + {h * h}) = √{l * l + b * b + h * h} = '
               f'{show(d)} ছেমি, যি ভূমিৰ কৰ্ণ {show(math.sqrt(l * l + b * b))} তকৈ দীঘল, কাৰণ উচ্চতাৰ বৰ্গও যোগ হয়। ')
    elif (m := re.search(r'sphere of radius (\d+) cm is melted and recast into small spheres of radius (\d+) cm', s)):
        R, r = map(int, m.groups())
        n = (R / r) ** 3
        val = show(n)
        cands = {(R / r) ** 2: 'the square of the ratio, which is the surface rule',
                 R / r: 'the ratio of the radii themselves', n * 2: 'twice the right number'}
        en = (f'Melting keeps the total volume, and a sphere holds (4/3)πr³, so the number of small spheres is '
              f'(R/r)³ = ({R}/{r})³ = {show(n)}. The surface ratio (R/r)² = {show((R / r) ** 2)} is the wrong power to '
              f'use here, because volume, not surface, is what stays the same. ')
        as_ = (f'গলালে মুঠ আয়তন একেই থাকে, আৰু গোলকৰ আয়তন (4/3)πr³, গতিকে সৰু গোলকৰ সংখ্যা = (R/r)³ = '
               f'({R}/{r})³ = {show(n)}। পৃষ্ঠকালিৰ অনুপাত (R/r)² = {show((R / r) ** 2)} ইয়াত ব্যৱহাৰ কৰিব নালাগে, '
               f'কাৰণ আয়তনহে একে থাকে। ')
    elif (m := re.search(r'radius of a sphere is multiplied by (\d+), by what factor does its volume', s)):
        k = int(m.group(1))
        val = show(k ** 3)
        cands = {k: 'the factor for the radius itself', k * k: 'the factor for the surface area',
                 k ** 3 + k: 'the cube of the factor plus the factor'}
        en = (f'Volume of a sphere is (4/3)πr³, so multiplying the radius by {k} multiplies the volume by {k}³ = '
              f'{show(k ** 3)}. The surface would only go up by {k}² = {show(k * k)} because it carries r², and the '
              f'radius itself by {k}; the cube is what the volume follows. ')
        as_ = (f'গোলকৰ আয়তন (4/3)πr³, গতিকে ব্যাসাৰ্ধ {k} গুণ কৰিলে আয়তন {k}³ = {show(k ** 3)} গুণ হয়। পৃষ্ঠকালি '
               f'মাত্ৰ {k}² = {show(k * k)} গুণ বাঢ়ে, কাৰণ তাত r² আছে। ')
    elif (m := re.search(r'square pyramid with base side (\d+) cm and height (\d+) cm', s)):
        a, h = map(int, m.groups())
        val = show(a * a * h / 3)
        cands = {a * a * h: 'the base area times the height, forgetting the third',
                 a * a * h / 2: 'a half instead of a third', a * a: 'the base area only'}
        en = (f'A pyramid is one third of the prism on the same base, so its volume is (1/3) × base² × height = '
              f'(1/3) × {a}² × {h} = {show(a * a * h / 3)} cm³. The full {a * a * h} is the box that would hold it, and '
              f'the pyramid fills exactly a third of that box. ')
        as_ = (f'পিৰামিড একেই ভূমিৰ প্ৰিজমৰ এক তৃতীয়াংশ, গতিকে আয়তন = (1/3) × ভূমি² × উচ্চতা = (1/3) × {a}² × {h} = '
               f'{show(a * a * h / 3)} ঘন ছেমি। {a * a * h} হ\'ল সেয়া বাকচৰ আয়তন যাৰ এক তৃতীয়াংশ পিৰামিডে ভৰায়। ')
    elif (m := re.search(r'triangular prism whose triangular base has base (\d+) cm and height (\d+) cm, and whose length is (\d+) cm', s)):
        b, h, ln = map(int, m.groups())
        val = show(b * h * ln / 2)
        cands = {b * h * ln: 'the base times the length, forgetting the half',
                 b * h: 'the area of the triangular base only', b * h * ln / 4: 'a quarter instead of a half',
                 (b + h) * ln: 'the sum of base and height times the length'}
        en = (f'A prism is base area times length, and the triangular base is (1/2) × {b} × {h} = {show(b * h / 2)} cm², '
              f'so the volume is {show(b * h / 2)} × {ln} = {show(b * h * ln / 2)} cm³. Dropping the half gives '
              f'{b * h * ln}, which would be the volume of a box with a rectangular base. ')
        as_ = (f'প্ৰিজমৰ আয়তন = ভূমিৰ কালি × দীঘ, আৰু ত্ৰিভুজীয় ভূমিৰ কালি = (1/2) × {b} × {h} = {show(b * h / 2)} '
               f'বৰ্গ ছেমি, গতিকে আয়তন = {show(b * h / 2)} × {ln} = {show(b * h * ln / 2)} ঘন ছেমি। ')
    elif (m := re.search(r'hemisphere of radius (\d+) cm', s)):
        r = int(m.group(1))
        if 'volume' in s:
            val = show(2 * PI * r ** 3 / 3)
            cands = {4 * PI * r ** 3 / 3: 'the volume of the whole sphere', 3 * PI * r * r: 'the total surface area',
                     2 * PI * r * r: 'the curved surface only'}
            en = (f'A hemisphere is half a sphere, so its volume is half of (4/3)πr³, that is (2/3)πr³ = '
                  f'(2/3) × 22/7 × {r}³ = {show(2 * PI * r ** 3 / 3)} cm³. The whole sphere would be '
                  f'{show(4 * PI * r ** 3 / 3)}, exactly twice this. ')
            as_ = (f'অৰ্ধগোলক গোলকৰ আধা, গতিকে আয়তন = (2/3)πr³ = (2/3) × 22/7 × {r}³ = '
                   f'{show(2 * PI * r ** 3 / 3)} ঘন ছেমি। সম্পূৰ্ণ গোলকৰ আয়তন {show(4 * PI * r ** 3 / 3)}, ইয়াৰ দুগুণ। ')
        else:
            val = show(3 * PI * r * r)
            cands = {2 * PI * r * r: 'the curved surface only, without the flat circular face',
                     4 * PI * r * r: 'the surface of the whole sphere', PI * r * r: 'one circle only',
                     2 * PI * r ** 3 / 3: 'a volume, not an area'}
            en = (f'A hemisphere has a curved half-sphere of 2πr² and one flat circle of πr², so its total surface is '
                  f'3πr² = 3 × 22/7 × {r}² = {show(3 * PI * r * r)} cm². Taking only 2πr² = {show(2 * PI * r * r)} '
                  f'leaves the flat face out of the count. ')
            as_ = (f'অৰ্ধগোলকৰ বক্ৰ পৃষ্ঠ 2πr² আৰু এটা সমতল বৃত্ত πr², গতিকে মুঠ পৃষ্ঠকালি = 3πr² = 3 × 22/7 × {r}² = '
                   f'{show(3 * PI * r * r)} বৰ্গ ছেমি। মাত্ৰ 2πr² = {show(2 * PI * r * r)} ল\'লে সমতল মুখটো বাদ পৰে। ')
    elif (m := re.search(r'sphere of radius (\d+) cm', s)):
        r = int(m.group(1))
        if 'volume' in s:
            val = show(4 * PI * r ** 3 / 3)
            cands = {4 * PI * r * r: 'the surface area', 2 * PI * r ** 3 / 3: 'the volume of a hemisphere',
                     PI * r ** 3 * 4 / 3 / 2: 'half the sphere volume'}
            en = (f'The volume of a sphere is (4/3)πr³ = (4/3) × 22/7 × {r}³ = {show(4 * PI * r ** 3 / 3)} cm³. The '
                  f'value {show(4 * PI * r * r)} is the surface area, which is measured in square centimetres, and '
                  f'{show(2 * PI * r ** 3 / 3)} would be only the hemisphere. ')
            as_ = (f'গোলকৰ আয়তন = (4/3)πr³ = (4/3) × 22/7 × {r}³ = {show(4 * PI * r ** 3 / 3)} ঘন ছেমি। '
                   f'{show(4 * PI * r * r)} হ\'ল পৃষ্ঠকালি, বৰ্গ ছেমিত, আৰু {show(2 * PI * r ** 3 / 3)} মাত্ৰ অৰ্ধগোলকৰহে। ')
        else:
            val = show(4 * PI * r * r)
            cands = {PI * r * r: 'the area of one great circle', 2 * PI * r * r: 'a hemisphere surface',
                     4 * PI * r ** 3 / 3: 'the volume', 2 * PI * r: 'the circumference'}
            en = (f'The surface of a sphere is 4πr² = 4 × 22/7 × {r}² = {show(4 * PI * r * r)} cm², which is four '
                  f'times the area of one great circle, {show(PI * r * r)}. The value {show(4 * PI * r ** 3 / 3)} is the '
                  f'volume of this sphere, so it carries cubic units and cannot be a surface. ')
            as_ = (f'গোলকৰ পৃষ্ঠকালি = 4πr² = 4 × 22/7 × {r}² = {show(4 * PI * r * r)} বৰ্গ ছেমি, যি এটা মহাবৃত্তৰ '
                   f'কালি {show(PI * r * r)} ৰ চাৰিগুণ। {show(4 * PI * r ** 3 / 3)} হ\'ল এই গোলকৰ আয়তন, ঘন এককত। ')
    elif (m := re.search(r'cone of radius (\d+) cm and (height|slant height) (\d+) cm', s)):
        r, kind, x = int(m.group(1)), m.group(2), int(m.group(3))
        if kind == 'height':
            val = show(PI * r * r * x / 3)
            cands = {PI * r * r * x: 'the volume of a cylinder of the same radius and height',
                     PI * r * math.hypot(r, x): 'the curved surface area', PI * r * r: 'the area of the base',
                     PI * r * r * x / 2: 'half of the cylinder volume'}
            en = (f'A cone is one third of the cylinder on the same base, so its volume is (1/3)πr²h = '
                  f'(1/3) × 22/7 × {r}² × {x} = {show(PI * r * r * x / 3)} cm³. The cylinder value '
                  f'{show(PI * r * r * x)} is three times this, and the cone fills exactly a third of it. ')
            as_ = (f'শংকু একেই ভূমিৰ চিলিণ্ডাৰৰ এক তৃতীয়াংশ, গতিকে আয়তন = (1/3)πr²h = (1/3) × 22/7 × {r}² × {x} = '
                   f'{show(PI * r * r * x / 3)} ঘন ছেমি। চিলিণ্ডাৰৰ মান {show(PI * r * r * x)} ইয়াৰ তিনি গুণ। ')
        else:
            val = show(PI * r * x)
            cands = {2 * PI * r * x: 'twice the curved surface area', PI * r * r: 'the area of the base',
                     PI * r * r * x / 3: 'a volume, not an area', 2 * PI * r: 'the circumference of the base'}
            en = (f'The curved surface of a cone is πrl with l the slant height, so here it is 22/7 × {r} × {x} = '
                  f'{show(PI * r * x)} cm². The slant height is already given, so no Pythagoras step is needed; using '
                  f'2πrl would double the answer. ')
            as_ = (f'শংকুৰ বক্ৰ পৃষ্ঠকালি = πrl, য\'ত l হেলনীয়া উচ্চতা, গতিকে ইয়াত 22/7 × {r} × {x} = '
                   f'{show(PI * r * x)} বৰ্গ ছেমি। হেলনীয়া উচ্চতা দিয়েই আছে, পাইথাগৰাছ নালাগে। ')
    elif (m := re.search(r'cylinder of radius (\d+) cm and height (\d+) cm', s)):
        r, h = map(int, m.groups())
        if 'curved surface' in s:
            val = show(2 * PI * r * h)
            cands = {PI * r * r * h: 'the volume', PI * r * r: 'the area of one circular end',
                     2 * PI * r * (h + r): 'the total surface area', 2 * PI * r: 'the circumference'}
            en = (f'The curved surface of a cylinder unrolls into a rectangle of width 2πr = {show(2 * PI * r)} cm and '
                  f'height {h} cm, so its area is 2πrh = 2 × 22/7 × {r} × {h} = {show(2 * PI * r * h)} cm². The volume '
                  f'{show(PI * r * r * h)} is a cubic quantity and the total surface would add both circular ends. ')
            as_ = (f'চিলিণ্ডাৰৰ বক্ৰ পৃষ্ঠ মেলি দিলে 2πr = {show(2 * PI * r)} ছেমি প্ৰস্থ আৰু {h} ছেমি উচ্চতাৰ আয়ত হয়, '
                   f'গতিকে কালি = 2πrh = 2 × 22/7 × {r} × {h} = {show(2 * PI * r * h)} বৰ্গ ছেমি। ')
        else:
            val = show(PI * r * r * h)
            cands = {2 * PI * r * h: 'the curved surface area', PI * r * r: 'the area of one end',
                     2 * PI * r * (h + r): 'the total surface area', 2 * PI * r: 'the circumference of the base'}
            en = (f'The volume of a cylinder is the base area times the height, πr²h = 22/7 × {r}² × {h} = '
                  f'{show(PI * r * r * h)} cm³. The value {show(2 * PI * r * h)} is the curved surface, an area, and '
                  f'{show(PI * r * r)} is only the circular base. ')
            as_ = (f'চিলিণ্ডাৰৰ আয়তন = ভূমিৰ কালি × উচ্চতা = πr²h = 22/7 × {r}² × {h} = {show(PI * r * r * h)} ঘন ছেমি। '
                   f'{show(2 * PI * r * h)} হ\'ল বক্ৰ পৃষ্ঠকালি, আৰু {show(PI * r * r)} মাত্ৰ বৃত্তাকাৰ ভূমি। ')
    elif (m := re.search(r'cuboid of dimensions (\d+) cm × (\d+) cm × (\d+) cm', s)):
        l, b, h = map(int, m.groups())
        v, tsa = l * b * h, 2 * (l * b + b * h + h * l)
        if 'volume' in s:
            val = show(v)
            cands = {tsa: 'the total surface area', l + b + h: 'the sum of the three dimensions',
                     l * b: 'the area of one face', v // 2 if v % 2 == 0 else v / 2: 'half the volume'}
            en = (f'The volume of a cuboid is length × breadth × height = {l} × {b} × {h} = {v} cm³. The value {tsa} '
                  f'is the total surface area, which is the sum of the six faces and carries square units, and '
                  f'{l + b + h} is only the sum of the three edges. ')
            as_ = (f'আয়তঘনকৰ আয়তন = দীঘ × প্ৰস্থ × উচ্চতা = {l} × {b} × {h} = {v} ঘন ছেমি। {tsa} হ\'ল মুঠ পৃষ্ঠকালি, '
                   f'ছয়টা মুখৰ যোগফল, বৰ্গ এককত। ')
        else:
            val = show(tsa)
            cands = {v: 'the volume', l * b + b * h + h * l: 'only half of the surface area',
                     2 * (l + b + h): 'twice the sum of the three dimensions', l * b: 'the area of one face'}
            en = (f'The total surface of a cuboid is 2(lb + bh + hl) = 2({l}×{b} + {b}×{h} + {h}×{l}) = '
                  f'2({l * b} + {b * h} + {h * l}) = {tsa} cm². The value {v} is the volume, and {l * b + b * h + h * l} '
                  f'is the sum before doubling, so it counts only three of the six faces. ')
            as_ = (f'আয়তঘনকৰ মুঠ পৃষ্ঠকালি = 2(lb + bh + hl) = 2({l}×{b} + {b}×{h} + {h}×{l}) = '
                   f'2({l * b} + {b * h} + {h * l}) = {tsa} বৰ্গ ছেমি। {v} হ\'ল আয়তন, আৰু {l * b + b * h + h * l} '
                   f'দুগুণ কৰাৰ আগৰ যোগফল, অৰ্থাৎ মাত্ৰ তিনিটা মুখ। ')
    elif (m := re.search(r'cube of side (\d+) cm', s)):
        a = int(m.group(1))
        if 'volume' in s:
            val = show(a ** 3)
            cands = {6 * a * a: 'the total surface area', a * a: 'the area of one face',
                     12 * a: 'the total length of the twelve edges', 4 * a: 'the perimeter of one face'}
            en = (f'The volume of a cube is side³ = {a}³ = {a ** 3} cm³. The value {6 * a * a} is the total surface '
                  f'area, {a * a} is one face, and {12 * a} is the total edge length; only the cube of the side gives '
                  f'the space inside. ')
            as_ = (f'ঘনকৰ আয়তন = বাহু³ = {a}³ = {a ** 3} ঘন ছেমি। {6 * a * a} হ\'ল মুঠ পৃষ্ঠকালি, {a * a} এটা মুখ, '
                   f'{12 * a} মুঠ ধাৰৰ দীঘ; ভিতৰৰ ঠাই কেৱল বাহুৰ ঘনে দিয়ে। ')
        else:
            val = show(6 * a * a)
            cands = {a ** 3: 'the volume', a * a: 'the area of one face', 4 * a * a: 'four faces only',
                     12 * a: 'the total length of the twelve edges'}
            en = (f'A cube has six equal square faces, so its total surface is 6 × side² = 6 × {a}² = {6 * a * a} cm². '
                  f'The value {a ** 3} is the volume and {a * a} is a single face; four faces would give only '
                  f'{4 * a * a}. ')
            as_ = (f'ঘনকৰ ছয়টা সমান বৰ্গ মুখ, গতিকে মুঠ পৃষ্ঠকালি = 6 × বাহু² = 6 × {a}² = {6 * a * a} বৰ্গ ছেমি। '
                   f'{a ** 3} হ\'ল আয়তন আৰু {a * a} এটা মুখ; চাৰিটা মুখে মাত্ৰ {4 * a * a} দিয়ে। ')
    else:
        raise SystemExit(f'unparsed {i}: {s}')

    # the derivation alone; the wrong-option list below names the rest
    en = en.split('. ')[0] + '. '
    as_ = as_.split('। ')[0] + '। '
    dim = 'cm³' if ('volume' in s.lower() or 'factor' in s or 'recast' in s) else ('cm' if 'diagonal' in s else 'cm²')
    if 'factor does its volume' in s or 'how many small spheres' in s:
        dim = ''
    # each wrong option named by the quantity it actually is, or stated to be none
    hit, miss = [], []
    for j, o in wrongs:
        # the right number printed with the wrong unit is its own trap
        what = 'the same number with the wrong unit' if (numkey(o) and near(numkey(o), val) and
                                                         any(u in o for u in ('cm²', 'cm³')) and dim
                                                         and (('cm³' if dim == 'cm³' else 'cm²' if dim == 'cm²' else 'cm') not in o)) else cand_text(cands, o)
        (hit if what else miss).append((j, o, what))
    ans_kind = 'vol' if dim == 'cm³' else 'area' if dim == 'cm²' else 'len' if dim == 'cm' else ''
    if hit:
        def unit_note(o, what):
            u = 'cm³' if 'cm³' in o else 'cm²' if 'cm²' in o else 'cm' if o.endswith('cm') else ''
            k = KIND.get(what)
            if u and k and ans_kind and k != ans_kind:
                return f', and the unit {u} does not fit {UNIT[k]}'
            return ''
        en += 'The wrong choices are other quantities of the same solid: ' + '; '.join(
            f'option {L[j]}, {o}, is {what}{unit_note(o, what)}' for j, o, what in hit) + '. '
        as_ += 'ভুল বাছনিবোৰ একেই ঘনবস্তুৰ আন মান: ' + '; '.join(
            f'বিকল্প {L[j]} ({o}) — {AS_WHAT.get(what, what)}' for j, o, what in hit) + '। '
    if miss:
        one = len(miss) == 1
        en += ('The remaining choice — ' if one else 'The rest — ') + ', '.join(
            f'option {L[j]} ({o})' for j, o, _ in miss) + (
            ' — is not any length, area or volume of this solid. ' if one
            else ' — are not any length, area or volume of this solid. ')
        as_ += ('বাকী বাছনি — ' if one else 'বাকীবোৰ — ') + ', '.join(
            f'বিকল্প {L[j]} ({o})' for j, o, _ in miss) + ' — এই ঘনবস্তুৰ কোনো দীঘ, কালি বা আয়তন নহয়। '
    en += f'Check: putting these numbers into the formula again gives {val}.'
    as_ += f'পৰীক্ষা: দিয়া মাপেৰে হিচাপ কৰিলে {val} পোৱা যায়।'
    OUT[str(i)] = (en, as_)

json.dump(OUT, open('audit/expl-m3d-1368.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}), len({v[1] for v in OUT.values()}))
for i in (0, 1, 12, 28, 44, 58, 61, 64, 68):
    print(i, '|', OUT[str(i)][0][:300])
    print('   AS:', OUT[str(i)][1][:150])
