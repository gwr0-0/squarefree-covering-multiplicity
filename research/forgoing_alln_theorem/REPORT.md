# forgoing_alln_theorem: LP monotonicity, an explicit n=13 full-base+cut point, and the obstruction that remains

*2026-12-24, work confined to `.oma/scratch/n7-r1/forgoing_alln_theorem/`.
No top-level file edited, nothing committed. Labels: `[proved]` (paper
argument), `[verified]` (reproduced here by HiGHS / explicit check),
`[numerical]`, `[open]`.

## 0. Bottom line

* **`[proved]` Padding/monotonicity lemma.**  For a fixed root rank, the
  feasibility of the compact `(x,f,w,g)` LP (and of the integer system) is
  monotone nondecreasing in the number `n` of allowed split primes: any
  solution on `P` pads by zeros to a solution on `P' superset P`.  The same
  holds for the standard cut family `reach,boundary,rootf4,second,ubound,globals`
  because their bounds are themselves monotone.  It does NOT hold for
  `allused`.
* **`[verified]` The whole strongest linear relaxation is feasible already at
  n=13, root prime 7.**  We solved the **full** `build(P)` LP at n=13
  (`P={7,11,...,53}`), fixed root rank 0, and additionally checked the six
  cuts `reach,boundary,rootf4,second,ubound,globals` on the returned point:
  every one holds.  The point has `sum_x=7`, `sum_f=103.506636`, 25 positive
  x-types, and is supported only on path sizes 0,1,2.  It is saved as
  `lp_n13_root0_full_solution.npz`.
  By the padding lemma it pads to a feasible point of the same LP +
  cut system for **every** n>=13.  Hence **no linear relaxation / Farkas
  potential / averaging inequality using the base compact constraints and
  these cuts can prove the all-n forgoing-tree theorem**, for root rank 0 or
  (by the same padding at the root rank) for any rank whose LP+cut system is
  feasible at some n.  In particular the n=13,14,15 LP "success" is not a
  small-n accident.
* **`[verified]` The weakest base LP is even simpler: at n=13 root 7 its
  minimum `sum_x` is 4 and has a closed-form fractional star solution**
  at depth <=1 (Section 2).  The constraint that integer nodes at path `{7}`
  split by a prime p>=11 and therefore have at least p-8 internal children
  is exactly what the fractional point evades.  This isolates the remaining
  obstruction as integrality of the counts at paths of size 1 (not LP geometry).
* **`[open]` all-n theorem.**  Not proved.  A precise remaining route is
  isolated in Section 4: at a minimal counterexample every prime is used
  (`allused` is valid), so it suffices to refute the LP+`allused` at one
  root rank for all large n, or to strengthen it by a genuinely nonlinear
  (integrality) inequality.  The LP+`allused` tests at n=13 did not finish
  in 90 s / 180 s (inconclusive).

## 1. Padding lemma and its consequences `[proved]`

Let `P subset P'`, with both containing the root prime r, and let a feasible
`(x,f,w,g)` for `build(P)` be given.  Extend it to `build(P')` by setting to
zero every variable whose type `(S,p)` has `S not subset P` or `p notin P`,
every `w[p,U]` with `p notin P` or `U not subset P`, and every lattice flow
`g[p,S,j]` with `p notin P` or `S not subset P`.

* root row: unchanged.
* flow row for `T subset P`: unchanged; for `T not subset P`: both sides are
  zero (any term on the right uses a type whose path meets a new prime, so
  both its `x` and `f` are zero; on the left every `x[T,p]` has a new prime
  in `T`).
* type rows, direction rows, lattice conservation rows: new rows are zero;
  old rows are unchanged (a direction row for an old `D` only sees old `w`).
* cardinality row and variable bounds: the world bounds
  `x<=nmax(n)`, `f<=4*2^{|S|}`, `w<=4`, `g<=4(2^n-1)` only grow with n
  (`nmax(n)=(4(2^n-1)-1)/(p_min-1)`); the old point satisfies the smaller ones.
* cuts: `rootf4` and `second` contain only root and `{r}`-types, unchanged.
  `reach`: every new type is set to 0; every old type has the same
  reachability status.  `boundary`: old types have `|S|<=n-1<n'-1`, so the
  new boundary upper bounds do not apply to them.  `ubound`: the recursively
  defined `U[S]` is nondecreasing in n (by induction; `Imax` grows and the
  recurrence only uses `S subset P` and `S\q`).  `globals`: `Lmax, Imax` grow,
  while `sum x` and `sum f` are unchanged.
  `allused` fails for the padded point (new primes have x-total 0), and
  indeed `allused` is not a valid cut for an arbitrary tree on `P'`.

The integer feasibility system is preserved by the same map.  This lemma is
the exact reason why the observed n=13,14,15 LP feasibility cannot be a
small-n accident: LP feasibility is an upward-closed property in n.  It also
explains why any eventual all-n argument must use integrality (or cuts that
are not monotone under padding, such as an `allused`-type reduction).

## 2. Explicit feasible points at n=13

Scripts: `extract_lp.py` (reduced base LP), `extract_lp_full.py` (full
`build(P)` LP), both import the audited `compact_fixed.build` and use HiGHS
1.16.1.  Logs: `log_extract_lp.txt`, `log_extract_lp_full.txt`.

### 2.1 Reduced base LP (`strengthened,dir,card` rows dropped)

n=13, root rank 0, objective 0: `kOptimal` in 1.74 s, 14 positive x-types.
Minimising `sum_x`: `kOptimal`, optimum **4.0** (1.65 s, 64 iters), with

```
x[empty,7]=1, f=4, t=3
at S={7}: x[{7},p]=8/p for p=11,13,19,23,29,47,
                      4/p for p=17,31,
                      3.356697/p for p=43,     f=8 (or 4 or 3.3567), t=0
S of size >=2: all zero
sum x = 1 + 3 = 4, sum f = 63.356697
```

Thus the fractional LP closes every node at depth 1: it distributes the
three required children at path `{7}` over nine distinct split primes with
`x=8/p` or `4/p`, each using the full local 8-direction capacity
`B({7},p)={{p},{7,p}}`, and leaves no internal child at depth 1.  This is
essentially the "local capacity" relaxation: it uses the fact that a
fractional number `x=8/p` of nodes of type `({7},p)` can have `f=8` leaves,
whereas an integer node has p children and can make at most 8 of them leaves,
forcing p-8>=3 internal children for p>=11.  This is the exact point at which
integrality enters.

### 2.2 Full base LP (all `build(P)` rows: strengthened type, dir, card included)

n=13, root rank 0, min `sum_x`: `kOptimal`, optimum **7.0** (2.6 s), 25
positive x-types, `sum_f=103.506636`, all support in `|S|<=2`.  The printed
solution (`log_extract_lp_full.txt`) satisfies every one of

```
reach     (no x/f on unreachable types; max violation 0)
boundary  (min slack 309; max violation -309)
rootf4    (f[root]=4 exactly)
second    (sum x[{7},*]=3 exactly)
ubound    (max violation x[S,p]-U[S] = 0)
globals   (sum x=7 <= 5460, sum f=103.51 <= 32764)
```

So the **full base LP with all unconditionally valid standard cuts** is
feasible at n=13.  Combined with Section 1 this holds for every n>=13.
(The point is NOT feasible for `allused`: it uses only 12 of the 13 primes;
see Section 4.)

## 3. What this says about the LP / potential route

* The base LP is feasible for n=13.. and by padding for all larger n.  A
  linear Farkas certificate of the all-n statement from the base rows and
  the standard cuts cannot exist.  (Previously `farkas_forgoing` only showed
  the reduced base LP feasible at n=13 roots 7,11; here it is the full base
  LP + all standard cuts, and the padding argument makes the infinity of
  further instances automatic.)
* The infeasibility at n=12 and the LP feasible points at n>=13 differ in
  an integrality-visible way: the n=13 LP uses fractional counts `x=8/p` at
  path `{7}`; any integer tree has integer counts and thus p-8 internal
  children from each such node.
* The saturating cut list used by the exact MILP (`reach,boundary,rootf4,
  second,ubound,globals`) is valid on the LP point.  Therefore the fact that
  the n=13/14/15 MILPs are infeasible at the root node is an
  integer-infeasibility phenomenon, not a linear one.

## 4. Remaining precise reduction (not a proof)

Assume a finite tree exists, and let n>=16 be minimal.  Then (i) all primes
of `P_n` are used as split primes (`allused` valid: otherwise a tree on
<=n-1 primes exists by the structural relabelling reduction, contradicting
minimality), and (ii) by Section 1 its LP image satisfies the base LP plus
all standard cuts plus `allused`.  Hence a sufficient all-n route is:

> **Reduction (R).** If for some n0 and a root rank r, the full base LP at
> `P_{n0}` (root r) plus `reach,boundary,rootf4,second,ubound,globals,allused`
> is infeasible, then by padding plus induction on n (given the verified
> finite base n<=15) no forgoing tree exists for any n.

This is a precise, smaller-looking linear target: only the cut `allused`
breaks the padding monotonicity, and it is valid at the *minimal*
counterexample.  We did not settle it.  Tests at n=13 root0:

| objective | cuts | time limit | status | log |
|---|---:|---:|---|---|
| sum_x | base+reach,boundary,rootf4,second,allused | 180 s | kTimeLimit, obj 12.9999, 28,961 iters | `log_cutlp_allused_n13_r0.txt` |
| 0 (feasibility) | plus ubound,globals | 90 s | kTimeLimit, primal residual ~2.6e-4 after 16,626 iters | same |

So even this target is numerically hard at n=13; no status/infeasibility
claim is made.  If (R) fails because this LP is feasible for every n at some
rank, then the all-n theorem (if true) requires a genuinely integrality
argument beyond the current linear cut family, for example a Chvatal-Gomory
rank argument using the integrality of the counts at path `{7}` (Section 2.1).

## 5. Files

* `REPORT.md` -- this report.
* `extract_lp.py`, `log_extract_lp.txt`, `lp_n13_root0_solution.npz` -- reduced
  base LP solution (min sum_x = 4, fractional star at depth 1).
* `extract_lp_full.py`, `log_extract_lp_full.txt`,
  `lp_n13_root0_full_solution.npz` -- full base LP solution (min sum_x = 7) and
  checks of the six cuts.
* `log_cutlp_allused_n13_r0.txt` -- the two inconclusive LP+allused runs.
