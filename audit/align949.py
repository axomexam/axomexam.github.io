#!/usr/bin/env python3
"""Batch 949: print the rows whose explanation does not name the keyed answer.

The test mirrors audit_file.py: the correct option's text must appear in the
explanation of the same language. It runs on the composed text, before the
data file is written, so a row can be fixed in the fact module.
"""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import fix949

P = fix949.P


def main():
    facts = importlib.util.spec_from_file_location('f', 'audit/facts949.py')
    m = importlib.util.module_from_spec(facts)
    facts.loader.exec_module(m)
    qs = json.load(open(P, encoding='utf8'))
    bad = []
    for i in sorted(m.ROWS):
        en, asm, _ = fix949.compose(i, qs[i], m.ROWS[i], m)
        key_en = qs[i]['options'][qs[i]['correct']]['en'].lower()
        if key_en not in en.lower():
            bad.append(i)
    print('misaligned rows:', len(bad))
    print(bad)


if __name__ == '__main__':
    main()
