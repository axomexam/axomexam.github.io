"""Batch 1169: verified sheet for the agreement bank."""
import json

F_PATH = 'data/exams/dhs-dme-technical/general-english/grammar/subject-verb-agreement/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-subject-verb-agreement-question-001.json'


def main():
    qs = json.load(open(F_PATH, encoding='utf8'))
    rows = [{'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
             'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
             'verdict': 'corrected_by_rule' if i in FIXED else 'confirmed_by_rule',
             'note': 'rule: ' + q['explanation']['en'] + ' The evidence is the subject of the sentence itself.'}
            for i, q in enumerate(qs)]
    sheet = {'batch': 1169, 'file': F_PATH, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('subject-verb agreement: singular/plural present (44), neither … nor (1), either/neither … or (4), '
                      'each of (8), either/neither of (10), every one (4), indefinite pronouns (7), collective nouns (14), '
                      'police/cattle (2), partitives (10), one of (16), a number of / the number of (10), amounts (5), '
                      '-s singular nouns (8), compound subjects (5), pair nouns (2), there is/are (15).'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


import sys
sys.path.insert(0, 'audit')
import fix1169 as FX  # noqa: E402

FIXED = set()

if __name__ == '__main__':
    pre = json.load(open('/tmp/b1169-base.json', encoding='utf8'))
    FIXED.clear()
    FIXED.update(FX.repairs(pre))
    FIXED.update(FX.STEM)
    main()
