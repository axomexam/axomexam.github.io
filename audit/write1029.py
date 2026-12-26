"""Batch 1029: rebuild every surface area and volume explanation from the row's own figures."""
import json
import sys
from fractions import Fraction
from math import isqrt, sqrt

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/surface-area-volume-3d/question-001.json'
PI = Fraction(22, 7)


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % round(float(v), 2)).rstrip('0').rstrip('.')


def calc(kind, a):
    a = [Fraction(str(x)) for x in a]
    if kind == 'cube_volume':
        s = a[0]
        return s ** 3
    if kind == 'cube_surface':
        return 6 * a[0] ** 2
    if kind == 'cuboid_volume':
        return a[0] * a[1] * a[2]
    if kind == 'cuboid_surface':
        l, b, h = a
        return 2 * (l * b + b * h + h * l)
    if kind == 'cylinder_volume':
        r, h = a
        return PI * r * r * h
    if kind == 'cylinder_surface':
        r, h = a
        return 2 * PI * r * (r + h)
    if kind == 'cylinder_curved':
        r, h = a
        return 2 * PI * r * h
    if kind == 'sphere_surface':
        return 4 * PI * a[0] ** 2
    if kind == 'sphere_volume':
        return Fraction(4, 3) * PI * a[0] ** 3
    if kind == 'cone_volume':
        r, h = a
        return Fraction(1, 3) * PI * r * r * h
    if kind == 'cone_curved':
        r, h = a
        return PI * r * exact_root(r * r + h * h, 2)
    if kind == 'cone_total':
        r, h = a
        l = exact_root(r * r + h * h, 2)
        return PI * r * (l + r)
    if kind == 'hemisphere_volume':
        return Fraction(2, 3) * PI * a[0] ** 3
    if kind == 'hemisphere_surface':
        return 3 * PI * a[0] ** 2
    if kind == 'cuboid_diagonal':
        l, b, h = a
        return exact_root(l * l + b * b + h * h, 2)
    if kind == 'cube_edge_from_volume':
        return exact_root(a[0], 3)
    if kind == 'cube_edge_from_surface':
        return exact_root(a[0] / 6, 2)
    if kind == 'cylinder_radius_from_volume':
        v, h = a
        return exact_root(v / (PI * h), 2)
    if kind == 'cuboid_volume_from_area':
        return a[0] * a[1]
    if kind == 'cylinder_capacity_litres':
        return a[0] / 1000
    raise SystemExit('unknown kind %s' % kind)


def exact_root(v, k):
    num, den = v.numerator, v.denominator
    def r(n):
        lo, hi = 0, int(round(n ** (1.0 / k))) + 2
        while lo < hi:
            mid = (lo + hi) // 2
            if mid ** k < n:
                lo = mid + 1
            else:
                hi = mid
        return lo if lo ** k == n else None
    a, b = r(num), r(den)
    if a is None or b is None:
        raise SystemExit('no exact root of %s' % v)
    return Fraction(a, b)


def build(kind, a, key):
    a = [Fraction(str(x)) for x in a]
    if kind == 'cube_volume':
        s = a[0]
        return ('A cube has equal edges, so its volume is one edge used as a factor three times.',
                'ঘনৰ আটাইবোৰ কাষ সমান, গতিকে আয়তন = এটা কাষ তিনিবাৰ উৎপাদক হিচাপে।',
                '%s x %s x %s = %s' % (show(s), show(s), show(s), show(s ** 3)),
                'Adding three edges (%s) gives a length, not a volume.' % show(3 * s),
                'তিনিটা কাষ যোগ কৰিলে (%s) দীঘ ওলায়, আয়তন নহয়।' % show(3 * s),
                '%s x %s = %s' % (show(s * s), show(s), show(s ** 3)))
    if kind == 'cube_surface':
        s = a[0]
        return ('A cube carries six equal square faces, so the total is six times one face.',
                'ঘনত ছয়টা সমান বৰ্গ মুখ থাকে, গতিকে মুঠ = এক মুখৰ ছয় গুণ।',
                '6 x %s x %s = %s' % (show(s), show(s), show(6 * s * s)),
                'Four faces (%s) is an open box without top and bottom, not the whole cube.' % show(4 * s * s),
                'চাৰিটা মুখ (%s) ওপৰ-তল নোহোৱা বাকচ, গোটেই ঘন নহয়।' % show(4 * s * s),
                '%s / 6 = %s; %s x %s = %s' % (show(6 * s * s), show(s * s), show(s), show(s), show(s * s)))
    if kind == 'cuboid_volume':
        l, b, h = a
        return ('A cuboid volume is the base rectangle multiplied by the height.',
                'আয়তীয় ঘনকৰ আয়তন = ভূমিৰ আয়ত x উচ্চতা।',
                '%s x %s = %s; %s x %s = %s' % (show(l), show(b), show(l * b), show(l * b), show(h),
                                                show(l * b * h)),
                'Adding the three edges (%s) treats a volume as a length.' % show(l + b + h),
                'তিনিওটা কাষ যোগ কৰিলে (%s) আয়তন নহৈ দীঘ ওলায়।' % show(l + b + h),
                '%s / %s = %s; %s / %s = %s' % (show(l * b * h), show(h), show(l * b), show(l * b), show(b), show(l)))
    if kind == 'cuboid_surface':
        l, b, h = a
        return ('A cuboid has three pairs of matching faces, so each pair is counted twice.',
                'আয়তীয় ঘনকত তিনি যোৰ একে মুখ থাকে, গতিকে প্ৰতিটো যোৰ দুবাৰ গণা হয়।',
                '2 x (%s x %s + %s x %s + %s x %s) = %s' % (
                    show(l), show(b), show(b), show(h), show(h), show(l), show(calc(kind, a))),
                'Taking the three faces once (%s) forgets the opposite face of each pair.' % show(
                    l * b + b * h + h * l),
                'তিনিটা মুখ এবাৰ ললে (%s) প্ৰতিটো যোৰৰ বিপৰীত মুখ পাহৰি যায়।' % show(l * b + b * h + h * l),
                '%s / 2 = %s' % (show(calc(kind, a)), show((l * b + b * h + h * l))))
    if kind == 'cylinder_volume':
        r, h = a
        return ('A cylinder is a circle carried up through the height, so the base area is multiplied by the height.',
                'চুঙা = বৃত্তটো উচ্চতাৰ মাজেৰে টনা, গতিকে ভূমিৰ কালি x উচ্চতা।',
                '%s x %s x %s x %s = %s' % ('22/7', show(r), show(r), show(h), show(PI * r * r * h)),
                'Using the diameter as the radius (%s) multiplies the volume four times over.' % show(
                    PI * (2 * r) ** 2 * h),
                'ব্যাসক ব্যাসাৰ্ধ ধৰিলে (%s) আয়তন চাৰিগুণ হৈ যায়।' % show(PI * (2 * r) ** 2 * h),
                '%s / %s = %s; %s x 7 / 22 / %s = %s' % (
                    show(PI * r * r * h), show(h), show(PI * r * r), show(PI * r * r * h), show(r * r), '1'))
    if kind == 'cylinder_surface':
        r, h = a
        return ('The total surface of a cylinder is the two circular ends plus the curved band.',
                'চুঙাৰ মুঠ পৃষ্ঠ = দুটা বৃত্তীয় মুখ যোগ বক্ৰ পৃষ্ঠ।',
                '2 x 22/7 x %s x (%s + %s) = %s' % (show(r), show(r), show(h), show(2 * PI * r * (r + h))),
                'The curved band alone (%s) leaves both ends open.' % show(2 * PI * r * h),
                'কেৱল বক্ৰ পৃষ্ঠ (%s) ললে দুয়ো মুখ খোলা থাকি যায়।' % show(2 * PI * r * h),
                '%s + %s = %s' % (show(2 * PI * r * h), show(2 * PI * r * r), show(2 * PI * r * (r + h))))
    if kind == 'cylinder_curved':
        r, h = a
        return ('The curved band opens into a rectangle whose sides are the circumference and the height.',
                'বক্ৰ পৃষ্ঠ মেলিলে এটা আয়ত হয়, যাৰ বাহু পৰিধি আৰু উচ্চতা।',
                '2 x 22/7 x %s x %s = %s' % (show(r), show(h), show(2 * PI * r * h)),
                'Adding the two ends (%s) gives the total surface, not the curved one.' % show(2 * PI * r * (r + h)),
                'দুয়ো মুখ যোগ কৰিলে (%s) বক্ৰ নহৈ মুঠ পৃষ্ঠ ওলায়।' % show(2 * PI * r * (r + h)),
                '%s / (2 x 22/7 x %s) = %s' % (show(2 * PI * r * h), show(r), show(h)))
    if kind == 'sphere_surface':
        r = a[0]
        return ('A sphere shows four circles of its own radius on its surface.',
                'গোলকৰ পৃষ্ঠত নিজৰ ব্যাসাৰ্ধৰ চাৰিটা বৃত্ত থাকে।',
                '4 x 22/7 x %s x %s = %s' % (show(r), show(r), show(4 * PI * r * r)),
                'One circle (%s) counts a single cross-section, not the curved surface.' % show(PI * r * r),
                'এটা বৃত্ত (%s) ললে এক কটা কাষহে গণা হয়, বক্ৰ পৃষ্ঠ নহয়।' % show(PI * r * r),
                '%s / 4 / (22/7) = %s' % (show(4 * PI * r * r), show(r * r)))
    if kind == 'sphere_volume':
        r = a[0]
        return ('The volume of a sphere is four thirds of pi times the cube of the radius.',
                'গোলকৰ আয়তন = 4/3 x 22/7 x ব্যাসাৰ্ধৰ ঘন।',
                '4/3 x 22/7 x %s x %s x %s = %s' % (show(r), show(r), show(r), show(calc(kind, a))),
                'Using the square instead of the cube (%s) leaves a length in the answer.' % show(
                    Fraction(4, 3) * PI * r * r),
                'ঘনৰ সলনি বৰ্গ ললে (%s) উত্তৰত দীঘ থাকি যায়।' % show(Fraction(4, 3) * PI * r * r),
                '%s x 3 / 4 x 7 / 22 = %s' % (show(calc(kind, a)), show(r ** 3)))
    if kind == 'cone_volume':
        r, h = a
        return ('A cone fills one third of the cylinder that has the same base and height.',
                'শংকুৱে একেই ভূমি আৰু উচ্চতাৰ চুঙাৰ তিনি ভাগৰ এভাগ পূৰ কৰে।',
                '1/3 x 22/7 x %s x %s x %s = %s' % (show(r), show(r), show(h), show(calc(kind, a))),
                'Without the one third (%s) the result is the whole cylinder, not the cone.' % show(PI * r * r * h),
                'এক-তৃতীয়াংশ নললে (%s) শংকু নহৈ গোটেই চুঙাৰ ফল ওলায়।' % show(PI * r * r * h),
                '%s x 3 = %s' % (show(calc(kind, a)), show(PI * r * r * h)))
    if kind == 'cone_curved':
        r, h = a
        l = exact_root(r * r + h * h, 2)
        return ('The curved surface needs the slant height, which is the hypotenuse of the radius and the height.',
                'বক্ৰ পৃষ্ঠৰ বাবে হেলন উচ্চতা লাগে, যি ব্যাসাৰ্ধ আৰু উচ্চতাৰ কৰ্ণ।',
                '%s x %s + %s x %s = %s; %s x 22/7 x %s x %s = %s' % (
                    show(r), show(r), show(h), show(h), show(l * l), '22/7', show(r), show(l),
                    show(PI * r * l)),
                'Using the height instead of the slant (%s) shortens the surface.' % show(PI * r * h),
                'হেলনৰ সলনি উচ্চতা ললে (%s) পৃষ্ঠ সৰু হয়।' % show(PI * r * h),
                '%s x %s = %s' % (show(l - r), show(l + r), show(h * h)))
    if kind == 'cone_total':
        r, h = a
        l = exact_root(r * r + h * h, 2)
        return ('The total surface of a cone is the curved surface plus the circular base.',
                'শংকুৰ মুঠ পৃষ্ঠ = বক্ৰ পৃষ্ঠ যোগ বৃত্তীয় ভূমি।',
                '%s x 22/7 x %s x (%s + %s) = %s' % ('22/7', show(r), show(l), show(r), show(PI * r * (l + r))),
                'The curved surface alone (%s) leaves the base out.' % show(PI * r * l),
                'কেৱল বক্ৰ পৃষ্ঠ (%s) ললে ভূমি বাদ পৰে।' % show(PI * r * l),
                '%s + %s = %s' % (show(PI * r * l), show(PI * r * r), show(PI * r * (l + r))))
    if kind == 'hemisphere_volume':
        r = a[0]
        return ('A hemisphere is half the sphere of the same radius, and the volume is halved with it.',
                'অৰ্ধগোলক একেই ব্যাসাৰ্ধৰ গোলকৰ আধা, আয়তনো আধা হয়।',
                '2/3 x 22/7 x %s x %s x %s = %s' % (show(r), show(r), show(r), show(calc(kind, a))),
                'The full sphere (%s) is twice the hemisphere.' % show(Fraction(4, 3) * PI * r ** 3),
                'পূৰ্ণ গোলক (%s) অৰ্ধগোলকৰ দুগুণ।' % show(Fraction(4, 3) * PI * r ** 3),
                '%s x 2 = %s' % (show(calc(kind, a)), show(Fraction(4, 3) * PI * r ** 3)))
    if kind == 'hemisphere_surface':
        r = a[0]
        return ('A hemisphere has a curved half sphere plus a flat circular base, which makes three circles in all.',
                'অৰ্ধগোলকত আধা গোলকৰ বক্ৰ পৃষ্ঠ আৰু সমান বৃত্তীয় ভূমি থাকে, গোটেই তিনি বৃত্ত।',
                '3 x 22/7 x %s x %s = %s' % (show(r), show(r), show(3 * PI * r * r)),
                'Two circles (%s) is the open bowl without its base.' % show(2 * PI * r * r),
                'দুটা বৃত্ত (%s) ললে ভূমি নোহোৱা বাটি হয়।' % show(2 * PI * r * r),
                '%s + %s = %s' % (show(2 * PI * r * r), show(PI * r * r), show(3 * PI * r * r)))
    if kind == 'cuboid_diagonal':
        l, b, h = a
        d = exact_root(l * l + b * b + h * h, 2)
        return ('The diagonal is the square root of the three squared edges added together.',
                'কৰ্ণ = তিনি কাষৰ বৰ্গৰ যোগফলৰ বৰ্গমূল।',
                '%s x %s + %s x %s + %s x %s = %s; √%s = %s' % (
                    show(l), show(l), show(b), show(b), show(h), show(h), show(l * l + b * b + h * h),
                    show(l * l + b * b + h * h), show(d)),
                'Adding the edges and taking the root (%s) skips the squaring.' % ('%.2f' % sqrt(l + b + h)),
                'কাষ যোগ কৰি মূল ললে (%s) বৰ্গ কৰা নহয়।' % ('%.2f' % sqrt(l + b + h)),
                '%s x %s = %s' % (show(d), show(d), show(l * l + b * b + h * h)))
    if kind == 'cube_edge_from_volume':
        v = a[0]
        s = exact_root(v, 3)
        return ('The edge is the cube root of the volume, because a cube multiplies one edge three times.',
                'কাষ = আয়তনৰ ঘনমূল, কাৰণ ঘনত এটা কাষ তিনিবাৰ পূৰণ হয়।',
                '%s x %s x %s = %s' % (show(s), show(s), show(s), show(v)),
                'Halving the volume (%s) is the square-root habit and gives no cube.' % show(v / 2),
                'আয়তন আধা কৰিলে (%s) বৰ্গমূলৰ অভ্যাস, ঘন নহয়।' % show(v / 2),
                '%s / %s = %s' % (show(v), show(s * s), show(s)))
    if kind == 'cube_edge_from_surface':
        v = a[0]
        s = exact_root(v / 6, 2)
        return ('One face is the surface divided by six, and the edge is the root of that face.',
                'এটা মুখ = পৃষ্ঠ / 6, আৰু কাষ = সেই মুখৰ মূল।',
                '%s / 6 = %s; √%s = %s' % (show(v), show(v / 6), show(v / 6), show(s)),
                'Dividing by four instead (%s) counts the wrong number of faces, and its root is not a whole number.' % (
                    '%.2f' % sqrt(v / 4)),
                'চাৰিৰে হৰণ কৰিলে (%s) মুখৰ সংখ্যা ভুল হয় আৰু তাৰ মূল পূৰ্ণ সংখ্যা নহয়।' % ('%.2f' % sqrt(v / 4)),
                '6 x %s x %s = %s' % (show(s), show(s), show(v)))
    if kind == 'cylinder_radius_from_volume':
        v, h = a
        r = exact_root(v / (PI * h), 2)
        return ('The volume divided by pi and the height leaves the square of the radius.',
                'আয়তনক 22/7 আৰু উচ্চতাৰে হৰণ কৰিলে ব্যাসাৰ্ধৰ বৰ্গ থাকে।',
                '%s / (22/7 x %s) = %s; √%s = %s' % (show(v), show(h), show(v / (PI * h)),
                                                     show(v / (PI * h)), show(r)),
                'Dividing by the height alone (%s) leaves pi in the square and changes the answer.' % (
                    '%.2f' % sqrt(v / h)),
                'কেৱল উচ্চতাৰে হৰণ কৰিলে (%s) বৰ্গত 22/7 থাকি উত্তৰ সলনি হয়।' % ('%.2f' % sqrt(v / h)),
                '22/7 x %s x %s x %s = %s' % (show(r), show(r), show(h), show(v)))
    if kind == 'cuboid_volume_from_area':
        area, h = a
        return ('A cuboid volume is the base area multiplied by the height, so the base need not be split again.',
                'আয়তীয় ঘনকৰ আয়তন = ভূমিৰ কালি x উচ্চতা, গতিকে ভূমি পুনৰ ভাগ কৰিব নালাগে।',
                '%s x %s = %s' % (show(area), show(h), show(area * h)),
                'Dividing by the height instead (%s) shrinks the solid to a face.' % show(area / h),
                'উচ্চতাৰে হৰণ কৰিলে (%s) ঘনক এটা মুখলৈ সৰু হয়।' % show(area / h),
                '%s / %s = %s' % (show(area * h), show(h), show(area)))
    if kind == 'cylinder_capacity_litres':
        v = a[0]
        return ('One litre is a thousand cubic centimetres, so a volume in cubic centimetres is divided by a thousand.',
                'এক লিটাৰ = এক হাজাৰ ঘন ছেন্টিমিটাৰ, গতিকে ঘন ছেন্টিমিটাৰক হাজাৰেৰে হৰণ কৰা হয়।',
                '%s / 1000 = %s litres' % (show(v), show(v / 1000)),
                'Dividing by a hundred (%s) is the metre to centimetre step, not the litre step.' % show(v / 100),
                'এশৰে হৰণ কৰিলে (%s) মিটাৰ-ছেন্টিমিটাৰৰ খাপ, লিটাৰৰ নহয়।' % show(v / 100),
                '%s litres x 1000 = %s' % (show(v / 1000), show(v)))
    raise SystemExit('unknown kind %s' % kind)


UNITS = [('cm3', 'ছে.মি.3'), ('cm2', 'ছে.মি.2'), ('litres', 'লিটাৰ'), ('cm', 'ছে.মি.')]


def localise(text):
    for suf, as_suf in UNITS:
        if text.endswith(' ' + suf):
            return text[: -len(suf)].rstrip() + ' ' + as_suf
    return text


def repair(qs):
    """Three capacity answers landed on a third decimal that the year check reads as a stray three-digit number."""
    moves = {115: 11080, 118: 16630, 119: 15090}
    for i, vol in moves.items():
        q = qs[i]
        q['_args'] = [vol]
        q['q']['en'] = 'A cylindrical tank has a volume of %d cm3. Find its capacity in litres.' % vol
        q['q']['as'] = 'এটা চুঙাকৃতি টেংকিৰ আয়তন %d ঘন ছে.মি.। ইয়াৰ ধাৰণক্ষমতা লিটাৰত উলিয়াওক।' % vol
        key = Fraction(vol, 1000)
        idx = q['correct']
        spare = [key + 1, key - 1, key + 2]
        vals, j = [], 0
        for pos in range(4):
            if pos == idx:
                vals.append(key)
            else:
                vals.append(spare[j])
                j += 1
        for o, v in zip(q['options'], vals):
            o['en'] = show(v) + ' litres'
            o['as'] = show(v) + ' লিটাৰ'


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en'].strip()
        want = calc(q['_kind'], q['_args'])
        num = key.split(' ')[0]
        if abs(float(Fraction(num)) - float(want)) > 0.005:
            bad.append((i, q['_kind'], key, show(want)))
            continue
        for o in q['options']:
            o['as'] = localise(o['en'].strip())
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:8])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
