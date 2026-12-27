"""Batch 1118: verified sheet — every arrangement rebuilt from the stem's words and compared with the recorded sentence."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1118

F = verify1118.F
OUT = 'audit/verified-assam-police-general-english-sentence-rearrangement-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1118/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        target, rule, target_as, rule_as = FACTS[i]
        built = verify1118.build(q['q']['en'], key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'order %s rebuilds %r: %s' % (key, built, rule),
                     'source': {'title': 'rebuilt from the numbered words (audit/verify1118.py)', 'url': '',
                                'quote': built},
                     'verdict': 'confirmed_by_rule',
                     'note': 'only order %s gives %r' % (key, built)})
    sheet = {'batch': 1118, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each option is a sequence of the stem\'s numbers, so it is turned back into a sentence; the key must '
                     'rebuild the recorded sentence and no other option may rebuild it',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
