# p11-rem14: three further full-row closures by kappa-adapted line-orbit disjunctions

Date 2026-12-28. Fresh-context subagent `p11-rem14`. All new files are in
`.work/p11_rem14/`. No Git-tracked file was modified, staged, added, committed
or pushed (`git status --short --branch` showed only the branch line). Nothing
here concerns the official Erdős–Selfridge / Erdős #7 problem.

## 0. Headline

**Rows 43, 183 and 5811 of the n=36, p=11, r=5, K=4 shape classification are
closed.** Starting from the lead-supplied baseline 37,244/37,258 (after the
row-3152 closure of `.work/p11_row3152/`), the accounting becomes

```
37,247 of 37,258 shape classes closed; 11 unresolved
```

with unresolved rows

```
0, 1, 42, 44, 45, 84, 85, 87, 147, 148, 258.
```

The new closures are **full-row closures**, each a finite disjunction over all
bad five-line orbits under the mask stabiliser. `n=36` is still **not excluded**
by this work, and the all-`n` statement `r^*_infty(11) >= 6` remains `[open]`.
Tracked `STATUS.md` was not edited.

The row-3152 pipeline of `.work/p11_row3152/` was generalised in two ways:
(1) to an arbitrary mask stabiliser (not only row 3152's plane classes), and
(2) to the general-allocation/arbitrary-`kappa` form of the inherited
`G3_Lambda` inequality from `.work/n36_generalalloc/`, with the saved best
weight of each row. This was decisive: at its saved best kappa, a row can have
a much smaller bad-line-orbit set than at kappa 5/2. Row 43 drops from 52 bad
orbits at kappa 5/2 to **7** at kappa 7/3; row 183 has **516** at kappa 9/4;
row 5811 has **617** at kappa 12/5.

Evidence labels follow `README.md` strictly. The inherited weighted-prefix /
shared-centre inequalities, the `G3_Lambda` bound, the nonincident filling
lemma and the mask-stabiliser averaging argument are `[proved]` in the cited
audited packages. The finite reductions, residual integer weights and exact
big-integer verifications are `[verified]`. HiGHS LP output is only
`[computer-assisted]` / `[numerical]` proposal data and is never used as a
proof.

## 1. Inherited validity and the finite disjunction

Use the published K=4 schedule `Q36=Q35+[168]`, `K36=K35+[4]` with exact
integers `D,HS,AS,BS,CS`. For integers `p,q` (kappa `p/q`) and
`Lambda=threshold_num(p,q)=Fnum(p,q)`, the general-allocation three-axis bound
of `.work/n36_generalalloc/REPORT.md` gives, for every nonnegative residual
weight,

```
A W <= B P + C E + Lambda Jnum + F (Lx+Ly+Lz+M) + H M,             (J_Lambda)
```

with `A=pq(D-HS)`, `B=q(p AS-Lambda)`, `C=p(q BS-Lambda)`,
`F=pq(AS+BS)`, `H=4pq CS`. At `Lambda=Fnum` this is the audited `G3`
inequality of `.work/n36_groupd/REPORT.md`.

For a mask `R_0` and a G-invariant integer weight `w0`, the nonincident
completion bound `G3_Lambda(w0)=C0_Lambda(w0)-Q3_Lambda(w0)` is `[proved]` by
the inherited filling lemma and bookkeeping. For a fixed set `S` of five
`yz`-lines, the stronger line-separated bound is

```
G_S(w0) = C0(w0) - max_{v,i,j,k} [
    Lambda Jnum_v + B(sx_i+sy_j+sz_k)
  + sum_{l in S} ( A c_l - Lambda LCV_l(v)
                   - B( w0(i,l) + [y_l=j] c_l + [z_l=k] c_l ) )
  + Top5_p( (A - Lambda c_v(u)
             - B([x_u=i]+[y_u=j]+[z_u=k])) w0(u) ) ].
```

Every cover's `yz`-line list has at most five lines and, by the filling lemma,
is contained in some five-line set `S`. A positive exact `G_S(w0)` therefore
excludes every cover with line list contained in `S` (the weights are
supported on `R_0\S`). This is the row-3152 disjunction, here used at arbitrary
`kappa` and arbitrary mask stabiliser.

### 1.1 Exact bad-line reduction

For every triple orbit `t=(v,i,j,k)` under the mask stabiliser, put

```
T_t = C0(w0) - const_t - Top5_p hp_t,
D_t = (sum of the five largest line gains) - T_t.
```

If `D_t <= 0`, no five-line set can reach `T_t`. If `D_t > 0`, let `Z_t` be the
set of lines `l` such that `gl_t(l)` plus the four largest other line gains is
at least `T_t`. Every five-line set `S` with `G_S(w0) <= 0` must satisfy
`S subset Z_t` for some `t` with `D_t>0`. Therefore the union of the five-subsets
of the full-G images of the `Z_t` is a complete bad-line cover; all other
five-line sets are already excluded by the single weight `w0`.

The implementation `reduce_row.py` computes `C0`, `const`, `gl`, `hp`, `T_t`,
`D_t` and `Z_t` in exact Python big integers. It verifies that `w0` is constant
on every cell orbit of the mask stabiliser, enumerates the five-subset orbits
of each `Z_t` under the full line stabiliser with the generic coloured
bipartite canonical key in `common.py`, and saves the bad-orbit
representatives. The full stabiliser is the product of symmetric groups inside
equal `x`-, `y`- and `z`-planes; for the line action only the `y,z` classes
matter.

### 1.2 Residual point-robust certificates

For each bad line orbit representative `S` (five `yz`-lines), the residual mask
is `R_0\S`. `run_row_orbits.py` invokes a symmetry-reduced cutting-plane LP
(`point_robust_rem.py`, derived from the row-3152 `point_robust.py`) that
maximises the point-deletion-robust residual bound on `R_0\S`. HiGHS only
proposes real orbit weights; the returned integer weight is checked exactly by
`verify_residual.py`.

A residual certificate may use **any** rational kappa `p/q`, independently of
the master kappa, because (J_Lambda) holds for every `p,q`. Indeed
`verify_residual.py` supports per-record kappas. For the three rows below all
residual verifications happen to pass at kappa 5/2, except the single row-5811
orbit `idx=27`, which passes at kappa 12/5 (its 5/2 certificate has exact gap
`-4.2045e-5`).

The exact verifier recomputes `C0` with `p,q,Lam=threshold_num(p,q)`, checks
nonnegative integer weights supported in `R_0\S`, evaluates exact big-integer
brackets at the float argmax and at every triple within a conservative margin
`LIMIT * 2^-30` of `C0`, and requires every remaining triple to be strictly
below `C0` using that margin. It also requires the exact gap to exceed
`4*margin`.

## 2. Pipeline validation and corrections

* **Row-3152 regression.** Running the generic `reduce_row.py` on row 3152 at
  p=5,q=2 with the diag weight
  `.work/p11_n36_next/diag_row3152_original_weights.npz` reproduces the known
  reduction exactly: 2,057 triple orbits, 10 triples with `D_t>0`, four
  distinct `Z_t` of sizes 18,27,27,30, and **138** bad line orbits
  (`reduce_val3152.json`, `bad_line_orbits_val3152.json`). This matches
  `.work/p11_row3152/exact_cover_check.json`.
* **Row-43 direct orbit check.** At kappa 7/3 the distinct `Z_t` sets have
  sizes 6,10,12. `check_reduction_direct.py` enumerated **all** 1,050
  five-subsets of these three sets and canonicalised them directly, without
  the iterative orbit-augmentation routine. The direct canonical-key set has
  size **7** and equals the saved 7 bad-orbit set
  (`direct_check_best_r43.json`). This independently validates the generic
  orbit enumeration on a line group different from row 3152's.
* **Verifier constants fix.** During this work the first version of
  `verify_residual.py` used the default p=5,q=2 constants in the exact bracket
  while `C0` could use another kappa. It was corrected to pass the stated
  `p,q,Lam` to both `c0_from_stats` and `triple_gains`; the final row-5811
  index-27 record was produced by the corrected code. The 5/2 verifications of
  rows 43 and 183 and of the other 616 row-5811 records are valid: for p=5,q=2
  the defaults and the stated kappa coincide. Exploratory retry files made
  before the fix were moved to `superseded/` and are not used. No closure uses
  a superseded certificate.

## 3. New closures

| row | master kappa | mask | cell/triple orbits | `D_t>0` | distinct `Z_t` | bad line orbits | exact verified | min exact gap norm | min gap/margin |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 43 | 7/3 | 476 | 24 / 1122 | 14 | 3 | 7 | 7/7 | 0.000914701199 | 12001.6 |
| 183 | 9/4 | 476 | 24 / 1080 | 24 | 16 | 516 | 516/516 | 0.000030561057 | 401.0 |
| 5811 | 12/5 | 481 | 18 / 660 | 16 | 8 | 617 | 617/617 | 0.000011663192 | 236.8 |

Here `min exact gap norm` is `exact_gap/(p q D W)` at the residual
certificate's verification kappa, and the last column is `exact_gap/margin`.
The master weight of each row is the saved general-allocation best weight:

| row | master kappa | weight sum | SHA-256 of weight vector |
|---:|---:|---:|---|
| 43 | 7/3 | 999999999928 | `2d0c238d13dccb331868028ead3543ca1ecbcf243183e7cfed5b913ab38d7260` |
| 183 | 9/4 | 999999999962 | `4e33e2344748652e56693d4d03ca8f2077bc0daa520a64aa534171450ebadafd` |
| 5811 | 12/5 | 999999999982 | `2dbf30f26b43b46a38ab9a57e314536309e11af95b44ac09599e5dd43fde1c20` |

The weights are copied from `.work/n36_generalalloc/best_weights.npz` to
`w_generalalloc_row{43,183,5811}.npz`. They are `[verified]` exact integer
weights only; their construction by LP is `[computer-assisted]`.

### 3.1 Row 43 `[verified]`

Master kappa 7/3. The exact reduction has 14 triples with `D_t>0`, three
distinct `Z_t` (sizes 6,10,12) and exactly 7 bad line orbits. All 7 residual
LPs returned positive integer weights; all 7 exact verifications at kappa 5/2
pass, with min normalized gap 0.0009147011985628202 and min gap/margin
12001.57. The full bad-orbit list was independently reproduced by direct
enumeration of all five-subsets of the `Z_t` sets.

### 3.2 Row 183 `[verified]`

Master kappa 9/4. The exact reduction has 24 triples with `D_t>0`, 16 distinct
`Z_t` (sizes 20,...,61) and 516 bad line orbits. All 516 residual LPs returned
positive integer weights; all 516 exact verifications at kappa 5/2 pass, with
min normalized gap 3.0561056834848386e-5 and min gap/margin 400.98. The
largest residual mask has 224 cell orbits and 58,752 triple orbits; the exact
verifier was run on every record with the conservative margin. Direct
enumeration of all `Z_t` five-subsets is not feasible (sum of `C(|Z|,5)` is of
order 3e7), so this row relies on the generic iterative orbit enumeration; the
latter is validated by the row-3152 regression and the row-43 direct check.

### 3.3 Row 5811 `[verified]`

Master kappa 12/5. The exact reduction has 16 triples with `D_t>0`, eight
distinct `Z_t` (sizes 35,38,40,40,45,45,48,51) and 617 bad line orbits. All 617
residual LPs returned positive integer weights. Of the 617 residual exact
certificates, 616 pass at kappa 5/2; the remaining orbit (representative lines
`[6,7,20,32,69]`, index 27) passes at the master kappa 12/5 with normalized gap
1.1663192236078515e-5 and gap/margin 236.83. Thus all 617 residual branches are
exactly excluded and row 5811 is closed.

Files:

* `reduce_best_r43.json`, `bad_line_orbits_best_r43.json`,
  `bad_orbit_results_best_r43.json`, `verified_best_r43.json`,
  `direct_check_best_r43.json`;
* `reduce_best_r183.json`, `bad_line_orbits_best_r183.json`,
  `bad_orbit_results_best_r183.json`, `verified_best_r183.json`;
* `reduce_best_r5811.json`, `bad_line_orbits_best_r5811.json`,
  `bad_orbit_results_best_r5811.json`, `verified_best_r5811.json`,
  `verified_best_r5811_at52.json` (documenting the one 5/2 failure before the
  12/5 certificate was used).

`SUMMARY_row43.json`, `SUMMARY_row183.json`, `SUMMARY_row5811.json` and
`SUMMARY.json` contain hashes and the final accounting.
`final_accounting.py` checks the arithmetic and ends in
`PASS accounting: 37247 of 37258 closed; 11 unresolved`.

## 4. Total accounting `[verified]`

```
baseline (lead-supplied, row 3152 closed): 37,244 / 37,258; 14 unresolved
new full-row closures:                       3  (43, 183, 5811)
new total:                                 37,247 / 37,258; 11 unresolved
unresolved: 0, 1, 42, 44, 45, 84, 85, 87, 147, 148, 258.
```

`n=36` is **not excluded** by this work. The finite lower bound
`r_11^*(n) >= 6` is not extended past the last audited range by these scratch
closures alone; the tracked state was not edited. The all-`n` statement remains
`[open]`.

## 5. The remaining 11 rows: candidates, obstacles and next steps

All remaining rows have a strictly negative exact `G3` value at the saved
general-allocation best weight at its best kappa, and their restricted-LP
boundaries are negative in the tested families (from
`.work/n36_generalalloc/REPORT.md`). The table gives the exact `G3` value at
that saved weight (normalized, `[verified]`) and the size of the finite bad
five-line orbit set under two master choices. A bad-line count is a finite
*residual-branch* count, not a closure.

| row | best kappa | exact `G3` at saved weight | bad 5-line orbits at kappa 5/2 | bad orbits at best kappa | max `|Z_t|` at 5/2 |
|---:|---:|---:|---:|---:|---:|
| 0 | 8/3 | -0.00676339943828 | 2008 | not rerun | 77 |
| 1 | 9/4 | -0.00225897894494 | 3689 | not rerun | 66 |
| 42 | 8/3 | -0.00726394953946 | 5048 | not rerun | 77 |
| 44 | 3/1 | -0.00281540424322 | 8384 | not rerun | 73 |
| 45 | 8/3 | -0.00113036637714 | 2232 | not rerun | 57 |
| 84 | 7/2 | -0.00507678839407 | 4306 | not rerun | 77 |
| 85 | 5/2 | -0.00238860235330 | 3442 | 3442 | 62 |
| 87 | 10/3 | -0.00087560798177 | 4137 | 1574 | 69 (61 at best) |
| 147 | 5/2 | -0.00338902377361 | 6231 | 6231 | 72 |
| 148 | 5/2 | -0.00422418529449 | 2688 | 2688 | 72 |
| 258 | 8/3 | -0.00220146638303 | not rerun | 7018 | 70 |

For rows 0, 1, 42, 44, 45, 84, 87, 147 the "at 5/2" counts use the saved best
weight (which may have been optimized at a different kappa) evaluated at
p=5,q=2. Row 85 has best kappa 5/2. Rows 87, 148 and 258 were additionally
reduced at their best kappa; among these computed best-kappa counts row 258 has
the largest bad set (7,018). The underlying exact reduction records are
`reduce_g_r*.json` (kappa 5/2 diagnostics), `reduce_best_r87.json`,
`reduce_best_r148.json` and `reduce_best_r258.json`; the two latter also have
saved bad-line-orbit lists. These are diagnostics only and count no closure.

**Observed obstacle.** At every tested saved master weight the bad-line set
for the remaining rows has between 1,574 and 8,384 orbits (or the 5/2 count
above), two to three orders of magnitude larger than the sets closed here.
The per-branch cost is substantial: row-183 residual LP runs reached
`O=224`, `NT=58,752`, and mean 7.9 s CPU per branch; row-3152 used only 138
branches. A brute-force per-branch closure of, say, 2,000
bad orbits would take hours of LP and exact-verification time and does not fit
the present session. Raw-gap LP master weights were also tested and gave
larger `Z_t` sets for this line disjunction (e.g. row 43: raw weight
`max |Z_t|=77`, versus 12 for the saved best-kappa weight; row 0: raw weight
`max |Z_t|=77` with 54 triples having `D_t>0`). Thus the obstacle is not the
absence of a valid point certificate per branch, but the number and size of
branches.

**Next steps.**

1. **Multi-master-weight disjunction.** For a family of master weights
   `w1,...,wm` (for example at different kappas or from different LP
   objectives), a line set only needs a residual certificate if it is bad for
   *all* weights. Test whether the intersection of the bad-line sets is small
   for rows 1, 87 or 148. A finite family of master weights can be certified
   weight-by-weight with the same exact reduction; only the intersection needs
   residual LPs.
2. **Master-weight optimisation for bad-line count.** Solve a cutting-plane /
   max-min LP that directly penalises the number or size of the `Z_t` sets
   rather than maximising `G3`. The counting objective is not concave, but one
   can heuristically select weights minimising `sum_t C(|Z_t|,5)` and then
   exact-check the resulting finite cover. This is a `[searched]` /
   `[computer-assisted]` outer search; the resulting integer weights and
   reductions would still be exactly `[verified]`.
3. **Reduce the branch cost.** The residual LP currently adds 80 pieces per
   iteration and evaluates all triple orbits. For large `O,NT` residuals a
   vectorised or symmetry-pruned evaluator, an early exact-error bound, or a
   shared certificate across orbit types would lower the per-branch cost.
4. **Stronger inherited inequalities.** Rows 0, 42, 44, 45, 84, 85, 147, 148
   and 258 have exact `G3` values around `-0.001` to `-0.007`, far from zero;
   the line disjunction alone may not be the cheapest route. New valid
   inequalities or non-`G3` allocation/schedule families should be considered.
   Rows 1 and 87 are the closest (exact `G3` about `-0.0023` and `-0.00088`),
   so they are the natural next finite targets.

No row other than 43, 183 and 5811 is claimed closed. The remaining bad-line
sets of Section 5 are **residual branches**, not whole-row closures.

## 6. Evidence labels

* `[proved]`: inherited weighted-prefix / shared-centre inequalities; the
  general-allocation `G3_Lambda` bound at every rational `p/q`; the
  nonincident filling lemma; the mask-stabiliser averaging argument; the
  finite line-disjunction validity argument.
* `[verified]`: the exact big-integer reductions of rows 43, 183, 5811; their
  bad-line-orbit counts; all residual integer weights and their exact
  big-integer certificates; the row-3152 138-orbit regression; the row-43
  direct enumeration check; the final accounting 37,247/37,258 with 11
  unresolved rows; the exact `G3` negatives at saved weights used in the
  Section 5 table.
* `[computer-assisted]` / `[numerical]`: HiGHS cutting-plane proposals and
  restricted-LP boundary values for `G3` and for the residual branch LPs;
  general-allocation weight construction. Solver status is never used as a
  proof.
* `[open]`: the 11 remaining rows; exclusion of n=36; n>=36; the all-`n`
  statement.

## 7. Reproduction

From the repository root:

```sh
# row 43
python3 .work/p11_rem14/reduce_row.py --row 43 \
  --weights .work/p11_rem14/w_generalalloc_row43.npz --p 7 --q 3 --tag best_r43
python3 .work/p11_rem14/run_row_orbits.py --row 43 --tag best_r43 \
  --p 7 --q 3 --maxit 40 --workers 4
python3 .work/p11_rem14/verify_residual.py --row 43 --p 5 --q 2 \
  --results bad_orbit_results_best_r43.json --out verified_best_r43.json --workers 4
python3 .work/p11_rem14/check_reduction_direct.py --row 43 \
  --weights w_generalalloc_row43.npz --tag best_r43 --p 7 --q 3
python3 .work/p11_rem14/make_row_summary.py --row 43 --tag best_r43

# row 183
python3 .work/p11_rem14/reduce_row.py --row 183 \
  --weights .work/p11_rem14/w_generalalloc_row183.npz --p 9 --q 4 --tag best_r183
python3 .work/p11_rem14/run_row_orbits.py --row 183 --tag best_r183 \
  --p 9 --q 4 --maxit 30 --workers 8
python3 .work/p11_rem14/verify_residual.py --row 183 --p 5 --q 2 \
  --results bad_orbit_results_best_r183.json --out verified_best_r183.json --workers 8
python3 .work/p11_rem14/make_row_summary.py --row 183 --tag best_r183

# row 5811 (index 27 uses the master kappa 12/5 for its residual certificate)
python3 .work/p11_rem14/reduce_row.py --row 5811 \
  --weights .work/p11_rem14/w_generalalloc_row5811.npz --p 12 --q 5 --tag best_r5811
python3 .work/p11_rem14/run_row_orbits.py --row 5811 --tag best_r5811 \
  --p 12 --q 5 --maxit 30 --workers 8
python3 .work/p11_rem14/verify_residual.py --row 5811 --p 5 --q 2 \
  --kappa-overrides 27:12/5 \
  --results bad_orbit_results_best_r5811.json --out verified_best_r5811.json --workers 8
python3 .work/p11_rem14/make_row_summary.py --row 5811 --tag best_r5811

# accounting
python3 .work/p11_rem14/final_accounting.py
```

Dependencies: Python 3, NumPy, SciPy/HiGHS for the proposal LPs, and Python
big integers for all final decisions. The scripts import the read-only
`.work/n36_g3lp/` constants, `.work/p11_row3152/core.py`, and the copied
general-allocation weights in `.work/p11_rem14/w_generalalloc_row*.npz`. The
exact-only verification under multiprocessing uses `--workers`; the
`kappa-overrides` option is needed only for row 5811's single index-27 branch.
The 5/2 verifications of rows 43 and 183 are reproducible without overrides.

## 8. Bottom line

**Rows 43, 183 and 5811 of the n=36 p=11 r=5 classification are closed exactly
by finite kappa-adapted line-orbit disjunctions.** Relative to the
lead-supplied baseline 37,244/37,258, the new accounting is **37,244 + 3 =
37,247 of 37,258 closed, 11 unresolved**. The remaining rows, n=36 exclusion,
n>=36 and the all-`n` lower bound remain `[open]`.
