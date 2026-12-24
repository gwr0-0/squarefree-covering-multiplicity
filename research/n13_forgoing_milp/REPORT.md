# n13_forgoing_milp: n=13 forgoing trees excluded

*2026-12-24. Work confined to `.oma/scratch/n7-r1/n13_forgoing_milp/`.
No top-level file was modified and nothing was committed. Time used about
25 minutes wall on the shared 8-logical-core host.*

Labels: **`[proved]`** = argument checked here, not a formal certificate;
**`[verified, computer-assisted]`** = solver status reproduced here;
**`[open]`** = not settled.

## 0. Bottom line

* **`[verified, computer-assisted]`  No finite 4-admissible forgoing tree
  uses at most 13 split primes (given the earlier verified exclusions for
  n <= 12), i.e. n = 13 is now excluded as well.**
  For n = 13, a reduced base LP (Section 2) is infeasible for
  root ranks 2..12; the two remaining root ranks (0 and 1, root primes 7
  and 11) are excluded by an exact compact MILP using only the four valid
  cuts `reach,boundary,rootf4,second` (Section 3).  HiGHS 1.16.1 returns
  `kInfeasible` for both, root 7 in 12.8 s (66,844 LP iterations, one
  node) and root 11 in 6.1 s (18,007 LP iterations, one node); both were
  reproduced with one thread (14.6 s / 9.6 s, same iteration counts,
  `log_base_r{0,1}_basic_1thread.log`).
* **No feasible integer solution and no tree was found at n = 13**, hence
  there is no leaf-box cover to decode here.
* The n=13 proof does **not** use the n <= 12 exclusion (`allused` is not
  used).  Only the n <= 12 input enters the final "all n <= 13 excluded"
  consequence.  The remaining all-n question is `[open]`.
* The four cuts used are valid for every inclusion-minimal finite
  forgoing tree: `reach`,`boundary` are valid for every finite tree;
  `rootf4` and `second` follow from the saturation lemma applied to a
  node-minimal tree (proofs in Section 1).  Since a minimal-node
  forgoing tree exists whenever any finite one exists, restricting to
  minimal trees loses nothing.

## 1. Model, valid cuts, and why they are valid `[proved]` + `[verified]`

### Compact integer model

`compact_fixed.py` is an unchanged copy of the audited compact model
(`../n12_forgoing_construct/compact_fixed.py`): variables
`x[S,p]` (internal nodes of type (S,p)), `f[S,p]` (their leaf children),
`w[p,U]` (leaves of direction `U union {p}`), `g[p,S,j]` (subset-lattice
flow), with root, flow-conservation, type, direction, lattice-flow and
cardinality rows.  At n=13 (`P` = first 13 odd primes 7..53) this is

```
build(P) : rows 176,128  cols 479,232  nnz 1,224,704  (0.1 s)
           106,496 integer variables: x and f;  w,g continuous
```

Only `x,f` are declared integer; this is exact by the integral
max-flow/path-decomposition argument of
`../n12_forgoing_construct/REPORT.md` Section 2 (integer supplies `f`,
integral network ⇒ integral leaf assignment `y`).  The strengthened
`type0` row and the cardinality row of `build` are valid for every tree.

Fix a root prime by setting `hi[x[empty,p]] = 0` for all `p != rootp`
(the root row then forces `x[empty,rootp]=1`); this just fixes the root
choice and loses no tree.

### The four cuts used for the final claim

All four are linear rows (or variable upper bounds) valid for every
inclusion-minimal finite 4-admissible forgoing tree with this root:

* `reach`: a nonroot node's path set contains every ancestor's split
  prime, in particular the root split prime `rootp`; hence any type
  `(S,p)` with `p != rootp` and `rootp notin S` is unreachable.  We set
  `hi[x]=hi[f]=0` on those types.  (Valid for every finite tree.)
* `boundary`: for `|S| = n-1 = 12` an internal child would have path set
  `S union {p} = P`, which is not a type (`p notin S`).  So such a type
  is terminal.  The flow row for `T = P` reads
  `0 = sum_p (p x[P\{p},p] - f[P\{p},p])`, each term `>= 0` by the type
  row, so `f = p x` for all boundary types.  The direction capacity
  `sum_{D in B(S,p)} usage(D) <= 4*2^{12}` then gives
  `x[S,p] <= floor(4*2^{12}/p)`; we set this upper bound.  (Valid for
  every finite tree.)
* `rootf4`: for a node-minimal tree, `f[empty,rootp] = 4`.
  Proof: the root must have an internal child (otherwise all its
  `p0=rootp` children are leaves of direction `{p0}`, so
  `usage({p0}) = p0 > 4`, violating the direction row).  The saturation
  lemma (audit Section 2) applied to the root and the only direction
  `D={p0} in B(empty,p0)` gives `usage({p0}) = 4`.  A leaf of direction
  `{p0}` must have split prime `p0`, and the only reachable type with
  split prime `p0` is the root (a nonroot type has `p0 in S`, hence
  `p != p0`).  With the `reach` zeros the flow rows for split prime `p0`
  force all its nonroot `w,g` to zero, so `usage({p0}) = w[p0,empty] =
  f[empty,p0]`.  Hence `f[empty,p0] = 4`.
* `second`: with `f[empty,p0]=4`, the flow row for `T={p0}` is
  `sum_{q != p0} x[{p0},q] = p0 - 4`, an equality.
  (Given `rootf4` this is just a rewriting of a model row; it is added
  as an explicit equality for presolve.)

Every one of these constraints is satisfied by the known shallow tree
(validated in Section 4), so the cuts do not remove a solution.

### Optional additional cuts (earlier runs, not needed for the claim)

`allused` (every non-root prime splits at least once; valid only
conditionally on the verified n <= 12 exclusion), `ubound` (per-path
node upper bounds `U[S]` propagated from `p_root-4`), and `globals`
(`sum f <= 4(2^13-1)`, `sum x <= floor((4(2^13-1)-1)/(7-1)) = 5460`).
They are valid but made the root-7 LP considerably slower (141 s vs
12.8 s), so the final/naked runs use only the four cuts above.  Their
runs are reported in Section 3 for completeness.

## 2. Root-rank scan at n=13: only ranks 0 and 1 survive the base LP

`scan_roots_lp.py` uses the same reduced base LP as
`../farkas_forgoing/base_lp.py` (locally copied, one path changed):
`build(P)` with the strengthened type rows, direction rows and
cardinality row deleted, all variables continuous, root fixed.  This is
a relaxation (rows are only removed), so infeasibility is conclusive for
the root rank.  Log `log_scan_roots_lp.log` (HiGHS, 1 thread, 120 s
limit per root):

```
rootp:   0    1    2      3      4      5      6      7      8      9     10     11     12
status: Opt  Opt  Infeas Infeas Infeas Infeas Infeas Infeas Infeas Infeas Infeas Infeas Infeas
time:   0.95 1.10 15.45   7.56  10.90   2.01   1.86   1.62  81.48   1.83   1.91   2.38   2.20
iters:   53  1912 48418  63848  60215   9342   9132   8678  95906   8022   7295   7398   7033
```

Root rank = index in `PRIMES = [7,11,13,17,19,23,29,31,37,41,43,47,53,...]`.
Thus the only possible root primes at n=13 are rank 0 (7) and rank 1
(11); all other root ranks are excluded outright by this LP relaxation.
(Ranks 0,1 reproduces the earlier `../farkas_forgoing` finding that the
reduced base LP is kOptimal there; ranks 2..12 are new.)

Consequence is only about root ranks: by structural prime relabelling
(any tree using exactly n split primes can be relabelled to the first n
allowed primes, preserving the root's rank among the used primes), and
because n <= 12 is excluded, any n=13 tree uses exactly 13 primes, so
the root is one of these 13 ranks.

## 3. Exact compact MILP at n=13: roots 7 and 11 infeasible

`run_n13.py` builds `build(P)` (or `compact2.build2`), fixes the root,
adds the selected cuts and declares `x,f` integer (w,g continuous),
objective `sum x`.  HiGHS 1.16.1; above are all solver settings at
default except `mip_heuristic_effort=0.15`, `mip_detect_symmetry=True`,
`threads` as noted.

Final claims (cuts `reach,boundary,rootf4,second` only; 479,232 cols,
106,496 integer cols; 176,130 rows / 1,224,717 nnz with cuts):

| n | rootp (prime) | threads | status | time | B&B nodes | LP iters | log |
|---:|---:|---:|---|---:|---:|---:|---|
| 13 | 0 (7)  | 2 | kInfeasible | 12.8 s | 1 | 66,844 | `log_base_r0_basic.log` |
| 13 | 0 (7)  | 1 | kInfeasible | 14.6 s | 1 | 66,844 | `log_base_r0_basic_1thread.log` |
| 13 | 1 (11) | 2 | kInfeasible | 6.1 s | 1 | 18,007 | `log_base_r1_basic.log` |
| 13 | 1 (11) | 1 | kInfeasible | 9.6 s | 1 | 18,007 | `log_base_r1_basic_1thread.log` |

All four runs end with one B&B node, no incumbent, zero cuts, zero
separation and zero strong branching (`Max sub-MIP depth 0`): HiGHS's
integrality-aware MIP presolve plus the root LP settle the instance
without ever branching.  Explicit LP-relaxation checks (all variables
continuous, same cuts) are in `log_lp_cuts_r0.log` / `log_lp_cuts_r1.log`:
* rootp=1 (11): the cut-augmented LP is already `kInfeasible`
  (14.1 s, 58,028 LP iterations).
* rootp=0 (7): the cut-augmented LP is **feasible** with objective 7
  (1.2 s, 291 iterations) and a fractional solution
  (`maxfrac_x=0.5`); the MILP exclusion therefore relies on the
  integrality-aware MIP presolve/reductions, not on LP infeasibility.

`kInfeasible` is therefore a computer-assisted proof of the n=13
exclusion at these two root ranks.

Cross-check with presolve switched off (`--presolve off`, 3 threads):
rootp=1 is again `kInfeasible` (17.4 s, 57,948 LP iters, 1 node; log
`log_nopresolve_r1.log`).  Rootp=0 does **not** finish that way: it hits
the 300 s limit (`kTimeLimit`, no incumbent, 0 nodes, 76,425 LP iters;
log `log_nopresolve_r0.log`) after 137 s at cut-augmented bound 22.9.
So the fast root-7 proof really uses HiGHS's integrality-aware MIP
presolve (consistent with the LP being feasible, objective 7); the
no-presolve run is only a check, not used for the claim.

Additional (not needed) runs, all with the same model, n=13:

| rootp | cuts | threads | status | time | LP iters | log |
|---:|---|---:|---|---:|---:|---|
| 0 (7)  | all 7: +allused,ubound,globals | 3 | kInfeasible | 141.4 s | 106,003 | `log_base_r0_sumx.log` |
| 1 (11) | all 7: +allused,ubound,globals | 3 | kInfeasible | 13.6 s | 27,038 | `log_base_r1_sumx.log` |
| 0 (7)  | +ubound,globals (no allused) | 3 | kInfeasible | 12.6 s | 32,647 | `log_base_r0_basic_ubglob.log` |
| 1 (11) | +allused | 2 | kInfeasible | 6.6 s | 11,411 | `log_base_r1_basic_allused.log` |

These runs show the exclusion is not sensitive to the extra cuts: the
naked four-cut model is the fastest and suffices.  (The run with
allused is the only one that uses the n <= 12 exclusion; the claim
above does not.)

Auxiliary search: a compact2 saturation MILP for rootp=0
(450,559 rows / 540,671 cols / 8,780,604 nnz, z binary, extras
E1,E2,E3) was started; after 132 s it had produced no incumbent and was
stopped as superseded by the base-MILP proof (log
`log_c2_r0_sumx.log`, killed run, no model status claim).

## 4. Validation on a known feasible tree `[verified]`

The same runner with pool `5,7`, rootp=0 (prime 5), objective `sum x`:

* cuts `reach,boundary,rootf4,second` → `kOptimal`, `sum_x=2`,
  `sum_f=11`, 2 nonzero types, integral solution
  (`log_validate_pool57_basic.log`);
* all seven cuts (including the conditional `allused`) → `kOptimal`,
  `sum_x=2`, `sum_f=11` (`log_validate_pool57.log`).

This is the known 2-node tree (`root splits 5, 4 leaf children`, one
internal child `{5}` splitting 7 with 7 leaves) reported in
`../forgoing_build/REPORT.md`.  Hence all four cuts used in the final
claims (and also the optional ones) are consistent with a genuine
finite forgoing tree.  (The validation does not prove cut validity;
that is the analytic argument in Section 1.)

## 5. Consequence and what is open

* Combining this directory with the lead's n <= 12 exclusion:
  **no finite 4-admissible forgoing tree uses at most 13 split
  primes**.  The n=13 part is independent of n <= 12 for the two root
  ranks 0,1; ranks 2..12 are pure LP.
* **`[open]`** Existence with >= 14 split primes (and hence the all-n
  question) remains open here.  Nothing in this directory addresses
  n >= 14.

## 6. Files

* `compact_fixed.py` -- unchanged copy of the audited compact
  `(x,f,w,g)` model (`build`, `PRIMES`), from `../n12_forgoing_construct/`.
* `compact2.py` -- unchanged copy of the `u,z` saturation build2 (used
  only for the aborted auxiliary run), same source.
* `run_n13.py` -- n=13 base/compact2 runner with root fixing, cuts,
  integer x,f, objective, `--lp`, `--pool`, save; logs BUILD/RESULT/
  info/sum_x lines.
* `base_lp.py` -- local copy of the reduced base LP helper.
* `scan_roots_lp.py`, `log_scan_roots_lp.log` -- root-rank LP scan.
* `log_base_r0_basic*.log`, `log_base_r1_basic*.log` -- four-cut
  infeasibility runs (2 threads and 1-thread replication).
* `log_base_r0_sumx.log`, `log_base_r1_sumx.log`,
  `log_base_r0_basic_ubglob.log`, `log_base_r1_basic_allused.log` --
  extra-cut runs.
* `log_validate_pool57_basic.log`, `log_validate_pool57.log` --
  validation on the known [5,7] tree.
* `log_lp_cuts_r0.log`, `log_lp_cuts_r1.log` -- explicit LP relaxation
  checks of the four-cut model (root 0 LP feasible obj 7; root 1 LP
  infeasible).
* `log_nopresolve_r0.log`, `log_nopresolve_r1.log` -- presolve-off
  cross-check (root 1 infeasible again; root 0 TimeLimit).
* `log_c2_r0_sumx.log` -- stopped compact2 saturation attempt (no
  status claim).
