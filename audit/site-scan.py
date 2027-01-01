#!/usr/bin/env python3
"""Run the row checks over every question file and print one summary."""

import collections
import glob
import json
import sys

sys.path.insert(0, 'audit')
import audit_file
import crosscheck

files = sorted(glob.glob('data/exams/**/question-*.json', recursive=True))
rows = 0
bad_rows = 0
bad_files = collections.Counter()
flags = collections.Counter()
flag_rows = []
issues_by_file = []

for path in files:
    qs = json.load(open(path, encoding='utf8'))
    rows += len(qs)
    bad = [(i, audit_file.audit_question(q)) for i, q in enumerate(qs) if audit_file.audit_question(q)]
    cf = crosscheck.check_file(path)
    for rule, idx, detail in cf:
        flags[rule] += 1
        flag_rows.append((rule, path, idx, detail))
    if bad or cf:
        issues_by_file.append((path, len(qs), len(bad), collections.Counter(r for r, _, _ in cf)))
    bad_rows += len(bad)
    bad_files[path] += len(bad)

print('files scanned', len(files))
print('rows scanned', rows)
print('rows failing audit_file', bad_rows)
print('crosscheck flags', dict(flags))
print('files with an issue', len(issues_by_file))
for path, n, nb, c in sorted(issues_by_file, key=lambda x: -(x[2] + sum(x[3].values())))[:25]:
    print(' ', path, n, 'audit', nb, 'cross', dict(c))
for rule, path, idx, detail in flag_rows[:25]:
    print('  flag', rule, path, idx, detail)
