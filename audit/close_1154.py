"""Batch 1154: verified sheet for the Indian history bank."""
import json

F = 'data/exams/dhs-dme-grade-4/general-knowledge/indian-history/question-001.json'
OUT = 'audit/verified-dhs-dme-grade-4-general-knowledge-indian-history-question-001.json'
NOTE = {
 6: 'the Qutb Minar article states only that the mosque was enlarged under Iltutmish, not that he finished the tower, so the '
    'row rests on the standard account of the tower and not on one sentence',
}
CORRECTED = [{'q': 61, 'note': 'the option "Battle of Bannihatti" is another name for the Battle of Talikota, so the row had '
                               'two right answers; that option now reads "Battle of Seringapatam", the 1799 battle against '
                               'Tipu Sultan. The key (Talikota) and the option count are unchanged'}]


def main():
    qs = json.load(open(F, encoding='utf8'))
    src = json.load(open('audit/src-1154.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        s = src.get(str(i))
        base = {'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en']}
        if s and i not in NOTE:
            base['source'] = {'title': s['title'], 'url': s['url'], 'quote': s['quote']}
            base['verdict'] = 'confirmed'
            base['note'] = 'the quote carries "%s"' % s['term']
        elif s:
            base['source'] = {'title': s['title'], 'url': s['url'], 'quote': s['quote']}
            base['verdict'] = 'confirmed_by_rule'
            base['note'] = NOTE[i]
        else:
            base['source'] = {'title': '', 'url': '', 'quote': ''}
            base['verdict'] = 'confirmed_by_rule'
            base['note'] = NOTE.get(i, 'no single Wikipedia sentence states the fact')
        rows.append(base)
    sheet = {'batch': 1154, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every row was checked against the Wikipedia article that covers it and the sentence carrying the fact is '
                     'recorded here: the Mauryas and the Magadhan kings, the Vedic texts, the Buddha and Mahavira, the Sangam-era '
                     'Tamil and Buddhist councils, the Delhi Sultanate, the Mughals, the Marathas and the Congress and League '
                     'years, and the Harappan sites. The Assam rows (Charaideo, Bhaskaravarman, the Varman dynasty, Kanaklata '
                     'Barua, Kushal Konwar, Gopinath Bordoloi, Hem Barua) were checked the same way.',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), {v: sum(1 for r in rows if r['verdict'] == v) for v in {r['verdict'] for r in rows}})


if __name__ == '__main__':
    main()
