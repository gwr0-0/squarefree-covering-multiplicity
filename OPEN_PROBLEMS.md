# Open problems

## 1. Main target: decide \(r^*_\infty(7)\)

It is proved that

\[
4\le r^*_\infty(7)\le5.
\]

By definition,

\[
r^*_\infty(7)=4
\iff
\text{some 4-admissible squarefree cover exists at some }n\ge11.
\]

The largest resolved finite value is \(r^*(10)=5\). A 4-admissible cover at any \(n\le10\) is impossible by the exact certificate S6.

### Routes

- **Find an explicit cover:** search general overlapping families at \(n\ge11\). Exact enumeration is required. Note that a cover at \(n=11,12,13,14,15\) cannot be a finite forgoing tree, since that subclass is excluded there by solver evidence. This makes a non-forgoing construction especially interesting.
- **Prove nonexistence:** the scalar distortion method is numerically blocked from \(n=11\) onward. A new structural, integrality or higher-order inequality is needed that applies to arbitrary overlapping covers.
- **Forgoing subclass only:** extend the MILP exclusions past n=15. The n=16 model is large (about 1.7M rows, 5.5M columns, 14.7M nonzeros in the compact base model; peak memory historically above 6 GB). At n=16, only roots 0,1,3 had reported infeasibility; the remaining roots are unfinished. Even a complete n=16 exclusion would still leave \(n\ge17\) and all general covers open.
- **All-\(n\) LP idea:** the reduced base LP is infeasible for many n=12 roots, but feasible at n=13 for root 7. The conjecture "a minimal counterexample uses all primes; add the allused constraint" is open. Existing cuts do not produce an all-\(n\) Farkas obstruction (S10).

## 2. First shifted value: \(r^*_\infty(11)\)

Known:

\[
5\le r^*_\infty(11)\le10.
\]

The lower bound is the repaired shifted obstruction. The upper bound is slicing the explicit \(p=7\) cover and allowing doubled multiplicity. No explicit 5-admissible cover at \(p_1=11\) is known. The r=5 scalar certificate excludes only \(n\le27\); the adaptive infimum crosses 1 at \(n=28\) numerically, so this scalar method is not expected to prove an all-\(n\) lower bound of 6.

Targets:

- find an explicit 5- or 6-admissible cover at primes starting 11;
- improve the slicing upper bound below 10;
- determine whether \(r^*_\infty(11)=5\);
- prove a new lower bound beyond 5.

## 3. Higher staircase

The current certified staircase gives \(r^*_\infty(p)\ge46\) for all \(p\ge167\), conditional on SCAL. Extending to higher \(r\) or studying the asymptotic slope is open. This is a secondary direction, not needed for the central p=7 question, and offers no direct route to the official problem.

## 4. General versus forgoing covers

Most finite exclusions above concern forgoing trees. The verified n=8,p=5 3-cover is nonlaminar: it contains crossing compatible boxes, so general covers cannot be assumed to be laminar or forgoing. Any claim that the forgoing-tree MILP excludes "all 4-covers" is invalid.

## 5. Official Erdős–Selfridge / Erdős #7

The official problem allows distinct odd moduli with prime powers and includes additional reduction/bookkeeping beyond this squarefree repeated-modulus model. Nothing here solves it. If this topic is revisited, the distinction must be stated in every summary.

## 6. Verification/formalization opportunities

- A standalone exact checker for the analytic-tail certificates (currently internal audit scripts, not a proof assistant).
- Formal verification of the free-box normalization and finite DP in Lean or another proof assistant.
- A fully independent replay of the solver-assisted forgoing arguments (solver status alone is not a certificate).
- A minimal, version-pinned container for the heavy certificate scripts.
