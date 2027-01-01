# Updating question pages

Edit the JSON bank on main. The **Sync question pages** workflow reads the latest main and checks for changes since the last successful sync. It rebuilds the existing English and Assamese Q&A lists, updates Quiz structured data where present, refreshes totals when needed and requests a GitHub Pages build. Check the Actions tab for the sync and the subsequent Pages deployment.

The workflow uses the short-lived GitHub Actions token. It does not need a personal token. It will only publish changes from main and never force pushes. If two pushes overlap, it uses the latest main and the last processed source commit in `tools/question-sync-base.txt`. Avoid editing that file manually.

## Supported edits

- Existing practice topics, trending topics, exam banks, current affairs and both mock-test collections.
- Update the stem, options, correct key and explanation together in both languages. An MCQ uses the option selected by the key. For direct-answer entries the answer field supplies the text.
- Include the file list in the bank's index when adding a question file. New topics also need their category registration and both HTML page templates.
- Notes and articles do not have a published question list to regenerate.

## Older exam and mock banks

The registry in `tools/question-links.json` associates the 30 older banks with the existing student pages. It records the exam, the destination file and the exact ID of each linked question. IDs can be reused in different exams. Do not rename a linked ID, move a linked row or change this registry as part of a routine content edit.

- The initial reconciliation used the current student-facing version for all 2,710 matching IDs. Revision `0605957eabf31a4d27b5f1f8b0519a535935fd31` preserves all pre-migration copies.
- Edit either the older bank or its linked paper or chapter on main. The next sync compares both sides with the last published pair. It copies the whole changed row including translations, choices, diagrams, keys and explanations. Concurrent edits to different IDs merge independently. Conflicting changes to one ID stop publication until both copies agree.
- The 74 unassigned mock items and five subject examples appear in Extra practice on the relevant existing hub in both languages. New unlinked questions in a registered bank also appear there. Paper sizes, marking rules and the order of existing questions are unchanged.
- When adding a new reserve file, register its hub and explicit links. Do not infer membership by matching a stem. Select all locally edited inputs together with repeated `--file` options, or use `--pending` after committing. Review linked JSON changes as well as HTML when running locally.

Invalid options, missing translations, missing files, unsupported diagrams, ambiguous lists or a reduction in the number of cards stop the run before publishing. Fix the reported source or template on main. The next push retries all pending changes. You can also run **Sync question pages** manually on main to retry the Pages build.

## Local checks

Use Git, Python 3.10 or later and Node.js 20 or later from the repository root. No extra packages are needed.

```sh
python3 -B tools/test-question-sync.py
python3 -B tools/test-linked-questions.py
python3 -B tools/sync-question-pages.py --pending --check
python3 -B tools/sync-question-pages.py --file data/exams/rrb-ntpc/mathematics/percentage/question-001.json --check
```

The check command exits with code 1 if HTML would change. Omit `--check` to write. Use `--file` for local uncommitted edits. Use `--pending` for changes committed since the checkpoint. Review the diff before committing. The CI shell script is intended only for the Actions runner.

The sync copies the source content. Factual verification of answers remains part of the separate question-bank audit.
