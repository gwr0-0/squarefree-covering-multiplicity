# p11-rem11: exact closure of row 87 by multi-master union and true-bad line orbits

Date 2026-12-28. Fresh-context subagent `p11-rem11`. All new files are in
`.work/p11_rem11/`. No Git-tracked file was modified, staged, added, committed
or pushed (`git status --short` showed nothing). Nothing here concerns the
official Erdos--Selfridge / Erdos #7 problem.

## 0. Headline

**Row 87 of the p=11, n=36, r=5, K=4 shape classification is closed.** The
accounting moves from the lead-supplied baseline 37,247 / 37,258 to

```
37,248 of 37,258 shape classes closed; 10 unresolved
```

with unresolved rows

```
0, 1, 42, 44, 45, 84, 85, 147, 148, 258.
```

Row 87 is a **full-row closure**: a finite union of six master weights reduces
the possible five-line sets to 132 exact "true-bad" orbits, and all 132 carry
exact big-integer residual certificates at kappa 5/2. `n=36` is still **not
excluded** by this work and `r^*_infty(11) >= 6` for all n remains `[open]`.
The strongest statement proved here is the finite row closure and therefore
the finite lower bound at n=36 for row 87.

Row 1 is not closed. Its remaining true-bad list is reduced from 2,693
(orbit intersection) to 523 and then 480 exact true-bad orbits; no residual
LP was run for row 1 in this session.

## 1. Inherited validity

Use the published K=4 schedule and the general-allocation three-axis bound
`G3_Lambda` of `.work/n36_generalalloc/REPORT.md`. For every rational
kappa=p/q and every nonnegative integer residual weight w0 supported on the
row mask R0, the inequality (J_Lambda) holds `[proved]`; for a fixed five-line
set S, the inherited line-disjunction bracket is

```
G_S(w0) = C0(w0) - max_{v,i,j,k} [
   Lambda Jnum_v + B(sx_i+sy_j+sz_k)
 + sum_{l in S} gl_t(l) + Top5_p(hp_t) ].
```

`reduce_row.py` (inherited from `.work/p11_rem14`, copied unchanged) computes,
for each triple orbit t, `const_t`, the 96 line gains `gl_t(l)` and the point
gains `hp_t`, and writes `Z_t = {l : gl_t(l) + four largest other line gains
>= T_t}` with `T_t = C0 - const_t - Top5(hp_t)`. Every five-line set with
`G_S(w0) <= 0` is contained in some `Z_t`; the full-G orbits of all
five-subsets of the `Z_t` form a complete orbit-level over-cover B(w0,p,q).
Here G is the mask stabiliser and all decisions are Python big integers.

The exact filter `filter_orbits.py` recomputes for each orbit representative S

```
G_S(w_i) = C0_i - max_t [ const_t + sum_{l in S} gl_t(l) + Top5(hp_t) ]
```

at each master (w_i,kappa_i) and keeps S iff `G_S(w_i) <= 0` for every master.
On an intersection list this returns exactly the master-union true-bad set
inside that list: an orbit is dropped only if some master already gives
`G_S > 0`.

For a fixed five-line set S, a residual point-deletion weight on R0\S with
exact `G_S > 0` excludes every cover whose five-line list is contained in S
(inherited point-deletion-robust argument). `verify_residual.py` checks this
with Python big integers: it recomputes `C0`, the maximal bracket at all
triple orbits, recomputes candidates exactly and requires the exact gap to
exceed a conservative float-error margin. HiGHS LP output is only
`[computer-assisted]`/`[numerical]` proposal data. The solver variant
`fast_eval_patch.py` vectorizes only the float evaluator used to propose
weights; it was compared with the original evaluator on a 50,388-triple
residual mask (relative difference 1.9e-16, same argmax) and is never used
for any certification.

## 2. Master scans for row 87

Weights: `w_generalalloc_row87.npz` (saved best general-allocation weight)
and `w_raw_row87.npz` (raw-gap weight). Hashes and sums:

| weight | SHA-256 | sum |
|---|---|---:|
| generalalloc | `b8ccb7b460b6f9c8a69227c2370349317132f0266b214298d40c175e90ee80d5` | 1000000000006 |
| raw | `f6099e218a5d43fb75e5c70768e1602675af7566b0da5168c1f6275629614244` | 1000000042 |

Single-master bad-line orbit counts (`[verified]`, exact reductions):

| kappa | weight | bad orbits | D>0 triples | distinct Z |
|---:|---|---:|---:|---:|
| 5/2 | generalalloc | 4137 | 44 | 27 |
| 7/3 | generalalloc | 4137 | 44 | 30 |
| 8/3 | generalalloc | 2023 | 42 | 24 |
| 3 | generalalloc | 1261 | 34 | 22 |
| 7/2 | generalalloc | 1574 | 34 | 21 |
| 4 | generalalloc | 1574 | 29 | 16 |
| 9/2 | generalalloc | 3136 | 35 | 19 |
| 5 | generalalloc | 5602 | 40 | 24 |
| 5/2 | raw | 10387 | 53 | 38 |

(Additional data from the previous package: generalalloc@10/3 has 1574 bad
orbits; `reduce_r87_k103.json` is a copy of its reduction record.)

## 3. Exact orbit intersection and true-bad filters

Orbit lists are canonicalized under the row-87 mask stabiliser
(`common.line_colors`); orbit intersection is exact. The scanned master lists
have intersection size **763**, already achieved by generalalloc@7/2 and
generalalloc@8/3 alone. The intersection is an over-cover.

Exact filtering chain (`filter_orbits.py`, all Python big integers):

1. 763 list, masters generalalloc@7/2 and generalalloc@8/3: keeps **183**
   (drops 580). The two masters individually mark 183 and 432 of these 763
   orbits as bad.
2. 183 list, additionally masters generalalloc@10/3, generalalloc@3,
   generalalloc@5/2 and raw@5/2: keeps **132** (drops 51).
3. 132 list, twelve further masters (generalalloc@7/3,4/1,9/2,5/1;
   raw@3/1,10/3; six mixed weights ga + 1000*r*raw at kappa 3 with
   r = 0.03,0.1,0.3,1,3,10): drops **0**.

Thus every five-line set bad for all six masters is one of the 132 orbits in
`bad_line_orbits_r87_true132.json`. All counts are exact finite reductions
(`[verified]`). `bad_line_orbits_r87_m763_true.json`,
`bad_line_orbits_r87_true183_more.json` and
`bad_line_orbits_r87_true132_more.json` are the successive kept lists, with
`*_summary.json` and `*_dropped.json` companions.

## 4. Row-87 residual certificates

For each of the 132 true-bad orbits S, `run_row_orbits.py` (vectorized
proposal variant `run_row_orbits_fast.py`) solved a point-deletion-robust
residual LP on R0\S at kappa 5/2. All **132 / 132** proposals were positive;
max LP iterations 5; residual-mask orbit counts O in [80,280] and triple
orbit counts NT in [8424,85800]; mean normalized residual 0.0115489, minimum
0.00021702914 (orbit index 128). Records are in
`bad_orbit_results_r87_true132.json`.

Every proposal was then checked from scratch by the unmodified
`verify_residual.py` at kappa 5/2 in disjoint batches (b--i), all returning
ALL PASS:

| batch | records | min norm | min gap/margin | result |
|---|---:|---:|---:|---|
| b | 40 | 0.000428475 | 5621.92 | PASS |
| c | 10 | 0.00673222 | - | PASS |
| d | 10 | 0.00254700 | - | PASS |
| e | 10 | 0.00898989 | 117954.16 | PASS |
| f | 10 | 0.00437680 | 57426.93 | PASS |
| g | 30 | 0.00208780 | 27393.49 | PASS |
| h | 20 | 0.000217029 | 2847.59 | PASS |
| i | 2 | 0.00382506 | 50187.72 | PASS |

Assembled file: `verified_r87_true132.json` (132 records, indices 0..131,
all `ok`, `support_ok`, `pruned_ok`; all exact gaps strictly positive; all at
kappa 5/2). Its overall minimum normalized exact gap is
**0.00021702911713492644** and minimum gap/margin ratio
**2847.585564309589**. `verified_r87_true132_partial40.json` and the other
batch files are retained as incremental evidence.

### 4.1 Why the finite disjunction closes the whole row

Every cover's yz-line list has at most five lines, so it is contained in some
five-line set S, and its five points give a nonincident completion. If S is
not in the 132 true-bad list, then S is not bad for all six masters, i.e. some
master has `G_S > 0` and excludes every cover with line list contained in S.
If S is in the 132 list, the corresponding exact residual certificate gives
`G_S(w_res) > 0` with w_res supported on R0\S, and excludes it. Hence no
5-admissible cover exists for this shape class. This uses the inherited
filling lemma and line disjunction (`[proved]`) and the exact finite
certificates (`[verified]`).

`check_closure.py` re-checks all finite pieces without LP or floating point:
the two base master reductions and weight hashes, the canonical-key
intersection (763), the subset chain 132 subset 183 subset 763, the filter
summaries, all 132 verified residual records and their line-set matches, and
the accounting. It ends in `CLOSURE CHECK: PASS`. `final_accounting.py`
ends in `PASS accounting: 37248 of 37258 closed; 10 unresolved`.

## 5. Row 1 status (not closed)

Baseline reduction: `w_generalalloc_row1.npz` has SHA-256
`6db3ac40f54c174d84f44e0d4f9eddfee44c8a532935d12da651cd00b4328698`
(sum 1000000000033); `w_raw_row1.npz` has SHA-256
`6158604a4da3371c369939bec1a5be5c7ba67e4e9997f991155b3d903efe80fb`
(sum 1000000054).

Single-master bad-orbit counts (exact reductions): generalalloc@5/2 3689,
@7/3 3689, @8/3 3668, @9/4 3689, @3 3668, @7/2 3668, @4 3668, @5 3668;
raw@5/2 2714. The intersection over all these masters is **2693** (achieved
by generalalloc@8/3 and raw@5/2). Exact filtering:

1. 2693 list, masters generalalloc@8/3 and raw@5/2: **523** true-bad
   (drops 2170; individual true-bad counts 662 and 530).
2. 523 list, additionally generalalloc@9/4,3,5/1,5/2 and three mixed weights
   at 8/3: **480** true-bad (drops 43).
3. No residual LP was run for row 1, so row 1 is `[open]`.

Residual-branch counts are not closures.

## 6. Accounting

Before this work (row 3152 and rem14): 37,247 / 37,258 closed, 11 unresolved
(0,1,42,44,45,84,85,87,147,148,258). Row 87 now closes, so

```
37,248 of 37,258 closed; 10 unresolved: 0, 1, 42, 44, 45, 84, 85, 147, 148, 258.
```

`n=36` exclusion, all n>=36 and the all-n lower bound r^*_infty(11)>=6 remain
`[open]`. Tracked `STATUS.md` was not edited.

## 7. Files and reproduction

Exact final data:

* `bad_line_orbits_r87_true132.json` (132-line list; copy `..._more.json`),
  `bad_line_orbits_r87_true183.json`, `bad_line_orbits_r87_m763.json`;
* `reduced`/over-cover records `reduce_r87_k{72,83,31,41,51,52,73,92}.json`
  and `bad_line_orbits_r87_k*.json`, plus `reduce_r87_k103.json`;
* canonical key caches `keys_r87_k*.json`;
* filter scripts and results `filter_orbits.py`,
  `bad_line_orbits_r87_*_summary.json`, `*_dropped.json`;
* residual proposals `bad_orbit_results_r87_true132.json`;
* exact verifications `verified_r87_true132_{b..i}.json` and assembled
  `verified_r87_true132.json`;
* `check_closure.py` (PASS), `final_accounting.py` (PASS), `SUMMARY.json`;
* `run_row_orbits_fast.py`, `fast_eval_patch.py`, `point_robust_rem.py`,
  `run_row_orbits.py`, `verify_residual.py`, `common.py`, `reduce_row.py`;
* logs in `logs/`.

Reproduce the final checks from the repository root:

```sh
cd .work/p11_rem11
python3 check_closure.py
python3 final_accounting.py
```

The reduction step for each master, e.g. the two base masters:

```sh
python3 reduce_row.py --row 87 --weights w_generalalloc_row87.npz --p 7 --q 2 --tag r87_k72
python3 reduce_row.py --row 87 --weights w_generalalloc_row87.npz --p 8 --q 3 --tag r87_k83
python3 intersect_keys.py --tags r87_k72 r87_k83 --out bad_line_orbits_r87_m763.json
python3 filter_orbits.py --row 87 --masters w_generalalloc_row87.npz,7,2 \
  w_generalalloc_row87.npz,8,3 --orbits bad_line_orbits_r87_m763.json \
  --out bad_line_orbits_r87_m763_true.json
python3 filter_orbits.py --row 87 --masters w_generalalloc_row87.npz,7,2 \
  w_generalalloc_row87.npz,8,3 w_generalalloc_row87.npz,10,3 \
  w_generalalloc_row87.npz,3,1 w_generalalloc_row87.npz,5,2 \
  w_raw_row87.npz,5,2 --orbits bad_line_orbits_r87_true183.json \
  --out bad_line_orbits_r87_true183_more.json
```

See `STATE.md` for the exact command lines used for the incremental verification
batches. Dependencies: Python 3, NumPy, SciPy/HiGHS for proposals, and Python
big integers for every final decision. Scripts use paths relative to
`.work/p11_rem11/` and import read-only inherited code from `.work/n36_g3lp/`,
`.work/p11_row3152/` and `.work/p11_rem14/`.

## 8. Evidence labels

* `[proved]`: inherited weighted-prefix/shared-centre inequalities; the
  general-allocation `G3_Lambda` bound at every rational kappa; the
  nonincident filling lemma; the line-disjunction argument; the
  mask-stabiliser averaging argument.
* `[verified]`: the exact big-integer master reductions, canonical orbit
  intersections, true-bad filters and counts; all 132 residual integer weights
  and their exact gaps/margins via the unmodified `verify_residual.py`; the
  assembled closure chain via `check_closure.py`; the accounting
  37,248/37,258.
* `[computer-assisted]` / `[numerical]`: HiGHS residual-LP proposals and
  float-evaluator speedups; never used as proof.
* `[open]`: row 1 and the other nine unresolved rows; exclusion of n=36;
  n>=36; the all-n lower bound r^*_infty(11)>=6.
