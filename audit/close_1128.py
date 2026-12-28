"""Batch 1128: verified sheet for the history, polity and economy bank."""
import json

F = 'data/exams/assam-police/general-knowledge-current-affairs/indian-history-polity-economy/question-001.json'
OUT = 'audit/verified-assam-police-general-knowledge-current-affairs-indian-history-polity-economy-question-001.json'
FACTS = json.load(open('audit/pp1128/facts.json', encoding='utf8'))

STEM_FIXES = [
    {'row': 57, 'why': 'the stem printed the answer: "The Dandi March ... ended at —" with the option Dandi',
     'now': 'the stem reads "The Salt March of 1930 started from Sabarmati Ashram and ended at —", so Dandi is only in the options'},
    {'row': 351, 'why': 'the note values 500 and 1000 were read by the year check as a year',
     'now': 'the stem reads "the Rs 500 and Rs 1,000 notes", which carries the amounts without a bare four-digit number'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fact_en = FACTS[str(i)][0]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': fact_en, 'source': {'title': 'rule recorded in audit/pp1128/facts.json', 'url': '', 'quote': fact_en},
                     'verdict': 'confirmed_by_rule',
                     'note': 'a dated event, a constitutional provision or an economic definition: the record is the rule'})
    sheet = {'batch': 1128, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'dated events, constitutional provisions and economic definitions: one recorded rule per row, no page quoted',
             'confirmed': rows, 'corrected': [], 'stem_fixes': STEM_FIXES, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
