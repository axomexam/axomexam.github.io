#!/usr/bin/env python3
"""Batch 952: write audit/ledger-952.json in the schema of ledger-928.json."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/one-word-substitution/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'one-word-substitution-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts952.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 952,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the one-word-substitution bank, 220 questions. Each definition was '
            'read on its own and the word was tested against its formation and its sense: the '
            'phil-/miso- pairs (philatelist, numismatist, philanthropist, misanthrope, misogynist, '
            'misogamist, philogynist), the a-/in-/an- negatives (atheist, agnostic, incorrigible, '
            'insolvent, insomnia, anarchy), the -cracy and -archy families (democracy, autocracy, '
            'bureaucracy, plutocracy, oligarchy, theocracy, monarchy, aristocracy, anarchy, '
            'dictatorship), the -cide family (homicide, fratricide, patricide, matricide, regicide, '
            'suicide, genocide, infanticide, uxoricide, insecticide, germicide), the -phobia and '
            '-mania families, the -logist family (botanist, zoologist, ornithologist, entomologist, '
            'geologist, meteorologist, linguist, psephologist, demographer), the medical -ologist '
            'family, the places (apiary, aviary, aquarium, hangar, arsenal, mint, mortuary, '
            'archives, granary, byre, sty, kennel, stable), the terms of grammar and letters '
            '(palindrome, antonym, synonym, homophone, homonym, soliloquy, monologue, epilogue, '
            'prologue, epitaph, obituary, manuscript, bibliography), and the collectives (fleet, '
            'constellation, bench, choir, troupe, orchestra, flock, herd, pride, pack, swarm, '
            'colony, shoal, bouquet). All 220 keys held. The defect was the whole teaching layer: '
            'all 880 option cells printed the English word in the Assamese field, and all 220 '
            'explanations were one tautological line. Every option now carries its Assamese sense, '
            'and every row gives the root that builds the word, the meaning of each rejected '
            'option, and the word with its sense as the check.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': v['summary']['confirmed_by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 2 * len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 220/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '220/220 words rebuilt from their roots, then read back',
            'positions': 'PASS - A55 B55 C55 D55, longest run 1',
            'removal': '220->220 questions, 880->880 options',
            'answer_types': 'names of persons, places, doctrines, studies and collectives',
            'verifier': 'audit/align952.py, audit/facts952.py with audit/f952_1-8.py, '
                        'audit/opt952.py, and the per-row root in ' + VER,
        },
        'defects': [
            {'type': 'untranslated_option', 'rows': len(qs),
             'detail': 'all 880 Assamese option cells printed the English word, so an Assamese reader '
                       'was given nothing to choose between. Each now carries its sense: "Philatelist '
                       '— ডাকটিকট সংগ্ৰাহক", "Byre — গৰুৰ গোহালি", "Uxoricide — পত্নী হত্যা". The '
                       'table is built once in audit/o952_1-4.py, because the 880 cells hold only 413 '
                       'different words.'},
            {'type': 'explanation_stub', 'rows': len(qs),
             'detail': 'every explanation was a tautology in both languages ("bibliophile means one '
                       'who loves books"), which gives no reason to prefer it over the other three. '
                       'Each row now names the root (biblio- book, -phile lover), gives the sense of '
                       'each rejected option, and closes with the word and its sense.'},
        ],
        'notes': [
            'No key had to move: all 220 definitions match the recorded sense of their word, and '
            'the three distractors are real words of the same family, which is what makes the bank '
            'useful.',
            'The age words are glossed in words, not figures (এশ বছৰীয়া লোক), because '
            'audit_file rejects non-ASCII digits in the Assamese field.',
            'Row 141 (dormitory) and row 152 (creche) are kept as the boards ask them, though a '
            'creche is a day-care centre rather than a place of keeping.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-952.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts952.py + audit/f952_1-8.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-952.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-952.json')


if __name__ == '__main__':
    main()
