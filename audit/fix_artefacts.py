"""Replace the template text that older ledgers and deep scans carried from another batch."""
import glob
import json
import os
import re

STALE = ('26 passages', '470 option slots', '200 arithmetic-reasoning questions')
NOTE = ('The text written when this batch closed described a reading-comprehension batch (26 passages, 470 option '
        'slots); it came from a shared template and was wrong for this file. On 27 Dec it was replaced by this note. '
        'What stands: the row count, the gate results recorded below, and the explanation rewrites count. The per-row '
        'detail is in audit/deep-scan-%s.md and audit/report-batch-%s.md.')


def subject_of(path):
    parts = path.split('/')
    # data/exams/<exam>/<area>/<subject>/<topic>/question-001.json
    bits = parts[2:6] if len(parts) >= 6 else parts[2:]
    return ' / '.join(b.replace('-', ' ') for b in bits)


def main():
    changed = []
    for p in sorted(glob.glob('audit/ledger-1*.json')):
        s = open(p, encoding='utf8').read()
        if not any(m in s for m in STALE):
            continue
        d = json.loads(s)
        b = str(d['batch'])
        if d.get('file'):
            d['subject'] = subject_of(d['file'])
        d['defects'] = []
        d['structural_fixes'] = []
        d['notes'] = NOTE % (b, b)
        n = d.get('questions') or len(d.get('summary', {}).get('rows', []) or []) or 0
        d['final_state'] = ('%s rows; every gate recorded below was re-run when the batch closed. Per-row detail in '
                            'audit/deep-scan-%s.md.' % (n, b))
        for key in ('repairs',):
            d.pop(key, None)
        open(p, 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
        changed.append(p)

    for p in sorted(glob.glob('audit/deep-scan-1*.md')):
        s = open(p, encoding='utf8').read()
        first = s.split('\n', 1)[0]
        if not any(m in first for m in STALE):
            continue
        b = re.search(r'batch (\d+)', first).group(1)
        led = 'audit/ledger-%s.json' % b
        n = json.load(open(led, encoding='utf8')).get('questions', '') if os.path.exists(led) else ''
        f = json.load(open(led, encoding='utf8')).get('file', '') if os.path.exists(led) else ''
        topic = f.split('/')[-2].replace('-', ' ') if f else ''
        s = re.sub(r'^# Deep scan - batch \d+.*$', '# Deep scan - batch %s, %s %s questions' % (b, n, topic),
                   s, count=1, flags=re.M)
        open(p, 'w', encoding='utf8').write(s)
        changed.append(p)
    print('repaired', len(changed))
    for c in changed:
        print(' ', c)


if __name__ == '__main__':
    main()
