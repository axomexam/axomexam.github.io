#!/usr/bin/env python3
"""Running tally of defect counts across every closed batch ledger."""
import glob
import json
from collections import Counter

def main():
    kinds = Counter()
    rows = []
    for path in sorted(glob.glob('audit/ledger-*.json')):
        led = json.load(open(path, encoding='utf8'))
        batch = led.get('batch')
        c = Counter()
        for item in led.get('defects', []):
            c[item.get('type', 'unknown')] += int(item.get('rows') or 1)
        rows.append((batch, (led.get('summary') or {}).get('questions') or led.get('questions') or '-', dict(c)))
        kinds.update(c)
    print(f"{'batch':>6} {'q':>5}  defects")
    for batch, q, c in rows:
        print(f"{str(batch):>6} {str(q):>5}  " + ', '.join(f'{k}={v}' for k, v in sorted(c.items())))
    print('\ntotals:')
    for k, v in sorted(kinds.items()):
        print(f'  {k:22s} {v}')

if __name__ == '__main__':
    main()
