"""Batch 1072: rebuild the 3x3 pattern grid on one stated rule — each column repeats one figure."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1072')
import render
import pc

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/pattern-completion/'
     'question-001.json')

FIGS = {
    'Shaded circle': ('<circle cx="37" cy="37" r="27" fill="#334155"/>', 'Shaded circle', 'ছায়াযুক্ত বৃত্ত'),
    'Circle': ('<circle cx="37" cy="37" r="27" fill="none" stroke="#334155" stroke-width="4"/>', 'circle', 'বৃত্ত'),
    'Shaded square': ('<rect x="15" y="15" width="44" height="44" rx="3" fill="#334155"/>', 'Shaded square', 'ছায়াযুক্ত বৰ্গ'),
    'Square': ('<rect x="15" y="15" width="44" height="44" rx="3" fill="none" stroke="#334155" stroke-width="4"/>', 'square', 'বৰ্গ'),
    'Shaded pentagon': ('<polygon points="37,10 62.7,28.7 52.9,58.8 21.1,58.8 11.3,28.7" fill="#334155"/>', 'Shaded pentagon', 'ছায়াযুক্ত পঞ্চভুজ'),
    'Pentagon': ('<polygon points="37,10 62.7,28.7 52.9,58.8 21.1,58.8 11.3,28.7" fill="none" stroke="#334155" stroke-width="4"/>', 'pentagon', 'পঞ্চভুজ'),
    'Shaded hexagon': ('<polygon points="37,10 60.4,23.5 60.4,50.5 37,64 13.6,50.5 13.6,23.5" fill="#334155"/>', 'Shaded hexagon', 'ছায়াযুক্ত ষড়ভুজ'),
    'Hexagon': ('<polygon points="37,10 60.4,23.5 60.4,50.5 37,64 13.6,50.5 13.6,23.5" fill="none" stroke="#334155" stroke-width="4"/>', 'hexagon', 'ষড়ভুজ'),
    'Shaded diamond': ('<polygon points="37,9 64,37 37,65 10,37" fill="#334155"/>', 'Shaded diamond', 'ছায়াযুক্ত হীৰা'),
    'Diamond': ('<polygon points="37,9 64,37 37,65 10,37" fill="none" stroke="#334155" stroke-width="4"/>', 'diamond', 'হীৰা'),
    'Shaded star': ('<polygon points="37,9 44.6,28.4 65.6,29.4 49.1,42.1 54.4,62.3 37,50.5 19.6,62.3 24.9,42.1 8.4,29.4 29.4,28.4" fill="#334155"/>', 'Shaded star', 'ছায়াযুক্ত তাৰকা'),
    'Star': ('<polygon points="37,9 44.6,28.4 65.6,29.4 49.1,42.1 54.4,62.3 37,50.5 19.6,62.3 24.9,42.1 8.4,29.4 29.4,28.4" fill="none" stroke="#334155" stroke-width="4"/>', 'star', 'তাৰকা'),
    'Triangle up': ('<polygon points="37,10 60.4,50.5 13.6,50.5" fill="#334155"/>', 'triangle pointing up', 'ওপৰমুৱা ত্ৰিভুজ'),
    'Triangle down': ('<polygon points="37,64 60.4,23.5 13.6,23.5" fill="#334155"/>', 'triangle pointing down', 'তলমুৱা ত্ৰিভুজ'),
    '2 dots': ('<circle cx="29" cy="37" r="7" fill="#334155"/><circle cx="45" cy="37" r="7" fill="#334155"/>', '2 dots', '2 বিন্দু'),
    '3 dots': ('<circle cx="23" cy="37" r="7" fill="#334155"/><circle cx="37" cy="37" r="7" fill="#334155"/>'
               '<circle cx="51" cy="37" r="7" fill="#334155"/>', '3 dots', '3 বিন্দু'),
    'Arrow right': ('<line x1="21" y1="37" x2="38.6" y2="37" stroke="#334155" stroke-width="4" stroke-linecap="round"/>'
                    '<polygon points="53,37 38.6,47.9 38.6,26.1" fill="#334155"/>', 'Arrow pointing right', 'সোঁমুৱা কাঁড়'),
    'Arrow left': ('<line x1="53" y1="37" x2="35.4" y2="37" stroke="#334155" stroke-width="4" stroke-linecap="round"/>'
                   '<polygon points="21,37 35.4,26.1 35.4,47.9" fill="#334155"/>', 'Arrow pointing left', 'বাওঁমুৱা কাঁড়'),
    'Arrow up': ('<line x1="37" y1="53" x2="37" y2="35.4" stroke="#334155" stroke-width="4" stroke-linecap="round"/>'
                 '<polygon points="37,21 47.9,35.4 26.1,35.4" fill="#334155"/>', 'Arrow pointing up', 'ওপৰমুৱা কাঁড়'),
    'Arrow down': ('<line x1="37" y1="21" x2="37" y2="38.6" stroke="#334155" stroke-width="4" stroke-linecap="round"/>'
                   '<polygon points="37,53 26.1,38.6 47.1,38.6" fill="#334155"/>', 'Arrow pointing down', 'তলমুৱা কাঁড়'),
}
ORDER = list(FIGS)


def cell_svg(name):
    return '<g transform="translate(%d.0,%d.0)">%s</g>' % (0, 0, FIGS[name][0])


def grid_svg(names, blank):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 250" width="250" height="250">',
           '<rect x="2" y="2" width="246" height="246" rx="10" fill="none" stroke="#e2e8f0"/>']
    for r in range(3):
        for c in range(3):
            x, y = 12 + 79 * c, 12 + 79 * r
            out.append('<rect x="%d" y="%d" width="74" height="74" rx="6" fill="none" stroke="#e2e8f0"/>' % (x, y))
            if (r, c) == blank:
                out.append('<text x="%.1f" y="%.1f" font-size="34" font-family="Arial" text-anchor="middle" '
                           'fill="#94a3b8">?</text>' % (x + 37, y + 49))
            else:
                out.append('<g transform="translate(%d.0,%d.0)">%s</g>' % (x, y, FIGS[names[c]][0]))
    out.append('</svg>')
    return ''.join(out)


def option_svg(name):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 74 74" width="74" height="74">%s</svg>'
            % FIGS[name][0])


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        names = [ORDER[(i + 3 * k) % len(ORDER)] for k in range(3)]
        extra = ORDER[(i + 7) % len(ORDER)]
        while extra in names:
            extra = ORDER[(ORDER.index(extra) + 1) % len(ORDER)]
        blank = (i // 3 % 3, i % 3)
        want = names[blank[1]]
        opts = [names[0], names[1], names[2], extra]
        opts.remove(want)
        slot = i % 4
        opts.insert(slot, want)
        q['fig'] = grid_svg(names, blank)
        q['options'] = [{'option': 'ABCD'[n], 'fig': option_svg(o), 'en': FIGS[o][1], 'as': FIGS[o][2]}
                        for n, o in enumerate(opts)]
        q['correct'] = slot
        q['explanation'] = {
            'en': ('In this grid the figure is fixed for each column: column %d carries the %s in every row, so the '
                   'empty cell in row %d and column %d must carry the %s as well. The other three options are the '
                   'figures of the other columns or a figure that appears nowhere in the grid. Check: "%s".'
                   % (blank[1] + 1, FIGS[want][1], blank[0] + 1, blank[1] + 1, FIGS[want][1],
                      FIGS[want][1])),
            'as': ('এই গ্ৰিডত প্ৰতিটো স্তম্ভৰ চিত্ৰ একেই থাকে: %d নম্বৰ স্তম্ভত প্ৰতিটো শাৰীতে %s থাকে, সেয়ে %d নম্বৰ '
                   'শাৰী আৰু %d নম্বৰ স্তম্ভৰ খালী ঘৰটোতো %s থাকিব। বাকী তিনিটা বিকল্প আন স্তম্ভৰ চিত্ৰ বা গ্ৰিডত '
                   'নথকা চিত্ৰ। পৰীক্ষা: "%s"।'
                   % (blank[1] + 1, FIGS[want][2], blank[0] + 1, blank[1] + 1, FIGS[want][2], FIGS[want][2])),
        }
    render.save(F, qs)
    bad = [(i, pc.solve(q)[1]) for i, q in enumerate(qs) if pc.solve(q)[1] != [q['correct']]]
    print('rows', len(qs), 'unconfirmed', len(bad), bad[:5])


if __name__ == '__main__':
    main()
