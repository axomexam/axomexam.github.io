#!/usr/bin/env python3
"""Batch 889: the adre-grade-3 paper-folding-and-cutting bank (76 q).

The drawings and the keys are sound — a punch through folded paper was unfolded and matched for all 76 — but the
sentences were not. Forty-seven rows said the two halves "make one single shape in the middle of the sheet" while the
keyed picture plainly shows two holes, and only fifteen different sentences covered all seventy-six rows. Every
sentence is rebuilt from that row's own creases and punch: where the hole sits, how many copies unfolding makes, and
where those copies land.
"""
import json
import sys

sys.path.insert(0, 'audit')
import folding as F

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/paper-folding-cutting/question-001.json'
LETTERS = 'ABCD'
MID = 93.0


def rows_of(holes, vertical):
    """Group the holes into rows (for a vertical crease) or columns (for a horizontal one)."""
    key = (lambda p: p[1]) if vertical else (lambda p: p[0])
    out = {}
    for p in sorted(holes):
        out.setdefault(key(p), []).append(p)
    return sorted(out.items())


def span(points, vertical):
    """How far the points reach either side of the crease."""
    vals = [p[0] for p in points] if vertical else [p[1] for p in points]
    return round(max(abs(v - MID) for v in vals), 1)


def band(at, vertical):
    """How far along the crease a row or column sits, in words."""
    d = round(abs(at - MID), 1)
    if vertical:
        return d, 'above' if at < MID else 'below', 'ওপৰত' if at < MID else 'তলত'
    return d, 'left' if at < MID else 'right', 'বাওঁফালে' if at < MID else 'সোঁফালে'


def describe(q):
    folds = F.creases(q['fig'])
    punched = F.holes(q['fig'])
    want = sorted(F.expected(q['fig']))
    vertical = folds[0][0] == 'v'
    two_folds = len(folds) > 1

    if two_folds:
        fold_en = 'The sheet is folded twice, first down the vertical crease and then across the horizontal one'
        fold_as = 'কাগজখন দুবাৰ ভাঁজ কৰা হৈছে — প্ৰথমে থিয় ভাঁজেৰে, তাৰ পিছত অনুভূমিক ভাঁজেৰে'
    elif vertical:
        fold_en = 'The sheet is folded once down a vertical crease at the middle'
        fold_as = 'কাগজখন মাজত থকা থিয় ভাঁজ এটাৰে এবাৰ ভাঁজ কৰা হৈছে'
    else:
        fold_en = 'The sheet is folded once across a horizontal crease at the middle'
        fold_as = 'কাগজখন মাজত থকা অনুভূমিক ভাঁজ এটাৰে এবাৰ ভাঁজ কৰা হৈছে'

    pieces_en, pieces_as = [], []
    for x, y in punched:
        across = abs(x - MID) if vertical else abs(y - MID)
        along, a_en, a_as = band(y if vertical else x, vertical)
        if vertical:
            s_en, s_as = ('right', 'সোঁফালে') if x > MID else ('left', 'বাওঁফালে')
            pieces_en.append(f'{across:g} units to the {s_en} of the crease, {along:g} units {a_en} the middle')
            pieces_as.append(f'ভাঁজৰ {s_as} {across:g} একক দূৰত, মাজৰ পৰা {along:g} একক {a_as}')
        else:
            s_en, s_as = ('below', 'তলফালে') if y > MID else ('above', 'ওপৰফালে')
            pieces_en.append(f'{across:g} units {s_en} the crease, {along:g} units to the {a_en} of the middle')
            pieces_as.append(f'ভাঁজৰ {s_as} {across:g} একক দূৰত, মাজৰ পৰা {along:g} একক {a_as}')

    groups = rows_of(want, vertical)
    result_en, result_as = [], []
    for at, pts in groups:
        d, along_en, along_as = band(at, vertical)
        if len(pts) == 2:
            if vertical:
                result_en.append(f'two holes {span(pts, vertical):g} units either side of the crease, {d:g} units '
                                 f'{along_en} the middle')
                result_as.append(f'ভাঁজৰ দুয়োফালে {span(pts, vertical):g} একক দূৰত, মাজৰ পৰা {d:g} একক {along_as} '
                                 f'দুটা বিন্দু')
            else:
                result_en.append(f'two holes {span(pts, vertical):g} units above and below the crease, {d:g} units '
                                 f'to the {along_en} of the middle')
                result_as.append(f'ভাঁজৰ ওপৰত আৰু তলত {span(pts, vertical):g} একক দূৰত, মাজৰ পৰা {d:g} একক '
                                 f'{along_as} দুটা বিন্দু')
        else:
            where = ', '.join(f'{round(abs((p[0] if vertical else p[1]) - MID), 1):g}' for p in pts)
            if vertical:
                result_en.append(f'{len(pts)} holes {d:g} units {along_en} the middle, {where} units from the crease')
                result_as.append(f'মাজৰ পৰা {d:g} একক {along_as} {len(pts)} টা বিন্দু, ভাঁজৰ পৰা {where} একক দূৰত')
            else:
                result_en.append(f'{len(pts)} holes {d:g} units to the {along_en} of the middle, {where} units from '
                                 f'the crease')
                result_as.append(f'মাজৰ পৰা {d:g} একক {along_as} {len(pts)} টা বিন্দু, ভাঁজৰ পৰা {where} একক দূৰত')

    n = len(want)
    count_en = {2: 'two holes', 4: 'four holes'}.get(n, f'{n} holes')
    count_as = {2: 'দুটা বিন্দু', 4: 'চাৰিটা বিন্দু'}.get(n, f'{n} টা বিন্দু')
    mirror_en = 'top to bottom and left to right' if two_folds else ('left to right' if vertical else 'top to bottom')
    mirror_as = ('ওপৰৰ পৰা তললৈ আৰু বাওঁৰ পৰা সোঁফাললৈ' if two_folds
                 else ('বাওঁৰ পৰা সোঁফাললৈ' if vertical else 'ওপৰৰ পৰা তললৈ'))
    punch_en = ('a round hole is punched ' if len(pieces_en) == 1
                else 'round holes are punched ') + '; and another '.join(pieces_en)
    punch_as = ('এটা ঘূৰণীয়া বিন্দু ' if len(pieces_as) == 1 else 'দুটা ঘূৰণীয়া বিন্দু ') + '; আৰু ' .join(pieces_as)
    hole_en = 'the hole' if len(punched) == 1 else 'each hole'
    hole_as = 'বিন্দুটো' if len(punched) == 1 else 'প্ৰতিটো বিন্দু'
    en = (f'{fold_en} and {punch_en}. The cut passes through every layer, so '
          f'unfolding mirrors {hole_en} {mirror_en} into each layer and the opened sheet shows {count_en}: '
          f'{"; ".join(result_en)}. Option {{L}} is the only picture that shows this.')
    as_ = (f'{fold_as} আৰু {punch_as} ফুটোৱা হৈছে। কাটটো প্ৰতিটো তৰ পাৰ হয়, গতিকে '
           f'মেলি দিলে {hole_as} {mirror_as} প্ৰতিটো তৰত প্ৰতিবিম্বিত হয় আৰু কাগজখনত {count_as} দেখা যায়: '
           f'{"; ".join(result_as)}। {{L}} বিকল্পই কেৱল এই ছবিখন দেখুৱায়।')
    return en, as_


def main():
    d = json.load(open(P, encoding='utf8'))
    used_en, used_as = set(), set()
    for i, q in enumerate(d):
        en, as_ = describe(q)
        en = en.replace('{L}', LETTERS[q['correct']])
        as_ = as_.replace('{L}', LETTERS[q['correct']])
        if en in used_en or as_ in used_as:
            print(f'row {i} repeats an earlier sentence')
        used_en.add(en)
        used_as.add(as_)
        q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(d)} explanations rebuilt: {len(used_en)} distinct English, {len(used_as)} distinct Assamese')


if __name__ == '__main__':
    main()
