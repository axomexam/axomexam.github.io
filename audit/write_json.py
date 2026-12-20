#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""axomexam — audit/write_json.py

Write a question file back without touching its format.

The prerendered pages and the crawler read these files, so key order, indent,
escaping and the trailing newline must stay exactly as they were.

    import sys
    sys.path.insert(0, 'audit')
    from write_json import write

    doc = json.load(open(path, encoding='utf8'))
    doc['questions'][0]['explanation']['en'] = '...'
    write(path, doc)
"""

import json
import re


def write(path, doc):
    with open(path, encoding='utf8') as fh:
        old = fh.read()
    m = re.search(r'\n( +)"', old)
    indent = 2 if old.lstrip().startswith('[') else (len(m.group(1)) if m else 2)
    out = json.dumps(doc, ensure_ascii=False, indent=indent)
    if old.endswith('\n'):
        out += '\n'
    with open(path, 'w', encoding='utf8') as fh:
        fh.write(out)
