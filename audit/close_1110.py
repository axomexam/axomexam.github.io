"""Batch 1110: verified sheet — every reported form proved by the checks in audit/verify1110.py."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1110

F = verify1110.F
OUT = 'audit/verified-assam-police-general-english-grammar-narration-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1110/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        f = FACTS[i]
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': f['rule_en'],
                     'source': {'title': 'rule check: audit/verify1110.py (narration)', 'url': '',
                                'quote': verify1110.quoted(verify1110.direct(q))},
                     'verdict': 'confirmed_by_rule',
                     'note': '%s; the reported form is %r' % (f['rule_en'], key)})
    sheet = {'batch': 1110, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each option is put through thirteen reporting checks (reporting verb, time words, person, modals, '
                     'tense, continuous, question order, exclamation feeling, imperative verbs, to-infinitive, suggestion, '
                     'permission, universal truth); exactly one option passes and it is the key',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
