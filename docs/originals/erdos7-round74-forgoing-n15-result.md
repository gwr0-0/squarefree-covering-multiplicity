# Forgoing trees excluded through n=15 (computer-assisted)

*2026-12-24. Dirs `.oma/scratch/n7-r1/{n15_forgoing_milp,n15_construct}/`. No commit.
Main general state unchanged: `r*(n)=5` for 5<=n<=10 and `4 <= r*_infty(7) <= 5`.*

## 1. n=15 excluded

P15={7,11,...,61}; base compact model 802,816 rows /2,457,600 cols /6.14M nnz
(491,520 integer x/f cols).  Root ranks scanned; all eventually excluded:

* 14 root ranks (0,1,3..14): base MILP with valid cuts
  reach,boundary,rootf4,second returns HiGHS kInfeasible in exactly1 node,
  ~76-127s each, no incumbent.
* root rank2 (prime13): the four-cut MILP hit the 420s wall without status;
  same base model plus unconditional valid cuts ubound,globals (NOT allused)
  returns kInfeasible in 40.3s, 1 node, 39,628 LP iters.
* Reduced base LP feasible only ranks0,1; others time-limited at240s (not LP
  proofs), so most exclusions are from integrality-aware MILP presolve/root.

Together with n<=14, **no finite 4-admissible forgoing tree uses at most15
split primes** (HiGHS status evidence, not independent certificates).
Unresolved: n>=16 (prime67) and general non-forgoing covers.

## 2. Constructive diagnostics at n=15 (search only)

At root7, reduced LP min sumx=4 exactly: root f=4, remaining depth-1 x sum=3
fractional; least possible depth-2 internal children=17, uniquely at paths
{7,11},{7,13},{7,17}.  Greedy/beam searches still never reach pending0 (best
near-miss pending2 not completable; deep greedy ends pending166).  At root13
minimum depth-2 pending is51, and heuristic runs from optimized prefix still
fail (best pending49).  No construction/tree found.

Details: `.oma/scratch/n7-r1/n15_forgoing_milp/REPORT.md`,
`.oma/scratch/n7-r1/n15_construct/REPORT.md`.
