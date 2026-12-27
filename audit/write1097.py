"""Batch 1097: Assam geography — write the 200 explanations from the per-row facts."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1097')
import render

F = ('data/exams/assam-police/assam-history-geography-culture/assam-geography/question-001.json')
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1097/%s.py' % name)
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
    for name in ('facts_a', 'facts_b', 'facts_c', 'facts_d', 'facts_e', 'facts_f'):
        facts.update(load(name))
    assert sorted(facts) == list(range(len(qs))), (len(facts), len(qs))
    for i, q in enumerate(qs):
        fact, fact_as = facts[i]
        w_en, w_as = reject(q)
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        q['explanation'] = {
            'en': ('%s. %s do not follow that step and would fit another pair. So %s is the choice that fits.'
                   % (fact.rstrip('.'), w_en, key)),
            'as': ('%s। %s এই স্তৰ নমানি আন যোৰতহে খাপ খায়। সেয়ে %s শুদ্ধ পছন্দ।'
                   % (fact_as.rstrip('।'), w_as, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
