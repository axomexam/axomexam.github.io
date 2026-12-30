#!/usr/bin/env bash
# Run on a clean checkout of main. Never overwrite a competing push.
set -euo pipefail
cd "$(dirname "$0")/.."
test -z "$(git status --porcelain --untracked-files=no)"
python3 -B tools/test-question-sync.py
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

for attempt in 1 2 3; do
  base=$(cat tools/question-sync-base.txt)
  python3 -B tools/backfill-question-pages.py
  python3 -B tools/sync-question-pages.py --pending
  if git diff --quiet; then
    echo "No pending question updates."
    python3 -B tools/publish-site.py
    exit 0
  fi
  python3 -B tools/sync-question-pages.py --since "$base" --check
  node tools/sync-home-hero-count.js --check

  while IFS= read -r -d '' path; do
    case "$path" in
      tools/question-sync-base.txt|data/counts.json|index.html|as/index.html) ;;
      */index.html) [[ "$path" =~ ^(as/)?(topic|exams|current-affairs|mock-test|exam-wise-mock-test)/ ]] || exit 1 ;;
      *) echo "Unexpected file: $path" >&2; exit 1 ;;
    esac
    test -s "$path"
    git add -u -- "$path"
  done < <(git diff --name-only -z)
  git diff --cached --check
  git commit -m "Sync English and Assamese question pages from $(git rev-parse --short HEAD)"
  bash tools/safe-push.sh origin main || echo "Checking remote status"
  git fetch --quiet origin main
  if git merge-base --is-ancestor HEAD origin/main; then
    python3 -B tools/publish-site.py
    exit 0
  fi
  if git merge-base --is-ancestor origin/main HEAD; then
    echo "GitHub refused the generated commit." >&2
    exit 1
  fi
  echo "Main changed during sync. Rebuilding from latest main."
  git switch --detach origin/main
done
echo "Main kept changing. Run the workflow again." >&2
exit 1
