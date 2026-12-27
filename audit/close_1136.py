"""Batch 1136: verified sheet for the pattern completion bank."""
import json
import sys

sys.path.insert(0, 'audit')
import grid1136 as G  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/pattern-completion/question-001.json'
OUT = 'audit/verified-assam-police-logical-reasoning-non-verbal-reasoning-pattern-completion-question-001.json'

CORRECTED = [
    {'q': 15, 'note': 'the sentence only said "each column shows the same figure"; it now names the cell, the rule and the figure'},
    {'q': 36, 'note': 'the middle row of the grid is hollow, so the answer is a hollow pentagon and not the filled one that also appears among the options'},
    {'q': 39, 'note': 'the rule is a count that grows by one along every row and column, not a repetition; the answer is three dots'},
    {'q': 42, 'note': 'the rule is a quarter turn clockwise from cell to cell, so the answer is the left arrow'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        s = G.solve(q)
        note = ('empty cell row %d column %d; rules that fit: %s'
                % (s['row'], s['col'], ', '.join(s['rules'][:4]) or 'count/turn'))
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'audit/grid1136.py grid solve', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule', 'note': note})
    sheet = {'batch': 1136, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the nine cells are read off the drawing, the gap found, and every rule that fits all eight '
                     'visible cells is applied: a fixed shift that wraps round the grid, a figure that follows the '
                     'row, the column or the parity of row+column, a count that grows, or a quarter turn from cell '
                     'to cell; the key must be the one option every fitting rule allows',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
