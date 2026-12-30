#!/usr/bin/env bash
# Reproduce the independent codimension-three audit.
# Only writes under .work/p7_allslab_threshold_audit/.
set -euo pipefail
cd "$(dirname "$0")/../.."
D=research/p7_allslab_threshold
OUT=.work/p7_allslab_threshold_audit
mkdir -p "$OUT"
python3 "$D/audit_census.py" > "$OUT/audit_census.out" 2>&1
python3 "$D/audit_s6b_crosscheck.py" > "$OUT/audit_s6b_crosscheck.out" 2>&1
python3 "$D/audit_s6b_k0.py" > "$OUT/audit_s6b_k0.out" 2>&1
python3 "$D/audit_k0_s6d.py" > "$OUT/audit_k0_s6d.out" 2>&1
python3 "$D/audit_s6d_thresholds.py" > "$OUT/audit_s6d_thresholds.out" 2>&1
python3 "$D/audit_s6b_k1.py" > "$OUT/audit_s6b_k1.out" 2>&1
python3 "$D/audit_s6b_source_modes.py" > "$OUT/audit_s6b_source_modes.out" 2>&1
echo "run_all complete"
