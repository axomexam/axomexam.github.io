#!/usr/bin/env python3
"""Describe each pattern cell in words and explain the missing cell from the rule that holds."""
import collections
import json
import re
import sys

sys.path.insert(0, 'audit')
import figlib as F

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/pattern-completion/question-001.json'
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'
OUT = {}
SHAPE = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon'}
SHAPE_AS = {3: 'ত্ৰিভুজ', 4: 'বৰ্গ', 5: 'পঞ্চভুজ', 6: 'ষড়ভুজ'}


def describe(el):
    """(english, assamese) description of one cell or option group."""
    rot = None
    shapes = []
    for child in el:
        node = child
        tr = node.get('transform') or ''
        m = re.match(r'rotate\((-?[\d.]+)', tr)
        if m:
            rot = int(float(m.group(1)))
            node = list(node)[0] if len(node) else node
        for sh in ([node] if node.tag.endswith(('polygon', 'circle', 'rect', 'path', 'line')) else list(node)):
            shapes.append(sh)
    polys = [x for x in shapes if x.tag.endswith('polygon')]
    circles = [x for x in shapes if x.tag.endswith('circle')]
    parts_en, parts_as = [], []
    for p in polys:
        n = len(p.get('points', '').split())
        fill = 'filled' if (p.get('fill') or '') not in ('', 'none') else 'outline'
        parts_en.append(f'the {fill} {SHAPE.get(n, str(n) + "-sided")}')
        parts_as.append(f'{"ভৰোৱা" if fill == "filled" else "ৰেখাৰ"} {SHAPE_AS.get(n, str(n) + " বাহুৰ")}')
    if rot is not None:
        parts_en.append(f'turned {rot} degrees clockwise')
        parts_as.append(f'{rot} ডিগ্ৰী ঘড়ীৰ দিশে ঘূৰোৱা')
    if circles:
        parts_en.append(f'with {len(circles)} small circle{"s" if len(circles) > 1 else ""}')
        parts_as.append(f'আৰু {len(circles)} টা সৰু বৃত্ত')
    return ' '.join(parts_en), ' '.join(parts_as)


rows = []
for i, q in enumerate(qs):
    cells = F.grid(q['fig'])
    g = {(r, c): (None if d else F.content(e)) for r, c, d, e in cells}
    desc = {F.content(e): describe(e) for r, c, d, e in cells if not d}
    (rm, cm) = [k for k, v in g.items() if v is None][0]
    key = q['options'][q['correct']]['en']
    opts = [F.option_content(o['fig']) for o in q['options']]
    for j, o in enumerate(q['options']):
        desc.setdefault(opts[j], describe(F.ET.fromstring(o['fig']).find(F.NS + 'g')))

    cls_col = collections.defaultdict(set)
    cls_row = collections.defaultdict(set)
    cls_par = collections.defaultdict(set)
    for (r, c), v in g.items():
        if v is not None:
            cls_col[c].add(v)
            cls_row[r].add(v)
            cls_par[(r + c) % 2].add(v)

    if all(len(s) == 1 for s in cls_col.values()) and len(cls_col) == 3:
        pred = next(iter(cls_col[cm]))
        rule = 'column'
        others = [c for c in range(3) if c != cm]
        col_desc = {c: desc[next(iter(cls_col[c]))] for c in others}
        pd, pa = desc[pred]
        head_en = ('Every cell in a column shows the same picture, so the column alone fixes the picture. '
                   + '; '.join(f'column {c + 1} shows {col_desc[c][0]}' for c in others)
                   + f'; and the other two cells of column {cm + 1} both show {pd}. The missing cell is at row '
                     f'{rm + 1}, column {cm + 1}, so it must show {pd}.')
        head_as = ('এটা স্তম্ভৰ প্ৰতিটো ঘৰত একেই ছবি থাকে, গতিকে ছবিটো স্তম্ভই নিৰ্ধাৰণ কৰে। '
                   + '; '.join(f'{c + 1} নম্বৰ স্তম্ভত {col_desc[c][1]}' for c in others)
                   + f'; {cm + 1} নম্বৰ স্তম্ভৰ বাকী দুটা ঘৰতো {pa}। অনুপস্থিত ঘৰটো {rm + 1} নম্বৰ শাৰী, '
                     f'{cm + 1} নম্বৰ স্তম্ভত, গতিকে তাত {pa} থাকিব।')
        why_en = []
        why_as = []
        for j, o in enumerate(opts):
            if j == q['correct']:
                continue
            d, da = desc[o]
            where = [c for c in others if o in cls_col[c]]
            if where:
                why_en.append(f'option {L[j]} — {d}, which is what column {where[0] + 1} shows')
                why_as.append(f'বিকল্প {L[j]} — {da}, যিটো {where[0] + 1} নম্বৰ স্তম্ভত থাকে')
            else:
                why_en.append(f'option {L[j]} — {d}, which no column of this grid shows')
                why_as.append(f'বিকল্প {L[j]} — {da}, যিটো এই জালিকাৰ কোনো স্তম্ভত নাই')
        tail_en = f'the missing cell is the one that repeats column {cm + 1}'
        tail_as = f'অনুপস্থিত ঘৰটোৱে {cm + 1} নম্বৰ স্তম্ভৰ ছবি পুনৰাবৃত্তি কৰে'
    else:
        pred = next(iter(cls_par[(rm + cm) % 2]))
        rule = 'parity'
        pd, pa = desc[pred]
        other = next(k for k in cls_par if k != (rm + cm) % 2)
        od, oa = desc[next(iter(cls_par[other]))]
        head_en = (f'The pictures alternate like a chessboard: the cells whose row and column have the same parity all '
                   f'show {pd}, and the cells where one is odd and the other even all show {od}. The missing cell sits '
                   f'at row {rm + 1}, column {cm + 1}, and its two numbers are '
                   f'{"both " + ("even" if rm % 2 == 0 else "odd") if (rm % 2) == (cm % 2) else "of different parity"}, '
                   f'so it must show {pd}.')
        head_as = (f'ছবিবোৰ দবাবোৰ্ডৰ দৰে পালি-পালি সলনি হয়: শাৰী আৰু স্তম্ভৰ সংখ্যা একে ধৰণৰ ঘৰবোৰত {pa} থাকে, '
                   f'আনবোৰত {oa} থাকে। অনুপস্থিত ঘৰটো {rm + 1} নম্বৰ শাৰী, {cm + 1} নম্বৰ স্তম্ভত, গতিকে তাত {pa} '
                   f'থাকিব।')
        why_en = []
        why_as = []
        for j, o in enumerate(opts):
            if j == q['correct']:
                continue
            d, da = desc[o]
            if o in cls_par[other]:
                why_en.append(f'option {L[j]} — {d}, which belongs to the cells of the other parity')
                why_as.append(f'বিকল্প {L[j]} — {da}, যিটো আন ধৰণৰ ঘৰবোৰৰ')
            else:
                why_en.append(f'option {L[j]} — {d}, which appears nowhere in the grid')
                why_as.append(f'বিকল্প {L[j]} — {da}, যিটো জালিকাত ক\'তো নাই')
        tail_en = f'the missing cell takes the picture of the {("even" if (rm + cm) % 2 == 0 else "odd")}-parity cells'
        tail_as = f'অনুপস্থিত ঘৰটোৱে {(rm + cm) % 2} ধৰণৰ ঘৰবোৰৰ ছবি লয়'

    en_out = (f'{head_en} The other choices are from elsewhere in the grid: {"; ".join(why_en)}. '
              f'Check: {tail_en}, so option {L[q["correct"]]} is the one to mark.')
    as_out = (f'{head_as} বাকী বাছনিবোৰ জালিকাৰ আন ঠাইৰ: {"; ".join(why_as)}। '
              f'পৰীক্ষা: {tail_as}, গতিকে {L[q["correct"]]} বাছনি কৰিব।')
    rows.append((i, rule, en_out, as_out))
    OUT[str(i)] = (en_out, as_out)

json.dump(OUT, open('audit/expl-pc-1363.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(rows), 'distinct', len({r[2] for r in rows}),
      'column', sum(1 for r in rows if r[1] == 'column'), 'parity', sum(1 for r in rows if r[1] == 'parity'))
for i in (0, 20, 45):
    print(i, '|', OUT[str(i)][0])
    print('   AS:', OUT[str(i)][1])
