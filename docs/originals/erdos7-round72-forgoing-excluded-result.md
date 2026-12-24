# n<=12: no finite 4-admissible forgoing tree (computer-assisted); n=12 LP obstruction

*2026-12-24. Dirs `.oma/scratch/n7-r1/{cap11_attack,depth11_struct,farkas_forgoing}/`.
No commit. Main p1=7 state unchanged: `r*(n)=5` 5<=n<=10 and
`4 <= r*_infty(7) <= 5`.*

## 1. Cap11 attack: all remaining roots infeasible

After caps 5..10 excluded roots ranks1-4, the full (cap11) corrected n=12
forgoing-tree MILP was run for the four remaining root primes:
* root11: basic validated cuts, kInfeasible in505s (1 node,55,413 LP iters);
* root13: basic cuts, kInfeasible in922s (1 node,102,545 iters);
* root17: full valid cuts, kInfeasible in31.2s;
* root19: full valid cuts, kInfeasible in19.2s.

Together with previously excluded roots ranks0 and5..11 (and n<=11), this
shows **there is no finite 4-admissible forgoing tree using at most12 split
primes** (computer-assisted HiGHS statuses, not independently certificated;
one tentative invalid cut was removed before proof runs).  No claim for n>=13.

## 2. Even the reduced base LP is infeasible for roots 11..47

A much stronger check in `depth11_struct`/`farkas_forgoing`: take only the
continuous compact flow variables x,f,w,g of the n=12 forgoing model, fix
root prime rank, and inspect the **base LP with no saturation binaries, no
u/z variables, no big-M rows and no reach/boundary/rootz cuts** (even after
deleting some strengthened rows).  HiGHS reports Infeasible for root ranks
1..11 (<4s each); only root rank0 (prime7) is LP-feasible.  This LP is a
relaxation of every finite forgoing tree, so its infeasibility needs no
minimal-tree/saturation assumptions.  Root0 exclusion still relies on prior
integer/saturation results (or needs an independent check).

Dense numerical Farkas/dual rays were extracted for roots1 and4 and verified:
total ~2.0215e9 /1.1912e10, nz(y)=22196/21288 (after zeroing tiny sign
noise for root1; root4 clean).  They are explicit checkable rays in
`farkas_forgoing/*.npz`, but not yet a short human-readable inequality.

**No all-n extension:** at n=13 (primes through53) the same reduced base LP
is Optimal/feasible for root ranks0 and1, so the n=12 LP obstruction is
finite-n, not a general closed-form Farkas potential.

## 3. Deepest-node local structure does not contradict

If an internal node has path S with |S|=11 and splits the remaining prime p,
all 11 ancestors are active, so minimal-tree saturation forces usage(D)=4
for every nonempty D⊆S: exactly4*(2^11−1)=8188 leaves with directions inside
S.  The node itself is boundary and does NOT force saturation of the 2^11
directions containing p.  Capacity outside S is8192, p leaves used, so
8188+p<= L<=16380 is nonempty; parity consistent (all odd primes, L odd).
Thus no one-branch/local/parity contradiction; the obstruction is global
linear flow (as the LP infeasibility shows), not a simple deepest-node
capacity count.

## 4. Status

Forgoing-tree subclass: eliminated for n<=12 (conditional on HiGHS statuses).
General 4-admissible covers remain unrestricted; no proof no-4 at n>=11,
no construction.  `4 <= r*_infty(7) <=5` unchanged.
