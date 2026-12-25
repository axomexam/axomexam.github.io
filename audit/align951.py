#!/usr/bin/env python3
"""Batch 951: print the rows whose explanation does not name the keyed meaning."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import fix951

P = fix951.P


def main():
    facts = importlib.util.spec_from_file_location('f', 'audit/facts951.py')
    m = importlib.util.module_from_spec(facts)
    facts.loader.exec_module(m)
    qs = json.load(open(P, encoding='utf8'))
    bad = []
    for i in sorted(m.ROWS):
        en, asm, _ = fix951.compose(i, qs[i], m.ROWS[i], m)
        key_en = qs[i]['options'][qs[i]['correct']]['en'].lower()
        if key_en not in en.lower():
            bad.append(i)
    print('misaligned rows:', len(bad))
    print(bad)


if __name__ == '__main__':
    main()
