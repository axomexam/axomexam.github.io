"""Batch 1145: show the counting or the chain in both languages."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import rank1145 as R  # noqa: E402
import render  # noqa: E402

F = R.F
ASK_AS = {'tallest': 'সবাতোকৈ ওখ', 'shortest': 'সবাতোকৈ চাপৰ', 'oldest': 'সবাতোকৈ বয়সীয়াল',
          'youngest': 'সবাতোকৈ কম বয়সীয়া', 'first': 'প্ৰথম', 'highest': 'সৰ্বাধিক নম্বৰ',
          'second tallest': 'দ্বিতীয় ওখ', 'middle': 'মাজত'}
ASK_EN = {'tallest': 'tallest', 'shortest': 'shortest', 'oldest': 'oldest', 'youngest': 'youngest',
          'first': 'first to finish', 'highest': 'highest scorer', 'second tallest': 'second tallest',
          'middle': 'one in the middle'}


def work(kind, n, key):
    if kind == 'total':
        a, b, key = n['a'], n['b'], int(key)
        return ('Both ranks count the same person, so the total is %d + %d - 1 = %d' % (a, b, key),
                'দুয়োটা স্থানে একে ব্যক্তিকেই ধৰা পৰে, সেয়ে মুঠ = %d + %d - 1 = %d' % (a, b, key))
    if kind == 'mirror':
        N, r, key = n['N'], n['r'], int(key)
        opp = {'left': 'right', 'top': 'bottom', 'front': 'back', 'right': 'left'}[n['side']]
        side_as = {'right': 'সোঁ', 'bottom': 'তল', 'back': 'পিছ', 'left': 'বাওঁ'}[opp]
        return ('The row holds %d persons, and %d of them stand up to and including the person, so from the other end the '
                'place is %d - %d + 1 = %d' % (N, r, N, r, key),
                'শাৰীত মুঠ %d জন আছে, আৰু %d তম স্থানলৈকে তেওঁক ধৰি %d জন, সেয়ে %s মূৰৰ পৰা স্থান %d - %d + 1 = %d'
                % (N, r, r, side_as, N, r, key))
    if kind == 'between':
        N, l, r, key = n['N'], n['l'], n['r'], int(key)
        return ('Of the %d in the row, %d stand up to the first person and %d after the second, so %d - %d - %d = %d stand '
                'between them' % (N, l, r, N, l, r, key),
                'শাৰীৰ %d জনৰ পৰা প্ৰথমজনলৈকে %d জন আৰু দ্বিতীয়জনৰ পিছত %d জন, সেয়ে মাজত %d - %d - %d = %d জন'
                % (N, l, r, N, l, r, key))
    seq = ' > '.join(n['seq'])
    pairs = ', '.join('%s above %s' % (a, b) for a, b in n['rel'])
    pairs_as = ', '.join('%s, %s তকৈ ওপৰত' % (a, b) for a, b in n['rel'])
    ask = n['ask']
    return ('The statements say %s, and chaining them gives %s, so the %s is %s'
            % (pairs, seq, ASK_EN[ask], key),
            'প্ৰশ্নত কোৱা হৈছে %s, আৰু শৃংখলাবদ্ধ কৰিলে %s পোৱা যায়, সেয়ে %s হৈছে %s'
            % (pairs_as, seq, ASK_AS[ask], key))


def corr(k):
    if k == 0:
        return 'with no correction'
    return '%s %d' % ('+' if k > 0 else '-', abs(k))


def corr_as(k):
    if k == 0:
        return 'কোনো শুদ্ধি নোহোৱাকৈ'
    return '%s %d' % ('+' if k > 0 else '-', abs(k))


def reject(kind, key, wrong, n):
    en, as_ = [], []
    if kind == 'total':
        a, b, key = n['a'], n['b'], int(key)
        for o in wrong:
            t = o['en']
            k = int(t) - (a + b)
            en.append('%s would need %d + %d %s, but the person is counted in both ranks, so exactly one must come off'
                      % (t, a, b, corr(k)))
            as_.append('%s ৰ বাবে %d + %d %s লাগিব, কিন্তু ব্যক্তিজন দুয়ো স্থানতে ধৰা পৰে, সেয়ে এটা বাদ যাব'
                       % (o['as'], a, b, corr_as(k)))
        return '; '.join(en), ', '.join(as_)
    if kind == 'mirror':
        N, r, key = n['N'], n['r'], int(key)
        for o in wrong:
            t = o['en']
            k = int(t) - (N - r)
            en.append('%s would need %d - %d %s, but the person stands at both ends of the count, so the correction is +1'
                      % (t, N, r, corr(k)))
            as_.append('%s ৰ বাবে %d - %d %s লাগিব, কিন্তু ব্যক্তিজন দুয়ো মূৰৰ গণনাত আছে, সেয়ে শুদ্ধি +1'
                       % (o['as'], N, r, corr_as(k)))
        return '; '.join(en), ', '.join(as_)
    if kind == 'between':
        N, l, r, key = n['N'], n['l'], n['r'], int(key)
        for o in wrong:
            t = o['en']
            en.append('%s is %d away from %d - %d - %d, so it counts the wrong block of the row'
                      % (t, abs(int(t) - (N - l - r)), N, l, r))
            as_.append('%s, %d - %d - %d ৰ পৰা %d আঁতৰত, সেয়ে ই শাৰীৰ ভুল অংশ গণিছে'
                       % (o['as'], N, l, r, abs(int(t) - (N - l - r))))
        return '; '.join(en), ', '.join(as_)
    above, better = n['above'], n['better']
    ask = n['ask']
    for o in wrong:
        t = o['en']
        if ask in ('tallest', 'oldest', 'first', 'highest', 'second tallest'):
            if above.get(t):
                en.append('%s has %s above it, so it cannot be the %s' % (t, ', '.join(sorted(above[t])), ASK_EN[ask]))
                as_.append('%s ৰ ওপৰত %s আছে, সেয়ে ই %s নহয়' % (o['as'], ', '.join(sorted(above[t])), ASK_AS[ask]))
            else:
                en.append('%s is not the %s the statements force' % (t, ASK_EN[ask]))
                as_.append('%s প্ৰশ্নত নিৰ্ধাৰিত %s নহয়' % (o['as'], ASK_AS[ask]))
        else:
            if better.get(t):
                en.append('%s has %s below it, so it cannot be the %s' % (t, ', '.join(sorted(better[t])), ASK_EN[ask]))
                as_.append('%s ৰ তলত %s আছে, সেয়ে ই %s নহয়' % (o['as'], ', '.join(sorted(better[t])), ASK_AS[ask]))
            else:
                en.append('%s is not the %s the statements force' % (t, ASK_EN[ask]))
                as_.append('%s প্ৰশ্নত নিৰ্ধাৰিত %s নহয়' % (o['as'], ASK_AS[ask]))
    return '; '.join(en), ', '.join(as_)


def main():
    qs = json.load(open('/tmp/b1145.json', encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = R.solve(i, q['q']['en'], q['options'], q['options'][key]['en'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_w, as_w = work(kind, n, k_en)
        en_r, as_r = reject(kind, k_en, wrong, n)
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
