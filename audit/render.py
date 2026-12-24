"""Write a question file back in the exact style it already uses.

Two styles live in data/: most files print every option object on its own lines, but a large group prints short
options inline as `{ "en": "15%", "as": "15%" }`. A plain json.dumps cannot produce the second shape, so this module
renders it by dumping sentinels and substituting the inline objects afterwards.

detect_style() reads the file as it stands in git HEAD; render() then reproduces it byte for byte.
"""

import json
import re
import subprocess

INLINE = re.compile(r'^\s*\{ "en": ', re.M)


def head_text(path):
    try:
        return subprocess.check_output(['git', 'show', f'HEAD:{path}'],
                                       stderr=subprocess.DEVNULL).decode('utf8')
    except Exception:
        return None


def detect_style(path):
    """(inline_options, trailing_newline) as the file stands in git HEAD."""
    text = head_text(path)
    if not text:
        return False, True
    return bool(INLINE.search(text)), text.endswith('\n')


def _sentinel_pass(doc):
    """Copy of doc with every option object replaced by a unique string token."""
    tokens = {}

    def walk(node, in_options=False):
        if isinstance(node, list):
            return [walk(v, in_options) for v in node]
        if isinstance(node, dict):
            keys = list(node)
            if in_options and keys == ['en', 'as']:
                token = f'@@OPT{len(tokens)}@@'
                tokens[token] = ('{ "en": %s, "as": %s }'
                                 % (json.dumps(node['en'], ensure_ascii=False),
                                    json.dumps(node['as'], ensure_ascii=False)))
                return token
            return {k: walk(v, k == 'options') for k, v in node.items()}
        return node

    return walk(doc), tokens


def render(doc, inline_options=False, trailing_newline=True):
    if not inline_options:
        out = json.dumps(doc, ensure_ascii=False, indent=2)
    else:
        stub, tokens = _sentinel_pass(doc)
        out = json.dumps(stub, ensure_ascii=False, indent=2)
        for token, inline in tokens.items():
            out = out.replace(json.dumps(token), inline)
    return out + ('\n' if trailing_newline else '')


def save(path, doc):
    """Write doc back to path, keeping the style the file had in git HEAD."""
    inline, newline = detect_style(path)
    with open(path, 'w', encoding='utf8') as fh:
        fh.write(render(doc, inline, newline))
    return inline, newline
