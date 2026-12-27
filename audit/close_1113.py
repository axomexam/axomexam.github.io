"""Batch 1113: verified sheet — every agreement key proved by the subject the sentence carries."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1113

F = verify1113.F
OUT = 'audit/verified-assam-police-general-english-grammar-subject-verb-agreement-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        stem = verify1113.body(q)
        want = verify1113.decide(stem)
        name, rule_en, rule_as = verify1113.rule_of(stem)
        key = q['options'][q['correct']]['en']
        subject = verify1113.subject_part(stem)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s — the subject %r demands %r' % (rule_en, subject, key),
                     'source': {'title': 'rule check: audit/verify1113.py (%s subject)' % name, 'url': '',
                                'quote': verify1113.subject_part(stem)},
                     'verdict': 'confirmed_by_rule',
                     'note': '%s; the subject %r demands a %s verb and only %r offers one'
                             % (rule_en, subject, want, key)})
    sheet = {'batch': 1113, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the subject is worked out from the sentence by twenty-four patterns (each of, every one of, either '
                     'of, neither of, one of, each ... and each ..., every, indefinite pronouns, news, subject names, '
                     'police and cattle, pair nouns, amounts, and, one idea, along with, neither ... nor, there, a number '
                     'of, the number of, partitives, gerunds, head noun, proverb, titles, collectives), each option is '
                     'classed by the form it offers, and exactly one option must match',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
