#!/usr/bin/env python3
"""Check that every quote recorded in a verified-*.json ledger really is on the
article it cites.

The audit rule is "no source quote, no claim". A quote typed from memory instead
of copied from the page breaks that rule silently: the ledger looks complete
while the claim behind it is unverified. This script re-fetches each cited
article, normalises the wiki markup, and tests the quote in fragments, because
ledger quotes often join distant parts of a page with "...".

  OK    every fragment of the quote is on the page
  PART  some fragments are missing (the missing ones are printed)
  MISS  none of the quote is on the page
  ERR   the article could not be fetched

Usage:
    python3 audit/verify_quotes.py audit/verified-indian-history-set-1*.json
    python3 audit/verify_quotes.py --all
    python3 audit/verify_quotes.py --all --show PART,MISS,ERR
"""
import argparse
import html
import glob
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp


def plain(text, keep_refs=False):
    """Strip the wiki markup that gets in the way of a substring test."""
    if not keep_refs:
        text = re.sub(r'<ref[^>]*>.*?</ref>', ' ', text, flags=re.S)
    if not keep_refs:
        text = re.sub(r'<ref[^>]*/>', ' ', text)
    text = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    text = text.replace('{{', ' ').replace('}}', ' ')
    text = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', text)
    text = text.replace("'''", '').replace("''", '')
    text = re.sub(r'\[https?://[^\]]*\]', ' ', text)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'[|=*#]+', ' ', text)
    text = html.unescape(text)
    text = text.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    text = text.replace('\u2013', '-').replace('\u2014', '-').replace('\u2011', '-').replace('\u2010', '-')
    text = re.sub(r'\s+', ' ', text)
    return text.strip().lower()


def title_from_url(url):
    tail = url.rsplit('/wiki/', 1)[-1]
    return urllib.parse.unquote(tail).replace('_', ' ')


def fragment_ok(frag, body):
    if frag in body:
        return True
    words = [w for w in re.findall(r'\w+', frag) if len(w) > 3]
    if words and len(words) <= 3:
        return all(w in body for w in words)
    return False


def check(url, quote):
    lang = 'as' if 'as.wikipedia.org' in url or 'as.wiktionary.org' in url else 'en'
    site = 'wiktionary' if 'wiktionary.org' in url else 'wikipedia'
    try:
        _, _, raw = wp.article(title_from_url(url), lang, site)
    except Exception as exc:
        return 'ERR', f'{type(exc).__name__}: {exc}', []
    body = plain(raw)
    body_raw = plain(raw, keep_refs=True)
    flat = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', quote)
    atoms = []
    for part in re.split(r'\s*\.\.\.\s*', flat):
        atoms.extend(re.split(r'\s*\|\s*', part))
    frags = [f for f in (plain(p) for p in atoms) if len(f) > 3]
    if not frags:
        return 'ERR', 'quote empty after normalisation', []
    missing = [f for f in frags if not fragment_ok(f, body) and not fragment_ok(f, body_raw)]
    if not missing:
        return 'OK', '', []
    return ('PART' if len(missing) < len(frags) else 'MISS'), '', missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='*')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--show', default='PART,MISS,ERR')
    args = ap.parse_args()

    files = sorted(glob.glob('audit/verified-*.json')) if args.all else args.files
    show = set(args.show.split(','))
    totals = {'OK': 0, 'PART': 0, 'MISS': 0, 'ERR': 0}
    bad = []
    for path in files:
        data = json.load(open(path, encoding='utf8'))
        for bucket in ('confirmed', 'corrected'):
            for entry in data.get(bucket, []):
                src = entry.get('source')
                quote = entry.get('quote')
                if isinstance(src, dict):
                    quote = quote or src.get('quote')
                    src = src.get('url')
                if not src or not quote:
                    continue
                status, note, missing = check(src, quote)
                totals[status] += 1
                if status != 'OK':
                    bad.append((path, entry.get('q'), status, src, note, missing))
    print('files     :', len(files))
    for k in ('OK', 'PART', 'MISS', 'ERR'):
        print(f'{k:<10}:', totals[k])
    for path, q, status, url, note, missing in bad:
        if status in show:
            print(f'{status:<4} q={q:<4} {path}')
            print(f'     {url}')
            if note:
                print(f'     note: {note}')
            for m in missing[:3]:
                print(f'     missing fragment: {m[:120]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
