#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""axomexam — audit/progress.py

The running counter between pushes.

Only a wrong answer counts. The owner's rule is that the threshold is reached
on real question errors - an answer or a fact that is wrong on the page - and
not on explanation work, however much of it a batch needs. Rewriting a
tautological explanation improves the site but does not move the counter, and
neither does aligning an answer with its option.

Every batch ledger records how many questions it fixed. This tool adds up the
wrong answers and reports how far the current push cycle has got. The owner
pushes once the count passes the threshold; after that the counter starts
again from zero.

    python3 audit/progress.py                 # status + push reminder
    python3 audit/progress.py --mark-pushed   # call AFTER the owner pushes

State lives in audit/progress.json:

    {
      "threshold": 100,
      "cycles": [
        {"pushed_at": "2026-12-15", "batches": [1, 2], "corrections": 148}
      ],
      "settled_batches": [1, 2]
    }

`settled_batches` are batches already carried by a push. Their corrections no
longer count toward the next threshold.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, 'progress.json')
DEFAULT = {'threshold': 100, 'cycles': [], 'settled_batches': []}


def load_state():
    if not os.path.exists(STATE):
        return dict(DEFAULT)
    with open(STATE, encoding='utf8') as fh:
        s = json.load(fh)
    s.setdefault('threshold', 100)
    s.setdefault('cycles', [])
    s.setdefault('settled_batches', [])
    return s


def save_state(s):
    with open(STATE, 'w', encoding='utf8') as fh:
        json.dump(s, fh, ensure_ascii=False, indent=2)


def load_ledgers():
    """Batch ledgers, plus sweep records (`sweep-*.json`) that report findings
    made across files already audited. A sweep scans no new file, so it carries
    scanned 0 - it only adds the wrong answers it uncovered."""
    out = []
    for name in sorted(os.listdir(HERE)):
        if not (name.endswith('.json') and (name.startswith('ledger-') or name.startswith('sweep-'))):
            continue
        with open(os.path.join(HERE, name), encoding='utf8') as fh:
            d = json.load(fh)
        s = d.get('summary', {})
        out.append({
            'batch': d.get('batch'),
            'file': d.get('file', name),
            'scanned': s.get('scanned', d.get('questions', 0)),
            'factual': s.get('factual_wrong', 0),
            'structural': s.get('structural_fixes', 0),
            'explanations': s.get('explanation_rewrites', 0),
            'edited': s.get('total_corrections', 0),
            'already': s.get('already_correct', 0),
            'removed': s.get('removed', 0),
            # Only a wrong answer moves the counter. Structural repairs and
            # explanation rewrites are reported but never counted.
            'counted': s.get('factual_wrong', 0),
        })
    out.sort(key=lambda r: (r['batch'] is None, r['batch']))
    return out


def main():
    state = load_state()
    rows = load_ledgers()

    if '--mark-pushed' in sys.argv:
        open_batches = [r['batch'] for r in rows
                        if r['batch'] not in state['settled_batches']]
        counted = [r for r in rows if r['batch'] not in state['settled_batches']]
        if not counted:
            print('Nothing to settle - no new batches since the last push.')
            return 0
        import datetime
        state['cycles'].append({
            'pushed_at': datetime.date.today().isoformat(),
            'batches': open_batches,
            'corrections': sum(r['counted'] for r in counted),
        })
        state['settled_batches'] = sorted(set(state['settled_batches']) | set(open_batches))
        save_state(state)
        print(f"Push recorded: batches {open_batches}, "
              f"{state['cycles'][-1]['corrections']} corrections. Counter reset to 0.")
        return 0

    settled = set(state['settled_batches'])
    threshold = state['threshold']

    print('Batch history')
    print()
    print('| Batch | File | Scanned | Factual errors | Structural | Explanations | Edited |')
    print('|---|---|---|---|---|---|---|')
    for r in rows:
        name = os.path.basename(r['file'])
        print(f"| {r['batch']} | `{name}` | {r['scanned']} | **{r['factual']}** "
              f"| {r['structural']} | {r['explanations']} | {r['edited']} |")
    print()
    print('Only the Factual errors column moves the counter. Structural repairs (answer text')
    print('did not match the chosen option) and explanation rewrites are reported for the')
    print('record but do not count toward the push threshold.')
    print()

    total_scanned = sum(r['scanned'] for r in rows)
    total_factual = sum(r['factual'] for r in rows)
    total_struct = sum(r['structural'] for r in rows)
    total_expl = sum(r['explanations'] for r in rows)
    total_removed = sum(r['removed'] for r in rows)
    since = [r for r in rows if r['batch'] not in settled]
    pending = sum(r['counted'] for r in since)

    print(f'All batches      : scanned {total_scanned}, removed {total_removed}')
    print(f'  factual errors fixed : {total_factual}')
    print(f'  structural fixes     : {total_struct}')
    print(f'  explanations improved: {total_expl} (quality only, does not count)')
    print(f'Settled by push  : {sorted(settled) if settled else "none"}')
    print(f'SINCE LAST PUSH  : {pending} / {threshold}   (wrong answers only)')
    print()

    if pending >= threshold:
        print('>>> PUSH TIME. The owner should push now.')
        print('>>> After pushing, run: python3 audit/progress.py --mark-pushed')
    else:
        print(f'>>> {threshold - pending} more wrong answers needed before the next push.')
        print('>>> Explanation and structural work does not count; keep auditing.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
