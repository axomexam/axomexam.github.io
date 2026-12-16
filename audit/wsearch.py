#!/usr/bin/env python3
"""Full-text search over Wikipedia, used to settle claims that a page fetch could not.

A missing article title is not a missing fact. This asks the search API for the
phrase and prints the snippets, so a claim can be confirmed or refuted instead of
being parked as unverified.
"""
import json
import sys
import time
import urllib.parse
import urllib.request

API = 'https://en.wikipedia.org/w/api.php'
UA = {'User-Agent': 'axomexam-audit/1.0 (exam content audit)'}


def _get(params):
    params = dict(params, format='json')
    url = API + '?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode('utf8'))
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))


def search(phrase, limit=5):
    """Return [(title, snippet)] for a phrase search."""
    data = _get({'action': 'query', 'list': 'search', 'srsearch': phrase,
                 'srlimit': limit, 'srprop': 'snippet'})
    out = []
    for hit in data.get('query', {}).get('search', []):
        snip = hit['snippet'].replace('<span class="searchmatch">', '').replace('</span>', '')
        out.append((hit['title'], snip))
    return out


def main():
    for phrase in sys.argv[1:]:
        print(f'=== {phrase}')
        try:
            hits = search(phrase)
        except Exception as e:
            print(f'  ERROR {type(e).__name__}')
            continue
        if not hits:
            print('  no hit')
        for title, snip in hits:
            print(f'  [{title}] {snip[:190]}')


if __name__ == '__main__':
    main()
