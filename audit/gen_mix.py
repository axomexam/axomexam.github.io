"""Write the mixture explanations from each row's own numbers, naming every wrong option."""
import json
import re
import sys
from fractions import Fraction as Fr

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/mixture-alligation/question-001.json'
LETTER = 'ABCD'


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def close(a, b):
    try:
        return abs(float(a) - float(b)) < 0.02
    except (TypeError, ValueError):
        return str(a).replace(' ', '') == str(b).replace(' ', '')


def parse(q):
    """Return a dict of the row's numbers and the answer with its working."""
    s = q['q']['en']
    d = {'stem': s}
    if 'mixes milk and water' in s:
        m = re.search(r'ratio (\d+) : (\d+)', s)
        milk, water = int(m.group(1)), int(m.group(2))
        d.update(fam='milkman', milk=milk, water=water, ans=fmt(water / milk * 100))
        d['wrong'] = {fmt(milk / water * 100): 'the ratio the other way round, milk over water'}
        return d
    if 'In what ratio must' in s:
        vals = [float(x) for x in re.findall(r'at (?:₹)?([\d.]+)', s)]
        mean = float(re.search(r'worth (?:₹)?([\d.]+)', s).group(1))
        a, b = vals[0], vals[1]
        f = Fr(b - mean) / Fr(mean - a)
        d.update(fam='alligation', a=a, b=b, mean=mean, ans='%d : %d' % (f.numerator, f.denominator))
        d['wrong'] = {'%d : %d' % (f.denominator, f.numerator): 'the two parts taken the other way round',
                      fmt(b - a): 'the gap between the two prices',
                      fmt(mean): 'the mixture value itself'}
        return d
    if 'Equal quantities' in s:
        rs = re.findall(r'ratios (\d+) : (\d+) and (\d+) : (\d+)', s)
        a, b, c, e = [int(x) for x in rs[0]]
        milk = Fr(a, a + b) + Fr(c, c + e)
        water = Fr(2) - milk
        f = milk / water
        d.update(fam='two-vessel', a=a, b=b, c=c, e=e, milk=milk, water=water,
                 ans='%d : %d' % (f.numerator, f.denominator))
        d['wrong'] = {'%d : %d' % (f.denominator, f.numerator): 'the mixture ratio inverted',
                      '%d : %d' % (a, b): 'the first vessel repeated',
                      '%d : %d' % (c, e): 'the second vessel repeated'}
        return d
    if 'must be added' in s:
        m = re.search(r'to ([\d.]+) litres of milk containing ([\d.]+)% milk so that the mixture contains ([\d.]+)%', s)
        V, f1, f2 = float(m.group(1)), float(m.group(2)), float(m.group(3))
        milk = V * f1 / 100
        total = milk / (f2 / 100)
        d.update(fam='add-water', V=V, f1=f1, f2=f2, milk=milk, total=total, ans=fmt(total - V))
        d['wrong'] = {fmt(total): 'the final volume instead of the water added',
                      fmt(milk): 'the milk already there',
                      fmt(V * f2 / 100): 'the wanted percentage of the old volume'}
        return d
    if 'replaced with water' in s:
        m = re.search(r'(?:contains|holds) ([\d.]+) litres of (?:pure )?milk\. ([\d.]+) litres', s)
        V, k = float(m.group(1)), float(m.group(2))
        n = int(re.search(r'(\d+) times', s).group(1)) if re.search(r'(\d+) times', s) else 2
        keep = (V - k) / V
        left = V * keep ** n
        pct = keep ** n * 100
        if 'percentage' in s:
            d.update(fam='replacement-pct', V=V, k=k, n=n, keep=keep, ans=fmt(pct))
            d['wrong'] = {fmt(left): 'the litres left instead of the percentage',
                          fmt(100 - pct): 'the water percentage',
                          fmt(keep * 100): 'the percentage after one draw only'}
        else:
            d.update(fam='replacement', V=V, k=k, n=n, keep=keep, ans=fmt(left))
            d['wrong'] = {fmt(pct): 'the percentage left instead of the litres',
                          fmt(V - left): 'the water in the vessel',
                          fmt(V - k * n): 'the two draws simply subtracted',
                          fmt(V * keep): 'the milk after one draw only'}
        return d
    if 'sold at' in s:
        m = re.search(r'([\d.]+) kg of goods at ([\d.]+) per kg is mixed with ([\d.]+) kg at ([\d.]+) per kg and the mixture is sold at ([\d.]+)', s)
        q1, p1, q2, p2, sp = [float(g) for g in m.groups()]
        cost = (q1 * p1 + q2 * p2) / (q1 + q2)
        d.update(fam='profit', q1=q1, p1=p1, q2=q2, p2=p2, sp=sp, cost=cost, ans=fmt((sp - cost) / cost * 100))
        d['wrong'] = {fmt(cost): 'the cost price of the mixture',
                      fmt((sp - cost) / sp * 100): 'the margin taken on the selling price',
                      fmt((sp - p1) / p1 * 100): 'the profit if the whole lot had cost the cheaper price',
                      fmt((sp - p2) / p2 * 100): 'the profit if the whole lot had cost the dearer price',
                      fmt((sp - cost) / cost * 50): 'the profit split between the two lots',
                      fmt(sp): 'the selling price'}
        return d
    if 'water is added' in s:
        m = re.search(r'([\d.]+) litres of a solution contains ([\d.]+)% acid\. If ([\d.]+) litres of water is added', s)
        V, pct, w = float(m.group(1)), float(m.group(2)), float(m.group(3))
        acid = V * pct / 100
        d.update(fam='dilution', V=V, pct=pct, w=w, acid=acid, ans=fmt(acid / (V + w) * 100))
        d['wrong'] = {fmt(pct): 'the old percentage kept', fmt(V + w): 'the new volume',
                      fmt(acid): 'the litres of acid'}
        return d
    if 'Find the quantity of milk' in s:
        m = re.search(r'([\d.]+) litres of a mixture contains milk and water in the ratio (\d+) : (\d+)', s)
        V, a, b = float(m.group(1)), int(m.group(2)), int(m.group(3))
        d.update(fam='split', V=V, a=a, b=b, ans=fmt(V * a / (a + b)))
        d['wrong'] = {fmt(V * b / (a + b)): 'the water part instead of the milk',
                      fmt(V): 'the whole mixture', fmt(a + b): 'the number of parts'}
        return d
    if 'Find the average price' in s:
        parts = [(float(a), float(b)) for a, b in re.findall(r'([\d.]+) kg (?:of \w+ )?at ([\d.]+)', s)]
        q = sum(a for a, b in parts)
        cost = sum(a * b for a, b in parts)
        prices = [b for a, b in parts]
        d.update(fam='average', parts=parts, q=q, cost=cost, ans=fmt(cost / q))
        d['wrong'] = {fmt(sum(prices) / len(prices)): 'the prices averaged without the weights',
                      fmt(cost): 'the total cost before dividing',
                      fmt(q): 'the total weight'}
        return d
    return d


def name_wrong(d, opt):
    for val, why in d.get('wrong', {}).items():
        if close(opt, val):
            return why
    return 'a value that follows no rule of this row'


AS_WHY = {
 'the ratio the other way round, milk over water': 'অনুপাতটো ওলোটা, গাখীৰৰ ওপৰত পানী',
 'the two parts taken the other way round': 'দুই অংশ ওলোটা ক্ৰমত',
 'the gap between the two prices': 'দুই মূল্যৰ মাজৰ ব্যৱধান',
 'the mixture value itself': 'মিশ্ৰণৰ মূল্যটোৱেই',
 'the mixture ratio inverted': 'মিশ্ৰণৰ অনুপাত ওলোটা',
 'the first vessel repeated': 'প্ৰথম পাত্ৰৰ অনুপাতেই',
 'the second vessel repeated': 'দ্বিতীয় পাত্ৰৰ অনুপাতেই',
 'the final volume instead of the water added': 'যোগ কৰা পানী নহয়, শেষৰ আয়তন',
 'the milk already there': 'আগতে থকা গাখীৰ',
 'the wanted percentage of the old volume': 'পুৰণি আয়তনৰ ওপৰত বিচৰা শতাংশ',
 'the litres left instead of the percentage': 'শতাংশ নহয়, বাকী থকা লিটাৰ',
 'the water percentage': 'পানীৰ শতাংশ',
 'the percentage after one draw only': 'কেৱল এবাৰ উলিওৱাৰ পিছৰ শতাংশ',
 'the percentage left instead of the litres': 'লিটাৰ নহয়, বাকী থকা শতাংশ',
 'the water in the vessel': 'পাত্ৰত থকা পানী',
 'the milk after one draw only': 'কেৱল এবাৰ উলিওৱাৰ পিছৰ গাখীৰ',
 'the two draws simply subtracted': 'দুইবাৰৰ উলিওৱা সৰলভাৱে বিয়োগ কৰা',
 'the cost price of the mixture': 'মিশ্ৰণৰ ক্ৰয়মূল্য',
 'the margin taken on the selling price': 'বিক্ৰয়মূল্যৰ ওপৰত লোৱা লাভ',
 'the selling price': 'বিক্ৰয়মূল্যটোৱেই',
 'the old percentage kept': 'পুৰণি শতাংশটোৱেই',
 'the new volume': 'নতুন আয়তন',
 'the litres of acid': 'এচিডৰ লিটাৰ',
 'the water part instead of the milk': 'গাখীৰ নহয়, পানীৰ অংশ',
 'the whole mixture': 'গোটেই মিশ্ৰণ',
 'the number of parts': 'অংশৰ সংখ্যা',
 'the prices averaged without the weights': 'ওজন নলৈ মূল্যবোৰৰ সৰল গড়',
 'the total cost before dividing': 'ভগোৱাৰ আগৰ মুঠ মূল্য',
 'the total weight': 'মুঠ ওজন',
 'the profit if the whole lot had cost the cheaper price': 'গোটেই অংশ সস্তা মূল্যত হ\'লে হোৱা লাভ',
 'the profit if the whole lot had cost the dearer price': 'গোটেই অংশ দামী মূল্যত হ\'লে হোৱা লাভ',
 'the profit split between the two lots': 'দুই অংশত ভগাই দিয়া লাভ',
}


def lead(d, K):
    f = d['fam']
    if f == 'milkman':
        return ('Milk and water are mixed %d : %d, so for every %d litres of milk paid for there are %d litres of water '
                'given free. Selling the whole %d litres at the cost price of %d litres of milk turns the %d litres of '
                'water into profit, which is %d/%d × 100 = %s per cent, option %s.'
                % (d['milk'], d['water'], d['milk'], d['water'], d['milk'] + d['water'], d['milk'], d['water'],
                   d['water'], d['milk'], d['ans'], K),
                'গাখীৰ আৰু পানী %d : %d অনুপাতত মিহলোৱা হয়, গতিকে প্ৰতি %d লিটাৰ গাখীৰৰ বাবে %d লিটাৰ পানী বিনামূলীয়াকৈ '
                'যোগ হয়। গোটেই %d লিটাৰ গাখীৰৰ ক্ৰয়মূল্যত বিক্ৰী কৰিলে সেই %d লিটাৰ পানীয়েই লাভ হয়, অৰ্থাৎ '
                '%d/%d × 100 = %s শতাংশ, বিকল্প %s।'
                % (d['milk'], d['water'], d['milk'], d['water'], d['milk'] + d['water'], d['water'],
                   d['water'], d['milk'], d['ans'], K))
    if f == 'alligation':
        return ('The mixture is worth %s, which is %s above the cheaper %s and %s below the dearer %s. Alligation pairs '
                'the dearer gap with the cheaper part and the cheaper gap with the dearer part, so the parts are %s : %s '
                '= %s, option %s.'
                % (fmt(d['mean']), fmt(d['mean'] - d['a']), fmt(d['a']), fmt(d['b'] - d['mean']), fmt(d['b']),
                   fmt(d['b'] - d['mean']), fmt(d['mean'] - d['a']), d['ans'], K),
                'মিশ্ৰণৰ মূল্য %s, যি সস্তা %s তকৈ %s বেছি আৰু দামী %s তকৈ %s কম। এলিগেচনত দামীৰ ব্যৱধান সস্তা অংশৰ '
                'সৈতে আৰু সস্তাৰ ব্যৱধান দামী অংশৰ সৈতে যোৰা খায়, গতিকে অংশ %s : %s = %s, বিকল্প %s।'
                % (fmt(d['mean']), fmt(d['a']), fmt(d['mean'] - d['a']), fmt(d['b']), fmt(d['b'] - d['mean']),
                   fmt(d['b'] - d['mean']), fmt(d['mean'] - d['a']), d['ans'], K))
    if f == 'two-vessel':
        return ('Equal quantities mean half a litre from each vessel. The first brings %s of a litre of milk and the second '
                '%s, so the milk is %s and the water %s, which is %s, option %s.'
                % (fmt(float(Fr(d['a'], d['a'] + d['b']))), fmt(float(Fr(d['c'], d['c'] + d['e']))),
                   fmt(float(d['milk'])), fmt(float(d['water'])), d['ans'], K),
                'সমান পৰিমাণ মানে প্ৰতিটো পাত্ৰৰ পৰা আধা লিটাৰ। প্ৰথমে %s লিটাৰ গাখীৰ আৰু দ্বিতীয়টোৱে %s লিটাৰ দিয়ে, '
                'গতিকে গাখীৰ %s আৰু পানী %s, অৰ্থাৎ %s, বিকল্প %s।'
                % (fmt(float(Fr(d['a'], d['a'] + d['b']))), fmt(float(Fr(d['c'], d['c'] + d['e']))),
                   fmt(float(d['milk'])), fmt(float(d['water'])), d['ans'], K))
    if f == 'add-water':
        return ('The %s litres already hold %s litres of milk, and water adds nothing. That milk must be %s per cent of '
                'the new volume, so the volume must be %s litres and the water to add is %s − %s = %s, option %s.'
                % (fmt(d['V']), fmt(d['milk']), fmt(d['f2']), fmt(d['total']), fmt(d['total']), fmt(d['V']),
                   d['ans'], K),
                '%s লিটাৰত ইতিমধ্যে %s লিটাৰ গাখীৰ আছে, পানীয়ে একো নিদিয়ে। সেই গাখীৰ নতুন আয়তনৰ %s শতাংশ হ\'ব লাগে, '
                'গতিকে আয়তন %s লিটাৰ হ\'ব আৰু যোগ কৰিবলগীয়া পানী %s − %s = %s, বিকল্প %s।'
                % (fmt(d['V']), fmt(d['milk']), fmt(d['f2']), fmt(d['total']), fmt(d['total']), fmt(d['V']),
                   d['ans'], K))
    if f in ('replacement', 'replacement-pct'):
        if f == 'replacement':
            calc = '%s × (%s)^%d = %s litres of milk left' % (fmt(d['V']), fmt(d['keep']), d['n'], d['ans'])
            calc_as = '%s × (%s)^%d = %s লিটাৰ গাখীৰ বাকী' % (fmt(d['V']), fmt(d['keep']), d['n'], d['ans'])
        else:
            calc = '(%s)^%d × 100 = %s per cent of the vessel' % (fmt(d['keep']), d['n'], d['ans'])
            calc_as = '(%s)^%d × 100 = %s শতাংশ' % (fmt(d['keep']), d['n'], d['ans'])
        return ('Each draw takes out %s of the %s litres and puts water back, so %s of the milk stays behind. After %d '
                'draws that leaves %s, option %s.'
                % (fmt(d['k']), fmt(d['V']), fmt(d['keep']), d['n'], calc, K),
                'প্ৰতিবাৰে %s লিটাৰৰ পৰা %s লিটাৰ উলিয়াই পানী ভৰোৱা হয়, গতিকে গাখীৰৰ %s অংশ থাকি যায়। %d বাৰৰ পিছত '
                '%s, বিকল্প %s।'
                % (fmt(d['V']), fmt(d['k']), fmt(d['keep']), d['n'], calc_as, K))
    if f == 'profit':
        return ('The mixture costs (%s × %s + %s × %s) ÷ %s = %s per kg, and it sells at %s, so the profit is %s on a cost '
                'of %s, which is %s per cent, option %s.'
                % (fmt(d['q1']), fmt(d['p1']), fmt(d['q2']), fmt(d['p2']), fmt(d['q1'] + d['q2']), fmt(d['cost']),
                   fmt(d['sp']), fmt(d['sp'] - d['cost']), fmt(d['cost']), d['ans'], K),
                'মিশ্ৰণৰ ক্ৰয়মূল্য (%s × %s + %s × %s) ÷ %s = %s প্ৰতি কেজি, আৰু বিক্ৰী %s ত, গতিকে %s ক্ৰয়মূল্যৰ ওপৰত '
                '%s লাভ, অৰ্থাৎ %s শতাংশ, বিকল্প %s।'
                % (fmt(d['q1']), fmt(d['p1']), fmt(d['q2']), fmt(d['p2']), fmt(d['q1'] + d['q2']), fmt(d['cost']),
                   fmt(d['sp']), fmt(d['cost']), fmt(d['sp'] - d['cost']), d['ans'], K))
    if f == 'dilution':
        return ('The acid is %s per cent of %s litres, which is %s litres, and adding water does not change it. The new '
                'volume is %s + %s = %s litres, so the strength falls to %s ÷ %s × 100 = %s per cent, option %s.'
                % (fmt(d['pct']), fmt(d['V']), fmt(d['acid']), fmt(d['V']), fmt(d['w']), fmt(d['V'] + d['w']),
                   fmt(d['acid']), fmt(d['V'] + d['w']), d['ans'], K),
                'এচিড %s লিটাৰৰ %s শতাংশ, অৰ্থাৎ %s লিটাৰ, আৰু পানী যোগ কৰিলে সেয়া সলনি নহয়। নতুন আয়তন '
                '%s + %s = %s লিটাৰ, গতিকে শক্তি %s ÷ %s × 100 = %s শতাংশলৈ নামে, বিকল্প %s।'
                % (fmt(d['V']), fmt(d['pct']), fmt(d['acid']), fmt(d['V']), fmt(d['w']), fmt(d['V'] + d['w']),
                   fmt(d['acid']), fmt(d['V'] + d['w']), d['ans'], K))
    if f == 'split':
        return ('The %d parts are milk and %d are water, %d parts in all, so one part is %s ÷ %d litres and the milk is '
                '%s × %d = %s litres, option %s.'
                % (d['a'], d['b'], d['a'] + d['b'], fmt(d['V']), d['a'] + d['b'], fmt(d['V'] / (d['a'] + d['b'])),
                   d['a'], d['ans'], K),
                '%d অংশ গাখীৰ আৰু %d অংশ পানী, মুঠ %d অংশ, গতিকে এভাগ %s ÷ %d লিটাৰ আৰু গাখীৰ %s × %d = %s লিটাৰ, '
                'বিকল্প %s।'
                % (d['a'], d['b'], d['a'] + d['b'], fmt(d['V']), d['a'] + d['b'], fmt(d['V'] / (d['a'] + d['b'])),
                   d['a'], d['ans'], K))
    if f == 'average':
        return ('The weighted average is the total cost over the total weight: %s ÷ %s = %s per kg, option %s.'
                % (fmt(d['cost']), fmt(d['q']), d['ans'], K),
                'ওজনযুক্ত গড় হ\'ল মুঠ মূল্য ভাগ মুঠ ওজন: %s ÷ %s = %s প্ৰতি কেজি, বিকল্প %s.'
                % (fmt(d['cost']), fmt(d['q']), d['ans'], K))
    return ('The answer is %s, option %s.' % (d.get('ans'), K), 'উত্তৰ %s, বিকল্প %s।' % (d.get('ans'), K))


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        d = parse(q)
        K = LETTER[q['correct']]
        en, as_ = lead(d, K)
        parts_en, parts_as = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            why = name_wrong(d, o['en'].replace('litres', '').strip())
            parts_en.append('option %s gives %s, which is %s' % (LETTER[j], o['en'], why))
            parts_as.append('বিকল্প %s ত %s, যি %s' % (LETTER[j], o['en'], AS_WHY.get(why, 'এই শাৰীৰ বাহিৰৰ মান')))
        q['explanation'] = {
            'en': en + ' The other options are other quantities of this row: ' + ', '.join(parts_en) + '.',
            'as': as_ + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: ' + ', '.join(parts_as) + '।',
        }
    if write:
        import render
        render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main('--write' in sys.argv)
