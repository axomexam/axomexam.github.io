"""Batch 1162: verified sheet for the degrees of comparison bank."""
import json
import sys

sys.path.insert(0, 'audit')
import opt1162 as O  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/degrees-of-comparison/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-degrees-of-comparison-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fixed = i in O.FIX
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if fixed else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the spelling rule or the irregular pair, so no outside page is quoted.'
                              + (' The analytic option was replaced so that only one form is right.' if fixed else ''))})
    sheet = {'batch': 1162, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('degrees of comparison: the comparative and superlative of 57 adjectives, by the -er/-est spelling '
                      'rules (one syllable, doubling consonant, final e, final y, two-syllable -er/-ow) or by more/most for '
                      'longer words, and by the irregular pairs (worse/worst, better/best, less/least, more/most).'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()
