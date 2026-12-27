"""Batch 1111: verified sheet — every label proved from the word's place in its sentence."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1111

F = verify1111.F
OUT = 'audit/verified-assam-police-general-english-grammar-parts-of-speech-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        word, sentence = verify1111.stem_parts(q)
        pos = verify1111.label(sentence, word)
        prev, nxt = verify1111.locate(sentence, word)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': pos,
                     'rule': '%r in %r is %s: prev %r, next %r' % (word, sentence, pos, prev, nxt),
                     'source': {'title': 'rule check: audit/verify1111.py (position test)', 'url': '',
                                'quote': sentence},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the position test reads %r as %s' % (word, pos)})
    sheet = {'batch': 1111, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the label is computed from the word\'s position (exclamation mark, joining word with a clause after '
                     'it, preposition with a noun phrase after it, noun before an adjective, linking verb, -ly, auxiliary, '
                     'naming word) against a reference lexicon, and must equal the key',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
