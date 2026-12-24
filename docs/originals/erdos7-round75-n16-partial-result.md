# n=16 forgoing attack partial; no all-n LP obstruction; padding monotonicity

*2026-12-24. Dirs `.oma/scratch/n7-r1/{n16_forgoing,forgoing_alln_theorem}/`.
No commit. Main p1=7 general state unchanged:
`r*(n)=5` 5<=n<=10, `4 <= r*_infty(7) <=5`.*

## 1. n=16: only three root ranks excluded so far [computer-assisted]

n=16 model P={7,...,67}: base compact 1,703,936 rows /5,505,024 cols /
13,631,488 nnz; 1,048,576 integer x/f cols; peak RSS ~6.17GB/proc.
Using the six unconditional valid cuts reach,boundary,rootf4,second,ubound,
globals (x,f integer, w,g continuous,obj sumx):

```
root rank  prime  status        solve time  LP iters  RSS
0          7      kInfeasible   212.8 s     226,213   5.48GB
1          11     kInfeasible    73.5 s      82,947   6.17GB
3          17     kInfeasible   104.1 s      93,969   3.25GB
```

Each 1 B&B node, no incumbent.  Nine other roots (2,4,5,6,7,8,10,11 with
basic cuts;9 with allused+basic) had their root LP still running after
~8-11 min and were manually killed with NO final status; roots12..15 not
attempted.  HiGHS did not honor time_limit during root LP.  No feasible
integer vector/tree found.  Therefore **n=16 remains open**; only roots
0,1,3 excluded.

Validation: same runner gives kOptimal sumx=2,sumf=11 on [5,7], decoder
recovers2 types/11 leaves/3 directions and passes.

Details: `.oma/scratch/n7-r1/n16_forgoing/REPORT.md`.

## 2. All-n LP obstruction does not follow from standard cuts [proved]

For fixed root rank, feasibility of the compact base LP/integer system is
monotone in n: any solution on P pads by zeros to larger P'.  Same for cuts
reach,boundary,rootf4,second,ubound,globals (bounds monotone in n), but NOT
for allused.

At n=13 root7, the **full base LP includes all strengthened/type/dir/card
rows** and has min sumx=7 (2.6s),25 positive x types supported only |S|<=2.
This point satisfies all six cuts (violations0; f[root]=4; sum x[{7},*]=3;
sumf103.5066<=32764; sumx7<=5460; boundary slack>=309).  By padding, full
base LP + these six cuts is feasible for EVERY n>=13.  Therefore no linear/
Farkas potential from the current base + standard cuts can prove an all-n
forgoing-tree exclusion.

Interesting integer obstruction: reduced base LP n13 root7 has min sumx=4,
a fractional depth-1 star (root x=1 f=4; x[7,p]=8/p etc; all |S|>=2 zero).
An internal node at path {7} splitting p>=11 can leave at most p-8< p
internal children, whereas fractional flow uses 8/p per split.  This pinpoints
integrality that standard LP cuts miss.

Conditional reduction (R) [open]: a minimal counterexample n>=16 uses all
primes (allused valid); if full base LP + six cuts + allused were infeasible
at one n0/root, padding plus n<=15 exclusion would rule out all n.  Tests at
n13 root7 were inconclusive: sumx objective 180s kTimeLimit; zero-objective
90s kTimeLimit residual~2.6e-4.  If feasible for all n, a genuine integrality/
CG-rank argument is needed.

Details: `.oma/scratch/n7-r1/forgoing_alln_theorem/REPORT.md`.
