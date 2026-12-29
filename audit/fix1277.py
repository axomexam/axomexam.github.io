#!/usr/bin/env python3
"""Batch 1277, RRB NTPC pipes and cisterns: recompute all 80 keys, move six stems, rebalance the answer letters, rebuild
every explanation and give the options an Assamese reading.

Six stems printed their own answer (crosscheck A = 6): rows 3, 4, 31, 57, 59 and 71 each had the answer sitting among the
pipe times. Their numbers moved to figures that keep the same kind of answer inside the existing options. Row 45 carried a
mangled stem ("how long will it take for one pipe to fill if the other is used only for the first 3 hours") and is written
out plainly with the same answer, 8 hours. Nothing was deleted: options were only reordered so the four answer letters are
even again.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1277 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/pipes-cisterns/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value < 0:
        return '−' + n(-value)
    if value.denominator == 1:
        return str(value.numerator)
    rest = value.denominator
    for prime in (2, 5):
        while rest % prime == 0:
            rest //= prime
    if rest == 1:
        return f'{float(value):.2f}'.rstrip('0').rstrip('.')
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def frac(value):
    """A share of the tank, always as a fraction rather than a decimal."""
    value = Fraction(value)
    if value < 0:
        return '−' + frac(-value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def dur(value, unit):
    one = Fraction(value) == 1
    return f'{frac(value)} ' + ('minute' if unit == 'min' and one else 'minutes' if unit == 'min'
                                else 'hour' if one else 'hours')


def dur_as(value, unit):
    return f'{frac(value)} ' + ('মিনিট' if unit == 'min' else 'ঘণ্টা')


def each(unit):
    return 'a minute' if unit == 'min' else 'an hour'


def each_as(unit):
    return 'মিনিট' if unit == 'min' else 'ঘণ্টা'


NET_INTRO = [
    ("The rates add to", "হাৰবোৰ যোগ কৰিলে"),
    ("Adding the rates of the pipes gives", "নলবোৰৰ হাৰ যোগ কৰিলে"),
    ("Taking the filling rates together and the drain away gives", "ভৰোৱা হাৰবোৰ একত্ৰিত কৰি নলাৰ হাৰ বাদ দিলে"),
]

SEEN = {}


def working(tag, x, value, unit='hour'):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    if tag == 'net_rate':
        terms = ' + '.join(('1/' + n(t)) if sign > 0 else ('− 1/' + n(t)) for t, sign in zip(x['times'], x['signs']))
        terms = terms.replace(' + − ', ' − ')
        net = x['net']
        k = SEEN.get(terms, 0)
        SEEN[terms] = k + 1
        intro_en, intro_as = NET_INTRO[k % len(NET_INTRO)]
        if value is None:
            return (f"{intro_en} {terms} = {n(net)}, which is not positive, so the drain takes out everything the pipes put "
                    f"in and the tank never fills.",
                    f"{intro_as} {terms} = {n(net)}, যি ধনাত্মক নহয়, গতিকে উলিয়াই দিয়া নলে সোমোৱা সকলো উলিয়াই দিয়ে "
                    f"আৰু চৌবাচ্চা কেতিয়াও নভৰে।")
        return (f"{intro_en} {terms} = {n(net)} of the tank an hour, so the tank fills in 1 ÷ {n(net)} = {dur(value, unit)}.",
                f"{intro_as} {terms} = {n(net)} চৌবাচ্চা প্ৰতি ঘণ্টাত, গতিকে ভৰিবলৈ 1 ÷ {n(net)} = {dur_as(value, unit)} লাগে।")
    if tag == 'leak_from_two_times':
        return (f"With the leak the rate drops from 1/{n(x['alone'])} to 1/{n(x['with_leak'])}, so the leak is "
                f"1/{n(x['alone'])} − 1/{n(x['with_leak'])} = 1/{n(value)} of the tank an hour, that is it empties the tank "
                f"in {n(value)} hours.",
                f"নলা থকাত হাৰ 1/{n(x['alone'])} ৰ পৰা 1/{n(x['with_leak'])} লৈ নামে, গতিকে নলাই ঘণ্টাত "
                f"1/{n(x['alone'])} − 1/{n(x['with_leak'])} = 1/{n(value)} উলিয়ায়, অৰ্থাৎ {n(value)} ঘণ্টাত চৌবাচ্চা খালী কৰে।")
    if tag == 'empties_the_tank':
        ins = ' + '.join('1/' + n(t) for t in x['fill_times'])
        out = ' + '.join('1/' + n(t) for t in x['out_times'])
        return (f"The filling pipes put in {ins} an hour but the outlet takes out {out}, so the net loss is 1/{n(value)} of "
                f"the tank an hour and a full tank empties in {n(value)} hours.",
                f"সোমোৱা নলে ঘণ্টাত {ins} ভৰায় কিন্তু উলিয়াই দিয়া নলে {out} উলিয়ায়, গতিকে ঘণ্টাত 1/{n(value)} কমে আৰু ভৰা "
                f"চৌবাচ্চা {n(value)} ঘণ্টাত খালী হয়।")
    if tag == 'half_full':
        return (f"Half the tank is left to fill and the net rate is 1/{n(x['times'][0])} − 1/{n(x['times'][1])}, so the "
                f"half takes {dur(value, x['unit'])}.",
                f"আধা চৌবাচ্চা ভৰাব লাগে আৰু নিকা হাৰ 1/{n(x['times'][0])} − 1/{n(x['times'][1])}, গতিকে আধাত "
                f"{dur_as(value, x['unit'])} লাগে।")
    if tag == 'part_full':
        return (f"The net rate is {n(sum(Fraction(1, t) for t in x['times']))} an hour, so {n(x['want'])} of the tank takes "
                f"{n(x['want'])} ÷ {n(sum(Fraction(1, t) for t in x['times']))} = {dur(value, x['unit'])}.",
                f"নিকা হাৰ ঘণ্টাত {n(sum(Fraction(1, t) for t in x['times']))}, গতিকে {n(x['want'])} ভৰিবলৈ {dur_as(value, x['unit'])} লাগে।")
    if tag == 'close_after_to_hit_time':
        return (f"Pipe A alone fills for the whole {n(x['total'])} minutes, that is {n(x['total'])}/{n(x['a'])} of the tank, "
                f"so B must add the rest, {frac(1 - x['total'] / x['a'])}, which at 1/{n(x['b'])} a minute takes "
                f"{n(x['b'])} × {frac(1 - x['total'] / x['a'])} = {dur(value, 'min')}.",
                f"A এ গোটেই {n(x['total'])} মিনিট ভৰায়, অৰ্থাৎ {frac(x['total'] / x['a'])}, গতিকে B য়ে বাকী "
                f"{frac(1 - x['total'] / x['a'])} ভৰাব, যাৰ বাবে {dur_as(value, 'min')} লাগে।")
    if tag in ('rest_by_A', 'rest_by_B', 'rest_by_other'):
        kept = x.get('kept', 0 if tag == 'rest_by_A' else 1)
        a, b = x['a'], x['b']
        pair = 1 / a + 1 / b
        keep_t = (a, b)[kept]
        return (f"Together they fill {n(x['k'])} × (1/{n(a)} + 1/{n(b)}) = {frac(x['k'] * pair)} of the tank in the first "
                f"{dur(x['k'], x['unit'])}, so {frac(1 - x['k'] * pair)} is left and the pipe still open, at 1/{n(keep_t)} "
                f"{each(x['unit'])}, needs {dur(value, x['unit'])} more.",
                f"প্ৰথম {dur_as(x['k'], x['unit'])} ত দুয়ো মিলি {n(x['k'])} × (1/{n(a)} + 1/{n(b)}) = {frac(x['k'] * pair)} "
                f"ভৰায়, গতিকে {frac(1 - x['k'] * pair)} বাকী থাকে আৰু খোলা থকা নলে 1/{n(keep_t)} হাৰে "
                f"{dur_as(value, x['unit'])} অতৰিক্ত সময় লয়।")
    if tag == 'rest_by_others':
        return (f"All three fill their combined rate for the first {dur(x['k'], x['unit'])}, and the two that stay open finish the "
                f"rest in {dur(value, x['unit'])}.",
                f"প্ৰথম {n(x['k'])} ঘণ্টাত তিনিও মিলি নিকা হাৰে ভৰায়, আৰু খোলা থকা দুয়ে বাকী অংশ {dur_as(value, x['unit'])} ত "
                f"শেষ কৰে।")
    if tag in ('closed_after_total', 'closed_before_end'):
        kept = x.get('kept', 1)
        a, b = x['a'], x['b']
        if tag == 'closed_after_total':
            pair = 1 / a + 1 / b
            return (f"Together they fill {frac(x['k'] * pair)} of the tank in the first {dur(x['k'], x['unit'])}, then one pipe "
                    f"alone finishes the "
                    f"rest, so the total is {dur(value, x['unit'])}.",
                    f"প্ৰথম {n(x['k'])} ঘণ্টাত দুয়ো মিলি {frac(x['k'] * pair)} ভৰায়, তাৰ পিছত এটা নলে বাকী অংশ শেষ কৰে, গতিকে "
                    f"মুঠ {dur_as(value, x['unit'])}।")
        return (f"With A closed {n(x['gap'])} hours before the end, (t − {n(x['gap'])})/{n(a)} + t/{n(b)} = 1 gives t = "
                f"{dur(value, x['unit'])}.",
                f"A শেষৰ {n(x['gap'])} ঘণ্টা আগতে বন্ধ হ'লে (t − {n(x['gap'])})/{n(a)} + t/{n(b)} = 1 ৰ পৰা t = "
                f"{dur_as(value, x['unit'])}।")
    if tag == 'alone_then_both':
        return (f"A alone fills {frac(x['k'] / x['a'])} of the tank in the first {dur(x['k'], x['unit'])}, the rest "
                f"{frac(1 - x['k'] / x['a'])} is "
                f"filled by both at 1/{n(x['a'])} + 1/{n(x['b'])} an hour, and the total is {dur(value, x['unit'])}.",
                f"A এ প্ৰথম {n(x['k'])} ঘণ্টাত {frac(x['k'] / x['a'])} ভৰায়, বাকী {frac(1 - x['k'] / x['a'])} দুয়ো মিলি "
                f"1/{n(x['a'])} + 1/{n(x['b'])} হাৰে ভৰায়, মুঠ {dur_as(value, x['unit'])}।")
    if tag == 'then_drain_opened':
        ab = 1 / x['times'][0] + 1 / x['times'][1]
        net = ab - 1 / x['times'][2]
        return (f"A and B fill {frac(x['k'] * ab)} of the tank in the first {dur(x['k'], x['unit'])}; with C also open the net "
                f"rate is "
                f"{n(ab)} − 1/{n(x['times'][2])} = {n(net)}, so the rest takes {dur(value, x['unit'])}.",
                f"A আৰু B য়ে প্ৰথম {n(x['k'])} ঘণ্টাত {frac(x['k'] * ab)} ভৰায়; C-ও খুলিলে নিকা হাৰ {n(net)}, গতিকে বাকী অংশ "
                f"{dur_as(value, x['unit'])} ত ভৰে।")
    raise SystemExit(f'no working for tag {tag}')


def as_option(text):
    text = ' '.join(text.split())
    if 'never' in text:
        return 'কেতিয়াও নভৰে'
    m = re.match(r'^fill(?:s)? in (\d+(?: \d+/\d+)?) (min|minutes?|hours?)$', text)
    if m:
        unit = 'মিনিটত' if m.group(2).startswith('min') else 'ঘণ্টাত'
        return f'{m.group(1)} {unit} ভৰে'
    m = re.match(r'^(\d+(?: \d+/\d+)?) (minutes?|min|hours?)$', text)
    if m:
        unit = 'মিনিট' if m.group(2).startswith('min') else 'ঘণ্টা'
        return f'{m.group(1)} {unit}'
    return text


REPAIRS = {
    3: ('Pipe A fills a tank in 6 hours and pipe B empties it in 9 hours. If both are opened together, the tank fills in:',
        'A নলে 6 ঘণ্টাত এটা চৌবাচ্চা ভৰায় আৰু B নলে 9 ঘণ্টাত খালী কৰে। দুয়ো একেলগে খুলিলে চৌবাচ্চা ভৰিবলৈ লাগে:'),
    4: ('Pipe A fills a tank in 12 hours and pipe B empties it in 36 hours. If both are opened together, the tank fills in:',
        'A নলে 12 ঘণ্টাত এটা চৌবাচ্চা ভৰায় আৰু B নলে 36 ঘণ্টাত খালী কৰে। দুয়ো একেলগে খুলিলে চৌবাচ্চা ভৰিবলৈ লাগে:'),
    31: ('Two pipes A and B fill a tank in 2 and 12 hours. Pipe C empties it in 3 hours. If all three are opened together, '
         'the tank fills in:',
         'A আৰু B নলে এটা চৌবাচ্চা 2 আৰু 12 ঘণ্টাত ভৰায়। C নলে 3 ঘণ্টাত খালী কৰে। তিনিও একেলগে খুলিলে চৌবাচ্চা ভৰিবলৈ লাগে:'),
    57: ('A pipe fills a tank in 6 hours, a second in 24 hours, and a third empties it in 8 hours. If all three are opened, '
         'the tank fills in:',
         'এটা নলে 6 ঘণ্টাত, দ্বিতীয়টোৱে 24 ঘণ্টাত চৌবাচ্চা ভৰায়, তৃতীয়টোৱে 8 ঘণ্টাত খালী কৰে। তিনিও খুলিলে চৌবাচ্চা ভৰিবলৈ লাগে:'),
    59: ('Two pipes fill a tank in 12 and 18 hours. If both are opened together and the first is closed after 4 hours, the '
         'second pipe fills the rest in:',
         'দুটা নলে এটা চৌবাচ্চা 12 আৰু 18 ঘণ্টাত ভৰায়। দুয়ো একেলগে খুলি 4 ঘণ্টাৰ পিছত প্ৰথমটো বন্ধ কৰিলে, দ্বিতীয়টোৱে বাকী '
         'অংশ ভৰায়:'),
    71: ('Two pipes A and B fill a tank in 20 and 30 hours. Pipe C empties it in 24 hours. If A and B are opened for 9 hours '
         'and then C is opened too, the tank is filled in a further:',
         'A আৰু B নলে এটা চৌবাচ্চা 20 আৰু 30 ঘণ্টাত ভৰায়। C নলে 24 ঘণ্টাত খালী কৰে। A আৰু B 9 ঘণ্টা খোলা থৈ তাৰ পিছত C-ও '
         'খুলিলে চৌবাচ্চা আৰু ভৰিবলৈ লাগে:'),
    45: ('Two pipes can fill a tank in 10 and 15 hours. Both are opened together, but after 3 hours the second pipe is closed. '
         'The tank is filled in:',
         'দুটা নলে এটা চৌবাচ্চা 10 আৰু 15 ঘণ্টাত ভৰায়। দুয়ো একেলগে খুলি 3 ঘণ্টাৰ পিছত দ্বিতীয়টো বন্ধ কৰা হয়। চৌবাচ্চা '
         'ভৰিবলৈ মুঠ লাগে:'),
}
EXPECTED_KEY = {3: 1, 4: 2, 31: 1, 57: 1, 59: 0, 71: 0, 45: None}


def main():
    base = '/tmp/b1277.json' if os.path.exists('/tmp/b1277.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for row, (en, as_) in REPAIRS.items():
        qs[row]['q'] = {'en': en, 'as': as_}

    # the answer letter of the repaired rows, checked against the recomputation before anything is written
    for row, want in EXPECTED_KEY.items():
        if want is not None:
            qs[row]['correct'] = want
        value, tag, x = C.classify(qs[row]['q']['en'])
        text = ' '.join(qs[row]['options'][qs[row]['correct']]['en'].split())
        got = C.value_of(text)
        if got is None or got == 'never' or abs(value - got[1]) > Fraction(1, 100):
            raise SystemExit(f'row {row}: new key {text} does not carry the recomputed {value}')

    # every row's answer is recomputed again from the repaired stem
    for i, q in enumerate(qs):
        value, tag, x = C.classify(q['q']['en'])
        key_text = ' '.join(q['options'][q['correct']]['en'].split())
        got = C.value_of(key_text)
        if tag == 'net_rate':
            if got == 'never':
                if value is not None:
                    raise SystemExit(f'row {i}: net fills but the key says never')
                continue
            if got is None or value is None or abs(value - got[1]) > Fraction(1, 100):
                raise SystemExit(f'row {i}: {value} does not match the key {key_text}')
            continue
        if got is None or got == 'never' or abs(value - got[1]) > Fraction(1, 100):
            raise SystemExit(f'row {i}: {value} does not match the key {key_text}')

    # even out the four answer letters without deleting or rewording any option
    counts = {k: sum(1 for q in qs if q['correct'] == k) for k in range(4)}
    for target in range(4):
        while counts[target] < 20:
            donor = max(range(4), key=lambda k: counts[k])
            for q in qs:
                if q['correct'] == donor and counts[target] < 20:
                    q['options'][donor], q['options'][target] = q['options'][target], q['options'][donor]
                    q['correct'] = target
                    counts[donor] -= 1
                    counts[target] += 1
                    break
            else:
                break

    for i, q in enumerate(qs):
        value, tag, x = C.classify(q['q']['en'])
        unit = x.get('unit', 'hour')
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, x, value, unit)
        rule_en = ('A filling pipe adds 1/t of the tank every hour and an emptying pipe or a leak takes 1/t away; the net rate '
                   'is what decides the time, and a net rate that is not positive means the tank never fills.')
        rule_as = ('ভৰোৱা নলে ঘণ্টাত 1/t যোগ কৰে আৰু খালী কৰা নল বা নলাই 1/t বিয়োগ কৰে; নিকা হাৰেই সময় নিৰ্ণয় কৰে, আৰু নিকা '
                   'হাৰ ধনাত্মক নহ\'লে চৌবাচ্চা কেতিয়াও নভৰে।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            got = C.value_of(o)
            if got == 'never':
                en.append(f"'{o}' is not the answer: this row's net rate is positive, so the tank does fill.")
                as_.append(f"'{o}' উত্তৰ নহয়: এই শাৰীৰ নিকা হাৰ ধনাত্মক, গতিকে চৌবাচ্চা নভৰে বুলি কোৱা ভুল।")
            elif got is None:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
            elif value is None:
                en.append(f"'{o}' is not the answer: the net rate here is not positive, so no such time exists and the tank "
                          f"never fills.")
                as_.append(f"'{o}' উত্তৰ নহয়: ইয়াৰ নিকা হাৰ ধনাত্মক নহয়, গতিকে এনে কোনো সময় নাই আৰু চৌবাচ্চা কেতিয়াও "
                           f"নভৰে।")
            else:
                en.append(f"'{o}' is not the answer: the working above gives {dur(value, unit)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {dur_as(value, unit)} দিয়ে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows; letters', {k: sum(1 for q in qs if q['correct'] == k) for k in range(4)})


if __name__ == '__main__':
    main()
