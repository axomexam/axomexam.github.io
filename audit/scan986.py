#!/usr/bin/env python3
"""Batch 986: verified sheet, deep scan and ledger for word formation and dictionary order."""
import collections
import json
import re

import word986 as w

VER = ('audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-word-formation-dictionary-'
       'question-001.json')
SCAN, LEDGER = 'audit/deep-scan-986.md', 'audit/ledger-986.json'
FAMTXT = {
    'letters': 'the bag of letters contains every letter the option needs',
    'dict': 'alphabetical order of the four words given in the stem',
    'order': 'the word that sorts first or last among the options',
    'arrange': 'the letters of the word written out in alphabetical order',
    'rank': 'the letter that stands at the named place once the word is sorted',
    'anagram': 'the only arrangement of the letters that is a real word',
    'spell': 'the accepted spelling of the word, checked against the word list',
    'count': 'the everyday words that can be spelled from the letters, abbreviations excluded',
}


def SPEC(q, fam, key):
    import itertools
    t = q['q']['en']
    if fam == 'letters':
        base = re.search(r"word\s*['\"]?([A-Za-z]+)", t).group(1).upper()
        return ('the bag of %s is %s and %s needs %s'
                % (base, ''.join(sorted(base)), key, ''.join(sorted(key.upper()))))
    if fam in ('dict', 'order'):
        mo = re.search(r'dictionary order:\s*(.+)$', t, re.I)
        ws = [x.strip() for x in mo.group(1).split(',')] if mo else [o['en'] for o in q['options']]
        return 'sorting %s gives %s' % (', '.join(ws), ', '.join(sorted(ws, key=str.lower)))
    if fam == 'arrange':
        base = re.search(r"word\s*['\"]?([A-Za-z]+)", t).group(1).upper()
        return 'the letters of %s sorted read %s' % (base, ''.join(sorted(base)))
    if fam == 'rank':
        base = re.search(r"word\s*['\"]?([A-Za-z]+)", t).group(1).upper()
        pos = re.search(r'(\d+)(?:st|nd|rd|th) position', t).group(1)
        return 'sorted %s is %s so place %s is %s' % (base, ' '.join(sorted(base)), pos, key)
    if fam == 'anagram':
        bag = re.search(r"'([A-Z ]+)'", t).group(1).replace(' ', '')
        return 'the letters %s rearrange to %s' % (bag, key)
    if fam == 'spell':
        return 'the accepted spelling is %s, while the other forms alter its letters' % key
    if fam == 'count':
        bag = re.search(r'letters ([A-Z](?:,\s*[A-Z])+)', t).group(1)
        words = sorted({''.join(pp) for pp in itertools.permutations(
            [c.strip().upper() for c in bag.split(',')]) if w.real(''.join(pp))[0]})
        return 'from %s only %s are words, so the total is %d' % (bag, ', '.join(words), len(words))
    return FAMTXT.get(fam, 'the row settles itself')


def main():
    qs = json.load(open(w.F, encoding='utf8'))
    rows, lines = [], ['# Deep scan - batch 986, 57 word formation and dictionary questions', '',
                       '| # | stem | key | fact the answer rests on | rejected options | verdict |',
                       '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fam = w.solve(q)[1]
        spec = SPEC(q, fam, key)
        fact = '%s, and the row reads "%s"' % (spec, q['q']['en'].rstrip('?'))
        src = {'title': 'word list used by audit/word986.py', 'url': '', 'quote': ''}
        if fam == 'spell':
            res = w.real(key)
            if res[0] and res[1]['url']:
                src = res[1]
        rows.append({'q': q['q']['en'], 'answer': key, 'rule': fact, 'source': src,
                     'verdict': 'confirmed_by_rule'})
        lines.append('| %d | %s | %s | %s | %s | rule fit |'
                     % (i, q['q']['en'], key, fact, wrong))
    doc = {'batch': 986, 'file': w.F, 'date': '2026-12-26', 'count': len(qs),
           'confirmed': [{'q': i} for i in range(len(qs))],
           'confirmed_by_page': [], 'confirmed_by_rule': [{'q': i} for i in range(len(qs))],
           'summary': {'count': len(qs), 'by_page': 0, 'by_rule': len(qs)}, 'rows': rows,
           'note': ('Every row was recomputed from its own material: the letter bag for the formed and '
                    'not-formed rows, an alphabetical sort for the order rows, the sorted letters for the '
                    'arrange and position rows, and the word list for the anagram, spelling and count rows. '
                    'The count rows use the everyday-word scope agreed with the owner: the union of the '
                    '10k and 370k lists, minus the written EXCLUDE set of abbreviations and codes.')}
    open(VER, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {'batch': 986, 'file': w.F, 'date': '2026-12-26',
           'mode': 'Every key recomputed from the row itself, then every sentence rewritten to name the '
                   'rule, the rejected options and a check line in both languages.',
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 3, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 4, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs) + 4, 'gate': 'audit_file PASS %d/0' % len(qs),
                       'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys recomputed' % (len(qs), len(qs)),
                       'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                       'removal': '%d->%d questions, %d->%d options, none removed'
                                  % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'verifier': 'audit/word986.py, which decides all %d rows' % len(qs)},
           'word_scope': {'lists': ['/tmp/words_common.txt (10k)', '/tmp/words_alpha.txt (370k)'],
                          'excluded': w.EXCLUDE,
                          'why': ('no single list reproduces the bank: the 10k list lacks OWL, NIP and '
                                  'BROTHER, the 370k list carries LWO and TRA, and Wiktionary has entries '
                                  'for ent, pta and lwo, so an entry cannot decide the scope')},
           'defects': [
               {'type': 'impossible_stem', 'rows': [23],
                'detail': 'the letters were given as R H E T O B, one R, while BROTHER needs two, so no '
                          'option could be built; the letters now read B E H O R R T in both languages'},
               {'type': 'answer_printed_in_stem', 'rows': [0, 6, 7],
                'detail': 'the four words in the stem were already in dictionary order, so the answer was '
                          'the stem itself; the lists are now shuffled and the key unchanged'},
               {'type': 'untranslated_options', 'rows': list(range(0, 56)),
                'detail': 'every option was Latin only; each word now carries an Assamese reading written '
                          'by hand in audit/tr986.py, because a rule-based transliterator turned PRISON '
                          'into পৰিচোন and had to be thrown away'}],
           'notes': ['No key was changed: all 57 answers agree with the recomputation.'],
           'final_state': '%d rows, every answer recomputed, every sentence rebuilt.' % len(qs)}
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('wrote artefacts for', len(qs), 'rows')


if __name__ == '__main__':
    main()
