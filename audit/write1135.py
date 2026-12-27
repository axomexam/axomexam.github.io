"""Batch 1135: write the folding and unfolding of each row in both languages, with the numbers."""
import json
import sys

sys.path.insert(0, 'audit')
import fold1135 as D  # noqa: E402
import render  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/paper-folding-cutting/question-001.json'
NUM_EN = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight',
          9: 'nine', 10: 'ten', 12: 'twelve', 16: 'sixteen'}
NUM_AS = {1: 'এক', 2: 'দুই', 3: 'তিনি', 4: 'চাৰি', 5: 'পাঁচ', 6: 'ছয়', 7: 'সাত', 8: 'আঠ', 9: 'ন', 10: 'দহ',
          12: 'বাৰ', 16: 'ষোল্ল'}


def fold_en(f):
    if f['axis'] == 'vertical':
        d = f['dir'].replace('right onto the left', 'right part onto the left part').replace(
            'left onto the right', 'left part onto the right part')
        return 'a vertical crease %d%% of the way across, carrying the %s' % (f['pct'], d)
    if f['axis'] == 'horizontal':
        d = f['dir'].replace('bottom onto the top', 'bottom part onto the top part').replace(
            'top onto the bottom', 'top part onto the bottom part')
        return 'a horizontal crease %d%% of the way down, carrying the %s' % (f['pct'], d)
    return 'the diagonal crease from corner to corner, carrying one triangle onto the other'


def fold_as(f):
    if f['axis'] == 'vertical':
        side = 'সোঁ অংশ বাওঁফালে' if f['dir'].startswith('right') else 'বাওঁ অংশ সোঁফালে'
        return 'উলম্ব চিকন ৰেখা, প্ৰস্থৰ %d%% ত, %s ভাঁজ কৰি' % (f['pct'], side)
    if f['axis'] == 'horizontal':
        side = 'তল অংশ ওপৰফালে' if f['dir'].startswith('bottom') else 'ওপৰ অংশ তলফালে'
        return 'অনুভূমিক চিকন ৰেখা, উচ্চতাৰ %d%% ত, %s ভাঁজ কৰি' % (f['pct'], side)
    return 'কোণাৰ পৰা কোণালৈ চিকন ৰেখা, এটা ত্ৰিভুজ আনটোৰ ওপৰত ভাঁজ কৰি'


def holes_en(holes):
    parts = ['%d%% across and %d%% down' % (round(x), round(y)) for x, y in holes]
    if len(parts) == 1:
        return parts[0]
    return ', '.join(parts[:-1]) + ' and ' + parts[-1]


def holes_as(holes):
    parts = ['%d%% সোঁফালে আৰু %d%% তললৈ' % (round(x), round(y)) for x, y in holes]
    if len(parts) == 1:
        return parts[0]
    return ', '.join(parts[:-1]) + ' আৰু ' + parts[-1]


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        a = D.analyse(q)
        folds, punch, holes = a['folds'], a['punch'], a['holes']
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        L = 'ABCD'[key]
        n_folds = len(folds)
        if n_folds == 1:
            head_en = 'The sheet is folded once, along %s' % fold_en(folds[0])
            head_as = 'কাগজখন এবাৰ ভাঁজ কৰা হৈছে — %s' % fold_as(folds[0])
        else:
            head_en = 'The sheet is folded twice: first along %s, then along %s' % (fold_en(folds[0]), fold_en(folds[1]))
            head_as = 'কাগজখন দুবাৰ ভাঁজ কৰা হৈছে — প্ৰথমে %s, তাৰ পিছত %s' % (fold_as(folds[0]), fold_as(folds[1]))
        if len(punch) == 1:
            punch_en = 'One punch is made at %d%% across and %d%% down of the folded stack' % punch[0]
            punch_as = 'ভাঁজ কৰা কাগজৰ %d%% সোঁফালে আৰু %d%% তললৈ এটা ফুটা কৰা হৈছে' % punch[0]
        else:
            punch_en = '%s punches are made, at %s, of the folded stack' % (
                NUM_EN.get(len(punch), len(punch)).capitalize(),
                ', '.join('%d%% across and %d%% down' % p for p in punch))
            punch_as = 'ভাঁজ কৰা কাগজত %sটা ফুটা কৰা হৈছে — %s' % (
                NUM_AS.get(len(punch), len(punch)),
                ', '.join('%d%% সোঁফালে আৰু %d%% তললৈ' % p for p in punch))
        if n_folds == 1:
            open_en = 'Unfolding mirrors every hole across that crease, so the sheet ends with %s holes, at %s' % (
                NUM_EN.get(len(holes), len(holes)), holes_en(holes))
            open_as = 'মেলি দিলে প্ৰতিটো ফুটা সেই চিকন ৰেখাৰ সিপাৰে প্ৰতিফলিত হয়, সেয়ে কাগজত %sটা ফুটা থাকিব — %s' % (
                NUM_AS.get(len(holes), len(holes)), holes_as(holes))
        else:
            open_en = ('Unfolding mirrors every hole across the second crease and then across the first, so the sheet '
                       'ends with %s holes, at %s' % (NUM_EN.get(len(holes), len(holes)), holes_en(holes)))
            open_as = ('মেলি দিলে প্ৰতিটো ফুটা দ্বিতীয় চিকন ৰেখাৰে, তাৰ পিছত প্ৰথমটোৰে প্ৰতিফলিত হয়, সেয়ে কাগজত %sটা ফুটা '
                       'থাকিব — %s' % (NUM_AS.get(len(holes), len(holes)), holes_as(holes)))
        en = '%s. %s. %s; only option %s shows that pattern.' % (head_en, punch_en, open_en, L)
        as_ = '%s। %s। %s; কেৱল বিকল্প %s তেই সেই বিন্যাস আছে।' % (head_as, punch_as, open_as, L)
        as_ = as_.replace(' টা ', 'টা ')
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
    print('rows', len(qs), 'distinct', len(set(texts)))


if __name__ == '__main__':
    main()
