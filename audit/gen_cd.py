#!/usr/bin/env python3
"""Build explanations for the coding-decoding bank from each row's own rule and letters."""
import json
import re

qs = json.load(open('/tmp/b1355w.json', encoding='utf8'))


def sh(w, k):
    return ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in w)


def atb(w):
    return ''.join(chr(90 - (ord(c) - 65)) for c in w)


def step_of(w, tgt):
    """Return the uniform shift, with sign, that turns tgt into w, else None."""
    for k in list(range(1, 26)) + [-n for n in range(1, 26)]:
        if sh(tgt, k) == w:
            return k
    return None


def pl(k):
    return 'place' if abs(k) == 1 else 'places'


def why_generic(w, tgt, rule_k, kind='shift'):
    k = step_of(w, tgt)
    if k:
        way = 'forward' if k > 0 else 'backward'
        as_way = 'আগ' if k > 0 else 'পিছ'
        if kind == 'shift':
            return (f'{w} moves every letter {abs(k)} {pl(k)} {way}, but the rule moves them {abs(rule_k)}',
                    f'{w} এ প্ৰতিটো আখৰ {abs(k)} ঠাই {as_way}লৈ নিয়ে, নিয়মে {abs(rule_k)} লৈ নিয়ে')
        if kind == 'atbash':
            return (f'{w} moves every letter {abs(k)} {pl(k)} {way}, but the rule pairs each letter with the far end '
                    f'of the alphabet',
                    f'{w} এ প্ৰতিটো আখৰ {abs(k)} ঠাই {as_way}লৈ নিয়ে, নিয়মে বিপৰীত মূৰৰ আখৰ দিয়ে')
        return (f'{w} shifts every letter {abs(k)} {pl(k)} {way}, but the rule only turns the word around',
                f'{w} এ প্ৰতিটো আখৰ {abs(k)} ঠাই {as_way}লৈ নিয়ে, নিয়মে কেৱল শব্দটো ওলোটায়')
    if w == tgt[::-1]:
        return f'{w} turns the word around instead', f'{w} এ শব্দটো ওলোটায়'
    if w == atb(tgt):
        return f'{w} pairs each letter with the far end of the alphabet', f'{w} এ আখৰবোৰক বিপৰীত মূৰৰ আখৰ দিয়ে'
    if w == tgt:
        return f'{w} leaves the word as it stands', f'{w} এ শব্দটো সলনি নকৰে'
    return f'{w} follows no step the example allows', f'{w} এ উদাহৰণৰ কোনো খাপ মানি চলা নাই'


out = {}
for i, q in enumerate(qs):
    en = q['q']['en']
    key = q['options'][q['correct']]['en']
    wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    m = re.search(r'[Hh]ow is ([A-Z]+) (?:written|coded)', en)
    tgt = m.group(1) if m else re.search(r'then ([A-Z]+) is', en).group(1)
    why, why_as = [], []

    if 'first letter is moved one step' in en:
        pairs = ', '.join(f'{c}+{n + 1}={sh(c, n + 1)}' for n, c in enumerate(tgt[:4]))
        fact = (f'The step grows with the place of the letter: the first moves 1, the second 2, the third 3, and so on. '
                f'For {tgt} that gives {pairs}, which is {key}.')
        fact_as = (f'আখৰৰ স্থান অনুসৰি খাপ বাঢ়ে: প্ৰথমে 1, দ্বিতীয়ত 2, তৃতীয়ত 3 ঠাই। {tgt} ৰ বাবে {pairs}, '
                   f'অৰ্থাৎ {key}।')
        for w in wrongs:
            k = step_of(w, tgt)
            if k:
                why.append(f'{w} shifts every letter by one fixed {abs(k)}-place step, but the step has to grow '
                           f'with the place')
                why_as.append(f'{w} এ সকলো আখৰত একেই {abs(k)} ঠাইৰ খাপ দিয়ে, কিন্তু খাপ বাঢ়িব লাগে')
            else:
                d = why_generic(w, tgt, 1)
                why.append(d[0])
                why_as.append(d[1])
    elif re.search(r'coded as \d', en):
        pairs = ', '.join(f'{c}={ord(c) - 64}' for c in tgt)
        fact = (f'Each letter is replaced by its place in the alphabet, so {pairs}. The code of {tgt} is therefore '
                f'{key}.')
        fact_as = (f'প্ৰতিটো আখৰক বৰ্ণমালাত তাৰ স্থানৰ সংখ্যাৰে সলনি কৰা হয়, গতিকে {pairs}। সেয়ে {tgt} ৰ সংকেত '
                   f'{key}।')
        for w in wrongs:
            spelled = ''.join(chr(int(n) + 64) if n.isdigit() and 1 <= int(n) <= 26 else '?' for n in w.split('-'))
            why.append(f'{w} reads back as {spelled}, not {tgt}')
            why_as.append(f'{w} উলটি পঢ়িলে {spelled} হয়, {tgt} নহয়')
    elif 'interchanged' in en:
        fact = (f'Only the first two letters trade places and the rest keep their order, so {tgt} becomes {key}.')
        fact_as = (f'কেৱল প্ৰথম দুটা আখৰৰ ঠাই সলনি হয়, বাকী আখৰৰ ক্ৰম একেই থাকে, গতিকে {tgt} ৰ পৰা {key} হয়।')
        for w in wrongs:
            if w == tgt[::-1]:
                why.append(f'{w} turns the whole word around, which moves letters the rule leaves alone')
                why_as.append(f'{w} এ গোটেই শব্দ ওলোটায়, নিয়মে যিটো নকৰে')
            elif w == tgt:
                why.append(f'{w} is the word untouched, so no swap took place')
                why_as.append(f'{w} এ শব্দটো সলনি নহয়, অৰ্থাৎ ঠাই সলনি হোৱা নাই')
            else:
                why.append(f'{w} moves letters past the first two, which the rule never touches')
                why_as.append(f'{w} এ প্ৰথম দুটাত বাদে আন আখৰো লৰায়, নিয়মে যিটো নকৰে')
    elif 'reverse order' in en:
        fact = (f'The word is written from the last letter to the first, so {tgt[-1]} comes first and {tgt[0]} last, '
                f'which gives {key}.')
        fact_as = (f'শব্দটো শেষৰ আখৰৰ পৰা আৰম্ভ কৰি লিখা হয়, গতিকে {tgt[-1]} প্ৰথমে আৰু {tgt[0]} শেষত পৰে, '
                   f'অৰ্থাৎ {key}।')
        for w in wrongs:
            if w == tgt[1] + tgt[0] + tgt[2:]:
                why.append(f'{w} swaps only the first two letters and leaves the order of the rest intact')
                why_as.append(f'{w} এ কেৱল প্ৰথম দুটা আখৰৰ ঠাই সলনি কৰে, বাকী ক্ৰম একেই ৰাখে')
            else:
                d = why_generic(w, tgt, 1)
                why.append(d[0])
                why_as.append(d[1])
    elif 'A is written as Z' in en:
        pairs = ', '.join(f'{c}->{atb(c)}' for c in tgt)
        fact = (f'A is paired with Z, B with Y, so each letter takes the letter the same distance from the other end of '
                f'the alphabet. For {tgt}: {pairs}, which is {key}.')
        fact_as = (f'A ৰ লগত Z, B ৰ লগত Y মিলে, অৰ্থাৎ প্ৰতিটো আখৰে আনটো মূৰৰ পৰা সমান দূৰত থকা আখৰ লয়। '
                   f'{tgt} ৰ বাবে {pairs}, অৰ্থাৎ {key}।')
        for w in wrongs:
            d = why_generic(w, tgt, 1, 'atbash')
            why.append(d[0])
            why_as.append(d[1])
    else:
        ex = re.search(r'([A-Z]+) is (?:written|coded) as ([A-Z]+)', en)
        if ex:
            a, b = ex.group(1), ex.group(2)
            k = (ord(b[0]) - ord(a[0])) % 26
            pairs = ', '.join(f'{x}->{y}' for x, y in zip(a[:3], b[:3]))
            fact = (f'In the example {a} becomes {b}, so every letter moves {k} {pl(k)} forward ({pairs}). The same '
                    f'step turns {tgt} into {key}.')
            fact_as = (f'উদাহৰণত {a} ৰ পৰা {b} হয়, গতিকে প্ৰতিটো আখৰ {k} ঠাই আগবাঢ়ে ({pairs})। একেই খাপে '
                       f'{tgt} ক {key} কৰে।')
        else:
            k = next(n for n in range(1, 26) if sh(tgt, n) == key)
            pairs = ', '.join(f'{c}->{sh(c, k)}' for c in tgt[:3])
            fact = (f'The rule moves every letter {k} {pl(k)} forward in the alphabet ({pairs}), so {tgt} becomes '
                    f'{key}.')
            fact_as = (f'নিয়মে প্ৰতিটো আখৰ {k} ঠাই আগবঢ়ায় ({pairs}), গতিকে {tgt} ৰ পৰা {key} হয়।')
        for w in wrongs:
            d = why_generic(w, tgt, k)
            why.append(d[0])
            why_as.append(d[1])

    out[str(i)] = (fact, '; '.join(why) + '.', fact_as, ', '.join(why_as) + '।')

json.dump(out, open('audit/expl-cd-1355.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct facts', len(set(v[0] for v in out.values())))
for i in ('38', '54', '62', '30'):
    print(i, '|', out[i][0])
    print('   ', out[i][1])
    print('   AS:', out[i][2])
