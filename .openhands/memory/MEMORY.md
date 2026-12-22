# Project memory — axomexam.github.io question-bank audit

- `AGENTS.md` section "Where the audit stands" is the live status table; every number there must come
  from `python3 audit/progress.py` and `python3 audit/index_reports.py` (they must agree).
- One file = one batch. Push only on the owner's word; threshold is 100 *wrong answers*, not
  explanation work.
- Trap that cost real work in batch 687: never apply Assamese option glosses by index after a
  position rebalance — the option objects have moved. Apply glosses by matching the English option
  text, and afterwards compare each keyed option with `git show HEAD:` to prove no key crossed.
- `deep_check.py` only inspects rows whose `source` contains `wikipedia.org` and requires every
  answer word (>3 chars, 5-char prefix match) to appear on the page. A synonym in the keyed option
  ("Lengthiest" vs the page's "longest") shows up as a false ANSWER; record such rows as
  "local reasoning or standard reference" with the URL and quote in `logic`.
- `audit_file.py` tautology gate: fires only when `norm(answer)` is inside `norm(explanation)` AND
  the explanation is under 100 chars. Lengthening past 100 clears it while still naming the answer.

## Session 2026-12-22
- Batches 764-767 pushed as PR #133, squash `f80bfa1f`, record `fcc6d4b4`.
- Token quirk above.
