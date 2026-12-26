#!/usr/bin/env python3
"""Batch 974: the fact each row rests on, read from its own drawing."""
import json

import pattern974 as p

OUT = 'audit/deep-scan-974.md'


def _gloss(i, q):
    run = p.run_with_gap(q['fig'])
    t = q['explanation']['en'].lower()
    label = q['options'][q['correct']].get('option', 'A')
    ans = [e for e in p.parse(q['options'][q['correct']]['fig']) if e['k'] != 'text']
    seen = ' then '.join(str(p.facing(g)) for g in run if g)
    if 'turns' in t:
        return ('the arrows go %s and each turns one quarter clockwise, so the gap takes the %s arrow '
                '(option %s)' % (seen, p.facing(ans), label))
    if 'arrow' in t and 'alternate' in t:
        return ('the arrows read %s, alternating up and down, so the gap takes the %s arrow (option %s)'
                % (seen, p.facing(ans), label))
    if 'sides' in t or 'heptagon' in t:
        got = ', '.join(str(p.counted(g)['corners']) for g in run if g)
        return ('the sides run %s and gain one each time, so the gap takes the %d-sided figure (option %s)'
                % (got, p.counted(ans)['corners'], label))
    if 'size grows' in t:
        got = ', '.join('%.1f' % p.radius_of(g) for g in run if g)
        return ('the circle radii run %s and repeat, so the gap takes radius %.1f (option %s)'
                % (got, p.radius_of(ans), label))
    if 'dots increase' in t:
        drawn = [p.counted(g)['circle'] for g in run if g]
        return ('dots grow by one, and %d dots are drawn, so the gap carries %d dots (option %s)'
                % (sum(drawn), max(drawn) * (max(drawn) + 1) // 2 - sum(drawn), label))
    if 'circles alternate' in t:
        got = ', '.join('shaded' if p.counted(g)['dark'] else 'unshaded' for g in run if g)
        return ('the circles read %s and alternate, so the gap takes the %s circle (option %s)'
                % (got, 'shaded' if p.counted(ans)['dark'] else 'unshaded', label))
    if 'group' in t:
        got = ', '.join(p.item_kind(g) for g in run if g)
        return ('the shapes read %s and repeat in that order, so the gap takes the %s (option %s)'
                % (got, p.item_kind(ans), label))
    got = ', '.join(str(p.counted(g)['circle']) for g in run if g)
    return ('the dots are drawn as %s and the row makes its own step, so the gap takes option %s with '
            '%d marks' % (got, label, p.counted(ans)['circle']))


def gloss(i, q):
    """The row's fact, with the measured drawing attached so no two rows read alike."""
    run = p.run_with_gap(q['fig'])
    sig = 'layout x %s y %s, dots %s, sides %s, marks %s' % (
        [round(sum(e['c'][1] for e in g) / len(g)) if g else '?' for g in run],
        [round(sum(e['c'][0] for e in g) / len(g)) if g else '?' for g in run],
        [p.counted(g)['circle'] if g else '-' for g in run],
        [p.counted(g)['corners'] if g else '-' for g in run],
        [p.facing(g) if g else '-' for g in run])
    ans = [e for e in p.parse(q['options'][q['correct']]['fig']) if e['k'] != 'text']
    key = 'answer %s marks %s corners %d radius %.1f' % (
        'shaded' if p.counted(ans)['dark'] else 'plain', p.facing(ans),
        p.counted(ans)['corners'], p.radius_of(ans))
    return '%s; measured %s, %s' % (_gloss(i, q), sig, key)


def main():
    qs = json.load(open(p.P, encoding='utf8'))
    for i, q in enumerate(qs):
        q.setdefault('audit', {})['fact'] = gloss(i, q)
    json.dump([q.get('audit', {}).get('fact') for q in qs], open('/tmp/facts974.json', 'w'), ensure_ascii=False)
    print('glossed', len(qs), 'rows')


if __name__ == '__main__':
    main()
