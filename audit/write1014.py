#!/usr/bin/env python3
"""Batch 1014: rebuild every area and perimeter explanation from the row's own figures.

The working is recomputed from `_kind` and `_args`; the script refuses to write if a recomputed value does not
match the stored key.
"""
import json
import math
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/elementary-mathematics/area-perimeter-2d/'
     'question-001.json')


def calc(kind, a):
    if kind == 'area_triangle': return a[0] * a[1] // 2, 'cm2'
    if kind == 'area_rectangle': return a[0] * a[1], 'cm2'
    if kind == 'perimeter_rectangle': return 2 * (a[0] + a[1]), 'cm'
    if kind == 'area_square': return a[0] * a[0], 'cm2'
    if kind == 'perimeter_square': return 4 * a[0], 'cm'
    if kind == 'area_circle': return 22 * a[0] * a[0] // 7, 'cm2'
    if kind == 'circumference_circle': return 2 * 22 * a[0] // 7, 'cm'
    if kind == 'area_parallelogram': return a[0] * a[1], 'cm2'
    if kind == 'area_trapezium': return (a[0] + a[1]) * a[2] // 2, 'cm2'
    if kind == 'area_rhombus': return a[0] * a[1] // 2, 'cm2'
    if kind == 'perimeter_rhombus': return 4 * a[0], 'cm'
    if kind == 'area_semicircle': return 11 * a[0] * a[0] // 7, 'cm2'
    if kind == 'perimeter_semicircle': return 22 * a[0] // 7 + 2 * a[0], 'cm'
    if kind == 'area_ring': return 22 * (a[0] ** 2 - a[1] ** 2) // 7, 'cm2'
    if kind == 'area_rectangle_path': return (a[0] + 2 * a[2]) * (a[1] + 2 * a[2]) - a[0] * a[1], 'cm2'
    if kind == 'perimeter_equilateral': return 3 * a[0], 'cm'
    if kind == 'area_square_diagonal': return a[0] * a[0] // 2, 'cm2'
    if kind == 'rectangle_diagonal': return math.isqrt(a[0] ** 2 + a[1] ** 2), 'cm'
    if kind == 'area_circle_diameter': return 22 * (a[0] // 2) ** 2 // 7, 'cm2'
    if kind == 'area_square_perimeter': return (a[0] // 4) ** 2, 'cm2'
    raise SystemExit('unknown kind %s' % kind)


def prose(kind, a):
    if kind == 'area_triangle':
        b, h = a; r = b * h // 2
        return (('A triangle is half of the rectangle that shares its base and height.',
                 'Area = 1/2 x %d x %d = %d cm2.' % (b, h, r),
                 'Dropping the half-factor gives %d cm2, the rectangle on the same base and height.' % (b * h),
                 '1/2 x %d x %d = %d cm2' % (b, h, r)),
                ('ত্রিভুজটো একেই ভূমি আৰু উচ্চতাৰ আয়তৰ আধা।',
                 'কালি = 1/2 x %d x %d = %d cm2।' % (b, h, r),
                 'আধা নললে %d cm2 হয়, যিটো একেই ভূমি-উচ্চতাৰ আয়ত।' % (b * h),
                 '1/2 x %d x %d = %d cm2' % (b, h, r)))
    if kind == 'area_rectangle':
        l, br = a; r = l * br
        return (('Area counts unit squares, so the two side lengths multiply.',
                 'Area = %d x %d = %d cm2.' % (l, br, r),
                 'Adding the sides gives %d cm, which is a length and not an area.' % (l + br),
                 '%d x %d = %d cm2' % (l, br, r)),
                ('কালিয়ে একক বৰ্গ গণে, গতিকে দুয়োটা বাহু পূৰণ হয়।',
                 'কালি = %d x %d = %d cm2।' % (l, br, r),
                 'বাহু দুটা যোগ কৰিলে %d cm হয়, যিটো দীঘ, কালি নহয়।' % (l + br),
                 '%d x %d = %d cm2' % (l, br, r)))
    if kind == 'perimeter_rectangle':
        l, br = a; r = 2 * (l + br)
        return (('Perimeter is the distance round the figure, so the pairs of sides add.',
                 'Perimeter = 2 x (%d + %d) = %d cm.' % (l, br, r),
                 'Multiplying the sides gives %d cm2, which is the area.' % (l * br),
                 '2 x (%d + %d) = %d cm' % (l, br, r)),
                ('পৰিসীমা হৈছে চাৰিওফালৰ দূৰত্ব, গতিকে বাহুযোৰ যোগ হয়।',
                 'পৰিসীমা = 2 x (%d + %d) = %d cm।' % (l, br, r),
                 'বাহু দুটা পূৰণ কৰিলে %d cm2 হয়, যিটো কালি।' % (l * br),
                 '2 x (%d + %d) = %d cm' % (l, br, r)))
    if kind == 'area_square':
        s = a[0]; r = s * s
        return (('A square has equal sides, so its area is one side multiplied by itself.',
                 'Area = %d x %d = %d cm2.' % (s, s, r),
                 'Four sides added give %d cm, which is the perimeter and not the area.' % (4 * s),
                 '%d x %d = %d cm2' % (s, s, r)),
                ('বৰ্গৰ বাহুবোৰ সমান, গতিকে কালি এটা বাহুৰে নিজেৰে পূৰণ।',
                 'কালি = %d x %d = %d cm2।' % (s, s, r),
                 'চাৰি বাহু যোগ কৰিলে %d cm হয়, যিটো পৰিসীমা, কালি নহয়।' % (4 * s),
                 '%d x %d = %d cm2' % (s, s, r)))
    if kind == 'perimeter_square':
        s = a[0]; r = 4 * s
        return (('All four sides of a square are equal, so one side counts four times.',
                 'Perimeter = 4 x %d = %d cm.' % (s, r),
                 'Squaring the side gives %d, which is the area and not the boundary.' % (s * s),
                 '4 x %d = %d cm' % (s, r)),
                ('বৰ্গৰ চাৰিওটা বাহু সমান, গতিকে এটা বাহু চাৰিবাৰ লোৱা হয়।',
                 'পৰিসীমা = 4 x %d = %d cm।' % (s, r),
                 'বাহুটোৰ বৰ্গ ললে %d হয়, যিটো কালি, পৰিসীমা নহয়।' % (s * s),
                 '4 x %d = %d cm' % (s, r)))
    if kind == 'area_circle':
        rad = a[0]; r = 22 * rad * rad // 7
        return (('A circle covers pi times the square of its radius.',
                 'Area = 22/7 x %d x %d = %d cm2.' % (rad, rad, r),
                 'Using the diameter %d cm in place of the radius gives four times this area.' % (2 * rad),
                 '22/7 x %d x %d = %d cm2' % (rad, rad, r)),
                ('বৃত্তই তাৰ ব্যাসাৰ্ধৰ বৰ্গৰ পাই গুণ ঢাকে।',
                 'কালি = 22/7 x %d x %d = %d cm2।' % (rad, rad, r),
                 'ব্যাসাৰ্ধৰ সলনি ব্যাস %d cm ললে কালি চাৰিগুণ হয়।' % (2 * rad),
                 '22/7 x %d x %d = %d cm2' % (rad, rad, r)))
    if kind == 'circumference_circle':
        rad = a[0]; r = 2 * 22 * rad // 7
        return (('Circumference is the distance once round the circle, 2 pi r.',
                 'Circumference = 2 x 22/7 x %d = %d cm.' % (rad, r),
                 'Computing the area instead gives %d cm2, a different quantity altogether.' % (22 * rad * rad // 7),
                 '2 x 22/7 x %d = %d cm' % (rad, r)),
                ('পৰিধি হৈছে বৃত্তটোৰ এপাকৰ দূৰত্ব, 2 pi r।',
                 'পৰিধি = 2 x 22/7 x %d = %d cm।' % (rad, r),
                 'ইয়াৰ সলনি কালি উলিয়ালে %d cm2 হয়, যিটো বেলেগ ৰাশি।' % (22 * rad * rad // 7),
                 '2 x 22/7 x %d = %d cm' % (rad, r)))
    if kind == 'area_parallelogram':
        b, h = a; r = b * h
        return (('A parallelogram matches a rectangle of the same base and height.',
                 'Area = %d x %d = %d cm2.' % (b, h, r),
                 'Halving the product gives %d, which is the triangle formula.' % (b * h // 2),
                 '%d x %d = %d cm2' % (b, h, r)),
                ('সামান্তৰিক একেই ভূমি আৰু উচ্চতাৰ আয়তৰ সমান।',
                 'কালি = %d x %d = %d cm2।' % (b, h, r),
                 'গুণফলৰ আধা ললে %d হয়, যিটো ত্ৰিভুজৰ সূত্ৰ।' % (b * h // 2),
                 '%d x %d = %d cm2' % (b, h, r)))
    if kind == 'area_trapezium':
        p, q, h = a; r = (p + q) * h // 2
        return (('A trapezium is half of the rectangle built on its two parallel sides.',
                 'Area = 1/2 x (%d + %d) x %d = %d cm2.' % (p, q, h, r),
                 'Dropping the half-factor gives %d cm2, twice the answer.' % ((p + q) * h),
                 '1/2 x (%d + %d) x %d = %d cm2' % (p, q, h, r)),
                ('ট্ৰেপিজিয়াম তাৰ সমান্তৰাল বাহু দুটাৰ ওপৰত ৰখা আয়তৰ আধা।',
                 'কালি = 1/2 x (%d + %d) x %d = %d cm2।' % (p, q, h, r),
                 'আধা নললে %d cm2 হয়, উত্তৰৰ দুগুণ।' % ((p + q) * h),
                 '1/2 x (%d + %d) x %d = %d cm2' % (p, q, h, r)))
    if kind == 'area_rhombus':
        d1, d2 = a; r = d1 * d2 // 2
        return (('A rhombus fills half the rectangle formed by its two diagonals.',
                 'Area = 1/2 x %d x %d = %d cm2.' % (d1, d2, r),
                 'Forgetting the half-factor gives %d cm2, the full rectangle of the diagonals.' % (d1 * d2),
                 '1/2 x %d x %d = %d cm2' % (d1, d2, r)),
                ('ৰম্বছ তাৰ দুডাল কৰ্ণৰে গঢ়া আয়তৰ আধা ভৰে।',
                 'কালি = 1/2 x %d x %d = %d cm2।' % (d1, d2, r),
                 'আধা পাহৰিলে %d cm2 হয়, অৰ্থাৎ কৰ্ণৰ পূৰ্ণ আয়ত।' % (d1 * d2),
                 '1/2 x %d x %d = %d cm2' % (d1, d2, r)))
    if kind == 'perimeter_rhombus':
        s = a[0]; r = 4 * s
        return (('Every side of a rhombus is equal, so one side counts four times.',
                 'Perimeter = 4 x %d = %d cm.' % (s, r),
                 'Multiplying the two diagonals gives an area, not the distance round the figure.',
                 '4 x %d = %d cm' % (s, r)),
                ('ৰম্বছৰ প্ৰতিটো বাহু সমান, গতিকে এটা বাহু চাৰিবাৰ লোৱা হয়।',
                 'পৰিসীমা = 4 x %d = %d cm।' % (s, r),
                 'দুডাল কৰ্ণ পূৰণ কৰিলে কালি পোৱা যায়, চাৰিওফালৰ দূৰত্ব নহয়।',
                 '4 x %d = %d cm' % (s, r)))
    if kind == 'area_semicircle':
        rad = a[0]; full = 22 * rad * rad // 7; r = full // 2
        return (('A semicircle is exactly half of the circle it is cut from.',
                 'Area = 1/2 x 22/7 x %d x %d = %d cm2.' % (rad, rad, r),
                 'Taking the whole circle gives %d cm2, twice the semicircle.' % full,
                 '1/2 x 22/7 x %d x %d = %d cm2' % (rad, rad, r)),
                ('অৰ্ধবৃত্ত নিজৰ পূৰ্ণ বৃত্তৰ ঠিক আধা।',
                 'কালি = 1/2 x 22/7 x %d x %d = %d cm2।' % (rad, rad, r),
                 'পূৰ্ণ বৃত্ত ললে %d cm2 হয়, অৰ্ধবৃত্তৰ দুগুণ।' % full,
                 '1/2 x 22/7 x %d x %d = %d cm2' % (rad, rad, r)))
    if kind == 'perimeter_semicircle':
        rad = a[0]; arc = 22 * rad // 7; r = arc + 2 * rad
        return (('The boundary of a semicircle is the curved arc plus the straight diameter.',
                 'Perimeter = 22/7 x %d + 2 x %d = %d + %d = %d cm.' % (rad, rad, arc, 2 * rad, r),
                 'Taking only the arc gives %d cm, which leaves out the diameter.' % arc,
                 '22/7 x %d + 2 x %d = %d cm' % (rad, rad, r)),
                ('অৰ্ধবৃত্তৰ সীমা হৈছে বক্ৰ চাপ আৰু পোন ব্যাস।',
                 'পৰিসীমা = 22/7 x %d + 2 x %d = %d + %d = %d cm।' % (rad, rad, arc, 2 * rad, r),
                 'কেৱল চাপ ললে %d cm হয়, ব্যাসটো বাদ পৰে।' % arc,
                 '22/7 x %d + 2 x %d = %d cm' % (rad, rad, r)))
    if kind == 'area_ring':
        R, rin = a; outer = 22 * R * R // 7; r = 22 * (R * R - rin * rin) // 7
        return (('A ring is the outer disc with the inner disc taken away.',
                 'Area = 22/7 x (%d x %d - %d x %d) = %d cm2.' % (R, R, rin, rin, r),
                 'Ignoring the inner circle gives %d cm2, the whole outer disc.' % outer,
                 '22/7 x (%d x %d - %d x %d) = %d cm2' % (R, R, rin, rin, r)),
                ('আঙঠি হৈছে বাহিৰৰ চক্ৰৰ পৰা ভিতৰৰ চক্ৰ বাদ দিয়া ৰূপ।',
                 'কালি = 22/7 x (%d x %d - %d x %d) = %d cm2।' % (R, R, rin, rin, r),
                 'ভিতৰৰ বৃত্ত নধৰিলে %d cm2 হয়, গোটেই বাহিৰৰ চক্ৰ।' % outer,
                 '22/7 x (%d x %d - %d x %d) = %d cm2' % (R, R, rin, rin, r)))
    if kind == 'area_rectangle_path':
        l, br, w = a; outer = (l + 2 * w) * (br + 2 * w); r = outer - l * br
        return (('A path round a rectangle adds its width at both ends of every side.',
                 'Outer area = (%d + 2 x %d) x (%d + 2 x %d) = %d, the inner area is %d, so the path is %d cm2.'
                 % (l, w, br, w, outer, l * br, r),
                 'Taking the path as two strips only, 2 x %d x (%d + %d) = %d cm2, misses the four corners.'
                 % (w, l, br, 2 * w * (l + br)),
                 '%d - %d = %d cm2' % (outer, l * br, r)),
                ('আয়তৰ চাৰিওফালৰ পথে প্ৰতিটো বাহুৰ দুয়োমুৰে ইয়াৰ প্ৰস্থ যোগ কৰে।',
                 'বাহিৰৰ কালি = (%d + 2 x %d) x (%d + 2 x %d) = %d, ভিতৰৰ কালি %d, গতিকে পথ %d cm2।'
                 % (l, w, br, w, outer, l * br, r),
                 'কেৱল দুডাল পটি ললে 2 x %d x (%d + %d) = %d cm2 হয়, চাৰিওকোণ বাদ পৰে।'
                 % (w, l, br, 2 * w * (l + br)),
                 '%d - %d = %d cm2' % (outer, l * br, r)))
    if kind == 'perimeter_equilateral':
        s = a[0]; r = 3 * s
        return (('An equilateral triangle has three equal sides.',
                 'Perimeter = 3 x %d = %d cm.' % (s, r),
                 'Counting four sides gives %d cm, which is a square and not this triangle.' % (4 * s),
                 '3 x %d = %d cm' % (s, r)),
                ('সমবাহু ত্ৰিভুজৰ তিনিওটা বাহু সমান।',
                 'পৰিসীমা = 3 x %d = %d cm।' % (s, r),
                 'চাৰি বাহু ললে %d cm হয়, যিটো বৰ্গ, এই ত্ৰিভুজ নহয়।' % (4 * s),
                 '3 x %d = %d cm' % (s, r)))
    if kind == 'area_square_diagonal':
        d = a[0]; r = d * d // 2
        return (('The diagonal of a square fixes the side, and half the squared diagonal is the area.',
                 'Area = (%d x %d) / 2 = %d cm2.' % (d, d, r),
                 'Squaring the diagonal alone gives %d cm2, twice the true area.' % (d * d),
                 '(%d x %d) / 2 = %d cm2' % (d, d, r)),
                ('বৰ্গৰ কৰ্ণে বাহু নিৰ্ধাৰণ কৰে, আৰু কৰ্ণৰ বৰ্গৰ আধা কালি।',
                 'কালি = (%d x %d) / 2 = %d cm2।' % (d, d, r),
                 'কেৱল কৰ্ণৰ বৰ্গ ললে %d cm2 হয়, প্ৰকৃত কালিৰ দুগুণ।' % (d * d),
                 '(%d x %d) / 2 = %d cm2' % (d, d, r)))
    if kind == 'rectangle_diagonal':
        l, br = a; r = math.isqrt(l * l + br * br)
        return (('The diagonal is the hypotenuse of the right triangle inside the rectangle.',
                 'Diagonal = sqrt(%d x %d + %d x %d) = %d cm.' % (l, l, br, br, r),
                 'Adding the two sides gives %d cm, which is not the diagonal.' % (l + br),
                 'sqrt(%d + %d) = %d cm' % (l * l, br * br, r)),
                ('কৰ্ণটো আয়তৰ ভিতৰৰ সমকোণী ত্ৰিভুজৰ কৰ্ণ।',
                 'কৰ্ণ = sqrt(%d x %d + %d x %d) = %d cm।' % (l, l, br, br, r),
                 'বাহু দুটা যোগ কৰিলে %d cm হয়, যিটো কৰ্ণ নহয়।' % (l + br),
                 'sqrt(%d + %d) = %d cm' % (l * l, br * br, r)))
    if kind == 'area_circle_diameter':
        d = a[0]; rad = d // 2; r = 22 * rad * rad // 7
        return (('The diameter is twice the radius, so the radius is halved before the area.',
                 'Radius = %d cm, and area = 22/7 x %d x %d = %d cm2.' % (rad, rad, rad, r),
                 'Using %d as the radius gives %d cm2, four times too large.' % (d, 22 * d * d // 7),
                 '22/7 x %d x %d = %d cm2' % (rad, rad, r)),
                ('ব্যাস ব্যাসাৰ্ধৰ দুগুণ, গতিকে কালিৰ আগে ব্যাসাৰ্ধ আধা কৰা হয়।',
                 'ব্যাসাৰ্ধ = %d cm, কালি = 22/7 x %d x %d = %d cm2।' % (rad, rad, rad, r),
                 '%d ক ব্যাসাৰ্ধ ধৰিলে %d cm2 হয়, চাৰিগুণ বেছি।' % (d, 22 * d * d // 7),
                 '22/7 x %d x %d = %d cm2' % (rad, rad, r)))
    if kind == 'area_square_perimeter':
        p = a[0]; s = p // 4; r = s * s
        return (('The perimeter gives the side first, and the side gives the area.',
                 'Side = %d / 4 = %d cm, so area = %d x %d = %d cm2.' % (p, s, s, s, r),
                 'Dividing the perimeter by two gives %d as a side, which would double the area.' % (p // 2),
                 '%d x %d = %d cm2' % (s, s, r)),
                ('পৰিসীমাৰ পৰা প্ৰথমে বাহু পোৱা যায়, বাহুৰ পৰা কালি।',
                 'বাহু = %d / 4 = %d cm, গতিকে কালি = %d x %d = %d cm2।' % (p, s, s, s, r),
                 'পৰিসীমাক দুৱে হৰণ কৰিলে বাহু %d হয়, তেতিয়া কালি দুগুণ হ’ব।' % (p // 2),
                 '%d x %d = %d cm2' % (s, s, r)))
    raise SystemExit('unknown kind %s' % kind)


def main():
    qs = json.load(open(F, encoding='utf8'))
    short, mismatch = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        val, unit = calc(q['_kind'], q['_args'])
        want = '%d %s' % (val, unit)
        if key != want:
            mismatch.append((i, key, want))
            continue
        (l_en, w_en, s_en, c_en), (l_as, w_as, s_as, c_as) = prose(q['_kind'], q['_args'])
        en = '%s %s %s Check: "%s".' % (l_en, w_en, s_en, c_en)
        asm = '%s %s %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            l_as, w_as, s_as, c_as)
        q['explanation'] = {'en': en, 'as': asm}
        if len(en.split()) < 35 or len(asm.split()) < 35:
            short.append((i, len(en.split()), len(asm.split())))
    if mismatch:
        raise SystemExit('key mismatch %s' % mismatch[:5])
    render.save(F, qs)
    print('written', len(qs), 'short', short[:6])


if __name__ == '__main__':
    main()
