"""Batch 1169: Assamese stems, option glosses and reasons for the agreement bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import gloss1169 as G  # noqa: E402
import render  # noqa: E402
import rule1169 as R  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/subject-verb-agreement/question-001.json'


def main():
    qs = json.load(open('/tmp/b1169.json', encoding='utf8'))
    for i, q in enumerate(qs):
        en = q['q']['en']
        m = re.match(r'^(Choose the correct verb[^:]*: )?(.*)$', en)
        instr, sentence = (m.group(1) or ''), m.group(2)
        key = q['options'][q['correct']]['en']
        cat = R.category(i)
        tpl_en, tpl_as = R.T[cat]
        subject = sentence.split('___')[0].strip()
        filled = sentence.replace('___', key)
        q['q']['as'] = ('শুদ্ধ ক্ৰিয়া বাছনি কৰা: ' + sentence if instr else sentence) + ' (কৰ্তা: “%s”)' % subject
        q['explanation'] = {
            'en': 'In “%s” the subject is “%s”, and %s. The other three forms do not agree with it. Check: “%s”'
                  % (sentence, subject, tpl_en, filled),
            'as': '“%s” বাক্যত কৰ্তা “%s”, আৰু %s। বাকী তিনিটা ৰূপে কৰ্তাৰ সৈতে মিলা নাই। পৰীক্ষা: “%s”'
                  % (sentence, subject, tpl_as, filled),
        }
        for o in q['options']:
            g = G.gloss(o['en'])
            if g is None:
                raise SystemExit('row %d: no gloss for %r' % (i, o['en']))
            o['as'] = g
    texts = [q['explanation']['en'] for q in qs]
    assert len(set(texts)) == len(texts), 'dup %r' % [t for t in texts if texts.count(t) > 1][:1]
    bad = [(i, [o['as'] for o in q['options']]) for i, q in enumerate(qs) if len({o['as'] for o in q['options']}) != 4]
    assert not bad, 'repeated AS options %r' % bad[:2]
    bad = [i for i, q in enumerate(qs) if q['options'][q['correct']]['en'] not in q['explanation']['en']]
    assert not bad, 'key not named %r' % bad
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts), 'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
