# Finite \(r=5\) obstruction for \(p_1=11\) through \(n=36\)

**Date:** 2026-12-28. **Scope:** the squarefree repeated-modulus checkpoint,
not the official Erdős–Selfridge / Erdős #7 problem.

## 0. Headline

The inherited \(p_1=11,\ n=36,\ r=5,\ K=4\) classification has
\(37{,}258\) classes. On the inherited exact \(37{,}250\)-class baseline,
the eight remaining rows have now been verified and the full accounting reads

```
37,258 of 37,258 shape classes closed; 0 unresolved
```

Consequently no 5-admissible squarefree box cover exists at \(p_1=11,n=36\),
conditional on the inherited exact baseline. Since every cover at a smaller
dimension lifts to dimension 36, this gives

\[
\boxed{r_{11}^*(n)\ge6\quad\text{for all }n\le36.}
\]

This extends the previously tracked finite conclusion \(n\le34\). It does
not prove the all-\(n\) lower bound \(r^*_\infty(11)\ge6\) and does not
change the main bracket
\[
5\le r^*_\infty(11)\le7,\qquad r_{11}^*(5)\in\{7,8\}.
\]

The all-\(n\) statement remains `[open]`; the next finite open dimension for
excluding a 5-admissible cover is \(n=37\).

**Packaging scope.** The eight newly closed rows and the arithmetic of the
final accounting are checked by the scripts in `n36/`. The preceding
\(37{,}250\) classes are inherited from the earlier working chain; its
proofs/derivation reports are copied in `evidence/`, but its full certificate
arrays and generation scripts are not duplicated in this commit. Thus the
eight-row closure is `[verified]` here, while the combined \(37{,}258\)
statement and the resulting finite \(n\le36\) bound are conditional on that
inherited exact baseline.

This package is the tracked promotion of the finite \(n=36\) closure. An
\(n\le35\) cover would lift to \(n=36\), so no separate lower-dimensional
case is needed once the \(n=36\) exclusion is in place.

## 1. Evidence and scope

The derivation uses the published \(K=4\) schedule and the finite
shared-centre/weighted-prefix inequalities. In particular it uses the
general-allocation three-axis \(G3_\Lambda\) bound, the nonincident filling
lemma, and the five-line disjunction, as documented in the inherited reports
copied to `evidence/`: `row3152_REPORT.md`, `g3_lambda_REPORT.md`,
`prior_rows_0_1_REPORT.md`, `prior_row87_REPORT.md`, and
`prior_rows_43_183_5811_REPORT.md`. The closure of the eight rows that were
still open at the \(37{,}250\) baseline is recorded in full in
`n36/REPORT.md` and the checked files beside it.

Evidence labels:

- `[proved]`: the inherited weighted-prefix/shared-centre inequalities, the
  \(G3_\Lambda\) bound, the filling lemma, the five-line disjunction, and the
  mask-stabiliser averaging argument.
- `[verified]`: the exact big-integer base reductions, weight hashes and
  support checks, initial master filters, greedy master chains and their
  independent full-chain rechecks, the 60 + 366 residual certificates for
  rows 45 and 85, the eight closure checks, and the accounting
  \(37{,}258/37{,}258\).
- `[computer-assisted]` / `[numerical]`: HiGHS residual-LP and weight-search
  proposals. They are never used as proofs; every final decision is an exact
  integer evaluation.

## 2. The eight final rows

Starting from the inherited baseline \(37{,}250/37{,}258\), rows
\(42,44,45,84,85,147,148,258\) were completed as follows.

| row | base over-cover | after initial masters | closing step | final remaining |
|---:|---:|---:|---|---:|
| 45 | 2,232 | 60 | 60 exact residual certificates | 0 |
| 85 | 3,442 | 366 | 366 exact residual certificates | 0 |
| 42 | 5,048 | 1,213 | 79 greedy exact masters | 0 |
| 44 | 8,384 | 1,012 | 49 greedy exact masters | 0 |
| 84 | 4,306 | 1,737 | 92 greedy exact masters | 0 |
| 147 | 6,231 | 1,333 | 92 greedy exact masters | 0 |
| 148 | 2,688 | 1,093 | 70 greedy exact masters | 0 |
| 258 | 7,018 | 526 | 31 greedy exact masters | 0 |

Rows 45 and 85 are closed by exact point-deletion-robust residual weights
after the finite master filters. For rows 42, 44, 84, 147, 148 and 258 the
greedy sequence of nonnegative integer master weights removes every surviving
five-line orbit; the final true-bad set is empty. Each full chain was
recomputed independently from the base over-cover in exact Python integers.
The smallest normalized exact gaps are \(2.4454\times10^{-4}\) for row 45
and \(1.8101\times10^{-5}\) for row 85.

## 3. Reproduction

From the repository root, the archived closure scripts can be run as

```sh
cd research/rstar11_n35_n36/n36
for r in 42 44 45 84 85 147 148 258; do python3 -B check_row$r.py; done
python3 -B final_accounting.py
```

All eight checks print `CLOSURE CHECK ROW ... : PASS`; the accounting prints
`PASS accounting: 37258 of 37258 closed; 0 unresolved`.

The independent full-chain recheck for a greedy row is run by
`python3 -B recheck_greedy_chain.py --row ROW`. The support modules and
`allow36.npz` needed by the archived scripts are in the sibling directories
`n36_g3lp/` and `p11_row3152/`; paths are relative to the package. The full
scratch logs are intentionally not part of the repository.

## 4. Files

- `n36/`: exact closure scripts, checked summaries, weight files and the full
  working report (`n36/REPORT.md`).
- `n36_g3lp/`, `p11_row3152/`: support modules and mask data used by the
  archived `check_row*.py` and `recheck_greedy_chain.py` scripts.
- `evidence/`: read-only archived reports of the inherited inequalities and
  prior row closures.

Nothing in this package concerns the official Erdős–Selfridge / Erdős #7
problem.
