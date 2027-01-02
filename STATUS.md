# Status of claims

Squarefree checkpoint of 2026-12-24. Research archive updated 2026-12-31. This file is the authority for what the project currently accepts. The original reports under `docs/originals/` are preserved verbatim; earlier status statements in them do not override this file.

<a id="standing-external-input"></a>
## Standing scalar comparison (SCAL)

The scalar certificates use the scalar comparison theorem SCAL. It is proved
in Lean 4.37.1 with Mathlib v4.37.1 in `research/scal_formal/` (no `sorry`;
`#print axioms` gives only `propext`, `Classical.choice`, `Quot.sound`), so it
is no longer an external assumption. Its mathematical source is
Dai–Li–Li–Yi, *On the moduli of distinct covering systems*,
arXiv:2611.15110v1, §2 (Lemma 2.1, Lemma 2.5, Theorem 2.6) together with the
counting rewrite recorded in the independent review
`research/scal_review/REPORT.md` (2026-12-29, ACCEPT WITH CORRECTIONS). It is
not a verbatim theorem of that paper: the paper treats distinct moduli, and
replacing "each subset at most one" by "each direction at most $r$" supplies
the factor $r$; removing singleton directions supplies the $-1$. The prefix
and slice arguments in S6a–S6e use the finite comparison proved in S6a. All
arithmetic certificates downstream of SCAL are checked separately where
indicated.

For the free-box normalization, removing at most $r$ singleton boxes per coordinate leaves directions of size at least two and at most $r$ boxes per direction. Put $q_i=p_i-r$. The scalar inequality used is

$$
1\le U_n^{(r)}(c):=\sum_{j=1}^n c_j\,
  \mathbb E\!\left[
  \left(\frac{r(2^{K_{j-1}}-1)}{q_j}-\delta_j\right)_+
  \right],
$$

where $B_i\sim\mathrm{Bernoulli}(c_i/q_i)$ independently, $K_{j-1}=B_1+\cdots+B_{j-1}$, $\delta_j=1-1/c_j$, and $1\le c_j\le q_j$.

**Evidence-status audit (2026-12-29).** The independent review supplies
the free-box normalization (its §1.1), the comparison proof for the
$r$-version (its §3.1–3.3), the extension to all $1\le c_i\le q_i$ (its
§3.2), and the full-box variant used by S1 (its §1.2). The normalized
free-box inequality, the full-box inequality, the free-box
normalization/recovery in both directions, the existence equivalence, and
the direct `scal_of_cover` corollary for arbitrary `AdmissibleFull` covers
of $B_n(p)$ are proved in Lean 4.37.1 with Mathlib v4.37.1 in
`research/scal_formal/`; `#print axioms` contains only `propext`,
`Classical.choice`, `Quot.sound` and no `sorryAx`.
The [evidence-status audit](research/scal_review/EVIDENCE_STATUS_AUDIT.md)
therefore withdraws the former "conditional on SCAL" qualification for S1,
S3, S4, S6, S7 and S8: in this file `using SCAL` now refers to the internal
Lean-verified theorem, not an external assumption. The `[proved]` labels
remain. The consecutive-prime indexing, the definitions of $r_p^*(n)$ and
$r^*_\infty(p)$, cover-lifting monotonicity, and convergence to the limit
are formalized in `research/scal_formal/ScalFormal/Extremal.lean`
(2027-01-02). This is **not** a claim that the downstream exact rational
computations, analytic-tail certificates, or the derivation of specific
numerical bounds from $U_n<1$ are formalized in Lean; those keep their
individual evidence descriptions. The Lean theorem is stated for arbitrary
finite coordinate sizes $p_i\ge r+2$, so the consecutive-prime instance is
immediate. See `research/scal_review/REPORT.md`,
`research/scal_formal/README.md`, and
`research/scal_formal/EXTREMAL_NOTES.md`.

<a id="s1"></a>
## S1. All-$n$ no-2 theorem

**Status:** `[proved]` using the full-box SCAL inequality (SCAL-full; see the standing input and `research/scal_review/REPORT.md` §1.2).

For every $n$ and all distinct odd primes $p_1<\cdots<p_n$ with $p_1\ge5$, no 2-admissible family covers $B_n$. Equivalently,

$$
r^*(n)\ge3\quad\text{for all }n,\qquad
r^*_\infty(p)\ge3\quad\text{for all }p\ge5.
$$

The proof takes $c=3/2$ and gives a uniformly bounded $U_n<1$, with an analytic tail. Authoritative report: `docs/originals/erdos7-distortion-alln-result.md`. It was independently audited: PASS WITH CORRECTIONS; the final version incorporates the corrections.

<a id="s2"></a>
## S2. Explicit $p_1=5,n=8$ 3-cover

**Status:** `[verified]`, exact enumeration of every point.

For primes $(5,7,11,13,17,19,23,29)$, the family has 255 directions with exactly 3 boxes each: 741 non-singleton boxes and 24 singleton boxes, 765 boxes total. On the free box of size $|\!F\!|=74{,}547{,}200$, where singleton rows are removed, there are 0 holes, minimum coverage 1 and maximum 7. On the full box of size $|\!B_8\!|=1{,}078{,}282{,}205$, there are 0 holes, minimum coverage 1 and maximum 8. The histogram sums and total point visits are checked by the verifier.

Canonical files:

- `artifacts/lns8/best_family8.json`, SHA-256 `ee653a3552581b1eef0c154146479e6b0585161d4007948c641d4b54781a7a5c`;
- `artifacts/lns8/best_family8.init8`, SHA-256 `d1f005bdb2c8b7d32f7e4311704140060841d1d1001f4792a941f35aed0cd085`.

Authoritative report: `docs/originals/erdos7-rstar3-equals3.md`. The JSON and full-box enumeration were independently audited in `artifacts/lns8/ref8zero/`.

<a id="s3"></a>
## S3. $r^*_\infty(5)=3$

**Status:** `[proved]` using SCAL and the `[verified]` witness in S2.

Lifting the n=8 cover gives $r^*(n)\le3$ for every $n\ge8$. S1 gives the lower bound 3. Therefore

$$
r^*(n)=3\quad(n\ge8),\qquad r^*_\infty(5)=3.
$$

<a id="s4"></a>
## S4. All-$n$ no-3 theorem at $p_1=7$

**Status:** `[proved]` using SCAL, with an exact directed-arithmetic certificate.

For primes starting at $p=7$, no 3-admissible squarefree box cover exists for any $n$. Hence $r^*_\infty(7)\ge4$. The certificate uses a capped scalar schedule and evaluates

$$
U_N^{\text{upper}}+\text{truncation}^{\text{upper}}+\text{tail}^{\text{upper}}
  < 0.892335531282636\ldots < 1
$$

at $N=200000$. The original certificate was independently audited: PASS WITH CORRECTIONS (documentary/justification corrections; value stands). Authoritative proof: `docs/originals/erdos7-p7alln-result.md` and `artifacts/p7cert/FINDINGS.md`.

<a id="s5"></a>
## S5. Explicit $p_1=7,n=5$ 5-cover

**Status:** `[verified]`, exact enumeration by independent pure-Python code.

Primes are $(7,11,13,17,19)$. With $q=p-5=(2,6,8,12,14)$, the 84 non-singleton boxes occupy 17 directions: 16 directions have 5 boxes and the mask-21 direction has 4. Adding the 25 singleton boxes gives 109 boxes on the full box of size $323{,}323$. Both free and full checks have 0 holes; full maximum multiplicity is 5.

Canonical witness: `artifacts/p7r5n5/best_p7r5_n5_84.init`, SHA-256 `bf547594f49ec8cd51dde38f61e670ac7c00a1e2fe2148c49c26ba85c09ff68c`.

Authoritative report: `docs/originals/erdos7-p7r5-cover-result.md`. The witness and enumerations are in `artifacts/p7r5n5/`.

<a id="s6"></a>
## S6. Exact $r=4$ obstruction through $n=10$, and the $p=7$ bracket

**Status:** `[proved]` from SCAL plus exact rational computation; `[verified]` for the rational values.

For $q=(3,7,9,13,15,19,25,27,33,37)$ and the admissible schedule

$$
c=(1,1,1,13/9,15/11,19/15,25/13,9/5,11/7,37/9),
$$

exact rational Poisson-binomial evaluation gives

$$
U_{10}^{(4)}(c)=\frac{928138856}{940355325}
  =0.9870086671758891\ldots<1.
$$

Therefore no 4-admissible cover exists at any $n\le10$. Combined with S5,

$$
r^*(n)=5\quad(5\le n\le10),\qquad
4\le r^*_\infty(7)\le5.
$$

S6a and S6d strengthen the dimension threshold for a possible 4-cover to $n\ge13$.

At $n=11$, the best schedule found gives $U_{11}^{(4)}=110644325768/105354624375>1$. That is an exact value **at one schedule**, not a lower bound over all schedules. The reported near-minimum $m_{11}\approx1.050208535$ is `[numerical]` and is not a theorem. Authoritative report: `artifacts/p7r4dist/FINDINGS.md`; original overview: `docs/originals/erdos7-p7r4-result.md`.

<a id="s6a"></a>
## S6a. General $r=4$ obstruction at $p=7,\ n=11$

**Status** is `[proved]` for the obstruction and `[verified]` for the exact inequalities.

No 4-admissible family covers $B_{11}(7)$, allowing arbitrary overlaps. The
[proof](artifacts/weighted_prefix/PROOF.md) weights the remaining points of the
$3\times7\times9$ prefix and uses a common fixed distortion schedule on the
last eight coordinates. It derives the required comparison directly. The
[checker](artifacts/weighted_prefix/check_n11.py) handles 213 of 225 degree
pairs with uniform weights and the remaining cases with three integer tables.
The original scalar evaluation in S6 remains valid.

By lifting and S5, $r^*_7(n)=5$ for $5\le n\le11$. S6d extends the
conclusion through dimension 12.

<a id="s6b"></a>
## S6b. Necessary shape for a general 4-cover at $p=7,\ n=12$

The [joint prefix argument](artifacts/joint_prefix/PROOF.md) is `[proved]`
with [integer tables](artifacts/joint_prefix/weights.txt) `[verified]` by
[check.py](artifacts/joint_prefix/check.py). In any free-box reduction
write $x,y,z$ for the coordinates of sizes $3,7,9$. Up to relabelling,
the two directions $xy,xz$ must consist respectively of
$$
 (x=0,\ y=j)\quad(0\le j<4),\qquad (x=1,\ z=k)\quad(0\le k<4).
$$
Each of the first three full singleton directions must have four distinct
values. The proof keeps the same prefix choices across two regimes of the
comparison and excludes 325 of 326 filled shapes with 1,243 integer tables.

In that labelling, let $b$ count distinct $yz$ lines and $c$ count
distinct $xyz$ points missed by all three pair lists. Necessarily
$b+c\ge6$ and at least two $yz$ lines have $y\ge4$ or $z\ge4$.
The [additional check](artifacts/joint_prefix/remaining.py) verifies
[585 integer tables](artifacts/joint_prefix/levels.txt) for these bounds.
Of 458 classes with four $yz$ lines, 345 pass this reduction. S6d
excludes all 345. No such restriction is claimed in larger dimensions.

<a id="s6c"></a>
## S6c. Limitation of fixed three-coordinate tests

For $n\ge23$, with the first three coordinates explicit and the tail
in increasing prime order, the uncapped matching-box cost of S6a cannot
be bounded strictly below the total weight uniformly over all admissible
tail placements by any one preselected nonnegative test, even with a
different fixed schedule on each fibre. This also holds for fixed
nonnegative combinations of tests. See the [proof](artifacts/joint_prefix/LIMIT.md)
`[proved]` and the average cost lower bound $>1.000299$ per unit
weight `[verified]` by [barrier.py](artifacts/joint_prefix/barrier.py).
This is a limitation on that proof method only. The placements used to
test it give no existence result.

<a id="s6d"></a>
## S6d. General $r=4$ obstruction at $p=7,\ n=12$

**[proved]** No 4-admissible family covers $B_{12}(7)$, allowing
arbitrary overlaps. The [slice proof](artifacts/slice_n12/PROOF.md)
retains common choices of the prefix planes and lines across the tail
comparison. It uses S6b and the finite lemma in S6a.

**[verified]** The [geometry check](artifacts/slice_n12/geometry.py)
exhausts 35,721 triples of lines. The [integer checker](artifacts/slice_n12/check.py)
verifies [994 tables](artifacts/slice_n12/tables.txt) and exhaustion of
the 345 S6b cases. For the last remaining prefix the four $x4$ boxes
have 15 possible padded slice allocations, all excluded.

By lifting and the S5 witness,
$$
 r_7^*(n)=5\quad(5\le n\le12).
$$
The first open dimension is 13. With S4 (using SCAL) and S5 the limiting
bracket remains $4\le r^*_\infty(7)\le5$.

<a id="s6e"></a>
## S6e. Limits of tests based only on slice counts

**[proved]** The [projected budget examples](artifacts/slice_n12/BUDGET.md)
show that one allocation passes the stated fixed per-slice scalar tests
already at $n=11$. For every $n\ge20$ there is an integer allocation
passing all the specified uncapped scalar tests on each slice, in
increasing prime order with arbitrary fixed real thresholds chosen after
seeing the counts. The [rational checks](artifacts/slice_n12/budget.py)
are `[verified]`. These are limitations of the relaxation. They give no
cover. S6d also uses where shared and private boxes meet.

For the [direct extension to dimension 13](artifacts/slice_n12/BUDGET.md#4-a-separate-issue-at-dimension-13),
keeping the S6d schedule, deductions and three-coordinate tables, every
certified relative margin is below 0.021. The worst added uncapped cost
under a separate uniform estimate is at least 0.052 per unit mass
`[proved]` with exact fractions `[verified]`. This leaves new tests open.

<a id="s6f"></a>
## S6f. Necessary patterns at dimension 13 and the fixed-test boundary

**[proved]** For $p=7,r=4,n=13$, any cover must use at least **19 of the
20 available classes** across moduli $7,11,13,77,91$, including four
distinct residues modulo 7. After any singleton removal, the $xy,xz$
lists on the free grid must contain at least seven distinct patterns
combined. The [proof](research/rstar7_n13/PROOF.md) allows arbitrary
overlap. The [integer check](research/rstar7_n13/check_shapes.py)
is [verified] with 12,214 tables. It excludes 244 of 326 filled shapes.
The surviving list has 82 filled and nine unfilled shapes. None is
asserted to extend to a cover.

**[proved]** Dimension 13 is the first dimension at which some legal
prefix defeats every fixed test of the [specified kind](research/rstar7_n13/LIMIT.md).
In S6d the last case can be closed without observing the $x4$ allocation,
with cost at most $50601552688958/50675594594625$. From dimension 13 on,
for this same prefix any fixed nonnegative combination of uncapped
matching-count tests has some tail placement of normalized cost at least
$2206557041089781248/2197971578952820125>1$. Each fibre may have its own
tail order and fixed real schedule. The [upper](research/rstar7_n13/check12.py)
and [lower](research/rstar7_n13/check13.py) arithmetic checks are [verified].
S6c retains its stronger quantifier over residual sets in its stated range.
Both the general dimension-13 question and $r^*_\infty(7)$ remain [open].

<a id="s6g"></a>
## S6g. Eleven forced primes and at least 27 of 28 classes at dimension 13

**[proved]** A 4-admissible cover on any thirteen distinct primes at
least 7 must include all eleven primes from 7 through 43. Across the
seven moduli $7,11,13,17,19,77,91$ it must use at least **27 distinct
classes**, with four each modulo $7,11,13$. If only seven classes occur
across $17,19$, both $xy,xz$ must retain all four patterns on every
standard free grid. Arbitrary overlaps are allowed.

**[proved]** In particular the minimum direction multiplicity is exactly
5 for every such thirteen-prime set containing $7,11,13,17,19$ and missing
any of $23,29,31,37,41,43$. The upper bound lifts the S5 witness.

The [proof](research/rstar7_alphabets/PROOF.md) uses the S6f shape
restrictions, keeps extra alphabet values and chooses weights after
observing fourth-coordinate lists. The [arithmetic](research/rstar7_alphabets/check.py)
is [verified] with 9,798 integer weight tables. The last two count
allocations on the difficult prefix require 2,584 cases up to relabelling.
In 40 of them the checker enumerates all 35,721 triples of lines.
The [covering-number corollary](research/rstar7_alphabets/PROOF.md#5-覆盖数推论)
applies to $8M$ with $M$ squarefree and coprime to 30.

These tests do not exclude the standard free grid with all pairs filled.
The thirteen-dimensional existence question and $r^*_{\infty}(7)$ remain [open].

<a id="s6h"></a>
## S6h. Four classes modulo 77 and the seven-pattern cases at dimension 13

**[proved]** In the setting of S6g, every standard free grid retains
four distinct $xy$ patterns. Thus each of $7,11,13,77$ must have four
classes. If $xz$ has only three effective patterns, $xy$ uses a single
$x$ value and all three $xz$ patterns avoid it. Only two of the nine
S6f seven-pattern roots remain.

- In `11110222`, $xz$ uses a single $x$ value and at least three $yz$
  patterns are required.
- In `11110026`, $xz$ uses two $x$ values. Both $yz$ and $xyz$ must
  have four effective patterns, with the $yz$ lines sharing one $y$
  value. Two $xyz$ points are forced. The other two have at most
  [28 choices up to symmetry](research/rstar7_seven/PROOF.md#3-枚举未满方向和剩余点集).

The [proof](research/rstar7_seven/PROOF.md) uses S6f and the S6g
comparison on the standard grid. The [integer check](research/rstar7_seven/check.py)
is [verified] with 14,449 tables, including all 15 fourth-coordinate
allocations at the final three-$xy$ prefix. A joint test of all 225
$x4,x5$ allocations excludes one of 29 split cases. The 82 filled S6f roots
are outside this reduction. The general dimension-13 problem remains [open].

<a id="s6i"></a>
## S6i. A necessary slice count for prefix I at dimension 13

**[proved]** On the standard free grid, suppose the first three coordinates
of a four-cover have [prefix I](research/rstar7_n13/LIMIT.md#1-检验的定义和共同前缀),
up to relabelling. At least two boxes across the three exact directions
$x4,x5,x6$ must use $x=2$, the slice used by neither $xy$ nor $xz$.
They may belong to the same direction. The corresponding moduli are
$119,133,161$.

The [proof](research/rstar7_prefix_i/PROOF.md) observes block counts on
nine plane lists before selecting a weighted combination of fixed tests.
It combines costs by actual tail subset even when the order varies.
The [integer replay](research/rstar7_prefix_i/check.py) is [verified].
The first 69 tables exclude all 4,841,015,625 padded block allocations with
at most one such box. All 100 tables leave 496,858,875 of 38,443,359,375
allocations, including one with both entries on $x4$. These counts concern
the specified inequalities. Extension of prefix I and the general
dimension-13 question remain [open].

<a id="s7"></a>
## S7. Shifted $r=4$ obstruction for primes at least 11

**Status:** `[proved]`, after repair, using SCAL and directed arithmetic.

There is no 4-admissible cover when every coordinate prime is at least 11. The repaired certificate evaluates

$$
U_N^{\text{upper}}+\text{truncation}^{\text{upper}}+\text{tail}^{\text{upper}}
  <0.7770965548313518906<1
$$

at $N=100000$, last prime $1{,}299{,}791$, $K_{\max}=80$. Hence

$$
r^*_\infty(p)\ge5\quad\text{for every prime }p\ge11.
$$

The submitted version of this certificate had an incorrect Chernoff exponent and an invalid direction for the Abel boundary term; it was repaired without changing the intended theorem. The authoritative repaired proof and audit are `artifacts/smallprime_audit/AUDIT.md`; use `corrected_certificate.py`, not the older submitted formulas. The corollary is `docs/originals/erdos7-shifted-prime-corollary.md`.

For the upper bound at $p=11$, slicing the verified $p=7$ 5-cover gave
$r^*_\infty(11)\le10$; an explicit 8-admissible cover at the primes
$(11,13,17,19)$ improved this to 8. A newer explicit cover improves the
bound to **7**:

$$
\boxed{5\le r^*_\infty(11)\le7.}
$$

The new witness at the nine primes $(11,13,17,19,23,29,31,37,41)$ and
$r=7$ has free-box sizes $q=p-7=(4,6,10,12,16,22,24,30,34)$ and 1,848
boxes in 340 directions, at most 7 per direction. Its 840 boxes supported
on the first seven coordinates leave exactly 29,661 holes there; the
remaining 1,008 boxes cover all $29{,}661\times30\times34=30{,}254{,}220$
residual points. The exact layered enumeration and hash are in
[artifacts/p11r7n9/FINDINGS.md](artifacts/p11r7n9/FINDINGS.md)
`[verified]`; lifting gives $r_{11}^*(n)\le7$ for all $n\ge9$, hence the
bound 7 on the limit.

The earlier explicit $r=8,n=4$ witness remains valid and archived in
[artifacts/p11r8n4/FINDINGS.md](artifacts/p11r8n4/FINDINGS.md); it is
superseded as an upper bound. At $n=4$ the value is exactly 8, since the
exact union-bound capacity is $2779/2880<1$ for $r=7$ (and smaller for
$r<7$).

A stronger partial $r=6,n=7$ construction base is archived in
[research/rstar11_r6_base/](research/rstar11_r6_base/REPORT.md). It has 720
boxes, six in every non-singleton direction, and 6,481,571 holes out of
48,923,875 free-box points. Its exact finite counts are `[verified]`; the
ILS that found it is `[searched]`. It is not a cover and does not change
the bound \(r^*_\infty(11)\le7\).

**Finite r=6 obstruction at p=11 (2026-12-31).** The
[weighted comparison and deletion argument](research/rstar11_r6_boundary/PROOF.md)
gives at least 47,099,867 and 101,630,015 uncovered points on the respective
normalized free boxes at dimensions 9 and 10, for arbitrary 6-admissible
families. Together with the nine-dimensional witness and lifting,
$$
\boxed{r_{11}^*(9)=r_{11}^*(10)=7}.
$$
These values are `[proved]` with `[verified]` integer certificates. The ten-dimensional
check rebuilds all 44,100 ordered five-entry degree pairs, enumerates the
pair patterns and checks 114,478 integer tables, including all children of
the 82 split nodes. No inherited shape exclusions or solver statuses are
needed. General six-covers require $n\ge11$.
Together with the four-dimensional 8-cover, this also gives
$r_{11}^*(n)\in\{7,8\}$ for $5\le n\le8$.

The [comparison limit](research/rstar11_r6_boundary/LIMIT.md) is `[proved]`
with `[verified]` arithmetic. One admissible prefix on $[5]\times[7]\times[11]$
forces the specified comparison value to be at least
$4506625895/4460795053>1$ at every $n\ge11$, for all nonzero nonnegative residual weights,
tail orders and fixed real schedules. Whether this prefix can be
completed remains open. Separately, [§4](research/rstar11_r6_boundary/PROOF.md#4-指定七维前缀的延拓)
excludes completion of the specific 720-box free-box family through
dimension 14, even with boxes involving multiple new coordinates.
General dimensions 11 through 14 remain `[open]`.

**Finite r=5 certification at p=11.** With the same SCAL input and an exact rational Poisson-binomial DP, the recorded schedule through $n=27$ gives

$$
U_{27}^{(5)}=\frac{9224808540600476000032135714485240785}
{9241270098272022648973448437524848448}
=0.9982186909919856\ldots<1.
$$

Therefore no 5-admissible cover exists for $n\le27$ at primes starting 11. The certificate and script are `research/rstar11/scalar_n27_exact.json` and `exact_scalar_n27.py`; `FINDINGS.md` records the search. Numerical optimization indicates that the all-n r=5 scalar method crosses 1 at n=28, so this does not prove a lower bound of 6 for all n. The finite exact result is labelled `[proved]` from SCAL plus exact arithmetic; the crossing is `[numerical]`.

**Corrected weighted-prefix sweep and the $\kappa=2$ joint closure at $n=33$ (2026-12-26).**
The original finite checkers used only three-coordinate degree vectors,
although the retained $x$-coordinate of $G=[6]\times[8]\times[12]$ has six
values. After the error was found, a full six-tuple recomputation in
`research/rstar11_six_tuple/` (`scan_uniform.py`, exact integer arithmetic)
established the following authoritative status:

- `[proved]` No 5-admissible cover exists at $p_1=11$ for $n\le32$. The
  corrected sweep checks all $252^2=63{,}504$ degree pairs; all have
  positive gap (minimum gap/D $=0.434335684857\ldots>0$ at $n=32$). This
  reinstates the $n\le32$ unconditional finite result only.
- `[proved]` No 6-admissible cover exists at $p_1=11,n=5$: the corrected
  five-entry sweep checks all $210^2=44{,}100$ degree pairs and all gaps
  are positive (minimum $11789/77$). Hence $r_{11}^*(5)\ge7$; together
  with the lifted $r=8$ cover, $r_{11}^*(5)\in\{7,8\}$.
- **Withdrawn old proof claims:** the earlier six-exception proof of the
  $n=33$ exclusion, the claim "only six exceptional degree pairs", and
  the old nonuniform weights as a full obstruction. With six-tuples,
  $n=33$ has 30,750 negative uniform-gap pairs (not six); $n=34$ KSTAR
  has 59,832. The exact weights in `research/rstar11_n33/` certify only
  the restricted three-label shape classes. See `RETRACTIONS.md` §21 and
  the `ERRATA.md` files. The $n=33$ conclusion itself is re-established
  by the new joint certificates below.
- `[proved]` **A new strictly stronger $\kappa=2$ shared-centre joint
  inequality closes $n=33$ with the correct six-tuples.** The exact
  threshold is $F(2)/D=1.116951959137134\ldots>1$. Of the 63,504
  six-tuple degree pairs, 32,754 have positive separate gap and are
  automatically joint-positive; the remaining 30,750 pairs (101 $S_6$
  orbits) reduce to 5,721 $Y/Z$ incidence shape classes. For every one
  of the 5,721 classes, `research/rstar11_n33_joint/certificates.npz`
  gives an exact rational weight (denominator $10^4$) whose robust
  $\kappa=2$ joint gap after deleting arbitrary $yz,xyz$ boxes is
  strictly positive; the minimum is $7.76800366566727\ldots>0$.
  Therefore no 5-admissible cover exists at $p_1=11,n=33$, and by
  lifting for all $n\le33$. Hence $r_{11}^*(n)\ge6$ for $n\le33$.
  An independent second implementation reproduced the threshold, all
  101 orbits, all 5,721 classes and the exact certificate gaps. The
  authoritative package is
  [research/rstar11_n33_joint/REPORT.md](research/rstar11_n33_joint/REPORT.md),
  with `verify_certificates.py` rerun by `scripts/verify_core.py`.
  The new proof supersedes the withdrawn six-exception argument; it does
  not revalidate the old restricted certificates.
- `[proved]` **The same $\kappa=2$ method closes $n=34$.** With KSTAR,
  $F(2)/D=1.130164751287094\ldots>1$ (exact rational), so the joint
  inequality is valid. The corrected six-tuple sweep has 3,672 positive
  separate degree pairs and 59,832 negative pairs in 255 $S_6$ orbits.
  These reduce to 34,085 $Y/Z$ incidence shape classes; exact integer
  weights (denominator $10^6$, `weights.npz`) give a robust joint gap
  strictly positive for every class, with minimum
  $0.08898893030073493\ldots>0$ (exact rational in `results.json`).
  Hence no 5-admissible cover exists at $p_1=11,n=34$, and by lifting for
  all $n\le34$; therefore $r_{11}^*(n)\ge6$ for $n\le34$.
  Authoritative package:
  [research/rstar11_n34_joint/REPORT.md](research/rstar11_n34_joint/REPORT.md),
  with `threshold_n34.py` and `verify_certificates.py` rerun by
  `scripts/verify_core.py`.
- `[computer-assisted]` **Finite shape-class closure at $n=36$ (inherited
  baseline).** The inherited $n=36$ classification has 37,258 shape classes.
  Starting from the 37,250-class baseline of the earlier working chain,
  rows $42,44,45,84,85,147,148,258$ are now closed by exact finite
  certificates: rows 45 and 85 by 60 and 366 point-deletion-robust weights,
  and the other six rows by finite filters followed by greedy nonnegative
  integer master weights that remove every remaining bad five-line orbit.
  The eight archived closure checks and the final accounting
  `37,258/37,258` all pass (`[verified]` for these eight rows and the
  arithmetic). Hence, conditional on the inherited exact baseline, no
  5-admissible cover exists at $p_1=11,n=36$, and by lifting for every
  $n\le36$:
  \[
  r_{11}^*(n)\ge6\quad(n\le36).
  \]
  The $n=36$ construction uses the inherited general-allocation
  $G3_\Lambda$ bound and filling/disjunction lemmas; the small closure
  scripts and their support modules are in
  [research/rstar11_n35_n36/](research/rstar11_n35_n36/REPORT.md), with the
  full working report at
  `research/rstar11_n35_n36/n36/REPORT.md`. The preceding 37,250 classes are
  inherited from the earlier exact working chain; its derivation reports are
  copied to `evidence/`, but its full certificate arrays are not duplicated
  in this commit. A separate $n=35$ check is unnecessary: a cover at
  $n\le35$ would lift to $n=36$.

The $r=5$ scalar result $n\le27$ (using the Lean-verified SCAL) is unaffected.
The main bracket is now $5\le r^*_\infty(11)\le7$;
Subject to the inherited baseline, $r_{11}^*(n)\ge6$ for $n\le36$, while the
all-$n$ lower bound $r^*_\infty(11)\ge6$ remains `[open]`. $n=37$ is the
next finite open case for excluding 5-admissible covers.

<a id="s8"></a>
## S8. Certified prime staircase

**Status:** `[proved]` using the Lean-verified SCAL, with exact rational certificate identities verified by script.

The latest envelope is in `artifacts/staircase_more/REPORT.md` and `artifacts/staircase_more/certificates2.json`. It has 35 certified record rows and implies:

| primes $p\ge$ | certified lower bound on $r^*_\infty(p)$ |
|---:|---:|
| 13 | 6 |
| 17 | 7 |
| 19 | 8 |
| 23 | 10 |
| 29 | 11 |
| 31 | 12 |
| 37 | 14 |
| 41 | 15 |
| 43 | 16 |
| 47 | 18 |
| 53 | 19 |
| 59 | 20 |
| 61 | 22 |
| 67 | 23 |
| 71 | 24 |
| 73 | 26 |
| 79 | 27 |
| 83 | 28 |
| 89 | 30 |
| 97 | 31 |
| 101 | 32 |
| 103 | 33 |
| 107 | 34 |
| 109 | 35 |
| 113 | 36 |
| 127 | 38 |
| 131 | 39 |
| 137 | 40 |
| 139 | 41 |
| 149 | 42 |
| 151 | 43 |
| 157 | 44 |
| 163 | 45 |
| 167 | 46 |

Every row satisfies $U_N^++\mathrm{trunc}^++\mathrm{tail}^+=T^+<1$ as an exact `Fraction`; the analytic tail is upper-bounded by directed arithmetic. `artifacts/staircase_more/audit_independent.py` audits the parent codes and selected rows, but it is not a substitute for re-running `verify_certificates2.py`. The earlier `artifacts/prime_staircase/` data is retained only because the independent audit script reads it; its older envelope is superseded and must not be cited. The transition at $p=23$ is 10 (not the obsolete 9), and $p=29$ gives 11.

<a id="s9"></a>
## S9. Forgoing-tree exclusions

**Status:** `[computer-assisted]`, solver-status evidence, not independent certificates.

A finite rooted forgoing tree is a restricted recursive structure for an $r$-admissible cover. It does not represent every general cover. The excluded results concern **only** this subclass.

- No finite 4-admissible forgoing tree with at most 15 split primes. This combines all-n construction bounds with corrected MILP exclusions through n=15. See `docs/originals/erdos7-round74-forgoing-n15-result.md` and the round72/73 reports.
- At the time of the round-75 report, n=16 (primes through 67) had only root ranks 0, 1, 3 (primes 7, 11, 17) returning infeasible; other roots were killed while their root LP was still running, or not attempted. See `docs/originals/erdos7-round75-n16-partial-result.md` and `research/n16_forgoing/REPORT.md`.
- Later scratch runs with only the four unconditional valid cuts
  (`reach,boundary,rootf4,second`) returned infeasible for root ranks
  $4,\ldots,15$. Together with ranks 0, 1, 3 this excludes 15 of the 16 root
  ranks; root rank 2 (root prime 13) remains `[open]`, and long runs remained
  in the root LP. The search is paused. No feasible forgoing tree was found.
  This is still only the forgoing subclass. See
  [research/p7_recent_structural/REPORT.md](research/p7_recent_structural/REPORT.md)
  and its archived working report `evidence/p7_forgoing16_REPORT.md`.
- The earlier n=12–14 claims were initially affected by a saturation-encoding bug and were later rebuilt and rerun. Only the rebuilt results are cited. See `RETRACTIONS.md`.

These results do **not** prove $r^*_\infty(7)\ge6$, do **not** prove no general 4-cover, and do **not** affect the upper bound 5 from the explicit cover.

<a id="s10"></a>
## S10. All-$n$ forgoing LP observation

**Status:** `[proved]` for the stated LP feasibility observation; the proposed all-$n$ conclusion remains `[open]`.

At n=13 and root prime 7, the full compact base LP plus the six valid cuts has minimum objective 7 and a feasible point. Padding by zeros makes the base LP feasible for all larger $n$. Hence the current linear base plus those six cuts cannot give an all-$n$ Farkas obstruction. The reduced base LP has a fractional star with value 4, showing where integrality enters. See `docs/originals/erdos7-round75-n16-partial-result.md` and `research/forgoing_alln_theorem/REPORT.md`.

<a id="s11"></a>
## S11. Recent $p=7$ structural bounds and scope limits

**Status:** intermediate results; the main bracket remains
$4\le r^*_\infty(7)\le5$ `[open]`.

The [recent structural report](research/p7_recent_structural/REPORT.md)
collects the valid bounds and corrected boundaries from the 2026-12-28
work. The main points are:

- `[proved]` **Last-coordinate high-arity requirement.** At $n=13$ (where
  $q_{13}=49>48$), every singleton-free 4-admissible cover of $Q_{13}$ uses
  a direction of size at least three containing coordinate $n$. More
  generally, the same argument applies at the least dimension $n\ge13$
  admitting a cover with $q_n>4(n-1)$; it does not apply at a nonminimal $n$
  obtained by lifting a lower-dimensional cover.
- `[proved]` **Roof theorem.** At the minimal cover dimension, if $A$ is the
  subfamily avoiding $n$ and $H$ its holes, every $x\in H$ is covered by at
  least $d_n=p_n-4n\ge1$ projections of high-arity boxes containing $n$;
  these projections form a 4-admissible family and, together with $A$, an
  8-admissible cover of $Q_{n-1}$.
- `[proved]` **Reload upper bounds.** With
  $P_k=\prod_{i<n}(1+k/q_i)$, the hole density of $A$ obeys
  $$
  \frac{|H|}{|Q_{n-1}|}\le\frac{r(P_1-1)}{q_n},
  \qquad
  \frac{|H|}{|Q_{n-1}|}\le
  \frac{r^2(P_3-2P_1+1)-r(P_1-1)}{q_n(q_n-1)}.
  $$
  At $n=13,r=4$ the second bound is $0.0459054093\ldots$. These are upper
  bounds only; no matching lower bound is known.
- `[proved]` **Block-lift obstruction.** If coordinate alphabets
  are partitioned into blocks of size one or two with at least $i$ size-two
  blocks at coordinate $i$, no singleton-free 4-admissible block-lifted
  family covers. This excludes the standard fully paired value lifts, not
  general covers.
- **Correction of scope.** The statement that $Q_{12}$ has no general
  4-admissible cover when singleton directions are allowed is trivially
  false ($q_1=3$); conditional consequences formerly drawn from it are
  withdrawn. The old scratch surface-charge bound
  $L_{\mathrm{tot}}\le4\Pi S(w)$ also needs the prefix-empty correction
  $+4W(\Pi-1)$; the negative conclusion for the 994 old tables is unchanged.

The report also records finite conditional/search boundaries (cap-3 through
$n=37$ under SCAL; exact fibre-union screening of relaxed $P(12,4)$
candidates; CEGIS and $P(12,4)$ non-covers). These are retained as boundaries;
the finite target itself is now excluded in S12.

<a id="s12"></a>
## S12. Complete finite exclusion of $P(12,4)$

**Status:** `[proved]`, conditional on the accepted S6b/S6d theorems and the
saturation lemma; the finite certificate is `[verified]`.
**Scope:** the finite target \(P(12,4)\), not the main value
\(r^*_\infty(7)\).

The target \(P(12,4)\) asks for a singleton-free 4-admissible family on
\[
Q_{12}=\prod_{i=1}^{12}[q_i],\qquad
q=(3,7,9,13,15,19,25,27,33,37,39,43),
\]
covering \(Q_{12}\setminus Z_4\), with
\(Z_4=\{0\}^4\times[15]\times\cdots\times[43]\).

**Theorem.** No such family exists.

The accepted S6b/S6d reduction leaves 458 four-edge classes in
`artifacts/joint_prefix/levels.txt`, with 53,626 valid \((E,q)\) candidates.
The original package
[research/rstar7_p12_exclusion/](research/rstar7_p12_exclusion/REPORT.md)
supplies the table data (including 439 robust S6d specified-point tables and
the 863 robust base codes).

**Allocation-quantifier repair (2026-12-29).** A strict audit found that the
original final verifier `verify_p12.py` closed a depth-four branch if **any
one** first-stage \(x4\)-allocation had a robust table, while the S6d
reduction requires **all fifteen**. Under strict all-fifteen semantics the
original 1,550-record table set leaves 106 \((E,q)\) branches open (109 with
robust-only filtering), all at root \(\texttt{1111222244454647}\) and
canonical witness \(Q_0=\{040,041,042,043\}\). After four supplementary
robust rows, the remaining obstruction is allocation \((1,3,0)\). An exact
rational dual certificate shows the old first-stage bound has no closing
weight at \(q=(0,4,8)\).

The proof is repaired in
[research/rstar7_p12_exclusion_repair/](research/rstar7_p12_exclusion_repair/REPORT.md):
a valid stronger S6d first-stage bound averages over the actual \(y4,z4\)
counts; 20 \(q\)-robust integer tables cover all
\(210\cdot495=103{,}950\) count pairs; the strict all-fifteen census then
has **zero missing** on all 458 roots and all 53,626 \((E,q)\) candidates
(per-\(q\): empty 50,779, singletons 1,946, deeper 901; robust: 50,743,
1,965, 918). The independent audit is in
[AUDIT.md](research/rstar7_p12_exclusion_repair/AUDIT.md).

The original package remains the source of the historical tables, but
`research/rstar7_p12_exclusion/verify_p12.py` is **not** the repaired proof.
The old robust-only any-allocation closure and citations of it are
superseded by the repair package and this section.

**Consequences and limits.** The implication
\[
P(12,4)\Longrightarrow B_{13}(7)\text{ 4-cover}\Longrightarrow r^*_\infty(7)=4
\]
is closed. The main bracket remains
\[
4\le r^*_\infty(7)\le5,\qquad r^*_\infty(7)\ \texttt{[open]}.
\]
This result does **not** prove \(r^*_\infty(7)=5\), does not exclude general
\(Q_n\) covers for \(n\ge13\). The chain uses S6b/S6d and exact finite
arithmetic; it does not use SCAL.

<a id="s13"></a>
## S13. Further all-\(n\) structural bounds and their scope

**Status:** intermediate `[proved]` bounds; the main bracket remains
\(4\le r^*_\infty(7)\le5\) `[open]`.

The package [research/p7_structural_round2/](research/p7_structural_round2/REPORT.md)
collects the following additional bounds from the 2026-12-28 work. None
excludes a general 4-admissible cover at \(n\ge13\).

- `[proved]` **Univariate projection / Hall-load theorem.** For a
  singleton-free \(k\)-admissible cover of \(Q_n\), for every assignment
  \(i(T)\in T\) of each used direction to one coordinate, some coordinate
  satisfies \(k\,m_i\ge q_i\), where \(m_i\) is the number of directions
  assigned to \(i\). For \(k=4\) the equivalent Hall form is
  \[
  \text{cover}\implies\exists X\subseteq\Delta:\quad
  |X|>\sum_{i\in N(X)}\left\lfloor\frac{q_i-1}{4}\right\rfloor.
  \]
  At \(n=13\) the maximum weight of a support satisfying the negation is the
  exact integer value
  \(W_I=232349258055163/585482039517375=0.396851\ldots>1/4\); hence this
  obstruction is not implied by first-moment capacity. The continuous
  relaxation is \(0.416350\ldots\).
- `[proved]` **Residual-slack and support-propagation bounds.** At the
  least cover dimension \(n\ge13\), with
  \(U_i(n)=4(i-1)+\tau_i(n)\) and
  \(\tau_i(n)=\#\{j:i\le j<n,\ q_{j+1}-q_j=2\}\), the number \(H_i\) of
  coordinate-\(i\) values hit by high-arity directions obeys
  \[
  H_i\ge(q_i-U_i(n))_+.
  \]
  If \(O_i=(q_i-U_i(n))_+\), \(P=\{i:O_i>0\}\) and \(|P|=p\), then
  \[
  \sum_i H_i\ge\sum_i O_i+\delta(p),
  \qquad \delta(1)=2,\ \delta(2)=1,\ \delta(0\text{ or }\ge3)=0.
  \]
  The summed residual lower bounds give only \(\sum_iH_i\ge\sum_iO_i=1\) at
  \(n=13\); support propagation gives 3. At \(n=13\) this total already follows
  from the earlier last-coordinate high-arity box (which hits at least three
  coordinates), so it is a general propagation statement rather than a new
  numerical improvement there. The equality "overloaded slices = high-arity
  hits" holds only in a compressed normal form; the proof uses the valid
  inequality \(H_i\ge\) overloaded slices.
- `[proved]` **Polynomial 2-orientation load theorem.** For every choice of
  a two-element subset \(R(T)\subset T\) for each used direction \(T\),
  some coordinate satisfies \(2|\{T:i\in R(T)\}|\ge q_i\). An
  avoiding-coordinate corollary is \(\exists j\ge2:
  q_j\le2^{\deg_G(j)+1}\) for the 2-shadow \(G\). This is a new necessary
  condition, but at \(n=13,14\) numerical load LP bounds show its negation is
  already impossible by first-moment capacity, so it adds no exclusion there.
- **Joint boundary.** A 292-box family was verified to satisfy all-used,
  containment avoidance, capacity \(>1\), the residual-slack bound, the
  univariate Hall negation, and the 2-orientation condition, yet not to be a
  cover; it also fails the roof conclusion at an explicit point. Thus these
  local conditions jointly do not suffice; roof/global cover information is
  still needed. This is a boundary, not a counterexample to any cover
  theorem.

All structural claims above are independent of the \(P(12,4)\) question.
Independent audits, exact optima, and boundary checks are archived in the
package and its `evidence/` directory.

<a id="s14"></a>
## S14. Isolated-hole bounds and roof-selection boundaries (2026-12-29)

**Status:** intermediate `[proved]`/`[verified]` bounds; the main bracket
remains \(4\le r^*_\infty(7)\le5\) `[open]`.

The package [research/p7_structural_round3/](research/p7_structural_round3/REPORT.md)
collects the following results. They do not determine \(r^*_\infty(7)\).

- `[proved]` **Isolated-hole lower bound (conditional on S6b/S6a and the
  repaired \(P(12,4)\) S6d census).** Every singleton-free 4-admissible
  family on \(Q_{12}\) has at least
  \[
  485{,}406{,}225
  \]
  holes. The S6a tail law gives atom probability at most \(1/D\), so an
  isolated hole costs at most \(M\) in the scaled S6b/S6d weight
  inequalities; optimizing the S6b integer tables and the 1,380-node union
  accounting gives the bound \(485{,}406{,}224.444\ldots\). The root
  `11112222` contribution is at least \(D/9=2{,}787{,}159{,}375\) after
  the repair. The main value does not follow: the point-hole weight class
  has absolute cap \((D-H)|G|=4{,}627{,}561{,}309{,}875\approx0.3109h^*\),
  where \(h^*=0.015377636|Q_{12}|\approx14{,}883{,}055{,}198{,}920\) is
  the compressed reload threshold. Label moments give only upper bounds
  and do not close the gap.
- `[proved]` **Scope correction.** The bound is for singleton-free
  \(Q_{12}\) families. For arbitrary families allowing singleton
  directions it is false: with \(q_1=3\), the three singleton boxes
  \(x_1=0,1,2\) cover \(Q_{12}\).
- `[verified]` **Full-R6 toy counterexample.** On the toy alphabet
  \(Q_5=(5^5)\), with \(x=(0,0,0,0,0)\), \(y=(1,1,1,0,0)\), \(c=2\), there
  is a singleton-free 4-admissible \(A\) (104 boxes, all A-private, holes
  \(\{x,y\}\)) and a 86-box/49-label roof satisfying label rigidity, TLD,
  support closure, direction capacity, and (TI) with equality \(98=98\);
  all 190 boxes are F-private. Nevertheless M1 is impossible (exact
  enumeration of all \(2^{18}\) top-direction subsets verifies the
  private-region obstruction \((\mathrm{PG}_0)\)). Thus full R6 plus the
  abstract roof conditions do not imply M1; the actual \(q\) arithmetic is
  needed.
- **Consequences.** The \(h=2\) roof cases are empty (indeed all
  \(h\le485{,}406{,}224\) are). The actual \(M1^{\mathrm{ext}}\), E1/E2, and
  general \(4\)-covers for \(n\ge13\) remain `[open]`; see the package for
  exact verification scripts.

<a id="s15"></a>
## S15. Conditional all-slab thresholds and codimension-three census (2026-12-30)

**Status:** `[proved]` conditional on the accepted S6b/S6d inputs and the
strict all-fifteen repaired \(P(12,4)\) census, including the four
supplementary rows, the twenty refined stage-4 tables and the refined
stage-4 transfer; the additional \(k=1\) exclusions also use the S14
re-optimized S6b rows. The finite arithmetic is `[verified]`, with an
independent audit verdict **PASS WITH CORRECTIONS**. The main question is
unchanged:
\[
4\le r^*_\infty(7)\le5,\qquad r^*_\infty(7)\ \texttt{[open]}.
\]

The package [research/p7_allslab_threshold/](research/p7_allslab_threshold/README.md)
contains the proof, audits, scripts and small inputs. For \(T\subseteq[12]\)
put
\[
q=(3,7,9,13,15,19,25,27,33,37,39,43),\qquad
d=(9,11,15,13,15,21,25,11,15),
\]
\[
s_T=\prod_{i\in\{1,2,3\}\setminus T}q_i,\qquad
p_T=\prod_{j\in T\setminus\{1,2,3\}}d_j.
\]

- `[proved]` **Slab-threshold extension.** If \(9s_T\le p_T\), no
  singleton-free 4-admissible family covers \(Q_{12}\setminus Z_T(a)\).
  This includes all 495 four-coordinate targets and 106 of the 220
  three-coordinate targets. The four-set equality case is
  \(T=\{1,2,3,4\}\); among all subsets, \(\{3,4,9\}\) is the additional
  three-set equality case.
- `[proved]` **Exact-sum and fixed-support additions.** Exact-sum S6b
  closures at \(p_T=1089\) exclude all ten tail-only bad triples; the fixed
  S6d support bound \(|R|\le121\) closes their S6d branch. A \(k=1\)
  exact-sum scan excludes 33 of the 76 bad triples with one prefix
  coordinate; five of these,
  \((1,6,10),(1,8,10),(1,10,12),(3,4,7),(3,5,11)\), use the S14
  re-optimized S6b rows. Thus **149 of 220** three-coordinate targets are
  excluded; the remaining 71 are 43 with \(k=1\), 27 with \(k=2\), and
  \(\{1,2,3\}\) with \(k=3\). All 71 meet \(\{1,2,3\}\).
- `[proved]` **Roof consequence.** If \(A\) is the part of a hypothetical
  compressed minimal singleton-free 4-admissible \(Q_{13}\) cover avoiding
  coordinate 13, \(H\ne\varnothing\) its hole set, and \(C(H)\) its common
  coordinates, then \(|C(H)|\le3\); if \(|C(H)|=3\), then \(C(H)\) must be
  one of the 71 remaining triples. This does not exclude a \(Q_{13}\)
  4-cover.

The independent audit also records the following precision corrections:
the refined-table threshold is a per-\((b,c)\) existence statement, not a
statement about every table at its stored pair; the twenty refined tables
are additional refined-oracle rows, not additional robust table codes; and
the five S6b closures listed above require S14. The main bracket and all
\(n\ge13\) questions remain `[open]`.

<a id="s16"></a>
## S16. Finite upper bounds at \(p=13\) and \(p=17\) (2026-12-30)

**Status:** the two limit upper bounds and the two finite \(n=3\) values
below are `[verified]` by exact enumeration and elementary exact checks;
the lower bounds are the accepted S8 staircase bounds. The package
[research/rstar13_rstar17_finite/](research/rstar13_rstar17_finite/README.md)
contains the witnesses, the standalone verifier and the full report. The
main question and the other open problems are unchanged.

- **\(p=13\).** `[verified]` \(r^*_\infty(13)\le10\). The witness covers
  the \(n=4\) free box \(q=(3,7,9,13)\) with 42 boxes in five directions
  (at most 10 per direction); exact enumeration of all 2,457 free-box
  points has 0 holes, and adding the ten singleton boxes per coordinate
  gives a full \(B_4(13)\) cover of all 96,577 points with 0 holes.
  `[proved]` \(r_{13}^*(3)=11\): a 19-box, \(n=3,r=11\) cover exists on
  \(q=(2,6,8)\), while at \(r=10\) an integer count of the \(\{1,2\}\),
  \(\{1,3\}\), \(\{2,3\}\) and \(\{1,2,3\}\) boxes leaves at least 11
  uncovered points after any ten full-direction boxes (exhaustive finite
  check). Together with S8,
  \[
  6\le r^*_\infty(13)\le10.
  \]
  The search-boundary statements \(r=9,n=4\) (solver infeasible) and
  \(r=9,n=5\) (solver unknown), and the unsuccessful staircase probe at
  \((r=6,p_0=13)\), are not used in these claims.
- **\(p=17\).** `[verified]` \(r^*_\infty(17)\le13\). The witness covers the
  \(n=3\) free box \(q=(4,6,10)\) with 52 boxes, 13 in each of the four
  non-singleton directions; exact enumeration of 240 free-box points has
  0 holes, and the full \(B_3(17)\) cover has 0 holes on 7,429 points.
  `[proved]` \(r_{17}^*(3)=13\): the exact union-bound capacity at
  \(r=12\) is
  \[
  12\left(\frac1{35}+\frac1{55}+\frac1{77}+\frac1{385}\right)
  =\frac{288}{385}<1,
  \]
  and the same bound holds for smaller \(r\). Together with S8,
  \[
  7\le r^*_\infty(17)\le13.
  \]
  The CP-SAT boundary results at \(p=17,n=4\) (infeasible at \(r=11\);
  unknown at \(r=12\)) and the staircase probe at \((r=7,p_0=17)\) are
  search boundaries only.


## Related research through 2026-12-26

The [research index](research/INDEX.md) separates the rough-covering and transversal projects from S1–S10. The [0.2815 argument](research/overlap_02815_followup/revision/PROOF.md) for all $n\ge2$ has a written proof [proved] and finite counting checks [verified]. The [review](research/overlap_02815_referee/REFEREE_REPORT.md) applies to the original draft. The [follow-up](research/overlap_02815_followup/REVIEW.md) clarifies the interval of convexity and corrects parts of the review.

The subsequent [17/60 draft](research/joint_slack/PROOF.md) for all $n\ge2$ and [0.2835 draft](research/blocker_tails/APPLICATION.md) for $n\ge23000$ await independent mathematical review.

<a id="transversal-counts"></a>
### Minimum counts and stability for independent transversals

The [English manuscript, Revision 4](research/strong_blockers_revision4/output/pdf/transversals.pdf) studies arbitrary finite independent probability spaces. Each forbidden pair relation has original product mass at most $c/n$. Let $Z$ be the probability of avoiding all forbidden pairs, $F_n(c)=\inf Z^{1/n}$ over such systems, and $h(c)=(1+\sqrt{1-2c})/2$.

- [proved] For each fixed $0<c\le1/4$, $F_n(c)\to h(c)$. A sequence attains this rate exactly when its distance $d_n$ to balanced label systems tends to zero. After allowing atom splitting, the distance uses the sum of original product masses of symmetric differences divided by $n$. Theorem 2 gives $k_c d_n^3-r_n\le n^{-1}\log Z-\log h(c)\le4d_n+r_n$ with $k_c>0$ and uniform $r_n\to0$.
- [proved] For fixed $0<c\le1/2$, some system-dependent set of $o(n)$ whole parts can be omitted so that the remaining avoidance probability is at least $h(c)^n\exp(-o(n))$. This leaves full existence at the endpoint [open].
- [proved] The transition at $c_*=2e/(1+e)^2$ in Proposition 4 describes the balanced family. Section 8 requires a uniform positive recovery ratio for every admissible system and every subset at the chosen budget for all sufficiently large $n$. With this input the limit and stability extend up to $c_*$. For $c_*<c<1/2$ the conditional conclusion is only $\liminf F_n(c)>h(c)$. The self-contained proof of recovery ends at $1/4$. Appendix B lists separate recovery results.

**Extension with a separate input.** The [revised 0.2815 proof, Theorem 1](research/overlap_02815_followup/revision/PROOF.md) gives $Z(S)/Z(S-i)\ge1-2c\ge0.437$ for each $i\in S$, all $n\ge2$ and $0<c\le0.2815$. Taking $\alpha=0.437$ in §8 extends the limit and stability through $0.2815$, with $\alpha^{-2}$ in place of 4 in the upper bound for sufficiently large $n$. The separate 0.2835 draft is outside this claim.

**Version and review.** The [independent AI-assisted review of Revision 3](research/strong_blockers_revision3_referee/README.md) recommended minor revisions. [Revision 4](research/strong_blockers_revision4/RESPONSE.md) expands the proofs with the same numbered statements and has not been reviewed separately. The [author's follow-up](research/strong_blockers_revision3_followup/FOLLOWUP.md) corrects two gaps in the review's finite test coverage. The replacement checks are [verified] on their listed inputs. The [literature search](research/strong_blockers_revision3_referee/PUBLIC_LITERATURE_REVIEW.md) is [searched] and priority remains [open]. The root manifest checks file integrity only.

## Squarefree summary

$$
\boxed{r^*_\infty(5)=3},\qquad
\boxed{r^*_\infty(7)\in\{4,5\}},
\qquad
\boxed{r^*_\infty(11)\in[5,7]},
\qquad
\boxed{r^*_\infty(13)\in[6,10]},\qquad
\boxed{r^*_\infty(17)\in[7,13]}.
$$
