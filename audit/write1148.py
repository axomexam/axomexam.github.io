"""Batch 1148: show the letter-by-letter comparison and the anagram list."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import dict1148 as D  # noqa: E402
import render  # noqa: E402

F = D.F
# row 30's key was wrong and the right order was not among its options, so one option carries it now
OPT_FIX = {30: ('3, 1, 4, 2', '1, 2, 4, 3')}
KEY_FIX = {30: '1, 2, 4, 3'}


def pairs_text(seq):
    """why each neighbouring pair stands in that order"""
    out = []
    for a, b in zip(seq, seq[1:]):
        i, x, y = D.first_diff(a.lower(), b.lower())
        out.append('%s before %s because they agree up to %s, and %s has %s where %s has %s'
                   % (a, b, a[:i], a, x or 'nothing', b, y or 'nothing'))
    return '; '.join(out)


def pairs_text_as(seq):
    out = []
    for a, b in zip(seq, seq[1:]):
        i, x, y = D.first_diff(a.lower(), b.lower())
        out.append('%s ই %s ৰ আগত, কাৰণ %s লৈকে দুয়োটা একে, আৰু %s ত %s, %s ত %s'
                   % (a, b, a[:i], a, x or '-', b, y or '-'))
    return '; '.join(out)


def common_prefix(words):
    p = words[0].lower()
    for w in words[1:]:
        i, _, _ = D.first_diff(p, w.lower())
        p = p[:i]
    return p


def work(kind, n, key):
    if kind == 'arrange':
        seq = n['seq']
        order = n['order']
        en = ('Reading the four words letter by letter they fall in this order: %s. %s, so the numbers run %s'
              % (', '.join(seq), pairs_text(seq), ', '.join(str(x) for x in order)))
        as_ = ('চাৰিটা শব্দ আখৰে আখৰে তুলনা কৰিলে এই ক্ৰমত পৰে: %s। %s, সেয়ে সংখ্যাবোৰ %s হয়'
               % (', '.join(seq), pairs_text_as(seq), ', '.join(str(x) for x in order)))
        return en, as_
    if kind == 'which':
        pool = n['pool']
        seq = n['seq']
        pre = common_prefix(pool)
        pre_disp = pool[0][:len(pre)]
        tails = ', '.join('%s (%s)' % (w, w[len(pre)].lower()) for w in seq)
        pick = n['pick']
        word = 'first' if n['want'] == 'first' else 'last'
        word_as = 'প্ৰথম' if n['want'] == 'first' else 'শেষ'
        en = ('All four words begin with %s, so the next letter decides: %s. The order is %s, so %s comes %s'
              % (pre_disp, tails, ', '.join(seq), pick, word))
        as_ = ('চাৰিওটা শব্দ %s ৰে আৰম্ভ হয়, সেয়ে পৰৱৰ্তী আখৰে নিৰ্ণয় কৰে: %s। ক্ৰম %s, সেয়ে %s %s হয়'
               % (pre_disp, tails, ', '.join(seq), pick, word_as))
        return en, as_
    letters = n['letters']
    found = n['found']
    lst = ', '.join(w.upper() for w in found)
    en = ('The letters of %s make exactly %s, and no other common English word uses each letter once, so the count is %d'
          % (letters, lst, len(found)))
    as_ = ('%s ৰ আখৰবোৰে কেৱল %s শব্দ বনায়, আন কোনো চলিত ইংৰাজী শব্দই প্ৰতিটো আখৰ এবাৰকৈ ব্যৱহাৰ নকৰে, সেয়ে সংখ্যা %d'
           % (letters, lst, len(found)))
    return en, as_


def reject(kind, n, key, wrong):
    en, as_ = [], []
    if kind == 'arrange':
        seq = [w.lower() for w in n['seq']]
        rank = {w: j for j, w in enumerate(seq)}
        nums = {str(j + 1): w for j, w in enumerate(n['seq'])}
        for o in wrong:
            parts = [p.strip() for p in o['en'].split(',')]
            bad = None
            for a, b in zip(parts, parts[1:]):
                wa, wb = nums.get(a, '').lower(), nums.get(b, '').lower()
                if wa and wb and rank[wa] > rank[wb]:
                    bad = (nums[a], nums[b])
                    break
            if bad:
                i, x, y = D.first_diff(bad[0].lower(), bad[1].lower())
                en.append('%s puts %s before %s, but they agree up to %s and %s comes before %s'
                          % (o['en'], bad[0], bad[1], bad[0][:i], y, x))
                as_.append('%s ত %s, %s ৰ আগত ৰখা হৈছে, কিন্তু %s লৈকে দুয়োটা একে আৰু %s, %s ৰ আগত'
                           % (o['as'], bad[0], bad[1], bad[0][:i], y, x))
            else:
                en.append('%s does not match the order above' % o['en'])
                as_.append('%s ওপৰৰ ক্ৰমৰ লগত নিমিলে' % o['as'])
        return '; '.join(en), ', '.join(as_)
    if kind == 'which':
        want = n['want']
        for o in wrong:
            w = o['en']
            i, x, y = D.first_diff(w.lower(), n['pick'].lower())
            if want == 'first':
                en.append('%s is not first because %s comes before it: they agree up to %s, and %s has %s where %s has %s'
                          % (w, n['pick'], w[:i], n['pick'], y, w, x))
                as_.append('%s প্ৰথম নহয়, কাৰণ %s ইয়াৰ আগত: %s লৈকে দুয়োটা একে, আৰু %s ত %s, %s ত %s'
                           % (w, n['pick'], w[:i], n['pick'], y, w, x))
            else:
                en.append('%s is not last because %s comes after it: they agree up to %s, and %s has %s where %s has %s'
                          % (w, n['pick'], w[:i], n['pick'], y, w, x))
                as_.append('%s শেষ নহয়, কাৰণ %s ইয়াৰ পিছত: %s লৈকে দুয়োটা একে, আৰু %s ত %s, %s ত %s'
                           % (w, n['pick'], w[:i], n['pick'], y, w, x))
        return '; '.join(en), ', '.join(as_)
    found = n['found']
    for o in wrong:
        w = int(o['en'])
        diff = w - len(found)
        if diff > 0:
            en.append('%s would need %d more common %s, but the letters give only %s'
                      % (o['en'], diff, 'word' if diff == 1 else 'words', ', '.join(x.upper() for x in found)))
            as_.append('%s ৰ বাবে আৰু %d টা চলিত শব্দ লাগিব, কিন্তু আখৰবোৰে কেৱল %s দিয়ে'
                       % (o['as'], diff, ', '.join(x.upper() for x in found)))
        else:
            en.append('%s leaves out %d of the words the letters do make (%s)'
                      % (o['en'], -diff, ', '.join(x.upper() for x in found)))
            as_.append('%s এ আখৰবোৰে বনোৱা %d টা শব্দ এৰি দিয়ে (%s)'
                       % (o['as'], -diff, ', '.join(x.upper() for x in found)))
    return '; '.join(en), ', '.join(as_)


def main():
    qs = json.load(open('/tmp/b1148.json', encoding='utf8'))
    for i, (old, new) in OPT_FIX.items():
        for o in qs[i]['options']:
            if o['en'] == old:
                o['en'] = new
                o['as'] = new
        qs[i]['correct'] = next(j for j, o in enumerate(qs[i]['options']) if o['en'] == KEY_FIX[i])
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        got, kind, n = D.solve(i, q['q']['en'], q['options'], k_en)
        assert got == k_en, (i, got, k_en)
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_w, as_w = work(kind, n, k_en)
        en_r, as_r = reject(kind, n, k_en, wrong)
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
