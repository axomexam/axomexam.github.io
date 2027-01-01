"""Fixed, exam-scoped links from older question banks to their published copies."""
import json
import re
from pathlib import Path

MANIFEST = 'tools/question-links.json'
START = '<!-- question-sync:practice -->'
END = '<!-- /question-sync:practice -->'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def mapping(root):
    path = root / MANIFEST
    if not path.exists():
        return {}
    links = json.loads(path.read_bytes())
    require(isinstance(links, dict) and links, 'Invalid question link registry')
    paired = set()
    for source, entry in links.items():
        hub = entry['hub']
        mock = re.fullmatch(r'data/exam-mock-sets/extra/([\w-]+)/[\w-]+/question-\d+\.json', source)
        subject = re.fullmatch(r'data/(exams/assam-police/[\w-]+)\.json', source)
        split = re.fullmatch(r'data/(exams/dhs-dme-technical/general-knowledge/[\w-]+)/question-\d+\.json', source)
        require(mock or subject or split, 'Unknown legacy source ' + source)
        expected = 'exam-wise-mock-test/' + mock[1] if mock else (subject or split)[1]
        require(hub == expected, 'Unexpected hub for ' + source)
        copies = entry['copies']
        require(isinstance(copies, dict) and (not subject or not copies), 'Invalid mapping ' + source)
        for target, identifiers in copies.items():
            pattern = ('data/exam-mock-sets/' + re.escape(mock[1]) + r'/set-\d+\.json'
                       if mock else 'data/' + re.escape(hub) + r'/[\w-]+/question-\d+\.json')
            require(re.fullmatch(pattern, target), 'Unexpected destination ' + target)
            require(isinstance(identifiers, list) and identifiers, 'Missing linked IDs')
            for qid in identifiers:
                require(isinstance(qid, str) and qid and (hub, qid) not in paired,
                        f'Duplicate or empty question link {hub} {qid}')
                paired.add((hub, qid))
    return links


def routes(files, links):
    """Include complete hub groups, plus the actual papers/chapters for linked rows."""
    selected = set(files)
    hubs = {links[p]['hub'] for p in selected if p in links}
    tasks = {hub: sorted(p for p, d in links.items() if d['hub'] == hub) for hub in hubs}
    for p in list(selected):
        if p in links:
            selected.update(links[p]['copies'])
    return tasks, selected.difference(links)


def bank(doc):
    return doc['questions'] if isinstance(doc, dict) else doc


def index(doc, path):
    items = bank(doc)
    require(isinstance(items, list) and items, 'Empty question bank ' + path)
    result = {}
    for i, item in enumerate(items):
        qid = item.get('id')
        if qid is not None:
            require(isinstance(qid, str) and qid and qid not in result, f'Invalid or duplicate ID {path} {qid}')
            result[qid] = i
    return result


def reconcile(files, links, load, previous):
    """Three-way, whole-row merge. Never infer identity from position or question text."""
    selected = set(files)
    docs, lookup, before, modified = {}, {}, {}, set()

    def get(path):
        if path not in docs:
            docs[path] = load(path)
            lookup[path] = index(docs[path], path)
        return bank(docs[path])

    def original(path, qid):
        if path not in before:
            doc = previous(path)
            before[path] = {key: bank(doc)[i] for key, i in index(doc, path).items()}
        return before[path].get(qid)

    for source, entry in links.items():
        for target, ids in entry['copies'].items():
            if not selected.intersection((source, target)):
                continue
            a, b = get(source), get(target)
            for qid in ids:
                require(qid in lookup[source] and qid in lookup[target],
                        f'Missing linked ID {qid} in {source} or {target}')
                i, j = lookup[source][qid], lookup[target][qid]
                if a[i] == b[j]:
                    continue
                old = original(source, qid)
                require(old and old == original(target, qid),
                        f'No common version for {qid} in {source} and {target}')
                if a[i] == old and target in selected:
                    a[i] = b[j]
                    modified.add(source)
                elif b[j] == old and source in selected:
                    b[j] = a[i]
                    modified.add(target)
                else:
                    raise ValueError(f'Conflicting edits to {qid} in {source} and {target}. '
                                     'Reconcile the two rows before publishing.')
    return {p: docs[p] for p in sorted(modified)}


def standalone(values, entry, path):
    """Unassigned questions stay outside timed sets and their scoring blueprints."""
    if not entry:
        return values
    copied = {k for ids in entry['copies'].values() for k in ids}
    present = index(values, path)
    require(copied.issubset(present), 'Missing linked questions in ' + path)
    return [q for q in values if q.get('id') not in copied]


def render_hub(page, rows, lang, path, card, cards):
    """Use the site's existing route-aware extra-content slot outside the SPA."""
    require(page.count(START) == page.count(END) <= 1, 'Ambiguous practice markers')
    if START in page:
        start = page.index(START)
        stop = page.index(END) + len(END)
        require(start < stop and len(cards.findall(page[start:stop])) <= len(rows),
                'Would remove practice questions from ' + path)
        page = page[:start] + page[stop:]
    if not rows:
        return page
    require(page.count('</main>') == 1 and 'axo-extra-content' not in page.split('</main>', 1)[1].split('<footer', 1)[0],
            'No unambiguous extra-content slot for ' + path)
    route = '/' + path.removesuffix('index.html')
    require(re.fullmatch(r'/[\w/-]+/', route), 'Unexpected practice URL')
    title = 'অতিৰিক্ত অনুশীলন' if lang == 'as' else 'Extra practice'
    body = ''.join(card(row, lang, i, lang == 'as') for i, row in enumerate(rows, 1))
    fragment = (START + '\n<section class="section axo-extra-content qs17" data-axo-extra="1" '
                f'data-axo-path="{route}" data-question-practice="1" lang="{lang}">'
                f'<div class="container"><details class="info-panel"><summary>{title} ({len(rows)})</summary>'
                + body + '</details></div></section>\n' + END)
    require(len(cards.findall(fragment)) == len(rows), 'Practice count mismatch')
    return page.replace('</main>', '</main>' + fragment)


if __name__ == '__main__':
    import sys
    registry = mapping(Path(__file__).resolve().parents[1])
    allowed = {p for p, entry in registry.items() if entry['copies']}
    allowed.update(p for entry in registry.values() for p in entry['copies'])
    if len(sys.argv) != 2 or sys.argv[1] not in allowed:
        sys.exit('Unexpected bank change outside the link registry')
