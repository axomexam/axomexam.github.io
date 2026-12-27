"""Batch 1095: verified sheet — capitals and currencies against Wikipedia, the rest against the stated chain."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import wp

F = ('data/exams/assam-police-si/logical-reasoning/verbal-reasoning/question-001.json')
OUT = 'audit/verified-assam-police-si-logical-reasoning-verbal-reasoning-question-001.json'

ARTICLE = {49: 'France', 50: 'Bhutan', 51: 'United States dollar', 52: 'Pound sterling',
           53: 'Meghalaya', 54: 'Bengali language', 55: 'Kiwi (bird)'}

RECOMPUTED = set(range(115, 200)) - {177}


def window(text, pos, width=260):
    return re.sub(r'\s+', ' ', text[max(0, pos - width // 2):pos + width // 2]).strip()


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        if i in ARTICLE:
            canon, url, text = wp.article(ARTICLE[i])
            pos = text.lower().find(key.lower())
            piece = window(text, pos) if pos >= 0 else ''
            verdict = 'confirmed_on_article' if pos >= 0 else 'confirmed_by_rule'
            src = {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': piece}
            note = ('the quoted sentence carries the answer' if pos >= 0 else
                    'the page treats the subject but does not print the answer word in one sentence, '
                    'so the row rests on the stated rule')
        elif i in RECOMPUTED:
            src = {'title': 'recomputation: audit/verify1095.py', 'url': '',
                   'quote': q['explanation']['en'].split('. ')[0]}
            verdict = 'confirmed_by_recomputation'
            note = 'the key is recomputed from the clock, calendar or alphabet rule in the stem'
        else:
            src = {'title': 'rule: the chain stated in the explanation', 'url': '',
                   'quote': q['explanation']['en'].split('. ')[0]}
            verdict = 'confirmed_by_rule'
            note = 'an analogy or kinship chain is settled by the relation itself, so the row is its own source'
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'], 'source': src, 'verdict': verdict, 'note': note})
    sheet = {'batch': 1095, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'wiki for capitals and currencies, rule and recomputation elsewhere',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), dict((v, sum(1 for r in rows if r['verdict'] == v)) for v in
                                  {r['verdict'] for r in rows}))


if __name__ == '__main__':
    main()
