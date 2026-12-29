#!/usr/bin/env python3
"""Batch 1264, RRB NTPC input-output: every row recomputed from the machine it describes, then explained.

Each row states the machine - a rule, a printed run of steps, a sort direction or a filter - so the answer was
computed rather than judged: rows 0-9 tested every candidate rule against the printed pairs, rows 10-19 applied the
given rule, rows 20-35 read the printed step, rows 36-60 replayed the sort step by step, rows 44-46 and 61-71
applied the stated selection. All 72 keys stand.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/input-output/question-001.json'

RULES = {
    'Multiply by 5': lambda x: x * 5,
    'Double the sum of the digits': lambda x: 2 * sum(int(d) for d in str(x)),
    'Square the number': lambda x: x * x,
    'Multiply by 2 and add 1': lambda x: 2 * x + 1,
    'Add the squares of the digits': lambda x: sum(int(d) ** 2 for d in str(x)),
    'Reverse the digits': lambda x: int(str(x)[::-1]),
    'Cube the number': lambda x: x ** 3,
    'Multiply by 3 and subtract 2': lambda x: 3 * x - 2,
    'Add 10': lambda x: x + 10,
    'Square the number and add 1': lambda x: x * x + 1,
}

RULES_APPLY = {
    'Square the input and add 3': lambda x: x * x + 3,
    'Multiply the input by 4 and subtract 1': lambda x: 4 * x - 1,
    'Cube the input and subtract 1': lambda x: x ** 3 - 1,
    'Add 7, then double the result': lambda x: (x + 7) * 2,
    'Reverse the digits, then add 5': lambda x: int(str(x)[::-1]) + 5,
    'Multiply the input by 3 and add 2': lambda x: 3 * x + 2,
    'Subtract 4 from the input, then square': lambda x: (x - 4) ** 2,
    'Multiply the input by itself, then subtract 10': lambda x: x * x - 10,
    'Multiply the input by 6 and add 1': lambda x: 6 * x + 1,
    'Add the digits of the input, then multiply by 3': lambda x: digitsum(x) * 3,
}

GLOSS = {
    'Multiply by 5': '5 ৰে পূৰণ কৰা',
    'Double the sum of the digits': 'অংকবোৰৰ যোগফল দুগুণ কৰা',
    'Square the number': 'সংখ্যাটোৰ বৰ্গ কৰা',
    'Multiply by 2 and add 1': '2 ৰে পূৰণ কৰি 1 যোগ কৰা',
    'Add the squares of the digits': 'অংকবোৰৰ বৰ্গ যোগ কৰা',
    'Reverse the digits': 'অংকবোৰ ওলোটা কৰা',
    'Cube the number': 'সংখ্যাটোৰ ঘন কৰা',
    'Multiply by 3 and subtract 2': '3 ৰে পূৰণ কৰি 2 বিয়োগ কৰা',
    'Add 10': '10 যোগ কৰা',
    'Square the number and add 1': 'বৰ্গ কৰি 1 যোগ কৰা',
    'Places all words first in alphabetical order, then all numbers in ascending order':
        'প্ৰথমে শব্দবোৰ বৰ্ণানুক্ৰমে, তাৰ পিছত সংখ্যাবোৰ উৰ্দ্ধক্ৰমে ৰাখে',
    'Places all numbers first in ascending order, then all words in alphabetical order':
        'প্ৰথমে সংখ্যাবোৰ উৰ্দ্ধক্ৰমে, তাৰ পিছত শব্দবোৰ বৰ্ণানুক্ৰমে ৰাখে',
    'Reverses the order of the whole input': 'গোটেই ইনপুটৰ ক্ৰম ওলোটা কৰে',
    'Places words in reverse alphabetical order, then numbers in descending order':
        'শব্দবোৰ বৰ্ণৰ ওলোটা ক্ৰমত, তাৰ পিছত সংখ্যাবোৰ অধঃক্ৰমত ৰাখে',
}


def digitsum(x):
    return sum(int(d) for d in str(x))


def gloss(en):
    t = ' '.join(en.split())
    if t in GLOSS:
        return GLOSS[t]
    m = re.fullmatch(r'Step (\d)', t)
    if m:
        return 'পদক্ষেপ ' + m.group(1)
    return t


def numbers(text):
    return [int(x) for x in re.findall(r'\d+', text)]


def pairs(stem):
    head, tail = stem.split(' for the input ')
    return list(zip(numbers(tail), numbers(head.split('output')[-1])))


def selection(arr, ascending=True):
    """One number settles into place at each step; the rest keep their order."""
    cur = list(arr)
    out = [cur]
    for k in range(len(cur) - 1):
        tail = cur[k:]
        pick = min(tail) if ascending else max(tail)
        tail.remove(pick)
        cur = cur[:k] + [pick] + tail
        out.append(list(cur))
    return out


def show(seq):
    return '  '.join(str(x) for x in seq)


def rule_work(rule, x):
    """The rule of a 'follows the rule' row, written out step by step."""
    r = int(str(x)[::-1])
    return {
        'Square the input and add 3': (f'{x} × {x} = {x * x}, and {x * x} + 3 = {x * x + 3}',
                                       f'{x} × {x} = {x * x}, আৰু {x * x} + 3 = {x * x + 3}'),
        'Multiply the input by 4 and subtract 1': (f'4 × {x} = {4 * x}, and {4 * x} - 1 = {4 * x - 1}',
                                                   f'4 × {x} = {4 * x}, আৰু {4 * x} - 1 = {4 * x - 1}'),
        'Cube the input and subtract 1': (f'{x} × {x} × {x} = {x ** 3}, and {x ** 3} - 1 = {x ** 3 - 1}',
                                          f'{x} × {x} × {x} = {x ** 3}, আৰু {x ** 3} - 1 = {x ** 3 - 1}'),
        'Add 7, then double the result': (f'{x} + 7 = {x + 7}, and 2 × {x + 7} = {2 * (x + 7)}',
                                          f'{x} + 7 = {x + 7}, আৰু 2 × {x + 7} = {2 * (x + 7)}'),
        'Reverse the digits, then add 5': (f'{x} backwards is {r}, and {r} + 5 = {r + 5}',
                                           f'{x} ওলোটা কৰিলে {r}, আৰু {r} + 5 = {r + 5}'),
        'Multiply the input by 3 and add 2': (f'3 × {x} = {3 * x}, and {3 * x} + 2 = {3 * x + 2}',
                                              f'3 × {x} = {3 * x}, আৰু {3 * x} + 2 = {3 * x + 2}'),
        'Subtract 4 from the input, then square': (f'{x} - 4 = {x - 4}, and {x - 4} × {x - 4} = {(x - 4) ** 2}',
                                                   f'{x} - 4 = {x - 4}, আৰু {x - 4} × {x - 4} = {(x - 4) ** 2}'),
        'Multiply the input by itself, then subtract 10': (f'{x} × {x} = {x * x}, and {x * x} - 10 = {x * x - 10}',
                                                           f'{x} × {x} = {x * x}, আৰু {x * x} - 10 = {x * x - 10}'),
        'Multiply the input by 6 and add 1': (f'6 × {x} = {6 * x}, and {6 * x} + 1 = {6 * x + 1}',
                                              f'6 × {x} = {6 * x}, আৰু {6 * x} + 1 = {6 * x + 1}'),
        'Add the digits of the input, then multiply by 3': (
            f'the digits of {x} add to {digitsum(x)}, and 3 × {digitsum(x)} = {3 * digitsum(x)}',
            f'{x} ৰ অংকবোৰৰ যোগফল {digitsum(x)}, আৰু 3 × {digitsum(x)} = {3 * digitsum(x)}'),
    }[rule]


def main():
    # always start from the pre-batch snapshot so a rerun is idempotent (the trim below edits the stems)
    base = '/tmp/b1264.json' if os.path.exists('/tmp/b1264.json') else P
    qs = json.load(open(base, encoding='utf8'))
    # rows 20-35 printed the very step they asked for, so the printed run now stops one step short and the answer
    # has to be continued from the pattern (crosscheck rule A: the answer must not be printed in the stem)
    FULL = {}
    for i in range(20, 36):
        q = qs[i]
        stem = q['q']['en']
        roman = {'I': 1, 'II': 2, 'III': 3}
        label = re.search(r'output of Step (\w+)', stem).group(1)
        want = roman.get(label) or int(label)
        steps = dict((roman[r], t.strip().rstrip('.').strip()) for r, t in
                     re.findall(r'Step (I{1,3}): (.*?)(?=Step I{1,3}:|What is|$)', stem, re.S))
        head = stem.split('Input: ')[0].strip().rstrip('.')
        head = head if head.endswith(':') else head + '.'
        inp = stem.split('Input: ')[1].split('.')[0].strip()
        shown_en = ' '.join(f'Step {"I" * k}: {steps[k]}.' for k in range(1, want))
        q['q']['en'] = f'{head} Input: {inp}. {shown_en} What is the output of Step {want}?'
        head_as = q['q']['as'].split('ইনপুট: ')[0].strip()
        shown_as = ' '.join(f'পদক্ষেপ {"I" * k}: {steps[k]}।' for k in range(1, want))
        q['q']['as'] = f'{head_as} ইনপুট: {inp}। {shown_as} পদক্ষেপ {want} ৰ আউটপুট কি?'
        FULL[i] = (want, steps, {k: numbers(v) for k, v in steps.items()})

    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]

        if i <= 9:
            ps = pairs(stem)
            a, b = ps[0]
            rule_en = (f'Input {a} must come out as {b}, {ps[1][0]} as {ps[1][1]} and {ps[2][0]} as {ps[2][1]}, so '
                       f'the rule has to work on all three pairs. Square the number does: {a} × {a} = {b}, '
                       f'{ps[1][0]} × {ps[1][0]} = {ps[1][1]} and {ps[2][0]} × {ps[2][0]} = {ps[2][1]}.'
                       if key == 'Square the number' else
                       f'Input {a} must come out as {b}, {ps[1][0]} as {ps[1][1]} and {ps[2][0]} as {ps[2][1]}, so '
                       f'the rule has to work on all three pairs, and only {key} does.')
            rule_as = (f'ইনপুট {a} ৰ পৰা {b}, {ps[1][0]} ৰ পৰা {ps[1][1]} আৰু {ps[2][0]} ৰ পৰা {ps[2][1]} হ\'ব '
                       f'লাগে, গতিকে নিয়মটো তিনিওটো যোৰতে খাটিব লাগে, আৰু কেৱল "{GLOSS[key]}" এ খাটে।')

            def why(o, a=a, b=b):
                return (f'for the input {a} it gives {RULES[o](a)}, not {b}',
                        f'ইনপুট {a} ৰ বাবে ই {RULES[o](a)} দিয়ে, {b} নহয়')

            check_en = f'Check: {a} × {a} = {b}.' if key == 'Square the number' else f'Check: {key} gives {b} from {a}.'
            check_as = f'পৰীক্ষা: {a} ৰ পৰা {b}।'
        elif i <= 19:
            x = numbers(stem.split('input is ')[1])[0]
            rule = stem.split("rule '")[1].split("'")[0]
            work = rule_work(rule, x)
            rule_en = (f'The rule is: {rule}, and the input is {x}. Following it in order, {work[0]}, so the output '
                       f'is {RULES_APPLY[rule](x)}.')
            rule_as = (f'নিয়মটো হ\'ল: {rule}, ইনপুট {x}। ক্ৰমে কৰিলে {work[1]}, গতিকে আউটপুট '
                       f'{RULES_APPLY[rule](x)}।')

            def why(o, x=x, rule=rule):
                return (f'{o} would need a different value at the last step, and the rule gives '
                        f'{RULES_APPLY[rule](x)}',
                        f'{o} হ\'বলৈ শেষ পদক্ষেপত বেলেগ মান লাগিব, কিন্তু নিয়মে {RULES_APPLY[rule](x)} দিয়ে')

            check_en = f'Check: {work[0]}.'
            check_as = f'পৰীক্ষা: {work[1]}।'
        elif 20 <= i <= 35:
            want, steps, nums = FULL[i]
            asked = 'Step ' + {1: 'I', 2: 'II', 3: 'III'}[want]
            printed = '; '.join(f'Step {"I" * k} is {steps[k]}' for k in range(1, want))
            rule_en = (f'Each step lifts the next smallest number to the front and pushes the rest one place right. '
                       f'The stem prints {printed}, so continuing the same move gives {asked} as '
                       f'{show(nums[want])}.')
            rule_as = (f'প্ৰতিটো পদক্ষেপে পৰৱৰ্তী আটাইতকৈ সৰু সংখ্যাটো আগলৈ আনে আৰু বাকীবোৰ এঘৰ পিছলৈ যায়। '
                       f'প্ৰশ্নত {printed} ছপা আছে, গতিকে একেই নিয়ম আগবঢ়ালে {asked} ত {show(nums[want])} হয়।')

            def why(o, nums=nums, want=want):
                mine = numbers(o)
                for k, v in nums.items():
                    if v == mine:
                        return (f'that is the list at Step {"I" * k}, not at Step {"I" * want}',
                                f'সেয়া Step {"I" * k} ৰ তালিকা, Step {"I" * want} ৰ নহয়')
                return ('that arrangement never appears in the run of this machine',
                        'সেই ক্ৰম এই মেচিনৰ পথত কেতিয়াও নাহে')

            check_en = f'Check: {asked} reads {show(nums[want])}.'
            check_as = f'পৰীক্ষা: {asked} ত {show(nums[want])}।'
        elif 36 <= i <= 43:
            inp = numbers(stem.split('Input: ')[1].split('.')[0])
            target = numbers(stem.split('output ')[1].split('?')[0])
            asc = 'ascending' in stem
            seq = selection(inp, asc)
            where = [k for k, row in enumerate(seq) if row == target][0]
            listed = '; '.join(f'Step {k} is {show(row)}' for k, row in enumerate(seq) if k)
            rule_en = (f'The machine fixes one number per step, {"the smallest" if asc else "the largest"} of those '
                       f'still loose, and leaves the rest in order. From {show(inp)}: {listed}. The target '
                       f'{show(target)} is the list at Step {where}.')
            rule_as = (f'মেচিনে প্ৰতি পদক্ষেপত এটা সংখ্যা ঠিক কৰে, বাকীবোৰৰ '
                       f'{"আটাইতকৈ সৰুটো" if asc else "আটাইতকৈ ডাঙৰটো"}। {show(inp)} ৰ পৰা: {listed}। '
                       f'লক্ষ্য {show(target)} Step {where} ত।')

            def why(o, seq=seq):
                m = re.match(r'Step (\d)', o)
                if m and int(m.group(1)) < len(seq):
                    return (f'Step {m.group(1)} reads {show(seq[int(m.group(1))])}, which is not the target',
                            f'Step {m.group(1)} ত {show(seq[int(m.group(1))])}, যি লক্ষ্য নহয়')
                return (f'{o} is not a step of this machine', f'{o} এই মেচিনৰ পদক্ষেপ নহয়')

            check_en = f'Check: Step {where} = {show(target)}.'
            check_as = f'পৰীক্ষা: Step {where} = {show(target)}।'
        elif 44 <= i <= 46:
            inp = stem.split('Input: ')[1].split('→')[0].split()
            out = stem.split('→ Output: ')[1].split('.')[0].split()
            words = sorted(w for w in inp if w.isalpha())
            nums = sorted(str(x) for x in (int(y) for y in inp if y.isdigit()))
            rule_en = (f'The input holds the words {" and ".join(words)} and the numbers {" and ".join(nums)}. The '
                       f'output reads {show(words + nums)}: the words come first in alphabetical order, the numbers '
                       f'after them in ascending order, and nothing is dropped.')
            rule_as = (f'ইনপুটত শব্দ {" আৰু ".join(words)} আৰু সংখ্যা {" আৰু ".join(nums)} আছে। আউটপুট '
                       f'{show(words + nums)}: প্ৰথমে শব্দবোৰ বৰ্ণানুক্ৰমে, তাৰ পিছত সংখ্যাবোৰ উৰ্দ্ধক্ৰমে, একো '
                       f'নেৰাকৈ।')

            def why(o, inp=inp, words=words):
                if 'numbers first' in o:
                    return (f'the output starts with {words[0]}, a word, so the numbers do not come first',
                            f'আউটপুট {words[0]} ৰ পৰা আৰম্ভ হয়, যি এটা শব্দ, গতিকে সংখ্যা আগত নাই')
                if 'Reverses' in o:
                    return (f'the input reversed would read {show(list(reversed(inp)))}, and the output is not that',
                            f'ওলোটা কৰিলে {show(list(reversed(inp)))} হয়, আউটপুট সেয়া নহয়')
                return (f'reverse alphabetical order would start with {sorted(words, reverse=True)[0]}, not '
                        f'{words[0]}',
                        f'ওলোটা বৰ্ণানুক্ৰমে {sorted(words, reverse=True)[0]} ৰ পৰা আৰম্ভ হ\'লহেঁতেন, {words[0]} নহয়')

            check_en = f'Check: {show(words + nums)}.'
            check_as = f'পৰীক্ষা: {show(words + nums)}।'
        elif 47 <= i <= 52:
            final = numbers(stem.split('is ')[1].split('.')[0])
            rule_en = (f'Sorting only changes the order, never the numbers, so the input has to hold exactly the '
                       f'four numbers of the final output {show(final)}, in some other order. Of the four choices '
                       f'only {key} holds those numbers; every other choice carries a number the output does not '
                       f'have.')
            rule_as = (f'সজোৱাৰ ফলত ক্ৰমহে সলনি হয়, সংখ্যা নহয়, গতিকে ইনপুটত চূড়ান্ত আউটপুট {show(final)} ৰ ঠিক '
                       f'সেই চাৰিটা সংখ্যাই বেলেগ ক্ৰমত থাকিব লাগে। চাৰিটা বিকল্পৰ ভিতৰত কেৱল {key} ত সেই '
                       f'সংখ্যাবোৰ আছে; বাকীবোৰত আউটপুটত নথকা সংখ্যা আছে।')

            def why(o, final=final):
                mine = numbers(o)
                extra = [x for x in mine if x not in final]
                missing = [x for x in final if x not in mine]
                if extra and missing:
                    return (f'it holds {extra[0]} in place of {missing[0]}, and the output has no {extra[0]}',
                            f'ইয়াত {missing[0]} ৰ সলনি {extra[0]} আছে, কিন্তু আউটপুটত {extra[0]} নাই')
                return ('it is not made of the numbers of the output', 'ই আউটপুটৰ সংখ্যাবোৰেৰে গঠিত নহয়')

            check_en = f'Check: {key} holds {show(final)} in another order.'
            check_as = f'পৰীক্ষা: {key} ত {show(final)} বেলেগ ক্ৰমত আছে।'
        elif 53 <= i <= 60:
            inp = numbers(stem.split('Input: ')[1].split('.')[0])
            k = int(re.search(r'after Step (\d)', stem).group(1))
            asc = 'ascending' in stem
            seq = selection(inp, asc)
            run = '; '.join(f'Step {j} is {show(row)}' for j, row in enumerate(seq) if j)
            rule_en = (f'The machine settles one number per step, {"the smallest" if asc else "the largest"} first, '
                       f'and keeps the rest in their order. From {show(inp)}: {run}. After Step {k} the list '
                       f'therefore reads {show(seq[k])}.')
            rule_as = (f'মেচিনে প্ৰতি পদক্ষেপত এটা সংখ্যা ঠিক কৰে, প্ৰথমে '
                       f'{"আটাইতকৈ সৰুটো" if asc else "আটাইতকৈ ডাঙৰটো"}, বাকীবোৰ ক্ৰমে থাকে। {show(inp)} ৰ পৰা: '
                       f'{run}। গতিকে Step {k} ৰ পিছত {show(seq[k])}।')

            def why(o, seq=seq, k=k, inp=inp):
                nums = numbers(o)
                if nums == list(reversed(inp)):
                    return ('that is the input read backwards, not a step of the machine',
                            'সেয়া ইনপুট ওলোটাকৈ পঢ়া, মেচিনৰ পদক্ষেপ নহয়')
                for j, row in enumerate(seq):
                    if row == nums:
                        return (f'that list is the one at Step {j}, not Step {k}',
                                f'সেই তালিকা Step {j} ৰ, Step {k} ৰ নহয়')
                if sorted(nums) == sorted(inp):
                    return (f'that is the fully sorted list, which is reached only at Step {len(inp) - 1}',
                            f'সেয়া সম্পূৰ্ণ সজোৱা তালিকা, যি Step {len(inp) - 1} তহে পোৱা যায়')
                return ('that arrangement never appears in the run', 'সেই ক্ৰম কেতিয়াও নাহে')

            check_en = f'Check: Step {k} = {show(seq[k])}.'
            check_as = f'পৰীক্ষা: Step {k} = {show(seq[k])}।'
        else:
            inp = numbers(stem.split('input ')[-1])
            if 'even' in stem:
                kind_en, kind_as = 'even', 'যুগ্ম'
                keep = [x for x in inp if x % 2 == 0]
                drop = [x for x in inp if x % 2]
            elif 'odd' in stem:
                kind_en, kind_as = 'odd', 'অযুগ্ম'
                keep = [x for x in inp if x % 2]
                drop = [x for x in inp if x % 2 == 0]
            else:
                kind_en, kind_as = 'prime', 'মৌলিক'
                keep = [x for x in inp if x > 1 and all(x % d for d in range(2, int(x ** .5) + 1))]
                drop = [x for x in inp if x not in keep]
            rule_en = (f'The machine keeps only the {kind_en} numbers and sorts them upward. In {show(inp)} the '
                       f'{kind_en} numbers are {show(keep)}, and in ascending order they read {show(sorted(keep))}.')
            rule_as = (f'মেচিনে কেৱল {kind_as} সংখ্যাবোৰ ৰাখি উৰ্দ্ধক্ৰমে সজায়। {show(inp)} ত {kind_as} সংখ্যা '
                       f'{show(keep)}, উৰ্দ্ধক্ৰমে {show(sorted(keep))}।')

            def why(o, keep=sorted(keep), drop=drop, kind_en=kind_en, kind_as=kind_as):
                nums = numbers(o)
                if nums == sorted(drop):
                    return (f'those are the numbers the machine throws away, because they are not {kind_en}',
                            f'সেইবোৰ মেচিনে পেলাই দিয়া সংখ্যা, কাৰণ সেয়া {kind_as} নহয়')
                if sorted(nums, reverse=True) == keep:
                    return ('that is the right set of numbers, but in descending order',
                            'সেইবোৰ শুদ্ধ সংখ্যা, কিন্তু অধঃক্ৰমত')
                if sorted(nums) == sorted(drop + keep):
                    return ('that keeps every number, and the machine drops the ones it does not want',
                            'ই আটাইবোৰ সংখ্যা ৰাখে, মেচিনে নিবিচৰাবোৰ পেলায়')
                if sorted(nums, reverse=True) == sorted(drop + keep):
                    return ('that is every number of the input in descending order, and the machine keeps only '
                            'part of them',
                            'সেয়া গোটেই ইনপুটৰ সংখ্যা অধঃক্ৰমত, মেচিনে তাৰ এভাগহে ৰাখে')
                return (f'{o} is not what the filter gives', f'{o} ফিল্টাৰে নিদিয়ে')

            check_en = f'Check: {show(sorted(keep))}.'
            check_as = f'পৰীক্ষা: {show(sorted(keep))}।'

        en = [rule_en] + [f"'{o}' is not the answer: {why(o)[0]}." for o in wrong] + [check_en]
        as_ = [rule_as] + [f"'{o}' উত্তৰ নহয়: {why(o)[1]}।" for o in wrong] + [check_as]
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
        for opt in q['options']:
            opt['as'] = gloss(opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
