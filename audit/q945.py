#!/usr/bin/env python3
"""Batch 945 quote helper: print the sentences of a cached Wikipedia article that
contain a term, so a fact can be quoted instead of recalled (R53, R55).

    python3 audit/q945.py Charyapada Haraprasad
    python3 audit/q945.py "Srimanta Sankardeva" 1449 --lang as
"""
import argparse, json, os, re, urllib.parse

CACHE = '/tmp/wp-cache'


def raw(article, lang='en'):
    path = os.path.join(CACHE, 'wikipedia-%s-%s.json' % (lang, urllib.parse.quote(article, safe='')))
    d = json.load(open(path, encoding='utf8'))
    return d['title'], d['url'], d['extract']


def clean(t):
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r'\1', t)
    t = re.sub(r"'{2,}", '', t)
    t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\s+', ' ', t)


def sentences(article, term, lang='en', limit=4):
    title, url, txt = raw(article, lang)
    out = []
    for chunk in re.split(r'(?<=[.!?\u0964])\s*', clean(txt)):
        if re.search(term, chunk, re.I) and 20 < len(chunk) < 500:
            out.append(chunk.strip())
            if len(out) >= limit:
                break
    return title, url, out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('article')
    ap.add_argument('term')
    ap.add_argument('--lang', default='en')
    ap.add_argument('--limit', type=int, default=4)
    a = ap.parse_args()
    title, url, ss = sentences(a.article, a.term, a.lang, a.limit)
    print(title, '|', url)
    for s in ss:
        print(' *', s[:400])
