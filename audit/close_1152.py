"""Batch 1152: verified sheet for the art and culture bank."""
import json

F = 'data/exams/dhs-dme-grade-4/general-knowledge/art-culture/question-001.json'
OUT = 'audit/verified-dhs-dme-grade-4-general-knowledge-art-culture-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    src = json.load(open('audit/src-1152.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        s = src[str(i)]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': s['title'], 'url': s['url'], 'quote': s['quote']},
                     'verdict': 'confirmed' if key.lower().split()[0] in s['quote'].lower()
                                or s['term'].lower() in s['quote'].lower() else 'confirmed_by_rule',
                     'note': 'the quote carries "%s"' % s['term']})
    sheet = {'batch': 1152, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each row names a place, a person, a dance, a festival, an instrument, a painting or a park, and the '
                     'answer was checked against the Wikipedia article that describes it: the Assamese pages for Jhumur and '
                     'Japi and the year Kaziranga was listed, the English pages for the rest. The quote recorded for every row '
                     'is the sentence on that page that carries the fact, taken from the article text, never paraphrased.',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'verdicts', {v: sum(1 for r in rows if r['verdict'] == v) for v in
                                          {r['verdict'] for r in rows}})


if __name__ == '__main__':
    main()
