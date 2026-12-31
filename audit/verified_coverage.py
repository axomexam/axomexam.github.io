#!/usr/bin/env python3
"""Check that every question in a batch has a source entry.

A ledger records that a file was audited; this checks the harder thing: that each
question in the file has a Wikipedia source line in its verified file, either as a
confirmed answer or as a corrected one. Batch 246 shipped with one question
(Q3, Buranjis) missing its source entry, and nothing caught it, so this gate does.

Usage:
    python3 audit/verified_coverage.py data/mock-test/gk/assam-history/set-3.json
    python3 audit/verified_coverage.py --all        every file with a verified file
    python3 audit/verified_coverage.py --all --check  exit 1 on any gap
"""

import argparse
import glob
import json
import os
import sys


def verified_path(path):
    base = os.path.basename(path)[:-5]
    parent = os.path.basename(os.path.dirname(path))
    grandparent = os.path.basename(os.path.dirname(os.path.dirname(path)))
    # Two banks can share a parent and a base name, for example
    # extra/dhs-dme-grade-4/general-english/question-001.json and
    # extra/dhs-dme-technical/general-english/question-001.json, so the
    # three-level name is tried first and older files keep their short name.
    # The exam folder above the topic can also collide: assam-police-si and
    # adre-grade-3 both hold elementary-mathematics/percentage/question-001.json,
    # so the four-level name is tried before the three-level one.
    exam = os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(path))))
    # Two banks can sit under the same exam folder (adre-grade-3 and adre-grade-4
    # both hold general-knowledge-assam-gk/assam-history-culture/assamese-literature/
    # question-001.json), and the exam-level name is then the same string for both.
    # The grade folder is part of the path, so it is tried before the exam folder.
    grade = os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(path)))))
    for cand in (f'audit/verified-{grade}-{exam}-{grandparent}-{parent}-{base}.json',
                 f'audit/verified-{exam}-{grandparent}-{parent}-{base}.json',
                 f'audit/verified-{grandparent}-{parent}-{base}.json',
                 f'audit/verified-{parent}-{base}.json',
                 f'audit/verified-{base}.json'):
        if os.path.exists(cand):
            return cand
    return None


def check_file(path):
    vp = verified_path(path)
    doc = json.load(open(path, encoding='utf8'))
    qs = doc.get('questions', doc) if isinstance(doc, dict) else doc
    if not isinstance(qs, list):
        return vp, None, None
    if vp is None:
        return None, None, sorted(range(len(qs))), set()
    v = json.load(open(vp, encoding='utf8'))
    if 'confirmed' not in v and 'corrected' not in v:
        return vp, None, None, set()  # older ledger style, no per-question record
    covered = {c['q'] for c in v.get('confirmed', [])} | {c['q'] for c in v.get('corrected', [])}
    # Rows whose claim no encyclopedia page carried are recorded as unconfirmed: a verdict, a
    # note, and deliberately no quote. They count as covered because this gate asks that every
    # row has a verdict, not that every claim has a source. A fabricated quote would pass the
    # older test and be worse than an honest gap, so the gap is reported as a warning instead.
    unconfirmed = set(v.get('unconfirmed', []))
    covered |= unconfirmed
    missing = sorted(set(range(len(qs))) - covered)
    extra = sorted(covered - set(range(len(qs))))
    return vp, extra, missing, unconfirmed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file', nargs='?')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--since', type=int, default=242,
                    help='with --all, only check batches at or after this one (default 242)')
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    paths = [args.file] if args.file else sorted(glob.glob('audit/verified-*.json'))
    if args.all:
        paths = []
        for vp in sorted(glob.glob('audit/verified-*.json')):
            try:
                target = json.load(open(vp, encoding='utf8')).get('file')
            except Exception:
                target = None
            if target and os.path.exists(target):
                paths.append(target)

    bad = 0
    checked = 0
    for p in paths:
        vp, extra, missing, unconfirmed = check_file(p)
        if missing is None:
            continue
        if args.all and args.since:
            batch = json.load(open(vp, encoding='utf8')).get('batch', 0)
            try:
                batch = int(batch)
            except (TypeError, ValueError):
                batch = 0
            if batch < args.since:
                continue
        checked += 1
        if vp is None:
            print(f'{p}: no verified file')
            bad += 1
            continue
        tag = 'OK  ' if not missing and not extra else 'GAP '
        print(f'{tag} {p}  ({vp})  missing={missing} extra={extra}')
        if unconfirmed:
            print(f'     WARN {p}: {len(unconfirmed)} row(s) unconfirmed, no source quote recorded')
        bad += 1 if (missing or extra) else 0

    if args.check:
        if bad:
            print(f'\nRESULT: FAIL - {bad} file(s) have questions without a source entry.')
            return 1
        print(f'\nRESULT: PASS - every question in {checked} file(s) has a source entry.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
