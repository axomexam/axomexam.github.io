#!/usr/bin/env python3
"""Batch 1013: rebuild every algebra and data-interpretation explanation from its own numbers.

Each row carries `_kind` and `_args`, so the working is recomputed from the stem rather than described in
general terms. Every sentence states the operation, the number it produces, the slip that produces a
different figure, and a check line that returns to the stem.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/algebra-data-interpretation/question-001.json'


LEAD = {
    'alg_linear': ('The equation adds a known number to x, so one subtraction uncovers the unknown.',
                   'সমীকৰণটোৱে x ৰ সৈতে এটা জনা সংখ্যা যোগ কৰিছে, গতিকে এটা বিয়োগেই অজ্ঞাতটো উলিয়ায়।'),
    'alg_linear_mul': ('Here x is multiplied by a fixed number, so division by that factor isolates it.',
                       'ইয়াত x ক এটা নিৰ্দিষ্ট সংখ্যাৰে পূৰণ কৰা হৈছে, গতিকে সেই গুণনীয়কৰে হৰণ কৰিলে x অকলে থাকে।'),
    'alg_two_step': ('Two operations stand between x and the result, so they are undone from the outside in.',
                     'x আৰু ফলাফলৰ মাজত দুটা ক্ৰিয়া আছে, গতিকে বাহিৰৰ পৰা ভিতৰলৈ সিহঁত উলটি দিয়া হয়।'),
    'alg_bracket': ('The bracket holds the whole expression in x, so it is cleared before x is touched.',
                    'বন্ধনীত x ৰ গোটেই ৰাশি আছে, গতিকে x ক নোচোৱাকৈ প্ৰথমে বন্ধনী মোকোলা হয়।'),
    'alg_fraction': ('x is divided by a denominator first, so that division is undone last of all.',
                     'x ক প্ৰথমে এটা হৰেৰে হৰণ কৰা হৈছে, গতিকে সেই হৰণটো সৰ্বশেষত উলটি দিয়া হয়।'),
    'alg_two_var_sum': ('Sum and difference together fix both numbers, and half of their sum is the larger one.',
                        'যোগফল আৰু পাৰ্থক্যই দুয়োটা সংখ্যা নিৰ্ধাৰণ কৰে, আৰু সিহঁতৰ যোগফলৰ আধা ডাঙৰটো।'),
    'alg_substitute': ('The identity for a squared sum saves squaring the two unknowns one by one.',
                       'বৰ্গযুক্ত যোগফলৰ অভেদটোৱে দুটা অজ্ঞাতক এটা এটাকৈ বৰ্গ কৰাৰ পৰা বচায়।'),
    'alg_diff_square': ('The difference of two squares factorises, so the two given sums multiply directly.',
                        'দুই বৰ্গৰ পাৰ্থক্য উৎপাদকত ভাঙি যায়, গতিকে দিয়া দুটা ৰাশি পোনে পোনে পূৰণ হয়।'),
    'alg_simplify': ('Every term carries the same letter, so only the coefficients are combined.',
                     'প্ৰতিটো পদত একে আখৰেই আছে, গতিকে কেৱল সহগবোৰ একত্ৰ কৰা হয়।'),
    'alg_expand': ('Multiplying the two brackets shows which term carries no x at all.',
                   'দুয়োটা বন্ধনী পূৰণ কৰিলে কোনটো পদত x নাই সেয়া দেখা যায়।'),
    'alg_ratio': ('The ratio splits the total into equal parts, and the share follows from the part asked about.',
                  'অনুপাতটোৱে মুঠক সমান ভাগত ভাগ কৰে, আৰু সোধা ভাগৰ পৰাই অংশ নিৰ্ধাৰিত হয়।'),
    'alg_percent': ('A percentage statement is reversed by dividing by the rate instead of multiplying.',
                    'শতাংশৰ বাক্যটো উলটি দিবলৈ পূৰণৰ সলনি হাৰটোৰে হৰণ কৰা হয়।'),
    'alg_avg': ('The average is the total shared equally, so the total is recovered by multiplying back.',
                'গড় মানে মুঠ সমানে ভগাই দিয়া, গতিকে পুনৰ পূৰণ কৰিলে মুঠ ঘূৰি আাহে।'),
    'alg_sequence': ('An arithmetic sequence climbs by a fixed difference from its first term.',
                     'সমান্তৰ প্ৰগতিত প্ৰথম পদৰ পৰা নিৰ্দিষ্ট অন্তৰেৰে আগবাঢ়ে।'),
    'alg_sum_sequence': ('The sum needs the last term first, and then the average of the first and last terms.',
                         'যোগফলৰ বাবে প্ৰথমে শেষ পদ লাগে, তাৰ পিছত প্ৰথম আৰু শেষ পদৰ গড়।'),
    'di_total': ('The table gives one figure for each day, and the total adds all five together.',
                 'তালিকাখনে প্ৰতিদিনে এটা সংখ্যা দিছে, আৰু মুঠই পাঁচোটাকে যোগ কৰে।'),
    'di_average': ('The average spreads the same total evenly across the five days.',
                   'গড়ে একেই মুঠক পাঁচোটা দিনত সমানে ভগাই দিয়ে।'),
    'di_percent': ('A day share of the whole is found by dividing that day by the total and scaling to a hundred.',
                   'মুঠৰ ভিতৰত এটা দিনৰ অংশ জানিবলৈ সেই দিনক মুঠেৰে হৰণ কৰি এশত পৰিণত কৰা হয়।'),
    'di_ratio': ('A ratio between two days is reduced by whatever common factor they share.',
                 'দুটা দিনৰ অনুপাত সিহঁতৰ সাধাৰণ উৎপাদকেৰে ভাগ কৰি সৰল কৰা হয়।'),
    'di_range': ('The spread of a data set is the distance between its highest and lowest values.',
                 'তথ্যৰ বিস্তাৰ হৈছে আটাইতকৈ বেছি আৰু আটাইতকৈ কম মানৰ মাজৰ দূৰত্ব।'),
}

def work(kind, args, key, stem):
    """Return (en sentences, as sentences) for one kind."""
    if kind == 'alg_linear':
        a, b = args; r = b - a
        return ((f'Subtract {a} from both sides, so x = {b} - {a} = {r}.',
                 f'Adding {a} to {b} instead gives {b + a}, which is the reverse operation.',
                 f'{a} + {r} = {b}'),
                (f'দুয়োফালৰ পৰা {a} বিয়োগ কৰিলে x = {b} - {a} = {r} হয়।',
                 f'{a} আৰু {b} যোগ কৰিলে {b + a} পোৱা যায়, যিটো ওলোটা ক্ৰিয়া।',
                 f'{a} + {r} = {b}'))
    if kind == 'alg_linear_mul':
        m, p = args; r = p // m
        return ((f'Divide both sides by {m}, so x = {p} / {m} = {r}.',
                 f'Multiplying {p} by {m} gives {p * m}, the error of moving a factor across unchanged.',
                 f'{m} x {r} = {p}'),
                (f'দুয়োফালে {m} ৰে হৰণ কৰিলে x = {p} / {m} = {r} হয়।',
                 f'{p} ক {m} ৰে পূৰণ কৰিলে {p * m} হয়, যিটো গুণনীয়ক ঠাই সলনি নকৰাৰ ভুল।',
                 f'{m} x {r} = {p}'))
    if kind == 'alg_two_step':
        a, b, c = args; r = (c - b) // a
        return ((f'Move {b} across first: {a}x = {c} - {b} = {c - b}, and dividing by {a} gives x = {r}.',
                 f'Dividing {c} by {a} before removing {b} gives {c // a - b}, which leaves the constant in place.',
                 f'{a} x {r} + {b} = {c}'),
                (f'প্ৰথমে {b} আনফালে লৈ গলে {a}x = {c} - {b} = {c - b}, আৰু {a} ৰে হৰণ কৰিলে x = {r}।',
                 f'{b} নতাৰি {c} ক {a} ৰে হৰণ কৰিলে {c // a - b} হয়, অৰ্থাৎ ধ্ৰুৱকটো তাতেই থাকে।',
                 f'{a} x {r} + {b} = {c}'))
    if kind == 'alg_bracket':
        m, k, c = args; q = c // m; r = q - k
        return ((f'Divide by {m}: x + {k} = {c} / {m} = {q}, so x = {q} - {k} = {r}.',
                 f'Expanding the bracket as {m}x + {k} forgets that {k} is multiplied by {m} as well.',
                 f'{m} x ({r} + {k}) = {m} x {q} = {c}'),
                (f'{m} ৰে হৰণ কৰিলে x + {k} = {c} / {m} = {q}, গতিকে x = {q} - {k} = {r}।',
                 f'বন্ধনীখন {m}x + {k} বুলি মেলিলে {k} ও {m} ৰে পূৰণ হোৱাটো পাহৰি যায়।',
                 f'{m} x ({r} + {k}) = {m} x {q} = {c}'))
    if kind == 'alg_fraction':
        d, k, t = args; q = t - k; r = q * d
        return ((f'Subtract {k} first: x/{d} = {t} - {k} = {q}, then multiply by {d} to get x = {r}.',
                 f'Dividing {q} by {d} instead of multiplying gives a fraction far smaller than the answer.',
                 f'{r} / {d} + {k} = {q} + {k} = {t}'),
                (f'প্ৰথমে {k} বিয়োগ কৰিলে x/{d} = {t} - {k} = {q}, তাৰ পিছত {d} ৰে পূৰণ কৰিলে x = {r}।',
                 f'{q} ক {d} ৰে হৰণ কৰিলে উত্তৰতকৈ বহুত সৰু ভগ্নাংশ পোৱা যায়।',
                 f'{r} / {d} + {k} = {q} + {k} = {t}'))
    if kind == 'alg_two_var_sum':
        s, d = args; big = (s + d) // 2; small = (s - d) // 2
        return ((f'The larger number is half of sum plus difference: ({s} + {d}) / 2 = {big}.',
                 f'Halving the difference alone, ({s} - {d}) / 2 = {small}, returns the smaller number instead.',
                 f'{big} + {small} = {s} and {big} - {small} = {d}'),
                (f'ডাঙৰ সংখ্যাটো যোগফল আৰু পাৰ্থক্যৰ যোগফলৰ আধা: ({s} + {d}) / 2 = {big}।',
                 f'কেৱল পাৰ্থক্যৰ আধা ললে ({s} - {d}) / 2 = {small}, যিটো সৰু সংখ্যাটো হয়।',
                 f'{big} + {small} = {s} আৰু {big} - {small} = {d}'))
    if kind == 'alg_substitute':
        s, p = args; r = s * s - 2 * p
        return ((f'Use a2 + b2 = (a + b)2 - 2ab, so {s}2 - 2 x {p} = {s * s} - {2 * p} = {r}.',
                 f'Squaring the sum alone gives {s * s}, which leaves out the -2ab correction of {2 * p}.',
                 f'{s * s} - {2 * p} = {r}'),
                (f'(a + b) x (a + b) - 2ab ব্যৱহাৰ কৰিলে {s} x {s} - 2 x {p} = {s * s} - {2 * p} = {r}।',
                 f'কেৱল যোগফলৰ বৰ্গ ললে {s * s} হয়, যত -2ab ৰ সংশোধনী {2 * p} বাদ পৰে।',
                 f'{s * s} - {2 * p} = {r}'))
    if kind == 'alg_diff_square':
        s, d = args; r = s * d
        return ((f'a2 - b2 = (a + b)(a - b) = {s} x {d} = {r}.',
                 f'Squaring each number and subtracting gives {s * s} - {d * d} = {s * s - d * d}, a much larger figure.',
                 f'{s} x {d} = {r}'),
                (f'({s} + {d}) x ({s} - {d}) = {s} x {d} = {r}।',
                 f'প্ৰতিটো সংখ্যাৰ বৰ্গ লৈ বিয়োগ কৰিলে {s * s} - {d * d} = {s * s - d * d} হয়, যিটো বহুত ডাঙৰ।',
                 f'{s} x {d} = {r}'))
    if kind == 'alg_simplify':
        a, b, c = args; r = a + b + c
        return ((f'Collect the coefficients of x: {a} - {abs(b)} + {c} = {r}, so the answer is {r}x.',
                 f'Multiplying the coefficients instead gives {a * abs(b) * c}, which treats x as a number.',
                 f'{a}x - {abs(b)}x + {c}x = {r}x'),
                (f'x ৰ সহগবোৰ একত্ৰ কৰিলে {a} - {abs(b)} + {c} = {r}, গতিকে উত্তৰ {r}x।',
                 f'সহগবোৰ পূৰণ কৰিলে {a * abs(b) * c} হয়, যিটো x ক সংখ্যা বুলি ধৰাৰ ভুল।',
                 f'{a}x - {abs(b)}x + {c}x = {r}x'))
    if kind == 'alg_expand':
        p, q = args; r = p * q
        return ((f'Expand: (x + {p})(x + {q}) = x2 + {p + q}x + {r}, so the constant term is {r}.',
                 f'Adding {p} and {q} gives {p + q}, which is the coefficient of x and not the constant term.',
                 f'{p} x {q} = {r}'),
                (f'মেলিলে (x + {p})(x + {q}) = x² + {p + q}x + {r}, গতিকে ধ্ৰুৱক পদটো {r}।',
                 f'{p} আৰু {q} যোগ কৰিলে {p + q} হয়, যিটো x ৰ সহগ, ধ্ৰুৱক পদ নহয়।',
                 f'{p} x {q} = {r}'))
    if kind == 'alg_ratio':
        a, b, t = args; part = t // (a + b); av = a * part; bv = b * part
        return ((f'The ratio {a} : {b} has {a + b} parts, one part is {t} / {a + b} = {part}, so a = {a} x {part} = {av}.',
                 f'Taking the {b} part share instead gives {bv}, which is b and not a.',
                 f'{av} + {bv} = {t}'),
                (f'{a} : {b} অনুপাতত {a + b} ভাগ আছে, এভাগ {t} / {a + b} = {part}, গতিকে a = {a} x {part} = {av}।',
                 f'{b} ভাগৰ অংশ ললে {bv} হয়, যিটো b, a নহয়।',
                 f'{av} + {bv} = {t}'))
    if kind == 'alg_percent':
        p, v = args; r = v * 100 // p
        return ((f'If {p} per cent of x is {v}, then x = {v} x 100 / {p} = {r}.',
                 f'Taking {p} per cent of {v} shrinks the number instead of recovering it.',
                 f'{p}% of {r} = {v}'),
                (f'যদি x ৰ {p} শতাংশ {v}, তেন্তে x = {v} x 100 / {p} = {r}।',
                 f'{v} ৰ {p} শতাংশ ললে সংখ্যাটো সৰু হয়, পুনৰুদ্ধাৰ নহয়।',
                 f'{r} ৰ {p}% = {v}'))
    if kind == 'alg_avg':
        avg = args[0]
        n = int(re.search(r'average of (\d+)', stem).group(1))
        r = n * avg
        return ((f'Sum = number of values x average = {n} x {avg} = {r}.',
                 f'Dividing {avg} by {n} gives {round(avg / n, 2)}, which moves in the wrong direction.',
                 f'{r} / {n} = {avg}'),
                (f'যোগফল = মানৰ সংখ্যা x গড় = {n} x {avg} = {r}।',
                 f'{avg} ক {n} ৰে হৰণ কৰিলে {round(avg / n, 2)} হয়, যিটো ওলোটা দিশ।',
                 f'{r} / {n} = {avg}'))
    if kind == 'alg_sequence':
        a, d, n = args; r = a + (n - 1) * d
        return ((f'The n th term is a + (n - 1)d = {a} + {n - 1} x {d} = {r}.',
                 f'Using {n} steps instead of {n - 1} gives {a + n * d}, the off-by-one slip.',
                 f'{a} + {n - 1} x {d} = {r}'),
                (f'n তম পদ = a + (n - 1)d = {a} + {n - 1} x {d} = {r}।',
                 f'{n - 1} ৰ সলনি {n} পদ ললে {a + n * d} হয়, যিটো এটা পদ বেছি লোৱাৰ ভুল।',
                 f'{a} + {n - 1} x {d} = {r}'))
    if kind == 'alg_sum_sequence':
        a, d, n = args; last = a + (n - 1) * d; r = n * (a + last) // 2
        return ((f'The last term is {a} + {n - 1} x {d} = {last}, and S = n(a + l)/2 = {n} x ({a} + {last}) / 2 = {r}.',
                 f'Using n x a = {n * a} treats every term as the first and drops the increments.',
                 f'{n} x ({a} + {last}) / 2 = {r}'),
                (f'শেষ পদ {a} + {n - 1} x {d} = {last}, আৰু S = n(a + l)/2 = {n} x ({a} + {last}) / 2 = {r}।',
                 f'n x a = {n * a} ললে প্ৰতিটো পদ প্ৰথম পদ বুলি ধৰা হয় আৰু বৃদ্ধি বাদ পৰে।',
                 f'{n} x ({a} + {last}) / 2 = {r}'))
    vals = args
    if kind in ('di_total', 'di_average', 'di_percent', 'di_ratio', 'di_range'):
        total = sum(vals); hi, lo = max(vals), min(vals)
        plus = ' + '.join(str(v) for v in vals)
        if kind == 'di_total':
            return ((f'Add the five daily figures: {plus} = {total}.',
                     f'Leaving out one day, or averaging instead of adding, gives a figure smaller than {total}.',
                     f'{plus} = {total}'),
                    (f'পাঁচোটা দিনৰ সংখ্যা যোগ কৰিলে {plus} = {total}।',
                     f'এটা দিন বাদ দিলে বা যোগ নকৰি গড় ললে {total} তকৈ সৰু মান পোৱা যায়।',
                     f'{plus} = {total}'))
        if kind == 'di_average':
            r = total // 5
            return ((f'Total = {total}, and across five days the average is {total} / 5 = {r}.',
                     f'The largest day, {hi}, is not the average and would overstate a typical day.',
                     f'{r} x 5 = {total}'),
                    (f'মুঠ = {total}, পাঁচ দিনত গড় = {total} / 5 = {r}।',
                     f'আটাইতকৈ বেছি দিন {hi} গড় নহয়, সেয়ে এটা সাধাৰণ দিনতকৈ বেছি দেখুৱায়।',
                     f'{r} x 5 = {total}'))
        if kind == 'di_percent':
            tue = vals[1]; p = key.rstrip('%'); pf = float(p)
            return ((f'Tuesday is {tue} out of {total}, so {tue} / {total} x 100 = {p} per cent.',
                     f'Comparing {tue} with the largest day, {hi}, measures a different thing entirely.',
                     f'{p}% of {total} = {round(total * pf / 100)}'),
                    (f'মঙলबাৰ {tue}, মুঠ {total}, গতিকে {tue} / {total} x 100 = {p} শতাংশ।',
                     f'{tue} ক আটাইতকৈ বেছি দিন {hi} ৰ সৈতে তুলনা কৰিলে আন এটা কথা জোখা হয়।',
                     f'{p}% of {total} = {round(total * pf / 100)}'))
        if kind == 'di_ratio':
            import math
            g = math.gcd(vals[0], vals[4]); r1, r2 = vals[0] // g, vals[4] // g
            return ((f'Monday is {vals[0]} and Friday is {vals[4]}; dividing both by {g} gives {r1} : {r2}.',
                     f'Writing the ratio the other way round gives {r2} : {r1}, which reverses the order asked.',
                     f'{vals[0]} : {vals[4]} = {r1} : {r2}'),
                    (f'সোমবাৰ {vals[0]} আৰু শুক্ৰবাৰ {vals[4]}; দুয়োটাকে {g} ৰে হৰণ কৰিলে {r1} : {r2}।',
                     f'অনুপাতটো ওলোটাকৈ লিখিলে {r2} : {r1} হয়, যিটো সোধা ক্ৰমৰ ওলোটা।',
                     f'{vals[0]} : {vals[4]} = {r1} : {r2}'))
        if kind == 'di_range':
            r = hi - lo
            return ((f'The highest day is {hi} and the lowest is {lo}, so the range is {hi} - {lo} = {r}.',
                     f'Taking the total, {total}, measures all five days together and not the spread at all.',
                     f'{lo} + {r} = {hi}'),
                    (f'আটাইতকৈ বেছি {hi} আৰু আটাইতকৈ কম {lo}, গতিকে পৰিসৰ {hi} - {lo} = {r}।',
                     f'মুঠ {total} ললে পাঁচোটা দিন একেলগে জোখা হয়, বিস্তাৰ নহয়।',
                     f'{lo} + {r} = {hi}'))
    raise SystemExit('unknown kind %s' % kind)


def main():
    qs = json.load(open(F, encoding='utf8'))
    short, bad = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        (w_en, s_en, c_en), (w_as, s_as, c_as) = work(q['_kind'], q['_args'], key, q['q']['en'])
        if key not in c_en and key not in c_as:
            bad.append((i, key, c_en))
        l_en, l_as = LEAD[q['_kind']]
        en = '%s %s %s Check: "%s".' % (l_en, w_en, s_en, c_en)
        asm = '%s %s %s পৰীক্ষা: "%s"।' % (l_as, w_as, s_as, c_as)
        q['explanation'] = {'en': en, 'as': asm}
        if len(en.split()) < 35 or len(asm.split()) < 35:
            short.append((i, len(en.split()), len(asm.split())))
    render.save(F, qs)
    print('written', len(qs), 'short', short[:6], 'check-miss', bad[:3])


if __name__ == '__main__':
    main()
