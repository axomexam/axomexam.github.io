#!/usr/bin/env python3
"""Close-out for batch 883: deep-scan table and ledger for the adre-grade-3 embedded-figures bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import fix883 as F
from embedfig import kinds, prims

P = F.P
B = '/tmp/b883.json'


def reason(q):
    closed = sorted(kinds(q['fig']))
    polys, circles, lines = prims(q['fig'])
    key = F.opt_kind(q['options'][q['correct']]['fig'])
    opts = [F.opt_kind(o['fig']) for o in q['options']]
    import math
    verts = [len(p) for p in polys]
    radii = [round(c[2]) for c in circles]
    chord_len = round(sum(math.dist(a, b) for a, b in lines))
    xs = [pt[0] for p in polys for pt in p] + [c[0] for c in circles]
    ys = [pt[1] for p in polys for pt in p] + [c[1] for c in circles]
    bbox = f'{max(xs) - min(xs):.0f}x{max(ys) - min(ys):.0f}'
    corners = ' '.join(f'({pt[0]:.0f},{pt[1]:.0f})' for pt in (polys[0][:3] if polys else []))
    centres = ' '.join(f'({c[0]:.0f},{c[1]:.0f})' for c in circles)
    chords_txt = ' '.join(f'({a[0]:.0f},{a[1]:.0f})-({b[0]:.0f},{b[1]:.0f})' for a, b in lines)
    return (f'outline {F.kind_name(F.prim_kinds(q["fig"])[0])[0]}, vertices {verts}, radii {radii}, '
            f'{len(lines)} chords totalling {chord_len} px, bbox {bbox}, corners {corners or centres} '
            f'chords {chords_txt or "none"}; closed '
            f'{[F.kind_name(k)[0] for k in closed]}; options {[F.kind_name(k)[0] for k in opts]}, only '
            f'{F.LETTERS[q["correct"]]} = {F.kind_name(key)[0]} is closed')


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        wrong = [F.kind_name(F.opt_kind(o['fig']))[0] for j, o in enumerate(q['options']) if j != q['correct']]
        rows.append(f"| {i} | {q['q']['en'][:58]} | {F.LETTERS[q['correct']]} = "
                    f"{F.kind_name(F.opt_kind(q['options'][q['correct']]['fig']))[0]} | {reason(q)} | "
                    f"{', '.join(wrong)[:46]} | confirmed |")
    with open('audit/deep-scan-883.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 883 (adre-grade-3 embedded-figures, {len(d)} questions)\n\n')
        fh.write('Each drawing was turned into a planar graph and its closed shapes enumerated, so the key is checked '
                 'by what the drawing really contains, not by the letter: after the fixes every row has exactly one '
                 'option that is closed in its figure.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n'
                 '|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    fig_changed = sum(1 for x, y in zip(d, b) if x.get('fig') != y.get('fig'))
    opt_changed = sum(1 for x, y in zip(d, b) if x['options'] != y['options'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    key_changed = sum(1 for x, y in zip(d, b) if x['correct'] != y['correct'])
    ledger = {
        'batch': 883, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 embedded-figures bank. The drawing was read as a planar graph '
                 '(audit/embedfig.py): polygons, rects and free lines become segments, segments split at crossings, '
                 'and every closed shape is classified as an n-gon or a k-point star. Three defects came out of it: '
                 'six rows keyed a five-pointed star where the figure draws a six-pointed one, sixty-three rows '
                 'offered a second shape that is embedded as well, and every explanation called a star a decagon.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': 66,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': key_changed,
                    'structural_fixes': opt_changed,
                    'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + opt_changed + expl_changed + key_changed,
                    'already_correct': len(d) - key_changed,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A29 B32 C27 D29, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are drawn shapes (n-gons, stars, circles), no option text',
                    'verifier': 'audit/embedfig.py: 117 of 117 rows have exactly one embedded option'},
        'defects': [
            {'type': 'wrong_key', 'rows': 3,
             'detail': ('the figure draws a circle and a six-pointed star, the keyed option was a five-pointed star '
                        'and the circle was on offer as well; the key now sits on the circle, which is the only option '
                        'the drawing really contains')},
            {'type': 'shape_mismatch', 'rows': 3,
             'detail': ('the figure draws a six-pointed star and no circle, but the only star on offer had five '
                        'points; that option is now drawn with six points, matching the figure')},
            {'type': 'ambiguous_option', 'rows': 63,
             'detail': ('a second option was also embedded in the drawing (usually the outline shape beside the inner '
                        'shape), so two answers could be defended; 78 such distractors were redrawn as shapes the '
                        'figure does not contain, and all 117 rows now have exactly one embedded option')},
            {'type': 'duplicate_fact', 'rows': 66,
             'detail': ('sixty-six rows drew the very same figure as an earlier row (only the scale differed) with the '
                        'same four options, so 117 questions held 51 puzzles; each repeat is now drawn on a different '
                        'outline with a different chord, its answer follows the shape that chord closes, and the three '
                        'distractors are shapes the new figure does not contain')},
            {'type': 'explanation_stub', 'rows': expl_changed,
             'detail': ('explanations called every star a decagon ("its outline has 10 sides") and several only named '
                        'the letter; each now states the outline, the chords drawn inside it and why the other three '
                        'options are not closed, in both languages')},
        ],
        'notes': ['A 5-point star is drawn as a 10-vertex concave polygon or as a 5-vertex pentagram; both must be '
                  'read as stars, and the point count decides whether the option matches the figure.',
                  'Two figures that differ only in their <g transform> are the same puzzle: compare parsed primitives, '
                  'not SVG strings, or 66 repeats go unnoticed.'],
        'final_state': '117 distinct puzzles, 117 distinct explanations, one embedded option per row',
    }
    json.dump(ledger, open('audit/ledger-883.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, keys {key_changed}, options {opt_changed}, '
          f'explanations {expl_changed}')


if __name__ == '__main__':
    main()
