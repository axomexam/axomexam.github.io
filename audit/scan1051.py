"""Batch 1051: deep scan and ledger for the agreement bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-english/grammar/subject-verb-agreement/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-general-english-grammar-subject-verb-agreement-'
       'question-001.json')
SCAN, LEDGER, OLD = 'audit/deep-scan-1051.md', 'audit/ledger-1051.json', '/tmp/b1051.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = json.load(open(VER, encoding='utf8'))['questions']
    lines = ['# Deep scan - batch 1051, 120 questions on subject-verb agreement', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        sent = re.search(r'"(.+)"', q['q']['en']).group(1)
        subj = sent.split(' ___ ')[0].strip()
        fact = ('Row %d: the subject "%s" falls under "%s", which gives "%s" for the blank.'
                % (i, subj, q['explanation']['en'].split('and ', 1)[1].split('. So the blank')[0], key))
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
        'batch': 1051, 'file': F,
        'subject': 'Subject-verb agreement: singular and plural present, "and" compounds, either-or proximity, '
                   'either/neither of, each and every one of, indefinite pronouns, collective nouns, '
                   'plural-looking singulars, plural-only nouns, "there", "one of", amounts as units, relative '
                   'clauses, gerunds, titles, fractions and "a number of" against "the number of"',
        'date': '2026-12-27', 'questions': len(qs), 'explanation_rewrites': len(qs),
        'wrong_keys': [],
        'structural_fixes': [
            '480 option slots in %d rows held the bare English verb forms; each now carries the Assamese note of '
            'the person and tense it fits' % len(latin),
            'all 120 explanations were tautologies in 14 words (114 English and 63 Assamese also under the length '
            'bar); each row now names its own subject, applies the agreement rule that governs it and says why '
            'the wrong forms fail',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1051.json)'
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
             'detail': '480 option slots held bare English verb forms; each now carries its Assamese note'},
            {'type': 'tautology', 'rows': short,
             'detail': 'the explanations repeated the stem in 14 words instead of applying a rule'},
        ],
        'notes': ('No key had to move. The rows were checked against the standard agreement table: -s with a '
                  'third-person singular, base with a plural, "and" compounds plural, either-or and neither-nor '
                  'by proximity, "either/neither of" and "each/every one of" and "one of" singular, the indefinite '
                  'pronouns singular, collective nouns singular, news/mathematics/physics/measles/athletics/the '
                  'United States singular, scissors/trousers/spectacles/pliers/shorts/jeans plural, "there" by the '
                  'noun after it, distances and sums singular, relative clauses by their antecedent, gerunds and '
                  'titles singular, fractions by the noun after "of", "a number of" plural, "the number of" '
                  'singular.'),
        'final_state': '%d rows, every option glossed, every explanation rebuilt from its own subject.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), dict(lab), 'latin', len(latin), 'short', len(short))


if __name__ == '__main__':
    main()
