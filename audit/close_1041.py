"""Ledger for batch 1041, built to the schema of audit/ledger-928.json."""
import json

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'parliament-president-supreme-court/question-001.json')
led = {
    'batch': 1041,
    'file': F,
    'subject': 'Parliament, President, Governor and Supreme Court',
    'questions': 312,
    'wrong_answers': [23, 27, 137, 141, 145, 150, 192, 199, 230, 270, 273, 311],
    'explanation_rewrites': 312,
    'structural_fixes': ['answer_positions rebalanced A76 B77 C82 D77 to A78 B78 C78 D78',
                         'four option texts rewritten in row 230 to state the post-retirement bar correctly'],
    'duplicate_facts_repaired': [141, 145, 192, 199, 270, 273],
    'gates': {'audit_file': 'PASS 312/0',
              'audit_advice': 'PASS no codes',
              'crosscheck': 'A0 C0 E0 F0 G0',
              'answer_positions': 'PASS A78 B78 C78 D78',
              'no_removal': 'PASS 312->312, 1248->1248',
              'verified_coverage': 'PASS 312/312 (0 page, 312 rule)',
              'digits': 'PASS',
              'scan_quality': 'PASS 312 rows'},
    'notes': ('Seven keys were wrong: the Fifth Schedule question was keyed to the Fourth, Article 139A '
              'was reused for special leave, Article 63 was keyed to a question about the President, '
              'Article 53 answered a question already answered by Article 52, Article 128/124(7) was '
              'misstated for a retired judge practising in the Supreme Court, Article 168 was keyed as '
              'the ordinance Article, and Article 152 was keyed as the office of Governor. Five stems '
              'printed their own answer. This bank tests the same Article from several angles (Article '
              '74 in rows 76, 78, 181 and 196; Article 153 in 54, 259 and 272; Article 155 in 80 and '
              '170; the Speaker\'s resignation in 301 and 303; the money bill certificate in 227 and '
              '228); those overlaps remain because the option sets leave no other correct answer, and '
              'they are recorded here rather than deleted under R59.'),
}
open('audit/ledger-1041.json', 'w', encoding='utf8').write(json.dumps(led, indent=2, ensure_ascii=False) + '\n')
print('ok')
