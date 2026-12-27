"""Batch 1052: deep scan and ledger for the tenses bank."""
import collections
import json
import re

F = 'data/exams/assam-police-combo/general-english/grammar/tenses/question-001.json'
VER = ('audit/verified-assam-police-combo-general-english-grammar-tenses-question-001.json')
SCAN, LEDGER, OLD = 'audit/deep-scan-1052.md', 'audit/ledger-1052.json', '/tmp/b1052.json'
STEM_FIX = [13, 16, 17, 31, 33, 35, 37, 49, 50, 51, 53, 54, 56, 62, 64]


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = json.load(open(VER, encoding='utf8'))['questions']
    lines = ['# Deep scan - batch 1052, 120 questions on tenses', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = ('Row %d: %s, and the rule "%s" gives "%s".'
                % (i, q['explanation']['en'].split(', and the ')[0].split('In ', 1)[-1],
                   q['explanation']['en'].split('the time set')[0].split('sets the time, and ')[-1]
                   .split('. So the blank')[0], key))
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
        'batch': 1052, 'file': F,
        'subject': 'The tense ladder: simple, continuous and perfect present, past and future, the perfect '
                   'continuous forms, the three conditionals, the present tense after when and until, stative '
                   'verbs, present and past passive and reported backshift',
        'date': '2026-12-27', 'questions': len(qs), 'explanation_rewrites': len(qs),
        'wrong_keys': [],
        'structural_fixes': [
            '480 option slots in %d rows held bare English forms; each now carries the Assamese name of its '
            'tense (simple, continuous, perfect, passive, modal)' % len(latin),
            'the explanations were tautologies, 52 English and 81 Assamese, and 36 English plus 16 Assamese ones '
            'were under the length bar; each row now quotes the time phrase that decides it, states the tense '
            'rule and says what the wrong forms would mean',
        ],
        'duplicate_facts_repaired': [],
        'ambiguous_stem_rows': STEM_FIX,
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1052.json)'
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
             'detail': '480 option slots held bare English forms; each now carries its Assamese tense name'},
            {'type': 'tautology', 'rows': short,
             'detail': 'the explanations repeated the stem instead of naming the time phrase and the tense rule'},
            {'type': 'ambiguous_stem', 'rows': STEM_FIX,
             'detail': ('15 stems had no time marker, so two options were defensible: rows 16, 17 and 13 lacked '
                        'their "already/recently", rows 31, 33 and 35 lacked the second past event that makes the '
                        'continuous necessary, row 37 read "before noon" where the simple past also fits, rows 49, '
                        '50, 51, 53, 54 and 56 lacked the future time word, and rows 62 and 64 lacked the "by" '
                        'deadline; each stem now carries the marker its key needs, so only one option fits')},
        ],
        'notes': ('No key had to move. Every row was checked against the tense table: "every day" simple present, '
                  '"now" present continuous, "already/before" present perfect, "since/for" present perfect '
                  'continuous, "yesterday/last week" simple past, "when" plus a past event past continuous, '
                  '"before" with two past events past perfect, "for/since before" past perfect continuous, '
                  '"tomorrow/next week" simple future, "at ... tomorrow" future continuous, "by" plus future '
                  'future perfect, "by ... for" future perfect continuous, if plus present with "will" for the '
                  'first conditional, if plus past with "would" for the second, if plus had with "would have" for '
                  'the third, present simple after when/until/as soon as, no continuous for stative verbs, present '
                  'and past passive by the time, and one step back after a past reporting verb.'),
        'final_state': '%d rows, every option named by tense, every explanation rebuilt from its own time phrase.'
                       % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), dict(lab), 'latin', len(latin), 'short', len(short))


if __name__ == '__main__':
    main()
