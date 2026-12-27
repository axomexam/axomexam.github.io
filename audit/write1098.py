"""Batch 1098: averages — write the 28 explanations from the per-row arithmetic."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1098')
import render

F = 'data/exams/assam-police/elementary-mathematics/average/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1098/%s.py' % name)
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
            'en': ('%s. %s come from dropping a step of that sum, so they cannot be the average of these '
                   'numbers. Check: the sum divides by the count to give %s.'
                   % (fact.rstrip('.'), w_en, key)),
            'as': ('%s। %s এই যোগৰ কোনো স্তৰ বাদ দি পোৱা মান, সেয়ে এই সংখ্যাবোৰৰ গড় হ’ব নোৱাৰে। '
                   'পৰীক্ষা: যোগফলক গণনাৰে হৰণ কৰিলে %s ওলায়।'
                   % (fact_as.rstrip('।'), w_as, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
