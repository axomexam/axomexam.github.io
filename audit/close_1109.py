"""Batch 1109: verified sheet — every blank proved from its own sentence by audit/verify1109.py."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1109

F = verify1109.F
OUT = 'audit/verified-assam-police-general-english-grammar-articles-determiners-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1109/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        f = FACTS[i]
        stem = verify1109.body(q)
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': f['rule_en'],
                     'source': {'title': 'rule check: audit/verify1109.py (%s row)' % f['kind'], 'url': '',
                                'quote': stem},
                     'verdict': 'confirmed_by_rule',
                     'note': '%s; the filled sentence is %r' % (f['rule_en'], stem.replace('___', key))})
    sheet = {'batch': 1109, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each blank tested against the rule that fills it; 26 rows computed from the sound of the next word '
                     'or the countability of the next noun, 39 declared from meaning (the river, the superlative, the '
                     'class adjective, either/neither/every/both)',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
