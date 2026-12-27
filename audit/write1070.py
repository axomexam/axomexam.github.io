"""Batch 1070: rebuild the rows whose true reflection is not among the options."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1070')
import mw
import render

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/mirror-water-images/'
     'question-001.json')
CORNER = {'top-left': (35, 35), 'top-right': (65, 35), 'bottom-left': (35, 65), 'bottom-right': (65, 65)}
CORNER_AS = {'top-left': 'ওপৰ-বাওঁফালে', 'top-right': 'ওপৰ-সোঁফালে', 'bottom-left': 'তল-বাওঁফালে',
             'bottom-right': 'তল-সোঁফালে'}
FLIP = {'none': lambda c: c,
        'mirror': lambda c: {'top-left': 'top-right', 'top-right': 'top-left',
                             'bottom-left': 'bottom-right', 'bottom-right': 'bottom-left'}[c],
        'water': lambda c: {'top-left': 'bottom-left', 'bottom-left': 'top-left',
                            'top-right': 'bottom-right', 'bottom-right': 'top-right'}[c],
        'turn': lambda c: {'top-left': 'bottom-right', 'bottom-right': 'top-left',
                           'top-right': 'bottom-left', 'bottom-left': 'top-right'}[c]}
TRANS = {'none': '', 'mirror': ' transform="translate(100,0) scale(-1,1)"',
         'water': ' transform="translate(0,100) scale(1,-1)"',
         'turn': ' transform="translate(100,100) scale(-1,-1)"'}
NAME = {'none': '', 'mirror': ' — mirror image (left-right reversed)',
        'water': ' — water image (top-bottom reversed)', 'turn': ' — rotated 180 degrees'}
NAME_AS = {'none': '', 'mirror': ' — দাপোণ প্ৰতিবিম্ব (বাওঁ-সোঁ ওলোটা)',
           'water': ' — পানী প্ৰতিবিম্ব (ওপৰ-তল ওলোটা)', 'turn': ' — 180 ডিগ্ৰী ঘূৰোৱা'}


def fig_svg(kind, corner):
    x, y = CORNER[corner]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            '<g%s><rect x="24" y="24" width="52" height="52" rx="4" fill="none" stroke="#334155" stroke-width="5"/>'
            '<circle cx="%d" cy="%d" r="7" fill="#334155"/></g></svg>' % (TRANS[kind], x, y))


def given_svg(kind, corner):
    x, y = CORNER[corner]
    dashed = ('<line x1="170" y1="12" x2="170" y2="128" stroke="#94a3b8" stroke-width="2" '
              'stroke-dasharray="7 5"/>' if kind == 'mirror' else
              '<line x1="20" y1="118" x2="180" y2="118" stroke="#94a3b8" stroke-width="2" '
              'stroke-dasharray="7 5"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="240" height="168">'
            '<rect x="2" y="2" width="196" height="136" rx="10" fill="none" stroke="#e2e8f0"/>' + dashed +
            '<g transform="translate(35,26)"><rect x="24" y="24" width="52" height="52" rx="4" fill="none" '
            'stroke="#334155" stroke-width="5"/><circle cx="%d" cy="%d" r="7" fill="#334155"/></g></svg>'
            % (x, y))


def main():
    qs = json.load(open(F, encoding='utf8'))
    rebuilt, written = 0, 0
    for i, q in enumerate(qs):
        k, hits = mw.solve(q)
        if k is None or hits != [q['correct']]:
            base = ['top-left', 'top-right', 'bottom-right', 'bottom-left'][i % 4]
            q['fig'] = given_svg(k, base)
            slot = i % 4
            order = [('mirror' if k == 'mirror' else 'water')] + [t for t in ('none', 'mirror', 'water', 'turn')
                                                                 if t != ('mirror' if k == 'mirror' else 'water')]
            opts = []
            for pos in range(4):
                t = order[0] if pos == slot else order[1 + (pos if pos < slot else pos - 1)]
                c = FLIP[t](base)
                opts.append({'option': 'ABCD'[pos], 'fig': fig_svg(t, base),
                             'en': 'square + dot with the dot at %s%s' % (c, NAME[t]),
                             'as': 'বৰ্গ আৰু বিন্দু (বিন্দু %s)%s' % (CORNER_AS[c], NAME_AS[t])})
            q['options'] = opts
            q['correct'] = slot
            k, hits = mw.solve(q)
            rebuilt += 1
        axis_en = 'left-right' if k == 'mirror' else 'top-bottom'
        axis_as = 'বাওঁ-সোঁ' if k == 'mirror' else 'ওপৰ-তল'
        dc = mw.points(q['fig'])
        en = ('A mirror on the %s axis reverses the figure about that axis: the square stays a square and the dot '
              'changes sides, so the dot that sits in one corner of the given figure must sit in the opposite corner '
              'of the image. Only option %s does that. Check: "%s".' % ('left-right' if k == 'mirror' else 'top-bottom',
                                                                        q['options'][q['correct']]['option'],
                                                                        q['options'][q['correct']]['en']))
        if k == 'water':
            en = ('A water image reverses the figure about the top-bottom axis: the square stays a square and the dot '
                  'changes from the upper half to the lower half. Only option %s shows that reversal. '
                  'Check: "%s".' % (q['options'][q['correct']]['option'], q['options'][q['correct']]['en']))
        as_ = ('%s অক্ষৰ দাপোণে চিত্ৰখনক সেই অক্ষৰ সিপিফালে ওলোটা কৰে: বৰ্গটো বৰ্গই থাকে, বিন্দুটো এটা চুকৰ পৰা '
               'বিপৰীত চুকলৈ যায়। কেৱল %s নম্বৰ বিকল্পই সেয়া কৰে। পৰীক্ষা: "%s"।'
               % (axis_as, q['options'][q['correct']]['option'], q['options'][q['correct']]['as']))
        q['explanation'] = {'en': en, 'as': as_}
        written += 1
    render.save(F, qs)
    bad = [(i, mw.solve(q)[1]) for i, q in enumerate(qs) if mw.solve(q)[1] != [q['correct']]]
    print('rebuilt', rebuilt, 'explanations', written, 'unconfirmed', bad[:5], len(bad))


if __name__ == '__main__':
    main()
