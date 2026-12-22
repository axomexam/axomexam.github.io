#!/usr/bin/env python3
"""Wikipedia fetch helper for the question-bank audit.

AGENTS.md requires every high-risk answer to be checked against Wikipedia and
the exact article URL recorded in the verification file. The API is free and
needs no key, but it rejects requests without a User-Agent, so one is always
sent.

Usage:
    python3 audit/wp.py "Sukapha"
    python3 audit/wp.py "Sukapha" --grep "1228"
    python3 audit/wp.py "বৰদলৈ" --lang as
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

UA = 'axomexam-audit/1.0 (https://axomexam.in; audit@axomexam.in)'
CACHE = '/tmp/wp-cache'


def article(title, lang='en', site='wikipedia'):
    """Return (canonical_title, url, extract). Raises on a failed request."""
    os.makedirs(CACHE, exist_ok=True)
    key = f'{site}-{lang}-{urllib.parse.quote(title, safe="")}'
    path = os.path.join(CACHE, key + '.json')
    if os.path.exists(path):
        d = json.load(open(path, encoding='utf8'))
        return d['title'], d['url'], d['extract']

    # prop=extracts returns only the lead for long pages, so the full wikitext is
    # fetched instead. A fact deep in a table is otherwise invisible to the check.
    api = (f'https://{lang}.{site}.org/w/index.php?action=raw&title='
           f'{urllib.parse.quote(title.replace(" ", "_"))}')
    req = urllib.request.Request(api, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        if r.status != 200:
            raise RuntimeError(f'HTTP {r.status} for {title}')
        text = r.read().decode('utf8', 'replace')

    if text.startswith('#REDIRECT') or text.startswith('#redirect'):
        target = text.split('[[', 1)[1].split(']]', 1)[0]
        return article(target, lang, site)

    canon = title
    url = f'https://{lang}.{site}.org/wiki/{urllib.parse.quote(title.replace(" ", "_"))}'
    extract = text
    json.dump({'title': canon, 'url': url, 'extract': extract},
              open(path, 'w', encoding='utf8'), ensure_ascii=False)
    return canon, url, extract


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('title')
    ap.add_argument('--lang', default='en')
    ap.add_argument('--grep', action='append', default=[])
    a = ap.parse_args()
    try:
        canon, url, text = article(a.title, a.lang)
    except Exception as e:
        print(f'FAIL {type(e).__name__}: {e}')
        return 1
    print(f'title : {canon}')
    print(f'url   : {url}')
    print(f'chars : {len(text)}')
    for g in a.grep:
        hit = g.lower() in text.lower()
        print(f'grep  : {g!r} -> {"FOUND" if hit else "not found"}')
    if not a.grep:
        print()
        print(text[:1200])
    return 0


if __name__ == '__main__':
    sys.exit(main())
