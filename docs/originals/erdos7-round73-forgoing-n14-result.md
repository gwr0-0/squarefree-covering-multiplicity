# Forgoing trees excluded through n=14 (computer-assisted)

*2026-12-24. Dirs `.oma/scratch/n7-r1/{n13_forgoing_milp,n13_forgoing_construct,n14_forgoing}/`.
No commit. Main p1=7 general state unchanged:
`r*(n)=5` 5<=n<=10 and `4 <= r*_infty(7) <= 5`.*

## 0. Headline

**No finite 4-admissible forgoing tree uses at most 14 distinct split primes
from {7,11,13,...}** (computer-assisted HiGHS statuses; solver-dependent, not
yet independent Farkas certificates).  The unresolved forgoing range is now
n>=15.

## 1. n=13 excluded

* Reduced base LP (basic x,f,w,g; no saturation, no extra cuts) is feasible
  only at root ranks0 (prime7) and1 (prime11); ranks2..12 are LP-infeasible.
* For roots0 and1, base compact MILP (x,f integer, w,g continuous) with valid
  cuts reach,boundary,rootf4,second is kInfeasible:
  - root7 highspy 12.8s/66,844 iters, 1 thread 14.6s;
  - root11 highspy 6.1s/18,007 iters, 1 thread 9.6s.
  Both at 1 node.  An independent scipy/HiGHS1.12 implementation reports
  Infeasible for all13 fixed roots (root7 19.5s, root11 20.9s, others6.5-39.9s);
  even dropping strengthened/card/direction rows leaves root7 infeasible
  (26s; integer x alone15s).
* Root7 LP with cuts is fractional feasible (sumx7); exclusion relies on
  integrality-aware MIP presolve/root cut, not an LP certificate.  Presolve-off
  root7 hit300s; presolve-off root11 infeasible17.4s.  Caveat recorded.

## 2. n=14 excluded

P={7,...,59}.  Reduced base LP excludes root ranks2,5..13; ranks3,4 timed out
at240s in the reduced LP, ranks0,1 LP-feasible.  Adding valid cuts
reach,boundary,rootf4,second to LP makes ranks1,3,4 infeasible (root1 219.7s,
rank3 7.1s, rank4 15.6s); only root rank0 (prime7) is LP-feasible
(sumx7, fractional maxfrac_x0.5).

Exact base compact MILP (x,f integer, w,g continuous; ~1.09M cols,229k integer,
376,834 rows,2.75M nnz; same four valid cuts) is kInfeasible at all four
remaining ranks, each 1 node, no cuts/heuristics/incumbent:
```
root prime  status       2thread   1thread   LP iters
7           kInfeasible  16.5s     19.2s     60,081
11          kInfeasible  15.2s     13.0s     18,750
17          kInfeasible  14.3s     12.5s     27,980
19          kInfeasible  17.9s     15.1s     66,909
```
Validation: same runner returns kOptimal sumx=2,sumf=11 on known feasible
pool [5,7].  No tree found; no leaf decoding.

## 3. Caveats

* Results are HiGHS solver-status proofs (presolve/root LP infeasibility), not
  independently certified Farkas/ILP certificates.  All solved as computer
  evidence; no algebraic all-n theorem.
* n>=15 forgoing trees and general non-forgoing 4-covers remain open.
* The n<=14 exclusion is only for the forgoing-tree subclass, not all covers.

Details: `n13_forgoing_milp/REPORT.md`, `n13_forgoing_construct/REPORT.md`,
`n14_forgoing/REPORT.md` and logs.
