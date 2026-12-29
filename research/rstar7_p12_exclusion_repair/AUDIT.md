# Independent audit of the \(P(12,4)\) repair

**Date:** 2026-12-29. Scope: `[proved]` conditional on accepted S6b/S6a and
saturation; finite integer checks `[verified]`. No official
Erdős–Selfridge / Erdős #7 claim is involved.

## 1. Audit verdict

The audit accepts the repair at the scratch proof level and supplies the
following checks:

1. **Refined inequality.** The S6d center is an independent draw from four
   \(x4\), four \(y4\) and four \(z4\) patterns. For fixed count vectors
   \(a,b,c\) summing to four, replacing
   \(\max_{y,z}\sum_i a_iS_{0,1,0}(i,y,z)\) by
   \(\frac1{16}\sum_{j,k}b_jc_k\sum_i a_iS_{0,1,0}(i,j,k)\) is a valid
   stronger upper bound. All other rays and constants are untouched.
2. **Table data.** Of 22 generated refined tables, two have
   \(C\)-metadata summing to three instead of four and are discarded; the
   remaining 20 valid tables cover all \(210\cdot495=103{,}950\) count
   pairs. A fresh pure-integer implementation reproduced every margin,
   coverage and \(q\)-robustness; minimum self margin is
   \(3{,}115{,}204{,}563{,}550\).
3. **Old tables.** The original strict all-fifteen census on the 1,550
   tracked records leaves 106 missing branches; the four supplementary
   robust rows reduce the bad set to allocation \((1,3,0)\). The old
   robust-only set gives 109 missing.
4. **Allocation \((1,3,0)\).** The old first-stage bound has no closing
   weight at \(q=(0,4,8)\) (exact dual certificate quoted in the report).
   This is why the refined inequality, not merely another table, is needed.
5. **Census.** With the refined rule, the strict all-fifteen census on all
   458 roots has `missing=0` for both per-\(q\) and robust policies. The
   verifier in this package reproduces the required count pattern.

## 2. Provenance and caveats

- The audit was performed independently of the census code; its scratch
  logs and the intermediate numerical LP search are historical and are not
  required for the proof.
- The refined tables are valid S6d tables only with the appended
  \(y4/z4\)-count weighting rule (1); they are not additional ordinary
  allocation rows for the old verifier.
- The original `research/rstar7_p12_exclusion/verify_p12.py` retained its
  earlier any-allocation closure and is not used by `scripts/verify_core.py`
  after this repair. Its `REPORT.md` carries a superseding note.
- The repaired proof remains conditional on S6b/S6a and saturation. It does
  not determine \(r^*_\infty(7)\).
