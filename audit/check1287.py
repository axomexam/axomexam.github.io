"""Batch 1287, RRB NTPC data interpretation: recompute every key from the data printed in the row itself.

Each row carries its own table, pie chart or bar-graph figures in the stem, so the checker first parses that data set out of the
stem and then answers the question that follows it with exact fractions. Eighteen data sets are recognised (a shop's five days, a
student's five subjects, a town's five years, a factory's four quarters, two pie charts of expenditure and of marks, a unit-scale
bar row, a bar of books, three markdown tables, a line graph of temperatures, an income and expenditure table, a revenue pie, a
car-sales bar, a class table, a time pie and a production table).
"""
import json
import os
import re
from fractions import Fraction


def m(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def frac(text):
    return Fraction(text)


def numbers(text):
    return [Fraction(x) for x in re.findall(r'\d+(?:\.\d+)?', text)]


def parse(stem):
    """Return (group, data, question) with data as labels and values, or plain values."""
    s = re.sub(r' {2,}', ' ', stem)

    if s.startswith('A shop sold'):
        pairs = re.findall(r'(Mon|Tue|Wed|Thu|Fri) = (\d+)', s)
        return 'labels', [(label, frac(value)) for label, value in pairs], s.split('. ', 1)[1]
    if s.startswith('A student scored'):
        body = m(r'subjects: ([\d, ]+)\.', s)
        return 'plain', numbers(body.group(1)), s.split('. ', 1)[1]
    if s.startswith('The population of a town'):
        body = m(r'years was: ([\d, ]+)\.', s)
        return 'plain', numbers(body.group(1)), s.split('. ', 1)[1]
    if s.startswith('A factory produced'):
        pairs = re.findall(r'(Q\d) = (\d+)', s)
        return 'labels', [(label, frac(value)) for label, value in pairs], s.split('. ', 1)[1]
    if s.startswith('A pie chart shows the expenditure'):
        pairs = re.findall(r'(food|rent|education|savings) ([\d.]+)%', s)
        total = m(r'total income is ₹([\d,]+)', s) or m(r'out of ₹([\d,]+)', s)
        return 'pie', {'parts': {k: frac(v) for k, v in pairs},
                       'total': frac(total.group(1).replace(',', '')) if total else None}, s.split('. ', 1)[1]
    if s.startswith('A pie chart shows the marks of a student'):
        pairs = re.findall(r'(Maths|Science|English|Social|Hindi) ([\d.]+)%', s)
        total = m(r'total marks are ([\d,]+)', s)
        return 'pie', {'parts': {k: frac(v) for k, v in pairs},
                       'total': frac(total.group(1).replace(',', '')) if total else None}, s.split('. ', 1)[1]
    if s.startswith('In a bar graph, 1 unit represents'):
        unit = m(r'1 unit represents (\d+)', s)
        bars = m(r'A bar of (\d+) units', s)
        return 'scale', {'unit': frac(unit.group(1)), 'bars': frac(bars.group(1))}, s.split('. ', 2)[-1]
    if s.startswith('A bar graph shows the number of books'):
        pairs = re.findall(r'(Jan|Feb|Mar|Apr) = (\d+) units', s)
        unit = m(r'1 unit = (\d+) books', s)
        return 'books', {'values': [(k, frac(v)) for k, v in pairs], 'unit': frac(unit.group(1))}, \
            s.split('books. ', 1)[1]
    if s.startswith('The table below gives the marks of students'):
        marks = m(r'\| Marks \| ([\d |]+)\|', s)
        counts = m(r'\| Students \| ([\d |]+)\|', s)
        return 'table', {'marks': numbers(marks.group(1)), 'counts': numbers(counts.group(1))}, s.split('|', 3)[-1]
    if s.startswith('The table below gives the number of trees'):
        years = m(r'\| Year \| ([\d |]+)\|', s)
        trees = m(r'\| Trees \| ([\d |]+)\|', s)
        return 'labels', [(y, v) for y, v in zip(numbers(years.group(1)), numbers(trees.group(1)))], \
            s.split('|', 3)[-1]
    if s.startswith('A line graph shows the temperature'):
        body = m(r'hours: ([\d°, ]+)\.', s)
        return 'plain', numbers(body.group(1)), s.split('. ', 1)[1]
    if s.startswith('The table below gives the monthly income'):
        pairs = re.findall(r'\| (Jan|Feb) \| (\d+) \| (\d+) \|', s)
        return 'income', [(k, frac(i), frac(e)) for k, i, e in pairs], s.split('|', 6)[-1]
    if s.startswith("A pie chart shows the sources of a state's revenue"):
        pairs = re.findall(r'(taxes|loans|grants|others) ([\d.]+)%', s)
        total = m(r'total revenue is ₹([\d,]+) crore', s)
        return 'pie', {'parts': {k: frac(v) for k, v in pairs},
                       'total': frac(total.group(1).replace(',', '')) if total else None}, s.split('. ', 1)[1]
    if s.startswith('A bar graph shows the number of cars'):
        pairs = re.findall(r'(Jan|Feb|Mar|Apr) = (\d+)', s)
        return 'labels', [(k, frac(v)) for k, v in pairs], s.split('. ', 1)[1]
    if s.startswith('A table gives the number of students'):
        pairs = re.findall(r'(VI|VII|VIII|IX) = (\d+)', s)
        return 'labels', [(k, frac(v)) for k, v in pairs], s.split('. ', 1)[1]
    if s.startswith('A pie chart shows the time spent'):
        pairs = re.findall(r'(school|sleep|study|play|others) ([\d.]+)%', s)
        return 'pie', {'parts': {k: frac(v) for k, v in pairs}, 'total': None}, s.split('. ', 1)[1]
    if s.startswith('A table gives the production'):
        pairs = re.findall(r'(2019|2020|2021) = (\d+)', s)
        return 'labels', [(k, frac(v)) for k, v in pairs], s.split('. ', 1)[1]
    if s.startswith('The table below gives the runs scored'):
        body = m(r'innings: ([\d, ]+)\.', s)
        return 'plain', numbers(body.group(1)), s.split('. ', 1)[1]
    raise ValueError('unknown data set')


def values_of(kind, data):
    if kind == 'labels':
        return [v for _, v in data]
    return data


FULL = {'Mon': 'Monday', 'Tue': 'Tuesday', 'Wed': 'Wednesday', 'Thu': 'Thursday', 'Fri': 'Friday',
        'Jan': 'January', 'Feb': 'February', 'Mar': 'March', 'Apr': 'April'}
SHORT = {v: k for k, v in FULL.items()}
ORDINAL = ['the first year', 'the second year', 'the third year', 'the fourth year', 'the fifth year']


def lookup(data, name):
    pairs = dict(data)
    if name in pairs:
        return pairs[name]
    if name in SHORT and SHORT[name] in pairs:
        return pairs[SHORT[name]]
    if name in FULL and FULL[name] in pairs:
        return pairs[FULL[name]]
    raise KeyError(name)


def answer(stem):
    """(kind, payload): 'num'/'pct'/'deg' with a Fraction, 'label' with text, 'ratio' with (a, b)."""
    kind, data, question = parse(stem)
    q = question.strip()

    if kind == 'scale':
        return 'num', data['unit'] * data['bars']

    if kind == 'pie':
        parts = data['parts']
        total = data['total']
        t = m(r'central angle of the (\w+) sector', q)
        if t:
            return 'deg', parts[t.group(1)] * Fraction(18, 5)
        t = m(r'the amount spent on (\w+) is', q)
        if t:
            return 'num', parts[t.group(1)] * total / 100
        if 'amount saved is' in q:
            return 'num', parts['savings'] * total / 100
        if 'rent and education together' in q:
            return 'num', (parts['rent'] + parts['education']) * total / 100
        if 'loans and grants together' in q:
            return 'num', (parts['loans'] + parts['grants']) * total / 100
        t = m(r'amount from (\w+) is', q)
        if t:
            return 'num', parts[t.group(1)] * total / 100
        t = m(r'the marks in (\w+) are', q)
        if t:
            return 'num', parts[t.group(1)] * total / 100
        t = m(r'combined percentage of (\w+) and (\w+) is', q)
        if t:
            return 'pct', parts[t.group(1)] + parts[t.group(2)]
        t = m(r'total time spent on (\w+) and (\w+) is', q)
        if t:
            return 'pct', parts[t.group(1)] + parts[t.group(2)]
        if 'hours spent sleeping are' in q:
            return 'num', parts['sleep'] * 24 / 100
        if 'ratio of taxes to loans' in q:
            return 'ratio', (parts['taxes'], parts['loans'])
        if 'studying to that spent playing' in q:
            return 'ratio', (parts['study'], parts['play'])
        raise ValueError(f'no pie question: {q}')

    if kind == 'table':
        marks, counts = data['marks'], data['counts']
        if 'total number of students' in q:
            return 'num', sum(counts)
        if 'mean marks' in q:
            return 'num', sum(mk * c for mk, c in zip(marks, counts)) / sum(counts)
        if 'at least 60' in q:
            return 'num', sum(c for mk, c in zip(marks, counts) if mk >= 60)
        raise ValueError(f'no table question: {q}')

    if kind == 'income':
        (_, jan_income, jan_spend), (_, feb_income, feb_spend) = data
        if 'savings in January' in q:
            return 'num', jan_income - jan_spend
        if 'total savings over the two months' in q:
            return 'num', (jan_income - jan_spend) + (feb_income - feb_spend)
        if 'expenditure in January as a percentage' in q:
            return 'pct', jan_spend * 100 / jan_income
        if 'savings as a percentage of the total income' in q:
            saved = (jan_income - jan_spend) + (feb_income - feb_spend)
            return 'pct', saved * 100 / (jan_income + feb_income)
        if 'total income over the two months' in q:
            return 'num', jan_income + feb_income
        raise ValueError(f'no income question: {q}')

    if kind == 'books':
        total = sum(v for _, v in data['values']) * data['unit']
        if 'total books' in q:
            return 'num', total
        best = max(v for _, v in data['values'])
        month = [k for k, v in data['values'] if v == best][0]
        return 'label', FULL[month]

    values = values_of(kind, data)
    total = sum(values)
    labels = [label for label, _ in data] if kind == 'labels' else []

    if 'new weekly total' in q:
        t = m(r'been (\d+) instead of (\d+)', q)
        return 'num', total - frac(t.group(2)) + frac(t.group(1))
    if 'short by' in q:
        target = m(r'average of (\d+)', q)
        return 'num', frac(target.group(1)) * len(values) - total
    if 'percentage increase in population from the first year to the second' in q:
        return 'pct', (values[1] - values[0]) * 100 / values[0]
    if 'percentage decrease from the third year to the fourth' in q:
        return 'pct', (values[2] - values[3]) * 100 / values[2]
    if 'combined production' in q:
        t = m(r'of (Q\d) and (Q\d)', q)
        return 'num', lookup(data, t.group(1)) + lookup(data, t.group(2))
    if 'percentage increase' in q:
        t = m(r'from (\d{4}) to (\d{4})', q)
        return 'pct', (lookup(data, t.group(2)) - lookup(data, t.group(1))) * 100 / lookup(data, t.group(1))
    if 'highest temperature recorded' in q:
        return 'num', max(values)
    if 'marks in the first three subjects' in q:
        return 'pct', sum(values[:3]) * 100 / total
    if 'exceed the lowest' in q or 'exceeds the lowest' in q or 'difference between the highest and the lowest' in q:
        return 'num', max(values) - min(values)
    if 'fall in temperature' in q:
        return 'num', values[2] - values[4]
    if 'highest' in q and 'percentage' in q:
        return 'pct', max(values) * 100 / total
    if re.search(r'(year|quarter|month|class) with the (highest|maximum)', q):
        best = max(values)
        if kind == 'labels':
            name = labels[values.index(best)]
            return 'label', FULL.get(name, str(name))
        return 'label', ORDINAL[values.index(best)]
    if 'ratio of' in q:
        t = m(r'ratio of (\w+)\'s sales to (\w+)\'s sales', q)
        if t:
            return 'ratio', (lookup(data, t.group(1)), lookup(data, t.group(2)))
        t = m(r'ratio of the students in (\w+) to those in (\w+)', q)
        if t:
            return 'ratio', (lookup(data, t.group(1)), lookup(data, t.group(2)))
        t = m(r'ratio of the production in (\d{4}) to that in (\d{4})', q)
        if t:
            return 'ratio', (lookup(data, t.group(1)), lookup(data, t.group(2)))
        raise ValueError(f'no ratio question: {q}')
    t = m(r'(?:sales|production|students|the marks) in (\w+) as a percentage of the total', q)
    if t:
        return 'pct', lookup(data, t.group(1)) * 100 / total
    if 'total' in q.lower():
        return 'num', total
    if 'average' in q or 'mean' in q:
        return 'num', total / len(values)
    if 'median' in q:
        ordered = sorted(values)
        n = len(ordered)
        return 'num', ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
    raise ValueError(f'no question match: {q}')


def option_value(text):
    t = text.strip().replace('−', '-').replace(',', '').replace('₹', '').replace('°', '')
    t = re.sub(r'\s*(students|books|people|hours|litres|cm)$', '', t)
    t = re.sub(r'\s*crore$', '', t)
    t = re.sub(r'%$', '', t)
    try:
        return Fraction(t)
    except Exception:
        return None


def main():
    path = '/tmp/b1287.json' if os.path.exists('/tmp/b1287.json') else P
    qs = json.load(open(path, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem, key = q['q']['en'], q['options'][q['correct']]['en']
        try:
            kind, value = answer(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}', stem[-70:]))
            continue
        tags[kind] = tags.get(kind, 0) + 1
        if kind == 'label':
            if value != key.strip():
                bad.append((i, value, key, 'label'))
        elif kind == 'ratio':
            a, b = value
            want = re.fullmatch(r'(\d+) : (\d+)', key.strip())
            if not want or abs(float(Fraction(int(want.group(1)), int(want.group(2)))) - float(a / b)) > 0.005 * float(a / b):
                bad.append((i, f'{a} : {b}', key, 'ratio'))
        else:
            want = option_value(key)
            if want is None or abs(float(want) - float(value)) > max(0.02, 0.0005 * abs(float(value))):
                bad.append((i, round(float(value), 4), key, kind))
    print('kinds:', tags)
    print('mismatches:', bad if bad else 'none')


P = 'data/exams/rrb-ntpc/mathematics/data-interpretation/question-001.json'

if __name__ == '__main__':
    main()
