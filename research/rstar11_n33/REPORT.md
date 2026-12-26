# Route 1 result: n=33 is excluded (unconditional)

Date 2026-12-26.  All new files are in `research/rstar11_n33/`; no tracked
file was modified, added, or committed.

## Result

`[proved]` No 5-admissible squarefree box cover of B_33 exists at
p_1=11.  Therefore r_11(n) >= 6 for every n <= 33 (lifting from n<33).
This is unconditional: it uses the finite weighted-prefix inequality and
exact arithmetic, without SCAL or any solver in the proof.

The new step is a nonuniform rational weight certificate for the six
exceptional degree pairs left by the n=33 uniform-weight scan.  The same
weight works for all choices of the yz and xyz boxes via a deletion bound.

## Exact evidence

n=33 tail schedule Q=(14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,
84,92,96,98,102,104,108,122,126,132,134,144,146,152),
K=(0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4).

* Uniform-weight scan, w=1_R: 441 degree pairs x all e.  Exactly 435 have
  positive worst-case gap.  The six negative pairs are the common
  permutations of ((0,0,5),(0,5,0)) and have gap/D=-4.455656938343295...
* Canonical exceptional shape (after relabeling): all xy at (x=2,y<5),
  all xz at (x=1,z<5).  The weight table in n33_exception_weight.json
  (integer units 1/8) has
    W_0=3072, M=8, (P_x,P_y,P_z)=(605,384,256),
    (L_x,L_y,L_z)=(32,58,82), E=164.
* Deletion bound: five yz boxes remove at most 5 L_x, five xyz boxes at
  most 5 M, so W >= 3072-5*32-5*8 = 2872 (units 1/8), and all RHS
  statistics decrease.
* Exact robust gap numerator:
    12498188788004541136988139951977110972018822432929
  in units 1/8; robust gap/D =
    7347553667257225830092968813625579642574263629 /
    2547685371714541910116527346484714341230739536
    = 2.884011404560708... > 0.

Hence all six exceptions are impossible, and with the 435 positive pairs
no n=33 cover exists.  Lifting excludes n<=33.

## Files

- PROOF.md: full derivation and the complete 576-entry weight table.
- check_n33_complete.py: complete standard-library exact check.
- exact_weight_check.py: standalone exact stats and robust-gap check.
- n33_exception_weight.json: weight table, SHA-256
  bd7584a443399e2f4386bce7c4072ae2e48e2f358f41e6cf5baa4d9690b57947.
- coefficients_gen.py: copied helper from research/rstar11_analytic.
- check_boundary_n33.py, check_n32.py: copied baseline checkers.
- lp_weight.py: numerical HiGHS LP that proposed the weight (NOT proof).
- schedule_search.py: floating local/annealing search on K; K0 is a
  one-coordinate local optimum and no improvement was found (exploration).

Reproduce from the repository root:
  python3 research/rstar11_n33/check_n33_complete.py

It ends with:
  PASS N=33: uniform gap > 0 on 435 pairs; exact nonuniform robust gap > 0 on all 6 exceptions
  Therefore no 5-admissible cover exists at p1=11 for n=33 (and by lifting for all n<=33).

## Notes / next steps

The earlier lp_bad_n33.py LP charged every plane, every line and every
center E_v, not the maxima P_i,L_i,E; it therefore solved a stronger and
invalid inequality.  The corrected LP here uses one variable per
coordinate maximum and one for E.  A rational LP optimum with denominator
8 was then verified exactly; the proof does not depend on floating point.

n=34 is not covered.  A quick uniform scan at n=34 with the apparent
next tail k=4 has many negative pairs (the six-shape nonuniform repair
would need fresh shapes/checking), so this is the natural endpoint of the
present route.  The all-n claim r*_infty(11)>=6 remains [open].
