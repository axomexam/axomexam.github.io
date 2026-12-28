"""Batch 1166: Assamese stems, option glosses and reasons for the preposition bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import fix1166 as FX  # noqa: E402
import gloss1166 as G  # noqa: E402
import render  # noqa: E402
import rule1166 as R  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/prepositions/question-001.json'
PREFIX = 'Choose the correct preposition: '


def main():
    qs = json.load(open('/tmp/b1166.json', encoding='utf8'))
    for i, q in enumerate(qs):
        en = q['q']['en']
        prefixed = en.startswith(PREFIX)
        sentence = en[len(PREFIX):].strip() if prefixed else en.strip()
        key = q['options'][q['correct']]['en']
        rule_en, rule_as = R.rule(i, sentence, key)
        filled = sentence.replace('___', key)
        q['q']['as'] = ('শুদ্ধ পদান্বয়ী অব্যয় বাছনি কৰা: ' + sentence) if prefixed else FX.STEM_AS[i]
        q['explanation'] = {
            'en': 'In “%s” %s The other three options cannot stand in that slot. Check: “%s”' % (sentence, rule_en, filled),
            'as': '“%s” — %s বাকী তিনিটা বিকল্প সেই ঠাইত নাখাটে। পৰীক্ষা: “%s”' % (sentence, rule_as, filled),
        }
        for o in q['options']:
            g = G.gloss(o['en'])
            if g is None:
                raise SystemExit('row %d: no gloss for %r' % (i, o['en']))
            o['as'] = g
    texts = [q['explanation']['en'] for q in qs]
    assert len(set(texts)) == len(texts), 'duplicate reason %r' % [t for t in texts if texts.count(t) > 1][:1]
    bad = [i for i, q in enumerate(qs) if len({o['en'] for o in q['options']}) != 4]
    assert not bad, 'repeated English options %r' % bad
    bad = [(i, [o['as'] for o in q['options']]) for i, q in enumerate(qs)
           if len({o['as'] for o in q['options']}) != 4]
    assert not bad, 'repeated Assamese options %r' % bad[:3]
    bad = [i for i, q in enumerate(qs) if q['options'][q['correct']]['en'] not in q['explanation']['en']]
    assert not bad, 'key not named %r' % bad
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
