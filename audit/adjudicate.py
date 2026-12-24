#!/usr/bin/env python3
"""Adjudicate rows the strict verifier could not confirm.

For each unmatched row this prints the stem, the keyed answer and the first sentence
of the best Wikipedia hit for the subject, so the answer can be judged by hand. A
second query adds the key to the subject, which rescues rows whose article is named
differently from the stem.

    python3 audit/adjudicate.py <file> <check.json> [--all]
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

UA = 'axomexam-audit/1.0 (https://axomexam.in; audit@axomexam.in)'
CACHE = '/tmp/adjudicate-cache'


def api(params):
    url = 'https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as fh:
                return json.load(fh)
        except Exception as err:
            if '429' in str(err):
                time.sleep(6 * (attempt + 1))
                continue
            return {}
    return {}


def cached(kind, query, fn):
    path = os.path.join(CACHE, kind + '_' + re.sub(r'\W+', '_', query.lower())[:110] + '.json')
    if os.path.exists(path):
        return json.load(open(path, encoding='utf8'))
    value = fn(query)
    os.makedirs(CACHE, exist_ok=True)
    json.dump(value, open(path, 'w', encoding='utf8'))
    return value


def search(query):
    r = api({'action': 'query', 'list': 'search', 'srsearch': query, 'srlimit': 2, 'format': 'json'})
    hits = r.get('query', {}).get('search', [])
    time.sleep(1.2)
    return [{'title': h['title'], 'snippet': re.sub(r'<[^>]+>', '', h.get('snippet', ''))} for h in hits]


def first_sentence(title):
    r = api({'action': 'query', 'prop': 'extracts', 'exintro': 1, 'explaintext': 1, 'format': 'json',
             'titles': title, 'redirects': 1})
    page = list(r.get('query', {}).get('pages', {}).values())[0]
    text = (page.get('extract') or '').replace('\n', ' ')
    time.sleep(1.2)
    return text[:220]


def main():
    path, check = sys.argv[1], sys.argv[2]
    d = json.load(open(path, encoding='utf8'))
    rows = json.load(open(check, encoding='utf8'))
    unmatched = [r for r in rows if not r.get('article')]
    print(f'unmatched rows: {len(unmatched)}\n')
    for r in unmatched:
        i = r['q']
        q = d[i]
        key = q['options'][q['correct']]['en']
        stem = q['q']['en']
        subj = re.sub(r'[?]', '', stem)
        hits = cached('s1', subj, search)
        line = hits[0]['snippet'] if hits else ''
        if not line:
            hits2 = cached('s2', subj + ' ' + key, search)
            line = hits2[0]['snippet'] if hits2 else ''
            title = hits2[0]['title'] if hits2 else '-'
        else:
            title = hits[0]['title']
        print(f"[{i}] {stem[:78]}")
        print(f"     key={key[:60]}")
        print(f"     hit={title[:50]} | {line[:150]}")
    print(f'\ntotal unmatched: {len(unmatched)}')


if __name__ == '__main__':
    main()
