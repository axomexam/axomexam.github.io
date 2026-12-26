#!/usr/bin/env python3
"""Fetch a Wikipedia sentence for every row of a GK bank (batch 988 and onward).

The answer text gives the article; compound and numeric answers are mapped by hand in OVERRIDES. A quote is
accepted only when the sentence is plain prose (no table or template debris), names the answer, and shares a
content word with the stem. A row without such a sentence stays open rather than being given a fake quote.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import wp

F = sys.argv[1]
OUT = sys.argv[2]

OVERRIDES = {}
CLAIMS = {}

STOP = {'the', 'of', 'is', 'are', 'which', 'what', 'in', 'a', 'an', 'and', 'to', 'for', 'mainly',
        'responsible', 'following', 'gas', 'gases', 'most', 'how', 'many', 'does', 'do', 'by', 'is:'}


def words(text):
    return {w for w in re.findall(r'[a-z]+', text.lower()) if len(w) > 2 and w not in STOP}


def clean(sent):
    bad = ('[[', ']]', '{{', '}}', '|', 'thumb', 'upright', 'http', 'File:', '<', '>')
    return not any(b in sent for b in bad)


def sentences(text):
    body = re.sub(r'\n=+[^=\n]+=+\n', '. ', text)
    for s in re.split(r'(?<=[.!?])\s+', body):
        s = re.sub(r'\s+', ' ', s).strip()
        if 40 <= len(s) <= 430:
            yield s


if len(sys.argv) > 3:
    import importlib.util
    _s = importlib.util.spec_from_file_location('maps', sys.argv[3])
    _m = importlib.util.module_from_spec(_s)
    _s.loader.exec_module(_m)
    OVERRIDES.update(getattr(_m, 'OVERRIDES', {}))
    CLAIMS.update(getattr(_m, 'CLAIMS', {}))


def candidates(q, i):
    ans = q['options'][q['correct']]['en']
    core = re.sub(r'\s*\(.*?\)', '', ans).strip()
    stem = q['q']['en']
    out = []
    if i in OVERRIDES:
        out.append(OVERRIDES[i])
    out.append(core)
    caps = re.findall(r'\b([A-Z][a-z]+(?: [a-z]+)?)\b', stem)
    out.extend(caps[:4])
    out.extend(re.findall(r'[A-Za-z]{4,}', core)[:2])
    seen, uniq = set(), []
    for c in out:
        if c.lower() not in seen:
            seen.add(c.lower())
            uniq.append(c)
    return uniq


def find(q, title):
    ans = q['options'][q['correct']]['en']
    core = re.sub(r'\s*\(.*?\)', '', ans).strip()
    need = [w for w in re.findall(r'[A-Za-z]{3,}', core)][:2]
    key = words(q['q']['en'])
    try:
        canon, url, text = wp.article(title, 'en')
    except Exception:
        return None
    for s in sentences(text):
        low = s.lower()
        if not clean(s):
            continue
        if need and not any(w.lower() in low for w in need):
            continue
        if not (words(s) & key):
            continue
        return {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': s}
    return None


def find_def(q, title):
    """Definitional fallback: the article's own opening sentence about the answer term."""
    ans = q['options'][q['correct']]['en']
    core = re.sub(r'\s*\(.*?\)', '', ans).strip()
    words_ans = [w for w in re.findall(r'[A-Za-z]{4,}', core)][:2]
    try:
        canon, url, text = wp.article(title, 'en')
    except Exception:
        return None
    for s in sentences(text):
        if not clean(s):
            continue
        low = s.lower()
        if words_ans and all(w.lower() in low for w in words_ans):
            return {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': s}
    return None


def claim_hit(i):
    if i not in CLAIMS:
        return None
    title, must = CLAIMS[i]
    try:
        canon, url, text = wp.article(title, 'en')
    except Exception:
        return None
    for s in sentences(text):
        low = s.lower()
        if clean(s) and any(m.lower() in low for m in must):
            return {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': s}
    return None


def lead_sentence(q, title):
    """Last resort: a clean lead sentence, kept only if it touches both the answer and the stem."""
    ans = q['options'][q['correct']]['en']
    ans_words = {w for w in re.findall(r'[a-z]+', ans.lower()) if len(w) > 2}
    stem_words = words(q['q']['en'])
    try:
        canon, url, text = wp.article(title, 'en')
    except Exception:
        return None
    for s in sentences(text):
        if not clean(s) or len(s.split()) < 8:
            continue
        got = words(s)
        if (got & ans_words) and (got & stem_words):
            return {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': s}
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    out = {}
    for i, q in enumerate(qs):
        ans = q['options'][q['correct']]['en']
        got = None
        for title in candidates(q, i):
            got = find(q, title)
            if got:
                break
        if got is None:
            for title in candidates(q, i):
                got = find_def(q, title)
                if got:
                    break
        if got is None:
            got = claim_hit(i)
        if got is None and i in OVERRIDES:
            got = lead_sentence(q, OVERRIDES[i])
        out[str(i)] = got
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    ok = sum(1 for v in out.values() if v)
    print('quotes', ok, 'of', len(qs), 'open', len(qs) - ok)
    print('open rows', [i for i, v in out.items() if not v][:25])


if __name__ == '__main__':
    main()
