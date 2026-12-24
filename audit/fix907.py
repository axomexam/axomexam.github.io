#!/usr/bin/env python3
"""Batch 907: the adre-grade-3 syllogism bank (56 q).

The keys of this bank hold up: a model check agrees with 55 of the 56. What is wrong is the writing. One row leaned on a
"may not fly" conclusion, which is a claim about possibility rather than a syllogism, and it was the single row the
checker could not support. Every other sentence was a single line of ten to fifteen words that announced the answer
without showing which statement forces which conclusion. This rewrites all 56 sentences from the row's own words: the
two statements are quoted, the term that ties them together is named, and each conclusion is said to follow, or to be
free because neither statement reaches the term it brings in.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import syllogism as SY  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/syllogism/question-001.json'

FIX_25 = ('Some birds cannot fly.', 'All penguins are birds.',
          ['Some birds are penguins.', 'No penguin can fly.'])


def raw(clause):
    """The same split the checker makes, but keeping the words as they are printed."""
    c = clause.strip().rstrip('.').strip()
    quant = 'is'
    for prefix, q in (('All ', 'all'), ('Some ', 'some'), ('No ', 'no')):
        if c.startswith(prefix):
            quant, c = q, c[len(prefix):]
            break
    m = re.match(r'^(.*?)\s+(are not|is not|are|is)\s+(.+)$', c)
    if m:
        return ('some-not' if m.group(2).endswith('not') else quant, m.group(1).strip(), m.group(3).strip())
    m = re.match(r'^(.*?)\s+(.+)$', c)
    return quant, m.group(1).strip(), m.group(2).strip()


def noun(pred):
    """The noun at the heart of a predicate: "are honest" and "have legs" give honest and legs."""
    p = re.sub(r'^(a|an|the)\s+', '', pred.strip())
    p = re.sub(r'^who\s+', '', p)
    for lead in ('are ', 'is ', 'have ', 'has ', 'can ', 'cannot '):
        if p.startswith(lead):
            return p[len(lead):]
    return p


def plural(w):
    return (w.startswith('things that') or w.endswith('people')
            or (w.endswith('s') and not w.endswith('ss')))


def art(w):
    return 'an' if w[:1].lower() in 'aeiou' else 'a'


def np(w):
    """A noun phrase with the right article and number: "a rose", "plants"."""
    return w if plural(w) else f'{art(w)} {w}'


def be(w):
    return 'are' if plural(w) else 'is'


def failure(con_raw):
    """The case a failing conclusion leaves open, phrased to follow "a case where"."""
    quant, subj, pred = con_raw
    s, p = noun(subj), noun(pred)
    if quant == 'all':
        return f'some {s} {be(s)} not {np(p)}'
    if quant == 'some':
        return f'no {s} {be(s)} {p}'
    if quant == 'no':
        return f'{np(s)} also {p}' if p != noun(pred) or pred.split()[0] in (
            'make', 'makes', 'have', 'has', 'can', 'cannot', 'eat', 'eats', 'reach', 'reaches') else \
            f'{np(s)} {be(s)} also {np(p)}'
    if quant == 'some-not':
        return f'every {s} {be(s)} {np(p)}'
    if quant == 'is':
        return f'{subj.lower() if subj.lower().startswith("this") else subj} is not {np(p)}'
    raise ValueError(quant)


def shared_raw(pre_a, pre_a_raw, pre_b):
    """The term the two statements have in common, as it is printed in the first of them."""
    for i in (1, 2):
        for j in (1, 2):
            if pre_a[i] and pre_a[i] == pre_b[j]:
                return pre_a_raw[i]
    return pre_a_raw[2]


def explain(pre_a, pre_a_raw, pre_b, con_raw, follows):
    tie = noun(shared_raw(pre_a, pre_a_raw, pre_b))
    if follows:
        en = (f'it follows, because the two statements meet at {tie} and together they force the conclusion whenever '
              f'both of them are true')
        as_ = (f'ই ওলায়, কাৰণ দুয়োটা বিবৃতি {tie} ত মিলে আৰু দুয়োটা সঁচা হ\'লে তেওঁলোকে সিদ্ধান্তটো বাধ্য কৰে')
    else:
        en = (f'it does not follow, because the statements meet only at {tie} and never join {noun(con_raw[1])} to '
              f'{noun(con_raw[2])}; a case where {failure(con_raw)} is still allowed')
        as_ = (f'ই নোলায়, কাৰণ বিবৃতি দুটা কেৱল {tie} ত মিলে, {noun(con_raw[1])} আৰু {noun(con_raw[2])} ক '
               f'একেলগে নধৰে, গতিকে এনে অৱস্থাও এৰি দিয়ে য\'ত {failure(con_raw)}')
    return en, as_


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        stem = q['q']['en']
        if i == 25:
            s1, s2, cons = FIX_25
            stem = f'Statements: {s1} {s2} Conclusions: I. {cons[0]} II. {cons[1]} Which conclusion follows?'
            q['q']['en'] = stem
            q['q']['as'] = f'বিবৃতি: {s1} {s2} সিদ্ধান্ত: I. {cons[0]} II. {cons[1]} কোনটো সিদ্ধান্ত ওলায়?'
        premises_text, conclusions_text = SY.split_parts(stem)
        pre = [SY.parse_clause(p) for p in premises_text]
        cons = [SY.parse_clause(c) for c in conclusions_text]
        one, two = SY.follows(pre, cons[0]), SY.follows(pre, cons[1])
        label = {(True, True): 'Both I and II follow', (True, False): 'Only I follows',
                 (False, True): 'Only II follows', (False, False): 'Neither I nor II follows'}[(one, two)]
        q['correct'] = [j for j, o in enumerate(q['options']) if o['en'] == label][0]
        con_raw = [raw(c) for c in conclusions_text]
        why1 = explain(pre[0], raw(premises_text[0]), pre[1], con_raw[0], one)
        why2 = explain(pre[0], raw(premises_text[0]), pre[1], con_raw[1], two)
        p1, p2 = premises_text[0].rstrip('.'), premises_text[1].rstrip('.')
        c1, c2 = conclusions_text[0].rstrip('.'), conclusions_text[1].rstrip('.')
        q['explanation'] = {
            'en': (f'The statements say that {p1[0].lower() + p1[1:]} and that {p2[0].lower() + p2[1:]}. '
                   f'Conclusion I — {c1} — {why1[0]}. Conclusion II — {c2} — {why2[0]}. Read together, the answer is '
                   f'"{label}".'),
            'as': (f'বিবৃতিবোৰে কয় যে {p1} আৰু {p2}। সিদ্ধান্ত I — {c1} — {why1[1]}। সিদ্ধান্ত II — {c2} — '
                   f'{why2[1]}। দুয়োটা একেলগে চালে উত্তৰ — "{q["options"][q["correct"]]["as"]}"।'),
        }
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
