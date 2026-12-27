"""Ledger for batch 1039, built to the schema of audit/ledger-928.json."""
import json

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'medieval-india/question-001.json')
led = {
    'batch': 1039,
    'file': F,
    'subject': 'medieval India',
    'questions': 312,
    'wrong_answers': [12, 72, 85, 97, 110, 130, 138, 145, 156, 166],
    'explanation_rewrites': 312,
    'structural_fixes': ['answer_positions rebalanced A86 B77 C71 D78 to A78 B78 C78 D78',
                         'four option texts rewritten (rows 12, 138, 145, 156)'],
    'duplicate_facts_repaired': [34, 130],
    'gates': {'audit_file': 'PASS 312/0',
              'audit_advice': 'PASS no codes',
              'crosscheck': 'A0 C0 E0 F0 G0',
              'answer_positions': 'PASS A78 B78 C78 D78',
              'no_removal': 'PASS 312->312, 1248->1248',
              'verified_coverage': 'PASS 312/312 (0 page, 312 rule)',
              'digits': 'PASS',
              'scan_quality': 'PASS 312 rows'},
    'notes': ('Rows 12, 138, 145 and 156 carried keys that answered a different question or '
              'contradicted another row, so their stems or options were corrected in place with no '
              'option removed. Row 72 carried the wrong year for Haldighati, rows 85, 97 and 110 '
              'carried titles or centuries that did not fit the key, and row 166 printed its own '
              'answer in the stem.'),
}
open('audit/ledger-1039.json', 'w', encoding='utf8').write(json.dumps(led, indent=2, ensure_ascii=False) + '\n')
print('ok')
