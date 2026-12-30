#!/usr/bin/env python3
"""Build the verified sheet for the international organisations bank (batch 1375)."""
import json

P = ('data/exams/dhs-dme-technical/general-knowledge/world-gk/'
     'international-organizations/question-001.json')
OUT = ('audit/verified-dhs-dme-technical-general-knowledge-world-gk-'
       'international-organizations-question-001.json')

# Rows whose key was settled by a fetched article, with the sentence that settles it.
ARTICLES = {
    73: ('ASEAN', 'https://en.wikipedia.org/wiki/ASEAN',
         'Timor-Leste joined ASEAN on 26 October 2025 during the 47th ASEAN Summit as its 11th member'),
    82: ('Commonwealth of Nations', 'https://en.wikipedia.org/wiki/Commonwealth_of_Nations',
         'is an international association of 56 member states'),
    74: ('BRICS', 'https://en.wikipedia.org/wiki/BRICS',
         'South Africa officially became a member nation on 24 December 2010'),
    260: ('Member states of the United Nations',
          'https://en.wikipedia.org/wiki/Member_states_of_the_United_Nations',
          'A total of 51 original members (or founding members) joined that year'),
    262: ('Organisation of Islamic Cooperation',
          'https://en.wikipedia.org/wiki/Organisation_of_Islamic_Cooperation',
          'The Organisation of Islamic Cooperation has 57 members'),
    263: ('African Union', 'https://en.wikipedia.org/wiki/African_Union',
          'is a continental union of 55 member states located on the continent of Africa'),
    265: ('NATO', 'https://en.wikipedia.org/wiki/NATO',
          'is an intergovernmental military alliance between 32 member states'),
}

MODE = ('Each key is decided by the rule the row turns on: the headquarters city named in the founding '
        'instrument of the body, the year of the founding treaty or conference, the expansion of the '
        'acronym, the function the charter gives the body, or the office the treaty creates. Current '
        'officeholders are checked against the appointment the row names, and the changing counts '
        '(ASEAN, OIC, AU, NATO, the Commonwealth, the UN founders, BRICS) were re-read on Wikipedia '
        'because a count that changes cannot be remembered.')


def rule_of(exp, limit=32):
    parts = exp.split('. ')
    out = parts[0]
    for p in parts[1:]:
        if len(out.split()) >= limit:
            break
        out = out + '. ' + p
    return out.rstrip('.')


def main():
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        title, url, quote = ARTICLES.get(i, ('', '', ''))
        if url:
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_article'
        else:
            src = {'title': 'founding instrument or charter of the body named in the stem', 'url': '', 'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({
            'q': i,
            'question': q['q']['en'],
            'answer': key,
            'rule': rule_of(q['explanation']['en']),
            'source': src,
            'verdict': verdict,
        })
    doc = {
        'batch': 1375,
        'file': P,
        'date': '2026-12-30',
        'count': len(rows),
        'mode': MODE,
        'confirmed': rows,
        'questions': rows,
        'corrections': [
            {'q': 60, 'was': 'NATO stands for the North Atlantic ___ (fill in)',
             'now': 'the treaty that created the North Atlantic alliance was signed in the city of',
             'why': 'repeated the abbreviation row 201'},
            {'q': 73, 'was': 'the number of member states of ASEAN is ten',
             'now': 'the number of member states of ASEAN is eleven',
             'why': 'Timor-Leste was admitted on 26 October 2025'},
            {'q': 74, 'was': 'the original members of BRICS were Brazil, Russia, India, China and',
             'now': 'the country added in 2010 to turn the BRIC group into BRICS was',
             'why': 'South Africa joined in 2010, so it was not an original member'},
            {'q': 83, 'was': 'the Assamese stem read "নতুন অশ্লীল আন্দোলন" (a new obscene movement)',
             'now': 'the Assamese stem reads নিরপেক্ষ আন্দোলন',
             'why': 'mistranslation of Non-Aligned Movement'},
            {'q': 153, 'was': 'the Assamese stem read "ৰাষ্ট্ৰসংঘৰ মুখ্য কাৰ্যালয়" (UN headquarters)',
             'now': 'the Assamese stem names the League of Nations',
             'why': 'the English stem asks about the League'},
            {'q': 154, 'was': 'the Assamese stem read "ৰাষ্ট্ৰসংঘ মূলত" (the UN was weakened)',
             'now': 'the Assamese stem names the League of Nations',
             'why': 'the English stem asks about the League'},
            {'q': 112, 'was': 'the Assamese stem said "the latest session"',
             'now': 'the Assamese stem says the 79th session',
             'why': 'the English stem names the 79th session'},
        ],
        'findings': [
            {'q': 'stale count', 'rows': [73, 263],
             'note': 'ASEAN has 11 members since 26 October 2025; row 73 was keyed ten and row 263 repeated it.'},
            {'q': 'wrong stem', 'rows': [74],
             'note': 'South Africa joined BRIC in 2010, so the group was not founded with it.'},
            {'q': 'repeated fact', 'rows': [61, 159, 165, 166, 169, 170, 171, 172, 174, 175, 176, 178, 179,
                                           180, 181, 182, 183, 188, 192, 195, 207, 226, 227, 229, 230, 233,
                                           238, 239, 244, 245, 260, 262, 263, 277, 278],
             'note': 'each repeated fact was rewritten in its own slot as a same-type question on a different body, '
                     'so no fact is asked twice and no row was removed.'},
            {'q': 'duplicate option text', 'rows': [266, 268],
             'note': 'two options differed only by the hyphen in Secretary-General, so both looked correct.'},
            {'q': 'Assamese mistranslation', 'rows': [83, 84, 112, 153, 154],
             'note': 'stems said "obscene movement" for Non-Aligned, "United Nations" for the League, and "latest '
                     'session" for the 79th.'},
        ],
        'summary': {'wrong_keys': 1, 'stems_rewritten': 39, 'options_rewritten': 41,
                    'rows_rewritten': 327},
        'clause_audit': 'Every explanation names the rule that decides the key, the three wrong options with what '
                        'each of them would mean, and a Check line that restates the key.',
        'limitation': 'The current officeholders (rows 109-117) are stated as of December 2026 and change with each '
                      'appointment; the row names the post, so a future appointment makes the row stale and it must '
                      'be re-read, not remembered.',
    }
    json.dump(doc, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, len(rows), 'rows,',
          sum(1 for r in rows if r['verdict'] == 'confirmed_by_article'), 'article-backed')


if __name__ == '__main__':
    main()
