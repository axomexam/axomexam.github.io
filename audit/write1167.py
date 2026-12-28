"""Batch 1167: Assamese stems, option glosses and reasons for the tag and modal bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import fix1167 as FX  # noqa: E402
import gloss1167 as G  # noqa: E402
import render  # noqa: E402
import rule1167 as R  # noqa: E402
import sent1167 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/question-tags-modals/question-001.json'
TAG_PREFIXES = ('The correct question tag: ', 'Choose the correct question tag: ')
MODAL_PREFIX = 'Choose the correct modal: '


def main():
    qs = json.load(open('/tmp/b1167.json', encoding='utf8'))
    for i, q in enumerate(qs):
        en = q['q']['en']
        if i in FX.STEM:
            q['q']['en'] = en = FX.STEM[i]
        if en.startswith(MODAL_PREFIX):
            sentence = en[len(MODAL_PREFIX):].strip()
            as_prefix = 'শুদ্ধ modal বাছনি কৰা: '
        else:
            sentence = en
            for p in TAG_PREFIXES:
                sentence = sentence[len(p):] if sentence.startswith(p) else sentence
            sentence = sentence.strip().strip("'")
            as_prefix = 'শুদ্ধ প্ৰশ্ন টেগ: '
        key = q['options'][q['correct']]['en']
        rule_en, rule_as = R.rule(i, sentence, key)
        filled = sentence.replace('___', key)
        q['q']['as'] = as_prefix + S.SENT[i]
        q['explanation'] = {
            'en': 'In “%s” %s The other three options do not fit here. Check: “%s”' % (sentence, rule_en, filled),
            'as': '“%s” — %s বাকী তিনিটা বিকল্প ইয়াত নাখাটে। পৰীক্ষা: “%s”' % (sentence, rule_as, filled),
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
