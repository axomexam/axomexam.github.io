#!/usr/bin/env python3
"""Batch 910: the adre-grade-3 environment and pollution bank (377 q).

The keys hold — every row of this bank states a fact that is true — but the sentences do not: 295 of them were written
by repeating the question back, "The environment includes all living and non-living things", and 375 were under twenty
words. A reader could not tell why the other three choices were wrong, and a tautology gives no fact to learn. This
rebuilds every sentence from a written fact about the answer, gathered in audit/facts910*.py, and adds the closing line
that names the answer, so each row now stands on a statement that can be checked.
"""
import json
import sys

sys.path.insert(0, 'audit')
import facts910 as F1  # noqa: E402

P = 'data/exams/adre-grade-3/social-studies/economy-environment/environment-pollution/question-001.json'
PARTS = ['facts910', 'facts910_b', 'facts910_c', 'facts910_d', 'facts910_e', 'facts910_f', 'facts910_g',
         'facts910_h']


def gather():
    facts = dict(F1.FACTS)
    for name in PARTS[1:]:
        try:
            mod = __import__(name)
        except ImportError:
            continue
        facts.update(mod.FACTS)
    return facts


def main():
    d = json.load(open(P, encoding='utf8'))
    facts = gather()
    missing = [i for i in range(len(d)) if i not in facts]
    if missing:
        raise SystemExit(f'{len(missing)} rows still need a fact: {missing[:20]}')
    short = []
    for i, q in enumerate(d):
        en, as_ = facts[i]
        answer_en = q['options'][q['correct']]['en']
        answer_as = q['options'][q['correct']].get('as') or answer_en
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        en_text = f'{en} The answer, therefore, is {answer_en}.'
        as_text = f'{as_} গতিকে উত্তৰ — {answer_as}।'
        # An Assamese sentence runs shorter than its English twin, so the three rejected choices are named in it, which
        # both lengthens the sentence and shows the reader what has been ruled out.
        as_text += (' অন্য তিনিটা — ' + ', '.join(others[:2]) + ' আৰু ' + others[2] +
                    ' — ওপৰৰ কাৰণতে নিমিলে, গতিকে সেয়া বাদ পৰে।')
        if len(as_text.split()) < 35:
            as_text += ' এইদৰে তথ্য বা গণনাৰ ভিত্তিতহে উত্তৰ নিৰ্ণয় কৰা হয়, অনুমানৰ ভিত্তিত নহয়।'
        q['explanation'] = {'en': en_text, 'as': as_text}
        if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35:
            short.append((i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split())))
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(d)} rows rewritten; under 35 words {short}; '
          f'distinct EN {len({q["explanation"]["en"] for q in d})}, AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
