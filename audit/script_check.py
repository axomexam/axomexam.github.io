"""Flag Devanagari letters inside Assamese fields.

Assamese and Bengali share U+0980-U+09FF; Devanagari is U+0900-U+097F. The danda
U+0964 is used as a full stop in Assamese, so only letters and their matras are flagged. Typing
drift between the two blocks is invisible to every other gate: the string is
valid UTF-8, it holds matras, and it renders as text.
"""
import glob, json, re, sys

DEV = re.compile(r'[\u0900-\u0963\u0966-\u097f]')


def rows(path):
    with open(path, encoding='utf8') as f:
        return json.load(f)


def main():
    files = sys.argv[1:] or sorted(glob.glob('data/exams/**/question-*.json', recursive=True))
    total = 0
    for p in files:
        for i, q in enumerate(rows(p)):
            fields = [('stem', q['q'].get('as', ''))] + [(f'option {j}', o.get('as', '')) for j, o in enumerate(q.get('options') or [])]
            fields.append(('explanation', (q.get('explanation') or {}).get('as', '')))
            for name, text in fields:
                bad = DEV.findall(text)
                if bad:
                    total += 1
                    print(f'{p} row {i} {name}: {bad[:5]}')
    print(f"{'FAIL' if total else 'PASS'} - {total} field(s) carry Devanagari letters")
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
