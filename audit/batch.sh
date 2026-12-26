#!/usr/bin/env bash
# audit/batch.sh <batch> <data-file> <base-snapshot> [checker]
# One command for a whole batch: prove, write, verify, scan, ledger, gates.
# Every step is skipped when its script does not exist, so a batch can be driven from the moment it has
# anything at all. Stops before the commit: committing stays a human decision.
set -u
B="$1"; F="$2"; BASE="$3"; CHECK="${4:-}"
step() { name="$1"; shift; if "$@" >/tmp/step.log 2>&1; then echo "  ok   $name"; else echo "  FAIL $name"; tail -5 /tmp/step.log; exit 1; fi; }
have() { [ -f "$1" ]; }

echo "== batch $B — $F"
[ -n "$CHECK" ] && have "$CHECK" && step "checker" python3 "$CHECK"
have "audit/facts$B.py"    && step "facts"     python3 "audit/facts$B.py"
for w in "audit/fix$B.py" "audit/seriesfix$B.py" "audit/foldfix$B.py" "audit/mirrorfix$B.py" "audit/analogyfix$B.py" "audit/classifyfix$B.py" "audit/seriesfix$B.py"; do
  have "$w" && step "writer ($(basename "$w"))" python3 "$w"
done
have "audit/mkverified$B.py" && step "verified" python3 "audit/mkverified$B.py"
have "audit/scan$B.py"       && step "deep scan" python3 "audit/scan$B.py"
have "audit/close_$B.py"     && step "ledger"    python3 "audit/close_$B.py"
have "audit/digits$B.py"     && step "digits"    python3 "audit/digits$B.py"
have "audit/report.py"       && step "report"    bash -c "python3 audit/report.py '$F' --batch '$B' > 'audit/report-batch-$B.md'"
echo "== gates"
./audit/gate.sh "$F" "$BASE" "$B" | tail -20
