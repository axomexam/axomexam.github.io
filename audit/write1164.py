"""Batch 1164: Assamese stems, option glosses and reasons for the narration bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import rule1164 as R  # noqa: E402
import sent1164 as S  # noqa: E402
import tag1164 as T  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/narration/question-001.json'
PREFIX = 'Change into indirect speech: '


def main():
    qs = json.load(open('/tmp/b1164.json', encoding='utf8'))
    for i, q in enumerate(qs):
        quote = q['q']['en'][len(PREFIX):].strip()
        key = q['options'][q['correct']]['en']
        rule_en, rule_as, meaning = R.rule(i, q)
        group = R.group_of(i)
        q['q']['as'] = 'পৰোক্ষ উক্তিলৈ ৰূপান্তৰ কৰক: %s (অৰ্থাৎ %s)' % (quote, meaning.rstrip('।'))
        text_en = rule_en + ' The other three options do not fit here.' + ' Check: “%s”' % key
        text_as = rule_as + ' বাকী তিনিটা বিকল্প ইয়াত নাখাটে।' + ' পৰীক্ষা: “%s”' % meaning
        q['explanation'] = {'en': text_en, 'as': text_as}
        for o in q['options']:
            t = T.tag(o['en'], key, i, group)
            o['as'] = meaning if not t else '%s — %s' % (meaning.rstrip('।'), t)
    texts = [q['explanation']['en'] for q in qs]
    assert len(set(texts)) == len(texts), 'duplicate reason'
    bad = [i for i, q in enumerate(qs) if len({o['en'] for o in q['options']}) != 4]
    assert not bad, 'repeated English options %r' % bad
    bad = [i for i, q in enumerate(qs) if len({o['as'] for o in q['options']}) != 4]
    assert not bad, 'repeated Assamese options %r' % bad
    bad = [i for i, q in enumerate(qs) if q['options'][q['correct']]['en'] not in q['explanation']['en']]
    assert not bad, 'key not named in reason %r' % bad
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
