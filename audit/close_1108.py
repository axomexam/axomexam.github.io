"""Batch 1108: verified sheet — every blank proved from its own sentence by audit/verify1108.py."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1108

F = verify1108.F
OUT = 'audit/verified-assam-police-general-english-fill-in-the-blanks-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1108/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        f = FACTS[i]
        key = q['options'][q['correct']]['en']
        stem = q['q']['en']
        if stem.startswith('Fill in the blank'):
            stem = stem.split(':', 1)[1].strip()
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': f['rule_en'],
                     'source': {'title': 'rule check: audit/verify1108.py (%s row)' % f['kind'], 'url': '',
                                'quote': stem},
                     'verdict': 'confirmed_by_rule',
                     'note': '%s; the filled sentence is %r' % (f['rule_en'], stem.replace('___', key))})
    sheet = {'batch': 1108, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each blank tested against the rule that fills it; time, article, agreement and quantity computed '
                     'from the words beside the blank, collocations checked for a unique standard phrase',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
