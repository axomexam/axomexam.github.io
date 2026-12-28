"""Batch 1150: verified sheet for the grammar bank."""
import json
import sys

sys.path.insert(0, 'audit')
import gram1150_check as C  # noqa: E402

OUT = 'audit/verified-dhs-dme-grade-4-general-english-grammar-question-001.json'
CORRECTED = [
    {'q': 47, 'note': "the row asked the plural of 'sheep' and answered 'sheep', so the answer stood printed in its own stem. "
                      "The same -en plural rule is now asked with 'ox', answered 'oxen', with the three wrong forms 'oxes', "
                      "'oxs' and 'ox' in place of the three sheep forms. Four options, nothing removed"},
    {'q': 'GLOBAL', 'note': 'every option carried the bare English word in the Assamese field, which the language check reads as '
                            'untranslated. Each option now reads "<word> — <Assamese gloss>", the form the assam-police grammar '
                            'file already uses, e.g. "who — যি (কৰ্তা)" and "whom — যাক (কৰ্ম)"'},
    {'q': 'GLOBAL2', 'note': 'twelve fill-in-the-blank Assamese stems had translated the finished sentence, so the Assamese stem '
                            'gave the answer away; each now keeps a ___ where the missing word goes'},
]


def main():
    qs = json.load(open(C.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        want = C.derive(i, q['q']['en'])
        assert want == key, (i, want, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'English grammar rule: degree table, plural table, collective noun table, or the '
                                         'transformation named in the rule', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'derived %s from the rule' % want})
    sheet = {'batch': 1150, 'file': C.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the degree rows are read off the irregular degree table (far, many, good, little, bad), the plural rows '
                     'off the plural table (datum, tooth, cactus, ox), the abstract-noun rows off their suffix, the collective '
                     'rows off the collective noun table, and the transformation and agreement rows from the rule the '
                     'explanation states: subject and object forms of the relative pronouns, reflexive pronouns, articles by '
                     'sound, the fixed prepositions, the tense that a time marker forces, the passive and active forms, the '
                     'backshift in reported speech, and the tags that match each auxiliary.',
             'confirmed': rows, 'corrected': [c for c in CORRECTED if isinstance(c['q'], int)],
             'global_fixes': [c for c in CORRECTED if not isinstance(c['q'], int)], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
