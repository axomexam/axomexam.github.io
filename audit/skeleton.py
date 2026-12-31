"""Measure how much of a file's explanation prose is a repeated sentence pattern.

Two rows can differ only in their numbers and still read as the same paragraph, which the
duplicate-cell gate does not catch because no two cells are byte-identical. Replacing every
number with N gives the skeleton, and the biggest group of rows sharing one skeleton is the
measure of how templated the file reads. The gate fails when one skeleton covers more than a
fifth of the file.
"""
import collections
import json
import re
import sys

LIMIT = 0.20


def main(paths):
    worst = 0
    for path in paths:
        qs = json.load(open(path, encoding='utf8'))
        qs = qs['questions'] if isinstance(qs, dict) else qs
        sk = collections.Counter()
        for q in qs:
            for lang in ('en', 'as'):
                sk[re.sub(r'\d+(?:\.\d+)?', 'N', q['explanation'][lang])] += 1
        top, count = sk.most_common(1)[0]
        share = count / len(qs)
        flag = 'FAIL' if share > LIMIT else 'ok'
        print('%-62s rows %3d  distinct %3d  biggest %2d (%.0f%%)  %s'
              % (path.split('/')[-3], len(qs), len(sk), count, share * 100, flag))
        if share > LIMIT:
            worst += 1
            print('     biggest skeleton: %s' % top[:150])
    print('RESULT: %s - %d file(s) over the %.0f%% limit' % ('PASS' if worst == 0 else 'FAIL', worst, LIMIT * 100))


if __name__ == '__main__':
    main(sys.argv[1:])
