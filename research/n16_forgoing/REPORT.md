# n16_forgoing: partial root-rank attack on n=16 (3 of 16 root ranks excluded; n=16 remains open)

*2026-12-24 10:22--11:01 CST. Work confined to
`.oma/scratch/n7-r1/n16_forgoing/`. No file outside this directory was
modified and nothing was committed. Total wall time about 38 minutes on the
shared 8-logical-core / 24 GiB host.*

Labels: **`[verified, computer-assisted]`** = solver status reproduced by
the logged HiGHS run in this directory (conditional on the solver's
floating-point status, as in the n<=15 reports); **`[searched]`** = a
resource-limited search was run here with the stated outcome, not an
exclusion; **`[open]`** = not settled here.

## 0. Bottom line

* **`[verified, computer-assisted]`  Three of the sixteen n=16 root ranks
  are excluded unconditionally**: root rank 0 (root prime 7), rank 1
  (prime 11), and rank 3 (prime 17). For each, the exact compact
  `(x,f,w,g)` MILP with the six unconditional valid cuts
  `reach,boundary,rootf4,second,ubound,globals` returned
  `HighsModelStatus.kInfeasible` in **1 B&B node**, with no incumbent:
  root 0 in 212.8 s solve (226,213 LP iterations, max RSS 5.48 GiB),
  root 1 in 73.5 s (82,947 iterations, 6.17 GiB), root 3 in 104.1 s
  (93,969 iterations, 3.25 GiB). All three logs end in `Status Infeasible`,
  `Nodes 1`, `Dual bound inf`, `Solution status -`.
* **`[searched]`  Nine further root ranks were started with the same base
  MILP and cuts, but the root LP had not finished within the per-run wall
  budget and NO final solver status was obtained** (runs were killed by
  hand; `kTimeLimit` was never returned even though the HiGHS `time_limit`
  option was set below the forced wall limit). These are root ranks
  `2,4,5,6,7,8,10,11` with the six unconditional cuts, and rank `9` in one
  experiment with the conditional cut `allused` added. **None produced an
  incumbent or feasible vector.**
* **`[open]`  Root ranks `12,13,14,15` (root primes 53,59,61,67) were not
  run** within the 40-minute timebox.
* **`[open]`  n=16 is NOT excluded here.** Combined with the prior
  verified n<=15 exclusions, no finite 4-admissible forgoing tree using
  at most 15 split primes is known to exist; whether any exists with 16
  (or more) split primes remains open.
* **No feasible integer vector was found at n=16**, so there is no n=16
  tree, leaf-box cover, or decoded n=16 object to report. (The decoder was
  only checked on the known `[5,7]` tree; see Section 4.)

## 1. Model, size at n=16, and cuts

Scripts in this directory are copies derived from the audited n15/n14
scripts (all SHA-256 checks below are for the local files):

* `compact_fixed.py` -- byte-identical copy of the audited compact
  `(x,f,w,g)` model; SHA-256
  `d964da69a43042bb9266af96a6d675e0dfc9ca56f25f677909dfcc1019a45ef0`
  (same as n14/n15).
* `compact2.py` -- byte-identical local copy (not used by the base runs);
  SHA-256 `f47fefcd3f1be75511d71b8e5c529d85bfe412f14dbf6db843467a7c025a7b03`.
* `run_n16.py` -- `run_n15.py` with only the docstring and default `--n`
  changed from 15 to 16.
* `decode_verify.py` -- copy of the n15 decoder with only its default
  `--n` changed to 16.
* `base_lp.py`, `scan_roots_lp.py` -- unchanged local copies; the reduced
  LP scan was **not** run at n=16 (timebox; direct MILP attempted first).
* `pylibs/` -- local highspy 1.16.1 wheel copy used via `PYTHONPATH=pylibs`.
* `run_one.sh` -- wrapper calling `run_n16.py --n 16 --model base
  --obj sumx --presolve on` under `/usr/bin/time -l`; stdout/stderr go to
  `log_base_r<r>_<label>.log`, `/usr/bin/time -l` stats to
  `time_r<r>_<label>.log`, and `--save` to `sol_r<r>_<label>.npy`.

Model size at n=16 (`P = [7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67]`):

```
N = 2^16 = 65,536
nx = 16 * 2^15 = 524,288 types          (x and f each 524,288 columns)
nw = 16 * 2^15 = 524,288 w columns
ng = 16*15*2^14 = 3,932,160 g columns
nv = 5,505,024 columns
build(P)             = 1,703,936 rows, 5,505,024 cols, 13,631,488 nnz
                       (build 1.38 s, max RSS 1.14 GB; log_build_n16.log)
build(P) + 6 cuts    = 1,703,940 rows, 5,505,024 cols, 14,680,080 nnz
                       (nx_int = 1,048,576: x,f integer; w,g continuous)
build(P) + allused   = 1,703,955 rows, 5,505,024 cols, 15,171,600 nnz
```

The six cuts used in all `basic_ubglob` runs are exactly
`reach,boundary,rootf4,second,ubound,globals` from the n15 report
(`../n15_forgoing_milp/REPORT.md` Section 1); they are valid for every
node-minimal finite forgoing tree, unconditionally on prior-n exclusions.
`ubound` and `globals` are bound tightening and two rows only, and all six
were validated on the known `[5,7]` tree with this n16 runner and decoder
(Section 4). No `allused` cut was used in the `basic_ubglob` runs.

Root rank `r` is imposed by fixing `x[empty,p]=0` for all `p != r` (root
row then forces `x[empty,r]=1`), identical to n<=15. All variables except
`x,f` continuous; base presolve and MIP defaults are those of `run_n15.py`
(`mip_heuristic_effort=0.15`, `mip_detect_symmetry=True`, threads=2).

The only conditional-cut experiment was root rank 9 (`allused_ubglob`):
`allused` adds the 15 rows `sum_S x[S,q] >= 1` for `q != rootp`, valid only
given the prior n<=15 exclusions (it was therefore not used for the
unconditional claims above, and it did not produce a status here).

## 2. Root-rank runs and results

All runs: model=base, n=16, `--obj sumx`, `--presolve on`, `--threads 2`.
`basic_ubglob` cuts are the six unconditional cuts of Section 1.
Wall time is from the log birth time to completion/kill. "MIP start" is
the HiGHS-reported time at which the "Solving MIP model with:" phase began
(build + presolve before the root LP). For completed runs, solve time and
total are those printed by the runner; RSS is `/usr/bin/time -l` maximum
resident set size in GiB.

| root rank | root prime | label / cuts | final status | solve (s) | total (s) | B&B nodes | LP iters | MIP start (s) | max RSS (GiB) | wall / outcome | log |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---|---|
| 0 | 7 | basic_ubglob | **`kInfeasible`** | 212.8 | 217.5 | 1 | 226,213 | 40.3 | 5.48 | completed, 217.9 s | `log_base_r0_basic_ubglob.log` |
| 1 | 11 | basic_ubglob | **`kInfeasible`** | 73.5 | 78.6 | 1 | 82,947 | 49.4 | 6.17 | completed, 79.1 s | `log_base_r1_basic_ubglob.log` |
| 2 | 13 | basic_ubglob | none (killed) | - | - | - | - | 44.4 | - | wall ~10.0 min | `log_base_r2_basic_ubglob.log` |
| 3 | 17 | basic_ubglob | **`kInfeasible`** | 104.1 | 108.6 | 1 | 93,969 | 43.6 | 3.25 | completed, 109.2 s | `log_base_r3_basic_ubglob.log` |
| 4 | 19 | basic_ubglob | none (killed) | - | - | - | - | 53.9 | - | wall ~10.9 min | `log_base_r4_basic_ubglob.log` |
| 5 | 23 | basic_ubglob | none (killed) | - | - | - | - | 90.0 | - | wall ~8.8 min | `log_base_r5_basic_ubglob.log` |
| 6 | 29 | basic_ubglob | none (killed) | - | - | - | - | 82.3 | - | wall ~8.2 min | `log_base_r6_basic_ubglob.log` |
| 7 | 31 | basic_ubglob | none (killed) | - | - | - | - | 81.5 | - | wall ~8.1 min | `log_base_r7_basic_ubglob.log` |
| 8 | 37 | basic_ubglob | none (killed) | - | - | - | - | 81.2 | - | wall ~8.1 min | `log_base_r8_basic_ubglob.log` |
| 9 | 41 | allused_ubglob *(+allused)* | none (killed) | - | - | - | - | 157.9 | - | wall ~7.8 min | `log_base_r9_allused_ubglob.log` |
| 10 | 43 | basic_ubglob | none (killed) | - | - | - | - | 129.4 | - | wall ~9.7 min | `log_base_r10_basic_ubglob.log` |
| 11 | 47 | basic_ubglob | none (killed) | - | - | - | - | 129.8 | - | wall ~9.7 min | `log_base_r11_basic_ubglob.log` |
| 12 | 53 | - | not run | - | - | - | - | - | - | timebox | - |
| 13 | 59 | - | not run | - | - | - | - | - | - | timebox | - |
| 14 | 61 | - | not run | - | - | - | - | - | - | timebox | - |
| 15 | 67 | - | not run | - | - | - | - | - | - | timebox | - |

Details of the completed exclusions (from the logs):
`Status Infeasible`, `Primal bound inf`, `Dual bound inf`, `Gap inf`,
`Solution status -`, `Nodes 1`, `info: obj= inf nodes= 1 lp_iters=...`.
No `RESULT`/sol file was written for any killed root. No run returned
`kOptimal`, `kTimeLimit`, or any primal solution; the only `sol_*.npy` in
the directory is the `[5,7]` validation vector.

Why the unfinished roots were killed: in every case the HiGHS log contains
exactly one node-0 progress line (the MIP-start snapshot with
`BestBound=1`, `BestSol=inf`, 0 cuts in LP, and `LpIters=0`), after which
the root LP ran until the process was killed. The `--tl` values set
(420 s for root 2, 360 s for roots 4,5, 300 s for root 6, 240 s for roots
7,8,9,10,11) did not cause HiGHS 1.16.1 to return during this root LP;
this mirrors the n=15 root-2 four-cut-only behaviour (n15 report Section 3,
killed after 423 s / 508 s wall with tl=300 s). Kills and timestamps are
recorded in each log as a `KILLED_MANUALLY ...` line. Therefore these runs
give **no** infeasibility proof and **no** feasible witness: they are
`[searched]` only.

## 3. Memory, concurrency, and solver behaviour notes

* Per-process peak RSS of completed n=16 MILPs was 3.25--6.17 GiB. The
  largest step observed was during root 0/1: `ps` RSS grew from ~2--3 GB
  after presolve to ~5.3--5.9 GB while the root LP was running, then fell
  back as pages were compressed. At most **3** MILPs (2 threads each) were
  run concurrently to respect the 24 GiB host; when three were active,
  swap usage grew from ~2.75 GB to ~9.6 GB used (system total grew to
  10.24 GB), memory free percentage fell to ~34--40%, and per-process CPU
  fell to ~85--145% (from ~175--200% with two active). No process was
  killed by OOM, and all jobs were sequentially replaced as slots freed.
* The first two-job pair (roots 0,1) and later two-job pairs showed the
  same qualitative pattern: presolve reduces the base+6-cut model
  (1,703,940 rows) to about 1,080,010 rows / 4,669,395 cols / 10,810,757
  nonzeros (491,520 integer columns remaining), then the MIP root LP is
  the bottleneck. For allused at root 9, presolve left 1,080,131 rows /
  4,669,395 cols / 11,056,729 nonzeros, so allused did not immediately
  reduce the model and did not finish in ~7.8 min.
* Times are wall-clock on a shared host (load average ~5--8 at start and
  higher during runs); solve times printed by HiGHS are its own solve
  clock, total includes build/passModel/presolve loading.

## 4. Validation on the known `[5,7]` tree and decoder check

`./run_one.sh 0 1 60 reach,boundary,rootf4,second,ubound,globals validate_pool57 --pool 5,7`
uses the same n16 runner and all six unconditional cuts on `P=[5,7]`,
root rank 0:
`kOptimal`, objective `sum_x=2.0`, `sum_f=11.0`, `nz_x=2`,
`maxfrac_x=maxfrac_f=0.0`, `Nodes 0`, build 24 rows / 14 cols / 58 nnz /
8 integer columns, max RSS 50.2 MB (`log_base_r0_validate_pool57.log`,
`time_r0_validate_pool57.log`, `sol_r0_validate_pool57.npy`). Thus the cut
set used at n=16 does not exclude the known feasible tree.

`PYTHONPATH=pylibs python3 decode_verify.py --n 2 --rootp 0 --pool 5,7
--sol sol_r0_validate_pool57.npy --out decoded_validation_57.npz` passes
all structural checks (root/type/flow/direction/conservation), decodes to
2 types, 11 leaf units, 3 directions, max direction usage 4, `sum_x=2`,
`sum_f=11`, total leaves 11. No n=16 solution was available to decode.

## 5. Consequence and recommended next steps

* Combining Section 2 with the prior verified exclusions:
  **`[verified, computer-assisted]` no finite 4-admissible forgoing tree
  over `P` exists with fixed root prime 7, 11, or 17 at n=16** (using the
  six unconditional cuts). This does **not** exclude n=16.
* **`[searched]` 8 more n=16 root ranks (2,4,5,6,7,8,10,11) were
  attacked for 8--11 minutes wall each without finishing the root LP; no
  feasible vector and no final status.** **`[open]` ranks 12--15 not
  attempted.** Hence n=16 forgoing trees with root primes 13,19,23,29,31,
  37,41,43,47,53,59,61,67 remain open at this time.
* Practical hints for a follow-up: give the n=16 base MILP either (i) a
  longer single-root wall budget with a 2-job memory cap (peak ~6.2 GiB
  per process, swap already ~2.7 GB baseline), or (ii) an external
  watchdog rather than relying on HiGHS `time_limit` during the root LP;
  (iii) optionally test LP relaxations/cuts or a different simplex/presolve
  option to shorten the root LP. All future n=16 work can reuse
  `run_n16.py`, `run_one.sh`, `summarize.py`, and the existing logs.

## 6. Files in this directory

Core: `compact_fixed.py`, `compact2.py`, `run_n16.py`, `run_one.sh`,
`decode_verify.py`, `base_lp.py`, `scan_roots_lp.py`, `summarize.py`,
`pylibs/`.

Run logs: `log_base_r{0,1,2,3,4,5,6,7,8,10,11}_basic_ubglob.log`,
`log_base_r9_allused_ubglob.log`; stats for completed runs in
`time_r{0,1,3}_basic_ubglob.log` (absent for killed runs); build-size
measurement in `log_build_n16.log`.

Validation: `log_base_r0_validate_pool57.log`,
`time_r0_validate_pool57.log`, `sol_r0_validate_pool57.npy`,
`decoded_validation_57.npz`.

Bookkeeping: `pid_r*` files from background launches, `summarize.py`
output reproduces the table in Section 2.
