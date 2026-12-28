# p11-rem10: exact closure of rows 1 and 0 by residual point-robust certificates

Date 2026-12-28. Fresh-context subagent `p11-rem10`. All new files are in
`.work/p11_rem10/`. No Git-tracked file was modified, staged, added, committed
or pushed. Nothing here concerns the official Erdős–Selfridge / Erdős #7
problem.

## 0. Headline

**Rows 1 and 0 of the p=11, n=36, r=5, K=4 shape classification are closed.**
The accounting moves from the inherited baseline 37,248 / 37,258 (after the
row-87 closure in `.work/p11_rem11/`) to

```
37,250 of 37,258 shape classes closed; 8 unresolved
```

with unresolved rows

```
42, 44, 45, 84, 85, 147, 148, 258.
```

Both are full-row closures: the inherited/new exact multi-master reductions
and true-bad filters leave 480 (row 1) and 262 (row 0) five-line orbits, and
every one carries an exact big-integer residual certificate at κ=5/2. Thus
`n=36` is still **not excluded**, and `r^*_\infty(11) >= 6` for all n remains
`[open]`. The strongest statements proved here are the two finite row closures
and the resulting finite lower bound at n=36 for these rows.

## 1. Inherited validity

Use the published K=4 schedule and the general-allocation three-axis bound
`G3_Lambda` of `.work/n36_generalalloc/REPORT.md`, with the inherited filling
lemma and five-line disjunction (`[proved]` in the cited audited packages).
For a fixed set S of five yz-lines, a residual point-deletion weight supported
on the row mask `R0 \ S` with exact `G_S > 0` excludes every cover whose
five-line list is contained in S. These are the same inherited ingredients used
for rows 87 (`.work/p11_rem11/REPORT.md`) and 43/183/5811
(`.work/p11_rem14/REPORT.md`).

## 2. Row 1 closure

Row-1 baseline exact reductions (inherited from `.work/p11_rem11/`):

| master | κ | bad five-line orbits | exact reduction record |
|---|---:|---:|---|
| generalalloc | 8/3 | 3668 | `reduce_r1_k83.json` |
| raw | 5/2 | 2714 | `reduce_r1_rk52.json` |

The exact canonical-key intersection is **2693** orbits
(`bad_line_orbits_r1_m2693.json`). The inherited exact true-bad filter gives
2693 → **523** using generalalloc@8/3 and raw@5/2, then 523 → **480** using the
six masters generalalloc@8/3, raw@5/2, generalalloc@9/4, generalalloc@3/1,
generalalloc@5/1, generalalloc@5/2 plus three mixed weights `ga + 30*raw`,
`ga + 100*raw`, `ga + 1000*raw` at κ=8/3. In this session both exact filters
were re-run from scratch in Python big integers (`run_filters_r1.py`); they
reproduce the 523 and 480 lists and the drop counts 2170 and 43 exactly.
`check_row1.py` checks the weight hashes, base reduction metadata, key-cache
representatives, intersection, both fresh filters, residual records and
accounting. These are exact finite reductions (`[verified]`). HiGHS LP output
is only `[computer-assisted]`/`[numerical]` proposal data.

For each of the 480 true-bad orbits, a point-deletion-robust residual LP was
solved on `R0 \ S` at κ=5/2. All **480 / 480** returned positive integer orbit
weights (`bad_orbit_results_r1_true_more.json`, all `ok=True`; O 48–224,
NT 3,179–56,100, residual mask size 446–453; every final rounding at scale
10^7). Every proposal was checked with exact Python big integers
(`verified_r1_true480.json`):

* all 480 exact gaps strictly positive; all support/pruning flags true;
* indices 0..479 with `Lsel` matching the 480-list representative;
* κ=5/2, row 1;
* minimum normalized exact gap **0.00011626816876948372** (idx 106);
* minimum gap / conservative float-error margin ratio
  **1525.525990924337** (idx 106);
* every exact-gap candidate set had size 1.

The unmodified original `verify_residual.py` was run on sample indices
0, 106 and 479. Its O, NT, C0, exact maximum bracket, exact gap and gap/margin
ratio are bit-for-bit identical to the 480-record results
(`verified_r1_sample_original.json`), cross-checking the light builder and
pruning path.

## 3. Row 0 closure

Row-0 exact reductions were produced in this session with the exact big-integer
`reduce_row` code (the only change is the lightweight equivalent triple
structure; all Z_t and canonical orbit decisions are exact):

| master | κ | bad five-line orbits | reduction record |
|---|---:|---:|---|
| generalalloc | 8/3 | 2008 | `reduce_r0_k83.json` |
| raw | 5/2 | 1821 | `reduce_r0_rawk52.json` |

Both use mask size 476 and 360 triple orbits. Their exact list intersection is
**684** orbits (`bad_line_orbits_r0_m_inter.json`). A 15-master exact big-integer
true-bad filter (`run_filters_r0.py`) reduces 684 → **262** (drops 422). The 15
masters are generalalloc at κ = 8/3, 5/2, 9/4, 3/1, 7/2, 12/5; raw at κ = 5/2,
8/3, 3/1; and six mixed weights `ga + k*raw` (k = 30,100,300,1000,3000,10000)
at κ=8/3. An independent re-check (`recheck_filter_r0.py`) recomputes every
master's exact G_S values from scratch on all 684 candidates and reproduces the
262-orbit true set and every per-master true-bad count. Both scripts use Python
big integers.

For each of the 262 true-bad orbits, a residual LP on `R0 \ S` at κ=5/2
returned a positive integer weight (all `ok=True`; O 27–126, NT 1,320–18,870,
residual mask size 446–451; all final roundings at scale 10^7). Exact
big-integer verification (`verified_r0_true262.json`):

* all 262 exact gaps strictly positive; all support/pruning flags true;
* indices 0..261 with `Lsel` matching the 262-list representative;
* κ=5/2, row 0;
* minimum normalized exact gap **0.00041640771698703516** (idx 90);
* minimum gap / conservative float-error margin ratio
  **5463.583040897743** (idx 90);
* every exact-gap candidate set had size 1.

## 4. Why the finite disjunctions close the whole rows

Every cover's yz-line list has at most five lines, hence is contained in some
five-line set S, and its five points give a nonincident completion. For each
row: if S is not in the final true-bad list, some master in the finite family
has exact `G_S > 0` and excludes every cover with line list contained in S. If
S is in the list, its own exact residual certificate gives `G_S(w_res) > 0` and
excludes every such cover. Therefore no 5-admissible cover exists in row 1 or
row 0. All finite decisions are Python big integers; HiGHS output is only
proposal data.

## 5. Scratch implementation notes (no change to exact decisions)

The inherited `trisym.build` spends most of its time constructing per-triple
line and point-orbit partitions. In this session's scratch copy,
`fast_builder.py` keeps the same cell orbits, coordinate types and triple
representatives but omits those partitions, evaluating Top5 over all 576 cells
directly. The exact verifier already computes Top5 over all 576 cells in Python
big integers, so this is an equivalent pruning/triple enumeration path; no exact
decision uses floating point. It was validated on row-1 index 0 against the
original code (same O=80, NT=8568 and identical exact gap; the three-record
original-verifier sample gives a second check).

The scratch `point_robust_rem.py` also reuses the already-computed float
evaluation when adding LP pieces and tries two rounding scales (10^7, 10^9)
instead of five. These changes affect only proposal generation (HiGHS output),
never the exact verification. All proposals were verified with exact integers
after generation.

## 5.1 Row 45 scratch scan (not closed)

After the two closures, row 45 was scanned inside the remaining time budget.
The exact generalalloc@5/2 reduction in this session (`reduce_r45_k52.json`)
produced 2232 bad five-line orbits (3146 triple orbits), matching the inherited
diagnostic count in `.work/p11_rem14/`. The raw@5/2 reduction was still in its
exact five-subset orbit enumeration when the timebox ended and was terminated;
no raw@5/2 list, intersection, true-bad filter, residual LP or closure claim
is made for row 45. It remains `[open]`.

## 6. Accounting

Before this work (after row 87): 37,248 / 37,258 closed, 10 unresolved
(0, 1, 42, 44, 45, 84, 85, 147, 148, 258). Rows 1 and 0 now close:

```
37,250 of 37,258 closed; 8 unresolved: 42, 44, 45, 84, 85, 147, 148, 258.
```

`final_accounting.py` ends in `PASS accounting: 37250 of 37258 closed; 8
unresolved`. `n=36` exclusion, all n≥36, and the all-n lower bound
`r^*_\infty(11)>=6` remain `[open]`. Tracked `STATUS.md` was not edited.

## 7. Files and reproduction

Row 1:
* `bad_line_orbits_r1_true_more.json` (480 input list);
* inherited `reduce_r1_*.json`, `keys_r1_*.json`,
  `bad_line_orbits_r1_{k83,rk52,m2693,true,true_more}.json` and summaries;
* fresh filters `own_bad_line_orbits_r1_true*.json`;
* `bad_orbit_results_r1_true_more.json` (480 proposals),
  `verified_r1_true480.json` (480 exact PASS),
  `verified_r1_sample_original.json`.

Row 0:
* weights `w_{generalalloc,raw,mix_*}row0*.npz`;
* `reduce_r0_{k83,rawk52}.json`, `bad_line_orbits_r0_{k83,rawk52,m_inter,true}.json`;
* `own_bad_line_orbits_r0_true{,_summary,_dropped}.json`,
  `recheck_filter_r0_{badflags,summary}.json`;
* `bad_orbit_results_r0_true.json` (262 proposals),
  `verified_r0_true262.json` (262 exact PASS).

Row 45 (partial only):
* `w_generalalloc_row45.npz`, `w_raw_row45.npz`, `w_mix_row45_*.npz`;
* `reduce_r45_k52.json`, `bad_line_orbits_r45_k52.json` (2232 orbits);
* `logs/reduce_r45_rawk52.log` (incomplete; no list/closure claim).

Shared:
* scratch builder/patches: `fast_builder.py`, `verify_fast.py`,
  `run_row_orbits_fast2.py`, `reduce_row_fast.py`, patched
  `point_robust_rem.py`;
* checks: `run_filters_r1.py`, `run_filters_r0.py`, `recheck_filter_r0.py`,
  `check_row1.py` (`CLOSURE CHECK ROW 1: PASS`), `check_row0.py`
  (`CLOSURE CHECK ROW 0: PASS`), `final_accounting.py`, `SUMMARY.json`;
* logs in `logs/`.

Reproduce from the repository root:

```sh
cd .work/p11_rem10
python3 -B check_row1.py
python3 -B check_row0.py
python3 -B final_accounting.py
```

## 8. Evidence labels

* `[proved]`: inherited weighted-prefix/shared-centre inequalities, the
  general-allocation `G3_Lambda` bound, the filling lemma and five-line
  disjunction, as cited in the packages above.
* `[verified]`: base reductions/hashes and exact intersections (row 1
  inherited, row 0 computed here), exact multi-master true-bad filters and
  their re-checks, all 480 + 262 residual big-integer certificates, the closure
  checks and the accounting.
* `[computer-assisted]` / `[numerical]`: HiGHS LPs that proposed the inherited
  master weights and the residual weights; these outputs are never used as
  proofs.
* `[open]`: rows 42, 44, 45, 84, 85, 147, 148, 258; exclusion of n=36 and all
  n≥36; the all-n bound `r^*_\infty(11)>=6`.
