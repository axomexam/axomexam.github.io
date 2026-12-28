"""Batch 1163: Assamese stems, option glosses and the rule-based reasons for the general grammar bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import gloss1163 as G  # noqa: E402
import render  # noqa: E402
import rule1163 as R  # noqa: E402
import sent1163 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/general-grammar/question-001.json'
PREFIX = 'Choose the correct option: '


def main():
    qs = json.load(open('/tmp/b1163.json', encoding='utf8'))
    for i, q in enumerate(qs):
        en = q['q']['en']
        prefixed = en.startswith(PREFIX)
        sentence = en[len(PREFIX):].strip() if prefixed else en.strip()
        key = q['options'][q['correct']]['en']
        rule_en, rule_as = R.RULES[i]
        if '___' in sentence:
            filled = sentence.replace('___', key).rstrip('.').strip()
            filled_as = S.SENT[sentence].replace('___', key).rstrip('।').strip()
        else:
            filled = sentence.rstrip('.').strip() + ' - ' + key
            filled_as = S.SENT[sentence].rstrip('।').strip()
        text_en = rule_en
        text_as = rule_as
        text_en += ' The other three options do not fit here.'
        text_as += ' বাকী তিনিটা বিকল্প ইয়াত নাখাটে।'
        text_en += ' Check: “%s”' % filled
        text_as += ' পৰীক্ষা: “%s”' % filled_as
        q['explanation'] = {'en': text_en, 'as': text_as}
        q['q']['as'] = ('শুদ্ধ বিকল্প বাছনি কৰা: ' + S.SENT[sentence]) if prefixed else S.SENT[sentence]
        for o in q['options']:
            g = G.gloss(o['en'])
            if g is None:
                raise SystemExit('row %d: no gloss for %r' % (i, o['en']))
            o['as'] = g
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('duplicate reason: %r' % [t for t in texts if texts.count(t) > 1][:1])
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        first = q['explanation']['en'].split('. ')[0]
        norm = lambda x: x.replace('’', "'").replace('‘', "'").lower()
        if norm(key.rstrip('.')) not in norm(first):
            raise SystemExit('row %d: first sentence does not name %r -> %r' % (i, key, first))
    bad = [i for i, q in enumerate(qs) if len({o['en'] for o in q['options']}) != 4]
    if bad:
        raise SystemExit('rows with repeated options: %r' % bad)
    bad = [(i, [o['as'] for o in q['options']]) for i, q in enumerate(qs)
           if len({o['as'] for o in q['options']}) != 4]
    if bad:
        raise SystemExit('rows with repeated Assamese options: %r' % bad[:4])
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
