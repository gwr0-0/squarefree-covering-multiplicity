# n=16 forgoing-tree attack: root ranks 4--15 excluded (root 2 open)

*2026-12-28 04:41--, scratch `.work/p7_forgoing16/` only. No tracked
file was modified; nothing was committed. Host: 8 logical cores / 24 GiB,
shared with other jobs (load average varied from about 3 to 110).*

Labels follow `README.md`: **`[computer-assisted]`** is solver-status
evidence, not an independent certificate; **`[searched]`** is an attempted
run with no final status; **`[open]`** is unsettled; **`[verified]`** is the
exact finite validation check described below.

## 0. Bottom line

- **`[computer-assisted]` Twelve further n=16 root ranks are excluded**:
  ranks `4,5,6,7,8,9,10,11,12,13,14,15` (root primes
  `19,23,29,31,37,41,43,47,53,59,61,67`). Each exact compact
  `(x,f,w,g)` MILP returned `HighsModelStatus.kInfeasible` in **one B&B
  node**, with no incumbent, under exactly the four unconditional valid
  cuts `reach,boundary,rootf4,second`.
- Combining these with the previously reported n=16 roots `0,1,3`,
  **at least 15 of the 16 root ranks are now excluded**. Root rank `2`
  (root prime `13`) is the only n=16 root not excluded here and remains
  `[open]`; two unconditional and one conditional variant all stayed in
  the root LP without a final status (§3).
- **No feasible integer vector was found** in any run here, so there is
  no n=16 forgoing tree or decoded leaf-box cover to report.
- **Boundary:** regardless of root 2, this remains evidence about the
  forgoing-tree subclass only. The n<=15 exclusions and the partial/full
  n=16 exclusion do not prove `r*_infty(7) >= 6`, do not exclude general
  (non-forgoing) 4-covers, and leave the bracket `4 <= r*_infty(7) <= 5`
  and the verified 5-cover unchanged.

## 1. Model and cuts used

The unmodified scripts in `research/n16_forgoing/` were reused:
`compact_fixed.build` gives the compact `(x,f,w,g)` MILP at
`P=(7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67)` (1,703,936 base
rows, 5,505,024 columns, 13,631,488 nonzeros; x,f integer, w,g
continuous). `run_n16.py` fixed the root rank, added cuts, and used
objective `sumx`, presolve on, 2 threads.

The twelve new exclusions used only the four cuts
`reach,boundary,rootf4,second`, which are the cuts proved valid in
`research/n13_forgoing_milp/REPORT.md` §1 for every inclusion-minimal
finite forgoing tree (the saturation lemma supplies `rootf4` and
`second`). They do **not** use the conditional `allused` cut. All other
valid cuts that were available (`ubound`,`globals`) were left off; this
is a relaxation of the six-cut model, so infeasibility of the four-cut
model directly implies infeasibility of the six-cut model.

All runs below are `model=base, n=16, --obj sumx, --presolve on,
--threads 2` with `--tl 900` (HiGHS did not need the limit). The exact
invocation is `.work/p7_forgoing16/run_root.sh R b4 900
reach,boundary,rootf4,second`, which wraps
`python3 research/n16_forgoing/run_n16.py` with the scratch highspy
1.16.1 (`PYTHONPATH=.work/p7_forgoing16/pylibs`).

## 2. Results for root ranks 4--15

`maxRSS` and `wall` are from `/usr/bin/time -l`; `solve`/`total` are
reported by HiGHS. Every completed row ends in `Status Infeasible`,
`Primal bound inf`, `Dual bound inf`, `Nodes 1`, no incumbent.

| root rank | root prime | cuts | status | solve (s) | total (s) | nodes | LP iters | maxRSS (GiB) | wall (s) | log |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| 4 | 19 | four | **`kInfeasible`** | 63.5 | 69.0 | 1 | 133,597 | 9.73 | 69.6 | `log_r4_b4.log` |
| 5 | 23 | four | **`kInfeasible`** | 121.9 | 126.2 | 1 | 313,826 | 4.84 | 126.8 | `log_r5_b4.log` |
| 6 | 29 | four | **`kInfeasible`** | 55.4 | 59.8 | 1 | 20,966 | 4.81 | 60.5 | `log_r6_b4.log` |
| 7 | 31 | four | **`kInfeasible`** | 54.2 | 58.5 | 1 | 6,176 | 4.90 | 59.0 | `log_r7_b4.log` |
| 8 | 37 | four | **`kInfeasible`** | 55.1 | 59.5 | 1 | 21,389 | 4.73 | 59.9 | `log_r8_b4.log` |
| 9 | 41 | four | **`kInfeasible`** | 57.7 | 62.1 | 1 | 7,867 | 4.64 | 62.6 | `log_r9_b4.log` |
| 10 | 43 | four | **`kInfeasible`** | 56.4 | 60.8 | 1 | 7,890 | 4.69 | 61.3 | `log_r10_b4.log` |
| 11 | 47 | four | **`kInfeasible`** | 86.9 | 97.5 | 1 | 8,243 | 5.18 | 119.6 | `log_r11_b4.log` |
| 12 | 53 | four | **`kInfeasible`** | 164.4 | 176.2 | 1 | 6,450 | 2.76 | 202.3 | `log_r12_b4.log` |
| 13 | 59 | four | **`kInfeasible`** | 91.7 | 101.4 | 1 | 7,653 | 6.40 | 132.9 | `log_r13_b4.log` |
| 14 | 61 | four | **`kInfeasible`** | 165.3 | 177.2 | 1 | 8,068 | 2.75 | 202.8 | `log_r14_b4.log` |
| 15 | 67 | four | **`kInfeasible`** | 87.2 | 97.4 | 1 | 5,866 | 4.93 | 119.7 | `log_r15_b4.log` |

Thus ranks 4--15 are newly excluded here. Ranks 0,1,3 were excluded
earlier with the six-cut model (`research/n16_forgoing/REPORT.md`
§2); those runs were not repeated.

### A cut-set observation `[searched]`

The earlier n=16 attempt used six cuts for every root and reported
root ranks 2,4,5,6,7,8,10,11 finishing neither root LP nor solve within
8--11 minutes, and rank 9 only with an added conditional `allused`.
In this session a six-cut run at root rank 12 (`log_r12_b6.log`, label
`b6`, cuts `reach,boundary,rootf4,second,ubound,globals`) was still in
the root LP after about six minutes and was killed manually; it has
**no final status** and is `[searched]` only. By contrast the four-cut
runs above all finished. This supports using the smaller cut set at
n=16 for these high roots, but it is an experimental observation, not a
claim that the six-cut model is infeasible-slower in general.

## 3. Root rank 2 (root prime 13): pending

Both a four-cut run (`log_r2_b4.log`) and a six-cut run
(`log_r2_b6.log`, `+ubound,globals`) were launched at 05:16:44 CST.
A third, **conditional** run (`log_r2_b7.log`) added
`allused,ubound,globals` to the four cuts; `allused` is valid only given
the already established n<=15 exclusions, so this variant is explicitly
conditional. It was launched at 05:28:37 CST.

Final status: at 05:33:02 CST (16.4 minutes after launch) the four-cut
and six-cut runs were still in the root LP, and the conditional variant
(4.6 minutes after launch) was also still in the root LP. The only
progress lines were the MIP-start snapshots at 41.5 s, 44.6 s and
166.5 s respectively; there was no incumbent and no final status. All
three were killed manually at 05:33:24 CST. These runs are `[searched]`
only and supply **no** exclusion. Root rank 2 remains `[open]` in this
report. This reproduces the earlier difficulty of root rank 2 and is
consistent with `research/n16_forgoing/REPORT.md` §2, where the six-cut
run at root 2 was killed after about ten minutes in the root LP.

## 4. Validation on the known `[5,7]` tree `[verified]`

The same scripts and scratch highspy were checked on the known feasible
pool `P=[5,7]`, root rank 0:

- four cuts `reach,boundary,rootf4,second`: `kOptimal`, objective
  `sumx=2`, `sum_f=11`, `nz_x=2`, max fractional part 0
  (`log_validate57_cuts4.log`, `sol_validate57_cuts4.npy`);
- six cuts (including `ubound,globals`): `kOptimal`, `sumx=2`,
  `sum_f=11` (`log_validate57.log`);
- `decode_verify.py --n 2 --rootp 0 --pool 5,7` on the four-cut solution:
  `maxfrac x,f,w,g = 0`, structural checks
  root/type/flow/direction/conservation PASS, decoded `types=2`,
  `leaf_units=11`, `directions=3`, `max_dir_usage=4`
  (`decoded_validate57_cuts4.npz`).

Therefore neither the model nor the four-cut set removes the known
feasible tree, and the decoder path is verified. No n=16 feasible
solution existed to decode.

## 5. Consequence and exact boundary

- **`[computer-assisted]`** Root ranks 4--15 at n=16 are excluded under
  the four unconditional cuts; with the earlier ranks 0,1,3 this
  excludes 15 of the 16 root ranks. Rank 2 remains open here.
- If root rank 2 were also excluded, then (since the model allows unused
  primes and all roots are covered) no finite 4-admissible forgoing tree
  would exist over any subset of the 16 primes, hence none with at most
  16 split primes; this is still solver-status evidence.
- The forgoing-tree model is a restricted recursive subclass. General
  4-covers can cross; the verified p=5, n=8 3-cover already contains
  crossing boxes. Nothing here changes the general status
  `r*_7(n)=5` (5<=n<=12), `4 <= r*_infty(7) <= 5`, or the explicit
  5-cover upper bound.
- n>=17 forgoing trees and all general covers remain `[open]`.

## 6. Files, memory, and reproducibility

Scratch directory `.work/p7_forgoing16/` contains:

- `run_root.sh`: wrapper around the unmodified
  `research/n16_forgoing/run_n16.py`; outputs stay in this directory.
- `log_r{4..15}_b4.log`, `time_r{4..15}_b4.log`: the twelve successful
  exclusions; `log_r12_b6.log` (killed six-cut attempt, `[searched]`).
- `log_r2_b4.log`, `log_r2_b6.log`, `log_r2_b7.log` (killed root-2
  attempts, `[searched]`; see §3), `pid_r*`,
  `wrapper_r*.log`.
- Validation: `log_validate57.log`, `log_validate57_cuts4.log`,
  `sol_validate57.npy`, `sol_validate57_cuts4.npy`,
  `decoded_validate57_cuts4.npz`, `time_validate57*.log`.
- `summarize_runs.py`: parses the RESULT/info lines and time files into
  the table of §2; `NOTES.md`: running notes.
- `pylibs/`: scratch install of highspy 1.16.1 (`pip install --target`).

Resource notes: at most two MILPs (2 threads each) were run
concurrently; per-process peak RSS in the completed runs ranged from
2.75 to 9.73 GiB. Total wall span from the first launch (04:52) to the
last four-cut completion (05:16) was about 24 minutes; the twelve
HiGHS solve times sum to about 1,060 s. The host was shared with heavy
other load (load average up to about 110 early on), so wall times
include contention.

Reproduction: from the repository root,

```
PYTHONPATH="$PWD/.work/p7_forgoing16/pylibs:$PWD/research/n16_forgoing" \
  python3 research/n16_forgoing/run_n16.py --n 16 --model base \
  --rootp R --threads 2 --tl 900 \
  --cuts reach,boundary,rootf4,second --obj sumx --presolve on \
  --save .work/p7_forgoing16/sol_rR.npy
```

for `R` in `4,5,6,7,8,9,10,11,12,13,14,15`.

## 7. Evidence status

- Solver statuses `kInfeasible` (1 node, no incumbent) are
  `[computer-assisted]`; no independent Farkas/LP certificate was
  produced. They are conditional on HiGHS 1.16.1 floating-point presolve
  and root-LP behaviour, as in the earlier n<=15 reports.
- The root-2 runs were killed in the root LP without a solver status;
  they are `[searched]` only and provide no exclusion.
- The known-tree reconstruction is `[verified]` by exact integer
  checks of the returned solution and flow decomposition.
