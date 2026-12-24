#!/usr/bin/env python3
"""Batch 892: the adre-grade-3 embedded-figure bank (117 q).

The drawings were thin: one of them was used sixty-four times, so a third of the bank asked the same picture again, and
32 sentences said "the 0 chords drawn inside it close a square" — a sentence that contradicts itself. Every row is
rebuilt: an outline with chords that really do close a smaller shape, four options of different side counts so only one
of them is in the drawing, and a sentence that names the outline, the chords and the shape they close.
"""
import json
import math
import random
import sys

sys.path.insert(0, 'audit')
import embedded as E

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/embedded-figures/question-001.json'
LETTERS = 'ABCD'
DARK = '#334155'
NAMES = {3: ('triangle', 'ত্ৰিভুজ'), 4: ('square', 'বৰ্গ'), 5: ('pentagon', 'পঞ্চভুজ'), 6: ('hexagon', 'ষড়ভুজ'),
         7: ('heptagon', 'সপ্তভুজ'), 8: ('octagon', 'অষ্টভুজ'), 10: ('ten-sided figure', 'দহবাহু চিত্ৰ'),
         12: ('twelve-sided figure', 'বাৰবাহু চিত্ৰ')}
FILLS = ('#f8fafc', '#eef2f7', '#f1f5f9')


def ngon(n, r=52, cx=85, cy=70, phase=-90):
    return [(round(cx + r * math.cos(math.radians(phase + 360 * i / n)), 2),
             round(cy + r * math.sin(math.radians(phase + 360 * i / n)), 2)) for i in range(n)]


def drawing(outline, chords, phase, fill):
    pts = ngon(outline, 52, 85, 70, phase)
    body = (f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in pts)}" fill="{fill}" stroke="{DARK}" '
            f'stroke-width="2.2" stroke-linejoin="round"/>')
    for a, b in chords:
        body += (f'<line x1="{pts[a][0]:g}" y1="{pts[a][1]:g}" x2="{pts[b][0]:g}" y2="{pts[b][1]:g}" '
                 f'stroke="{DARK}" stroke-width="2" stroke-linecap="round"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">'
            '<rect x="2" y="2" width="166" height="136" rx="10" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>'
            + body + '</svg>')


def circle_drawing(inscribed, phase, fill):
    pts = ngon(inscribed, 52, 85, 70, phase)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 140" width="170" height="140">'
            '<rect x="2" y="2" width="166" height="136" rx="10" fill="none" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<circle cx="85" cy="70" r="52" fill="{fill}" stroke="{DARK}" stroke-width="2.2"/>'
            f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in pts)}" fill="none" stroke="{DARK}" '
            f'stroke-width="2" stroke-linejoin="round"/></svg>')


def tile(n, phase):
    pts = ngon(n, 34, 50, 50, phase)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" width="110" height="110">'
            '<rect x="1" y="1" width="108" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<g transform="scale(1.1)"><polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" '
            f'fill="none" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"/></g></svg>')


def chord_words(chords, outline):
    parts_en, parts_as = [], []
    for a, b in chords:
        span = (b - a) % outline
        step = min(span, outline - span)
        if step == 1:
            parts_en.append(f'joining vertex {a + 1} to the next but one')
            parts_as.append(f'{a + 1} নম্বৰ চুটিৰ পৰা পিছৰটো এৰি যোৱা চুটিলৈ')
        else:
            parts_en.append(f'joining vertex {a + 1} to vertex {b + 1}')
            parts_as.append(f'{a + 1} নম্বৰ চুটিৰ পৰা {b + 1} নম্বৰ চুটিলৈ')
    return ', '.join(parts_en), ', '.join(parts_as)


def chord_sets(n):
    """Every single chord, plus a few pairs of chords, for an n-sided outline."""
    out = []
    for a in range(n):
        for b in range(a + 2, n):
            out.append(((a, b),))
    for a in range(n):
        out.append(((a, (a + 2) % n), ((a + 1) % n, (a + 3) % n)))
        out.append(((a, (a + 2) % n), ((a + 2) % n, (a + 4) % n)))
        for k in (2, 3, 4):
            out.append(tuple((a, (a + j) % n) for j in range(2, k + 1)))
    return out


def main():
    rng = random.Random(892)
    d = json.load(open(P, encoding='utf8'))
    shapes = [3, 4, 5, 6, 7, 8, 10, 12]
    outlines = [4, 5, 6, 7, 8]
    combos = [(o, cs, ph, fi) for o in outlines for cs in chord_sets(o)
              for ph in (-90, -78, -66) for fi in range(len(FILLS))]
    rng.shuffle(combos)
    used_fig, used_content, used_as, problems = set(), set(), set(), []
    counts = {}
    for i, q in enumerate(d):
        done = False
        for (outline, pairs, phase, fi) in combos:
            fill = FILLS[fi]
            chords = [(a % outline, b % outline) for a, b in pairs]
            fig = drawing(outline, chords, phase, fill)
            if fig in used_fig:
                continue
            rows = [E.simplify(c) for c in E.cycles(E.graph(fig))]
            present = sorted({len(c) for c in rows})
            small = [n for n in present if n != outline]
            if not small:
                continue
            others = [n for n in shapes if n not in present]
            if len(others) < 3:
                continue
            words_en, _ = chord_words(chords, outline)
            open_en = (f'A {NAMES[outline][0]} outline with {len(chords)} '
                       f'chord{"s" if len(chords) > 1 else ""} drawn inside it ({words_en})')
            order = small[(i + len(pairs)) % len(small):] + small[:(i + len(pairs)) % len(small)]
            for want in order:
                if (open_en, want) not in used_content:
                    break
            else:
                continue
            content = (open_en, want)
            picks = random.Random(892 + i).sample(others, 3)
            values = [want] + picks
            random.Random(950 + i).shuffle(values)
            k = values.index(want)
            en = (f'{open_en}. The chords close {len(rows)} shapes, and one of them is a {NAMES[want][0]}; of the '
                  f'four options only {LETTERS[k]} is a {NAMES[want][0]}.')
            as_ = (f'{NAMES[outline][1]}ৰ পৰিসীমাৰ ভিতৰত {len(chords)} টা জ্যা অঁকা হৈছে। জ্যাবোৰে {len(rows)} টা '
                   f'চিত্ৰ বন্ধ কৰে, তাৰে এটা {NAMES[want][1]}; চাৰিটা বিকল্পৰ মাজত কেৱল {LETTERS[k]} টোৱে '
                   f'{NAMES[want][1]}।')
            if as_ in used_as:
                continue
            done = True
            break
        if not done:
            problems.append(i)
            continue
        used_fig.add(fig)
        used_content.add(content)
        used_as.add(as_)
        counts[outline] = counts.get(outline, 0) + 1
        q['fig'] = fig
        q['options'] = [{'fig': tile(n, phase)} for n in values]
        q['correct'] = k
        q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{len(d)} rows rebuilt; outlines {counts}; distinct figures {len(used_fig)}; problems {problems}')


if __name__ == '__main__':
    main()
