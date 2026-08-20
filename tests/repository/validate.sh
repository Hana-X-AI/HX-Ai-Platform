#!/usr/bin/env bash
# HX-Ai-Platform deterministic repository validation entry point
# (FOUNDATION-0001 R13, AC-05).
#
# Runs all thirteen deterministic checks. Every check reports PASS or FAIL
# individually; no check is silently skipped. On success the final line is
# exactly:
#
#     HX-Ai-Platform repository validation: PASS
#
# and the exit code is 0. Any failing check makes the final line read FAIL
# and the exit code non-zero.
set -u

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT" || exit 1
export PYTHONPATH="$REPO_ROOT"

CHECKS=(structure schemas agent_contracts receipts catalog_membership \
        baseline_libraries report_index evidence_paths coderabbit_config \
        markup workflows secrets control_registry \
        gates library_tiers)

failures=0
for check in "${CHECKS[@]}"; do
  if ! python3 -m "tests.repository.checks.$check"; then
    failures=$((failures + 1))
  fi
done

echo ""
echo "Checks executed: ${#CHECKS[@]} | failures: $failures"
if [ "$failures" -ne 0 ]; then
  echo "HX-Ai-Platform repository validation: FAIL"
  exit 1
fi
echo "HX-Ai-Platform repository validation: PASS"
