#!/usr/bin/env python3
"""A real input-output machine: two steps per row, and the answer recomputed from the steps.

The bank held four tasks repeated fourteen times each, one of them degenerate — "square every number, which is now the
largest" is answered by the largest input, because squaring keeps the order. Here every row runs two steps, so the
second step changes the numbers the question asks about, and no answer can be read off the input.
"""
import random
import re

ASC, DESC = 'asc', 'desc'
TYPES = {
    'sort-add-third': ([('sort', ASC), ('add', 10)], ('pos', 3)),
    'sort-sub-second': ([('sort', DESC), ('sub', 5)], ('pos', 2)),
    'swap-first': ([('sort', ASC), ('swap',)], ('pos', 1)),
    'square-largest': ([('square',), ('sort', ASC)], ('largest',)),
    'digitsum-first': ([('digitsum',), ('sort', DESC)], ('pos', 1)),
    'reverse-smallest': ([('reverse',), ('sort', ASC)], ('smallest',)),
    'sort-add-sum': ([('sort', ASC), ('add', 10)], ('sum2',)),
    'digitsum-diff': ([('digitsum',), ('sort', ASC)], ('diff',)),
}
ORDER = ['sort-add-third', 'sort-sub-second', 'swap-first', 'square-largest', 'digitsum-first',
         'reverse-smallest', 'sort-add-sum', 'digitsum-diff']

EN_STEP = {
    ('sort', ASC): 'the numbers are arranged in ascending order',
    ('sort', DESC): 'the numbers are arranged in descending order',
    ('add', 10): '10 is added to each number',
    ('sub', 5): '5 is subtracted from each number',
    ('square',): 'each number is replaced by its square',
    ('digitsum',): 'each number is replaced by the sum of its digits',
    ('reverse',): 'the digits of each number are reversed',
    ('swap',): 'the first and the last numbers change places',
}
AS_STEP = {
    ('sort', ASC): 'সংখ্যাবোৰ উৰ্দ্ধক্ৰমত (সৰুৰ পৰা ডাঙৰলৈ) সজোৱা হয়',
    ('sort', DESC): 'সংখ্যাবোৰ অৱৰোহী ক্ৰমত (ডাঙৰৰ পৰা সৰুলৈ) সজোৱা হয়',
    ('add', 10): 'প্ৰতিটো সংখ্যাত 10 যোগ কৰা হয়',
    ('sub', 5): 'প্ৰতিটো সংখ্যাৰ পৰা 5 বিয়োগ কৰা হয়',
    ('square',): 'প্ৰতিটো সংখ্যাক তাৰ বৰ্গৰে সলনি কৰা হয়',
    ('digitsum',): 'প্ৰতিটো সংখ্যাক তাৰ অংকবোৰৰ যোগফলৰে সলনি কৰা হয়',
    ('reverse',): 'প্ৰতিটো সংখ্যাৰ অংকবোৰ ওলোটাই লিখা হয়',
    ('swap',): 'প্ৰথম আৰু শেষ সংখ্যাৰ স্থান সলনি কৰা হয়',
}
WORK_EN = {
    ('sort', ASC): 'arranges the numbers in ascending order',
    ('sort', DESC): 'arranges the numbers in descending order',
    ('add', 10): 'adds 10 to each number',
    ('sub', 5): 'subtracts 5 from each number',
    ('square',): 'replaces each number by its square',
    ('digitsum',): 'replaces each number by the sum of its digits',
    ('reverse',): 'reverses the digits of each number',
    ('swap',): 'changes the places of the first and the last numbers',
}
WORK_AS = {
    ('sort', ASC): 'সংখ্যাবোৰ উৰ্দ্ধক্ৰমত সজায়',
    ('sort', DESC): 'সংখ্যাবোৰ অৱৰোহী ক্ৰমত সজায়',
    ('add', 10): 'প্ৰতিটো সংখ্যাত 10 যোগ কৰে',
    ('sub', 5): 'প্ৰতিটো সংখ্যাৰ পৰা 5 বিয়োগ কৰে',
    ('square',): 'প্ৰতিটো সংখ্যাক তাৰ বৰ্গৰে সলনি কৰে',
    ('digitsum',): 'প্ৰতিটো সংখ্যাক তাৰ অংকবোৰৰ যোগফলৰে সলনি কৰে',
    ('reverse',): 'প্ৰতিটো সংখ্যাৰ অংকবোৰ ওলোটাই লিখে',
    ('swap',): 'প্ৰথম আৰু শেষ সংখ্যাৰ স্থান সলনি কৰে',
}
ORD_EN = {1: 'first', 2: 'second', 3: 'third'}
ORD_AS = {1: 'প্ৰথম', 2: 'দ্বিতীয়', 3: 'তৃতীয়'}


def apply(inputs, steps):
    out = []
    cur = list(inputs)
    for step in steps:
        if step[0] == 'sort':
            cur = sorted(cur, reverse=step[1] == DESC)
        elif step[0] == 'add':
            cur = [n + step[1] for n in cur]
        elif step[0] == 'sub':
            cur = [n - step[1] for n in cur]
        elif step[0] == 'square':
            cur = [n * n for n in cur]
        elif step[0] == 'digitsum':
            cur = [sum(int(c) for c in str(n)) for n in cur]
        elif step[0] == 'reverse':
            cur = [int(str(n)[::-1]) for n in cur]
        elif step[0] == 'swap':
            cur = [cur[-1]] + cur[1:-1] + [cur[0]]
        out.append(list(cur))
    return out


def answer(inputs, steps, question):
    final = apply(inputs, steps)[-1]
    kind = question[0]
    if kind == 'pos':
        return final[question[1] - 1]
    if kind == 'largest':
        return max(final)
    if kind == 'smallest':
        return min(final)
    if kind == 'sum2':
        return final[0] + final[1]
    if kind == 'diff':
        return abs(final[-1] - final[0])
    raise ValueError(kind)


ROMAN = ['I', 'II']


def question_text(question, step_no):
    step_no = ROMAN[step_no - 1]
    kind = question[0]
    if kind == 'pos':
        return (f'Which number is {ORD_EN[question[1]]} in Step {step_no}?',
                f'স্তৰ {step_no} ত {ORD_AS[question[1]]} সংখ্যাটো কোনটো?')
    if kind == 'largest':
        return (f'Which number is the largest in Step {step_no}?',
                f'স্তৰ {step_no} ত আটাইতকৈ ডাঙৰ সংখ্যাটো কোনটো?')
    if kind == 'smallest':
        return (f'Which number is the smallest in Step {step_no}?',
                f'স্তৰ {step_no} ত আটাইতকৈ সৰু সংখ্যাটো কোনটো?')
    if kind == 'sum2':
        return (f'What is the sum of the first two numbers in Step {step_no}?',
                f'স্তৰ {step_no} ত প্ৰথম দুটা সংখ্যাৰ যোগফল কিমান?')
    return (f'What is the difference between the first and the last number in Step {step_no}?',
            f'স্তৰ {step_no} ত প্ৰথম আৰু শেষ সংখ্যাৰ পাৰ্থক্য কিমান?')


def _inputs():
    rnd = random.Random(902)
    sets, seen = [], set()
    while len(sets) < 56:
        s = tuple(rnd.sample([n for n in range(11, 100) if n % 10], 5))
        if len(set(s)) == 5 and s not in seen:
            seen.add(s)
            sets.append(list(s))
    return sets


INPUTS = _inputs()
SPEC = {i: (ORDER[i % 8], INPUTS[i]) for i in range(56)}


def build(i):
    """Stem, options and explanation for one row, all derived from the spec."""
    key, inputs = SPEC[i]
    steps, question = TYPES[key]
    outs = apply(inputs, steps)
    ans = answer(inputs, steps, question)
    last = len(steps)
    q_en, q_as = question_text(question, last)
    inp = ', '.join(str(n) for n in inputs)
    en = f'Input: {inp}. '
    as_ = f'ইনপুট: {inp}। '
    for n, step in enumerate(steps, 1):
        en += f'Step {["I", "II"][n - 1]}: {EN_STEP[step]}. '
        as_ += f'স্তৰ {["I", "II"][n - 1]}: {AS_STEP[step]}। '
    en += q_en
    as_ += q_as

    # the working, step by step, then why the other choices fail
    work_en = f'The input is {inp}. '
    work_as = f'ইনপুটটো {inp}। '
    for n, step in enumerate(steps, 1):
        work_en += (f'Step {["I", "II"][n - 1]} {WORK_EN[step]}, which gives '
                    f'{", ".join(str(v) for v in outs[n - 1])}. ')
        work_as += (f'স্তৰ {["I", "II"][n - 1]} ত {WORK_AS[step]}, ফলত {", ".join(str(v) for v in outs[n - 1])} '
                    f'পোৱা যায়। ')
    final = outs[-1]
    if question[0] == 'pos':
        idx = question[1] - 1
        work_en += (f'Counting from the left in the last step, the {ORD_EN[idx + 1]} number is {ans}; the numbers '
                    f'{", ".join(str(v) for v in final if v != ans)[:40]} sit at other positions, so {ans} is the '
                    f'answer.')
        work_as += (f'শেষ স্তৰত বাওঁফালৰ পৰা গণনা কৰিলে {ORD_AS[idx + 1]} সংখ্যাটো {ans}; বাকী সংখ্যাবোৰ আন আন '
                    f'স্থানত আছে, গতিকে উত্তৰ {ans}।')
    elif question[0] in ('largest', 'smallest'):
        other = min(final) if question[0] == 'largest' else max(final)
        work_en += (f'Comparing the five values in the last step, {ans} is the '
                    f'{"largest" if question[0] == "largest" else "smallest"}, while {other} stands at the other end, so '
                    f'{ans} is the answer.')
        work_as += (f'শেষ স্তৰৰ পাঁচটা মান তুলনা কৰিলে {ans} আটাইতকৈ '
                    f'{"ডাঙৰ" if question[0] == "largest" else "সৰু"}, আনটো মূৰত {other} আছে, গতিকে উত্তৰ {ans}।')
    elif question[0] == 'sum2':
        work_en += (f'The first two numbers of the last step are {final[0]} and {final[1]}, and {final[0]} + {final[1]} = '
                    f'{ans}. Adding a different pair would give another total, so {ans} is the answer.')
        work_as += (f'শেষ স্তৰৰ প্ৰথম দুটা সংখ্যা {final[0]} আৰু {final[1]}, আৰু {final[0]} + {final[1]} = {ans}। '
                    f'আন যোৰ যোগ কৰিলে আন যোগফল পোৱা যায়, গতিকে উত্তৰ {ans}।')
    else:
        work_en += (f'The first number of the last step is {final[0]} and the last is {final[-1]}, so the difference is '
                    f'{max(final[0], final[-1])} − {min(final[0], final[-1])} = {ans}, which is the answer.')
        work_as += (f'শেষ স্তৰৰ প্ৰথম সংখ্যা {final[0]} আৰু শেষৰটো {final[-1]}, গতিকে পাৰ্থক্য '
                    f'{max(final[0], final[-1])} − {min(final[0], final[-1])} = {ans}, যিটোৱেই উত্তৰ।')

    opts = [ans]
    for v in final:
        if len(opts) == 4:
            break
        if v != ans and v not in opts:
            opts.append(v)
    for delta in (10, -10, 1, -1, 2, 20, -20):
        if len(opts) == 4:
            break
        if ans + delta > 0 and ans + delta not in opts:
            opts.append(ans + delta)
    return {'q': {'en': en, 'as': as_}, 'options': opts, 'answer': ans,
            'explanation': {'en': work_en, 'as': work_as}}


def check(i, q):
    built = build(i)
    said = q['options'][q['correct']]['en']
    final = apply(SPEC[i][1], TYPES[SPEC[i][0]][0])[-1]
    return (str(built['answer']) == said and q['q']['en'] == built['q']['en'],
            f'the two steps leave {", ".join(str(v) for v in final)}, so the answer is {built["answer"]}, '
            f'row says {said}')
