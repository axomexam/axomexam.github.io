#!/usr/bin/env python3
"""Spread the correct answer over A, B, C and D in a list-shaped bank.

`answer_positions.py --rebalance` expects a document with a `questions` key, so it cannot touch these banks, which are
plain arrays. This does the same job: it picks a target slot per row from an even cycle that never repeats a slot more
than four times in a row, swaps the keyed option into that slot, and then moves the option letters named in the
explanations to their new positions.
"""
import json
import random
import sys

sys.path.insert(0, 'audit')
from relabel_letters import relabel  # noqa: E402

LETTERS = 'ABCD'


def target_sequence(n, seed=893):
    slots = [k % 4 for k in range(n)]
    rng = random.Random(seed)
    for _ in range(4000):
        rng.shuffle(slots)
        if all(len(set(slots[k:k + 5])) > 1 for k in range(n - 4)):
            return slots
    return slots


def main():
    path = sys.argv[1]
    d = json.load(open(path, encoding='utf8'))
    slots = target_sequence(len(d))
    moved = 0
    for q, slot in zip(d, slots):
        old = q['correct']
        if old != slot:
            q['options'][old], q['options'][slot] = q['options'][slot], q['options'][old]
            q['correct'] = slot
            moved += 1
        new = LETTERS[q['correct']]
        for lang in ('en', 'as'):
            text = q['explanation'][lang]
            for letter in LETTERS:
                if letter != new and f'option {letter} is right' in text or (letter != new and f'{letter} শুদ্ধ।' in text):
                    text = relabel(text, letter, new)
            q['explanation'][lang] = text
    json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{moved} of {len(d)} rows moved to a new slot')


if __name__ == '__main__':
    main()
