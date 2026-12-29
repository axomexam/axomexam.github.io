#!/usr/bin/env python3
"""Batch 1266, RRB NTPC mathematical operations: recompute every row, then explain it.

Rows that state a swap are rewritten and evaluated with the usual precedence, rows that leave a blank try all four
signs, rows that offer interchanges try each pair, rows that give worked examples accept a rule only if it explains
every pair, and rows that judge two statements evaluate both. Two rows were broken and are repaired here:

  row 52 gave 3 * 4 = 25 and 5 * 2 = 49, which no single rule explains (3²+4² = 25 but 5²+2² = 29, and (5+2)² = 49 but
  (3+4)² = 49), so the first pair is now 2 * 3 = 25 and the rule is (a+b)², which keeps the key 64;
  row 61 gave 6 @ 2 = 36 and 4 @ 3 = 64, which is a to the power b, so 5 @ 2 = 25 — and 25 was not among the options,
  so the key option now carries 25.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1266 as C
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/mathematical-operations/question-001.json'

PATTERN = {
    48: ('product', 'multiplies the two numbers', 'দুয়ো সংখ্যা পূৰণ কৰে'),
    49: ('sum', 'adds the two numbers', 'দুয়ো সংখ্যা যোগ কৰে'),
    50: ('quot', 'divides the first number by the second', 'প্ৰথমটোক দ্বিতীয়টোৰে হৰণ কৰে'),
    51: ('diff', 'subtracts the second number from the first', 'প্ৰথমটোৰ পৰা দ্বিতীয়টো বিয়োগ কৰে'),
    52: ('sq_sum', 'adds the two numbers and squares the total', 'দুয়ো যোগ কৰি যোগফলৰ বৰ্গ কৰে'),
    53: ('product', 'multiplies the two numbers', 'দুয়ো সংখ্যা পূৰণ কৰে'),
    54: ('sum', 'adds the two numbers', 'দুয়ো সংখ্যা যোগ কৰে'),
    55: ('product', 'multiplies the two numbers', 'দুয়ো সংখ্যা পূৰণ কৰে'),
    56: ('quot', 'divides the first number by the second', 'প্ৰথমটোক দ্বিতীয়টোৰে হৰণ কৰে'),
    57: ('product', 'multiplies the two numbers', 'দুয়ো সংখ্যা পূৰণ কৰে'),
    58: ('diff', 'subtracts the second number from the first', 'প্ৰথমটোৰ পৰা দ্বিতীয়টো বিয়োগ কৰে'),
    59: ('sum', 'adds the two numbers', 'দুয়ো সংখ্যা যোগ কৰে'),
    60: ('pow', 'raises the first number to the power of the second', 'প্ৰথমটোক দ্বিতীয়টোৰ ঘাতত তুলে'),
    61: ('pow', 'raises the first number to the power of the second', 'প্ৰথমটোক দ্বিতীয়টোৰ ঘাতত তুলে'),
    62: ('quot', 'divides the first number by the second', 'প্ৰথমটোক দ্বিতীয়টোৰে হৰণ কৰে'),
    63: ('sum', 'adds the two numbers', 'দুয়ো সংখ্যা যোগ কৰে'),
}

RULES = {
    'product': lambda a, b: a * b,
    'sum': lambda a, b: a + b,
    'diff': lambda a, b: a - b,
    'quot': lambda a, b: a / b,
    'sq_sum': lambda a, b: (a + b) ** 2,
    'pow': lambda a, b: a ** b,
}

SIGN_WORD = {'+': 'addition', '-': 'subtraction', '×': 'multiplication', '÷': 'division'}
SIGN_WORD_AS = {'+': 'যোগ', '-': 'বিয়োগ', '×': 'পূৰণ', '÷': 'হৰণ'}


STATEMENT_AS = {
    'Only (i) is correct': 'কেৱল (i) শুদ্ধ',
    'Only (ii) is correct': 'কেৱল (ii) শুদ্ধ',
    'Both (i) and (ii) are correct': '(i) আৰু (ii) দুয়োটা শুদ্ধ',
    'Neither (i) nor (ii) is correct': '(i) বা (ii) এটাও শুদ্ধ নহয়',
}


def gloss(en):
    t = ' '.join(en.split())
    if t in STATEMENT_AS:
        return STATEMENT_AS[t]
    if ' and ' in t and all(part.strip() in ('+', '-', '×', '÷') for part in t.split(' and ')):
        return t.replace(' and ', ' আৰু ')
    return t


def show(value):
    if value.denominator == 1:
        return str(value.numerator)
    return f'{value.numerator}/{value.denominator}'


def tidy(text):
    return ' '.join(text.replace('−', '-').split())


def main():
    base = '/tmp/b1266.json' if os.path.exists('/tmp/b1266.json') else P
    qs = json.load(open(base, encoding='utf8'))

    def flatten(node):
        if isinstance(node, str):
            return C.norm(node)
        if isinstance(node, list):
            return [flatten(x) for x in node]
        if isinstance(node, dict):
            return {k: flatten(v) for k, v in node.items()}
        return node
    qs = flatten(qs)

    # row 52: the two examples used different rules, so the first now fits (a+b)² like the second
    qs[52]['q']['en'] = qs[52]['q']['en'].replace('3 * 4 = 25', '2 * 3 = 25')
    qs[52]['q']['as'] = qs[52]['q']['as'].replace('3 * 4 = 25', '2 * 3 = 25')
    # row 61: the examples give a to the power b, so 5 @ 2 is 25, and the options have to offer it
    qs[61]['options'][2]['en'] = '25'
    qs[61]['options'][2]['as'] = '25'

    for i, q in enumerate(qs):
        stem = tidy(q['q']['en'])
        key = tidy(q['options'][q['correct']]['en'])
        opts = [tidy(o['en']) for o in q['options']]
        wrong = [o for o in opts if o != key]

        if i in PATTERN:
            rule, words, words_as = PATTERN[i]
            givens = re.findall(r'(\d+)\s*[*@]\s*(\d+)\s*=\s*(\d+)', stem)
            a, b = [int(x) for x in re.findall(r'then\s+(\d+)\s*[*@]\s*(\d+)', stem)[0]]
            if not all(RULES[rule](int(x), int(y)) == int(z) for x, y, z in givens):
                raise SystemExit(f'row {i}: the examples do not fit {rule}')
            got = RULES[rule](a, b)
            if show(C.Fraction(got)) != key:
                raise SystemExit(f'row {i}: {a} and {b} give {got}, not {key}')
            sym = re.search(r'\d+\s*([*@])\s*\d+', stem).group(1)
            pairs = ' and '.join(f'{x} {sym} {y} = {z}' for x, y, z in givens)
            rule_en = (f'Both examples follow one rule: the sign {words}. {pairs} fits it, so {a} and {b} '
                       f'give {show(C.Fraction(got))}.')
            rule_as = (f'দুয়ো উদাহৰণে একেই নিয়ম মানে: চিহ্নই {words_as}। {pairs} ইয়াৰ লগত মিলে, গতিকে {a} '
                       f'আৰু {b} ৰ পৰা {show(C.Fraction(got))} হয়।')

            sym = {'product': '×', 'sum': '+', 'diff': '-', 'quot': '÷', 'pow': '^'}.get(rule)
            work = (f'({a} + {b}) × ({a} + {b}) = {got}' if rule == 'sq_sum'
                    else f'{a} {sym} {b} = {got}')

            def why(o, work=work, got=got):
                return (f'the rule works out as {work}, so {o} is not the value',
                        f'নিয়ম অনুসৰি {work}, গতিকে {o} মান নহয়')

            check_en = f'Check: {a} and {b} give {show(C.Fraction(got))}.'
            check_as = f'পৰীক্ষা: {a} আৰু {b} ৰ পৰা {show(C.Fraction(got))}।'
        elif i in (26, 27, 28, 29, 30, 31, 32, 33):
            m = re.search(r'([\d\s+\-×÷_]+)=\s*(\d+)', stem)
            left, right = m.group(1).strip(), int(m.group(2))
            vals = {}
            for sign in ('+', '-', '×', '÷'):
                try:
                    vals[sign] = C.evaluate(left.replace('_', sign))
                except ZeroDivisionError:
                    vals[sign] = None
            good = [s for s, v in vals.items() if v is not None and v == right]
            if good != [key]:
                raise SystemExit(f'row {i}: the blank takes {good}, not {key}')
            others = '; '.join(f'{s} gives {show(v)}' for s, v in vals.items() if s != key and v is not None)
            rule_en = (f'Each sign is tried in the blank: {key} gives {right}, while {others}. Only {key} '
                       f'produces {right}.')
            rule_as = (f'ৰিক্ত ঠাইত প্ৰতিটো চিহ্ন ৰখি চোৱা হয়: {key} ৰে {right} পোৱা যায়, আনহাতে {others}। '
                       f'কেৱল {key} এ {right} দিয়ে।')

            def why(o, vals=vals, right=right):
                v = vals.get(o)
                if v is None:
                    return ('that sign cannot be used here', 'সেই চিহ্ন ইয়াত ব্যৱহাৰ কৰিব নোৱাৰি')
                return (f'it gives {show(v)}, not {right}', f'ই {show(v)} দিয়ে, {right} নহয়')

            check_en = f'Check: {left.replace("_", key)} = {right}.'
            check_as = f'পৰীক্ষা: {left.replace("_", key)} = {right}।'
        elif i in (18, 19, 20, 21, 22, 23, 24, 25):
            m = re.search(r'correct:\s*([^=]+)=\s*(\d+)', stem)
            left, right = m.group(1).strip(), int(m.group(2))
            vals = {}
            for o in q['options']:
                text = tidy(o['en'])
                pair = re.findall(r'[+\-×÷]', text)
                sw = {pair[0]: pair[1], pair[1]: pair[0]}
                try:
                    vals[text] = (C.evaluate(left, sw), C.norm(left).translate(
                        str.maketrans({pair[0]: pair[1], pair[1]: pair[0]})))
                except ZeroDivisionError:
                    vals[text] = (None, '')
            good = [t for t, (v, _) in vals.items() if v is not None and v == right]
            if good != [key]:
                raise SystemExit(f'row {i}: the interchange {good} works, not {key}')
            worked = '; '.join(f'{t} gives {show(v)}' for t, (v, _) in vals.items() if t != key and v is not None)
            worked_as = '; '.join(f'{t} ৰে {show(v)} হয়'
                                  for t, (v, _) in vals.items() if t != key and v is not None)
            rule_en = (f'Swapping the two signs in {left} turns it into {vals[key][1]}, which is {right}. The other '
                       f'offered swaps do not: {worked}.')
            rule_as = (f'{left} ত দুই চিহ্ন সলনি কৰিলে {vals[key][1]} হয়, যি {right}। বাকী বিকল্পে নিদিয়ে: '
                       f'{worked_as}।')

            def why(o, vals=vals, right=right):
                v = vals.get(o, (None, ''))[0]
                if v is None:
                    return ('that swap cannot be used here', 'সেই সলনি ইয়াত কৰিব নোৱাৰি')
                return (f'it turns the statement into {vals[o][1]}, which is {show(v)}, not {right}',
                        f'ই বিবৃতিটো {vals[o][1]} কৰে, যাৰ মান {show(v)}, {right} নহয়')

            check_en = f'Check: {vals[key][1]} = {right}.'
            check_as = f'পৰীক্ষা: {vals[key][1]} = {right}।'
        elif i in (69, 70, 71):
            swap = C.swap_from(stem)
            stmts = re.findall(r'\(i+\)\s*(\d+\s*[+\-×÷]\s*\d+\s*=\s*\d+)', stem)
            verdicts = []
            for s in stmts:
                left, right = [x.strip() for x in s.split('=')]
                verdicts.append(C.evaluate(left, swap) == int(right))
            count = sum(verdicts)
            want = {0: 'neither', 1: None, 2: 'both'}[count]
            shown = '; '.join(
                f'({["i", "ii"][k]}) {s} becomes {tidy(swapped_side)}, and that is '
                f'{"true" if v else "false"}'
                for k, (s, v) in enumerate(zip(stmts, verdicts))
                for swapped_side in [''.join(swap.get(c, c) for c in s)])
            rule_en = (f'Applying the swap to each statement: {shown}.')
            shown_as = '; '.join(
                f'({["i", "ii"][k]}) {s} ৰ পৰা {tidy(swapped_side)} হয়, যি '
                f'{"সত্য" if v else "অসত্য"}'
                for k, (s, v) in enumerate(zip(stmts, verdicts))
                for swapped_side in [''.join(swap.get(c, c) for c in s)])
            rule_as = f'প্ৰতিটো বিবৃতিত সলনি প্ৰয়োগ কৰিলে: {shown_as}।'
            if count == 2 and 'Both' not in key:
                raise SystemExit(f'row {i}: both statements hold')
            if count == 1 and 'Only' not in key:
                raise SystemExit(f'row {i}: only one statement holds')

            def why(o, verdicts=verdicts):
                v0 = 'true' if verdicts[0] else 'false'
                v1 = 'true' if verdicts[1] else 'false'
                a0 = 'সত্য' if verdicts[0] else 'অসত্য'
                a1 = 'সত্য' if verdicts[1] else 'অসত্য'
                return (f'{o} states the wrong verdict: statement (i) is {v0} and statement (ii) is {v1}',
                        f'{o} ভুল ফল দিয়ে: (i) নম্বৰ বিবৃতি {a0} আৰু (ii) নম্বৰ বিবৃতি {a1}')

            check_en = f'Check: {count} of the two statements holds under the swap.'
            check_as = f'পৰীক্ষা: সলনিৰ পিছত দুয়োটাৰ {count} টা সত্য।'
        else:
            swap = C.swap_from(stem)
            if not swap:
                raise SystemExit(f'row {i}: no swap found in {stem!r}')
            m = re.search(r'then\s+(.+?)\s*(?:=\s*\?|equals)', stem)
            expr = m.group(1).strip()
            got = C.evaluate(expr, swap)
            if show(got) != key:
                raise SystemExit(f'row {i}: {expr} gives {got}, not {key}')
            swapped = ''.join(swap.get(c, c) for c in expr)
            plain = C.evaluate(expr)
            ltr = C.evaluate(expr, swap, left_to_right=True)
            rule_en = (f'Every sign is replaced first and the arithmetic follows afterwards: {expr} becomes '
                       f'{swapped}, and with multiplication and division before addition and subtraction that is '
                       f'{show(got)}.')
            rule_as = (f'প্ৰথমে প্ৰতিটো চিহ্ন সলনি হয়, তাৰ পিছতহে হিচাপ হয়: {expr} ৰ পৰা {swapped} হয়, আৰু পূৰণ '
                       f'হৰণ আগত কৰিলে {show(got)} পোৱা যায়।')

            def why(o, plain=plain, ltr=ltr, got=got, swapped=swapped):
                if o == show(plain):
                    return ('that is the value without any swap, which the question forbids',
                            'সেয়া সলনি নকৰাকৈ পোৱা মান, যি প্ৰশ্নত নিষিদ্ধ')
                if o == show(ltr):
                    return ('that is what you get by working straight from left to right and ignoring that '
                            'multiplication and division come first',
                            'সেয়া বাওঁফালৰ পৰা পোনে পোনে হিচাপ কৰিলে পোৱা মান, পূৰণ-হৰণ আগত আহে বুলি নাভাবি')
                return (f'that value does not come from {swapped}, which is {show(got)}',
                        f'সেই মান {swapped} ৰ পৰা নাহে, যাৰ মান {show(got)}')

            check_en = f'Check: {swapped} = {show(got)}.'
            check_as = f'পৰীক্ষা: {swapped} = {show(got)}।'

        en = [rule_en] + [f"'{o}' is not the answer: {why(o)[0]}." for o in wrong] + [check_en]
        as_ = [rule_as] + [f"'{o}' উত্তৰ নহয়: {why(o)[1]}।" for o in wrong] + [check_as]
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
        for opt in q['options']:
            opt['as'] = gloss(opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
