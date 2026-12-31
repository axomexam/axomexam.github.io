"""Write the explanations of the mensuration-2d file from each row's own numbers.

Every row is solved twice: once for the quantity the stem asks for, and once for the other
quantities the same figure allows (its perimeter, half its area, the whole circle a sector is
cut from, and so on). Each wrong option is then named by the quantity it actually equals, so
the text says what the distractor is instead of only asserting that it is wrong.
"""
import json
import math
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import mens
from mens import PI

P = mens.P
LETTER = 'ABCD'


def fmt(x):
    if isinstance(x, Fraction):
        x = float(x)
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def nums(stem):
    return [float(x) for x in re.findall(r'\d+(?:\.\d+)?', stem)]


def candidates(stem):
    """(value, english label, assamese label, english formula, assamese formula) for every
    quantity the figure in this stem can produce, the asked-for one first"""
    s = stem.lower()
    n = nums(stem)
    out = []
    if 'equilateral triangle of side' in s:
        a = n[0]
        out = [(a * a * math.sqrt(3) / 4, 'the area √3/4 × a²', 'কালি √3/4 × a²', '√3/4 × %s²' % fmt(a), '√3/4 × %s²' % fmt(a)),
               (a * a * math.sqrt(3) / 2, 'twice the area', 'কালিৰ দুগুণ', None, None),
               (a * a / 4, 'a²/4, with the root of three dropped', 'a²/4, তিনৰ মূল এৰি দি', None, None),
               (3 * a, 'the perimeter 3a', 'পৰিসীমা 3a', None, None),
               (a * a, 'the square on one side, a²', 'এক বাহুৰ বৰ্গ a²', None, None)]
    elif 'semicircle of radius' in s and 'attached' in s:
        l, b, r = n[0], n[1], n[2]
        out = [(l * b + PI * r * r / 2, 'the rectangle plus the semicircle', 'আয়ত আৰু অৰ্ধবৃত্ত', 'l × b + ½ × 22/7 × r²', 'l × b + ½ × 22/7 × r²'),
               (l * b, 'the rectangle alone', 'কেৱল আয়ত', None, None),
               (PI * r * r / 2, 'the semicircle alone', 'কেৱল অৰ্ধবৃত্ত', None, None),
               (l * b + PI * r * r, 'the rectangle plus a whole circle', 'আয়ত আৰু সম্পূৰ্ণ বৃত্ত', None, None)]
    elif 'sector of angle' in s:
        ang, r = n[0], n[1]
        arc = 2 * PI * r * Fraction(int(ang), 360)
        area = PI * r * r * Fraction(int(ang), 360)
        if 'area of a sector' in s:
            out = [(area, 'the sector area θ/360 × πr²', 'বৃত্তাংশৰ কালি θ/360 × πr²',
                    '%s/360 × 22/7 × %s²' % (fmt(ang), fmt(r)), '%s/360 × 22/7 × %s²' % (fmt(ang), fmt(r))),
                   (arc, 'the arc length θ/360 × 2πr', 'চাপৰ দীঘ θ/360 × 2πr', None, None),
                   (PI * r * r, 'the whole circle area', 'সম্পূৰ্ণ বৃত্তৰ কালি', None, None),
                   (2 * PI * r, 'the whole circumference', 'সম্পূৰ্ণ পৰিধি', None, None),
                   (area / 2, 'half the sector area', 'বৃত্তাংশৰ আধা কালি', None, None),
                   (2 * area, 'twice the sector area', 'বৃত্তাংশৰ দুগুণ কালি', None, None)]
        else:
            out = [(arc, 'the arc length θ/360 × 2πr', 'চাপৰ দীঘ θ/360 × 2πr',
                    '%s/360 × 2 × 22/7 × %s' % (fmt(ang), fmt(r)), '%s/360 × 2 × 22/7 × %s' % (fmt(ang), fmt(r))),
                   (area, 'the sector area', 'বৃত্তাংশৰ কালি', None, None),
                   (2 * PI * r, 'the whole circumference', 'সম্পূৰ্ণ পৰিধি', None, None),
                   (2 * r, 'the diameter', 'ব্যাস', None, None),
                   (PI * r * r, 'the whole circle area', 'সম্পূৰ্ণ বৃত্তৰ কালি', None, None)]
    elif 'ring between two concentric circles' in s:
        r1, r2 = n[0], n[1]
        out = [(PI * (r1 * r1 - r2 * r2), 'the ring area π(R² − r²)', 'বলয়ৰ কালি π(R² − r²)',
                '22/7 × (%s² − %s²)' % (fmt(r1), fmt(r2)), '22/7 × (%s² − %s²)' % (fmt(r1), fmt(r2))),
               (PI * r1 * r1, 'the outer circle alone', 'কেৱল বাহিৰৰ বৃত্ত', None, None),
               (PI * r2 * r2, 'the inner circle alone', 'কেৱল ভিতৰৰ বৃত্ত', None, None),
               (PI * (r1 - r2) ** 2, 'a circle of radius R − r', 'R − r ব্যাসাৰ্ধৰ বৃত্ত', None, None),
               (2 * PI * (r1 + r2), 'the sum of the two circumferences', 'দুয়ো পৰিধিৰ যোগফল', None, None)]
    elif 'semicircle of radius' in s:
        r = n[0]
        out = [(PI * r * r / 2, 'half the circle area ½πr²', 'আধা বৃত্তৰ কালি ½πr²',
                '½ × 22/7 × %s²' % fmt(r), '½ × 22/7 × %s²' % fmt(r)),
               (PI * r * r, 'the whole circle area', 'সম্পূৰ্ণ বৃত্তৰ কালি', None, None),
               (PI * r, 'half the circumference', 'পৰিধিৰ আধা', None, None),
               (PI * r + 2 * r, 'the boundary of the semicircle', 'অৰ্ধবৃত্তৰ পৰিসীমা', None, None),
               (2 * PI * r, 'the whole circumference', 'সম্পূৰ্ণ পৰিধি', None, None)]
    elif 'circumference of a circle of radius' in s:
        r = n[0]
        out = [(2 * PI * r, 'the circumference 2πr', 'পৰিধি 2πr', '2 × 22/7 × %s' % fmt(r), '2 × 22/7 × %s' % fmt(r)),
               (PI * r * r, 'the area', 'কালি', None, None),
               (PI * r, 'half the circumference', 'পৰিধিৰ আধা', None, None),
               (2 * r, 'the diameter', 'ব্যাস', None, None)]
    elif 'area of a circle of radius' in s:
        r = n[0]
        out = [(PI * r * r, 'the area πr²', 'কালি πr²', '22/7 × %s²' % fmt(r), '22/7 × %s²' % fmt(r)),
               (2 * PI * r, 'the circumference', 'পৰিধি', None, None),
               (PI * r, 'half the circumference', 'পৰিধিৰ আধা', None, None),
               (PI * r * r / 2, 'half the area', 'কালিৰ আধা', None, None)]
    elif 'area of a rectangle of length' in s:
        l, b = n[0], n[1]
        out = [(l * b, 'the area l × b', 'কালি l × b', '%s × %s' % (fmt(l), fmt(b)), '%s × %s' % (fmt(l), fmt(b))),
               (2 * (l + b), 'the perimeter 2(l + b)', 'পৰিসীমা 2(l + b)', None, None),
               (l * b / 2, 'half the area', 'কালিৰ আধা', None, None),
               (2 * l * b, 'twice the area', 'কালিৰ দুগুণ', None, None),
               (l + b, 'length plus breadth', 'দীঘ আৰু প্ৰস্থৰ যোগফল', None, None)]
    elif 'perimeter of a rectangle of length' in s:
        l, b = n[0], n[1]
        out = [(2 * (l + b), 'the perimeter 2(l + b)', 'পৰিসীমা 2(l + b)',
                '2 × (%s + %s)' % (fmt(l), fmt(b)), '2 × (%s + %s)' % (fmt(l), fmt(b))),
               (l * b, 'the area', 'কালি', None, None),
               (l + b, 'length plus breadth', 'দীঘ আৰু প্ৰস্থৰ যোগফল', None, None),
               (4 * (l + b), 'twice the perimeter', 'পৰিসীমাৰ দুগুণ', None, None)]
    elif 'perimeter of a rectangle is' in s:
        per, l = n[0], n[1]
        b = per / 2 - l
        out = [(l * b, 'the area, after finding breadth %s from the perimeter' % fmt(b), 'কালি, পৰিসীমাৰ পৰা প্ৰস্থ %s উলিয়াই' % fmt(b),
                'breadth = %s/2 − %s = %s, area = %s × %s' % (fmt(per), fmt(l), fmt(b), fmt(l), fmt(b)),
                'প্ৰস্থ = %s/2 − %s = %s, কালি = %s × %s' % (fmt(per), fmt(l), fmt(b), fmt(l), fmt(b))),
               (per, 'the perimeter itself', 'পৰিসীমা নিজেই', None, None),
               (per * l, 'the perimeter times the length', 'পৰিসীমা × দীঘ', None, None),
               (b, 'the breadth alone', 'কেৱল প্ৰস্থ', None, None)]
    elif 'area of a square of side' in s:
        a = n[0]
        out = [(a * a, 'the area a²', 'কালি a²', '%s × %s' % (fmt(a), fmt(a)), '%s × %s' % (fmt(a), fmt(a))),
               (4 * a, 'the perimeter 4a', 'পৰিসীমা 4a', None, None),
               (2 * a, 'twice the side', 'বাহুৰ দুগুণ', None, None),
               (a * a / 2, 'half the area', 'কালিৰ আধা', None, None),
               (a * a + 2 * a, 'the area plus twice the side', 'কালি আৰু বাহুৰ দুগুণৰ যোগফল', None, None)]
    elif 'perimeter of a square of side' in s:
        a = n[0]
        out = [(4 * a, 'the perimeter 4a', 'পৰিসীমা 4a', '4 × %s' % fmt(a), '4 × %s' % fmt(a)),
               (a * a, 'the area', 'কালি', None, None),
               (2 * a, 'twice the side', 'বাহুৰ দুগুণ', None, None),
               (4 * a + 4, 'the perimeter plus four', 'পৰিসীমা আৰু চাৰিৰ যোগফল', None, None)]
    elif 'area of a triangle with base' in s:
        b, h = n[0], n[1]
        out = [(b * h / 2, 'the area ½ × base × height', 'কালি ½ × ভূমি × উচ্চতা',
                '½ × %s × %s' % (fmt(b), fmt(h)), '½ × %s × %s' % (fmt(b), fmt(h))),
               (b * h, 'base times height, without the half', 'ভূমি × উচ্চতা, আধা নোহোৱাকৈ', None, None),
               (b + h, 'base plus height', 'ভূমি আৰু উচ্চতাৰ যোগফল', None, None),
               (2 * b * h, 'twice base times height', 'ভূমি × উচ্চতাৰ দুগুণ', None, None)]
    elif 'area of a triangle with sides' in s:
        a, b, c = n[0], n[1], n[2]
        sp = (a + b + c) / 2
        area = math.sqrt(sp * (sp - a) * (sp - b) * (sp - c))
        out = [(area, "Heron's formula on the three sides", 'তিনি বাহুৰ হিৰণৰ সূত্ৰ',
                's = (%s + %s + %s)/2 = %s, area = √(s(s−a)(s−b)(s−c))' % (fmt(a), fmt(b), fmt(c), fmt(sp)),
                's = (%s + %s + %s)/2 = %s, কালি = √(s(s−a)(s−b)(s−c))' % (fmt(a), fmt(b), fmt(c), fmt(sp))),
               (2 * area, 'twice the area', 'কালিৰ দুগুণ', None, None),
               (a + b + c, 'the perimeter', 'পৰিসীমা', None, None),
               (sp, 'the semi-perimeter', 'অৰ্ধ-পৰিসীমা', None, None)]
    elif 'area of a trapezium' in s:
        a, b, h = n[0], n[1], n[2]
        out = [((a + b) / 2 * h, 'the area ½(a + b)h', 'কালি ½(a + b)h',
                '½ × (%s + %s) × %s' % (fmt(a), fmt(b), fmt(h)), '½ × (%s + %s) × %s' % (fmt(a), fmt(b), fmt(h))),
               ((a + b) * h, 'the sum of the parallel sides times the height, without the half', 'সমান্তৰাল বাহুৰ যোগফল × উচ্চতা, আধা নোহোৱাকৈ', None, None),
               ((a + b) / 2, 'the average of the parallel sides', 'সমান্তৰাল বাহুৰ গড়', None, None),
               (a * b, 'the two parallel sides multiplied', 'দুয়ো সমান্তৰাল বাহুৰ পূৰণফল', None, None)]
    elif 'area of a parallelogram' in s:
        b, h = n[0], n[1]
        out = [(b * h, 'the area base × height', 'কালি ভূমি × উচ্চতা', '%s × %s' % (fmt(b), fmt(h)), '%s × %s' % (fmt(b), fmt(h))),
               (2 * (b + h), 'the perimeter', 'পৰিসীমা', None, None),
               (b + h, 'base plus height', 'ভূমি আৰু উচ্চতাৰ যোগফল', None, None),
               (b * h / 2, 'half the area, as for a triangle', 'আধা কালি, ত্ৰিভুজৰ দৰে', None, None)]
    elif 'area of a rhombus' in s:
        d1, d2 = n[0], n[1]
        out = [(d1 * d2 / 2, 'the area ½ × d₁ × d₂', 'কালি ½ × d₁ × d₂',
                '½ × %s × %s' % (fmt(d1), fmt(d2)), '½ × %s × %s' % (fmt(d1), fmt(d2))),
               (d1 * d2, 'the diagonals multiplied, without the half', 'কৰ্ণৰ পূৰণফল, আধা নোহোৱাকৈ', None, None),
               (d1 + d2, 'the sum of the diagonals', 'কৰ্ণৰ যোগফল', None, None),
               ((d1 + d2) / 2, 'the average of the diagonals', 'কৰ্ণৰ গড়', None, None)]
    return out


def equi_label(text, a2, area):
    """name one option of an equilateral-triangle row by the form it is written in"""
    coef = float(re.match(r'\d+(?:\.\d+)?', text).group(0))
    root = '√3' in text
    over2 = '/2' in text
    if root and over2:
        return 'twice the area, a²√3/2', 'কালিৰ দুগুণ, a²√3/2'
    if root and not over2:
        if abs(coef - a2) < 1e-6:
            return 'the same area written again', 'একেই কালি পুনৰ লিখা'
        if abs(coef - 3 * math.sqrt(a2)) < 1e-6:
            return 'the perimeter 3a written over four', 'পৰিসীমা 3a ক চাৰিৰে হৰ কৰি'
        return 'a coefficient that is neither a² nor 3a', 'a² বা 3a ৰ কোনোটোৱেই নোহোৱা সহগ'
    if not root and abs(coef - a2) < 1e-6:
        return 'a²/4, with the root of three dropped', 'a²/4, তিনৰ মূল এৰি দি'
    return 'the perimeter 3a written over four', 'পৰিসীমা 3a ক চাৰিৰে হৰ কৰি'


def label_for(value, cands, skip):
    for v, en, as_, _, _ in cands:
        if v is None or v == skip:
            continue
        if abs(float(v) - float(value)) < 0.02:
            return en, as_
    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        stem = q['q']['en']
        cands = candidates(stem)
        if not cands:
            raise SystemExit('row %d: no candidates for %r' % (i, stem))
        value, en_name, as_name, en_formula, as_formula = cands[0]
        opts = [o['en'] for o in q['options']]
        key = opts[q['correct']]
        # the unit follows the quantity asked for, not the way the options happen to be written
        base = 'm' if re.search(r'\bm\b', stem) and not re.search(r'\bcm\b', stem) else 'cm'
        squared = ('area' in stem.lower() or 'attached' in stem.lower())
        unit = base + ('²' if squared else '')
        if '√3' in key:
            a2 = value * 4 / math.sqrt(3)
            head_en = ('The area of an equilateral triangle is √3/4 times the square of its side, so √3/4 × %s = '
                       '%s√3/4 cm², which is option %s.'
                       % (fmt(a2), fmt(a2), LETTER[q['correct']]))
            head_as = ('সমবাহু ত্ৰিভুজৰ কালি বাহুৰ বৰ্গৰ √3/4 গুণ, গতিকে √3/4 × %s = %s√3/4 বৰ্গ ছে.মি., যি বিকল্প %s।'
                       % (fmt(a2), fmt(a2), LETTER[q['correct']]))
        else:
            head_en = ('The quantity asked for is %s, so %s = %s %s, which is option %s.'
                       % (en_name, en_formula, fmt(value), unit, LETTER[q['correct']]))
            head_as = ('শুধা ৰাশিটো %s, গতিকে %s = %s %s, যি বিকল্প %s।'
                       % (as_name, as_formula, fmt(value), unit, LETTER[q['correct']]))
        parts_en, parts_as = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            if '√3' in key:
                en, as_ = equi_label(o['en'], value * 4 / math.sqrt(3), value)
                parts_en.append('option %s holds %s, %s' % (LETTER[j], o['en'], en))
                parts_as.append('বিকল্প %s ত %s, %s' % (LETTER[j], o['en'], as_))
                continue
            v = mens.num(o['en'])
            hit = label_for(v, cands, value)
            if hit is None:
                d = v - float(value)
                en = ('%s %s than the correct value, so it is no quantity of this figure'
                      % (fmt(abs(d)), 'more' if d > 0 else 'less'))
                as_ = ('শুদ্ধ মানতকৈ %s %s, গতিকে এই আকৃতিৰ কোনো ৰাশি নহয়'
                       % (fmt(abs(d)), 'বেছি' if d > 0 else 'কম'))
            else:
                en, as_ = hit
            parts_en.append('option %s holds %s, %s' % (LETTER[j], o['en'], en))
            parts_as.append('বিকল্প %s ত %s, %s' % (LETTER[j], o['en'], as_))
        en = head_en + ' The other options are other quantities of the same figure: %s.' % ', '.join(parts_en)
        as_ = head_as + ' আন বিকল্পবোৰ একেই আকৃতিৰ আন ৰাশি: %s।' % ', '.join(parts_as)
        q['explanation'] = {'en': en, 'as': as_}
    import render
    render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
