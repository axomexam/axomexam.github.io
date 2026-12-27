"""Batch 1071: rebuild the rows whose options cannot be the unfolding, and write every explanation."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1071')
import fold
import render

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/paper-folding-cutting/'
     'question-001.json')
AS_DIR = {'left': 'সোঁ অংশ বাওঁফালে', 'right': 'বাওঁ অংশ সোঁফালে',
          'down': 'ওপৰ অংশ তলফালে', 'up': 'তল অংশ ওপৰফালে'}


def label(holes):
    parts = '; '.join('%d%% across, %d%% down' % (x, y) for x, y in holes)
    return '%d hole%s — %s' % (len(holes), '' if len(holes) == 1 else 's', parts)


def label_as(holes):
    parts = '; '.join('%d%% ওপৰপৰা বাওঁ, %d%% ওপৰৰ পৰা' % (x, y) for x, y in holes)
    return '%d ফুটা — %s' % (len(holes), parts)


def strip_svg(creases, punch):
    """Sheet, then one panel per fold, then the final stack with the punch."""
    panels = [(21, 16, 82, 82), (129, 16, 41, 82), (237, 16, 41, 41)]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 332 132" width="498" height="198">',
           '<rect x="2" y="2" width="328" height="128" rx="10" fill="none" stroke="#e2e8f0"/>']
    for n, (x, y, w, h) in enumerate(panels[:len(creases) + 1]):
        out.append('<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
                   % (x, y, x + w, y, x + w, y + h, x, y + h))
        out.append('<text x="%d" y="126" font-size="10" fill="#94a3b8" text-anchor="middle" '
                   'font-family="sans-serif">%d</text>' % (x + w // 2, n + 1))
        if n < len(creases):
            axis, direction = creases[n]
            if axis == 'v':
                cx = x + w // 2
                out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#94a3b8" stroke-width="2" '
                           'stroke-dasharray="5 4"/>' % (cx, y, cx, y + h))
                cy2 = y + h // 2
                if direction == 'left':
                    out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#f97316" stroke-width="1.6"/>'
                               '<polygon points="%.1f,%d %.1f,%d %.1f,%d" fill="#f97316"/>'
                               % (cx + 18, cy2, cx - 13.5, cy2, cx - 18.5, cy2, cx - 13.5, cy2 - 3,
                                  cx - 13.5, cy2 + 3))
                else:
                    out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#f97316" stroke-width="1.6"/>'
                               '<polygon points="%.1f,%d %.1f,%d %.1f,%d" fill="#f97316"/>'
                               % (cx - 18, cy2, cx + 13.5, cy2, cx + 18.5, cy2, cx + 13.5, cy2 - 3,
                                  cx + 13.5, cy2 + 3))
            else:
                cy = y + h // 2
                out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#94a3b8" stroke-width="2" '
                           'stroke-dasharray="5 4"/>' % (x + 4, cy, x + w - 4, cy))
                cx2 = x + w // 2
                if direction == 'up':
                    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#f97316" stroke-width="1.6"/>'
                               '<polygon points="%d,%.1f %d,%.1f %d,%.1f" fill="#f97316"/>'
                               % (cx2, cy + 18, cx2, cy - 13.5, cx2, cy - 18.5, cx2 + 3, cy - 13.5,
                                  cx2 - 3, cy - 13.5))
                else:
                    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#f97316" stroke-width="1.6"/>'
                               '<polygon points="%d,%.1f %d,%.1f %d,%.1f" fill="#f97316"/>'
                               % (cx2, cy - 18, cx2, cy + 13.5, cx2, cy + 18.5, cx2 + 3, cy + 13.5,
                                  cx2 - 3, cy + 13.5))
    x, y, w, h = panels[-1]
    out.append('<circle cx="%.1f" cy="%.1f" r="4.2" fill="#dc2626"/>'
               % (x + punch[0] * w / 100.0, y + punch[1] * h / 100.0))
    out.append('</svg>')
    return ''.join(out)


def option_svg(holes):
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">',
         '<rect x="2" y="2" width="96" height="96" rx="10" fill="none" stroke="#e2e8f0"/>',
         '<rect x="14" y="14" width="72" height="72" fill="#f8fafc" stroke="#475569" stroke-width="2"/>']
    for x, y in holes:
        s.append('<circle cx="%.1f" cy="%.1f" r="4" fill="none" stroke="#334155" stroke-width="2"/>'
                 % (14 + 0.72 * x, 14 + 0.72 * y))
    s.append('</svg>')
    return ''.join(s)


def main():
    qs = json.load(open(F, encoding='utf8'))
    rebuilt, written = 0, 0
    for i, q in enumerate(qs):
        holes, hits = fold.solve(q)
        if hits != [q['correct']]:
            creases = [('v', 'left'), ('h', 'down')]
            px, py = 40 + (i % 4) * 10, 30 + (i % 3) * 10
            q['fig'] = strip_svg(creases, (px, py))
            holes, _ = fold.solve(q)
            wrong = []
            wrong.append([(x + 10 if x + 10 <= 100 else x - 10, y) for x, y in holes])   # the whole pattern shifted
            wrong.append(sorted(set(holes + [(5, 5)])))                                  # one hole too many
            wrong.append(holes[:max(1, len(holes) - 1)])                                 # one hole fewer
            slot = i % 4
            opts, wi = [], 0
            for pos in range(4):
                hs = holes if pos == slot else wrong[wi]
                if pos != slot:
                    wi += 1
                hs = sorted(set(hs))
                opts.append({'option': 'ABCD'[pos], 'fig': option_svg(hs),
                             'en': label(hs), 'as': label_as(hs)})
            q['options'] = opts
            q['correct'] = slot
            holes, hits = fold.solve(q)
            rebuilt += 1
        written += 1
        q['explanation'] = {'en': explain_en(q, holes), 'as': explain_as(q, holes)}
    render.save(F, qs)
    bad = [(i, fold.solve(q)[1]) for i, q in enumerate(qs) if fold.solve(q)[1] != [q['correct']]]
    print('rebuilt', rebuilt, 'explanations', written, 'unconfirmed', len(bad), bad[:5])


def folds_of(q):
    fig = q['fig']
    boxes = fold.panels(fig)
    out = []
    for bb in boxes[:-1]:
        cp = fold.crease_pos(fig, bb)
        if cp and cp[0] in ('v', 'h'):
            out.append((cp[0], cp[1], fold.arrow_dir(fig, bb)))
    return out


def explain_en(q, holes):
    fs = folds_of(q)
    if not fs:
        return ('The sheet is folded once and punched, so unfolding mirrors the punch across the crease. It leaves %s. '
                'Option %s shows those holes. Check: "%s".'
                % (', '.join('%d%% across, %d%% down' % h for h in holes), q['options'][q['correct']]['option'],
                   q['options'][q['correct']]['en']))
    steps = []
    for axis, at, d in fs:
        side = {'left': 'the right part onto the left', 'right': 'the left part onto the right',
                'down': 'the top part onto the bottom', 'up': 'the bottom part onto the top'}[d or 'left']
        steps.append('a %s crease %d%% of the way %s, folding %s'
                     % ('vertical' if axis == 'v' else 'horizontal', at,
                        'across' if axis == 'v' else 'down', side))
    return ('The sheet is folded %d time%s: %s. The punch goes through every layer, and opening the folds mirrors it '
            'back across each crease, which leaves %d hole%s — %s. Only option %s lists exactly those holes. '
            'Check: "%s".'
            % (len(fs), '' if len(fs) == 1 else 's', '; then '.join(steps), len(holes),
               '' if len(holes) == 1 else 's', '; '.join('%d%% across, %d%% down' % h for h in holes),
               q['options'][q['correct']]['option'], q['options'][q['correct']]['en']))


def explain_as(q, holes):
    fs = folds_of(q)
    steps = []
    for axis, at, d in fs:
        steps.append('%s %d%% ত চিকন ৰেখা, %s ভাঁজ'
                     % ('উলম্ব' if axis == 'v' else 'অনুভূমিক', at, AS_DIR.get(d or 'left', 'সোঁ অংশ বাওঁফালে')))
    body = '; '.join(steps) if steps else 'এবাৰ ভাঁজ'
    return ('কাগজখন %d বাৰ ভাঁজ কৰা হৈছে: %s। ফুটাৰ প্ৰতিটো তৰপৰ মাজেৰে যায়, আৰু মেলি দিলে প্ৰতিটো চিকন ৰেখাৰ '
            'সিপিফালে প্ৰতিবিম্ব হয়, সেয়ে %d ফুটা পোৱা যায় — %s। কেৱল %s নম্বৰ বিকল্পই এই ফুটাবোৰ দেখুৱায়। '
            'পৰীক্ষা: "%s"।'
            % (len(fs) or 1, body, len(holes),
               '; '.join('%d%% ওপৰপৰা বাওঁ, %d%% ওপৰৰ পৰা' % h for h in holes),
               q['options'][q['correct']]['option'], q['options'][q['correct']]['as']))


if __name__ == '__main__':
    main()
