"""Check numeric parity for the embedded figures file, whose options are drawings and carry no text."""
from collections import Counter
import json
from pathlib import Path
import re

F = Path('data/exams/dhs-dme-technical/general-english/vocabulary/one-word-substitution/question-001.json')
rows = json.loads(F.read_text(encoding='utf8'))
for i, row in enumerate(rows):
    for part in (row['q'], row['explanation']):
        numbers = []
        for lang in ('en', 'as'):
            text = part[lang]
            assert all(c.isascii() for c in text if c.isdecimal()), (i, lang)
            numbers.append(Counter(re.findall(r'[0-9]+(?:[,.][0-9]+)*', text)))
        assert numbers[0] == numbers[1], (i, numbers)
print(f'PASS: all {len(rows)} questions and {len(rows)} explanations have matching numerals '
      f'(options are drawings, no text to compare).')
