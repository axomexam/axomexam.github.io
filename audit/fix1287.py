#!/usr/bin/env python3
"""Batch 1287, RRB NTPC data interpretation: recompute all 80 keys from each row's own table, pie chart or bar figures, rebuild
every explanation in both languages and give every option an Assamese reading.

All 80 keys were recomputed by parsing the data set out of the stem and answering the question that follows it. Seventy-nine keys
stood. One did not: in the marks table of row 37 the counts are 5, 8, 10 and 2, so the mean is 1340 ÷ 25 = 53.6, while the keyed
option said 54.8 (which needs 27 students). The option text is corrected to 53.6 and the key stays on the same option; no option
was removed.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1287 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/data-interpretation/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
WORD_AS = {'the first year': 'প্ৰথম বছৰ', 'the second year': 'দ্বিতীয় বছৰ', 'the third year': 'তৃতীয় বছৰ',
           'the fourth year': 'চতুৰ্থ বছৰ', 'the fifth year': 'পঞ্চম বছৰ', 'January': 'জানুৱাৰী', 'February': 'ফেব্ৰুৱাৰী',
           'March': 'মাৰ্চ', 'April': 'এপ্ৰিল', 'Monday': 'সোমবাৰ', 'Tuesday': 'মঙলবাৰ', 'Wednesday': 'বুধবাৰ',
           'Thursday': 'বৃহস্পতিবাৰ', 'Friday': 'শুক্ৰবাৰ', 'Q1': 'Q1', 'Q2': 'Q2', 'Q3': 'Q3', 'Q4': 'Q4',
           'VI': 'VI', 'VII': 'VII', 'VIII': 'VIII', 'IX': 'IX', '2021': '2021'}


def n(value):
    value = Fraction(value)
    if value < 0:
        return '−' + n(-value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def short(value, digits=2):
    value = float(value)
    text = f'{value:.{digits}f}'.rstrip('0').rstrip('.')
    return text


def as_option(text):
    text = ' '.join(text.split())
    if text in WORD_AS:
        return WORD_AS[text]
    m = re.fullmatch(r'(\d+) (students|books|people|hours)', text)
    if m:
        unit = {'students': 'জন ছাত্ৰ', 'books': 'খন কিতাপ', 'people': 'জন মানুহ', 'hours': 'ঘণ্টা'}[m.group(2)]
        return f'{m.group(1)} {unit}'
    m = re.fullmatch(r'₹(\d+) crore', text)
    if m:
        return f'{m.group(1)} কোটি টকা'
    m = re.fullmatch(r'₹(\d+)', text)
    if m:
        return f'{m.group(1)} টকা'
    return text


def listing(values):
    values = [n(v) for v in values]
    if len(values) == 1:
        return values[0]
    return ', '.join(values[:-1]) + ' and ' + values[-1]


def summary(kind, data):
    """(English, Assamese) description of the data set, with the figures in it."""
    if kind == 'labels':
        pairs = [(C.FULL.get(k, k), v) for k, v in data]
        en = ', '.join(f'{k} {n(v)}' for k, v in pairs)
        as_ = ', '.join(f'{WORD_AS.get(k, k)} {n(v)}' for k, v in pairs)
        return f'The figures are {en}', f'মানসমূহ: {as_}'
    if kind == 'books':
        pairs = [(C.FULL[k], v) for k, v in data['values']]
        en = ', '.join(f'{k} {n(v)} units' for k, v in pairs)
        as_ = ', '.join(f'{WORD_AS[k]} {n(v)} একক' for k, v in pairs)
        return f'The bars read {en} with 1 unit = {n(data["unit"])} books', f'দণ্ডচিত্ৰত {as_}, 1 একক = {n(data["unit"])} কিতাপ'
    if kind == 'pie':
        parts = ', '.join(f'{k} {n(v)}%' for k, v in data['parts'].items())
        total = f' out of ₹{n(data["total"])}' if data['total'] else ''
        return f'The sectors are {parts}{total}', f'খণ্ডসমূহ: {parts}'
    if kind == 'table':
        en = ', '.join(f'{n(mk)} marks: {n(c)} students' for mk, c in zip(data['marks'], data['counts']))
        return f'The table reads {en}', f'তালিকাত {en}'
    if kind == 'income':
        en = ', '.join(f'{k}: income {n(i)}, expenditure {n(e)}' for k, i, e in data)
        return f'The table reads {en}', f'তালিকাত {en}'
    if kind == 'scale':
        return f'One unit stands for {n(data["unit"])} and the bar is {n(data["bars"])} units long', \
               f'1 একক = {n(data["unit"])}, দণ্ডটো {n(data["bars"])} একক ওখ'
    return f'The figures are {listing(data)}', f'মানসমূহ {listing(data)}'


def explain(stem, key):
    """(English, Assamese) working for this row, read off its own data set."""
    kind, data, question = C.parse(stem)
    q = question.strip()
    s_en, s_as = summary(kind, data)

    if kind == 'scale':
        value = data['unit'] * data['bars']
        return (f"{s_en}. Multiplying, {n(data['bars'])} × {n(data['unit'])} = {n(value)}, so the bar shows {key}.",
                f"{s_as}। গতিকে {n(data['bars'])} × {n(data['unit'])} = {n(value)}, অৰ্থাৎ {key}।")

    if kind == 'books':
        unit = data['unit']
        total = sum(v for _, v in data['values']) * unit
        if 'total books' in q:
            units = sum(v for _, v in data['values'])
            return (f"{s_en}. The bars add to {n(units)} units, and each unit is {n(unit)} books, so {n(units)} × "
                    f"{n(unit)} = {n(total)} books.",
                    f"{s_as}। দণ্ডবোৰৰ যোগফল {n(units)} একক, গতিকে {n(units)} × {n(unit)} = {n(total)} কিতাপ।")
        best = max(v for _, v in data['values'])
        month = [k for k, v in data['values'] if v == best][0]
        return (f"{s_en}. The tallest bar is {n(best)} units, which belongs to {C.FULL[month]}, so that month has the "
                f"maximum books.",
                f"{s_as}। আটাইতকৈ ওখ দণ্ড {n(best)} একক, যি {WORD_AS[C.FULL[month]]} মাহৰ।")

    if kind == 'pie':
        parts, total = data['parts'], data['total']
        t = C.m(r'central angle of the (\w+) sector', q)
        if t:
            pct = parts[t.group(1)]
            return (f"{s_en}. A full circle is 360°, so one per cent is 3.6° and {n(pct)}% is {n(pct)} × 3.6° = {key}.",
                    f"{s_as}। 1% = 3.6°, গতিকে {n(pct)}% = {n(pct)} × 3.6° = {key}।")
        if 'rent and education together' in q:
            pct = parts['rent'] + parts['education']
            return (f"{s_en}. Rent and education together are {n(parts['rent'])}% + {n(parts['education'])}% = {n(pct)}%, "
                    f"so {n(pct)} ÷ 100 × {n(total)} = {key}.",
                    f"{s_as}। ভাড়া আৰু শিক্ষা লগ হৈ {n(pct)}%, গতিকে {n(pct)} ÷ 100 × {n(total)} = {key}।")
        if 'loans and grants together' in q:
            pct = parts['loans'] + parts['grants']
            return (f"{s_en}. Loans and grants together are {n(parts['loans'])}% + {n(parts['grants'])}% = {n(pct)}%, so "
                    f"{n(pct)} ÷ 100 × {n(total)} = {key} crore.",
                    f"{s_as}। ঋণ আৰু অনুদান লগ হৈ {n(pct)}%, গতিকে {n(pct)} ÷ 100 × {n(total)} = {key} কোটি।")
        t = C.m(r'the amount spent on (\w+) is', q)
        if t:
            pct = parts[t.group(1)]
            return (f"{s_en}. {t.group(1).capitalize()} takes {n(pct)}% of the total, so {n(pct)} ÷ 100 × {n(total)} = {key}.",
                    f"{s_as}। {n(pct)}% লোৱা হয়, গতিকে {n(pct)} ÷ 100 × {n(total)} = {key}।")
        if 'amount saved is' in q:
            pct = parts['savings']
            return (f"{s_en}. Savings are {n(pct)}% of the income, so {n(pct)} ÷ 100 × {n(total)} = {key}.",
                    f"{s_as}। সঞ্চয় {n(pct)}%, গতিকে {n(pct)} ÷ 100 × {n(total)} = {key}।")
        t = C.m(r'amount from (\w+) is', q)
        if t:
            pct = parts[t.group(1)]
            return (f"{s_en}. {t.group(1).capitalize()} brings {n(pct)}% of the revenue, so {n(pct)} ÷ 100 × {n(total)} = "
                    f"{key} crore.", f"{s_as}। {n(pct)}% ৰ পৰা {n(pct)} ÷ 100 × {n(total)} = {key} কোটি।")
        t = C.m(r'the marks in (\w+) are', q)
        if t:
            pct = parts[t.group(1)]
            return (f"{s_en}. {t.group(1)} is {n(pct)}% of the total marks, so {n(pct)} ÷ 100 × {n(total)} = {key}.",
                    f"{s_as}। {t.group(1)} {n(pct)}%, গতিকে {n(pct)} ÷ 100 × {n(total)} = {key}।")
        t = C.m(r'combined percentage of (\w+) and (\w+) is', q)
        if t:
            return (f"{s_en}. Adding the two sectors, {n(parts[t.group(1)])}% + {n(parts[t.group(2)])}% = {key}.",
                    f"{s_as}। দুটা খণ্ড যোগ কৰিলে {n(parts[t.group(1)])}% + {n(parts[t.group(2)])}% = {key}।")
        t = C.m(r'total time spent on (\w+) and (\w+) is', q)
        if t:
            return (f"{s_en}. School and study together are {n(parts[t.group(1)])}% + {n(parts[t.group(2)])}% = {key} of "
                    f"the day.", f"{s_as}। দুটা খণ্ড যোগ কৰিলে {n(parts[t.group(1)])}% + {n(parts[t.group(2)])}% = {key}।")
        if 'hours spent sleeping are' in q:
            pct = parts['sleep']
            return (f"{s_en}. Sleep is {n(pct)}% of the 24-hour day, so {n(pct)} ÷ 100 × 24 = {key} hours.",
                    f"{s_as}। টোপনি {n(pct)}%, গতিকে {n(pct)} ÷ 100 × 24 = {key} ঘণ্টা।")
        if 'ratio of taxes to loans' in q:
            return (f"{s_en}. Taxes are {n(parts['taxes'])}% and loans {n(parts['loans'])}%, so the ratio is "
                    f"{n(parts['taxes'])} : {n(parts['loans'])} = {key}.",
                    f"{s_as}। {n(parts['taxes'])} : {n(parts['loans'])} = {key}।")
        if 'studying to that spent playing' in q:
            return (f"{s_en}. Study is {n(parts['study'])}% and play {n(parts['play'])}%, so the ratio is "
                    f"{n(parts['study'])} : {n(parts['play'])}, which reduces to {key}.",
                    f"{s_as}। {n(parts['study'])} : {n(parts['play'])} = {key}।")
        raise SystemExit(f'no pie working: {q}')

    if kind == 'table':
        marks, counts = data['marks'], data['counts']
        if 'total number of students' in q:
            return (f"{s_en}. Adding the four columns, {' + '.join(n(c) for c in counts)} = {key}.",
                    f"{s_as}। চাৰিটা স্তম্ভ যোগ কৰিলে {' + '.join(n(c) for c in counts)} = {key}।")
        if 'mean marks' in q:
            products = ' + '.join(f'{n(mk)} × {n(c)}' for mk, c in zip(marks, counts))
            total = sum(mk * c for mk, c in zip(marks, counts))
            return (f"{s_en}. The mean of a frequency table is the weighted total over the count: ({products}) ÷ "
                    f"{n(sum(counts))} = {n(total)} ÷ {n(sum(counts))} = {key}.",
                    f"{s_as}। ওজনযুক্ত মুঠ ({products}) ÷ {n(sum(counts))} = {key}।")
        if 'at least 60' in q:
            kept = [c for mk, c in zip(marks, counts) if mk >= 60]
            return (f"{s_en}. The columns at 60 marks and above hold {' + '.join(n(c) for c in kept)} = {key} students; "
                    f"the columns below 60 are left out.",
                    f"{s_as}। 60 আৰু তাতকৈ বেছি নম্বৰৰ স্তম্ভবোৰ {' + '.join(n(c) for c in kept)} = {key}।")
        raise SystemExit(f'no table working: {q}')

    if kind == 'income':
        (_, jan_income, jan_spend), (_, feb_income, feb_spend) = data
        if 'savings in January' in q:
            return (f"{s_en}. January's saving is income minus expenditure: {n(jan_income)} − {n(jan_spend)} = {key}.",
                    f"{s_as}। জানুৱাৰীৰ সঞ্চয় = {n(jan_income)} − {n(jan_spend)} = {key}।")
        if 'total savings over the two months' in q:
            return (f"{s_en}. January saves {n(jan_income - jan_spend)} and February {n(feb_income - feb_spend)}, so the "
                    f"two together save {key}.",
                    f"{s_as}। জানুৱাৰী {n(jan_income - jan_spend)} আৰু ফেব্ৰুৱাৰী {n(feb_income - feb_spend)}, গতিকে {key}।")
        if 'expenditure in January as a percentage' in q:
            return (f"{s_en}. January spends {n(jan_spend)} out of {n(jan_income)}, so the share is {n(jan_spend)} ÷ "
                    f"{n(jan_income)} × 100 = {key}.", f"{s_as}। {n(jan_spend)} ÷ {n(jan_income)} × 100 = {key}।")
        if 'savings as a percentage of the total income' in q:
            saved = (jan_income - jan_spend) + (feb_income - feb_spend)
            income = jan_income + feb_income
            return (f"{s_en}. Total savings are {n(saved)} out of a total income of {n(income)}, so {n(saved)} ÷ "
                    f"{n(income)} × 100 = {key}.", f"{s_as}। {n(saved)} ÷ {n(income)} × 100 = {key}।")
        if 'total income over the two months' in q:
            return (f"{s_en}. Adding the two incomes, {n(jan_income)} + {n(feb_income)} = {key}.",
                    f"{s_as}। {n(jan_income)} + {n(feb_income)} = {key}।")
        raise SystemExit(f'no income working: {q}')

    values = C.values_of(kind, data)
    total = sum(values)
    labels = [label for label, _ in data] if kind == 'labels' else []

    if 'new weekly total' in q:
        t = C.m(r'been (\d+) instead of (\d+)', q)
        return (f"{s_en}. Taking out the old Friday figure leaves {n(total - Fraction(t.group(2)))}, and adding the new one "
                f"gives {n(total - Fraction(t.group(2)))} + {n(Fraction(t.group(1)))} = {key}.",
                f"{s_as}। পুৰণি শুক্ৰবাৰ বাদ দিলে {n(total - Fraction(t.group(2)))} থাকে, নতুন যোগ কৰিলে {key}।")
    if 'short by' in q:
        target = C.m(r'average of (\d+)', q)
        want = Fraction(target.group(1)) * len(values)
        return (f"{s_en}. An average of {target.group(1)} over {len(values)} subjects needs {n(want)} marks, while the total "
                f"is {n(total)}, so the shortfall is {n(want)} − {n(total)} = {key}.",
                f"{s_as}। {target.group(1)} গড়ৰ বাবে {n(want)} নম্বৰ লাগে, মুঠ {n(total)}, গতিকে কম {key}।")
    if 'percentage increase in population from the first year to the second' in q:
        rise = values[1] - values[0]
        return (f"{s_en}. From the first year to the second the population rises by {n(rise)}, so the increase is {n(rise)} "
                f"÷ {n(values[0])} × 100 = {key}.", f"{s_as}। বৃদ্ধি {n(rise)} ÷ {n(values[0])} × 100 = {key}।")
    if 'percentage decrease from the third year to the fourth' in q:
        fall = values[2] - values[3]
        return (f"{s_en}. From the third year to the fourth the population falls by {n(fall)}, so the decrease is {n(fall)} "
                f"÷ {n(values[2])} × 100 = {key}.", f"{s_as}। হ্ৰাস {n(fall)} ÷ {n(values[2])} × 100 = {key}।")
    if 'combined production' in q:
        t = C.m(r'of (Q\d) and (Q\d)', q)
        a, b = C.lookup(data, t.group(1)), C.lookup(data, t.group(2))
        return (f"{s_en}. {t.group(1)} made {n(a)} and {t.group(2)} made {n(b)}, so together they made {n(a)} + {n(b)} = "
                f"{key}.", f"{s_as}। {t.group(1)} = {n(a)}, {t.group(2)} = {n(b)}, গতিকে {key}।")
    if 'percentage increase' in q:
        t = C.m(r'from (\d{4}) to (\d{4})', q)
        a, b = C.lookup(data, t.group(1)), C.lookup(data, t.group(2))
        return (f"{s_en}. From {t.group(1)} to {t.group(2)} production rises from {n(a)} to {n(b)}, a rise of {n(b - a)}, so "
                f"the increase is {n(b - a)} ÷ {n(a)} × 100 = {key}.",
                f"{s_as}। {t.group(1)} ৰ {n(a)} ৰ পৰা {t.group(2)} ৰ {n(b)} লৈ বৃদ্ধি {n(b - a)}, গতিকে {key}।")
    if 'highest temperature recorded' in q:
        return (f"{s_en}. Reading the line, the tallest point is {n(max(values))}, so the highest temperature is {key}.",
                f"{s_as}। আটাইতকৈ ওখ বিন্দু {n(max(values))}, গতিকে {key}।")
    if 'marks in the first three subjects' in q:
        head = sum(values[:3])
        return (f"{s_en}. The first three subjects give {n(head)} out of {n(total)}, so the share is {n(head)} ÷ {n(total)} "
                f"× 100 = {key}.", f"{s_as}। {n(head)} ÷ {n(total)} × 100 = {key}।")
    if 'exceed the lowest' in q or 'exceeds the lowest' in q or 'difference between the highest and the lowest' in q:
        return (f"{s_en}. The largest figure is {n(max(values))} and the smallest {n(min(values))}, so the gap is "
                f"{n(max(values))} − {n(min(values))} = {key}.",
                f"{s_as}। সৰ্বোচ্চ {n(max(values))} − সৰ্বনিম্ন {n(min(values))} = {key}।")
    if 'fall in temperature' in q:
        return (f"{s_en}. The third hour reads {n(values[2])} and the fifth {n(values[4])}, so the fall is {n(values[2])} − "
                f"{n(values[4])} = {key}.", f"{s_as}। তৃতীয় ঘণ্টা {n(values[2])}, পঞ্চম {n(values[4])}, গতিকে {key}।")
    if 'highest' in q and 'percentage' in q:
        return (f"{s_en}. The largest figure is {n(max(values))} out of a total of {n(total)}, so its share is "
                f"{n(max(values))} ÷ {n(total)} × 100 = {key}.",
                f"{s_as}। {n(max(values))} ÷ {n(total)} × 100 = {key}।")
    if re.search(r'(year|quarter|month|class) with the (highest|maximum)', q):
        best = max(values)
        if kind == 'labels':
            name = labels[values.index(best)]
            return (f"{s_en}. The largest figure is {n(best)}, and it belongs to {C.FULL.get(name, name)}, so that row has "
                    f"the maximum.", f"{s_as}। আটাইতকৈ বেছি {n(best)}, যি {WORD_AS.get(C.FULL.get(name, name), name)} ৰ।")
        return (f"{s_en}. The largest figure is {n(best)}, and it stands in {key}, so that is the year with the maximum.",
                f"{s_as}। আটাইতকৈ বেছি {n(best)}, যি {WORD_AS.get(key, key)} ত।")
    if 'ratio of' in q:
        t = C.m(r"ratio of (\w+)'s sales to (\w+)'s sales", q)
        if t:
            a, b = C.lookup(data, t.group(1)), C.lookup(data, t.group(2))
        else:
            t = C.m(r'ratio of the students in (\w+) to those in (\w+)', q)
            if t:
                a, b = C.lookup(data, t.group(1)), C.lookup(data, t.group(2))
            else:
                t = C.m(r'ratio of the production in (\d{4}) to that in (\d{4})', q)
                if not t:
                    raise SystemExit(f'no ratio working: {q}')
                a, b = C.lookup(data, t.group(1)), C.lookup(data, t.group(2))
        return (f"{s_en}. Dividing both figures by their common factor, {n(a)} : {n(b)} = {key}.",
                f"{s_as}। সাধাৰণ উৎপাদকেৰে ভাগ কৰিলে {n(a)} : {n(b)} = {key}।")
    t = C.m(r'(?:sales|production|students|the marks) in (\w+) as a percentage of the total', q)
    if t:
        value = C.lookup(data, t.group(1))
        return (f"{s_en}. That row holds {n(value)} out of a total of {n(total)}, so {n(value)} ÷ {n(total)} × 100 = {key}.",
                f"{s_as}। {n(value)} ÷ {n(total)} × 100 = {key}।")
    if 'total' in q.lower():
        return (f"{s_en}. Adding them all, {' + '.join(n(v) for v in values)} = {key}.",
                f"{s_as}। সকলো যোগ কৰিলে {' + '.join(n(v) for v in values)} = {key}।")
    if 'average' in q or 'mean' in q:
        return (f"{s_en}. Their total is {n(total)}, spread over {len(values)} figures, so the mean is {n(total)} ÷ "
                f"{len(values)} = {key}.", f"{s_as}। {n(total)} ÷ {len(values)} = {key}।")
    if 'median' in q:
        ordered = sorted(values)
        return (f"{s_en}. Sorted, the figures run {listing(ordered)}, so the middle one is {key}.",
                f"{s_as}। সজালে {listing(ordered)}, গতিকে মধ্যমা {key}।")
    raise SystemExit(f'no working for: {q}')


RULE_EN = ('Data interpretation asks one of a few fixed things of the same figures: the total (add them), the average (total '
           'divided by the count), the gap between the highest and the lowest, a share of the total (part ÷ total × 100), a '
           'ratio (divide both figures by their common factor), a central angle (per cent × 3.6°), or the reading of the '
           'tallest or smallest bar. Reading the wrong row, or dividing by the wrong total, is what the distractors do.')
RULE_AS = ('তথ্য-বিশ্লেষণত একেই মানসমূহৰ পৰা কেইটামান নিৰ্দিষ্ট কথা সোধা হয়: মুঠ (যোগ), গড় (মুঠ ÷ সংখ্যা), সৰ্বোচ্চ আৰু সৰ্বনিম্নৰ '
           'পাৰ্থক্য, মুঠৰ ভাগ (অংশ ÷ মুঠ × 100), অনুপাত (সাধাৰণ উৎপাদকেৰে ভাগ), কেন্দ্ৰীয় কোণ (শতাংশ × 3.6°), বা আটাইতকৈ ওখ বা '
           'চুটি দণ্ডৰ পাঠ। ভুল শাৰী পঢ়া বা ভুল মুঠৰে ভাগ কৰাটোৱেই বিভ্ৰান্তকাৰী বিকল্পবোৰে কৰে।')


def main():
    base = '/tmp/b1287.json' if os.path.exists('/tmp/b1287.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    row = qs[37]
    if row['options'][row['correct']]['en'] != '54.8':
        raise SystemExit('row 37: the keyed option is not where it was expected')
    row['options'][row['correct']]['en'] = '53.6'

    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = ' '.join(q['options'][q['correct']]['en'].split())
        kind, value = C.answer(stem)
        if kind == 'label':
            if value != key:
                raise SystemExit(f'row {i}: {value} does not match the key {key}')
        elif kind == 'ratio':
            a, b = value
            want = re.fullmatch(r'(\d+) : (\d+)', key)
            if not want or abs(float(Fraction(int(want.group(1)), int(want.group(2)))) - float(a / b)) > 0.005 * float(a / b):
                raise SystemExit(f'row {i}: {a} : {b} does not match the key {key}')
        else:
            want = C.option_value(key)
            if want is None or abs(float(want) - float(value)) > max(0.02, 0.0005 * abs(float(value))):
                raise SystemExit(f'row {i}: {value} does not match the key {key}')

        work_en, work_as = explain(stem, key)
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the figures above give {key}, and {o} comes from reading another row, "
                      f"another total or the wrong operation.")
            as_.append(f"'{o}' উত্তৰ নহয়, কাৰণ ওপৰৰ মানসমূহে {key} দিয়ে; {o} আন শাৰী, আন মুঠ বা ভুল ক্ৰিয়াৰ পৰা আহে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
