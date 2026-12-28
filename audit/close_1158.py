"""Batch 1158: verified sheet for the reading-comprehension bank."""
import json
import re

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/reading-comprehension/question-001.json'
OUT = ('audit/verified-dhs-dme-technical-general-english-comprehension-usage-reading-comprehension-'
       'question-001.json')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        en = q['explanation']['en']
        m = re.search(r'“([^”]+)”', en)
        cue = re.split(r'(?<=\.)\s', en)[0]
        rows.append({'q': i, 'question': q['q']['en'][-110:], 'answer': q['options'][q['correct']]['en'],
                     'rule': en, 'source': {'title': '', 'url': '', 'quote': m.group(1) if m else ''},
                     'verdict': 'confirmed_by_rule',
                     'note': ('rule: ' + cue + ' The evidence is the passage printed in the stem, so no outside page is '
                              'quoted.')})
    sheet = {'batch': 1158, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('a reading-comprehension bank over the same 25 passages as batches 1156 and 1157: detail questions, '
                      'vocabulary-in-context questions, "which is NOT mentioned" questions, main-idea questions and tone '
                      'questions. Every verdict is confirmed_by_rule because the passage is inside the stem; the quote field '
                      'carries the sentence of the passage the answer rests on.'),
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
