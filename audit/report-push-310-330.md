# Push report — batches 310 to 330 (21 batches, 28 files, 525 questions)

Attempted 2026-12-17. **Merged: PR #116, squash commit `6b889ae7c6b7`, Pages build success.** The first
attempt failed on credentials; the section below records why, and what fixed it.

## Outcome

PR #116 (https://github.com/axomexam/axomexam.github.io/pull/116) squash merged as `6b889ae7c6b7`. The
tree is identical to the audited branch tip `18c233c`. The workflow "pages build and deployment"
completed with conclusion success on `6b889ae`.

## Why the first push attempt failed

```
remote: Permission to axomexam/axomexam.github.io.git denied to ARATI1880.
fatal: unable to access 'https://github.com/axomexam/axomexam.github.io.git/': The requested URL returned error: 403
```

The remote URL carries no embedded token any more (`https://github.com/axomexam/axomexam.github.io.git`),
so git falls back to the credential helper, which hands out the `GITHUB_TOKEN` of the account
**ARATI1880**. That account has no write access:

| credential | identity | repo permission |
|---|---|---|
| `$GITHUB_TOKEN` | ARATI1880 | `push: false`, `admin: false` |
| `$OH_GIT_CREDENTIAL_ACCESS_TOKEN_GITHUB` | — | 401 Bad credentials |
| `git remote get-url origin` | no token embedded | — |

The owner supplied a PAT for `axomexam` (push and admin true). The push used the token in the push URL
only, so nothing was written to `.git/config`:

```
git push https://axomexam:<PAT>@github.com/axomexam/axomexam.github.io.git audit/batches-310-330
tools/safe-push.sh origin main "https://axomexam:<PAT>@github.com/axomexam/axomexam.github.io.git"
```

## What is ready to push

| | |
|---|---|
| Batches | 310 to 330 (21 batches) |
| Files | 28 (geography 18-20, indian-history 1, 10-20, assam-literature 2, 11-15, 18, polity 1-6) |
| Questions | 525 |
| Commits | 22 since `68b8040` (21 batch commits plus the whole-bank deep check) |
| Branch | `audit/batches-310-330` |
| Working tree | clean |

## Gate sweep over all 28 changed files

| check | result |
|---|---|
| `audit_file.py --check` | 28/28 PASS |
| `crosscheck.py` | 28/28 with A0 C0 E0 F0 |
| `answer_positions.py` | 28/28 PASS (A7 B6 C6 D6) |
| `no_removal.py` | PASS |
| `verified_coverage.py` | 28/28 PASS |
| blind re-audit | 21/21 batches at 5/5 |

## What the 21 batches changed

| | |
|---|---|
| Wrong answers fixed | 11 |
| Structural fixes | 24 |
| Explanations rewritten | 525 (every question, EN and AS) |
| Answer positions rebalanced | every file to A7 B6 C6 D6 |

### The 11 wrong answers

| batch | file | q | was | now |
|---|---|---|---|---|
| 310 | geography/set-18 | 17 | most populous city, keyed Tokyo | UN estimates, keyed Jakarta |
| 313 | indian-history/set-1 | 9 | Sukapha from Upper Burma, keyed Mong Mao | route from China (Yunnan) |
| 315 | indian-history/set-11 | 13 | Rigvedic assembly keyed Vidatha | Basham's reading, keyed Samiti |
| 319 | indian-history/set-15 | 2 | Qutb Minar completed, keyed Aibak | keyed Iltutmish |
| 319 | indian-history/set-15 | 23 | Mahmud Gawan keyed military conquest | keyed administration and reform |
| 323 | indian-history/set-19 | 12 | keyed Shudras and women | keyed Dalits and women |
| 324 | indian-history/set-20 | 22 | keyed Nehru | keyed Ambedkar |
| 324 | indian-history/set-20 | 9 | Home Rule League 1916, keyed Besant | second league at Adyar, keyed Besant |
| 326 | polity/set-2 | 9 | Supreme Court strength 34 | 38, dated "as of 2026" |
| 329 | polity/set-5 | 22 | BTR has four districts | five (Tamulpur added) |
| 329 | polity/set-5 | 9 | Governor's ordinance Article 213 | President's ordinance Article 123 |

### Patterns worth carrying forward

1. Numbers that moved: Supreme Court strength 34 to 38, BTR districts 4 to 5. Both had a date or a
   table on the page that settled them.
2. Article numbers that no page prints: 214, 300A, 153, 213, 64, 123, 243K. In each case the stem
   moved to a fact the page does state, rather than keeping an unsourced number.
3. Negative stems in lower case ("and not to foreigners") slip past crosscheck rule E, which matches
   NOT in capitals only. Found twice, in batches 329 and 330.
4. Popular labels are not on Wikipedia: "Father of the Indian Constitution", "Tea Capital of India",
   "Manchester of Assam". Rule 11 holds.
5. Two-answer frames: "President of the Constituent Assembly" needed "permanent" because Sinha and
   Prasad are both on the page.
