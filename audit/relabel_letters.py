#!/usr/bin/env python3
"""Move the option letters named in an explanation to the key's new position.

`answer_positions.py --rebalance` permutes the options and moves `correct`, but a sentence that ends "so option C is
right" then names the wrong option. This rewrites those mentions. Only the option-letter patterns are touched, so a
sentence that opens "A 2 x 2 square ..." keeps its article.
"""
import json
import re
import sys

LETTERS = 'ABCD'
EN = [r'option ([ABCD]) is right', r'only ([ABCD]) has that outline, so ([ABCD]) is the figure']
AS = [r'বিকল্প ([ABCD])', r'([ABCD]) শুদ্ধ।']


def relabel(text, old, new):
    if old == new:
        return text
    for pat in EN + AS:
        text = re.sub(pat, lambda m: m.group(0).replace(old, new), text)
    return text


def main():
    path = sys.argv[1]
    d = json.load(open(path, encoding='utf8'))
    moved = 0
    for i, q in enumerate(d):
        new = LETTERS[q['correct']]
        for lang in ('en', 'as'):
            text = q['explanation'][lang]
            found = set()
            for pat in EN + AS:
                for m in re.finditer(pat, text):
                    found.update(g for g in m.groups() if g)
            found.discard(new)
            for old in found:
                text = relabel(text, old, new)
                moved += 1
            q['explanation'][lang] = text
    json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'relabelled {moved} letter mentions in {path}')


if __name__ == '__main__':
    main()
