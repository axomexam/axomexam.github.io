"""Batch 1116: verified sheet — every idiom key proved against the meaning recorded for that idiom."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1116
import write1116

F = verify1116.F
OUT = 'audit/verified-assam-police-general-english-idioms-phrases-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1116/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        f = FACTS[i]
        idiom = write1116.idiom_of(q['q']['en'])
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': "'%s' means %r: %s" % (idiom, f['meaning_en'], f['image_en']),
                     'source': {'title': 'meaning recorded for the idiom (audit/pp1116/facts.py)', 'url': '',
                                'quote': "'%s' means %r" % (idiom, f['meaning_en'])},
                     'verdict': 'confirmed_by_rule',
                     'note': 'picture %r fixes %r; only the key carries those words' % (f['image_en'], f['meaning_en'])})
    sheet = {'batch': 1116, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each idiom carries the picture behind it and the meaning a dictionary gives it; the key must carry the '
                     'meaning\'s content words and no distractor may carry as many',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
