#!/usr/bin/env python3
"""Report explanations shorter than the 35-word standard, in either language."""
import json, sys, pathlib

MIN_WORDS = 35

def main():
    if len(sys.argv) < 2:
        sys.exit('usage: exp_length.py <file.json> [more.json]')
    bad = total = 0
    for arg in sys.argv[1:]:
        data = json.loads(pathlib.Path(arg).read_text(encoding='utf8'))
        qs = data if isinstance(data, list) else data.get('questions', [])
        short = []
        for i, q in enumerate(qs):
            e = (q.get('explanation') or {})
            en, as_ = e.get('en', '') or '', e.get('as', '') or ''
            we, wa = len(en.split()), len(as_.split())
            if we < MIN_WORDS or wa < MIN_WORDS:
                short.append((i, we, wa))
        total += len(qs); bad += len(short)
        print(f'{arg}: {len(qs)} questions, {len(short)} under {MIN_WORDS} words')
        for i, we, wa in short[:20]:
            print(f'   [{i}] en={we} as={wa}')
    print(f'TOTAL: {bad} under {MIN_WORDS} words in {total} questions')
    return 0 if bad == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
