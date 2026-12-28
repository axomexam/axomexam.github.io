"""Batch 1140: write the coding working in both languages and repair the rows the solver broke."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import code1140 as C  # noqa: E402
import render  # noqa: E402

F = C.F
A = C.A

EN_RULE = ('If each letter is replaced by 26 minus its alphabet position and %s is coded as %s, then %s is coded as —')
AS_RULE = ('যদি প্ৰতিটো আখৰক 26 ৰ পৰা তাৰ বৰ্ণমালাৰ স্থান বাদ দি পোৱা সংখ্যাৰে সলনি কৰা হয় আৰু %s ক %s হিচাপে '
           "ক'ড কৰা হয়, তেন্তে %s ক ক'ড কৰা হ'ব —")


def repair_stems(qs):
    """rows 10-15 state A=26 while their own example uses 26 minus the position"""
    for i in range(10, 16):
        q = qs[i]
        m = re.search(r'and ([A-Z]+) is coded as ([\d\-]+), then ([A-Z]+) is coded as', q['q']['en'])
        w, ex, target = m.group(1), m.group(2), m.group(3)
        q['q']['en'] = EN_RULE % (w, ex, target)
        q['q']['as'] = AS_RULE % (w, ex, target)


def work(kind, n, key):
    """(English working, Assamese working)"""
    if kind in ('poscode', 'poscode_named'):
        w = n['target']
        parts = ', '.join('%s = %d' % (c, C.pos(c)) for c in w)
        return ('%s has the alphabet positions %s, so the code is %s' % (w, parts, key),
                "%s ৰ আখৰবোৰৰ বৰ্ণমালাৰ স্থান %s, সেয়ে ক'ড %s হয়" % (w, parts, key))
    if kind == 'revpos':
        w = n['target']
        parts = ', '.join('%s = 26 - %d = %d' % (c, C.pos(c), 26 - C.pos(c)) for c in w)
        return ('The rule numbers each letter as 26 minus its alphabet position, so %s gives %s' % (w, parts),
                'প্ৰতিটো আখৰৰ সংখ্যা 26 ৰ পৰা তাৰ স্থান বাদ দি পোৱা যায়, সেয়ে %s ৰ বাবে %s' % (w, parts))
    if kind == 'shift':
        w = n['target']
        parts = ', '.join('%s -> %s' % (c, C.shift(c, n['kk'])) for c in w)
        step = '%d step%s %s' % (n['k'], '' if n['k'] == 1 else 's', n['d'])
        return ('Every letter moves %s, so %s gives %s' % (step, w, parts),
                'প্ৰতিটো আখৰ %d ঘৰ %s যায়, সেয়ে %s ৰ পৰা %s পোৱা যায়'
                % (n['k'], 'আগলৈ' if n['d'] == 'forward' else 'পিছলৈ', w, parts))
    if kind in ('atbash', 'atbash_word'):
        w = n['target'] if 'target' in n else n['w']
        parts = ', '.join('%s -> %s' % (c, C.atbash(c)) for c in w)
        return ('A reverse-alphabet letter is 27 minus the position, so %s gives %s' % (w, parts),
                'ওলোটা বৰ্ণমালাৰ আখৰ 27 ৰ পৰা স্থান বাদ দিলে পোৱা যায়, সেয়ে %s ৰ পৰা %s' % (w, parts))
    if kind in ('sum', 'sum_word', 'sum_pair'):
        w = n['target'] if 'target' in n else n['w']
        parts = ' + '.join('%d' % C.pos(c) for c in w)
        return ('Adding the alphabet positions of %s gives %s = %s' % (w, parts, key),
                '%s ৰ আখৰবোৰৰ স্থান যোগ কৰিলে %s = %s' % (w, parts, key))
    if kind == 'diff':
        w = n['w']
        d = abs(C.pos(w[0]) - C.pos(w[-1]))
        return ('The first letter %s is %d and the last letter %s is %d, so the difference is %d'
                % (w[0], C.pos(w[0]), w[-1], C.pos(w[-1]), d),
                'প্ৰথম আখৰ %s ৰ স্থান %d আৰু শেষ আখৰ %s ৰ স্থান %d, সেয়ে ব্যয় %d'
                % (w[0], C.pos(w[0]), w[-1], C.pos(w[-1]), d))
    if kind in ('shift_word', 'shift_each'):
        w, ex, target = n['w'], n['ex'], n['target']
        if len(set(n['shifts'])) == 1:
            k = n['shifts'][0]
            parts = ', '.join('%s -> %s' % (c, C.shift(c, k)) for c in target)
            return ('%s becomes %s by moving every letter %d place%s forward, so %s gives %s'
                    % (w, ex, k, '' if k == 1 else 's', target, parts),
                    '%s ৰ পৰা %s পাবলৈ প্ৰতিটো আখৰ %d ঘৰ আগবঢ়োৱা হয়, সেয়ে %s ৰ পৰা %s'
                    % (w, ex, k, target, parts))
        sh = ', '.join('%s +%d' % (a, k) for a, k in zip(w, n['shifts']))
        parts = ', '.join('%s -> %s' % (c, C.shift(c, k)) for c, k in zip(target, n['shifts']))
        return ('The shifts from %s to %s are %s, so %s gives %s' % (w, ex, sh, target, parts),
                '%s ৰ পৰা %s লৈ ঘৰবোৰ %s, সেয়ে %s ৰ পৰা %s' % (w, ex, sh, target, parts))
    if kind == 'split_rev':
        t = n['target']
        h = len(t) // 2
        return ('The first half of %s is written backwards and so is the second half, so %s gives %s and %s'
                % (n['w'], t, t[:h][::-1], t[h:][::-1]),
                '%s ৰ প্ৰথম আধা আৰু শেষ আধা দুয়ো ওলোটা কৰি লিখা হয়, সেয়ে %s ৰ পৰা %s আৰু %s'
                % (n['w'], t, t[:h][::-1], t[h:][::-1]))
    if kind == 'digits':
        t = n['target']
        parts = ', '.join('%s = %s' % (c, d) for c, d in sorted(n['pairs'].items()))
        return ('The three words give the digits %s, so %s is %s' % (parts, t, key),
                "তিনিওটা শব্দৰ পৰা পোৱা অংক %s, সেয়ে %s ৰ ক'ড %s" % (parts, t, key))
    if kind == 'shared_letter':
        d = [x for c, x in zip(n['w1'], n['c1']) if c == n['common']][0]
        return ('%s and %s share the letter %s, and its digit is %s in both codes' % (n['w1'], n['w2'], n['common'], d),
                "%s আৰু %s ৰ সাধাৰণ আখৰ %s, আৰু দুয়ো ক'ডত তাৰ অংক %s" % (n['w1'], n['w2'], n['common'], d))
    if kind == 'concept_pos':
        return ('%s is written %s and %s is written %s, which are the alphabet positions of their letters, not '
                'sounds, shapes or reversed positions' % (n['w1'], n['c1'], n['w2'], n['c2']),
                '%s ক %s আৰু %s ক %s লিখা হয়, যি তেওঁলোকৰ আখৰৰ বৰ্ণমালাৰ স্থান — শব্দ, আকৃতি বা ওলোটা স্থান নহয়'
                % (n['w1'], n['c1'], n['w2'], n['c2']))
    if kind == 'reverse':
        return ('Writing %s from the last letter to the first gives %s' % (n['w'], n['w'][::-1]),
                '%s ক শেষৰ আখৰৰ পৰা আগলৈ লিখিলে %s পোৱা যায়' % (n['w'], n['w'][::-1]))
    if kind == 'reverse_word':
        return ('The code writes %s backwards to get %s, so %s is written backwards too' % (n['w'], n['ex'], n['target']),
                "ক'ডত %s ক ওলোটা কৰি %s লিখা হয়, সেয়ে %s কও ওলোটা কৰি লিখা হয়" % (n['w'], n['ex'], n['target']))
    if kind == 'num_letter':
        p = n['pairs'][0]
        return ('%s is the %dth letter of the alphabet, so each number names a letter by its position and %d is the '
                '%dth letter' % (p[1], p[0], n['target'], n['target']),
                '%s হৈছে বৰ্ণমালাৰ %d নং আখৰ, সেয়ে সংখ্যাই আখৰৰ স্থান বুজায় আৰু %d হৈছে %d নং আখৰ'
                % (p[1], p[0], n['target'], n['target']))
    if kind == 'concat':
        t = n['target']
        parts = ', '.join('%s = %d' % (c, C.pos(c)) for c in t)
        return ('Each letter is replaced by its position and the numbers are joined, so %s gives %s' % (t, parts),
                'প্ৰতিটো আখৰৰ স্থান লৈ সংখ্যাবোৰ কাষে কাষে লগোৱা হয়, সেয়ে %s ৰ বাবে %s' % (t, parts))
    return ('The rule gives %s' % key, 'নিয়ম অনুসৰি %s' % key)


def reject(key, wrong):
    """(English rejection, Assamese rejection)"""
    en, as_ = [], []
    if '-' in key:
        kp = key.split('-')
        for o in wrong:
            t = o['en']
            if '-' in t:
                tp = t.split('-')
                for j, (a, b) in enumerate(zip(kp, tp)):
                    if a != b:
                        en.append('%s puts %s where the rule puts %s' % (t, b, a))
                        as_.append("%s ত %s ৰ ঠাইত %s হ'ব লাগে" % (t, b, a))
                        break
            else:
                en.append('%s is not a position code at all' % t)
                as_.append("%s কোনো স্থানৰ ক'ড নহয়" % t)
        return '; '.join(en), ', '.join(as_)
    if key.isdigit():
        return ('; '.join('%s is not the value the rule gives' % o['en'] for o in wrong),
                ', '.join('%s ৰ বাবে নিয়মে এই মান নিদিয়ে' % o['as'] for o in wrong))
    if len(key) == 1:
        return ('; '.join('%s is the letter for a different number' % o['en'] for o in wrong),
                ', '.join('%s আন সংখ্যাৰ আখৰ' % o['as'] for o in wrong))
    for o in wrong:
        t = o['en']
        if len(t) == len(key):
            for j, (a, b) in enumerate(zip(key, t)):
                if a != b:
                    en.append('%s has %s where the rule puts %s' % (t, b, a))
                    as_.append("%s ত %s ৰ ঠাইত %s হ'ব লাগে" % (t, b, a))
                    break
        else:
            en.append('%s is a different code' % t)
            as_.append("%s বেলেগ ক'ড" % t)
    return '; '.join(en), ', '.join(as_)


def main():
    qs = json.load(open(F, encoding='utf8'))
    old = json.load(open('/tmp/b1140.json', encoding='utf8'))
    repair_stems(qs)
    # row 71: GO = 7-15 and TO = 20-15, so GOT = 7-15-20, which is the third option
    qs[71]['correct'] = [o['en'] for o in qs[71]['options']].index('71520')
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = C.solve(i, old[i]['q']['en'], q['options'], q['options'][key]['en'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_w, as_w = work(kind, n, k_en)
        en_r, as_r = reject(k_en, wrong)
        q['explanation'] = {'en': '%s. So the answer is %s. The other options fail: %s.' % (en_w, k_en, en_r),
                            'as': '%s। সেয়ে উত্তৰ %s। আন বিকল্পবোৰ নিমিলে: %s।' % (as_w, k_as, as_r)}
        texts.append(q['explanation']['en'])
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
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
