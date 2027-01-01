# Retractions, invalid arguments, and dead ends

This file exists to prevent a fresh session from trusting superseded claims that still appear in old reports. Unless a new proof repairs the exact issue, do not cite these as evidence.

## 1. State-dependent scalar DP: invalid

An earlier DP allowed $c_j$ to depend on $K$ or on the current state. It produced a value below 1 at $n=11$, but the known verified $p_1=5,n=8$ 3-admissible cover gives a counterexample to that purported implication: an exact DP evaluation gives about $0.999676<1$ even though a cover exists. Four coordinates were permuted in that test; static scalar comparison does not justify state-dependent coefficients. Use only a fixed coordinate schedule $c_i$ (or another proved theorem).

## 2. Reordering/allocation bounds: invalid

Several earlier "forced distribution" bounds were computed by rearranging $q_i,c_i$ bounds as though the allocations could be permuted independently. The bound is attached to a coordinate; reordering changes the problem. Claims such as all 55 pairs being forced, or aggregate lower bounds from those tables, were withdrawn. The explicit examples $(3,4,4)$ through $(4,4,4)$ also show why early triple allocations cannot be forced.

## 3. Early Shearer calculations: retracted

Old Shearer recursion values (including Q9/Q10 positive and Q11 slightly negative) omitted the unused-coordinate option. The correct symmetric calculation at $n=11$ is negative and already fails at $n=7$; earlier positive claims and downstream "bounds" are void.

## 4. Weighted/asymmetric Shearer, LLL, and low-order inequalities: no result

Weighted Shearer/LLL variants tested did not give a solution; uniform dependency in the standard variable model fails for the relevant range. Raw Bonferroni, antichain/Hall/private-point counts, low-order moments, entropy and total-variation bounds were numerically vacuous. These are dead ends, not proofs of nonexistence.

## 5. Uniform-density forcing: invalid

The distortion measure is not the uniform counting measure. An explicit singleton-direction configuration covers $4/15$ of the uniform box while the distortion quantity is 0. Therefore any inference that a positive uniform density forces distortion coverage is false. Any bound for $n\le24$ derived only from uniform-density forcing is withdrawn.

## 6. Other scalar variants: no all-n obstruction shown

Permuted schedules, hybrid singleton-removal variants, full-box non-normalized variants, KKL moment criteria and global second-moment estimates tested so far gave values above 1 at the critical range. These are `[numerical]` or `[searched]` negative results, not proofs that no such method can work.

## 7. Initial shifted $r=4,p\ge11$ certificate: repaired

The first submitted certificate for no 4-cover with all primes at least 11 had:

- a wrong Chernoff exponent $\alpha$: it used (7/3)(2^{3/2}-1) instead of (7/3)(2^{1+3/2}-1)= (28√2-7)/3;
- an invalid use of an upper bound on $\pi(P_0)$ inside a negative Abel boundary term;
- a needlessly loose product bound $P_N$.

With only the exponent repaired, the claimed total exceeds 10. The correct replacement uses the repaired exponent, drops the negative boundary term, and uses the exact schedule product. The repaired total is $0.7770965548\ldots<1$. Cite only `artifacts/smallprime_audit/AUDIT.md` and `corrected_certificate.py`.

## 8. Saturation MILP encoding bug: initial claims retracted

An initial saturation encoding duplicated each $b[D]$ coefficient once per prime $p\in D$, effectively giving $4|D|b[D]$ instead of the intended coefficient. Initial n=12–14 infeasibility claims made with that model were retracted and the models rebuilt. Only the later rebuilt runs summarized in `STATUS.md` are current, and they remain `[computer-assisted]`.

## 9. SAT/CEGIS false positives: corrected

An earlier SAT/CEGIS search used an exactly-one encoding incorrectly and produced false positive covers. The correctly pairwise-encoded version is the only one usable. Never trust a claimed cover without independent exact enumeration of all points.

## 10. Old prime-staircase envelope: superseded

The initial `artifacts/prime_staircase` certificate has an older, weaker envelope and contains a numerical-search mislabelling at the $r=9,p=23$ row. The improved `artifacts/staircase_more` certificate gives the current bounds, for example 10 (not 9) at $p\ge23$ and 11 at $p\ge29$. Keep the old JSON only because the independent audit script reads it; never cite its envelope.

## 11. Numerical optimizer values are not lower bounds

The statement $m_{11}\approx1.050208535>1$ is the best value found by multistart optimization and snapping. It is `[numerical]`; it is not a proof that every schedule has $U_{11}>1$. The exact value at one schedule is verifiable but does not certify optimality.

## 12. Adjacent covering-system results do not apply automatically

HSW-style bounded-multiplicity covering systems with prime powers or different prime sets are not this squarefree model. For example, results using modulus set $\{3,5\}$ or odd covering with $t_7\le4$ do not yield covers or obstructions here. Do not import them without checking every modulus and assumption.

## 13. Generalization traps

- A cover of $B_n$ for one prime set is not automatically a cover for a different set of primes; relabelling/slicing needs an explicit argument.
- A forgoing tree excluded by MILP is only a restricted subclass. General covers can cross and the verified $p_1=5,n=8$ cover does contain crossing boxes.
- A small numeric value of $U_n(c)$ at one coordinate vector is not an infimum and not an all-$n$ tail proof.
- A finite enumeration without a tail certificate cannot prove an all-$n$ statement.

## 14. Direct extension of the weighted prefix tables

The [dimension-11 argument](artifacts/weighted_prefix/PROOF.md) fixes all tail parameters before evaluating any Bernoulli bits. Prefix weights combine separately valid fibre inequalities. This gives no justification for the state-dependent recurrence in §1.

Appending $q_{12}=43,\ k_{12}=3,\ d_{12}=15$ to that schedule and retaining the same tables and deductions gives a case-0 gap lower bound divided by the new $D$ of $-3537712424548/5016886875$ `[verified]` by the coefficient formula in §3. The required strict positivity fails for this particular test. The stronger [slice proof](artifacts/slice_n12/PROOF.md) now excludes all general 4-covers at dimension 12.

The [joint comparison](artifacts/joint_prefix/PROOF.md) uses new tables
and preserves some shared choices. It excludes every filled $xy,xz$
shape except case 0 at dimension 12. The existence of a surviving shape
does not imply the existence of a cover.

## 15. Limitation of fixed three-coordinate tests for larger tails

The [S6f boundary](research/rstar7_n13/LIMIT.md) now gives a single
prefix at $p=7,r=4$ from dimension 13 onward defeating every fixed
uncapped test defined there, also with different tail orders and real
thresholds on each fibre. It leaves tests chosen after observing tail
locations open. The earlier S6c result below concerns every residual set.

[S6c](STATUS.md#s6c) gives a rigorous obstruction to bounding the uncapped
matching-box cost uniformly over all tail placements for $n\ge23$, in
increasing tail order with tests chosen before seeing the placement.
Its backwards inequalities lower bound the average cost of every fixed
schedule. Using the statewise minima to certify noncoverage would repeat
the error in Section 1. The limitation does not address tests chosen in
response to a placement. Replacing the box count by a capped cost inside
the existing convex comparison also needs a new justification.

## 16. Projected integer budgets alone

The three-slice reformulation is exact when it keeps the boxes and
their placements. The [projected budget examples](artifacts/slice_n12/BUDGET.md)
give a feasible integer allocation for a particular per-slice scalar
test even at dimension 11, where no cover exists. From dimension 20
an allocation passes all the uncapped, increasing-order per-slice
scalar tests of the specified type for arbitrary fixed thresholds.
The S6d proof retains line intersections, common pattern choices and
the final integer allocation. Discarding the positions loses essential
information.

The dimension-12 shape restriction and its 345 residual classes
cannot be imposed at dimension 13 without a fresh proof. Earlier
open-status text in the dimension-11 and dimension-12 proof files
is superseded by [S6d](STATUS.md#s6d).

Adding a separately bounded thirteenth stage to the unchanged S6d
inequalities loses all 994 certified margins. See the
[exact comparison](artifacts/slice_n12/BUDGET.md#4-a-separate-issue-at-dimension-13)
for the hypotheses. The result does not exclude new weights or a
different joint analysis.

## 17. Limits of the earlier pairwise relaxation and review corrections

The [old relaxation note](research/overlap_02815/OLD_LIMIT.md) constructs feasible aggregate variables for the specified inequalities at fixed admissible parameters with c at least 0.275. The [review follow-up](research/overlap_02815_followup/REVIEW.md) confirms that the subdivision is in t = Bc. The argument concerns those inequalities alone. It supplies no actual graph or covering. The earlier 0.272 proof remains separate. Its [review corrections](research/pair_0272_followup/REVIEW.md) distinguish errors in the independent reconstruction and counters from the manuscript itself. For the earlier rough-covering audit, use the [corrected findings](research/referee_audit/ERRATA_AND_REVISED_FINDINGS.md) in place of the withdrawn history-wise estimate.

## 18. Corrections for the transversal counting project

- Use the [revised overlap proof](research/overlap_02815_followup/revision/PROOF.md). Truncate each variable first. The weight is convex on $[0,p]$ and constant beyond $p$. Degenerate directions need no interpolation. The joint insertion probability cannot generally be replaced by the product of its marginals, as the [examples](research/overlap_02815_followup/revision/SLACK.md) show.
- Withdraw the comparison in §4 of the [original literature assessment](research/overlap_02815_referee/LITERATURE_AND_PUBLICATION.md) between a bound on total probability and a per-part base. [The corrected comparison](research/literature_counts/BASELINES.md) takes the $n$-th root and distinguishes equal densities from upper budgets.
- The triangle proposed for sharpness of the deletion estimate misses a second blocker. See [the correction in §3](research/exclusive_stability/PROOF.md). The [new construction](research/exclusive_stability/CONSTRUCTION.md) also supersedes the recursive-star candidate for minimum positive counting. This comparison leaves the zero-count threshold unresolved.
- A [soft-conflict expansion](research/literature_github/SOFT.md) with bounded load per value already has the same second-order coefficient after rescaling. It does not establish the hard-conflict result. The [local degree result](research/literature_github/DIFFUSE.md) uses an external theorem and cannot be asserted for arbitrary pair budgets.

## 19. Scope of the independent transversal stability argument

The [second-draft review corrections](research/strong_blockers_revision2_referee/ADVERSARIAL_REVIEW_INTEGRATION.md) concern intermediate review notes. No theorem was withdrawn. Use the [third-draft explanations](research/strong_blockers_revision3/RESPONSE.md) for the following distinctions.

- Lemma 7 controls the positive part of the deviation from $b_i$. An upper bound on the mean alone cannot control the absolute deviation from $b_i$. In §5.2 fix the candidate exception set before applying the threshold bound. Conditioning on the set selected by the process invalidates the independence argument.
- The last deletion in §7.2 needs the two earlier deletions to ensure $q_{ji}(x)\ge R$ on every surviving arrow. In §7.3 the estimate for $(g_i-a_i)_+$ alone does not bound $(a_i-g_i)_+$. Use the special-label upper bound and the logarithmic gain estimate for the reverse direction.
- The single-sequence recovery estimate gives a lower bound for that sequence only. The comparison after deleting conflicts in §8 needs the same recovery bound on intermediate systems. The transition of the balanced family does not establish an unrestricted transition, and omitting $o(n)$ parts does not guarantee a full transversal.

## 20. Third-draft review of independent transversal counts

The [reviewer's errata](research/strong_blockers_revision3_referee/ERRATA.md) correct the balanced normalization and the summation of reverse-exposure events. The [follow-up](research/strong_blockers_revision3_followup/FOLLOWUP.md) identifies two additional limits of the archived review programs.

- All 400 original recovery examples had empty forbidden relations. The follow-up includes 5,312 systems with conflicts and checks 67,756 recovery comparisons across all 5,313 systems.
- The original final distance compared the output matrix with itself. The follow-up freezes each input before balancing and verifies positive entrywise distances for all 424 matrices.

Only the affected finite checks lose evidentiary weight. No theorem was withdrawn. The [fourth draft](research/strong_blockers_revision4/RESPONSE.md) also clarifies the use of Lemma 6 and (7.4). For recovery above $1/4$ distinguish the manuscript's self-contained range from the [separate recovery input](STATUS.md#transversal-counts).

## 21. 三值 degree 向量枚举错误

The 2026-12-26 weighted-prefix finite claims for $p=11,r=5$ (and the
$r=6,n=5$ check) are withdrawn. In the retained grid
$G=[6]\times[8]\times[12]$, the $xy$ and $xz$ lists determine degree
vectors $(r_i)$ and $(s_i)$ for all six $x$-values, each summing to five.
The scripts instead enumerated
`product(range(r+1), repeat=3)` and asserted 21 compositions; for the
$r=6$ check they likewise used only three entries although $q_x=5$.
Distributions spread over four, five or six $x$-values were omitted. The
resulting 441 or 784 degree-pair sweeps, the claimed six exceptions at
$n=33$, the unconditional $n\le32$ and $n\le33$ exclusions, and the claimed
$r_{11}^*(5)\in\{7,8\}$ are therefore invalid as complete arguments.

A direct six-tuple audit finds 30,750 negative degree pairs already at
$n=33$ (not 6), and 59,832 at $n=34$ KSTAR (not 60). The nonuniform tables
in `research/rstar11_n33/` and the exactifications in `.work/r3_prefix34/`
verify only restricted three-label shape classes; they are not
unconditional obstructions.

**Partial restoration after the corrected sweep.** A full recomputation
with correct six-entry $x$-degrees in `research/rstar11_six_tuple/` shows
that all $252^2=63{,}504$ degree pairs are positive at $n=32$ (minimum
gap/D $=0.434335684857\ldots$), and all $210^2=44{,}100$ five-entry pairs
are positive for $r=6,n=5$ (minimum gap $11789/77$). Thus the
unconditional $n\le32$ obstruction and $r_{11}^*(5)\in\{7,8\}$ are
reinstated with the corrected checkers. The $n\le33$ exclusion and the
six-exception claim remain withdrawn. The finite scalar result $n\le27$
conditional on SCAL, the explicit $r=8,n=4$ cover and
$r^*_\infty(11)\le8$ are unaffected. The old scripts and proofs are
retained as historical drafts with `ERRATA.md` notices in
`research/rstar11_analytic/` and `research/rstar11_n33/`.

**Further update (same date):** the corrected six-tuple sweep combined
with the new $\kappa=2$ shared-centre joint inequality and exact rational
weight certificates now excludes $n=33$ again by a valid, different
argument. The authoritative package is `research/rstar11_n33_joint/`; it
verifies all 63,504 degree pairs (32,754 by positive separate gap; the
remaining 30,750 via 5,721 $Y/Z$ shape classes with exact robust joint
gaps at least $7.76800366566727/D>0$). Hence no 5-admissible cover exists
for $p_1=11$ and $n\le33$, and $r_{11}^*(n)\ge6$ for $n\le33$. The old
six-exception and restricted three-label certificate claims remain
withdrawn as full proofs; the conclusion is established only by the new
joint certificates.

The same method has now been extended to $n=34$: KSTAR gives
$F(2)/D=1.130164751287094\ldots>1$; the 59,832 negative six-tuple degree
pairs (255 orbits) reduce to 34,085 $Y/Z$ shape classes, all with exact
integer robust joint certificates (minimum gap/$D=0.08898893030073493\ldots>0$).
Thus no 5-admissible cover exists for $p_1=11$ and $n\le34$. The
authoritative package is `research/rstar11_n34_joint/`.

## 22. Session 2026-12-28: scratch scope corrections

These corrections concern working arguments explored during the 2026-12-28
session. None was previously an accepted tracked claim.

- **Trivial general-cover hypothesis.** The assertion that
  $Q_{12}=\prod_{i=1}^{12}[p_i-4]$ has no general 4-admissible cover when
  singleton directions are allowed is false: $q_1=3\le4$, so the three
  boxes of direction $\{1\}$ with $x_1=0,1,2$ cover $Q_{12}$. Conditional
  consequences such as "if no general cover exists, then at least 13
  high-arity directions through coordinate 13 and some hole of multiplicity
  at least 49" are therefore vacuous and must not be cited as necessary
  conditions. The nonvacuous replacement defines $H_0$ as the holes not
  covered by the avoiding family or by projections of pair boxes; then
  $H_0\ne\varnothing$ gives the high-arity conclusions. See
  `research/p7_recent_structural/REPORT.md`.
- **Incomplete prefix-empty term in a private-charge bound.** The scratch
  bound $L_{\mathrm{tot}}\le4\Pi S(w)$ from the 49-slice averaging attempt
  omitted private directions whose prefix is empty. The valid replacement is
  \[
  L_{\mathrm{tot}}\le4\Pi S(w)+4W(\Pi-1)\le4\Pi(S(w)+W).
  \]
  An explicit admissible private family gives ratio $1.4071>1$ to the old
  bound. The negative conclusion that the 994 old tables fail the
  sufficient averaged certificate remains true with the larger bound, but
  the old sufficient condition must not be reused in its uncorrected form.
  The definitions of \(L_{\mathrm{tot}},S(w),\Pi,W\) are in
  `research/p7_recent_structural/evidence/p7_obstruction_slice_REPORT.md`
  §5A.
- **Training-pool zero holes are not coverage.** An earlier log for a
  $P(12,4)$ optimizer reported 0 holes on a 100,000-point training pool
  because of a bug that cleared selected boxes after fitting the pool;
  that artifact is discarded. Corrected saved candidates that genuinely
  reached 0 on finite training pools still had about $9\%$ holes on fresh
  points; other candidates had training holes as well. All saved/screened
  round-4 $P(12,4)$ candidates were separately disproved by an exact SAT
  hole oracle. Search-pool zero is not evidence of a cover.

## 23. Session later on 2026-12-28: P(12,4) closure and structural corrections

- **Completed P(12,4) exclusion supersedes the historical withdrawal.**
  The earlier withdrawal in `.work/p12_struct/REPORT.md` correctly described
  that report's omitted h=2/3 classes. A new, separate robust-only certificate
  now closes all 458 four-edge classes and excludes P(12,4). The old
  incomplete verifier is still not a proof and must never be cited as a
  repaired version. Cite
  [STATUS S12](STATUS.md#s12) and
  [`research/rstar7_p12_exclusion/`](research/rstar7_p12_exclusion/REPORT.md).
  The exclusion is conditional on the accepted S6b/S6d theorems and
  saturation, and does **not** prove \(r^*_\infty(7)=5\).
- **Only 439 tables are robust.** The exploratory `accepts/` directory
  contains 442 tables. Three targeted f=1 tables
  (`accept_1111222204142434_105_t13.txt`,
  `accept_1111222204142434_105_t26.txt`,
  `accept_1111222204142444_040_t33.txt`) have negative all-\(q\) robust
  margins and are not part of the final proof. The archived proof uses the 439
  robust tables in `research/rstar7_p12_exclusion/data/robust_accepts/`
  (the working `accepts_no_targeted` set; 343 f=1, 79 f=2, 17 f=4), together
  with the robust base records. The 439-set is not inclusion-minimal; a
  greedy subset of 420 still closes all roots.
- **Incomplete hole transport and pointwise coverage counts.** An earlier
  partial-canonicalization fallback mapped an unused hole label to itself even
  when that label could be occupied by the image of a fixed point. The valid
  construction enumerates all block-preserving extensions; the old 101, 111,
  113, and 112 “newly covered” depth-4 table counts were diagnostics, not pair
  coverage. Under the complete adaptive recursion those four depth-4 tables
  close zero pairs. The final robust tables are insensitive to this transport
  issue. The corrected complete-transport baseline is 2,676 missing pairs
  (h=2: 1,990; h=3: 686), which differs in one pair from the earlier cleanup
  split but gives the same total.
- **Not every all-\(n\) structural equality is valid for arbitrary covers.**
  “Overloaded slice count equals high-arity hit count” holds only in a
  compressed normal form; for an arbitrary minimal cover only
  \[
  \#\{\text{high-arity hits}\}\ge\#\{\text{overloaded slices}\}
  \]
  is asserted. The residual-slack and support-propagation lower bounds use
  only this implication. The polynomial 2-orientation and univariate Hall
  load theorems are new necessary conditions, but no general exclusion or
  determination of \(r^*_\infty(7)\) follows; at \(n=13,14\) the former is
  implied by numerical first-moment capacity bounds.
- **Joint local conditions do not imply a cover.** A verified 292-box family
  satisfies all-used, containment avoidance, capacity \(>1\), residual-slack,
  the univariate Hall negation, and the 2-orientation condition, but is not a
  cover and fails the roof conclusion. Do not present this collection of
  necessary conditions as an all-\(n\) obstruction.
- **Goal scope.** The P(12,4) finite target is now closed and frozen.
  Remaining priorities are general \(Q_n\), \(n\ge13\), the general-\(Q_{13}\)
  structural bridge, other four-coordinate slab targets, and a genuinely new
  all-\(n\) obstruction.

## 24. Session 2026-12-29: S12 allocation repair, hole-bound scope, and prefix tests

- **Original P12 any-allocation closure is insufficient.** The final
  verifier in `research/rstar7_p12_exclusion/` closed a depth-four branch when
  any one first-stage \(x4\)-allocation had a robust table. The S6d reduction
  requires all fifteen. Under strict all-fifteen semantics the original
  1,550-record table set leaves 106 \((E,q)\) branches open (109 robust-only);
  the old first-stage bound has no closing weight at the remaining allocation
  \((1,3,0)\) and \(q=(0,4,8)\). The exclusion is repaired in
  [research/rstar7_p12_exclusion_repair/](research/rstar7_p12_exclusion_repair/REPORT.md)
  by a valid \(y4/z4\)-count averaged first-stage inequality and 20 q-robust
  integer tables covering all 103,950 count pairs; the strict all-fifteen,
  all-458-root census has zero missing. Cite the repair package and
  [STATUS S12](STATUS.md#s12), not the old verifier. The old package remains
  the source of the historical tables and its report carries a superseding
  note.
- **Isolated-hole lower bound is singleton-free only.** The bound
  \(|H|\ge485{,}406{,}225\) for \(Q_{12}\) applies to singleton-free
  4-admissible families (or \(B_{12}\) after singleton deletion/free-box
  normalization). The literal statement for arbitrary families allowing
  singleton directions is false: with \(q_1=3\), the three boxes of direction
  \(\{1\}\) with \(x_1=0,1,2\) cover \(Q_{12}\) and have no holes. The bound
  is conditional on accepted S6b/S6a and the repaired P12 S6d census; its
  point-hole weight class has absolute cap
  \((D-H)|G|=4{,}627{,}561{,}309{,}875< h^*\), so it does not reach the
  compressed reload threshold. See [STATUS S14](STATUS.md#s14) and
  [research/p7_structural_round3/](research/p7_structural_round3/REPORT.md).
- **Full-R6 toy is not an actual-\(q\) counterexample.** The toy on
  \(Q_5=(5^5)\) satisfies full R6, label rigidity, TLD, support closure and
  TI but fails M1; it shows that abstract roof conditions alone are
  insufficient. It is not a counterexample on actual \(Q_{12}\), and actual
  \(h=2\) is excluded by the hole lower bound above.
- **Four-coordinate prefix comparisons require normalization.** In the
  exploratory prefix work, \(\operatorname{gap}/M\) grows linearly with the
  artificial scale \(c\) and is not the normalized quantity; only
  \(\operatorname{gap}/(cM)\) is comparable to \(h^*\). The unfilled ideal
  \(3.65h^*\) is not a certificate; after filling the required directions the
  searched cases gave at best about \(0.6839h^*\) and remained below \(h^*\).
  All-shape optimality is `[open]`; no threshold-crossing certificate is
  claimed.

## 25. Session 2026-12-30: full-capacity fills, slice tests, and selection rules

- **The all-220 codimension-three fill claim is invalid.** It treated the
  \(yz,xyz\) fillings \(E,Q\) as choices that could be optimized even when a
  direction already has four boxes. Filling is additive only; a full
  direction cannot be extended by a fifth box or have a pattern replaced.
  For \(T=\{1,2,3\}\), saturation fixes the four \(xyz\) patterns away from
  the slab pattern, so the claimed "put the slab pattern in \(Q\)" step is
  impossible. The withdrawn claims are the all-220 exclusion,
  \(|C(H)|\le2\), and 58/66 codimension-two closures. The valid result is
  **149/220** excluded and 71 remaining; see [STATUS S15](STATUS.md#s15)
  and [research/p7_allslab_threshold](research/p7_allslab_threshold/README.md).
- **Bare coordinate-1 slice maxima are insufficient.** The condition
  "some slice has \(M_v=\max_T(a_T+b_{v,T})\le5\)" (or \(\le4\)) does not
  by itself contradict the \(p=11\) full-box no-5/no-4 theorems, because
  lifting to a full box adds four singleton boxes per tail coordinate. The
  corrected criteria require conditions on singleton tail directions; they
  are logically equivalent to the open nonexistence statement. Exact
  analogous systems, including the verified \(p=5,r=3,n=8\) cover, show the
  bare slice condition is not a consequence of the available structure.
- **Canonical M1 selection rules fail on a full-R6 toy.** On the
  \(Q_5=(5^5)\), \(c=2\) toy, \(S=G^{\mathrm{hi}}\) covers \(H\) but no
  subset among all \(2^{18}\) high-box subsets satisfies
  \(|\mathcal E_T(S)|\ge|S_T|\) for every selected direction. This does not
  refute an actual-\(q\) theorem; it rules out proving one from the
  qualitative roof axioms alone.
- **The S14 hole lower bound is not an actual roof obstruction.** A
  full-R6 toy with actual prefix \(q_1,q_2,q_3=(3,7,9)\), but
  \(q_4=q_5=5\) instead of \(13,15\), has \(c=2\) and, after adding free
  coordinates, \(h\ge H_0\). It is not an actual-\(Q_{12}\) counterexample,
  but shows that any proof of \(C(H)=\varnothing\) must use the true tail
  arithmetic.

## 26. Limit of the three-coordinate test at p=11, r=6

The [dimension-10 proof](research/rstar11_r6_boundary/PROOF.md) cannot
be extended uniformly by varying only weights, tail order or fixed real
thresholds. For $n\ge11$ a [specific prefix](research/rstar11_r6_boundary/LIMIT.md)
forces even the single joint maximum in equation (1) there above 1.
The obstruction concerns that particular comparison with separate line
charges. It does not supply an eleven-dimensional cover or rule out
stronger tests using where the tail boxes occur.
