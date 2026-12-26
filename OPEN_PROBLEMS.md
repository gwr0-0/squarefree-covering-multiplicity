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

The largest resolved finite value is $r^*_7(12)=5$. The [slice proof](artifacts/slice_n12/PROOF.md) excludes all 345 classes left by the [joint prefix reduction](artifacts/joint_prefix/PROOF.md) at dimension 12.

### Routes

- **Test dimension 13.** Recompute the comparison coefficients with $q_{13}=49$ and start with all 326 filled $xy,xz$ shapes. [Adding a separate final charge](artifacts/slice_n12/BUDGET.md#4-a-separate-issue-at-dimension-13) exhausts every old margin. Try retaining the allocations on both $x4$ and $x5$ and the common $y,z$ patterns seen in each slice, or keep the entire fourth coordinate explicit.
- **Construct a general cover** at $n\ge13$ using the [slice formulation](artifacts/joint_prefix/PROOF.md#4-the-remaining-covering-problem). Choose shared boxes away from $x$, then cover their complement in each slice using the four private boxes per projected direction split across slices. Verify any candidate by exact enumeration.
- **Keep the shared positions in a slice proof.** [S6e](STATUS.md#s6e) gives integer budgets that pass every per-slice scalar test of the specified kind from dimension 20. A stronger test could measure which private lines can meet the same shared patterns across several early tail stages.
- **Seek an all-dimension obstruction.** [S6c](STATUS.md#s6c) rules out a uniform upper bound using a fixed three-coordinate test of the stated kind for $n\ge23$. Try choosing weights after seeing how boxes are placed, or proving a new comparison for the number of distinct forbidden values. A direct cap inside the existing convex comparison is unjustified.
- **Forgoing subclass only:** extend the MILP exclusions past n=15. The n=16 model is large (about 1.7M rows, 5.5M columns, 14.7M nonzeros in the compact base model; peak memory historically above 6 GB). At n=16, only roots 0,1,3 had reported infeasibility; the remaining roots are unfinished. Even a complete n=16 exclusion would still leave $n\ge17$ and all general covers open.
- **All-$n$ LP idea:** the reduced base LP is infeasible for many n=12 roots, but feasible at n=13 for root 7. The conjecture "a minimal counterexample uses all primes; add the allused constraint" is open. Existing cuts do not produce an all-$n$ Farkas obstruction (S10).

## 2. First shifted value: $r^*_\infty(11)$

Known:

$$
5\le r^*_\infty(11)\le10.
$$

The lower bound is the repaired shifted obstruction. The upper bound is slicing the explicit $p=7$ cover and allowing doubled multiplicity. No explicit 5-admissible cover at $p_1=11$ is known. The r=5 scalar certificate excludes only $n\le27$; the adaptive infimum crosses 1 at $n=28$ numerically, so this scalar method is not expected to prove an all-$n$ lower bound of 6.

Targets:

- find an explicit 5- or 6-admissible cover at primes starting 11;
- improve the slicing upper bound below 10;
- determine whether $r^*_\infty(11)=5$;
- prove a new lower bound beyond 5.

## 3. Higher staircase

The current certified staircase gives $r^*_\infty(p)\ge46$ for all $p\ge167$, conditional on SCAL. Extending to higher $r$ or studying the asymptotic slope is open. This is a secondary direction, not needed for the central p=7 question, and offers no direct route to the official problem.

## 4. General versus forgoing covers

The general obstruction reaches dimension 12. The exclusions through 15 and partial results at 16 apply only to forgoing trees. The verified n=8,p=5 3-cover is nonlaminar: it contains crossing compatible boxes, so general covers cannot be assumed to be laminar or forgoing. Any claim that the forgoing-tree MILP excludes "all 4-covers" is invalid.

## 5. Official Erdős–Selfridge / Erdős #7

The official problem allows distinct odd moduli with prime powers and includes additional reduction/bookkeeping beyond this squarefree repeated-modulus model. Nothing here solves it. If this topic is revisited, the distinction must be stated in every summary.

## 6. Verification/formalization opportunities

- A standalone exact checker for the analytic-tail certificates (currently internal audit scripts, not a proof assistant).
- Formal verification of the free-box normalization and finite DP in Lean or another proof assistant.
- A fully independent replay of the solver-assisted forgoing arguments (solver status alone is not a certificate).
- A minimal, version-pinned container for the heavy certificate scripts.

<a id="related"></a>
## 7. Related research

- The [minimum-count and stability theorems](STATUS.md#transversal-counts) settle the earlier question $F_n(1/4)\to(2+\sqrt2)/4$ and identify the near-minimizers. Is the cubic lower bound in Theorem 2 sharp? Can the uniform error be bounded effectively? See [Revision 4, Theorem 2](research/strong_blockers_revision4/output/pdf/transversals.pdf).
- For independent transversals, extend the uniform recovery bound beyond the [reviewed 0.2815 range](research/overlap_02815_followup/revision/PROOF.md) toward $c_*=2e/(1+e)^2$, or find counterexamples. Check the separate [0.2835 draft](research/blocker_tails/APPLICATION.md) for $n\ge23000$. The hypothesis in [§6.1](research/strong_blockers_revision4/transversals.tex) must hold over all admissible systems and all subsets for the §8 comparison to apply.
- Determine the unrestricted minimum rate for $c_*<c<1/2$, including whether the limit exists. Proposition 4 computes the rate only within the balanced family.
- The exact existence threshold for general systems remains [open]. The [tree optimization](research/literature_wide/TREE.md) requires minimality under deletion of a part and exactly $n-1$ disjoint nontrivial complete bipartite components.
- For rough coverings, existence and equality of the centered limits across the three models remain [open]. See the [research handoff](research/INDEX.md).
