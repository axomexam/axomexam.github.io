#!/usr/bin/env bash
# Run on a clean checkout of main. Never overwrite a competing push.
set -euo pipefail
cd "$(dirname "$0")/.."
test -z "$(git status --porcelain --untracked-files=no)"
python3 -B tools/test-question-sync.py
python3 -B tools/test-linked-questions.py
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

for attempt in 1 2 3; do
  base=$(cat tools/question-sync-base.txt)
  # Existing pages and assets outside the question directories are needed for
  # sitemap reconciliation and for cache busting after an asset release.
  assets=false
  if ! git diff --quiet "$base" HEAD -- js css scripts/stamp-assets.js || [[ ! -f data/search-questions.json ]]; then
    assets=true
    if [[ "$(git config --bool core.sparseCheckout)" == true ]]; then
      git sparse-checkout disable
    fi
  fi
  python3 -B tools/backfill-question-pages.py
  python3 -B tools/sync-question-pages.py --pending
  python3 -B tools/refresh-student-site.py "$base"
  node tools/lib/held-exam-books.js
  if "$assets"; then
    node scripts/stamp-assets.js
    node scripts/stamp-assets.js --check
  fi
  git add -f -- data/search-questions.json
  if git diff HEAD --quiet; then
    echo "No pending question updates."
    python3 -B tools/publish-site.py
    exit 0
  fi
  python3 -B tools/sync-question-pages.py --since "$base" --check
  node tools/sync-home-hero-count.js --check

  while IFS= read -r -d '' path; do
    case "$path" in
      tools/question-sync-base.txt|data/counts.json|index.html|as/index.html|sitemap.xml|sw.js) ;;
      data/exam-mock-sets/*|data/exams/*)
        # Only pre-registered copies may be changed by the three-way merge.
        python3 -B tools/question_links.py "$path"
        git add -u -- "$path" ;;
      *.html) "$assets" || [[ "$path" =~ ^(as/)?(topic|exams|current-affairs|mock-test|exam-wise-mock-test)/.*/index.html$ ]] || exit 1 ;;
      *) echo "Unexpected file: $path" >&2; exit 1 ;;
    esac
    test -s "$path"
  done < <(git diff --name-only -z)
  git add -u -- '*.html' sw.js sitemap.xml data/counts.json tools/question-sync-base.txt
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
