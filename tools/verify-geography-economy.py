#!/usr/bin/env python3
"""Check that each item's correct answer is supported by its Wikipedia source."""

import json
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-geography-economy"
LEAVES = ["rivers-mountains-crops", "five-year-plans-niti-aayog"]
CACHE = Path("/tmp/wiki-geo-econ-cache2")
CACHE.mkdir(exist_ok=True)

STOP = set("""a an the of and or in on at to for from by with as is are was were be been being
this that these those it its their his her they them we our you your which what who whom whose
not no only also into over under between among during before after above below more most less
least such other another same very can could may might must should would will shall do does did
following correct answer question statement true false main mainly known called because
""".split())


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"(\d)[,\s](\d)", r"\1\2", s)
    s = re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def stem(w):
    for suffix in ("ies", "es", "s"):
        if len(w) > 4 and w.endswith(suffix):
            return w[:-len(suffix)] + ("y" if suffix == "ies" else "")
    return w


def title_of(url):
    return urllib.parse.unquote(url.rsplit("/", 1)[-1]).replace("_", " ")


def fetch_batch(titles):
    q = urllib.parse.urlencode({
        "action": "query", "prop": "extracts", "explaintext": 1,
        "exlimit": "max", "redirects": 1, "format": "json",
        "titles": "|".join(titles),
    })
    req = urllib.request.Request("https://en.wikipedia.org/w/api.php?" + q,
                                 headers={"User-Agent": "AxomExamBot/1.0 (educational)"})
    for attempt in range(4):
        try:
            data = json.load(urllib.request.urlopen(req, timeout=60))
            break
        except Exception as exc:
            if attempt == 3:
                return {}
            time.sleep(5 * (attempt + 1))
    pages = data.get("query", {}).get("pages", {})
    redirects = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
    out = {}
    for page in pages.values():
        if "missing" in page:
            continue
        title = page.get("title", "")
        text = page.get("extract", "")
        if text:
            out[norm(title)] = text
    for old, new in redirects.items():
        if norm(new) in out:
            out[norm(old)] = out[norm(new)]
    return out


def load_texts(urls):
    texts = {}
    todo = []
    for url in sorted(urls):
        path = CACHE / (re.sub(r"[^A-Za-z0-9_.-]+", "_", title_of(url)) + ".txt")
        if path.exists() and not path.read_text(encoding="utf-8").startswith("__ERROR__"):
            texts[url] = path.read_text(encoding="utf-8")
        else:
            todo.append(url)
    for i in range(0, len(todo), 20):
        batch = todo[i:i + 20]
        got = fetch_batch([title_of(u) for u in batch])
        for url in batch:
            text = got.get(norm(title_of(url)), "")
            if not text:
                # one retry alone, with a pause
                time.sleep(2)
                got2 = fetch_batch([title_of(url)])
                text = got2.get(norm(title_of(url)), "")
            if not text:
                text = "__ERROR__ no extract"
            texts[url] = text
            path = CACHE / (re.sub(r"[^A-Za-z0-9_.-]+", "_", title_of(url)) + ".txt")
            path.write_text(text, encoding="utf-8")
        time.sleep(2)
    return texts


def tokens(answer):
    return [w for w in norm(answer).split() if w not in STOP and len(w) >= 3]


def supported(answer, text):
    t = norm(text)
    if not t or t.startswith("__error__"):
        return False, ["source-error"]
    words = tokens(answer)
    if not words:
        return True, []
    hits, missing = 0, []
    for w in words:
        sw = stem(w)
        if w in t or sw in t:
            hits += 1
        else:
            missing.append(w)
    need = 1 if len(words) <= 2 else max(2, (len(words) + 1) // 2)
    return hits >= need, missing[:6]


def main():
    banks = {leaf: json.loads((BASE / leaf / "question-001.json").read_text(encoding="utf-8")) for leaf in LEAVES}
    urls = {q["source"] for bank in banks.values() for q in bank}
    texts = load_texts(urls)
    flags = []
    for leaf, bank in banks.items():
        for q in bank:
            ans = q["options"][q["correct"]]["en"]
            ok, missing = supported(ans, texts.get(q["source"], ""))
            if not ok:
                flags.append((leaf, q["id"], q["q"]["en"], ans, q["source"], missing))
    print(f"flagged {len(flags)} items")
    for row in flags:
        print(" | ".join(str(x) for x in row))


if __name__ == "__main__":
    main()
