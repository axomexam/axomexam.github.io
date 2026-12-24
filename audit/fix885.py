#!/usr/bin/env python3
"""Batch 885: the adre-grade-3 figure-classification bank (164 q).

Every question draws four panels and asks which numbered figure differs. `audit/figclass.py` decides the answer from
the drawing alone: kinds of shape, how many, fill, stroke, side count, size. That verdict agrees with all 164 keys, but
it exposed three faults — the shading rows drew the "unshaded" figure with the same paint as the others until fill and
stroke were read apart, twelve explanations named a figure that is not the keyed one, and the wording was templated
(one sentence repeated for every row of a family). Each row now gets an explanation built from its own panels, naming
the shapes, the paint and the figure numbers it actually contains.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
from figclass import panels, signature, odd_one

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-classification/question-001.json'
LETTERS = '1234'
NAMES = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('four-sided shape', 'চতুৰ্ভুজ'), 5: ('pentagon', 'পঞ্চভুজ'),
         6: ('hexagon', 'ষড়ভুজ'), 7: ('heptagon', 'সপ্তভুজ'), 8: ('octagon', 'অষ্টভুজ'),
         9: ('nine-sided shape', 'নৱভুজ'), 10: ('ten-sided shape', 'দশভুজ')}


def art(word):
    return 'an' if word[:1].lower() in 'aeiou' else 'a'


def kind_name(shape):
    k = shape['kind']
    if k == 'circle':
        return ('circle', 'বৃত্ত')
    if k == 'polyline':
        return ('open figure', 'মুকলি চিত্ৰ')
    if k in ('poly', 'rect'):
        n = shape['sides']
        if k == 'rect' or (n == 4 and len(shape['pts']) == 4):
            return ('square', 'বৰ্গ')
        return NAMES.get(n, (f'{n}-sided shape', f'{n} বাহুৰ চিত্ৰ'))
    return (k, k)


def paint(shape):
    fill = re.search(r'fill=(\S+)', shape['fill']).group(1)
    stroke = re.search(r'stroke=(\S+)', shape['fill']).group(1)
    return (fill if fill != 'none' else stroke), fill


def describe(ps, odd, field, letter='A'):
    """English and Assamese sentence naming the three alike panels and the odd one."""
    others = [j for j in range(4) if j != odd]
    o = ps[odd]
    so, sa = o['shapes'][0], ps[others[0]]['shapes'][0]
    if field == 'count':
        cnt_o = len(o['shapes'])
        cnt_a = len(ps[others[0]]['shapes'])
        all_circles = all(sh['kind'] == 'circle' for p in ps for sh in p['shapes'])
        if all_circles and cnt_a == cnt_o + 1:
            ko_en, ko_as = kind_name(so)
            en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} carry a dot in the centre of the '
                  f'{ko_en}, while figure {odd + 1} is a bare {ko_en}, so figure {odd + 1} — option {letter} — is the '
                  f'different one.')
            as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ {ko_as}ৰ মাজত এটা বিন্দু আছে, কিন্তু '
                   f'{odd + 1} নম্বৰ {ko_as}ত বিন্দু নাই, গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) বেলেগ।')
            return en, as_
        if all_circles and cnt_o == cnt_a + 1:
            ko_en, ko_as = kind_name(so)
            en = (f'Figure {odd + 1} carries a dot in the centre of its {ko_en}, while figures {others[0] + 1}, '
                  f'{others[1] + 1} and {others[2] + 1} are bare {ko_en}s, so figure {odd + 1} — option {letter} — '
                  f'is the different one.')
            as_ = (f'{odd + 1} নম্বৰ {ko_as}ৰ মাজত এটা বিন্দু আছে, কিন্তু {others[0] + 1}, {others[1] + 1} আৰু '
                   f'{others[2] + 1} নম্বৰ {ko_as}ত নাই, গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) বেলেগ।')
            return en, as_
        ko_en, ko_as = kind_name(so)
        en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} each hold {cnt_a} shapes around a '
              f'{ko_en}, while figure {odd + 1} holds {cnt_o}, so figure {odd + 1} — option {letter} — is the '
              f'different one.')
        as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ {ko_as}ৰ চাৰিওফালে {cnt_a} টাকৈ আকৃতি '
               f'আছে, কিন্তু {odd + 1} নম্বৰ চিত্ৰত {cnt_o} টা আছে, গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) '
               f'বেলেগ।')
        return en, as_
    if field == 'size':
        ko, ka = kind_name(so), kind_name(sa)
        size_o, size_a = signature(o)['size'], signature(ps[others[0]])['size']
        bigger = size_o > size_a
        en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} are {ka[0]}s about {size_a} px '
              f'across, while figure {odd + 1} is {"a larger" if bigger else "a smaller"} {ko[0]} about {size_o} px '
              f'across, so figure {odd + 1} — option {letter} — is the different one.')
        as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ চিত্ৰ প্ৰায় {size_a} px মাপৰ {ka[1]}, '
               f'কিন্তু {odd + 1} নম্বৰ চিত্ৰটো প্ৰায় {size_o} px মাপৰ {"ডাঙৰ" if bigger else "সৰু"} {ko[1]}, '
               f'গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) বেলেগ।')
        return en, as_
    if field == 'kinds':
        ko, ka = kind_name(so), kind_name(sa)
        en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} are {ka[0]}s, but figure {odd + 1} is '
              f'{art(ko[0])} {ko[0]}, so figure {odd + 1} — option {letter} — is the different one.')
        as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ চিত্ৰ {ka[1]}, কিন্তু {odd + 1} নম্বৰ '
               f'চিত্ৰটো {ko[1]}, গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) বেলেগ।')
        return en, as_
    if field == 'sides':
        ko, ka = kind_name(so), kind_name(sa)
        left = 'no sides' if sa['sides'] == 0 else f'{sa["sides"]} sides'
        right = 'no sides' if so['sides'] == 0 else f'{so["sides"]} sides'
        en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} are {ka[0]}s with {left}, but figure '
              f'{odd + 1} is {art(ko[0])} {ko[0]} with {right}, so figure {odd + 1} — option {letter} — is the '
              f'different one.')
        as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ চিত্ৰ {ka[1]} ({left}), কিন্তু {odd + 1} '
               f'নম্বৰ চিত্ৰটো {ko[1]} ({right}), গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) বেলেগ।')
        return en, as_
    # fills
    fo, fo_fill = paint(so)
    fa, fa_fill = paint(sa)
    ka = kind_name(sa)
    if fo_fill != 'none' and fa_fill == 'none':
        ko_en, ko_as = kind_name(so)
        en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} are unshaded {ka[0]}s, while figure '
              f'{odd + 1} is {art(ko_en)} {ko_en} filled in {fo}, so figure {odd + 1} — option {letter} — is the '
              f'different one.')
        as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ চিত্ৰ ৰঙ নিদিয়া {ka[1]}, কিন্তু '
               f'{odd + 1} নম্বৰ চিত্ৰটো {fo} ৰঙেৰে ভৰোৱা {ko_as}, গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) '
               f'বেলেগ।')
        return en, as_
    if fo_fill == 'none' and fa_fill != 'none':
        ko_en, ko_as = kind_name(so)
        en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} are {ka[0]}s filled in {fa}, while '
              f'figure {odd + 1} is an unshaded {ko_en}, so figure {odd + 1} — option {letter} — is the different '
              f'one.')
        as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ চিত্ৰ {fa} ৰঙেৰে ভৰোৱা {ka[1]}, কিন্তু '
               f'{odd + 1} নম্বৰ চিত্ৰটো ৰঙ নিদিয়া {ko_as}, গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) বেলেগ।')
        return en, as_
    ko_en, ko_as = kind_name(so)
    en = (f'Figures {others[0] + 1}, {others[1] + 1} and {others[2] + 1} are {ka[0]}s outlined in {fa}, while '
          f'figure {odd + 1} is {art(ko_en)} {ko_en} outlined in {fo}, so figure {odd + 1} — option {letter} — is '
          f'the different one.')
    as_ = (f'{others[0] + 1}, {others[1] + 1} আৰু {others[2] + 1} নম্বৰ {ka[1]}ৰ আউটলাইন {fa} ৰঙৰ, কিন্তু {odd + 1} '
           f'নম্বৰ {ko_as}ৰ আউটলাইন {fo} ৰঙৰ, গতিকে {odd + 1} নম্বৰ চিত্ৰটো ({letter} বিকল্প) বেলেগ।')
    return en, as_


def main():
    d = json.load(open(P, encoding='utf8'))
    fixed_keys = 0
    for q in d:
        ps = panels(q['fig'])
        odd, field = odd_one(ps)
        want = str(odd + 1)
        if str(q['options'][q['correct']]['en']).strip() != want:
            q['correct'] = next(j for j, o in enumerate(q['options']) if str(o['en']).strip() == want)
            fixed_keys += 1
        en, as_ = describe(ps, odd, field, LETTERS[q['correct']])
        q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(d)} rows re-explained from their own panels; keys moved: {fixed_keys}')


if __name__ == '__main__':
    main()
