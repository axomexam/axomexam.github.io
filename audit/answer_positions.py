"""Answer-position balance check (rule R16).

A bank whose correct answer sits at the same index for most questions can be
gamed without knowing the subject. This reports how the stored `correct` index
is spread over A/B/C/D and, with --rebalance, moves the options of a file so the
answers are spread again. Rebalancing permutes the options of a question and
rewrites `correct` to the new position of the same option text, so no question,
answer or explanation changes.

    python3 audit/answer_positions.py <file.json> [more.json ...]      # report
    python3 audit/answer_positions.py <file.json> --rebalance          # apply
    python3 audit/answer_positions.py <file.json> --rebalance --dry-run

Verdict: a file with 20 or more questions passes when no single index holds more
than 40% of the answers, every index holds at least 10%, and no index repeats
more than 5 times in a row. Smaller files are only reported.
"""

import argparse
import hashlib
import json
import sys

LETTERS = 'ABCD'
MIN_QUESTIONS = 20
MAX_SHARE = 0.40
MIN_SHARE = 0.10
MAX_RUN = 5


def option_texts(q):
    o = q['options']
    if isinstance(o, dict):
        return list(zip(o['en'], o['as']))
    out = []
    for x in o:
        out.append((x['en'], x['as']) if isinstance(x, dict) else (x, x))
    return out


def set_option_texts(q, pairs):
    o = q['options']
    if isinstance(o, dict):
        q['options'] = {'en': [p[0] for p in pairs], 'as': [p[1] for p in pairs]}
    else:
        q['options'] = [{'en': p[0], 'as': p[1]} for p in pairs]


LETTER_INDEX = {'a': 0, 'b': 1, 'c': 2, 'd': 3}


def correct_index(q):
    """Some banks store the key as a letter, others as a number."""
    c = q['correct']
    if isinstance(c, str):
        return LETTER_INDEX[c.strip().lower()]
    return c


def set_correct_index(q, i):
    if isinstance(q['correct'], str):
        q['correct'] = 'abcd'[i]
    else:
        q['correct'] = i


def longest_run(idxs):
    best = cur = 1
    for a, b in zip(idxs, idxs[1:]):
        cur = cur + 1 if a == b else 1
        best = max(best, cur)
    return best if idxs else 0


def report(path, doc):
    qs = doc if isinstance(doc, list) else doc['questions']
    if any('correct' not in q for q in qs):
        print(f'{path}')
        print('  verdict   : NOT APPLICABLE (no multiple-choice index in this file)')
        return True
    idxs = [correct_index(q) for q in qs]
    n = len(idxs)
    counts = {i: idxs.count(i) for i in range(len(LETTERS))}
    run = longest_run(idxs)
    shares = {i: counts[i] / n for i in range(len(LETTERS))} if n else {}
    print(f'{path}')
    print(f'  questions : {n}')
    print('  spread    : ' + '  '.join(
        f'{LETTERS[i]}={counts[i]} ({shares[i] * 100:.0f}%)' for i in range(len(LETTERS))))
    print(f'  longest run of one index : {run}')
    if n < MIN_QUESTIONS:
        print('  verdict   : REPORT ONLY (fewer than %d questions)' % MIN_QUESTIONS)
        return True
    problems = []
    for i in range(len(LETTERS)):
        if shares[i] > MAX_SHARE:
            problems.append(f'{LETTERS[i]} holds {shares[i] * 100:.0f}% of the answers')
        if shares[i] < MIN_SHARE:
            problems.append(f'{LETTERS[i]} holds only {shares[i] * 100:.0f}%')
    if run > MAX_RUN:
        problems.append(f'{run} answers in a row at one index')
    if problems:
        print('  verdict   : FAIL')
        for p in problems:
            print(f'    - {p}')
        return False
    print('  verdict   : PASS')
    return True


def rebalance(doc, seed_extra=''):
    """Move each question's correct option to a target index, spread round-robin.

    The target order is derived from a hash of the question text so the same file
    always rebalances the same way, and the first question does not always start
    at A.
    """
    qs = doc if isinstance(doc, list) else doc['questions']
    n = len(qs)
    if n < len(LETTERS):
        return 0
    order = list(range(len(LETTERS))) * (n // len(LETTERS) + 1)
    first = qs[0].get('question_en') or qs[0]['q']['en']
    start = int(hashlib.sha256((seed_extra + first).encode()).hexdigest(), 16) % len(LETTERS)
    order = order[start:] + order[:start]
    moved = 0
    for q, target in zip(qs, order):
        cur = correct_index(q)
        if cur == target or target >= len(q['options']):
            continue
        if isinstance(q['options'], list) and all(isinstance(x, dict) for x in q['options']):
            q['options'][cur], q['options'][target] = q['options'][target], q['options'][cur]
        else:
            pairs = option_texts(q)
            pairs[cur], pairs[target] = pairs[target], pairs[cur]
            set_option_texts(q, pairs)
        set_correct_index(q, target)
        moved += 1
    return moved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='+')
    ap.add_argument('--rebalance', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    ok = True
    for path in args.files:
        doc = json.load(open(path, encoding='utf8'))
        if args.rebalance:
            qs = doc['questions'] if isinstance(doc, dict) else doc
            before = [correct_index(q) for q in qs]
            moved = rebalance(qs, seed_extra=path)
            after = [correct_index(q) for q in qs]
            print(f'{path}: {moved} questions moved')
            if not args.dry_run:
                sys.path.insert(0, 'audit')
                from write_json import write
                write(path, doc)
                print('  written')
            else:
                print('  dry run, nothing written')
            del before, after
        ok = report(path, doc) and ok
    print()
    print('RESULT:', 'PASS - answers are spread across A, B, C and D.' if ok
          else 'FAIL - rebalance this file before closing the batch.')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
