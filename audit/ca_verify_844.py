#!/usr/bin/env python3
"""Batch 844: check every current-affairs item against Wikipedia.

For each question the script searches Wikipedia with the answer plus the stem's
content words, opens the best article, and records whether the answer text (or
its distinctive words) appears in it. Results are cached so a re-run is cheap.

    python3 audit/ca_verify_844.py            # run / resume
    python3 audit/ca_verify_844.py --report   # summary only
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'india-general-knowledge/important-days-dates/question-001.json')
CACHE = '/tmp/d844-cache'
UA = 'axomexam-audit/1.0 (https://axomexam.in; audit@axomexam.in)'
STOP = set('''the a an of in on at to for and or is are was were which who what by with from as its it this
that s did does do has have had will would was were into during under over near about more most first second
third new name named known called country city state district'''.split())


def api(params):
    url = 'https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as fh:
        return json.load(fh)


def search(query, limit=4):
    key = 'q_' + re.sub(r'\W+', '_', query.lower())[:120]
    path = os.path.join(CACHE, key + '.json')
    if os.path.exists(path):
        return json.load(open(path, encoding='utf8'))
    try:
        r = api({'action': 'query', 'list': 'search', 'srsearch': query, 'srlimit': limit,
                 'format': 'json'})
        titles = [x['title'] for x in r['query']['search']]
    except Exception:
        titles = []
    os.makedirs(CACHE, exist_ok=True)
    json.dump(titles, open(path, 'w', encoding='utf8'))
    return titles


def extract(title):
    key = 'a_' + re.sub(r'\W+', '_', title.lower())[:120]
    path = os.path.join(CACHE, key + '.json')
    if os.path.exists(path):
        return json.load(open(path, encoding='utf8'))
    try:
        r = api({'action': 'query', 'prop': 'extracts', 'explaintext': 1, 'format': 'json',
                 'titles': title, 'redirects': 1})
        page = list(r['query']['pages'].values())[0]
        text = page.get('extract') or ''
    except Exception:
        text = ''
    json.dump(text, open(path, 'w', encoding='utf8'))
    return text


def words(s):
    return [w for w in re.findall(r"[A-Za-z0-9']+", s.lower()) if w not in STOP and len(w) > 2]


def main():
    data = json.load(open(P, encoding='utf8'))
    out = []
    for i, q in enumerate(data):
        key = q['options'][q['correct']]['en']
        stem = q['q']['en']
        content = ' '.join(words(stem))[:120]
        query = f'{key} {content}'
        titles = search(query)
        hit = None
        for t in titles[:4]:
            text = extract(t)
            low = text.lower()
            kw = [w for w in words(key)]
            if kw and all(w in low for w in kw):
                hit = (t, kw)
                break
        row = {'q': i, 'key': key, 'stem': stem, 'titles': titles,
               'article': hit[0] if hit else None}
        out.append(row)
        if i % 40 == 0:
            print(i, 'checked', flush=True)
        time.sleep(0.05)
    json.dump(out, open('audit/ca844-check.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    ok = sum(1 for r in out if r['article'])
    print(f'confirmed on an article: {ok} of {len(out)}')


if __name__ == '__main__':
    main()
