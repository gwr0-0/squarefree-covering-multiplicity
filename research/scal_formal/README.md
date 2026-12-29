# SCAL formalization: definitions and machine-checked proofs

2026-12-29. **Status: both normalized SCAL inequalities are proved in Lean.**
`SquarefreeBoxCover.scal_statement` (free boxes) and
`SquarefreeBoxCover.scal_full_statement` (singleton directions allowed) are
fully checked; there is no `sorry`/`admit`/custom axiom, and
`lake build SCAL` succeeds.  This directory lives under
`research/scal_formal/`; it does not change any evidence label in
`STATUS.md`, `RETRACTIONS.md`, or the root `README.md`.

The independent review [../scal_review/REPORT.md](../scal_review/REPORT.md)
(verdict **ACCEPT WITH CORRECTIONS**) supplies the mathematical route.  The
Lean proof formalizes the normalized comparison and its distortion/counting
ingredients.  It does **not** formalize the free-box normalization of review
§1.1 (from an arbitrary \(r\)-admissible cover of \(B_n(p)\) to a singleton-free
cover of \(\prod_i[p_i-r]\)); see “What is not here” below.  Consequently this
directory must not be cited as an unconditional formal verification of the
repository's original-box-cover statements.

## Files

- [SCAL.lean](SCAL.lean): final declarations of the two target theorems, their
  proofs, and `#print axioms` checks.
- [ScalFormal/Defs.lean](ScalFormal/Defs.lean): the original `Point`, `Box`,
  `Covers`, `Admissible`, `AdmissibleFull`, `bernWeight`, `K`, `delta`, `U`, and
  `Ufull` definitions, unchanged in content.
- [ScalFormal/Proof.lean](ScalFormal/Proof.lean): all helper definitions,
  lemmas and proofs.  It is the proof-bearing file.
- [PROOF_NOTES.md](PROOF_NOTES.md): short proof explanation and a
  lemma-to-review-section cross-reference.
- [DEPENDENCY_GRAPH.md](DEPENDENCY_GRAPH.md): mathematical/formalization
  dependency map (with its historical status notes).
- [STATEMENT_AUDIT.md](STATEMENT_AUDIT.md): mapping from Lean terms to the
  reviewed prose statement.
- [CHECK.txt](CHECK.txt): recorded build and axiom-check output.
- [lean-toolchain](lean-toolchain), [lakefile.toml](lakefile.toml),
  [lake-manifest.json](lake-manifest.json): Lean 4.37.1 / Mathlib v4.37.1
  configuration.

## Statement

The reviewed free-box theorem (review §1) is: let \(q_i\ge2\), let `F` be a
list of boxes on \(\prod_i\mathrm{Fin}(q_i)\) such that every direction has
size at least two, each direction occurs at most \(r\) times, and `F` covers
the product. Then for every real vector with \(1\le c_i\le q_i\),

\[
  1\le U_n^{(r)}(c):=\sum_{j=1}^n c_j\,
  \mathbb E\!\left[
    \left(\frac{r(2^{K_{j-1}}-1)}{q_j}-\delta_j\right)_+
  \right],
  \qquad
  \delta_j=1-\frac1{c_j},
\]

where \(B_i\sim\mathrm{Bernoulli}(c_i/q_i)\) are independent and
\(K_{j-1}=B_1+\cdots+B_{j-1}\).  The reviewed arbitrary-\(q\) form is the
same theorem for any finite coordinate sizes, not only prime sizes.

The full-box theorem (review §1.2) allows singleton directions; the
coefficient becomes \(r\,2^{K_{j-1}}/p_j\):

\[
  1\le \widetilde U_n^{(r)}(c):=\sum_{j=1}^n c_j\,
  \mathbb E\!\left[
    \left(\frac{r\,2^{K_{j-1}}}{p_j}-\delta_j\right)_+
  \right].
\]

The Lean statements are exactly the ones in `SCAL.lean`; no hypothesis was
removed and no special case was substituted.

## Proof architecture

The proof follows the review's distortion construction and finite counting,
but replaces the paper's general Lemma 2.5/Theorem 2.6 by a self-contained
finite-coordinate comparison sufficient for SCAL:

1. **Stages and fibres.**  Each box is assigned to its largest coordinate
   `j`; boxes have predecessor direction `dir.erase j`.  For a point `x`,
   `fiberSet F j x` is the covered subset of the `j`-th fibre and
   `alpha F j x` is its proportion.
2. **Distortion measure.**  A sequence `dist F c k` of probability measures on
   the finite product is built by the fibre-wise distortion multiplier
   `stepWeight F c j`.  Its key properties are proved directly:
   `dist_sum_one`, `dist_marginal`, `dist_cond_le` (conditional point
   probabilities controlled by `c_i/q_i`), and `dist_stage_mass`.
3. **Comparison.**  `convex_step_indexed` proves the elementary
   chord/first-moment inequality for an increasing convex \(\Phi\); iterating
   it coordinate by coordinate gives `comparison_stage`, comparing the
   distortion measure with independent Bernoulli indicators.
4. **Counting.**  `stage_count_le` and `stage_reference_le` (and their
   `_full` versions) bound the reference by
   \(r(2^{K_{j-1}}-1)/q_j\) and \(r2^{K_{j-1}}/p_j\).
5. **Union bound.**  `dist_stage_mass`, `cover_stageIndicator_ge_one`, and
   `one_le_sum_stage_mass` give \(1\le\sum_j c_j\mathbb E[(\alpha_j-\delta_j)_+]\).
   Combining with step 4 gives the two target theorems via
   `scal_statement_proof` and `scal_full_statement_proof`.

## What is here

- **Full proof of the normalized free-box SCAL** (`scal_statement`).
- **Full proof of the full-box SCAL** (`scal_full_statement`), including the
  empty predecessor direction.
- A self-contained finite-probability comparison argument for these two
  inequalities.  It does not rely on the paper's Lemma 2.5/Theorem 2.6 as a
  black box, and it covers all \(1\le c_i\le q_i\), not only \(c_i\le2\).
- No `sorry`, no `admit`, no `unsafe`, no custom `axiom`, and no
  `native_decide`.

## What is not here

- **No Lean proof of the review §1.1 free-box normalization.**  The target
  `scal_statement` takes the singleton-free cover of
  \(\prod_i\mathrm{Fin}(q_i)\) as a hypothesis.  The equivalence with an
  arbitrary \(r\)-admissible cover of \(B_n(p)\), with \(q_i=p_i-r\), is
  mathematically reviewed but remains a paper step.  A future file can add
  this normalization without changing the statements in `SCAL.lean`.
- **No consecutive-prime specialization or lift.**  `q`/`p` are arbitrary
  finite coordinate sizes; the prime sequence is a specialization outside
  these Lean files.
- **No downstream arithmetic certified to Lean.**  Repo exact rational
  computations and tail bounds are separate checks; formalizing the
  instantiation from `U<1` to a particular finite exclusion is another task.
- **No general Lorentz–Tchen/Lemma 2.5 statement.**  `convex_step_indexed`
  proves exactly the chord inequality needed for the increasing convex
  function \(\Phi(t)=(t-\delta)_+\); the general rearrangement lemma is not
  separately formalized.  This is a special-case proof, not a formalization of
  the paper's full Lemma 2.5.
- **No stage-union/conditional-atom version (review §5.3).**  The measure-level
  stage-union conclusion used by some structural reports is not stated here.
- **No change to the repository's conditional evidence labels.**  In
  particular, `STATUS.md` S1–S8 remain labelled as using SCAL; the present
  formalization verifies the normalized scalar inequalities, not the whole
  chain from arbitrary box covers and downstream certificates.

## How it was checked

On 2026-12-29, with Lean 4.37.1 and Mathlib v4.37.1 (pinned in
`lean-toolchain` and `lake-manifest.json`), from this directory:

```sh
lake build SCAL
```

The build completes successfully.  The final `SCAL.lean` contains:

```lean
#print axioms SquarefreeBoxCover.scal_statement
#print axioms SquarefreeBoxCover.scal_full_statement
```

Both report:

```text
depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorryAx` appears.  See [CHECK.txt](CHECK.txt) for the recorded output.

## Next formalization steps

1. Formalize the review §1.1 free-box normalization/equivalence with
   `q i = p i - r` and connect it to `scal_statement` (and the converse adding
   singleton boxes).
2. Formalize the specialization to consecutive primes and the lift to
   \(r^*_\infty(p)\).
3. Formalize the general Lemma 2.5/Lorentz–Tchen comparison and the
   stage-union version if those structural applications are needed.
4. Instantiate SCAL for the repository's concrete fixed schedules and combine
   with certified rational arithmetic.

Do not change `STATUS.md` or the `[proved] using SCAL` labels merely because the
normalized scalar theorem is now machine-checked.  The external attribution and
the remaining paper-level normalization/downstream steps still need separate
documentation.
