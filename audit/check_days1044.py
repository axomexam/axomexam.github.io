"""Check every important-day date against the encyclopaedia page for that observance."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from wp import article
from assearch import search

P = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'important-days/question-001.json')
MONTH = {m: i for i, m in enumerate(
    'January February March April May June July August September October November December'.split(), 1)}
ALT = {'September': ['Sept'], 'November': ['Nov']}


def name_of(stem):
    m = re.match(r'On which date is (.+?) observed\?', stem)
    return m.group(1) if m else None


def date_forms(answer):
    """Return the strings a page could use for this answer."""
    m = re.match(r'(\d{1,2}) (\w+)', answer)
    if m:
        d, mon = m.group(1), m.group(2)
        def ordi(x):
            n = int(x)
            suf = 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
            return '%d%s' % (n, suf)
        forms = ['%s %s' % (d, mon), '%d %s' % (int(d), mon), '%s %s' % (mon, d),
                 '%s %s' % (mon, ordi(d)), '%s %s' % (ordi(d), mon)]
        forms += ['%s %s' % (d, a) for a in ALT.get(mon, [])]
        forms += ['%s %s' % (a, d) for a in ALT.get(mon, [])]
        return forms
    if answer.startswith('first Wednesday of'):
        mon = answer.split()[-1]
        return ['first Wednesday of %s' % mon, 'Wednesday of %s' % mon]
    return [answer]


def main():
    qs = json.load(open(P, encoding='utf8'))
    out = []
    for i, q in enumerate(qs):
        name = name_of(q['q']['en'])
        ans = q['options'][q['correct']]['en']
        got = None
        for cand in (name, name.replace("Day", "Day (disambiguation)") if False else name):
            try:
                got = article(cand)
                break
            except Exception:
                got = None
        src = 'page'
        if got is None:
            try:
                hits = search(name, 'en', 3)
            except Exception:
                hits = []
            for t, _ in hits:
                try:
                    got = article(t)
                    src = 'search:' + t
                    break
                except Exception:
                    got = None
        if got is None:
            out.append((i, name, ans, 'NO PAGE', ''))
            continue
        body = got[2]
        hit = next((f for f in date_forms(ans) if re.search(re.escape(f), body, re.I)), None)
        if hit:
            j = re.search(re.escape(hit), body, re.I).start()
            snip = re.sub(r'\s+', ' ', body[max(0, j - 110):j + 130])
            out.append((i, name, ans, 'OK', '%s | %s' % (got[0], snip)))
        else:
            out.append((i, name, ans, 'MISS', got[0]))
    ok = sum(1 for o in out if o[3] == 'OK')
    print('OK', ok, 'of', len(out))
    for o in out:
        if o[3] != 'OK':
            print(o[0], '|', o[1], '|', o[2], '|', o[3], '|', o[4])


if __name__ == '__main__':
    main()
