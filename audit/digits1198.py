"""Check numeric parity and notation for the motion-force audit."""
from collections import Counter
import json
from pathlib import Path
import re

F = Path('data/exams/dhs-dme-technical/technical-science/physics/motion-force/question-001.json')
rows = json.loads(F.read_text(encoding='utf8'))
assert len(rows) == 32
for i, row in enumerate(rows):
    for part in [row['q'], *row['options'], row['explanation']]:
        numbers = []
        for lang in ('en', 'as'):
            text = part[lang]
            assert all(c.isascii() for c in text if c.isdecimal()), (i, lang)
            numbers.append(Counter(re.findall(r'[0-9]+(?:[,.][0-9]+)*', text)))
        assert numbers[0] == numbers[1], (i, numbers)
print('PASS: all 32 questions, 128 choices and 32 explanations have matching numerals.')
