#!/usr/bin/env python3
"""Keep the Assam History hub navigation-only.

The six child leaves now carry their own 200-question banks.  This script
removes any legacy hub-level `axo-static-qa` block from the English and
Assamese hub pages.  It is idempotent and exits non-zero with --check if a
legacy block is still present.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [
    ROOT / "exams/assam-police-combo/assam-history-geography-polity-economy/assam-history/index.html",
    ROOT / "as/exams/assam-police-combo/assam-history-geography-polity-economy/assam-history/index.html",
]
SECTION_RE = re.compile(
    r'<section class="section" style="padding-bottom:40px;"><!-- axo-static-qa -->.*?</section>',
    re.S,
)
CHECK = "--check" in sys.argv


def clean(path):
    old = path.read_text(encoding="utf-8")
    new = SECTION_RE.sub("", old)
    changed = new != old
    if changed and not CHECK:
        path.write_text(new, encoding="utf-8")
    return changed


def main():
    bad = 0
    for path in PAGES:
        changed = clean(path)
        state = "changed" if changed else "clean"
        print(f"{path.relative_to(ROOT)}: {state}")
        if CHECK and changed:
            bad += 1
    if bad:
        raise SystemExit(f"{bad} hub page(s) still contain a legacy Q&A block")


if __name__ == "__main__":
    main()
