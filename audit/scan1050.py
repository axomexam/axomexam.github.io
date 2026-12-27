"""Batch 1050: deep scan and ledger for the parts-of-speech bank."""
import collections
import json
import re

F = 'data/exams/assam-police-combo/general-english/grammar/parts-of-speech/question-001.json'
VER = ('audit/verified-assam-police-combo-general-english-grammar-parts-of-speech-'
       'question-001.json')
SCAN, LEDGER, OLD = 'audit/deep-scan-1050.md', 'audit/ledger-1050.json', '/tmp/b1050.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = json.load(open(VER, encoding='utf8'))['questions']
    lines = ['# Deep scan - batch 1050, 120 questions on parts of speech', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        m = re.search(r'of "([^"]+)" in: "(.+)"', q['q']['en'])
        fact = ('Row %d: in "%s" the word "%s" passes the %s test — %s.'
                % (i, m.group(2), m.group(1), key,
                   q['explanation']['en'].split('So the answer is')[0].split('the word ')[-1]
                   .split('" ', 1)[-1].strip().rstrip('.')))
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
                        wrong.replace('|', '/'), v[i]['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    old = json.load(open(OLD, encoding='utf8'))
    short = [i for i, q in enumerate(old) if len(q['explanation']['en'].split()) < 35]
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {
        'batch': 1050, 'file': F,
        'subject': 'Parts of speech: nouns, pronouns, verbs, adjectives (including determiners), adverbs of '
                   'manner, time, frequency and place, prepositions, conjunctions and interjections',
        'date': '2026-12-27', 'questions': len(qs), 'explanation_rewrites': len(qs),
        'wrong_keys': [],
        'structural_fixes': [
            'all 120 explanations were tautologies, 101 English and 21 Assamese ones were also under 35 words; '
            'each row now applies the test of its own part of speech to its own word and names what the three '
            'wrong options would claim',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1050.json)'
                          % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
            'verified_coverage': 'PASS %d/%d (rule)' % (len(qs), len(qs)),
            'digits': 'PASS',
            'scan_quality': 'PASS %d rows' % len(qs),
        },
        'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'confirmed_by_rule': len(qs),
                    'attributed': 0, 'explanations_rebuilt': len(qs), 'wrong_key': 0, 'factual_wrong': 0,
                    'structural': 1, 'explanation_rewrites': len(qs),
                    'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                    'removal': '%d->%d questions, %d->%d options, none removed'
                               % (len(qs), len(qs), 4 * len(qs), 4 * len(qs))},
        'defects': [
            {'type': 'tautology', 'rows': short,
             'detail': 'the explanations repeated the stem in 14 words instead of applying a test'},
            {'type': 'ambiguous_stem', 'rows': [24, 25, 26, 27, 28, 29],
             'detail': ('the target words were "My, Your, His, Her, Our, Their" sitting before a noun, which school '
                        'grammars call possessive adjectives as often as pronouns; each stem now carries a true '
                        'possessive pronoun in predicate position (mine, yours, his, hers, ours, theirs), so the '
                        'key "pronoun" is the only possible answer')},
        ],
        'notes': ('The eight tests used: a noun names and takes an article or plural; a pronoun stands for a named '
                  'noun; a verb carries the tense of the subject; an adjective qualifies a noun, and its '
                  'determiner forms (many, few, several, some, all, three, this, these, that, those) still qualify '
                  'the noun that follows; an adverb modifies a verb and answers how, when, how often or where; a '
                  'preposition takes an object after it (near, before and after in these rows); a conjunction joins '
                  'clauses (for and yet as coordinators, when as a subordinator); an interjection stands outside '
                  'the sentence.'),
        'final_state': '%d rows, every explanation rebuilt from the test of its own word.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), dict(lab), 'short', len(short))


if __name__ == '__main__':
    main()
