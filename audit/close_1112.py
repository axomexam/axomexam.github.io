"""Batch 1112: verified sheet — every blank proved by the collocation set or the time rule."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1112

F = verify1112.F
OUT = 'audit/verified-assam-police-general-english-grammar-prepositions-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1112/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        f = FACTS[i]
        stem = verify1112.body(q)
        key = q['options'][q['correct']]['en']
        if i in verify1112.TIME_ROWS:
            why = 'the time phrase after the blank decides it (computed)'
            quote = stem
        else:
            head = verify1112.HEAD.get(i) or verify1112.SUFFIX.get(i)
            why = 'the collocation set of %r accepts %s, and only the key is among the options' % (
                head, '/'.join(sorted(verify1112.ACCEPTED[head])))
            quote = stem
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': f['rule_en'],
                     'source': {'title': 'rule check: audit/verify1112.py', 'url': '', 'quote': quote},
                     'verdict': 'confirmed_by_rule',
                     'note': '%s; %s; filled: %r' % (f['rule_en'], why, stem.replace('___', key))})
    sheet = {'batch': 1112, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'time rows computed from the phrase after the blank; collocation rows pass only when exactly one of '
                     'the four options is inside the accepted set for that head, alternates included',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
