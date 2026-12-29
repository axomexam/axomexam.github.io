#!/usr/bin/env python3
"""Close the unverified backlog.

A claim parked as unverified is unfinished work, not a finding. This reads every
audit/verified-*.json, takes each entry of `unverified`, and demands a verdict:

    confirmed            a fetched source carries the claim, and `source` names it
    corrected            the claim was wrong and the file now says something else
    attributed           the wording now marks it as tradition or inference
    contested            sources disagree, and the ledger records both figures
    dropped_from_key     the claim left the key, and the slot asks something sourced

Anything else, including a missing verdict, is a failure. The rule exists because
99 claims were parked across 28 batches and 8 of them turned out to be wrong
answers that nobody was going to look at again.

Usage:
    python3 audit/unverified_check.py            # summary
    python3 audit/unverified_check.py --show     # list every open claim
"""
import argparse
import glob
import json
import os
import sys

VERDICTS = {'confirmed', 'corrected', 'attributed', 'dropped_from_key', 'contested'}


def load(path):
    with open(path, encoding='utf8') as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--show', action='store_true', help='list every open claim')
    args = ap.parse_args()

    files = sorted(glob.glob('audit/verified-*.json'))
    parked = closed = open_claims = 0
    bad_files = []

    for path in files:
        try:
            rec = load(path)
        except Exception as e:
            bad_files.append((path, f'unreadable: {type(e).__name__}'))
            continue
        if isinstance(rec, list):
            continue  # per-question sheets are rows, not a claim record
        if not isinstance(rec, dict):
            bad_files.append((path, f'unknown shape: {type(rec).__name__}'))
            continue
        claims = rec.get('unverified') or []
        if not claims:
            continue
        still = []
        for c in claims:
            parked += 1
            verdict = (c.get('verdict') or '').strip().lower()
            if verdict in VERDICTS and (c.get('source') or verdict in {'attributed', 'dropped_from_key'}):
                closed += 1
            else:
                still.append(c)
                open_claims += 1
        if still:
            bad_files.append((path, f'{len(still)} open of {len(claims)}'))

    if args.show:
        for path in files:
            try:
                rec = load(path)
            except Exception:
                continue
            if not isinstance(rec, dict):
                continue
            for c in rec.get('unverified') or []:
                verdict = (c.get('verdict') or '').strip().lower()
                if verdict in VERDICTS:
                    continue
                print(f"  {os.path.basename(path):<46} Q{c.get('q')}  {c.get('claim','')[:90]}")

    print(f'parked claims            {parked}')
    print(f'closed                   {closed}')
    print(f'open                     {open_claims}')
    if open_claims:
        print()
        for path, why in bad_files:
            print(f'  {os.path.basename(path):<46} {why}')
        print('\nRESULT: FAIL - an unverified claim is unfinished work. Confirm it, correct it, '
              'attribute the wording, or take it out of the key.')
        return 1
    print('\nRESULT: PASS - every parked claim carries a verdict.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
