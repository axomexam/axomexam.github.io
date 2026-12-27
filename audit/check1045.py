"""Batch 1045: read every event row of the current-affairs bank against the dated bullet it came from."""
import json
import re

P = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'national-international-current-affairs/question-001.json')
SRC = {'india': '/tmp/2026inIndia.txt'}


def bullets(path):
    """Return [(date, text)] where text holds the main bullet and its ** sub-bullets."""
    raw = open(path, encoding='utf8').read()
    raw = re.sub(r'<ref[^>]*?/>', '', raw)
    raw = re.sub(r'<ref.*?</ref>', '', raw, flags=re.S)
    out, cur = [], None
    for line in raw.split('\n'):
        m = re.match(r'^\*\s*(\d{1,2}\s+\w+)\s*[–—-]\s*(.*)$', line)
        if m:
            cur = [m.group(1), m.group(2)]
            out.append(cur)
        elif line.startswith('**') and cur is not None:
            cur[1] += ' ' + line.lstrip('*').strip()
    clean = []
    for d, t in out:
        t = re.sub(r'\[\[([^|\]]*\|)?([^\]]*)\]\]', r'\2', t)
        t = re.sub(r"'''?", '', t)
        t = re.sub(r'\s+', ' ', t).strip()
        clean.append((d, t))
    return clean


def main():
    b = bullets(SRC['india'])
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i in range(0, len(qs), 3):
        m = re.match(r'Which major event took place in (.+?) on (\d+ \w+ \d{4})\?', qs[i]['q']['en'])
        if not m:
            continue
        rows.append((i, m.group(2), m.group(1), qs[i]['options'][qs[i]['correct']]['en']))
    print('events', len(rows))
    for i, date, place, ev in rows:
        dm = re.match(r'(\d+ \w+)', date)
        day = dm.group(1)
        hit = [t for d, t in b if d.startswith(day)]
        print('%3d | %-16s | %s' % (i, day, ev))
        for t in hit[:3]:
            print('      * %s' % t[:230])


if __name__ == '__main__':
    main()
