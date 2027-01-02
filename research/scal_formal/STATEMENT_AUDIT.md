# Statement audit for `SCAL.lean`

This is a translation note, not a proof. It records what each Lean object
means, what it does **not** encode, and the answers the independent review
[../scal_review/REPORT.md](../scal_review/REPORT.md) (2026-12-29) gave to the
statement questions. The review verdict is **ACCEPT WITH CORRECTIONS**; its
corrections are recorded below.

## Mapping

| Prose SCAL object | Lean name | Notes |
|---|---|---|
| \(x\in\prod_{i<n}\{0,\dots,q_i-1\}\) | `Point q := (i : Fin n) → Fin (q i)` | `Fin (q i)` has `q i` values; `Fin n` is zero-indexed |
| box, direction \(S\), fixed values | `Box q` with `dir : Finset (Fin n)` and `val : (i) → i ∈ dir → Fin (q i)` | syntactically an empty direction is allowed; `Admissible`/`AdmissibleFull` exclude it |
| \(x\) belongs to a box | `Box.Contains b x` | equality on every `i ∈ b.dir` |
| family covers the product | `Covers q F` | `F : List (Box q)`; `∀ x, ∃ b ∈ F, b.Contains x` |
| at most \(r\) boxes per direction | `Admissible r q F` / `AdmissibleFull r q F` | `List.countP`; repeated entries count separately |
| directions have size at least two after free-box normalization | `Admissible r q F` first conjunct | `2 ≤ b.dir.card` for every `b ∈ F` |
| full-box version: nonempty directions, singleton allowed | `AdmissibleFull r q F` first conjunct | `b.dir.Nonempty`, not size two |
| \(B_i\sim\mathrm{Bernoulli}(c_i/q_i)\) independent | `bernWeight q c b` | product over `i`; expectation is the finite sum over all `b : Fin n → Bool` |
| \(K_{j-1}=B_1+\cdots+B_{j-1}\) | `K b j` | `Finset.univ.filter (i < j) |>.sum (if b i then 1 else 0)` |
| \(\delta_j=1-1/c_j\) | `delta c j` | real division |
| free-box \(U_n^{(r)}(c)\) | `U q r c` | coefficient \(r(2^{K_{j-1}}-1)/q_j\) |
| full-box \(\widetilde U_n^{(r)}(c)\) | `Ufull p r c` | coefficient \(r\,2^{K_{j-1}}/p_j\), used by the S1 no-2 theorem |
| conclusion for all \(1\le c_i\le q_i\) | `scal_statement` / `scal_full_statement` | `hc : ∀ i, 1 ≤ c i ∧ c i ≤ ...` |
| free-box normalization direction | `normalization_free_cover` | `AdmissibleFull r p F` ⇒ `Admissible r (p-r) G` with `Covers` |
| recovery direction | `recovery_full_cover` | restores the `r` missing singleton boxes per coordinate |
| cover-existence equivalence | `exists_full_cover_iff_exists_free_cover` | forward and backward normalization under `n>0`, `r≥1`, `p i ≥ r+2` |
| SCAL from an arbitrary \(B_n(p)\) cover | `scal_of_cover` | derived from `normalization_free_cover` plus `scal_statement_proof` |

## Answers from the independent review

The questions raised in the previous draft are now answered as follows.

1. **Does the arbitrary-`q` statement hold?** Yes. Review §3.1 constructs the
   comparison on arbitrary finite product sets; no primality or unique
   factorization is used. The free-box theorem is stated for any integer
   \(q_i\ge2\). The Lean statement uses `2 ≤ q i`.
2. **Does the free-box normalization yield exactly this `Admissible`
   predicate?** Yes. Review §1.1 proves the equivalence between an arbitrary
   r-admissible cover of \(B_n(p)\) and a singleton-free r-admissible cover
   of \(\prod_i\mathrm{Fin}(p_i-r)\). The mathematical route is the review's;
   the equivalence is formalized by `normalization_free_cover`,
   `recovery_full_cover`, and `exists_full_cover_iff_exists_free_cover` in
   `ScalFormal/Normalization.lean`.
3. **Is the factor \(r(2^{K_{j-1}}-1)\) correct?** Yes. Review §3.3 explains
   the factor \(r\) from the direction cap and the \(-1\) from removing the
   empty predecessor direction (singleton directions already removed). The
   index is \(j-1\), not \(j\). No contradiction from overlaps or repeated
   directions was found.
4. **Is the range \(1\le c_i\le q_i\) valid?** Yes. The paper's illustrative
   hypothesis \(0\le\delta\le1/2\) (i.e. \(c\le2\)) is not needed. Review
   §3.2 extends the distortion algebra to \(0\le\delta<1\), i.e. all finite
   \(c\ge1\). The repo has actual schedules with \(37/9\) and \(104/29\).
5. **Is the joint directional-convexity comparison required?** No, not for
   SCAL. Review §2.2 says the paper's §3 joint comparison is for other
   applications; the scalar equality follows from §2 (Lemma 2.5 and
   Theorem 2.6) and the counting rewrite in review §3.3.
6. **What about the full-box formula used by S1?** The review records it as
   the separate SCAL-full statement (`Ufull`) with coefficient
   \(r\,2^{K_{j-1}}/p_j\). The paper's Theorem 1.3(ii) about distinct moduli
   does not imply the r-admissible statement directly. The Lean file now has
   `scal_full_statement` for this variant.

## Normalization mapping (review §1.1)

`normalization_free_cover` keeps, at each coordinate, the values not used by
singleton directions (at most `r` of them) and selects `p i - r` of them; boxes
whose fixed values lie outside the selected subset are discarded.  The
converse `recovery_full_cover` embeds `Fin (p i - r)` as the first values and
adds the `r` remaining singleton boxes at each coordinate.
`exists_full_cover_iff_exists_free_cover` is the resulting equivalence, and
`scal_of_cover` applies `normalization_free_cover` before
`scal_statement_proof`.  The hypotheses `0 < n`, `1 ≤ r`, and `r + 2 ≤ p i` are
retained explicitly; `p i ≥ r + 2` gives `q i = p i - r ≥ 2` for the scalar
statement.

## Remaining scope differences / caution

1. **Consecutive primes are not built in.** `scal_statement` takes arbitrary
   `q : Fin n → ℕ` with `q i ≥ 2`. This is the reviewed general form; the
   repository's \(q_i=p_i-r\) case is an immediate specialization.
2. **Already normalized cover in `scal_statement`.** `Covers q F` is a cover
   of the full product `∏ Fin (q i)` by boxes whose directions have size at
   least two. The step from an arbitrary `AdmissibleFull` cover of `B_n(p)`
   is now formalized in `ScalFormal/Normalization.lean` and exposed as
   `scal_of_cover`; the hypothesis of `scal_statement` itself is unchanged.
3. **`F` is a list, not a set.** Direction multiplicity is the number of
   entries with that direction. Repeated identical boxes count; this only
   strengthens the assumption and is harmless for the cover implication.
4. **No empty-direction box.** `Admissible` requires size at least two.
   `AdmissibleFull` requires nonempty; both exclude the degenerate
   whole-product box.
5. **Positive n, r≥1, q_i≥2.** These are explicit hypotheses. The review
   notes that central certificates all have \(q_i\ge2\). The edge \(q_i=1\)
   can also be handled separately (review §4.1), but is not in the Lean
   statement.
6. **Real `c`.** `c : Fin n → ℝ` is restricted only by
   `1 ≤ c i ≤ (q i : ℝ)`. No rationality is assumed.
7. **Finite expectation is literal.** `U` sums over all Boolean vectors
   rather than using `ProbabilityTheory`. This is the same finite
   expectation for independent Bernoulli variables; no measure theory is
   hidden. A future formal proof may change representation only after
   proving equivalence.
8. **Stage-union/conditional-atom variant not stated.** Review §5.3
   identifies a stronger measure-level variant used by structural reports
   (S11 Theorem B); it can be derived from the distortion construction but
   is not part of this file.

## Current verification status

As of 2027-01-02, `SCAL.lean` compiles under Lean 4.37.1 with Mathlib
v4.37.1 and the normalized SCAL theorems, the normalization/recovery
theorems, and the extremal definitions/basic theory are fully proved (no
`sorry`).  `#print axioms` for each of the six SCAL theorems and for
`rStar_spec`, `rStar_le_iff`, `rStar_succ_le`, and `tendsto_rStarInfty`
reports only `[propext, Classical.choice, Quot.sound]`; there is no
`sorryAx`.  See [PROOF_NOTES.md](PROOF_NOTES.md) for the proof architecture
and the declaration-to-review-section cross-reference, and
[EXTREMAL_NOTES.md](EXTREMAL_NOTES.md) for the definitions
\(r_p^*(n)\)/\(r^*_\infty(p)\) and their elementary properties.

This verifies the normalized free-box inequality, the full-box inequality,
the review §1.1 free-box normalization/recovery, the existence equivalence,
and the direct `scal_of_cover` corollary from an arbitrary `AdmissibleFull`
cover of `B_n(p)`.  The consecutive-prime indexing, definitions of
\(r_p^*(n)\) and \(r^*_\infty(p)\), cover lifting monotonicity, and
limit convergence are formalized in `ScalFormal/Extremal.lean`.  It does
**not** instantiate SCAL with concrete rational schedules or formalize the
downstream rational/analytic-tail certificates.  The
[evidence-status audit](../scal_review/EVIDENCE_STATUS_AUDIT.md) withdraws
the former conditional-on-SCAL qualifier for S1, S3, S4, S6, S7 and S8; the
`[proved]` labels remain.
