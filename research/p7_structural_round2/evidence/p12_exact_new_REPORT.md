> **Archive note (2026-12-28).** This is a historical working report.
> Statements below that P(12,4) is open or untouched describe its state when
> the report was written. The final robust-only exclusion is recorded in
> [`STATUS.md`](../../../STATUS.md#s12) and
> [`research/rstar7_p12_exclusion/REPORT.md`](../../rstar7_p12_exclusion/REPORT.md).

# P(12,4) exact-new audit: no witness, no exclusion; first-moment barrier and recursive tail conditions

*Independent scratch research, 2026-12-28. All new files are in
`.work/p12_exact_new/`. No Git-tracked file was modified, staged, committed or
pushed. This is the squarefree box-cover checkpoint, not the official
Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No P(12,4) witness was found, and no new proof that P(12,4) is impossible was
obtained.** Thus P(12,4) remains `[open]`; no new reduce or obstruction of
P(12,4) is claimed. No full candidate was produced, so the P12→Q13→B13 lift was
not run. Sampling zeros are not used as coverage evidence anywhere below.

What this round did establish, exactly or with the stated solver status:

1. **A new proved necessary condition for any P(12,4) witness (condition
   (★) below).** After removing the values covered by tail boxes of singleton
   tail support `B={j}`, the remaining tail product must be covered by boxes
   with tail support `|B|≥2`. This gives an explicit pointwise inequality per
   residual prefix, with the denominators `q_j-m_j(a)` where `m_j(a)` counts
   matching boxes with `B={j}`. It is stronger than the ordinary union bound
   with denominators `q_j`, and is proved here. It was not converted into a
   global contradiction.
2. **An exact first-moment barrier.** For every possible residual prefix set
   `R`, the maximum first-moment tail capacity divided by `|R|` is at least
   `2530481657771/2127115730025 = 1.1896304568916… > 1`. Therefore no
   union-bound/averaged/fractional first-moment argument over a fixed residual
   set can exclude P12; only pointwise integrality or higher-order constraints
   can. The full symmetric fractional covering LP is feasible with optimum
   `1.9412627157641789` (HiGHS), consistent with this barrier.
3. **Exact finite prefix-layer bounds.** The 44 saturated prefix boxes cover at
   most **1,528** of the 2,456 target prefixes by the CP-SAT solver bound
   (`[computer-assisted]`), improving the old elementary union bound 1,564
   and giving residual size at least 928. A verified feasible layer covers
   **1,386** prefixes (residual 1,070) and happens to satisfy the prefix
   antichain. HiGHS reported dual bound 1,525 at its time limit, but its raw
   returned vector is not a certified integer incumbent. The exact maximum in
   `[1386,1525]` (or `[1386,1528]` using only the CP-SAT bound) is unresolved.
4. **Antichain audit.** The lead's antichain prefix solution has 0 prefix
   antichain violations, covers 1,230 target prefixes, and leaves 1,226. A
   mathematical observation explains why the antichain alone cannot reduce the
   patterns needed to cover residual prefixes: every projecting pattern of a
   residual prefix is automatically allowed (otherwise that prefix would
   already be covered by a prefix box). Thus antichain is a strong pruning
   condition for a *full* witness but does not shrink the residual tail cover
   problem. All-used is likewise a valid full-witness pruning condition; it was
   not needed or tested on a full candidate here.
5. **Restricted 15-cylinder experiments are diagnostics only.** For the
   restricted "one `A'`-pattern per `(A',B)`" full-serve ansatz, an exact
   second-moment bound gives `Good_k ≤ 5017/k²`. Summing over the eight tail
   coordinates gives at most 919 residual prefixes that could be served
   completely by singleton-tail boxes in that restricted ansatz. Since the
   solver residual lower bound 928 exceeds 919, at least 9 residual prefixes
   would need `|B|≥2` boxes under that ansatz; this is not a contradiction and
   does not apply to arbitrary multi-pattern-per-`A'` witnesses. SA and CP-SAT
   values are reported only as diagnostics; none is optimal.
6. **LLL attempt inconclusive.** A direct asymmetric Lovász-Local-Lemma test
   for the box CNF was numerically attempted. The fixed-point iteration
   diverged even for pair-only directions and a later optimization run was
   stopped at the lead's wrap-up request. No LLL certificate was obtained, and
   this failure is not evidence about P12.

## 1. Definitions, inputs, and exact arithmetic

Let

\[
 q=(3,7,9,13,15,19,25,27,33,37,39,43),\quad Q_{12}=\prod_{i=1}^{12}[q_i],
\]
\[
 Z=\{0\}^4\times[15]\times[19]\times\cdots\times[43],\qquad
 \mathcal T=Q_{12}\setminus Z .
\]

`P(12,4)` is the existence of a singleton-free family covering `\mathcal T`
with at most four boxes per direction. The accepted saturation lemma
(conditional on S6d) says a hypothetical witness has exactly four prefix-only
boxes in each direction `T⊂{1,2,3,4}`, `|T|≥2`, all with nonzero `T`-patterns:
44 mandatory boxes.

The old union bound gives prefix coverage at most 1564 and residual size at
least 892. The elementary arithmetic was rechecked; the exact new condition
and barriers below use the same definitions.

## 2. New proved necessary condition: recursive singleton-tail elimination

Fix a hypothetical P12 family `\mathcal F`. For a target prefix
`a∈[q_1]×...×[q_4]` not covered by any prefix-only box, and for a nonempty
tail subset `B⊂{5,...,12}`, let

\[
 m_B(a)=\#\{B_0\in\mathcal F:\ \operatorname{dir}(B_0)\cap\{5,\ldots,12\}=B,\
 B_0\cap(\{a\}\times Q_8)\ne\varnothing\}.
\]

Here "matching `a`" means the box's pattern on its first-four coordinates
agrees with `a`. For `B={j}` write `m_j(a)=m_{\{j\}}(a)`. Boxes with `B={j}`
can cover at most `m_j(a)` of the `q_j` tail values at that prefix (only
singleton tail support, not boxes with larger tail support).

**Lemma 2.1 (singleton-tail elimination). [proved]** If `a` is a residual
prefix and `m_j(a)<q_j` for every `j∈{5,...,12}`, then a necessary condition
for the fiber over `a` to be covered is

\[
 \boxed{\displaystyle
 \sum_{\substack{B\subseteq\{5,\ldots,12\}\\ |B|\ge2}}
 \frac{m_B(a)}{\prod_{j\in B}(q_j-m_j(a))}\ \ge\ 1. }\tag{★}
\]

Equivalently, with the same notation and using residual sizes
`r_j=q_j-m_j(a)>0`, the boxes of singleton tail support already considered
leave at least `∏ r_j` points of the fiber not covered by those boxes. Every
remaining box that can cover such a point has tail support `|B|≥2`; for fixed
`B` it covers at most the fraction `1/∏_{j∈B}r_j` of the residual product.
The union bound over the at most `m_B(a)` matching boxes of tail support `B`
gives (★). ∎

**Remarks.**

- This strict inequality is only a necessary condition. It does not say that
  patterns realizing the capacities can be chosen, nor that overlaps between
  different `B` are absent. It is stronger than the plain union bound because
  the singleton-tail boxes have been subtracted from each coordinate domain
  before the higher-support calculation.
- If `m_j(a)≥q_j` for some `j`, the estimate `r_j=q_j-m_j(a)` is not a valid
  positive residual size and (★) is not asserted; a coordinate may already be
  fully supplied by singleton-tail boxes. Thus the condition must be handled
  pointwise with this exception, not summed blindly.
- The only input beyond definitions is that the family is singleton-free and
  that `a` is not covered by a prefix-only box. No solver, sampling, or
  unproved symmetry is used. In particular, the counts `m_B(a)` count distinct
  boxes and may overcount distinct tail patterns; this only makes (★) weaker,
  not invalid.

We did **not** complete a global feasibility/infeasibility solve of (★) over
all prefix layers and all allocations. It is the main new exact starting point
for future work.

## 3. First-moment barriers: why averaged tests cannot decide P12

### 3.1 Symmetric fractional covering LP

The symmetry group preserves the problem: independently permute the nonzero
values in each of the first four coordinates (fixing zero) and permute all
values in each tail coordinate. For each direction `S`, fractional variables
are aggregated over zero/nonzero orbit types on `S∩{1,2,3,4}`; tail patterns
have one orbit. Prefix-only directions are forced to the all-nonzero orbit
with total 4. Every target zero-profile `T⊊[4]` gives one coverage row, and
each direction has budget at most 4. The model has 20,719 variables and was
solved by HiGHS through SciPy.

Result: **status optimal, maximum coverage `t=1.9412627157641789` > 1.** Thus
the fully orbit-compressed first-moment LP is feasible, and cannot prove
non-existence. This is a `[numerical]`/`[computer-assisted]` solver result, not
a witness or an exclusion. (The solver output is in `audit_lp.out`.)

### 3.2 Exact lower bound on residual first-moment capacity

The LP above includes boxes that may also hit prefixes already covered by
prefix boxes. A different question is whether first-moment capacity on the
**residual** fibers can ever fail. It cannot.

For a residual target-prefix set `R` (not containing the zero prefix), define
`M_A(R)` for nonempty `A⊆[4]` as the sum of the four largest fiber sizes of the
projection `a↦a|_A`, with `M_A(R)=|R|` when `q_A≤4` (only `A={1}`). After the
prefix-only boxes are fixed, the maximum total first-moment tail volume is

\[
 |Q_8|\left[4|R|\sum_{|B|\ge2}\frac1{q_B}
 +(P_8-1)\sum_{\varnothing\ne A\subseteq[4]}M_A(R)\right],
\quad P_8=\prod_{j=5}^{12}\left(1+\frac1{q_j}\right).
\]

Indeed, for `A=∅` (pure tail directions) only `|B|≥2` is allowed and four
boxes per `B` cover all of `R`; for `A≠∅`, a fixed `B` allows four boxes per
direction `A∪B`, and choosing the four largest prefix fibers is optimal for
the first moment. This is the exact maximum of the linear capacity
expression; it is not merely an upper bound.

By averaging, the sum of the four largest fiber sizes is at least
`min(|R|,4|R|/q_A)`. For every `A≠{1}`, `q_A>4`; for `A={1}`, `q_A=3`. Hence

\[
 \frac{\sum_{A\neq\varnothing}M_A(R)}{|R|}
 \ge 1+4(P_4-1)-\frac4{q_1}
 =\frac{1039}{351}=2.96011396011396\ldots,
 \quad P_4=\prod_{i=1}^{4}\left(1+\frac1{q_i}\right).
\]

Also
\[
 \sum_{|B|\ge2}\frac1{q_B}
 =\frac{3327943547}{78782064075}=0.0422424010601\ldots .
\]

Therefore the maximum first-moment tail capacity on every residual fiber set
is at least

\[
 \boxed{\displaystyle
 4\sum_{|B|\ge2}\frac1{q_B}
 +(P_8-1)\frac{1039}{351}
 =\frac{2530481657771}{2127115730025}
 =1.189630456891623\ldots>1. }\tag{3.1}
\]

This is an exact elementary lower bound, `[proved]`, valid for **every** `R`.
It means no first-moment/averaged/fractional-tail-capacity argument that fixes
the residual set can exclude P12 by producing capacity below 1. Any successful
argument must use pointwise constraints such as (★), integrality of the
allocations, or the exact structure of selected patterns. This barrier is one
of the main negative findings of the round.

## 4. Exact prefix-layer computations

### 4.1 Maximum union of the 44 saturated prefix boxes

Two independent MILP encodings use the 2,428 nonzero patterns on the eleven
directions `T⊆{1,2,3,4}`, `|T|≥2`, four selected per direction, and 2,456
coverage variables `y_a` with `y_a≤` number of selected boxes matching `a`.
Maximizing `Σy_a` is exactly the maximum prefix-box union (no antichain
constraint was imposed; any valid P12 prefix layer is feasible for this
relaxation).

| solver | limit | status | best objective / feasible | solver dual bound | residual lower bound |
|---|---:|---|---:|---:|---:|
| CP-SAT, 8 workers | 240 s | `FEASIBLE` | **1,386** | **1,528** | ≥928 |
| HiGHS MILP (SciPy) | 240 s | time limit | log reports 1,214 | reports **1,525** | ≥931 if accepted |

The CP-SAT feasible solution was independently recounted:
`verify_prefix_candidates.py` verifies 11 directions, four distinct nonzero
patterns each, total coverage **1,386**, residual **1,070**, maximum prefix
multiplicity 3, and **0 prefix-antichain violations**. The objective and audit
agree. The CP-SAT bound 1,528 is solver-assisted, not independently
certificate-checked, hence `[computer-assisted]`. The HiGHS raw returned vector
thresholded at 0.5 covers 1,283 by the independent audit and has one
antichain violation; it is not a certified integer incumbent and is not used
as a feasible solution. Only its reported dual bound is recorded.

Consequently the exact maximum prefix union lies in `[1386,1528]` using only
the CP-SAT bound (or `[1386,1525]` if the HiGHS dual bound is accepted). This
does not decide P12. It improves the proved-by-union-bound residual lower
bound from 892 to 928/931, conditional on the respective solver bound.

*Why no exact maximum was proved:* both 240 s MILP searches hit their time
limits with a sizable integrality gap. Per the wrap-up instruction, no longer
run was started or continued.

### 4.2 Residual capacity statistics of the best verified layer

For the verified CP-SAT layer with residual `R` of size 1,070, the projection
fiber maxima and top-four sums are:

| `A` | `M_A` (sum top 4) | `A` | `M_A` |
|---|---:|---|---:|
| `{1}` | 698 | `{2}` | 262 |
| `{3}` | 176 | `{4}` | 109 |
| `{1,2}` | 113 | `{1,3}` | 87 |
| `{1,4}` | 59 | `{2,3}` | 35 |
| `{2,4}` | 23 | `{3,4}` | 17 |
| `{1,2,3}` | 13 | `{1,2,4}` | 9 |
| `{1,3,4}` | 7 | `{2,3,4}` | 3 |
| `{1,2,3,4}` | 1 | | |

Here `Σ_A M_A=1612`, so the average singleton-tail budget
`4Σ_A M_A/|R|` is about 6.03 boxes per residual prefix, per singleton tail
coordinate in the first-moment bound. These numbers are `[verified]` exact
integer recounts for this stored layer only. They show why this layer is a
sensible candidate for future work, not that it extends to P12.

### 4.3 Lead's antichain prefix solution

`audit_lead_prefix.py` independently checks the lead's
`.work/lead_p12_antichain/prefix_solution.json`:

- 11 prefix directions, four distinct nonzero patterns each;
- **0** prefix-prefix containment-antichain violations;
- coverage count histogram on the 2,456 target prefixes:
  `0 matches:1226, 1:936, 2:257, 3:34, 4:3`;
- residual target-prefix set size **1,226**.

This is a valid prefix-antichain layer, not a tail family and not a P12
witness. Its residual is larger than the 1,070 residual of the best verified
CP-SAT layer.

## 5. Closure observation on the containment antichain

The lead's prefix-antichain and full-antichain theorems are valid
`[proved, conditional on S6d]` minimal-witness conditions. For this round the
following consequence matters.

**Observation 5.1. [proved]** Let `a` be a residual prefix (not covered by any
prefix-only box). If a tail-containing box has first-four projection `A'` and
its `A'`-pattern agrees with `a`, then that pattern cannot equal the projection
of any selected saturated prefix pattern on `T⊆A'`; otherwise `a` would match
that prefix box and would not be residual. Hence every pattern that can
actually hit a residual fiber is automatically antichain-allowed with respect
to the mandatory prefix boxes.

Thus the prefix antichain does not reduce the set of tail patterns required to
cover the residual set `R`; it only removes boxes that would be redundant on
already-covered prefixes. Likewise, in a minimal full witness, tail boxes
contained in other tail boxes can be deleted; this changes neither existence
nor coverage of `R`. Antichain and all-used remain useful correctness/purning
checks for a **complete** candidate search, but they cannot by themselves
lower the tail covering demand in (★). The lead's all-used condition (every
allowed coordinate value used by some box, including tail value zero) was not
enforced in the prefix-only computations because those involve no tail boxes;
it remains an optional feasibility prune for a future full search. The
withdrawn high-arity interpretation of all-used was not used here.

## 6. Restricted 15-cylinder diagnostics (not a P12 obstruction)

These experiments explore a natural *ansatz*, not the full problem. Choose one
pattern `p_A` for each nonempty `A⊆[4]`, giving 15 cylinders in the prefix
grid. A prefix `a` is `k`-good if it matches at least `k` of these 15
cylinders. In the restricted "full-serve" ansatz where, for each tail
coordinate `j`, all four boxes of direction `A∪{j}` share the same
`A`-pattern, a fiber can be completely supplied by singleton-tail boxes only
if `a` matches at least `k_j=⌈q_j/4⌉` of the cylinders. This ansatz is a
restriction of a possible witness, and the bound below is not a bound on
general multi-pattern-per-`A'` allocations.

**Exact second-moment bound for this ansatz. [proved]** If `C(a)` is the
number of chosen cylinders containing `a`, then

\[
 \sum_a C(a)=2457\sum_{\varnothing\ne A\subseteq[4]}\frac1{q_A}=2023,
\]
and, for any two chosen cylinders `C_A,C_{A'}`,
`|C_A∩C_{A'}|≤2457/q_{A∪A'}` (zero if inconsistent), so

\[
 \sum_a C(a)^2 \le
 2457\sum_{A,A'\ne\varnothing}\frac1{q_{A∪A'}}=5017.
\]

By Cauchy–Schwarz on the set `{a:C(a)≥k}` of size `n_k`,

\[
 (k n_k)^2\le n_k\sum_a C(a)^2\le 5017\,n_k,
 \qquad\text{hence}\qquad
 \boxed{\ n_k\le \left\lfloor\frac{5017}{k^2}\right\rfloor.\ }
\]

For `(k_5,...,k_12)=(4,5,7,7,9,10,10,11)` this gives per-coordinate bounds
`(313,200,102,102,61,50,50,41)`, whose sum is **919**. Thus, *under the
one-pattern-per-`(A',B={j})` full-serve ansatz*, at most 919 residual prefixes
could be completely singleton-tail-served across all tail coordinates. The
solver residual lower bound 928 (CP-SAT) is larger than 919, so under that
ansatz at least 9 residual prefixes need `|B|≥2` boxes. This is not a
contradiction: (★) shows higher-support boxes can cover them, and arbitrary
allocations are not covered by the ansatz bound.

Search diagnostics for the same ansatz:

- Simulated annealing on 15 cylinders, 8 seeds × 20 s, maximizing 2-good
  prefixes, found **584** (residual 1,872). This is a found lower bound, not a
  maximum. It is also not a witness.
- Simulated annealing for `k=1..7`, 2 seeds × 6 s each, found
  **1593, 585, 301, 91, 55, 29, 13** good prefixes respectively. The `k=8`
  run crashed before recording a result; these are `[searched]`, not exact
  maxima.
- CP-SAT 60 s runs for selected `k` were all non-optimal `FEASIBLE`:
  `k=4: obj95, dual bound505`; `k=5:54/404`; `k=7:28/285`;
  `k=9:4/220`; `k=10:2/190`; `k=11:2/105`. These are feasible lower bounds
  and weak solver bounds, superseded as an upper bound by `5017/k²` in this
  restricted ansatz. They are `[computer-assisted]` diagnostics only.

## 7. LLL attempt: inconclusive, not evidence

Each box `B(S,a)` is the bad event `x|_S=a` under a uniform random point; its
probability is `1/q_S`. Since a cover means every target point hits some box,
an LLL certificate of positive probability of avoiding all box events and the
target slab would prove P12 impossible (indeed would show every family leaves
a target point). The dependency graph is dense because directions intersect,
although large supports have tiny probability. Two numerical tests were made:

- `lll_test.py`: fixed-point iteration for asymmetric LLL parameters, with
  four events per direction and the target slab event. At iteration 0 the worst
  required/available ratio was about 3.9496 for the full direction `[12]`; the
  next iteration hit a numerical zero in `exp(log product)`. No certificate.
- `lll_arity.py`: the same test restricted to arities `2..K`. For `K=2` the
  iteration diverged (ratios grew from about 2.98 to 8.6e55) and then hit a
  zero denominator. No certificate.
- `lll_optimize.py`: a direct nonlinear feasibility attempt for pair
  directions was started, but the lead requested wrap-up; it was stopped and
  produced an empty log. No conclusion is drawn.

The divergence of these particular fixed-point/optimization attempts does not
prove that LLL cannot work, nor does it say anything directly about P12. It is
recorded only as an abandoned exploratory route.

## 8. Exact status and boundaries

- **P(12,4): `[open]`.** No witness, no new proof of impossibility, no new
  complete reduce. The bracket `4≤r^*_∞(7)≤5` is unchanged.
- **No P12→Q13→B13 lift was tested**, because no P12 witness was produced.
  Existing sampled/CEGIS candidates from the earlier rounds are not
  resurrected or newly certified; they remain non-covers by their prior exact
  SAT holes.
- **New proved statement:** condition (★), and the exact first-moment lower
  bound (3.1). Both are necessary/barrier statements, not exclusions.
- **New computer-assisted quantitative statement:** the solver-derived prefix
  union bounds, in particular maximum ≤1,528 (CP-SAT) and ≤1,525 (HiGHS
  reported), with verified feasible 1,386 and residual 1,070/antichain-valid.
- **Restricted-only statements:** all 15-cylinder bounds, including the exact
  919 bound, apply only to the stated full-serve one-pattern-per-`A'` ansatz.
  They are not a P12 obstruction.
- **No claim** is made from LLL divergence, SA failure, solver `FEASIBLE`
  status, the missing `k=8` SA run, or any sampled support. These are not
  exclusion certificates.
- **Discipline:** all new files are under `.work/p12_exact_new/`; no tracked
  file was modified. The working tree was clean with respect to tracked files
  at the end of the audit.

## 9. Reproduction and exact resources

Run from the repository root (`.`).
Dependencies: Python 3.11+, NumPy, SciPy (HiGHS MILP/LP), OR-Tools CP-SAT.
All commands write only within `.work/p12_exact_new/`.

```sh
# symmetric fractional LP (HiGHS): optimum 1.9412627157641789, 4.07 s wall
python3 .work/p12_exact_new/audit_lp.py

# CP-SAT prefix maximum: 240 s limit, 8 workers; feasible 1386, bound 1528
python3 .work/p12_exact_new/prefix_maxcov.py 240

# HiGHS MILP prefix maximum: 240 s limit; reports 1214 / dual bound 1525
python3 .work/p12_exact_new/prefix_highs.py 240

# independent audit of the two stored prefix vectors
python3 .work/p12_exact_new/verify_prefix_candidates.py

# independent audit of the lead's antichain prefix solution
python3 .work/p12_exact_new/audit_lead_prefix.py

# simulated annealing for 2-good 15-cylinder designs (8 seeds x 20 s)
python3 .work/p12_exact_new/cylinder_2cover.py

# SA for k-good designs (k=1..7; the k=8 stage crashes, intentional diagnostic)
python3 .work/p12_exact_new/cyl_kgood.py 1,2,3,4,5,6,7 6 2

# CP-SAT k-good diagnostics, 60 s each (all non-optimal)
for k in 4 5 7 9 10 11; do
  python3 .work/p12_exact_new/cyl_kgood_exact.py "$k" 60
done

# LLL diagnostics (inconclusive; each may raise a numerical exception)
python3 .work/p12_exact_new/lll_test.py
python3 .work/p12_exact_new/lll_arity.py
# optional long numerical optimization; stopped in this round, no result:
# python3 .work/p12_exact_new/lll_optimize.py
```

Resource summary (solver times are wall times from the stored outputs; no
timing claim is made for the killed LLL run):

- `audit_lp.py`: 4.07 s wall, 20,719 variables, HiGHS optimal.
- `prefix_maxcov.py 240`: 242.7 s solver wall, 8 workers, 2,428 pattern
  variables + 2,456 coverage variables; feasible 1,386, solver bound 1,528.
- `prefix_highs.py 240`: 240.0 s solver wall, time limit; log says
  objective 1,214 and dual bound 1,525; returned vector not certified.
- `verify_prefix_candidates.py`: 0.05 s wall.
- `audit_lead_prefix.py`: enumerates 2,456 target prefixes and 11 directions;
  under one second in the run.
- `cylinder_2cover.py`: 8 × 20 s = 160 s SA.
- `cyl_kgood.py`: 7 × 2 × 6 s = 84 s SA; k=8 not completed.
- `cyl_kgood_exact.py`: six 60 s runs, about 361 s total; all returned
  non-optimal `FEASIBLE`.
- LLL scripts: short runs in this round; `lll_optimize.py` was stopped after
  roughly 300 s with no output. These are not used as evidence.

## 10. Files created

- `REPORT.md` — this report.
- `audit_lp.py`, `audit_lp.out` — orbit-compressed fractional covering LP.
- `prefix_maxcov.py`, `prefix_maxcov.out`, `prefix_maxcov.json` — CP-SAT
  prefix maximum and stored feasible antichain-valid layer.
- `prefix_highs.py`, `prefix_highs.out`, `prefix_highs.json` — HiGHS MILP run
  and raw vector (not certified as an integer incumbent).
- `verify_prefix_candidates.py`, `verify_prefix_candidates.out` — independent
  recount/antichain audit of both prefix vectors.
- `audit_lead_prefix.py`, `audit_lead_prefix.out` — audit of the lead's
  antichain prefix solution and its residual histogram.
- `cylinder_2cover.py`, `cylinder_2cover.out`, `cylinder_2cover.json` — SA
  search for 15-cylinder double coverage.
- `cyl_kgood.py`, `cyl_kgood.out` — SA k-good diagnostics.
- `cyl_kgood_exact.py`, `cyl_kgood_exact.out`,
  `cyl_kgood_exact_{4,5,7,9,10,11}.json` — CP-SAT k-good diagnostics.
- `lll_test.py`, `lll_test.out`, `lll_arity.py`, `lll_arity.out`,
  `lll_optimize.py`, `lll_optimize.out` — inconclusive LLL attempts.
- `SHA256SUMS.txt` — hashes of the files above, generated after the report.

## 11. Evidence labels

- `[proved]`: condition (★) and its derivation; the exact first-moment residual
  lower bound (3.1); the second-moment 15-cylinder bound `n_k≤5017/k²` under
  its stated restricted ansatz; the closure observation that residual-matching
  patterns are antichain-allowed. The saturation/antichain inputs are
  conditional on accepted S6d as documented by the project.
- `[verified]`: independent recounts of the stored prefix vectors (coverage,
  residual histograms, pattern nonzero/distinct counts and prefix antichain
  violations), and the lead-solution audit.
- `[computer-assisted]`: CP-SAT/HiGHS solver statuses and bounds; the reported
  maximum prefix union bounds 1,528/1,525; the LP optimum; CP-SAT k-good
  feasible values and weak bounds. None is an independent proof certificate.
- `[searched]`: SA runs for 15-cylinder designs and k-good designs, and the
  abandoned LLL numerical attempts. No search result is an exclusion.
- `[numerical]`: LP/MILP floating-point outputs and LLL numerical diagnostics;
  no numerical optimizer output is a witness or a proved global optimum.
- `[open]`: P(12,4); the exact maximum prefix union and the exact maximum
  k-good counts; the global feasibility of (★); any complete P12 obstruction.
  The official Erdős–Selfridge / Erdős #7 problem is unrelated and remains
  open.
