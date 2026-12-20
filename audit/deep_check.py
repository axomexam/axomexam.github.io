#!/usr/bin/env python3
"""Second-level check: is the keyed answer itself on the article the ledger cites?

verify_quotes.py catches paraphrased quotes. This goes one step further and asks
whether the *answer text* appears on the cited page at all. Three outcomes:

  OK      quote fragments and answer both on the page
  QUOTE   answer on the page, but the recorded quote is paraphrased (fix quote)
  ANSWER  the answer is not on the cited page - read this question by hand,
          because the source may not support the key

Usage:
    python3 audit/deep_check.py data/mock-test/gk/indian-history/set-1*.json
    python3 audit/deep_check.py --all
"""
import argparse
import unicodedata
import glob
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain, title_from_url, fragment_ok

LEDGERS = {}


def ledger_for(qfile):
    """Find the verified-*.json that names this question file."""
    if not LEDGERS:
        for p in glob.glob('audit/verified-*.json'):
            d = json.load(open(p, encoding='utf8'))
            if d.get('file'):
                LEDGERS[d['file']] = (p, d)
    return LEDGERS.get(qfile)


def norm(text):
    text = unicodedata.normalize('NFKD', text)
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return text.lower()


def answer_score(ans, body):
    a = norm(re.sub(r'\([^)]*\)', ' ', ans))
    words = [w for w in re.findall(r'\w+', a) if len(w) > 3]
    if not words:
        return 1.0
    body_words = set(re.findall(r'\w+', body))
    hit = 0
    for w in words:
        if w in body_words or any(bw.startswith(w[:5]) for bw in body_words):
            hit += 1
    return hit / len(words)


def answer_on_page(ans, body):
    """True when every significant word of the answer has a close match on the
    page. Variants (Afonso/Alfonso, Ashta Pradhan/Ashtapradhan, Qutb ud-Din/
    Qutbuddin) should not be reported as a missing answer."""
    a = norm(re.sub(r'\([^)]*\)', ' ', ans))
    if a.strip() and a.strip() in body:
        return True
    words = [w for w in re.findall(r'\w+', a) if len(w) > 3]
    if not words:
        return True
    body_words = set(re.findall(r'\w+', body))
    for w in words:
        if w in body_words:
            continue
        stem = w[:5]
        if not any(bw.startswith(stem) for bw in body_words):
            return False
    return True


def entries(data):
    out = []
    for bucket in ('confirmed', 'corrected', 'claims', 'corrections'):
        for e in data.get(bucket, []):
            url = e.get('source') or e.get('url')
            if url and 'wikipedia.org' in url:
                out.append((e.get('q'), url, e.get('quote')))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='*')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--show', default='ANSWER')
    args = ap.parse_args()

    files = sorted(glob.glob('data/mock-test/gk/**/*.json', recursive=True)) if args.all else args.files
    show = set(args.show.split(','))
    counts = {'OK': 0, 'QUOTE': 0, 'ANSWER': 0, 'NOENTRY': 0}
    rows = []
    for qfile in files:
        qd = json.load(open(qfile, encoding='utf8'))
        qs = qd if isinstance(qd, list) else qd['questions']
        hit = ledger_for(qfile)
        if not hit:
            counts['NOENTRY'] += len(qs)
            continue
        path, data = hit
        by_q = {}
        for q, url, quote in entries(data):
            by_q.setdefault(q, (url, quote))
        for i, q in enumerate(qs):
            if 'options' in q and 'correct' in q:
                ans = q['options'][q['correct']]['en']
            else:
                ans = q.get('answer_en') or q.get('answer') or q.get('a') or ''
                if not isinstance(ans, str):
                    ans = (ans or {}).get('en', '')
            if i not in by_q:
                counts['NOENTRY'] += 1
                continue
            url, quote = by_q[i]
            try:
                _, _, raw = wp.article(title_from_url(url))
            except Exception:
                counts['ANSWER'] += 1
                rows.append(('ERR', qfile, i, url, ans, 'fetch failed'))
                continue
            body = plain(raw)
            body_raw = plain(raw, keep_refs=True)
            ans_ok = answer_on_page(ans, body) or answer_on_page(ans, body_raw)
            q_ok = True
            if quote:
                frags = [f for f in (plain(p) for p in re.split(r'\s*\.\.\.\s*', quote)) if len(f) > 3]
                q_ok = all(fragment_ok(f, body) or fragment_ok(f, body_raw) for f in frags) if frags else True
            status = 'OK' if (ans_ok and q_ok) else ('QUOTE' if ans_ok else 'ANSWER')
            counts[status] += 1
            if status != 'OK':
                score = answer_score(ans, body)
                rows.append((status, qfile, i, url, ans, f'score={score:.2f}'))
    print('counts    :', counts)
    rows.sort(key=lambda r: r[5])
    for st, qfile, i, url, ans, why in rows:
        if st in show:
            print(f'{st:<6} {qfile} q={i:<3} {url}')
            print(f'       answer: {ans[:80]}  ({why})')
    return 0


if __name__ == '__main__':
    sys.exit(main())
