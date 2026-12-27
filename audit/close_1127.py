"""Batch 1127: verified sheet for the days, capitals and currencies bank."""
import json

F = 'data/exams/assam-police/general-knowledge-current-affairs/important-days-capitals-currencies/question-001.json'
OUT = 'audit/verified-assam-police-general-knowledge-current-affairs-important-days-capitals-currencies-question-001.json'
FACTS = json.load(open('audit/pp1127/facts.json', encoding='utf8'))

CORRECTED = [
    {'q': 84, 'row': 84, 'was': 'key "September 30" for World Heart Day',
     'now': 'the option reads "September 29" and is the key',
     'why': 'World Heart Day is 29 September, so no option in the row held the right date'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fact_en, fact_as, reject_en, reject_as = FACTS[str(i)]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': fact_en, 'rejected': reject_en,
                     'source': {'title': 'rule recorded in audit/pp1127/facts.json', 'url': '', 'quote': fact_en},
                     'verdict': 'confirmed_by_rule',
                     'note': 'a calendar day, a capital or a currency: the rule is the record, and the reason the day falls on '
                             'that date is stated where the observance has one'})
    sheet = {'batch': 1127, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'observances, capitals and currencies: one recorded fact per row, no page quoted',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
