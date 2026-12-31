"""Write the explanations of the simplification file from each row's own numbers."""
import json
import math
import re
import sys
from fractions import Fraction as Fr

sys.path.insert(0, 'audit')
import simp as S

P = S.P
LETTER = 'ABCD'


def fmt(v):
    v = Fr(v)
    text = str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)
    return text.replace('-', '−')


def signed_terms(b):
    e = b.replace('×', '*').replace('÷', '/')
    parts, cur, depth = [], '', 0
    for i, ch in enumerate(e):
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch in '+-' and depth == 0 and i:
            parts.append(cur)
            cur = ''
        cur += ch
    parts.append(cur)
    parts = [t.strip() for t in parts if t.strip()]
    out = []
    for t in parts:
        sign = 1
        if t[0] in '+-':
            sign = -1 if t[0] == '-' else 1
            t = t[1:].strip()
        out.append((sign, t, S.eval_expr(t)))
    return out


def steps_bodmas(b):
    """evaluate the multiplication and division terms first, then add and subtract"""
    e = b.replace('×', '*').replace('÷', '/')
    terms = re.findall(r'\([^)]*\)|[^+\-]+', e)
    return terms


def cands(q):
    b = S.body_of(q['q']['en'])
    v = S.solve(q['q']['en'])[1]
    out = []
    kind = S.solve(q['q']['en'])[0]
    if kind in ('bodmas',):
        out += [(Fr(0), 'zero', 'শূন্য'),
                (v * 2, 'twice the answer', 'উত্তৰৰ দুগুণ'),
                (v + 4, 'four more than the answer', 'উত্তৰতকৈ চাৰি বেছি'),
                (v - 4, 'four less than the answer', 'উত্তৰতকৈ চাৰি কম')]
    elif kind in ('fraction-sum', 'fraction-divide', 'continued'):
        out += [(v * 2, 'twice the answer', 'উত্তৰৰ দুগুণ'),
                (1 / v if v else Fr(0), 'the reciprocal of the answer', 'উত্তৰৰ প্ৰতিলোম'),
                (v + Fr(1, 12), 'one twelfth more than the answer', 'উত্তৰতকৈ এদ্বাদশ বেছি'),
                (v - Fr(1, 12), 'one twelfth less than the answer', 'উত্তৰতকৈ এদ্বাদশ কম')]
    elif kind == 'power':
        out += [(v * 2, 'twice the answer', 'উত্তৰৰ দুগুণ'),
                (v * 4, 'four times the answer', 'উত্তৰৰ চাৰিগুণ'),
                (v + 4, 'four more than the answer', 'উত্তৰতকৈ চাৰি বেছি')]
    elif kind == 'sqrt-dec':
        out += [(v * 2, 'twice the root, which squares to four times the number', 'মূলৰ দুগুণ, যাৰ বৰ্গ মূল সংখ্যাৰ চাৰিগুণ'),
                (v / 2, 'half the root', 'মূলৰ আধা'),
                (v + Fr(1, 100), 'one hundredth more', 'এশ ভাগৰ এভাগ বেছি')]
    elif kind == 'percent':
        out += [(v * 2, 'twice the answer', 'উত্তৰৰ দুগুণ'),
                (v / 2, 'half the answer', 'উত্তৰৰ আধা'),
                (v + Fr(2), 'two more than the answer', 'উত্তৰতকৈ দুই বেছি')]
    return out


def head_en(q, K):
    b = S.body_of(q['q']['en'])
    kind, v = S.solve(q['q']['en'])
    v = fmt(v)
    if kind == 'bodmas':
        parts = signed_terms(b)
        shown = ' '.join((('− ' if sign < 0 else ('+ ' if i else '')) + fmt(abs(val)))
                         for i, (sign, _t, val) in enumerate(parts))
        if '√' in b:
            return ('Each square root is taken before the additions, so the expression reduces to %s = %s, option %s.'
                    % (shown, v, K))
        return ('In BODMAS every product and quotient is settled before the additions, so the expression reduces to %s '
                '= %s, option %s.' % (shown, v, K))
    if kind == 'fraction-sum':
        dens = [int(d) for d in re.findall(r'/(\d+)', b)]
        L = 1
        for d in dens:
            L = L * d // math.gcd(L, d)
        return ('Take the LCM of the denominators %s, which is %d, put every fraction over it and add the numerators, '
                'and the sum is %s, option %s.' % (', '.join(map(str, dens)), L, v, K))
    if kind == 'fraction-divide':
        left, right = b.split('÷', 1)
        left = left.strip().strip('()')
        right = right.strip()
        tail = ''
        if '+' in right:
            right, tail = right.split('+', 1)
            tail = tail.strip()
        lv, rv = S.eval_expr(left), S.eval_expr(right.strip())
        q = lv / rv
        if tail:
            return ('Division by a fraction is multiplication by its reciprocal, so %s × %s = %s, and adding %s gives '
                    '%s, option %s.' % (fmt(lv), fmt(1 / rv), fmt(q), tail, v, K))
        return ('Division by a fraction is multiplication by its reciprocal, so %s × %s = %s, option %s.'
                % (fmt(lv), fmt(1 / rv), fmt(q), K))
    if kind == 'continued':
        return ('Work from the innermost fraction outwards: each layer becomes a single fraction before it is inverted, '
                'and the whole expression is %s, option %s.' % (v, K))
    if kind == 'power':
        if '√' in b and '²' not in b:
            parts = signed_terms(b)
            shown = ' '.join((('− ' if sign < 0 else ('+ ' if i else '')) + fmt(abs(val)))
                             for i, (sign, _t, val) in enumerate(parts))
            return ('Take each square root first, then apply the signs: %s = %s, option %s.' % (shown, v, K))
        if '√' in b:
            roots = [fmt(S.eval_expr('SQRT(' + x + ')')) for x in re.findall(r'√([\d.]+)', b)]
            return ('The square roots are taken first, %s, and their sum is squared, giving %s, option %s.'
                    % (' and '.join(roots), v, K))
        if b.count('³') == 2:
            a, c = [int(x) for x in re.findall(r'(\d+)³', b)]
            return ('The cubes are %d³ = %d and %d³ = %d, and the difference is %s, option %s.'
                    % (a, a ** 3, c, c ** 3, v, K))
        nums = [int(x) for x in re.findall(r'\d+', b)]
        a, c = nums[0], nums[1]
        return ('Each bracket is squared on its own, %d + %d = %d and %d − %d = %d, and the squares differ by %s, which '
                'is four times the product %d × %d, option %s.'
                % (a, c, a + c, a, c, abs(a - c), v, a, c, K))
    if kind == 'sqrt-dec':
        root = S.solve(q['q']['en'])[1]
        dec = ('%.6f' % float(root)).rstrip('0').rstrip('.')
        return ('The square root of a decimal is found by pairing digits from the decimal point, and the root of %s is '
                '%s, option %s.' % (b[1:], dec, K))
    pct, num = b.split('% of')
    p = pct.strip()
    pv = p if re.fullmatch(r'[\d.]+', p) else fmt(S.eval_expr(p))
    return ('A percentage is a fraction over 100, so %s%% of %s is %s × %s/100 = %s, option %s.'
            % (pv, num.strip(), pv, num.strip(), v, K))


def head_as(q, K):
    b = S.body_of(q['q']['en'])
    kind, v = S.solve(q['q']['en'])
    v = fmt(v)
    if kind == 'bodmas':
        parts = signed_terms(b)
        shown = ' '.join((('− ' if sign < 0 else ('+ ' if i else '')) + fmt(abs(val)))
                         for i, (sign, _t, val) in enumerate(parts))
        if '√' in b:
            return ('যোগ-বিয়োগৰ আগতে প্ৰতিটো বৰ্গমূল লোৱা হয়, গতিকে ৰাশিটো %s = %s হয়, বিকল্প %s.' % (shown, v, K))
        return ('BODMAS মতে যোগ-বিয়োগৰ আগতে প্ৰতিটো পূৰণ আৰু হৰণ কৰা হয়, গতিকে ৰাশিটো %s = %s হয়, বিকল্প %s.'
                % (shown, v, K))
    if kind == 'fraction-sum':
        dens = [int(d) for d in re.findall(r'/(\d+)', b)]
        L = 1
        for d in dens:
            L = L * d // math.gcd(L, d)
        return ('হৰবোৰ %s ৰ LCM %d লৈ প্ৰতিটো ভগ্নাংশ ৰূপান্তৰ কৰি লববোৰ যোগ কৰা হয়, গতিকে যোগফল %s, বিকল্প %s.'
                % (', '.join(map(str, dens)), L, v, K))
    if kind == 'fraction-divide':
        left, right = b.split('÷', 1)
        left = left.strip().strip('()')
        right = right.strip()
        tail = ''
        if '+' in right:
            right, tail = right.split('+', 1)
            tail = tail.strip()
        lv, rv = S.eval_expr(left), S.eval_expr(right.strip())
        if tail:
            return ('ভগ্নাংশেৰে হৰণ কৰা মানে তাৰ প্ৰতিলোমেৰে পূৰণ, গতিকে %s × %s = %s, আৰু %s যোগ কৰিলে %s পোৱা যায়, '
                    'বিকল্প %s.' % (fmt(lv), fmt(1 / rv), fmt(lv / rv), tail, v, K))
        return ('ভগ্নাংশেৰে হৰণ কৰা মানে তাৰ প্ৰতিলোমেৰে পূৰণ, গতিকে %s × %s = %s, বিকল্প %s.'
                % (fmt(lv), fmt(1 / rv), fmt(lv / rv), K))
    if kind == 'continued':
        return ('আটাইতকৈ ভিতৰৰ ভগ্নাংশৰ পৰা আৰম্ভ কৰি বাহিৰলৈকে ক্ৰমে সৰল কৰা হয়, গতিকে সম্পূৰ্ণ ৰাশিৰ মান %s, বিকল্প %s.'
                % (v, K))
    if kind == 'power':
        if '√' in b and '²' not in b:
            parts = signed_terms(b)
            shown = ' '.join((('− ' if sign < 0 else ('+ ' if i else '')) + fmt(abs(val)))
                             for i, (sign, _t, val) in enumerate(parts))
            return ('প্ৰথমে প্ৰতিটো বৰ্গমূল লৈ তাৰ পিছত চিহ্ন প্ৰয়োগ কৰা হয়: %s = %s, বিকল্প %s.' % (shown, v, K))
        if '√' in b:
            return ('প্ৰথমে বৰ্গমূলবোৰ লোৱা হয়, তাৰ পিছত যোগফলৰ বৰ্গ কৰা হয়, যাৰ পৰা %s পোৱা যায়, বিকল্প %s.' % (v, K))
        if b.count('³') == 2:
            a, c = [int(x) for x in re.findall(r'(\d+)³', b)]
            return ('%d³ = %d আৰু %d³ = %d, গতিকে পাৰ্থক্য %s, বিকল্প %s.' % (a, a ** 3, c, c ** 3, v, K))
        nums = [int(x) for x in re.findall(r'\d+', b)]
        a, c = nums[0], nums[1]
        return ('প্ৰতিটো বন্ধনীৰ বৰ্গ লোৱা হয়, %d + %d = %d আৰু %d − %d = %d, গতিকে পাৰ্থক্য %s, অৰ্থাৎ %d × %d ৰ চাৰিগুণ, '
                'বিকল্প %s.' % (a, c, a + c, a, c, abs(a - c), v, a, c, K))
    if kind == 'sqrt-dec':
        dec = ('%.6f' % float(S.solve(q['q']['en'])[1])).rstrip('0').rstrip('.')
        return ('দশমিক সংখ্যাৰ বৰ্গমূল দশমিক বিন্দুৰ পৰা অংক যোৰা পাতি উলিওৱা হয়, আৰু %s ৰ মূল %s, বিকল্প %s.'
                % (b[1:], dec, K))
    pct, num = b.split('% of')
    return ('শতাংশ মানে 100 ৰ ওপৰত ভগ্নাংশ, গতিকে %s ৰ %s%% = %s, বিকল্প %s.'
            % (num.strip(), pct.strip(), v, K))


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for q in qs:
        K = LETTER[q['correct']]
        v = S.solve(q['q']['en'])[1]
        cs = cands(q)
        pe, pa = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            try:
                x = Fr(o['en'].strip())
            except Exception:
                x = Fr(float(o['en'])).limit_denominator(10 ** 6)
            hit = next(((en, as_) for cv, en, as_ in cs if cv == x), None)
            if hit is None:
                if x > v:
                    en, as_ = 'a value larger than the answer', 'উত্তৰতকৈ ডাঙৰ মান'
                else:
                    en, as_ = 'a value smaller than the answer', 'উত্তৰতকৈ সৰু মান'
            else:
                en, as_ = hit
            pe.append('option %s holds %s, %s' % (LETTER[j], o['en'], en))
            pa.append('বিকল্প %s ত %s, %s' % (LETTER[j], o['en'], as_))
        q['explanation'] = {
            'en': head_en(q, K) + ' The other options are other quantities of this row: %s.' % ', '.join(pe),
            'as': head_as(q, K) + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % ', '.join(pa),
        }
    import render
    render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
