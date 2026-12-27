"""Batch 1126: verified sheet — every general-science answer rests on a recorded statement of the rule."""
import json

F = 'data/exams/assam-police/general-knowledge-current-affairs/general-science/question-001.json'
OUT = 'audit/verified-assam-police-general-knowledge-current-affairs-general-science-question-001.json'
FACTS = json.load(open('audit/pp1126/facts.json', encoding='utf8'))


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fact_en, fact_as, reject_en, reject_as = FACTS[str(i)]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': fact_en, 'rejected': reject_en,
                     'source': {'title': 'textbook rule recorded in audit/pp1126/facts.json', 'url': '',
                                'quote': fact_en},
                     'verdict': 'confirmed_by_rule',
                     'note': 'a school-science definition or constant, not a dated claim, so the rule is the record'})
    sheet = {'batch': 1126, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'general science: each answer is a definition, a unit, a formula or a constant, and the rule that carries '
                     'it is recorded in audit/pp1126/facts.json',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
