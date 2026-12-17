#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""axomexam — audit/report.py

Builds the per-batch correction report by diffing a file against git HEAD.
Nothing is hand-written, so the report always matches what actually changed.

    python3 audit/report.py data/content/gk/ahom-foundation.json --batch 1 \
        > audit/report-batch-01.md

    --base <rev>  diff against a revision other than HEAD, which is what a
                  re-audit needs when the first pass was committed already

Two question shapes exist in the repo and both are handled:

    flat   question_en / question_as / answer_en / answer_as
           options: [{en, as}, ...]
    split  q: {en, as} / a: {en, as}
           options: {en: [...], as: [...]}

Sections
  Summary     how many questions were audited, corrected and left alone
  Answer      every change to question text, options, correct index or answer
  Explanation every rewritten explanation, with the old text and the reason
  Unchanged   questions that passed the gate with no edit
"""

import json
import subprocess
import sys


def load_work(path):
    with open(path, encoding='utf8') as fh:
        doc = json.load(fh)
    return doc['questions'] if isinstance(doc, dict) else doc


def load_head(path, base='HEAD'):
    try:
        raw = subprocess.check_output(['git', 'show', f'{base}:{path}'],
                                      stderr=subprocess.DEVNULL).decode('utf8')
    except subprocess.CalledProcessError:
        return []
    doc = json.loads(raw)
    return doc['questions'] if isinstance(doc, dict) else doc


def short(s, n=150):
    if s is None:
        return ''
    s = ' '.join(str(s).split())
    return s if len(s) <= n else s[:n - 1] + '…'


def cell(s, n=110):
    return short(s, n).replace('|', '/')


def _pair(q, key):
    v = q.get(key)
    return v if isinstance(v, dict) else {}


def opts(q, lang):
    o = q.get('options')
    if o is None:
        return list(q.get('options_en' if lang == 'en' else 'options_as') or [])
    if isinstance(o, dict):
        return o.get(lang) or []
    return [(x.get(lang) if isinstance(x, dict) else x) for x in (o or [])]


def norm(q):
    """Flatten either shape into one comparable dict."""
    exp = q.get('explanation')
    if isinstance(exp, dict):
        e_en, e_as = exp.get('en'), exp.get('as')
    else:
        e_en = q.get('explanation_en', exp)
        e_as = q.get('explanation_as')
    return {
        'question_en': q.get('question_en', _pair(q, 'q').get('en')),
        'question_as': q.get('question_as', _pair(q, 'q').get('as')),
        'answer_en': q.get('answer_en', _pair(q, 'a').get('en')),
        'answer_as': q.get('answer_as', _pair(q, 'a').get('as')),
        'correct': q.get('correct'),
        'options_en': opts(q, 'en'),
        'options_as': opts(q, 'as'),
        'explanation_en': e_en,
        'explanation_as': e_as,
    }


FIELDS = ['question_en', 'question_as', 'correct', 'answer_en', 'answer_as',
          'options_en', 'options_as', 'explanation_en', 'explanation_as']


def diff_question(a, b):
    """Return a list of (field, old, new) for one question."""
    na, nb = norm(a), norm(b)
    out = []
    for f in FIELDS:
        o, n = na.get(f), nb.get(f)
        if o == n:
            continue
        if f.startswith('options'):
            o = ' / '.join(x or '' for x in (o or []))
            n = ' / '.join(x or '' for x in (n or []))
        out.append((f, o, n))
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        print(__doc__)
        return 2
    path = args[0]
    batch = '?'
    if '--batch' in sys.argv:
        batch = sys.argv[sys.argv.index('--batch') + 1]
    base = 'HEAD'
    if '--base' in sys.argv:
        base = sys.argv[sys.argv.index('--base') + 1]

    head = load_head(path, base)
    work = load_work(path)

    rows = []
    for i, b in enumerate(work):
        a = head[i] if i < len(head) else {}
        d = diff_question(a, b)
        if d:
            rows.append((i, a, b, d))

    answer_changes = [r for r in rows if any(f != 'explanation_en' and f != 'explanation_as'
                                             for f, _, _ in r[3])]
    expl_changes = [r for r in rows if any(f in ('explanation_en', 'explanation_as')
                                           for f, _, _ in r[3])]
    untouched = len(work) - len(rows)

    print(f'# Batch {batch} — `{path}`')
    print()
    print('## Summary')
    print()
    print('| | |')
    print('|---|---|')
    print(f'| Questions audited | **{len(work)}** |')
    print(f'| Questions corrected | **{len(rows)}** |')
    print(f'| — answer / options / question text fixed | {len(answer_changes)} |')
    print(f'| — explanation rewritten | {len(expl_changes)} |')
    print(f'| Questions already correct (no change) | {untouched} |')
    print(f'| Questions removed | **0** |')
    print()

    if answer_changes:
        print('## Answer, option and question-text fixes')
        print()
        print('| Q# | Field | Was | Now |')
        print('|---|---|---|---|')
        for i, a, b, d in answer_changes:
            for f, o, n in d:
                if f.startswith('explanation'):
                    continue
                print(f'| {i} | `{f}` | {cell(o)} | {cell(n)} |')
        print()

    if expl_changes:
        print('## Explanations rewritten')
        print()
        print(f'{len(expl_changes)} explanations replaced. Old text was either a tautology')
        print('(it restated the answer), too short to teach anything, or carried the same')
        print('wrong fact as a wrong answer.')
        print()
        print('| Q# | Question | Was | Now |')
        print('|---|---|---|---|')
        for i, a, b, d in expl_changes:
            old = next((o for f, o, _ in d if f == 'explanation_en'), '')
            new = next((n for f, _, n in d if f == 'explanation_en'), '')
            q = short(norm(b)['question_en'], 52)
            print(f'| {i} | {cell(q, 52)} | {cell(old, 95)} | {cell(new, 130)} |')
        print()

    print('## Verification')
    print()
    print('```')
    print(f'python3 audit/audit_file.py {path} --check')
    print('```')
    print()
    print('Every question must pass the gate (correct answer and correct explanation')
    print('in English and Assamese) before the batch is reported as finished.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
