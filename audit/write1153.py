"""Batch 1153: write the fact for every Assam history row."""
import json
import sys

sys.path.insert(0, 'audit')
import history1153 as H  # noqa: E402
import render  # noqa: E402

F = 'data/exams/dhs-dme-grade-4/general-knowledge/assam-history/question-001.json'
DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
# "last independent king" is ambiguous: Chandrakanta ruled without British overlordship, Purandar was the last king before
# the 1838 annexation, which is what the key means
STEM9 = {'en': 'Who was the last Ahom king, whose kingdom the British annexed in 1838?',
         'as': '1838 চনত ব্ৰিটিছে যাৰ ৰাজ্য অধিগ্ৰহণ কৰিছিল, সেই শেষ আহোম ৰজা কোন?'}


def main():
    qs = json.load(open('/tmp/b1153.json', encoding='utf8'))
    qs[9]['q'] = STEM9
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
