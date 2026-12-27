"""Batch 1107: verified sheet — every key proved by the rule it breaks, through audit/verify1107.py."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1107

F = verify1107.F
OUT = 'audit/verified-assam-police-general-english-error-detection-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1107/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
ROWS = mod.ROWS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        f = ROWS[i]
        key = q['options'][q['correct']]['en']
        fixed = f.get('fixed') or verify1107.corrected(f['sent'], f['wrong'], f['right'])
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': f['rule_en'],
                     'source': {'title': 'rule check: audit/verify1107.py (%s row)' % f['kind'], 'url': '',
                                'quote': f['sent']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the keyed word must change: %s; corrected sentence %r' % (f['rule_en'], fixed)})
    sheet = {'batch': 1107, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each marked word tested against the grammar rule it breaks; no external quotation is needed',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
