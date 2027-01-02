module

public import ScalFormal.Defs
public import ScalFormal.Proof
public import ScalFormal.Normalization
public import ScalFormal.Extremal

open scoped BigOperators

namespace SquarefreeBoxCover

@[expose] public section

/--
The r-admissible singleton-free squarefree box-cover SCAL inequality.

Proved in `ScalFormal.Proof` via the finite-coordinate distortion
construction and the independent-Bernoulli scalar comparison.
-/
theorem scal_statement
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (q : Fin n → ℕ) (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (hF : Covers q F) (hAdm : Admissible r q F)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) :
    1 ≤ U q r c :=
  scal_statement_proof hn r hr q hq F hF hAdm c hc

/--
Full-box version of SCAL (singleton directions allowed).  The independent
review records that the S1 no-2 theorem uses this form rather than the
free-box formula.
-/
theorem scal_full_statement
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (p : Fin n → ℕ) (hp : ∀ i, 2 ≤ p i)
    (F : List (Box p)) (hF : Covers p F) (hAdm : AdmissibleFull r p F)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (p i : ℝ)) :
    1 ≤ Ufull p r c :=
  scal_full_statement_proof hn r hr p hp F hF hAdm c hc

#print axioms SquarefreeBoxCover.scal_statement
#print axioms SquarefreeBoxCover.scal_full_statement
#print axioms SquarefreeBoxCover.normalization_free_cover
#print axioms SquarefreeBoxCover.recovery_full_cover
#print axioms SquarefreeBoxCover.exists_full_cover_iff_exists_free_cover
#print axioms SquarefreeBoxCover.scal_of_cover
#print axioms SquarefreeBoxCover.rStar_spec
#print axioms SquarefreeBoxCover.rStar_le_iff
#print axioms SquarefreeBoxCover.rStar_succ_le
#print axioms SquarefreeBoxCover.tendsto_rStarInfty

end

end SquarefreeBoxCover
