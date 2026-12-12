#!/usr/bin/env python3
"""Balance the answer keys of the hand-authored English topic banks.

The banks under data/content/english were written with the natural answer
first, so whole sections ended up 100% "option A". This tool moves each
correct option to a balanced slot, then rewrites every option-letter reference
in the answer and explanation so the text still points at the same option.

It never invents or reorders the *meaning* of an option: the option object that
was correct stays correct, only its position changes. Questions whose options
only make sense in the written order ("none of the above", figures) are left
untouched. Error-spotting is not listed below on purpose: its options are the
sentence parts in reading order, so moving them would scramble the sentence.

It also rebuilds the static question block and the JSON-LD accepted answers on
the matching English and Assamese topic pages, so the served HTML and the JSON
runtime agree.

Usage:
    python3 tools/balance-english-content-keys.py --check
    python3 tools/balance-english-content-keys.py
"""

import html
import json
import os
import random
import re
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = "--check" in sys.argv

BANKS = [
    ("data/content/english/grammar/tenses.json",
     "topic/english/grammar/tenses/index.html"),
    ("data/content/english/grammar/subject-verb-agreement.json",
     "topic/english/grammar/subject-verb-agreement/index.html"),
    ("data/content/english/grammar/active-passive-voice.json",
     "topic/english/grammar/active-passive-voice/index.html"),
    ("data/content/english/grammar/direct-indirect-speech.json",
     "topic/english/grammar/direct-indirect-speech/index.html"),
    ("data/content/english/grammar/articles-and-determiners.json",
     "topic/english/grammar/articles-and-determiners/index.html"),
    ("data/content/english/parts-of-speech.json",
     "topic/english/parts-of-speech/index.html"),
    ("data/content/english/sentence-structure/clauses.json",
     "topic/english/sentence-structure/clauses/index.html"),
    ("data/content/english/sentence-structure/punctuation.json",
     "topic/english/sentence-structure/punctuation/index.html"),
    ("data/content/english/sentence-structure/types-of-sentences.json",
     "topic/english/sentence-structure/types-of-sentences/index.html"),
    ("data/content/english/vocabulary/sentence-rearrangement.json",
     "topic/english/vocabulary/sentence-rearrangement/index.html"),
]

LETTERS = "ABCD"
POSITIONAL = re.compile(
    r"\b(all|none|both|neither|either)\s+(of\s+)?(the\s+)?(above|these|them)\b"
    r"|\bboth\s+[ABCD]\b"
    r"|^\s*[ABCD]\s*(and|or)\s*[ABCD]\s*$",
    re.I,
)

KEYWORDS = (
    r"correct\s+option\s+is"
    r"|correct\s+answer\s+is"
    r"|Options?"
    r"|Part"
    r"|part"
    r"|শুদ্ধ\s+উত্তৰ"
    r"|শুদ্ধ"
)
REF = re.compile(
    r"(?P<kw>(?:" + KEYWORDS + r"))(?P<ws>\s*)"
    r"(?P<kwl>[ABCD](?:\s*(?:,|/|&|\band\b|\bor\b)\s*[ABCD])*)"
    r"|\((?P<paren>[ABCD])\)"
    r"|(?<![A-Za-z])(?P<bare>[ABCD])(?=\s*[\(\)])"
    r"|(?<![A-Za-z])(?P<aspart>[ABCD])(?=\s*অংশ)"
    r"|(?<![A-Za-z])(?P<list>[ABCD](?:\s*(?:,|/|&|\band\b|\bor\b)\s*[ABCD])+)(?![A-Za-z])"
)


def options(q):
    """Return [(en, as, raw)] in display order, whatever the stored shape."""
    raw = q["options"]
    out = []
    if isinstance(raw, dict):
        en = raw.get("en", [])
        as_ = raw.get("as", [])
        for i in range(max(len(en), len(as_))):
            e = en[i] if i < len(en) else ""
            a = as_[i] if i < len(as_) else ""
            out.append((e, a, {"en": e, "as": a}))
    else:
        for o in raw:
            if isinstance(o, str):
                out.append((o, o, o))
            else:
                out.append((o.get("en", ""), o.get("as", ""), o))
    return out


def set_options(q, ordered):
    raw = q["options"]
    if isinstance(raw, dict):
        q["options"] = {
            "en": [o[0] for o in ordered],
            "as": [o[1] for o in ordered],
        }
    else:
        q["options"] = [o[2] for o in ordered]


def balanced_targets(n, seed):
    """A balanced A/B/C/D sequence that looks random and never runs long.

    Build one shuffled round of the letters that still have quota, then jitter
    with random swaps while keeping the longest run at two. A plain shuffle of
    the balanced multiset can leave a block of three or more equal keys (or, at
    this size, fail to find a clean one at all), which reads as another
    pattern. The seed is per bank, so two banks of the same length do not share
    a sequence.
    """
    counts = [n // 4 + (1 if i < n % 4 else 0) for i in range(4)]
    rnd = random.Random(seed)
    seq = []
    while sum(counts):
        letters = [i for i in range(4) if counts[i] > 0]
        rnd.shuffle(letters)
        if seq and letters[0] == seq[-1] and len(letters) > 1:
            letters = letters[1:] + letters[:1]
        for letter in letters:
            seq.append(letter)
            counts[letter] -= 1

    def longest_run(items):
        best = run = 1
        for i in range(1, len(items)):
            run = run + 1 if items[i] == items[i - 1] else 1
            best = max(best, run)
        return best

    for _ in range(n * 8):
        i = rnd.randrange(n)
        j = rnd.randrange(n)
        if seq[i] == seq[j]:
            continue
        seq[i], seq[j] = seq[j], seq[i]
        if longest_run(seq) > 2:
            seq[i], seq[j] = seq[j], seq[i]
    return seq


def permute(count, old, target):
    """Map old option index -> new option index."""
    others = [i for i in range(count) if i != old]
    slots = [p for p in range(count) if p != target]
    mapping = {old: target}
    mapping.update(dict(zip(others, slots)))
    inverse = {v: k for k, v in mapping.items()}
    return mapping, inverse


def remap_letters(match, mapping):
    if match.group("kw"):
        letters = re.sub(r"[ABCD]", lambda m: LETTERS[mapping[LETTERS.index(m.group(0))]], match.group("kwl"))
        return match.group("kw") + match.group("ws") + letters
    for group in ("paren", "bare", "aspart", "list"):
        value = match.group(group)
        if value is not None:
            mapped = re.sub(r"[ABCD]", lambda m: LETTERS[mapping[LETTERS.index(m.group(0))]], value)
            if group == "paren":
                return "(" + mapped + ")"
            return mapped
    return match.group(0)


def remap(text, mapping):
    if not text:
        return text
    return REF.sub(lambda m: remap_letters(m, mapping), text)


def eligible(q):
    opts = options(q)
    if len(opts) != 4:
        return False
    if any(o[2] and isinstance(o[2], dict) and o[2].get("fig") for o in opts):
        return False
    if any(POSITIONAL.search(o[0] or "") or POSITIONAL.search(o[1] or "") for o in opts):
        return False
    texts = [o[0].strip() for o in opts]
    if len(set(texts)) != 4:
        return False
    return True


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def ref_text_ok(q, lang, text):
    """Every quoted option that sits beside a letter must be that option."""
    opts = options(q)
    problems = []
    for m in re.finditer(r"correct\s+option\s+is\s+([ABCD])\s*\(?[“\"']?([^)”\"']+)[”\"']?\)?", text):
        letter, quoted = m.group(1), m.group(2)
        target = opts[LETTERS.index(letter)][0 if lang == "en" else 1]
        if norm(quoted) and norm(target) and norm(quoted) not in norm(target) and norm(target) not in norm(quoted):
            problems.append("%s: says %s (%s) but option is %s" % (lang, letter, quoted, target))
    for m in re.finditer(r"[“\"']([^”\"']{1,80})[”\"']\s*\(([ABCD])\)", text):
        quoted, letter = m.group(1), m.group(2)
        target = opts[LETTERS.index(letter)][0 if lang == "en" else 1]
        if norm(quoted) and norm(target) and norm(quoted) not in norm(target) and norm(target) not in norm(quoted):
            problems.append("%s: (%s) is next to %r but option is %r" % (lang, letter, quoted, target))
    return problems


def correct_letter_ok(q):
    """The explanation must name the letter that actually holds the key."""
    letter = LETTERS[q["correct"]]
    answer = options(q)[q["correct"]][0]
    ex = q.get("explanation") or {}
    for text in (ex.get("en", ""), ex.get("as", "")):
        for m in re.finditer(r"correct\s+(?:option|answer)\s+is\s+([ABCD])\b", text):
            if m.group(1) != letter:
                return False, "en names %s but key is %s" % (m.group(1), letter)
        for m in re.finditer(r"শুদ্ধ\s+উত্তৰ\s+([ABCD])\b", text):
            if m.group(1) != letter:
                return False, "as names %s but key is %s" % (m.group(1), letter)
    return True, answer


def apply_bank(path):
    data = json.load(open(path, encoding="utf-8"))
    qs = data["questions"]
    idx = [i for i, q in enumerate(qs) if eligible(q)]
    targets = balanced_targets(len(idx), zlib.crc32(path.encode("utf-8")))
    changes = []
    for i, target in zip(idx, targets):
        q = qs[i]
        old = q["correct"]
        if old == target:
            continue
        opts = options(q)
        mapping, inverse = permute(4, old, target)
        ordered = [None] * 4
        for old_i, new_i in mapping.items():
            ordered[new_i] = opts[old_i]
        before_answer = opts[old][0]
        def lang_text(value, key):
            if isinstance(value, dict):
                return value.get(key, "")
            return value if key == "en" else ""

        original = {
            "a": {k: lang_text(q.get("a"), k) for k in ("en", "as")},
            "explanation": {k: lang_text(q.get("explanation"), k) for k in ("en", "as")},
        }

        set_options(q, ordered)
        q["correct"] = target
        for field in ("a", "explanation"):
            value = q.get(field)
            if isinstance(value, dict):
                for lang in ("en", "as"):
                    value[lang] = remap(value.get(lang, ""), mapping)
            elif isinstance(value, str):
                q[field] = remap(value, mapping)

        after_answer = options(q)[q["correct"]][0]
        assert after_answer == before_answer, (path, i, before_answer, after_answer)
        changes.append((i, old, target, mapping, inverse, original))

    dist = [0, 0, 0, 0]
    for q in qs:
        if isinstance(q.get("correct"), int) and 0 <= q["correct"] <= 3:
            dist[q["correct"]] += 1

    problems = []
    seq = [q["correct"] for q in qs if isinstance(q.get("correct"), int)]
    run = best = 1
    for a, b in zip(seq, seq[1:]):
        run = run + 1 if a == b else 1
        best = max(best, run)
    if best > 2:
        problems.append("%s: key run of %d" % (path, best))

    for i, old, target, mapping, inverse, original in changes:
        q = qs[i]
        ok, detail = correct_letter_ok(q)
        if not ok:
            problems.append("%s q%d: %s" % (path, i + 1, detail))
        for field in ("a", "explanation"):
            for lang in ("en", "as"):
                before = original[field][lang]
                after = lang_text(q.get(field), lang)
                if remap(after, inverse) != before:
                    problems.append("%s q%d %s.%s: inverse remap mismatch" % (path, i + 1, field, lang))
                for p in ref_text_ok(q, lang, after):
                    problems.append("%s q%d %s.%s: %s" % (path, i + 1, field, lang, p))
    return data, changes, dist, problems, best


# ---------- page rendering ----------

def esc(s):
    s = str(s or "")
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def render_item(q, n, lang):
    opts = options(q)
    if lang == "en":
        parts = ['<div class="qa-item qs4"><div class="qs5" lang="en">Q%d. %s</div>'
                 % (n, esc(q["q"]["en"]))]
        if q["q"].get("as"):
            parts.append('<div class="qs10" lang="as">%s</div>' % esc(q["q"]["as"]))
        parts.append('<div class="qs8">')
        for j, (en, as_, _raw) in enumerate(opts):
            span = (' <span class="qs2" lang="as">%s</span>' % esc(as_)) if as_ and as_ != en else ""
            parts.append('<div class="qs1" lang="en">(%s) %s%s</div>' % (LETTERS[j], esc(en), span))
        parts.append("</div>")
        parts.append('<div class="qs6" lang="en"><strong>Answer:</strong> <span>%s</span></div>'
                     % esc(q["a"]["en"]))
        if q["a"].get("as") and q["a"]["as"] != q["a"]["en"]:
            parts.append('<div class="qs9" lang="as">%s</div>' % esc(q["a"]["as"]))
        parts.append('<div class="qs7" lang="en"><strong>Explanation:</strong> %s</div>'
                     % esc(q["explanation"]["en"]))
        if q["explanation"].get("as"):
            parts.append('<div class="qs9" lang="as">%s</div>' % esc(q["explanation"]["as"]))
        parts.append("</div>")
        return "".join(parts)

    parts = ['<div class="qa-item qs4"><div class="qs5" lang="as">%d. %s</div>'
             % (n, esc(q["q"]["as"]))]
    parts.append('<div class="qs8">')
    for j, (en, as_, _raw) in enumerate(opts):
        if as_ and as_ != en:
            parts.append('<div class="qs1" lang="as">(%s) %s <span class="qs3" lang="en">(%s)</span></div>'
                         % (LETTERS[j], esc(as_), esc(en)))
        else:
            parts.append('<div class="qs1" lang="en">(%s) %s</div>' % (LETTERS[j], esc(en)))
    parts.append("</div>")
    parts.append('<div class="qs6" lang="as"><strong>উত্তৰ:</strong> <span>%s</span></div>'
                 % esc(q["a"]["as"]))
    parts.append('<div class="qs7" lang="as"><strong>ব্যাখ্যা:</strong> %s</div>'
                 % esc(q["explanation"]["as"]))
    parts.append("</div>")
    return "".join(parts)


def find_div_end(s, start):
    depth = 0
    i = start
    while i < len(s):
        if s.startswith("<div", i):
            depth += 1
            i += 4
            continue
        if s.startswith("</div>", i):
            depth -= 1
            i += 6
            if depth == 0:
                return i
            continue
        i += 1
    return -1


def replace_qa_block(page, questions, lang):
    start = page.find('<div class="qa-list qs21">')
    if start < 0:
        raise SystemExit("no qa-list in page")
    end = find_div_end(page, start)
    heading = ("%d Questions with Answers" % len(questions)) if lang == "en" else (
        "%d টা প্ৰশ্ন আৰু উত্তৰ" % len(questions))
    inner = '<div class="qa-list qs21"><h2 class="qs22">%s</h2>' % heading
    inner += "".join(render_item(q, i + 1, lang) for i, q in enumerate(questions))
    inner += "</div>"
    return page[:start] + inner + page[end:]


def replace_jsonld(page, questions):
    def fix(match):
        try:
            data = json.loads(match.group(2))
        except Exception:
            return match.group(0)
        for node in data.get("@graph", []):
            if node.get("@type") != "Quiz":
                continue
            parts = node.get("hasPart", [])
            for q, item in zip(questions, parts):
                item["text"] = q["q"]["en"]
                item.setdefault("acceptedAnswer", {})["text"] = q["a"]["en"]
        return match.group(1) + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + match.group(3)

    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix, page, flags=re.S)


def main():
    for bank_rel, page_rel in BANKS:
        bank_path = os.path.join(ROOT, bank_rel)
        data, changes, dist, problems, longest = apply_bank(bank_path)
        n = sum(dist)
        print("%-62s n=%3d  A/B/C/D=%s  moved=%d  maxrun=%d"
              % (bank_rel.replace("data/content/english/", ""), n,
                 "/".join(str(x) for x in dist), len(changes), longest))
        for p in problems:
            print("  !!", p)

        if CHECK:
            continue

        json.dump(data, open(bank_path, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=2)
        with open(bank_path, "a", encoding="utf-8") as fh:
            fh.write("\n")

        for page_path, lang in (
            (os.path.join(ROOT, page_rel), "en"),
            (os.path.join(ROOT, "as", page_rel), "as"),
        ):
            page = open(page_path, encoding="utf-8").read()
            page = replace_qa_block(page, data["questions"], lang)
            page = replace_jsonld(page, data["questions"])
            with open(page_path, "w", encoding="utf-8") as fh:
                fh.write(page)

    print("check only" if CHECK else "written")


if __name__ == "__main__":
    main()
