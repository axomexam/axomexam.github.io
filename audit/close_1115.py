"""Batch 1115: verified sheet — every passive key rebuilt from its active stem by rule."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1115

F = verify1115.F
OUT = 'audit/verified-assam-police-general-english-grammar-voice-change-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        stem = verify1115.body(q)
        key = q['options'][q['correct']]['en']
        rebuilt = verify1115.rebuild(stem)
        assert rebuilt.lower() == key.lower(), (i, rebuilt, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'the passive of %r rebuilt by rule is %r' % (stem, rebuilt),
                     'source': {'title': 'rule check: audit/verify1115.py (passive rebuild)', 'url': '', 'quote': stem},
                     'verdict': 'confirmed_by_rule',
                     'note': 'active %r rebuilt as %r, which is the key' % (stem, rebuilt)})
    sheet = {'batch': 1115, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the passive is rebuilt from the stem by rule (be-chain from the active auxiliary, participle of the '
                     'active verb, object as subject, agent in its object form, agent dropped for people/somebody/someone/'
                     'nobody, nobody negative, retained object for teach/give/elect, to for know) and must equal the key',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
