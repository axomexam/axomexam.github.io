#!/usr/bin/env bash
# audit/gate.sh <data-file> <base-snapshot> <batch>
# Runs every gate that a batch must pass, in order, and stops at the first failure.
# One command per batch instead of eight typed by hand.
set -u
F="$1"; BASE="$2"; B="$3"
fail=0
run() {
  name="$1"; shift
  out=$("$@" 2>&1); rc=$?
  line=$(printf '%s\n' "$out" | grep -E 'RESULT|PASS|FAIL|clean|issues' | tail -1)
  printf '%-22s %s\n' "$name" "$line"
  [ $rc -ne 0 ] && fail=1
}
echo "== batch $B"
echo "== $F"
run "audit_file"      python3 audit/audit_file.py "$F" --check
run "audit_advice"    python3 audit/audit_file.py "$F" --check --advice
run "crosscheck"      python3 audit/crosscheck.py --file "$F"
run "answer_positions" python3 audit/answer_positions.py "$F"
run "no_removal"      python3 audit/no_removal.py --file "$F" --base "$BASE"
run "verified_coverage" python3 audit/verified_coverage.py "$F" --check
run "scan_quality"    python3 audit/scan_quality.py "audit/deep-scan-$B.md" --file "$F"
run "digits"          python3 "audit/digits$B.py"
echo "== advice codes:"
python3 audit/audit_file.py "$F" --check --advice 2>&1 | grep -E '^  \[[0-9]+\]' | sed 's/^/   /' || true
echo "== crosscheck detail:"
python3 audit/crosscheck.py --file "$F" 2>&1 | grep -E '^[A-G]\.' | sed 's/^/   /'
echo "== RESULT: $([ $fail -eq 0 ] && echo ALL GATES PASS || echo GATE FAILED)"
exit $fail
