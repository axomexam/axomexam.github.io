"""Repair the ledgers and deep-scan headers of batches 1059, 1062, 1063, 1064 - the templates had carried old text."""
import json
import re
import sys

sys.path.insert(0, 'audit/pp1064')
from lex import STEM_SWAP

SUBJ = {
    1059: ('Arithmetic reasoning: twenty problem families (unit price, ratio share, average, percentage, work, distance, '
           'simple interest, profit, age, tank, series, rank, investment, mixture, pipe-and-drain, boat, fractions, '
           'analogy, letter series, average of sales).'),
    1062: ('Statement-conclusion: 84 categorical syllogism rows (two premises, two conclusions), 24 "If P then Q" rows '
           '(modus ponens, modus tollens and the two fallacies) and 12 instantiation rows (X is in the group of Y).'),
    1063: 'Syllogism: two premises and four candidate conclusions; exactly one option is entailed.',
    1064: ('Venn diagrams: the real set relation among three terms, in ten picture families (three separate, nested '
           'chain, nested plus separate, nested plus a third crossing the inner circle, two separate inside a third, '
           'two overlapping inside a third, two overlapping plus separate, three mutually overlapping, one circle '
           'crossing each of two separate).'),
}
TITLE = {1059: 'arithmetic-reasoning', 1062: 'statement-conclusion', 1063: 'syllogism', 1064: 'venn-diagrams'}
DEFECTS = {
    1059: [{'type': 'tautology', 'rows': list(range(120)),
            'detail': 'every explanation was the two-step sum that the question already implies; each now states the '
                      'relation with the row numbers, checks the answer and puts each rival back into the relation'},
           {'type': 'serializer', 'rows': [], 'detail': 'FORMAT.serialization_differs cleared by re-rendering'}],
    1062: [{'type': 'as_tautology', 'rows': [8, 19, 30, 32, 35, 46, 49],
            'detail': 'Assamese explanation was an answer echo under the 100-character floor; rewritten with the chain'},
           {'type': 'crosscheck_rule_c', 'rows': [47],
            'detail': 'a rupees amount (Rs 1800 ... 10% profit -> 1980) was read as a year pair; rule C now exempts '
                      'stems that price in rupees'},
           {'type': 'serializer', 'rows': [], 'detail': 'FORMAT.serialization_differs cleared by re-rendering'}],
    1063: [{'type': 'as_tautology', 'rows': list(range(100)),
            'detail': 'all 100 Assamese explanations were answer echoes under the floor; each now states the premises, '
                      'the group chain and why the three rivals fail'},
           {'type': 'serializer', 'rows': [], 'detail': 'FORMAT.serialization_differs cleared by re-rendering'}],
    1064: [{'type': 'wrong_key', 'rows': list(range(30, 40)),
            'detail': 'the key drew the third circle as overlapping only the outer circle, but the third class reaches '
                      'the inner circle as well (red flowers, yellow fruits, wooden chairs); the true picture was on the '
                      'card, so the key moved to it'},
           {'type': 'false_premise', 'rows': [15, 25, 45, 61, 65, 71, 76, 81, 85, 62, 63, 66, 67, 68, 69, 87],
            'detail': 'the stem claimed a relation that is not true (teachers inside graduates; singers inside artists '
                      'drawn as a partial overlap; men or women inside a job class); the offending term was replaced so '
                      'the keyed picture is literally true, options and picture untouched'},
           {'type': 'as_tautology', 'rows': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
            'detail': 'Assamese explanation was an answer echo under the floor'},
           {'type': 'en_tautology', 'rows': [0], 'detail': 'the English explanation repeated the answer text'},
           {'type': 'serializer', 'rows': [], 'detail': 'FORMAT.serialization_differs cleared by re-rendering'}],
}
FINAL = {
    1059: '120 rows, every key recomputed from its stem by the family solver, every explanation carrying the relation, '
          'the check and the rivals.',
    1062: '120 rows, every conclusion re-decided by the syllogism and conditional engines, every explanation carrying '
          'the chain in both languages.',
    1063: '100 rows, every answer decided by the syllogism engine, one entailed option per row, both languages complete.',
    1064: '100 rows, ten keys moved to the true picture, sixteen stems re-termed, every explanation naming the relation '
          'and the reason the rivals fail.',
}

for b, subj in SUBJ.items():
    p = 'audit/ledger-%d.json' % b
    d = json.load(open(p, encoding='utf8'))
    d['subject'] = subj
    d['defects'] = DEFECTS[b]
    d['final_state'] = FINAL[b]
    if b == 1064:
        d['wrong_keys'] = [{'row': i, 'was': 'One circle inside another, and the third overlaps the outer circle',
                            'now': 'One circle inside another, and the third overlaps the inner circle',
                            'why': 'the third class reaches the inner circle too'} for i in range(30, 40)]
        d['structural_fixes'] = ['row %d: %s -> %s (the keyed picture is only true with the replacement)'
                                 % (k, v[0], v[1]) for k, v in sorted(STEM_SWAP.items())]
        d.setdefault('repairs', {})['stem_term_swaps'] = {str(k): '%s -> %s' % v for k, v in sorted(STEM_SWAP.items())}
    else:
        d['wrong_keys'] = []
        d['structural_fixes'] = []
        for key in ('repairs',):
            d.pop(key, None)
    d['summary']['wrong_key'] = len(d['wrong_keys'])
    d['summary']['structural'] = len(d['structural_fixes'])
    d['summary']['factual_wrong'] = len(d['wrong_keys'])
    json.dump(d, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('ledger', b, 'ok')

for b, name in TITLE.items():
    p = 'audit/deep-scan-%d.md' % b
    s = open(p, encoding='utf8').read()
    n = 120 if b in (1059, 1062) else 100
    s = re.sub(r'^# Deep scan - batch %d, .*$' % b,
               '# Deep scan - batch %d, %d %s questions' % (b, n, name), s, count=1, flags=re.M)
    open(p, 'w', encoding='utf8').write(s)
    print('scan', b, s.splitlines()[0])
