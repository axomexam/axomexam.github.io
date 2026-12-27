"""Batch 1138: write the blood-relation chain in both languages and rebuild the stems that printed their answer."""
import json
import sys

sys.path.insert(0, 'audit')
import kin1138 as K  # noqa: E402
import render  # noqa: E402

F = K.F


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        if i in K.STEM_FIX:
            en_stem, as_stem = K.STEM_FIX[i]
            q['q']['en'] = en_stem
            q['q']['as'] = as_stem
        chain_en, chain_as = K.CHAIN[i]
        k_en = q['options'][key]['en']
        k_as = q['options'][key]['as']
        wrong_en = [(o['en'], K.GLOSS[o['en']][0]) for j, o in enumerate(q['options']) if j != key]
        wrong_as = [(o['as'], K.GLOSS[o['en']][1]) for j, o in enumerate(q['options']) if j != key]
        rej_en = ('The other three options name other relations: %s; none of them follows from the statement'
                  % ', '.join('%s is %s' % (n, g) for n, g in wrong_en))
        rej_as = ('আন তিনিটা বিকল্পে আন সম্পৰ্ক বুজায়: %s; তাৰ কোনোৱেই কথাৰ পৰা নোলায়'
                  % ', '.join('%s হৈছে %s' % (n, g) for n, g in wrong_as))
        en = ('The chain runs in one step at a time: %s. So %s is the answer. %s, and the chain leaves no '
              'second relation open.' % (chain_en, k_en, rej_en))
        as_ = ('শৃংখলটো এটা এটাকৈ আগবাঢ়ে: %s। সেয়ে %s হয় উত্তৰ। %s, আৰু এই শৃংখলত দ্বিতীয় কোনো সম্পৰ্ক নাই।'
               % (chain_as, k_as, rej_as))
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
