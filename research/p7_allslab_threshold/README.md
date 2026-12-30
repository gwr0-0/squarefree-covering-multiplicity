# Conditional slab-threshold exclusions

**Date:** 2026-12-30. **Scope:** the squarefree box-cover checkpoint
\((p_1=7,r=4)\), not the official Erdős–Selfridge / Erdős #7 problem.

## Result

This package records the conditional exclusion of the four-coordinate and
selected lower-codimension slab targets at \(n=12\). It is conditional on the
accepted S6b/S6d inputs and the strict all-fifteen repaired
\(P(12,4)\) census, including the four supplementary rows and the twenty
refined stage-4 tables. The extra \(k=1\) exclusions use the S14
re-optimized S6b rows. No claim here decides \(r^*_\infty(7)\):
\[
4\le r^*_\infty(7)\le 5,\qquad r^*_\infty(7)\ \texttt{[open]}.
\]

For \(T\subseteq[12]\),
\[
s_T=\prod_{i\in\{1,2,3\}\setminus T}q_i,\qquad
p_T=\prod_{j\in T\setminus\{1,2,3\}}d_j,
\]
with
\[
q=(3,7,9,13,15,19,25,27,33,37,39,43),\qquad
d=(9,11,15,13,15,21,25,11,15).
\]

The all-slab argument extends to every target satisfying
\[
9s_T\le p_T.
\]
This covers all 495 four-coordinate targets and 106 of the 220
three-coordinate targets. Exact-sum S6b/support-bound arguments exclude ten
tail-only bad triples and 33 further one-prefix-coordinate bad triples.
The resulting census is
\[
\begin{array}{c|cccc}
k=|T\cap\{1,2,3\}|&0&1&2&3\\ \hline
\text{excluded}&84&65&0&0\\
\text{remaining}&0&43&27&1
\end{array}
\]
so **149 of 220** codimension-three targets are excluded and 71 remain; every
remaining triple meets \(\{1,2,3\}\).

Roof consequence: if \(A\) is the subfamily of a hypothetical compressed
minimal singleton-free 4-admissible \(Q_{13}\) cover that avoids coordinate
13, and \(H\) is its nonempty hole set, then
\[
|C(H)|\le3.
\]
If \(|C(H)|=3\), it must be one of the 71 remaining triples. This is a
statement about the holes of \(A\), not a proof that no \(Q_{13}\) cover
exists.

## Evidence and dependencies

- The written proof of the all-slab mechanism and its first audit is
  [ALLSLAB_PROOF.md](ALLSLAB_PROOF.md); the second independent audit is
  [ALLSLAB_AUDIT.md](ALLSLAB_AUDIT.md).
- The threshold extension and its exact census are in
  [THRESHOLD_CODIM3.md](THRESHOLD_CODIM3.md).
- The ten-plus-33 exact-sum exclusions, S14 dependencies, and the
  full-R6 boundary examples are in [BAD_TRIPLES.md](BAD_TRIPLES.md).
- The independent clean-room audit of the \(149/220\) census is
  [AUDIT.md](AUDIT.md). Its verdict is **PASS WITH CORRECTIONS**.

The audit's four corrections are part of the record:

1. Among all subsets satisfying \(9s_T\le p_T\), equality also occurs at
   the three-set \(\{3,4,9\}\); the four-set equality remains only at
   \(\{1,2,3,4\}\). The proof uses \(\le\), and the certificate margins
   used in the contradiction are strict.
2. The refined S6d threshold must be read as “for every actual \((b,c)\),
   some \(q\)-robust refined table passes”, not “every table passes at its
   stored pair”.
3. Five of the 33 \(k=1\) exclusions depend on S14:
   \((1,6,10),(1,8,10),(1,10,12),(3,4,7),(3,5,11)\).
4. The twenty refined tables are extra rows used by the refined oracle at
   \(E_0,Q_0\), not twenty additional robust table codes.

The archived detailed working reports retain their original `.work/...`
path references as provenance. The independently runnable audit is in this
directory; it reads the accepted S6b/S6d checkers already tracked in
`artifacts/slice_n12/`, `artifacts/joint_prefix/`, and the repair package,
plus the small data files under `data/`.

## Files

- `ALLSLAB_PROOF.md`, `ALLSLAB_AUDIT.md` — proof and independent audit of
  the all-slab mechanism.
- `THRESHOLD_CODIM3.md` — threshold extension and \(9s_T\le p_T\) census.
- `BAD_TRIPLES.md` — \(k=0\) and \(k=1\) exact-sum exclusions and boundary
  constructions.
- `AUDIT.md` — independent audit of the 149/220 census.
- `audit_*.py`, `s6b_lib.py`, `run_audit.sh` — reproduction scripts.
- `data/` — the three small inputs needed by the audit:
  `new_certs.txt`, `slab_threshold_extension.json`,
  `bad_triple_status.json`.
- `evidence/` — the audit outputs recorded when this package was archived.

## Reproduction

From the repository root:

```sh
bash research/p7_allslab_threshold/run_audit.sh
python3 scripts/verify_core.py
```

`run_audit.sh` writes logs under `.work/p7_allslab_threshold_audit/` and
does not modify tracked files. The main finite audit outputs are also
archived in `evidence/`.
