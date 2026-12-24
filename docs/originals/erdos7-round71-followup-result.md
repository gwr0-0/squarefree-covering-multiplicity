# Staircase extended/audited; n=12 forgoing tree must reach |S|=11

*2026-12-24. Dirs `.oma/scratch/n7-r1/{staircase_more,forgoing_cap10}/`. No commit.
Main state unchanged: `r*(n)=5` for 5<=n<=10 and `4 <= r*_infty(7) <=5`.*

## 1. Staircase extended to r*_infty(p)>=46 for p>=167

A sharper analytic tail (`analytic_tail2_upper`) and optimized H schedules give
35 exact conditional all-n certificates.  Independent audit reproduced the DP
for (5,13) and (21,67), checked all17 old sum identities and the brute-force
Poisson-binomial bounds.  One parent mis-statement was corrected: r=9,p0=23
actually has TOTAL=0.935263<1, so >=10 at p>=23.

Verified envelope (every row exact Fraction TOTAL<1):
```
p range          lower
[13,17)            6
[17,19)            7
[19,23)            8
[23,29)           10
[29,31)           11
[31,37)           12
[37,41)           14
[41,43)           15
[43,47)           16
[47,53)           18
[53,59)           19
[59,61)           20
[61,67)           22
[67,71)           23
[71,73)           24
[73,79)           26
[79,83)           27
[83,89)           28
[89,97)           30
[97,101)          31
[101,103)         32
[103,107)         33
[107,109)         34
[109,113)         35
[113,127)         36
[127,131)         38
[131,137)         39
[137,139)         40
[139,149)         41
[149,151)         42
[151,157)         43
[157,163)         44
[163,167)         45
p>=167            46
```
Conditional on accepted scalar comparison, independently spot-audited.
Near misses remain >1: (8,19)1.049,(12,31)1.031,(20,59)1.024,(24,71)1.040,
(19,53)1.082; p=11 not improved (scalar r5 crosses at n28).  r>45/start>167 open.

Details: `.oma/scratch/n7-r1/staircase_more/REPORT.md`, `certificates2.json`.

## 2. n=12 forgoing tree needs an internal path set of size 11 (maximal)

Corrected compact saturation model with validated structural cuts/objectives:
* cap9 is infeasible for root rank4 (prime19) too, with both a fast
  structural run (21s) and a cleaner no-rootf4 run (46s).  Thus cap9 all roots.
* cap10 is infeasible for all roots1-4 (primes11,13,17,19): roots1,2,4 basic
  cuts objective0 in ~760-796s; root3 with valid E1-E4/rootf4/depthcut and
  obj=sumx in50.8s.  Logs show kInfeasible, 1 node.
* root ranks0,5..11 already infeasible; so any finite n=12 forgoing tree must
  have internal node path set size exactly11 (the max possible): a branch
  splits all other 11 primes before splitting the 12th.  Cap11/full MILP
  remains open; no integer tree found.

These are HiGHS solver-status results, computer-assisted and not an
independent certificate.  Invalid cut prototypes from earlier are excluded.

Details: `.oma/scratch/n7-r1/forgoing_cap10/REPORT.md`, logs.
