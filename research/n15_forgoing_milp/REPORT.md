# n15_forgoing_milp: n=15 excluded

*2026-12-24, work confined to `.oma/scratch/n7-r1/n15_forgoing_milp/`.
No top-level file was edited and nothing was committed. Wall time used
about 26 minutes (02:57--03:23 CST) on the shared host, whose load average
was very high (up to ~112) during most of the run.*

Labels: **`[verified, computer-assisted]`** = the stated solver status was
reproduced by the logged HiGHS run in this directory (conditional on the
solver's floating-point status, as in the n<=14 reports);
**`[proved]`** = paper argument recorded here, not a formal certificate;
**`[open]`** = not settled here.

## 0. Bottom line

* **`[verified, computer-assisted]`  n=15 is excluded.**  For the
  15-prime pool `P = {7,11,13,17,19,23,29,31,37,41,43,47,53,59,61}`, no
  finite 4-admissible forgoing tree over `P` exists, for any fixed root
  rank `0..14` (equiv. any root prime in `P`).
  * All 15 root ranks are excluded by exact compact MILPs.
  * Root ranks `0,1,3,4,5,6,7,8,9,10,11,12,13,14` (14 roots) are excluded
    by the base compact `(x,f,w,g)` MILP with exactly the four valid cuts
    `reach,boundary,rootf4,second`: every run is
    `HighsModelStatus.kInfeasible` in **one B&B node** (80--127 s),
    with no incumbent.
  * Root rank `2` (root prime 13) did not finish in the four-cut-only
    MILP within the timebox (two killed runs; no solver status).  It is
    excluded by the same base compact MILP with the four cuts **plus the
    two unconditional valid cuts `ubound,globals`**: `kInfeasible` in
    **one B&B node**, 40.3 s, 39,628 LP iterations, maximum RSS 4.78 GB.
    (`allused` was **not** used; `ubound,globals` are valid
    unconditionally, see Section 1.)
* **Consequence `[verified, computer-assisted]`.**  Combined with the
  prior verified exclusions for n<=14, **no finite 4-admissible forgoing
  tree uses at most 15 split primes** (under the same order-preserving
  relabelling reduction used in the earlier reports).  The n=15 model
  did not use `allused`, and `ubound,globals` do not depend on it, so
  every split-prime subset of `P` is covered, not only trees using all
  15 primes.
* **No feasible integer solution was found at n=15**, so there is no
  n=15 forgoing tree or leaf-box cover to decode.  The decoder
  `decode_verify.py` was nevertheless tested on the known `[5,7]`
  solution (Section 5).
* The general all-n question (arbitrarily many split primes) is
  **`[open]`**.

## 1. Model, size at n=15, and cuts

`compact_fixed.py` is a byte-identical copy of the audited compact
`(x,f,w,g)` model
(SHA-256 `d964da69a43042bb9266af96a6d675e0dfc9ca56f25f677909dfcc1019a45ef0`,
same as in the n14 directory).  `compact2.py` is also a byte-identical
local copy (needed only by the shared runner import).  `base_lp.py` is the
local n15 copy of the n14 reduced-LP helper (only its local import path is
changed), `scan_roots_lp.py` is the n15 scan (`--n 15` default), and
`run_n15.py` is the n14 runner with `--n` default changed to 15 and the
docstring updated (all other logic identical).

At n=15 (`P` = 15 odd primes 7..61):

```
1 << 15                = 32,768 path sets
nx = 15 * 2^14         = 245,760 types (x and f each 245,760 columns)
nw = 15 * 2^14         = 245,760 w columns
ng = 15*14*2^13        = 1,720,320 g columns
nv                     = 2,457,600 columns
build(P)               = 802,816 rows, 6,144,015 nonzeros
build(P) + 4 cuts      = 802,818 rows, 6,144,015 nonzeros
                         (ncols_int = 491,520: x,f integer; w,g continuous)
reduced base LP        = 524,288 rows, 2,457,600 columns
                         (strengthened type rows, direction rows and the
                          cardinality row dropped; all vars continuous)
```

The four cuts `reach,boundary,rootf4,second` are exactly those of the
n14/n13 reports and are valid for every node-minimal finite forgoing
tree (validity proofs in `../n14_forgoing/REPORT.md` Section 1 and
`../n13_forgoing_milp/REPORT.md`).  They are added as bounds/rows by
`run_n15.py`.  For root rank 2 only, the supplemental run additionally
used:

* `ubound`: per-path node upper bounds `U[S]` propagated from
  `p_root - 4`; **unconditional** valid bound on `x[S,p]`.
* `globals`: `sum f <= 4(2^15 - 1) = 131,068` and
  `sum x <= floor((4(2^15 - 1) - 1)/(7 - 1)) = 21,844`; **unconditional**
  valid (total leaf bound and internal-node bound).

As recorded in `../n13_forgoing_milp/REPORT.md` Section 1 ("Optional
additional cuts"), `ubound` and `globals` are valid unconditionally and
only `allused` is conditional on the prior-n exclusion; we did not use
`allused`.  The supplemental model therefore remains a valid
strengthening of the same exact compact model.

## 2. Root-rank scan of the reduced base LP

`scan_roots_lp.py`: `build(P)` with the strengthened `type0` rows,
direction rows and cardinality row deleted, all variables continuous,
root fixed by setting `hi[x[empty,p]]=0` for `p != rootp`, zero
objective, presolve on, 1 thread per process.  HiGHS 1.16.1; time limit
240 s.  Host contention made some stopping times exceed 240 s slightly
(up to 287.8 s wall); every non-`kOptimal` run ended in `kTimeLimit`.

| root rank | root prime | reduced-LP status | solve time (s) | LP iters | max RSS (GiB) | log |
|---:|---:|---|---:|---:|---:|---|
| 0 | 7  | `kOptimal`   | 6.17 | 27 | 2.37 | `log_scan_root_0.log` |
| 1 | 11 | `kOptimal`   | 7.29 | 586 | 2.04 | `log_scan_root_1.log` |
| 2 | 13 | `kTimeLimit` | 240.23 | 28,050 | 1.43 | `log_scan_root_2.log` |
| 3 | 17 | `kTimeLimit` | 240.25 | 109,273 | 1.61 | `log_scan_root_3.log` |
| 4 | 19 | `kTimeLimit` | 240.24 | 74,312 | 1.96 | `log_scan_root_4.log` |
| 5 | 23 | `kTimeLimit` | 240.41 | 96,708 | 1.55 | `log_scan_root_5.log` |
| 6 | 29 | `kTimeLimit` | 240.35 | 168,160 | 1.75 | `log_scan_root_6.log` |
| 7 | 31 | `kTimeLimit` | 240.33 | 170,484 | 1.42 | `log_scan_root_7.log` |
| 8 | 37 | `kTimeLimit` | 240.60 | 173,721 | 1.75 | `log_scan_root_8.log` |
| 9 | 41 | `kTimeLimit` | 240.51 | 183,837 | 1.89 | `log_scan_root_9.log` |
| 10 | 43 | `kTimeLimit` | 258.96 | 25,209 | 1.86 | `log_scan_root_10.log` |
| 11 | 47 | `kTimeLimit` | 274.88 | 25,005 | 1.14 | `log_scan_root_11.log` |
| 12 | 53 | `kTimeLimit` | 282.39 | 25,036 | 1.00 | `log_scan_root_12.log` |
| 13 | 59 | `kTimeLimit` | 255.28 | 25,394 | 1.00 | `log_scan_root_13.log` |
| 14 | 61 | `kTimeLimit` | 256.62 | 25,525 | 1.01 | `log_scan_root_14.log` |

Thus only root ranks `0,1` are LP-feasible within the 240 s limit; ranks
`2..14` are **not excluded** by the reduced-LP scan (they are time
limits, not infeasibility proofs).  Consequently all 15 ranks went to
the exact MILP.  (This differs from n=14, where ten ranks were already
LP-infeasible; n=15's larger LP needed much longer.)

## 3. Exact compact MILP results

Runner: `run_n15.py --n 15 --rootp r --cuts reach,boundary,rootf4,second
--threads 2 --tl 300 --obj sumx --presolve on`, HiGHS 1.16.1, with
`mip_heuristic_effort=0.15`, `mip_detect_symmetry=True`.  All runs
report `kInfeasible`, `Nodes 1` (root node only), no incumbent, and
objective value `inf`.  Peak per-process memory is from
`/usr/bin/time -l` (maximum resident set size, converted to GiB).

| root rank | root prime | status | solve time (s) | total (s) | B&B nodes | LP iters | max RSS (GiB) | log |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 0 | 7  | `kInfeasible` | 97.4 | 101.7 | 1 | 94,464 | 1.99 | `log_base_r0_basic.log` |
| 1 | 11 | `kInfeasible` | 85.5 | 91.4 | 1 | 49,288 | 2.52 | `log_base_r1_basic.log` |
| 2 | 13 | `kInfeasible` *(+ubound,globals)* | 40.3 | 44.1 | 1 | 39,628 | 4.45 | `log_base_r2_basic_ubglob.log` |
| 3 | 17 | `kInfeasible` | 127.3 | 133.6 | 1 | 122,351 | 1.79 | `log_base_r3_basic.log` |
| 4 | 19 | `kInfeasible` | 113.5 | 119.6 | 1 | 97,562 | 2.04 | `log_base_r4_basic.log` |
| 5 | 23 | `kInfeasible` | 87.9 | 94.7 | 1 | 41,154 | 2.03 | `log_base_r5_basic.log` |
| 6 | 29 | `kInfeasible` | 80.8 | 87.4 | 1 | 4,123 | 2.14 | `log_base_r6_basic.log` |
| 7 | 31 | `kInfeasible` | 80.9 | 87.6 | 1 | 3,464 | 1.74 | `log_base_r7_basic.log` |
| 8 | 37 | `kInfeasible` | 80.2 | 86.4 | 1 | 3,632 | 1.89 | `log_base_r8_basic.log` |
| 9 | 41 | `kInfeasible` | 78.6 | 84.6 | 1 | 4,342 | 2.12 | `log_base_r9_basic.log` |
| 10 | 43 | `kInfeasible` | 76.2 | 82.7 | 1 | 3,544 | 2.01 | `log_base_r10_basic.log` |
| 11 | 47 | `kInfeasible` | 87.8 | 94.5 | 1 | 2,996 | 1.88 | `log_base_r11_basic.log` |
| 12 | 53 | `kInfeasible` | 87.0 | 93.9 | 1 | 3,202 | 1.73 | `log_base_r12_basic.log` |
| 13 | 59 | `kInfeasible` | 85.5 | 92.5 | 1 | 3,421 | 2.07 | `log_base_r13_basic.log` |
| 14 | 61 | `kInfeasible` | 83.0 | 89.2 | 1 | 3,394 | 1.85 | `log_base_r14_basic.log` |

The mixed-integer infeasibility statuses at the root node mean HiGHS's
presolve + root LP proved integral infeasibility; no branching or
incumbent was needed.

### Root rank 2 details (the hard root)

* Four-cut-only attempts did **not** return within the timebox:
  * 1 thread (`log_base_r2_basic_1thread.log`): killed after 423 s wall
    with only the root LP progress line at 63.9 s; no solver status.
  * 2 threads (`log_base_r2_basic.log`): killed after 508 s wall with
    only the root progress line at 67.0 s; no solver status.
* Adding the two unconditional valid cuts `ubound,globals` (still all
  four base cuts present) gave:
  * model 802,820 rows, 2,457,600 cols, 6,635,535 nonzeros, 491,520
    integer columns;
  * `kInfeasible`, solve 40.3 s (total 44.1 s), `Nodes 1`, LP iters
    39,628, max RSS 4.78 GB (`log_base_r2_basic_ubglob.log`).
  This is a valid exclusion of root rank 2.

### Auxiliary cut-augmented LP checks

For comparison, the four-cut model with all variables continuous
(`run_n15.py --lp --cuts reach,boundary,rootf4,second --obj sumx`, 1
thread, 180 s limit) was also tried for the three roots that timed out
in the reduced-LP scan first:

* root 3: `kInfeasible` in 116.4 s (119,811 iters), log
  `log_lp_cuts_r3_basic.log`;
* root 4: `kInfeasible` in 155.2 s (102,655 iters), log
  `log_lp_cuts_r4_basic.log`;
* root 2: did not return within the limit; process was aborted after
  >180 s (log `log_lp_cuts_r2_basic.log` ends in progress lines, no
  RESULT).  Root 2 is excluded by the MILP above, not by this LP.

## 4. Memory and reliability notes

* Largest single-process RSS observed: 4.78 GB (root 2 with
  `ubound,globals`); the four-cut MILP runs used 1.7--2.5 GB each.
  At most 3 MILPs were run concurrently (each 2 threads, ~2.0 GB RSS),
  with one extra 2-thread root-2 run later, to stay within the 24 GB
  host.  No run was killed by OOM.
* Host load average was very high (up to ~112) from other activity and
  the LP scan time limits show it; solve times above are wall-clock.
* All exact MILP logs end in `Status Infeasible`, `Nodes 1`, with
  `P-D integral` etc.; all 15 successful MILP logs are retained.
* No primal solution/incumbent was ever returned at n=15.

## 5. Validation and decoder check on the known `[5,7]` tree

* Four-cut runner and compact model on `P=[5,7]`, root rank 0, 1 thread
  (`log_validate_pool57_basic.log`):
  `kOptimal`, objective `sum_x = 2`, `sum_f = 11`, `nz_x = 2`,
  `maxfrac_x = maxfrac_f = 0`.  Model size at n=2: 22 rows, 14 cols,
  50 nonzeros, 8 integer cols.  This reproduces the known minimal tree
  (root splits 5 with 4 leaf children `{5}`; one internal child
  `{5}` splits 7 with 7 leaves).
* `decode_verify.py` on the saved `[5,7]` solution
  (`sol_validate_57.npy`, `decoded_validation_57.npz`):
  all structural checks pass (root/type/flow/direction/conservation),
  flow decomposed into `y[S,p,U]`: 2 types, 11 leaf units, 3
  directions, maximum direction usage 4, `sum_x=2`, `sum_f=11`,
  matching the known tree.  This verifies the decoding/verification
  code that would have been used if an n=15 MILP had returned an
  incumbent.

## 6. Consequence and what remains open

* Combining the root-rank exclusion above with the previously verified
  n<=14 exclusions: **no finite 4-admissible forgoing tree uses at most
  15 split primes** (`[verified, computer-assisted]`, conditional on
  HiGHS infeasibility statuses).
* No feasible n=15 tree exists to output; no leaf-box cover was
  produced at n=15.
* Existence of a finite forgoing tree with >=16 split primes
  (equivalently the general all-n question) is **`[open]`** here.

## 7. Files in this directory

* `compact_fixed.py` -- audited compact `(x,f,w,g)` model (byte-identical
  copy; SHA-256 `d964da69...45ef0`).
* `compact2.py` -- local unchanged copy (imported by `run_n15.py`, unused
  for base runs).
* `base_lp.py`, `scan_roots_lp.py` -- reduced base LP builder/scanner.
* `run_n15.py` -- exact MILP runner (n default 15; same logic as n14).
* `decode_verify.py` -- integer solution decoder / structural verifier.
* `log_scan_root_0.log` ... `log_scan_root_14.log`,
  `scan_stdout.log`, `time_root_*.log` -- reduced-LP scan logs.
* `log_base_r0_basic.log`, `log_base_r1_basic.log`,
  `log_base_r2_basic_ubglob.log`, `log_base_r3_basic.log` ...
  `log_base_r14_basic.log` -- successful MILP logs (15 roots).
* `log_base_r2_basic_1thread.log`, `log_base_r2_basic.log` -- killed
  four-cut-only root-2 attempts (no status).
* `log_lp_cuts_r2_basic.log` (aborted), `log_lp_cuts_r3_basic.log`,
  `log_lp_cuts_r4_basic.log` -- auxiliary cut-LP logs.
* `log_validate_pool57_basic.log`, `sol_validate_57.npy`,
  `decoded_validation_57.npz` -- known-solution runner/decoder checks.
* `milp_progress.log`, `probe_stdout.log`, `probe_stderr.log` -- run
  bookkeeping; `pylibs/` local highspy 1.16.1 copy.
