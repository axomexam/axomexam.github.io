"""Batch 1101: profit, loss and discount — write the 28 explanations from the per-row working."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1101')
import render

F = 'data/exams/assam-police/elementary-mathematics/profit-loss/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1101/%s.py' % name)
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
            'en': ('%s. %s come from taking the percentage on the wrong base, the selling price or the marked '
                   'price instead of the cost price. Check: the working above gives %s.'
                   % (fact.rstrip('.'), w_en, key)),
            'as': ('%s। %s শুদ্ধ ভিত্তি নহয়, বিক্ৰয়মূল্য বা চিহ্নিত মূল্যৰ ওপৰত শতকৰা লোৱাৰ পৰা এই মানবোৰ '
                   'আহে। পৰীক্ষা: ওপৰৰ হিচাপে %s দিয়ে।'
                   % (fact_as.rstrip('।'), w_as, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
