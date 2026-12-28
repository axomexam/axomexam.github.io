"""Batch 1148: verified sheet for the dictionary order bank."""
import json
import sys

sys.path.insert(0, 'audit')
import dict1148 as D  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-word-formation-dictionary-question-001.json'
CORRECTED = [{'q': 30, 'note': "the key read 3, 1, 2, 4 (Breeze, Bread, Break, Breast), but Breast comes before Breeze "
                              "because they agree up to Bre and a comes before e; the right order 1, 2, 4, 3 was not among "
                              "the options, so the option 3, 1, 4, 2 now carries it and the key points at it"}]


def main():
    qs = json.load(open(D.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = D.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'letter-by-letter sort' if kind != 'anagram' else
                                'every permutation of the letters checked against a common-word list',
                                'url': '', 'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': ('words sorted by their letters, first difference reported' if kind != 'anagram' else
                              'the words found: %s' % ', '.join(x.upper() for x in n['found']))})
    sheet = {'batch': 1148, 'file': D.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the four numbered words are sorted by their letters and the order of their numbers is the answer; the '
                     '"comes first / comes last" rows take the smallest or largest of the four by the same comparison; the '
                     'letter rows form every permutation of the letters and keep those that are common English words. Rare, '
                     'foreign and proper words are not counted, which is the convention this bank uses (ATE gives ATE, EAT and '
                     'TEA but not ETA).',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
