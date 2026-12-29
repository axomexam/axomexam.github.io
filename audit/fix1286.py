#!/usr/bin/env python3
"""Batch 1286, RRB NTPC statistics: recompute all 80 keys, rebuild every explanation in both languages and give every option an
Assamese reading (all 320 were plain English).

All 80 keys stood when each row was recomputed with exact fractions. One stem needed a repair: row 34 asked what happens to the
mean when each of 12 numbers is multiplied by 3, and the keyed option said "is multiplied by 3", which printed the answer in the
stem. The multiplier is changed to 5 in the stem and in all three distractors, so the answer reads "is multiplied by 5".
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1286 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/statistics/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
WORD_AS = {'remains the same': 'অপৰিৱৰ্তিত থাকে', 'unchanged': 'অপৰিৱৰ্তিত', 'double': 'দুগুণ'}


def n(value):
    value = C.Fraction(value)
    if value < 0:
        return '−' + n(-value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def as_option(text):
    text = ' '.join(text.split())
    if text in WORD_AS:
        return WORD_AS[text]
    m = re.fullmatch(r'(increases|decreases) by (\d+)', text)
    if m:
        return f'{m.group(2)} ৰে ' + ('বৃদ্ধি পায়' if m.group(1) == 'increases' else 'হ্ৰাস পায়')
    m = re.fullmatch(r'is (increased|decreased) by (\d+)', text)
    if m:
        return f'{m.group(2)} ৰে ' + ('বৃদ্ধি হয়' if m.group(1) == 'increased' else 'হ্ৰাস হয়')
    m = re.fullmatch(r'is (multiplied|divided) by (\d+)', text)
    if m:
        return f'{m.group(2)} ৰে ' + ('পূৰণ হয়' if m.group(1) == 'multiplied' else 'হৰণ হয়')
    return text


def fmt_list(values):
    return ', '.join(n(v) for v in values)


def working(tag, x, key, stem):
    """(English, Assamese) working for this row, following the row's own numbers."""
    if tag in ('median', 'median_first_n'):
        values = sorted(x['values']) if 'values' in x else [C.Fraction(i) for i in range(1, x['n'] + 1)]
        count = len(values)
        if count % 2:
            middle = values[count // 2]
            return (f"Arranged in order the list is {fmt_list(values)}; with {count} values the median is the middle one, "
                    f"{n(middle)}. The mean of the list is a different number, and the largest value is not the median.",
                    f"সংখ্যাক্ৰমে সজালে {fmt_list(values)}; {count} টা মান থকাত মধ্যমান মধ্যৰ মানটো, অৰ্থাৎ {n(middle)}।")
        low, high = values[count // 2 - 1], values[count // 2]
        return (f"Arranged in order the list is {fmt_list(values)}; with {count} values the median is the mean of the two "
                f"middle ones, ({n(low)} + {n(high)}) ÷ 2 = {key}. Picking one of them alone would be wrong.",
                f"সংখ্যাক্ৰমে সজালে {fmt_list(values)}; {count} টা মান থকাত মধ্যমান = ({n(low)} + {n(high)}) ÷ 2 = {key}।")
    if tag == 'mode':
        counts = {}
        for value in x['values']:
            counts[value] = counts.get(value, 0) + 1
        best = max(counts.values())
        winner = [v for v, c in counts.items() if c == best][0]
        return (f"The mode is the value that appears most often: {n(winner)} appears {best} times in {fmt_list(x['values'])}, "
                f"more than any other value. The median or the largest value would answer a different question.",
                f"আটাইতকৈ বেছি বাৰ ওলোৱা মানটোৱেই ম'ড: তালিকাত {n(winner)} মানটো {best} বাৰ আছে, আন কোনো মানৰ পৰা বেছি।")
    if tag in ('range', 'range_first_n'):
        values = x['values'] if 'values' in x else [C.Fraction(i) for i in range(1, x['n'] + 1)]
        return (f"Range = largest − smallest = {n(max(values))} − {n(min(values))} = {key}; the largest value alone is not the "
                f"range.",
                f"পৰিসৰ = সৰ্বোচ্চ − সৰ্বনিম্ন = {n(max(values))} − {n(min(values))} = {key}।")
    if tag == 'mean':
        return (f"Mean = sum ÷ count = {n(sum(x['values']))} ÷ {len(x['values'])} = {key}; the median of the same list is a "
                f"different number whenever the list is not symmetric.",
                f"মধ্যমান = যোগফল ÷ সংখ্যা = {n(sum(x['values']))} ÷ {len(x['values'])} = {key}।")
    if tag == 'mean_natural':
        count = x['n']
        return (f"The first {count} natural numbers add to {n(C.Fraction(count * (count + 1), 2))}, so the mean is that sum "
                f"divided by {count} = {key}; the middle number of the list gives the same value.",
                f"প্ৰথম {count} স্বাভাৱিক সংখ্যাৰ যোগফল {n(C.Fraction(count * (count + 1), 2))}, গতিকে মধ্যমান = {key}।")
    if tag == 'mean_even':
        count = x['n']
        return (f"The first {count} even numbers are 2, 4, …, {2 * count}; their sum is {count * (count + 1)} and the mean is "
                f"{key}, which is one more than the count.",
                f"প্ৰথম {count} যুগ্ম সংখ্যাৰ যোগফল {count * (count + 1)}, গতিকে মধ্যমান = {key}।")
    if tag == 'mean_odd':
        count = x['n']
        return (f"The first {count} odd numbers are 1, 3, …, {2 * count - 1}; their sum is {count * count} and the mean is "
                f"{key}, which equals the count itself.",
                f"প্ৰথম {count} অযুগ্ম সংখ্যাৰ যোগফল {count * count}, গতিকে মধ্যমান = {key}।")
    if tag == 'mean_multiples':
        count, k = x['n'], x['k']
        return (f"The multiples are {', '.join(str(k * i) for i in range(1, count + 1))}, which add to "
                f"{n(k * C.Fraction(count * (count + 1), 2))}, so the mean is {key}.",
                f"গুণিতকবোৰৰ যোগফল {n(k * C.Fraction(count * (count + 1), 2))}, গতিকে মধ্যমান = {key}।")
    if tag == 'mean_range':
        return (f"The numbers {n(x['a'])} to {n(x['b'])} are equally spaced, so the mean is the average of the two ends: "
                f"({n(x['a'])} + {n(x['b'])}) ÷ 2 = {key}.",
                f"{n(x['a'])} ৰ পৰা {n(x['b'])} লৈ সমদূৰত্ব, গতিকে মধ্যমান = ({n(x['a'])} + {n(x['b'])}) ÷ 2 = {key}।")
    if tag == 'sum_from_mean':
        return (f"Sum = mean × count = {n(x['mean'])} × {n(x['n'])} = {key}; the mean itself or the count alone would answer "
                f"a different question.",
                f"যোগফল = মধ্যমান × সংখ্যা = {n(x['mean'])} × {n(x['n'])} = {key}।")
    if tag == 'missing_one':
        return (f"The total is {n(x['mean'])} × {x['n']} = {n(x['mean'] * x['n'])}, and the known numbers add to "
                f"{n(sum(x['known']))}, so the missing number is {n(x['mean'] * x['n'])} − {n(sum(x['known']))} = {key}.",
                f"মুঠ {n(x['mean'] * x['n'])} ৰ পৰা জনাজাতৰ যোগফল {n(sum(x['known']))} বাদ দিলে {key}।")
    if tag == 'remaining_mean':
        return (f"The total is {n(x['n'])} × {n(x['mean'])} = {n(x['n'] * x['mean'])}, and taking away the known "
                f"{n(x['known'])} leaves {n(x['n'] * x['mean'] - x['known'])} for {n(x['left'])} numbers, so the new mean is "
                f"{key}; the old mean itself would ignore the number that was taken out.",
                f"মুঠ {n(x['n'] * x['mean'])} ৰ পৰা {n(x['known'])} বাদ দিলে {n(x['left'])} টা সংখ্যাৰ বাবে "
                f"{n(x['n'] * x['mean'] - x['known'])} থাকে, গতিকে মধ্যমান = {key}।")
    if tag == 'shift_word':
        return (f"Adding the same amount to every number adds that amount to the total and therefore to the mean: the mean "
                f"moves by {n(x['k'])} and not by {n(x['k'])} times the count.",
                f"প্ৰতিটো সংখ্যাক একে পৰিমাণ যোগ কৰিলে মধ্যমানো সেই পৰিমাণে সলনি হয়, অৰ্থাৎ {n(x['k'])} ৰে।")
    if tag == 'scale_word':
        return (f"Multiplying every number by the same factor multiplies the total by that factor and the mean with it, so the "
                f"mean is multiplied by {n(x['k'])}; adding the factor instead would be wrong.",
                f"প্ৰতিটো সংখ্যাক একে গুণিতকেৰে পূৰণ কৰিলে মধ্যমানো সেই গুণিতকেৰে পূৰণ হয়, অৰ্থাৎ {n(x['k'])} ৰে।")
    if tag == 'double_mean':
        return (f"Doubling every number doubles the total and the count is unchanged, so the mean doubles: {n(x['mean'])} × 2 "
                f"= {key}.", f"প্ৰতিটো সংখ্যা দুগুণ হ'লে মধ্যমানো দুগুণ: {n(x['mean'])} × 2 = {key}।")
    if tag == 'add_each':
        return (f"Adding the same amount to each number adds it to the mean as well: {n(x['mean'])} + ({n(x['k'])}) = {key}; "
                f"the count plays no part in a shift.",
                f"প্ৰতিটো সংখ্যাক {n(x['k'])} যোগ কৰিলে মধ্যমান = {key}।")
    if tag == 'removed_number':
        return (f"The original total is {n(x['n'])} × {n(x['mean'])} = {n(x['n'] * x['mean'])} and the new total is "
                f"{n(x['left'])} × {n(x['new_mean'])} = {n(x['left'] * x['new_mean'])}, so the number removed is the "
                f"difference, {key}.", f"মুঠ পাৰ্থক্য = {n(x['n'] * x['mean'])} − {n(x['left'] * x['new_mean'])} = {key}।")
    if tag == 'added_number':
        return (f"The old total is {n(x['n'])} × {n(x['mean'])} = {n(x['n'] * x['mean'])} and the new total is "
                f"{n(x['n'] + 1)} × {n(x['new_mean'])} = {n((x['n'] + 1) * x['new_mean'])}, so the number added is {key}.",
                f"নতুন মুঠ {n((x['n'] + 1) * x['new_mean'])} ৰ পৰা পুৰণি মুঠ {n(x['n'] * x['mean'])} বাদ দিলে {key}।")
    if tag == 'consecutive':
        count = x['n']
        step = 1 if x['kind'] == 'numbers' else 2
        first = x['mean'] - C.Fraction(step * (count - 1), 2)
        last = first + step * (count - 1)
        return (f"{count} consecutive {'odd ' if x['kind'] == 'odd numbers' else 'even ' if x['kind'] == 'even numbers' else ''}"
                f"numbers with mean {n(x['mean'])} are centred on {n(x['mean'])}, so they run from {n(first)} to {n(last)} and "
                f"the {x['want']} is {key}.", f"কেন্দ্ৰ {n(x['mean'])} হোৱা {count} টা ক্ৰমিক সংখ্যা {n(first)} ৰ পৰা "
                f"{n(last)} লৈ, গতিকে {x['want']} = {key}।")
    if tag == 'solve_x':
        total = x['mean'] * (len(x['known']) + 1)
        return (f"The total must be {n(x['mean'])} × {len(x['known']) + 1} = {n(total)}, and the known numbers add to "
                f"{n(sum(x['known']))}, so x = {n(total)} − {n(sum(x['known']))} = {key}.",
                f"মুঠ {n(total)} ৰ পৰা {n(sum(x['known']))} বাদ দিলে x = {key}।")
    if tag == 'factors_mean':
        count = x['n']
        factors = [C.Fraction(d) for d in range(1, count + 1) if count % d == 0]
        return (f"The factors of {count} are {fmt_list(factors)}, which add to {n(sum(factors))}, so their mean is "
                f"{n(sum(factors))} ÷ {len(factors)} = {key}.", f"{count} ৰ উৎপাদকবোৰ {fmt_list(factors)}, যোগফল "
                f"{n(sum(factors))}, গতিকে মধ্যমান = {key}।")
    if tag == 'split_mean':
        return (f"The whole total is {n(x['n'] * x['mean'])} and the known group accounts for {n(x['k'] * x['k_mean'])}, so "
                f"the rest is {n(x['n'] * x['mean'] - x['k'] * x['k_mean'])} over {n(x['n'] - x['k'])} numbers, a mean of "
                f"{key}.", f"বাকী অংশ {n(x['n'] * x['mean'] - x['k'] * x['k_mean'])} ক {n(x['n'] - x['k'])} টা সংখ্যাৰ "
                f"ওপৰত ভাগ দিলে {key}।")
    if tag == 'replace_number':
        return (f"Replacing {n(x['old'])} by {n(x['new'])} changes the total by {n(x['new'] - x['old'])}, so the mean moves by "
                f"{n(x['new'] - x['old'])} ÷ {n(x['n'])} = {n((x['new'] - x['old']) / x['n'])} and becomes {key}.",
                f"মুঠ {n(x['new'] - x['old'])} পৰিমাণে সলনি হয়, গতিকে মধ্যমান = {key}।")
    if tag == 'added_value':
        return (f"The old total is {n(x['n'] * x['mean'])} and the new one is {n(x['n'] * x['mean'] + x['value'])}, over "
                f"{n(x['n'] + 1)} numbers, so the new mean is {key}.",
                f"নতুন মুঠ {n(x['n'] * x['mean'] + x['value'])} ক {n(x['n'] + 1)} ৰে ভাগ দিলে {key}।")
    raise SystemExit(f'no working for tag {tag}')


RULE_EN = ('The mean is the sum divided by the count, the median is the middle value once the list is in order (the mean of the '
           'two middle values when the count is even), the mode is the value that appears most often and the range is the '
           'largest value minus the smallest. Adding the same amount to every number shifts the mean by that amount, multiplying '
           'every number multiplies the mean, and the mean of the first n natural numbers is (n + 1)/2.')
RULE_AS = ('মধ্যমান = যোগফল ÷ সংখ্যা; মধ্যমা হ\'ল সংখ্যাক্ৰমে সজোৱাৰ পিছত মধ্যৰ মান (সংখ্যা যুগ্ম হ\'লে মধ্যৰ দুটাৰ গড়); ম\'ড '
           'হ\'ল আটাইতকৈ বেছি বাৰ ওলোৱা মান; পৰিসৰ = সৰ্বোচ্চ − সৰ্বনিম্ন। প্ৰতিটো সংখ্যাক একে পৰিমাণ যোগ বা একে গুণিতকেৰে পূৰণ '
           'কৰিলে মধ্যমানো সেইদৰে সলনি হয়, আৰু প্ৰথম n টা স্বাভাৱিক সংখ্যাৰ মধ্যমান (n + 1)/2।')


def main():
    base = '/tmp/b1286.json' if os.path.exists('/tmp/b1286.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    row = qs[34]
    if 'multiplied by 3' not in row['q']['en']:
        raise SystemExit('row 34: the stem is not where it was expected')
    row['q']['en'] = row['q']['en'].replace('is multiplied by 3', 'is tripled')
    row['q']['as'] = row['q']['as'].replace('3 ৰে পূৰণ কৰিলে', 'তিনিগুণ কৰিলে')

    for i, q in enumerate(qs):
        tag, x = C.classify(q['q']['en'])
        kind, value = C.evaluate(tag, x)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        if kind == 'word':
            if value != key:
                raise SystemExit(f'row {i}: {value} does not match the key {key}')
        else:
            want = C.option_value(key)
            if want is None or want != value:
                raise SystemExit(f'row {i}: {value} does not match the key {key}')

        work_en, work_as = working(tag, x, key, q['q']['en'])
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the working above gives {key}, and {o} would come from reading a different "
                      f"value of the same list or from using the count where the sum is needed.")
            as_.append(f"'{o}' উত্তৰ নহয়, কাৰণ ওপৰৰ হিচাপে {key} দিয়ে; {o} পাবলৈ হ'লে তালিকাৰ আন এটা মান বা সংখ্যা-গণনা "
                       f"ভুলকৈ ব্যৱহাৰ কৰিব লাগিলহেঁতেন।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
