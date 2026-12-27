#!/usr/bin/env python3
"""Per-batch listed report: wrong answers, explanation rewrites, structural fixes.

Reads every ledger and sorts each defect into one of three columns, counting rows
rather than defect groups. A ledger defect carries `rows`; older ledgers without it
count as one row.

    python3 audit/batch_summary.py            # write audit/batch-summary.md and print it
"""
import glob
import json

WRONG = {'wrong_key', 'wrong_answer_type', 'wrong_figure', 'wrong_gloss', 'ambiguous_key',
         'second_valid_option', 'imprecise_claim', 'factual', 'factual_error'}
UNSOURCED = {'unsourced_claim', 'unsourced', 'over_claim', 'no_source_found'}
EXPL = {'explanation_stub'}  # tautology is an option-level defect, counted as structural


def bucket(kind):
    if kind in WRONG:
        return 'wrong'
    if kind in UNSOURCED:
        return 'unsourced'
    if kind in EXPL:
        return 'expl'
    return 'structural'


def rows_of(defect):
    rows = defect.get('rows')
    if isinstance(rows, list):
        return len(rows) or 1
    try:
        return int(rows or 1)
    except (TypeError, ValueError):
        # some ledgers say "whole file" when the defect is the file itself
        return 1


def collect():
    batches = []
    for path in glob.glob('audit/ledger-*.json'):
        led = json.load(open(path, encoding='utf8'))
        batch = led.get('batch')
        if not isinstance(batch, int) or batch < 840:
            continue
        summary = led.get('summary') or {}
        totals = {'wrong': 0, 'unsourced': 0, 'expl': 0, 'structural': 0}
        detail = []
        for defect in led.get('defects') or []:
            kind = defect.get('type', 'unknown')
            n = rows_of(defect)
            totals[bucket(kind)] += n
            detail.append((kind, str(defect.get('q')), n, str(defect.get('was'))[:150],
                           str(defect.get('now'))[:150]))
        # ledgers that predate the defects list keep their wrong keys as [q, was, now] triples
        for entry in led.get('wrong_keys') or []:
            if isinstance(entry, list) and len(entry) == 3:
                detail.append(('wrong_key', str(entry[0]), 1, str(entry[1]), str(entry[2])))
                totals['wrong'] += 1
        if not led.get('defects'):
            # summary-only ledgers: take the counts the batch recorded at the time
            totals['wrong'] = max(totals['wrong'], summary.get('wrong_key', 0))
            totals['unsourced'] = summary.get('unsourced_claim', 0)
            totals['structural'] = summary.get('structural', 0) + summary.get('duplicate_fact', 0)
            for kind, key in (('duplicate_fact', 'duplicate_fact'), ('structural', 'structural'),
                              ('unsourced_claim', 'unsourced_claim')):
                if summary.get(key):
                    detail.append((kind, 'whole file', summary[key], 'recorded in the batch summary',
                                   'repaired in place, no question removed'))
        if totals['expl'] == 0 and summary.get('explanations_rebuilt'):
            totals['expl'] = summary['explanations_rebuilt']
        if totals['expl'] == 0 and summary.get('explanation_rewrites'):
            totals['expl'] = summary['explanation_rewrites']
        batches.append({
            'batch': batch,
            'topic': led.get('file', '').split('/')[-2],
            'questions': summary.get('scanned') or summary.get('questions') or 0,
            'confirmed': summary.get('confirmed_on_article'),
            'totals': totals,
            'detail': sorted(detail, key=lambda d: -d[2]),
        })
    return sorted(batches, key=lambda b: b['batch'])


def main():
    batches = collect()
    out = ['# Batch report: wrong answers, explanation rewrites, structural fixes', '',
           'Rows, not defect groups. `wrong` = key factually wrong, wrong answer type, wrong figure or',
           'gloss, two correct options, imprecise claim. `unsourced` = claim with no supporting source,',
           'over-claim, or no source found. `expl` = explanation stub or tautology rebuilt.',
           '`structural` = duplicate fact, answer in stem, negative stem, position skew, untranslated or',
           'duplicate option, language and layout defects.', '',
           '| batch | topic | questions | wrong answers | unsourced | explanations rewritten | structural fixes |',
           '|---|---|---|---|---|---|---|']
    tot = {'wrong': 0, 'unsourced': 0, 'expl': 0, 'structural': 0}
    for b in batches:
        t = b['totals']
        for k in tot:
            tot[k] += t[k]
        out.append(f"| {b['batch']} | {b['topic']} | {b['questions']} | {t['wrong']} | {t['unsourced']} | "
                   f"{t['expl']} | {t['structural']} |")
    out.append(f"| **total** | **{len(batches)} batches** | **{sum(b['questions'] for b in batches)}** | "
               f"**{tot['wrong']}** | **{tot['unsourced']}** | **{tot['expl']}** | **{tot['structural']}** |")
    out.append('')
    for b in batches:
        out.append(f"## Batch {b['batch']} — {b['topic']} ({b['questions']} q)")
        if b['confirmed'] is not None:
            out.append(f"Source check: {b['confirmed']} of {b['questions']} confirmed on an article.")
        out.append('')
        out.append('| # | type | rows | what was wrong | what it is now |')
        out.append('|---|---|---|---|---|')
        for i, (kind, q, n, was, now) in enumerate(b['detail'], 1):
            out.append(f"| {i} | {kind} | {n} | {was.replace('|', '/')} | {now.replace('|', '/')} |")
        out.append('')
    text = '\n'.join(out)
    open('audit/batch-summary.md', 'w', encoding='utf8').write(text + '\n')
    print(text)


if __name__ == '__main__':
    main()
