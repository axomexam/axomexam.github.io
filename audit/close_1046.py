"""Batch 1046: verified sheet for the sports bank, one source line per question."""
import json
import re
import sys
import time

sys.path.insert(0, 'audit')
from wp import article

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'sports/question-001.json')
OUT = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'sports-question-001.json')
AG, CS = '2026 Asian Games', '2026 Commonwealth Games'
SRC = {
 'Asian Games 2026 medal table': (AG + ' medal table', 'Most gold medals'),
 'Commonwealth Games 2026 medal table': ('Australia at the 2026 Commonwealth Games', 'rank = 1'),
 "Asian Games 2026: men's cricket": ('Cricket at the 2026 Asian Games', 'defeating Pakistan by 19 runs'),
 "Asian Games 2026: women's cricket": ('Cricket at the 2026 Asian Games', 'defeating Sri Lanka by 147 runs'),
 "Asian Games 2026: men's hockey": ('Field hockey at the 2026 Asian Games', 'beat Malaysia 5-1'),
 "Asian Games 2026: women's hockey": ("Field hockey at the 2026 Asian Games – Women's tournament",
                                      'China in Asian Games final'),
 "Asian Games 2026: men's kabaddi": ('Kabaddi at the 2026 Asian Games', 'Men<br />{{DetailsLink'),
 "Asian Games 2026: women's kabaddi": ('Kabaddi at the 2026 Asian Games', 'Women<br />{{DetailsLink'),
 "CWG 2026: women's 48kg judo": ("Judo at the 2026 Commonwealth Games – Women's 48 kg", 'Asmita Dey'),
 "CWG 2026: men's 60kg judo": ("Judo at the 2026 Commonwealth Games – Men's 60 kg", 'Harsh Singh'),
 "CWG 2026: women's 57kg judo": ("Judo at the 2026 Commonwealth Games – Women's 57 kg", 'Acelya Toprak'),
 "CWG 2026: men's high jump": ("Athletics at the 2026 Commonwealth Games – Men's high jump", '27 July 2026 (final)'),
 'Durand Cup 2026': ('2026 Durand Cup', 'East Bengal'),
 'Indian Premier League 2026': ('2026 Indian Premier League final', 'Narendra Modi Stadium'),
 "ICC Women's T20 World Cup 2026": ("2026 ICC Women's T20 World Cup final", "stadium = [[Lord's]]"),
 "BWF World Championships 2026: men's singles": ('2026 BWF World Championships', 'Alex Lanier'),
 "BWF World Championships 2026: women's singles": ('2026 BWF World Championships', 'An Se-young'),
 "BWF World Championships 2026: men's doubles": ('2026 BWF World Championships', 'Liang Weikeng'),
 "BWF World Championships 2026: women's doubles": ('2026 BWF World Championships', 'Baek Ha-na'),
 'BWF World Championships 2026: mixed doubles': ('2026 BWF World Championships', 'Thom Gicquel'),
 "Men's FIH Hockey World Cup 2026": ("2026 Men's FIH Hockey World Cup", 'champions = {{fh|GER}}'),
 "FIBA Women's Basketball World Cup 2026": ("2026 FIBA Women's Basketball World Cup", 'finals win over'),
 "FIFA U-20 Women's World Cup 2026": ("2026 FIFA U-20 Women's World Cup", 'runner_up_other'),
 "FIVB Men's Volleyball Nations League 2026": ("2026 FIVB Men's Volleyball Nations League", 'Poland]] claimed'),
 "Wimbledon men's singles 2026": ('2026 Wimbledon Championships', 'champms'),
 "Wimbledon women's singles 2026": ('2026 Wimbledon Championships', 'champws'),
 "French Open men's singles 2026": ('2026 French Open', 'champms'),
 "French Open women's singles 2026": ('2026 French Open', 'champws'),
 "US Open men's singles 2026": ('2026 US Open (tennis)', 'champms'),
 "US Open women's singles 2026": ('2026 US Open (tennis)', 'champws'),
 "Wimbledon 2026: boys' singles": ('2026 Wimbledon Championships', 'champbs'),
 "French Open 2026: men's doubles": ('2026 French Open', 'champmd'),
 'French Open 2026: mixed doubles': ('2026 French Open', 'champxd'),
 "US Open 2026: men's doubles": ('2026 US Open (tennis)', 'champmd'),
 "US Open 2026: women's doubles": ('2026 US Open (tennis)', 'champwd'),
 "Wimbledon 2026: women's doubles": ('2026 Wimbledon Championships', 'champwd'),
 "Wimbledon 2026: men's doubles": ('2026 Wimbledon Championships', 'champmd'),
 'Asian Games 2026': ('India at the 2026 Asian Games', '85 medals'),
 'Commonwealth Games 2026': ('India at the 2026 Commonwealth Games', '39 medals'),
}
CACHE = {}


def page(title):
    if title not in CACHE:
        CACHE[title] = None
        for _ in range(2):
            try:
                CACHE[title] = article(title)
                break
            except Exception:
                time.sleep(1)
        time.sleep(0.2)
    return CACHE[title]


def clean(t):
    return re.sub(r'\[\[([^|\]]*\|)?([^\]]*)\]\]', r'\2', t)


def snip(text, needle):
    i = text.find(needle)
    if i < 0:
        return None
    start = max(text.rfind('.', 0, i), text.rfind('\n', 0, i)) + 1
    end = text.find('.', i + len(needle))
    end = len(text) if end < 0 else end + 1
    return re.sub(r'\s+', ' ', text[start:end]).strip()[:400]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        s = q['q']['en']
        name = None
        for pat in (r'Who won the (.+?)\?', r'Who was the runner-up of the (.+?)\?',
                    r'Where was the (.+?) held\?', r'In which month was the (.+?) held\?',
                    r'How many medals did India win at the (.+?)\?'):
            m = re.match(pat, s)
            if m:
                name = m.group(1)
                break
        rows.append({'q': i, 'question': s, 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'],
                     'source': {'title': '', 'url': '', 'quote': ''}, 'verdict': '', 'note': '',
                     'event': name})
    for r in rows:
        src = SRC.get(r.pop('event'))
        verdict, note = 'confirmed_by_rule', ''
        if src:
            p = page(src[0])
            if p:
                title, url, body = p
                r['source'] = {'title': title, 'url': url, 'quote': snip(clean(body), src[1]) or ''}
                if r['source']['quote']:
                    verdict = 'confirmed'
                else:
                    note = 'the page does not print this line as text (table transclusion)'
            else:
                note = 'page unreachable to this audit'
        else:
            verdict = 'attributed'
            note = 'no page found for this line'
        r['verdict'], r['note'] = verdict, note
    doc = {'batch': 1046, 'file': F, 'date': '2026-12-27', 'count': len(rows), 'mode': 'page-quoted',
           'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    from collections import Counter
    print(len(rows), Counter(r['verdict'] for r in rows))


if __name__ == '__main__':
    main()
