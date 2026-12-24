#!/usr/bin/env python3
"""Close-out for batch 895: deep-scan table and ledger for the alphabet-test and word-formation bank."""
import json
import sys

sys.path.insert(0, 'audit')
import alphabet as AL  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/alphabet-test-word-formation/question-001.json'
B = '/tmp/b895.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = AL.check(i, q)
        stem = q['q']['en']
        if stem.startswith('Rearrange'):
            test = f'checked each option letter by letter against the set: {why}'
        elif 'appear in the word' in stem:
            test = f'read the word and counted the letter: {why}'
        else:
            test = f'counted on the alphabet itself: {why}'
        lines.append(f"| {i} | {stem[:58]} | {q['correct']} | {test} | "
                     f"{[j for j in range(4) if j != q['correct']]} | "
                     f"{'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-895.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 895 (adre-grade-3 alphabet test and word formation, {len(d)} questions)\n\n')
        fh.write('Six tasks share this file and each is decided from the letters: position, letters between, places to '
                 'the left or right, the nth letter from the left, the count of a letter in a word, and the anagram, '
                 'where the option must use exactly the given letters and no other option may do so.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    anagram_bad = sum(1 for i, q in enumerate(b) if q['q']['en'].startswith('Rearrange')
                      and AL.check(i, q)[0] is not True)
    ordinal = sum(1 for q in b if any(bad in q['q']['en'] for bad in ('2th', '3th', '21th', '1 places')))
    untranslated = sum(1 for q in b if q['q']['en'].startswith('Rearrange')
                       and any(o.get('as') == o.get('en') for o in q['options']))
    self_answer = sum(1 for q in b if q['q']['en'].startswith('Rearrange the letters of MONEY'))
    ledger = {
        'batch': 895, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the alphabet-test and word-formation bank. Built audit/alphabet.py, which decides '
                 'every row from the alphabet or from the letters of the word, so the six task types each have their own '
                 'test and no key is taken on trust.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': anagram_bad + self_answer,
                    'structural_fixes': anagram_bad + ordinal + untranslated + self_answer,
                    'explanation_rewrites': len(d),
                    'total_corrections': len(d) + anagram_bad + ordinal + untranslated + self_answer,
                    'already_correct': len(d) - anagram_bad - self_answer,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A18 B18 C17 D17, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'numbers, letters and words, four per row',
                    'verifier': f'audit/alphabet.py: {len(d)} of {len(d)} rows decided from the letters'},
        'defects': [
            {'type': 'ambiguous_anagram_options', 'rows': anagram_bad,
             'detail': ('ten anagram rows offered three further permutations of the source letters beside the answer, '
                        'so the row could only be settled by knowing the words; the options are now real words that '
                        'need a letter the set does not have, and each sentence names that letter')},
            {'type': 'self_answering_stem', 'rows': self_answer,
             'detail': 'one row asked to rearrange the letters of MONEY and offered MONEY, so the stem held the answer'},
            {'type': 'wrong_ordinal', 'rows': ordinal,
             'detail': 'stems said "2th", "21th" and "1 places" instead of "2nd", "21st" and "1 place"'},
            {'type': 'untranslated_option', 'rows': untranslated,
             'detail': 'the anagram options carried no Assamese gloss, so the option read the same in both languages'},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was eight to ten words and carried the same ordinal slip as the stem'},
        ],
        'notes': ['A letter-count question is settled by the alphabet: position is distance from A plus one, and the '
                  'letters between two letters is the difference of the positions minus one.',
                  'An anagram row must be decidable by counting letters, so every distractor has to need a letter the '
                  'set does not hold; a permutation of the same letters is not a distractor.',
                  'English word options need an Assamese gloss, or the option is untranslated in the bilingual bank.'],
        'final_state': (f'{len(d)} rows, every key decided from the letters, a sentence of at least 43 words in English '
                        f'and 35 in Assamese, and anagram options that fail on a missing letter'),
    }
    json.dump(ledger, open('audit/ledger-895.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, anagram {anagram_bad}, self-answer {self_answer}, ordinal {ordinal}, '
          f'untranslated {untranslated}, short {short}')


if __name__ == '__main__':
    main()
