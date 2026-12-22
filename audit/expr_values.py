# -*- coding: utf-8 -*-
"""Flag options that carry the same VALUE under different names.

`crosscheck.py` compares option TEXT and `dup_values.py` compares plain numbers.
Neither sees that `sin 45 degrees` and `cos 45 degrees` are the same number
(1/sqrt 2), or that `1/sqrt(2)` and `sqrt(2)/2` are equal. That leaves a second
correct answer on the page, which is a wrong answer from the student's side.

Usage: python3 audit/expr_values.py [file ...]
"""
import json, math, re, sys, glob

TRIG = {'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
        'cosec': lambda a: 1/math.sin(a), 'sec': lambda a: 1/math.cos(a),
        'cot': lambda a: 1/math.tan(a)}

def value(text):
    t = text.strip().lower()
    t = t.replace('degrees', '').replace('degree', '').replace('°', '').strip()
    t = t.replace('√', 'sqrt')
    m = re.fullmatch(r'(sin|cos|tan|cosec|sec|cot)\s*\(?\s*(\d+(?:\.\d+)?)\s*\)?', t)
    if m:
        fn, ang = m.group(1), float(m.group(2))
        try:
            return round(TRIG[fn](math.radians(ang)), 9)
        except ZeroDivisionError:
            return None
    # sqrt forms: sqrt(3)/2, 2sqrt(3), 1/sqrt(2), sqrt(2)/2, 3/sqrt(3)
    m = re.fullmatch(r'(\d*)\s*sqrt\((\d+)\)\s*/\s*(\d+)', t)
    if m:
        coef = int(m.group(1) or 1); return round(coef*math.sqrt(int(m.group(2)))/int(m.group(3)), 9)
    m = re.fullmatch(r'(\d+)\s*/\s*sqrt\((\d+)\)', t)
    if m:
        return round(int(m.group(1))/math.sqrt(int(m.group(2))), 9)
    m = re.fullmatch(r'sqrt\((\d+)\)\s*/\s*(\d+)', t)
    if m:
        return round(math.sqrt(int(m.group(1)))/int(m.group(2)), 9)
    m = re.fullmatch(r'(\d*)\s*sqrt\((\d+)\)', t)
    if m:
        return round(int(m.group(1) or 1)*math.sqrt(int(m.group(2))), 9)
    m = re.fullmatch(r'(\d+)\s*/\s*(\d+)', t)
    if m:
        return round(int(m.group(1))/int(m.group(2)), 9)
    m = re.fullmatch(r'-?\d+(?:\.\d+)?', t)
    if m:
        return round(float(t), 9)
    return None

FORM = re.compile(r'simplif|simplest|lowest terms|lowest form|reduced form', re.I)

def scan(path):
    data = json.load(open(path, encoding='utf8'))
    if not isinstance(data, list):
        return []
    out = []
    for i, q in enumerate(data):
        opts = q.get('options') or []
        if len(opts) < 2:
            continue
        vals = {}
        for o in opts:
            v = value(o['en'])
            if v is not None:
                vals.setdefault(v, []).append(o['en'])
        for v, texts in vals.items():
            if len(texts) > 1:
                stem = (q.get('q') or {}).get('en', '')
                if FORM.search(stem):
                    # a "simplest form" stem is allowed to hold the unsimplified twin
                    continue
                out.append({'q': i, 'options': [o['en'] for o in opts],
                            'key': opts[q['correct']]['en'], 'equal': texts, 'value': v,
                            'hits_key': opts[q['correct']]['en'] in texts})
    return out

def main(paths):
    if not paths:
        paths = sorted(glob.glob('data/**/*.json', recursive=True))
    n = flagged = 0
    for p in paths:
        try:
            hits = scan(p)
        except Exception:
            continue
        for h in hits:
            n += 1
            flagged += h['hits_key']
            print(f"{p}\n    Q{h['q']}  {h['options']}  key={h['key']}  equal={h['equal']} -> "
                  f"{'KEY DUPLICATED' if h['hits_key'] else 'two equal distractors'}")
    print(f'\nTOTAL {n} question(s) with equal-valued options, {flagged} where the key is one of them')
    return n

if __name__ == '__main__':
    main(sys.argv[1:])
