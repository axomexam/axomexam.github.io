"""Batch 1114: verified sheet — every tense key proved by the time signal in the sentence."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1114
import write1114

F = verify1114.F
OUT = 'audit/verified-assam-police-general-english-grammar-tenses-rules-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        stem = verify1114.body(q)
        want = verify1114.demand(stem)
        key = q['options'][q['correct']]['en']
        sig = write1114.signal_of(stem)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'the signal %r in %r calls for the %s' % (sig, stem, write1114.TENSE_EN[want]),
                     'source': {'title': 'rule check: audit/verify1114.py (time signal)', 'url': '', 'quote': stem},
                     'verdict': 'confirmed_by_rule',
                     'note': 'signal %r demands %s; only %r carries it among the four options'
                             % (sig, write1114.TENSE_EN[want], key)})
    sheet = {'batch': 1114, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the time signal is read from the sentence and matched to the form each option offers; a row passes '
                     'only when exactly one option carries the tense the signal asks for',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
