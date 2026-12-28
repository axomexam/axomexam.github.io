"""Batch 1162: Assamese stems, option glosses and reasons for the degrees of comparison bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import adj1162 as A  # noqa: E402
import opt1162 as O  # noqa: E402
import render  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/degrees-of-comparison/question-001.json'
SENT_AS = {
 'She is ___ than her sister.': 'তাই তাইৰ ভনীয়েকতকৈ ___।',
 'She is the ___ girl in the class.': 'তাই শ্ৰেণীৰ ___ ছোৱালী।',
}


def row_info(q):
    en = q['q']['en']
    adj = re.search(r"of '([^']+)'", en).group(1)
    if en.startswith('The comparative degree'):
        return adj, 'comparative', 'degree', None
    if en.startswith('The superlative degree'):
        return adj, 'superlative', 'degree', None
    sent = en.split(':', 1)[1].strip()
    degree = 'comparative' if 'comparative form' in en else 'superlative'
    return adj, degree, 'sentence', sent


def wrong_desc(text, comp, sup):
    if re.search(r'\b(more|most)\s+\w+(er|est)$', text):
        return 'দুইবাৰ তুলনা'
    if text.startswith('more ') or text.startswith('most '):
        return 'more/most ৰ অপপ্ৰয়োগ'
    if comp.startswith('more ') or sup.startswith('most '):
        return 'more/most লাগে, -er/-est নহয়'
    return 'ভাষাই নগঢ়া ৰূপ'


def gloss(text, adj, used=None):
    meaning, comp, sup, _w_en, _w_as = A.ADJ[adj]
    tag = O.tag_of(text, adj, comp, sup)
    if tag == 'wrong':
        desc = wrong_desc(text, comp, sup)
        if used is not None and desc in used:
            desc = '“%s” বুলি লিখা ৰূপ' % text
        if used is not None:
            used.add(desc)
        return meaning + ' (' + desc + ')', tag
    return meaning + ' (' + O.TAG[tag][1] + ')', tag


def others(key, q, adj):
    en, as_ = [], []
    used = set()
    for o in q['options']:
        if o['en'] == key:
            continue
        _g, tag = gloss(o['en'], adj, used)
        en.append('%s is %s' % (o['en'], O.TAG[tag][0]))
        as_.append('%s (%s)' % (o['en'], O.TAG[tag][1]))
    return '; '.join(en), '; '.join(as_)


def main():
    qs = json.load(open('/tmp/b1162.json', encoding='utf8'))
    for r, q in enumerate(qs):
        adj, degree, kind, sent = row_info(q)
        meaning, comp, sup, why_en, why_as = A.ADJ[adj]
        key = q['options'][q['correct']]['en']
        degen = 'comparative' if degree == 'comparative' else 'superlative'
        degas = 'তুলনামূলক' if degree == 'comparative' else 'সৰ্বোচ্চ'
        if kind == 'degree':
            en = ('The %s degree of “%s” is “%s”, because %s.' % (degen, adj, key, why_en))
            as_ = ('“%s” ৰ %s ডিগ্ৰী “%s”, কাৰণ %s।' % (adj, degas, key, why_as))
            completed = 'the %s degree of “%s” is “%s”' % (degen, adj, key)
            completed_as = '“%s” ৰ %s ডিগ্ৰী “%s”' % (adj, degas, key)
            q['q']['as'] = ('“%s” ৰ %s ডিগ্ৰী ___।' % (adj, degas)) if '___' in q['q']['en'] \
                else ('“%s” ৰ %s ডিগ্ৰী কি?' % (adj, degas))
        else:
            en = ('The blank in “%s” needs the %s of “%s”, which is “%s”, because %s.'
                  % (sent.rstrip('.'), degen, adj, key, why_en))
            as_ = ('“%s” ত খালী ঠাইত “%s” ৰ %s ডিগ্ৰী লাগে, অৰ্থাৎ “%s”, কাৰণ %s।'
                   % (SENT_AS[sent].rstrip('।'), adj, degas, key, why_as))
            completed = sent.replace('___', key).rstrip('.')
            completed_as = SENT_AS[sent].replace('___', key).rstrip('।')
            q['q']['as'] = ('শুদ্ধ %s ৰূপ বাছনি কৰা: %s' % ('তুলনামূলক' if degree == 'comparative' else 'সৰ্বোচ্চ',
                                                       SENT_AS[sent]))
        oe, oa = others(key, q, adj)
        en += ' The other three are not that degree - %s.' % oe
        as_ += ' বাকী তিনিটা সেই ডিগ্ৰী নহয় - %s।' % oa
        en += ' Check: “%s”' % completed
        as_ += ' পৰীক্ষা: “%s”' % completed_as
        q['explanation'] = {'en': en, 'as': as_}
        used = set()
        for o in q['options']:
            o['as'] = gloss(o['en'], adj, used)[0]
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('duplicate reason: %r' % [t for t in texts if texts.count(t) > 1][:1])
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        if key not in q['explanation']['en'].split('.')[0]:
            raise SystemExit('row %d: first sentence does not name %r' % (i, key))
    bad = [(i, [o['en'] for o in q['options']]) for i, q in enumerate(qs)
           if len({o['en'] for o in q['options']}) != 4]
    if bad:
        raise SystemExit('row with repeated options: %r' % bad[:3])
    dup_as = [(i) for i, q in enumerate(qs) if len({o['as'] for o in q['options']}) != 4]
    if dup_as:
        raise SystemExit('row with repeated Assamese options: %r' % dup_as[:5])
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
