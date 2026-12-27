"""Batch 1100: number system — write the 26 explanations from the per-row rule."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1100')
import render

F = 'data/exams/assam-police/elementary-mathematics/number-system/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1100/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.FACTS


def reject(q):
    wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wrong_as = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    return (', '.join(wrong), ' আৰু '.join(wrong_as))


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = {}
    for name in ('facts',):
        facts.update(load(name))
    assert sorted(facts) == list(range(len(qs))), (len(facts), len(qs))
    for i, q in enumerate(qs):
        fact, fact_as = facts[i]
        w_en, w_as = reject(q)
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        q['explanation'] = {
            'en': ('%s. %s break that rule, so none of them can be the answer. '
                   'Check: %s is the value the rule selects.'
                   % (fact.rstrip('.'), w_en, key)),
            'as': ('%s। %s এই নিয়ম ভঙ্গ কৰে, সেয়ে সিহঁতৰ এটাও উত্তৰ নহয়। '
                   'পৰীক্ষা: নিয়মে বাছি লোৱা মানটো %s।'
                   % (fact_as.rstrip('।'), w_as, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
