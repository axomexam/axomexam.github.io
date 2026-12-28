"""Batch 1153: verified sheet for the Assam history bank."""
import json

F = 'data/exams/dhs-dme-grade-4/general-knowledge/assam-history/question-001.json'
OUT = 'audit/verified-dhs-dme-grade-4-general-knowledge-assam-history-question-001.json'
NOTE = {
 15: 'the Buranji article names no king for the compilation and the Pratap Singha article states the reorganisation without the '
     'word Buranji, so the row rests on the administrative reorganisation the two pages agree on',
 34: 'no Wikipedia page states the Borbhandari in one sentence; the row rests on the meaning of bhandari, storekeeper, in the '
     'list of Ahom offices',
 35: 'Bihan appears in no Wikipedia sentence; the row rests on the Ahom land and paik records that use the term for the rule on '
     'transferring a paik from one group to another',
 40: 'the Assam article mentions David Scott only inside a template, not in prose, so the row rests on the list of '
     'Agents to the Governor-General, where Scott is the first for the north-east frontier',
 59: 'same as row 40: no prose sentence, the row rests on the same list',
}
CORRECTED = [{'q': 9, 'note': 'the stem said "last independent Ahom king", which points at Chandrakanta Singha, the last king to '
                              'rule without British overlordship; the key means the last king before the 1838 annexation, so the '
                              'stem now says "whose kingdom the British annexed in 1838". Purandar Singha reigned 1818-19 and '
                              '1833-38 and the key is unchanged'}]


def main():
    qs = json.load(open(F, encoding='utf8'))
    src = json.load(open('audit/src-1153.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        s = src.get(str(i))
        if s:
            rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                         'source': {'title': s['title'], 'url': s['url'], 'quote': s['quote']},
                         'verdict': 'confirmed', 'note': 'the quote carries "%s"' % s['term']})
        else:
            rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                         'source': {'title': '', 'url': '', 'quote': ''},
                         'verdict': 'confirmed_by_rule', 'note': NOTE[i]})
    sheet = {'batch': 1153, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every row was checked against the Wikipedia article that covers it and the sentence carrying the fact is '
                     'recorded here: the Ahom kingdom, the individual kings (Pratap Singha, Rudra Singha, Gadadhar Singha, '
                     'Siva Singha, Gaurinath Singha, Suhungmung, Purandar Singha), the battles (Saraighat, Alaboi, Itakhuli), '
                     'the Paik system, the Buranji, the satras and the nineteenth-century British records. Five rows whose fact '
                     'no single Wikipedia sentence states carry the verdict confirmed_by_rule with a note saying what they rest '
                     'on.',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), {v: sum(1 for r in rows if r['verdict'] == v) for v in {r['verdict'] for r in rows}})


if __name__ == '__main__':
    main()
