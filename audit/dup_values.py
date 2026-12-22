# -*- coding: utf-8 -*-
"""Flag options inside one question that carry the same VALUE in different words.

`crosscheck.py F` only compares option TEXT, so `1/2` beside `2/4`, or `25/100`
beside `1/4`, passes it while giving the student two correct answers.
Usage: python3 audit/dup_values.py [file ...]   (no file = every audited maths file)
"""
import json, glob, re, sys
from fractions import Fraction as Fr

CUR = r'(?:rs\.?|inr|rupees?|taka|টকা)'
UNIT = r'(?:km|kms|kilometres?|m|metres?|cm|mm|kg|kgs?|g|grams?|litres?|l|hours?|hrs?|minutes?|mins?|seconds?|secs?|years?|yrs?|months?|days?|degrees?|°|paise?|items?|students?|men|workers?|coins?)'

def value(text):
    """Numeric value of an option, or None if it is not a pure number."""
    t = text.strip().lower().replace('\u2013', '-').replace('\u2014', '-')
    t = re.sub(CUR, '', t).strip()
    t = re.sub(r'\b' + UNIT + r'\.?\s*$', '', t).strip()
    pct = t.endswith('%')
    if pct:
        t = t[:-1].strip()
    t = t.replace('\\', '/')
    surd = re.fullmatch(r'(\d*)\s*√\s*(\d+)\s*(?:/\s*(\d+))?', t)
    if surd:
        coef = int(surd.group(1) or 1) * Fr(1)
        v = coef * Fr(0)            # placeholder, replaced below
        try:
            from decimal import Decimal
            root = Decimal(int(surd.group(2))).sqrt()
        except Exception:
            return None
        den = int(surd.group(3)) if surd.group(3) else 1
        return ('surd', round(float(coef) * float(root) / den, 6))
    m = re.fullmatch(r'√\s*(\d+)\s*/\s*(\d+)', t)
    if m:
        try:
            from decimal import Decimal
            return ('surd', round(float(Decimal(int(m.group(1))).sqrt()) / int(m.group(2)), 6))
        except Exception:
            return None
    m = re.fullmatch(r'(-?\d+)\s+(\d+)\s*/\s*(\d+)', t)          # 5 1/4
    if m:
        whole, num, den = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if den == 0:
            return None
        v = Fr(abs(whole)) + Fr(num, den)
        v = -v if whole < 0 else v
    else:
        m = re.fullmatch(r'(-?\d+)\s*/\s*(\d+)', t)               # 31/6
        if m:
            if int(m.group(2)) == 0:
                return None
            v = Fr(int(m.group(1)), int(m.group(2)))
        else:
            t2 = t.replace(',', '').replace(' ', '')
            try:
                v = Fr(t2)
            except (ValueError, ZeroDivisionError):
                return None
    return v / 100 if pct else v

def scan(path):
    out = []
    data = json.load(open(path, encoding='utf8'))
    if not isinstance(data, list):
        return out
    for i, q in enumerate(data):
        opts = q.get('options') or []
        if len(opts) < 2:
            continue
        vals = {}
        for o in opts:
            v = value(o['en'])
            if v is not None:
                vals.setdefault(v, []).append(o['en'])
        stem = (q.get('q') or q.get('question') or {}).get('en', '')
        form = re.search(r'simplest|lowest|simplif', stem.lower()) is not None
        for v, texts in vals.items():
            if len(texts) > 1:
                key = opts[q['correct']]['en']
                # A stem that asks for the simplest or lowest form makes the
                # unsimplified version a deliberate distractor, not a second answer.
                verdict = 'form-only distractor (stem asks for simplest/lowest form)' if form and len(texts) == 2 else 'DEFECT'
                out.append({'q': i, 'options': [o['en'] for o in opts], 'key': key,
                            'equal': texts, 'hits_key': key in texts, 'verdict': verdict})
    return out

def main(paths):
    if not paths:
        paths = sorted(set(glob.glob('data/exams/**/elementary-mathematics/*/question-001.json', recursive=True)
                          + glob.glob('data/exams/**/mathematics/*/question-001.json', recursive=True)
                          + glob.glob('data/exams/**/numerical-aptitude/*/question-001.json', recursive=True)))
    total = 0
    keydup = 0
    for p in paths:
        try:
            hits = scan(p)
        except Exception as exc:                     # pragma: no cover
            print(f'{p}: cannot scan ({exc})')
            continue
        for h in hits:
            if h['verdict'] == 'DEFECT':
                total += 1
                keydup += h['hits_key']
            mark = 'KEY DUPLICATED' if h['hits_key'] else 'two equal distractors'
            print(f'{p}\n    Q{h["q"]}  {h["options"]}  key={h["key"]}  equal={h["equal"]}  -> {mark}: {h["verdict"]}')
    print(f'\n{hits and ""}TOTAL {total} question(s) with equal-valued options, {keydup} where the key is one of them')
    return total, keydup

if __name__ == '__main__':
    main(sys.argv[1:])
