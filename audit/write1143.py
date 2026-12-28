"""Batch 1143: name the rule of each series in both languages."""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import series1143 as S  # noqa: E402
import render  # noqa: E402

F = S.F
A = S.A

STEM_FIX = {
    70: ('Find the next letter in the series: A, C, F, J, O, ?',
         'শ্ৰেণীটোৰ পৰৱৰ্তী আখৰটো নিৰ্ণয় কৰক: A, C, F, J, O, ?'),
    37: ('Find the next number in the series: 11, 13, 17, 19, 23, 29, ?',
         'শ্ৰেণীটোৰ পৰৱৰ্তী সংখ্যাটো নিৰ্ণয় কৰক: 11, 13, 17, 19, 23, 29, ?'),
}

RULE_EN = {
    'ap': 'the same gap is added at every step',
    'gp': 'every term is the same multiple of the one before it',
    'fib': 'every term is the sum of the two terms before it',
    'diff_ap': 'the gaps themselves grow by the same amount',
    'diff_ap_growing': 'the gaps grow by a steady amount, so the growth of the gaps is itself constant',
    'diff_gp': 'every gap is the same multiple of the gap before it',
    'alt_diff': 'the gaps alternate between two fixed values',
    'dd_alt': 'the gaps change alternately by two fixed amounts',
    'diff_squares': 'the gaps are consecutive perfect squares',
    'squares': 'the terms are the squares of the counting numbers',
    'squares_run': 'the terms are consecutive perfect squares',
    'cubes': 'the terms are the cubes of the counting numbers',
    'cubes_run': 'the terms are consecutive perfect cubes',
    'nn': 'each term is a number raised to its own power',
    'n(n+1)': 'each term is a number multiplied by the next one',
    'n2+1': 'each term is a square plus one',
    'n2-1': 'each term is a square minus one',
    'n3-1': 'each term is a cube minus one',
    'n3+n2': 'each term is a cube plus the square of the same number',
    'factorial': 'the terms are the factorials',
    'triangular': 'the terms are the running totals 1, 1+2, 1+2+3 and so on',
    'odd': 'the terms are the odd numbers',
    'even': 'the terms are the even numbers',
    'primes': 'the terms are the prime numbers',
    'primes_run': 'the terms are consecutive prime numbers',
    'prime_sq': 'the terms are the squares of the primes',
    'odd_sq': 'the terms are the squares of the odd numbers',
    'ratio_run': 'the multipliers run 2, 3, 4 and so on',
    'two_aps': 'the odd places and the even places are two separate series',
    'affine2': 'each term is twice the one before plus a fixed number',
    'affine3': 'each term is three times the one before plus a fixed number',
    'affine4': 'each term is four times the one before plus a fixed number',
    'both_ap': 'the letter and the number both move by the same step',
    'paired': 'the letter follows one series and the number follows another',
    'num_letter': 'the number follows one series and the letter follows another',
}

RULE_AS = {
    'ap': 'প্ৰতিটো খোজত একেই ব্যৱধান যোগ হয়',
    'gp': 'প্ৰতিটো পদ আগৰ পদৰ একেই গুণিতক',
    'fib': 'প্ৰতিটো পদ তাৰ আগৰ দুটা পদৰ যোগফল',
    'diff_ap': 'ব্যৱধানবোৰ নিজেই একেই পৰিমাণে বাঢ়ে',
    'diff_ap_growing': 'ব্যৱধানবোৰ সমানে বাঢ়ে, সেয়ে ব্যৱধানৰ বৃদ্ধিও স্থিৰ',
    'diff_gp': 'প্ৰতিটো ব্যৱধান আগৰ ব্যৱধানৰ একেই গুণিতক',
    'alt_diff': 'ব্যৱধান দুটা মানৰ মাজত পাল পাতি সলনি হয়',
    'dd_alt': 'ব্যৱধান দুটা স্থিৰ পৰিমাণে পাল পাতি সলনি হয়',
    'diff_squares': 'ব্যৱধানবোৰ ক্ৰমিক পূৰ্ণবৰ্গ',
    'squares': 'পদবোৰ স্বাভাৱিক সংখ্যাৰ বৰ্গ',
    'squares_run': 'পদবোৰ ক্ৰমিক পূৰ্ণবৰ্গ',
    'cubes': 'পদবোৰ স্বাভাৱিক সংখ্যাৰ ঘন',
    'cubes_run': 'পদবোৰ ক্ৰমিক পূৰ্ণঘন',
    'nn': 'প্ৰতিটো পদ এটা সংখ্যাক তাৰ নিজৰ ঘাতলৈ তুলি পোৱা',
    'n(n+1)': 'প্ৰতিটো পদ এটা সংখ্যা আৰু তাৰ পিছৰ সংখ্যাৰ গুণফল',
    'n2+1': 'প্ৰতিটো পদ এটা বৰ্গৰ লগত এক যোগ কৰি পোৱা',
    'n2-1': 'প্ৰতিটো পদ এটা বৰ্গৰ পৰা এক বাদ দি পোৱা',
    'n3-1': 'প্ৰতিটো পদ এটা ঘনৰ পৰা এক বাদ দি পোৱা',
    'n3+n2': 'প্ৰতিটো পদ এটা ঘন আৰু সেই সংখ্যাৰ বৰ্গৰ যোগফল',
    'factorial': 'পদবোৰ ক্ৰমগুণিতক',
    'triangular': 'পদবোৰ ক্ৰমিক যোগফল 1, 1+2, 1+2+3 আদি',
    'odd': 'পদবোৰ অযুগ্ম সংখ্যা',
    'even': 'পদবোৰ যুগ্ম সংখ্যা',
    'primes': 'পদবোৰ মৌলিক সংখ্যা',
    'primes_run': 'পদবোৰ ক্ৰমিক মৌলিক সংখ্যা',
    'prime_sq': 'পদবোৰ মৌলিক সংখ্যাৰ বৰ্গ',
    'odd_sq': 'পদবোৰ অযুগ্ম সংখ্যাৰ বৰ্গ',
    'ratio_run': 'গুণকবোৰ 2, 3, 4 আদি ক্ৰমে বাঢ়ে',
    'two_aps': 'অযুগ্ম ঠাই আৰু যুগ্ম ঠাই দুটা সুকীয়া শ্ৰেণী',
    'affine2': 'প্ৰতিটো পদ আগৰ পদৰ দুগুণৰ লগত এটা স্থিৰ সংখ্যা',
    'affine3': 'প্ৰতিটো পদ আগৰ পদৰ তিনি গুণৰ লগত এটা স্থিৰ সংখ্যা',
    'affine4': 'প্ৰতিটো পদ আগৰ পদৰ চাৰি গুণৰ লগত এটা স্থিৰ সংখ্যা',
    'both_ap': 'আখৰ আৰু সংখ্যা দুয়ো একেই খোজেৰে আগবাঢ়ে',
    'paired': 'আখৰে এটা শ্ৰেণী আৰু সংখ্যাই আন এটা শ্ৰেণী অনুসৰণ কৰে',
    'num_letter': 'সংখ্যাই এটা শ্ৰেণী আৰু আখৰে আন এটা শ্ৰেণী অনুসৰণ কৰে',
}


def fmt(v):
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else ('%g' % float(v))


def gaps_text(seq, kind):
    g = [fmt(Fraction(b) - Fraction(a)) for a, b in zip(seq, seq[1:])]
    if kind == 'letter':
        return ', '.join(g)
    return ', '.join(g)


def work(kind, n, key):
    name = n['rules'][0][1] if 'rules' in n else kind
    if 'rules' in n:
        seq = n['seq']
        terms = ', '.join(fmt(x) for x in seq)
        gap = fmt(Fraction(n['rules'][0][2]) - Fraction(seq[-1]))
        if n['kind'] == 'letter':
            terms = ', '.join(A[int(x) - 1] for x in seq)
            pos = ', '.join('%s = %d' % (A[int(x) - 1], x) for x in seq)
            return ('In this series %s. The letters stand at %s, and the next term follows the same rule, so the answer is %s'
                    % (RULE_EN.get(name, 'the terms follow one rule'), pos, key),
                    'এই শ্ৰেণীত %s। আখৰবোৰৰ স্থান %s, আৰু পৰৱৰ্তী পদও একেই নিয়মেৰে যায়, সেয়ে উত্তৰ %s'
                    % (RULE_AS.get(name, 'পদবোৰ এটা নিয়মেৰে যায়'), pos, key))
        return ('In this series %s: the terms are %s and the steps between them are %s, so the next step gives %s'
                % (RULE_EN.get(name, 'the terms follow one rule'), terms, gaps_text(seq, 'number'), key),
                'এই শ্ৰেণীত %s: পদবোৰ %s আৰু তাৰ মাজৰ ব্যৱধান %s, সেয়ে পৰৱৰ্তী খোজে %s দিয়ে'
                % (RULE_AS.get(name, 'পদবোৰ এটা নিয়মেৰে যায়'), terms, gaps_text(seq, 'number'), key))
    if name == 'both_ap':
        pos = ', '.join('%s = %d' % (A[x - 1], x) for x in n['letters'])
        return ('The letters stand at %s and the numbers are %s, so both move %d place%s at each step and the next term is %s'
                % (pos, ', '.join(str(x) for x in n['nums']), n['d'], '' if abs(n['d']) == 1 else 's', key),
                'আখৰবোৰৰ স্থান %s আৰু সংখ্যাবোৰ %s, সেয়ে দুয়ো প্ৰতিটো খোজত %d ঠাই আগবাঢ়ে আৰু পৰৱৰ্তী পদ %s'
                % (pos, ', '.join(str(x) for x in n['nums']), n['d'], key))
    if 'lrule' not in n:
        return ('The letters and the numbers each follow their own rule, and together they give %s' % key,
                'আখৰ আৰু সংখ্যাই নিজৰ নিজৰ নিয়ম অনুসৰণ কৰে, দুয়ো মিলি %s দিয়ে' % key)
    lr, nr = n['lrule'], n['nrule']
    return ('The letters follow %s and the numbers follow %s, so the next term is %s'
            % (RULE_EN.get(lr[1], 'one rule'), RULE_EN.get(nr[1], 'another rule'), key),
            'আখৰবোৰে %s অনুসৰণ কৰে আৰু সংখ্যাবোৰে %s, সেয়ে পৰৱৰ্তী পদ %s'
            % (RULE_AS.get(lr[1], 'এটা নিয়ম'), RULE_AS.get(nr[1], 'আন এটা নিয়ম'), key))


def reject(kind, key, wrong, n):
    en, as_ = [], []
    if 'rules' in n and n['kind'] == 'number':
        seq = n['seq']
        last = Fraction(seq[-1])
        need = Fraction(n['rules'][0][2]) - last
        for o in wrong:
            t = o['en']
            try:
                v = Fraction(t)
            except Exception:
                en.append('%s is not a number in this series' % t)
                as_.append('%s এই শ্ৰেণীৰ সংখ্যা নহয়' % o['as'])
                continue
            en.append('%s would need a step of %s from %s, but the rule asks for %s'
                      % (t, fmt(v - last), fmt(last), fmt(need)))
            as_.append('%s ৰ বাবে %s ৰ পৰা %s খোজ লাগিব, কিন্তু নিয়মে %s বিচাৰে'
                       % (o['as'], fmt(last), fmt(v - last), fmt(need)))
        return '; '.join(en), ', '.join(as_)
    if 'rules' in n and n['kind'] == 'letter':
        seq = n['seq']
        last = int(seq[-1])
        need = int(n['rules'][0][2]) - last
        for o in wrong:
            t = o['en']
            if t not in A:
                en.append('%s is not a letter' % t)
                as_.append('%s আখৰ নহয়' % o['as'])
                continue
            v = A.index(t) + 1
            en.append('%s stands at %d, which would need a jump of %d from %s instead of %d'
                      % (t, v, v - last, A[last - 1], need))
            as_.append('%s ৰ স্থান %d, তাত %s ৰ পৰা %d খোজ লাগিব, %d নহয়'
                       % (o['as'], v, A[last - 1], v - last, need))
        return '; '.join(en), ', '.join(as_)
    return ('; '.join('%s does not follow the two rules' % o['en'] for o in wrong),
            ', '.join('%s দুয়ো নিয়মেৰে নিমিলে' % o['as'] for o in wrong))


def main():
    qs = json.load(open(F, encoding='utf8'))
    old = json.load(open('/tmp/b1143.json', encoding='utf8'))
    for i, (en, as_) in STEM_FIX.items():
        qs[i]['q']['en'] = en
        qs[i]['q']['as'] = as_
    # row 37: the extended prime run ends at 29, so the next term is 31, which was already an option
    qs[37]['correct'] = [o['en'] for o in qs[37]['options']].index('31')
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = S.solve(i, q['q']['en'], q['options'], q['options'][key]['en'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_w, as_w = work(kind, n, k_en)
        en_r, as_r = reject(kind, k_en, wrong, n)
        q['explanation'] = {'en': '%s. So the answer is %s. The other options fail: %s.' % (en_w, k_en, en_r),
                            'as': '%s। সেয়ে সঠিক বিকল্প %s। আন বিকল্পবোৰ নিমিলে: %s।' % (as_w, k_as, as_r)}
        texts.append(q['explanation']['en'])
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
    if dup:
        idx = collections.defaultdict(list)
        for j, x in enumerate(texts):
            idx[x].append(j)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()
