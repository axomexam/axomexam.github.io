"""Batch 1042: match each 2026 award claim against the Wikipedia article that carries it.

A row matches when a distinctive token of its keyed answer appears in the source
article. Rows with no match are printed for a human read; they are not assumed wrong.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
from wp import article

P = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'awards-honours/question-001.json')

ARTICLES = {
    'nobel': '2026 Nobel Prizes', 'booker': '2026 Booker Prize', 'ibooker': 'International Booker Prize',
    'pulitzer': '2026 Pulitzer Prize', 'nba': 'National Book Award', 'infosys': 'Infosys Prize',
    'fields': 'Fields Medal', 'nfa': '72nd National Film Awards', 'laureus': 'Laureus World Sports Awards',
    'water': 'Stockholm Water Prize', 'women': "Women's Prize for Fiction", 'phalke': 'Dadasaheb Phalke Award',
}
ROUTE = [
    ('Nobel', 'nobel'), ('International Booker', 'ibooker'), ('Booker Prize', 'booker'),
    ('Pulitzer', 'pulitzer'), ('National Book Award', 'nba'), ('Infosys', 'infosys'),
    ('Fields Medal', 'fields'), ('National Film Awards', 'nfa'), ('Laureus', 'laureus'),
    ('Stockholm Water', 'water'), ("Women's Prize", 'women'), ('Dadasaheb Phalke', 'phalke'),
]
GENERIC = set('''nobel prize prizes award awards the of for and in on best film films work national
book books literature fiction nonfiction non-fiction poetry history biography memoir autobiography
translated young people s literature sciences science economic economics physics chemistry medicine
physiology peace water stockholm world sports sportsperson sportsman sportswoman team breakthrough
comeback young action lifetime achievement disability year feature actor actress director supporting
hindi assamese indian cinema contribution field category academy sangeet natak 2024 25 26 2026 72nd
women's women international category grand prix'''.split())


def route(text):
    for key, art in ROUTE:
        if key.lower() in text.lower():
            return art
    return None


def probes(answer):
    words = re.findall(r"[A-Za-z][A-Za-z'’\-]+", answer)
    out = []
    for w in words:
        if w.lower().strip("-'") in GENERIC or len(w) < 4:
            continue
        out.append(w)
    return out


def main():
    qs = json.load(open(P, encoding='utf8'))
    text = {}
    for i, q in enumerate(qs):
        stem, ans = q['q']['en'], q['options'][q['correct']]['en']
        art = route(stem) or route(ans)
        if not art:
            print(i, '| NO ROUTE |', stem[:80], '| KEY=', ans[:50])
            continue
        if art not in text:
            text[art] = article(ARTICLES[art])[2]
        body = text[art]
        hit = [p for p in probes(ans) if p.lower() in body.lower()]
        if not hit:
            print(i, '| MISS |', ARTICLES[art], '|', stem[:80], '| KEY=', ans[:60])
        elif i % 15 == 0:
            print(i, '| ok |', ARTICLES[art], '| matched', hit[:3])


if __name__ == '__main__':
    main()
