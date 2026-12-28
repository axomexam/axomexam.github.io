"""Batch 1137: write the analogy relation in both languages and apply the repairs the distractors force."""
import json
import sys

sys.path.insert(0, 'audit')
import analogy1137 as A  # noqa: E402
import render  # noqa: E402

F = A.F


def apply_fix(q, fixes):
    for o in q['options']:
        if o['en'] in fixes:
            en, as_ = fixes[o['en']]
            o['en'] = en
            o['as'] = as_


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        d = A.DATA[i]
        apply_fix(q, A.FIX.get(i, {}))
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        L = 'ABCD'[key]
        parts = [p.strip() for p in q['q']['en'].split('::')]
        a, b = [x.strip() for x in parts[0].split(':')]
        c = parts[1].replace('?', '').strip().rstrip(':').strip()
        k_en = q['options'][key]['en']
        k_as = q['options'][key]['as']
        sa, sb, sc = d['stem']
        q['q']['as'] = '%s : %s :: %s : ?' % (sa, sb, sc)
        en = ('%s, which means %s takes %s. %s. Check: %s : %s :: %s : %s.'
              % (d['rel_en'], c, k_en, d['why_en'], a, b, c, k_en))
        as_ = ('%s। অৰ্থাৎ %sৰ লগত %s মিলে। %s। নিশ্চিত হওক: %s : %s :: %s : %s।'
               % (d['rel_as'], sc, k_as, d['why_as'], sa, sb, sc, k_as))
        q['explanation'] = {'en': en, 'as': as_}
        texts.append(en)
    import collections
    dup = [x for x, n in collections.Counter(texts).items() if n > 1]
    if dup:
        idx = collections.defaultdict(list)
        for i, x in enumerate(texts):
            idx[x].append(i)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()
