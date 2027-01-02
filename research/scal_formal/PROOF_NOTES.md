# Proof notes and review cross-reference

2026-12-29; extremal definitions added 2027-01-02.  This note records how the Lean proof works and how its
declarations relate to [../scal_review/REPORT.md](../scal_review/REPORT.md).
The target theorems are `scal_statement` (free boxes, review §1),
`scal_full_statement` (full boxes, review §1.2), and the free-box
normalization/recovery of review §1.1 with its corollary `scal_of_cover`.
The definitions and elementary theory of the extremal multiplicity are in
[ScalFormal/Extremal.lean](ScalFormal/Extremal.lean) and
[EXTREMAL_NOTES.md](EXTREMAL_NOTES.md).
They are proved in [SCAL.lean](SCAL.lean) using the lemmas in
[ScalFormal/Proof.lean](ScalFormal/Proof.lean) and
[ScalFormal/Normalization.lean](ScalFormal/Normalization.lean).

## 1. Relationship to the reviewed proof

The review derives SCAL from the distortion construction of Dai–Li–Li–Yi
§2.1–2.2 and the scalar comparison Lemma 2.5/Theorem 2.6, then adds the
`r`-adaptation and the free/full-box counting (review §3.1–3.3).  The Lean
formalization keeps the same finite-coordinate distortion and counting, but
uses a simpler self-contained comparison in place of the paper's general
Lemma 2.5/Theorem 2.6:

- For an increasing convex \(\Phi\), nonnegative weights \(\beta_a\), and
  \(\{0,1\}\)-valued indicators with conditional means at most \(p\), the chord
  inequality gives
  \[
    \mathbb E\Phi(W_0+Y)\le (1-p)\Phi(W_0)+p\Phi(W_0+A),
  \]
  where \(0\le Y\le A\) and \(\mathbb E Y\le pA\).  This is exactly the
  content needed when one coordinate is replaced by its independent Bernoulli
  indicator, and it avoids formalizing the paper's general sorted/rearrangement
  lemma.
- Iterating this step coordinate by coordinate gives
  `comparison_stage`, the finite-coordinate comparison with independent
  Bernoulli variables (review §3.1, specialized to the SCAL functions).
- The distortion multiplier is defined for all finite \(c_j\ge1\), using
  `delta c j = 1 - 1/c j`; no \(c_j\le2\) restriction is used (review §3.2).
- The `r`-direction multiplicity gives the factor \(r\); removing singleton
  directions gives the `-1` and the index `K_{j-1}` (review §3.3).  For the
  full-box version the empty predecessor direction is retained, giving
  \(r2^{K_{j-1}}\) (review §1.2).

## 2. Main declarations

| Lean declaration | Role | Review location |
|---|---|---|
| `scal_statement_proof` | free-box normalized SCAL | §1, §3.1–3.3 |
| `scal_full_statement_proof` | full-box SCAL (singleton directions allowed) | §1.2, §3.1–3.3 |
| `normalization_free_cover` | `AdmissibleFull` cover of `B_n(p)` ⇒ singleton-free cover of `∏ Fin (p i - r)` | §1.1 |
| `recovery_full_cover` | singleton-free cover of `∏ Fin (p i - r)` ⇒ `AdmissibleFull` cover of `B_n(p)` | §1.1 |
| `exists_full_cover_iff_exists_free_cover` | existence equivalence of the two cover formats | §1.1 |
| `scal_of_cover` | direct SCAL conclusion for an arbitrary `B_n(p)` cover, via normalization plus `scal_statement_proof` | §1.1 + §1 |
| `stage_count_le` | free-box count `N_j ≤ r(2^{|A|}-1)` | §3.3 steps 5–6 |
| `stage_count_le_full` | full-box count `N_j ≤ r 2^{|A|}` | §1.2, §3.3 |
| `K_eq_card` | `K_{j-1} = |{i<j : B_i=true}|` | §3.3, `K` definition |
| `stage_reference_le` / `stage_reference_le_full` | reference bound with `2^{K}-1` / `2^{K}` | §3.3 (11), §1.2 |
| `stage_contribution_bound` / `stage_contribution_bound_full` | per-stage inequality | §3.3 (9)–(12), §1.2 |
| `dist_stage_mass` | `μ_{j+1}(B_j)` stage mass formula | §3.2–3.3, Lemma 2.1 adaptation |
| `comparison_stage` | finite-coordinate distortion/Bernoulli comparison | §3.1 (8), §3.3 step 4 |
| `convex_step_indexed` | chord/first-moment comparison for one coordinate | §3.1 (Lemma 2.5 specialization) |
| `one_le_sum_stage_mass` | union bound `1 ≤ Σ_j μ_{j+1}(B_j)` | §3.3 (13) |
| `alpha_le_active` | `α_j ≤ N_j/q_j` | §3.3 (10) |
| `comp_lhs_eq` | weighted reference sum equals active-box count over `q_j` | §3.3 step 3–4 |
| `fiber_stage_sum` | fibre contribution equals `q_j c_j (α_j−δ_j)_+` | §3.2 (Lemma 2.1 algebra) |

### Normalization proof (review §1.1)

`normalization_free_cover` keeps the `p i - r` values at coordinate `i` not
occupied by a singleton direction.  There are at most `r` singleton values by
`AdmissibleFull`, so `goodValues_card` gives at least `p i - r` remaining
values and `exists_embedding_goodValues` selects an embedding of
`Fin (p i - r)` into them.  `pullBox` restricts a box whose fixed values all
lie in the selected images and discards all others; the selected images miss
every singleton value, so `pullBox_some_card_two` shows that the retained
directions still have size at least two.  `pullBox_some_and_contains` proves
coverage and the counting lemma
`countP_filterMap_le_of_preserves` preserves the direction multiplicity bound.

`recovery_full_cover` uses `firstEmbedding` and `firstEmbedding_apply_val`,
lifts every box, and restores the `r` missing values at each coordinate via
`singletonBox`/`singletonBoxes`.  The direction-count bound is
`countP_singletonPart_le`.  The hypotheses `0 < n`, `1 ≤ r`, and
`r + 2 ≤ p i` are retained explicitly in the main statements.

The remaining declarations are finite-measure/algebra infrastructure used by
the rows above:

- **Defs / finite product bookkeeping** (review §1, §3.1, §3.3):
  `Cube`, `Cube.get`, `Cube.get_eq_iff`, `pointEquiv`, `Cube.set`,
  `Cube.get_set_self`, `Cube.get_set_of_ne`, `Cube.set_get`, `Cube.set_set`,
  `Cube.set_comm`, `Cube.val_set_of_ne`, `Box.ContainsCube`,
  `Box.containsCube_iff`, `Box.eraseDir`, `Box.eraseDir_dir`.
- **Stages and fibres** (review §3.3, §1.2):
  `IsStage`, `stageBoxes`, `fiberSet`, `alpha`, `fiberSet_set`, `alpha_set`,
  `card_cube`, `sum_uniform`, `alpha_nonneg`, `alpha_le_one`.
- **Distortion algebra and parameter range** (review §3.2):
  `delta_nonneg`, `delta_lt_one`, `one_sub_delta`, `inv_one_sub_delta`,
  `stepWeight`, `stepWeight_set`, `sum_ite_mem_fintype`, `Rest`, `restEquiv`,
  `restEquiv_symm_get`, `restEquiv_symm_set`, `sum_cube_eq_sum_rest`,
  `Box.containsCube_set_gt`, `fiberSet_set_of_gt`, `alpha_set_of_gt`,
  `stepWeight_set_of_gt`, `stepWeight_nonneg`, `stepWeight_le_c`,
  `sum_stepWeight`, `sum_mul_of_invariant`, `dependsBelow_mono`,
  `dependsBelow_indicator`, `IndepAt`, `DependsBelow`.
- **Distortion measures and marginals** (review §2.1/§3.2):
  `uniformMass`, `dist`, `dist_zero`, `dist_succ`, `prod_q_pos`,
  `dist_nonneg`, `dist_invariant`, `dist_sum_one`, `one_step_preserve`,
  `dist_marginal`, `dist_succ_le_c`, `sum_indicator_coord`, `dist_cond_le`,
  `inWeight`, `inWeight_card`, `fiber_stage_sum`.
- **Boolean/Bernoulli bookkeeping** (review §3.1, §3.3):
  `BoolRest`, `boolEquiv`, `sum_bool_split`, `bitWeight`, `restWeight`,
  `bernWeight_split`, `boolEquiv_symm_apply_self`, `boolEquiv_symm_apply_ne`,
  `bernWeight_boolEquiv`, `bernWeight_sum_one`, `sum_bernWeight_bool_case`,
  `sum_bernWeight_indep_k`, `bernWeight_nonneg`.
- **Hybrid comparison and decomposition** (review §3.1):
  `predFactor`, `predHybrid`, `predHybrid_not_mem_Bf_Bt`,
  `predHybrid_not_mem_step`, `predHybrid_mem_Bf_zero`,
  `predHybrid_mem_step`, `predHybrid_succ_rest`, `predHybrid_nonneg`,
  `predHybrid_dependsBelow`, `predHybrid_k_Bt_eq`, `predHybrid_succ_Bt_eq`,
  `hybrid`, `hybrid_dependsBelow`, `hybrid_nonneg`, `stepCoef`, `stepValue`,
  `hybrid_step_decomp`, `predHybrid_eq_indicator`, `stepCoef_dependsBelow`,
  `stepCoef_nonneg`, `hybrid_k_eq_ite`, `sum_bernWeight_bool_case`,
  `sum_bernWeight_indep_k`.
- **Counting infrastructure** (review §3.3):
  `sum_fin_get_eq_list_sum`, `list_sum_ite_eq_countP`, `sum_fin_ite_eq_countP`,
  `card_filter_get_eq_countP`, `sum_fin_ite_real_eq_countP`,
  `prod_bool_indicator`, `box_containsCube_set_stage_imp`, `activeIndices`,
  `comp_lhs_eq`, `alpha_le_active`.
- **Stage mass / union bound** (review §3.2–3.3):
  `StageCovers`, `stageIndicator`, `dist_stage_mass`, `stageIndicator_nonneg`,
  `stageIndicator_dependsBelow`, `cover_stageIndicator_ge_one`,
  `one_le_sum_stage_mass`, `posPart_monotone`, `posPart_chord`.
- **Full-box variant** (review §1.2):
  the `_full` versions of the count, reference and stage bounds and the final
  `scal_full_statement_proof`.  `one_le_sum_stage_mass` is shared.

## 3. What remains outside these Lean files

- The free-box normalization of review §1.1 **is now formalized** in both
  directions (`normalization_free_cover`, `recovery_full_cover`) and as an
  existence equivalence (`exists_full_cover_iff_exists_free_cover`); hence the
  scalar inequality for an arbitrary `AdmissibleFull` cover of `B_n(p)` is
  available as `scal_of_cover`.
- The consecutive-prime indexing and the definitions of \(r_p^*(n)\) and
  \(r^*_\infty(p)\), together with existence, lifting monotonicity, and
  convergence, are formalized in
  [ScalFormal/Extremal.lean](ScalFormal/Extremal.lean).
- The repository's exact rational certificates and analytic tails (G3), and
  the derivation of concrete bounds on \(r_p^*(n)\) or \(r^*_\infty(p)\) from
  them, are not formalized in this directory.
- The paper's full Lemma 2.5/Theorem 2.6 and the stage-union
  (`SCAL-U`, review §5.3) statement are not separately formalized; the Lean
  comparison is the self-contained special case needed for SCAL.

The [evidence-status audit](../scal_review/EVIDENCE_STATUS_AUDIT.md)
withdraws the former conditional-on-SCAL qualification for S1, S3, S4, S6,
S7 and S8; their `[proved]` labels remain.  These omissions are stated so
that no evidence label is silently upgraded to "fully machine-checked".
