#!/usr/bin/env python3
"""Second-pass check: open the article of the keyed answer and look for the claim there.

The first pass searched with the stem, which fails when the stem words are generic
("Which is the largest lagoon of India?"). This pass inverts the search: it opens the
article named by the answer and asks whether the stem's content words appear in that
article, which is the shape of a confirmed answer.

    python3 audit/verify_inverse.py <file> <check.json>
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

UA = 'axomexam-audit/1.0 (https://axomexam.in; audit@axomexam.in)'
CACHE = '/tmp/inverse-cache'
STOP = set('''the a an of in on at to for and or is are was were which who what by with from as its it this
that did does do has have had will would into during under over near about more most first second third new
name named known called india indian state states country city district following'''.split())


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


def intro(title):
    path = os.path.join(CACHE, re.sub(r'\W+', '_', title.lower())[:110] + '.json')
    if os.path.exists(path):
        return json.load(open(path, encoding='utf8'))
    r = api({'action': 'query', 'prop': 'extracts', 'explaintext': 1, 'format': 'json',
             'titles': title, 'redirects': 1})
    pages = r.get('query', {}).get('pages', {})
    text = (list(pages.values())[0].get('extract') or '') if pages else ''
    time.sleep(1.2)
    json.dump(text, open(path, 'w', encoding='utf8'))
    return text


def content_words(text):
    return [w for w in re.findall(r"[A-Za-z']{4,}", text.lower()) if w not in STOP]


def main():
    path, check = sys.argv[1], sys.argv[2]
    d = json.load(open(path, encoding='utf8'))
    rows = json.load(open(check, encoding='utf8'))
    unmatched = [r for r in rows if not r.get('article')]
    confirmed, missing = [], []
    for r in unmatched:
        i = r['q']
        q = d[i]
        key = q['options'][q['correct']]['en']
        text = intro(key)
        words = content_words(re.sub(r'\bwhich\b|\bwhat\b|\?', '', q['q']['en']))
        hit = [w for w in words if w in text.lower()]
        ratio = len(hit) / max(1, len(words))
        (confirmed if text and ratio >= 0.5 else missing).append((i, key, round(ratio, 2), len(text)))
    print(f'second pass on {len(unmatched)} unmatched rows')
    print(f'  claim also found in the answer article : {len(confirmed)}')
    print(f'  still without support                   : {len(missing)}')
    for i, key, ratio, size in missing:
        print(f'   [{i}] {d[i]["q"]["en"][:70]} | key={key[:40]} | overlap={ratio} | chars={size}')
    json.dump({'confirmed': confirmed, 'missing': missing}, open('/tmp/inverse-result.json', 'w'))


if __name__ == '__main__':
    main()
