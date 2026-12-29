# Complete finite exclusion of \(P(12,4)\)

**Date:** 2026-12-28. **Scope:** the squarefree box-cover checkpoint,
\(p_1=7,\ r=4\), not the official Erdős–Selfridge / Erdős #7 problem.

> **Superseding note (2026-12-29).** A strict audit found that the
> depth-four closure in this package's `verify_p12.py` accepts a branch
> when **any** first-stage \(x4\)-allocation has a robust table, whereas
> the accepted S6d reduction requires **all fifteen** allocations. Thus
> the `verify_p12.py` output below is not an all-fifteen proof. The
> exclusion has been repaired in
> [`research/rstar7_p12_exclusion_repair/`](../rstar7_p12_exclusion_repair/REPORT.md)
> using a valid refined first-stage inequality and a strict all-fifteen
> census. The data in this directory remain the source tables for that
> repair; use the repaired package and
> [`STATUS.md` §S12](../../STATUS.md#s12), not this verifier, as the final
> proof.

## 0. Result

\[
\boxed{P(12,4)\ \text{is impossible}.}
\]

Here \(P(12,4)\) is the existence of a singleton-free 4-admissible family on

\[
Q_{12}=\prod_{i=1}^{12}[q_i],\qquad
q=(3,7,9,13,15,19,25,27,33,37,39,43),
\]

covering \(Q_{12}\setminus Z_4\), where
\(Z_4=\{0\}^4\times[15]\times\cdots\times[43]\).

The result is `[proved]` conditional on the accepted S6b/S6d theorems and the
saturation lemma; the finite certificate is `[verified]` by exact integer
arithmetic. It does **not** prove \(r^*_\infty(7)=5\) and does not exclude
general 4-admissible covers of \(Q_n\) for \(n\ge13\). The main bracket remains

\[
4\le r^*_\infty(7)\le5,\qquad r^*_\infty(7)\ \texttt{[open]}.
\]

Consequently the route
\(P(12,4)\Rightarrow\) a general 4-cover of \(B_{13}(7)\Rightarrow r^*_\infty(7)=4\)
is closed. This is a finite-target exclusion, not a determination of the main
value.

## 1. Proof chain

1. **S6b/S6d reduction.** The accepted S6b/S6d theorems reduce \(P(12,4)\) to
   the 458 four-edge classes in
   [`artifacts/joint_prefix/levels.txt`](../../artifacts/joint_prefix/levels.txt).
   All 458 have prefix `11112222`; their \(h\)-labels are
   \[
   h=2:29,\quad h=3:116,\quad h=4:200,\quad h=5:113.
   \]
   The earlier h=4/h=5 and non-surviving S6b pair shapes are already excluded.
2. **Complete-transport baseline.** The 25 residual h=2/3 roots have 2,676
   missing \((E,q)\) pairs under the full adaptive recursion of the accepted
   S6d test with complete label transport. This base is reproducible from the
   tracked published tables, the promoted h=5 tables, the four earlier robust
   root tables and the cleanup root candidates.
3. **New robust tables.** The archive supplies 439 new exact integer S6d test
   tables on canonical specified point sets:
   \[
   343\ f=1,\qquad 79\ f=2,\qquad 17\ f=4.
   \]
   Every one satisfies the all-\(q\) robust condition
   \[
   \operatorname{gap}_{S6d}(w,f)>\frac D9\max w,
   \qquad D=25\,084\,434\,375.
   \]
   Because the right side dominates every hole weight, the table is valid for
   every hole position and needs no transport of the hole.
4. **Robust-only census.** Combining the 863 robust base table codes
   (746 published + 113 promoted h=5 + 4 accepted root) with the 439 new
   tables gives 1,302 robust codes. The full adaptive recursion over the 458
   roots closes all \(53{,}626\) valid \((E,q)\) candidates with zero missing.
   Hence no \(P(12,4)\) family exists.

The exact tests are repeated in the self-contained script
[`verify_p12.py`](verify_p12.py), which uses only tracked files and the data
bundled here. It reads the accepted S6d checker and the accepted h=5
promotion convention, verifies all robust margins, and prints:

```text
robust table records: 1302 (published 746 + h5 113 + accepted-root 4 + new 439)
robust table codes: 1302
all 458 roots / 53,626 (E,q) candidates
status counts: {'empty': 50743, 'singletons': 1965, 'deeper': 918}
missing: 0
PASS exact finite P(12,4) exclusion
```

The final proof uses **only** the robust tables; non-robust records, the old
cleanup root candidates, and the three exploratory targeted tables
(`*_t*.txt`) are not needed. The base list used in the earlier working
`accepts/` directory has 442 files; the three extra targeted f=1 tables are
not robust and are deliberately not included in this archive.

## 2. Independent audit

An independent clean-context audit rebuilt the table set from raw files,
checked all table gaps with both `artifacts/slice_n12/check.py` and a separate
pure-Python big-integer implementation, and reimplemented the adaptive
recursion with an independent full-group transport enumeration. Its verdict
is **PASS**:

- all 439 robust tables have positive exact gap and positive robust margin;
  minimum robust margin \(14{,}426{,}206{,}466{,}180\);
- base 2,676 (h=2: 1,990; h=3: 686; witness 2,172; no-deeper 504) is
  reproduced on all 458 roots;
- robust-only final census gives 0 missing on all 458 roots / 53,626 pairs;
- 315,645 `(P,q)` transport cases agree with full group enumeration
  (0 unsound, 0 strict subsets);
- the four older accepted root tables are necessary; the 35 cleanup records
  and all non-robust base records are unnecessary;
- removing any of 138 of the 439 accepts leaves the roots closed; a greedy
  inclusion-minimal subset uses 420 accepts (still zero missing);
- all accepted S6b/S6d checkers rerun PASS; the chain does not use SCAL.

The audit's full report and logs are in [`evidence/`](evidence/).

## 3. Evidence labels and limitations

- `[proved]`: \(P(12,4)\) is impossible, conditional only on the accepted
  S6b/S6d theorems and saturation. The exact finite robust certificates are `[verified]`.
- `[numerical]`: LP discovery of the table weights. It is not used in any
  positive verification; all final decisions are exact integer arithmetic.
- `[open]`: \(r^*_\infty(7)\in\{4,5\}\), all general 4-covers at \(n\ge13\),
  and any claim that the present result gives valuation 5.
- The official Erdős–Selfridge / Erdős #7 problem is unrelated.

The 439 tables are robust-exact, not inclusion-minimal; the audit's greedy
subset of 420 is available for a shorter proof but the full 439 set is
retained as the transparent record. The stable h-split of the complete
baseline differs from an older cleanup baseline by one pair
(`1111222204444554 (2,4,6)` out, `1111222204444546 (0,4,0)` in); this does
not affect the zero final census.

## 4. Files and reproduction

```sh
python3 -B research/rstar7_p12_exclusion/verify_p12.py
```

Directory:

- [`verify_p12.py`](verify_p12.py) — self-contained robust-only table and
  adaptive census verifier (about 20 seconds on the reference machine).
- [`data/robust_accepts/`](data/robust_accepts/) — the 439 accepted robust
  tables, one `accept_*.txt` per table (key and integer weights).
- [`data/accepted_root_tables.txt`](data/accepted_root_tables.txt) — the four
  earlier robust root tables.
- [`data/SHA256SUMS.robust_tables`](data/SHA256SUMS.robust_tables) — hashes
  for the 439 table files.
- [`evidence/p12_shallow_TABLES_REPORT.md`](evidence/p12_shallow_TABLES_REPORT.md)
  — construction report with the per-root closure and table inventory.
- [`evidence/audit_p12_closure_REPORT.md`](evidence/audit_p12_closure_REPORT.md)
  — independent adversarial audit report.
- [`evidence/census_no_targeted.log`](evidence/census_no_targeted.log),
  `evidence/audit_robust_all458.log`,
  `evidence/audit_verify_tables.log`, `evidence/audit_verify_base.log`,
  `evidence/audit_transport.log` — saved decisive logs of the construction
  and audit.

The package is independent of the other scratch directories. No historical
report or archived witness was modified.
