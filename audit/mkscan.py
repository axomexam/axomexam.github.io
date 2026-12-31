"""Regenerate a deep scan from the data file and its verified sheet: one row per question, reasoned on that row."""
import argparse
import collections
import json


def fact_of(explanation):
    """the sentences up to and including the one that names the answer, so the cell is that row's own reasoning"""
    parts = explanation.split('. ')
    out = parts[0].rstrip('.')
    i = 1
    while len(out.split()) < 6 and i < len(parts):
        out = (out + '. ' + parts[i]).rstrip('.')
        i += 1
    while 'option' not in out.lower() and i < len(parts):
        out = (out + '. ' + parts[i]).rstrip('.')
        i += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('data')
    ap.add_argument('verified')
    ap.add_argument('scan')
    ap.add_argument('--title', default='')
    a = ap.parse_args()
    qs = json.load(open(a.data, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for q in qs:
        # Some files store options as parallel en/as lists rather than one object per option.
        o = q.get('options')
        if isinstance(o, dict) and isinstance(o.get('en'), list):
            q['options'] = [{'en': e, 'as': a} for e, a in zip(o['en'], o.get('as') or o['en'])]
    v = json.load(open(a.verified, encoding='utf8'))
    rows = v.get('questions') or v.get('confirmed') if isinstance(v, dict) else v
    v = {r['q']: r for r in rows}
    lines = ['# Deep scan - %s, %d questions' % (a.title or a.data.split('/')[-2].replace('-', ' '), len(qs)), '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    def cell(text):
        """A markdown cell cannot hold a line break: multi-line stems are joined with ' / '."""
        return ' '.join(text.split()).replace('|', '/')

    def label(o, j):
        # figure-only options carry no text, so name them by letter and by what the drawing is
        return o['en'] if 'en' in o else 'the figure in option %s' % 'ABCD'[j]

    for i, q in enumerate(qs):
        key = label(q['options'][q['correct']], q['correct'])
        wrong = ', '.join(label(o, j) for j, o in enumerate(q['options']) if j != q['correct'])
        lines.append('| %d | %s | %s | %s | %s | %s |' % (
            i, cell(q['q']['en']), cell(key), cell(fact_of(q['explanation']['en'])),
            cell(wrong), v[i]['verdict']))
    open(a.scan, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('rows', len(qs), dict(collections.Counter('ABCD'[q['correct']] for q in qs)))


if __name__ == '__main__':
    main()
