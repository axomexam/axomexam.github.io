"""Batch 1105: time, speed and distance — write the 28 explanations from the per-row working."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1105')
import render

F = 'data/exams/assam-police/elementary-mathematics/time-speed-distance/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1105/%s.py' % name)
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
            'en': ('%s. %s start from the wrong relative speed: a pole is not a platform and a train moving the same '
                   'way is not one coming towards it. Check: the working above gives %s.'
                   % (fact.rstrip('.'), w_en, key)),
            'as': ('%s। %s ভুল আপেক্ষিক বেগৰ পৰা আৰম্ভ কৰে: খুটা দলং নহয়, আৰু একে দিশে যোৱা ৰে’ল '
                   'বিপৰীত দিশৰ ৰে’ল নহয়। পৰীক্ষা: ওপৰৰ হিচাপে %s দিয়ে।'
                   % (fact_as.rstrip('।'), w_as, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
