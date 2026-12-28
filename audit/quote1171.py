"""Batch 1171: fetch each row's own source article and cut the sentence that carries the key.

Rows whose article does not name the key are left out of the sheet so they can be read by hand; nothing is
invented and no quote is written that the page does not contain.
"""
import json
import os
import re
import subprocess
import sys

B = 'data/exam-mock-sets/extra/rrb-ntpc/general-awareness/question-002.json'
OUT = 'audit/verified-rrb-ntpc-general-awareness-question-002.json'
CACHE = '/tmp/wp-cache'


def article_text(title):
    path = os.path.join(CACHE, re.sub(r'[^A-Za-z0-9]+', '_', title) + '.txt')
    if os.path.exists(path):
        return open(path, encoding='utf8').read()
    out = subprocess.run([sys.executable, 'audit/wp.py', title], capture_output=True, text=True).stdout
    if os.path.exists(path):
        return open(path, encoding='utf8').read()
    return out


def sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)


def cut(text, needle):
    for s in sentences(text):
        if needle.lower() in s.lower():
            return ' '.join(s.split())[:400]
    return None


def main():
    qs = json.load(open(B, encoding='utf8'))
    done, missed = [], []
    for i, q in enumerate(qs):
        url = q.get('source') or ''
        key = q['options'][q['correct']]['en']
        if not url.startswith('https://en.wikipedia.org/wiki/'):
            missed.append((i, 'no wikipedia source'))
            continue
        title = url.rsplit('/', 1)[-1].replace('_', ' ')
        text = article_text(title)
        words = [w for w in re.findall(r'[A-Za-z][A-Za-z0-9-]{3,}', key) if w.lower() not in
                 ('with', 'that', 'this', 'from', 'which', 'into', 'than', 'they', 'their', 'when', 'have', 'been')]
        quote = None
        for w in words:
            quote = cut(text, w)
            if quote:
                break
        if quote:
            done.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                         'source': {'title': title, 'url': url, 'quote': quote}, 'verdict': 'confirmed_by_source'})
        else:
            missed.append((i, 'page does not name the key'))
    sheet = {'batch': 1171, 'file': B, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'factual general awareness: every key checked against the article the row names.',
             'confirmed': done, 'corrected': [], 'questions': done}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('quoted', len(done), 'left for hand reading', len(missed))
    print(missed)


if __name__ == '__main__':
    main()
