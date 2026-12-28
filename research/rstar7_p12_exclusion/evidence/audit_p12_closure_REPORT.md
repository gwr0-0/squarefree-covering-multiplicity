# Adversarial audit of the P(12,4) closure

*Independent subagent `audit-p12-closure`, 2026-12-28. All new files are under
`.work/audit_p12_closure/`. No Git-tracked file was modified, staged, committed
or pushed. This is the squarefree box-cover checkpoint model, not the official
Erdős–Selfridge / Erdős #7 odd-covering problem.*

## 0. Verdict

**PASS — the P(12,4) exclusion is independently verified** using the **439
robust accepted tables** (`accepts_no_targeted/`), together with the accepted
S6b/S6d theorems and the saturation reduction.

Precise qualifications:

1. **The valid robust certificate is 439 tables, not 442.** The three
   `*_t*.txt` tables are exact S6d tables with positive gaps, but all three
   fail the robust test `gap - (D/9) max w > 0` (they have `max w = 100000`).
   They are not needed: deleting them leaves the full census at `missing = 0`.
   They must not be counted as robust tables.
2. **The 439 tables are robust-exact, but they are not inclusion-minimal.**
   Removing one of 138 of them still leaves every root closed; a greedy
   inclusion-minimal subset (relative to the fixed robust base tables) uses
   **420** accepts and still closes all 458 four-edge roots. The word
   “minimal” in the assignment should mean “the robust-exact subset”, not
   “irredundant”.
3. **No base cleanup table is needed.** Dropping all 35 cleanup records still
   gives `missing = 0` on all 458 roots. All non-robust base tables can also
   be dropped: a robust-only census closes all 458 roots.
4. **The four old accepted root tables are essential.** Removing them leaves
   193 missing pairs on four roots. They are robust and must stay in the base.
5. **No transport/sampling assumption is needed for the final closure.** The
   final proof closes using only robust tables, whose margin is independent of
   the hole image. The authoritative complete-transport code was additionally
   audited and found sound on a large sample.

The mathematical chain is conditional only on the accepted S6b/S6d theorems and
the saturation lemma. **S6b/S6d do not invoke SCAL.** The main bracket
`4 <= r*_infty(7) <= 5` is unchanged; P(12,4) exclusion does **not** by itself
imply `r*_infty(7) = 5`.

## 1. Integrity and inputs

- Git HEAD: `fb159a2` (`Archive p=11 n=36 closure and recent p=7 structural bounds`).
- `git status --short` shows only the four pre-existing untracked root logs; no
  tracked modification.
- `python3 -B scripts/verify_core.py`: `CHECKPOINT VERIFICATION: PASS`,
  including `[PASS] manifest integrity: 1253 files`.
- SHA-256 of the principal inputs:

| file | SHA-256 |
|---|---|
| `artifacts/slice_n12/tables.txt` | `2e7b99adf8b04c540f3303b831a649f765af9f30d1e858aea2fde2ee4563f401` |
| `artifacts/joint_prefix/levels.txt` | `5eb1ece1d9ca8ee9587d59e595ca577256c5223cc3f79ea6fc84d5d281623a6e` |
| `artifacts/slice_n12/check.py` | `ed88a0992907d50333830e62b44c808c243ff7489c1252a33c92a90a5f212a6d` |
| `artifacts/joint_prefix/check.py` | `7ed518e61c28b658fb5fb4cd8d38427d6a03e9850c2f9246d92a8de3082b93ea` |
| `artifacts/weighted_prefix/check_n11.py` | `e496ed0d0731095b4be40c7772a39463919d339b420b325f38bff3b43f6b3ae2` |
| `.work/p12_cleanup/partial_coverage.json` | `14a1092ced4bf22c2869c0a32f77c3e92fb48600aa9db64157046b86a3e042b0` |
| `.work/p12_deep_tables/census_complete.json` | `e02291830fd82bd006de4a6a4ee570e504ed81c6428367eeb3a9175be5f8480e` |
| `.work/p12_shallow_tables/census_no_targeted.json` | `cd29660ade3b198896d807a8078ff3b2f33218f4f15869e2eebba1280e5c835f` |

- `sha256sum -c` passes the recorded `SHA256SUMS` manifests in
  `.work/p12_deep_tables/` and (from the repo root) `.work/p12_cleanup/`.
- The 439 `accepts_no_targeted` files have aggregate hash
  `8390c5f68253ed8e9cc53e9e3e187346fb6d5362f840bf76e2e147ec82469a7c`,
  where the aggregate is SHA-256 over the sorted `filename  file_sha256` lines.
  The 442 files in `accepts/` have aggregate hash
  `2edfc020419aed716d1f8cb64a78feb108d3bc9344eb92b2e1e0b59edc94d4e5`.
  All 439 files are byte-identical to their namesakes in `accepts/`.
  Individual file hashes are in `tables_verified.json`.

## 2. Exact table verification

`verify_tables.py` re-reads every table from disk, re-expands it with
`artifacts/slice_n12/check.py`, computes the gap both with `check.gap` (NumPy)
and with an independent pure-Python big-integer implementation, and checks the
fixed-set support and robust margin.

### 2.1 Accepted shallow tables

| set | files | distinct keys | f=1 | f=2 | f=3 | f=4 | f=5 | gap==pure | robust>0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `accepts/` | 442 | 441 | 346 | 79 | 0 | 17 | 0 | all | 439 |
| `accepts_no_targeted/` | 439 | 439 | 343 | 79 | 0 | 17 | 0 | all | 439 |

For all 442:

- every specified-set code is canonical (`canonical(root,S) == S`);
- every specified point is in `free_points(root)`;
- every weight is an integer in `[0,100000]`, and the weight at every fixed
  specified point is exactly 0;
- `check.gap == pure_gap` for every table;
- every fixed size is 1, 2 or 4 (f=3 and f=5 do not occur).

For the 439 robust tables:

- all 439 robust margins are strictly positive;
- all have `max w = 100000`;
- minimum gap `293,142,143,966,180`; minimum robust margin
  `14,426,206,466,180`, attained by `accept_40444546_f2_041242.txt`;
- they add a new robust code to the table set in every case: 257 are new
  canonical codes, and 182 reuse a base code that previously had only
  non-robust records. None overlaps an existing robust base code.
  Final robust codes = 863 base robust codes + 439 = **1302**.

The three excluded targeted files are valid exact S6d tables (positive gap,
correct support) but non-robust:

| file | fixed key | gap | max w | robust margin |
|---|---|---:|---:|---:|
| `accept_1111222204142434_105_t13.txt` | `1111222204142434:105` | 158,189,104,213,685 | 100,000 | -120,526,833,286,315 |
| `accept_1111222204142434_105_t26.txt` | `1111222204142434:105` | 156,389,095,138,205 | 100,000 | -122,326,842,361,795 |
| `accept_1111222204142444_040_t33.txt` | `1111222204142444:040` | 48,520,039,580,925 | 100,000 | -230,195,897,919,075 |

Under complete per-q transport they have positive margins for 36, 36 and 14
holes respectively, so they are legitimate per-q tables; they are simply not
robust and are not needed for closure. The existing
`verify_accepts_final.log` already records `all robust>0: False` for the 442
set. `verify_accepts.py` only prints that Boolean and exits 0 even when it is
false; it should not be used as a pass/fail gate without an assertion.

### 2.2 Baseline 1146 records

`verify_base.py` recomputes every gap with the pure big-integer path, including
the allocation-refined first-stage term for the 15 allocation tables.

| source | records | robust | non-robust |
|---|---:|---:|---:|
| published `tables.txt` | 994 | 746 | 248 |
| promoted h=5 from `levels.txt` | 113 | 113 | 0 |
| cleanup root candidates | 35 | 0 | 35 |
| old accepted robust root tables | 4 | 4 | 0 |
| **total** | **1146** | **863** | **283** |

- All 1146 records satisfy `check.gap == pure_gap` (0 mismatches).
- There are 1123 distinct base codes; 16 codes carry more than one record
  (23 extra records). A loader that overwrote same-key records would lose
  tables; `load_tables` and `load_tables_with_accepts` instead store a list and
  append. Our independent loader retained all records.
- All 113 promoted h=5 tables agree with
  `.work/p12_repair5/h5_s6d_cert.json` in gap and maximum weight. Their minimum
  robust margin is `38,613,844,330,865` (class `1111222200014041`, gap
  `66,485,438,080,865`, max w `10,000`).
- The minimum published robust margin is `442,950,401,340`
  (`1111222204142444:145`). The four accepted root margins are
  `601,646,391,585` (`...0541415`), `32,406,789,503,145` (`...144455`),
  `126,582,297,752,085` (`...404145`) and `1,076,113,775,245` (`...455464`).
- The 35 cleanup records are all non-robust root-level tables and are not
  needed for closure.

## 3. Independent adaptive census (no cached census input)

`audit_census.py` rebuilds the table set from the raw files (never from
`census_complete.json`), and implements its own adaptive recursion and table
lookup. For a table keyed by the canonical subset `S`, it enumerates **all**
block-preserving label maps fixing every edge endpoint and sending the labelled
subset `P` onto `S`, by enumerating all point bijections `P -> S`; it then
enumerates all allowed images of the hole. This is stronger than the tested
`q_possibilities` completion at the map level. Table positivity uses the
transported `w(q')` for per-q tables and simply tests the robust margin for
robust tables. The recursion checks, in order: empty set, all surviving
singletons, all pairs and triples among survivors, all 4-subsets of survivors,
then all 15 first-stage allocations at each surviving 4-subset.

### 3.1 Baseline reproduces exactly

On **all 458** four-edge roots and all 53,626 valid `(E,q)` pairs, the
independent base run gives:

```text
missing = 2676
by_h = {h=2: 1990, h=3: 686}
status: missing_witness 2172, missing_no_deeper 504,
        singletons 130, deeper 2, empty 50818
```

The 2676-element set is exactly the `base_missing_list` of
`.work/p12_deep_tables/census_complete.json`, and its projection onto roots is
exactly `ROOTS` (25 roots: 18 h=2 and 7 h=3). The only difference from the older
cleanup baseline is the one-pair replacement already reported by the deep
audit: removed `1111222204444554 (2,4,6)`, added `1111222204444546 (0,4,0)`.
This confirms the total remains 2676 and the complete-transport h-split is
1990/686.

`ROOTS` in the tested code is exactly `sorted(partial_coverage.json per_root)`
and exactly the set of roots with a baseline missing pair; no residual root is
skipped.

### 3.2 Final closure

| run | records | roots | missing | counts |
|---|---:|---:|---:|---|
| base (`published+h5+cleanup+accepted_root`) | 1146 | 458 | 2676 | empty 50818, singleton 130, deeper 2, witness 2172, no-deeper 504 |
| base + 439 robust accepts | 1585 | 458 | **0** | empty 50818, singleton 1907, deeper 901 |
| base + 439, **robust tables only** | 1585 (1302 robust codes) | 458 | **0** | empty 50743, singleton 1965, deeper 918 |
| base + 439, no cleanup tables | 1550 | 458 | **0** | empty 50779, singleton 1946, deeper 901 |
| base + 439, old accepted-root tables removed | 1581 | 458 | 193 | four roots, all missing_no_deeper |
| published+h5+439 (cleanup and old accepted-root removed) | 1546 | 458 | 193 | same four roots |

Total `(E,q)` pairs over all 458 roots = 53,626. The final run therefore
covers every root, not merely the 25 residual roots. On the 25 residual roots
the final counts are exactly the lead's `census_no_targeted` counts
(`singletons 1907, deeper 901, empty 75`), and the covered set equals the
2676-pair baseline.

The four roots still open when the old accepted root tables are removed are
`1111222204051415` (67), `1111222204144455` (40), `1111222204404145` (45) and
`1111222244455464` (41): exactly 193 pairs. Each old root table is individually
essential (removing one alone leaves 117, 115, 116 or 113 missing in that
root). They are part of the base and must be retained.

### 3.3 Per-table necessity

With the robust base fixed, removing each of the 439 accepts one at a time:

- **301** are individually essential (their root reopens);
- **138** are individually redundant (132 f=1, 6 f=2, 0 f=4);
- all 17 f=4 accepted tables are individually essential.

There are no duplicate `root:S` keys inside the 439. The 182 accept keys that
coincide with a base code all coincide with base codes that had **only**
non-robust records; no accept is a duplicate of a robust base record.

A greedy inclusion-minimal subset of the accepts (relative to the fixed robust
base), obtained by trying the 138 redundant candidates one by one and keeping a
removal only if its root still closes, has **420 accepts** (19 removed) and
still gives `missing = 0` on all 458 roots. Thus “439” is the robust-exact
certificate used here, not an irredundant set. This does not weaken the
exclusion; it only corrects the word “minimal”.

## 4. Code and quantifier audit

- **Canonicalization.** Every one of the 926 distinct table codes with a
  nonempty fixed set is canonical (`canon(S) == S`); 0 failures. Canonicalization
  fixes every edge endpoint and only permutes unused labels within the two
  y-blocks and the two z-blocks, matching the accepted `check.py` rule.
- **Transport.** The tested `q_possibilities` enumerates every unused image in
  the correct block for each coordinate not already in the partial map. For
  932 non-allocation table keys (911 fixed-key codes plus 21 root codes) and
  315,645 sampled `(P,q)` cases on the 25 roots, we compared the tested
  `V.canon` maps × `q_possibilities` image set against the full group
  enumeration. Result: **0 unsound images, 0 strict subsets**; the code's
  image set equalled the full set in every sampled case. Allocation-code keys
  reuse the same fixed set and lookup maps, and are covered by the table margin
  checks and the 15-allocation census.
- **Quantifier direction.** `table_pass` returns true for **any** valid
  completion/image with positive margin. That is the correct necessary
  condition: the S6d inequality holds for every normalization of the family,
  and one positive normalization already contradicts the existence of the
  family. For robust tables `gap > (D/9) max w` makes the test independent of q.
- **Adaptive recursion.** The code and the independent reimplementation test:
  empty subset first; all surviving singletons; all pairs and triples among
  surviving singletons; every 4-subset; its unrefined table and all 15
  allocation codes. `ALLOCS` enumerates the 15 compositions of 4 into three
  nonnegative parts. No allocation is missing.
- **Fixed count.** Accept f=1/2/4 tables are expanded with exactly
  `len(fixed)` treated as specified points, and the gap is computed with that
  same fixed count. The independent pure-gap implementation agrees for all
  442 accepts and all 1146 base records.
- **Duplicate/overwrite checks.** Base records: 1146 records over 1123 codes
  (16 codes with multiple records). Accepts: 439 records over 439 codes.
  Final: 1585 records over 1380 codes, 1302 robust codes. All records are
  retained in list-valued maps; no same-code overwrite or silent loss occurs.
- **No identity fallback.** The tested `q_possibilities` maps a hole label
  missing from the partial domain to all unused labels in its block, not to
  itself. The audit specifically checked this against full group enumeration.

Because the final proof closes in the robust-only mode, the exclusion does not
depend on transport completeness at all. The transport audit is an additional
correctness check on the tested code.

## 5. Logical chain, accepted inputs, and scope

1. **S6b robust exclusion.** Re-running `audit_s6b.py` gives `PASS`: 325 pair
   roots excluded, 1,351 cut nodes (997 baseline + 354 new), minimum robust
   S6b gap `295,413,125`, `bad 0`. The only surviving pair shape is
   `11112222`.
2. **Accepted finite checkers.** Re-running the tracked checkers gives
   `PASS` for the joint prefix (1,243 positive gaps, minimum `5*gap =
   9,376,375`), the xyz bounds (`b+c>=6` and at least two yz lines outside the
   `4x4` block), the 35,721 line triples, and the n=12 slice obstruction
   (345 four-edge roots, 994 tables, minimum margin `317,387,115,305`).
3. **Saturation/S6d reduction.** The accepted S6d theorem and the saturation
   lemma force a hypothetical P12 family to have four effective yz lines and
   four effective xyz points, all avoiding the hole `q`, with the root among
   the 458 four-edge rows of `levels.txt`. Those 458 rows are exactly the
   h=2/3/4/5 classes (29/116/200/113) and all have prefix `11112222`. The
   h=5 case is now handled by the 113 promoted exact S6d tables, the h=4 case
   by robust empty tables, and all h=2/3 classes by the final census.
4. **Conclusion.** Every one of the 53,626 `(E,q)` candidates is excluded.
   Hence no 4-admissible family on `B_12(7)` can cover
   `T_12 = B_12 \ ({0}^4 x tails)`: **P(12,4) is impossible**.
5. **SCAL.** The S6b/S6d and joint/weighted-prefix proofs used here state that
   they supply the finite squarefree comparison themselves; the S6d proof
   explicitly needs no external scalar theorem, solver status or tree
   representation. SCAL is used in S6's n<=10 scalar bound and in other
   brackets, but not in this P12 exclusion chain. The final tables are checked
   by exact integer arithmetic; LP was discovery only and is not used in the
   verification.
6. **What does not follow.** The accepted S6d result already gives
   `r_7^*(n) = 5` for 5<=n<=12. The new P(12,4) exclusion closes the
   finite-target route that would have produced a 4-admissible cover of
   `B_13(7)`, but it does not exclude general 4-covers at n>=13 or
   shared-hole configurations not lying in a codimension-4 slab. Therefore
   `r*_infty(7)` remains in `{4,5}` (equivalently
   `4 <= r*_infty(7) <= 5`). In particular P(12,4) impossibility alone does
   not imply `r*_infty(7) = 5`. Nothing here addresses the official
   Erdős–Selfridge / Erdős #7 problem.

## 6. Required/recommended corrections to the evidence description

These do not change the verified conclusion, but should be fixed before the
result is quoted:

1. Use `accepts_no_targeted/` with **439** robust tables. Do not describe the
   442-file set as all robust; the three `_t` tables are exact but non-robust
   and unnecessary. (The lead's update already adopts the 439 set.)
2. Do not call the 439 tables inclusion-minimal without qualifiers. A greedy
   inclusion-minimal subset relative to the fixed robust base has 420 accepts.
   The 439 set is the full robust-exact set.
3. `census_shallow.py` compares against a baseline read from the cached
   `census_complete.json`; it does not recompute the 2,676 base missing set.
   Our independent recomputation reproduces it exactly, but for a standalone
   certificate the script should recompute it or explicitly cite this audit.
4. `verify_accepts.py` prints `all robust>0: ...` but does not fail when false.
   Restrict it to `accepts_no_targeted/` or assert the robust condition.
5. Keep the four old accepted root tables (they cover 193 pairs on four roots).
   The 35 cleanup tables can be dropped; non-robust base tables are not needed
   for the robust-only proof.

## 7. Evidence labels

- `[proved]` (conditional only on the accepted S6b/S6d theorems and the
  saturation lemma): P(12,4) is impossible.
- `[verified]` All 442 accept gaps and robust margins; all 1146 base gaps and
  robust margins; 439 robust accepts and 863 robust base records; exact
  equality `gap == pure_gap` throughout; 2,676 baseline and zero final missing
  over all 458 roots/53,626 pairs; the 193 pairs that require the four old root
  tables; per-table essentiality and the 420-accept greedy subset; all accepted
  S6b/S6d checker reruns.
- `[numerical]` LP discovery of the tables only; not used for any positive
  conclusion.
- `[open]` `r*_infty(7)` in `{4,5}`, equivalently the general n>=13 r=4
  problem and the shared-hole route. The official Erdős–Selfridge / Erdős #7
  problem is unrelated and remains open.

## 8. Reproduction

From the repository root (Python 3.11+; NumPy only for the accepted checkers
and the gap cross-check; no test uses floating point for a decision):

```sh
python3 -B .work/audit_p12_closure/verify_tables.py
python3 -B .work/audit_p12_closure/verify_base.py
python3 -B .work/audit_p12_closure/transport_audit.py

# baseline and closure, all 458 roots
python3 -B .work/audit_p12_closure/audit_census.py --policy base        --roots all458 --out base_all458.json
python3 -B .work/audit_p12_closure/audit_census.py --policy final       --roots all458 --out census_final_all458.json
python3 -B .work/audit_p12_closure/audit_census.py --policy final_robust --roots all458 --out census_final_robust_all458.json
python3 -B .work/audit_p12_closure/audit_census.py --policy final_no_cleanup --roots all458 --out final_no_cleanup_all458.json
python3 -B .work/audit_p12_closure/audit_census.py --policy final_no_acceptedroot --roots all458 --out final_no_acceptedroot_all458.json

python3 -B .work/audit_p12_closure/essentiality.py
python3 -B .work/audit_p12_closure/greedy_minimize.py

# accepted repository checkers
python3 -B .work/p12_audit/audit_s6b.py
python3 -B artifacts/joint_prefix/check.py
python3 -B artifacts/joint_prefix/remaining.py
python3 -B artifacts/slice_n12/geometry.py
python3 -B artifacts/slice_n12/check.py
python3 -B scripts/verify_core.py
```

`verify_tables.py` is the replacement for `verify_accepts.py` in this audit; it
was deliberately not run against the existing `verify_accepts.json` so as not
to overwrite evidence outside the audit directory.

### Audit output files

- `verify_tables.log`, `tables_verified.json` — all 442 exact table checks.
- `verify_base.log`, `base_verified.json` — all 1146 pure-gap checks.
- `base_all458.{log,json}`, `census_final_all458.{log,json}`,
  `census_final_robust_all458.{log,json}` — independent census runs.
- `final_no_cleanup_all458.*`, `final_no_acceptedroot_all458.*`,
  `published_h5_accepts_all458.*` — necessity variants.
- `transport_audit.log`, `transport_audit.json` — canonicalization/transport.
- `essentiality.log`, `essentiality.json` — per-accept necessity.
- `greedy_minimize.log`, `minimal_accepts.json` — 420-accept minimal subset.
- `verify_core.log`, `s6b_robust_audit.log`, `accepted_checkers.log`,
  `slice_check.log` — repository checker reruns.
- `SHA256SUMS` — hashes of the audit scripts and principal outputs.
