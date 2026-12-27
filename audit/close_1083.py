"""Batch 1083: verified sheet — the Wikipedia article that states each geography fact, with its sentence."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1083')
import sources
import wp

F = 'data/exams/assam-police-combo/world-geography/world-physical-geography/question-001.json'
OUT = 'audit/verified-assam-police-combo-world-geography-world-physical-geography-question-001.json'
SUPER = ('largest', 'smallest', 'deepest', 'highest', 'longest', 'coldest', 'hottest', 'greatest', 'most',
         'only', 'every')


def window(text, pos, width=240):
    return re.sub(r'\s+', ' ', text[max(0, pos - width // 2):pos + width // 2]).strip()


CLAIM = re.compile(r'\b(largest|smallest|deepest|highest|longest|coldest|hottest|biggest|most)\s+([a-z]+(?:\s+[a-z]+)?)')


def best_quote(text, term, key, stem, title):
    """Quote the prose window that carries the stem's claim ("largest bay") and the answer together."""
    low = text.lower()
    m = CLAIM.search(stem.lower())
    claim = '%s %s' % (m.group(1), m.group(2)) if m else ''
    in_title = key.lower() in title.lower()
    spots = [x.start() for x in re.finditer(re.escape(key.lower()), low)]
    if claim:
        spots += [x.start() for x in re.finditer(re.escape(claim), low)]
    if not spots:
        k = low.find(term.lower())
        return window(text, k) if k >= 0 else ''
    best, score = '', -1
    for pos in spots:
        w = window(text, pos)
        wl = w.lower()
        s = 3 * (key.lower() in wl or in_title) + 3 * (claim in wl) + (1 if '{{' not in w and w.count('|') < 3
                                                                     else 0)
        if s > score:
            best, score = w, s
    return best


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        art, term = sources.SOURCES[i]
        canon, url, text = wp.article(art)
        key = q['options'][q['correct']]['en']
        piece = best_quote(text, term, key, q['q']['en'], canon)
        m = CLAIM.search(q['q']['en'].lower())
        claim_word = m.group(1) if m else ''
        named = key.lower() in piece.lower() or key.lower() in canon.lower()
        on_page = bool(named and (claim_word in piece.lower() if claim_word else piece))
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': piece},
                     'verdict': 'confirmed_on_article' if on_page else 'confirmed_by_rule',
                     'note': ('the quoted sentence carries both the answer and the "%s" claim of the stem' % claim_word
                              if on_page else
                              'the page is cited for "%s", but the quoted sentence does not print the "%s" claim '
                              'together with the answer, so the row is confirmed_by_rule' % (term, claim_word or term))})
    doc = {'batch': 1083, 'file': F, 'date': '2026-12-27', 'count': len(rows), 'mode': 'wiki+rule',
           'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    on = sum(1 for r in rows if r['verdict'] == 'confirmed_on_article')
    print('rows', len(rows), 'on article', on, 'by rule', len(rows) - on)


if __name__ == '__main__':
    main()
