"""Batch 1106: time and work — write the 28 explanations from the per-row working."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1106')
import render

F = 'data/exams/assam-police/elementary-mathematics/time-work/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1106/%s.py' % name)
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
            'en': ('%s. %s come from adding times instead of rates: a day of each worker is a rate, and rates are '
                   'what add, not days. Check: the rate working above gives %s.'
                   % (fact.rstrip('.'), w_en, key)),
            'as': ('%s। %s সময় যোগ কৰাৰ পৰা আহে, হাৰ নহয়: প্ৰতিজনৰ এদিন এটা হাৰ, যোগ হয় হাৰেই, '
                   'দিন নহয়। পৰীক্ষা: ওপৰৰ হাৰৰ হিচাপে %s দিয়ে।'
                   % (fact_as.rstrip('।'), w_as, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
