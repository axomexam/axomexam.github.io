#!/usr/bin/env python3
"""Rebuild only the Q&A portion of existing English and Assamese pages."""
import argparse
import html
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
# Also loaded via importlib by the backfill and search-index tools.
_spec = importlib.util.spec_from_file_location('question_links', Path(__file__).with_name('question_links.py'))
linked = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(linked)
CHECKPOINT = 'tools/question-sync-base.txt'
FAMILIES = 'content|trending-topics|exams|current-affairs|mock-test|exam-mock-sets'


def require(ok, why):
    if not ok:
        raise ValueError(why)


def local(name):
    p = ROOT / name
    require(p.resolve() == p.absolute() and ROOT in p.parents, f'Unsafe path {name}')
    return p


def read(name):
    return local(name).read_bytes().decode('utf-8')


def load(name):
    try:
        return json.loads(read(name))
    except (OSError, ValueError) as error:
        raise ValueError(f'{name}: {error}') from error


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args]).decode().strip()


def identifier(value):
    require(isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_-]+', value),
            f'Invalid identifier {value!r}')
    return value


def practice():
    """Follow the same flat/nested precedence as API.getTopic."""
    routes = {}
    for cat in load('data/categories.json')['categories']:
        category = identifier(cat['id'])
        if category == 'articles':
            continue
        for sub in cat.get('subcategories') or [None]:
            sid = identifier(sub['id']) if sub else ''
            parent = sub or cat
            for section in parent.get('sections') or [None]:
                section_id = identifier(section['id']) if section else ''
                topics = (section or parent).get('topics') or []
                for topic in topics or ([sub] if sub and not section else []):
                    slug = identifier(topic['id'])
                    path = '/'.join(filter(None, [category, sid, section_id, slug if topics else '']))
                    flat = f'data/content/{category}/{slug}.json'
                    nested = f'data/content/{category}/{sid}/{slug}.json'
                    file = flat
                    if cat.get('contentLayout') != 'flat' and sid and (slug != sid or not local(flat).is_file()):
                        if local(nested).is_file():
                            file = nested
                    require(file not in routes, 'Ambiguous mapping for ' + file)
                    routes[file] = 'topic/' + path
    return routes


def routes_for(files):
    """Resolve chapter, paper and extra-practice routes, including linked copies."""
    tasks, files = linked.routes(files, linked.mapping(ROOT))
    topics = None
    for f in sorted(set(files)):
        if not re.fullmatch(r'data/(?:' + FAMILIES + r')/.*\.json', f):
            continue
        if f.startswith('data/exam-mock-sets/extra/'):
            require(not re.search(r'/question-\d+\.json$', f), 'Register the extra bank in ' + linked.MANIFEST + ': ' + f)
            continue
        if f.startswith('data/content/articles/'):
            continue
        require(re.fullmatch(r'data/[\w/-]+\.json', f), f'Unexpected bank path {f}')
        family, rel = f[5:].split('/', 1)
        directory, _, leaf = rel.rpartition('/')
        slug = leaf[:-5]
        sources = [f]
        if family == 'content':
            if topics is None:
                topics = practice()
            require(f in topics, 'Unregistered topic ' + f)
            route = topics[f]
        elif family == 'trending-topics':
            route = 'topic/trending/' + identifier(slug)
        elif family in ('exams', 'current-affairs'):
            if not directory or (family == 'exams' and '/' not in directory):
                continue
            if not (leaf == 'index.json' or leaf.startswith('question-')):
                continue
            route = family + '/' + directory
            manifest = f'data/{route}/index.json'
            names = load(manifest).get('files', [])
            if leaf == 'index.json' and not names:
                # A hub is allowed to contain only child topics.
                if local(route + '/index.html').exists():
                    require(not CARD.search(read(route + '/index.html')), 'Empty manifest for ' + route)
                continue
            if not names:
                # A hub folder can also hold a bank that its manifest never lists; there is no
                # page to render it into, so it is skipped and reported rather than failed.
                print('skip: unlisted bank in hub folder ' + f, file=sys.stderr)
                continue
            require(isinstance(names, list) and names and
                    all(isinstance(n, str) and re.fullmatch(r'[\w-]+\.json', n) for n in names)
                    and len(names) == len(set(names)), 'Bad file list in ' + manifest)
            require(leaf == 'index.json' or leaf in names, 'Unlisted question file ' + f)
            sources = [f'data/{route}/{name}' for name in sorted(
                names, key=lambda n: [int(s) if s.isdigit() else s.lower() for s in re.split(r'(\d+)', n)])]
            if family == 'current-affairs':
                actual = {p.name for p in local('data/'+route).glob('*.json') if p.name != 'index.json'}
                require(actual == set(names), 'File list differs from Current Affairs directory ' + route)
        else:
            if leaf == 'index.json':
                continue
            require(re.fullmatch(r'set-\d+', slug), 'Unexpected mock set ' + f)
            section = 'mock-test' if family == 'mock-test' else 'exam-wise-mock-test'
            route = f'{section}/{directory}/{slug}'
        require(route not in tasks or tasks[route] == sources, 'Multiple sources for ' + route)
        tasks[route] = sources
    return tasks


# The existing non-verbal banks include inline diagrams and static span grids.
TAGS = set('svg rect line circle g polygon text polyline path ellipse div span'.split())
ATTRS = set(('fill stroke stroke-width width height x y x1 y1 x2 y2 viewBox cx cy r points '
             'stroke-linecap rx stroke-linejoin transform font-size text-anchor font-family font-weight '
             'role opacity aria-label vector-effect style aria-hidden stroke-dasharray dominant-baseline '
             'stroke-opacity d fill-opacity ry').split())


def figure(value):
    if not value:
        return ''
    require(isinstance(value, str) and '<!' not in value and '<?' not in value,
            'Unexpected figure markup')
    # A few historic figures omit only the outer SVG end tag.
    if value.startswith('<svg ') and not re.fullmatch(r'<svg\s[^>]+/>', value) and value.count('<svg ') == value.count('</svg>') + 1:
        value += '</svg>'
    element = ET.fromstring('<root>' + value + '</root>')
    for node in list(element.iter())[1:]:
        tag = node.tag.removeprefix('{http://www.w3.org/2000/svg}')
        require(tag in TAGS and node.attrib.keys() <= ATTRS, 'Unknown figure element or attribute')
        for key, v in node.attrib.items():
            require(not re.search(r'url\s*\(|expression\s*\(|javascript:|@import|\\', v, re.I),
                    'Unsupported figure attribute')
    return value


def lit(value):
    if isinstance(value, list):
        value = ' '.join(map(str, value))
    require(isinstance(value, (str, int, float)), 'Expected a text field')
    return str(value).strip()


def normalize(q, lang):
    def field(long, short):
        v = q.get(long+'_'+lang, q.get(long, q.get(short, '')))
        return lit(v.get(lang, '') if isinstance(v, dict) else v)

    stem = field('question', 'q')
    explanation = field('explanation', 'exp')
    raw = q.get('options', q.get('options_'+lang, []))
    if isinstance(raw, dict):
        raw = raw.get(lang, [])
    require(isinstance(raw, list), 'Invalid options')
    options = []
    for v in raw:
        text, svg = (v.get(lang, ''), v.get('fig')) if isinstance(v, dict) else (v, None)
        require(text is not None or svg, 'Missing option translation')
        options.append((lit(text or '') if text != 0 else '0', figure(svg)))
    require(stem and explanation, f'Missing {lang} question or explanation')
    if options:
        require(len(options) in (4, 5) and all(a or b for a, b in options), f'Incomplete {lang} choices')
        key = q.get('correct', q.get('correct_index', q.get('answer', q.get('a'))))
        if isinstance(key, str) and re.fullmatch(r'[A-Ea-e]', key.strip()):
            key = ord(key.strip().upper()) - 65
        require(type(key) is int and 0 <= key < len(options), 'Invalid option key')
        answer = options[key][0]
        label = chr(65+key)
    else:
        require('correct' not in q and 'correct_index' not in q, 'Key without options')
        answer, label = field('answer', 'a'), ''
        require(answer, 'Missing answer in ' + lang)
    return dict(stem=stem, options=options, answer=answer, label=label, explanation=explanation)


def questions(sources, documents=None, registry=None):
    rows = []
    for f in sources:
        obj = documents[f] if documents and f in documents else load(f)
        values = obj if isinstance(obj, list) else obj.get('questions', [obj])
        require(isinstance(values, list) and values, f'Missing or empty question array in {f}')
        if registry and f in registry:
            values = linked.standalone(values, registry[f], f)
        for n, q in enumerate(values, 1):
            try:
                row = {lang: normalize(q, lang) for lang in ('en', 'as')}
                require(len(row['en']['options']) == len(row['as']['options']), 'Different option counts')
                require(not q.get('table'), 'Table needs a renderer')
                row['figure'] = figure(q.get('fig'))
                row['source'] = q.get('source')
                rows.append(row)
            except (ValueError, AttributeError, TypeError, ET.ParseError) as err:
                raise ValueError(f'{f} row {n}: {err}') from err
    return rows


def esc(s):
    return html.escape(s, quote=True).replace('&#x27;', '&#39;')


def citation(value, lang):
    """Keep the per-question reference, including non-Wikipedia primary sources."""
    if not isinstance(value, str) or not re.match(r'^https?://', value, re.I):
        return ''
    require(not re.search(r'[\s\\\x00-\x1f]', value), 'Invalid source URL')
    parts = urlsplit(value)
    require(parts.hostname and parts.username is None, 'Invalid source host')
    wiki = parts.hostname == 'wikipedia.org' or parts.hostname.endswith('.wikipedia.org')
    label = ('ৱিকিপিডিয়া উৎস' if wiki else 'উৎস') if lang == 'as' else (
        'Wikipedia source' if wiki else 'Source')
    return ('<div style="font-size:0.78rem; color:#94a3b8; margin-top:2px;">'
            f'<a href="{esc(value)}" rel="noopener" target="_blank">{label}</a></div>')


def ambiguous(q, alt, text):
    labels = [v for v, _ in q['options']]
    other = [v for v, _ in alt['options']]
    return (text and labels.count(text) > 1 and all(labels) and all(other)
            and len(set(other)) == len(other))


def display_answer(row, lang):
    q = row[lang]
    if lang == 'as' and ambiguous(q, row['en'], q['answer']):
        return row['en']['answer'] + ' (' + q['answer'] + ')'
    return q['answer']


def card(row, lang, i, local_labels=False):
    primary, secondary = (lang, 'as' if lang == 'en' else 'en')
    q, alt = row[primary], row[secondary]
    as_page = lang == 'as'
    parts = ['<div class="qa-item qs4">']
    alphabet = 'কখগঘঙ' if local_labels else 'ABCDE'
    prefix = 'প্ৰশ্ন ' if local_labels else ('' if as_page else 'Q')
    parts.append(f'<div class="qs5" lang="{lang}">{prefix}{i}. {esc(q["stem"])}</div>')
    if (local_labels or not as_page) and alt['stem'] != q['stem']:
        parts.append(f'<div class="qs10" lang="{secondary}">{esc(alt["stem"])}</div>')
    if row['figure']:
        parts.append('<div class="nv-media">' + row['figure'] + '</div>')
    if q['options']:
        grid = any(svg for text, svg in q['options'])
        parts.append('<div class="nv-fig-grid nv-fig-grid-compact">' if grid else '<div class="qs8">')
        for j, (text, svg) in enumerate(q['options']):
            letter, other = alphabet[j], alt['options'][j][0]
            if local_labels and ambiguous(q, alt, text):
                text = other + ' (' + text + ')'
            body = esc(text)
            if not local_labels and other and other != text:
                body += (f' <span class="qs3" lang="en">({esc(other)})</span>' if as_page
                         else f' <span class="qs2" lang="as">{esc(other)}</span>')
            if grid:
                caption = f'<div class="nv-fig-cap">{body}</div>' if body and svg else ''
                parts.append(f'<div class="nv-fig-item"><div class="nv-fig-key">({letter})</div>'
                             f'<div class="nv-fig-box">{svg or body}</div>{caption}</div>')
            else:
                parts.append(f'<div class="qs1" lang="{lang}">({letter}) {body}</div>')
        parts.append('</div>')
    label = alphabet[ord(q['label'])-65] + ') ' if q['label'] else ''
    answer = display_answer(row, lang)
    ans = 'উত্তৰ' if as_page else 'Answer'
    why = 'ব্যাখ্যা' if as_page else 'Explanation'
    parts.append(f'<div class="qs6" lang="{lang}"><strong>{ans}:</strong> '
                 f'<span>{(label+esc(answer)).strip()}</span></div>')
    if not as_page and alt['answer'] and alt['answer'] != q['answer']:
        parts.append(f'<div class="qs9" lang="as">{label}{esc(alt["answer"])}</div>')
    parts.append(f'<div class="qs7" lang="{lang}"><strong>{why}:</strong> {esc(q["explanation"])}</div>')
    if not as_page and alt['explanation'] != q['explanation']:
        parts.append(f'<div class="qs9" lang="as">{esc(alt["explanation"])}</div>')
    return ''.join(parts) + citation(row.get('source'), lang) + '</div>'

CARD = re.compile(r'<div\b[^>]*\bclass="[^"]*\bqa-item\b[^"]*"[^>]*>', re.I)
DIV = re.compile(r'</?div(?=[\s>])[^>]*>', re.I)
SCHEMA = re.compile(r'(<script\b[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)', re.S | re.I)
HEADING = re.compile(r'(<h2\b[^>]*>(?:উত্তৰসহ\s*)?)([0-9০-৯,]+)(\s*(?:Questions with Answers|টা প্ৰশ্ন(?: আৰু উত্তৰ)?)\s*</h2>\s*)$', re.I)


def spans(h):
    """Locate one contiguous series of cards, regardless of styles or nested diagram divs."""
    matches = list(CARD.finditer(h))
    require(matches, 'Missing Q&A block')
    for i, m in enumerate(matches):
        limit = matches[i+1].start() if i+1 < len(matches) else len(h)
        depth = 0
        for token in DIV.finditer(h, m.start(), limit):
            depth += -1 if token[0].startswith('</') else 1
            if not depth:
                end = token.end()
                if limit < len(h):
                    require(not h[end:limit].strip(), 'Multiple Q&A blocks or unexpected markup')
                break
        else:
            # Some old explanation edits removed one wrapper close. Only
            # recover inside a consecutive list, never across sections.
            chunk = h[m.start():limit].rstrip()
            require(limit < len(h) and depth == 1 and chunk.endswith('</div>')
                    and re.search(r'<strong>(?:ব্যাখ্যা|Explanation):</strong>[^<]*</div>'
                                  r'(?:<div class="qs9" lang="as">[^<]*</div>)?$', chunk)
                    and not re.search(r'</?(?:section|main|article|h[1-6]|aside|script)\b', chunk, re.I),
                    'Unclosed Q&A card')
    return matches[0].start(), end, len(matches)


def render(h, rows, lang, path):
    start, end, old_count = spans(h)
    require(len(rows) >= old_count, f'Would drop cards ({old_count} to {len(rows)}), review manually')
    prefix = h[:start]
    heading = HEADING.search(prefix)
    if heading:
        prefix = prefix[:heading.start(2)] + str(len(rows)) + prefix[heading.end(2):]
    elif old_count != len(rows) and 'exam-wise-mock-test/' not in path:
        raise ValueError('Question count heading not recognized')
    # Some Assamese editions use local option letters and show the English stem.
    # Diagram keys occupy a separate div, so their closing tag follows the letter.
    local_labels = lang == 'as' and bool(re.search(r'<div\b[^>]*>\s*\(ক\)(?=\s|</div>)', h[start:end]))
    body = ''.join(card(row, lang, i, local_labels) for i, row in enumerate(rows, 1))
    seen = 0

    def schema(m):
        nonlocal seen
        doc = json.loads(m[2])
        nodes = doc if isinstance(doc, list) else doc.get('@graph', [doc])
        edited = False
        for node in nodes:
            if node.get('@type') != 'Quiz':
                continue
            seen += 1
            require(seen == 1 and isinstance(node.get('hasPart'), list), 'Unrecognized or multiple Quiz nodes')
            require(len(node['hasPart']) <= len(rows), 'Would drop existing Quiz items')
            cards = []
            for row in rows:
                q = row[lang]
                answer = display_answer(row, lang) or q['label']
                if 'mock-test/' in path:
                    answer += ' — ' + q['explanation']
                cards.append({'@type': 'Question', 'eduQuestionType': 'Flashcard', 'text': q['stem'],
                              'acceptedAnswer': {'@type': 'Answer', 'text': answer}})
            node['hasPart'] = cards
            if 'numberOfQuestions' in node:
                node['numberOfQuestions'] = len(rows)
            edited = True
        if not edited:
            return m[0]
        payload = json.dumps(doc, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
        return m[1] + payload + m[3]

    out = SCHEMA.sub(schema, prefix + body + h[end:])
    require(len(CARD.findall(out)) == len(rows), 'Card count check failed')
    return out


def plan(tasks, documents=None):
    proposed = {}
    registry = linked.mapping(ROOT)
    for route, sources in sorted(tasks.items()):
        is_hub = bool(sources and sources[0] in registry)
        rows = questions(sources, documents, registry)
        for lang in ('en', 'as'):
            page = ('as/' if lang == 'as' else '') + route + '/index.html'
            original = read(page)
            try:
                def build(text):
                    if is_hub:
                        return linked.render_hub(text, rows, lang, page, card, CARD)
                    return render(text, rows, lang, page)
                out = build(original)
                require(build(out) == out, 'Second render would change the page')
            except ValueError as exc:
                raise ValueError(f'{page}: {exc}') from exc
            if original != out:
                proposed[page] = out
        print(f'{route}: {len(rows)} questions, EN + AS')
    return proposed


def pending(base):
    require(re.fullmatch('[0-9a-f]{40}', base), 'Bad sync checkpoint')
    paths = git('diff', '--no-renames', '--name-only', base, 'HEAD', '--', 'data/').splitlines()
    banks = {p for p in paths if re.fullmatch('data/(' + FAMILIES + r')/.+\.json', p)}
    if git('diff', '--name-only', base, 'HEAD', '--', linked.MANIFEST):
        banks.update(linked.mapping(ROOT))
    return sorted(banks)


def prepare(files, base=None):
    """Validate both the merged bank data and its HTML before writing anything."""
    registry = linked.mapping(ROOT)
    revision = None

    def previous(path):
        nonlocal revision
        if revision is None:
            # The checkpoint names the input commit. The bot commit immediately
            # after it contains the reconciled JSON, including the other side.
            revision = base or 'HEAD'
            if base:
                last = git('log', '-1', '--format=%H %P', '--', CHECKPOINT).split()
                if len(last) == 2 and last[1] == base:
                    revision = last[0]
        return json.loads(git('show', revision + ':' + path))

    updates = linked.reconcile(files, registry, load, previous)
    tasks = routes_for(files)
    changes = plan(tasks, updates)
    for path, obj in updates.items():
        newline = '\n' if read(path).endswith('\n') else ''
        changes[path] = json.dumps(obj, ensure_ascii=False, indent=2) + newline
    return tasks, changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--pending', action='store_true', help='Process commits since the successful checkpoint')
    group.add_argument('--since', help='Process banks changed since a full commit SHA, without checkpointing')
    group.add_argument('--file', action='append', help='Render an individual bank (repeatable)')
    parser.add_argument('--check', action='store_true', help='Report drift without writing')
    args = parser.parse_args()
    checkpoint = args.pending or not (args.file or args.since)
    base = None if args.file else args.since or read(CHECKPOINT).strip()
    files = args.file or pending(base)
    tasks, changes = prepare(files, base)
    if args.file:
        require(tasks, 'No supported published question bank selected')
    print(f'{len(tasks)} route pairs checked, {len(changes)} files to update')
    if args.check:
        return 1 if changes else 0
    for name, text in changes.items():
        local(name).write_bytes(text.encode('utf-8'))
    if tasks:
        subprocess.run(['node', 'tools/build-question-counts.js', '--if-changed'], cwd=ROOT, check=True)
        subprocess.run(['node', 'tools/sync-home-hero-count.js'], cwd=ROOT, check=True)
    if checkpoint and files:
        local(CHECKPOINT).write_bytes((git('rev-parse', 'HEAD') + '\n').encode('ascii'))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f'Question sync stopped: {exc}')
