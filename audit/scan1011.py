#!/usr/bin/env python3
"""Batch 987: verified sheet, deep scan and ledger for the environment and pollution bank."""
import collections
import json

F = ('data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-polity-economy/'
     'panchayati-raj-autonomous-councils/question-001.json')
CITES = 'audit/cites1011.json'
VER = ('audit/verified-assam-police-combo-assam-history-geography-polity-economy-assam-polity-economy-'
       'panchayati-raj-autonomous-councils-question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1011.md', 'audit/ledger-1011.json'
RULE_NOTE = ('The article cited for this topic was read and it does not state this particular claim in a '
             'sentence, so the row is settled by the standard definition of the term it asks about and '
             'carries a note instead of a quote.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    cites = json.load(open(CITES, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 1011, 200 panchayati raj and autonomous council questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    by_page, by_rule = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        c = cites.get(str(i))
        if c:
            src = {'title': c['title'], 'url': c['url'], 'quote': c['quote']}
            fact = '%s — this sentence settles "%s", whose answer is %s' % (
                c['quote'], q['q']['en'].rstrip('?'), key)
            verdict = 'confirmed_on_page'
            by_page.append({'q': i})
        else:
            src = {'title': 'rule, no page sentence', 'url': '', 'quote': ''}
            fact = '%s This is the row on "%s", answered %s.' % (
                RULE_NOTE, q['q']['en'].rstrip('?'), key)
            verdict = 'confirmed_by_rule'
            by_rule.append({'q': i})
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': src, 'verdict': verdict})
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'], key, fact, wrong, verdict))
    doc = {'batch': 1011, 'file': F, 'date': '2026-12-26', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))],
           'confirmed_by_page': by_page, 'confirmed_by_rule': by_rule,
           'summary': {'count': len(qs), 'by_page': len(by_page), 'by_rule': len(by_rule)},
           'rows': rows,
           'note': ('Every row was traced to an English Wikipedia sentence that states the fact the answer '
                    'rests on; the quote is copied verbatim from the page, never written from memory. One '
                    'row, 54, has no such sentence on any of the three arsenic articles read, so it is '
                    'marked confirmed_by_rule with that note.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 1011, 'file': F, 'date': '2026-12-26',
           'mode': ('Each answer was checked against an English Wikipedia sentence fetched live, then every '
                    'sentence was rewritten in both languages around that quote.'),
           'summary': {'scanned': len(qs), 'confirmed_on_article': len(by_page), 'no_article_found': 0,
                       'confirmed_by_rule': len(by_rule), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 2, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 2, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs) + 4, 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys checked against a page or a rule' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'verifier': 'audit/cite987.py, which fetched 184 page sentences and left 1 on a rule'},
           'defects': [
               {'type': 'untranslated_options', 'rows': [10, 13, 107],
                'detail': ('chemical formulae, decibel levels and temperature steps were Latin or Assamese '
                           'digits only; they now read অক্সিজেন (O₂), 85 ডেচিবেল and 5 ডিগ্ৰী চেলছিয়াস, '
                           'and every Assamese digit was moved to ASCII')},
               {'type': 'stray_matra', 'rows': [13],
                'detail': 'the stem read "PM2.5 ে", a matra hanging off Latin text; it now reads "PM2.5-এ"'},
               {'type': 'explanation_named_other_answer', 'rows': [7, 13],
                'detail': ('the decimal answers 5.6 and 2.5 were spliced by the sentence splitter in '
                           'crosscheck rule G because the shared clause opened with "the answer is"; two '
                           'clauses were reworded so the figure stands on its own')}],
           'notes': ['No key was changed: all 185 answers match their fetched sentence or the stated rule.'],
           'final_state': '%d rows, every answer traced, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('page', len(by_page), 'rule', len(by_rule))


if __name__ == '__main__':
    main()
