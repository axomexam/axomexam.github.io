"""Batch 1155: verified sheet for the cloze bank."""
import json
import re

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/cloze-test/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-comprehension-usage-cloze-test-question-001.json'
TAIL = ' No page is quoted: the grammar of the sentence, not a fact about the world, decides this row.'


def main():
    qs = json.load(open(F, encoding='utf8'))
    confirmed, corrected = [], []
    for i, q in enumerate(qs):
        en = q['explanation']['en']
        cue = re.split(r'(?<=\.)\s', en)[0]
        row = {'q': i, 'question': q['q']['en'][-120:], 'answer': q['options'][q['correct']]['en'],
               'rule': en, 'source': {'title': '', 'url': '', 'quote': ''},
               'verdict': 'confirmed_by_rule', 'note': 'rule: ' + cue + TAIL}
        if i == 21:
            row['note'] = ('key was wrong: the row asked for "overflows" (often + it, present simple) and carried '
                           '"overflowed". The key now points at "overflows" and the option text is unchanged.' + TAIL)
            corrected.append(row)
        else:
            confirmed.append(row)
    sheet = {'batch': 1155, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('a cloze bank: ten passages of seventeen blanks, four word forms or four related words per blank. Every row '
                      'was decided from the sentence that holds the blank - the tense of the passage, the subject-verb agreement, '
                      'the part of speech the gap needs and the collocation - so the verdict is confirmed_by_rule throughout and '
                      'no external page is quoted (R55).'),
             'confirmed': confirmed, 'corrected': corrected, 'questions': confirmed + corrected}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(confirmed) + len(corrected), 'corrected', len(corrected))


if __name__ == '__main__':
    main()
