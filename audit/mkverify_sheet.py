"""Build a verified sheet for one question file.

Rows listed in a confirmed module (--confirmed mod:rows) get verdict "confirmed" and the
source they carry; every other row is recorded as unconfirmed with the note supplied.
"""

import argparse
import importlib
import json
import os
import sys


def answer_text(q):
    opts = q['options']
    key = q['correct']
    label = chr(65 + key)
    return f"{label}. {opts[key]['en']}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', required=True)
    ap.add_argument('--batch', required=True)
    ap.add_argument('--note', required=True)
    ap.add_argument('--mode', required=True)
    ap.add_argument('--status', required=True)
    ap.add_argument('--confirmed', default='')
    ap.add_argument('--out', required=True)
    args = ap.parse_args()

    qs = json.load(open(args.file, encoding='utf8'))
    conf = {}
    if args.confirmed:
        mod_name, _, rows = args.confirmed.partition(':')
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        conf = importlib.import_module(mod_name).SOURCE
        if rows:
            keep = {int(x) for x in rows.split(',')}
            conf = {k: v for k, v in conf.items() if k in keep}

    rows, conf_list, unc_list = [], [], []
    for i, q in enumerate(qs):
        row = {
            'q': i,
            'question': q['q']['en'],
            'answer': answer_text(q),
            'source': {'title': '', 'url': '', 'quote': ''},
            'verdict': 'unconfirmed',
            'note': args.note,
        }
        if i in conf:
            row['source'] = conf[i]
            row['verdict'] = 'confirmed'
            row['note'] = 'claim checked against the quoted source'
            conf_list.append({'q': i, 'question': row['question'], 'answer': row['answer'],
                              'source': row['source']})
        else:
            unc_list.append(i)
        rows.append(row)

    out = {
        'batch': args.batch,
        'date': '2026-12-31',
        'file': args.file,
        'count': len(qs),
        'status': args.status,
        'mode': args.mode,
        'questions': rows,
        'confirmed': conf_list,
        'corrections': [],
        'summary': {'rows': len(qs), 'page_confirmed': len(conf_list), 'row_only': 0,
                    'unverified_owner': len(unc_list)},
        'unconfirmed': unc_list,
        'limitation': 'Rows recorded as unconfirmed carry a verdict, a note and deliberately no quote.',
        'coverage': f'{len(qs)} of {len(qs)} rows carry a verdict; {len(conf_list)} confirmed with a quote, {len(unc_list)} unconfirmed.',
    }
    n_conf = len(conf_list)
    with open(args.out, 'w', encoding='utf8') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f'{args.out}: {len(qs)} rows, {n_conf} confirmed, {len(qs)-n_conf} unconfirmed')


if __name__ == '__main__':
    main()
