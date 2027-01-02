# SCAL formalization: definitions and machine-checked proofs

2026-12-29; extremal definitions added 2027-01-02. **Status: both normalized
SCAL inequalities, the review §1.1 free-box normalization/recovery, and the
definitions and elementary theory of $r_p^*(n)$ and $r^*_\infty(p)$ are
proved in Lean.**
`SquarefreeBoxCover.scal_statement` (free boxes),
`SquarefreeBoxCover.scal_full_statement` (singleton directions allowed),
`SquarefreeBoxCover.normalization_free_cover`,
`SquarefreeBoxCover.recovery_full_cover`,
`SquarefreeBoxCover.exists_full_cover_iff_exists_free_cover`, and
`SquarefreeBoxCover.scal_of_cover` are fully checked, as are
`SquarefreeBoxCover.rStar`, `rStarInfty`, their existence/monotonicity lemmas,
and the convergence theorem; there is no
`sorry`/`admit`/custom axiom, and `lake build SCAL` succeeds.  The separate
[evidence-status audit](../scal_review/EVIDENCE_STATUS_AUDIT.md) (2026-12-29)
withdraws the former "conditional on SCAL" qualification for S1, S3, S4,
S6, S7 and S8; their `[proved]` labels remain.  This directory under
`research/scal_formal/` is what makes that withdrawal possible.

The independent review [../scal_review/REPORT.md](../scal_review/REPORT.md)
(verdict **ACCEPT WITH CORRECTIONS**) supplies the mathematical route.  The
Lean proof formalizes the normalized comparison, its distortion/counting
ingredients, and the free-box normalization of review §1.1 (from an arbitrary
\(r\)-admissible cover of \(B_n(p)\) to a singleton-free cover of
\(\prod_i[p_i-r]\), together with the converse and the resulting
`scal_of_cover` corollary).  Since 2027-01-02 it also formalizes the
consecutive-prime indexing, the definitions of \(r_p^*(n)\) and
\(r^*_\infty(p)\), the cover-lifting monotonicity, and existence of the
limit.  It does **not** instantiate SCAL with concrete rational schedules,
formalize the downstream rational/analytic-tail certificates, or derive
specific numerical bounds on \(r_p^*(n)\) from them; see “What is not here”
below.  The evidence-status audit
withdraws the former conditional-on-SCAL qualification for S1, S3, S4, S6,
S7 and S8; the `[proved]` labels remain.

## Files

- [SCAL.lean](SCAL.lean): final declarations of the two normalized SCAL
  theorems, their proofs, the imported normalization results, and
  `#print axioms` checks.
- [ScalFormal/Defs.lean](ScalFormal/Defs.lean): the original `Point`, `Box`,
  `Covers`, `Admissible`, `AdmissibleFull`, `bernWeight`, `K`, `delta`, `U`, and
  `Ufull` definitions, unchanged in content.
- [ScalFormal/Proof.lean](ScalFormal/Proof.lean): all helper definitions,
  lemmas and proofs for the normalized SCAL inequalities.  It is the
  proof-bearing file for G0/G0F and G2.
- [ScalFormal/Normalization.lean](ScalFormal/Normalization.lean): the Lean
  proof of review §1.1, including both directions of the free-box
  normalization, their equivalence, and the direct `scal_of_cover` corollary.
- [ScalFormal/Extremal.lean](ScalFormal/Extremal.lean): consecutive-prime
  indexing, the definitions `rStar` and `rStarInfty`, their basic
  existence/monotonicity results, and the convergence theorem.
- [EXTREMAL_NOTES.md](EXTREMAL_NOTES.md): statement audit and scope of the
  extremal definitions.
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

### Free-box normalization and recovery (review §1.1)

For `p : Fin n → ℕ` with `p i ≥ r + 2` and `q i = p i - r` (so `q i ≥ 2`), the
file [ScalFormal/Normalization.lean](ScalFormal/Normalization.lean) proves:

- **Normalization.** If `F : List (Box p)` satisfies `Covers p F` and
  `AdmissibleFull r p F` (nonempty directions, each direction at most `r`
  times), then there is `G : List (Box q)` with `Covers q G` and
  `Admissible r q G` (`normalization_free_cover`).
- **Recovery.** Conversely, from `G : List (Box q)` with `Covers q G` and
  `Admissible r q G`, there is `F : List (Box p)` with `Covers p F` and
  `AdmissibleFull r p F` (`recovery_full_cover`).
- **Equivalence.** The two existence statements are equivalent under
  `n > 0`, `r ≥ 1`, and `p i ≥ r + 2`
  (`exists_full_cover_iff_exists_free_cover`).
- **Direct corollary.** For every `F` on `B_n(p)` satisfying `Covers p F` and
  `AdmissibleFull r p F`, and every `1 ≤ c i ≤ q i`,
  `1 ≤ U q r c` (`scal_of_cover`).  This theorem is obtained by applying
  `normalization_free_cover` and the already-proved
  `scal_statement_proof`; it does not re-prove SCAL.

The hypotheses `0 < n`, `1 ≤ r`, and `r + 2 ≤ p i` are kept explicitly in
these Lean statements.  The combinatorial normalization argument itself uses
only the singleton-direction count bound and the selection of `p i - r`
remaining values; `r + 2 ≤ p i` supplies `q i ≥ 2` for the SCAL corollary.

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
6. **Free-box normalization.** At each coordinate, `singletonValues` records
   the values fixed by singleton directions (at most `r` of them, by
   `AdmissibleFull`).  `goodValues` is the complement, whose cardinality is at
   least `p i - r`; `exists_embedding_goodValues` selects the required subset.
   `pullBox` restricts boxes to that sub-box and discards boxes missing it;
   `pullBox_some_and_contains` proves coverage and
   `pullBox_some_card_two` proves singleton directions disappear.  The
   converse `recovery_full_cover` uses `firstEmbedding` and adds the `r`
   missing singleton boxes at every coordinate.  The resulting
   `scal_of_cover` theorem combines normalization with `scal_statement_proof`.

## What is here

- **Full proof of the normalized free-box SCAL** (`scal_statement`).
- **Full proof of the full-box SCAL** (`scal_full_statement`), including the
  empty predecessor direction.
- **Full proof of the review §1.1 free-box normalization in both directions**
  (`normalization_free_cover`, `recovery_full_cover`), the cover-existence
  equivalence, and the combined corollary `scal_of_cover` for arbitrary
  \(r\)-admissible full-box covers of \(B_n(p)\).
- **Consecutive-prime indexing and the extremal definitions**:
  `consecutivePrime`, `primeSizes`, `rStar p n` (the least full-box
  multiplicity for \(B_n(p)\)), and
  `rStarInfty p` (the infimum over positive dimensions).
- **Basic theory of the extremal multiplicity**: a minimizer exists
  (`rStar_spec`), covers imply the bound (`rStar_le_of_cover`), boxes lift to
  larger dimensions (`boxCastLE`), `rStar p (n+2) ≤ rStar p (n+1)`, and
  `rStar p` converges to `rStarInfty p` (`tendsto_rStar`).
- A self-contained finite-probability comparison argument for the two
  inequalities.  It does not rely on the paper's Lemma 2.5/Theorem 2.6 as a
  black box, and it covers all \(1\le c_i\le q_i\), not only \(c_i\le2\).
- No `sorry`, no `admit`, no `unsafe`, no custom `axiom`, and no
  `native_decide`.

## What is not here

- **No concrete rational instantiation or downstream arithmetic certified to
  Lean (G3/G4).**  The definitions and elementary theory of
  \(r^*_\infty(p)\) are in `ScalFormal/Extremal.lean`, and `scal_of_cover`
  can be applied to `primeSizes p n`, but repo exact rational computations and
  tail bounds remain separate checks.  Deriving a particular finite exclusion
  from `U<1`, and hence a specific numerical bound on `rStar` or
  `rStarInfty`, is not formalized.
- **No general Lorentz–Tchen/Lemma 2.5 statement.**  `convex_step_indexed`
  proves exactly the chord inequality needed for the increasing convex
  function \(\Phi(t)=(t-\delta)_+\); the general rearrangement lemma is not
  separately formalized.  This is a special-case proof, not a formalization of
  the paper's full Lemma 2.5.
- **No stage-union/conditional-atom version (review §5.3).**  The measure-level
  stage-union conclusion used by some structural reports is not stated here.
- **No evidence label is upgraded beyond the SCAL audit.**  The
  [evidence-status audit](../scal_review/EVIDENCE_STATUS_AUDIT.md) withdraws
  the former conditional-on-SCAL qualifier for S1, S3, S4, S6, S7 and S8 but
  leaves their `[proved]` labels unchanged.  The audit still does not cover
  the downstream rational/analytic-tail certificates or the numerical
  instantiation of G4.  The limit and lifting interface is now formalized in
  `ScalFormal/Extremal.lean` (2027-01-02).

## How it was checked

On 2026-12-29, with Lean 4.37.1 and Mathlib v4.37.1 (pinned in
`lean-toolchain` and `lake-manifest.json`), from this directory:

```sh
lake build SCAL
```

The build completes successfully.  The final `SCAL.lean` contains
`#print axioms` checks for `scal_statement`, `scal_full_statement`, and the
four normalization/corollary theorems, together with `rStar_spec`,
`rStar_le_iff`, `rStar_succ_le`, and `tendsto_rStarInfty`; all report:

```text
depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorryAx` appears.  The 2027-01-02 build including `ScalFormal.Extremal`
completed successfully (6688 jobs); see [CHECK.txt](CHECK.txt) and
[EXTREMAL_NOTES.md](EXTREMAL_NOTES.md).

## Next formalization steps

1. Use the formalized `rStar`/`rStarInfty` definitions to state and prove the
   concrete rational instantiation of SCAL (G3) and its consequences for
   specific dimensions.
2. Formalize the general Lemma 2.5/Lorentz–Tchen comparison and the
   stage-union version if those structural applications are needed.
3. Combine the concrete rational arithmetic (G3/G4) with the now-formalized
   limit and lifting interface.

The [evidence-status audit](../scal_review/EVIDENCE_STATUS_AUDIT.md) records
the resulting status change.  Do not further upgrade the `[proved]` labels to
"fully machine-checked": the downstream numerical certificates and their
instantiation of the extremal bounds still need separate formalization.  The
mathematical attribution to Dai–Li–Li–Yi remains.
