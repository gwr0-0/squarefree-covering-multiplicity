# p11-rem8: exact closure of all eight remaining p=11, n=36 rows

> **Archive note.** This is the checked working report. Its original scratch
> directory was `.work/p11_rem8/`; in this tracked package the scripts and
> data are under `research/rstar11_n35_n36/n36/`, with supporting modules in
> the sibling `n36_g3lp/` and `p11_row3152/` directories. The tracked
> promotion and the final scope are in `../REPORT.md`. In particular, the
> staged scripts verify the eight final rows and the arithmetic; the
> preceding 37,250-class baseline is inherited from the earlier working
> chain, so the full `37,258/37,258` headline is conditional on that
> inherited baseline.

Date 2026-12-28. Fresh-context subagent `p11-rem8`. All new files are under
`.work/p11_rem8/`. No Git-tracked file was modified, staged, added, committed
or pushed. Nothing here concerns the official Erdős–Selfridge / Erdős #7
problem.

## 0. Headline

**All eight rows left open after `.work/p11_rem10` (42, 44, 45, 84, 85, 147,
148, 258) are closed in scratch.** The accounting moves from the inherited
baseline **37,250 / 37,258** to

```
37,258 of 37,258 shape classes closed; 0 unresolved.
```

Because this is the complete inherited n=36, p=11, r=5, K=4 shape
classification, **the scratch accounting now excludes a 5-admissible cover at
n=36** (subject to the inherited shape-classification and inequalities).
This is scratch-only; tracked `STATUS.md` was not edited, and the lead should
audit and record the consequence. n=35 and the all-`n` statement
`r^*_infty(11) >= 6` are not claimed here.

| row | base over-cover | T0 after initial masters | closing step | final remaining |
|---:|---:|---:|---|---:|
| 45 | 2,232 | 60 | 60 exact residual certificates | 0 |
| 85 | 3,442 | 366 | 366 exact residual certificates | 0 |
| 42 | 5,048 | 1,213 | 79 greedy residual-weight masters | 0 |
| 44 | 8,384 | 1,012 | 49 greedy residual-weight masters | 0 |
| 84 | 4,306 | 1,737 | 92 greedy residual-weight masters | 0 |
| 147 | 6,231 | 1,333 | 92 greedy residual-weight masters | 0 |
| 148 | 2,688 | 1,093 | 70 greedy residual-weight masters | 0 |
| 258 | 7,018 | 526 | 31 greedy residual-weight masters | 0 |

The initial T0 filters use 22 masters for every row except row 44, where the
best kappa 3/1 repeats two already present master pairs and the distinct
list has 20 masters. All chains were independently recomputed exactly from
the base over-cover, with every recorded kill count reproduced.

## 1. Inherited validity

Use the published K=4 schedule and the general-allocation three-axis bound
`G3_Lambda` of `.work/n36_generalalloc/REPORT.md`, with the inherited filling
lemma and five-line disjunction from `.work/p11_rem14/REPORT.md` and the
point-deletion-robust residual argument used for rows 0, 1, 87, 43, 183 and
5811. These are `[proved]` in those audited packages.

For a fixed five-line set S, a residual weight is supported on `R_0 \ S` and
is useful when exact `G_S > 0`. A finite family of master weights
`(w_i, kappa_i)` reduces the possible line sets to those bad for **every**
master: an orbit is dropped only when some master already gives `G_S > 0`.
A single master's exact reduction list is an over-cover: it contains every S
bad for that master, and additional masters filter it further. Greedy weights
are valid full-row masters because they are nonnegative integer vectors
supported on `R_0`; their residual-LP origin is only a proposal mechanism.

## 2. Residual-certificate closures: rows 45 and 85 `[verified]`

### 2.1 Row 45

* Base over-cover 2,232 (tuned `conv_best` row45@8/3, cross-checked by the
  identical generalalloc@5/2 over-cover).
* 19-master exact filter -> 60 true-bad orbits, independently rechecked
  (`recheck_filter_r45_summary.json`, PASS).
* 60/60 exact residual certificates (`verified_r45_true60.json`), unmodified
  `verify_residual.py`: min normalized gap `0.00024454257852396755`,
  min gap/margin `3208.582911162889`.
* `check_row45.py`: PASS.

### 2.2 Row 85

* Base over-cover 3,442 (inherited generalalloc@5/2 exact reduction
  `reduce_g_r85.json`).
* 22-master exact streaming filter -> 366 true-bad orbits, independently
  rechecked (`recheck_filter_r85_summary.json`, PASS).
* 366/366 exact residual certificates in six batches of 61
  (`verified_r85_true366.json`): min normalized gap
  `1.8101037842756718e-05`, min gap/margin `237.49925696841254`.
* `check_row85.py`: PASS.

## 3. Greedy-master closures: rows 42, 44, 84, 147, 148, 258 `[verified]`

For each of these rows the full chain is

```
base over-cover B --(initial masters)--> T0 --(greedy masters)--> empty.
```

The initial masters are generalalloc/raw/tuned weights at several kappas plus
the six mixtures `ga + k*raw` (k = 30, 100, 300, 1000, 3000, 10000), as
recorded in each `true_broad_r*_summary.json`. Row 44 has 20 distinct pairs;
all other greedy rows have 22.

A greedy step for a surviving orbit S solves the residual robust LP on
`R_0 \ S` at kappa 5/2. Its integer weight is saved as
`weights/w_cg_cg_r{row}_{step}.npz`; it may be nonzero on lines of other
orbits. Exact evaluation on the full row mask for all then-surviving orbits
removes every S' with `G_{S'} > 0`. The greedy state is checkpointed after
every step in `greedy_state_cg_r{row}.json`.

| row | base source | base -> T0 | greedy masters | T0 -> 0 | independent full-chain recheck |
|---:|---|---:|---:|---|---|
| 42 | `reduce_g_r42.json`; fresh `reduce_ga52_r42_fresh.json` reproduces identical 5,048 list | 5,048 -> 1,213 | 79 | 1,213 -> 0 | PASS, 97 s |
| 44 | inherited `reduce_g_r44.json` | 8,384 -> 1,012 | 49 | 1,012 -> 0 | PASS, 257 s |
| 84 | inherited `reduce_g_r84.json` | 4,306 -> 1,737 | 92 | 1,737 -> 0 | PASS, 96 s |
| 147 | inherited `reduce_g_r147.json` | 6,231 -> 1,333 | 92 | 1,333 -> 0 | PASS, 430 s |
| 148 | `reduce_best_r148.json` (5/2) and `reduce_tuned_r148.json` (99/40), identical lists | 2,688 -> 1,093 | 70 | 1,093 -> 0 | PASS, 91 s |
| 258 | inherited `reduce_best_r258.json` (8/3), mask size 477 | 7,018 -> 526 | 31 | 526 -> 0 | PASS, 120 s |

`recheck_greedy_chain.py` independently recomputed each base -> T0 filter and
then every greedy step from scratch in exact big integers, reproducing all
per-master counts and the final empty set. The results are in
`recheck_greedy_r{42,44,84,147,148,258}_summary.json` (all `pass=true`).
Every greedy master is validated in the closure checks as a nonnegative
integer vector supported on the row mask with recorded sum and SHA-256.

## 4. Why the finite disjunctions close the rows

Every cover's `yz`-line list has at most five lines and is contained in some
five-line set S. If S is outside the base over-cover, the base master gives
`G_S > 0`. If S is in the base over-cover but dropped by an initial or greedy
master, that master gives `G_S > 0`. Rows 45 and 85 handle their remaining
true-bad orbits by exact residual certificates; for rows 42, 44, 84, 147, 148
and 258 the greedy masters remove every remaining orbit. Hence no
5-admissible cover exists in any of the eight rows. All finite decisions are
Python big integers; HiGHS is only an LP proposal oracle.

## 5. Accounting and consequences

```
baseline after .work/p11_rem10: 37,250 / 37,258 closed; 8 unresolved
new full-row closures: 42, 44, 45, 84, 85, 147, 148, 258
new total: 37,258 / 37,258 closed; 0 unresolved
```

`final_accounting.py` ends in
`PASS accounting: 37258 of 37258 closed; 0 unresolved`.
The full row list is now closed, so **a 5-admissible cover at p=11, n=36 is
excluded** under the inherited shape classification and inequalities. This
is a scratch result; tracked `STATUS.md` still records the old finite range.
n=35 has not been checked here, and the all-`n` bound
`r^*_infty(11) >= 6` remains `[open]`.

## 6. Files and reproduction

Weights: `weights/w_{ga,raw,tuned,mix}_row*.npz`; greedy masters
`weights/w_cg_cg_r*.npz`.

For rows 42, 44, 84, 147, 148, 258:

* base records/lists: `reduce_g_r42.json`, `bad_line_orbits_ga52_r42.json`,
  `reduce_ga52_r42_fresh.json`, `bad_line_orbits_ga52_r42_fresh.json`;
  `reduce_g_r44.json`, `bad_line_orbits_ga52_r44.json`;
  `reduce_g_r84.json`, `bad_line_orbits_ga52_r84.json`;
  `reduce_g_r147.json`, `bad_line_orbits_ga52_r147.json`;
  `reduce_best_r148.json`, `reduce_tuned_r148.json`,
  `bad_line_orbits_ga52_r148.json`, `bad_line_orbits_tuned_r148.json`;
  `reduce_best_r258.json`, `bad_line_orbits_ga83_r258.json`;
* initial filters: `masters_broad_r*.json`, `true_broad_r*.json`,
  `true_broad_r*_summary.json`;
* greedy chains: `greedy_filter.py`, `greedy_state_cg_r*.json`,
  `weights/w_cg_cg_r*.npz`;
* independent rechecks: `recheck_greedy_chain.py`,
  `recheck_greedy_r*_summary.json`;
* closure checks: `check_row42.py`, `check_row44.py`, `check_row84.py`,
  `check_row147.py`, `check_row148.py`, `check_row258.py`;
* row 258 has mask size 477; the other rows have 476.

For rows 45 and 85: as listed in sections 2.1/2.2, including
`check_row45.py`, `check_row85.py`, `verified_r45_true60.json`,
`verified_r85_true366.json`, the filter/recheck files, and
`recheck_filter_r45.py` / `recheck_filter_r85.py`.

Shared: `filter_gauntlet.py`, `stream_filter.py`, `split_verify_batches.py`,
`final_accounting.py`, `SUMMARY.json`, and logs in `logs/`.

Reproduce from the repository root:

```sh
cd research/rstar11_n35_n36/n36
for r in 42 44 45 84 85 147 148 258; do python3 -B check_row$r.py; done
python3 -B final_accounting.py
```

Dependencies: Python 3, NumPy, SciPy/HiGHS only for proposal LPs, and Python
big integers for every final decision. Scripts use paths relative to
the `n36/` directory. The support modules and mask data are in the sibling
`n36_g3lp/` and `p11_row3152/` directories; the inherited reports are in
`../evidence/`.

## 7. Evidence labels

* `[proved]`: inherited weighted-prefix/shared-centre inequalities, the
  general-allocation `G3_Lambda` bound, the nonincident filling lemma, the
  five-line disjunction, and the mask-stabiliser averaging argument, as cited
  in `.work/n36_generalalloc/REPORT.md` and `.work/p11_rem14/REPORT.md`.
* `[verified]`: exact big-integer base reductions and cross-checks, all weight
  hashes/support/mixture identities, the initial filters, the greedy master
  chains and independent full-chain rechecks, all 60 + 366 exact residual
  certificates, the eight closure checks, and the accounting
  37,258/37,258.
* `[computer-assisted]` / `[numerical]`: HiGHS residual-LP proposals and
  inherited weight-construction LPs; never used as proofs.
* `[open]`: n=35 and the all-`n` statement `r^*_infty(11) >= 6`; official
  Erdős–Selfridge / Erdős #7 remains a different open problem.
