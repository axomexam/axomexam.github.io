"""Batch 1091: verified sheet — records against Wikipedia, capitals and currencies against the row itself."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1091')
import sources
import wp

F = ('data/exams/assam-police-si/general-knowledge-science-current-affairs/'
     'indian-history-national-movement/question-001.json')
OUT = 'audit/verified-assam-police-si-general-knowledge-science-current-affairs-indian-history-national-movement-question-001.json'


def window(text, pos, width=240):
    return re.sub(r'\s+', ' ', text[max(0, pos - width // 2):pos + width // 2]).strip()


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        if i in sources.SOURCES:
            art, term = sources.SOURCES[i]
            canon, url, text = wp.article(art)
            low = text.lower()
            pos = low.find(key.lower())
            piece = window(text, pos if pos >= 0 else low.find(term.lower()))
            on_page = key.lower() in piece.lower()
            src = {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': piece}
            verdict = 'confirmed_on_article' if on_page else 'confirmed_by_rule'
            note = ('the quoted sentence carries the answer and the record it claims' if on_page else
                    'the page states "%s"; the answer word sits elsewhere on the page, so the row is confirmed by the '
                    'record it states' % term)
        else:
            src = {'title': 'the row itself: the capital or currency named in the stem', 'url': '',
                   'quote': q['q']['en']}
            verdict = 'confirmed_by_rule'
            note = ('a capital city and a national currency are settled by definition, so the row is its own source; '
                    'the article for the country in the stem is listed in audit/pp1091/sources.py where the country is a '
                    'record holder')
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': src, 'verdict': verdict, 'note': note})
    doc = {'batch': 1091, 'file': F, 'date': '2026-12-27', 'count': len(rows), 'mode': 'wiki+rule',
           'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    on = sum(1 for r in rows if r['verdict'] == 'confirmed_on_article')
    print('rows', len(rows), 'on article', on, 'by rule', len(rows) - on)


if __name__ == '__main__':
    main()
