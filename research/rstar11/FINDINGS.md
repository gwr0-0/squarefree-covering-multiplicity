# r*_infty(11): r=5 scalar frontier to n=27, no 5-cover found, partition covers excluded to n=18

*2026-12-23, work only in `.oma/scratch/n7-r1/rstar11/`. No top-level file
modified, no commit. Labels: `[proved]` conditional only where stated,
`[verified]` exact finite computation, `[searched]` heuristic/numerical
search, `[open]`.*

## 0. Verdict

The target remains open in this work: **no 5-admissible squarefree cover
starting at prime 11 was constructed**, so the lower bound
`r*_infty(11)>=5` is not upgraded to equality here.  The scalar alternative
does not close all `n`, and its exact applicability frontier is now `n<=27`:

1. `[proved from quoted scalar comparison + verified exact rational]`
   There is a schedule `c` with exact value
   `U_27^{(5)}(c) = 9224808540600476000032135714485240785 /
                    9241270098272022648973448437524848448
                  = 0.9982186909919856... < 1`.
   Therefore no 5-admissible squarefree box cover starting at 11 exists for
   any `n<=27`.  The previous shifted lower bound only gave `r*_infty(11)>=5`;
   this gives `r*_infty(11)>=6` for every prefix `n<=27`.
2. `[numerical]` The adaptive infimum `m_n=inf_c U_n^{(5)}(c)` is monotone
   nondecreasing.  Multistart optimization finds
   `m_27<=0.998218691 <1`, `m_28≈1.011068274 >1`, `m_30≈1.033073586 >1`.
   Thus the r=5 shifted scalar comparison itself cannot exclude a cover at
   `n>=28`; a different inequality is needed for an all-n no-5 proof.
3. `[verified, exact CP-SAT]` A decision-tree (disjoint partition) cover with
   at most 5 boxes per direction is infeasible for every `n=9,...,18`.
   This excludes only that structured partition subclass, not arbitrary
   overlapping covers.
4. `[searched]` Greedy/sample searches reach high-coverage near-covers but no
   cover.  The best saved near-cover (n=25) covers 92.4736% of a fresh 500k
   sample with pair+triple directions; its remaining 7.5264% holes compare
   with a remaining union-bound budget of 0.08439 from all directions of size
   >=4.  Thus even this best candidate would need ~89% efficiency from every
   remaining direction to finish.  See §4 for exact evidence and the
   overlap/efficiency obstacle.

## 1. Normalization and capacity

For `r=5`, primes `p_i=11,13,17,19,...` give free-box sizes
```
  q_i = p_i - 5 = 6,8,12,14,18,24,26,32,36,38,42,48,54,56,62,66,...
```
The normalized cover uses directions `|S|>=2`, at most 5 boxes per direction,
on `prod_i [q_i]`.  A box of direction S covers fraction `1/Q_S`,
`Q_S=prod_{i in S}q_i`.  Hence the non-singleton union-bound capacity is
```
  C_5(q_1,...,q_n) = 5 ( prod_i(1+1/q_i) - 1 - sum_i 1/q_i ).
```
Exact values: `C_5(n=9)=?` let us list decimal:
```
 n   last prime  C_5
 9      41       1.0127538115
16      71       1.6754517915
20      89       1.9817684739...
25     109       2.3062886827
30     139       2.5858758128
```
(At n=9 and n=16 these reproduce the lead's 1.0128 and 1.6755.)  The true
capacity is `r sum 1/Q_S`, not `prod(1+r/q_i)-1`; this distinction is
important when comparing near-covers.

## 2. Exact r=5 shifted scalar certificate through n=27

Scalar comparison (`[external/given]`, r=5 analogue):
```
  U_n^{(5)}(c) = sum_{j=1}^n c_j E[(5(2^{K_{j-1}}-1)/q_j - delta_j)_+],
  delta_j=1-1/c_j,  B_i~Bern(c_i/q_i),  K_{j-1}=B_1+...+B_{j-1},
  1<=c_i<=q_i.
```
A cover implies `1<=U_n(c)` for every admissible `c`.

`exact_scalar_n27.py` evaluates an explicit snapped schedule in exact
`fractions.Fraction` Poisson-binomial arithmetic (no rounding).  Its data:
```
 k = [0,0,0,1,1,1,1,1,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4]
 c = [1,1,1,14/9,18/13,24/19,26/21,32/27,12/7,38/23,14/9,16/11,
      18/13,56/41,62/27,66/31,68/33,74/39,78/43,12/7,92/57,96/61,
      14/9,102/67,104/29,36/11,122/47]
 U_27 = 9224808540600476000032135714485240785 /
        9241270098272022648973448437524848448 = 0.9982186909919856...
 1-U_27 = 0.001781309008... > 0.
```
Every term is nonnegative, so prefixes `U_n(c)<=U_27(c)<1` for all `n<=27`.
Therefore, conditional on the quoted scalar comparison, **no 5-admissible
cover exists for n<=27** (`[verified]`; output in `scalar_n27_exact.json`).
Equivalently `r*(n)>=6` for 9<=n<=27; the exact value at these n is open.

The schedule `c` is kink-snapped from multistart L-BFGS-B; `exact_scalar_n27.py`
nevertheless verifies the claimed inequality with exact rationals.

## 3. Numerical location of the scalar barrier

`distort_r.py` implements the forward Poisson-binomial DP and analytic
gradient for general r; `opt_r.py` runs L-BFGS-B multistarts followed by exact
coordinate snapping over the kinks
`c_i in {1} union {q_i/(q_i-5(2^k-1)) : denominator>=1}`.  The scalar terms
are nonnegative, hence `m_n=inf_c U_n(c)` is nondecreasing `[proved]`.

Best found values (`[numerical]`, not certified global lower bounds):
```
 n     best snapped U_n
 24    0.9471402002
 25    0.9661141387
 26    0.9846436350
 27    0.9982186910   < 1 (exact above)
 28    1.0110682737   > 1
 29    1.0221545746
 30    1.0330735862
 31    1.0421369842
```
At n=30, 80 L-BFGS-B starts (plus kink descent) all end at best 1.03307;
raw continuous best was 1.03932 before snapping.  The earlier 25-start run
gave the identical snapped n=30 point 1.033073586.  No schedule with U<1 at
n>=28 was found.  Since `m_n` is nondecreasing, if these numerical minima are
global then **no admissible c can satisfy U_n(c)<1 for all n**, so the r=5
shifted scalar route is dead for an all-n no-5 theorem.  We have not proved
the global infimum lower bound rigorously.

Scripts/logic: `distort_r.py`, `opt_r.py`, `exact_scalar_n27.py`,
`scalar_n27_exact.json`.

## 4. Construction/search attempts

### 4.1 Decision-tree (partition) covers excluded to n=18 `[verified]`

A disjoint partition cover is represented by a decision tree: a node with
queried coordinate set S fixes the values queried so far; it is either a leaf
(box direction S) or branches on a new coordinate j, producing q_j children
with direction S union {j}.  Let `x[S,j]` be the number of nodes at S that
branch on j, and `c_S<=5` the number of leaves at S (c_S=0 for |S|<=1).
Necessary and sufficient integer flow constraints are:
```
 sum_j x[empty,j] = 1,
 sum_{j in S} q_j x[S\{j},j] = c_S + sum_{j notin S} x[S,j]  (S nonempty),
 0<=c_S<=5 for |S|>=2, c_S=0 for |S|<=1.
```
`tree_flow_clean.py` solves this exact integer model in OR-Tools CP-SAT.
Results: `INFEASIBLE` for target q at every `n=9,...,18` (model sizes up to
2,621,440 integer variables; status returned in 0.0-15 s after build).
The known p7 q=(2,6,8,12,14),r=5 is also infeasible in this model, showing
that the known non-partition cover is genuinely outside this subclass.
The exclusion is only for disjoint decision-tree partitions, not for general
overlapping box covers. `[open]` general covers (and even partition covers
for n>=19).

### 4.2 Greedy/sample near-covers `[searched]`

Implementations: `greedy_sample.py` (lazy greedy selection maximizing fresh
sample marginal coverage), `greedy_stage.py` (add triples on residual of a
fixed pair family), `cd_search_maxsz.py`/`cd_search.py` (best-response
coordinate descent), `eval_family.py` (independent fresh validation).

All sampled guarantees are heuristic only; no finite-sample experiment is a
proof of coverage or noncoverage.

Key runs:
* n=16, M=30,000, all directions size 2-3: greedy uses 1327 boxes to cover
  the training sample, fresh 500k holes = **16.9144%** (mean coverage 1.5383,
  total selected volume 1.5390).  Massive overfit once residual is small.
* n=20, pair-only greedy on M=500k: 950 boxes, fresh 1M holes = **16.9912%**
  (mean coverage 1.5658; pair union capacity 1.5658).
  Adding triples greedily on a fresh 1M sample gives fresh 1M holes =
  **9.7018%** (mean coverage 1.9213; pair+triple capacity 1.9207; total
  non-singleton capacity 1.9818).  Remaining capacity of all directions
  size>=4 is only ~0.0611, less than the 9.70% hole rate.
* Best saved n=25 run:
  - pair-only greedy (`greedy_pairs_n25_M300k.json`): 1500 pair boxes, fresh
    500k holes = **13.7316%** (mean coverage 1.7857, pair capacity 1.7830).
  - staged triples on a fresh 500k residual (`staged_triples_n25_M500k.json`):
    9260 triple boxes cover the entire *training* residual; on an independent
    fresh 500k sample holes = **7.5264%**, mean coverage 2.2150 (pair+triple
    capacity 2.2219, total capacity 2.3063).  The remaining union-bound
    budget from all directions of size >=4 is `2.3062887-2.2218973=0.0843914`,
    only 0.00913 above the observed 0.075264 hole rate: completing this
    candidate would require ~89.2% of all remaining capacity to cover new
    points.  No such completion was found.  This is the closest true
    near-cover obtained.
* Cheaper n=20 final: fresh holes 9.70% vs pair+triple capacity 1.921 and
  total capacity 1.981768474; remaining higher capacity 0.061098 = 6.11% < 9.70%.
* Coordinate descent on pairs at n=16 (M=200k) reaches 16.44% training holes
  and fresh 1M holes=21.01%, essentially the same coverage as random pair
  assignment (~21.06%).  On all directions up to quads at M=100k it reaches
  zero training holes in one sweep but 18.14% fresh holes (500k).

Precise obstacle: the selected boxes use nearly all union-bound volume
(mean coverage 2.215 versus pair+triple capacity 2.222) yet cover only
92.47% of space, so overlap consumes ~1.29 units of volume.  Sample greediness
optimizes the finite training sample and, at small marginal mass, overfits;
even with large samples the unstructured near-covers do not approach a true
partition.  A constructive algebraic/combinatorial design or a stronger
global constraint (not union bound/Shearer/scalar distortion) is needed.

### 4.3 Slice of the known p1=7,r=5 cover `[verified]`

Slicing `../p7r5n5/best_p7r5_n5_84.init` at its q=2 coordinate gives covers
of the four-coordinate box q=(6,8,12,14) with multiplicities up to 10:
x0=0 has 68 boxes, four directions at multiplicity 10 (and singleton counts
5,3,5,5); x0=1 has 51 boxes, two directions at 10 (multiplicities also 9).
This reproduces the generic slice bound 10 and does not give an r=5
normalized cover of the larger target domains.  No transformation from these
slices to p1=11 was found.

## 5. Files and reproduction

All files in `.oma/scratch/n7-r1/rstar11/`:
```
FINDINGS.md
distort_r.py                 r-admissible scalar DP + gradient
opt_r.py                     multistart kink-snapped optimizer
exact_scalar_n27.py          exact Fraction n=27 certificate
scalar_n27_exact.json        exact schedule/value
tree_flow_clean.py           exact CP-SAT partition-cover model
cd_search.py, cd_search_maxsz.py, greedy_sample.py, greedy_stage.py,
eval_family.py               cover search / validation
cover_cp.py                  direct small-cover CP-SAT sanity checker
greedy_n16_M30k.json, greedy_pairs_n16_M1m.json, staged_triples_M1m.json,
greedy_pairs_n20_M500k.json, staged_triples_n20_M1m.json,
greedy_pairs_n25_M300k.json, staged_triples_n25_M500k.json,
cd_pairs_n16_M200k.json      saved near-covers
```
No top-level files were modified and nothing was committed.
