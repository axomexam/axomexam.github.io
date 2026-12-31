"""Write the explanations of the problems-on-ages file from each row's own numbers."""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import ages as A

P = A.P
LETTER = 'ABCD'
WORD = {'three': 3, 'two': 2, 'four': 4, 'five': 5}


def fmt(x):
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    for scale in (10, 100):
        if (x * scale).denominator == 1:
            return ('%.1f' if scale == 10 else '%.2f') % float(x)
    return '%d/%d' % (x.numerator, x.denominator)


def parts(stem):
    s = stem.lower()
    if 'average age' in s:
        n, total = re.search(r'total age of (\d+) members .* is (\d+) years', s).groups()
        return ('average', int(n), int(total))
    if 'what will be his age' in s:
        age, add = re.search(r'is (\d+) years old.*after (\d+) years', s).groups()
        return ('after', int(age), int(add))
    if 'years ago' in s:
        return ('past', int(re.search(r'(\d+) years ago', s).group(1)),
                int(re.search(r'was (\d+) times', s).group(1)),
                int(re.search(r'is (\d+) times', s).group(1)))
    if 'ratio becomes' in s:
        a, b, n, p, q = [int(x) for x in re.findall(r'\d+', s)][:5]
        return ('ratio-after', a, b, n, p, q, 'b' if "b's" in s else 'a')
    if 'father is' in s and 'times as old' in s and 'after' in s:
        return ('future', int(re.search(r'father is (\d+) times', s).group(1)),
                int(re.search(r'after (\d+) years', s).group(1)),
                int(re.search(r'he will be (\d+) times', s).group(1)))
    if 'after how many years' in s:
        f = int(re.search(r'is (\d+) years old', s).group(1))
        son = int(re.search(r'son is (\d+) years old', s).group(1))
        return ('later', f, son)
    if 'sum of the ages' in s and 'difference' in s:
        return ('sumdiff', int(re.search(r'is (\d+) years and', s).group(1)),
                int(re.search(r'difference is (\d+) years', s).group(1)))
    if 'difference of their ages' in s:
        a, b, d = [int(x) for x in re.findall(r'\d+', s)][:3]
        return ('ratiodiff', a, b, d)
    if 'sum of their ages' in s:
        a, b, total = [int(x) for x in re.findall(r'\d+', s)][:3]
        return ('ratiosum', a, b, total)
    if 'years older' in s:
        return ('older', int(re.search(r'is (\d+) years older', s).group(1)),
                int(re.search(r'in (\d+) years', s).group(1)),
                WORD[re.search(r'will be (\w+) times', s).group(1)])
    words = {'two': 2, 'twice': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
    n = int(re.search(r'after (\d+) years', s).group(1))
    m = words.get(re.search(r'is (\w+) times', s).group(1))
    k = words.get(re.search(r'it will be (\w+)', s).group(1))
    return ('word-multiple', m, k, n)


def cands(q):
    p = parts(q['q']['en'])
    kind = p[0]
    v = Fraction(A.solve(q['q']['en'])[1])
    if kind == 'after':
        age, add = p[1], p[2]
        return [(v, 'the age after %d years' % add, '%d বছৰৰ পিছৰ বয়স' % add),
                (Fraction(age), 'the present age, with the years not added', 'বৰ্তমান বয়স, বছৰ যোগ নকৰাকৈ'),
                (Fraction(add), 'the number of years added', 'যোগ কৰা বছৰ'),
                (Fraction(age - add), 'the age that many years ago', 'সিমান বছৰ পূৰ্বৰ বয়স'),
                (Fraction(2 * age), 'twice the present age', 'বৰ্তমান বয়সৰ দুগুণ')]
    if kind == 'ratiosum':
        a, b, total = p[1], p[2], p[3]
        return [(v, 'the share of %d parts out of %d' % (a, a + b), '%d ভাগৰ পৰা %d ভাগ' % (a + b, a)),
                (Fraction(total * b, a + b), "B's age, the other share", 'B ৰ বয়স, আন অংশ'),
                (Fraction(total), 'the sum itself', 'যোগফল নিজেই'),
                (Fraction(a + b), 'the number of parts', 'ভাগৰ সংখ্যা')]
    if kind == 'ratiodiff':
        a, b, d = p[1], p[2], p[3]
        return [(v, 'the share of %d parts when %d parts are worth %d years' % (a, a - b, d),
                 '%d ভাগৰ মূল্য %d বছৰ হ’লে %d ভাগৰ অংশ' % (a - b, d, a)),
                (Fraction(d * b, a - b), "B's age", 'B ৰ বয়স'),
                (Fraction(d), 'the difference itself', 'পাৰ্থক্য নিজেই'),
                (Fraction(a - b), 'the number of parts in the difference', 'পাৰ্থক্যৰ ভাগৰ সংখ্যা')]
    if kind == 'ratio-after':
        a, b, n, pp, qq, who = p[1], p[2], p[3], p[4], p[5], p[6]
        k = Fraction(n * (qq - pp), pp * b - qq * a)
        return [(v, 'the age from k = %s' % fmt(k), 'k = %s ৰ পৰা পোৱা বয়স' % fmt(k)),
                (b * k if who == 'a' else a * k, "the other person's age", 'আনজনৰ বয়স'),
                (Fraction(n), 'the number of years added', 'যোগ কৰা বছৰ'),
                (Fraction(k), 'the value of one part', 'এক ভাগৰ মান')]
    if kind == 'later':
        f, son = p[1], p[2]
        return [(v, 'the years needed for the father to be twice the son',
                 'পিতাৰ বয়স পুত্ৰৰ দুগুণ হ’বলৈ লগা বছৰ'),
                (Fraction(f - son), 'the present difference in their ages', 'বৰ্তমান বয়সৰ পাৰ্থক্য'),
                (Fraction(son), "the son's present age", 'পুত্ৰৰ বৰ্তমান বয়স'),
                (Fraction(f), "the father's present age", 'পিতাৰ বৰ্তমান বয়স')]
    if kind == 'sumdiff':
        total, diff = p[1], p[2]
        return [(v, 'the elder age, half of sum plus difference', 'যোগফল আৰু পাৰ্থক্যৰ যোগৰ আধা'),
                (Fraction(total - diff, 2), 'the younger age', 'সৰুজনৰ বয়স'),
                (Fraction(total), 'the sum itself', 'যোগফল নিজেই'),
                (Fraction(diff), 'the difference itself', 'পাৰ্থক্য নিজেই')]
    if kind == 'future':
        m, n, k = p[1], p[2], p[3]
        return [(v, "the son's age", 'পুত্ৰৰ বয়স'),
                (Fraction(m) * v, "the father's age", 'পিতাৰ বয়স'),
                (Fraction(n), 'the number of years', 'বছৰৰ সংখ্যা')]
    if kind == 'past':
        n, m, k = p[1], p[2], p[3]
        return [(v, "the son's age", 'পুত্ৰৰ বয়স'),
                (Fraction(k) * v, "the father's age", 'পিতাৰ বয়স'),
                (Fraction(n), 'the number of years ago', 'পূৰ্বৰ বছৰৰ সংখ্যা')]
    if kind == 'average':
        n, total = p[1], p[2]
        return [(v, 'the average, total over members', 'মুঠৰ পৰা সদস্য সংখ্যাৰে হৰণ'),
                (Fraction(total), 'the total, not divided', 'মুঠ, হৰণ নকৰাকৈ'),
                (Fraction(n), 'the number of members', 'সদস্যৰ সংখ্যা'),
                (Fraction(2) * v, 'twice the average', 'গড়ৰ দুগুণ')]
    if kind == 'older':
        gap, n, k = p[1], p[2], p[3]
        return [(v, "the daughter's age", 'জীয়েকৰ বয়স'),
                (v + gap, "the mother's age", 'মাকৰ বয়স'),
                (Fraction(gap), 'the age gap', 'বয়সৰ ব্যৱধান'),
                (Fraction(n), 'the number of years ahead', 'আগলৈ থকা বছৰ')]
    m, k, n = p[1], p[2], p[3]
    return [(v, "the son's age", 'পুত্ৰৰ বয়স'),
            (Fraction(m) * v, "the father's age now", 'পিতাৰ বৰ্তমান বয়স'),
            (Fraction(n), 'the number of years', 'বছৰৰ সংখ্যা')]


def head_en(q, K):
    p = parts(q['q']['en'])
    kind = p[0]
    v = fmt(A.solve(q['q']['en'])[1])
    if kind == 'after':
        return ('Years added to an age simply add on, so %d + %d = %s, option %s.' % (p[1], p[2], v, K))
    if kind == 'ratiosum':
        a, b, total = p[1], p[2], p[3]
        one = total // (a + b)
        return ('The ratio %d : %d splits %d into %d parts, so one part is %d/%d = %d and A is %d × %d = %s, '
                'option %s.' % (a, b, total, a + b, total, a + b, one, a, one, v, K))
    if kind == 'ratiodiff':
        a, b, d = p[1], p[2], p[3]
        one = d // (a - b)
        return ('The ratio %d : %d makes %d parts for the gap, and those parts are worth %d years, so one part is '
                '%d/%d = %d and A is %d × %d = %s, option %s.'
                % (a, b, a - b, d, d, a - b, one, a, one, v, K))
    if kind == 'ratio-after':
        a, b, n, pp, qq, who = p[1], p[2], p[3], p[4], p[5], p[6]
        k = Fraction(n * (qq - pp), pp * b - qq * a)
        mult = b if who == 'b' else a
        return ('Let the ages be %dk and %dk. After %d years the ratio %d : %d means %d(%dk + %d) equals '
                '%d(%dk + %d), that is %dk + %d equals %dk + %d, so k equals %s and %s is %d × %s = %s, option %s.'
                % (a, b, n, pp, qq, qq, a, n, pp, b, n, qq * a, qq * n, pp * b, pp * n, fmt(k),
                   'B' if who == 'b' else 'A', mult, fmt(k), v, K))
    if kind == 'later':
        f, son = p[1], p[2]
        return ('After n years both grow by n, so %d + n equals twice %d + n, that is %d + n equals %d + 2n, and '
                'n = %s, option %s.' % (f, son, f, 2 * son, v, K))
    if kind == 'sumdiff':
        total, diff = p[1], p[2]
        return ('Adding the sum and the difference counts the elder age twice, so (%d + %d)/2 = %d/2 = %s, option %s.'
                % (total, diff, total + diff, v, K))
    if kind == 'future':
        m, n, k = p[1], p[2], p[3]
        return ('Let the son be s and the father %ds. After %d years %ds + %d equals %d times s + %d, which leaves '
                's = %s and the father %d × %s = %s, option %s.'
                % (m, n, m, n, k, n, v, m, v, fmt(Fraction(m) * Fraction(v)), K))
    if kind == 'past':
        n, m, k = p[1], p[2], p[3]
        return ('Let the son be s and the father %ds. %d years ago %ds − %d equalled %d times s − %d, which leaves '
                's = %s and the father %d × %s = %s, option %s.'
                % (m, n, m, n, k, n, v, k, v, fmt(Fraction(k) * Fraction(v)), K))
    if kind == 'average':
        n, total = p[1], p[2]
        return ('The average is the total age divided by the number of members, so %d/%d = %s, option %s.'
                % (total, n, v, K))
    if kind == 'older':
        gap, n, k = p[1], p[2], p[3]
        return ('With the daughter d the mother is d + %d, so d + %d + %d equals %d times d + %d, which gives '
                'd = %s, option %s.' % (gap, gap, n, k, n, v, K))
    m, k, n = p[1], p[2], p[3]
    return ('With the son s the father is %ds, and %ds + %d equals %d times s + %d, which gives s = %s, option %s.'
            % (m, m, n, k, n, v, K))


def head_as(q, K):
    p = parts(q['q']['en'])
    kind = p[0]
    v = fmt(A.solve(q['q']['en'])[1])
    if kind == 'after':
        return ('বয়সত বছৰ যোগ কৰিলে বয়স সিমানেই বাঢ়ে, গতিকে %d + %d = %s, বিকল্প %s.' % (p[1], p[2], v, K))
    if kind == 'ratiosum':
        a, b, total = p[1], p[2], p[3]
        one = total // (a + b)
        return ('%d : %d অনুপাতে %d ক %d ভাগত ভাগ কৰে, গতিকে এক ভাগ %d/%d = %d আৰু A ৰ বয়স %d × %d = %s, বিকল্প %s.'
                % (a, b, total, a + b, total, a + b, one, a, one, v, K))
    if kind == 'ratiodiff':
        a, b, d = p[1], p[2], p[3]
        one = d // (a - b)
        return ('%d : %d অনুপাতত পাৰ্থক্য %d ভাগ, আৰু সেই ভাগবোৰৰ মূল্য %d বছৰ, গতিকে এক ভাগ %d/%d = %d আৰু A ৰ '
                'বয়স %d × %d = %s, বিকল্প %s.' % (a, b, a - b, d, d, a - b, one, a, one, v, K))
    if kind == 'ratio-after':
        a, b, n, pp, qq, who = p[1], p[2], p[3], p[4], p[5], p[6]
        k = Fraction(n * (qq - pp), pp * b - qq * a)
        mult = b if who == 'b' else a
        return ('বয়স দুটা %dk আৰু %dk ধৰা হওক। %d বছৰৰ পিছত অনুপাত %d : %d ৰ অৰ্থ %d(%dk + %d) সমান %d(%dk + %d), '
                'অৰ্থাৎ %dk + %d সমান %dk + %d, গতিকে k সমান %s আৰু %s ৰ বয়স %d × %s = %s, বিকল্প %s.'
                % (a, b, n, pp, qq, qq, a, n, pp, b, n, qq * a, qq * n, pp * b, pp * n, fmt(k),
                   'B' if who == 'b' else 'A', mult, fmt(k), v, K))
    if kind == 'later':
        f, son = p[1], p[2]
        return ('n বছৰৰ পিছত দুয়োৰে বয়স n ৰে বাঢ়ে, গতিকে %d + n সমান %d + n ৰ দুগুণ, অৰ্থাৎ %d + n সমান %d + 2n, '
                'আৰু n = %s, বিকল্প %s.' % (f, son, f, 2 * son, v, K))
    if kind == 'sumdiff':
        total, diff = p[1], p[2]
        return ('যোগফল আৰু পাৰ্থক্য যোগ কৰিলে ডাঙৰজনৰ বয়স দুবাৰ গণনা হয়, গতিকে (%d + %d)/2 = %d/2 = %s, বিকল্প %s.'
                % (total, diff, total + diff, v, K))
    if kind == 'future':
        m, n, k = p[1], p[2], p[3]
        return ('পুত্ৰৰ বয়স s ধৰিলে পিতাৰ %ds। %d বছৰৰ পিছত %ds + %d সমান s + %d ৰ %d গুণ, যাৰ পৰা s = %s আৰু '
                'পিতাৰ %d × %s = %s, বিকল্প %s.' % (m, n, m, n, k, n, v, m, v, fmt(Fraction(m) * Fraction(v)), K))
    if kind == 'past':
        n, m, k = p[1], p[2], p[3]
        return ('পুত্ৰৰ বয়স s ধৰিলে পিতাৰ %ds। %d বছৰ পূৰ্বে %ds − %d আছিল s − %d ৰ %d গুণ, যাৰ পৰা s = %s আৰু '
                'পিতাৰ %d × %s = %s, বিকল্প %s.' % (m, n, m, n, k, n, v, k, v, fmt(Fraction(k) * Fraction(v)), K))
    if kind == 'average':
        n, total = p[1], p[2]
        return ('গড় হ’ল মুঠ বয়সক সদস্যৰ সংখ্যাৰে হৰণ কৰা মান, গতিকে %d/%d = %s, বিকল্প %s.' % (total, n, v, K))
    if kind == 'older':
        gap, n, k = p[1], p[2], p[3]
        return ('জীয়েকৰ বয়স d ধৰিলে মাকৰ d + %d, গতিকে d + %d + %d সমান d + %d ৰ %d গুণ, যাৰ পৰা d = %s, বিকল্প %s.'
                % (gap, gap, n, k, n, v, K))
    m, k, n = p[1], p[2], p[3]
    return ('পুত্ৰৰ বয়স s ধৰিলে পিতাৰ %ds, আৰু %ds + %d সমান s + %d ৰ %d গুণ, যাৰ পৰা s = %s, বিকল্প %s.'
            % (m, m, n, n, k, v, K))


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for q in qs:
        K = LETTER[q['correct']]
        v = Fraction(A.solve(q['q']['en'])[1])
        cs = cands(q)
        pe, pa = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            x = Fraction(o['en'].replace('years', '').strip())
            hit = next(((en, as_) for cv, en, as_ in cs[1:] if Fraction(cv) == x), None)
            if hit is None:
                if x * 2 == v:
                    en, as_ = 'half the answer', 'উত্তৰৰ আধা'
                elif x == v * 2:
                    en, as_ = 'twice the answer', 'উত্তৰৰ দুগুণ'
                elif x == v + 1:
                    en, as_ = 'one more than the answer', 'উত্তৰতকৈ এক বেছি'
                elif x + 1 == v:
                    en, as_ = 'one less than the answer', 'উত্তৰতকৈ এক কম'
                else:
                    d = x - v
                    en = '%s %s than the answer' % (fmt(abs(d)), 'more' if d > 0 else 'less')
                    as_ = 'উত্তৰতকৈ %s %s' % (fmt(abs(d)), 'বেছি' if d > 0 else 'কম')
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
