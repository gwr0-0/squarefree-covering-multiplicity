# Open problems

## 1. Main target: decide $r^*_\infty(7)$

It is proved that

$$
4\le r^*_\infty(7)\le5.
$$

By lifting and [S6d](STATUS.md#s6d),

$$
r^*_\infty(7)=4
\iff
\text{some 4-admissible squarefree cover exists at some }n\ge13.
$$

The largest resolved finite value is $r^*_7(12)=5$. The [slice proof](artifacts/slice_n12/PROOF.md) excludes all 345 classes left by the [joint prefix reduction](artifacts/joint_prefix/PROOF.md) at dimension 12. The finite target $P(12,4)$ is excluded (see [S12](STATUS.md#s12)). The original robust-only census in [research/rstar7_p12_exclusion](research/rstar7_p12_exclusion/REPORT.md) was found on 2026-12-29 to use an insufficient any-allocation closure at depth four; the strict all-fifteen proof, using a refined S6d first-stage inequality and 20 q-robust integer tables, is archived in [research/rstar7_p12_exclusion_repair](research/rstar7_p12_exclusion_repair/REPORT.md). The conditional [S15](STATUS.md#s15) all-slab extension now excludes every four-coordinate slab target at dimension 12, plus 149 of the 220 three-coordinate targets. This closes the finite route to a 4-cover through a codimension-four slab, conditional on the accepted S6b/S6d, the repaired census and its refined stage-4 transfer.

### Routes

- **General $Q_{13}$ bridge.** P(12,4) is excluded; the remaining finite-cover question is a general 4-admissible cover of $Q_n$ for some $n\ge13$, not the first-coordinate slab target. Use the [roof theorem](STATUS.md#s11), [S13 structural bounds](STATUS.md#s13), compressed saturation and exact finite tests to determine whether a general minimal cover forces a classifiable hole set or a known-excluded target. No such bridge is proved.
- **Four-coordinate slab targets are closed (S15).** The conditional all-slab extension excludes all 495 $P_S(12,4)$ targets, so no further $n=12$ four-coordinate slab construction is open. The remaining dimension-12 slab questions have codimension at most three and concern the possible common-coordinate set $C(H)$ of roof holes; they are not direct 49-box lifts. If $|C(H)|=3$, only the 71 remaining triples are possible.
- **Lower-codimension roof slabs.** [S15](STATUS.md#s15) leaves 71 triples for $|C(H)|=3$ and all codimension-one/two cases open. Any future exact-sum or new-weight test must respect fixed full-capacity fills and must not choose or replace $yz,xyz$ lists. See [RETRACTIONS](RETRACTIONS.md) §25 for the withdrawn all-220 fill argument.
- **Use the fourth-coordinate information.** [S6g](STATUS.md#s6g) forces at least 27 of 28 classes across $7,11,13,17,19,77,91$. If either $17$ or $19$ has only three singleton classes, begin with filled $xy,xz$ and free sizes $(14,15)$ or $(13,16)$ at coordinates four and five. For a general exclusion the standard $(13,15)$ case remains essential. Try retaining the actual $x5,y5,z5$ counts jointly with $x4,y4,z4$ on the [last two prefixes](research/rstar7_alphabets/PROOF.md#4-在选择权重前观察第四坐标). The larger-alphabet exclusions cannot be transferred to a smaller grid.
- **Seven effective patterns at dimension 13.** [S6h](STATUS.md#s6h) leaves two of the nine unfilled roots. In `11110026`, begin with the [28 remaining choices](research/rstar7_seven/PROOF.md#3-枚举未满方向和剩余点集), after [the joint test](research/rstar7_seven/PROOF.md#4-联合保留第四第五坐标的分配) excluded `042043046047`. Try retaining $y4,z4$ or $x6$ in addition to $x4,x5$. In `11110222`, at least three $yz$ lines are necessary. The case of three lines must pass every legal fourth-line extension. Excluding both roots would force eight effective patterns.
- **Test dimension 13 from the general side.** [S6f](STATUS.md#s6f) leaves 82 of 326 filled $xy,xz$ shapes. The [last prefix of S6d](research/rstar7_n13/LIMIT.md) defeats every fixed test of the stated kind at $n=13$, even with fibre-specific orders and thresholds. For that prefix I, [S6i](STATUS.md#s6i) now forces at least two $x=2$ entries across $x4,x5,x6$. Try separating the [surviving allocation with both on $x4$](research/rstar7_prefix_i/PROOF.md#4-整数计费和穷尽性) by keeping actual within-block values or the positions of shared lines. An exclusion of this one prefix would still leave other filled shapes to handle.
- **Construct a general cover** at $n\ge13$ using the [slice formulation](artifacts/joint_prefix/PROOF.md#4-the-remaining-covering-problem). Choose shared boxes away from $x$, then cover their complement in each slice using the four private boxes per projected direction split across slices. Verify any candidate by exact enumeration.
- **Keep the shared positions in a slice proof.** [S6e](STATUS.md#s6e) gives integer budgets that pass every per-slice scalar test of the specified kind from dimension 20. A stronger test could measure which private lines can meet the same shared patterns across several early tail stages.
- **Seek an all-dimension obstruction.** [S6c](STATUS.md#s6c) rules out a uniform upper bound using a fixed three-coordinate test of the stated kind for $n\ge23$. Try choosing weights after seeing how boxes are placed, or proving a new comparison for the number of distinct forbidden values. A direct cap inside the existing convex comparison is unjustified.
- **Forgoing subclass only (paused):** later scratch runs excluded root ranks $4,\ldots,15$ at $n=16$ with the four unconditional cuts, leaving only root rank 2 open. This is still only the forgoing subclass and does not address general covers. The search is paused; see [STATUS S9](STATUS.md#s9) and the [recent structural report](research/p7_recent_structural/REPORT.md).
- **All-$n$ LP idea:** the reduced base LP is infeasible for many n=12 roots, but feasible at n=13 for root 7. The conjecture "a minimal counterexample uses all primes; add the allused constraint" is open. Existing cuts do not produce an all-$n$ Farkas obstruction (S10).
- **Recent structural bounds:** see [STATUS S11](STATUS.md#s11) and [research/p7_recent_structural/REPORT.md](research/p7_recent_structural/REPORT.md) for the last-coordinate high-arity and roof theorems, moment reload upper bounds, the all-pairs block-lift obstruction, and the corrected scope limits. The newer [S13](STATUS.md#s13) and [research/p7_structural_round2/REPORT.md](research/p7_structural_round2/REPORT.md) add the univariate Hall theorem, residual-slack/support-propagation bounds, and the polynomial 2-orientation condition. [S14](STATUS.md#s14) and [research/p7_structural_round3/REPORT.md](research/p7_structural_round3/REPORT.md) add a singleton-free $Q_{12}$ hole lower bound of 485,406,225 and a full-R6 toy showing that the abstract roof conditions do not imply M1. [S15](STATUS.md#s15) adds the conditional four- and selected three-coordinate slab exclusions. None decides the bracket.

## 2. First shifted value at $p=11$

The [shifted obstruction](STATUS.md#s7) and [nine-dimensional 7-cover](artifacts/p11r7n9/FINDINGS.md) give

$$
\boxed{5\le r^*_\infty(11)\le7.}
$$

| Dimension | Known values of $r_{11}^*(n)$ | Evidence |
|---|---|---|
| 4 | 8 | [Explicit cover](artifacts/p11r8n4/FINDINGS.md) and the union bound for $r=7$ |
| 5 through 8 | 7 or 8 | Lift the 8-cover and use the [exclusion of 6-covers through dimension 10](research/rstar11_r6_boundary/PROOF.md). |
| 9 and 10 | 7 | The 7-cover lifts from dimension 9. The [weighted lower bounds](research/rstar11_r6_boundary/PROOF.md) allow arbitrary overlaps. |
| 11 through 36 | 6 or 7 on the inherited baseline | The [finite exclusion of 5-covers](research/rstar11_n35_n36/REPORT.md) rechecks eight final rows and inherits the preceding 37,250 classes. |

### Next questions

- **Can six boxes per direction suffice?** Dimension 11 is the first open case. A [specific three-coordinate prefix](research/rstar11_r6_boundary/LIMIT.md) survives the stated comparison for every nonzero nonnegative weight table, tail order and fixed real schedule. A stronger test could retain actual positions in the fourth coordinate or the incidences between lines and centres.
- **Can the archived base be completed?** Keeping the [720 boxes](research/rstar11_r6_base/REPORT.md) fixed requires [at least 15 dimensions](research/rstar11_r6_boundary/PROOF.md#4-指定七维前缀的延拓). The general search at dimensions 11 through 14 must allow different seven-dimensional boxes.
- **When does 7 first suffice?** Determine the first dimension in $\{5,6,7,8,9\}$ admitting a 7-cover. Lifting then determines all four unknown values at dimensions 5 through 8.
- **Can five boxes per direction suffice?** On the inherited baseline the next finite target is 37. The [scalar certificate](research/rstar11/scalar_n27_exact.json) reaches 27. The crossing at 28 is `[numerical]`. For the subsequent joint arguments see the [dimension 33](research/rstar11_n33_joint/REPORT.md) and [dimension 34](research/rstar11_n34_joint/REPORT.md) reports. The [old six-exception argument](RETRACTIONS.md#21-三值-degree-向量枚举错误) remains withdrawn. A 5-cover or a stronger all-dimension obstruction would narrow or decide the limit.

## 3. Higher staircase and the next finite values

The current certified staircase gives $r^*_\infty(p)\ge46$ for all $p\ge167$, using the Lean-verified SCAL theorem (the former conditional-on-SCAL qualification was withdrawn by the 2026-12-29 [evidence-status audit](research/scal_review/EVIDENCE_STATUS_AUDIT.md)). Extending to higher $r$ or studying the asymptotic slope is open. This is a secondary direction, not needed for the central p=7 question.

The explicit finite covers in [S16](STATUS.md#s16) give the first bounded ranges beyond $p=11$:

$$
6\le r^*_\infty(13)\le10,\qquad
7\le r^*_\infty(17)\le13,
$$
with the exact finite values $r_{13}^*(3)=11$ and $r_{17}^*(3)=13$. The lower bounds are the staircase records of S8; the upper bounds are 42-box and 52-box witnesses checked by exact enumeration. Determining either limit, finding a smaller upper bound, or improving the finite $n\ge4$ values is open. The scratch CP-SAT statuses and staircase $H$-grid probes recorded in [research/rstar13_rstar17_finite/REPORT.md](research/rstar13_rstar17_finite/REPORT.md) are search boundaries, not accepted exclusions.

## 4. General versus forgoing covers

The general obstruction reaches dimension 12. The exclusions through 15 and partial results at 16 apply only to forgoing trees. The verified n=8,p=5 3-cover is nonlaminar: it contains crossing compatible boxes, so general covers cannot be assumed to be laminar or forgoing. Any claim that the forgoing-tree MILP excludes "all 4-covers" is invalid.

## 5. Verification/formalization opportunities

- The normalized free-box and full-box SCAL inequalities and the free-box normalization/recovery are machine-checked in Lean 4.37.1 (`research/scal_formal`), including the `scal_of_cover` corollary for arbitrary $B_n(p)$ covers; the consecutive-prime indexing, the definitions of $r_p^*(n)$ and $r^*_\infty(p)$, cover-lifting monotonicity, and limit convergence are formalized in `ScalFormal/Extremal.lean` (see [the extremal notes](research/scal_formal/EXTREMAL_NOTES.md)). The 2026-12-29 [evidence-status audit](research/scal_review/EVIDENCE_STATUS_AUDIT.md) withdraws the former conditional-on-SCAL qualifier for S1, S3, S4, S6, S7 and S8. Remaining formal verification targets include the numerical instantiation from $U_n<1$ to specific bounds (G3/G4), the general comparison/Lorentz–Tchen statement, and the finite DP certificates.
- The finite avoidance-probability calculus for independent transversals—definitions, monotonicity, conditioning, arbitrary atom-splitting (refinement) invariance, union bound, and preservation of the budget on the remaining parts after conditioning—is now machine-checked in [`research/transversal_formal`](research/transversal_formal/README.md). Remaining targets on this line are the recovery ratio and `Lemma half`, the deletion/comparison lemma, balanced label systems, and the asymptotic theorems.
- A standalone exact checker for the analytic-tail certificates (currently internal audit scripts, not a proof assistant).
- A fully independent replay of the solver-assisted forgoing arguments (solver status alone is not a certificate).
- A minimal, version-pinned container for the heavy certificate scripts.

<a id="related"></a>
## 6. Related research

- The [minimum-count and stability theorems](STATUS.md#transversal-counts) settle the earlier question $F_n(1/4)\to(2+\sqrt2)/4$ and identify the near-minimizers. Is the cubic lower bound in Theorem 2 sharp? Can the uniform error be bounded effectively? See [Revision 4, Theorem 2](research/strong_blockers_revision4/output/pdf/transversals.pdf).
- For independent transversals, extend the uniform recovery bound beyond the [reviewed 0.2815 range](research/overlap_02815_followup/revision/PROOF.md) toward $c_*=2e/(1+e)^2$, or find counterexamples. Check the separate [0.2835 draft](research/blocker_tails/APPLICATION.md) for $n\ge23000$. The hypothesis in [§6.1](research/strong_blockers_revision4/transversals.tex) must hold over all admissible systems and all subsets for the §8 comparison to apply.
- Determine the unrestricted minimum rate for $c_*<c<1/2$, including whether the limit exists. Proposition 4 computes the rate only within the balanced family.
- The exact existence threshold for general systems remains [open]. The [tree optimization](research/literature_wide/TREE.md) requires minimality under deletion of a part and exactly $n-1$ disjoint nontrivial complete bipartite components.
- For rough coverings, existence and equality of the centered limits across the three models remain [open]. See the [research handoff](research/INDEX.md).
