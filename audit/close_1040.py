"""Ledger for batch 1040, built to the schema of audit/ledger-928.json."""
import json

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'modern-india/question-001.json')
led = {
    'batch': 1040,
    'file': F,
    'subject': 'modern India',
    'questions': 312,
    'wrong_answers': [3, 6, 10, 12, 37, 49, 84, 102, 126, 154, 158, 183, 193, 198, 222, 225, 230,
                      246, 264, 277, 279, 287, 288, 296, 297, 299, 300, 309],
    'explanation_rewrites': 312,
    'structural_fixes': ['answer_positions rebalanced A68 B88 C86 D70 to A78 B78 C78 D78',
                         'five option texts rewritten (rows 12, 37, 49, 102, 300)'],
    'duplicate_facts_repaired': [49, 56, 63, 154, 158, 183, 198, 222, 225, 230, 246, 264, 277, 279,
                                 288, 296, 297, 299, 300, 309],
    'gates': {'audit_file': 'PASS 312/0',
              'audit_advice': 'PASS no codes',
              'crosscheck': 'A0 C0 E0 F0 G0',
              'answer_positions': 'PASS A78 B78 C78 D78',
              'no_removal': 'PASS 312->312, 1248->1248',
              'verified_coverage': 'PASS 312/312 (0 page, 312 rule)',
              'digits': 'PASS',
              'scan_quality': 'PASS 312 rows'},
    'notes': ('Seven keys were factually wrong: the Hindustan Republican Association was dated 1928 '
              '(the HSRA year), separate electorates were answered with central dyarchy, Awadh was '
              'keyed to a natural-heir question that fits Satara, the Grand Old Man title was given to '
              'Gokhale instead of Naoroji, the 1835 English-education resolution was credited to '
              'Macaulay instead of Bentinck, the first Indian woman Congress president was given as '
              'Besant instead of Naidu, and Besant was made co-founder of the Theosophical Society '
              'with Olcott instead of Blavatsky. Five rows had answer-type faults, four printed their '
              'key in the stem, and twenty rows were duplicate facts that now ask distinct questions.'),
}
open('audit/ledger-1040.json', 'w', encoding='utf8').write(json.dumps(led, indent=2, ensure_ascii=False) + '\n')
print('ok')
