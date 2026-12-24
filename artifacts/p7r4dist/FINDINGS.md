# `p1=7, r=4` scalar distortion: horizon optimum crosses 1 at `n=11`

*2026-12-22, `.oma/scratch/n7-r1/p7r4dist/`.  Writes only in this directory;
no commit.  Labels: `[proved]` (conditional only on the quoted scalar
comparison), `[verified]` (exact rational/integer computation),
`[numerical]` (float optimization, not a global proof), `[open]`.*

## 0. Verdict

Let `p=(7,11,13,17,19,23,29,...)`, `q_i=p_i-4=(3,7,9,13,15,19,25,27,33,37,39,...)`,
and
```
  U_n^{(4)}(c) = sum_{j=1}^n c_j E[ (4(2^{K_{j-1}}-1)/q_j - delta_j)_+ ],
  delta_j = 1 - 1/c_j,   B_i ~ Bern(c_i/q_i) independent,
  1 <= c_i <= q_i,        K_{j-1}=B_1+...+B_{j-1}.
```
The quoted scalar comparison says: **if a 4-admissible cover of `B_n` exists,
then `1 <= U_n^{(4)}(c)` for every admissible `c`** (the `r=4` analogue of the
comparison quoted in `../p7distortion/FINDINGS.md` §1 and
`../p7cert/FINDINGS.md` §1; not reproved here).

The main numerical/structural findings are:

1. `[proved]` Put `m_n := inf_{1<=c_i<=q_i} U_n^{(4)}(c)`.  Then `m_n` is
   **nondecreasing in `n`** (the terms are nonnegative and a vector on `n`
   restricts to its prefix on `n-1`).  For a fixed `c`, `U_n(c)` is likewise
   nondecreasing in `n`.
2. `[verified, exact rational]` At `n=10` the explicit schedule
   ```
     c^{*}_{10} = (1,1,1,13/9,15/11,19/15,25/13,9/5,11/7,37/9)
   ```
   (the last coordinate has `k=3`, not the `C`-family value) gives
   ```
     U_{10}^{(4)}(c^*_{10}) = 928138856 / 940355325 = 0.9870086671758891... < 1 .
   ```
   Consequently, by the quoted scalar comparison (and lifting of a cover from
   any `n0<=10` to `n=10`), **there is no 4-admissible cover for any `n<=10`**.
3. `[numerical global search, not a certified lower bound]` The infimum
   crosses 1 between `n=10` and `n=11`:
   ```
     best found m_10 = 0.9870086671758891  < 1,
     best found m_11 = 1.0502085354523385  > 1.
   ```
   At `n=11` the minimizer found by every method is the all-kink `C=4.8`
   schedule
   ```
     k = (0,0,0,1,1,1,2,2,2,2,3),
     c = (1,1,1,13/9,15/11,19/15,25/13,9/5,11/7,37/25,39/11),
   ```
   whose exact rational value is
   ```
     U_{11}^{(4)}(c) = 110644325768 / 105354624375
                     = 1.0502085354523385... > 1 .
   ```
   400 random-start L-BFGS-B runs (analytic gradient), kink snapping, a
   differential-evolution run (`139127` function evaluations) and 1D scans of
   every coordinate around the minimizer all return this same point; no
   explicitly tested alternative schedule gives `<1` at `n=11`.
4. `[numerical, conditional on item 3 being the true infimum]` By
   monotonicity of `m_n`, `m_n >= m_11 > 1` for every `n>=11`.  Hence **no
   adaptive `c` schedule can make `U_n<1` for all `n`**.  The scalar
   comparison is cut off at `n=10`: it can no longer produce a contradiction
   for any `n>=11`.  This is not a proof that a 4-cover does not exist, nor
   a proof that no other method can decide it; it says that this particular
   scalar certificate is unavailable beyond `n=10` unless one proves a
   rigorous global lower bound `m_11>1` (which would certify failure of the
   scalar method, not existence of a cover).  Item 3 is numerical, so
   `m_11>1` is `[open]` as a theorem.
5. `[verified, exact negative slicing test]` Direct slices of the verified
   `p1=5,n=8` 3-admissible cover (`../lns8/best_family8.json`) cannot yield a
   4-admissible cover at `p1=7` for `n=5,6,7`: the minimum over all direct
   slices of the maximum direction multiplicity is **6** in each case, and
   for `n=6` every slice also has a singleton direction carrying at least
   **6** distinct boxes.  Details are in §4.  This matches the known
   `r*_infty(7)<=6` slicing bound from `../p1struct2/FINDINGS.md`; no concrete
   4-cover was produced by slicing/enlarging this family.

## 1. Formulas and monotonicity

`q_i=p_i-4` and `B_i~Bern(p_i)` with `p_i=c_i/q_i`.  For fixed `c` all
summands of `U_n(c)` are nonnegative, so `U_n(c)>=U_{n-1}(c_{<n})`.
For `m_n`:
```
  U_n(c_1,...,c_n) = U_{n-1}(c_1,...,c_{n-1})
                       + c_n E[(4(2^{K_{n-1}}-1)/q_n - delta_n)_+]
                   >= U_{n-1}(c_{<n}) >= m_{n-1},
```
then take the infimum over `c_1,...,c_n`.  Thus
```
  0 = m_1 = m_2 <= m_3 <= ... <= m_10 < 1 < m_11 <= m_12 <= ... .
```
`m_n` is an infimum, so the inequalities involving `m_11` in §0 are
conditional on its numerical evaluation.

## 2. Exact finite values (`[verified]`)

* `exact_n10.py` uses `fractions.Fraction` and an exact Poisson-binomial DP
  (no floats) at the schedule `c^*_{10}` from §0 item 2:
  ```
    U_10 = 928138856 / 940355325 = 0.9870086671758891... < 1 .
  ```
  Every `c_i` lies in `[1,q_i]`, and for every `n<=10` the prefix has
  `U_n<=U_10<1`.
* `exact_n11.py` computes the exact rational value at the `C=4.8` schedule
  (the best schedule found at `n=11`):
  ```
    U_11 = 110644325768 / 105354624375 = 1.0502085354523385... > 1,
    U_11 - 1 = 0.05020853545233856...
  ```
  Its stage terms (float displays of exact rationals) are, in order,
  `0, 0.19047619, 0.23280423, 0.08935920, 0.12099834, 0.12339266,
   0.05293362, 0.06582082, 0.06194022, 0.06242364, 0.05005961`.
  These exact values certify the schedule's value; they do not prove that
  the schedule minimizes `U_11` over `c`.

## 3. Numerics (`[numerical]`)

`distort4.py` implements the forward DP (`evaluate`) and a reverse-mode
analytic gradient (`value_and_grad`).  It was checked against exact
enumeration at `n=6,14` (agreement `~1e-14`) and against finite differences
of the gradient (`~1e-10`).  `opt4.py` runs L-BFGS-B from multiple starts;
`heavy_search.py` runs 8-process multistart L-BFGS-B followed by exact
coordinate snapping to the kink candidates
```
  c in {1} union { q_j/(q_j - 4(2^k-1)) : q_j - 4(2^k-1) >= 1 }
```
and coordinate descent over those candidates; `snap_only.py` is a
scipy-free version of the same snapping.  The rationale for kinks: for fixed
earlier coordinates, the direct dependence of the `j`-th summand on
`delta_j` is a ratio of piecewise-linear functions whose interior stationary
points/minima can only occur at endpoints; the optimum indeed sits on
kinks or `c_j=1` (with occasional small continuous deviations before
snapping).

Best found values (`table_n1_20.csv`; `n<=14` from 150-start heavy search
plus snapping, `n=15..20` from 30 L-BFGS-B starts plus snapping):

| n | best found `U_n` | n | best found `U_n` |
|---:|---:|---:|---:|
| 1 | 0 | 11 | **1.0502085354523385** |
| 2 | 0 | 12 | 1.1054210914824243 |
| 3 | 0.1777777777777778 | 13 | 1.1536032417683615 |
| 4 | 0.3936507936507937 | 14 | 1.193922865930699 |
| 5 | 0.5234567901234568 | 15 | 1.237446700657666 |
| 6 | 0.6490483061911635 | 16 | 1.2785812822084206 |
| 7 | 0.7449016591873736 | 17 | 1.3162980851436565 |
| 8 | 0.8564447193018623 | 18 | 1.354483408245875 |
| 9 | 0.9377252834042957 | 19 | 1.3894368706385023 |
| 10 | **0.9870086671758891** | 20 | 1.4190050633306392 |

These reproduce the lead's rough targets: fixed-`c` optimum at `n=6` is
`1.001851` at `c≈1.266667` (compare the adaptive `0.649048`), adaptive
`n=10 ≈0.987009`, adaptive `n=20 ≈1.419005` (the latter is the snapped
`opt4` value; the unsnapped value was `1.42539`).  Note the horizon
dependence: the `n=10` optimum changes the `q=37` coordinate to `k=3`
(`c=37/9`), while the `n=11` optimum instead uses the `C=4.8` schedule with
`q=37` at `k=2` (`c=37/25`).

### Global-search evidence at `n=11`

* `heavy_search.py 11 400 1` (`heavy_n11.log`): 400 random starts all land
  at the same snapped schedule value `1.0502085354523385` (top continuous
  values `1.05020859, 1.05020872, ...`; snapping lowers them to the same
  point).
* `scipy.optimize.differential_evolution` on the 11-cube (bounds
  `[1,q_i]`) returned the identical schedule and value
  `1.0502085354553148` after 139127 evaluations.
* A 1D grid of 801 values for each coordinate, holding the other ten at the
  minimizer, produced no decrease (best values at the kinks).
* The exact schedule is the one obtained from
  `k_i=max(0,floor(log2(q_i/C)))`, `c_i=q_i/(q_i-4(2^{k_i}-1))` for every
  `C in (19/4, 39/8] = (4.75, 4.875]`.

Thus the numerical evidence is strong that `m_11≈1.05020853545`, but no
rigorous global lower bound is proved here.  In particular the fact that
`U_11(c*)>1` at one schedule is not by itself a lower bound over `c`.

## 4. Structured `k=floor(log2(q/C))` schedules

Put `k_i=max(0,floor(log2(q_i/C)))`, `c_i=q_i/(q_i-4(2^{k_i}-1))` whenever
the denominator is `>=1` (then `c_i>=1` and `delta_i=4(2^{k_i}-1)/q_i`, so
the positive part is supported on `K_{j-1}>k_i`).  At `C=4.8`:

| n | 6 | 8 | 9 | 10 | 11 | 12 | 13 | 15 | 20 | 100 | 1000 | 2000 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `U_n` | 0.757031 | 0.875785 | 0.937725 | 1.000149 | 1.050209 | 1.105421 | 1.157439 | 1.258462 | 1.500946 | 3.314390 | 6.072693 | 6.654689 |

So this simple schedule already fails at `n=10` (`U_10=1.000149>1`) even
though the horizon-adaptive optimum at `n=10` is `0.987009`.  Varying `C`
over a grid (`4.5,4.7,4.75,4.8,4.85,4.875,4.9,5,6`) gives `U_11` in
`[1.0502085,1.1623]`, never below 1; the `C=4.8` value is the best of that
family at `n=11`.  The table also shows that this fixed simple schedule grows
well beyond 1; this is consistent with, but not by itself a proof of, the
`m_n` monotonicity lower bound.

## 5. Slicing the known `p1=5,n=8` 3-cover (`[verified]`)

`slice_check.py` reads `../lns8/best_family8.json` read-only (255 direction
rows, 3 boxes each = 765 boxes; the 741 non-singleton boxes have all fixed
residues in the free values `{3,...,p_i-1}`; the 24 singleton boxes are
`x_i in {0,1,2}`).  A slice fixes one or more coordinates and retains boxes
compatible with the fixed values; compatible boxes are projected to the
remaining coordinates and identical projected boxes are deduplicated.
Restriction of a cover is still a cover of the slice, so the only question
for producing a 4-admissible cover is the per-direction multiplicity.

**One-coordinate slice, target `p1=7,n=7` (primes `7..29`).**

| slice | distinct projected boxes | direction multiplicities | max |
|---|---:|---|---:|
| `x_5=3` | 417 | `3:112, 4:4, 5:1, 6:10` | 6 |
| `x_5=4` | 726 | `3:10, 4:1, 5:4, 6:112` | 6 |

This reproduces `../p1struct2/FINDINGS.md` §1.1 (same distributions).  It is
6-admissible, not 4-admissible.

**Two-coordinate slice, target `p1=7,n=6` (primes `7..23`).**
All `2*26=52` choices `x_5 in {3,4}`, `x_29 in {3,...,28}` were tested.

* maximum direction multiplicity across slices ranges from **6 to 10**;
  minimum over all 52 slices is **6**;
* the maximum singleton-direction multiplicity across slices has minimum
  **6** (the original three singleton boxes `x_i=0,1,2` on each common
  coordinate plus at least three distinct projected singleton residues);
* example sparsest slice `(x_5,x_29)=(3,3)`: 225 distinct boxes, direction
  multiplicities `3:48, 4:4, 5:1, 6:10`; singleton counts (6,3,3,3,3,3).

**Three-coordinate slice, target `p1=7,n=5` (primes `7..19`).**
All `2*18*26=936` choices `(x_5,x_23,x_29)` were tested; minimum over slices
of the maximum direction multiplicity is again **6**
(e.g. `(3,4,3)` gives multiplicities `3:19,4:4,6:8`).

Hence no direct slice of this verified cover is 4-admissible at
`n=5,6,7`; in particular at `n=6` the obstruction already occurs among
singleton directions (6 distinct boxes on one singleton direction) before
the non-singleton directions are even counted.  Capping overfull directions
to 4 destroys coverage (checked in `../p1struct2/FINDINGS.md` §1.2 for the
one-coordinate slice; no repair was found here).  `[open]` — whether some
non-restriction enlargement/modification of this 3-cover could yield a
4-cover; nothing concrete was produced.

## 6. Status, limitations, and files

* **Established here:** monotonicity of `m_n`; exact rational `U_10<1`
  proving no 4-cover for `n<=10` (conditional on the quoted scalar
  comparison); exact slice multiplicity checks of §5.
* **Numerical evidence only:** `m_11=1.05020853545...>1`, hence no all-`n`
  scalar schedule and no scalar-comparison obstruction for `n>=11`.
  A certified global lower bound `m_11>1` (or a rigorous all-`n` scalar
  obstruction of another form) is `[open]`; without it, do not state the
  `n>=11` infimum as a theorem.  (Even with it, this would show the method
  is inconclusive, not that no 4-cover exists.)
* **No tail/interval certificate was attempted**, because no promising
  all-`n` schedule survived the crossing.  The finite exact values above
  are not a tail certificate.
* **Actual existence/nonexistence of a 4-admissible cover** is outside this
  note; the finite cover search is handled elsewhere (`p7r4` sweep).

Files:
* `distort4.py` — DP evaluator, analytic gradient, exact checks.
* `opt4.py` — L-BFGS-B multistart driver; `heavy_search.py` — parallel
  multistart + kink snapping/coordinate descent; `snap_only.py` — scipy-free
  snapping.
* `exact_n10.py`, `exact_n11.py` and `.log` files — exact `Fraction`
  evaluations; `exact_n10.log`, `exact_n11.log`.
* `slice_check.py`, `slice_check.log` — exact slice multiplicity tests.
* `table_n1_20.csv`, `scan_n1_14.log`, `heavy_n11.log` — numeric tables.
* `c_heavy_n1..n14.npy`, `c_best_n15..n20.npy` — best schedules found
  (`c_heavy_n11.npy` is the `C=4.8` schedule; `c_heavy_n10.npy` is the
  `n=10` schedule).

Reproduce (from this directory):
```
python3 exact_n10.py
python3 exact_n11.py
python3 slice_check.py
python3 distort4.py 14
python3 heavy_search.py 11 400 1
```
