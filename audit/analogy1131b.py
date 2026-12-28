"""Batch 1131: check each analogy row against the rule its explanation states."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import analogy1131 as A  # noqa: E402


def stated_rule(text):
    if 'flipped horizontally' in text or 'left-right flip' in text:
        return ('mirror_h', 0)
    if 'flipped vertically' in text or 'top-bottom flip' in text:
        return ('mirror_v', 0)
    m = re.search(r'rotates? (\d+) degrees (clockwise|anticlockwise)', text)
    if not m:
        m = re.search(r'a (\d+) degree turn (clockwise|anticlockwise)', text)
    if m:
        deg = int(m.group(1)) * (1 if m.group(2) == 'clockwise' else -1)
        return ('rot', deg % 360)
    if 'rotated 180' in text or 'a half turn' in text:
        return ('rot', 180)
    return None


def main():
    path = sys.argv[1]
    qs = json.load(open(path, encoding='utf8'))
    bad_fit, bad_key = [], []
    for i, q in enumerate(qs):
        rule = stated_rule(q['explanation']['en'])
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        if rule is None:
            continue
        pn = A.by_panel(A.prims(q['fig']))
        fits = A.covers(A.apply_rule(rule, pn[0]), pn[1])
        expected = A.apply_rule(rule, pn[2])
        hits = [j for j, o in enumerate(q['options']) if A.covers(expected, A.option_prims(o))]
        if not fits:
            bad_fit.append((i, rule, key, hits, len(pn[0]), len(pn[1]), len(pn[2])))
        elif hits != [key]:
            bad_key.append((i, rule, key, hits))
    print('rows whose stated rule does not map A to B:', len(bad_fit))
    for b in bad_fit:
        print('  row %d rule %s key %d hits %s (A %d, B %d, C %d prims)' % (b[0], b[1], b[2], b[3], b[4], b[5], b[6]))
    print('rows whose stated rule gives a different option than the key:', len(bad_key))
    for b in bad_key:
        print('  row %d rule %s key %d hits %s' % b)


if __name__ == '__main__':
    main()
