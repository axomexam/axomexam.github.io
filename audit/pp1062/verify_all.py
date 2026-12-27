"""Re-decide all 120 rows of batch 1062 and report any key the logic contradicts."""
import json
import re
import sys

sys.path.insert(0, 'audit/pp1062')
from syl import parse, verdict as cat_verdict, split
from cond import verdict as cond_verdict, instantiation

F = ('data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/statement-conclusion/'
     'question-001.json')
WORD = {'only conclusion i follows': 'one', 'only conclusion ii follows': 'two',
        'both conclusions i and ii follow': 'both', 'neither conclusion i nor ii follows': 'neither'}


def decide(text):
    v = cond_verdict(text) or instantiation(text)
    if v:
        return v
    st_txt, cc_txt = split(text)
    parts = re.split(r'\bI\.\s*|\bII\.\s*', cc_txt)
    if len(parts) >= 3 and len(parse(parts[1])) == 1 and len(parse(parts[2])) == 1:
        return cat_verdict(parse(st_txt), parse(parts[1])[0], parse(parts[2])[0])
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        v = decide(q['q']['en'])
        key = q['options'][q['correct']]['en'].strip().lower().rstrip('.')
        if v is None:
            unknown.append(i)
            continue
        if WORD.get(key) != v:
            bad.append((i, v, key))
    print('rows', len(qs), 'undecided', unknown, 'contradicted', bad)


if __name__ == '__main__':
    main()
