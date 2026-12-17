#!/usr/bin/env python3
"""For every quote that verify_quotes.py flags, print the closest real passage.

This is the repair tool: it takes the ledger entry, finds the window of the
article with the highest word overlap with the recorded quote, and prints it so
the quote can be replaced with verbatim text.

Usage:
    python3 audit/fix_quotes.py audit/verified-indian-history-set-18.json
    python3 audit/fix_quotes.py audit/verified-indian-history-set-18.json --write
"""
import argparse
import json
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain, title_from_url, fragment_ok


def best_window(raw, quote, width=340):
    body = plain(raw)
    words = set(re.findall(r'\w+', plain(quote)))
    words = {w for w in words if len(w) > 3}
    if not words:
        return body[:width]
    step = 40
    best, best_score = 0, -1
    for i in range(0, max(1, len(body) - width), step):
        chunk = body[i:i + width]
        score = sum(1 for w in words if w in chunk)
        if score > best_score:
            best, best_score = i, score
    return body[best:best + width]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ledger')
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--width', type=int, default=340)
    args = ap.parse_args()

    data = json.load(open(args.ledger, encoding='utf8'))
    changed = 0
    for bucket in ('confirmed', 'corrected'):
        for e in data.get(bucket, []):
            if not e.get('source') or not e.get('quote'):
                continue
            title = title_from_url(e['source'])
            try:
                _, _, raw = wp.article(title)
            except Exception as exc:
                print(f'q={e["q"]} FETCH FAIL {exc}')
                continue
            body = plain(raw)
            frags = [f for f in (plain(p) for p in re.split(r'\s*\.\.\.\s*', e['quote'])) if len(f) > 3]
            if all(fragment_ok(f, body) for f in frags):
                continue
            window = best_window(raw, e['quote'], args.width)
            print(f'q={e["q"]}  {e["source"]}')
            print(f'  old: {e["quote"][:110]}')
            print(f'  new: {window}')
            print()
            if args.write:
                e['quote'] = window
                changed += 1
    if args.write:
        json.dump(data, open(args.ledger, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print(f'updated {changed} quotes in {args.ledger}')


if __name__ == '__main__':
    sys.exit(main())
