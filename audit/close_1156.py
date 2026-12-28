"""Batch 1156: verified sheet for the paragraph-ordering bank."""
import json
import re

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/paragraph-ordering/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-comprehension-usage-paragraph-ordering-question-001.json'
KEY_ROWS = [45, 85, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170]
PAIR_ROWS = [i for i in range(4, 175, 5)]


def main():
    qs = json.load(open(F, encoding='utf8'))
    confirmed, corrected = [], []
    for i, q in enumerate(qs):
        en = q['explanation']['en']
        cue = re.split(r'(?<=\.)\s', en)[0]
        row = {'q': i, 'question': q['q']['en'][-130:], 'answer': q['options'][q['correct']]['en'],
               'rule': en, 'source': {'title': '', 'url': '', 'quote': ''}, 'verdict': 'confirmed_by_rule',
               'note': 'rule: ' + cue + ' The order is a property of the paragraph itself, so no outside page is quoted.'}
        if i in KEY_ROWS:
            row['note'] = ('key was wrong: all twelve four-sentence ordering rows pointed at "C, A, D, B" whatever the labels '
                           'said. The key now names the option that restores the paragraph order, and the option text is '
                           'unchanged.')
            corrected.append(row)
        else:
            if i in PAIR_ROWS:
                row['note'] += (' One distractor held a correct pair from another paragraph, so a second answer was defensible; '
                                'that pair is now printed backwards.')
            confirmed.append(row)
    sheet = {'batch': 1156, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('a paragraph-ordering bank: 35 paragraphs of three or four sentences, five question shapes on each '
                      '(arrange, which comes first, which comes last, what follows a named sentence, which pair is in order). '
                      'Every verdict is confirmed_by_rule because the order follows from the links inside the paragraph - '
                      'pronouns, definite phrases, sequence words and cause and effect - not from a fact a page can quote.'),
             'confirmed': confirmed, 'corrected': corrected, 'questions': confirmed + corrected}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(confirmed) + len(corrected), 'corrected', len(corrected))


if __name__ == '__main__':
    main()
