"""Write the profit and loss explanations from each row's own numbers."""
import json
import re
import sys

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/profit-loss-discount/question-001.json'
LETTER = 'ABCD'


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def parse(s):
    d = {}
    m = re.match(r'An article is bought for (\d+) and sold for (\d+)\. Find the (profit|loss) percent', s)
    if m:
        cp, sp, k = int(m.group(1)), int(m.group(2)), m.group(3)
        d.update(fam=k, cp=cp, sp=sp, diff=abs(sp - cp), ans=abs(sp - cp) / cp * 100,
                 onsp=abs(sp - cp) / sp * 100, rate=abs(sp - cp) / cp)
        return d
    m = re.match(r'Find the selling price of an article whose cost price is (\d+) and (profit|loss) is (\d+)%', s)
    if m:
        cp, k, p = int(m.group(1)), m.group(2), int(m.group(3))
        sign = 1 if k == 'profit' else -1
        d.update(fam='sell' + k, cp=cp, p=p, part=cp * p / 100, ans=cp * (1 + sign * p / 100))
        return d
    m = re.match(r'An article is sold for (\d+) at a profit of (\d+)%\. Find its cost price', s)
    if m:
        sp, p = int(m.group(1)), int(m.group(2))
        d.update(fam='cost', sp=sp, p=p, ans=sp / (1 + p / 100), diff=sp * p / (100 + p))
        return d
    m = re.match(r'The marked price of an article is (\d+) and it is sold for (\d+)\. Find the discount percent', s)
    if m:
        mp, sp = int(m.group(1)), int(m.group(2))
        d.update(fam='discount', mp=mp, sp=sp, diff=mp - sp, ans=(mp - sp) / mp * 100, onsp=(mp - sp) / sp * 100)
        return d
    m = re.match(r'Find the selling price of an article marked at (\d+) after a discount of (\d+)%', s)
    if m:
        mp, disc = int(m.group(1)), int(m.group(2))
        d.update(fam='afterdisc', mp=mp, p=disc, part=mp * disc / 100, ans=mp * (1 - disc / 100))
        return d
    m = re.match(r'An article is sold for (\d+) after a discount of (\d+)%\. Find its marked price', s)
    if m:
        sp, disc = int(m.group(1)), int(m.group(2))
        d.update(fam='marked', sp=sp, p=disc, ans=sp / (1 - disc / 100), part=sp * disc / (100 - disc))
        return d
    m = re.match(r'A dishonest dealer sells goods at cost price but uses a weight of (\d+) g instead of (\d+) kg\. Find his profit percent', s)
    if m:
        g, kg = int(m.group(1)), int(m.group(2))
        d.update(fam='cheat', g=g, kg=kg, ans=(kg * 1000 - g) / g * 100, short=kg * 1000 - g)
        return d
    m = re.match(r'A shopkeeper marks his goods (\d+)% above cost price and gives a discount of (\d+)%\. Find his net profit percent', s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        d.update(fam='netprofit', a=a, b=b, ans=(100 + a) * (100 - b) / 100 - 100)
        return d
    m = re.match(r'Two successive discounts of (\d+)% and (\d+)% are given on an article\. Find the net discount percent', s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        d.update(fam='successive', a=a, b=b, ans=100 - (100 - a) * (100 - b) / 100, after=100 - a)
        return d
    m = re.match(r'Two articles are sold at the same selling price, one at a profit of (\d+)% and the other at a loss of (\d+)%\. Find the overall loss percent', s)
    if m:
        p, l = int(m.group(1)), int(m.group(2))
        d.update(fam='twoloss', p=p, l=l,
                 ans=100 - 2 * (100 + p) * (100 - l) / ((100 + p) + (100 - l)),
                 naive=(l - p) / 2)
        return d
    m = re.match(r'An article marked at (\d+) is sold after a discount of (\d+)%, giving a profit of (\d+)%\. Find the cost price', s)
    if m:
        mp, disc, p = int(m.group(1)), int(m.group(2)), int(m.group(3))
        d.update(fam='cost2', mp=mp, disc=disc, p=p, sp=mp * (1 - disc / 100),
                 ans=mp * (1 - disc / 100) / (1 + p / 100))
        return d
    m = re.match(r'A shopkeeper marks an article (\d+)% above cost and allows a discount of (\d+)%\. His profit percentage is', s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        d.update(fam='netprofit', a=a, b=b, ans=(100 + a) * (100 - b) / 100 - 100)
        return d
    m = re.match(r'By selling an article for ₹(\d+) a man loses (\d+)%\. To gain (\d+)% he must sell it for', s)
    if m:
        sp, loss, gain = [int(x) for x in m.groups()]
        d.update(fam='resell', sp=sp, loss=loss, gain=gain, cost=sp / (1 - loss / 100),
                 ans=sp / (1 - loss / 100) * (1 + gain / 100))
        return d
    return d


def wrong_why(d, opt, key):
    """Name what a wrong option would mean in this row."""
    v = opt
    f = d['fam']
    if f in ('profit', 'loss'):
        if abs(v - d['onsp']) < 0.02:
            return ('the same %d taken as a per cent of the selling price %d instead of the cost %d'
                    % (d['diff'], d['sp'], d['cp']))
        if abs(v - d['diff']) < 0.02:
            return 'the %d rupees of %s itself, not a percentage' % (d['diff'], f)
        if abs(v - 100 * d['rate']) < 0.02 and abs(v - d['ans']) > 0.02:
            return 'a percentage read off the wrong base'
        return 'a percentage this pair of prices does not produce'
    if f in ('sellprofit', 'sellloss'):
        if abs(v - d['part']) < 0.02:
            return 'the %d per cent of cost alone, which is the %s, not the selling price' % (d['p'], f[4:])
        return 'a figure that is not %d adjusted by %d per cent' % (d['cp'], d['p'])
    if f == 'cost':
        if abs(v - d['sp'] * (1 + d['p'] / 100)) < 0.02:
            return 'the %d per cent added to the selling price instead of taken out of it' % d['p']
        if abs(v - d['diff']) < 0.02:
            return 'the profit amount %s, not the cost price' % fmt(d['diff'])
        return 'a figure that does not divide back to a %d per cent gain' % d['p']
    if f == 'discount':
        if abs(v - d['diff']) < 0.02:
            return 'the %d rupees of discount, not a percentage' % d['diff']
        if abs(v - d['onsp']) < 0.02:
            return 'the same %d taken as a per cent of the selling price %d instead of the marked price %d' % (d['diff'], d['sp'], d['mp'])
        return 'a percentage this marked price and sale price do not give'
    if f == 'afterdisc':
        if abs(v - d['part']) < 0.02:
            return 'the %d per cent discount amount alone, not the price paid' % d['p']
        if abs(v - d['mp']) < 0.02:
            return 'the marked price itself, with no discount applied'
        return 'a price that is not %d reduced by %d per cent' % (d['mp'], d['p'])
    if f == 'marked':
        if abs(v - d['part']) < 0.02:
            return 'the discount amount added to the sale price the wrong way'
        return 'a marked price that would not fall to %d after %d per cent off' % (d['sp'], d['p'])
    if f == 'cheat':
        if abs(v - d['short'] / d['kg'] / 10) < 0.02:
            return 'the shortfall in kilograms read as a percentage'
        return 'a percentage that does not come from %d g against %d kg' % (d['g'], d['kg'])
    if f == 'netprofit':
        if abs(v - (d['a'] - d['b'])) < 0.02:
            return 'the discount simply subtracted from the mark up, which ignores that the discount falls on the higher price'
        if abs(v - d['a']) < 0.02:
            return 'the mark up itself, with the discount ignored'
        if abs(v - d['b']) < 0.02:
            return 'the discount itself, with the mark up ignored'
        return 'a profit this mark up and discount do not give'
    if f == 'successive':
        if abs(v - (d['a'] + d['b'])) < 0.02:
            return 'the two discounts simply added, which counts the overlap twice'
        if abs(v - max(d['a'], d['b'])) < 0.02:
            return 'one of the two discounts on its own'
        return 'a net discount these two steps do not give'
    if f == 'twoloss':
        if abs(v - d['naive']) < 0.02:
            return 'the profit and loss simply averaged, which assumes the two cost prices are equal'
        return 'a loss that ignores how the two cost prices differ'
    if f == 'cost2':
        if abs(v - d['sp']) < 0.02:
            return 'the selling price after the discount, not the cost price behind it'
        return 'a cost price that would not give %d after %d per cent off and %d per cent profit' % (d['mp'], d['disc'], d['p'])
    if f == 'resell':
        if abs(v - d['sp']) < 0.02:
            return 'the price that loses %d per cent, not the one that gains %d' % (d['loss'], d['gain'])
        if abs(v - d['cost']) < 0.02:
            return 'the cost price itself, with no gain added'
        return 'a price that does not carry a %d per cent gain on a cost of %s' % (d['gain'], fmt(d['cost']))
    return 'a figure this row does not produce'


def lead(d, K):
    f = d['fam']
    if f == 'profit':
        return ('The cost is %d and the sale price is %d, so the gain is %d, and a gain is measured on the cost: '
                '%d ÷ %d × 100 = %s per cent, option %s.' % (d['cp'], d['sp'], d['diff'], d['diff'], d['cp'],
                                                             fmt(d['ans']), K),
                'ক্ৰয়মূল্য %d আৰু বিক্ৰয়মূল্য %d, গতিকে লাভ %d, আৰু লাভ ক্ৰয়মূল্যৰ ওপৰত জোখা হয়: %d ÷ %d × 100 = %s '
                'শতাংশ, বিকল্প %s।' % (d['cp'], d['sp'], d['diff'], d['diff'], d['cp'], fmt(d['ans']), K))
    if f == 'loss':
        return ('The cost is %d and the sale price is %d, so the loss is %d, and a loss is measured on the cost: '
                '%d ÷ %d × 100 = %s per cent, option %s.' % (d['cp'], d['sp'], d['diff'], d['diff'], d['cp'],
                                                             fmt(d['ans']), K),
                'ক্ৰয়মূল্য %d আৰু বিক্ৰয়মূল্য %d, গতিকে ক্ষতি %d, আৰু ক্ষতি ক্ৰয়মূল্যৰ ওপৰত জোখা হয়: %d ÷ %d × 100 = %s '
                'শতাংশ, বিকল্প %s।' % (d['cp'], d['sp'], d['diff'], d['diff'], d['cp'], fmt(d['ans']), K))
    if f == 'sellprofit':
        return ('A %d per cent profit adds %d per cent of %d, which is %s, so the selling price is %d + %s = %s, '
                'option %s.' % (d['p'], d['p'], d['cp'], fmt(d['part']), d['cp'], fmt(d['part']), fmt(d['ans']), K),
                '%d শতাংশ লাভত %d ৰ %d শতাংশ, অৰ্থাৎ %s যোগ হয়, গতিকে বিক্ৰয়মূল্য %d + %s = %s, বিকল্প %s।'
                % (d['p'], d['cp'], d['p'], fmt(d['part']), d['cp'], fmt(d['part']), fmt(d['ans']), K))
    if f == 'sellloss':
        return ('A %d per cent loss takes away %d per cent of %d, which is %s, so the selling price is %d − %s = %s, '
                'option %s.' % (d['p'], d['p'], d['cp'], fmt(d['part']), d['cp'], fmt(d['part']), fmt(d['ans']), K),
                '%d শতাংশ ক্ষতিত %d ৰ %d শতাংশ, অৰ্থাৎ %s বাদ যায়, গতিকে বিক্ৰয়মূল্য %d − %s = %s, বিকল্প %s।'
                % (d['p'], d['cp'], d['p'], fmt(d['part']), d['cp'], fmt(d['part']), fmt(d['ans']), K))
    if f == 'cost':
        return ('The sale price %d already carries the %d per cent gain, so it is %d per cent of the cost, and the '
                'cost is %d ÷ %s = %s, option %s.' % (d['sp'], d['p'], 100 + d['p'], d['sp'], fmt((100 + d['p']) / 100),
                                                      fmt(d['ans']), K),
                'বিক্ৰয়মূল্য %d ত %d শতাংশ লাভ সোমাই আছে, গতিকে সেয়া ক্ৰয়মূল্যৰ %d শতাংশ, আৰু ক্ৰয়মূল্য %d ÷ %s = %s, '
                'বিকল্প %s।' % (d['sp'], d['p'], 100 + d['p'], d['sp'], fmt((100 + d['p']) / 100), fmt(d['ans']), K))
    if f == 'discount':
        return ('The marked price is %d and the article goes for %d, so the discount is %d, and a discount is measured '
                'on the marked price: %d ÷ %d × 100 = %s per cent, option %s.'
                % (d['mp'], d['sp'], d['diff'], d['diff'], d['mp'], fmt(d['ans']), K),
                'চিহ্নিত মূল্য %d আৰু বিক্ৰী %d, গতিকে ৰেহাই %d, আৰু ৰেহাই চিহ্নিত মূল্যৰ ওপৰত জোখা হয়: %d ÷ %d × 100 = %s '
                'শতাংশ, বিকল্প %s।' % (d['mp'], d['sp'], d['diff'], d['diff'], d['mp'], fmt(d['ans']), K))
    if f == 'afterdisc':
        return ('A %d per cent discount leaves %d per cent of the marked price, so the buyer pays %d × %s = %s, option %s.'
                % (d['p'], 100 - d['p'], d['mp'], fmt((100 - d['p']) / 100), fmt(d['ans']), K),
                '%d শতাংশ ৰেহাইত চিহ্নিত মূল্যৰ %d শতাংশ থাকে, গতিকে গ্ৰাহকে %d × %s = %s দিয়ে, বিকল্প %s।'
                % (d['p'], 100 - d['p'], d['mp'], fmt((100 - d['p']) / 100), fmt(d['ans']), K))
    if f == 'marked':
        return ('The sale price %d is what is left after %d per cent comes off, so it is %d per cent of the marked '
                'price, and the marked price is %d ÷ %s = %s, option %s.'
                % (d['sp'], d['p'], 100 - d['p'], d['sp'], fmt((100 - d['p']) / 100), fmt(d['ans']), K),
                'বিক্ৰয়মূল্য %d ত %d শতাংশ বাদ যোৱাৰ পিছত যি থাকে, গতিকে সেয়া চিহ্নিত মূল্যৰ %d শতাংশ, আৰু চিহ্নিত মূল্য '
                '%d ÷ %s = %s, বিকল্প %s।' % (d['sp'], d['p'], 100 - d['p'], d['sp'], fmt((100 - d['p']) / 100),
                                              fmt(d['ans']), K))
    if f == 'cheat':
        return ('He hands over %d g but charges for %d g, so he gains %d g on every %d g given, and the gain is '
                '%d ÷ %d × 100 = %s per cent, option %s.'
                % (d['g'], d['kg'] * 1000, d['short'], d['g'], d['short'], d['g'], fmt(d['ans']), K),
                'তেওঁ %d গ্ৰাম দিয়ে কিন্তু %d গ্ৰামৰ দাম লয়, গতিকে প্ৰতি %d গ্ৰামত %d গ্ৰাম লাভ, আৰু লাভ %d ÷ %d × 100 = %s '
                'শতাংশ, বিকল্প %s।' % (d['g'], d['kg'] * 1000, d['g'], d['short'], d['short'], d['g'], fmt(d['ans']), K))
    if f == 'netprofit':
        return ('The marked price is %d per cent of cost and the buyer pays %d per cent of that, so the sale price is '
                '%d × %d ÷ 100 = %s per cent of cost, a profit of %s per cent, option %s.'
                % (100 + d['a'], 100 - d['b'], 100 + d['a'], 100 - d['b'],
                   fmt((100 + d['a']) * (100 - d['b']) / 100), fmt(d['ans']), K),
                'চিহ্নিত মূল্য ক্ৰয়মূল্যৰ %d শতাংশ আৰু গ্ৰাহকে তাৰ %d শতাংশ দিয়ে, গতিকে বিক্ৰয়মূল্য ক্ৰয়মূল্যৰ '
                '%d × %d ÷ 100 = %s শতাংশ, অৰ্থাৎ %s শতাংশ লাভ, বিকল্প %s।'
                % (100 + d['a'], 100 - d['b'], 100 + d['a'], 100 - d['b'],
                   fmt((100 + d['a']) * (100 - d['b']) / 100), fmt(d['ans']), K))
    if f == 'successive':
        return ('The first discount leaves %d per cent of the price and the second takes %d per cent of that remainder, '
                'so the price left is %d × %d ÷ 100 = %s per cent and the net discount is %s per cent, option %s.'
                % (d['after'], d['b'], d['after'], 100 - d['b'],
                   fmt(d['after'] * (100 - d['b']) / 100), fmt(d['ans']), K),
                'প্ৰথম ৰেহাইৰ পিছত মূল্যৰ %d শতাংশ থাকে আৰু দ্বিতীয়ে তাৰ %d শতাংশ লয়, গতিকে ৰোৱা মূল্য '
                '%d × %d ÷ 100 = %s শতাংশ আৰু মুঠ ৰেহাই %s শতাংশ, বিকল্প %s।'
                % (d['after'], d['b'], d['after'], 100 - d['b'],
                   fmt(d['after'] * (100 - d['b']) / 100), fmt(d['ans']), K))
    if f == 'twoloss':
        return ('The same sale price with a %d per cent gain and a %d per cent loss means the two cost prices differ, so '
                'the overall loss is worked from the cost prices: %s per cent, option %s.'
                % (d['p'], d['l'], fmt(d['ans']), K),
                'একে বিক্ৰয়মূল্যত %d শতাংশ লাভ আৰু %d শতাংশ ক্ষতিৰ অৰ্থ দুই ক্ৰয়মূল্য বেলেগ, গতিকে মুঠ ক্ষতি ক্ৰয়মূল্যৰ '
                'পৰা উলিয়াই %s শতাংশ, বিকল্প %s।' % (d['p'], d['l'], fmt(d['ans']), K))
    if f == 'cost2':
        return ('A %d per cent discount brings %d down to %s, and that sale price carries a %d per cent gain, so the '
                'cost is %s ÷ %s = %s, option %s.'
                % (d['disc'], d['mp'], fmt(d['sp']), d['p'], fmt(d['sp']), fmt((100 + d['p']) / 100), fmt(d['ans']), K),
                '%d শতাংশ ৰেহাইত %d ৰ পৰা %s হয়, আৰু সেই বিক্ৰয়মূল্যত %d শতাংশ লাভ আছে, গতিকে ক্ৰয়মূল্য %s ÷ %s = %s, '
                'বিকল্প %s।' % (d['disc'], d['mp'], fmt(d['sp']), d['p'], fmt(d['sp']), fmt((100 + d['p']) / 100),
                                fmt(d['ans']), K))
    if f == 'resell':
        return ('Selling at %d with a %d per cent loss means the cost is %d ÷ %s = %s, and a %d per cent gain on that '
                'cost gives %s × %s = %s, option %s.'
                % (d['sp'], d['loss'], d['sp'], fmt(1 - d['loss'] / 100), fmt(d['cost']), d['gain'], fmt(d['cost']),
                   fmt(1 + d['gain'] / 100), fmt(d['ans']), K),
                '%d ত বিক্ৰী কৰি %d শতাংশ ক্ষতি হ\'লে ক্ৰয়মূল্য %d ÷ %s = %s, আৰু সেই ক্ৰয়মূল্যত %d শতাংশ লাভ দিলে '
                '%s × %s = %s, বিকল্প %s।' % (d['sp'], d['loss'], d['sp'], fmt(1 - d['loss'] / 100), fmt(d['cost']),
                                              d['gain'], fmt(d['cost']), fmt(1 + d['gain'] / 100), fmt(d['ans']), K))
    return ('The answer is %s, option %s.' % (fmt(d.get('ans')), K), 'উত্তৰ %s, বিকল্প %s।' % (fmt(d.get('ans')), K))


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        d = parse(q['q']['en'])
        K = LETTER[q['correct']]
        en, as_ = lead(d, K)
        we, wa = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            why = wrong_why(d, float(re.sub(r'[^0-9.]', '', o['en']) or 0), o['en'])
            we.append('option %s gives %s, which is %s' % (LETTER[j], o['en'], why))
            wa.append('বিকল্প %s ত %s, যি %s' % (LETTER[j], o['en'], 'এই শাৰীৰ আন ৰাশি'))
        q['explanation'] = {'en': en + ' The wrong options come from other readings of this row: ' + '; '.join(we) + '.',
                            'as': as_ + ' ভুল বিকল্পবোৰ এই শাৰীৰ আন পঢ়াৰ পৰা আহে: ' + '; '.join(wa) + '।'}
    if write:
        import render
        render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main('--write' in sys.argv)
