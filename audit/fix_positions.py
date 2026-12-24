#!/usr/bin/env python3
"""Site-wide repair of answer position leaks.

The most damaging defect on the site is not a wrong key but a key that always sits on the same letter: a candidate
who ticks that letter scores near full marks without reading the question. This tool finds every bank where one
letter holds half or more of the keys, moves the correct option of each row to a balanced slot, and leaves the
option text untouched.

    python3 audit/fix_positions.py --dry-run     # report only
    python3 audit/fix_positions.py               # rewrite the skewed banks

The correct option object is moved as it is, so the answer text cannot change. Before writing, the tool checks
that the keyed text of every row is identical to what it was before the shuffle.
"""
import collections
import glob
import json
import random
import re
import sys

THRESHOLD = 0.50
OUT = 'audit/sweep-positions.json'
MIN_ROWS = 10
SKIP_PATTERNS = ('option a', 'option b', 'option c', 'option d', '(a)', '(b)', '(c)', '(d)')


LETTER_REF = re.compile(r'option\s*[abcd]\b|\(\s*[abcd]\s*\)', re.I)


def option_text(o):
    return o.get('en') or o.get('fig') or ''


def key_text(q):
    return option_text(q['options'][q['correct']])


def names_a_letter(q):
    ex = q.get('explanation') or {}
    return bool(LETTER_REF.search(ex.get('en', '') + ' ' + ex.get('as', '')))


def relabel(text, mapping):
    """Rewrite option letters in an explanation so they still point at the same option after a shuffle."""
    def opt(m):
        return m.group(1) + mapping[m.group(2).lower()]
    text = re.sub(r'(?i)(option\s*)([abcd])\b', opt, text)
    text = re.sub(r'(?i)\(\s*([abcd])\s*\)', lambda m: '(' + mapping[m.group(1).lower()] + ')', text)
    return text


def risky(q):
    return any(p in o.get('en', '').lower() for o in q['options'] for p in SKIP_PATTERNS)


def scan():
    out = []
    for path in sorted(glob.glob('data/**/*.json', recursive=True)):
        try:
            d = json.load(open(path, encoding='utf8'))
        except Exception:
            continue
        if not isinstance(d, list) or len(d) < MIN_ROWS:
            continue
        if not all(isinstance(q, dict) and isinstance(q.get('correct'), int) for q in d):
            continue
        c = collections.Counter('ABCD'[q['correct']] for q in d)
        letter, k = c.most_common(1)[0]
        if k / len(d) >= THRESHOLD:
            out.append((path, d, c, letter, k))
    return out


def spread(d, rng):
    """A balanced slot sequence: rows are grouped by option count, and each group cycles over its own letters."""
    slots = [0] * len(d)
    groups = collections.defaultdict(list)
    for i, q in enumerate(d):
        groups[len(q['options'])].append(i)
    for count, idx in groups.items():
        seq = [i % count for i in range(len(idx))]
        rng.shuffle(seq)
        for i, slot in zip(idx, seq):
            slots[i] = slot
    return slots


def main():
    global THRESHOLD, OUT
    dry = '--dry-run' in sys.argv
    for arg in sys.argv[1:]:
        if arg.startswith('--threshold='):
            THRESHOLD = float(arg.split('=', 1)[1])
        if arg.startswith('--out='):
            OUT = arg.split('=', 1)[1]
    found = scan()
    print(f'{len(found)} banks put half or more of their keys on one letter')
    total = 0
    report = []
    for path, d, before, letter, k in found:
        rng = random.Random(hash(path) & 0xffff)
        slots = spread(d, rng)
        old_keys = [key_text(q) for q in d]
        skipped = 0
        for q, slot in zip(d, slots):
            slot = slot % len(q['options'])
            old_options = list(q['options'])
            right = q['options'][q['correct']]
            rest = [o for j, o in enumerate(q['options']) if j != q['correct']]
            rng.shuffle(rest)
            q['options'] = rest[:slot] + [right] + rest[slot:]
            q['correct'] = slot
            for i, o in enumerate(q['options']):
                if 'option' in o:
                    o['option'] = 'ABCD'[i]
            if names_a_letter(q):
                # mapping old slot -> new slot, recovered from where each option object landed
                mapping = {}
                for old_i, obj in enumerate(old_options):
                    mapping['abcd'[old_i]] = 'abcd'[q['options'].index(obj)]
                ex = q.get('explanation') or {}
                for lang in ('en', 'as'):
                    if ex.get(lang):
                        ex[lang] = relabel(ex[lang], mapping)
        if [key_text(q) for q in d] != old_keys:
            raise SystemExit(f'key text changed in {path}')
        after = collections.Counter('ABCD'[q['correct']] for q in d)
        total += len(d)
        report.append((path, len(d), dict(before), dict(after), skipped))
        if not dry:
            json.dump(d, open(path, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
        note = f' ({skipped} rows skipped: explanation names a letter)' if skipped else ''
        print(f'  {len(d):4d} rows  {dict(before)} -> {dict(after)}{note}  {path.split("data/exams/")[-1]}')
    print(f'{"would fix" if dry else "fixed"} {len(report)} banks, {total} rows at threshold {THRESHOLD}')
    if not dry:
        json.dump([{'file': p, 'rows': n, 'before': b, 'after': a, 'skipped': k}
                   for p, n, b, a, k in report],
                  open(OUT, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    return 0


if __name__ == '__main__':
    sys.exit(main())
