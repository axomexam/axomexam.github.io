"""Batch 1091: Indian history and the national movement — 70 explanations in both languages."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1091')
import render

F = ('data/exams/assam-police-si/general-knowledge-science-current-affairs/'
     'indian-history-national-movement/question-001.json')
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1091/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2'):
        texts.update(load(name))
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    for i, q in enumerate(qs):
        fact, rej, fact_as, rej_as = texts[i]
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        q['explanation'] = {
            'en': '%s. %s. So %s is the choice that fits.' % (fact.rstrip('.'), rej.rstrip('.'), key),
            'as': ('%s। %s। সেয়ে %s শুদ্ধ পছন্দ।' % (fact_as.rstrip('।'), rej_as.rstrip('।'), key_as))
                  .translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
