# P(12,4) residual S6d closure via depth-1/2/4 specified-point tables

*Independent scratch subagent `p12-shallow-tables`, 2026-12-28. All new files are
under `.work/p12_shallow_tables/`. No Git-tracked file was modified, staged,
committed, or pushed. This is the squarefree box-cover checkpoint model for
P(12,4), not the official Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

1. Starting from the authoritative complete-transport baseline of **2,676
   missing `(root,q)` pairs on 25 four-edge roots** (`h=2: 1,990`, `h=3: 686`;
   `missing_no_deeper: 504`, `missing_witness: 2,172`), this work produced and
   verified **439 globally robust exact integer specified-point S6d test
   tables**:
   - 343 depth-1 tables,
   - 79 depth-2 tables,
   - 17 depth-4 tables,
   - no depth-3 or depth-5 tables.
2. With the 439 robust tables added to the existing 1,146 base records, the
   authoritative complete adaptive recursion under **complete label transport**
   gives:

   ```text
   base tables 1146 with ours 1585 added records 439
   BASE missing 2676
   NEW counts {'singletons': 1907, 'deeper': 901, 'empty': 75}
   NEW missing 0     covered 2676     gained 0
   ROOTS CLOSED: all 25
   ```

   Every one of the 25 roots is closed; no `(root,q)` pair from the 2,676-pair
   baseline remains missing. The five `noDeep` roots lose all 504 of their pairs
   and close at the singleton stage. The final proof is the robust-only run
   `census_no_targeted.json`/`census_no_targeted.log` using
   `accepts_no_targeted/` (439 files).
3. Three additional **targeted** depth-1 records were generated during
   exploration and are **excluded from the final certificate**. They are not
   globally robust, their global robust margins are negative, and the final
   robust-only census closes all 25 roots without them. They remain in
   `accepts/` only as exploratory/diagnostic files; they are not in
   `accepts_no_targeted/` and are not counted in `final_summary.json`.
4. Conditional on the accepted S6d theorem and the already accepted upstream
   reduction to these 25 residual roots, this excludes P(12,4) in the present
   squarefree box-cover checkpoint. The meaning is the usual P(12,4) exclusion,
   not a cover: **P(12,4) is excluded**, and the known bound remains
   `4 <= r*_infty(7) <= 5`. This work does **not** prove `r*_infty(7)=5`; it
   does not supply the matching lower bound or value 5. It also does not by
   itself settle the general `Q_13` problem, which can require additional
   arguments (for example the separate append-only/imprimitive limitations).
5. This is **scratch, not independently audited, not committed**. The parent
   lead independently reran `census_shallow.py` with the 439 robust tables and
   reported the same `2,676 -> 0`, 25/25 roots closed result (the
   `census_no_targeted` run).

## 1. Inputs and baseline

The starting baseline is the complete-adaptive, complete-label-transport census
of `.work/p12_deep_tables/census_complete.json` (the corrected baseline of the
deep-table report):

- 25 residual roots, 2,676 missing pairs;
- `missing_witness = 2,172`, `missing_no_deeper = 504`;
- by levels label: `h=2: 1,990`, `h=3: 686`.

Base table records loaded from the authoritative sources are 1,146 in total:
the 994 published tables in `artifacts/slice_n12/tables.txt`, the promoted h=5
`levels.txt` weights, the cleanup root-level candidates from
`.work/p12_cleanup/partial_coverage.json`, the four accepted robust root tables,
and the three accepted root-level repair tables (deduplicated as in
`verify_census_complete.py`). No new root-level table (`f=0`) is added here; all
439 final new records have `f >= 1`.

The reduction from the saturation lemma and the previous finite S6d certificates
to these 25 residual roots is taken from the authoritative reports as fixed
input; this report does not independently re-audit the h=5 roots or other
upstream components. It closes the current 25-root residual baseline.

## 2. Method

### 2.1 Specified-point tables and exact criterion

For an edge list `E` and a canonical specified point set `S` of size `f`, a
table is a nonnegative integer weight function `w` on `free_points(E) \ S`,
constant on the groups of `check.expand(E, S, text)`. Its exact S6d gap is
`gap(w, f, None)` from `artifacts/slice_n12/check.py`; all final arithmetic is
integer. The table is used at the branch `S` for a hole `q` exactly when, for
some complete canonicalization image `q'` of `q`, the transported margin is
positive:

```text
gap(w, f, None) - (D/9) * w(q') > 0,        D = 25,084,434,375, D/9 = 2,787,159,375.
```

Every table used in the final certificate is **globally robust**:

```text
gap(w, f, None) - (D/9) * max_{q' in free(E)\S} w(q') > 0.
```

Such a table kills the specified branch `S` for every hole position and every
complete label-transport image at once. No targeted table is used in the final
proof; the three exploratory targeted records are excluded (Section 6.4).

### 2.2 Canonicalization and complete transport

All survival and table-pass computations use the correct complete transport:
`canonical` uses a partial injection of the y/z labels, and a hole whose label
is outside the partial domain may map to any unused label of the same block.
The table pass in `census_shallow.py` uses the same `transport.q_possibilities`
as `.work/p12_deep_tables/verify_census_complete.py`. It does not use the old
fallback `my.get(q[1], q[1])`.

### 2.3 LP discovery and exact verification

LP discovery is `[numerical]` only. The work reuses the corrected cutting-plane
`GroupLP` implementation (`deep_lp.py` from `.work/p12_deep_tables`, imported
read-only) for a fixed specified set `S` and the robust objective
`gap - (D/9) max_q w(q)`. The LP variables are the group-constant weights; the
objective is validated at every exact acceptance by an exact integer gap.

Exact verification is in `exact_verify.py`:

- every candidate is re-expanded with `check.expand` and checked to vanish on
  `S` and to lie in `[0,100000]`;
- `check.gap(w, f, None)` is recomputed with NumPy;
- an independent pure-Python arbitrary-precision implementation
  `gap_pure_fixed` recomputes the same score/gap with Python integers only
  (reusing the pure `ray_score` routine of
  `.work/p12_robust_completion/pure_s6d.py` and the corrected
  `(4-f) * peak` term); the two must agree exactly;
- for robust acceptance, the exact integer margin
  `gap - (D/9) max(w)` must be positive.

`verify_accepts.py` re-reads all generated table files (442 records) and
rechecks every one of these exact properties. Its final output
(`verify_accepts_final.log`) is:

```text
VERIFIED 442 tables; all pure==check.gap: True all robust>0: False
```

The `all robust>0: False` reflects exactly the three excluded targeted records
(Section 6.4); all other 439 are robust. For the final proof,
`derive_robust_verification.py` filters to the 439 records with positive robust
margin, checks that each file in `accepts_no_targeted/` is byte-identical to
the verified file in `accepts/`, and records:

```text
VERIFIED 439 robust tables; all pure==check.gap: True; all robust_margin>0: True
```

### 2.4 Hitting sets and final closure check

Closure is measured only by the authoritative full recursion, not by counting
positive margins. The recursion tries, for each `q`, the empty set, all
surviving singletons, all surviving pairs, all surviving triples, the surviving
four-point sets, and all 15 allocation tables. A pair `(root,q)` is closed only
when no surviving four-point branch (and allocation) remains, or when the
recursion reaches a singleton stage with `|U| < 4`.

For certain hard roots, surviving four-point branches were enumerated by
`branch_freq.py`. Their canonical Q classes were hit by canonical pair classes
(`hitting_set.py`, `hitting_set_milp.py`) or handled directly at depth four.
The MILP hitting-set computations and LP objectives are `[numerical]`
discovery aids; the eventual certificates are the exact accepted tables and
the exact full census. No closure claim is derived from a single-table margin.

## 3. First-round depth-1 scan

The baseline has **396 distinct canonical surviving singleton classes** in
total over the 25 roots. `stats_depth1.py` enumerates surviving singletons for
every baseline `(root,q)` and aggregates by `(root, canonical({p}))`. The
highest-frequency classes, such as `1111222240414243:104` (2,320 occurrences
over 117 q), collapse many actual labelled points into one canonical table
lookup, which is why depth-1 tables can prune large numbers of branches.

A first round of robust depth-1 LP discovery was run for every canonical
singleton class of every root. Across the 25 roots this accepted **343 robust
depth-1 tables**. The five `noDeep` roots (102/80/111/103/108 baseline pairs)
had all 188 of their singleton classes accepted; the complete census then
closed all 504 noDeep pairs, with the roots returning zero missing.

For 17 of the 25 roots, depth-1 robust tables alone are enough for the final
census to return zero missing (the root may close with `|U| < 4`, not
necessarily with every singleton table accepted). For the remaining eight
roots, some singleton classes had negative robust LP objectives or failed
integer rounding; these were completed with depth-2/4 tables. No targeted table
is used in that final proof.

The final certificate's depth-1 part is 343 globally robust tables; no depth-1
table is claimed to be a pair closure by itself.

## 4. Hard roots completed at depth 2 or 4

The eight roots not closed by robust depth-1 tables alone are listed below.
All counted tables are globally robust and exact. The table counts are the
robust-only counts from `final_summary.json`.

| root | robust f1 accepted / classes | additional robust tables used | final result |
|---|---:|---|---|
| `1111222204444546` | 1 / 2 | 1 f4 (`040041042043`) | 112 -> 0, closed |
| `1111222204142434` | 11 / 16 | 7 f2 | 114 -> 0, closed |
| `1111222204142444` | 13 / 19 | 6 f2 | 114 -> 0, closed |
| `1111222240414243` | 16 / 18 | 3 f4 | 117 -> 0, closed |
| `1111222240414244` | 12 / 18 | 5 f2 + 3 f4 | 116 -> 0, closed |
| `1111222240414445` | 8 / 16 | 20 f2 | 115 -> 0, closed |
| `1111222240444546` | 12 / 19 | 21 f2 + 5 f4 | 114 -> 0, closed |
| `1111222244454647` | 9 / 15 | 20 f2 + 5 f4 | 113 -> 0, closed |

### 4.1 `1111222204444546`

This root has only two canonical singleton classes. Class `114` was robust
depth-1 and accepted. Class `040` (four actual points `(0,4,0),(0,4,1),(0,4,2),
(0,4,3)`) had a negative robust depth-1 LP; after the accepted f1 table it
remained for 108 q as exactly a four-point set. The canonical Q is
`040041042043`. A robust depth-4 table at that Q was accepted and the full
census closed all 112 pairs (the four q already in the Q had `|U|=3`, hence
`singletons`; the other 108 became `deeper`). This is the direct fix of the old
"one depth-4 table kills only one branch" issue: here that branch was the only
surviving one.

### 4.2 `1111222204142434` and `1111222204142444`

For `4142434` the five robust-negative singleton classes were
`105,115,125,135,144`. The surviving four-point classes were 181 canonical Q
classes. The canonical pair classes among them numbered 20, and an exact MILP
found a minimum pair hitting set of size 7:

```text
105106, 105115, 105116, 115116, 125126, 125144, 135136.
```

All seven robust f2 LPs were positive and all seven tables were accepted. The
robust-only complete census closes the root 114 -> 0 without any targeted table.

For `4142444` the six robust-negative classes were
`040,105,115,125,134,154`; the minimum pair hitting set had size 6:

```text
040041, 040115, 105106, 115116, 125126, 154164.
```

All six robust f2 tables were accepted. The robust-only complete census closes
the root 114 -> 0 without any targeted table.

### 4.3 `1111222240414243` and `1111222240414244`

`40414243` had two failed singleton classes (`104` and `044`). After the
accepted f1 tables, all surviving four-point branches collapsed to exactly three
canonical Q classes:

```text
044104114124, 044105115125, 104114124134.
```

Robust depth-4 LPs for all three were positive; all three exact tables were
accepted, and the census closed 117 -> 0 (all with `deeper`).

`40414244` had six failed singleton classes. Five robust f2 tables
(`104114,105106,105115,105154,154164`) reduced the remaining Q classes to three
(`043045104106`, `043045104116`, `043045104154`). Each contained the
robust-negative pair `043045`; instead of forcing that pair, robust depth-4
tables were accepted directly for the three Q classes. Census: 116 -> 0.

### 4.4 The last three roots

For `40414445`, a pair hitting-set search found that the initial robust-negative
pairs could not be replaced completely. After excluding all robust-negative
pairs, the accepted robust-positive f2 tables covered all but three Q classes.
Three additional robust-positive pairs `046105`, `105106`, `105242` (their
robust LPs were all positive) were accepted; 20 robust f2 tables in total, and
the census closed 115 -> 0. Robust f4 tables for the three exceptional Q classes
were tested and were positive too, but were not needed after the three f2 pairs
were accepted; they are not part of `accepts/`.

For `40444546`, the surviving Q classes numbered 335. A minimum pair hitting set
had size 12, but several candidates were robust-negative. After excluding the
negative pairs, 330 Q classes were hit by 21 robust-positive pair tables; five
Q classes of the form `04104204310*` had only negative pairs and were handled
by five robust depth-4 tables. All 114 pairs closed.

For `44454647`, the surviving Q classes numbered 270. After excluding
robust-negative pairs, 20 robust-positive f2 tables hit 265 Q classes and five
exceptional Q classes (`04004104204*`/`04004104210*`) were handled by five robust
depth-4 tables. All 113 pairs closed.

For completeness, exact minimum depth-3 hitting sets were computed by MILP for
the last three roots, but their sizes were 44, 50, and 41 triple classes
respectively. They were not used; depth-2 hitting sets plus depth-4 tables were
smaller and successful. No f3 or f5 tables were accepted.

## 5. Final robust-only complete adaptive census

The final proof run is:

```sh
python3 census_shallow.py --accepts accepts_no_targeted --out census_no_targeted.json
```

It loads the base 1,146 records plus the 439 robust accepted records (1,585
total) and runs the full adaptive recursion on every free q of all 25 roots with
complete label transport. Output (`census_no_targeted.log`):

```text
base tables 1146 with ours 1585 added records 439
BASE missing 2676
NEW counts {'singletons': 1907, 'deeper': 901, 'empty': 75} missing 0 by_h {}
COVERED 2676 GAINED 0 ROOTS_CLOSED [all 25 roots]
```

`census_no_targeted.json` records all 25 roots in `roots_closed`,
`new_missing = 0`, `covered_count = 2676`, `gained = []`, and per-root
`new_byroot` all zero. The 25 roots are exactly those of the baseline; no
baseline root is left.

The counts are consistent: the baseline total number of free-q statuses over
these roots was 2,883; the final statuses are singletons 1,907, deeper 901, and
empty 75, totaling 2,883, with zero missing.

As a redundancy check only, the superset run with all 442 generated files
(`accepts/`, `census_final.json`/`census_final.log`, 1,588 records including
the three excluded targeted records) also gives missing 0 and the same counts.
The final certificate is the robust-only 439-table run, not this superset.

## 6. Table inventory

### 6.1 Counts

| depth | robust tables used in final proof |
|---|---:|
| f=1 | 343 |
| f=2 | 79 |
| f=3 | 0 |
| f=4 | 17 |
| f=5 | 0 |
| **total** | **439** |

All table texts used in the final proof are in `accepts_no_targeted/*.txt`, one
table per file, in the `root:scode text` form used by the checker. The scode is
the concatenation of canonical point triples: 3 chars for f=1, 6 for f=2, 12
for f=4. The integer weights are in the order of
`check.expand(E, fixed, text)`. All weights lie in `[0,100000]`; every table
vanishes on its specified set. `final_summary.json` contains one record per
robust accepted table with root, scode, depth, exact gap, max weight, and robust
margin.

### 6.2 Per-root table counts (final robust certificate)

| root | baseline missing | final missing | f1 robust | f2 robust | f4 robust |
|---|---:|---:|---:|---:|---:|
| `1111222204051424` | 105 | 0 | 5 | 0 | 0 |
| `1111222204051444` | 105 | 0 | 5 | 0 | 0 |
| `1111222204142434` | 114 | 0 | 11 | 7 | 0 |
| `1111222204142435` | 102 | 0 | 31 | 0 | 0 |
| `1111222204142440` | 80 | 0 | 36 | 0 | 0 |
| `1111222204142444` | 114 | 0 | 13 | 6 | 0 |
| `1111222204142445` | 111 | 0 | 41 | 0 | 0 |
| `1111222204142544` | 103 | 0 | 41 | 0 | 0 |
| `1111222204144044` | 106 | 0 | 6 | 0 | 0 |
| `1111222204144445` | 107 | 0 | 5 | 0 | 0 |
| `1111222204144454` | 115 | 0 | 16 | 0 | 0 |
| `1111222204404144` | 114 | 0 | 5 | 0 | 0 |
| `1111222204404445` | 113 | 0 | 5 | 0 | 0 |
| `1111222204404454` | 114 | 0 | 5 | 0 | 0 |
| `1111222204444546` | 112 | 0 | 1 | 0 | 1 |
| `1111222204444554` | 105 | 0 | 6 | 0 | 0 |
| `1111222204445464` | 114 | 0 | 7 | 0 | 0 |
| `1111222240414243` | 117 | 0 | 16 | 0 | 3 |
| `1111222240414244` | 116 | 0 | 12 | 5 | 3 |
| `1111222240414445` | 115 | 0 | 8 | 20 | 0 |
| `1111222240414454` | 51 | 0 | 3 | 0 | 0 |
| `1111222240444546` | 114 | 0 | 12 | 21 | 5 |
| `1111222240444554` | 108 | 0 | 5 | 0 | 0 |
| `1111222244454647` | 113 | 0 | 9 | 20 | 5 |
| `1111222244454654` | 108 | 0 | 39 | 0 | 0 |
| **total** | **2,676** | **0** | **343** | **79** | **17** |

### 6.3 f=2 and f=4 table codes by root

All are globally robust exact tables. Codes are canonical specified point sets.

```text
1111222204142434 f2: 105106, 105115, 105116, 115116, 125126, 125144, 135136
1111222204142444 f2: 040041, 040115, 105106, 115116, 125126, 154164
1111222204444546 f4: 040041042043
1111222240414243 f4: 044104114124, 044105115125, 104114124134
1111222240414244 f2: 104114, 105106, 105115, 105154, 154164
1111222240414244 f4: 043045104106, 043045104116, 043045104154
1111222240414445 f2: 042154, 042155, 046104, 046105, 104106, 104114, 104115, 104154, 105106, 105115, 105154, 105155, 105242, 106107, 106116, 106117, 154164, 154165, 155165, 242243
1111222240444546 f2: 041242, 047104, 047106, 047107, 047108, 104105, 104106, 104107, 104114, 104117, 105106, 105107, 105115, 105117, 106107, 106116, 106117, 107108, 107117, 107118, 241242
1111222240444546 f4: 041042043047, 041042043104, 041042043105, 041042043106, 041042043107
1111222244454647 f2: 048104, 048105, 048106, 048107, 104105, 104106, 104107, 104114, 104115, 104116, 104117, 105106, 105107, 105115, 105116, 105117, 106107, 106116, 106117, 107117
1111222244454647 f4: 040041042048, 040041042104, 040041042105, 040041042106, 040041042107
```

All f=1 table codes and weights are in `accepts_no_targeted/` and in
`final_summary.json`. No f3 or f5 tables are present.

### 6.4 Excluded exploratory targeted records

Three targeted depth-1 records were generated during exploration and are
**unused/diagnostic/possibly invalid for closure**; they are excluded from the
final proof:

```text
accept_1111222204142434_105_t13.txt  (root 1111222204142434, scode 105)
accept_1111222204142434_105_t26.txt  (root 1111222204142434, scode 105)
accept_1111222204142444_040_t33.txt  (root 1111222204142444, scode 040)
```

Their global robust margins are negative, and the robust-only census
`census_no_targeted.json` closes all 25 roots without them. They remain only in
the exploratory `accepts/` directory (442 files); they are not in
`accepts_no_targeted/` and are excluded from `final_summary.json`. No claim in
this report depends on them.

## 7. Reproduction

From the repository root (Python 3.11+; NumPy and SciPy are used for LP/MILP
discovery; exact acceptance uses NumPy for `check.gap` plus the pure-Python
big-integer path):

```sh
# verify all generated exploratory records (442 files); reports robust>0 check
python3 .work/p12_shallow_tables/verify_accepts.py

# derive the 439 robust-only certificate verification and confirm the
# accepts_no_targeted files are byte-identical to the verified robust files
python3 .work/p12_shallow_tables/derive_robust_verification.py

# authoritative final complete adaptive census with the 439 robust tables
python3 .work/p12_shallow_tables/census_shallow.py \
    --accepts accepts_no_targeted --out census_no_targeted.json

# robust-only machine-readable summary
python3 .work/p12_shallow_tables/final_summary.py
```

Discovery scripts used for completeness (optional; the accepted tables are
already in `accepts_no_targeted/`):

```sh
python3 .work/p12_shallow_tables/stats_depth1.py
python3 .work/p12_shallow_tables/batch_robust.py <root> --max-iter 400 --min-iter 60 --workers 8
python3 .work/p12_shallow_tables/branch_freq.py <root> --census census_selected_<tag>.json
python3 .work/p12_shallow_tables/hitting_set_milp.py <root> branch_freq_<root>.json --f 2 \
    --exclude <negative-codes> --drop-q <special-Q-codes>
```

To reproduce a single-root closure, use
`census_selected.py --which <root> --out census_selected_<tag>.json`; the full
final result should be obtained from `census_shallow.py`, not by summing
single-root runs, to avoid any double counting.

LP objectives and MILP hitting-set objectives are discovery only. The accepted
tables in `accepts_no_targeted/` are already the exact integer certificates;
rerunning the LPs is not necessary to verify the final census. The final census
uses only these robust tables plus the base records, through the exact
`check.gap` and complete transport.

## 8. Evidence labels and limitations

- `[verified]` All 439 robust accepted tables: exact integer weights in
  `[0,100000]`, vanish on the specified set, exact `gap` from the accepted
  checker equals the independent pure-Python big-integer `gap`, and exact
  global robust margin `gap - (D/9) max(w)` is positive.
- `[verified]` The final complete adaptive census with complete label transport
  (`census_no_targeted.json`): base 2,676 missing; new 0 missing; covered 2,676;
  all 25 roots closed; status counts `singletons 1907`, `deeper 901`,
  `empty 75`; no gained pairs. A superset run with the three excluded targeted
  records gives the same result but is not used as the certificate.
- `[verified]` The final closure is not a single-table margin diagnostic; it is
  the full recursion after all 439 robust tables plus the base records.
- `[numerical]` All LP objectives and MILP (hitting-set) optima; no exact dual
  certificates were extracted. Negative LP objectives are not used as proofs of
  nonexistence.
- `[computer-assisted]` The MILP/hitting-set route and LP discovery.
- `[proved]` Conditional on the accepted S6d theorem, each robust table excludes
  its specified branch whenever the exact transported margin is positive; the
  exhaustive adaptive recursion then excludes every `(root,q)` on the 25 roots.
  Combining with the already accepted upstream reduction yields the P(12,4)
  exclusion.
- `[open]` Independent audit of this scratch closure, merge into tracked
  status/certificate files, and any re-verification of upstream components not
  repeated here. This work does not prove `r*_infty(7)=5`, does not produce a
  cover, and does not resolve the general `Q_13` problem.
- The official Erdős–Selfridge / Erdős #7 odd-covering problem is unrelated and
  remains open.

## 9. Files

- `census_no_targeted.json`, `census_no_targeted.log` — **authoritative final
  robust-only census** with the 439 tables and 25/25 roots closed.
- `accepts_no_targeted/` — 439 robust table files used in the final proof.
- `verify_robust_accepts.json`, `verify_robust_accepts.log` —
  robust-only exact verification (derived from the already verified 442 files;
  accepts_no_targeted copies are byte-identical).
- `verify_accepts_final.log`, `verify_accepts_final.json` — exploratory
  verification of all 442 generated files; the three targeted records are
  excluded from the proof and are not robust.
- `final_summary.json`, `final_summary.log` — robust-only machine-readable
  table inventory and per-root closure summary (`total_robust_tables = 439`,
  `excluded_targeted = 3`).
- `census_final.json/log`, `accepts/` — superset exploratory run with all 442
  files (same missing 0); not the final certificate.
- `census_full_closure.json/log` — copy of the earlier 442-file superset
  `census_final.*` for convenience; the final robust-only result is
  `census_no_targeted.*`. An independent parent rerun of the superset gave the
  same closure result.
- `stats_depth1.json`, `stats_depth1.log` — baseline singleton frequency data.
- `branch_freq_*.json/log`, `hitting_milp_*.json`, `final_summary.py`, and the
  batch/LP helper scripts — discovery and audit trail.
- `SHA256SUMS` — checksums for the files in this directory; regenerate after
  any edit. A separate robust-certificate hash manifest may be kept as
  `SHA256SUMS.robust_tables`.

```sh
# regenerate checksums (after any file change)
cd .work/p12_shallow_tables
find . -type f ! -name SHA256SUMS ! -name SHA256SUMS.robust_tables \
  | LC_ALL=C sort | xargs shasum -a 256 > SHA256SUMS
# optional robust-only certificate manifest
( cd accepts_no_targeted && shasum -a 256 * > ../SHA256SUMS.robust_tables )
```
