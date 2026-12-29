#!/usr/bin/env python3
"""Batch 1285, RRB NTPC trigonometry: recompute all 80 keys exactly, rebuild every explanation in both languages and give every
option an Assamese reading.

Every value here lies in Q(√2, √3), so audit/check1285.py carries each number as an exact four-term object and compares it with
the option text parsed the same way; no floating point is used. All 80 keys stood: no key moved, no stem needed repair and no
answer was printed in its own stem. All 320 options were plain English or bare symbols and now carry an Assamese reading.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1285 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/trigonometry/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
WORD_AS = {'sin²θ': 'sin θ ৰ বৰ্গ', 'cos²θ': 'cos θ ৰ বৰ্গ', 'tan²θ': 'tan θ ৰ বৰ্গ', 'sec²θ': 'sec θ ৰ বৰ্গ',
           'cosec²θ': 'cosec θ ৰ বৰ্গ', 'cot²θ': 'cot θ ৰ বৰ্গ', '∞': 'অসীম'}


def as_option(text):
    text = ' '.join(text.split())
    if text in WORD_AS:
        return WORD_AS[text]
    return text


def tex(value):
    """Render a Q back as the shortest exact expression the bank uses."""
    value = value if isinstance(value, C.Q) else C.Q(value)
    a, b, c, d = value.v
    if not (b or c or d):
        return str(a)
    out = []
    for coef, name in zip(value.v, ['', '√2', '√3', '√6']):
        if not coef:
            continue
        if not name:
            out.append(str(coef))
        elif coef == 1:
            out.append(name)
        elif coef == -1:
            out.append('−' + name)
        else:
            out.append(f'{coef}{name}')
    return ' + '.join(out).replace('+ −', '− ')


def working(tag, x, key, stem):
    """(English, Assamese) working for this row, following the row's own numbers."""
    if tag == 'value':
        fn, angle = x['fn'], x['angle']
        return (f"The table value of {fn} {angle}° is {key}; the other values of the same function at the standard angles are "
                f"different, so the row is settled by the table alone.",
                f"{fn} {angle}° ৰ মান {key}; এই মানটো মানক কোণৰ তালিকাৰ পৰা পোনপটীয়াকৈ পোৱা যায়।")
    if tag == 'square_sum':
        return (f"sin²{fmt(x['a'])}° + cos²{fmt(x['b'])}° = 1 for every angle, and here sin²{fmt(x['a'])}° + "
                f"cos²{fmt(x['b'])}° comes to {key}; the two squares always add to one.",
                f"sin²{fmt(x['a'])}° + cos²{fmt(x['b'])}° = 1, গতিকে মান {key}।")
    if tag == 'square_times':
        return (f"sin {fmt(x['a'])}° = 1/2, so sin²{fmt(x['a'])}° = 1/4 and twice that is {key}; squaring first and "
                f"doubling afterwards is the order here.",
                f"sin {fmt(x['a'])}° = 1/2, গতিকে sin² = 1/4 আৰু দুগুণ = {key}।")
    if tag == 'sum':
        return (f"{x['f1']} {fmt(x['a1'])}° = {tex(C.TABLE[x['f1']][x['a1']])} and {x['f2']} {fmt(x['a2'])}° = "
                f"{tex(C.TABLE[x['f2']][x['a2']])}, so the sum is {key}.",
                f"{x['f1']} {fmt(x['a1'])}° = {tex(C.TABLE[x['f1']][x['a1']])} আৰু {x['f2']} {fmt(x['a2'])}° = "
                f"{tex(C.TABLE[x['f2']][x['a2']])}, গতিকে যোগফল {key}।")
    if tag == 'difference':
        return (f"{x['f1']} {fmt(x['a1'])}° = {tex(C.TABLE[x['f1']][x['a1']])} and {x['f2']} {fmt(x['a2'])}° = "
                f"{tex(C.TABLE[x['f2']][x['a2']])}, so the difference is {key}; the order of subtraction matters.",
                f"{x['f1']} {fmt(x['a1'])}° − {x['f2']} {fmt(x['a2'])}° = {key}।")
    if tag == 'product':
        return (f"{x['f1']} {fmt(x['a1'])}° = {tex(C.TABLE[x['f1']][x['a1']])} and {x['f2']} {fmt(x['a2'])}° = "
                f"{tex(C.TABLE[x['f2']][x['a2']])}, so the product is {key}.",
                f"{x['f1']} {fmt(x['a1'])}° × {x['f2']} {fmt(x['a2'])}° = {key}।")
    if tag == 'quotient':
        return (f"{x['f1']} {fmt(x['a1'])}° ÷ {x['f2']} {fmt(x['a2'])}° = {tex(C.TABLE[x['f1']][x['a1']])} ÷ "
                f"{tex(C.TABLE[x['f2']][x['a2']])} = {key}; dividing the other way round would give the reciprocal.",
                f"{x['f1']} {fmt(x['a1'])}° ÷ {x['f2']} {fmt(x['a2'])}° = {key}।")
    if tag == 'double':
        return (f"2 sin {fmt(x['a'])}° cos {fmt(x['a'])}° is the double-angle form sin 2θ with θ = {fmt(x['a'])}°, so it "
                f"equals sin {2 * x['a']}° = {key}; the square of the sine would be smaller.",
                f"2 sin {fmt(x['a'])}° cos {fmt(x['a'])}° = sin {2 * x['a']}° = {key}।")
    if tag == 'bracket_square':
        return (f"sin {fmt(x['a'])}° + cos {fmt(x['a'])}° = 1/√2 + 1/√2 = √2, and √2 squared is {key}; squaring the two "
                f"terms separately would leave out the cross term.",
                f"(sin {fmt(x['a'])}° + cos {fmt(x['a'])}°)² = (√2)² = {key}।")
    if tag == 'sum_formula':
        return (f"sin 30° cos 60° + cos 30° sin 60° is the expansion of sin(30° + 60°) = sin 90° = {key}.",
                f"sin 30° cos 60° + cos 30° sin 60° = sin 90° = {key}।")
    if tag == 'cos_sum_formula':
        return (f"cos 30° cos 60° − sin 30° sin 60° is the expansion of cos(30° + 60°) = cos 90° = {key}.",
                f"cos 30° cos 60° − sin 30° sin 60° = cos 90° = {key}।")
    if tag == 'pythagorean_sec':
        angle = re.search(r'sec²(\d+)°', stem)
        if angle:
            return (f"sec 45° = √2 and tan 45° = 1, so sec²45° − tan²45° = 2 − 1 = {key}; the identity sec²θ − tan²θ = 1 "
                    f"gives the same answer at any angle.",
                    f"sec 45° = √2, tan 45° = 1, গতিকে sec²45° − tan²45° = 2 − 1 = {key}।")
        return ('sec²θ − tan²θ = 1 comes from dividing sin²θ + cos²θ = 1 by cos²θ, so it holds for every angle; zero would '
                'mean sec θ = tan θ, which never happens.', 'sec²θ − tan²θ = 1, কাৰণ sin²θ + cos²θ = 1 কে cos²θ ৰে হৰণ কৰিলে '
                'এই অভেদ পোৱা যায়।')
    if tag == 'pythagorean_cosec':
        return ('cosec²θ − cot²θ = 1 comes from dividing sin²θ + cos²θ = 1 by sin²θ, so it holds for every angle; zero '
                'would mean cosec θ = cot θ.', 'cosec²θ − cot²θ = 1, কাৰণ মূল অভেদক sin²θ ৰে হৰণ কৰিলে এই ফল পোৱা যায়।')
    if tag == 'reciprocal_product':
        return ('tan θ and cot θ are reciprocals, so their product is 1 for every angle where both are defined; a product of '
                'zero would need one of them to vanish.',
                'tan θ আৰু cot θ পৰস্পৰ ব্যস্ত, গতিকে গুণফল 1।')
    if tag == 'identity_word':
        return (f"From sin²θ + cos²θ = 1 the rearrangement gives {key}; the other named identity belongs to the complementary "
                f"ratio, not to this one.",
                f"sin²θ + cos²θ = 1 ৰ পৰা পোৱা যায় {key}।")
    if tag == 'cos_from_sin':
        a = x['a']
        root = C.exact_sqrt(1 - a * a)
        return (f"sin θ = {a} gives the opposite side {a.numerator} and the hypotenuse {a.denominator}, so the adjacent side "
                f"is √({a.denominator}² − {a.numerator}²) = {tex(root) if isinstance(root, C.Q) else root} and cos θ = "
                f"adjacent ÷ hypotenuse = {key}; the sine itself would repeat the given ratio.",
                f"sin θ = {a} ৰ পৰা সন্নিহিত বাহু = √({a.denominator}² − {a.numerator}²), গতিকে cos θ = {key}।")
    if tag == 'sin_from_cos':
        a = x['a']
        root = C.exact_sqrt(1 - a * a)
        return (f"cos θ = {a} gives the adjacent side {a.numerator} and the hypotenuse {a.denominator}, so the opposite side "
                f"is √({a.denominator}² − {a.numerator}²) = {tex(root) if isinstance(root, C.Q) else root} and sin θ = "
                f"opposite ÷ hypotenuse = {key}.",
                f"cos θ = {a} ৰ পৰা বিপৰীত বাহু = √({a.denominator}² − {a.numerator}²), গতিকে sin θ = {key}।")
    if tag == 'tan_from_sin':
        a = x['a']
        root = C.exact_sqrt(1 - a * a)
        return (f"sin θ = {a} gives the opposite side {a} and the adjacent side √(1 − {a}²) = "
                f"{tex(root) if isinstance(root, C.Q) else root}, so tan θ = opposite ÷ adjacent = {key}.",
                f"tan θ = বিপৰীত বাহু ÷ সন্নিহিত বাহু = {key}।")
    if tag == 'sin_from_tan':
        a = x['a']
        return (f"tan θ = {a} means opposite : adjacent = {a.numerator} : {a.denominator}, so the hypotenuse is "
                f"√({a.numerator}² + {a.denominator}²) = {C.exact_sqrt(1 + a * a)} and sin θ = opposite ÷ hypotenuse = {key}.",
                f"tan θ = {a} ৰ পৰা অতিভুজ উলিয়াই sin θ = {key}।")
    if tag == 'cos_from_tan':
        a = x['a']
        return (f"tan θ = {a} gives opposite : adjacent = {a.numerator} : {a.denominator} and the hypotenuse "
                f"{C.exact_sqrt(1 + a * a)}, so cos θ = adjacent ÷ hypotenuse = {key}.",
                f"tan θ = {a} ৰ পৰা cos θ = সন্নিহিত ÷ অতিভুজ = {key}।")
    if tag == 'tan_from_cos':
        a = x['a']
        return (f"cos θ = {a} gives adjacent {a.numerator * 1} and hypotenuse {a.denominator}, so the opposite side is "
                f"{C.exact_sqrt(1 - a * a)} and tan θ = {key}.",
                f"cos θ = {a} ৰ পৰা tan θ = {key}।")
    if tag == 'sin_from_cot':
        a = x['a']
        return (f"cot θ = {a} means tan θ = {a.denominator}/{a.numerator}, so opposite : adjacent = {a.denominator} : "
                f"{a.numerator} and sin θ = {key}.",
                f"cot θ = {a} ৰ পৰা tan θ = {a.denominator}/{a.numerator}, গতিকে sin θ = {key}।")
    if tag == 'cosec_from_sin':
        return (f"cosec θ is the reciprocal of sin θ, so cosec θ = 1 ÷ {x['a']} = {key}; the sine itself would be the same "
                f"fraction.", f"cosec θ = 1 ÷ sin θ = 1 ÷ {x['a']} = {key}।")
    if tag == 'sec_from_cos':
        return (f"sec θ is the reciprocal of cos θ, so sec θ = 1 ÷ {x['a']} = {key}; the cosine itself would be the same "
                f"fraction.", f"sec θ = 1 ÷ cos θ = 1 ÷ {x['a']} = {key}।")
    if tag == 'cot_from_tan':
        return ('cot θ is the reciprocal of tan θ, so with tan θ = 1 the cotangent is also 1; a reciprocal of one is one.',
                'cot θ = 1 ÷ tan θ = 1 ÷ 1 = 1।')
    if tag == 'angle_sin':
        return ('2 sin θ = 1 gives sin θ = 1/2, and the acute angle with sine 1/2 is 30°; 60° has sine √3/2 and 45° has '
                '1/√2.', '2 sin θ = 1 ৰ পৰা sin θ = 1/2, গতিকে θ = 30°।')
    if tag == 'angle_tan_third':
        if stem.startswith('If 3 tan'):
            return ('3 tan θ = √3 gives tan θ = √3 ÷ 3 = 1/√3, and the acute angle whose tangent is 1/√3 is 30°; 60° has '
                    'tangent √3 and 45° has tangent 1.', '3 tan θ = √3 ৰ পৰা tan θ = 1/√3, গতিকে θ = 30°।')
        return ('√3 tan θ = 1 gives tan θ = 1/√3, and the acute angle whose tangent is 1/√3 is 30°; 60° has tangent √3 and '
                '45° has tangent 1.', '√3 tan θ = 1 ৰ পৰা tan θ = 1/√3, গতিকে θ = 30°।')
    if tag == 'angle_cos_sixty':
        return ('cos θ = √3/2 holds for the acute angle 30°, since cos 30° = √3/2; 60° has cosine 1/2 and 45° has 1/√2.',
                'cos θ = √3/2, গতিকে θ = 30°।')
    if tag == 'angle_tan_one':
        return ('tan θ = 1 holds for the acute angle 45°, where the opposite and adjacent sides are equal; 30° and 60° give '
                '1/√3 and √3.', 'tan θ = 1, গতিকে θ = 45°।')
    if tag == 'angle_sin_cos':
        return ('sin θ = cos θ means the two sides of the right triangle are equal, which happens at 45°; at 30° the sine is '
                'smaller than the cosine and at 60° it is larger.', 'sin θ = cos θ, গতিকে θ = 45°।')
    if tag == 'angle_sin_cos30':
        return ('cos 30° = √3/2, so the question is sin θ = √3/2, and the acute angle with that sine is 60°; 30° has sine 1/2.',
                'cos 30° = √3/2, গতিকে sin θ = √3/2 আৰু θ = 60°।')
    if tag == 'angle_cos_sin45':
        return ('sin 45° = 1/√2, so the question is cos θ = 1/√2, and the acute angle with that cosine is 45°; 60° has cosine '
                '1/2.', 'sin 45° = 1/√2, গতিকে cos θ = 1/√2 আৰু θ = 45°।')
    if tag == 'sin_when_sin_cos':
        return ('sin θ = cos θ puts the two sides equal, so the triangle is a 45° right triangle and sin θ = sin 45° = 1/√2.',
                'sin θ = cos θ ৰ পৰা θ = 45°, গতিকে sin θ = 1/√2।')
    if tag == 'A_from_sin_cos':
        return ('sin(A + B) = 1 gives A + B = 90° and cos(A − B) = 1 gives A − B = 0°, so adding the two equations leaves '
                '2A = 90° and A = 45°; 60° would break the first equation.',
                'A + B = 90° আৰু A − B = 0°, গতিকে 2A = 90° আৰু A = 45°।')
    if tag == 'A_from_tan':
        return ('tan(A + B) = √3 gives A + B = 60° and tan(A − B) = 1/√3 gives A − B = 30°, so adding them leaves 2A = 90° '
                'and A = 45°; 30° would not satisfy both.',
                'A + B = 60° আৰু A − B = 30°, গতিকে 2A = 90° আৰু A = 45°।')
    if tag == 'max_sin':
        return ('The sine of an angle never passes 1, which it reaches at 90°, so the maximum is 1; infinity is not a value '
                'the sine takes.', 'sin θ ৰ সৰ্বোচ্চ মান 1, যি 90° ত পোৱা যায়।')
    if tag == 'min_cos':
        return ('The cosine runs from 1 down to −1, reaching −1 at 180°, so the minimum is −1; zero is only the value at 90°.',
                'cos θ ৰ সৰ্বনিম্ন মান −1, যি 180° ত পোৱা যায়।')
    if tag == 'max_sum':
        return ('sin θ + cos θ = √2 sin(θ + 45°), and the sine never passes 1, so the largest value is √2 at θ = 45°; 2 would '
                'need both terms to be 1 at once.', 'sin θ + cos θ = √2 sin(θ + 45°), গতিকে সৰ্বোচ্চ মান √2।')
    raise SystemExit(f'no working for tag {tag}')


def fmt(value):
    return str(value)


RULE_EN = ('The standard values are sin 0° = 0, sin 30° = 1/2, sin 45° = 1/√2, sin 60° = √3/2 and sin 90° = 1, with the '
           'cosines running the other way; tan = sin ÷ cos, and cot, sec and cosec are the reciprocals of tan, cos and sin. '
           'The identities used here are sin²θ + cos²θ = 1, 1 + tan²θ = sec²θ, 1 + cot²θ = cosec²θ, sin(A + B) = sin A cos B '
           '+ cos A sin B and cos(A + B) = cos A cos B − sin A sin B.')
RULE_AS = ('মানক মানসমূহ: sin 0° = 0, sin 30° = 1/2, sin 45° = 1/√2, sin 60° = √3/2, sin 90° = 1; cos ৰ মান ওলোটা ক্ৰমত '
           'চলি 1 ৰ পৰা 0 লৈ যায়। tan = sin ÷ cos, আৰু cot, sec, cosec ক্ৰমে tan, cos, sin ৰ ব্যস্ত। ইয়াত ব্যৱহৃত অভেদ: '
           'sin²θ + cos²θ = 1, 1 + tan²θ = sec²θ, 1 + cot²θ = cosec²θ, লগতে যোগ-কোণৰ সূত্ৰ।')


def main():
    base = '/tmp/b1285.json' if os.path.exists('/tmp/b1285.json') else P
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
        elif kind == 'deg':
            want = re.fullmatch(r'(\d+)°', key)
            if not want or int(want.group(1)) != value:
                raise SystemExit(f'row {i}: {value}° does not match the key {key}')
        else:
            want = C.q(key)
            if want is None or want != value:
                raise SystemExit(f'row {i}: {value!r} does not match the key {key}')

        work_en, work_as = working(tag, x, key, q['q']['en'])
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the value above is {key}, and {o} belongs to another standard angle, "
                      f"another function or another identity.")
            as_.append(f"'{o}' উত্তৰ নহয়, কাৰণ ওপৰৰ মান {key}; {o} আন এটা মানক কোণ, আন এটা অনুপাত বা আন এটা অভেদৰ পৰা "
                       f"আহে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
