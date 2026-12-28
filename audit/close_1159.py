"""Batch 1159: verified sheet for the sentence-completion bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import gloss1159 as G  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/sentence-completion/question-001.json'
OUT = ('audit/verified-dhs-dme-technical-general-english-comprehension-usage-sentence-completion-'
       'question-001.json')
CORRECTED = {20: ('A necktie is worn round the neck as well, so "She wore a ___ around her neck" had two right answers. '
                  'The distractor was replaced by "bangle" (a wrist ornament), keeping four options.')}


def short(w):
    return re.sub(r'\s*\([^)]*\)\s*$', '', G.GLOSS[w])


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'][-110:], 'answer': key, 'rule': q['explanation']['en'],
                     'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if i in CORRECTED else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en'] + ' The evidence is the grammar and sense of the sentence '
                              'printed in the stem, so no outside page is quoted.'
                              + (' ' + CORRECTED[i] if i in CORRECTED else ''))})
    sheet = {'batch': 1159, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('a word-choice bank: each stem is a sentence with one blank and four options drawn from a look-alike '
                      'or inflection family (quite/quit/quiet/quilt, collect/collected/collection). The deciding evidence is '
                      'the form the blank needs and, where all four share a form, the sense the sentence asks for.'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()
