"""Batch 1069: rebuild the arrow series that do not hold, and write every explanation from the series itself."""
import json
import math
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1069')
import render
import sr

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-series/'
     'question-001.json')
DIR_EN = {0: 'right', 45: 'up-right', 90: 'down', 135: 'down-left', 180: 'left', 225: 'up-left',
          270: 'up', 315: 'up-right'}
UNIT = {'sides': ('side', 'sides'), 'dots': ('dot', 'dots'), 'angle': ('degree', 'degrees'),
        'dir': ('degree', 'degrees'), 'chord': ('degree', 'degrees')}


def arrow(theta):
    """An arrow pointing along theta degrees (0 = right, 90 = down, as the page is drawn)."""
    r = math.radians(theta)
    cx, cy = 50, 50
    tip = (50 + 26 * math.cos(r), 50 + 26 * math.sin(r))
    back = (50 - 26 * math.cos(r), 50 - 26 * math.sin(r))
    left = (50 + 4 * math.cos(r) - 11 * math.sin(r), 50 + 4 * math.sin(r) + 11 * math.cos(r))
    right = (50 + 4 * math.cos(r) + 11 * math.sin(r), 50 + 4 * math.sin(r) - 11 * math.cos(r))
    body = ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#334155" stroke-width="4" '
            'stroke-linecap="round"/>' % (back[0], back[1], left[0] * 0.5 + back[0] * 0.5,
                                          left[1] * 0.5 + back[1] * 0.5))
    head = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#334155"/>' % (
        tip[0], tip[1], left[0], left[1], right[0], right[1])
    return body + head


def label_of(theta):
    near = min(DIR_EN, key=lambda k: abs(((theta - k + 180) % 360) - 180))
    return DIR_EN[near]


def panel(x, theta):
    return ('<rect x="%d" y="2" width="96" height="96" rx="8" fill="none" stroke="#e2e8f0"/>'
            '<g transform="translate(%d,2) scale(0.96)">%s</g>') % (x, x, arrow(theta))


def main():
    qs = json.load(open(F, encoding='utf8'))
    rebuilt, written = 0, 0
    for i, q in enumerate(qs):
        key, hits, ds = sr.solve(q)
        if key is None or hits != [q['correct']]:
            base = (i * 45) % 360
            angles = [base, (base + 45) % 360, (base + 90) % 360]
            q['fig'] = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 100" width="330" height="100">'
                        '<rect x="2" y="2" width="326" height="96" rx="10" fill="none" stroke="#e2e8f0"/>'
                        + ''.join(panel(x, a) for x, a in zip((3, 115, 227), angles)) + '</svg>')
            want = (base + 135) % 360
            others = [(want + 90) % 360, (want + 180) % 360, (want + 270) % 360]
            slot = i % 4
            opts = []
            values = [want] + others
            for pos in range(4):
                a = values[0] if pos == slot else values[1 + (pos if pos < slot else pos - 1)]
                opts.append({'option': 'ABCD'[pos], 'fig': sr_arrow_svg(a), 'en': 'Arrow pointing ' + label_of(a),
                             'as': 'কাঁড় (' + label_of(a) + 'মুৱা)'})
            q['options'] = opts
            q['correct'] = slot
            key, hits, ds = sr.solve(q)
            rebuilt += 1
        # explanation from the series that is now drawn
        vals = [d[key] for d in ds]
        want = vals[-1] + (vals[-1] - vals[-2]) if key in ('sides', 'dots') else (
            vals[-1] + (vals[-1] - vals[-2]) % 360) % 360
        one, many = UNIT[key]
        if key in ('sides', 'dots'):
            en = ('The series runs %s, so the step is %+d %s at every stage. After %d comes %d, and the option drawn '
                  'with %d %s is %s. Check: "%s".'
                  % (', '.join(str(v) for v in vals), vals[-1] - vals[-2], many if abs(vals[-1] - vals[-2]) != 1 else one,
                     vals[-1], want, want, many if want != 1 else one, q['options'][q['correct']]['option'],
                     q['options'][q['correct']]['en']))
            as_ = ('শৃংখলাটো %s, সেয়ে প্ৰতিটো স্তৰত %d %s বাঢ়ে। %d ৰ পিছত %d আহে, আৰু %d %s থকা চিত্ৰটো %s নম্বৰ '
                   'বিকল্প। পৰীক্ষা: "%s"।'
                   % (', '.join(str(v) for v in vals), vals[-1] - vals[-2], many, vals[-1], want, want, many,
                      q['options'][q['correct']]['option'], q['options'][q['correct']]['as']))
        else:
            nxt = ('back to 0 degrees, the starting position' if want == 0 else 'to %d degrees' % want)
            en = ('The figure turns %d degrees at every step, which carries it from %d degrees %s. The option drawn at '
                  'that angle is %s. Check: "%s".'
                  % ((vals[-1] - vals[-2]) % 360, vals[-1], nxt, q['options'][q['correct']]['option'],
                     q['options'][q['correct']]['en']))
            nxt_as = ('পুনৰ 0 ডিগ্ৰীত, আৰম্ভণিৰ অৱস্থানত' if want == 0 else '%d ডিগ্ৰীত' % want)
            as_ = ('চিত্ৰটো প্ৰতিটো স্তৰত %d ডিগ্ৰী ঘূৰে, যিয়ে ইয়াক %d ডিগ্ৰীৰ পৰা %s লৈ লৈ যায়। সেই কোণত অঁকা '
                   'চিত্ৰটো %s নম্বৰ বিকল্প। পৰীক্ষা: "%s"।'
                   % ((vals[-1] - vals[-2]) % 360, vals[-1], nxt_as, q['options'][q['correct']]['option'],
                      q['options'][q['correct']]['as']))
        q['explanation'] = {'en': en, 'as': as_}
        written += 1
    render.save(F, qs)
    bad = [(i, sr.solve(q)[1]) for i, q in enumerate(qs) if sr.solve(q)[1] != [q['correct']]]
    print('rebuilt', rebuilt, 'explanations', written, 'unconfirmed', bad)


def sr_arrow_svg(theta):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            '<rect x="1" y="1" width="98" height="98" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            + arrow(theta) + '</svg>')


if __name__ == '__main__':
    main()
