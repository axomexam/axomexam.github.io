"""Check numeric parity and notation for the biology/human-physiology audit."""
from collections import Counter
import json
from pathlib import Path
import re

F = Path('data/exams/dhs-dme-technical/technical-science/biology/human-physiology/question-001.json')
rows = json.loads(F.read_text(encoding='utf8'))
assert len(rows) == 58
for i, row in enumerate(rows):
    for part in [row['q'], *row['options'], row['explanation']]:
        numbers = []
        for lang in ('en', 'as'):
            text = part[lang]
            assert all(c.isascii() for c in text if c.isdecimal()), (i, lang)
            numbers.append(Counter(re.findall(r'[0-9]+(?:[,.][0-9]+)*', text)))
        assert numbers[0] == numbers[1], (i, numbers)
print('PASS: all 58 questions, 232 choices and 58 explanations have matching numerals.')
