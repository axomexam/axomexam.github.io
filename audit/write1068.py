"""Batch 1068: rewrite the matrix explanations from what the grid actually holds."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1068')
import mx
import render

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-matrix/'
     'question-001.json')
AS = {'star': 'তাৰকা', 'diamond': 'হীৰা', 'hexagon': 'ষড়ভুজ', 'pentagon': 'পঞ্চভুজ', 'square': 'বৰ্গ',
      'triangle pointing up': 'ওপৰমুৱা ত্ৰিভুজ', 'triangle pointing down': 'তলমুৱা ত্ৰিভুজ',
      'triangle pointing left': 'বাওঁমুৱা ত্ৰিভুজ', 'triangle pointing right': 'সোঁমুৱা ত্ৰিভুজ',
      'shaded': 'ছায়াযুক্ত', 'plain': 'ছায়া নোহোৱা'}


def as_of(txt):
    if txt in AS:
        return AS[txt]
    if txt.endswith('dots'):
        return txt.split()[0] + ' বিন্দু'
    if txt.endswith('dot'):
        return txt.split()[0] + ' বিন্দু'
    return txt


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        grid = mx.grid_of(q['fig'])
        hr, hc = [(r, c) for r in range(3) for c in range(3) if not grid[r][c]][0]
        outer = [grid[hr][c][0] for c in range(3) if grid[hr][c]][0]
        inner = [grid[r][hc][1] for r in range(3) if len(grid[r][hc]) > 1][0]
        kind = 'the shading' if inner in ('shaded', 'plain') else (
            'the number of dots' if inner.endswith('dots') or inner.endswith('dot') else 'the inner shape')
        kind_as = {'the shading': 'ছায়া', 'the number of dots': 'বিন্দুৰ সংখ্যা',
                   'the inner shape': 'ভিতৰৰ আকৃতি'}[kind]
        if inner in ('shaded', 'plain'):
            inner_txt = 'shaded' if inner == 'shaded' else 'unshaded'
            inner_as = 'ছায়াযুক্ত' if inner == 'shaded' else 'ছায়া নোহোৱা'
            tail_en = 'the %s of row %d, %s' % (outer, hr + 1, inner_txt)
            tail_as = '%d নম্বৰ শাৰীৰ %s, %s' % (hr + 1, as_of(outer), inner_as)
        else:
            inner_txt = inner
            inner_as = as_of(inner)
            tail_en = 'the %s of row %d with %s' % (outer, hr + 1, inner_txt)
            tail_as = '%d নম্বৰ শাৰীৰ %s ৰ সৈতে %s' % (hr + 1, as_of(outer), inner_as)
        en = ('The outer shape is fixed for each row: row %d holds a %s, and the same figure appears down that whole '
              'row. %s is fixed for each column: column %d carries %s in every cell. The empty cell sits in row %d and '
              'column %d, so it must be %s. Check: "%s".'
              % (hr + 1, outer, kind.capitalize(), hc + 1, inner_txt, hr + 1, hc + 1, tail_en,
                 q['options'][q['correct']]['en']))
        as_ = ('প্ৰতিটো শাৰীত বাহিৰৰ আকৃতি একেই থাকে: %d নম্বৰ শাৰীত %s, আৰু গোটেই শাৰীত সেই একেই চিত্ৰ। প্ৰতিটো '
               'স্তম্ভত %s একেই থাকে: %d নম্বৰ স্তম্ভত %s। খালী ঘৰটো %d নম্বৰ শাৰী আৰু %d নম্বৰ স্তম্ভত আছে, '
               'সেয়ে ইয়াত %s থকা উচিত। পৰীক্ষা: "%s"।'
               % (hr + 1, as_of(outer), kind_as, hc + 1, inner_as, hr + 1, hc + 1, tail_as,
                  q['options'][q['correct']]['as']))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    bad = [(i, mx.solve(q)[1]) for i, q in enumerate(qs) if mx.solve(q)[1] != [q['correct']]]
    print('rows', len(qs), 'unconfirmed:', bad)


if __name__ == '__main__':
    main()
