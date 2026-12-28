"""Batch 1147: show the region arithmetic for every two-set and three-set row."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import venn1147 as V  # noqa: E402
import render  # noqa: E402

F = V.F
VERB = r'(?:play|like|read|speak|study|eat|passed in|passed)'


def labels_en(stem):
    body = stem.split('How many')[0]
    return [m.group(2).strip() for m in re.finditer(r'(\d+)\s+%s\s+(.+?)(?=\s+and\s+\d|,|\.|$)' % VERB, body)]


def labels_as(stem):
    body = stem.split('কিমান')[0] if 'কিমান' in stem else stem
    return [m.group(1).strip().rstrip(',।') for m in
            re.finditer(r'\d+\s+জনে\s+(.+?)(?=\s+আৰু\s+\d|,|।|$)', body)]


def work(n, key):
    k = int(key)
    if 'x' in n:
        N, a, b, x, u = n['N'], n['a'], n['b'], n['x'], n['union']
        kind = n['kind']
        la, lb = n.get('la', 'the first'), n.get('lb', 'the second')
        laa, lbb = n.get('la_as', la), n.get('lb_as', lb)
        if kind == 'union':
            en = ('The two counts %d and %d include the %d who are in both twice, so those in at least one are '
                  '%d + %d - %d = %d' % (a, b, x, a, b, x, u))
            as_ = ('দুয়োটা গণনা %d আৰু %d ত দুয়োটাৰ %d জন দুবাৰ ধৰা পৰে, সেয়ে অন্ততঃ এটাত থকা লোক %d + %d - %d = %d'
                   % (a, b, x, a, b, x, u))
        elif kind == 'neither':
            en = ('The two counts %d and %d include the %d who are in both twice, so %d + %d - %d = %d are in at least one, '
                  'and of the %d, %d - %d = %d are in neither' % (a, b, x, a, b, x, u, N, N, u, k))
            as_ = ('দুয়োটা গণনা %d আৰু %d ত দুয়োটাৰ %d জন দুবাৰ ধৰা পৰে, সেয়ে অন্ততঃ এটাত %d + %d - %d = %d জন, আৰু '
                   '%d জনৰ পৰা %d - %d = %d জনে এটাও নহয়' % (a, b, x, a, b, x, u, N, N, u, k))
        elif kind == 'one':
            en = ('%d - %d = %d are in %s only and %d - %d = %d are in %s only, so %d + %d = %d are in exactly one'
                  % (a, x, a - x, la, b, x, b - x, lb, a - x, b - x, k))
            as_ = ('কেৱল %sত %d - %d = %d জন, কেৱল %sত %d - %d = %d জন, সেয়ে ঠিক এটাত %d + %d = %d জন'
                   % (laa, a, x, a - x, lbb, b, x, b - x, a - x, b - x, k))
        else:
            s = a if kind == 'onlya' else b
            lab = la if kind == 'onlya' else lb
            laba = laa if kind == 'onlya' else lbb
            en = ('Of the %d in %s, %d are also in the other group, so %d - %d = %d are in %s only'
                  % (s, lab, x, s, x, k, lab))
            as_ = ('%sৰ %d জনৰ ভিতৰত %d জন আনটোতো আছে, সেয়ে %d - %d = %d জন কেৱল %sত'
                   % (laba, s, x, s, x, k, laba))
        return en, as_
    N, a, b, c = n['N'], n['a'], n['b'], n['c']
    ab, bc, ac, abc, S = n['ab'], n['bc'], n['ac'], n['abc'], n['S']
    kind = n['kind']
    oa, ob, oc = n['only']['a'], n['only']['b'], n['only']['c']
    pair = '%d + %d + %d = %d' % (ab, bc, ac, S)
    if kind == 'union':
        en = ('The three counts add the pairs twice and the %d who are in all three three times, so those in at least one '
              'are %d + %d + %d - %d - %d - %d + %d = %d' % (abc, a, b, c, ab, bc, ac, abc, n['union']))
        as_ = ('তিনিওটা গণনাত যোৰবোৰ দুবাৰ আৰু তিনিওটাত থকা %d জন তিনিবাৰ ধৰা পৰে, সেয়ে অন্ততঃ এটাত থকা লোক '
               '%d + %d + %d - %d - %d - %d + %d = %d' % (abc, a, b, c, ab, bc, ac, abc, n['union']))
    elif kind == 'neither':
        en = ('The union is %d + %d + %d - %d - %d - %d + %d = %d, so of the %d, %d - %d = %d are in none'
              % (a, b, c, ab, bc, ac, abc, n['union'], N, N, n['union'], k))
        as_ = ('সংযোগ %d + %d + %d - %d - %d - %d + %d = %d, সেয়ে %d জনৰ পৰা %d - %d = %d জনে এটাও নহয়'
               % (a, b, c, ab, bc, ac, abc, n['union'], N, N, n['union'], k))
    elif kind == 'one':
        en = ('Only the first is %d - %d - %d + %d = %d, only the second is %d - %d - %d + %d = %d and only the third is '
              '%d - %d - %d + %d = %d, so exactly one is %d + %d + %d = %d'
              % (a, ab, ac, abc, oa, b, ab, bc, abc, ob, c, ac, bc, abc, oc, oa, ob, oc, k))
        as_ = ('কেৱল প্ৰথমটো %d - %d - %d + %d = %d, কেৱল দ্বিতীয়টো %d - %d - %d + %d = %d, কেৱল তৃতীয়টো '
               '%d - %d - %d + %d = %d, সেয়ে ঠিক এটাত %d + %d + %d = %d জন'
               % (a, ab, ac, abc, oa, b, ab, bc, abc, ob, c, ac, bc, abc, oc, oa, ob, oc, k))
    elif kind == 'two':
        en = ('The three pairs are %s, and the %d who are in all three sit inside each pair, so exactly two is '
              '%d - 3 x %d = %d' % (pair, abc, S, abc, k))
        as_ = ('তিনিওটা যোৰ %s, আৰু তিনিওটাত থকা %d জন প্ৰতিটো যোৰৰ ভিতৰত আছে, সেয়ে ঠিক দুটাত %d - 3 x %d = %d জন'
               % (pair, abc, S, abc, k))
    elif kind == 'atleasttwo':
        en = ('The three pairs are %s, and the %d who are in all three are counted in two pairs each, so at least two is '
              '%d - 2 x %d = %d' % (pair, abc, S, abc, k))
        as_ = ('তিনিওটা যোৰ %s, আৰু তিনিওটাত থকা %d জন দুটাকৈ যোৰত ধৰা পৰে, সেয়ে অন্ততঃ দুটাত %d - 2 x %d = %d জন'
               % (pair, abc, S, abc, k))
    elif kind == 'all':
        en = 'The statements give the number who are in all three directly as %d' % k
        as_ = 'বিবৃতিতেই তিনিওটাত থকা লোকৰ সংখ্যা %d বুলি দিয়া আছে' % k
    else:
        s = {'onlya': a, 'onlyb': b, 'onlyc': c}[kind]
        p, q = {'onlya': (ab, ac), 'onlyb': (ab, bc), 'onlyc': (ac, bc)}[kind]
        en = ('Only that group is %d - %d - %d + %d = %d, taking off the two pairs and putting the %d who are in all three '
              'back once' % (s, p, q, abc, k, abc))
        as_ = ('কেৱল সেইটো %d - %d - %d + %d = %d, দুয়োটা যোৰ বাদ দি তিনিওটাৰ %d জনক এবাৰ ঘূৰাই দিয়া হৈছে'
               % (s, p, q, abc, k, abc))
    return en, as_


def reject(n, key, wrong):
    k = int(key)
    en, as_ = [], []
    two = 'x' in n
    for o in wrong:
        w = int(o['en'])
        if two:
            a, b, x, N = n['a'], n['b'], n['x'], n['N']
            kind = n['kind']
            if kind == 'union':
                xp = a + b - w
            elif kind == 'neither':
                xp = a + b - N + w
            elif kind == 'onlya':
                xp = a - w
            elif kind == 'onlyb':
                xp = b - w
            else:
                xp = (a + b - w) / 2
            if xp == int(xp) and xp >= 0:
                en.append('%s would need the overlap to be %d instead of %d' % (o['en'], xp, x))
                as_.append('%s ৰ বাবে দুয়োটাৰ মিল %d হ\'ব লাগিব, কিন্তু মিল %d' % (o['as'], xp, x))
            else:
                en.append('%s is %d away from the correct %d' % (o['en'], abs(w - k), k))
                as_.append('%s শুদ্ধ %d ৰ পৰা %d আঁতৰত' % (o['as'], k, abs(w - k)))
        else:
            a, b, c = n['a'], n['b'], n['c']
            ab, bc, ac, abc, S = n['ab'], n['bc'], n['ac'], n['abc'], n['S']
            kind = n['kind']
            if kind in ('union', 'neither'):
                ap = w - (a + b + c) + S
            elif kind == 'one':
                ap = (w - (a + b + c) + 2 * S) / 3
            elif kind == 'two':
                ap = (S - w) / 3
            elif kind == 'atleasttwo':
                ap = (S - w) / 2
            elif kind == 'all':
                ap = w
            else:
                s = {'onlya': a, 'onlyb': b, 'onlyc': c}[kind]
                p, q = {'onlya': (ab, ac), 'onlyb': (ab, bc), 'onlyc': (ac, bc)}[kind]
                ap = w - s + p + q
            if ap == int(ap) and ap >= 0:
                en.append('%s would need the all-three figure to be %d instead of %d' % (o['en'], ap, abc))
                as_.append('%s ৰ বাবে তিনিওটাৰ সংখ্যা %d হ\'ব লাগিব, কিন্তু সেইটো %d' % (o['as'], ap, abc))
            else:
                en.append('%s is %d away from the correct %d' % (o['en'], abs(w - k), k))
                as_.append('%s শুদ্ধ %d ৰ পৰা %d আঁতৰত' % (o['as'], k, abs(w - k)))
    return '; '.join(en), ', '.join(as_)


def main():
    qs = json.load(open('/tmp/b1147.json', encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = V.solve(i, q['q']['en'], q['options'], q['options'][key]['en'])
        assert got == q['options'][key]['en'], (i, got)
        le, la_ = labels_en(q['q']['en']), labels_as(q['q']['as'])
        if len(le) >= 2:
            n['la'], n['lb'] = le[0], le[1]
        if len(la_) >= 2:
            n['la_as'], n['lb_as'] = la_[0], la_[1]
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_w, as_w = work(n, k_en)
        en_r, as_r = reject(n, k_en, wrong)
        q['explanation'] = {'en': '%s. So the answer is %s. The other options fail: %s.' % (en_w, k_en, en_r),
                            'as': '%s। সেয়ে সঠিক বিকল্প %s। আন বিকল্পবোৰ নিমিলে: %s।' % (as_w, k_as, as_r)}
        texts.append(q['explanation']['en'])
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
    if dup:
        idx = collections.defaultdict(list)
        for j, x in enumerate(texts):
            idx[x].append(j)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()
