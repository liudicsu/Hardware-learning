#!/usr/bin/env bash
# Run every Month 12 stdlib toy and compare with examples/month-12/expected/.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
OUT="$(mktemp -d)"
trap 'rm -rf "$OUT"' EXIT
fail=0

run_diff () {
  local name="$1" script="$2" exp="$ROOT/expected/$1.txt"
  python3 "$script" > "$OUT/$name.txt"
  if diff -u "$exp" "$OUT/$name.txt" > "$OUT/$name.diff"; then
    echo "same $name"
  else
    echo "DIFF $name ($OUT/$name.diff)"
    head -n 40 "$OUT/$name.diff"
    fail=1
  fi
}

run_diff canfd_bittiming_tdc_toy "$ROOT/canfd-bittiming-tdc/canfd_bittiming_tdc_toy.py"
run_diff capstan_tendon_toy "$ROOT/capstan-tendon-mechanisms/capstan_tendon_toy.py"
run_diff qdd_actuator_toy "$ROOT/qdd-actuator-sizing/qdd_actuator_toy.py"

exit $fail
