# Open items

## Generated exam and topic pages still carry the seven-park claim

Fixed in data (commit 8934cf69 and 4ac77041): the note, thirteen quiz items, nine prose files.
The HTML under `exams/`, `topic/`, `mock-test/`, `exam-wise-mock-test/` is generated from that
data by `tools/build-*.js`. Those builders are not idempotent: a full run rewrote 321 pages
with whitespace and sitemap churn on 22 December 2026, so the run was reverted.

Next: run one builder at a time, review `git diff --stat`, and keep only pages whose diff is
the park count. The affected pages are the ones matching
`grep -rl "7 national parks\|seven national parks" --include=*.html .` (47 files on 22 Dec).
