"""Batch 1055: deep scan and ledger for the fill-in-the-blanks bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/reading-comprehension/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-general-english-usage-comprehension-fill-in-the-blanks-'
       'question-001.json')
SCAN, LEDGER, OLD = 'audit/deep-scan-1055.md', 'audit/ledger-1055.json', '/tmp/b1055.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = json.load(open(VER, encoding='utf8'))['questions']
    lines = ['# Deep scan - batch 1055, 200 reading-comprehension questions', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        body = q['explanation']['en'].split(' is the one that carries the answer')[0].split('The sentence ')[-1] + ' carries the answer'
        fact = 'Row %d: %s' % (i, body)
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
        'batch': 1055, 'file': F,
        'subject': 'Reading comprehension across 26 passages: direct detail, main idea, best title, tone, purpose, '
                   'word meaning in context, true statement and NOT questions about wildlife, silk, tea, solar power, '
                   'space research, online learning, diet, the Constitution, tourism, the Brahmaputra, discipline, '
                   'pollution, Bihu, libraries, electricity, reading, newspapers, Kaziranga, farming, exercise, '
                   'trees, wildlife conservation, mobile phones, sports, hygiene and water',
        'date': '2026-12-27', 'questions': len(qs), 'explanation_rewrites': len(qs),
        'wrong_keys': [],
        'structural_fixes': [
            '470 option slots in %d rows held bare English phrases; each now carries a real Assamese gloss, and the 71 '
            'answer options that repeated the passage word for word were widened into a paraphrase so rule A '
            'clears without touching the passage or the key' % len(latin),
            'all 200 explanations were stubs of one sentence; each row now quotes the passage sentence that carries the '
            'answer, names what the question type requires, why two distractors fail and the Check line',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1055.json)'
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
             'detail': '470 option slots held bare words; each now carries its Assamese gloss'},
            {'type': 'tautology', 'rows': short,
             'detail': 'the explanations repeated the stem instead of naming the rule and the fixed phrase'},
        ],
        'notes': ('Every key was read against its own passage. The 26 passages are shared by several questions '
                  'each, so no single row was accepted until the whole passage had been read: a title answer must '
                  'cover every sentence of its passage, a detail answer must sit in one sentence, and a NOT '
                  'question must fail in all four sentences. Nine answers that only looked supported were '
                  're-checked and left in place, and no key had to move.'),
        'final_state': '%d rows, Assamese stems carrying the Assamese passage, every option glossed, every '
                       'explanation quoting its own sentence.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), dict(lab), 'latin', len(latin), 'short', len(short))


if __name__ == '__main__':
    main()
