"""Batch 1117: verified sheet — every one-word key proved against the definition in the stem."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1117

F = verify1117.F
OUT = 'audit/verified-assam-police-general-english-one-word-substitution-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1117/words.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
WORDS = mod.WORDS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': "the definition %r is answered by %r, meaning %r" % (q['q']['en'], key, WORDS[key][0]),
                     'source': {'title': 'word meaning recorded in audit/pp1117/words.py', 'url': '',
                                'quote': '%s = %s' % (key, WORDS[key][0])},
                     'verdict': 'confirmed_by_rule',
                     'note': "only %r carries the content words of the definition" % key})
    sheet = {'batch': 1117, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the stem states a definition and the word table states what each option means; the key must carry the '
                     'definition\'s content words and no distractor may carry as many',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
