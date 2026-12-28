"""Batch 1132: write the odd-one-out reasoning from the measured figures, in both languages."""
import json
import sys

sys.path.insert(0, 'audit')
import classify1132 as C  # noqa: E402
import render  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-classification/question-001.json'
DIR_EN = {0: 'pointing right', 1: 'pointing down-right', 2: 'pointing down', 3: 'pointing down-left',
          4: 'pointing left', 5: 'pointing up-left', 6: 'pointing up', 7: 'pointing up-right'}
DIR_AS = {0: 'সোঁফাললৈ মূৰ কৰা', 1: 'তল-সোঁফাললৈ মূৰ কৰা', 2: 'তললৈ মূৰ কৰা', 3: 'তল-বাওঁফাললৈ মূৰ কৰা',
          4: 'বাওঁফাললৈ মূৰ কৰা', 5: 'ওপৰ-বাওঁফাললৈ মূৰ কৰা', 6: 'ওপৰলৈ মূৰ কৰা', 7: 'ওপৰ-সোঁফাললৈ মূৰ কৰা'}
KIND_EN = {'polygon': 'polygons', 'rect': 'squares', 'circle': 'circles', 'oval': 'ovals',
           'curve': 'open curves', 'polyline': 'open outlines'}
KIND_AS = {'polygon': 'বহুভুজ', 'rect': 'বৰ্গ', 'circle': 'বৃত্ত', 'oval': 'উপবৃত্ত',
           'curve': 'খোলা বক্ৰৰেখা', 'polyline': 'খোলা ৰেখা'}
NUM_EN = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight'}
NUM_AS = {1: 'এক', 2: 'দুই', 3: 'তিনি', 4: 'চাৰি', 5: 'পাঁচ', 6: 'ছয়', 7: 'সাত', 8: 'আঠ'}
ORDER = ['closed', 'fill', 'sides', 'parity', 'dots', 'dotline', 'dir', 'nest', 'length', 'width',
         'mirror', 'regular', 'convex', 'kind']


def shared(panel_sig):
    return panel_sig


def phrases(feature, s, group):
    """(what the three share, EN), (what the three share, AS), (what the odd one is, EN), (AS)"""
    if feature == 'kind':
        k = s['kind']
        return ('all %s' % KIND_EN.get(k, k), 'সকলো %s' % KIND_AS.get(k, k),
                'a single %s' % KIND_EN.get(k, k).rstrip('s'), KIND_AS.get(k, k))
    if feature == 'fill':
        if group == 'filled':
            return ('all filled', 'সকলো ভৰা', 'an empty outline', 'কেৱল ৰেখাৰ পৰিধি')
        return ('all empty outlines', 'সকলো কেৱল ৰেখাৰ পৰিধি', 'a filled figure', 'ভৰা চিত্ৰ')
    if feature == 'sides':
        n = s['n']
        return ('all with %s sides' % NUM_EN.get(group, group), 'সকলো %s বাহুৰ' % NUM_AS.get(group, group),
                'the one with %s sides' % NUM_EN.get(n, n), '%s বাহুৰ' % NUM_AS.get(n, n))
    if feature == 'parity':
        if group == 0:
            return ('all with an even number of sides', 'সকলো যুগ্ম সংখ্যক বাহুৰ',
                    'the one with an odd number of sides', 'অযুগ্ম সংখ্যক বাহুৰ')
        return ('all with an odd number of sides', 'সকলো অযুগ্ম সংখ্যক বাহুৰ',
                'the one with an even number of sides', 'যুগ্ম সংখ্যক বাহুৰ')
    if feature == 'dots':
        return ('all with %s dots' % NUM_EN.get(group, group), 'সকলো %s টা বিন্দুৰ' % NUM_AS.get(group, group),
                'the one with %s dots' % NUM_EN.get(s['dots'], s['dots']),
                '%s টা বিন্দুৰ' % NUM_AS.get(s['dots'], s['dots']))
    if feature == 'dotline':
        if group == 'v':
            return ('all with the dots in a vertical line', 'সকলোৰে বিন্দু উলম্ব ৰেখাত',
                    'the one with the dots in a horizontal line', 'বিন্দুবোৰ অনুভূমিক ৰেখাত')
        return ('all with the dots in a horizontal line', 'সকলোৰে বিন্দু অনুভূমিক ৰেখাত',
                'the one with the dots in a vertical line', 'বিন্দুবোৰ উলম্ব ৰেখাত')
    if feature == 'dir':
        return ('all %s' % DIR_EN.get(group, 'turned the same way'), 'সকলো %s' % DIR_AS.get(group, 'একে দিশে'),
                'the one %s' % DIR_EN.get(s['dir'], 'turned differently'), DIR_AS.get(s['dir'], 'আনফালে মূৰ কৰা'))
    if feature == 'length':
        return ('all about %d long' % group, 'সকলোৰে জোখ প্ৰায় %d' % group,
                'the one about %d long' % max(s['w'], s['h']), 'জোখ প্ৰায় %d' % max(s['w'], s['h']))
    if feature == 'width':
        return ('all about %d across' % group, 'সকলোৰে প্ৰস্থ প্ৰায় %d' % group,
                'the one about %d across' % s['w'], 'প্ৰস্থ প্ৰায় %d' % s['w'])
    if feature == 'mirror':
        if group is True:
            return ('all with a line of symmetry', 'সকলোৰে প্ৰতিসম ৰেখা আছে',
                    'the one with no line of symmetry', 'প্ৰতিসম ৰেখা নথকা')
        return ('all with no line of symmetry', 'কাৰো প্ৰতিসম ৰেখা নাই',
                'the one with a line of symmetry', 'প্ৰতিসম ৰেখা থকা')
    if feature == 'regular':
        if group is True:
            return ('all regular', 'সকলো সুষম', 'the one that is not regular', 'সুষম নোহোৱা')
        return ('all not regular', 'কোনোৱেই সুষম নহয়', 'the one that is regular', 'সুষম')
    if feature == 'convex':
        if group is True:
            return ('all convex', 'সকলো উত্তল', 'the one that is concave', 'অৱতল')
        return ('all concave', 'সকলো অৱতল', 'the one that is convex', 'উত্তল')
    if feature == 'closed':
        if group is True:
            return ('all closed', 'সকলো বন্ধ', 'the only open figure', 'খোলা চিত্ৰ')
        return ('all open', 'সকলো খোলা', 'the only closed figure', 'বন্ধ চিত্ৰ')
    if feature == 'nest':
        if group == 1:
            return ('all a single shape', 'সকলো এটাই চিত্ৰ',
                    'the one with a shape inside a shape', 'এটা চিত্ৰৰ ভিতৰত আন এটা চিত্ৰ থকা')
        return ('all with a shape inside a shape', 'সকলোৰে ভিতৰত আন এটা চিত্ৰ',
                'the one that is a single shape', 'এটাই চিত্ৰ')
    raise SystemExit('no phrase for ' + feature)


def corners_en_of(s):
    return 'no corner' if not s['n'] else '%d corners' % s['n']


def corners_as_of(s):
    return 'কোণ নাই' if not s['n'] else '%d টা কোণ' % s['n']


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        sigs = [C.sig(p) for p in C.panels(q['fig'])]
        feats = {name: (k, group, val) for name, k, group, val in C.odd_feature(sigs)}
        pick = next((f for f in ORDER if f in feats), None)
        odd = feats[pick][0]
        s = sigs[odd]
        group = feats[pick][1]
        share_en, share_as, odd_en, odd_as = phrases(pick, s, group)
        others = [L for L in 'ABCD' if L != 'ABCD'[odd]]
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        L = 'ABCD'[key]
        names = ', '.join(others[:-1]) + ' and ' + others[-1]
        names_as = ', '.join(others[:-1]) + ' আৰু ' + others[-1]
        if s['w']:
            size_en = 'it spans %d by %d and has %s' % (s['w'], s['h'], corners_en_of(s))
            size_as = 'ইয়াৰ জোখ %d গুণ %d আৰু %s' % (s['w'], s['h'], corners_as_of(s))
        else:
            size_en = 'it holds %s dots and has no corner' % NUM_EN.get(s['dots'], s['dots'])
            size_as = 'ইয়াত %s টা বিন্দু আছে, কোনো কোণ নাই' % NUM_AS.get(s['dots'], s['dots'])
        en = ("In this row the three figures %s share one property: they are %s; figure %s is the one that breaks it, "
              "because it is %s. Measured on the drawing, %s. Option %s shows exactly that figure, while the other "
              "options repeat the figure of %s, so none of them can be the odd one out."
              % (names, share_en, 'ABCD'[odd], odd_en, size_en, L, names))
        as_ = ("এই শাৰীত %s নং চিত্ৰ তিনিওটাৰে এটা ধৰ্ম একে: সেয়া %s; %s নং চিত্ৰটোৱেই ইয়াৰ ব্যতিক্ৰম, কাৰণ সেয়া %s। জুখি চালে "
               "%s। বিকল্প %s ত সেই চিত্ৰটোৱেই আছে, বাকী বিকল্পবোৰ %s নং চিত্ৰৰ পুনৰাবৃত্তি, সেয়ে সেয়া অসম নহয়।"
               % (names_as, share_as, 'ABCD'[odd], odd_as, size_as, L, names_as))
        texts.append(en)
        q['explanation'] = {'en': en, 'as': as_}
    import collections as _c
    dup = [i for i, n in _c.Counter(texts).items() if n > 1]
    if dup:
        idx = _c.defaultdict(list)
        for i, x in enumerate(texts):
            idx[x].append(i)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share the same sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)))


if __name__ == '__main__':
    main()
