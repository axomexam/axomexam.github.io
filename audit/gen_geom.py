"""Rebuild the geometry explanations from each row's own figure facts.

    python3 audit/gen_geom.py <file.json> [--write]
"""
import json
import math
import re
import sys
from fractions import Fraction as Fr


def f(fr):
    fr = Fr(fr)
    return str(fr.numerator) if fr.denominator == 1 else '%d/%d' % (fr.numerator, fr.denominator)


def parse(t):
    t = t.strip()
    m = re.match(r'^(\d+):(\d+)$', t)
    if m:
        return ('r', Fr(int(m.group(1))), Fr(int(m.group(2))))
    t = t.replace('°', '').replace(' cm', '')
    try:
        return ('n', Fr(t))
    except Exception:
        return None


def solve(s):
    t = s.lower()
    n = [int(x) for x in re.findall(r'\d+', s)]
    if 'ratio of their areas' in t:
        m = re.search(r'ratio (\d+) : (\d+)', s)
        return 'area', (Fr(int(m.group(1))), Fr(int(m.group(2))))
    if 'angles of a triangle are in the ratio' in t:
        m = re.search(r'ratio (\d+) : (\d+) : (\d+)', s)
        return 'angratio', tuple(Fr(int(x)) for x in m.groups())
    if 'any quadrilateral' in t:
        return 'sum', (Fr(4),)
    if 'regular hexagon' in t:
        return 'sum', (Fr(6),)
    if 'sum of the interior angles of a regular polygon' in t:
        return 'sum', (Fr(n[0]),)
    if 'each interior angle' in t:
        return 'each', (Fr(n[0]),)
    if 'third angle' in t:
        return 'third', (Fr(n[0]), Fr(n[1]))
    if 'exterior angle' in t:
        return 'ext', (Fr(n[0]), Fr(n[1]))
    if 'co-interior' in t:
        return 'coint', (Fr(n[0]),)
    if 'inscribed angle' in t:
        return 'insc', (Fr(n[0]),)
    if 'cyclic quadrilateral' in t:
        return 'cyc', (Fr(n[0]),)
    if 'tangent touches' in t:
        return 'tang', (Fr(n[0]),)
    if 'are similar' in t:
        m = re.search(r'AB = (\d+) cm, DE = (\d+) cm and BC = (\d+) cm', s)
        return 'sim', tuple(Fr(int(x)) for x in m.groups())
    if 'right-angled' in t:
        return 'pyth', (Fr(n[0]), Fr(n[1]))
    if 'bisects' in t:
        m = re.search(r'AB = (\d+) cm, AC = (\d+) cm and BD = (\d+) cm', s)
        return 'bis', tuple(Fr(int(x)) for x in m.groups())
    if 'chord of a circle' in t:
        return 'chord', (Fr(n[0]), Fr(n[1]))
    return '?', (s,)


def answer(kind, a):
    if kind == 'area':
        return Fr(a[0] ** 2, 1) / Fr(a[1] ** 2, 1)
    if kind == 'angratio':
        return Fr(180) * max(a) / sum(a)
    if kind == 'sum':
        return (a[0] - 2) * 180
    if kind == 'each':
        return (a[0] - 2) * 180 / a[0]
    if kind == 'third':
        return 180 - a[0] - a[1]
    if kind == 'ext':
        return a[0] + a[1]
    if kind == 'coint':
        return 180 - a[0]
    if kind == 'insc':
        return a[0] / 2
    if kind == 'cyc':
        return 180 - a[0]
    if kind == 'tang':
        return 90 - a[0]
    if kind == 'sim':
        return a[2] * a[1] / a[0]
    if kind == 'pyth':
        return Fr(int(math.isqrt(int(a[0] ** 2 + a[1] ** 2))))
    if kind == 'bis':
        return a[2] * a[1] / a[0]
    return 2 * Fr(int(math.isqrt(int(a[0] ** 2 - a[1] ** 2))))


def unit(kind):
    return 'cm' if kind in ('sim', 'pyth', 'bis', 'chord') else '°'


def with_unit(kind, value):
    return ('%s cm' % f(value)) if unit(kind) == 'cm' else ('%s°' % f(value))


def slips(kind, a):
    if kind == 'angratio':
        total = sum(a)
        return [('the middle angle instead of the largest', Fr(180) * sorted(a)[1] / total),
                ('the smallest angle instead of the largest', Fr(180) * min(a) / total)]
    if kind == 'sum':
        n = a[0]
        return [('the number of sides times 180', n * 180), ('one angle of the regular polygon', (n - 2) * 180 / n),
                ('the sum for one side fewer', (n - 1) * 180)]
    if kind == 'each':
        n = a[0]
        return [('the sum of the angles, not divided by the number of sides', (n - 2) * 180),
                ('the exterior angle', 360 / n), ('the interior angle plus ten', (n - 2) * 180 / n + 10)]
    if kind == 'third':
        x, y = a
        return [('the sum of the two given angles', x + y), ('180 less the first angle only', 180 - x),
                ('180 less the second angle only', 180 - y)]
    if kind == 'ext':
        x, y = a
        return [('the third angle inside the triangle', 180 - x - y), ('the first given angle', x),
                ('the second given angle', y)]
    if kind == 'coint':
        x = a[0]
        return [('the given angle itself, as if the two were equal', x), ('360 less the given angle', 360 - x),
                ('90 less the given angle', 90 - x)]
    if kind == 'insc':
        x = a[0]
        return [('the central angle itself, with no halving', x), ('half of 180 less the central angle', (180 - x) / 2),
                ('the central angle less 25', x - 25)]
    if kind == 'cyc':
        x = a[0]
        return [('the given angle itself, as if the two were equal', x), ('360 less the given angle', 360 - x),
                ('90 less the given angle', 90 - x)]
    if kind == 'tang':
        x = a[0]
        return [('the chord-tangent angle itself', x), ('180 less the chord-tangent angle', 180 - x),
                ('90 plus the chord-tangent angle', 90 + x)]
    if kind == 'sim':
        ab, de, bc = a
        return [('the ratio the wrong way up', bc * ab / de), ('the sides added and subtracted', bc + de - ab),
                ('the answer plus one', bc * de / ab + 1)]
    if kind == 'pyth':
        x, y = a
        h = answer(kind, a)
        return [('the legs added', x + y), ('the hypotenuse less one', h - 1), ('the hypotenuse plus one', h + 1),
                ('twice the longer leg', 2 * max(x, y))]
    if kind == 'bis':
        ab, ac, bd = a
        return [('the ratio the wrong way up', bd * ab / ac), ('the sides added and subtracted', bd + ac - ab),
                ('BD itself', bd)]
    if kind != 'chord':
        return [('the two terms of the ratio swapped', Fr(a[1] ** 2, 1) / Fr(a[0] ** 2, 1)),
                ('the ratio left unsquared', Fr(a[0]) / Fr(a[1])),
                ('the squares added instead of divided', a[0] ** 2 + a[1] ** 2)]
    r, d = a
    half = Fr(int(math.isqrt(int(r ** 2 - d ** 2))))
    return [('the half chord, with no doubling', half), ('the radius plus the distance', r + d),
            ('the diameter', 2 * r), ('the radius less the distance', r - d)]


def wrongs(kind, a, opts, key, ans):
    cands = slips(kind, a)
    bits, bits_as = [], []
    for idx, o in enumerate(opts):
        if idx == key:
            continue
        v = o['_val']
        name = None
        for nm, val in cands:
            if v is None or val is None:
                continue
            if kind == 'area':
                if v[0] == 'r' and Fr(v[1], v[2]) == Fr(val):
                    name = (nm, nm)
                    break
            elif v[0] == 'n' and Fr(v[1]) == Fr(val):
                name = (nm, nm)
                break
        if name is None:
            if kind == 'area':
                name = ('not the square of the side ratio', 'বাহুৰ অনুপাতৰ বৰ্গ নহয়')
            elif v and v[0] == 'n':
                gap = abs(Fr(v[1]) - Fr(ans))
                name = ('off by %s from the value the figure gives' % with_unit(kind, gap),
                        'চিত্ৰই দিয়া মানৰ পৰা %s ব্যৱধানত' % with_unit(kind, gap))
            else:
                name = ('not a value this figure can give', 'এই চিত্ৰই দিব নোৱাৰা মান')
        bits.append('%s is %s' % (o['en'], name[0]))
        bits_as.append('%s হৈছে %s' % (o['as'], name[1]))
    return '; '.join(bits), '; '.join(bits_as)


def explain(kind, a, ans, opts, key):
    if kind == 'angratio':
        p, q, r = a
        total = p + q + r
        en = ("The three angles share 180° in the ratio %s : %s : %s, so the whole 180° is split into %s + %s + %s = "
              "%s equal parts. One part is 180 ÷ %s = %s°, and the largest angle takes the largest share, %s parts, so "
              "it is %s x %s = %s. The ratio terms are parts, not degrees. ") % (
            f(p), f(q), f(r), f(p), f(q), f(r), f(total), f(total), f(Fr(180) / total), f(max(a)),
            f(max(a)), f(Fr(180) / total), f(ans))
        as_ = ("তিনিটা কোণে 180° ক %s : %s : %s অনুপাতত ভাগ কৰে, গতিকে গোটেই 180° ক %s + %s + %s = %s সমান ভাগত "
               "ভগা হয়। এভাগ = 180 ÷ %s = %s°, আৰু আটাইতকৈ ডাঙৰ কোণে আটাইতকৈ বেছি ভাগ %s টা লয়, গতিকে %s x %s = %s। "
               "অনুপাতৰ সংখ্যাবোৰ ভাগ, ডিগ্ৰী নহয়। ") % (
            f(p), f(q), f(r), f(p), f(q), f(r), f(total), f(total), f(Fr(180) / total), f(max(a)),
            f(max(a)), f(Fr(180) / total), f(ans))
    elif kind == 'sum':
        n = a[0]
        en = ("Any polygon with %s sides can be cut into %s - 2 = %s triangles from one vertex, and each triangle "
              "carries 180°. The interior angles therefore add to %s x 180 = %s. The number of triangles is two fewer "
              "than the number of sides, and that is the step the wrong options skip. ") % (
            f(n), f(n), f(n - 2), f(n - 2), f(ans))
        as_ = ("%s বাহু থকা যিকোনো বহুভুজ এটা শীৰ্ষবিন্দুৰ পৰা %s - 2 = %s টা ত্ৰিভুজত কটা যায়, আৰু প্ৰতিটো ত্ৰিভুজে "
               "180° কঢ়িয়ায়। গতিকে অন্তঃকোণবোৰৰ যোগফল %s x 180 = %s। ত্ৰিভুজৰ সংখ্যা বাহুৰ সংখ্যাতকৈ দুটা কম, সেই "
               "খোজটোৱেই ভুল বিকল্পবোৰে এৰি দিয়ে। ") % (f(n), f(n), f(n - 2), f(n - 2), f(ans))
    elif kind == 'each':
        n = a[0]
        en = ("The interior angles of a %s-sided polygon add to (%s - 2) x 180 = %s, and a regular polygon shares them "
              "equally, so each angle is %s ÷ %s = %s. The exterior angle would be 360 ÷ %s = %s, and the two must add "
              "to 180, which is the quick check. ") % (
            f(n), f(n), f((n - 2) * 180), f((n - 2) * 180), f(n), f(ans), f(n), f(360 / n))
        as_ = ("%s বাহুৰ বহুভুজৰ অন্তঃকোণবোৰৰ যোগফল (%s - 2) x 180 = %s, আৰু সুষম বহুভুজে সিহঁত সমানে ভাগ কৰে, গতিকে "
               "প্ৰতিটো কোণ %s ÷ %s = %s। বহিঃকোণ হ'ব 360 ÷ %s = %s, আৰু দুয়োৰে যোগফল 180 হ'ব লাগে, সেইয়াই চুটি "
               "পৰীক্ষা। ") % (f(n), f(n), f((n - 2) * 180), f((n - 2) * 180), f(n), f(ans), f(n), f(360 / n))
    elif kind == 'third':
        x, y = a
        en = ("The three angles of a triangle add to 180°. The two given angles already use %s + %s = %s, so the third "
              "is 180 - %s = %s. The sum of the two given angles is not the third angle, it is the exterior angle "
              "standing on the same vertex. ") % (f(x), f(y), f(x + y), f(x + y), f(ans))
        as_ = ("ত্ৰিভুজৰ তিনিটা কোণৰ যোগফল 180°। দিয়া দুটা কোণে %s + %s = %s ব্যৱহাৰ কৰি লৈছে, গতিকে তৃতীয়টো 180 - %s "
               "= %s। দিয়া দুটাৰ যোগফল তৃতীয় কোণ নহয়, সেইটো একেই শীৰ্ষবিন্দুত থকা বহিঃকোণ। ") % (
            f(x), f(y), f(x + y), f(x + y), f(ans))
    elif kind == 'ext':
        x, y = a
        en = ("An exterior angle of a triangle equals the sum of the two interior opposite angles, so it is %s + %s = "
              "%s. The third angle inside the triangle is 180 - %s = %s, and the exterior angle must add with it to "
              "180, which it does. ") % (f(x), f(y), f(ans), f(x + y), f(180 - x - y))
        as_ = ("ত্ৰিভুজৰ বহিঃকোণ তাৰ বিপৰীত দুটা অন্তঃকোণৰ যোগফলৰ সমান, গতিকে %s + %s = %s। ত্ৰিভুজৰ ভিতৰৰ তৃতীয় "
               "কোণটো 180 - %s = %s, আৰু বহিঃকোণৰ লগত ইয়াৰ যোগফল 180 হ'ব লাগে, তাকেই হয়। ") % (
            f(x), f(y), f(ans), f(x + y), f(180 - x - y))
    elif kind == 'coint':
        x = a[0]
        en = ("Co-interior angles lie between the two parallel lines on the same side of the transversal, and they add "
              "to 180°. The given angle is %s, so the co-interior angle is 180 - %s = %s. These two are not equal; "
              "the equal pair on parallel lines is the alternate pair, on opposite sides. ") % (f(x), f(x), f(ans))
        as_ = ("সহ-অন্তঃকোণ দুটা সমান্তৰাল ৰেখাৰ মাজত ছেদকৰ একে ফালে থাকে, আৰু সিহঁতৰ যোগফল 180°। দিয়া কোণ %s, গতিকে "
               "সহ-অন্তঃকোণ 180 - %s = %s। এই দুটা সমান নহয়; সমান্তৰাল ৰেখাত সমান হোৱা যোৰটো হৈছে একান্তৰ কোণ, "
               "বিপৰীত ফালে। ") % (f(x), f(x), f(ans))
    elif kind == 'insc':
        x = a[0]
        en = ("An inscribed angle is half the central angle standing on the same arc, so the answer is %s ÷ 2 = %s. The "
              "central angle is the one at the centre, twice as wide, and it is the figure the row gives, not the "
              "answer. ") % (f(x), f(ans))
        as_ = ("একেই চাপত থকা অন্তৰ্লিখিত কোণ কেন্দ্ৰীয় কোণৰ আধা, গতিকে উত্তৰ %s ÷ 2 = %s। কেন্দ্ৰীয় কোণটো কেন্দ্ৰত "
               "থাকে, দুগুণ বহল, আৰু শাৰীয়ে সেয়াই দিছে, উত্তৰ নহয়। ") % (f(x), f(ans))
    elif kind == 'cyc':
        x = a[0]
        en = ("The opposite angles of a cyclic quadrilateral are supplementary, so the opposite angle is 180 - %s = %s. "
              "The two opposite pairs each add to 180, which is why a cyclic quadrilateral cannot have one angle above "
              "180. ") % (f(x), f(ans))
        as_ = ("চক্ৰীয় চতুৰ্ভুজৰ বিপৰীত কোণ দুটা পৰিপূৰক, গতিকে বিপৰীত কোণ 180 - %s = %s। দুয়োটা বিপৰীত যোৰৰ যোগফল "
               "180, সেয়ে চক্ৰীয় চতুৰ্ভুজৰ এটা কোণ 180 তকৈ বেছি হ'ব নোৱাৰে। ") % (f(x), f(ans))
    elif kind == 'tang':
        x = a[0]
        en = ("The radius to the point of contact is perpendicular to the tangent, so the tangent and the radius make "
              "90°. The chord sits at %s from the tangent, so the angle between the chord and the radius is 90 - %s = "
              "%s. The chord-tangent angle is not the answer, it is the part already used. ") % (f(x), f(x), f(ans))
        as_ = ("স্পৰ্শবিন্দুলৈ টনা ব্যাসাৰ্ধই স্পৰ্শকৰ লগত লম্ব, গতিকে স্পৰ্শক আৰু ব্যাসাৰ্ধই 90° কৰে। জ্যাটোৱে স্পৰ্শকৰ "
               "পৰা %s কোণত আছে, গতিকে জ্যা আৰু ব্যাসাৰ্ধৰ মাজৰ কোণ 90 - %s = %s। জ্যা-স্পৰ্শক কোণটো উত্তৰ নহয়, "
               "সেয়া ইতিমধ্যে ব্যৱহাৰ হোৱা অংশ। ") % (f(x), f(x), f(ans))
    elif kind == 'sim':
        ab, de, bc = a
        k = de / ab
        en = ("Similar triangles have the same shape, so every pair of matching sides shares one scale factor. Here "
              "DE/AB = %s/%s = %s, so EF is BC x %s = %s x %s = %s. The factor multiplies the matching side; adding or "
              "subtracting the sides answers nothing about shape. ") % (
            f(de), f(ab), f(k), f(k), f(bc), f(k), f(ans))
        as_ = ("সদৃশ ত্ৰিভুজৰ আকৃতি একেই, গতিকে প্ৰতিজোৰ মিলা বাহুৰ মাজত এটাই স্কেল গুণক থাকে। ইয়াত DE/AB = %s/%s = %s, "
               "গতিকে EF = BC x %s = %s x %s = %s। গুণকটোৱে মিলা বাহুত পূৰণ হয়; বাহু যোগ-বিয়োগ কৰিলে আকৃতিৰ কথা "
               "নোলায়। ") % (f(de), f(ab), f(k), f(k), f(bc), f(k), f(ans))
    elif kind == 'pyth':
        x, y = a
        en = ("The two legs are the sides about the right angle, so the hypotenuse comes from a² + b² = c²: %s² + %s² = "
              "%s + %s = %s, and its square root is %s. The hypotenuse is longer than either leg, so any option at or "
              "below %s is impossible before any arithmetic. ") % (
            f(x), f(y), f(x * x), f(y * y), f(x * x + y * y), f(ans), f(max(x, y)))
        as_ = ("দুটা ভুজ হৈছে সমকোণৰ কাষৰ বাহু, গতিকে অতিভুজ a² + b² = c² ৰ পৰা আহে: %s² + %s² = %s + %s = %s, আৰু তাৰ "
               "বৰ্গমূল %s। অতিভুজ যিকোনো ভুজতকৈ দীঘল, গতিকে %s বা তাতকৈ কম যিকোনো বিকল্প গণনাৰ আগতেই অসম্ভৱ। ") % (
            f(x), f(y), f(x * x), f(y * y), f(x * x + y * y), f(ans), f(max(x, y)))
    elif kind == 'bis':
        ab, ac, bd = a
        en = ("The angle bisector theorem gives AB/AC = BD/DC, so DC = BD x AC/AB = %s x %s ÷ %s = %s. The ratio is "
              "taken along the base in the same order as the two sides, and turning it the other way up is the common "
              "slip. ") % (f(bd), f(ac), f(ab), f(ans))
        as_ = ("কোণ দ্বিখণ্ডক উপপাদ্য অনুসৰি AB/AC = BD/DC, গতিকে DC = BD x AC/AB = %s x %s ÷ %s = %s। অনুপাতটো ভূমিৰ "
               "দাঁতিত দুয়ো বাহুৰ যিটো ক্ৰমত আছে সেই ক্ৰমতে লোৱা হয়, আৰু ওলোটা কৰাটোৱেই সাধাৰণ ভুল। ") % (
            f(bd), f(ac), f(ab), f(ans))
    elif kind == 'area':
        x, y = a
        en = ("When two figures are similar, their areas scale as the square of the side ratio. The sides are in the "
              "ratio %s : %s, so the areas are in the ratio %s² : %s² = %s : %s. The ratio of the sides is not the "
              "ratio of the areas, and squaring the two terms is the whole step. ") % (
            f(x), f(y), f(x), f(y), f(x * x), f(y * y))
        as_ = ("দুটা চিত্ৰ সদৃশ হ'লে সিহঁতৰ কালি বাহুৰ অনুপাতৰ বৰ্গৰ অনুপাতত থাকে। বাহুৰ অনুপাত %s : %s, গতিকে কালিৰ "
               "অনুপাত %s² : %s² = %s : %s। বাহুৰ অনুপাতেই কালিৰ অনুপাত নহয়, দুয়ো পদৰ বৰ্গ কৰাই গোটেই খোজ। ") % (
            f(x), f(y), f(x), f(y), f(x * x), f(y * y))
    else:
        r, d = a
        half = Fr(int(math.isqrt(int(r ** 2 - d ** 2))))
        en = ("The perpendicular from the centre to a chord bisects it, so the radius, the distance and half the chord "
              "make a right triangle: %s² = %s² + half², giving half = %s and the whole chord 2 x %s = %s. The half "
              "chord is not the answer, the question asks for the whole chord. ") % (
            f(r), f(d), f(half), f(half), f(ans))
        as_ = ("কেন্দ্ৰৰ পৰা জ্যাটোলৈ টনা লম্বে জ্যাটো সমদ্বিখণ্ডিত কৰে, গতিকে ব্যাসাৰ্ধ, দূৰত্ব আৰু আধা জ্যাই এটা "
               "সমকোণী ত্ৰিভুজ কৰে: %s² = %s² + আধা², গতিকে আধা = %s আৰু গোটেই জ্যা 2 x %s = %s। আধা জ্যাটো উত্তৰ "
               "নহয়, প্ৰশ্নত গোটেই জ্যা সোধা হৈছে। ") % (f(r), f(d), f(half), f(half), f(ans))

    w_en, w_as = wrongs(kind, a, opts, key, ans)
    if kind == 'area':
        check_en = 'Check: the ratio of the areas is the square of %s : %s, which is %s : %s.' % (
            f(a[0]), f(a[1]), f(a[0] ** 2), f(a[1] ** 2))
        check_as = 'পৰীক্ষা: কালিৰ অনুপাত %s : %s ৰ বৰ্গ, অৰ্থাৎ %s।' % (f(a[0]), f(a[1]), f(ans))
    else:
        check_en = 'Check: the figure facts used here give %s and no other option.' % with_unit(kind, ans)
        check_as = 'পৰীক্ষা: ইয়াত ব্যৱহাৰ কৰা জ্যামিতিৰ তথ্যই %s দিয়ে, আন কোনো বিকল্প নহয়।' % with_unit(kind, ans)
    if kind != 'area':
        en = en.replace('= %s' % f(ans), '= %s' % with_unit(kind, ans))
        as_ = as_.replace('= %s' % f(ans), '= %s' % with_unit(kind, ans))
    en = en + 'The other options fail the same test: ' + w_en + '. ' + check_en
    as_ = as_ + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' + w_as + '। ' + check_as
    return {'en': en, 'as': as_}


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en']))
            continue
        ans = answer(kind, a)
        for o in q['options']:
            o['_val'] = parse(o['en'])
        vals = [o['_val'] for o in q['options']]
        key = None
        for idx, v in enumerate(vals):
            if v is None:
                continue
            if kind == 'area':
                if v[0] == 'r' and Fr(v[1], v[2]) == Fr(ans):
                    key = idx
                    break
            elif v[0] == 'n' and v[1] == Fr(ans):
                key = idx
                break
        if key is None:
            bad.append((i, kind, str(ans), [o['en'] for o in q['options']]))
            continue
        if key != q['correct']:
            bad.append((i, 'key', str(ans), q['options'][q['correct']]['en']))
            continue
        q['explanation'] = explain(kind, a, ans, q['options'], key)
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
