"""Batch 1154: write the fact for every Indian history row."""
import json
import sys

sys.path.insert(0, 'audit')
import history1154 as H  # noqa: E402
import render  # noqa: E402

F = 'data/exams/dhs-dme-grade-4/general-knowledge/indian-history/question-001.json'
DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
# Bannihatti is another name for Talikota, so as an option it was a second right answer
OPT61 = ('Battle of Bannihatti', 'Battle of Seringapatam')


def main():
    qs = json.load(open('/tmp/b1154.json', encoding='utf8'))
    for o in qs[61]['options']:
        if o['en'] == OPT61[0]:
            o['en'] = OPT61[1]
            o['as'] = 'Battle of Seringapatam — শ্ৰীৰঙ্গপত্তমৰ যুদ্ধ'
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        en, as_ = H.EXPL[i]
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
