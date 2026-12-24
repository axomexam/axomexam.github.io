#!/usr/bin/env python3
"""Check every short-note fact against the Wikipedia articles the note cites.

For each item (table row, bullet or key-fact row) the distinctive tokens are
pulled out - years, numbers with units and proper nouns - and looked for in the
plain text of the note's own `sources` articles. A row that no cited article
supports is written out as `no_match` with the search that was made, so it can
be read by hand; it is not evidence that the fact is wrong (rule R56).

Usage:
  python3 tools/verify-short-note-facts.py                 # every note
  python3 tools/verify-short-note-facts.py <slug> [...]    # named notes
  python3 tools/verify-short-note-facts.py --summary       # one line per note
"""
import json
import os
import re
import sys
import urllib.parse
import html
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, 'data', 'short-notes', 'notes')
EXTRA_FILE = os.path.join(ROOT, 'audit', 'short-notes', 'extra-articles.json')
EXTRA = json.load(open(EXTRA_FILE, encoding='utf8')) if os.path.exists(EXTRA_FILE) else {}
CORR_FILE = os.path.join(ROOT, 'audit', 'short-notes', 'corrections.json')
CORRECTIONS = json.load(open(CORR_FILE, encoding='utf8')) if os.path.exists(CORR_FILE) else {}
OUT = os.path.join(ROOT, 'audit', 'short-notes')
CACHE = '/tmp/wp-cache-shortnotes'
UA = 'axomexam-short-notes-audit/1.0 (https://axomexam.in)'

STOP = set('''the and for with from that this were was are into over under about
after before between their there which while when where what who whom whose they
them its his her him she he you your our not but all any each other some such
only also more most than then first second third one two three four five six
seven eight nine ten list part type kind made built born died called known name
years year month day days time times large largest small smallest high highest
long longest new newest old oldest near north south east west india indian assam
state states world country countries river rivers'''.split())


def html_to_text(raw):
    raw = re.sub(r'(?is)<(script|style|sup|math)[^>]*>.*?</\1>', ' ', raw)
    raw = re.sub(r'(?s)<[^>]+>', ' ', raw)
    return re.sub(r'[ \t]+', ' ', html.unescape(raw))


def fetch(title, lang='en'):
    os.makedirs(CACHE, exist_ok=True)
    key = '%s-%s.json' % (lang, re.sub(r'[^A-Za-z0-9]+', '_', title).strip('_'))
    path = os.path.join(CACHE, key)
    if os.path.exists(path):
        return json.load(open(path, encoding='utf8'))
    url = ('https://%s.wikipedia.org/w/api.php?action=query&prop=extracts'
           '&explaintext=1&format=json&redirects=1&titles=%s'
           % (lang, urllib.parse.quote(title)))
    rec = {'title': title, 'text': ''}
    for attempt in range(4):
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                data = json.load(r)
            page = list(data['query']['pages'].values())[0]
            rec = {'title': page.get('title', title),
                   'text': page.get('extract') or ''}
            if rec['text']:
                json.dump(rec, open(path, 'w', encoding='utf8'))
                return rec
        except Exception as exc:                                # noqa: BLE001
            rec['error'] = str(exc)
        time.sleep(1.5 * (attempt + 1))
    return rec


def sentences(text):
    parts = re.split(r'(?<=[.!?])\s+', text.replace('\n', ' '))
    return [p.strip() for p in parts if p.strip()]


NUM = re.compile(r'\b\d[\d,.]*\b')


def tokens(item):
    """Distinctive tokens: numbers first, then proper nouns."""
    nums = []
    for m in NUM.finditer(item):
        raw = m.group(0).strip('.,')
        if not raw:
            continue
        nums.append(raw)
    words = re.findall(r"[A-Z][A-Za-z'\-]{3,}", item)
    props = []
    for w in words:
        if w.lower() in STOP:
            continue
        props.append(w)
    return nums, props


def check_row(item, corpus):
    """Return (status, article, quote, searched).

    An item is supported when one cited article contains at least two of its
    distinctive tokens; the quote is the sentence carrying the most of them.
    """
    nums, props = tokens(item)
    toks = [('n', n) for n in nums] + [('p', w.lower()) for w in props]
    best = None
    for art_title, text, sents in corpus:
        low = text.lower()
        hits = [t for t in toks if (t[1] in text if t[0] == 'n' else t[1] in low)]
        if not hits:
            continue
        quote, qhit = '', 0
        for sent in sents:
            sl = sent.lower()
            h = sum(1 for k, v in hits if (v in sent if k == 'n' else v in sl))
            if h > qhit:
                quote, qhit = sent, h
        score = len(hits) * 10 + qhit
        if best is None or score > best[0]:
            best = (score, art_title, quote, len(hits))
    if best and best[3] >= 2:
        return 'confirmed', best[1], best[2][:300], ''
    searched = ', '.join(sorted(set(nums + props))[:8])
    if best:
        return 'no_match', best[1], best[2][:300], searched
    return 'no_match', '', '', searched or item[:60]


def items_of(note):
    """Flatten a note's English side into (kind, label, text) items."""
    out = []
    en = note.get('en') or {}
    for k, v in (en.get('keyfacts') or en.get('facts') or []):
        pass
    for f in en.get('keyfacts', []):
        if isinstance(f, list) and len(f) >= 2:
            out.append(('keyfact', f[0], '%s %s' % (f[0], f[1])))
    for i, f in enumerate(en.get('facts', [])):
        if isinstance(f, list) and len(f) >= 2:
            out.append(('fact', f[0], '%s %s' % (f[0], f[1])))
        elif isinstance(f, str):
            out.append(('fact', 'fact-%d' % (i + 1), f))
    for s in en.get('sections', []):
        head = s.get('h', '')
        for r in s.get('table', {}).get('rows', []):
            out.append(('row', head, ' | '.join(str(c) for c in r)))
        for p in s.get('points', []):
            out.append(('point', head, p))
    for r in en.get('table', {}).get('rows', []):
        out.append(('row', 'main', ' | '.join(str(c) for c in r)))
    return out


def audit(slug):
    path = os.path.join(NOTES, slug + '.json')
    note = json.load(open(path, encoding='utf8'))
    sources = note.get('sources') or []
    extras = EXTRA.get(slug, [])
    source_titles = {(s.get('title') if isinstance(s, dict) else s) for s in sources}
    corpus = []
    for src in sources:
        t = src.get('title') if isinstance(src, dict) else src
        if not t:
            continue
        rec = fetch(t)
        if rec.get('text'):
            corpus.append((rec['title'], rec['text'], sentences(rec['text'])))
    for t in extras:
        rec = fetch(t)
        if rec.get('text'):
            corpus.append((rec['title'], rec['text'], sentences(rec['text'])))
    rows = []
    for kind, label, text in items_of(note):
        status, article, quote, searched = check_row(text, corpus)
        row = {'item': text, 'kind': kind, 'section': label,
               'status': status, 'article': article,
               'quote': quote, 'searched': searched}
        if status == 'confirmed' and article not in source_titles:
            row['via'] = 'second article'
        rows.append(row)
    ok = sum(1 for r in rows if r['status'] == 'confirmed')
    rec = {'note': slug,
           'articles': [c[0] for c in corpus],
           'items': len(rows),
           'confirmed': ok,
           'no_match': len(rows) - ok,
           'rows': rows}
    os.makedirs(OUT, exist_ok=True)
    if slug in CORRECTIONS:
        rec['corrections'] = CORRECTIONS[slug]
    json.dump(rec, open(os.path.join(OUT, 'verified-%s.json' % slug), 'w',
                        encoding='utf8'), ensure_ascii=False, indent=2)
    return rec


def main(argv):
    summary = '--summary' in argv
    argv = [a for a in argv if not a.startswith('--')]
    slugs = argv or sorted(f[:-5] for f in os.listdir(NOTES) if f.endswith('.json'))
    for slug in slugs:
        rec = audit(slug)
        print('%-32s %3d items  %3d confirmed  %3d to read' %
              (slug, rec['items'], rec['confirmed'], rec['no_match']))
        if not summary:
            for r in rec['rows']:
                if r['status'] != 'confirmed':
                    print('    ? %s' % r['item'][:150])


if __name__ == '__main__':
    main(sys.argv[1:])
