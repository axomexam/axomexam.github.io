#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""axomexam — audit/index_reports.py

Builds audit/CORRECTIONS.md: one row per audited batch, with the wrong-answer
count and the report that holds the per-question before and after.

    python3 audit/index_reports.py
"""
import glob
import json
import os

OUT = 'audit/CORRECTIONS.md'


def main():
    rows = []
    for path in glob.glob('audit/ledger-*.json'):
        with open(path, encoding='utf8') as fh:
            d = json.load(fh)
        s = d.get('summary') or {}
        rows.append({
            'batch': d.get('batch') or 0,
            'file': os.path.basename(d.get('file') or path[13:-5] + '.json'),
            'q': d.get('questions') or s.get('scanned') or 0,
            # Same field progress.py counts, so the two never disagree.
            'wrong': s.get('factual_wrong', 0) or 0,
            'struct': s.get('structural_fixes', 0) or 0,
            'expl': s.get('explanation_rewrites', 0) or 0,
            'qfix': s.get('question_level_fixes', 0) or 0,
            'note': (s.get('note') or '').strip(),
        })
    rows.sort(key=lambda r: r['batch'])

    tot = {k: sum(r[k] for r in rows) for k in ('q', 'wrong', 'struct', 'expl', 'qfix')}
    lines = [
        '# Corrections index',
        '',
        'One row per audited batch. The count in the wrong column is the number of',
        'answer keys that were factually wrong and had to be changed. The detail for',
        'every change, question by question with the old text and the new text, is in',
        '`audit/report-batch-NNN.md`.',
        '',
        f'| Batches | Files | Questions | Wrong answers | Structural | Explanations | Stems reworded |',
        f'|---|---|---|---|---|---|---|',
        f'| {len(rows)} | {len({r["file"] for r in rows})} | {tot["q"]} | {tot["wrong"]} | {tot["struct"]} | {tot["expl"]} | {tot["qfix"]} |',
        '',
        '| Batch | File | Q | Wrong | Structural | Explanations | Stems |',
        '|---|---|---|---|---|---|---|',
    ]
    for r in rows:
        lines.append(f'| {r["batch"]} | `{r["file"]}` | {r["q"]} | {r["wrong"]} | '
                     f'{r["struct"]} | {r["expl"]} | {r["qfix"]} |')

    lines += ['', '## What was wrong, batch by batch', '']
    for r in rows:
        if r['wrong'] or r['qfix']:
            lines.append(f'**Batch {r["batch"]} — `{r["file"]}`**')
            lines.append('')
            lines.append(r['note'] or '_no note recorded_')
            lines.append('')

    with open(OUT, 'w', encoding='utf8') as fh:
        fh.write('\n'.join(lines) + '\n')
    print(f'{OUT}: {len(rows)} batches, {tot["q"]} questions, {tot["wrong"]} wrong answers')


if __name__ == '__main__':
    main()
