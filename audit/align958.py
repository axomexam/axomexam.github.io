#!/usr/bin/env python3
"""Batch 958: print the rows whose explanation does not name the keyed word."""
import json
import sys

sys.path.insert(0, 'audit')
import fix958


def main():
    qs = json.load(open(fix958.P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en'].lower()
        if key not in q['explanation']['en'].lower():
            bad.append(i)
        if not q['explanation']['as'].strip():
            bad.append(i)
    print('misaligned rows:', len(bad))
    print(bad)


if __name__ == '__main__':
    main()
