"""Write the explanations of the compound-interest file from each row's own numbers.

For every row the quantity asked for is computed, and each wrong option is matched against the
other quantities the same row allows: the simple-interest amount, the compound interest alone,
the amount counted twice, half the difference, the annual compounding of a half-yearly row, and
so on. A wrong option that matches none of them is described by how far it sits from the answer.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import ci

P = ci.P
LETTER = 'ABCD'


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def cands(stem):
    """(value, english, assamese) for every quantity this row allows, the asked one first"""
    s = stem.lower()
    out = []
    if 'depreciates' in s:
        p = float(re.search(r'worth ([\d,]+)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'after (\d+) year', stem).group(1))
        val = p * (1 - r / 100) ** n
        out = [(val, 'the value after %d years, %s × (1 − %s/100)^%d' % (n, fmt(p), fmt(r), n),
                '%d বছৰৰ পিছৰ মূল্য, %s × (1 − %s/100)^%d' % (n, fmt(p), fmt(r), n)),
               (p - val, 'the total fall in value', 'মূল্যৰ মুঠ হ্ৰাস'),
               (p * (1 - r / 100), 'the value after one year only', 'কেৱল এবছৰৰ পিছৰ মূল্য'),
               (p * (1 - r * n / 100), 'the value if the fall were simple, not compound', 'হ্ৰাস সৰল হোৱা হ’লে মূল্য'),
               (p, 'the price before any fall', 'হ্ৰাসৰ আগৰ মূল্য'),
               (val / 2, 'half the value', 'মূল্যৰ আধা')]
        return out
    if 'effective annual rate' in s:
        r = float(re.search(r'nominal rate is ([\d.]+)%', stem).group(1))
        eff = ((1 + r / 200) ** 2 - 1) * 100
        out = [(eff, 'the effective rate, (1 + %s/200)² − 1 = %s%%' % (fmt(r), fmt(eff)),
                'কাৰ্যকৰী হাৰ, (1 + %s/200)² − 1 = %s%%' % (fmt(r), fmt(eff))),
               (r, 'the nominal rate itself', 'নামমাত্ৰ হাৰ নিজেই'),
               (r / 2, 'half the nominal rate, the rate for one half year', 'নামমাত্ৰ হাৰৰ আধা, আধা বছৰৰ হাৰ'),
               (r * 2, 'twice the nominal rate', 'নামমাত্ৰ হাৰৰ দুগুণ'),
               (eff / 2, 'half the effective rate', 'কাৰ্যকৰী হাৰৰ আধা')]
        return out
    if 'for the first year and' in s:
        p = float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))
        r1 = float(re.search(r'rate is ([\d.]+)% for the first', stem).group(1))
        r2 = float(re.search(r'([\d.]+)% for the second', stem).group(1))
        a = p * (1 + r1 / 100) * (1 + r2 / 100)
        out = [(a, 'the amount, %s × (1 + %s/100) × (1 + %s/100)' % (fmt(p), fmt(r1), fmt(r2)),
                'মুঠ, %s × (1 + %s/100) × (1 + %s/100)' % (fmt(p), fmt(r1), fmt(r2))),
               (p * (1 + r1 / 100) ** 2, 'both years at the first rate', 'দুয়ো বছৰ প্ৰথম হাৰত'),
               (p * (1 + r2 / 100) ** 2, 'both years at the second rate', 'দুয়ো বছৰ দ্বিতীয় হাৰত'),
               (a - p, 'the interest alone', 'কেৱল সুত'),
               (p * (1 + (r1 + r2) / 100), 'the sum of the two rates applied once', 'দুয়ো হাৰ যোগ কৰি এবাৰ প্ৰয়োগ'),
               (p * (1 + ((r1 + r2) / 2) / 100) ** 2, 'both years at the average of the two rates', 'দুয়ো বছৰ দুয়ো হাৰৰ গড়ত'),
               (p * (1 + r1 / 100), 'the amount after the first year alone', 'কেৱল প্ৰথম বছৰৰ পিছৰ মুঠ')]
        return out
    if 'difference between compound interest and simple interest' in s:
        p = float(re.search(r'on (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'for (\d+) year', stem).group(1))
        ci_v = p * (1 + r / 100) ** n - p
        si_v = p * r * n / 100
        diff = ci_v - si_v
        out = [(diff, 'the gap, compound interest %s minus simple interest %s' % (fmt(ci_v), fmt(si_v)),
                'পাৰ্থক্য, চক্ৰবৃদ্ধি সুত %s − সৰল সুত %s' % (fmt(ci_v), fmt(si_v))),
               (ci_v, 'the compound interest alone', 'কেৱল চক্ৰবৃদ্ধি সুত'),
               (si_v, 'the simple interest alone', 'কেৱল সৰল সুত'),
               (2 * diff, 'twice the gap', 'পাৰ্থক্যৰ দুগুণ'),
               (diff / 2, 'half the gap', 'পাৰ্থক্যৰ আধা')]
        return out
    if 'compounded half-yearly' in s or 'compounded quarterly' in s:
        p = float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'for (\d+) year', stem).group(1))
        times = 2 if 'half-yearly' in s else 4
        word = 'half-yearly' if times == 2 else 'quarterly'
        a = p * (1 + r / (100 * times)) ** (n * times)
        out = [(a, 'the amount, %s × (1 + %s/%d)^(%d × %d)' % (fmt(p), fmt(r), 100 * times, n, times),
                'মুঠ, %s × (1 + %s/%d)^(%d × %d)' % (fmt(p), fmt(r), 100 * times, n, times)),
               (p * (1 + r / 100) ** n, 'the amount if it were compounded only once a year', 'বছৰত এবাৰহে চক্ৰবৃদ্ধি হোৱা হ’লে মুঠ'),
               (a - p, 'the interest alone', 'কেৱল সুত'),
               (a + p, 'the amount plus the principal again', 'মুঠ আৰু মূলধন পুনৰ যোগ')]
        return out
    if 'find the principal' in s:
        n = int(float(re.search(r'after (\d+) year', s).group(1)))
        r = float(re.search(r'at ([\d.]+)%', s).group(1))
        a = float(re.search(r'is ([\d,]+(?:\.\d+)?)', s).group(1).replace(',', ''))
        p = a / (1 + r / 100) ** n
        out = [(p, 'the principal, %s / (1 + %s/100)^%d' % (fmt(a), fmt(r), n),
                'মূলধন, %s / (1 + %s/100)^%d' % (fmt(a), fmt(r), n)),
               (a - p, 'the compound interest alone', 'কেৱল চক্ৰবৃদ্ধি সুত'),
               (a / 2, 'half the amount', 'মুঠৰ আধা'),
               (a / (1 + r * n / 100), 'the principal if the interest were simple', 'সুত সৰল হোৱা হ’লে মূলধন'),
               (p / 2, 'half the principal', 'মূলধনৰ আধা')]
        return out
    if 'find the rate percent' in s or ('will' in s and 'amount to' in s):
        p = float(re.search(r'(?:of|will) (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))
        a = float(re.search(r'to (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))
        n = int(re.search(r'in (\d+) year', stem).group(1))
        r = ((a / p) ** (1 / n) - 1) * 100
        out = [(r, 'the rate, (%s/%s)^(1/%d) − 1 = %s%%' % (fmt(a), fmt(p), n, fmt(r)),
                'হাৰ, (%s/%s)^(1/%d) − 1 = %s%%' % (fmt(a), fmt(p), n, fmt(r))),
               (r / 2, 'half the rate', 'হাৰৰ আধা'),
               (2 * r, 'twice the rate', 'হাৰৰ দুগুণ'),
               ((a / p - 1) * 100 / n, 'the simple-interest rate over the same years', 'একে বছৰৰ সৰল সুতৰ হাৰ')]
        return out
    p = float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))
    r = float(re.search(r'at ([\d.]+)%', stem).group(1))
    n = int(re.search(r'for (\d+) year', stem).group(1))
    a = p * (1 + r / 100) ** n
    asked_amount = 'compound amount' in s
    out = [(a if asked_amount else a - p,
            'the amount %s × (1 + %s/100)^%d = %s' % (fmt(p), fmt(r), n, fmt(a)) if asked_amount
            else 'the interest, amount %s minus principal %s' % (fmt(a), fmt(p)),
            'মুঠ %s × (1 + %s/100)^%d = %s' % (fmt(p), fmt(r), n, fmt(a)) if asked_amount
            else 'সুত, মুঠ %s − মূলধন %s' % (fmt(a), fmt(p))),
           (a, 'the amount', 'মুঠ'),
           (a - p, 'the interest alone', 'কেৱল সুত'),
           (p * (1 + r * n / 100), 'the amount at simple interest', 'সৰল সুতত মুঠ'),
           (p * r * n / 100, 'the simple interest', 'সৰল সুত'),
           (a + p, 'the amount plus the principal again', 'মুঠ আৰু মূলধন পুনৰ যোগ')]
    return out


def head_line(q, value, K):
    """one worked line, written so the arithmetic can be re-evaluated by audit/numtrace.py"""
    stem = q['q']['en']
    s = stem.lower()
    if 'depreciates' in s:
        p = float(re.search(r'worth ([\d,]+)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'after (\d+) year', stem).group(1))
        return ('The value falls by %s per cent a year, so %s × (1 − %s/100)^%d = %s, option %s.'
                % (fmt(r), fmt(p), fmt(r), n, fmt(value), K))
    if 'effective annual rate' in s:
        r = float(re.search(r'nominal rate is ([\d.]+)%', stem).group(1))
        return ('Half the nominal rate is charged each half year, so (1 + %s/200)^2 − 1 = %s, that is %s per cent a '
                'year, option %s.' % (fmt(r), round(value / 100, 4), fmt(value), K))
    if 'for the first year and' in s:
        p = float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))
        r1 = float(re.search(r'rate is ([\d.]+)% for the first', stem).group(1))
        r2 = float(re.search(r'([\d.]+)% for the second', stem).group(1))
        return ('Each year grows the sum by its own rate, so %s × (1 + %s/100) × (1 + %s/100) = %s, option %s.'
                % (fmt(p), fmt(r1), fmt(r2), fmt(value), K))
    if 'difference between compound interest and simple interest' in s:
        p = float(re.search(r'on (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'for (\d+) year', stem).group(1))
        ci_v = p * (1 + r / 100) ** n - p
        si_v = p * r * n / 100
        return ('Compound interest is %s and simple interest is %s, so %s − %s = %s, option %s.'
                % (fmt(ci_v), fmt(si_v), fmt(ci_v), fmt(si_v), fmt(value), K))
    if 'compounded half-yearly' in s or 'compounded quarterly' in s:
        p = float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'for (\d+) year', stem).group(1))
        times = 2 if 'half-yearly' in s else 4
        return ('The rate is split over %d periods a year and the years are doubled, so %s × (1 + %s/%d)^(%d × %d) = '
                '%s, option %s.' % (times, fmt(p), fmt(r), 100 * times, n, times, fmt(value), K))
    if 'find the principal' in s:
        n = int(float(re.search(r'after (\d+) year', s).group(1)))
        r = float(re.search(r'at ([\d.]+)%', s).group(1))
        a = float(re.search(r'is ([\d,]+(?:\.\d+)?)', s).group(1).replace(',', ''))
        return ('Dividing the amount by the growth factor undoes the interest, so %s / (1 + %s/100)^%d = %s, option %s.'
                % (fmt(a), fmt(r), n, fmt(value), K))
    if 'find the rate percent' in s or ('will' in s and 'amount to' in s):
        p = float(re.search(r'(?:of|will) (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))
        a = float(re.search(r'to (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))
        n = int(re.search(r'in (\d+) year', stem).group(1))
        word = {2: 'square', 3: 'cube'}.get(n, '%dth' % n)
        return ('The growth factor is the %s root of the ratio, so (%s/%s)^(1/%d) − 1 = %s, that is %s per cent, '
                'option %s.' % (word, fmt(a), fmt(p), n, round(value / 100, 4), fmt(value), K))
    p = float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))
    r = float(re.search(r'at ([\d.]+)%', stem).group(1))
    n = int(re.search(r'for (\d+) year', stem).group(1))
    a = p * (1 + r / 100) ** n
    if 'compound amount' in s:
        return ('Each year the sum grows by %s per cent, so %s × (1 + %s/100)^%d = %s, option %s.'
                % (fmt(r), fmt(p), fmt(r), n, fmt(value), K))
    return ('The amount is %s × (1 + %s/100)^%d = %s, and the interest is what is left after the principal, so '
            '%s − %s = %s, option %s.' % (fmt(p), fmt(r), n, fmt(a), fmt(a), fmt(p), fmt(value), K))


def head_line_as(q, value, K):
    """the same line in Assamese, with the same figures"""
    en = head_line(q, value, K)
    stem = q['q']['en']
    s = stem.lower()
    if 'depreciates' in s:
        return ('মূল্য বছৰি %s শতাংশ হ্ৰাস পায়, গতিকে %s × (1 − %s/100)^%d = %s, বিকল্প %s.'
                % (fmt(float(re.search(r'at ([\d.]+)%', stem).group(1))),
                   fmt(float(re.search(r'worth ([\d,]+)', stem).group(1).replace(',', ''))),
                   fmt(float(re.search(r'at ([\d.]+)%', stem).group(1))),
                   int(re.search(r'after (\d+) year', stem).group(1)), fmt(value), K))
    if 'effective annual rate' in s:
        r = fmt(float(re.search(r'nominal rate is ([\d.]+)%', stem).group(1)))
        return ('আধা বছৰত নামমাত্ৰ হাৰৰ আধা লগা যায়, গতিকে (1 + %s/200)^2 − 1 = %s, অৰ্থাৎ বছৰি %s শতাংশ, বিকল্প %s.'
                % (r, round(value / 100, 4), fmt(value), K))
    if 'for the first year and' in s:
        return ('প্ৰতিটো বছৰে নিজৰ হাৰেৰে ধন বঢ়ায়, গতিকে %s × (1 + %s/100) × (1 + %s/100) = %s, বিকল্প %s.'
                % (fmt(float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))),
                   fmt(float(re.search(r'rate is ([\d.]+)% for the first', stem).group(1))),
                   fmt(float(re.search(r'([\d.]+)% for the second', stem).group(1))), fmt(value), K))
    if 'difference between compound interest and simple interest' in s:
        p = float(re.search(r'on (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'for (\d+) year', stem).group(1))
        ci_v = p * (1 + r / 100) ** n - p
        si_v = p * r * n / 100
        return ('চক্ৰবৃদ্ধি সুত %s আৰু সৰল সুত %s, গতিকে %s − %s = %s, বিকল্প %s.'
                % (fmt(ci_v), fmt(si_v), fmt(ci_v), fmt(si_v), fmt(value), K))
    if 'compounded half-yearly' in s or 'compounded quarterly' in s:
        times = 2 if 'half-yearly' in s else 4
        return ('হাৰ বছৰত %d ভাগত ভাগ হয় আৰু বছৰ দুগুণ হয়, গতিকে %s × (1 + %s/%d)^(%d × %d) = %s, বিকল্প %s.'
                % (times, fmt(float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))),
                   fmt(float(re.search(r'at ([\d.]+)%', stem).group(1))), 100 * times,
                   int(re.search(r'for (\d+) year', stem).group(1)), times, fmt(value), K))
    if 'find the principal' in s:
        return ('মুঠক বৃদ্ধিৰ গুণকৰে হৰণ কৰিলে সুত আঁতৰি যায়, গতিকে %s / (1 + %s/100)^%d = %s, বিকল্প %s.'
                % (fmt(float(re.search(r'is ([\d,]+(?:\.\d+)?)', s).group(1).replace(',', ''))),
                   fmt(float(re.search(r'at ([\d.]+)%', s).group(1))),
                   int(float(re.search(r'after (\d+) year', s).group(1))), fmt(value), K))
    if 'find the rate percent' in s or ('will' in s and 'amount to' in s):
        return ('বৃদ্ধিৰ গুণক অনুপাতৰ %d সংখ্যক মূল, গতিকে (%s/%s)^(1/%d) − 1 = %s, অৰ্থাৎ %s শতাংশ, বিকল্প %s.'
                % (int(re.search(r'in (\d+) year', stem).group(1)),
                   fmt(float(re.search(r'to (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))),
                   fmt(float(re.search(r'(?:of|will) (?:₹)?([\d,]+)', stem).group(1).replace(',', ''))),
                   int(re.search(r'in (\d+) year', stem).group(1)), round(value / 100, 4), fmt(value), K))
    p = float(re.search(r'on ([\d,]+)', stem).group(1).replace(',', ''))
    r = float(re.search(r'at ([\d.]+)%', stem).group(1))
    n = int(re.search(r'for (\d+) year', stem).group(1))
    a = p * (1 + r / 100) ** n
    if 'compound amount' in s:
        return ('প্ৰতি বছৰে ধন %s শতাংশেৰে বাঢ়ে, গতিকে %s × (1 + %s/100)^%d = %s, বিকল্প %s.'
                % (fmt(r), fmt(p), fmt(r), n, fmt(value), K))
    return ('মুঠ %s × (1 + %s/100)^%d = %s, আৰু সুত হ’ল মূলধন বাদ দিয়াৰ পিছত ৰোৱা ধন, গতিকে %s − %s = %s, বিকল্প %s.'
            % (fmt(p), fmt(r), n, fmt(a), fmt(a), fmt(p), fmt(value), K))


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        stem = q['q']['en']
        cs = cands(stem)
        value, head_name_en, head_name_as = cs[0]
        K = LETTER[q['correct']]
        head_en = head_line(q, value, K)
        head_as = head_line_as(q, value, K)
        parts_en, parts_as = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            x = float(re.match(r'-?[\d,]+(?:\.\d+)?', o['en'].replace('₹', '').replace('%', '')).group(0).replace(',', ''))
            hit = None
            for v, en, as_ in cs[1:]:
                if abs(float(v) - x) < 0.02:
                    hit = (en, as_)
                    break
            if hit is None:
                d = x - float(value)
                en = '%s %s than the answer, so no quantity of this row' % (fmt(abs(d)), 'more' if d > 0 else 'less')
                as_ = 'উত্তৰতকৈ %s %s, গতিকে এই শাৰীৰ কোনো ৰাশি নহয়' % (fmt(abs(d)), 'বেছি' if d > 0 else 'কম')
            else:
                en, as_ = hit
            parts_en.append('option %s holds %s, %s' % (LETTER[j], o['en'], en))
            parts_as.append('বিকল্প %s ত %s, %s' % (LETTER[j], o['en'], as_))
        q['explanation'] = {
            'en': head_en + ' The other options are other quantities of this row: %s.' % ', '.join(parts_en),
            'as': head_as + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % ', '.join(parts_as),
        }
    import render
    render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
