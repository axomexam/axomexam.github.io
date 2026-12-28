"""Batch 1151: gloss the acronym options and write the rule for every vocabulary row."""
import json
import sys

sys.path.insert(0, 'audit')
import vocab1151 as V  # noqa: E402
import render  # noqa: E402

F = 'data/exams/dhs-dme-grade-4/general-english/vocabulary/question-001.json'


def main():
    qs = json.load(open('/tmp/b1151.json', encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        for o in q['options']:
            if o['en'] in V.GLOSS:
                o['as'] = '%s — %s' % (o['en'], V.GLOSS[o['en']])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        en, as_ = V.EXPL[i]
        q['explanation'] = {'en': '%s So the answer is %s.' % (en, k_en),
                            'as': '%s সেয়ে সঠিক বিকল্প %s।' % (as_, k_as)}
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('two rows share a sentence')
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en chars', min(len(t) for t in texts),
          'min as chars', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
