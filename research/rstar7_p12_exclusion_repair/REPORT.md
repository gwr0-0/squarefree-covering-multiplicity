# Repair of the \(P(12,4)\) exclusion: strict all-fifteen allocation census

**Date:** 2026-12-29. **Scope:** the squarefree box-cover checkpoint, \(p_1=7,r=4\), at \(n=12\). This is not the official Erdős–Selfridge / Erdős #7 problem.

## 0. Result

\[
\boxed{P(12,4)\text{ is impossible}.}
\]

This restores the finite exclusion at the proof level after an allocation-quantifier gap was found in the original archived verifier. The status is `[proved]`, conditional on the accepted S6b/S6a theorems and the saturation lemma; the finite arithmetic is `[verified]`. The main question is unchanged:

\[
4\le r^*_\infty(7)\le5,\qquad r^*_\infty(7)\ \texttt{[open]}.
\]

The original package [`research/rstar7_p12_exclusion/`](../rstar7_p12_exclusion/REPORT.md) remains as the source of the original data and historical proof attempt. Its `verify_p12.py` is **not** the repaired proof: at depth four it closes a branch if **any** first-stage allocation has a robust table, while the S6d reduction requires **all fifteen** allocations. This package supplies the repair and a strict all-fifteen verifier.

## 1. What was missing

For the critical root and canonical depth-four point set
\[
E_0=\texttt{1111222244454647},\qquad
Q_0=\{040,041,042,043\},
\]
the original table set has fifteen \(x4\)-allocation rows. Only ten are robust to a free hole; the other five rows have positive original S6d gaps but insufficient margins under the \(D/9\) slab-hole allowance. Writing the original tables in strict all-fifteen semantics gives:

- final robust set of the original package: 109 missing \((E,q)\) branches;
- all 1,550 tracked table records (including non-robust published records): 106 missing branches;
- after adding the four valid supplementary robust rows for allocations
  \((0,0,4),(0,3,1),(0,4,0),(2,2,0)\), per-\(q\) still has 106 missing branches,
  now with the unique remaining allocation \((1,3,0)\).

The missing branches are exactly the 106 actual holes
\[
q\in R(E_0)\setminus\left(Q_0\cup\{(1,4,8),(2,5,8),(2,6,8)\}\right),
\]
where \(|R(E_0)|=113\).

Moreover, an exact rational dual certificate for the old S6d first-stage
allocation bound shows that no nonnegative weight in that old weight class
can close allocation \((1,3,0)\) at \(q=(0,4,8)\): the maximum normalized
margin is
\[
-\frac{12066890485461691854130775}{9223372036854813407}
=-1{,}308{,}294.887948\ldots<0.
\]
Thus the originals were not merely missing one table; the first-stage
inequality itself had to be refined.

## 2. The refined first-stage inequality

In the S6d proof the distinguished random center \(v=(x,y,z)\) is built from
four singleton patterns in each of the directions \(x4,y4,z4\). Fix their
count vectors \(a=(a_0,a_1,a_2)\), \(b=(b_0,\ldots,b_6)\) and
\(c=(c_0,\ldots,c_8)\), all with sum four. The old first-stage upper bound
\[
\frac D9\max_{y,z}\sum_i a_i S_{0,1,0}(i,y,z)
\]
is replaced by the exact average over the actual \(y4,z4\) counts:
\[
\boxed{\ \frac D9\cdot\frac1{16}\sum_{j,k}b_jc_k\sum_i a_i S_{0,1,0}(i,j,k).\ }
\tag{1}
\]
The center in the S6d proof is drawn independently from the four \(x4\),
four \(y4\), four \(z4\) patterns, and all three counts sum to four.
The average is no larger than the old maximum, so (1) is a valid and
strictly stronger necessary inequality. All other rays, peak terms, mass
terms and constants of S6d are unchanged. In particular every old positive
S6b/S6d margin stays positive.

The finite check for the refined allocation is in
`verify_refined_tables.py`: there are \(\binom{10}{4}=210\) \(y\)-counts and
\(\binom{12}{4}=495\) \(z\)-counts, hence \(103{,}950\) pairs. The package
contains 20 valid integer tables (weights in \([0,100000]\)); every table is
\(q\)-robust (\(w(q_0)=M=100000\)) and the 20 tables cover all 103,950
count pairs, with minimum self margin
\[
3{,}115{,}204{,}563{,}550>0.
\]
Two further generated tables had \(C\)-metadata with sum three instead of
four and are excluded from the certificate; the remaining 20 still cover
every pair. There are also four supplementary robust tables for the four
other \(x4\)-allocations above.

## 3. Strict all-fifteen census

`verify_census.py` rebuilds all input tables from tracked files, adds the
four supplementary rows, applies the refined rule only at the verified
\(E_0,Q_0\), allocation \((1,3,0)\) branch, and checks **all fifteen**
allocations at every depth-four leaf. At depth \(<4\) it uses the accepted
allocation-free bound. It reproduces:

| table set | policy | empty | singletons | deeper | missing all-15 |
|---|---|---:|---:|---:|---:|
| baseline (1,550 records) | per-\(q\) | 50,779 | 1,946 | 795 | **106** |
| refined (1,554 records) | per-\(q\) | 50,779 | 1,946 | **901** | **0** |
| refined (1,554 records) | robust | 50,743 | 1,965 | **918** | **0** |

All 458 roots and all 53,626 \((E,q)\) candidates are covered. The exact
baseline 106 and the complete set of missing holes agree with the
round-24 audit; the original robust-only any-allocation count was 109.
A clean-context independent audit checked the inequality, the 20 tables,
all allocation coverage and the strict census; see [AUDIT.md](AUDIT.md).

## 4. Consequence and scope

- \(P(12,4)\) is impossible, conditional on accepted S6b/S6a and saturation.
- The old `verify_p12.py` remains historical. Do not cite its any-allocation
  closure as an all-fifteen proof; cite this package.
- The implication
  \[
  P(12,4)\Longrightarrow B_{13}(7)\text{ 4-cover}\Longrightarrow r^*_\infty(7)=4
  \]
  is closed again.
- The result does not prove \(r^*_\infty(7)=5\), does not exclude general
  \(Q_n\) 4-covers for \(n\ge13\), and does not address the official
  Erdős–Selfridge / Erdős #7 problem.
- The four supplementary rows and the 20 refined tables are new tracked
  certificate data in this package; the historical package still contains
  the original tables used by the census.

## 5. Reproduction

From the repository root:

```sh
python3 research/rstar7_p12_exclusion_repair/verify_refined_tables.py
python3 research/rstar7_p12_exclusion_repair/verify_census.py
```

Expected final lines:

```text
PASS refined S6d tables: 20 q-robust integer tables cover all 103950 (b,c) pairs
PASS strict all-15 P(12,4) repair census
```

## 6. Files and evidence labels

- `verify_refined_tables.py` — independent pure-Python integer verification
  of the 20 refined tables, their q-robustness and coverage of all 103,950
  count pairs. `[verified]`.
- `verify_census.py` — strict all-fifteen, all-458-root census. `[verified]`.
- `data/refined_tables.json` — the 20 valid refined tables and the two
  dropped metadata records.
- `data/supplementary_robust_tables.json` — four supplementary robust
  \(Q_0\) allocation rows.
- `AUDIT.md` — independent audit summary and remaining provenance notes.

The refined inequality (1) and its use are `[proved]` conditional on the
accepted S6b/S6a proofs and saturation; all finite integer margins and
census decisions are `[verified]`; the main value \(r^*_\infty(7)\) remains
`[open]`.
