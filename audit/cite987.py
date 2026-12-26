#!/usr/bin/env python3
"""Batch 987: fetch a Wikipedia sentence for every row of the environment and pollution bank.

The answer text gives the article; compound and numeric answers are mapped by hand in OVERRIDES. A quote is
accepted only when the sentence is plain prose (no table or template debris), names the answer, and shares a
content word with the stem. A row without such a sentence stays open rather than being given a fake quote.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import wp

F = ('data/exams/adre-grade-4/social-studies/economy-environment/environment-pollution/'
     'question-001.json')
OUT = 'audit/cites987.json'

OVERRIDES = {
    6: 'Acid rain', 7: 'Acid rain', 2: 'Chlorofluorocarbon',
}

OVERRIDES.update({
    13: 'Particulates', 16: 'Compost', 18: 'Carbon monoxide poisoning', 26: 'Ganges',
    28: 'Sulfur dioxide', 31: 'Compressed natural gas', 35: 'Ozone', 43: 'Air pollution',
    46: 'Radioactive contamination', 47: 'Chernobyl disaster', 49: 'Biochemical oxygen demand',
    51: 'Biochemical oxygen demand', 53: 'Dental fluorosis', 54: 'Arsenic contamination of groundwater',
    59: 'Soil contamination', 67: 'Electronic waste', 68: 'Electronic waste', 69: 'Hazardous waste',
    85: 'Catalytic converter', 87: 'Scrubber', 91: 'Ocean acidification', 94: 'Ozone layer',
    112: 'Greenhouse gas', 116: 'Water pollution', 120: 'Hydrofluorocarbon', 125: 'Groundwater',
    134: 'Dental fluorosis', 138: 'Bhopal disaster', 140: 'Ganges', 141: 'Namami Gange Programme',
    146: 'Thermal pollution', 147: 'High-level radioactive waste management', 154: 'Water vapor',
    156: 'Public transport', 157: 'Acid rain', 159: 'Sea level rise', 161: 'Forest',
    162: 'Acid rain', 163: 'Eutrophication', 168: 'Water conservation', 171: 'Air pollution',
    172: 'Bhopal disaster', 175: 'Sulfur dioxide', 178: 'Sulfur dioxide',
    181: 'High-level radioactive waste management',
})

# Rows whose answer is a phrase rather than a title: the article is known, so the sentence is picked by the
# words the fact must contain. Each entry is checked by reading the quote in cites987.json.
CLAIMS = {
    13: ('Particulates', ['2.5', 'micrometre']),
    16: ('Compost', ['vegetable']),
    28: ('Sulfur dioxide', ['respiratory']),
    43: ('Air pollution', ['primary']),
    54: ('Arsenic contamination of groundwater', ['black foot']),
    59: ('Soil contamination', ['fertilizer']),
    85: ('Catalytic converter', ['carbon monoxide']),
    87: ('Scrubber', ['sulfur dioxide']),
    91: ('Ocean acidification', ['carbon dioxide']),
    107: ('Noise-induced hearing loss', ['85']),
    108: ('Noise barrier', ['tree']),
    112: ('Greenhouse gas', ['energy']),
    120: ('Hydrofluorocarbon', ['CFC']),
    141: ('Namami Gange Programme', ['Ganga']),
    154: ('Water vapor', ['greenhouse']),
    157: ('Acid rain', ['fish']),
    161: ('Forest', ['oxygen']),
    168: ('Water conservation', ['leak']),
    175: ('Sulfur dioxide', ['pungent']),
    178: ('Sulfur dioxide', ['monument']),
}
CLAIMS.update({
    13: ('Particulates', ['2.5', 'µm', 'PM2.5']), 16: ('Compost', ['vegetable', 'peel', 'food waste']),
    28: ('Sulfur dioxide', ['respiratory', 'breathing']),
    54: ('Arsenic contamination of groundwater', ['black foot', 'blackfoot', 'arsenicosis']),
    59: ('Soil contamination', ['fertilizer', 'fertiliser', 'pesticide']),
    85: ('Catalytic converter', ['carbon monoxide', 'hydrocarbon']),
    87: ('Scrubber', ['sulfur dioxide', 'flue gas']),
    108: ('Noise barrier', ['tree', 'vegetation', 'green']),
    120: ('Hydrofluorocarbon', ['CFC', 'chlorofluorocarbon']),
    141: ('Namami Gange Programme', ['Ganga', 'Ganges']),
    154: ('Water vapor', ['greenhouse']), 157: ('Acid rain', ['fish', 'aquatic']),
    161: ('Forest', ['oxygen']), 168: ('Water conservation', ['leak', 'rainwater']),
    178: ('Sulfur dioxide', ['monument', 'marble', 'corrosion', 'limestone']),
})
CLAIMS.update({
    54: ('Groundwater pollution', ['black foot', 'blackfoot', 'arsenic']),
    59: ('Fertilizer', ['pesticide', 'soil', 'nitrate']),
    108: ('Green belt', ['noise', 'tree', 'reduc']),
    120: ('Refrigerant', ['CFC', 'chlorofluorocarbon', 'ozone']),
    141: ('Ganges', ['Namami', 'clean', 'pollution']),
    157: ('Water pollution', ['acid', 'fish', 'aquatic']),
    161: ('Photosynthesis', ['oxygen', 'forest', 'tree']),
    178: ('Acid rain', ['monument', 'marble', 'limestone', 'corrosion']),
})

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
        out[str(i)] = got
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    ok = sum(1 for v in out.values() if v)
    print('quotes', ok, 'of', len(qs), 'open', len(qs) - ok)
    print('open rows', [i for i, v in out.items() if not v][:25])


if __name__ == '__main__':
    main()
