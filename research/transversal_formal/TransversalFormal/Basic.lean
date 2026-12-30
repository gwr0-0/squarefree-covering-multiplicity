module

public import Mathlib.Tactic

set_option linter.unusedSectionVars false

open scoped BigOperators
open Classical

namespace IndependentTransversal

@[expose] public section

variable {ι : Type*} [Fintype ι] [DecidableEq ι] [LinearOrder ι]

/-- A finite independent-sampling system: finite value sets, probability
weights, and forbidden relations between every ordered pair of parts. -/
structure System (ι : Type*) [Fintype ι] where
  V : ι → Type
  fintype : ∀ i, Fintype (V i)
  decEq : ∀ i, DecidableEq (V i)
  μ : ∀ i, V i → ℝ
  E : ∀ i j, V i → V j → Prop

instance (s : System ι) (i : ι) : Fintype (s.V i) := s.fintype i
instance (s : System ι) (i : ι) : DecidableEq (s.V i) := s.decEq i

/-- A full assignment, choosing one value in every part. -/
abbrev Assign (s : System ι) := (i : ι) → s.V i

instance (s : System ι) : Fintype (Assign s) := by
  dsimp [Assign]
  infer_instance

/-- Sum of a product over all dependent functions equals the product of sums. -/
theorem sum_fun_prod {κ : Type*} [Fintype κ] [DecidableEq κ]
    {β : κ → Type*} [∀ i, Fintype (β i)] (f : ∀ i, β i → ℝ) :
    (∑ x : (i : κ) → β i, ∏ i, f i (x i)) = ∏ i, ∑ y : β i, f i y := by
  classical
  have h := Finset.prod_univ_sum (t := fun i => (Finset.univ : Finset (β i)))
    (f := fun i y => f i y)
  simpa [Fintype.piFinset_univ] using h.symm

/-- The singleton delta weight has total mass one. -/
lemma sum_delta {α : Type*} [Fintype α] [DecidableEq α] (a : α) :
    (∑ y : α, (if y = a then (1 : ℝ) else 0)) = 1 := by
  simp [Finset.sum_ite_eq', Finset.mem_univ]

/-- A singleton delta extracts one value from a sum of arbitrary summands. -/
lemma sum_delta_mul {α : Type*} [Fintype α] [DecidableEq α] (a : α) (H : α → ℝ) :
    (∑ b : α, (if b = a then (1 : ℝ) else 0) * H b) = H a := by
  classical
  rw [Finset.sum_eq_single a]
  · simp
  · intro b _ hb
    simp [hb]
  · intro ha
    simp at ha

namespace System



/-- Product weight of a full assignment. -/
noncomputable def weight (s : System ι) (x : Assign s) : ℝ :=
  ∏ i : ι, s.μ i (x i)

/-- No forbidden pair with both endpoints in `S`. -/
def Avoids (s : System ι) (S : Finset ι) (x : Assign s) : Prop :=
  ∀ i ∈ S, ∀ j ∈ S, i < j → ¬ s.E i j (x i) (x j)

/-- Probability of avoiding all forbidden pairs internal to `S`. -/
noncomputable def Z (s : System ι) (S : Finset ι) : ℝ := by
  classical
  exact ∑ x : Assign s, s.weight x * (if s.Avoids S x then 1 else 0)

/-- Nonnegative weights summing to one on every part. -/
def Weighted (s : System ι) : Prop :=
  (∀ i x, 0 ≤ s.μ i x) ∧ (∀ i, ∑ x : s.V i, s.μ i x = 1)

/-- The probability of the forbidden relation between parts `i` and `j`. -/
noncomputable def pairProb (s : System ι) (i j : ι) : ℝ := by
  classical
  exact ∑ x : Assign s, s.weight x * (if s.E i j (x i) (x j) then 1 else 0)

/-- The uniform per-pair budget `pi_ij(E_ij) <= c / (#parts)`. -/
def Budget (s : System ι) (c : ℝ) : Prop :=
  ∀ i j, i < j → s.pairProb i j ≤ c / (Fintype.card ι : ℝ)

/-- The same budget only for ordered pairs inside a set `T`. -/
def BudgetOn (s : System ι) (c : ℝ) (T : Finset ι) : Prop :=
  ∀ i ∈ T, ∀ j ∈ T, i < j → s.pairProb i j ≤ c / (Fintype.card ι : ℝ)

theorem Budget.budgetOn (s : System ι) (hs : s.Budget c) (T : Finset ι) :
    s.BudgetOn c T := by
  intro i _ j _ hij
  exact hs i j hij

theorem sum_weight_eq_one (s : System ι) (hs : s.Weighted) :
    (∑ x : Assign s, s.weight x) = 1 := by
  simpa [Assign, weight, hs.2] using
    (sum_fun_prod (κ := ι) (β := fun i => s.V i) (f := fun i y => s.μ i y))

theorem weight_nonneg (s : System ι) (hs : s.Weighted) (x : Assign s) :
    0 ≤ s.weight x := by
  unfold weight
  exact Finset.prod_nonneg (fun i _ => hs.1 i (x i))

theorem Z_nonneg (s : System ι) (hs : s.Weighted) (S : Finset ι) :
    0 ≤ s.Z S := by
  classical
  unfold Z
  refine Finset.sum_nonneg (fun x _ => ?_)
  exact mul_nonneg (s.weight_nonneg hs x) (by split_ifs <;> norm_num)

theorem Z_le_one (s : System ι) (hs : s.Weighted) (S : Finset ι) :
    s.Z S ≤ 1 := by
  classical
  unfold Z
  calc
    (∑ x : Assign s, s.weight x * (if s.Avoids S x then 1 else 0))
        ≤ ∑ x : Assign s, s.weight x := by
          refine Finset.sum_le_sum (fun x _ => ?_)
          exact mul_le_of_le_one_right (s.weight_nonneg hs x)
            (by split_ifs <;> norm_num)
    _ = 1 := s.sum_weight_eq_one hs

theorem pairProb_nonneg (s : System ι) (hs : s.Weighted) (i j : ι) :
    0 ≤ s.pairProb i j := by
  classical
  unfold pairProb
  refine Finset.sum_nonneg (fun x _ => ?_)
  exact mul_nonneg (s.weight_nonneg hs x) (by split_ifs <;> norm_num)

theorem pairProb_le_one (s : System ι) (hs : s.Weighted) (i j : ι) :
    s.pairProb i j ≤ 1 := by
  classical
  unfold pairProb
  calc
    (∑ x : Assign s, s.weight x * (if s.E i j (x i) (x j) then 1 else 0))
        ≤ ∑ x : Assign s, s.weight x := by
          refine Finset.sum_le_sum (fun x _ => ?_)
          exact mul_le_of_le_one_right (s.weight_nonneg hs x)
            (by split_ifs <;> norm_num)
    _ = 1 := s.sum_weight_eq_one hs

theorem Z_empty (s : System ι) (hs : s.Weighted) : s.Z ∅ = 1 := by
  classical
  have h : s.Z ∅ = ∑ x : Assign s, s.weight x := by
    unfold Z Avoids
    simp
  rw [h, s.sum_weight_eq_one hs]

theorem Avoids.mono (s : System ι) {S T : Finset ι} (hST : S ⊆ T)
    {x : Assign s} (hx : s.Avoids T x) : s.Avoids S x := by
  intro i hi j hj hij
  exact hx i (hST hi) j (hST hj) hij

theorem Z_mono (s : System ι) (hs : s.Weighted) {S T : Finset ι} (hST : S ⊆ T) :
    s.Z T ≤ s.Z S := by
  classical
  unfold Z
  refine Finset.sum_le_sum (fun x _ => ?_)
  have hx := s.weight_nonneg hs x
  by_cases h : s.Avoids T x
  · have hS : s.Avoids S x := h.mono s hST
    simp [h, hS]
  · have hle : (0 : ℝ) ≤ (if s.Avoids S x then 1 else 0) := by
      split_ifs <;> norm_num
    calc s.weight x * (if s.Avoids T x then 1 else 0)
        = 0 := by simp [h]
      _ ≤ s.weight x * (if s.Avoids S x then 1 else 0) := by
            simpa using mul_nonneg hx hle

theorem one_sub_Z_eq (s : System ι) (hs : s.Weighted) (S : Finset ι) :
    1 - s.Z S = ∑ x : Assign s, s.weight x * (if s.Avoids S x then 0 else 1) := by
  classical
  calc
    1 - s.Z S = (∑ x : Assign s, s.weight x) - s.Z S := by rw [s.sum_weight_eq_one hs]
    _ = (∑ x : Assign s, s.weight x) -
          (∑ x : Assign s, s.weight x * (if s.Avoids S x then 1 else 0)) := by rfl
    _ = ∑ x : Assign s,
          (s.weight x - s.weight x * (if s.Avoids S x then 1 else 0)) := by
        rw [Finset.sum_sub_distrib]
    _ = ∑ x : Assign s, s.weight x * (if s.Avoids S x then 0 else 1) := by
        apply Finset.sum_congr rfl
        intro x _
        by_cases h : s.Avoids S x <;> simp [h]

theorem avoid_indicator_le (s : System ι) (S : Finset ι) (x : Assign s) :
    (if s.Avoids S x then (0 : ℝ) else 1) ≤
      ∑ i ∈ S, ∑ j ∈ S,
        (if i < j then (if s.E i j (x i) (x j) then 1 else 0) else 0) := by
  classical
  by_cases h : s.Avoids S x
  · have hzero : ∀ i ∈ S, ∀ j ∈ S,
        (if i < j then (if s.E i j (x i) (x j) then 1 else 0) else 0) = 0 := by
      intro i hi j hj
      by_cases hij : i < j
      · have hE : ¬ s.E i j (x i) (x j) := h i hi j hj hij
        simp [hij, hE]
      · simp [hij]
    rw [ite_eq_left h]
    apply Finset.sum_nonneg
    intro i _
    apply Finset.sum_nonneg
    intro j _
    split_ifs <;> norm_num
  · have hnot : ¬ s.Avoids S x := h
    unfold Avoids at h
    push Not at h
    obtain ⟨i, hi, j, hj, hij, hE⟩ := h
    have hterm : (if i < j then (if s.E i j (x i) (x j) then 1 else 0) else 0) = (1 : ℝ) := by
      simp [hij, hE]
    have hinner : (1 : ℝ) ≤
        ∑ j ∈ S, (if i < j then (if s.E i j (x i) (x j) then 1 else 0) else 0) := by
      have hle := Finset.single_le_sum (f := fun j =>
        (if i < j then (if s.E i j (x i) (x j) then (1 : ℝ) else 0) else 0))
        (fun j _ => by split_ifs <;> norm_num) hj
      simpa [hterm] using hle
    have houter : (1 : ℝ) ≤ ∑ i' ∈ S, ∑ j ∈ S,
        (if i' < j then (if s.E i' j (x i') (x j) then 1 else 0) else 0) := by
      calc (1 : ℝ) ≤ ∑ j ∈ S,
            (if i < j then (if s.E i j (x i) (x j) then 1 else 0) else 0) := hinner
        _ ≤ ∑ i' ∈ S, ∑ j ∈ S,
            (if i' < j then (if s.E i' j (x i') (x j) then 1 else 0) else 0) := by
          refine Finset.single_le_sum (f := fun i' => ∑ j ∈ S,
            (if i' < j then (if s.E i' j (x i') (x j) then (1 : ℝ) else 0) else 0)) ?_ hi
          intro i' _
          exact Finset.sum_nonneg (fun j _ => by split_ifs <;> norm_num)
    rw [ite_eq_right hnot]
    exact houter

theorem union_bound (s : System ι) (hs : s.Weighted) (S : Finset ι) :
    1 - s.Z S ≤ ∑ i ∈ S, ∑ j ∈ S, if i < j then s.pairProb i j else 0 := by
  classical
  rw [s.one_sub_Z_eq hs S]
  calc
    ∑ x : Assign s, s.weight x * (if s.Avoids S x then 0 else 1)
      ≤ ∑ x : Assign s, s.weight x *
          (∑ i ∈ S, ∑ j ∈ S,
            (if i < j then (if s.E i j (x i) (x j) then 1 else 0) else 0)) := by
        refine Finset.sum_le_sum (fun x _ => ?_)
        exact mul_le_mul_of_nonneg_left (s.avoid_indicator_le S x) (s.weight_nonneg hs x)
    _ = ∑ i ∈ S, ∑ j ∈ S, if i < j then s.pairProb i j else 0 := by
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl (fun i hi => ?_)
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl (fun j hj => ?_)
        by_cases hij : i < j
        · simp only [hij, ite_true]
          unfold pairProb
          apply Finset.sum_congr rfl
          intro x _
          by_cases hE : s.E i j (x i) (x j) <;> simp [hE]
        · simp [hij]

/-- Two systems are related by a weighted refinement (in particular, by an
arbitrary atom splitting) when coordinate maps push weights forward and pull
forbidden relations back. -/
structure Refinement (s t : System ι) where
  π : ∀ i, t.V i → s.V i
  weights : ∀ i a, (∑ y : {y : t.V i // π i y = a}, t.μ i y) = s.μ i a
  forbidden : ∀ i j (x : t.V i) (y : t.V j), t.E i j x y ↔ s.E i j (π i x) (π j y)

/-- Assignments of a refined system factor over the coordinate maps. -/
noncomputable def fiberEquiv (r : Refinement s t) (x : Assign s) :
    {y : Assign t // (fun i => r.π i (y i)) = x} ≃
      ((i : ι) → {b : t.V i // r.π i b = x i}) where
  toFun y i := ⟨y.1 i, congrFun y.2 i⟩
  invFun f := ⟨fun i => (f i).1, by funext i; exact (f i).2⟩
  left_inv y := by apply Subtype.ext; funext i; rfl
  right_inv f := by funext i; apply Subtype.ext; rfl

/-- Weighted pushforward of an arbitrary test function along a refinement. -/
theorem sum_weight_comp (s t : System ι) (r : Refinement s t)
    (F : Assign s → ℝ) :
    (∑ y : Assign t, t.weight y * F (fun i => r.π i (y i))) =
      ∑ x : Assign s, s.weight x * F x := by
  classical
  let g : Assign t → Assign s := fun y i => r.π i (y i)
  have hfib := Fintype.sum_fiberwise (g := g)
    (fun y : Assign t => t.weight y * F (g y))
  change (∑ y : Assign t, t.weight y * F (g y)) = _
  rw [← hfib]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  have hweight : (∑ y : {y : Assign t // g y = x}, t.weight y.1) = s.weight x := by
    let e : {y : Assign t // g y = x} ≃
        ((i : ι) → {b : t.V i // r.π i b = x i}) := fiberEquiv r x
    calc
      (∑ y : {y : Assign t // g y = x}, t.weight y.1)
          = ∑ f : (i : ι) → {b : t.V i // r.π i b = x i},
              ∏ i, t.μ i (f i).1 := by
            exact Fintype.sum_equiv e
              (fun y : {y : Assign t // g y = x} => t.weight y.1)
              (fun f : (i : ι) → {b : t.V i // r.π i b = x i} =>
                ∏ i, t.μ i (f i).1)
              (by intro y; rfl)
      _ = ∏ i, ∑ b : {b : t.V i // r.π i b = x i}, t.μ i b.1 := by
            rw [sum_fun_prod (κ := ι)
              (β := fun i => {b : t.V i // r.π i b = x i})
              (f := fun i b => t.μ i b.1)]
      _ = s.weight x := by
            unfold weight
            apply Finset.prod_congr rfl
            intro i _
            exact r.weights i (x i)
  calc
    (∑ y : {y : Assign t // g y = x}, t.weight y.1 * F (g y.1))
        = ∑ y : {y : Assign t // g y = x}, t.weight y.1 * F x := by
          apply Finset.sum_congr rfl
          intro y _
          rw [show g y.1 = x from y.2]
    _ = (∑ y : {y : Assign t // g y = x}, t.weight y.1) * F x := by
          rw [Finset.sum_mul]
    _ = s.weight x * F x := by rw [hweight]

theorem Z_refinement (s t : System ι) (r : Refinement s t) (S : Finset ι) :
    t.Z S = s.Z S := by
  classical
  unfold Z
  have hclose : ∀ y : Assign t,
      (if t.Avoids S y then (1 : ℝ) else 0) =
        (if s.Avoids S (fun i => r.π i (y i)) then 1 else 0) := by
    intro y
    have hav : t.Avoids S y ↔ s.Avoids S (fun i => r.π i (y i)) := by
      constructor
      · intro hy i hi j hj hij hE
        exact hy i hi j hj hij ((r.forbidden i j (y i) (y j)).mpr hE)
      · intro hy i hi j hj hij hE
        exact hy i hi j hj hij ((r.forbidden i j (y i) (y j)).mp hE)
    simp only [hav]
  calc
    (∑ y : Assign t, t.weight y * (if t.Avoids S y then 1 else 0))
        = ∑ y : Assign t,
            t.weight y * (if s.Avoids S (fun i => r.π i (y i)) then 1 else 0) := by
          apply Finset.sum_congr rfl
          intro y _
          rw [hclose y]
    _ = ∑ x : Assign s, s.weight x * (if s.Avoids S x then 1 else 0) := by
          exact sum_weight_comp s t r
            (fun x => if s.Avoids S x then 1 else 0)

/-- Atom splitting: replace every old atom by a finite fiber of new atoms
whose total mass equals the old atom mass, keeping the forbidden relations
only through the map back to the old atom.  Then every avoidance probability
is unchanged. -/
theorem Z_atom_split (s t : System ι) (π : ∀ i, t.V i → s.V i)
    (hweight : ∀ i a, (∑ y : {y : t.V i // π i y = a}, t.μ i y) = s.μ i a)
    (hforbidden : ∀ i j (x : t.V i) (y : t.V j),
      t.E i j x y ↔ s.E i j (π i x) (π j y)) (S : Finset ι) :
    t.Z S = s.Z S :=
  Z_refinement s t ⟨π, hweight, hforbidden⟩ S

theorem pairProb_refinement (s t : System ι) (r : Refinement s t) (i j : ι) :
    t.pairProb i j = s.pairProb i j := by
  classical
  unfold pairProb
  have hclose : ∀ y : Assign t,
      (if t.E i j (y i) (y j) then (1 : ℝ) else 0) =
        (if s.E i j (r.π i (y i)) (r.π j (y j)) then 1 else 0) := by
    intro y
    by_cases h : t.E i j (y i) (y j)
    · have h' : s.E i j (r.π i (y i)) (r.π j (y j)) := (r.forbidden i j (y i) (y j)).mp h
      simp [h, h']
    · have h' : ¬ s.E i j (r.π i (y i)) (r.π j (y j)) :=
        fun hh => h ((r.forbidden i j (y i) (y j)).mpr hh)
      simp [h, h']
  calc
    (∑ y : Assign t, t.weight y * (if t.E i j (y i) (y j) then 1 else 0))
        = ∑ y : Assign t,
            t.weight y * (if s.E i j (r.π i (y i)) (r.π j (y j)) then 1 else 0) := by
          apply Finset.sum_congr rfl
          intro y _
          rw [hclose y]
    _ = ∑ x : Assign s, s.weight x * (if s.E i j (x i) (x j) then 1 else 0) := by
          exact sum_weight_comp s t r
            (fun x => if s.E i j (x i) (x j) then 1 else 0)

theorem budget_iff_of_refinement (s t : System ι) (r : Refinement s t) (c : ℝ) :
    t.Budget c ↔ s.Budget c := by
  constructor
  · intro h i j hij
    rw [← pairProb_refinement s t r i j]
    exact h i j hij
  · intro h i j hij
    rw [pairProb_refinement s t r i j]
    exact h i j hij


/-- Assignments on all parts except `i`. -/
abbrev Rest (s : System ι) (i : ι) := (k : {k : ι // k ≠ i}) → s.V k

/-- A full assignment splits into its `i`-th coordinate and all other
coordinates. -/
noncomputable def assignEquiv (s : System ι) (i : ι) :
    Assign s ≃ s.V i × Rest s i where
  toFun x := (x i, fun k => x k.1)
  invFun p := fun k => if h : k = i then h.symm ▸ p.1 else p.2 ⟨k, h⟩
  left_inv x := by
    funext k
    by_cases h : k = i
    · subst h; simp
    · simp [h]
  right_inv p := by
    rcases p with ⟨a, y⟩
    apply Prod.ext
    · simp
    · funext k
      simp [k.2]

theorem weight_assignEquiv_symm (s : System ι) (i : ι) (a : s.V i) (y : Rest s i) :
    s.weight ((assignEquiv s i).symm (a, y))
      = s.μ i a * ∏ k : {k : ι // k ≠ i}, s.μ k (y k) := by
  classical
  set x := (assignEquiv s i).symm (a, y)
  have hx : x i = a := by simp [x, assignEquiv]
  have hxk : ∀ k : {k : ι // k ≠ i}, x k.1 = y k := by
    intro k
    simp [x, assignEquiv, k.2]
  unfold weight
  calc
    (∏ k : ι, s.μ k (x k))
        = s.μ i (x i) * ∏ k ∈ Finset.univ.erase i, s.μ k (x k) := by
          rw [← Finset.mul_prod_erase Finset.univ (fun k => s.μ k (x k))
            (Finset.mem_univ i)]
    _ = s.μ i a * ∏ k : {k : ι // k ≠ i}, s.μ k (x k.1) := by
          rw [hx]
          congr 1
          exact Finset.prod_subtype (s := Finset.univ.erase i)
            (p := fun k : ι => k ≠ i) (h := by intro k; simp)
            (f := fun k => s.μ k (x k))
    _ = s.μ i a * ∏ k : {k : ι // k ≠ i}, s.μ k (y k) := by
          congr 1
          apply Finset.prod_congr rfl
          intro k _
          rw [hxk k]

/-- Condition part `i` on the value `a`, leaving all other weights and all
forbidden relations unchanged. -/
noncomputable abbrev pin (s : System ι) (i : ι) (a : s.V i) : System ι where
  V := s.V
  fintype := s.fintype
  decEq := s.decEq
  μ := fun k y => if hk : k = i then (if (hk ▸ y) = a then 1 else 0) else s.μ k y
  E := s.E

theorem pin_weighted (s : System ι) (hs : s.Weighted) (i : ι) (a : s.V i) :
    (s.pin i a).Weighted := by
  constructor
  · intro k y
    by_cases hk : k = i
    · subst hk
      dsimp [pin]
      split_ifs <;> simp_all
    · simp [hk, hs.1 k y]
  · intro k
    by_cases hk : k = i
    · subst hk
      simp [pin]
    · simpa [pin, hk] using hs.2 k

theorem weight_pin_assignEquiv_symm (s : System ι) (i : ι) (a b : s.V i) (y : Rest s i) :
    (s.pin i a).weight ((assignEquiv s i).symm (b, y))
      = (if b = a then (1 : ℝ) else 0) * ∏ k : {k : ι // k ≠ i}, s.μ k (y k) := by
  classical
  have hprod : (∏ k : {k : ι // k ≠ i}, (s.pin i a).μ k (y k))
      = ∏ k : {k : ι // k ≠ i}, s.μ k (y k) := by
    apply Finset.prod_congr rfl
    intro k _
    simp [k.2]
  have h := weight_assignEquiv_symm (s.pin i a) i b y
  rw [hprod] at h
  change (s.pin i a).weight ((assignEquiv (s.pin i a) i).symm (b, y)) = _
  rw [h]
  simp


/-- Extend a value at `i` and an assignment on all other coordinates to a
full assignment. -/
noncomputable abbrev extendAssign (s : System ι) (i : ι) (a : s.V i)
    (y : Rest s i) : Assign s :=
  (assignEquiv s i).symm (a, y)

/-- The value of `Z` after conditioning part `i` on the value `a`, written
as a sum over the remaining coordinates. -/
theorem Z_pin_eq_sum (s : System ι) (i : ι) (a : s.V i) (S : Finset ι) :
    (s.pin i a).Z S =
      ∑ y : Rest s i, (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
        (if s.Avoids S (extendAssign s i a y) then 1 else 0) := by
  classical
  let G : Assign s → ℝ := fun x => if s.Avoids S x then 1 else 0
  have hZ : (s.pin i a).Z S = ∑ x : Assign s, (s.pin i a).weight x * G x := by
    unfold Z
    rfl
  rw [hZ]
  calc
    (∑ x : Assign s, (s.pin i a).weight x * G x)
        = ∑ p : s.V i × Rest s i,
            (s.pin i a).weight ((assignEquiv s i).symm p) *
              G ((assignEquiv s i).symm p) := by
          exact Fintype.sum_equiv (assignEquiv s i)
            (fun x => (s.pin i a).weight x * G x)
            (fun p => (s.pin i a).weight ((assignEquiv s i).symm p) *
              G ((assignEquiv s i).symm p))
            (by intro x; simp)
    _ = ∑ b : s.V i, ∑ y : Rest s i,
          (if b = a then (1 : ℝ) else 0) * (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
            G (extendAssign s i b y) := by
          rw [Fintype.sum_prod_type]
          apply Finset.sum_congr rfl
          intro b _
          apply Finset.sum_congr rfl
          intro y _
          rw [weight_pin_assignEquiv_symm s i a b y]
    _ = ∑ y : Rest s i, (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
          G (extendAssign s i a y) := by
          rw [Finset.sum_comm]
          apply Finset.sum_congr rfl
          intro y _
          simp_rw [mul_assoc]
          exact sum_delta_mul a
            (fun b => (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
              G (extendAssign s i b y))

/-- Conditioning identity: averaging the conditioned avoidance probability
over the value at part `i` recovers the unconditional one. -/
theorem Z_condition (s : System ι) (i : ι) (S : Finset ι) :
    s.Z S = ∑ a : s.V i, s.μ i a * (s.pin i a).Z S := by
  classical
  let G : Assign s → ℝ := fun x => if s.Avoids S x then 1 else 0
  have hZ : s.Z S = ∑ p : s.V i × Rest s i,
      s.weight ((assignEquiv s i).symm p) * G ((assignEquiv s i).symm p) := by
    unfold Z
    exact Fintype.sum_equiv (assignEquiv s i)
      (fun x => s.weight x * G x)
      (fun p => s.weight ((assignEquiv s i).symm p) * G ((assignEquiv s i).symm p))
      (by intro x; simp [G])
  rw [hZ, Fintype.sum_prod_type]
  apply Finset.sum_congr rfl
  intro a _
  dsimp [G]
  rw [Z_pin_eq_sum s i a S, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro y _
  rw [weight_assignEquiv_symm s i a y]
  ring


theorem extendAssign_apply_ne (s : System ι) (i : ι) (a : s.V i) (y : Rest s i)
    {k : ι} (hk : k ≠ i) :
    extendAssign s i a y k = y ⟨k, hk⟩ := by
  simp [extendAssign, assignEquiv, hk]

theorem pairProb_pin_of_ne (s : System ι) (hs : s.Weighted)
    (i k l : ι) (a : s.V i) (hk : k ≠ i) (hl : l ≠ i) :
    (s.pin i a).pairProb k l = s.pairProb k l := by
  classical
  let I : Assign s → ℝ := fun x => if s.E k l (x k) (x l) then 1 else 0
  have hpin : (s.pin i a).pairProb k l
      = ∑ x : Assign s, (s.pin i a).weight x * I x := by
    unfold pairProb
    rfl
  have horig : s.pairProb k l = ∑ x : Assign s, s.weight x * I x := by
    unfold pairProb
    rfl
  have hindep : ∀ b : s.V i, ∀ y : Rest s i,
      I (extendAssign s i b y) = I (extendAssign s i a y) := by
    intro b y
    simp only [I]
    rw [extendAssign_apply_ne s i b y hk, extendAssign_apply_ne s i a y hk,
      extendAssign_apply_ne s i b y hl, extendAssign_apply_ne s i a y hl]
  rw [hpin, horig]
  have hleft : (∑ x : Assign s, (s.pin i a).weight x * I x)
      = ∑ y : Rest s i, (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
          I (extendAssign s i a y) := by
    calc
      (∑ x : Assign s, (s.pin i a).weight x * I x)
          = ∑ p : s.V i × Rest s i,
              (s.pin i a).weight ((assignEquiv s i).symm p) *
                I ((assignEquiv s i).symm p) := by
            exact Fintype.sum_equiv (assignEquiv s i)
              (fun x => (s.pin i a).weight x * I x)
              (fun p => (s.pin i a).weight ((assignEquiv s i).symm p) *
                I ((assignEquiv s i).symm p))
              (by intro x; simp)
      _ = ∑ b : s.V i, ∑ y : Rest s i,
            (if b = a then (1 : ℝ) else 0) *
              (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
                I (extendAssign s i b y) := by
            rw [Fintype.sum_prod_type]
            apply Finset.sum_congr rfl
            intro b _
            apply Finset.sum_congr rfl
            intro y _
            rw [weight_pin_assignEquiv_symm s i a b y]
      _ = ∑ y : Rest s i, (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
            I (extendAssign s i a y) := by
            rw [Finset.sum_comm]
            apply Finset.sum_congr rfl
            intro y _
            simp_rw [mul_assoc]
            exact sum_delta_mul a
              (fun b => (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
                I (extendAssign s i b y))
  rw [hleft]
  have hright : (∑ x : Assign s, s.weight x * I x)
      = ∑ y : Rest s i, (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
          I (extendAssign s i a y) := by
    calc
      (∑ x : Assign s, s.weight x * I x)
          = ∑ p : s.V i × Rest s i,
              s.weight ((assignEquiv s i).symm p) *
                I ((assignEquiv s i).symm p) := by
            exact Fintype.sum_equiv (assignEquiv s i)
              (fun x => s.weight x * I x)
              (fun p => s.weight ((assignEquiv s i).symm p) *
                I ((assignEquiv s i).symm p))
              (by intro x; simp)
      _ = ∑ b : s.V i, ∑ y : Rest s i,
            s.μ i b * (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
              I (extendAssign s i b y) := by
            rw [Fintype.sum_prod_type]
            apply Finset.sum_congr rfl
            intro b _
            apply Finset.sum_congr rfl
            intro y _
            rw [weight_assignEquiv_symm s i b y]
      _ = (∑ b : s.V i, s.μ i b) * (∑ y : Rest s i,
            (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
              I (extendAssign s i a y)) := by
            rw [Finset.sum_mul]
            apply Finset.sum_congr rfl
            intro b _
            rw [Finset.mul_sum]
            apply Finset.sum_congr rfl
            intro y _
            rw [hindep b y]
            ring
      _ = ∑ y : Rest s i, (∏ k : {k : ι // k ≠ i}, s.μ k (y k)) *
            I (extendAssign s i a y) := by
            rw [hs.2 i]
            simp
  exact hright.symm

/-- Conditioning on part `i` leaves the budget on every pair of other parts
unchanged. -/
theorem budget_pin_erase (s : System ι) (hs : s.Weighted) (hc : s.Budget c)
    (i : ι) (a : s.V i) (T : Finset ι) :
    (s.pin i a).BudgetOn c (T.erase i) := by
  intro k hk l hl hkl
  have hki : k ≠ i := (Finset.mem_erase.mp hk).1
  have hli : l ≠ i := (Finset.mem_erase.mp hl).1
  rw [pairProb_pin_of_ne s hs i k l a hki hli]
  exact hc k l hkl


end System

end

end IndependentTransversal
