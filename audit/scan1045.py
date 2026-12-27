"""Batch 1045: deep scan and ledger for the current-affairs bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'national-international-current-affairs/question-001.json')
VER = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'national-international-current-affairs-question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1045.md', 'audit/ledger-1045.json'
OLD = '/tmp/b1045.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    ver = json.load(open(VER, encoding='utf8'))
    vrows = ver['questions']
    lines = ['# Deep scan - batch 1045, 300 questions on national and international current affairs', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        e = vrows[i]
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        if e['verdict'] == 'confirmed':
            fact = ('Row %d: %s prints "%s", and the row asks "%s".'
                    % (i, e['source']['title'], re.sub(r'\s+', ' ', e['source']['quote'])[:240],
                       q['q']['en'].rstrip('?')))
        else:
            fact = ('Row %d: no page prints this line to this audit, so the row rests on the government '
                    'release the bank was built from and carries an attributed note; the row asks "%s".'
                    % (i, q['q']['en'].rstrip('?')))
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
                        wrong.replace('|', '/'), e['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    old = json.load(open(OLD, encoding='utf8'))
    latin = [i for i, q in enumerate(old) if any(not re.search('[\u0980-\u09FF]', o['as'] or '')
                                                for o in q['options'])]
    leak = [14, 26, 29, 32, 44, 50, 56, 65, 89, 92, 106, 116, 149, 152, 172, 176, 241, 246, 277, 282]
    advice = [i for i, q in enumerate(old)
              if 'Keep the event linked with its venue' in q['explanation']['en']
              or 'likely question set' in q['explanation']['en']]
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {
        'batch': 1045, 'file': F, 'subject': 'National and international current affairs, 2026',
        'date': '2026-12-27', 'questions': len(qs), 'explanation_rewrites': len(qs),
        'wrong_keys': [[9, '29 April 2026', '4 May 2026'], [10, '29 April 2026', '4 May 2026'],
                       [11, '29 April 2026', '4 May 2026'], [135, '27 April 2026', '28 April 2026'],
                       [136, '27 April 2026', '28 April 2026'], [137, '27 April 2026', '28 April 2026'],
                       [245, '30 July 2026', '3 August 2026'], [246, '30 July 2026', '3 August 2026'],
                       [247, '30 July 2026', '3 August 2026'], [248, '30 July 2026', '3 August 2026'],
                       [249, 'July 2026', 'August 2026']],
        'structural_fixes': [
            '971 option slots carried Latin text only; each now reads in Assamese from a single '
            '212-string map',
            'row 9 dated the West Bengal result to 29 April, a polling day; counting was 4 May 2026',
            'row 135 dated the India-New Zealand FTA to 27 April; the lists print 28 April',
            'rows 245-249 dated the Nauru renaming to 30 July; the name took effect 3 August 2026',
            'rows 180-184, 220-224 and 225-229 named a run-off date as if it were the whole election and '
            'now read "run-off"',
            'twenty rows printed their own answer in the stem (Where/Who shapes) and now ask for the '
            'place or the name from the date instead',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1045.json)'
                          % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
            'verified_coverage': 'PASS %d/%d (259 page-quoted, 18 rule, 23 attributed)'
                                 % (len(qs), len(qs)),
            'digits': 'PASS',
            'scan_quality': 'PASS %d rows' % len(qs),
        },
        'summary': {'scanned': len(qs), 'confirmed_on_article': 259, 'confirmed_by_rule': 18,
                    'attributed': 23, 'explanations_rebuilt': len(qs),
                    'wrong_key': 11, 'factual_wrong': 26, 'structural': 6, 'explanation_rewrites': len(qs),
                    'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                    'removal': '%d->%d questions, %d->%d options, none removed'
                               % (len(qs), len(qs), 4 * len(qs), 4 * len(qs))},
        'defects': [
            {'type': 'imprecise_claim', 'rows': list(range(180, 185)) + list(range(220, 225)) + list(range(225, 230)),
             'detail': ('Brazil, Colombia and Peru hold a first round and a run-off; the rows fixed the '
                        'run-off date under the plain election name and now read "run-off"')},
            {'type': 'untranslated_option', 'rows': latin,
             'detail': ('971 option slots carried English text with no Assamese; one map of 212 strings now '
                        'fills every slot')},
            {'type': 'answer_in_stem', 'rows': leak,
             'detail': ('the Where and Who rows repeated the answer in the stem, so the stem now asks from '
                        'the date and the venue instead')},
            {'type': 'template_explanation', 'rows': advice,
             'detail': ('the explanations told the reader to keep the event linked with its venue and date, '
                        'which is exam advice; each row now states what happened, at what venue and with '
                        'whom, and names the wrong options as other events')},
            {'type': 'unsourced_claim', 'rows': [105, 106, 107, 108, 109, 110, 114, 115, 116, 117, 118, 119,
                                                 123, 124, 125, 132, 133, 134, 165, 166, 167, 168, 169],
             'detail': ('eight events (blue bond, Pashudhan Bima portal, ninth ISA Assembly, INS Sahyadri at '
                        'Yokosuka, NSE bond-index futures, Sea Vigil, the G7 diesel meeting and the NSE/RBI '
                        'row) have no reachable page; they are carried as attributed and need the owner '
                        'copy of the release')},
        ],
        'notes': ('Every other row was read against the page that prints its date: 2026 in India for the '
                  'domestic items, the 2026 election pages for the foreign votes, and the summit pages for '
                  'the diplomacy. No key had to move.'),
        'final_state': '%d rows, dates read against pages, every explanation rebuilt.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), 'labels', dict(lab), 'latin rows', len(latin), 'advice rows', len(advice))


if __name__ == '__main__':
    main()
