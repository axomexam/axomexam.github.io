#!/usr/bin/env python3
"""Make the visible "last updated" date and schema dates match reality.

Every topic page claims "Last updated: 14 November 2026" / "শেহতীয়া আপডেট: 14
নৱেম্বৰ 2026", including the pages rewritten in December. A frozen date is a
wrong date, and for E-E-A-T the date is one of the few freshness claims a reader
and a crawler can both check.

This script reads the newest commit that touched each page, moves the visible
"last updated" field forward to it (never backwards), and adds
datePublished/dateModified to the WebPage JSON-LD node, which carried no dates
at all.
"""
import glob
import os
import re
import subprocess
import sys

DATE_LINE = re.compile(r"^C(\d{4}-\d{2}-\d{2}) ([0-9a-f]+)$")
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July",
             "August", "September", "October", "November", "December"]
AS_MONTHS = ["জানুৱাৰী", "ফেব্ৰুৱাৰী", "মাৰ্চ", "এপ্ৰিল", "মে'", "জুন", "জুলাই",
             "আগষ্ট", "চেপ্তেম্বৰ", "অক্টোবৰ", "নৱেম্বৰ", "ডিচেম্বৰ"]


def shallow_boundaries():
    if not os.path.isfile(".git/shallow"):
        return set()
    return {line.strip() for line in open(".git/shallow") if line.strip()}


def build_map():
    out = subprocess.run(
        ["git", "log", "--format=C%cs %H", "--name-only"],
        capture_output=True, text=True, check=True,
    ).stdout
    graft = shallow_boundaries()
    m, cur = {}, None
    for line in out.splitlines():
        if not line:
            continue
        hit = DATE_LINE.match(line)
        if hit:
            date, sha = hit.groups()
            cur = None if sha in graft else date
            continue
        if cur and cur > m.get(line, ""):
            m[line] = cur
    return m


def parse_printed(text):
    """'14 November 2026' or '14 নৱেম্বৰ 2026' -> 'YYYY-MM-DD' or None."""
    m = re.match(r"\s*(\d{1,2})\s+(\S+)\s+(\d{4})\s*$", text)
    if not m:
        return None
    day, month, year = m.groups()
    if month in EN_MONTHS:
        idx = EN_MONTHS.index(month) + 1
    elif month in AS_MONTHS:
        idx = AS_MONTHS.index(month) + 1
    else:
        return None
    return "%s-%02d-%02d" % (year, idx, int(day))


def render(iso, assamese):
    y, m, d = iso.split("-")
    months = AS_MONTHS if assamese else EN_MONTHS
    return "%d %s %s" % (int(d), months[int(m) - 1], y)


def main():
    dry = "--dry-run" in sys.argv
    dates = build_map()
    files = sorted(glob.glob("topic/**/index.html", recursive=True)
                   + glob.glob("as/topic/**/index.html", recursive=True))
    moved = schema = skipped = 0
    for f in files:
        s = open(f, encoding="utf-8").read()
        if 'data-axo-editorial-credit="1"' not in s:
            skipped += 1
            continue
        true = dates.get(f)
        if not true:
            skipped += 1
            continue
        # English topic pages carry an Assamese copy of the credit block and vice
        # versa, so both labels are refreshed in their own language.
        new_s = s
        for label, assamese in (("Last updated:", False),
                                ("শেহতীয়া আপডেট:", True)):
            pat = re.compile(r"(<strong>%s</strong>\s*)([^<]+)" % re.escape(label))
            hit = pat.search(new_s)
            if not hit:
                continue
            printed = parse_printed(hit.group(2))
            if printed is None or true > printed:
                new_s = pat.sub(lambda m: m.group(1) + render(true, assamese), new_s, count=1)
                moved += 1
        # schema dates, once per page
        if '"dateModified"' not in new_s:
            pub = None
            pubpat = re.compile(r"<strong>(?:Published|প্ৰকাশিত):</strong>\s*([^<]+)")
            pm = pubpat.search(new_s)
            if pm:
                pub = parse_printed(pm.group(1))
            if not pub:
                pm2 = re.search(r"<strong>(?:Published|প্ৰকাশিত):</strong>\s*([^<]+)", new_s)
                pub = parse_printed(pm2.group(1)) if pm2 else None
            ins = ""
            if pub:
                ins += '"datePublished":"%s",' % pub
            ins += '"dateModified":"%s",' % true
            new_s = new_s.replace('"@type":"WebPage",', '"@type":"WebPage",' + ins, 1)
            schema += 1
        if new_s != s and not dry:
            open(f, "w", encoding="utf-8").write(new_s)
    print("dates moved %d | schema dated %d | skipped %d | files %d"
          % (moved, schema, skipped, len(files)))


if __name__ == "__main__":
    main()
