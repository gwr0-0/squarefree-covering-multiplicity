# Statement audit: finite avoidance calculus

Date: 2026-12-30. Source: [Revision 4 of *Minimum counts and stability for
independent transversals under pairwise density
bounds*](../strong_blockers_revision4/transversals.tex), especially
§1 (`\label{budget}`, `\label{balanced}`, `\label{power}`), and the
atom-splitting paragraph before `Theorem 2`.

This note maps the Lean declarations to the paper's objects. It is a
translation record, not an additional mathematical proof.

## Objects

| Paper | Lean | Notes |
|---|---|---|
| finite `V_i`, `μ_i`, `E_ij`, `π_ij = μ_i ⊗ μ_j` | `IndependentTransversal.System ι`, `Weighted s` | `ι` is any finite linearly ordered type; the paper's `[n]` is the case `ι = Fin n`. `System` includes finite-type and decidable-equality data. |
| product weight of an assignment | `System.weight s x` | `∏ i, s.μ i (x i)` |
| `Z(S)` | `System.Z s S` | finite sum over all full assignments, with the avoidance indicator depending only on `S`. For `Weighted s`, coordinates outside `S` sum to one, so this is the paper's `Z(S)`. |
| `π_ij(E_ij)` | `System.pairProb s i j` | full product-measure expectation of the indicator of `E_ij`. For `Weighted s` and `i ≠ j` (in particular `i<j`), marginalizing all other coordinates gives the factored sum `∑_{V_i}∑_{V_j}` and hence `π_ij(E_ij)`; the factored identity is not separately proved as a Lean theorem. At `i=j`, `pairProb s i i` is the diagonal sum `∑_a μ_i(a) 1[E_ii(a,a)]`, not a product-measure mass, and no paper statement uses it. |
| `π_ij(E_ij) ≤ c/n` for all `i<j` | `System.Budget s c` | `Fintype.card ι` plays the role of `n`. |
| same budget on a subset `T` | `System.BudgetOn s c T` | used for the residual parts after conditioning. |
| atom splitting | `Refinement s t`, `Z_atom_split` | an arbitrary finite splitting is the special case where each old atom is replaced by a nonempty finite fiber of new atoms whose weights sum to the old mass. |
| conditioning on `X_i = a` | `System.pin s i a` | replaces `μ_i` by the Dirac mass at `a` and leaves every `E_ij` unchanged. This is a formal replacement for every `a`; it is the usual conditional distribution only when `μ_i(a) > 0`. |

The paper discards zero-mass atoms at the start of §1. The Lean model allows
zero weights throughout; no argument uses positivity of individual atoms.

The paper sets `E_ji = E_ij^T`. The Lean `E` is an arbitrary relation for
every ordered pair; no transpose coherence is imposed. All avoidance and
budget statements read only `i<j`, so `i>j` and `i=j` are outside the
paper-facing domain. The `Refinement.forbidden` condition is required for all
ordered pairs, which is stronger than the `i<j`-only avoidance event needs;
genuine atom splittings satisfy it.

## Statements formalized

All theorem names below are in the namespace
`IndependentTransversal.System`; `Basic.lean` contains the proofs.

1. **Finite sum over assignments.**
   `sum_fun_prod` is the finite dependent-product Fubini identity
   `∑_{x : Π i, β i} ∏ i, f i (x i) = ∏ i, ∑_{y : β i} f i y`.
   It is the only product-sum rearrangement used in the basic identities.
   `sum_delta` and `sum_delta_mul` are the point-mass specializations.
2. **Normalization.** `sum_weight_eq_one` proves
   `∑ x, weight s x = 1` from `Weighted s`.
   `weight_nonneg`, `Z_nonneg`, `Z_le_one`, `pairProb_nonneg`,
   `pairProb_le_one` give the corresponding elementary bounds under
   `Weighted s`.
3. **Empty set.** `Z_empty` proves `Z s ∅ = 1` for `Weighted s`.
4. **Monotonicity.** `Avoids.mono` says avoiding on `T` implies avoiding on
   any `S ⊆ T`. `Z_mono` proves `Z s T ≤ Z s S` for `S ⊆ T` when
   `Weighted s`. The proof uses only nonnegativity, but the Lean signature
   carries `Weighted s`; monotonicity in the forbidden relation `E` is not
   formalized.
5. **Complement and union bound.** Under `Weighted s`, `one_sub_Z_eq` writes
   `1 - Z(S)` as the weighted mass of the complement event.
   `avoid_indicator_le` is a pure indicator inequality and needs no
   `Weighted` assumption; it bounds the complement indicator by the number of
   forbidden pairs present. Summing and exchanging finite sums under
   `Weighted s` gives `union_bound`:
   `1 - Z(S) ≤ ∑ i ∈ S, ∑ j ∈ S, if i<j then pairProb i j else 0`.
   This is the formal counterpart of the elementary Bonferroni estimate; it
   is not used as a hypothesis for any other declaration and is not claimed
   to be sharp.
6. **Refinement / atom splitting.**
   `Refinement` carries coordinate maps `π_i`, pushforward of weights on
   fibers, and pullback of forbidden relations.
   `fiberEquiv`, `sum_weight_comp` prove the weighted change-of-variables
   identity on assignments. Consequences:
   - `Z_refinement`: `t.Z S = s.Z S` for every `S`;
   - `Z_atom_split`: the same statement with the refinement data written out
     directly, as atom splitting;
   - `pairProb_refinement`: `t.pairProb i j = s.pairProb i j`;
   - `budget_iff_of_refinement`: `t.Budget c ↔ s.Budget c`.
   This formally covers the atom-splitting invariance stated in §1 of the
   paper, including the arbitrary finite splittings over which the distance
   `d_n` is defined. The paper's distance `d_n` itself is not defined here.
7. **Conditioning.**
   `assignEquiv` splits an assignment into its value at `i` and all remaining
   coordinates. `weight_assignEquiv_symm` and `weight_pin_assignEquiv_symm`
   record the weight factorization for the original and pin systems.
   `Z_pin_eq_sum` writes `(pin s i a).Z S` as a sum over the remaining
   coordinates; `Z_condition` proves the purely algebraic identity
   `Z s S = ∑ a : s.V i, s.μ i a * (pin s i a).Z S`.
   This identity does not require `Weighted` (it holds termwise), although
   it is interpreted as averaging conditional probabilities under
   `Weighted`.
   No positivity of `μ_i(a)` is required by the identity: when `μ_i(a) > 0`,
   `(pin s i a).Z S` is the usual conditional avoidance probability; when
   `μ_i(a) = 0`, `pin` is a formal replacement and only the algebraic identity
   is asserted.
   `pin_weighted` shows `pin` preserves normalization.
8. **Budget after conditioning.**
   `pairProb_pin_of_ne` proves that for `k,l ≠ i`,
   `(pin s i a).pairProb k l = s.pairProb k l`, using `Weighted s`.
   `budget_pin_erase` proves `(pin s i a).BudgetOn c (T.erase i)` from
   `Weighted s` and `Budget s c`. Pairs containing `i` are intentionally
   excluded: after conditioning they are not governed by the original `c/n`
   bound.

## Deliberately not included

The following are part of the paper or of the wider project but are not
proved in this directory:

- the recovery ratio `Recovery α`, `Lemma half` (recovery ≥ 1/2 for
  `c ≤ 1/4`), and the deletion/comparison lemma;
- balanced label systems (`w_ij`, ordinary values and labels), `h(c)`,
  the phase transition `c_*`, and every rate formula;
- `Theorem 1`, `Theorem 2`, `Theorem 3`, Proposition 4, Proposition 11 and
  the conditional `\mathcal R(c)` §8 argument;
- the finite arithmetic checks in `../strong_blockers_revision4/verify.py`;
- the definitions of `d_n`, `F_n(c)`, and the limit statements.

No evidence label in `STATUS.md` is changed. In particular, this package does
not make the paper's main theorems "Lean-verified". Its `[proved]`-level
claims are limited to the finite lemmas listed above, which are checked by
the Lean kernel under the standard axioms recorded in `CHECK.txt`.
