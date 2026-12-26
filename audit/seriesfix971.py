#!/usr/bin/env python3
"""Batch 971: repair the two ambiguous series rows and rewrite every explanation.

Rows 31 and 32 were ambiguous: the rule they state did not leave one option. Row 31 says the circle
alternates between shaded and unshaded, but two of the four options were unshaded circles, so the row
now keeps one unshaded circle and a second candidate carries an extra square inside. Row 32 says the
triangle alternates between pointing up and pointing down, but three options pointed down, so the
wrong options are redrawn pointing up at three different sizes. Nothing is deleted: four options stay
in place and the keys do not move.
"""
import json
import re

import render
from series971 import P, panels, profile

HEAD = '/tmp/series971-orig.json'


def shade(color):
    return 'fill="%s"' % color


def circle_opt(color, inner=''):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0"/>'
            '<g><circle cx="55" cy="55" r="29" %s stroke="#334155" stroke-width="2.5"/>%s</g></svg>'
            % (shade(color), inner))


def tri_opt(down, size):
    h = 0.866 * size
    if down:
        pts = f'55.0,{55 + size:.1f} {55 - h:.1f},{55 - h:.1f} {55 + h:.1f},{55 - h:.1f}'
    else:
        pts = f'55.0,{55 - size:.1f} {55 + h:.1f},{55 + h:.1f} {55 - h:.1f},{55 + h:.1f}'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0"/>'
            '<g><polygon points="%s" fill="#e2e8f0" stroke="#334155" stroke-width="2.5" '
            'stroke-linejoin="round"/></g></svg>' % pts)


def describe(prof):
    """A short English and Assamese reading of one panel."""
    if prof['number'] is not None:
        return ('the number %d' % prof['number'], '%d সংখ্যাটো' % prof['number'])
    bits_en, bits_as = [], []
    if prof['angle'] is not None:
        bits_en.append('an arrow turned %d degrees' % prof['angle'])
        bits_as.append('%d ডিগ্ৰীত ঘূৰোৱা কাঁড়' % prof['angle'])
    if prof['hand'] is not None:
        bits_en.append('a clock hand pointing at %d degrees' % prof['hand'])
        bits_as.append('%d ডিগ্ৰীত দেখুওৱা ঘড়ীৰ কাঁটা' % prof['hand'])
    if prof['corners']:
        bits_en.append('a shape of %d corners' % prof['corners'])
        bits_as.append('%d চুকৰ চিত্ৰ' % prof['corners'])
    if prof['circle']:
        bits_en.append('%d circle%s' % (prof['circle'], '' if prof['circle'] == 1 else 's'))
        bits_as.append('%d বৃত্ত' % prof['circle'])
    if prof['rect']:
        bits_en.append('%d square%s' % (prof['rect'], '' if prof['rect'] == 1 else 's'))
        bits_as.append('%d বৰ্গ' % prof['rect'])
    if prof['line'] and prof['hand'] is None:
        bits_en.append('%d straight line%s' % (prof['line'], '' if prof['line'] == 1 else 's'))
        bits_as.append('%d ৰেখা' % prof['line'])
    if prof['path']:
        bits_en.append('%d curved stroke%s' % (prof['path'], '' if prof['path'] == 1 else 's'))
        bits_as.append('%d বক্ৰ ৰেখা' % prof['path'])
    en = ', '.join(bits_en) or 'an empty panel'
    asm = ', '.join(bits_as) or 'খালী ঠাই'
    if prof['apex'] is not None:
        en += ' pointing %s' % ('down' if prof['apex'] > 0 else 'up')
        asm += ' %sমুখী' % ('তল' if prof['apex'] > 0 else 'ওপৰ')
    if prof['filled']:
        en += ' (shaded)'
        asm += ' (ৰঙিন)'
    if prof['dotang'] is not None:
        en += ' with a dot at %d degrees' % prof['dotang']
        asm += ', %d ডিগ্ৰীত এটা বিন্দু' % prof['dotang']
    return (en, asm)


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open(HEAD, encoding='utf8'))
    qs[31]['options'][2]['fig'] = circle_opt('#94a3b8',
                                             '<rect x="45" y="45" width="20" height="20" fill="#334155"/>')
    qs[32]['options'][2]['fig'] = tri_opt(False, 26)
    qs[32]['options'][3]['fig'] = tri_opt(False, 31)
    for i, q in enumerate(qs):
        ser = [profile(p) for p in panels(q['fig']) if profile(p)['has_q'] is False]
        trunk_en = old[i]['explanation']['en'].strip()
        trunk_as = old[i]['explanation']['as'].strip()
        steps_en = '; '.join(describe(p)[0] for p in ser)
        steps_as = '; '.join(describe(p)[1] for p in ser)
        dk = describe(profile(panels(q['options'][q['correct']]['fig'])[0]))
        wrong = [describe(profile(panels(o['fig'])[0]))
                 for j, o in enumerate(q['options']) if j != q['correct']]
        q['explanation'] = {
            'en': ('The three panels of the series read %s. %s Reading them that way, the fourth panel '
                   'must be %s, which is option %s. The other three do not continue the series: %s, %s '
                   'and %s each break the step. Check: %s follows the same step as the three panels.'
                   % (steps_en, trunk_en, dk[0], q['options'][q['correct']]['option'],
                      wrong[0][0], wrong[1][0], wrong[2][0], dk[0])),
            'as': ('শৃংখলাৰ তিনিটা ফলক এইদৰে পঢ়া যায়: %s। %s এইদৰে পঢ়িলে চতুৰ্থ ফলকটো হব লাগে %s, অৰ্থাৎ '
                   '%s নম্বৰ বিকল্প। বাকী তিনিটাই শৃংখলা আগবঢ়াই নিনিয়ে: %s, %s আৰু %s প্ৰতিটোৱে খাপ ভাঙে। '
                   'পৰীক্ষা: %s ত্ৰিতি ফলকৰ দৰেই একে খাপত আগবাঢ়ে।'
                   % (steps_as, trunk_as, dk[1], q['options'][q['correct']]['option'],
                      wrong[0][1], wrong[1][1], wrong[2][1], dk[1])),
        }
    render.save(P, qs)
    print('repaired rows 31 and 32, rewrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()
