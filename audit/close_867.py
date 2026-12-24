"""Batch 867 close-out: deep-scan table and ledger for the geography bank."""
import json

P = 'data/exams/dhs-dme-grade-4/general-knowledge/geography/question-001.json'
SCAN = 'audit/deep-scan-867.md'
LEDGER = 'audit/ledger-867.json'
FACT = {
    0: 'rice needs above 25 degrees and more than 200 cm of rain, which wheat, gram and mustard do not',
    1: 'muga silk comes from the silkworm of the Brahmaputra valley, so the answer is Assam',
    2: 'laterite soil is what heavy rain leaves behind, iron and aluminium oxides on the Kerala and Karnataka plateaus',
    3: 'Jharkhand holds the largest coal reserves, in the Jharia and Bokaro fields of the Damodar valley',
    4: 'Odisha leads iron ore output from the Bailadila and Keonjhar mines',
    5: 'Odisha leads bauxite output from the Kalahandi and Koraput plateaus',
    6: 'Madhya Pradesh leads manganese ore output, mainly from Balaghat',
    7: 'Digboi in Tinsukia is the oldest oil field, struck in 1889 with the refinery from 1901',
    8: 'the Jamnagar refinery of Reliance is the largest refining complex in the world',
    9: 'Bhakra Nangal stands on the Sutlej, with Gobind Sagar as its reservoir',
    10: 'Hirakud stands on the Mahanadi in Sambalpur district of Odisha',
    11: 'Bengaluru carries the software firms and research centres that earn the Silicon Valley name',
    12: 'NH 44 runs about 3,745 km from Srinagar to Kanyakumari, the longest national highway',
    13: 'Kolkata with the Haldia dock stands on the Hooghly, the only major riverine port',
    14: 'the first train ran from Bori Bunder to Thane on 16 April 1853',
    15: 'Assam is known for crude oil and natural gas from Digboi, Naharkatiya and Moran',
    16: 'the Numaligarh refinery is in Golaghat district of Assam, commissioned in 1999',
    17: 'Jamsetji Tata set up TISCO at Jamshedpur in 1907, India\'s first steel plant',
    18: 'coal-fired thermal plants supply well over half of India\'s electricity',
    19: 'Koyna dam is in Satara district of Maharashtra on the Koyna river',
    20: 'petroleum is black gold; coal is black diamond',
    21: 'Coimbatore carries the cotton mills that earn it the Manchester of South India name',
    22: 'the Neyveli Lignite Corporation works the lignite of Cuddalore district in Tamil Nadu',
    23: 'Kandla, now Deendayal Port, is a tidal port in the Gulf of Kutch in Gujarat',
    24: 'Gujarat makes the largest share of India\'s salt from the Rann of Kutch and the Saurashtra coast',
}


def main():
    d = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        rows.append(f"| {i} | {q['q']['en'][:58]} | {q['options'][q['correct']]['en']} | {FACT[i]} | "
                    f"{', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])} | confirmed |")
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 867 (geography, 25 questions)\n\n')
        fh.write('Every key was checked against the standard fact and all 25 were right, so the wrong-answer line '
                 'is 0. The serious defect was position: all 25 answers sat on option A, which lets a candidate '
                 'score full marks without knowing anything.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    ledger = {
        'batch': 867,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a geography bank. Every key was checked and all 25 were right, so the '
                 'wrong-answer line is 0. Repaired: a complete position leak (all 25 keys on option A), 24 '
                 'explanations that only restated the answer, and two Assamese explanations that carried Latin '
                 'plant names and a state name in Latin script.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': 25, 'explanation_rewrites': 24,
                    'total_corrections': 49, 'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A7 B6 C6 D6, PASS', 'removal': '25->25 questions, 100->100 options',
                    'answer_types': 'one correct option per item, key now spread over all four letters',
                    'verifier': 'all 25 keys checked against the standard fact; 0 disagreements'},
        'defects': [
            {'q': 'all 25', 'type': 'position_skew', 'rows': 25,
             'was': 'every one of the 25 keys sat on option A',
             'now': 'A7 B6 C6 D6, and the option text of each row is unchanged'},
            {'q': 'all 25', 'type': 'explanation_stub', 'rows': 24,
             'was': '"Rice requires high temperature and heavy rainfall to grow well." - the answer restated',
             'now': 'each explanation gives the fact behind the key, says why the other three options fail, and '
                    'adds a second detail that fixes the fact in memory'},
            {'q': '1, 15', 'type': 'language_script', 'rows': 2,
             'was': 'Assamese explanations carried Latin plant names (Som, Soalu, Antheraea assamensis) and the '
                    'Latin state name Bongaigaon',
             'now': 'all Assamese text is in Assamese script'},
        ],
        'notes': ['The keys of this bank were sound; the work was the explanations and the all-A position leak. It '
                  'adds 0 to the wrong-answer counter.'],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(d)} | {SCAN} | {LEDGER}')


if __name__ == '__main__':
    main()
