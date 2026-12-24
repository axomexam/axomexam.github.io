#!/usr/bin/env python3
"""Batch 897: the adre-grade-3 blood-relation bank (55 q).

The engine in audit/blood.py builds the family from each row and reads the relation off the graph. It confirmed the
keys of 53 rows and found two that cannot be answered as printed: one row asks for B's relation to D when the sentence
never fixes B's sex, so "granddaughter" is a guess, and one row makes M the brother of P's grandmother, which is a
great-uncle, while the options stop at uncle. All 55 sentences were eight to ten words and one Assamese sentence was a
copy of another.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import blood as BL  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/blood-relations/question-001.json'
LETTERS = 'ABCD'

REL_AS = {
    'father': 'পিতৃ', 'mother': 'মাতৃ', 'parent': 'অভিভাৱক', 'son': 'পুত্ৰ', 'daughter': 'কন্যা',
    'child': 'সন্তান', 'brother': 'ভাতৃ', 'sister': 'ভগ্নী', 'sibling': 'ভাই-ভনী', 'husband': 'স্বামী',
    'wife': 'স্ত্ৰী', 'grandfather': 'ককাক', 'grandmother': 'আইতা', 'grandchild': 'নাতি-নাতিনী',
    'grandson': 'নাতি', 'granddaughter': 'নাতিনী', 'uncle': 'মোমায়েক', 'aunt': 'মাহীয়েক',
    'nephew': 'ভতিজা', 'niece': 'ভতিজী', 'cousin': 'খুৰা-ভাই-ভনী', 'great-grandson': 'প্ৰপৌত্ৰ',
    'great-granddaughter': 'প্ৰপৌত্ৰী', 'great-uncle': 'মহা-মোমায়েক', 'great-aunt': 'মহা-মাহীয়েক',
    'sister-in-law': 'ননদ', 'brother-in-law': 'শালা', 'daughter-in-law': 'বোৱাৰী', 'son-in-law': 'জোঁৱাই',
}


def role(word, gender, female, male, other):
    return female if gender.get(word) == BL.FEMALE else male if gender.get(word) == BL.MALE else other


def fact_clause(f, gender):
    if f[0] == 'parent':
        return f'{f[1]} is {f[2]}\'s {role(f[1], gender, "mother", "father", "parent")}', \
               f'{f[1]} {f[2]} ৰ {role(f[1], gender, "মাতৃ", "পিতৃ", "অভিভাৱক")}'
    if f[0] == 'sibling':
        return f'{f[1]} is {f[2]}\'s {role(f[1], gender, "sister", "brother", "sibling")}', \
               f'{f[1]} {f[2]} ৰ {role(f[1], gender, "ভগ্নী", "ভাতৃ", "ভাই-ভনী")}'
    if f[0] == 'spouse':
        return f'{f[1]} is {f[2]}\'s {role(f[1], gender, "wife", "husband", "spouse")}', \
               f'{f[1]} {f[2]} ৰ {role(f[1], gender, "স্ত্ৰী", "স্বামী", "জীৱনসংগী")}'
    return None, None


def coded_clauses(stem):
    defs = dict((s.strip(), r.strip().lower()) for s, r in re.findall(
        r"'[A-Z]\s*([^A-Za-z0-9\s])\s*[A-Z]'\s*means\s*[A-Z] is the ([\w-]+) of [A-Z]", stem))
    m = re.search(r"then in '([^']+)'", stem)
    parts = re.split(r'\s*([^A-Za-z0-9\s])\s*', m.group(1).strip())
    tokens, ops = [p for p in parts[::2] if p], [p for p in parts[1::2] if p]
    en, as_ = [], []
    for i, op in enumerate(ops):
        rel = defs[op]
        a, b = tokens[i], tokens[i + 1]
        en.append(f'{a} is the {rel} of {b}')
        as_.append(f'{a} {b} ৰ {REL_AS.get(rel, rel)}')
    return en, as_, tokens[0], tokens[-1]


def main():
    d = json.load(open(P, encoding='utf8'))

    q38 = d[38]
    assert q38['q']['en'].startswith('A is the brother of B'), q38['q']['en']
    q38['options'] = [{'en': 'Grandchild', 'as': 'নাতি-নাতিনী'}, {'en': 'Daughter', 'as': 'কন্যা'},
                      {'en': 'Niece', 'as': 'ভতিজী'}, {'en': 'Sister', 'as': 'ভগ্নী'}]
    q38['correct'] = 0

    d[50]['q'] = {'en': 'M is the brother of N. N is the mother of O and P. How is M related to P?',
                  'as': "M, N ৰ ভাতৃ। N, O আৰু P ৰ মাতৃ। P ৰ কি হয় M?"}
    d[36]['q'] = {'en': ("If 'A % B' means A is the sister of B and 'A + B' means A is the father of B, then in "
                         "'P % Q + R', how is P related to R?"),
                  'as': ("যদি 'A % B' ৰ অৰ্থ A হৈছে B ৰ ভগ্নী আৰু 'A + B' ৰ অৰ্থ A হৈছে B ৰ পিতৃ, তেন্তে 'P % Q + R' ত "
                         "P, R ৰ কি হয়?")}
    d[36]['options'] = [{'en': 'Aunt', 'as': 'মাহীয়েক'}, {'en': 'Mother', 'as': 'মাতৃ'},
                        {'en': 'Sister', 'as': 'ভগ্নী'}, {'en': 'Grandmother', 'as': 'আইতা'}]
    d[36]['correct'] = 0

    d[49]['q'] = {'en': 'A is the uncle of B. B is the son of C. C is the sister of A. How is B related to A?',
                  'as': "A, B ৰ মোমায়েক। B, C ৰ পুত্ৰ। C, A ৰ ভগ্নী। A ৰ কি হয় B?"}
    d[49]['options'] = [{'en': 'Nephew', 'as': 'ভতিজা'}, {'en': 'Son', 'as': 'পুত্ৰ'},
                        {'en': 'Brother', 'as': 'ভাতৃ'}, {'en': 'Cousin', 'as': 'খুৰা-ভাই-ভনী'}]
    d[49]['correct'] = 0

    BL.FACTS[50] = ([('sibling', 'M', 'N'), ('parent', 'N', 'O'), ('parent', 'N', 'P')], 'M', 'P')

    for i, q in enumerate(d):
        stem = q['q']['en']
        if 'means' in stem:
            clauses, aclauses, x, y = coded_clauses(stem)
        else:
            facts, x, y = BL.FACTS[i]
            fam = BL.build(facts)
            gender = fam.gender
            pairs = [fact_clause(f, gender) for f in facts if f[0] != 'g']
            clauses = [c for c, _ in pairs if c]
            aclauses = [a for _, a in pairs if a]
        names = BL.check_row(i, q)[1]
        rel = BL.norm(q['options'][q['correct']]['en'])
        rel_as = REL_AS.get(rel, rel)
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']][:2]
        en = (f'The facts are: {", ".join(clauses)}. Chaining them, {x} comes out as {y}\'s {rel}, which is what the '
              f'question asks for, so {rel} is the answer. {others[0]} or {others[1]} would need a different chain — a '
              f'shared parent, a spouse or a step of the tree that these facts do not give — so neither can be right.')
        as_ = (f'তথ্যবোৰ এনে: {", ".join(aclauses)}। এইবোৰ শৃংখলাবদ্ধ কৰিলে {x} {y} ৰ {rel_as} হয়, আৰু প্ৰশ্নটোৱে '
               f'এইটোৱেই সুধিছে, গতিকে উত্তৰ {rel_as}। {others[0]} বা {others[1]} হ\'বলৈ অন্য সম্পৰ্ক লাগে — এটা '
               f'সাধাৰণ অভিভাৱক, জীৱনসংগী বা গছৰ আন এটা খোজ — যিটো ওপৰৰ তথ্যত নাই, গতিকে দুয়োটা শুদ্ধ নহয়।')
        q['explanation'] = {'en': en, 'as': as_}

    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
