"""Batch 1149: write the working for every arithmetic row."""
import json
import sys

sys.path.insert(0, 'audit')
import arith1149 as A  # noqa: E402
import render  # noqa: E402

F = A.F

STEM_FIX = {
    36: ('A person travels 90 km at 45 km/h, 20 km at 20 km/h and 10 km at 10 km/h. Average speed is:',
         'এজন ব্যক্তিয়ে 45 কিমি/ঘণ্টাত 90 কিমি, 20 কিমি/ঘণ্টাত 20 কিমি আৰু 10 কিমি/ঘণ্টাত 10 কিমি যায়। গড় বেগ কিমান?'),
    63: ('If 1 January 2003 was a Wednesday, what day was 1 January 2004?',
         '2003 চনৰ 1 জানুৱাৰী বুধবাৰ আছিল, তেন্তে 2004 চনৰ 1 জানুৱাৰী কি বাৰ আছিল?'),
}
OPT_FIX = {63: [('2010', 'Wednesday'), ('2014', 'Thursday'), ('2009', 'Friday'), ('2008', 'Saturday')]}
OPT_FIX_AS = {63: [('2010', 'বুধবাৰ'), ('2014', 'বৃহস্পতিবাৰ'), ('2009', 'শুক্ৰবাৰ'), ('2008', 'শনিবাৰ')]}

EXPR = {
    0: '{n2} x (1 + {n1}/100) / (1 - {n0}/100) = {ans}',
    1: '{n0} / (1 - {n1}/100) x (1 + {n2}/100) = {ans}',
    2: '{n0} x (1 + {n1}/100) = {ans}',
    3: '({n1} - {n0}) x 100 / ({n0} x {n2}) = {ans}',
    4: '{n0} x ({n2}/100) x ({n2}/100) = {ans}',
    5: '100 - (100 - {n0}) x (100 - {n1}) / 100 = {ans}',
    6: '({n3}/{n2}) / ({n1}/{n0}) x 100 - 100 = {ans}',
    7: '{n0} + {n0} x {n1} x {n2} / 100 = {ans}',
    8: '{n1} x (1 + {n0}/100) = {ans}',
    9: '({n1} - {n0}) x 100 / ({n0} x {n2}) = {ans}',
    10: '(1000 - {n0}) x 100 / {n0} = {ans}',
    11: '{n0} x ((1 + {n1}/200) x (1 + {n1}/200) - 1) = {ans}',
    12: '{n0} / {n1} x 100 - 100 = {ans}',
    13: '(1 + {n0}/100) x (1 - {n1}/100) x 100 - 100 = {ans}',
    14: '{n1} / {n0} = 1.21, and the square root of 1.21 is 1.10, so the rate is {ans}%',
    15: '{n0}/(1 + {n1}/100) + {n0}/(1 - {n2}/100) = 2000, and 2 x {n0} = 1980 is 20 less, so the result is {ans}% (a loss)',
    16: 'the sum is 80 x 100 / (2 x 4) = 1000, and 1000 x ((1.04) x (1.04) - 1) = {ans}',
    17: '{n2} x (1 + {n1}/100) / (1 - {n0}/100) = {ans}',
    18: '1 / (1/{n0} + 1/{n1}) = {ans}',
    19: '{n2} / (1 - {n1}/{n0}) = {ans}',
    20: '1 / (1/{n0} - 1/{n1}) = {ans}',
    21: '{n1} / {n0} = {ans}',
    22: '{n0} / {n1} = {ans}',
    23: '{n0} / ({n1} x 5/18) = {ans}',
    24: '{n1} x 5/18 x {n2} - {n0} = {ans}',
    25: '({n0} + {n1}) / (({n2} + {n3}) x 5/18) = {ans}',
    26: '{n0} + {n1} = {ans}',
    27: '({n0}/{n1} - {n2}/{n3}) / 2 = {ans}',
    28: '1 / (1/{n0} - 1/{n1}) = {ans}',
    29: '2 x {n0} x {n1} / ({n0} + {n1}) = {ans}',
    30: 'the two timings differ by 15 minutes, so d/4 - d/5 = 15/60 gives d = 5 km, and 5/4 hours is {ans} minutes',
    31: '3 men = 5 women, so 5 men + 5 women = 8 men, and 3 x 12 / 8 = {ans}',
    32: '({n0} - {n1}) x 5/18 x {n2} = {ans}',
    33: 'A alone takes 5 / (1/3) = 15 days and B alone 10 / (2/5) = 25 days, so 1 / (1/15 + 1/25) = {ans}',
    34: '({n0}/{n1} + {n2}/{n3}) / 2 = {ans}',
    35: '1 / (1/{n0} + 1/{n1} - 1/{n2}) = {ans}',
    36: '({n0} + {n2} + {n4}) / ({n0}/{n1} + {n2}/{n3} + {n4}/{n5}) = {ans}',
    37: '{n0} x {n1} / {n2} = {ans}',
    38: '{n0} / ({n1} x 5/18) = {ans}',
    39: '1 / ((1/{n0} + 1/{n1} + 1/{n2}) / 2) = {ans}',
    40: 'the times are in the ratio 4 : 3, so 20 minutes is one part and B takes 3 x 20 = {ans}',
    41: '1 / (1/{n0} - 1/{n1}) = {ans}',
    42: '{n0} / ({n1} + {n2}) x 60 = {ans} minutes',
    43: '{n2} x {n0} / ({n0} + {n1}) = {ans}',
    44: '{n3} x {n2} / ({n0} + {n1} + {n2}) = {ans}',
    45: '{n4} x ({n0} x {n1}) / ({n0} x {n1} + {n2} x {n3}) = {ans}',
    46: '({n1} - {n2}) : ({n2} - {n0}) = 6 : 4 = 3 : 2',
    47: 'milk 5x - 10 must equal water 3x - 6 + 16, so x = 10 and the mixture is 8 x 10 = {ans} litres',
    48: '(48 / 4) x (48 / 4) = {ans}',
    49: '{n0} x {n1} = {ans}',
    50: '2 x 22/7 x {n0} = {ans}',
    51: '22/7 x ({n0}/2) x ({n0}/2) = {ans}',
    52: '{n0} x {n0} x {n0} = {ans}',
    53: '{n0} x {n1} x {n2} = {ans}',
    54: '{n0} x {n1} / 2 = {ans}',
    55: '6 x {n0} x {n0} = {ans}',
    56: 'the hour hand has moved 3 x 30 = {ans} degrees from 12',
    57: '15 August 1947 was a {ans}',
    58: 'a leap year has 366 days, which is 52 weeks and {ans} odd days',
    59: '2001 has 365 days, so 1 January 2002 is one day after Monday, which is {ans}',
    60: 'A puts in 5000 x 12, B 7000 x 12 and C 6000 x 8, so C gets 9600 x 48000 / 192000 = {ans}',
    61: 'milk 30 and water 10, and 30 / (10 + w) = 2 gives w = {ans} litres',
    62: '8 x sqrt(2) = {ans} cm',
    63: '2003 has 365 days, so 1 January 2004 is one day after Wednesday, which is {ans}',
    64: '2 x 22/7 x {n0} x {n1} = {ans}',
    65: 'the highest common factor of 24 and 36 is {ans}',
    66: '50 x 51 / 2 = {ans}',
    67: '15 x 4 / 2 + 3 = {ans}',
    68: '1 is not prime, and the first prime is {ans}',
    69: 'the least common multiple of 4 and 6 is {ans}',
    70: '(25 - 24) x (25 + 24) = {ans}',
    71: 'coprime numbers share no factor except 1, so the answer is {ans}',
    72: '42 x 42 = 1764, so the square root is {ans}',
    73: '12 + 9 = {ans}',
    74: '12 = 2 x 2 x 3, so it has (2+1) x (1+1) = {ans} factors',
    75: 'the sum of the first n odd numbers is n x n, so 10 x 10 = {ans}',
    76: '999 / 7 = 142 remainder 5, and 142 x 7 = {ans}',
    77: 'the powers add, so x + 2 = 5 and x = {ans}',
    78: '5 x 2 = 10, and two decimal places give {ans}',
    79: 'the 7 sits in the hundreds place, so its value is {ans}',
}


EXPR_AS = {
    14: '{n1} / {n0} = 1.21, আৰু 1.21 ৰ বৰ্গমূল 1.10, সেয়ে সুতৰ হাৰ {ans}%',
    15: '{n0}/(1 + {n1}/100) + {n0}/(1 - {n2}/100) = 2000, কিন্তু 2 x {n0} = 1980, অৰ্থাৎ 20 কম, সেয়ে ফলাফল {ans}% লোকচান',
    16: 'মূলধন 80 x 100 / (2 x 4) = 1000, আৰু 1000 x ((1.04) x (1.04) - 1) = {ans}',
    30: 'দুয়োটা সময়ৰ পাৰ্থক্য 15 মিনিট, সেয়ে d/4 - d/5 = 15/60 ৰ পৰা d = 5 কিমি, আৰু 5/4 ঘণ্টা = {ans} মিনিট',
    31: '3 পুৰুষ = 5 মহিলা, সেয়ে 5 পুৰুষ আৰু 5 মহিলা = 8 পুৰুষ, আৰু 3 x 12 / 8 = {ans}',
    33: 'A অকলে 5 / (1/3) = 15 দিন, B অকলে 10 / (2/5) = 25 দিন, সেয়ে 1 / (1/15 + 1/25) = {ans}',
    40: 'সময়ৰ অনুপাত 4 : 3, সেয়ে 20 মিনিট এটা ভাগ, B ৰ সময় 3 x 20 = {ans}',
    47: 'গাখীৰ 5x - 10 আৰু পানী 3x - 6 + 16 সমান হ\'ব লাগে, সেয়ে x = 10 আৰু মিশ্ৰণ 8 x 10 = {ans} লিটাৰ',
    56: 'ঘণ্টাৰ কাঁ‌টাই 12 ৰ পৰা 3 x 30 = {ans} ডিগ্ৰী আগবাঢ়িছে',
    57: '15 August 1947 তাৰিখে {ans} আছিল',
    58: 'অধিবৰ্ষত 366 দিন, অৰ্থাৎ 52 সপ্তাহ আৰু {ans} অতিৰিক্ত দিন',
    59: '2001 ত 365 দিন, সেয়ে 2002 ৰ 1 জানুৱাৰী সোমবাৰৰ এদিন পিছত, অৰ্থাৎ {ans}',
    60: 'A 5000 x 12, B 7000 x 12, C 6000 x 8, সেয়ে C ৰ অংশ 9600 x 48000 / 192000 = {ans}',
    61: 'গাখীৰ 30, পানী 10, আৰু 30 / (10 + w) = 2 ৰ পৰা w = {ans} লিটাৰ',
    62: '8 x √2 = {ans} চেমি',
    63: '2003 ত 365 দিন, সেয়ে 2004 ৰ 1 জানুৱাৰী বুধবাৰৰ এদিন পিছত, অৰ্থাৎ {ans}',
    65: '24 আৰু 36 ৰ গৰিষ্ঠ সাধাৰণ উৎপাদক {ans}',
    68: '1 মৌলিক নহয়, প্ৰথম মৌলিক সংখ্যা {ans}',
    71: 'সহমৌলিক সংখ্যাৰ 1 ৰ বাহিৰে সাধাৰণ উৎপাদক নাই, সেয়ে {ans}',
    74: '12 = 2 x 2 x 3, সেয়ে ইয়াৰ (2+1) x (1+1) = {ans} টা উৎপাদক',
    75: 'প্ৰথম n টা অযুগ্ম সংখ্যাৰ যোগফল n x n, সেয়ে 10 x 10 = {ans}',
    76: '999 / 7 = 142 আৰু ভাগশেষ 5, আৰু 142 x 7 = {ans}',
    77: 'ঘাতবোৰ যোগ হয়, সেয়ে x + 2 = 5 আৰু x = {ans}',
    79: '7 শতিকাৰ স্থানত আছে, সেয়ে ইয়াৰ স্থানীয় মান {ans}',
}

def fmt(v):
    if isinstance(v, float) and abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return ('%.2f' % v).rstrip('0').rstrip('.')


def main():
    qs = json.load(open('/tmp/b1149.json', encoding='utf8'))
    for i, (en, as_) in STEM_FIX.items():
        qs[i]['q']['en'] = en
        qs[i]['q']['as'] = as_
    for i, pairs in OPT_FIX.items():
        for (oe, ne), (oa, na) in zip(pairs, OPT_FIX_AS[i]):
            for o in qs[i]['options']:
                if o['en'] == oe:
                    o['en'] = ne
                    o['as'] = na
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        got, unit = A.solve(i, q['q']['en'], k_en)
        n = A.nums(q['q']['en'])
        subst = {'n%d' % j: fmt(v) for j, v in enumerate(n)}
        subst['ans'] = fmt(got) if not isinstance(got, str) else got
        expr = EXPR[i].format(**subst)
        expr_as = EXPR_AS.get(i, EXPR[i]).format(**subst)
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_r, as_r = [], []
        for o in wrong:
            wv = A.key_value(o['en'])
            if isinstance(got, str) or wv is None:
                en_r.append('%s is not what the working gives' % o['en'])
                as_r.append('%s গণনাৰ পৰা নাহে' % o['as'])
            else:
                en_r.append('%s is %s away from %s' % (o['en'], fmt(abs(wv - got)), fmt(got)))
                as_r.append('%s %s ৰ পৰা %s আঁতৰত' % (o['as'], fmt(got), fmt(abs(wv - got))))
        en = ('Putting the numbers of the question into the rule gives %s. So the answer is %s. The other options fail: %s.'
              % (expr, k_en, '; '.join(en_r)))
        as_ = ('প্ৰশ্নত দিয়া সংখ্যাবোৰ নিয়মত বহুৱালে %s পোৱা যায়, আৰু এই মানটোৱেই প্ৰশ্নৰ একমাত্ৰ শুদ্ধ উত্তৰ। '
               'সেয়ে সঠিক বিকল্প %s। আন বিকল্পবোৰ নিমিলে: %s।' % (expr_as, k_as, ', '.join(as_r)))
        q['explanation'] = {'en': en, 'as': as_}
        texts.append(en)
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
    if dup:
        idx = collections.defaultdict(list)
        for j, x in enumerate(texts):
            idx[x].append(j)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()
