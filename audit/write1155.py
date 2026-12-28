"""Batch 1155: glosses, key fix and explanations for the cloze bank."""
import json
import sys

sys.path.insert(0, 'audit')
import cloze1155 as C  # noqa: E402
import gloss1155 as G  # noqa: E402
import render  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/cloze-test/question-001.json'
DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
# each entry removes a word the answer needed from the printed passage, which the
# stem-level answer-in-stem check flagged on rows 2, 5, 10, 22, 30, 95, 108, 119, 124 and 162
EDITS = [
    ('climate {14}', '{14} in the weather'),
    ('help the workers', 'help the garden hands'),
    ('make the industry stronger', 'make the sector stronger'),
    ('the floods, the river remains', 'the flooding, the river remains'),
    ('the sky cleared', 'the sky brightened'),
    ('the places we crossed', 'the places we saw on the way'),
    ('{13} but important', '{13} but worthwhile'),
    ('and carries a bag', 'and has a bag'),
    ('{12} not feed the animals', '{12} not disturb the animals'),
]


def main():
    qs = json.load(open('/tmp/b1155.json', encoding='utf8'))
    for q in qs:
        for lang in ('en', 'as'):
            for old, new in EDITS:
                q['q'][lang] = q['q'][lang].replace(old, new)
    opts = [o['en'] for o in qs[21]['options']]
    qs[21]['correct'] = opts.index('overflows')
    for i, q in enumerate(qs):
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], G.GLOSS[o['en']])
        key = q['options'][q['correct']]
        en, as_ = C.EXPL[i]
        q['explanation'] = {'en': '%s So the answer is %s.' % (en, key['en']),
                            'as': ('%s সেয়ে সঠিক বিকল্প %s।' % (as_, key['as'])).translate(DIGITS)}
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('two rows share a sentence')
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t) for t in texts), 'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
