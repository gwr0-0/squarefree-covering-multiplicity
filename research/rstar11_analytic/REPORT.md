# Route analytic: final report (p=11 lower bounds)

Date 2026-12-26.  Only `research/rstar11_analytic/` was written.  No tracked
file was modified; no commit.  Labels as in PROOF.md.

## Results

### 1. [proved] no 5-admissible cover for n <= 32 at p_1=11

The weighted three-coordinate prefix inequality of
`artifacts/weighted_prefix/PROOF.md` generalises from (p=7,r=4) to
(p=11,r=5): retain the prefix G=[6]x[8]x[12]; at every fibre the same
conditional-atom convex comparison gives

  (D-H)W <= A P + (A+B)(L+M) + B E + 4 C M .        (1)

With a fixed tail schedule k_4,...,k_32 (the scalar-optimal kink schedule)
one has exact integers D,H,A,B,C.  For w=1_R the degree-pair parameters
(r_i),(s_i) (both compositions of 5 into 3 parts) and e in [e_0,130] give
all gaps positive.  Minimum gap:
3055588783933747154362925329025153055744680376 = 0.434335684857... * D.
An n=32 cover would lift to n=32 from n<32, so all n<=32 are excluded.
This is **unconditional** (no SCAL): it uses only the finite convex
comparison already proved in S6a Section 2.
Previous recorded threshold: n<=27 from SCAL.  New: n<=32.

### 2. [proved] no 6-admissible cover at p_1=11, n=5; r_11(5) >= 7

Same inequality with r=6, prefix (5,7,11), tail (13,17), k=(1,1):
D=77, H=0, A=12, B=102, C=0.  All 784 degree pairs and all e have a
positive gap (minimum 11789).  Hence no 6-cover at n=5, so r_11(5)>=7.
(Old record: only r_11(4)=8 and r*_infty(11)>=5.)

### 3. [verified boundary] the uniform weighted-prefix test stops at n=33

At n=33 the same format has exactly six negative degree pairs, all common
permutations of ((0,0,5),(0,5,0)): all xy boxes on one x-value and all xz
boxes on another.  Minimum gap/D = -4.455656938... .  A non-uniform
weight LP on a (non-filled) representative did not produce a positive gap
(max gap -11.1); not conclusive for all shapes.  n=33 remains open.

For r=7, n=5 all four feasible two-stage schedules fail this uniform test
(minimum gap/D in [-41.5,-23.9]); r=7 at n=5 remains open.

### 4. [proved] fixed-test LIMIT-type barrier for n>=90

Generalising `artifacts/joint_prefix/LIMIT.md` to p=11,r=5, prefix
G=[6]x[8]x[12] (N_i = coefficients of (5+x)(7+x)(11+x) = 385,167,23,1;
Z_{s,i}=5(2^{s+i}-1)), the exact backward value recurrence gives
V_4(0)=1.0004993634587067... > 1 at n=90 and 0.998789... < 1 at n=89.
Hence for every n>=90 no fixed weights plus per-prefix-point schedules can
certify noncoverage by the uncapped comparison cost.  This is a limitation
of the fixed three-coordinate test class, not a cover.

## Interpretation

The new proved facts are finite: r_11(n) >= 6 for n<=32 and r_11(5)>=7.
They do NOT prove r*_infty(11)>=6.  The infinite bracket remains [5,8].
The natural next step is to handle the six n=33 exceptional degree pairs
with non-uniform/joint weights, then test the LIMIT boundary's exact
extent for the newly interesting n=33..89 range.

## Files (all under .work/route_analytic/)

- `PROOF.md` -- full derivation and constants (read this first).
- `check_n32.py` -- exact integer check of Theorem A1.
- `check_r6_n5.py` -- exact integer check of Theorem A2.
- `check_boundary_n33.py` -- exact n=33 boundary; 6 negative pairs.
- `check_limit90.py` -- exact Fraction DP for the n=90 barrier.
- `coefficients_gen.py` -- (H,A,B,C) recurrence helper used by scripts.
- `uniform_check_both.py`, `uniform_weight_r5.py`, `extend_n.py`,
  `search_k.py`, `gap_opt.py`, `alt_prefix.py`, `explore_scalar28.py`,
  `test_small_n5.py`, `lp_bad_n33.py` -- exploration / validation only.

Reproduce from the repo root:
`python3 .work/route_analytic/check_n32.py`
`python3 .work/route_analytic/check_r6_n5.py`
`python3 .work/route_analytic/check_boundary_n33.py`
`python3 .work/route_analytic/check_limit90.py`
