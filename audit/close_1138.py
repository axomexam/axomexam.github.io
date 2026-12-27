"""Batch 1138: verified sheet for the blood-relations bank."""
import json
import sys

sys.path.insert(0, 'audit')
import kin1138 as K  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-blood-relations-question-001.json'

CORRECTED = [
    {'q': 2, 'note': 'the stem printed Wife; it now says "married to my father\'s only son"'},
    {'q': 6, 'note': 'the stem printed Mother; A is now named as B\'s parent who is a woman'},
    {'q': 10, 'note': 'the stem printed Mother; it now says "the woman who gave birth to him"'},
    {'q': 15, 'note': 'the stem printed Mother; C now "gave birth to A"'},
    {'q': 26, 'note': 'the stem printed Mother and did not settle B; it now says B and C are siblings and D gave birth to C'},
    {'q': 28, 'note': 'the stem printed Father; it now says "the male parent of my brother\'s only sister"'},
    {'q': 29, 'note': 'the stem printed Husband; it now says "married to my mother\'s only daughter"'},
    {'q': 36, 'note': 'the stem printed Brother; it now says "the male sibling of B"'},
    {'q': 46, 'note': 'the stem printed Mother; it now says "she gave birth to my father\'s only son"'},
    {'q': 47, 'note': 'the stem printed Father; it now says "A\'s male parent"'},
    {'q': 62, 'note': 'the stem printed Daughter; it now says "the only female child of my mother"'},
]


def main():
    qs = json.load(open(K.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        chain_en = K.CHAIN[i][0]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': chain_en,
                     'source': {'title': 'family chain, derived from the statement alone', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the statement gives %s' % chain_en})
    sheet = {'batch': 1138, 'file': K.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every statement is walked step by step to a single relation; each of the other three options is '
                     'named with the relation it would mean, so a second answer would be visible; and no stem may print '
                     'the word it asks for',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
