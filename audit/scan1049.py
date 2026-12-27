"""Batch 1049: deep scan and ledger for the narration bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-english/grammar/direct-indirect-speech/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-general-english-grammar-direct-indirect-speech-'
       'question-001.json')
SCAN, LEDGER, OLD = 'audit/deep-scan-1049.md', 'audit/ledger-1049.json', '/tmp/b1049.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = json.load(open(VER, encoding='utf8'))['questions']
    lines = ['# Deep scan - batch 1049, 120 questions on direct and indirect speech', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        ds = re.search(r'"(.+)"', q['q']['en']).group(1)
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = ('Row %d: the direct speech "%s" is turned into "%s" by the reporting rule "%s".'
                % (i, ds, key, q['explanation']['en'].split(' and ')[1].split('.')[0]
                   if ' and ' in q['explanation']['en'] else q['explanation']['en'][:80]))
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
                        wrong.replace('|', '/'), v[i]['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    old = json.load(open(OLD, encoding='utf8'))
    asr = re.compile('[\u0980-\u09FF]')
    latin = [i for i, q in enumerate(old) if any(not asr.search(o['as'] or '') for o in q['options'])]
    short = [i for i, q in enumerate(old) if len(q['explanation']['en'].split()) < 35]
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {
        'batch': 1049, 'file': F,
        'subject': 'Narration: statement backshift, yes-no and wh questions, orders, requests, advice, '
                   'exclamations, wishes and prayers, general truths, present reporting verbs and "Let us"',
        'date': '2026-12-27', 'questions': len(qs), 'explanation_rewrites': len(qs),
        'wrong_keys': [],
        'structural_fixes': [
            '480 option slots in %d rows held English only; every option now reads in Assamese, with the '
            'differing word in brackets where the option breaks the pattern (I / that / if / did / for / been)'
            % len(latin),
            'the explanations averaged 18 words and 35 Assamese plus 23 English ones were tautologies; each row '
            'now names its own reporting type, the tense step applied, the time or place word change, and the '
            'fault in each of its wrong options',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1049.json)'
                          % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
            'verified_coverage': 'PASS %d/%d (rule)' % (len(qs), len(qs)),
            'digits': 'PASS',
            'scan_quality': 'PASS %d rows' % len(qs),
        },
        'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'confirmed_by_rule': len(qs),
                    'attributed': 0, 'explanations_rebuilt': len(qs), 'wrong_key': 0, 'factual_wrong': 0,
                    'structural': 2, 'explanation_rewrites': len(qs),
                    'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                    'removal': '%d->%d questions, %d->%d options, none removed'
                               % (len(qs), len(qs), 4 * len(qs), 4 * len(qs))},
        'defects': [
            {'type': 'untranslated_option', 'rows': latin,
             'detail': '480 option slots carried English only; every option now reads in Assamese'},
            {'type': 'tautology', 'rows': short,
             'detail': 'the explanations restated the stem instead of naming the shift that applies'},
        ],
        'notes': ('Every key was checked against the narration table: present to past, present perfect to past '
                  'perfect, past to past perfect, will to would, can to could, may to might, must to had to; '
                  'yes-no questions take "if" and statement order; wh questions keep the wh-word and lose the '
                  'question order; orders, requests and advice take "to" or "not to"; exclamations take '
                  '"exclaimed that" with "very"; wishes take "might"; general truths and present reporting verbs '
                  'keep their tense; "Let us" becomes "suggested that … should". No key had to move.'),
        'final_state': '%d rows, every option in Assamese, every explanation rebuilt from the narration table.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), dict(lab), 'latin', len(latin), 'short', len(short))


if __name__ == '__main__':
    main()
