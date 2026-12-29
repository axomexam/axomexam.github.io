# Updating question pages

Edit the JSON bank on main. The **Sync question pages** workflow reads the latest main and checks for changes since the last successful sync. It rebuilds the existing English and Assamese Q&A lists, updates Quiz structured data where present, refreshes totals when needed and requests a GitHub Pages build. Check the Actions tab for the sync and the subsequent Pages deployment.

The workflow uses the short-lived GitHub Actions token. It does not need a personal token. It will only publish changes from main and never force pushes. If two pushes overlap, it uses the latest main and the last processed source commit in `tools/question-sync-base.txt`. Avoid editing that file manually.

## Supported edits

- Existing practice topics, trending topics, exam banks, current affairs and both mock-test collections.
- Update the stem, options, correct key and explanation together in both languages. An MCQ uses the option selected by the key. For direct-answer entries the answer field supplies the text.
- Include the file list in the bank's index when adding a question file. New topics also need their category registration and both HTML page templates.
- Notes, articles and reserve mock questions have no published question list to regenerate.

Invalid options, missing translations, missing files, unsupported diagrams, ambiguous lists or a reduction in the number of cards stop the run before publishing. Fix the reported source or template on main. The next push retries all pending changes. You can also run **Sync question pages** manually on main to retry the Pages build.

## Local checks

Use Git, Python 3.10 or later and Node.js 20 or later from the repository root. No extra packages are needed.

```sh
python3 -B tools/test-question-sync.py
python3 -B tools/sync-question-pages.py --pending --check
python3 -B tools/sync-question-pages.py --file data/exams/rrb-ntpc/mathematics/percentage/question-001.json --check
```

The check command exits with code 1 if HTML would change. Omit `--check` to write. Use `--file` for local uncommitted edits. Use `--pending` for changes committed since the checkpoint. Review the diff before committing. The CI shell script is intended only for the Actions runner.

The sync copies the source content. Factual verification of answers remains part of the separate question-bank audit.
