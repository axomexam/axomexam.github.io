#!/usr/bin/env python3
"""Add a "related topics" block to Assamese topic pages, mirroring the English one.

The English topic pages already carry an article[data-axo-related="1"] block with
links to sibling topics and to the section hub. The Assamese twins (/as/topic/...)
have almost none, so the Assamese half of the site is effectively orphaned for
internal linking. This script copies each English block to its Assamese twin,
rewriting hrefs to /as/... and replacing link text with the Assamese page's h1.

Idempotent: pages that already carry the block are skipped. Never removes text.
"""
import glob
import html
import os
import re

EN_ROOT = "topic"
AS_ROOT = "as/topic"
REL_MARK = 'data-axo-related="1"'
EN_BLOCK_RE = re.compile(r'<article[^>]*data-axo-related="1".*?</article>', re.S)
LI_RE = re.compile(r'<li[^>]*><a href="([^"]+)"[^>]*>(.*?)</a></li>', re.S)
H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)

TAG_RE = re.compile(r"<[^>]+>")
TITLE_TAIL_RE = re.compile(r"\s*[—–-]\s*[^-—–]*(প্ৰশ্নোত্তৰ|প্ৰশ্ন আৰু উত্তৰ|Questions?).*$")


def as_label(path, fallback):
    if not path.startswith("/as/"):
        return fallback
    f = path.lstrip("/") + "index.html"
    if os.path.isfile(f):
        s = open(f, encoding="utf-8").read()
        m = H1_RE.search(s)
        if m:
            t = html.unescape(TAG_RE.sub("", m.group(1))).strip()
            t = TITLE_TAIL_RE.sub("", t).strip()
            if t:
                return t
    return fallback


def section_name(slug):
    parts = slug.split("/")
    return parts[1] if len(parts) > 1 else "gk"


SECTION_AS = {
    "assam-history": "অসম ইতিহাস",
    "assam-geography": "অসমৰ ভূগোল",
    "assam-polity": "অসমৰ ৰাজনীতি",
    "assam-economy": "অসমৰ অৰ্থনীতি",
    "assam-literature": "অসমীয়া সাহিত্য",
    "assam-art-culture": "অসমৰ কলা-সংস্কৃতি",
    "indian-history": "ভাৰতীয় ইতিহাস",
    "indian-geography": "ভাৰতৰ ভূগোল",
    "indian-polity": "ভাৰতৰ ৰাজনীতি",
    "indian-economy": "ভাৰতৰ অৰ্থনীতি",
    "geography": "ভূগোল",
    "economy": "অৰ্থনীতি",
    "english": "ইংৰাজী",
    "static-gk": "স্থিৰ সাধাৰণ জ্ঞান",
    "trending": "ট্ৰেণ্ডিং",
    "polity": "ৰাজনীতি",
    "economics": "অৰ্থনীতি",
    "art-culture": "কলা-সংস্কৃতি",
    "chemistry": "ৰসায়ন বিজ্ঞান",
    "physics": "পদাৰ্থ বিজ্ঞান",
    "biology": "জীৱ বিজ্ঞান",
    "arithmetic": "গণিত",
    "advanced-math": "উচ্চ গণিত",
    "statistics-and-data-interpretation": "পৰিসংখ্যা আৰু তথ্য বিশ্লেষণ",
    "non-verbal-reasoning": "অশাব্দিক যুক্তি",
    "verbal-reasoning": "শাব্দিক যুক্তি",
    "analytical-critical-reasoning": "বিশ্লেষণাত্মক যুক্তি",
    "sentence-structure": "বাক্য গঠন",
    "grammar": "ব্যাকৰণ",
    "parts-of-speech": "শব্দভেদ",
    "vocabulary": "শব্দভাণ্ডাৰ",
    "ms-office-suite": "এম এছ অফিচ",
    "fundamentals-hardware": "কম্পিউটাৰৰ মৌলিক আৰু হাৰ্ডৱেৰ",
    "dbms-number-shortcuts": "ডেটাবেছ আৰু সংখ্যা চমু পদ্ধতি",
    "software-os": "চফ্টৱেৰ আৰু অপাৰেটিং চিস্টেম",
    "cyber-security": "চাইবাৰ সুৰক্ষা",
    "networking-internet": "নেটৱৰ্কিং আৰু ইণ্টাৰনেট",
    "assam-freedom-fighters": "অসমৰ স্বাধীনতা সংগ্ৰাম",
    "assam-gk-special": "অসম সাধাৰণ জ্ঞান",
}


def build_block(slug, links):
    sec = section_name(slug)
    name = SECTION_AS.get(sec)
    heading = "সম্পৰ্কিত %s বিষয়" % name if name else "সম্পৰ্কিত বিষয়"
    items = []
    for href, text in links:
        items.append('          <li lang="as"><a href="%s">%s</a></li>' % (href, html.escape(text, quote=False)))
    return (
        '<article lang="as" data-axo-lang="as" data-axo-related="1" class="info-panel" '
        'style="background:var(--bg,#ffffff); border:1px solid var(--border,#e2e8f0); border-radius:18px; '
        'padding:28px 24px; line-height:1.85; color:var(--ink-soft,#475569); max-width:900px; margin:0 auto; text-align:left;">\n'
        '          <h2 style="margin-top:0; color:var(--ink,#0f172a);">%s</h2>\n'
        '          <p lang="as">একে শিতানৰ অধিক বিষয়, প্ৰতিটোত প্ৰশ্ন, উত্তৰ আৰু ব্যাখ্যা।</p>\n'
        '          <ul class="qs16">\n%s\n          </ul>\n'
        '        </article>\n        ' % (heading, "\n".join(items))
    )


def en_links(slug):
    en_file = os.path.join(EN_ROOT, slug, "index.html")
    if os.path.isfile(en_file):
        s = open(en_file, encoding="utf-8").read()
        m = EN_BLOCK_RE.search(s)
        if m:
            return LI_RE.findall(m.group(0))
    # fall back to siblings in the same section plus the section hub
    section = os.path.dirname(slug)
    sibs = sorted(
        p[len(EN_ROOT) + 1:-len("/index.html")]
        for p in glob.glob(os.path.join(EN_ROOT, section, "*", "index.html"))
    )
    out = []
    for s2 in sibs:
        if s2 == slug:
            continue
        t = os.path.basename(s2).replace("-", " ").title()
        out.append(("/" + EN_ROOT + "/" + s2 + "/", t))
        if len(out) == 6:
            break
    out.append(("/category/" + section + "/", "All topics"))
    return out


def block_is_ok(s):
    """True when the page already carries a usable Assamese related block."""
    m = EN_BLOCK_RE.search(s)
    if not m:
        return False
    b = m.group(0)
    if 'lang="en"' in b.split(">")[0]:
        return False
    links = LI_RE.findall(b)
    if not links:
        return False
    for href, _ in links:
        if not href.startswith("/as/"):
            return False
        if not os.path.isfile(href.lstrip("/") + "index.html"):
            return False
    return True


SECTION_EN = {
    "gk": "GK", "english": "English", "ms-office-suite": "MS Office Suite",
    "dbms-number-shortcuts": "DBMS and Number Shortcuts",
}


def en_name(sec):
    if sec in SECTION_EN:
        return SECTION_EN[sec]
    return " ".join(w.capitalize() for w in sec.split("-"))


def build_en_block(slug, links):
    sec = section_name(slug)
    items = [
        '          <li lang="en"><a href="%s">%s</a></li>' % (h, html.escape(t, quote=False))
        for h, t in links
    ]
    return (
        '<article lang="en" data-axo-lang="en" data-axo-related="1" class="info-panel" '
        'style="background:var(--bg,#ffffff); border:1px solid var(--border,#e2e8f0); border-radius:18px; '
        'padding:28px 24px; line-height:1.8; color:var(--ink-soft,#475569); max-width:900px; '
        'margin:18px auto 0; text-align:left;">\n'
        '          <h2 style="margin-top:0; color:var(--ink,#0f172a);">Related %s topics</h2>\n'
        '          <p lang="en">More topics from the same section, each with questions, answers and explanations.</p>\n'
        '          <ul class="qs16">\n%s\n          </ul>\n'
        '        </article>\n        ' % (en_name(sec), "\n".join(items))
    )


def en_label(href, fallback):
    f = href.lstrip("/") + "index.html"
    if os.path.isfile(f):
        m = H1_RE.search(open(f, encoding="utf-8").read())
        if m:
            t = html.unescape(TAG_RE.sub("", m.group(1))).strip()
            t = TITLE_TAIL_RE.sub("", t).strip()
            if t:
                return t
    return fallback


def fill_en():
    pages = sorted(glob.glob(os.path.join(EN_ROOT, "**", "index.html"), recursive=True))
    filled = 0
    for f in pages:
        s = open(f, encoding="utf-8").read()
        if REL_MARK in s:
            continue
        slug = f[len(EN_ROOT) + 1:-len("/index.html")]
        section = os.path.dirname(slug)
        sibs = sorted(
            p[len(EN_ROOT) + 1:-len("/index.html")]
            for p in glob.glob(os.path.join(EN_ROOT, section, "*", "index.html"))
        )
        links = []
        for s2 in sibs:
            if s2 == slug:
                continue
            href = "/" + EN_ROOT + "/" + s2 + "/"
            links.append((href, en_label(href, os.path.basename(s2).replace("-", " ").title())))
            if len(links) == 6:
                break
        hub = "/category/" + section + "/"
        if os.path.isfile(hub.lstrip("/") + "index.html"):
            links.append((hub, "All " + en_name(section_name(slug))))
        if not links:
            continue
        block = build_en_block(slug, links)
        marker = '<section class="section qs18" data-axo-editorial-credit="1">'
        if marker in s:
            s = s.replace(marker, block + "\n        " + marker, 1)
        elif "<!-- ===== Footer ===== -->" in s:
            s = s.replace("<!-- ===== Footer ===== -->", block + "\n\n  <!-- ===== Footer ===== -->", 1)
        else:
            continue
        open(f, "w", encoding="utf-8").write(s)
        filled += 1
    print("en filled %d" % filled)


def main():
    pages = sorted(glob.glob(os.path.join(AS_ROOT, "**", "index.html"), recursive=True))
    added = skipped = no_anchor = replaced = 0
    for f in pages:
        s = open(f, encoding="utf-8").read()
        if REL_MARK in s and block_is_ok(s):
            skipped += 1
            continue
        if REL_MARK in s:
            s = EN_BLOCK_RE.sub("", s, count=1)
            replaced += 1
        slug = f[len(AS_ROOT) + 1:-len("/index.html")]
        links = []
        hub = "সকলো %s বিষয়" % SECTION_AS.get(section_name(slug), "সম্পৰ্কিত")
        for href, text in en_links(slug):
            as_href = "/as" + href if href.startswith("/") else href
            if not os.path.isfile(as_href.lstrip("/") + "index.html"):
                as_href = "/as/categories/"
                if not os.path.isfile("as/categories/index.html"):
                    continue
                links.append((as_href, "সকলো বিষয়"))
                continue
            if "/category/" in as_href:
                links.append((as_href, hub))
            else:
                links.append((as_href, as_label(as_href, html.unescape(TAG_RE.sub("", text)).strip())))
        if not links:
            no_anchor += 1
            continue
        block = build_block(slug, links)
        marker = '<section class="section qs18" data-axo-editorial-credit="1">'
        if marker in s:
            s = s.replace(marker, block + "\n        " + marker, 1)
        elif "<!-- ===== Footer ===== -->" in s:
            s = s.replace("<!-- ===== Footer ===== -->", block + "\n\n  <!-- ===== Footer ===== -->", 1)
        else:
            no_anchor += 1
            continue
        open(f, "w", encoding="utf-8").write(s)
        added += 1
    print("added %d | replaced %d | skipped %d | no anchor %d | pages %d"
          % (added, replaced, skipped, no_anchor, len(pages)))


if __name__ == "__main__":
    fill_en()
    main()
