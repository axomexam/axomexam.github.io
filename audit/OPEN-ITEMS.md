# Open items

Nothing outstanding for the eight-national-park correction (22 December 2026).

Data, the short note, and all 41 generated pages that carried the claim were fixed and
published. The builders are not idempotent, so the pages were patched in place; if a
builder is run later it will reintroduce the old count from its own source, so check
`grep -rl "seven national parks" --include=*.html .` after any build.
