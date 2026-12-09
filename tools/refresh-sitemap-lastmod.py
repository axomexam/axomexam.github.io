#!/usr/bin/env python3
"""Refresh <lastmod> in sitemap.xml from the real git commit date of each page.

The sitemap still advertised 2026-10-04 for pages rewritten in December, so the
thousands of pages whose content changed carried no freshness signal at all.
This script sets each <lastmod> to the date of the newest commit that touched the
page's index.html, and only ever moves the date forward.

The checkout is shallow, so the oldest visible commit (the graft point) touches
every file with a date that is not a real edit. Files whose only visible commit
is that graft are left untouched rather than stamped with a fake date.
"""
import os
import re
import subprocess
import sys

SITEMAP = "sitemap.xml"
ORIGIN = "https://axomexam.in/"
DATE_LINE = re.compile(r"^C(\d{4}-\d{2}-\d{2}) ([0-9a-f]+)$")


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
    m = {}
    cur = None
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


def page_path(loc):
    p = loc[len(ORIGIN):] if loc.startswith(ORIGIN) else loc.lstrip("/")
    if p == "" or p.endswith("/"):
        p += "index.html"
    return p


def main():
    dry = "--dry-run" in sys.argv
    dates = build_map()
    s = open(SITEMAP, encoding="utf-8").read()
    blocks = re.findall(r"<url>.*?</url>", s, re.S)
    bumped = same = missing = 0
    for b in blocks:
        loc = re.search(r"<loc>(.*?)</loc>", b).group(1)
        m = re.search(r"<lastmod>(.*?)</lastmod>", b)
        if not m:
            missing += 1
            continue
        new = dates.get(page_path(loc))
        if not new or new <= m.group(1):
            same += 1
            continue
        s = s.replace(b, b.replace(m.group(0), "<lastmod>%s</lastmod>" % new), 1)
        bumped += 1
    print("bumped %d | unchanged %d | no lastmod %d | urls %d"
          % (bumped, same, missing, len(blocks)))
    if not dry:
        open(SITEMAP, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    main()
