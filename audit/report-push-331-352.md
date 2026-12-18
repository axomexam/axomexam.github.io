# Push sweep — batches 331 to 352

22 files, 550 questions, run on 2026-12-17 before the push attempt.

| file | gate | crosscheck | positions | removal | coverage |
|---|---|---|---|---|---|
| indian-history/set-2.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| indian-history/set-3.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| indian-history/set-4.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| indian-history/set-5.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| indian-history/set-6.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| indian-history/set-7.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| indian-history/set-8.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| indian-history/set-9.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-10.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-11.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-12.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-13.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-14.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-15.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-16.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-17.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-18.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-19.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-20.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-7.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-8.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |
| polity/set-9.json | PASS | PASS 0 | A=7 (28%) B=6 (24%) C=6 (24%) D=6 (24%) | PASS | PASS |

## Totals

| | |
|---|---|
| batches | 331 to 352, 22 batches |
| files | 22 |
| questions | 550 |
| wrong answers fixed | 9 |
| structural fixes | 90 |
| explanations rewritten | 550 |
| commits since `68b8040` | 23 |

## Pre-push fix

polity/set-13 Q16 was a negative stem ("states that the Directive Principles are not enforceable"). It now
asks which Article makes them non-justiciable, keyed Article 37, quoted from the Directive Principles page.
After the fix the file passes gate, crosscheck, positions and coverage.

## Blocker

`git push` failed with 403:

    remote: Permission to axomexam/axomexam.github.io.git denied to ARATI1880.
    fatal: unable to access 'https://github.com/axomexam/axomexam.github.io.git/': 403

The remote URL holds no token, so git falls back to the credential helper, which supplies `GITHUB_TOKEN` of
ARATI1880 with `push: false` on this repo. `OH_GIT_CREDENTIAL_ACCESS_TOKEN_GITHUB` returns 401. The same
blocker hit batches 310 to 330 on 17 December and cleared once the owner supplied a PAT for `axomexam`.

Next step once a PAT exists:

    git push https://axomexam:<PAT>@github.com/axomexam/axomexam.github.io.git audit/batches-331-352
    tools/safe-push.sh origin main "https://axomexam:<PAT>@github.com/axomexam/axomexam.github.io.git"

then the PR, the async squash merge, the Pages build check, `progress.py --mark-pushed` and the live URL check.
