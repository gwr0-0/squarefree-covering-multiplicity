# Finite upper bounds at \(p=13\) and \(p=17\)

**Date:** 2026-12-30. **Scope:** squarefree box-cover checkpoint. This is
not the official Erdős–Selfridge / Erdős #7 problem.

This package records two explicit finite-dimension upper bounds and two
small exact \(n=3\) values:

\[
6\le r^*_\infty(13)\le10,\qquad 7\le r^*_\infty(17)\le13,
\]
\[
r_{13}^*(3)=11,\qquad r_{17}^*(3)=13.
\]

The lower bounds \(r^*_\infty(13)\ge6\) and \(r^*_\infty(17)\ge7\) are the
already-accepted staircase bounds of [STATUS S8](../../STATUS.md#s8).

| Claim | Witness / argument | Size |
|---|---|---|
| \(r^*_\infty(13)\le10\) | [data/p13_n4_r10.json](data/p13_n4_r10.json): 42 boxes, 5 directions, 10 per direction | free \(Q_4\), \(q=(3,7,9,13)\): 2,457 points; full \(B_4(13)\): 96,577 points |
| \(r_{13}^*(3)=11\) | [data/p13_n3_r11.json](data/p13_n3_r11.json) plus the elementary \(r=10\) obstruction | free \(q=(2,6,8)\): 96 points; full \(B_3(13)\): 4,199 points |
| \(r^*_\infty(17)\le13\) | [data/p17_n3_r13.json](data/p17_n3_r13.json): 52 boxes, 4 directions, 13 per direction | free \(Q_3\), \(q=(4,6,10)\): 240 points; full \(B_3(17)\): 7,429 points |
| \(r_{17}^*(3)=13\) | the above witness plus capacity \(288/385<1\) for \(r=12\) | exact rational |

All witnesses are singleton-free inside their free box. Adding the
\(r\) singleton boxes per coordinate outside the free box gives the full
box cover. The witness files, hashes, and every finite check are in
[verify.py](verify.py) and [REPORT.md](REPORT.md).

## Run

From the repository root:

```sh
python3 -B research/rstar13_rstar17_finite/verify.py
```

Expected final line:

```text
PASS rstar13_rstar17_finite
```

The verifier uses only the Python standard library and reruns the free-
and full-box enumerations, the \(r=10,n=3\) integer obstruction, and the
\(r=12,n=3\) capacity comparison.

## Scope

The upper bounds are explicit constructions, not solver `FEASIBLE`
outputs. The CP-SAT searches described in [REPORT.md](REPORT.md) were used
only to find the witnesses; their `INFEASIBLE`/`UNKNOWN` statuses are
reported separately as search boundaries and are not used in the claims
above. The searches do not decide \(r^*_\infty(13)\) or
\(r^*_\infty(17)\); both remain `[open]`.
