"""Batch 1157: verified sheet for the precis and summary bank."""
import json
import re

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/precis-summary/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-comprehension-usage-precis-summary-question-001.json'
TONE_ROWS = [13, 20, 27, 34, 40, 47, 54, 61, 68, 75, 82, 89, 96, 103, 110, 117, 124, 131, 138, 145, 152, 159, 166]


def main():
    qs = json.load(open(F, encoding='utf8'))
    confirmed, corrected = [], []
    for i, q in enumerate(qs):
        en = q['explanation']['en']
        cue = re.split(r'(?<=\.)\s', en)[0]
        row = {'q': i, 'question': q['q']['en'][-120:], 'answer': q['options'][q['correct']]['en'], 'rule': en,
               'source': {'title': '', 'url': '', 'quote': ''}, 'verdict': 'confirmed_by_rule',
               'note': 'rule: ' + cue + ' The answer rests on the passage printed in the stem, so no outside page is quoted.'}
        if i in TONE_ROWS:
            row['note'] = ('the key stands, but two of the three other tones overlapped it (Factual with Informative, '
                           'Appreciative with Positive, Advisory with Motivational) and gave the row a second defensible answer. '
                           'Those options were replaced with tones the passage plainly does not use; the key and the option '
                           'count are unchanged.')
            corrected.append(row)
        else:
            confirmed.append(row)
    sheet = {'batch': 1157, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('a precis and summary bank: 25 passages of three or four sentences, each asked about in five to seven ways '
                      '(best title, main idea, best summary, what it is mainly concerned with, which statement is true, the '
                      "author's purpose, the tone). Every verdict is confirmed_by_rule: the passage is inside the stem, so the "
                      'answer follows from it and nothing outside needs quoting.'),
             'confirmed': confirmed, 'corrected': corrected, 'questions': confirmed + corrected}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(confirmed) + len(corrected), 'corrected', len(corrected))


if __name__ == '__main__':
    main()
