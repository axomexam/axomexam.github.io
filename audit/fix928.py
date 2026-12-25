"""Batch 927, part A: rows 0-59 of the adre-grade-4 articles-and-determiners bank (159 q in all).

Only the rows present in audit/facts927a.py are rewritten, so the file can be rebuilt in parts. Part A is the a/an
half and the first "the" rows; every sentence names the sound rule and reads the sentence back as its own check.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import facts928a as A
import facts928d as D
import facts928b as B
import facts928b as B
import facts928c as C  # noqa: E402
import extra928a as XA
import extra928d as XD
import extra928b as XB
import extra928c as XC  # noqa: E402
import extra928a as XA
import extra928d as XD
import extra928b as XB
import extra928c as XC  # noqa: E402
import extra928a as XA
import extra928d as XD
import extra928b as XB
import extra928c as XC  # noqa: E402
import extra928a as XA
import extra928d as XD
import extra928b as XB
import extra928c as XC  # noqa: E402
import render  # noqa: E402

P = 'data/exams/adre-grade-4/general-english/grammar/parts-of-speech/question-001.json'

GLOSS = {}
UNITS = [(r'^(\d+) years$', r'\1 বছৰ')]


def to_assamese(unit_text):
    if unit_text in GLOSS:
        return GLOSS[unit_text]
    for pat, rep in UNITS:
        if re.match(pat, unit_text):
            return re.sub(pat, rep, unit_text)
    return unit_text


def stem_units(text):
    return text


class Merged:
    FACTS = {**A.FACTS, **B.FACTS, **C.FACTS, **D.FACTS}
    STEMS = {**A.STEMS, **B.STEMS, **C.STEMS, **D.STEMS}
    OPTIONS = {**A.OPTIONS, **B.OPTIONS, **C.OPTIONS, **D.OPTIONS}


class Extra:
    EXTRA = {**XA.EXTRA, **XB.EXTRA, **XC.EXTRA, **XD.EXTRA}


F, X = Merged, Extra


def main():
    d = json.load(open(P, encoding='utf8'))
    missing = [i for i in range(len(d)) if i not in F.FACTS]
    if missing:
        print(f'part run: {len(missing)} rows left for a later part, first {missing[:8]}')
    for i in sorted(F.FACTS):
        q = d[i]
        en, as_ = F.FACTS[i]
        if i in F.STEMS:
            en_stem, as_stem = F.STEMS[i]
            q['q'] = {'en': en_stem, 'as': as_stem}
        if i in F.OPTIONS:
            q['options'] = [{'en': en_o, 'as': as_o} for en_o, as_o in F.OPTIONS[i]]
        if i in X.EXTRA:
            en = en + ' ' + X.EXTRA[i][0]
            as_ = as_ + ' ' + X.EXTRA[i][1]
        answer_en = q['options'][q['correct']]['en']
        answer_as = q['options'][q['correct']].get('as') or answer_en
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        as_text = (f'{as_} গতিকে উত্তৰ — {answer_as}। বাকী তিনিটা — ' + ', '.join(others[:2]) + ' আৰু ' +
                   others[2] + ' — ওপৰৰ নিয়ম বা গণনাৰ লগত নিমিলে, গতিকে সেয়া বাদ পৰে।')
        q['explanation'] = {'en': f'{en} The answer, therefore, is {answer_en}.', 'as': as_text}
        q['q']['as'] = stem_units(q['q']['as'])
        for o in q['options']:
            mapped = to_assamese(o['en'])
            if mapped != o['en'] or not o.get('as') or o['as'] == o['en']:
                o['as'] = mapped
    render.save(P, d)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(F.FACTS)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')
    print('sample stem:', d[0]['q']['as'], '|', [o['as'] for o in d[0]['options']])


if __name__ == '__main__':
    main()
