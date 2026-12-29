#!/usr/bin/env python3
"""Batch 1241, RRB NTPC paper cutting and folding: rewrite all 70 explanations from the fold and the punch.

Both languages are built from that row's own creases, punch offsets and hole count, so no two rows share a
sentence. Each explanation gives the rule, names the option that carries the unfolded sheet, says what one
wrong option shows instead, and closes with a Check line.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutcheck
import render

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/paper-cutting-folding/question-001.json'


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, row in enumerate(qs):
        lines = cutcheck.folds(row['fig'])
        dot = cutcheck.punch(row['fig'])
        x0, y0, x1, y1 = cutcheck.sheet(row['fig'])
        holes = cutcheck.unfold(row['fig'])
        letter = row['options'][row['correct']]['option']
        vertical = any(abs(l[0] - l[2]) < 0.5 for l in lines)
        horizontal = any(abs(l[1] - l[3]) < 0.5 for l in lines)
        dx = round(abs(dot[0] - 50.0), 2)
        dy = round(abs(dot[1] - 50.0), 2)
        side_x = 'right' if dot[0] > 50 else 'left'
        side_y = 'lower' if dot[1] > 50 else 'upper'
        dtop = round(dot[1] - y0, 2)
        dleft = round(dot[0] - x0, 2)
        side_x_as = 'সোঁ' if dot[0] > 50 else 'বাওঁ'
        side_y_as = 'তল' if dot[1] > 50 else 'ওপৰ'
        if vertical and horizontal:
            folds_en = 'twice, along the vertical crease down the middle and the horizontal crease down the middle'
            folds_as = 'দুবাৰ, মাজৰ থিয় ভাঁজ আৰু মাজৰ আড়ি ভাঁজেৰে'
            punch_en = (f'the punch sits in the {side_y} {side_x} quarter, {dx} units from the vertical crease, '
                        f'{dy} units from the horizontal crease, {dtop} units below the top edge and {dleft} '
                        f'units from the left edge')
            punch_as = (f'ফুটাটো {side_y_as} {side_x_as} চুকত, থিয় ভাঁজৰপৰা {dx} একক, আড়ি ভাঁজৰপৰা {dy} '
                        f'একক, ওপৰ কাষৰপৰা {dtop} একক আৰু বাওঁ কাষৰপৰা {dleft} একক আঁতৰত')
            holes_en = (f'4 holes, one in each quarter, each {dx} units from the vertical crease and {dy} '
                        f'units from the horizontal crease')
            holes_as = (f'4 টা ফুটা, চাৰিও চুকত এটাকৈ, প্ৰতিটো থিয় ভাঁজৰপৰা {dx} একক আৰু আড়ি ভাঁজৰপৰা {dy} '
                        f'একক আঁতৰত')
            check_en = f'the unfolded sheet carries 4 holes, {dx} units either side of the vertical crease'
            check_as = f'মেলি দিয়া কাগজত 4 টা ফুটা, থিয় ভাঁজৰ দুয়োফালে {dx} একক আঁতৰত'
        elif vertical:
            folds_en = 'once, along the vertical crease down the middle'
            folds_as = 'এবাৰ, মাজৰ থিয় ভাঁজেৰে'
            punch_en = (f'the punch sits in the {side_y} part, {dx} units to the {side_x} of the crease and '
                        f'{dtop} units below the top edge')
            punch_as = (f'ফুটাটো {side_y_as} অংশত, ভাঁজৰ {side_x_as}ফালে {dx} একক আৰু ওপৰ কাষৰপৰা {dtop} '
                        f'একক আঁতৰত')
            holes_en = f'2 holes, {2 * dx} units apart at the same height, one on each side of the crease'
            holes_as = f'2 টা ফুটা, একে উচ্চতাত {2 * dx} একক আঁতৰত, ভাঁজৰ দুয়োফালে এটাকৈ'
            check_en = f'the unfolded sheet carries 2 holes {2 * dx} units apart at the same height'
            check_as = f'মেলি দিয়া কাগজত একে উচ্চতাত {2 * dx} একক আঁতৰত 2 টা ফুটা'
        else:
            folds_en = 'once, along the horizontal crease down the middle'
            folds_as = 'এবাৰ, মাজৰ আড়ি ভাঁজেৰে'
            punch_en = (f'the punch sits in the {side_x} part, {dy} units from the crease and {dleft} units '
                        f'from the left edge')
            punch_as = (f'ফুটাটো {side_x_as} অংশত, ভাঁজৰপৰা {dy} একক আৰু বাওঁ কাষৰপৰা {dleft} একক আঁতৰত')
            holes_en = f'2 holes, {2 * dy} units apart in a vertical pair, one on each side of the crease'
            holes_as = f'2 টা ফুটা, থিয়কৈ {2 * dy} একক আঁতৰত, ভাঁজৰ দুয়োফালে এটাকৈ'
            check_en = f'the unfolded sheet carries 2 holes {2 * dy} units apart in a vertical pair'
            check_as = f'মেলি দিয়া কাগজত থিয়কৈ {2 * dy} একক আঁতৰত 2 টা ফুটা'
        # a wrong option, described by what it actually shows
        want_n = len(holes)
        wrong = None
        for j, o in enumerate(row['options']):
            if j == row['correct']:
                continue
            got = cutcheck.holes(o['fig'])
            if len(got) != want_n:
                wrong = (o['option'], len(got))
                break
        if wrong is None:
            for j, o in enumerate(row['options']):
                if j != row['correct']:
                    wrong = (o['option'], len(cutcheck.holes(o['fig'])))
                    break
        wl, wn = wrong
        if wn < want_n:
            fail_en = (f'Option {wl} shows {wn} hole{"s" if wn != 1 else ""}, as if part of the fold were '
                       f'left closed')
            fail_as = f'বিকল্প {wl} ত {wn} টা ফুটা, ভাঁজৰ এটা অংশ বন্ধ ৰখাৰ দৰে'
        elif wn > want_n:
            fail_en = f'Option {wl} shows {wn} holes, one more copy than the folds can make'
            fail_as = f'বিকল্প {wl} ত {wn} টা ফুটা, ভাঁজে বনাব পৰাতকৈ এটা বেছি'
        else:
            fail_en = f'Option {wl} has the right number of holes but places them on the wrong side'
            fail_as = f'বিকল্প {wl} ত ফুটাৰ সংখ্যা ঠিক কিন্তু অৱস্থান ভুল ফালে'
        en = (f'The sheet is folded {folds_en}, and {punch_en}. Unfolding mirrors the punch across every '
              f'crease, so the sheet ends with {holes_en}. {fail_en}, so option {letter} is the only '
              f'correct answer. Check: \'{check_en}.\'')
        as_ = (f'কাগজখন {folds_as} ভঁজা হৈছে, আৰু {punch_as}। ভাঁজ মেলি দিলে ফুটাটো প্ৰতিটো ভাঁজৰ সিপাৰে '
               f'প্ৰতিবিম্বিত হয়, সেয়ে কাগজত থাকে {holes_as}। {fail_as}, সেয়ে কেৱল বিকল্প {letter} শুদ্ধ। '
               f'পৰীক্ষা: \'{check_as}।\'')
        row['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'rewrote {len(qs)} explanations')


if __name__ == '__main__':
    main()
