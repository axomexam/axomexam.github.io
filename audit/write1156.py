"""Batch 1156: keys, option glosses, Assamese stems and reasons for the ordering bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import order1156 as O  # noqa: E402
import render  # noqa: E402
import sents1156 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/paragraph-ordering/question-001.json'
DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
KIND = {0: 'arrange', 1: 'first', 2: 'last', 3: 'after', 4: 'pair'}


def sentences(stem, marker):
    body = stem.split('?', 1)[-1] if marker == '?' else stem.split(':', 1)[-1]
    return [p.strip() for p in re.split(r'(?<=\.)\s+', body) if p.strip()]


def as_order(qas, marker):
    return sentences(qas, marker)


def main():
    qs = json.load(open('/tmp/b1156.json', encoding='utf8'))
    groups = []
    for g in range(0, len(qs), 5):
        en = sentences(re.sub(r'\([A-E]\)\s*', '', qs[g + 1]['q']['en']), '?')
        as_ = [S.SENT[s] for s in en]
        groups.append((en, as_))
    where = {}
    for gi, (order, _) in enumerate(groups):
        for i, s in enumerate(order):
            where[s] = (gi, i)
    reversed_opts = []
    for gi, (order, order_as) in enumerate(groups):
        base = gi * 5
        why_en, why_as = O.WHY[gi]
        # arrange row: the key must be the permutation that restores the paragraph order
        labels = {m.group(1): m.group(2).strip()
                  for m in re.finditer(r'\(([A-E])\)\s*(.+?)(?=\s*\([A-E]\)|$)', qs[base]['q']['en'].split(':', 1)[1])}
        seq = sorted(labels, key=lambda L: order.index(labels[L]))
        expect = ', '.join(seq)
        opts = [o['en'] for o in qs[base]['options']]
        if expect not in opts:
            raise SystemExit('row %d: the correct order %r is not among the options' % (base, expect))
        qs[base]['correct'] = opts.index(expect)
        # pair row: an option that is a correct pair inside its own paragraph is a second right answer
        pr = base + 4
        key_text = qs[pr]['options'][qs[pr]['correct']]['en']
        for oi, o in enumerate(qs[pr]['options']):
            if oi == qs[pr]['correct']:
                continue
            a, b = [x.strip() for x in o['en'].split('->')]
            if a in where and b in where and where[a][0] == where[b][0] and where[b][1] == where[a][1] + 1:
                o['en'] = '%s -> %s' % (b, a)
                reversed_opts.append((pr, oi))
        for k in range(5):
            q = qs[base + k]
            kind = KIND[k]
            if kind == 'arrange':
                en_txt, as_txt = O.build('arrange', order, order_as, why_en, why_as, expect)
            elif kind == 'first':
                en_txt, as_txt = O.build('first', order, order_as, why_en, why_as, None)
            elif kind == 'last':
                en_txt, as_txt = O.build('last', order, order_as, why_en, why_as, None)
            elif kind == 'after':
                ref = re.search(r"after this sentence\?\s*'(.+?)'", q['q']['en']).group(1).strip()
                i = order.index(ref)
                pair, pair_as = order[i:i + 2], order_as[i:i + 2]
                en_txt, as_txt = O.build('after', pair, pair_as, why_en, why_as, None)
            else:
                key_pair = [x.strip() for x in q['options'][q['correct']]['en'].split('->')]
                en_txt, as_txt = O.build('pair', key_pair, [S.SENT[s] for s in key_pair], why_en, why_as, None)
            q['explanation'] = {'en': en_txt, 'as': as_txt.translate(DIGITS)}
        # Assamese stem: the passage itself must read in Assamese
        for k in range(5):
            q = qs[base + k]
            for s_en, s_as in zip(order, order_as):
                q['q']['as'] = q['q']['as'].replace(s_en, s_as)
    for q in qs:
        for o in q['options']:
            t = o['en']
            if re.fullmatch(r'[A-E](?:,\s*[A-E])+', t):
                o['as'] = '%s — ক্ৰম: %s' % (t, ' → '.join(x.strip() for x in t.split(',')))
            elif '->' in t:
                a, b = [x.strip() for x in t.split('->')]
                o['as'] = '%s -> %s' % (S.SENT[a], S.SENT[b])
            else:
                o['as'] = S.SENT[t]
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('two rows share a sentence')
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)), 'reversed', len(reversed_opts),
          'min en', min(len(t) for t in texts), 'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
