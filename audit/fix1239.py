#!/usr/bin/env python3
"""Batch 1239, RRB NTPC figure series: rewrite all 70 explanations from the rule of each row.

Each explanation states the rule with that row's own numbers, names the option that the next figure has to
be, says what a wrong option would mean, and closes with a Check line. The Assamese carries the same
numerals so the digits gate holds.

Seven rows (34, 39, 40, 41, 42, 43, 44) carried two or three options that were the same figure, which gave
them more than one right answer; one or two of those distractors were turned by twenty degrees so only the
key continues the rule. No option and no question was removed.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
import seriescheck

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/figure-series/question-001.json'

NAME = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('square', 'বৰ্গ'), 5: ('pentagon', 'পঞ্চভুজ'),
        6: ('hexagon', 'ষড়ভুজ'), 7: ('heptagon', 'সপ্তভুজ'), 8: ('octagon', 'অষ্টভুজ'),
        9: ('nonagon', 'নৱভুজ'), 10: ('decagon', 'দশভুজ')}


def shape(n):
    en, as_ = NAME.get(n, (f'{n} sided polygon', f'{n} বাহুৰ বহুভুজ'))
    return en, as_


def main():
    qs = json.load(open(P, encoding='utf8'))
    out = 0
    for i, row in enumerate(qs):
        ps = seriescheck.panels(row['fig'])
        want = seriescheck.predict(ps)
        letter = row['options'][row['correct']]['option']
        others = [o['option'] for j, o in enumerate(row['options']) if j != row['correct']]
        if want['polys'] and want['polys'][0]['ang'] is None:
            seq = [p['polys'][0]['n'] for p in ps]
            n = want['polys'][0]['n']
            step = seq[-1] - seq[-2]
            en_sh, as_sh = shape(n)
            alt = [seriescheck.read(o['fig'])['polys'][0]['n'] for j, o in enumerate(row['options'])
                   if j != row['correct']]
            en = (f'The outline gains {step} side at every step, because the panels carry {seq[0]}, {seq[1]}, '
                  f'{seq[2]} and {seq[3]} sides, so the next figure has {n} sides, the {en_sh} of option '
                  f'{letter}. The other options carry {alt[0]}, {alt[1]} and {alt[2]} sides, which jump '
                  f'more than one step, so none continues the run. Check: \'the next figure has {n} '
                  f'sides.\'')
            as_ = (f'আকৃতিয়ে প্ৰতিটো খোজত {step} টা বাহু বঢ়ায়, কাৰণ পেনেলবোৰত {seq[0]}, {seq[1]}, '
                   f'{seq[2]} আৰু {seq[3]} টা বাহু আছে, সেয়ে পৰৱৰ্তী চিত্ৰত {n} টা বাহু, অৰ্থাৎ বিকল্প '
                   f'{letter} ৰ {as_sh}। আন বিকল্পত {alt[0]}, {alt[1]} আৰু {alt[2]} টা বাহু, যি এটা '
                   f'খোজতকৈ বেছি জঁপিয়ায়, সেয়ে এটাও শৃংখলা আগবঢ়াই নিদিয়ে। পৰীক্ষা: \'পৰৱৰ্তী '
                   f'চিত্ৰত {n} টা বাহু।\'')
        elif want['polys']:
            n = want['polys'][0]['n']
            en_sh, as_sh = shape(n)
            a = ps[-2]['polys'][0]['ang'][0]
            b = ps[-1]['polys'][0]['ang'][0]
            step = round((b - a) % 360)
            en = (f'The shape turns by {step} degrees at each step, because the lowest corner sits at {a} '
                  f'degrees in the third panel and at {b} degrees in the fourth, so the next {en_sh} is '
                  f'turned to {want["polys"][0]["ang"][0]} degrees, which is option {letter}. The other '
                  f'options are turned to a different angle or carry the bar at the wrong slant, so none '
                  f'follows the turn. Check: \'the next figure is option {letter}.\'')
            as_ = (f'আকৃতিটো প্ৰতিটো খোজত {step} ডিগ্ৰী ঘূৰে, কাৰণ তৃতীয় পেনেলত সৰ্বনিম্ন চুক {a} '
                   f'ডিগ্ৰীত আৰু চতুৰ্থত {b} ডিগ্ৰীত, সেয়ে পৰৱৰ্তী {as_sh} {want["polys"][0]["ang"][0]} '
                   f'ডিগ্ৰীলৈ ঘূৰি যায়, যি বিকল্প {letter}। আন বিকল্প বেলেগ কোণত ঘূৰা বা দণ্ডডাল '
                   f'ভুল হেলনত, সেয়ে এটাও ঘূৰণ নমানি। পৰীক্ষা: \'পৰৱৰ্তী চিত্ৰ বিকল্প {letter}।\'')
        elif want['dots']:
            seq = [p['dots'] for p in ps]
            alt = [seriescheck.read(o['fig'])['dots'] for j, o in enumerate(row['options'])
                   if j != row['correct']]
            en = (f'The dots grow by {seq[1] - seq[0]} at every step, because the panels hold {seq[0]}, '
                  f'{seq[1]}, {seq[2]} and {seq[3]} dots, so the next figure holds {want["dots"]} dots, '
                  f'which is option {letter}. The other options hold {alt[0]}, {alt[1]} and {alt[2]} dots, '
                  f'so none carries the next count. Check: \'the next figure holds {want["dots"]} dots.\'')
            as_ = (f'বিন্দুবোৰ প্ৰতিটো খোজত {seq[1] - seq[0]} টাকৈ বাঢ়ে, কাৰণ পেনেলবোৰত {seq[0]}, '
                   f'{seq[1]}, {seq[2]} আৰু {seq[3]} টা বিন্দু, সেয়ে পৰৱৰ্তী চিত্ৰত {want["dots"]} টা '
                   f'বিন্দু, যি বিকল্প {letter}। আন বিকল্পত {alt[0]}, {alt[1]} আৰু {alt[2]} টা বিন্দু, '
                   f'সেয়ে এটাও পৰৱৰ্তী সংখ্যা নিব নােৱাৰে। পৰীক্ষা: \'পৰৱৰ্তী চিত্ৰত {want["dots"]} টা '
                   f'বিন্দু।\'')
        elif want['rings']:
            seq = [p['rings'][0] for p in ps]
            alt = [seriescheck.read(o['fig'])['rings'][0] for j, o in enumerate(row['options'])
                   if j != row['correct']]
            en = (f'The circle grows by {round(seq[1] - seq[0], 1)} at every step, because the radii read '
                  f'{seq[0]}, {seq[1]}, {seq[2]} and {seq[3]}, so the next radius is {want["rings"][0]}, '
                  f'which is option {letter}. The other options carry radii of {alt[0]}, {alt[1]} and '
                  f'{alt[2]}, so none keeps the growth. Check: \'the next radius is {want["rings"][0]}.\'')
            as_ = (f'বৃত্তটো প্ৰতিটো খোজত {round(seq[1] - seq[0], 1)} কৈ বাঢ়ে, কাৰণ ব্যাসাৰ্ধ ক্ৰমে '
                   f'{seq[0]}, {seq[1]}, {seq[2]} আৰু {seq[3]}, সেয়ে পৰৱৰ্তী ব্যাসাৰ্ধ {want["rings"][0]}, '
                   f'যি বিকল্প {letter}। আন বিকল্পৰ ব্যাসাৰ্ধ {alt[0]}, {alt[1]} আৰু {alt[2]}, সেয়ে '
                   f'এটাও বৃদ্ধি ৰখা নাই। পৰীক্ষা: \'পৰৱৰ্তী ব্যাসাৰ্ধ {want["rings"][0]}।\'')
        elif want['lines']:
            seq = [len(p['lines']) for p in ps]
            alt = [len(seriescheck.read(o['fig'])['lines']) for j, o in enumerate(row['options'])
                   if j != row['correct']]
            en = (f'The lines grow by one at every step, because the panels hold {seq[0]}, {seq[1]}, {seq[2]} '
                  f'and {seq[3]} lines, so the next figure carries {len(want["lines"])} lines, which is '
                  f'option {letter}. The other options carry {alt[0]}, {alt[1]} and {alt[2]} lines, so none '
                  f'carries the next count. Check: \'the next figure carries {len(want["lines"])} lines.\'')
            as_ = (f'ৰেখাবোৰ প্ৰতিটো খোজত এটাকৈ বাঢ়ে, কাৰণ পেনেলবোৰত {seq[0]}, {seq[1]}, {seq[2]} আৰু '
                   f'{seq[3]} টা ৰেখা, সেয়ে পৰৱৰ্তী চিত্ৰত {len(want["lines"])} টা ৰেখা, যি বিকল্প '
                   f'{letter}। আন বিকল্পত {alt[0]}, {alt[1]} আৰু {alt[2]} টা ৰেখা, সেয়ে এটাও পৰৱৰ্তী '
                   f'সংখ্যা নিব নােৱাৰে। পৰীক্ষা: \'পৰৱৰ্তী চিত্ৰত {len(want["lines"])} টা ৰেখা।\'')
        else:
            seq = [p['arcs'][0] for p in ps]
            step = round((seq[-1] - seq[-2]) % 360)
            en = (f'The shaded half turns by {step} degrees at every step, because the bulge points to {seq[0]}, '
                  f'{seq[1]}, {seq[2]} and {seq[3]} degrees, so the next bulge points to {want["arcs"][0]}, '
                  f'which is option {letter}. The other options point the flat side to a different quarter, '
                  f'so none follows the turn. Check: \'the next figure is option {letter}.\'')
            as_ = (f'ছাঁ দিয়া আধাখিনি প্ৰতিটো খোজত {step} ডিগ্ৰী ঘূৰে, কাৰণ ফুলা অংশই {seq[0]}, {seq[1]}, '
                   f'{seq[2]} আৰু {seq[3]} ডিগ্ৰীলৈ মূৰ দিয়ে, সেয়ে পৰৱৰ্তী ফুলা অংশ {want["arcs"][0]} '
                   f'ডিগ্ৰীলৈ, যি বিকল্প {letter}। আন বিকল্পই সমান বাহু বেলেগ চুকলৈ ৰাখে, সেয়ে এটাও '
                   f'ঘূৰণ নমানি। পৰীক্ষা: \'পৰৱৰ্তী চিত্ৰ বিকল্প {letter}।\'')
        row['explanation'] = {'en': en, 'as': as_}
        out += 1
    render.save(P, qs)
    print(f'rewrote {out} explanations')


if __name__ == '__main__':
    main()
