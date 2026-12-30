import TransversalFormal.Basic

/-!
All-declaration axiom audit for the finite transversal calculus.
Run from this directory with `lake env lean AxiomsAll.lean`.
The output lists all 29 theorem/lemma declarations of
`TransversalFormal/Basic.lean`; each depends only on the standard axioms.
-/

namespace IndependentTransversal

#print axioms sum_fun_prod
#print axioms sum_delta
#print axioms sum_delta_mul
#print axioms System.Budget.budgetOn
#print axioms System.sum_weight_eq_one
#print axioms System.weight_nonneg
#print axioms System.Z_nonneg
#print axioms System.Z_le_one
#print axioms System.pairProb_nonneg
#print axioms System.pairProb_le_one
#print axioms System.Z_empty
#print axioms System.Avoids.mono
#print axioms System.Z_mono
#print axioms System.one_sub_Z_eq
#print axioms System.avoid_indicator_le
#print axioms System.union_bound
#print axioms System.sum_weight_comp
#print axioms System.Z_refinement
#print axioms System.Z_atom_split
#print axioms System.pairProb_refinement
#print axioms System.budget_iff_of_refinement
#print axioms System.weight_assignEquiv_symm
#print axioms System.pin_weighted
#print axioms System.weight_pin_assignEquiv_symm
#print axioms System.Z_pin_eq_sum
#print axioms System.Z_condition
#print axioms System.extendAssign_apply_ne
#print axioms System.pairProb_pin_of_ne
#print axioms System.budget_pin_erase

end IndependentTransversal
