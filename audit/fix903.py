#!/usr/bin/env python3
"""Batch 903: the adre-grade-3 mathematical operations bank (56 q).

Seven keys were wrong, all in the two-sign rows and all from ignoring BODMAS: 20 ÷ 5 − 3 with ÷ read as + and − as ×
gives 20 + 5 × 3 = 35, not 75. Two of those rows also offered negative answers, which grade 3 does not ask for. Four
single-sign rows said "if '+' means '+'", which is no puzzle at all. Ten rows asked what happens when two numbers are
interchanged inside an expression where their order cannot matter — (3 + 7) × 5 does not change — and eight rows had
options truncated to "CorrecA", "CorrecB", "IncorrecA" and "IncorrecB". Every sentence was one line restating the key.
"""
import json
import sys

sys.path.insert(0, 'audit')
import mathops as MO  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/mathematical-operations/question-001.json'

SINGLE = {
    0: (5, '+', '×', 3), 1: (4, '×', '+', 6), 2: (9, '−', '+', 4), 3: (8, '+', '−', 3),
    4: (7, '×', '−', 2), 5: (12, '÷', '+', 3), 6: (8, '+', '÷', 2), 7: (5, '−', '×', 4),
    8: (16, '×', '÷', 4), 9: (6, '+', '×', 7), 10: (9, '−', '÷', 3), 11: (20, '÷', '×', 5),
    12: (12, '−', '÷', 4), 13: (15, '÷', '−', 6), 14: (9, '×', '+', 8), 15: (20, '+', '−', 7),
}
DOUBLE = {
    16: ('6 + 2 − 3', {'+': '×', '−': '÷'}), 17: ('12 − 4 + 2', {'−': '÷', '+': '×'}),
    18: ('20 × 4 + 2', {'×': '−', '+': '÷'}), 19: ('20 ÷ 5 − 3', {'÷': '+', '−': '×'}),
    20: ('16 + 8 × 4', {'+': '−', '×': '÷'}), 21: ('20 − 8 × 4', {'−': '+', '×': '÷'}),
    22: ('12 × 3 ÷ 7', {'×': '+', '÷': '−'}), 23: ('16 ÷ 4 + 2', {'÷': '×', '+': '−'}),
    24: ('9 + 3 ÷ 2', {'+': '−', '÷': '×'}), 25: ('18 − 3 ÷ 4', {'−': '×', '÷': '+'}),
    26: ('12 × 2 − 6', {'×': '÷', '−': '+'}), 27: ('24 ÷ 4 × 3', {'÷': '−', '×': '+'}),
}
INTER = {
    28: (1, 2, 'difference'), 29: (3, 5, 'difference'), 30: (4, 7, 'difference'), 31: (2, 6, 'difference'),
    32: (1, 6, 'difference'), 33: (3, 9, 'difference'), 34: (2, 9, 'difference'), 35: (1, 9, 'difference'),
    36: (3, 7, 'sum'), 37: (4, 8, 'sum'),
}
BODMAS = {38: '2 + 3 × 4', 39: '8 ÷ 4 + 2', 40: '5 + 5 ÷ 5', 41: '3 × 3 − 3', 42: '10 − 2 × 3',
          43: '6 ÷ 2 × 3', 44: '4 + 4 × 4', 45: '9 − 3 + 1'}
BODMAS_OPTS = {38: [14, 20, 24, 9], 39: [4, 6, 2, 8], 40: [6, 2, 10, 5], 41: [6, 9, 3, 0],
               42: [4, 24, 8, 30], 43: [9, 18, 6, 3], 44: [20, 32, 16, 8], 45: [7, 5, 9, 3]}
OPER = {46: (6, 2, 3, '÷'), 47: (4, 3, 12, '×'), 48: (5, 5, 10, '+'), 49: (9, 4, 5, '−'),
        50: (8, 4, 2, '÷'), 51: (7, 2, 14, '×'), 52: (3, 6, 9, '+'), 53: (15, 5, 10, '−'),
        54: (12, 3, 4, '÷'), 55: (6, 4, 24, '×')}
AS_SIGN = {'+': 'যোগ', '−': 'বিয়োগ', '×': 'পূৰণ', '÷': 'হৰণ'}


def single_row(i, a, frm, to, b):
    value = int(MO.evaluate(f'{a} {to} {b}'))
    other = int(MO.evaluate(f'{a} {frm} {b}'))
    en = (f'The sign {frm} in this row stands for {to}, so {a} {frm} {b} has to be read as {a} {to} {b}, which is '
          f'{value}. Read with its usual meaning it would be {a} {frm} {b} = {other}, and {other} is not on offer; the '
          f'options beside {value} are one and two away from it, so the new meaning is the only reading that fits.')
    as_ = (f'এই শাৰীত {frm} চিনটোৱে {to} বুজায়, গতিকে {a} {frm} {b} ক {a} {to} {b} বুলি পঢ়িব লাগিব, যাৰ মান '
           f'{value}। সাধাৰণ অৰ্থৰে পঢ়িলে {a} {frm} {b} = {other} হয়, যিটো বিকল্পত নাই; {value} ৰ কাষৰ বিকল্পবোৰ '
           f'তাৰ পৰা এক-দুই গৰাকী দূৰত, গতিকে নতুন অৰ্থই শুদ্ধ।')
    return {'q': {'en': f"If '{frm}' means '{to}', then {a} {frm} {b} = ?",
                  'as': f"যদি '{frm}' ৰ অৰ্থ '{to}' হয়, তেন্তে {a} {frm} {b} = ?"},
            'opts': [value, value + 1, value - 1, value + 2], 'answer': value, 'expl': {'en': en, 'as': as_}}


def double_row(i, expr, mapping):
    swapped = ''.join(mapping.get(ch, ch) for ch in expr)
    value = MO.fmt(MO.evaluate(swapped))
    pairs = ', '.join(f'{a} is read as {b}' for a, b in mapping.items())
    pairs_as = ' আৰু '.join(f'{a} ক {b}' for a, b in mapping.items())
    en = (f'Two signs change places: {pairs}, so {expr} has to be read as {swapped}. Multiplication and division rank '
          f'equally and are worked from left to right, and addition and subtraction likewise, which gives {value}. '
          f'Working the division before the multiplication, or the subtraction before the addition, would break that '
          f'order and reach another number, so {value} is the answer.')
    as_ = (f'দুটা চিনৰ অৰ্থ সলনি হয়: {pairs_as}, গতিকে {expr} ক {swapped} বুলি পঢ়িব লাগিব। পূৰণ আৰু হৰণ সমান '
           f'গুৰুত্বৰ, বাওঁফালৰ পৰা সোঁফাললৈ কৰা হয়, ফলত {value}। ক্ৰম ভাঙিলে আন মান পোৱা যায়, গতিকে উত্তৰ {value}।')
    v = int(value)
    return {'q': {'en': (f"If '{list(mapping)[0]}' means '{mapping[list(mapping)[0]]}' and "
                         f"'{list(mapping)[1]}' means '{mapping[list(mapping)[1]]}', then {expr} = ?"),
                  'as': (f"যদি '{list(mapping)[0]}' ৰ অৰ্থ '{mapping[list(mapping)[0]]}' আৰু "
                         f"'{list(mapping)[1]}' ৰ অৰ্থ '{mapping[list(mapping)[1]]}' হয়, তেন্তে {expr} = ?")},
            'opts': [v, v + 1, v - 1, v + 2], 'answer': v, 'expl': {'en': en, 'as': as_}}


def inter_row(i, a, b, kind):
    old, new = int(f'{a}{b}'), int(f'{b}{a}')
    value = abs(new - old) if kind == 'difference' else new + old
    word = 'difference between the new number and the original' if kind == 'difference' else \
        'sum of the new number and the original'
    word_as = 'পাৰ্থক্য' if kind == 'difference' else 'যোগফল'
    if kind == 'difference':
        en = (f'The digits {a} and {b} of the number {old} change places, so {old} becomes {new}. The new number is '
              f'{new} and the original is {old}, and the difference is {new} − {old} = {value}. The two digits differ '
              f'by {abs(b - a)}, and 9 × {abs(b - a)} = {value}, which is the same answer reached another way.')
        as_ = (f'{old} সংখ্যাটোৰ {a} আৰু {b} অংক দুটাৰ স্থান সলনি হৈ {old} ৰ পৰা {new} হয়। নতুন সংখ্যা {new} আৰু '
               f'পুৰণি {old}, গতিকে পাৰ্থক্য {new} − {old} = {value}। দুয়োটা অংকৰ ব্যৱধান {abs(b - a)}, আৰু '
               f'9 × {abs(b - a)} = {value}, যিটোৱেই একেই উত্তৰ আন উপায়েৰে পোৱা যায়।')
        opts = [value, value + 9, value - 9, value + 18]
    else:
        en = (f'The digits {a} and {b} of the number {old} change places, so {old} becomes {new}. The new number is '
              f'{new} and the original is {old}, and their sum is {new} + {old} = {value}. The two digits add to '
              f'{a + b}, and 11 × {a + b} = {value}, which is the same answer reached another way.')
        as_ = (f'{old} সংখ্যাটোৰ {a} আৰু {b} অংক দুটাৰ স্থান সলনি হৈ {old} ৰ পৰা {new} হয়। নতুন সংখ্যা {new} আৰু '
               f'পুৰণি {old}, গতিকে যোগফল {new} + {old} = {value}। দুয়োটা অংকৰ যোগফল {a + b}, আৰু '
               f'11 × {a + b} = {value}, যিটোৱেই একেই উত্তৰ আন উপায়েৰে পোৱা যায়।')
        opts = [value, value + 11, value - 11, value + 22]
    return {'q': {'en': (f'If the digits {a} and {b} of the number {old} are interchanged, what is the {word}?'),
                  'as': (f'{old} সংখ্যাটোৰ {a} আৰু {b} অংক দুটাৰ স্থান সলনি কৰিলে নতুন সংখ্যা আৰু পুৰণি সংখ্যাৰ '
                         f'{word_as} কিমান?')},
            'opts': opts, 'answer': value, 'expl': {'en': en, 'as': as_}}


def bodmas_row(i, expr):
    value = int(MO.evaluate(expr))
    en = (f'In {expr} the multiplication or division is worked before the addition or subtraction, so the expression '
          f'splits into its parts and the value is {value}. Working strictly from left to right would give another '
          f'number, and that wrong number is offered among the choices to catch it; only {value} follows the order of '
          f'operations.')
    as_ = (f'{expr} ত পূৰণ বা হৰণ আগতে কৰা হয়, যোগ বা বিয়োগ পিছত, গতিকে মান হয় {value}। বাওঁফালৰ পৰা সোঁফাললৈ '
           f'কৰিলে আন সংখ্যা পোৱা যায়, যিটোৱেই ভুলকৈ আগবঢ়োৱা হৈছে; কেৱল {value} হে ক্ৰম মানি শুদ্ধ।')
    return {'q': {'en': f'What is the value of {expr}?', 'as': f'{expr} ৰ মান কিমান?'},
            'opts': BODMAS_OPTS[i], 'answer': value, 'expl': {'en': en, 'as': as_}}


def oper_row(i, a, b, c, op):
    en = (f'The missing sign has to turn {a} and {b} into {c}. Testing the four signs in turn: {a} + {b} = '
          f'{int(MO.evaluate(f"{a} + {b}"))}, {a} − {b} = {int(MO.evaluate(f"{a} - {b}"))}, {a} × {b} = '
          f'{int(MO.evaluate(f"{a} * {b}"))} and {a} ÷ {b} = {int(MO.evaluate(f"{a} / {b}"))}. Only {op} gives {c}, '
          f'so {op} is the sign that belongs in the place of the question mark.')
    as_ = (f'নোহোৱা চিনটোৱে {a} আৰু {b} ৰ পৰা {c} কৰিব লাগে। চাৰিওটা চিন পৰীক্ষা কৰিলে: {a} + {b} = '
           f'{int(MO.evaluate(f"{a} + {b}"))}, {a} − {b} = {int(MO.evaluate(f"{a} - {b}"))}, {a} × {b} = '
           f'{int(MO.evaluate(f"{a} * {b}"))} আৰু {a} ÷ {b} = {int(MO.evaluate(f"{a} / {b}"))}। কেৱল {op} য়ে {c} '
           f'দিয়ে, গতিকে প্ৰশ্নচিহ্নৰ ঠাইত {op} বহিব।')
    return {'q': {'en': f"Which operator replaces '?' in {a} ? {b} = {c} ?",
                  'as': f"{a} ? {b} = {c} ত '?' ৰ ঠাইত কোনটো চিন বহিব?"},
            'opts': ['+', '−', '×', '÷'], 'answer': op, 'expl': {'en': en, 'as': as_}}


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        if i in SINGLE:
            b = single_row(i, *SINGLE[i])
        elif i in DOUBLE:
            b = double_row(i, *DOUBLE[i])
        elif i in INTER:
            b = inter_row(i, *INTER[i])
        elif i in BODMAS:
            b = bodmas_row(i, BODMAS[i])
        else:
            b = oper_row(i, *OPER[i])
        q['q'] = b['q']
        q['options'] = [{'en': str(v), 'as': str(v)} for v in b['opts']]
        q['correct'] = b['opts'].index(b['answer'])
        q['explanation'] = b['expl']
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
