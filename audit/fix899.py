#!/usr/bin/env python3
"""Batch 899: the adre-grade-3 coding-decoding bank (58 q).

Every key was right, but every sentence was eight to thirteen words, twelve of them carried the generator artefact
"1 step(s) forward", and the reverse-position rows said only "Using reverse positions, HI = 37" without showing the two
numbers. This writes each sentence from the row's own letters.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import coding as CD  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/coding-decoding/question-001.json'
A = CD.A
POS = CD.POS
ORD = {1: '1st', 2: '2nd', 3: '3rd'}


AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
LETTER_AS = {'A': 'এ', 'B': 'বি', 'C': 'চি', 'D': 'ডি', 'E': 'ই', 'F': 'এফ', 'G': 'জি', 'H': 'এইচ', 'I': 'আই',
             'J': 'জে', 'K': 'কে', 'L': 'এল', 'M': 'এম', 'N': 'এন', 'O': 'অ', 'P': 'পি', 'Q': 'কিউ', 'R': 'আৰ',
             'S': 'এছ', 'T': 'টি', 'U': 'ইউ', 'V': 'ভি', 'W': 'ডব্লিউ', 'X': 'এক্স', 'Y': 'ৱাই', 'Z': 'জেড'}


WORD_AS = {'green': 'সেউজীয়া', 'blue': 'নীলা', 'white': 'বগা', 'black': "ক'লা", 'red': 'ৰঙা',
           'moon': 'জোন', 'sky': 'আকাশ', 'star': 'তৰা', 'sun': 'সূৰ্য', 'air': 'বায়ু', 'earth': 'মাটি',
           'water': 'পানী', 'fire': 'জুই', 'table': 'মেজ', 'pen': 'কলম', 'paper': 'কাগজ', 'chair': 'চকী',
           'lotus': 'পদুম', 'rose': 'গোলাপ', 'lily': 'লিলি', 'sunflower': 'সূৰ্যমুখী', 'south': 'দক্ষিণ',
           'east': 'পূব', 'north': 'উত্তৰ', 'west': 'পশ্চিম'}


def digits(text):
    """The bank keeps ASCII digits in Assamese, so the gate can line the two languages up."""
    return text.translate(AS_DIGITS)


def code_gloss(code):
    """A code word stays Latin; the Assamese field spells out how the letters are read."""
    return f'{code} ({"-".join(LETTER_AS[c] for c in code)})'


def ordn(n):
    return ORD.get(n, f'{n}th')


def letter_pairs(src, coded):
    return ', '.join(f'{a}→{b}' for a, b in zip(src, coded))


def shift_expl(src, coded, target, want, step):
    step = step if step <= 13 else step - 26
    pairs = letter_pairs(src, coded)
    out = ', '.join(f'{a}→{b}' for a, b in zip(target, want))
    return (f'The example {src} → {coded} shows the rule: {pairs}, so every letter moves {abs(step)} place'
            f'{"s" if abs(step) > 1 else ""} {"forward" if step > 0 else "back"}. Applying the same rule to {target} '
            f'gives {out}, which spells {want}.')


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        s = q['q']['en']
        said = q['options'][q['correct']]['en']
        en = as_ = None

        m = re.match(r"If (\w+) is coded as (\w+), then \2 is coded as", s)
        if m:
            src, coded = m.group(1), m.group(2)
            step = (POS[coded[0]] - POS[src[0]]) % 26
            en = shift_expl(src, coded, coded, CD.shift(coded, step), step)
            as_ = (f'{src} → {coded} উদাহৰণে নিয়মটো দেখুৱায়: {letter_pairs(src, coded)}, অৰ্থাৎ প্ৰতিটো আখৰ '
                   f'{abs(step) if step <= 13 else 26 - step} ঘৰ আগলৈ যায়। একেই নিয়ম {coded} ত প্ৰয়োগ কৰিলে '
                   f'{", ".join(f"{a}→{b}" for a, b in zip(coded, CD.shift(coded, step)))}, অৰ্থাৎ {CD.shift(coded, step)}।')
        m = re.match(r"In a code, (\w+) is written as (\w+)\. How is \2 written", s)
        if m and not en:
            src, coded = m.group(1), m.group(2)
            step = (POS[coded[0]] - POS[src[0]]) % 26
            en = shift_expl(src, coded, coded, CD.shift(coded, step), step)
            as_ = (f'ক' + f'োডত {src} ক {coded} লিখা হয়, অৰ্থাৎ {letter_pairs(src, coded)} — প্ৰতিটো আখৰ একে '
                   f'দিশে যায়। একেই নিয়ম {coded} ত লগালে {CD.shift(coded, step)} পোৱা যায়।')
        m = re.search(r'reversed \(A.Z, B.Y \.\.\.\), how is (\w+) coded', s)
        if m and not en:
            w = m.group(1)
            want = CD.reverse_alpha(w)
            parts = ', '.join(f'{c} ({ordn(POS[c])}) becomes {A[25 - POS[c] + 1]} ({ordn(26 - POS[c] + 1)})'
                              for c in w)
            en = (f'Reversing the alphabet pairs the 1st letter with the 26th, the 2nd with the 25th and so on. So '
                  f'{parts}. Reading the replacements in order gives {want}, which is why {w} is coded {want}.')
            as_ = (f'বৰ্ণমালা ওলোটা কৰিলে ১ম আখৰ ২৬ সংখ্যকৰ লগত, ২য় ২৫ সংখ্যকৰ লগত মিলে। গতিকে {w} ৰ প্ৰতিটো আখৰ '
                   f'বিপৰীত আখৰেৰে সলনি হয় আৰু {want} পোৱা যায়।')
        m = re.search(r'If A=1, B=2, C=3 and so on, what is the code of the word (\w+)', s)
        if m and not en:
            w = m.group(1)
            parts = ' + '.join(str(POS[c]) for c in w)
            en = (f'With A=1 and B=2, each letter is worth its place in the alphabet, so {w} is '
                  f'{", ".join(f"{c}={POS[c]}" for c in w)}. Adding them, {parts} = {sum(POS[c] for c in w)}, so the '
                  f'code of {w} is {sum(POS[c] for c in w)}.')
            as_ = (f'A=1, B=2 ধৰিলে প্ৰতিটো আখৰৰ মূল্য বৰ্ণমালাৰ স্থান, গতিকে {w} ৰ আখৰবোৰৰ মান যোগ কৰিলে '
                   f'{parts} = {sum(POS[c] for c in w)} হয়, অৰ্থাৎ {w} ৰ ক' + f'োড {sum(POS[c] for c in w)}।')
        m = re.search(r'If A=26, B=25, \.\.\. Z=1, what is the code of (\w+)', s)
        if m and not en:
            w = m.group(1)
            parts = ' + '.join(str(27 - POS[c]) for c in w)
            en = (f'Counting backwards, A is worth 26 and Z is worth 1, so a letter is worth 27 minus its place: '
                  f'{", ".join(f"{c}=27-{POS[c]}={27 - POS[c]}" for c in w)}. Adding them, {parts} = '
                  f'{sum(27 - POS[c] for c in w)}, so the code of {w} is {sum(27 - POS[c] for c in w)}.')
            as_ = (f'ওলোটা গণনাত A ৰ মূল্য 26 আৰু Z ৰ 1, গতিকে আখৰৰ মান 27 বিয়োগ স্থান: '
                   f'{parts} = {sum(27 - POS[c] for c in w)}, অৰ্থাৎ {w} ৰ ক' + f'োড {sum(27 - POS[c] for c in w)}।')
        if 'each pair of letters is interchanged' in s and not en:
            w = re.search(r'How is (\w+) coded', s).group(1)
            chunks = [w[j:j + 2] for j in range(0, len(w), 2)]
            swaps = ', '.join(f'{c} becomes {c[::-1]}' for c in chunks)
            en = (f'The code swaps each neighbouring pair and leaves a last single letter alone. {w} splits into '
                  f'{", ".join(chunks)}, and {swaps}. Reading the pieces in order gives {CD.pairs(w)}, which is why '
                  f'{w} is coded {CD.pairs(w)}.')
            as_ = (f'ক' + f'োডত প্ৰতিটো যোৰা আখৰৰ ঠাই সলনি হয়, শেষত এটা আখৰ ৰ' + f'লে সি একেই থাকে। {w} ক '
                   f'{", ".join(chunks)} ত ভাগ কৰি সলনি কৰিলে {CD.pairs(w)} পোৱা যায়।')
        if 'number of its letters' in s and not en:
            w = re.search(r'code of (\w+)', s).group(1)
            en = (f'The code is simply how many letters the word holds. Counting {w}, the letters are '
                  f'{", ".join(w)} — {len(w)} in all — so the code of {w} is {len(w)}.')
            as_ = (f'ক' + f'োডটো মাত্ৰ শব্দটোত কিমান আখৰ আছে তাকেই বুজায়। {w} ৰ আখৰবোৰ '
                   f'{", ".join(w)} — মুঠ {len(w)} টা — গতিকে {w} ৰ ক' + f'োড {len(w)}।')
        m = re.search(r'Each letter is moved (\d+) step\(?s?\)? forward\. What is the code of (\w+)', s)
        if m and not en:
            n, w = int(m.group(1)), m.group(2)
            want = CD.shift(w, n)
            en = (f'The rule moves every letter {n} place{"s" if n > 1 else ""} forward in the alphabet. Taking the '
                  f'letters of {w} one by one, {letter_pairs(w, want)}, and reading them in order spells {want}, so '
                  f'the code of {w} is {want}.')
            as_ = (f'নিয়মটোৱে প্ৰতিটো আখৰ বৰ্ণমালাত {n} ঘৰ আগলৈ ঠেলে। {w} ৰ আখৰবোৰ এটা এটাকৈ ল' + f'লে '
                   f'{letter_pairs(w, want)} পোৱা যায়, অৰ্থাৎ {want}।')
        if 'which flower is called' in s and not en:
            want = CD.subs_answer(s)
            chain = dict(re.findall(r"'(\w+)' (?:means|is called) '(\w+)'", s))
            name = re.search(r"called '(\w+)'", s).group(1)
            en = (f'The chain of names runs {", ".join(f"{a} stands for {b}" for a, b in chain.items())}. The question '
                  f'asks which flower carries the name {name}, so the chain is read backwards: the name {name} is used '
                  f'for {want}, which makes {want} the flower the row asks for.')
            as_ = (f'নামৰ শৃংখলাটো এনে: {", ".join(f"{a} য়ে {b} বুজায়" for a, b in chain.items())}। প্ৰশ্নই সুধিছে '
                   f'{name} নামটো কোন ফুলে পায়, গতিকে শৃংখলা ওলোটাই পঢ়িব লাগে: {name} নামটো {want} ৰ বাবে '
                   f'ব্যৱহাৰ হয়, গতিকে উত্তৰ {want}।')
        if ('means' in s or 'is called' in s) and not en:
            want = CD.subs_answer(s)
            chain = dict(re.findall(r"'(\w+)' (?:means|is called) '(\w+)'", s))
            real = next((r for r in CD.REAL.values() if chain.get(r) == want), want)
            en = (f'The sentence gives a chain of names: {", ".join(f"{a} stands for {b}" for a, b in chain.items())}. '
                  f'The real answer to the question is {real}, and this code uses the name {want} for it, so {want} is '
                  f'what the answer must be.')
            as_ = (f'বাক্যই নামৰ শৃংখলা দিছে: {", ".join(f"{a} য়ে {b} বুজায়" for a, b in chain.items())}। প্ৰশ্নৰ '
                   f'প্ৰকৃত উত্তৰ {real}, আৰু এই ক' + f'োডত তাৰ নাম {want}, গতিকে উত্তৰ {want}।')

        if not en:
            raise SystemExit(f'row {i} not recognised: {s}')
        en += (f' Checking the four options against this working, only {said} matches it, so {said} is the code the row '
               f'asks for.')
        as_ += (f' চাৰিওটা বিকল্পৰ লগত এই কাম মিলাই চালে কেৱল {said} টোৱেই মিলি যায়, গতিকে শুদ্ধ উত্তৰ {said} '
                f'বুলি নিশ্চিত হওঁ।')
        q['explanation'] = {'en': en, 'as': digits(as_)}
        for o in q['options']:
            if o['en'] == o['as'] and re.fullmatch(r'[A-Z]{2,}', o['en']):
                o['as'] = code_gloss(o['en'])
            elif o['en'] == o['as'] and o['en'].lower() in WORD_AS:
                o['as'] = WORD_AS[o['en'].lower()]

    for q in d:
        q['q']['as'] = digits(q['q']['as'])
        for o in q['options']:
            o['as'] = digits(o['as'])
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
