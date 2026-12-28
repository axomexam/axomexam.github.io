"""Batch 1152: write the fact for every art and culture row."""
import json
import sys

sys.path.insert(0, 'audit')
import culture1152 as C  # noqa: E402
import render  # noqa: E402

F = 'data/exams/dhs-dme-grade-4/general-knowledge/art-culture/question-001.json'


DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open('/tmp/b1152.json', encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        en, as_ = C.EXPL[i]
        q['explanation'] = {'en': '%s So the answer is %s.' % (en, k_en),
                            'as': ('%s সেয়ে সঠিক বিকল্প %s।' % (as_, k_as)).translate(DIGITS)}
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('two rows share a sentence')
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en chars', min(len(t) for t in texts),
          'min as chars', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
