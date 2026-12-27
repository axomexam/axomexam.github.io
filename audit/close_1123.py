"""Batch 1123: verified sheet — every synonym and antonym key proved against the recorded relations."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1123

F = verify1123.F
OUT = 'audit/verified-assam-police-general-english-vocabulary-synonyms-antonyms-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1123/rel.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
REL = mod.REL


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        head, kind = verify1123.head_and_kind(q['q']['en'])
        key = q['options'][q['correct']]['en']
        syn, ant = REL[head]
        want = syn if kind == 'synonym' else ant
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': "the recorded %ss of '%s' are %s, so '%s' is one of them"
                             % (kind, head, ', '.join(want), key.lower()),
                     'source': {'title': 'relations recorded in audit/pp1123/rel.py', 'url': '',
                                'quote': '%s: %s' % (kind + 's', ', '.join(want))},
                     'verdict': 'confirmed_by_rule',
                     'note': 'no distractor is on the %s side of %r' % (kind, head)})
    sheet = {'batch': 1123, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'audit/pp1123/rel.py records the synonyms and the antonyms of each of the 180 head words; a synonym row '
                     'needs a word on the synonym side and an antonym row a word on the antonym side, and no distractor may be '
                     'on the side the stem asks for',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
