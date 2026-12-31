"""Verify and explain the profit and loss bank from each row's own numbers."""
import json
import re
import sys

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/profit-loss-discount/question-001.json'
LETTER = 'ABCD'


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def solve(s):
    m = re.search(r'marks an article (\d+)% above cost and allows a discount of (\d+)%', s)
    if m:
        mark, disc = int(m.group(1)), int(m.group(2))
        val = (100 + mark) * (100 - disc) / 100 - 100
        return ('marked', val, 'the marked price is %d and the buyer pays %d per cent of it, which is %s per cent of cost'
                % (100 + mark, 100 - disc, fmt(100 + val)))
    m = re.search(r'selling an article for ₹(\d+) a man loses (\d+)%\. To gain (\d+)% he must sell it for ₹?', s)
    if m:
        sp, loss, gain = [int(g) for g in m.groups()]
        cost = sp / (1 - loss / 100)
        return ('resell', cost * (1 + gain / 100),
                'the cost is %s ÷ %s = %s, and a %d per cent gain on that is the answer'
                % (sp, fmt(1 - loss / 100), fmt(cost), gain))
    m = re.search(r'bought for (\d+) and sold for (\d+)\. Find the (profit|loss) percent', s)
    if m:
        cp, sp, kind = int(m.group(1)), int(m.group(2)), m.group(3)
        return (kind, abs(sp - cp) / cp * 100,
                'the %s is %d on a cost of %d, which is %s per cent' % (kind, abs(sp - cp), cp,
                                                                       fmt(abs(sp - cp) / cp * 100)))
    m = re.search(r'selling price of an article whose cost price is (\d+) and profit is (\d+)%', s)
    if m:
        cp, p = int(m.group(1)), int(m.group(2))
        return ('sell', cp * (1 + p / 100), 'a %d per cent profit on %d adds %s to the cost'
                % (p, cp, fmt(cp * p / 100)))
    m = re.search(r'sold for (\d+) at a profit of (\d+)%\. Find its cost price', s)
    if m:
        sp, p = int(m.group(1)), int(m.group(2))
        return ('cost', sp / (1 + p / 100), 'the selling price is %d per cent of the cost, so the cost is %s ÷ %s'
                % (100 + p, sp, fmt((100 + p) / 100)))
    return None, None, None


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs["questions"] if isinstance(qs, dict) else qs
    bad = []
    for i, q in enumerate(qs):
        fam, val, work = solve(q['q']['en'])
        key = q['options'][q['correct']]['en']
        if fam is None:
            bad.append((i, 'no family', q['q']['en'][:60]))
            continue
        try:
            ok = abs(float(fmt(val)) - float(re.sub(r'[^0-9.]', '', key))) < 0.02
        except ValueError:
            ok = False
        if not ok:
            bad.append((i, fam, fmt(val), key))
    print('rows', len(qs), 'mismatch', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main('--write' in sys.argv)
