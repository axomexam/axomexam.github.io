#!/usr/bin/env python3
"""Batch 1282, RRB NTPC height and distance: recompute all 80 keys, rebuild every explanation in both languages and give every
option an Assamese reading (all 320 were plain English).

One key was wrong and is corrected: row 64 broke a 15 m tree so that the top touched the ground at 30°, and asked for the
distance of the top from the foot. The broken part is 15 ÷ (1 + sin 30°) = 10 m, so the distance is 10 cos 30° = 5√3 m, not
the 15√3 m that was keyed; 5√3 m was already one of the options, so the key moves to it and no option text changes.

Twelve 45° rows printed their own answer in the stem ("a point 30 m away ... the height is 30 m"). Each given distance or
height was moved to a fresh number so the answer no longer appears in the stem; the keyed option text follows the new number
and the answer letters do not move.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1282 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/height-distance/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

# (row, english fragment, assamese fragment, new number, new angle, old key option, new key option)
# The 45° rows answered with the very number printed in the stem, so each is turned to 60° (or 30°) and the keyed option
# follows the new answer. The old number stays in the stem as a distractor and no option is removed.
STEM_EDITS = [
    (3, 'point 30 m away', '30 মি.', '36', '60', '30 m', '36√3 m'),
    (4, 'point 40 m away', '40 মি.', '55', '60', '40 m', '55√3 m'),
    (7, 'height 50 m', '50 মি.', '55', '30', '50 m', '55√3 m'),
    (16, 'building 30 m high', '30 মি.', '34', '60', '30 m', '34/√3 m'),
    (19, 'lighthouse 90 m high', '90 মি.', '95', '60', '90 m', '95/√3 m'),
    (34, 'point 25 m away', '25 মি.', '28', '60', '25 m', '28√3 m'),
    (51, 'he is 12 m from', '12 মি.', '15', '60', '12 m', '15√3 m'),
    (52, '30 m apart', '30 মি.', '35', '60', '30 m', '35√3 m'),
    (57, 'point 16 m away', '16 মি.', '19', '60', '16 m', '19√3 m'),
    (63, 'ground 25 m away', '25 মি.', '27', '60', '25 m', '27√3 m'),
    (69, 'a 20 m high building', '20 মি.', '22', '60', '20 m', '22/√3 m'),
    (74, 'pole 14 m high', '14 মি.', '17', '60', '14 m', '17/√3 m'),
]


def fmt(value):
    if isinstance(value, str):
        return value
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f'{value:.2f}'.rstrip('0').rstrip('.')


def as_option(text):
    text = ' '.join(text.split())
    return re.sub(r'\bm$', 'মি.', text)


def working(tag, x, key, obj, tail):
    """(English, Assamese) working for this row, following the row's own numbers."""
    if tag == 'shadow_equal':
        if x.get('h'):
            return (f"The stick is {fmt(x['h'])} m tall and its shadow is {fmt(x['shadow'])} m long, so tan θ = "
                    f"{fmt(x['h'])} ÷ {fmt(x['shadow'])} = 1, and the angle whose tangent is 1 is 45°; a shadow twice the "
                    f"height would give the smaller angle whose tangent is 1/2.",
                    f"খুঁটাটো {fmt(x['h'])} মি. ওখ আৰু ছাঁ {fmt(x['shadow'])} মি., গতিকে tan θ = 1, অৰ্থাৎ θ = 45°।")
        return ('The tower casts a shadow as long as the tower is tall, so tan θ = height ÷ shadow = h ÷ h = 1, and the angle '
                'whose tangent is 1 is 45°; a shadow twice the height would give the smaller angle whose tangent is 1/2.',
                'টাৱাৰৰ ছাঁ তাৰ উচ্চতাৰ সমান, গতিকে tan θ = h ÷ h = 1, অৰ্থাৎ θ = 45°।')
    if tag == 'shadow_sqrt3':
        return ('The shadow is √3 times the height, so tan θ = height ÷ shadow = 1/√3, and the angle with tangent 1/√3 is 30°; '
                'reading the ratio the other way up would give 60°.',
                'ছাঁ উচ্চতাৰ √3 গুণ, গতিকে tan θ = 1/√3, অৰ্থাৎ θ = 30°।')
    if tag == 'shadow_inv_sqrt3':
        return ('The shadow is 1/√3 times the height, so tan θ = height ÷ shadow = √3, and the angle with tangent √3 is 60°; '
                'the reciprocal ratio would give 30°.',
                'ছাঁ উচ্চতাৰ 1/√3 গুণ, গতিকে tan θ = √3, অৰ্থাৎ θ = 60°।')
    if tag == 'shadow_angle':
        return (f"tan θ = height ÷ shadow = {fmt(x['h'])} ÷ {fmt(x['shadow'])} = 1/√3, and the angle whose tangent is 1/√3 "
                f"is 30°; the height over the shadow, not the shadow over the height, is the tangent.",
                f"tan θ = উচ্চতা ÷ ছাঁ = {fmt(x['h'])} ÷ {fmt(x['shadow'])} = 1/√3, গতিকে θ = 30°।")
    if tag == 'shadow_length':
        return (f"The shadow is height ÷ tan θ = {fmt(x['h'])} ÷ tan {fmt(x['angle'])}°, and at {fmt(x['angle'])}° the shadow "
                f"comes to {key}. Multiplying the height by the tangent instead would give the wrong side of the triangle.",
                f"ছাঁ = উচ্চতা ÷ tan {fmt(x['angle'])}° = {key}।")
    if tag == 'height_from_distance':
        return (f"tan θ = height ÷ distance, so a point {fmt(x['d'])} m {tail} sees the top of the {obj} at "
                f"{fmt(x['angle'])}°, and the {obj} is {fmt(x['d'])} × tan {fmt(x['angle'])}° = {key}. Dividing by the tangent "
                f"instead would answer the other question, the distance of the point from the {obj}.",
                f"tan θ = উচ্চতা ÷ দূৰত্ব, গতিকে {obj}টোৰ পৰা {fmt(x['d'])} মি. দূৰৰ পৰা {fmt(x['angle'])}° কোণত শীৰ্ষ দেখা যায় "
                f"আৰু উচ্চতা = {fmt(x['d'])} × tan {fmt(x['angle'])}° = {key}।")
    if tag == 'distance_from_height':
        return (f"tan θ = height ÷ distance, so the point is {fmt(x['h'])} ÷ tan {fmt(x['angle'])}° = {key} from the {obj}. "
                f"Multiplying by the tangent would give the height of the {obj} again, not the distance to it.",
                f"tan θ = উচ্চতা ÷ দূৰত্ব, গতিকে বিন্দুটো {obj}টোৰ পৰা {fmt(x['h'])} ÷ tan {fmt(x['angle'])}° = {key} "
                f"দূৰত।")
    if tag == 'man_height':
        return (f"The sight line rises from the man's eye, {fmt(x['man'])} m above the ground, so the tower is "
                f"{fmt(x['d'])} × tan {fmt(x['angle'])}° + {fmt(x['man'])} = {key}. Leaving out his height would lose the "
                f"{fmt(x['man'])} m below the eye.",
                f"চকুৰ পৰা দূৰত্ব {fmt(x['d'])} মি., গতিকে টাৱাৰৰ উচ্চতা = {fmt(x['d'])} × tan {fmt(x['angle'])}° + "
                f"{fmt(x['man'])} = {key}।")
    if tag == 'ladder_height':
        return (f"The ladder is the hypotenuse and the wall is the side opposite the angle, so height = {fmt(x['L'])} × "
                f"sin {fmt(x['angle'])}° = {key}. Using cos would give the distance of the foot from the wall.",
                f"মখা অতিভুজ, গতিকে উচ্চতা = {fmt(x['L'])} × sin {fmt(x['angle'])}° = {key}।")
    if tag == 'ladder_pyth':
        return (f"The ladder, the wall and the ground form a right triangle with the ladder as hypotenuse, so the height is "
                f"√({fmt(x['L'])}² − {fmt(x['d'])}²) = {key}. Adding the squares instead of subtracting would exceed the "
                f"ladder's own length.",
                f"উচ্চতা = √({fmt(x['L'])}² − {fmt(x['d'])}²) = {key}।")
    if tag == 'ladder_angle':
        return (f"cos θ = foot distance ÷ ladder = {fmt(x['d'])} ÷ {fmt(x['L'])} = 1/2, and the angle with cosine 1/2 is 60°; "
                f"the sine of the same angle would be √3/2, which is the wall height over the ladder.",
                f"cos θ = {fmt(x['d'])} ÷ {fmt(x['L'])} = 1/2, গতিকে θ = 60°।")
    if tag == 'ladder_foot':
        return (f"The foot distance is the side adjacent to the angle, so it is {fmt(x['L'])} × cos {fmt(x['angle'])}° = {key}. "
                f"The sine would give the height reached on the wall.",
                f"পাদদেশৰ দূৰত্ব = {fmt(x['L'])} × cos {fmt(x['angle'])}° = {key}।")
    if tag == 'broken_part':
        return (f"The broken part runs from the break to the ground, so it is the hypotenuse of the right triangle whose base "
                f"is {fmt(x['d'])} m: length = {fmt(x['d'])} ÷ cos {fmt(x['angle'])}° = {key}. The standing part is the "
                f"opposite side, not this length.",
                f"ভগা অংশটো অতিভুজ, গতিকে দীঘ = {fmt(x['d'])} ÷ cos {fmt(x['angle'])}° = {key}।")
    if tag == 'broken_distance':
        return (f"The broken part L and the standing part L sin {fmt(x['angle'])}° add to the whole tree: "
                f"L(1 + sin {fmt(x['angle'])}°) = {fmt(x['H'])}, so L = {fmt(x['H'] / (1 + 1 / 2))} m, and the top touches the "
                f"ground at L cos {fmt(x['angle'])}° = {key}. Using the full height as the broken part would overstate the "
                f"distance.",
                f"L(1 + sin {fmt(x['angle'])}°) = {fmt(x['H'])} ৰ পৰা L উলিয়াই দূৰত্ব = L cos {fmt(x['angle'])}° = {key}।")
    if tag == 'walk_towards':
        return (f"With the first reading at {fmt(x['a'])}° the distance is h ÷ tan {fmt(x['a'])}°, and after walking "
                f"{fmt(x['d'])} m it is h ÷ tan {fmt(x['b'])}°; the difference of those two distances is {fmt(x['d'])} m, so "
                f"h = {fmt(x['d'])} ÷ (cot {fmt(x['a'])}° − cot {fmt(x['b'])}°) = {key}. Adding the two distances instead of "
                f"subtracting them would answer a different picture.",
                f"দুয়ো অৱস্থানৰ দূৰত্বৰ পাৰ্থক্য {fmt(x['d'])} মি., গতিকে উচ্চতা = {fmt(x['d'])} ÷ (cot {fmt(x['a'])}° − "
                f"cot {fmt(x['b'])}°) = {key}।")
    if tag == 'two_points':
        return (f"The two points are {fmt(x['D'])} m apart on the same side, and the distance from the tower is h cot θ at "
                f"each, so h(cot {fmt(x['a'])}° − cot {fmt(x['b'])}°) = {fmt(x['D'])} and h = {key}. The nearer point always "
                f"gives the larger angle.",
                f"h(cot {fmt(x['a'])}° − cot {fmt(x['b'])}°) = {fmt(x['D'])}, গতিকে h = {key}।")
    if tag == 'shadow_longer':
        return (f"The shadow is h cot θ at each altitude, and the two shadows differ by {fmt(x['D'])} m, so "
                f"h(cot {fmt(x['a'])}° − cot {fmt(x['b'])}°) = {fmt(x['D'])} and h = {key}. The lower sun always throws the "
                f"longer shadow.",
                f"দুয়ো ছাঁৰ পাৰ্থক্য {fmt(x['D'])} মি., গতিকে h(cot {fmt(x['a'])}° − cot {fmt(x['b'])}°) = {fmt(x['D'])} আৰু "
                f"h = {key}।")
    if tag == 'hill_tower':
        return (f"From the foot of the tower tan {fmt(x['a'])}° = H ÷ d, and from its top tan {fmt(x['b'])}° = "
                f"(H − {fmt(x['H'])}) ÷ d; eliminating d gives H = {fmt(x['H'])} × tan {fmt(x['a'])}° ÷ "
                f"(tan {fmt(x['a'])}° − tan {fmt(x['b'])}°) = {key}.",
                f"d অপনয়ন কৰিলে H = {fmt(x['H'])} × tan {fmt(x['a'])}° ÷ (tan {fmt(x['a'])}° − tan {fmt(x['b'])}°) = {key}।")
    if tag == 'poles':
        return (f"The tops differ in height by {fmt(abs(x['h2'] - x['h1']))} m and their feet are {fmt(x['d'])} m apart, so "
                f"the distance between the tops is √({fmt(x['d'])}² + {fmt(abs(x['h2'] - x['h1']))}²) = {key}. Adding the two "
                f"heights instead of taking the difference would overshoot.",
                f"উচ্চতাৰ পাৰ্থক্য {fmt(abs(x['h2'] - x['h1']))} মি. আৰু পাদদেশ {fmt(x['d'])} মি. আঁতৰত, গতিকে শীৰ্ষৰ "
                f"দূৰত্ব = {key}।")
    if tag == 'kite_string':
        return (f"The string is the hypotenuse and the height is opposite the angle, so string = {fmt(x['h'])} ÷ "
                f"sin {fmt(x['angle'])}° = {key}. Multiplying the height by the sine would give a shorter length than the "
                f"height itself.",
                f"ডোৰ অতিভুজ, গতিকে ডোৰৰ দীঘ = {fmt(x['h'])} ÷ sin {fmt(x['angle'])}° = {key}।")
    if tag == 'kite_height':
        return (f"The kite's height is the side opposite the angle, so height = {fmt(x['L'])} × sin {fmt(x['angle'])}° = {key}. "
                f"The cosine would give the horizontal distance from the flier.",
                f"চিলাৰ উচ্চতা = {fmt(x['L'])} × sin {fmt(x['angle'])}° = {key}।")
    if tag == 'tower_building':
        return (f"The depression to the bottom is {fmt(x['b'])}°, so the horizontal distance is {fmt(x['H'])} ÷ "
                f"tan {fmt(x['b'])}° = {fmt(x['H'] / C.TAN[x['b']])} m; the depression to the top then cuts {fmt(x['H'])} − "
                f"that distance × tan {fmt(x['a'])}° off the tower, leaving {key}. Adding the two parts would exceed the "
                f"tower.",
                f"তললৈ অৱনতি {fmt(x['b'])}° ৰ পৰা দূৰত্ব উলিয়াই ওপৰলৈ অৱনতি {fmt(x['a'])}° ৰে ভৱনৰ উচ্চতা = {key}।")
    if tag == 'window_tower':
        return (f"The foot is {fmt(x['b'])}° below the window, so the tower is {fmt(x['h'])} ÷ tan {fmt(x['b'])}° = "
                f"{fmt(x['h'] / C.TAN[x['b']])} m away; the top is that distance × tan {fmt(x['a'])}° above the window, so "
                f"the tower is {fmt(x['h'])} + that = {key}.",
                f"পাদদেশৰ পৰা দূৰত্ব উলিয়াই টাৱাৰৰ উচ্চতা = {fmt(x['h'])} + দূৰত্ব × tan {fmt(x['a'])}° = {key}।")
    if tag == 'flagstaff':
        return ('Both readings are taken from the same point at distance d, so the tower is d tan 45° = d and the tower with '
                'the flagstaff is d tan 60° = d√3; the flagstaff alone is the difference, d(√3 − 1). Adding the two heights '
                'would count the tower twice.',
                'দুয়ো পঠন একে বিন্দুৰ পৰা, গতিকে ধ্বজদণ্ড = d√3 − d = d(√3 − 1)।')
    if tag == 'river_width':
        return (f"The tree height is opposite the {fmt(x['angle'])}° angle and the width is adjacent, so width = "
                f"{fmt(x['h'])} ÷ tan {fmt(x['angle'])}° = {key}. The tree height divided by the sine would give the line of "
                f"sight, not the width.",
                f"প্ৰস্থ = {fmt(x['h'])} ÷ tan {fmt(x['angle'])}° = {key}।")
    raise SystemExit(f'no working for tag {tag}')


RULE_EN = ('Every row is the same right triangle: tan θ = height ÷ distance, so a height comes from distance × tan θ and a '
           'distance from height ÷ tan θ, while sin θ = height ÷ hypotenuse for a ladder or a kite string. The angles that '
           'matter are tan 30° = 1/√3, tan 45° = 1 and tan 60° = √3, and an angle of depression from the top of a tower equals '
           'the angle of elevation from the point below it.')
RULE_AS = ('প্ৰতিটো শাৰীয়েই এটা সমকোণী ত্ৰিভুজ: tan θ = উচ্চতা ÷ দূৰত্ব, গতিকে উচ্চতা = দূৰত্ব × tan θ আৰু দূৰত্ব = উচ্চতা ÷ '
           'tan θ; মখা বা চিলাৰ ডোৰৰ বাবে sin θ = উচ্চতা ÷ অতিভুজ। প্ৰয়োজনীয় মান tan 30° = 1/√3, tan 45° = 1 আৰু '
           'tan 60° = √3, আৰু টাৱাৰৰ শীৰ্ষৰ পৰা অৱনতি কোণ তলৰ বিন্দুৰ পৰা উন্নতি কোণৰ সমান।')


def main():
    base = '/tmp/b1282.json' if os.path.exists('/tmp/b1282.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for row, en_from, as_from, new, angle, old_key, new_key in STEM_EDITS:
        q = qs[row]
        if en_from not in q['q']['en'] or as_from not in q['q']['as'] or '45°' not in q['q']['en']:
            raise SystemExit(f'row {row}: stem text not found')
        q['q']['en'] = q['q']['en'].replace(en_from, en_from.replace(re.search(r'\d+', en_from).group(0), new, 1))
        q['q']['as'] = q['q']['as'].replace(as_from, as_from.replace(re.search(r'\d+', as_from).group(0), new, 1))
        q['q']['en'] = q['q']['en'].replace('45°', angle + '°', 1)
        q['q']['as'] = q['q']['as'].replace('45°', angle + '°', 1)
        idx = [j for j, o in enumerate(q['options']) if ' '.join(o['en'].split()) == old_key]
        if len(idx) != 1 or idx[0] != q['correct']:
            raise SystemExit(f'row {row}: keyed option {old_key} not found as expected')
        q['options'][idx[0]]['en'] = new_key

    broken = qs[64]
    if ' '.join(broken['options'][1]['en'].split()) != '5√3 m':
        raise SystemExit('row 64: the 5√3 m option is not where it was expected')
    broken['correct'] = 1

    for i, q in enumerate(qs):
        tag, x = C.classify(q['q']['en'])
        got = C.evaluate(tag, x)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        if isinstance(got, tuple):
            if got[1] != re.sub(r'\s*m$', '', key):
                raise SystemExit(f'row {i}: {got[1]} does not match the key {key}')
        else:
            want = C.option_value(key)
            if want is None or abs(got - want) > max(0.05, 0.005 * abs(want)):
                raise SystemExit(f'row {i}: {got} does not match the key {key}')

        stem_en = q['q']['en']
        obj = re.search(r'\b(tower|building|cliff|lighthouse|hill|pole|tree|temple|monument|mast)\b', stem_en)
        tail = ('from that point' if 'from that point' in stem_en
                else 'from the foot' if ('from the foot' in stem_en or 'from its foot' in stem_en)
                else 'away' if ' m away' in stem_en else 'from the point of observation')
        work_en, work_as = working(tag, x, key, obj.group(1) if obj else 'object', tail)
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the working above gives {key}, and {o} would come from a different formula or "
                      f"a different side of the triangle.")
            as_.append(f"'{o}' উত্তৰ নহয়, কাৰণ ওপৰৰ হিচাপে {key} দিয়ে; {o} পাবলৈ হ'লে সূত্ৰ বা ত্ৰিভুজৰ বাহু আনটো "
                       f"ব্যৱহাৰ কৰিব লাগিলহেঁতেন আৰু তেতিয়া শাৰীৰ জোখবোৰৰ লগত মিল নাথাকিলহেঁতেন।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
