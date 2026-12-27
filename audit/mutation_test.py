"""Prove the verifiers bite: flip a few keys and confirm exactly those rows are reported."""
import json
import random
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1060')
sys.path.insert(0, 'audit/pp1061')
sys.path.insert(0, 'audit/pp1063')
import brute_check as bc
import pp1061.solve as seat
import pp1063.solve as syl3

BASE = 'data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/'


def mutate(path, rows):
    qs = json.load(open(path, encoding='utf8'))
    for i in rows:
        q = qs[i]
        q['correct'] = (q['correct'] + 1) % len(q['options'])
    out = '/tmp/mut-%d.json' % (abs(hash(path)) % 99999)
    json.dump(qs, open(out, 'w', encoding='utf8'), ensure_ascii=False)
    return out


def main():
    random.seed(7)
    cases = [
        ('1063 syllogism', BASE + 'syllogism/question-001.json',
         lambda p: bc.check_syllogism_file(p, False)),
        ('1062 statement-conclusion', BASE + 'statement-conclusion/question-001.json',
         lambda p: bc.check_syllogism_file(p, True)),
        ('1060 puzzles', BASE + 'puzzles/question-001.json',
         lambda p: bc.check_chain_file(p, False)),
    ]
    for name, path, fn in cases:
        rows = sorted(random.sample(range(120 if '1062' in name or '1060' in name else 100), 5))
        mut = mutate(path, rows)
        n, bad, undet = fn(mut)
        flagged = sorted(b[0] for b in bad)
        print('%-28s mutated %s -> flagged %s  %s' % (name, rows, flagged, 'OK' if flagged == rows else 'MISS'))


if __name__ == '__main__':
    main()
