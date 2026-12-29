module

public import ScalFormal.Defs

open scoped BigOperators

namespace SquarefreeBoxCover

@[expose] public section

variable {n : ℕ}

/-- Integer-coordinate version of a point of the free box. -/
abbrev Cube (q : Fin n → ℕ) := {x : Fin n → ℕ // ∀ i, x i < q i}

/-- The `i`-th `Fin (q i)` value of a cube point. -/
def Cube.get (x : Cube q) (i : Fin n) : Fin (q i) := ⟨x.1 i, x.2 i⟩

theorem Cube.get_eq_iff (x : Cube q) (i : Fin n) (y : Fin (q i)) :
    Cube.get x i = y ↔ x.1 i = y.val := by
  constructor
  · intro h
    exact congrArg Fin.val h
  · intro h
    exact Fin.ext h

/-- A cube point is equivalent to a `Point q`. -/
def pointEquiv (q : Fin n → ℕ) : Point q ≃ Cube q where
  toFun x := ⟨fun i => (x i).val, fun i => (x i).isLt⟩
  invFun x := fun i => ⟨x.1 i, x.2 i⟩
  left_inv x := by
    funext i
    apply Fin.ext
    rfl
  right_inv x := by
    apply Subtype.ext
    funext i
    rfl

/-- The inherited finite type structure on `Cube q`. -/
instance cubeFintype (q : Fin n → ℕ) : Fintype (Cube q) :=
  Fintype.ofEquiv (Point q) (pointEquiv q)

/-- Replace coordinate `i` by the value `y`. -/
def Cube.set (x : Cube q) (i : Fin n) (y : Fin (q i)) : Cube q :=
  ⟨Function.update x.1 i y.val, by
    intro k
    by_cases h : k = i
    · subst h
      simpa using y.isLt
    · simpa [Function.update, h] using x.2 k⟩

@[simp]
theorem Cube.get_set_self (x : Cube q) (i : Fin n) (y : Fin (q i)) :
    Cube.get (Cube.set x i y) i = y := by
  apply Fin.ext
  simp [Cube.get, Cube.set, Function.update]

@[simp]
theorem Cube.get_set_of_ne (x : Cube q) (i : Fin n) (y : Fin (q i)) (k : Fin n)
    (h : k ≠ i) :
    Cube.get (Cube.set x i y) k = Cube.get x k := by
  apply Fin.ext
  simp [Cube.get, Cube.set, Function.update, h]

@[simp]
theorem Cube.set_get (x : Cube q) (i : Fin n) :
    Cube.set x i (Cube.get x i) = x := by
  apply Subtype.ext
  funext k
  by_cases h : k = i
  · subst h
    simp [Cube.set, Cube.get, Function.update]
  · simp [Cube.set, Cube.get, Function.update, h]

@[simp]
theorem Cube.set_set (x : Cube q) (i : Fin n) (y z : Fin (q i)) :
    Cube.set (Cube.set x i y) i z = Cube.set x i z := by
  apply Subtype.ext
  funext k
  by_cases h : k = i
  · subst h
    simp [Cube.set, Function.update]
  · simp [Cube.set, Function.update, h]

theorem Cube.set_comm (x : Cube q) (i j : Fin n) (y : Fin (q i)) (z : Fin (q j))
    (h : i ≠ j) :
    Cube.set (Cube.set x i y) j z = Cube.set (Cube.set x j z) i y := by
  apply Subtype.ext
  funext k
  by_cases hki : k = i
  · subst k
    simp [Cube.set, Function.update, h]
  · by_cases hkj : k = j
    · subst k
      simp [Cube.set, Function.update, h, hki]
    · simp [Cube.set, Function.update, hki, hkj]

/-- Box membership on the integer cube. -/
def Box.ContainsCube {q : Fin n → ℕ} (b : Box q) (x : Cube q) : Prop :=
  ∀ i (hi : i ∈ b.dir), x.1 i = (b.val i hi).val

noncomputable instance decidableContainsCube {q : Fin n → ℕ} (b : Box q) (x : Cube q) :
    Decidable (b.ContainsCube x) := Classical.dec _

theorem Box.containsCube_iff {q : Fin n → ℕ} (b : Box q) (x : Cube q) :
    b.Contains ((pointEquiv q).symm x) ↔ b.ContainsCube x := by
  constructor
  · intro h i hi
    exact congrArg Fin.val (h i hi)
  · intro h i hi
    apply Fin.ext
    exact h i hi

/-- A box is assigned to stage `j` when `j` is its largest direction coordinate. -/
def IsStage {q : Fin n → ℕ} (j : Fin n) (b : Box q) : Prop :=
  j ∈ b.dir ∧ ∀ i ∈ b.dir, i ≤ j

/-- The stage-`j` boxes of `F`, with their list multiplicities. -/
noncomputable def stageBoxes {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) : List (Box q) := by
  classical
  exact F.filter (fun b => decide (IsStage j b))

/-- Number of values of coordinate `j` covered above `x` by stage-`j` boxes. -/
noncomputable def fiberSet {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) :
    Finset (Fin (q j)) := by
  classical
  exact Finset.univ.filter (fun y : Fin (q j) =>
    ∃ b ∈ F, IsStage j b ∧ b.ContainsCube (Cube.set x j y))

/-- The covered proportion of the `j`-th fibre above `x`. -/
noncomputable def alpha {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) : ℝ :=
  ((fiberSet F j x).card : ℝ) / (q j : ℝ)

@[simp]
theorem fiberSet_set {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) (y : Fin (q j)) :
    fiberSet F j (Cube.set x j y) = fiberSet F j x := by
  unfold fiberSet
  congr 1
  funext z
  simp [Cube.set_set]

@[simp]
theorem alpha_set {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) (y : Fin (q j)) :
    alpha F j (Cube.set x j y) = alpha F j x := by
  simp [alpha]

theorem card_cube (q : Fin n → ℕ) : Fintype.card (Cube q) = ∏ i : Fin n, q i := by
  rw [← Fintype.card_congr (pointEquiv q)]
  simp [Point]

theorem sum_uniform (q : Fin n → ℕ) (hq : ∀ i, 2 ≤ q i) :
    ∑ x : Cube q, (1 / (∏ i : Fin n, (q i : ℝ))) = 1 := by
  have hprod : (∏ i : Fin n, (q i : ℝ)) ≠ 0 := by
    rw [Finset.prod_ne_zero_iff]
    intro i _
    have hi := hq i
    have hpos : (0 : ℝ) < (q i : ℝ) := by exact_mod_cast (Nat.lt_of_lt_of_le (by decide : 0 < 2) hi)
    exact ne_of_gt hpos
  rw [Finset.sum_const, Finset.card_univ, card_cube]
  simp [hprod]

theorem alpha_nonneg {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) :
    0 ≤ alpha F j x := by
  unfold alpha
  positivity

theorem alpha_le_one {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) (hq : 0 < q j) :
    alpha F j x ≤ 1 := by
  unfold alpha
  have hcard : (fiberSet F j x).card ≤ q j := by
    simpa using Finset.card_le_univ (fiberSet F j x)
  have hq' : (0 : ℝ) < (q j : ℝ) := by exact_mod_cast hq
  rw [div_le_one hq']
  exact_mod_cast hcard


/-- `delta` is nonnegative when `c ≥ 1`. -/
theorem delta_nonneg {c : Fin n → ℝ} (j : Fin n) (hc : 1 ≤ c j) : 0 ≤ delta c j := by
  unfold delta
  have hcpos : (0 : ℝ) < c j := lt_of_lt_of_le zero_lt_one hc
  have hone : 1 / c j ≤ 1 := by
    rw [div_le_one hcpos]
    exact hc
  linarith

/-- `delta < 1` when `c > 0`. -/
theorem delta_lt_one {c : Fin n → ℝ} (j : Fin n) (hc : 0 < c j) : delta c j < 1 := by
  unfold delta
  have hpos : 0 < 1 / c j := one_div_pos.mpr hc
  linarith

theorem one_sub_delta {c : Fin n → ℝ} (j : Fin n) (hc : 0 < c j) :
    1 - delta c j = 1 / c j := by
  unfold delta
  ring

theorem inv_one_sub_delta {c : Fin n → ℝ} (j : Fin n) (hc : 0 < c j) :
    1 / (1 - delta c j) = c j := by
  rw [one_sub_delta j hc]
  field_simp [ne_of_gt hc]

/-- The distortion multiplier at coordinate `j`, for a point `x`. -/
noncomputable def stepWeight {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ)
    (j : Fin n) (x : Cube q) : ℝ := by
  classical
  exact if hα : alpha F j x ≤ delta c j then
    (if hmem : Cube.get x j ∈ fiberSet F j x then 0
     else 1 / (1 - alpha F j x))
  else
    (if hmem : Cube.get x j ∈ fiberSet F j x then
      (alpha F j x - delta c j) / (alpha F j x * (1 - delta c j))
     else 1 / (1 - delta c j))

/-- Distortion multiplier when the `j`-th coordinate is replaced by `y`. -/
theorem stepWeight_set {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ)
    (j : Fin n) (x : Cube q) (y : Fin (q j)) :
    stepWeight F c j (Cube.set x j y) =
      if alpha F j x ≤ delta c j then
        (if y ∈ fiberSet F j x then 0 else 1 / (1 - alpha F j x))
      else
        (if y ∈ fiberSet F j x then
          (alpha F j x - delta c j) / (alpha F j x * (1 - delta c j))
         else 1 / (1 - delta c j)) := by
  unfold stepWeight
  simp [Cube.get_set_self, fiberSet_set, alpha_set]

theorem sum_ite_mem_fintype {α : Type*} [Fintype α] [DecidableEq α]
    (U : Finset α) (a b : ℝ) :
    ∑ x : α, (if x ∈ U then a else b) =
      (Fintype.card α : ℝ) * b + (U.card : ℝ) * (a - b) := by
  classical
  have hpoint : ∀ x : α, (if x ∈ U then a else b) = b + (if x ∈ U then a - b else 0) := by
    intro x
    by_cases hx : x ∈ U <;> simp [hx]
  rw [Finset.sum_congr rfl (fun x _ => hpoint x)]
  rw [Finset.sum_add_distrib]
  have h1 : ∑ x : α, b = (Fintype.card α : ℝ) * b := by
    simp [Finset.sum_const, nsmul_eq_mul]
  have h2 : ∑ x : α, (if x ∈ U then a - b else 0) = (U.card : ℝ) * (a - b) := by
    rw [Finset.sum_ite_mem_eq U (fun _ => a - b)]
    simp [Finset.sum_const, nsmul_eq_mul]
    ring
  rw [h1, h2]


/-- A cube point with coordinate `j` forgotten. -/
abbrev Rest (q : Fin n → ℕ) (j : Fin n) :=
  (i : {i : Fin n // i ≠ j}) → Fin (q i.1)

/-- Split a cube point into its `j`-th coordinate and the rest. -/
def restEquiv (q : Fin n → ℕ) (j : Fin n) : Cube q ≃ Rest q j × Fin (q j) where
  toFun x := (fun i => Cube.get x i.1, Cube.get x j)
  invFun p :=
    ⟨fun k => if h : k = j then (h ▸ p.2).val else (p.1 ⟨k, h⟩).val,
     fun k => by
       by_cases h : k = j
       · subst h
         simpa using p.2.isLt
       · simpa [h] using (p.1 ⟨k, h⟩).isLt⟩
  left_inv x := by
    apply Subtype.ext
    funext k
    by_cases h : k = j
    · subst h
      simp [Cube.get]
    · simp [Cube.get, h]
  right_inv p := by
    apply Prod.ext
    · funext i
      have hi : i.1 ≠ j := i.2
      simp [Cube.get, hi]
    · apply Fin.ext
      simp [Cube.get]

@[simp]
theorem restEquiv_symm_get (q : Fin n → ℕ) (j : Fin n) (r : Rest q j)
    (y : Fin (q j)) :
    Cube.get ((restEquiv q j).symm (r, y)) j = y := by
  apply Fin.ext
  simp [Cube.get, restEquiv]

theorem sum_cube_eq_sum_rest (q : Fin n → ℕ) (j : Fin n) (μ : Cube q → ℝ) :
    ∑ x : Cube q, μ x =
      ∑ r : Rest q j, ∑ y : Fin (q j), μ ((restEquiv q j).symm (r, y)) := by
  calc
    ∑ x : Cube q, μ x =
        ∑ p : Rest q j × Fin (q j), μ ((restEquiv q j).symm p) := by
      refine Fintype.sum_equiv (restEquiv q j) (fun x => μ x)
        (fun p => μ ((restEquiv q j).symm p)) ?_
      intro x
      simp
    _ = ∑ r : Rest q j, ∑ y : Fin (q j), μ ((restEquiv q j).symm (r, y)) := by
      rw [Fintype.sum_prod_type]


@[simp]
theorem Cube.val_set_of_ne (x : Cube q) (i : Fin n) (y : Fin (q i)) (k : Fin n)
    (h : k ≠ i) : (Cube.set x i y).1 k = x.1 k := by
  simp [Cube.set, Function.update, h]

/-- Stage-`j` boxes ignore coordinates strictly after `j`. -/
theorem Box.containsCube_set_gt {q : Fin n → ℕ} {b : Box q} {i j : Fin n}
    (hij : j < i) (hstage : IsStage j b) (x : Cube q) (y : Fin (q i)) :
    b.ContainsCube (Cube.set x i y) ↔ b.ContainsCube x := by
  constructor <;> intro h k hk
  · have hk_le : k ≤ j := hstage.2 k hk
    have hkne : k ≠ i := ne_of_lt (lt_of_le_of_lt hk_le hij)
    simpa [Cube.val_set_of_ne, hkne] using h k hk
  · have hk_le : k ≤ j := hstage.2 k hk
    have hkne : k ≠ i := ne_of_lt (lt_of_le_of_lt hk_le hij)
    simpa [Cube.val_set_of_ne, hkne] using h k hk

theorem fiberSet_set_of_gt {q : Fin n → ℕ} (F : List (Box q)) {i j : Fin n}
    (hij : j < i) (x : Cube q) (y : Fin (q i)) :
    fiberSet F j (Cube.set x i y) = fiberSet F j x := by
  unfold fiberSet
  apply Finset.ext
  intro z
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨b, hbF, hbs, hcont⟩
    refine ⟨b, hbF, hbs, ?_⟩
    have hcomm : Cube.set (Cube.set x i y) j z = Cube.set (Cube.set x j z) i y :=
      Cube.set_comm x i j y z (ne_of_gt hij)
    rw [hcomm] at hcont
    exact (Box.containsCube_set_gt hij hbs (Cube.set x j z) y).mp hcont
  · rintro ⟨b, hbF, hbs, hcont⟩
    refine ⟨b, hbF, hbs, ?_⟩
    have hcomm : Cube.set (Cube.set x i y) j z = Cube.set (Cube.set x j z) i y :=
      Cube.set_comm x i j y z (ne_of_gt hij)
    rw [hcomm]
    exact (Box.containsCube_set_gt hij hbs (Cube.set x j z) y).mpr hcont

theorem alpha_set_of_gt {q : Fin n → ℕ} (F : List (Box q)) {i j : Fin n}
    (hij : j < i) (x : Cube q) (y : Fin (q i)) :
    alpha F j (Cube.set x i y) = alpha F j x := by
  unfold alpha
  rw [fiberSet_set_of_gt F hij x y]

theorem stepWeight_set_of_gt {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ)
    {i j : Fin n} (hij : j < i) (x : Cube q) (y : Fin (q i)) :
    stepWeight F c j (Cube.set x i y) = stepWeight F c j x := by
  unfold stepWeight
  have hmem : Cube.get (Cube.set x i y) j ∈ fiberSet F j (Cube.set x i y) ↔
      Cube.get x j ∈ fiberSet F j x := by
    rw [fiberSet_set_of_gt F hij x y, Cube.get_set_of_ne x i y j (ne_of_lt hij)]
  simp [alpha_set_of_gt F hij x y, hmem]


/-- The distortion multiplier is nonnegative. -/
theorem stepWeight_nonneg {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (j : Fin n) (x : Cube q) :
    0 ≤ stepWeight F c j x := by
  classical
  unfold stepWeight
  split_ifs with hα hmem
  · norm_num
  · have hqj : 0 < q j := by have := hq j; omega
    have hα1 : alpha F j x ≤ 1 := alpha_le_one F j x hqj
    have hδ1 : delta c j < 1 := delta_lt_one j (lt_of_lt_of_le zero_lt_one (hc j).1)
    have hden : 0 < 1 - alpha F j x := by linarith
    positivity
  · have hαpos : 0 < alpha F j x := by
      have hδ0 : 0 ≤ delta c j := delta_nonneg j (hc j).1
      have hδlt : delta c j < alpha F j x := lt_of_not_ge hα
      linarith
    have hδ1 : delta c j < 1 := delta_lt_one j (lt_of_lt_of_le zero_lt_one (hc j).1)
    have hden1 : 0 < 1 - delta c j := by linarith
    have hnum : 0 ≤ alpha F j x - delta c j := by
      have hδlt : delta c j < alpha F j x := lt_of_not_ge hα
      linarith
    positivity
  · have hδ1 : delta c j < 1 := delta_lt_one j (lt_of_lt_of_le zero_lt_one (hc j).1)
    positivity

/-- The distortion multiplier is at most `c j`. -/
theorem stepWeight_le_c {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (j : Fin n) (x : Cube q) :
    stepWeight F c j x ≤ c j := by
  classical
  have hcpos : 0 < c j := lt_of_lt_of_le zero_lt_one (hc j).1
  have hδ0 : 0 ≤ delta c j := delta_nonneg j (hc j).1
  have hδ1 : delta c j < 1 := delta_lt_one j hcpos
  have hden1 : 0 < 1 - delta c j := by linarith
  have hc_eq : c j = 1 / (1 - delta c j) := by
    rw [inv_one_sub_delta j hcpos]
  unfold stepWeight
  split_ifs with hα hmem
  · -- alpha ≤ delta, inside the covered fibre: multiplier 0
    linarith
  · -- alpha ≤ delta, outside: 1/(1-alpha) ≤ 1/(1-delta) = c
    have hle : 1 - delta c j ≤ 1 - alpha F j x := by linarith
    calc
      1 / (1 - alpha F j x) ≤ 1 / (1 - delta c j) :=
        one_div_le_one_div_of_le hden1 hle
      _ = c j := by rw [hc_eq]
  · -- alpha > delta, inside: (alpha-delta)/(alpha(1-delta)) ≤ 1/(1-delta) = c
    have hαpos : 0 < alpha F j x := by
      have hδlt : delta c j < alpha F j x := lt_of_not_ge hα
      linarith
    have hle : (alpha F j x - delta c j) / alpha F j x ≤ 1 := by
      rw [div_le_one hαpos]
      linarith
    have hnonneg : 0 ≤ (alpha F j x - delta c j) / alpha F j x := by
      apply div_nonneg
      · have hδlt : delta c j < alpha F j x := lt_of_not_ge hα
        linarith
      · exact le_of_lt hαpos
    calc
      (alpha F j x - delta c j) / (alpha F j x * (1 - delta c j))
          = ((alpha F j x - delta c j) / alpha F j x) * (1 / (1 - delta c j)) := by
            field_simp [ne_of_gt hαpos, ne_of_gt hden1]
      _ ≤ 1 * (1 / (1 - delta c j)) := by gcongr
      _ = c j := by rw [hc_eq]; ring
  · -- alpha > delta, outside: equals 1/(1-delta) = c
    rw [hc_eq]

/-- The sum of the multipliers over a fibre is the fibre size. -/
theorem sum_stepWeight {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (j : Fin n) (x : Cube q) :
    ∑ y : Fin (q j), stepWeight F c j (Cube.set x j y) = (q j : ℝ) := by
  classical
  have hqj : 0 < q j := by have := hq j; omega
  have hqR : (q j : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hqj)
  have hδ0 : 0 ≤ delta c j := delta_nonneg j (hc j).1
  have hδ1 : delta c j < 1 := delta_lt_one j (lt_of_lt_of_le zero_lt_one (hc j).1)
  have hα1 : alpha F j x ≤ 1 := alpha_le_one F j x hqj
  have hcard : ((fiberSet F j x).card : ℝ) = alpha F j x * (q j : ℝ) := by
    unfold alpha
    field_simp [hqR]
  have hsum : (∑ y : Fin (q j), stepWeight F c j (Cube.set x j y)) =
      ∑ y : Fin (q j),
        (if alpha F j x ≤ delta c j then
          (if y ∈ fiberSet F j x then 0 else 1 / (1 - alpha F j x))
         else
          (if y ∈ fiberSet F j x then
            (alpha F j x - delta c j) / (alpha F j x * (1 - delta c j))
           else 1 / (1 - delta c j))) := by
    apply Finset.sum_congr rfl
    intro y _
    exact stepWeight_set F c j x y
  rw [hsum]
  -- Split on the two regimes.
  by_cases hα : alpha F j x ≤ delta c j
  · simp only [if_pos hα]
    have hne : (1 : ℝ) - alpha F j x ≠ 0 := by linarith
    rw [sum_ite_mem_fintype (fiberSet F j x) (0 : ℝ) (1 / (1 - alpha F j x))]
    simp only [Fintype.card_fin]
    rw [hcard]
    field_simp [hqR, hne]
    ring
  · have hα' : ¬ alpha F j x ≤ delta c j := hα
    simp only [if_neg hα']
    set U := fiberSet F j x
    set α := alpha F j x
    set δ := delta c j
    have hcard' : (U.card : ℝ) = α * (q j : ℝ) := hcard
    have hαpos : 0 < α := by
      have hδlt : δ < α := lt_of_not_ge hα'
      linarith
    have h1δ : (1 : ℝ) - δ ≠ 0 := by linarith
    have hαne : α ≠ 0 := ne_of_gt hαpos
    rw [sum_ite_mem_fintype U ((α - δ) / (α * (1 - δ))) (1 / (1 - δ))]
    simp only [Fintype.card_fin]
    rw [hcard']
    field_simp [hqR, hαne, h1δ]
    ring

/-- Uniform product measure on the cube. -/
noncomputable def uniformMass (q : Fin n → ℕ) : Cube q → ℝ :=
  fun _ => 1 / (∏ i : Fin n, (q i : ℝ))

/-- The distortion measures, indexed by the number of processed coordinates. -/
noncomputable def dist {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ) :
    ℕ → Cube q → ℝ
  | 0 => uniformMass q
  | k + 1 => fun x =>
      if hk : k < n then
        dist F c k x * stepWeight F c ⟨k, hk⟩ x
      else dist F c k x

@[simp]
theorem dist_zero {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ) (x : Cube q) :
    dist F c 0 x = uniformMass q x := rfl

theorem dist_succ {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ)
    {k : ℕ} (hk : k < n) (x : Cube q) :
    dist F c (k + 1) x = dist F c k x * stepWeight F c ⟨k, hk⟩ x := by
  simp [dist, hk]

theorem prod_q_pos {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i) :
    0 < ∏ i : Fin n, (q i : ℝ) := by
  exact Finset.prod_pos (fun i _ => by
    have hi := hq i
    exact_mod_cast (Nat.lt_of_lt_of_le (by decide : 0 < 2) hi))

theorem dist_nonneg {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) :
    ∀ (k : ℕ), k ≤ n → ∀ x : Cube q, 0 ≤ dist F c k x := by
  intro k
  induction k with
  | zero =>
      intro hk x
      simp only [dist_zero, uniformMass]
      exact le_of_lt (one_div_pos.mpr (prod_q_pos hq))
  | succ k ih =>
      intro hk x
      have hk_lt : k < n := Nat.lt_of_succ_le hk
      rw [dist_succ F c hk_lt x]
      exact mul_nonneg (ih (Nat.le_of_succ_le hk) x)
        (stepWeight_nonneg hq F c hc ⟨k, hk_lt⟩ x)

theorem dist_invariant {q : Fin n → ℕ} (F : List (Box q)) (c : Fin n → ℝ) :
    ∀ (k : ℕ) (hk : k ≤ n) {i : Fin n}, k ≤ i.val →
      ∀ (x : Cube q) (y : Fin (q i)),
        dist F c k (Cube.set x i y) = dist F c k x := by
  intro k
  induction k with
  | zero =>
      intro hk i hi x y
      rfl
  | succ k ih =>
      intro hk i hi x y
      have hk_lt : k < n := Nat.lt_of_succ_le hk
      have hki : k < i.val := Nat.lt_of_succ_le hi
      have hlt : (⟨k, hk_lt⟩ : Fin n) < i := hki
      rw [dist_succ F c hk_lt, dist_succ F c hk_lt]
      rw [ih (Nat.le_of_succ_le hk) (Nat.le_of_lt hki) x y,
        stepWeight_set_of_gt F c hlt x y]



theorem restEquiv_symm_set (q : Fin n → ℕ) (j : Fin n) (r : Rest q j)
    (y0 y : Fin (q j)) :
    Cube.set ((restEquiv q j).symm (r, y0)) j y = (restEquiv q j).symm (r, y) := by
  apply Subtype.ext
  funext k
  by_cases hk : k = j
  · subst hk
    simp [Cube.set, restEquiv, Function.update]
  · simp [Cube.set, restEquiv, Function.update, hk]

/-- A weighted sum over a fibre whose point masses are invariant in that fibre. -/
theorem sum_mul_of_invariant {q : Fin n → ℕ} (μ w : Cube q → ℝ) (j : Fin n)
    (hqj : 0 < q j)
    (hμinv : ∀ (x : Cube q) (y : Fin (q j)),
      μ (Cube.set x j y) = μ x)
    (hwsum : ∀ x : Cube q,
      ∑ y : Fin (q j), w (Cube.set x j y) = (q j : ℝ)) :
    ∑ x : Cube q, μ x * w x = ∑ x : Cube q, μ x := by
  classical
  let y0 : Fin (q j) := ⟨0, hqj⟩
  have hset : ∀ (r : Rest q j) (y : Fin (q j)),
      Cube.set ((restEquiv q j).symm (r, y0)) j y = (restEquiv q j).symm (r, y) := by
    intro r y
    exact restEquiv_symm_set q j r y0 y
  have hμeq : ∀ (r : Rest q j) (y : Fin (q j)),
      μ ((restEquiv q j).symm (r, y)) = μ ((restEquiv q j).symm (r, y0)) := by
    intro r y
    rw [← hset r y]
    exact hμinv _ _
  have hbase : ∀ (r : Rest q j),
      μ ((restEquiv q j).symm (r, y0)) * (q j : ℝ) =
        ∑ y : Fin (q j), μ ((restEquiv q j).symm (r, y)) := by
    intro r
    have hconst : (q j : ℝ) * μ ((restEquiv q j).symm (r, y0)) =
        ∑ y : Fin (q j), μ ((restEquiv q j).symm (r, y0)) := by
      simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    calc
      μ ((restEquiv q j).symm (r, y0)) * (q j : ℝ)
          = (q j : ℝ) * μ ((restEquiv q j).symm (r, y0)) := by ring
      _ = ∑ y : Fin (q j), μ ((restEquiv q j).symm (r, y0)) := hconst
      _ = ∑ y : Fin (q j), μ ((restEquiv q j).symm (r, y)) := by
            apply Finset.sum_congr rfl
            intro y _
            exact (hμeq r y).symm
  calc
    ∑ x : Cube q, μ x * w x
        = ∑ r : Rest q j, ∑ y : Fin (q j),
            μ ((restEquiv q j).symm (r, y)) * w ((restEquiv q j).symm (r, y)) := by
          rw [sum_cube_eq_sum_rest q j (fun x => μ x * w x)]
    _ = ∑ r : Rest q j, ∑ y : Fin (q j),
            μ ((restEquiv q j).symm (r, y0)) * w ((restEquiv q j).symm (r, y)) := by
          apply Finset.sum_congr rfl
          intro r _
          apply Finset.sum_congr rfl
          intro y _
          rw [hμeq r y]
    _ = ∑ r : Rest q j,
            μ ((restEquiv q j).symm (r, y0)) * (∑ y : Fin (q j), w ((restEquiv q j).symm (r, y))) := by
          apply Finset.sum_congr rfl
          intro r _
          rw [Finset.mul_sum]
    _ = ∑ r : Rest q j, μ ((restEquiv q j).symm (r, y0)) * (q j : ℝ) := by
          apply Finset.sum_congr rfl
          intro r _
          congr 1
          have hx := hwsum ((restEquiv q j).symm (r, y0))
          rw [← hx]
          apply Finset.sum_congr rfl
          intro y _
          rw [hset r y]
    _ = ∑ r : Rest q j, ∑ y : Fin (q j), μ ((restEquiv q j).symm (r, y)) := by
          apply Finset.sum_congr rfl
          intro r _
          exact hbase r
    _ = ∑ x : Cube q, μ x := by
          exact (sum_cube_eq_sum_rest q j μ).symm

theorem dist_sum_one {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) :
    ∀ (k : ℕ), k ≤ n → ∑ x : Cube q, dist F c k x = 1 := by
  intro k
  induction k with
  | zero =>
      intro hk
      exact sum_uniform q hq
  | succ k ih =>
      intro hk
      have hk_lt : k < n := Nat.lt_of_succ_le hk
      have hsum : ∑ x : Cube q, dist F c (k + 1) x =
          ∑ x : Cube q, dist F c k x * stepWeight F c ⟨k, hk_lt⟩ x := by
        apply Finset.sum_congr rfl
        intro x _
        rw [dist_succ F c hk_lt x]
      rw [hsum]
      have hmarg := sum_mul_of_invariant (dist F c k) (stepWeight F c ⟨k, hk_lt⟩)
        ⟨k, hk_lt⟩ (by have := hq ⟨k, hk_lt⟩; omega)
        (by
          intro x y
          exact dist_invariant F c k (Nat.le_of_succ_le hk) (by simp) x y)
        (by
          intro x
          exact sum_stepWeight hq F c hc ⟨k, hk_lt⟩ x)
      rw [hmarg]
      exact ih (Nat.le_of_succ_le hk)


/-- A function is independent of coordinate `i`. -/
def IndepAt {q : Fin n → ℕ} (i : Fin n) (f : Cube q → ℝ) : Prop :=
  ∀ (x : Cube q) (y : Fin (q i)), f (Cube.set x i y) = f x

/-- A function depends only on coordinates strictly before `k`. -/
def DependsBelow {q : Fin n → ℕ} (k : ℕ) (f : Cube q → ℝ) : Prop :=
  ∀ (i : Fin n), k ≤ i.val → IndepAt i f

theorem one_step_preserve {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) {r : ℕ} (hr : r < n)
    (f : Cube q → ℝ) (hf : IndepAt (⟨r, hr⟩ : Fin n) f) :
    ∑ x : Cube q, dist F c (r + 1) x * f x =
      ∑ x : Cube q, dist F c r x * f x := by
  classical
  have hdist : ∀ x, dist F c (r + 1) x =
      dist F c r x * stepWeight F c ⟨r, hr⟩ x := fun x => dist_succ F c hr x
  calc
    ∑ x : Cube q, dist F c (r + 1) x * f x
        = ∑ x : Cube q, (dist F c r x * f x) * stepWeight F c ⟨r, hr⟩ x := by
          apply Finset.sum_congr rfl
          intro x _
          rw [hdist x]
          ring
    _ = ∑ x : Cube q, dist F c r x * f x := by
          apply sum_mul_of_invariant (fun x => dist F c r x * f x)
            (stepWeight F c ⟨r, hr⟩) ⟨r, hr⟩
            (by have := hq ⟨r, hr⟩; omega)
          · intro x y
            rw [dist_invariant F c r (Nat.le_of_lt hr) (by simp) x y, hf x y]
          · intro x
            exact sum_stepWeight hq F c hc ⟨r, hr⟩ x

theorem dist_marginal {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (k j : ℕ) (hk : k ≤ j) (hj : j ≤ n)
    (f : Cube q → ℝ) (hf : DependsBelow k f) :
    ∑ x : Cube q, dist F c j x * f x =
      ∑ x : Cube q, dist F c k x * f x := by
  induction j with
  | zero =>
      have hk0 : k = 0 := by omega
      subst hk0
      rfl
  | succ j ih =>
      by_cases hkj : k = j + 1
      · subst hkj
        rfl
      · have hk_le : k ≤ j := by omega
        have hj_le : j ≤ n := Nat.le_of_succ_le hj
        have hj_lt : j < n := Nat.lt_of_succ_le hj
        have hstep : ∑ x : Cube q, dist F c (j + 1) x * f x =
            ∑ x : Cube q, dist F c j x * f x :=
          one_step_preserve hq F c hc hj_lt f (hf ⟨j, hj_lt⟩ (by omega))
        rw [hstep]
        exact ih hk_le hj_le


theorem dist_succ_le_c {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) {r : ℕ} (hr : r < n) (x : Cube q) :
    dist F c (r + 1) x ≤ c ⟨r, hr⟩ * dist F c r x := by
  rw [dist_succ F c hr x]
  have h := mul_le_mul_of_nonneg_left (stepWeight_le_c F c hc ⟨r, hr⟩ x)
    (dist_nonneg hq F c hc r (Nat.le_of_lt hr) x)
  simpa [mul_comm] using h

theorem sum_indicator_coord {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (μ : Cube q → ℝ) (k : Fin n)
    (hμinv : ∀ (x : Cube q) (y : Fin (q k)), μ (Cube.set x k y) = μ x)
    (y : Fin (q k)) :
    ∑ x : Cube q, μ x * (if Cube.get x k = y then (1 : ℝ) else 0) =
      (1 / (q k : ℝ)) * ∑ x : Cube q, μ x := by
  classical
  have hqk : 0 < q k := by have := hq k; omega
  let w : Cube q → ℝ :=
    fun x => (q k : ℝ) * (if Cube.get x k = y then (1 : ℝ) else 0)
  have hwsum : ∀ x : Cube q, ∑ z : Fin (q k), w (Cube.set x k z) = (q k : ℝ) := by
    intro x
    have hz : ∀ z : Fin (q k), w (Cube.set x k z) =
        (q k : ℝ) * (if z = y then (1 : ℝ) else 0) := by
      intro z
      simp [w, Cube.get_set_self]
    simp only [hz]
    rw [← Finset.mul_sum]
    have hone : ∑ z : Fin (q k), (if z = y then (1 : ℝ) else 0) = 1 := by
      simp
    rw [hone]
    ring
  have hm := sum_mul_of_invariant μ w k hqk hμinv hwsum
  have hleft : ∑ x : Cube q, μ x * w x =
      (q k : ℝ) * ∑ x : Cube q, μ x * (if Cube.get x k = y then (1 : ℝ) else 0) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro x _
    simp only [w]
    ring
  have hqne : (q k : ℝ) ≠ 0 := by exact_mod_cast ne_of_gt hqk
  calc
    ∑ x : Cube q, μ x * (if Cube.get x k = y then (1 : ℝ) else 0)
        = (1 / (q k : ℝ)) *
            ((q k : ℝ) * ∑ x : Cube q, μ x * (if Cube.get x k = y then (1 : ℝ) else 0)) := by
          field_simp [hqne]
    _ = (1 / (q k : ℝ)) * ∑ x : Cube q, μ x := by
          rw [← hleft, hm]

theorem dependsBelow_mono {q : Fin n → ℕ} {k k' : ℕ} (hkk : k ≤ k')
    {f : Cube q → ℝ} (hf : DependsBelow k f) : DependsBelow k' f := by
  intro i hi
  exact hf i (le_trans hkk hi)

theorem dependsBelow_indicator {q : Fin n → ℕ} {k : Fin n}
    {f : Cube q → ℝ} (hf : DependsBelow k.val f) (y : Fin (q k)) :
    DependsBelow (k.val + 1) (fun x => if Cube.get x k = y then f x else 0) := by
  intro i hi x z
  have hki : k ≠ i := by
    intro h
    rw [h] at hi
    omega
  have hf' : f (Cube.set x i z) = f x := hf i (by omega) x z
  simp [Cube.get_set_of_ne x i z k hki, hf']

theorem dist_cond_le {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) {j : ℕ} (hj : j ≤ n)
    (k : Fin n) (hkj : k.val < j)
    (f : Cube q → ℝ) (hf : DependsBelow k.val f) (hf0 : ∀ x, 0 ≤ f x)
    (y : Fin (q k)) :
    ∑ x : Cube q, dist F c j x * (if Cube.get x k = y then f x else 0) ≤
      (c k / (q k : ℝ)) * ∑ x : Cube q, dist F c j x * f x := by
  classical
  have hk_lt : k.val < n := Nat.lt_of_lt_of_le hkj hj
  have hk_le_j : k.val ≤ j := Nat.le_of_lt hkj
  have hpred : (k.val + 1) ≤ j := hkj
  let g : Cube q → ℝ := fun x => if Cube.get x k = y then f x else 0
  have hg0 : ∀ x, 0 ≤ g x := by
    intro x
    by_cases h : Cube.get x k = y
    · simp [g, h, hf0 x]
    · simp [g, h]
  have hg_dep : DependsBelow (k.val + 1) g := dependsBelow_indicator hf y
  -- Step k -> k+1: pointwise domination and the coordinate indicator identity.
  have hstep : ∑ x : Cube q, dist F c (k.val + 1) x * g x ≤
      c k * ∑ x : Cube q, dist F c k.val x * g x := by
    have hterm : ∀ x : Cube q, dist F c (k.val + 1) x * g x ≤
        c k * (dist F c k.val x * g x) := by
      intro x
      have hle := dist_succ_le_c hq F c hc hk_lt x
      have := mul_le_mul_of_nonneg_right hle (hg0 x)
      nlinarith
    calc
      ∑ x : Cube q, dist F c (k.val + 1) x * g x
          ≤ ∑ x : Cube q, c k * (dist F c k.val x * g x) :=
            Finset.sum_le_sum (fun x _ => hterm x)
      _ = c k * ∑ x : Cube q, dist F c k.val x * g x := by
            rw [Finset.mul_sum]
  -- The coordinate-indicator sum at stage k.
  have hcoord : ∑ x : Cube q, dist F c k.val x * g x =
      (1 / (q k : ℝ)) * ∑ x : Cube q, dist F c k.val x * f x := by
    have hμinv : ∀ (x : Cube q) (z : Fin (q k)),
        (fun x => dist F c k.val x * f x) (Cube.set x k z) =
          (fun x => dist F c k.val x * f x) x := by
      intro x z
      change dist F c k.val (Cube.set x k z) * f (Cube.set x k z) =
        dist F c k.val x * f x
      rw [dist_invariant F c k.val (Nat.le_of_lt hk_lt) (by simp) x z]
      exact congrArg (fun t => dist F c k.val x * t) (hf k (by simp) x z)
    have hs := sum_indicator_coord hq (fun x => dist F c k.val x * f x) k hμinv y
    -- Replace `μ x * 1_{x_k=y}` by `dist k x * g x`.
    have hleft : ∑ x : Cube q, (dist F c k.val x * f x) *
        (if Cube.get x k = y then (1 : ℝ) else 0) =
        ∑ x : Cube q, dist F c k.val x * g x := by
      apply Finset.sum_congr rfl
      intro x _
      by_cases h : Cube.get x k = y <;> simp [g, h]
    rw [hleft] at hs
    exact hs
  -- Marginals are preserved from stage `k+1` to stage `j`.
  have hmarg_g : ∑ x : Cube q, dist F c j x * g x =
      ∑ x : Cube q, dist F c (k.val + 1) x * g x :=
    dist_marginal hq F c hc (k.val + 1) j hpred hj g hg_dep
  have hmarg_f : ∑ x : Cube q, dist F c j x * f x =
      ∑ x : Cube q, dist F c k.val x * f x :=
    dist_marginal hq F c hc k.val j hk_le_j hj f hf
  calc
    ∑ x : Cube q, dist F c j x * g x
        = ∑ x : Cube q, dist F c (k.val + 1) x * g x := hmarg_g
    _ ≤ c k * ∑ x : Cube q, dist F c k.val x * g x := hstep
    _ = c k * ((1 / (q k : ℝ)) * ∑ x : Cube q, dist F c k.val x * f x) := by rw [hcoord]
    _ = (c k / (q k : ℝ)) * ∑ x : Cube q, dist F c k.val x * f x := by ring
    _ = (c k / (q k : ℝ)) * ∑ x : Cube q, dist F c j x * f x := by rw [hmarg_f]



/-- Boolean configurations on the coordinates other than `k`. -/
abbrev BoolRest (n : ℕ) (k : Fin n) := (i : {i : Fin n // i ≠ k}) → Bool

/-- Split a Boolean coordinate vector at coordinate `k`. -/
def boolEquiv (k : Fin n) : (Fin n → Bool) ≃ Bool × BoolRest n k :=
  Equiv.piSplitAt k (fun _ : Fin n => Bool)

theorem sum_bool_split (k : Fin n) (f : (Fin n → Bool) → ℝ) :
    ∑ B : Fin n → Bool, f B =
      ∑ b : Bool, ∑ r : BoolRest n k, f ((boolEquiv k).symm (b, r)) := by
  calc
    ∑ B : Fin n → Bool, f B =
        ∑ p : Bool × BoolRest n k, f ((boolEquiv k).symm p) := by
      refine Fintype.sum_equiv (boolEquiv k) f
        (fun p => f ((boolEquiv k).symm p)) ?_
      intro B
      simp
    _ = ∑ b : Bool, ∑ r : BoolRest n k, f ((boolEquiv k).symm (b, r)) := by
      rw [Fintype.sum_prod_type]

noncomputable def bitWeight (q : Fin n → ℕ) (c : Fin n → ℝ) (k : Fin n) (b : Bool) : ℝ :=
  if b then c k / (q k : ℝ) else 1 - c k / (q k : ℝ)

noncomputable def restWeight (q : Fin n → ℕ) (c : Fin n → ℝ) (k : Fin n)
    (r : BoolRest n k) : ℝ :=
  ∏ i : {i : Fin n // i ≠ k},
    if r i then c i.1 / (q i.1 : ℝ) else 1 - c i.1 / (q i.1 : ℝ)

theorem bernWeight_split (q : Fin n → ℕ) (c : Fin n → ℝ) (k : Fin n)
    (B : Fin n → Bool) :
    bernWeight q c B = bitWeight q c k (B k) * restWeight q c k (fun i => B i.1) := by
  unfold bernWeight bitWeight restWeight
  rw [Fintype.prod_eq_mul_prod_subtype_ne
    (fun i : Fin n => if B i then c i / (q i : ℝ) else 1 - c i / (q i : ℝ)) k]

@[simp]
theorem boolEquiv_symm_apply_self (k : Fin n) (b : Bool) (r : BoolRest n k) :
    (boolEquiv k).symm (b, r) k = b := by
  simp [boolEquiv]

theorem boolEquiv_symm_apply_ne (k : Fin n) (b : Bool) (r : BoolRest n k)
    {i : Fin n} (hi : i ≠ k) :
    (boolEquiv k).symm (b, r) i = r ⟨i, hi⟩ := by
  simp [boolEquiv, hi]

theorem bernWeight_boolEquiv (q : Fin n → ℕ) (c : Fin n → ℝ) (k : Fin n)
    (b : Bool) (r : BoolRest n k) :
    bernWeight q c ((boolEquiv k).symm (b, r)) =
      bitWeight q c k b * restWeight q c k r := by
  rw [bernWeight_split]
  have hk : ((boolEquiv k).symm (b, r)) k = b := boolEquiv_symm_apply_self k b r
  have hr : (fun i : {i : Fin n // i ≠ k} => ((boolEquiv k).symm (b, r)) i.1) = r := by
    funext i
    exact boolEquiv_symm_apply_ne k b r i.2
  rw [hk, hr]

/-- Forget the stage coordinate `j` of a box, keeping its predecessor direction. -/
def Box.eraseDir {q : Fin n → ℕ} (b : Box q) (j : Fin n) : Box q where
  dir := b.dir.erase j
  val := fun i hi => b.val i (Finset.mem_of_mem_erase hi)

@[simp]
theorem Box.eraseDir_dir {q : Fin n → ℕ} (b : Box q) (j : Fin n) :
    (b.eraseDir j).dir = b.dir.erase j := rfl

/-- One factor of the hybrid product associated to a coordinate `l`. -/
noncomputable def predFactor {q : Fin n → ℕ} (j : Fin n) (k : ℕ) (b : Box q)
    (x : Cube q) (B : Fin n → Bool) (l : (b.eraseDir j).dir) : ℝ :=
  if l.1.val < k then
    (if x.1 l.1 = ((b.eraseDir j).val l.1 l.2).val then 1 else 0)
  else (if B l.1 then 1 else 0)

/-- Hybrid product for a box, replacing coordinates `i < k` by `x` and the
others by the independent Bernoulli indicators `B`. -/
noncomputable def predHybrid {q : Fin n → ℕ} (j : Fin n) (k : ℕ) (b : Box q)
    (x : Cube q) (B : Fin n → Bool) : ℝ :=
  ∏ l : (b.eraseDir j).dir, predFactor j k b x B l


/-- For a box not depending on coordinate `k`, the `k`-th Boolean bit is irrelevant. -/
theorem predHybrid_not_mem_Bf_Bt {q : Fin n → ℕ} (j k : Fin n) (b : Box q)
    (x : Cube q) (rest : BoolRest n k)
    (hk : k ∉ (b.eraseDir j).dir) :
    predHybrid j k.val b x ((boolEquiv k).symm (false, rest)) =
      predHybrid j k.val b x ((boolEquiv k).symm (true, rest)) := by
  unfold predHybrid
  apply Fintype.prod_congr
  intro l
  have hlk : l.1 ≠ k := by
    intro h
    apply hk
    rw [← h]
    exact l.2
  have hB : ((boolEquiv k).symm (false, rest)) l.1 =
      ((boolEquiv k).symm (true, rest)) l.1 := by
    rw [boolEquiv_symm_apply_ne k false rest hlk,
      boolEquiv_symm_apply_ne k true rest hlk]
  unfold predFactor
  by_cases hlt : l.1.val < k.val
  · simp [hlt]
  · simp [hlt, hB]

/-- For a box not depending on coordinate `k`, advancing the threshold past `k`
does not change the product. -/
theorem predHybrid_not_mem_step {q : Fin n → ℕ} (j k : Fin n) (b : Box q)
    (x : Cube q) (rest : BoolRest n k)
    (hk : k ∉ (b.eraseDir j).dir) :
    predHybrid j (k.val + 1) b x ((boolEquiv k).symm (true, rest)) =
      predHybrid j k.val b x ((boolEquiv k).symm (true, rest)) := by
  unfold predHybrid
  apply Fintype.prod_congr
  intro l
  have hlk : l.1 ≠ k := by
    intro h
    apply hk
    rw [← h]
    exact l.2
  have hne : l.1.val ≠ k.val := by
    intro h
    apply hlk
    exact Fin.ext h
  unfold predFactor
  by_cases hlt : l.1.val < k.val
  · have hlt' : l.1.val < k.val + 1 := by omega
    simp [hlt, hlt']
  · have hlt' : ¬ l.1.val < k.val + 1 := by omega
    simp [hlt, hlt']

/-- A box depending on coordinate `k` contributes zero when the `k`-th Boolean bit is false. -/
theorem predHybrid_mem_Bf_zero {q : Fin n → ℕ} (j k : Fin n) (b : Box q)
    (x : Cube q) (rest : BoolRest n k)
    (hk : k ∈ (b.eraseDir j).dir) :
    predHybrid j k.val b x ((boolEquiv k).symm (false, rest)) = 0 := by
  unfold predHybrid
  rw [Fintype.prod_eq_mul_prod_subtype_ne
    (fun l : (b.eraseDir j).dir => predFactor j k.val b x
      ((boolEquiv k).symm (false, rest)) l) ⟨k, hk⟩]
  have hf : predFactor j k.val b x ((boolEquiv k).symm (false, rest)) ⟨k, hk⟩ = 0 := by
    unfold predFactor
    simp [boolEquiv_symm_apply_self]
  rw [hf, zero_mul]

/-- A box depending on coordinate `k`: the step from threshold `k` to `k+1`
multiplies by the indicator that the point's `k`-th coordinate matches. -/
theorem predHybrid_mem_step {q : Fin n → ℕ} (j k : Fin n) (b : Box q)
    (x : Cube q) (rest : BoolRest n k)
    (hk : k ∈ (b.eraseDir j).dir) :
    predHybrid j (k.val + 1) b x ((boolEquiv k).symm (true, rest)) =
      predHybrid j k.val b x ((boolEquiv k).symm (true, rest)) *
        (if x.1 k = ((b.eraseDir j).val k hk).val then 1 else 0) := by
  unfold predHybrid
  rw [Fintype.prod_eq_mul_prod_subtype_ne
    (fun l : (b.eraseDir j).dir => predFactor j (k.val + 1) b x
      ((boolEquiv k).symm (true, rest)) l) ⟨k, hk⟩]
  rw [Fintype.prod_eq_mul_prod_subtype_ne
    (fun l : (b.eraseDir j).dir => predFactor j k.val b x
      ((boolEquiv k).symm (true, rest)) l) ⟨k, hk⟩]
  have hfk : predFactor j (k.val + 1) b x ((boolEquiv k).symm (true, rest)) ⟨k, hk⟩ =
      (if x.1 k = ((b.eraseDir j).val k hk).val then 1 else 0) := by
    unfold predFactor
    simp
  have hfk' : predFactor j k.val b x ((boolEquiv k).symm (true, rest)) ⟨k, hk⟩ = 1 := by
    unfold predFactor
    simp [boolEquiv_symm_apply_self]
  rw [hfk, hfk', one_mul]
  rw [mul_comm (∏ i : {l : (b.eraseDir j).dir // l ≠ ⟨k, hk⟩},
      predFactor j k.val b x ((boolEquiv k).symm (true, rest)) i)]
  congr 1
  apply Fintype.prod_congr
  intro l
  have hne : l.1.1 ≠ k := by
    intro h
    apply l.2
    exact Subtype.ext h
  have hne_val : l.1.1.val ≠ k.val := by
    intro h
    apply hne
    exact Fin.ext h
  unfold predFactor
  by_cases hlt : l.1.1.val < k.val
  · have hlt' : l.1.1.val < k.val + 1 := by omega
    simp [hlt, hlt']
  · have hlt' : ¬ l.1.1.val < k.val + 1 := by omega
    simp [hlt, hlt']

/-- The `(k+1)`-st hybrid depends only on the Boolean configuration outside `k`. -/
theorem predHybrid_succ_rest {q : Fin n → ℕ} (j k : Fin n) (b : Box q)
    (x : Cube q) (rest : BoolRest n k) (bit : Bool) :
    predHybrid j (k.val + 1) b x ((boolEquiv k).symm (bit, rest)) =
      predHybrid j (k.val + 1) b x ((boolEquiv k).symm (true, rest)) := by
  unfold predHybrid
  apply Fintype.prod_congr
  intro l
  unfold predFactor
  have hlt : ¬ (l.1.val < k.val + 1) → l.1 ≠ k := by
    intro h hlk
    subst hlk
    exact h (by omega)
  by_cases hx : l.1.val < k.val + 1
  · simp [hx]
  · have hlk : l.1 ≠ k := hlt hx
    have hB : ((boolEquiv k).symm (bit, rest)) l.1 =
        ((boolEquiv k).symm (true, rest)) l.1 := by
      rw [boolEquiv_symm_apply_ne k bit rest hlk,
        boolEquiv_symm_apply_ne k true rest hlk]
    simp [hx, hB]


theorem convex_step_indexed {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (μ : Cube q → ℝ) (hμnonneg : ∀ x, 0 ≤ μ x) (k : Fin n) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ))
    (hcond : ∀ (f : Cube q → ℝ), DependsBelow k.val f → (∀ x, 0 ≤ f x) →
       ∀ y : Fin (q k),
       ∑ x : Cube q, μ x * (if Cube.get x k = y then f x else 0) ≤
         (c k / (q k : ℝ)) * ∑ x : Cube q, μ x * f x)
    {ι : Type*} [Fintype ι]
    (W0 A : Cube q → ℝ)
    (hW0dep : DependsBelow k.val W0) (hAdep : DependsBelow k.val A)
    (hAnonneg : ∀ x, 0 ≤ A x)
    (coef : ι → Cube q → ℝ)
    (hcoef_dep : ∀ i, DependsBelow k.val (coef i))
    (hcoef_nonneg : ∀ i x, 0 ≤ coef i x)
    (yv : ι → Fin (q k))
    (hcoef_sum : ∀ x, ∑ i : ι, coef i x ≤ A x)
    (Φ : ℝ → ℝ) (hΦmono : Monotone Φ)
    (hΦchord : ∀ W A t, 0 ≤ A → 0 ≤ t → t ≤ A →
        Φ (W + t) ≤ (1 - t / A) * Φ W + (t / A) * Φ (W + A)) :
    ∑ x : Cube q, μ x * Φ (W0 x + ∑ i : ι, coef i x *
        (if Cube.get x k = yv i then (1 : ℝ) else 0))
      ≤ (1 - c k / (q k : ℝ)) * ∑ x : Cube q, μ x * Φ (W0 x)
        + (c k / (q k : ℝ)) * ∑ x : Cube q, μ x * Φ (W0 x + A x) := by
  classical
  let p : ℝ := c k / (q k : ℝ)
  let W1 : Cube q → ℝ := fun x =>
    ∑ i : ι, coef i x * (if Cube.get x k = yv i then (1 : ℝ) else 0)
  have hp : 0 ≤ p := by
    have hqk : (0 : ℝ) < (q k : ℝ) := by
      have := hq k
      exact_mod_cast (Nat.lt_of_lt_of_le (by decide : 0 < 2) this)
    have hck : (0 : ℝ) ≤ c k := le_trans zero_le_one (hc k).1
    exact div_nonneg hck (le_of_lt hqk)
  have hW1_nonneg : ∀ x, 0 ≤ W1 x := by
    intro x
    apply Finset.sum_nonneg
    intro i _
    exact mul_nonneg (hcoef_nonneg i x) (by by_cases h : Cube.get x k = yv i <;> simp [h])
  have hW1_le : ∀ x, W1 x ≤ A x := by
    intro x
    calc
      W1 x = ∑ i : ι, coef i x * (if Cube.get x k = yv i then (1 : ℝ) else 0) := rfl
      _ ≤ ∑ i : ι, coef i x := by
            apply Finset.sum_le_sum
            intro i _
            have hind : (if Cube.get x k = yv i then (1 : ℝ) else 0) ≤ 1 := by
              split_ifs <;> norm_num
            nlinarith [hcoef_nonneg i x]
      _ ≤ A x := hcoef_sum x
  let K : Cube q → ℝ := fun x => (Φ (W0 x + A x) - Φ (W0 x)) / A x
  have hK_nonneg : ∀ x, 0 ≤ K x := by
    intro x
    have hmono : Φ (W0 x) ≤ Φ (W0 x + A x) :=
      hΦmono (le_add_of_nonneg_right (hAnonneg x))
    exact div_nonneg (sub_nonneg.mpr hmono) (hAnonneg x)
  have hK_dep : DependsBelow k.val K := by
    intro i hi x z
    unfold K
    rw [hW0dep i hi x z, hAdep i hi x z]
  have hpoint : ∀ x, Φ (W0 x + W1 x) ≤ Φ (W0 x) + W1 x * K x := by
    intro x
    have hch := hΦchord (W0 x) (A x) (W1 x) (hAnonneg x) (hW1_nonneg x) (hW1_le x)
    by_cases hA0 : A x = 0
    · have hW1zero : W1 x = 0 :=
        le_antisymm (by simpa [hA0] using hW1_le x) (hW1_nonneg x)
      simp [K, hA0, hW1zero]
    · have hch' : Φ (W0 x + W1 x) ≤
          Φ (W0 x) + W1 x * ((Φ (W0 x + A x) - Φ (W0 x)) / A x) := by
        convert hch using 1
        ring
      simpa [K] using hch'
  let S0 : ℝ := ∑ x : Cube q, μ x * Φ (W0 x)
  have hmain : ∑ x : Cube q, μ x * (Φ (W0 x) + W1 x * K x) =
      S0 + ∑ x : Cube q, μ x * W1 x * K x := by
    have hterm : ∀ x : Cube q, μ x * (Φ (W0 x) + W1 x * K x) =
        μ x * Φ (W0 x) + μ x * W1 x * K x := by
      intro x
      ring
    rw [Finset.sum_congr rfl (fun x _ => hterm x), Finset.sum_add_distrib]
  have hAK : ∀ x : Cube q, A x * K x = Φ (W0 x + A x) - Φ (W0 x) := by
    intro x
    by_cases hA : A x = 0
    · simp [K, hA]
    · simp only [K]
      field_simp [hA]
  have hrewrite : ∑ x : Cube q, μ x * W1 x * K x =
      ∑ i : ι, ∑ x : Cube q, μ x *
        (if Cube.get x k = yv i then (1 : ℝ) else 0) * (coef i x * K x) := by
    calc
      ∑ x : Cube q, μ x * W1 x * K x
          = ∑ x : Cube q, ∑ i : ι, μ x *
              (if Cube.get x k = yv i then (1 : ℝ) else 0) * (coef i x * K x) := by
            apply Finset.sum_congr rfl
            intro x _
            unfold W1
            rw [Finset.mul_sum, Finset.sum_mul]
            apply Finset.sum_congr rfl
            intro i _
            ring
      _ = ∑ i : ι, ∑ x : Cube q, μ x *
              (if Cube.get x k = yv i then (1 : ℝ) else 0) * (coef i x * K x) := by
            rw [Finset.sum_comm]
  have hbound_each : ∀ i : ι,
      ∑ x : Cube q, μ x * (if Cube.get x k = yv i then (1 : ℝ) else 0) * (coef i x * K x) ≤
        p * ∑ x : Cube q, μ x * (coef i x * K x) := by
    intro i
    have hf_dep : DependsBelow k.val (fun x => coef i x * K x) := by
      intro l hl x z
      change coef i (Cube.set x l z) * K (Cube.set x l z) = coef i x * K x
      rw [hcoef_dep i l hl x z, hK_dep l hl x z]
    have hf_nonneg : ∀ x, 0 ≤ coef i x * K x :=
      fun x => mul_nonneg (hcoef_nonneg i x) (hK_nonneg x)
    have hc := hcond (fun x => coef i x * K x) hf_dep hf_nonneg (yv i)
    have hterm : ∑ x : Cube q, μ x * (if Cube.get x k = yv i then (1 : ℝ) else 0) *
          (coef i x * K x) =
        ∑ x : Cube q, μ x * (if Cube.get x k = yv i then coef i x * K x else 0) := by
      apply Finset.sum_congr rfl
      intro x _
      by_cases h : Cube.get x k = yv i <;> simp [h]
    rw [hterm]
    exact hc
  have hsecond : ∑ x : Cube q, μ x * W1 x * K x ≤
      p * (∑ x : Cube q, μ x * Φ (W0 x + A x) - S0) := by
    have hAKsum : ∑ x : Cube q, μ x * A x * K x =
        ∑ x : Cube q, μ x * Φ (W0 x + A x) - S0 := by
      calc
        ∑ x : Cube q, μ x * A x * K x
            = ∑ x : Cube q, μ x * (Φ (W0 x + A x) - Φ (W0 x)) := by
              apply Finset.sum_congr rfl
              intro x _
              rw [← hAK x]
              ring
        _ = ∑ x : Cube q, μ x * Φ (W0 x + A x) - ∑ x : Cube q, μ x * Φ (W0 x) := by
              rw [← Finset.sum_sub_distrib]
              apply Finset.sum_congr rfl
              intro x _
              ring
        _ = ∑ x : Cube q, μ x * Φ (W0 x + A x) - S0 := rfl
    calc
      ∑ x : Cube q, μ x * W1 x * K x
          = ∑ i : ι, ∑ x : Cube q, μ x *
              (if Cube.get x k = yv i then (1 : ℝ) else 0) * (coef i x * K x) := hrewrite
      _ ≤ ∑ i : ι, p * ∑ x : Cube q, μ x * (coef i x * K x) := by
            apply Finset.sum_le_sum
            intro i _
            exact hbound_each i
      _ = p * ∑ i : ι, ∑ x : Cube q, μ x * (coef i x * K x) := by
            rw [Finset.mul_sum]
      _ = p * ∑ x : Cube q, μ x * (∑ i : ι, coef i x) * K x := by
            congr 1
            rw [Finset.sum_comm]
            apply Finset.sum_congr rfl
            intro x _
            calc
              ∑ i : ι, μ x * (coef i x * K x)
                  = ∑ i : ι, coef i x * (μ x * K x) := by
                    apply Finset.sum_congr rfl
                    intro i _
                    ring
              _ = (∑ i : ι, coef i x) * (μ x * K x) := by
                    rw [Finset.sum_mul]
              _ = μ x * (∑ i : ι, coef i x) * K x := by ring
      _ ≤ p * ∑ x : Cube q, μ x * A x * K x := by
            apply mul_le_mul_of_nonneg_left _ hp
            apply Finset.sum_le_sum
            intro x _
            have hSK : (∑ i : ι, coef i x) * K x ≤ A x * K x :=
              mul_le_mul_of_nonneg_right (hcoef_sum x) (hK_nonneg x)
            have h := mul_le_mul_of_nonneg_left hSK (hμnonneg x)
            calc
              μ x * (∑ i : ι, coef i x) * K x
                  = μ x * ((∑ i : ι, coef i x) * K x) := by ring
              _ ≤ μ x * (A x * K x) := h
              _ = μ x * A x * K x := by ring
      _ = p * (∑ x : Cube q, μ x * Φ (W0 x + A x) - S0) := by rw [hAKsum]
  calc
    ∑ x : Cube q, μ x * Φ (W0 x + W1 x)
        ≤ ∑ x : Cube q, μ x * (Φ (W0 x) + W1 x * K x) := by
          apply Finset.sum_le_sum
          intro x _
          exact mul_le_mul_of_nonneg_left (hpoint x) (hμnonneg x)
    _ = S0 + ∑ x : Cube q, μ x * W1 x * K x := hmain
    _ ≤ S0 + p * (∑ x : Cube q, μ x * Φ (W0 x + A x) - S0) := by
          linarith [hsecond]
    _ = (1 - p) * ∑ x : Cube q, μ x * Φ (W0 x)
          + p * ∑ x : Cube q, μ x * Φ (W0 x + A x) := by
          simp only [S0]
          ring


theorem predHybrid_nonneg {q : Fin n → ℕ} (j : Fin n) (k : ℕ) (b : Box q)
    (x : Cube q) (B : Fin n → Bool) : 0 ≤ predHybrid j k b x B := by
  unfold predHybrid
  apply Finset.prod_nonneg
  intro l _
  unfold predFactor
  split_ifs <;> norm_num

theorem predHybrid_dependsBelow {q : Fin n → ℕ} (j : Fin n) (k : ℕ) (b : Box q)
    (B : Fin n → Bool) :
    DependsBelow k (fun x : Cube q => predHybrid j k b x B) := by
  intro i hi x z
  unfold predHybrid
  apply Fintype.prod_congr
  intro l
  unfold predFactor
  by_cases hlt : l.1.val < k
  · have hli : l.1 ≠ i := by
      intro h
      rw [h] at hlt
      omega
    simp [hlt, Cube.val_set_of_ne x i z l.1 hli]
  · simp [hlt]

theorem predHybrid_k_Bt_eq {q : Fin n → ℕ} (j k : Fin n) (b : Box q)
    (x : Cube q) (rest : BoolRest n k) :
    predHybrid j k.val b x ((boolEquiv k).symm (true, rest)) =
      predHybrid j k.val b x ((boolEquiv k).symm (false, rest)) +
        if h : k ∈ (b.eraseDir j).dir then
          predHybrid j k.val b x ((boolEquiv k).symm (true, rest)) else 0 := by
  by_cases h : k ∈ (b.eraseDir j).dir
  · rw [dif_pos h, predHybrid_mem_Bf_zero j k b x rest h, zero_add]
  · rw [dif_neg h, add_zero]
    exact (predHybrid_not_mem_Bf_Bt j k b x rest h).symm

theorem predHybrid_succ_Bt_eq {q : Fin n → ℕ} (j k : Fin n) (b : Box q)
    (x : Cube q) (rest : BoolRest n k) :
    predHybrid j (k.val + 1) b x ((boolEquiv k).symm (true, rest)) =
      predHybrid j k.val b x ((boolEquiv k).symm (false, rest)) +
        if h : k ∈ (b.eraseDir j).dir then
          predHybrid j k.val b x ((boolEquiv k).symm (true, rest)) *
            (if Cube.get x k = ((b.eraseDir j).val k h) then 1 else 0) else 0 := by
  by_cases h : k ∈ (b.eraseDir j).dir
  · rw [dif_pos h, predHybrid_mem_Bf_zero j k b x rest h, zero_add,
      predHybrid_mem_step j k b x rest h]
    have hcond : (if Cube.get x k = ((b.eraseDir j).val k h) then (1 : ℝ) else 0) =
        (if x.1 k = ((b.eraseDir j).val k h).val then (1 : ℝ) else 0) := by
      by_cases hc : Cube.get x k = ((b.eraseDir j).val k h)
      · have hc' : x.1 k = ((b.eraseDir j).val k h).val :=
          (Cube.get_eq_iff x k ((b.eraseDir j).val k h)).mp hc
        simp [hc, hc']
      · have hc' : x.1 k ≠ ((b.eraseDir j).val k h).val :=
          fun h' => hc ((Cube.get_eq_iff x k ((b.eraseDir j).val k h)).mpr h')
        simp [hc, hc']
    rw [hcond]
  · rw [dif_neg h, add_zero, predHybrid_not_mem_step j k b x rest h]
    exact (predHybrid_not_mem_Bf_Bt j k b x rest h).symm


/-- Weighted sum of hybrid box products. -/
noncomputable def hybrid {q : Fin n → ℕ} (j : Fin n) (k : ℕ) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (x : Cube q) (B : Fin n → Bool) : ℝ :=
  ∑ i : ι, w i * predHybrid j k (C i) x B

theorem hybrid_dependsBelow {q : Fin n → ℕ} (j : Fin n) (k : ℕ) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (B : Fin n → Bool) :
    DependsBelow k (fun x : Cube q => hybrid j k C w x B) := by
  intro i hi x z
  unfold hybrid
  apply Finset.sum_congr rfl
  intro idx _
  have h := predHybrid_dependsBelow j k (C idx) B i hi x z
  simpa using congrArg (fun t => w idx * t) h

theorem hybrid_nonneg {q : Fin n → ℕ} (j : Fin n) (k : ℕ) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (x : Cube q) (B : Fin n → Bool) :
    0 ≤ hybrid j k C w x B := by
  unfold hybrid
  apply Finset.sum_nonneg
  intro i _
  exact mul_nonneg (hw i) (predHybrid_nonneg j k (C i) x B)

/-- Coefficient of box `i` in the step from coordinate `k` to `k+1`. -/
noncomputable def stepCoef {q : Fin n → ℕ} (j kk : Fin n) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (rest : BoolRest n kk) (i : ι) (x : Cube q) : ℝ :=
  if h : kk ∈ ((C i).eraseDir j).dir then
    w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest))
  else 0

/-- The `kk`-th value fixed by box `i`, with an irrelevant default when absent. -/
noncomputable def stepValue {q : Fin n → ℕ} (j kk : Fin n) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (hqk : 0 < q kk) (i : ι) : Fin (q kk) :=
  if h : kk ∈ ((C i).eraseDir j).dir then
    ((C i).eraseDir j).val kk h
  else ⟨0, hqk⟩

theorem hybrid_step_decomp {q : Fin n → ℕ} (j kk : Fin n) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (hqk : 0 < q kk) (x : Cube q)
    (rest : BoolRest n kk) :
    hybrid j kk.val C w x ((boolEquiv kk).symm (true, rest)) =
        hybrid j kk.val C w x ((boolEquiv kk).symm (false, rest)) +
          ∑ i : ι, stepCoef j kk C w rest i x ∧
      hybrid j (kk.val + 1) C w x ((boolEquiv kk).symm (true, rest)) =
        hybrid j kk.val C w x ((boolEquiv kk).symm (false, rest)) +
          ∑ i : ι, stepCoef j kk C w rest i x *
            (if Cube.get x kk = stepValue j kk C hqk i then (1 : ℝ) else 0) := by
  constructor
  · unfold hybrid
    have hbt : ∑ i : ι, w i * predHybrid j kk.val (C i) x
          ((boolEquiv kk).symm (true, rest)) =
        ∑ i : ι, (w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (false, rest)) +
          (if h : kk ∈ ((C i).eraseDir j).dir then
            w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest)) else 0)) := by
      apply Finset.sum_congr rfl
      intro i _
      have hi := predHybrid_k_Bt_eq j kk (C i) x rest
      calc
        w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest))
            = w i * (predHybrid j kk.val (C i) x ((boolEquiv kk).symm (false, rest)) +
                (if h : kk ∈ ((C i).eraseDir j).dir then
                  predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest)) else 0)) := by
              exact congrArg (fun t : ℝ => w i * t) hi
        _ = w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (false, rest)) +
                (if h : kk ∈ ((C i).eraseDir j).dir then
                  w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest)) else 0) := by
              by_cases h : kk ∈ ((C i).eraseDir j).dir
              · rw [dif_pos h, dif_pos h]
                ring
              · rw [dif_neg h, dif_neg h]
                ring
    rw [hbt, Finset.sum_add_distrib]
    congr 1
  · unfold hybrid
    have hbt : ∑ i : ι, w i * predHybrid j (kk.val + 1) (C i) x
          ((boolEquiv kk).symm (true, rest)) =
        ∑ i : ι, (w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (false, rest)) +
          (if h : kk ∈ ((C i).eraseDir j).dir then
            w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest)) *
              (if Cube.get x kk = ((C i).eraseDir j).val kk h then 1 else 0) else 0)) := by
      apply Finset.sum_congr rfl
      intro i _
      have hi := predHybrid_succ_Bt_eq j kk (C i) x rest
      calc
        w i * predHybrid j (kk.val + 1) (C i) x ((boolEquiv kk).symm (true, rest))
            = w i * (predHybrid j kk.val (C i) x ((boolEquiv kk).symm (false, rest)) +
                (if h : kk ∈ ((C i).eraseDir j).dir then
                  predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest)) *
                    (if Cube.get x kk = ((C i).eraseDir j).val kk h then 1 else 0) else 0)) := by
              exact congrArg (fun t : ℝ => w i * t) hi
        _ = w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (false, rest)) +
                (if h : kk ∈ ((C i).eraseDir j).dir then
                  w i * predHybrid j kk.val (C i) x ((boolEquiv kk).symm (true, rest)) *
                    (if Cube.get x kk = ((C i).eraseDir j).val kk h then 1 else 0) else 0) := by
              by_cases h : kk ∈ ((C i).eraseDir j).dir
              · rw [dif_pos h, dif_pos h]
                ring
              · rw [dif_neg h, dif_neg h]
                ring
    rw [hbt, Finset.sum_add_distrib]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    unfold stepCoef stepValue
    by_cases h : kk ∈ ((C i).eraseDir j).dir
    · simp only [dif_pos h]
    · simp only [dif_neg h]
      ring


theorem predHybrid_eq_indicator {q : Fin n → ℕ} (j : Fin n) (b : Box q)
    (hstage : IsStage j b) (x : Cube q) (B : Fin n → Bool) :
    predHybrid j j.val b x B =
      if (b.eraseDir j).ContainsCube x then (1 : ℝ) else 0 := by
  unfold predHybrid
  have hlt : ∀ l : (b.eraseDir j).dir, l.1.val < j.val := by
    intro l
    have hlmem : l.1 ∈ b.dir := Finset.mem_of_mem_erase l.2
    have hle : l.1 ≤ j := hstage.2 l.1 hlmem
    have hne : l.1 ≠ j := (Finset.mem_erase.mp l.2).1
    have hle' : l.1.val ≤ j.val := hle
    have hvalne : l.1.val ≠ j.val := by
      intro h
      exact hne (Fin.ext h)
    exact Nat.lt_of_le_of_ne hle' hvalne
  have hfac : ∀ l : (b.eraseDir j).dir,
      predFactor j j.val b x B l =
        (if x.1 l.1 = ((b.eraseDir j).val l.1 l.2).val then (1 : ℝ) else 0) := by
    intro l
    unfold predFactor
    simp [hlt l]
  simp_rw [hfac]
  by_cases h : (b.eraseDir j).ContainsCube x
  · rw [if_pos h]
    apply Finset.prod_eq_one
    intro l _
    have hc := h l.1 l.2
    simp [hc]
  · rw [if_neg h]
    by_contra hprod
    have hne := Finset.prod_ne_zero_iff.mp hprod
    apply h
    intro i hi
    have hf := hne ⟨i, hi⟩ (Finset.mem_univ _)
    by_cases heq : x.1 i = ((b.eraseDir j).val i hi).val
    · exact heq
    · simp [heq] at hf


theorem bernWeight_sum_one {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) :
    ∑ B : Fin n → Bool, bernWeight q c B = 1 := by
  unfold bernWeight
  have hprod := Fintype.prod_sum (ι := Fin n) (κ := fun _ : Fin n => Bool)
    (fun i (b : Bool) => if b = true then c i / (q i : ℝ) else 1 - c i / (q i : ℝ))
  rw [← hprod]
  apply Finset.prod_eq_one
  intro i _
  have hbit : (∑ b : Bool,
      (if b = true then c i / (q i : ℝ) else 1 - c i / (q i : ℝ))) = 1 := by
    simp [Fintype.sum_bool]
  exact hbit

theorem sum_bernWeight_bool_case {q : Fin n → ℕ} (c : Fin n → ℝ) (kk : Fin n)
    (Hf Ht : BoolRest n kk → ℝ) :
    ∑ B : Fin n → Bool, bernWeight q c B *
        (if B kk then Ht (fun i => B i.1) else Hf (fun i => B i.1)) =
      ∑ rest : BoolRest n kk, restWeight q c kk rest *
        ((1 - c kk / (q kk : ℝ)) * Hf rest + (c kk / (q kk : ℝ)) * Ht rest) := by
  classical
  rw [sum_bool_split kk (fun B => bernWeight q c B *
        (if B kk then Ht (fun i => B i.1) else Hf (fun i => B i.1)))]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro rest _
  have hterm : ∀ b0 : Bool,
      bernWeight q c ((boolEquiv kk).symm (b0, rest)) *
        (if ((boolEquiv kk).symm (b0, rest)) kk
          then Ht (fun i => ((boolEquiv kk).symm (b0, rest)) i.1)
          else Hf (fun i => ((boolEquiv kk).symm (b0, rest)) i.1)) =
      bitWeight q c kk b0 * restWeight q c kk rest *
        (if b0 then Ht rest else Hf rest) := by
    intro b0
    have hrest : (fun i : {i : Fin n // i ≠ kk} =>
        ((boolEquiv kk).symm (b0, rest)) i.1) = rest := by
      funext i
      exact boolEquiv_symm_apply_ne kk b0 rest i.2
    rw [bernWeight_boolEquiv, boolEquiv_symm_apply_self, hrest]
  simp_rw [hterm]
  rw [Fintype.sum_bool]
  simp [bitWeight]
  ring

theorem sum_bernWeight_indep_k {q : Fin n → ℕ} (c : Fin n → ℝ) (kk : Fin n)
    (H : (Fin n → Bool) → ℝ)
    (hind : ∀ (rest : BoolRest n kk) (b : Bool),
      H ((boolEquiv kk).symm (b, rest)) = H ((boolEquiv kk).symm (true, rest))) :
    ∑ B : Fin n → Bool, bernWeight q c B * H B =
      ∑ rest : BoolRest n kk, restWeight q c kk rest *
        H ((boolEquiv kk).symm (true, rest)) := by
  let Hf : BoolRest n kk → ℝ := fun rest => H ((boolEquiv kk).symm (true, rest))
  let Ht : BoolRest n kk → ℝ := fun rest => H ((boolEquiv kk).symm (true, rest))
  have hcase := sum_bernWeight_bool_case (q := q) c kk Hf Ht
  -- rewrite LHS of hcase using `hind`
  have hlhs : ∑ B : Fin n → Bool, bernWeight q c B *
        (if B kk then Ht (fun i => B i.1) else Hf (fun i => B i.1)) =
      ∑ B : Fin n → Bool, bernWeight q c B * H B := by
    apply Finset.sum_congr rfl
    intro B _
    have hpair : (boolEquiv kk).symm (B kk, fun i : {i : Fin n // i ≠ kk} => B i.1) = B := by
      simpa [boolEquiv] using Equiv.symm_apply_apply (boolEquiv kk) B
    have hiff : (if B kk then Ht (fun i => B i.1) else Hf (fun i => B i.1)) =
        H ((boolEquiv kk).symm (true, fun i : {i : Fin n // i ≠ kk} => B i.1)) := by
      by_cases h : B kk <;> simp [Hf, Ht, h]
    rw [hiff]
    have hHB : H B = H ((boolEquiv kk).symm (true, fun i : {i : Fin n // i ≠ kk} => B i.1)) :=
      (congrArg H hpair).symm.trans (hind (fun i : {i : Fin n // i ≠ kk} => B i.1) (B kk))
    rw [hHB]
  rw [hlhs] at hcase
  rw [hcase]
  apply Finset.sum_congr rfl
  intro rest _
  simp only [Hf, Ht]
  ring


theorem stepCoef_dependsBelow {q : Fin n → ℕ} (j kk : Fin n) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (rest : BoolRest n kk) (i : ι) :
    DependsBelow kk.val (fun x : Cube q => stepCoef j kk C w rest i x) := by
  intro l hl x z
  unfold stepCoef
  beta_reduce
  by_cases h : kk ∈ ((C i).eraseDir j).dir
  · have hdep := predHybrid_dependsBelow j kk.val (C i)
      ((boolEquiv kk).symm (true, rest)) l hl x z
    simp only [dif_pos h]
    exact congrArg (fun t : ℝ => w i * t) hdep
  · simp only [dif_neg h]

theorem stepCoef_nonneg {q : Fin n → ℕ} (j kk : Fin n) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (rest : BoolRest n kk)
    (i : ι) (x : Cube q) : 0 ≤ stepCoef j kk C w rest i x := by
  unfold stepCoef
  beta_reduce
  by_cases h : kk ∈ ((C i).eraseDir j).dir
  · simp only [dif_pos h]
    exact mul_nonneg (hw i) (predHybrid_nonneg j kk.val (C i) x
      ((boolEquiv kk).symm (true, rest)))
  · simp only [dif_neg h]
    norm_num


theorem hybrid_k_eq_ite {q : Fin n → ℕ} (j kk : Fin n) {ι : Type*} [Fintype ι]
    (C : ι → Box q) (w : ι → ℝ) (x : Cube q) (B : Fin n → Bool) :
    hybrid j kk.val C w x B =
      if B kk then
        hybrid j kk.val C w x ((boolEquiv kk).symm (true, fun i => B i.1))
      else
        hybrid j kk.val C w x ((boolEquiv kk).symm (false, fun i => B i.1)) := by
  have hpair : (boolEquiv kk).symm (B kk, fun i : {i : Fin n // i ≠ kk} => B i.1) = B := by
    simpa [boolEquiv] using Equiv.symm_apply_apply (boolEquiv kk) B
  conv_lhs => rw [← hpair]
  by_cases h : B kk
  · have hb : B kk = true := h
    simp [hb]
  · have hb : B kk = false := by
      cases hv : B kk <;> simp_all
    simp [hb]

theorem comparison_stage {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (μ : Cube q → ℝ) (hμnonneg : ∀ x, 0 ≤ μ x) (hμsum : ∑ x : Cube q, μ x = 1)
    (j : Fin n) {ι : Type*} [Fintype ι] (C : ι → Box q) (hC : ∀ i, IsStage j (C i))
    (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ))
    (hcond : ∀ (k : Fin n), k.val < j.val → ∀ (f : Cube q → ℝ),
        DependsBelow k.val f → (∀ x, 0 ≤ f x) → ∀ y : Fin (q k),
        ∑ x : Cube q, μ x * (if Cube.get x k = y then f x else 0) ≤
          (c k / (q k : ℝ)) * ∑ x : Cube q, μ x * f x)
    (Φ : ℝ → ℝ) (hΦmono : Monotone Φ)
    (hΦchord : ∀ W A t, 0 ≤ A → 0 ≤ t → t ≤ A →
        Φ (W + t) ≤ (1 - t / A) * Φ W + (t / A) * Φ (W + A)) :
    ∑ x : Cube q, μ x * Φ (∑ i : ι, w i *
        (if ((C i).eraseDir j).ContainsCube x then (1 : ℝ) else 0))
      ≤ ∑ B : Fin n → Bool, bernWeight q c B *
          Φ (∑ i : ι, w i * ∏ l : ((C i).eraseDir j).dir,
            if B l.1 then (1 : ℝ) else 0) := by
  classical
  let E : ℕ → ℝ := fun k => ∑ x : Cube q, μ x *
    ∑ B : Fin n → Bool, bernWeight q c B * Φ (hybrid j k C w x B)
  have hEj : E j.val = ∑ x : Cube q, μ x * Φ (∑ i : ι, w i *
      (if ((C i).eraseDir j).ContainsCube x then (1 : ℝ) else 0)) := by
    unfold E
    apply Finset.sum_congr rfl
    intro x _
    have hH : ∀ B : Fin n → Bool,
        hybrid j j.val C w x B =
          ∑ i : ι, w i * (if ((C i).eraseDir j).ContainsCube x then (1 : ℝ) else 0) := by
      intro B
      unfold hybrid
      apply Finset.sum_congr rfl
      intro i _
      rw [predHybrid_eq_indicator j (C i) (hC i) x B]
    simp_rw [hH]
    have hinner : (∑ B : Fin n → Bool, bernWeight q c B *
        Φ (∑ i : ι, w i * (if ((C i).eraseDir j).ContainsCube x then (1 : ℝ) else 0))) =
        Φ (∑ i : ι, w i * (if ((C i).eraseDir j).ContainsCube x then (1 : ℝ) else 0)) := by
      rw [← Finset.sum_mul, bernWeight_sum_one (q := q) hq c hc, one_mul]
    rw [hinner]
  have hE0 : E 0 = ∑ B : Fin n → Bool, bernWeight q c B *
      Φ (∑ i : ι, w i * ∏ l : ((C i).eraseDir j).dir,
        if B l.1 then (1 : ℝ) else 0) := by
    unfold E
    have hH : ∀ (x : Cube q) (B : Fin n → Bool),
        hybrid j 0 C w x B =
          ∑ i : ι, w i * ∏ l : ((C i).eraseDir j).dir,
            if B l.1 then (1 : ℝ) else 0 := by
      intro x B
      unfold hybrid
      apply Finset.sum_congr rfl
      intro i _
      congr 1
    simp_rw [hH]
    calc
      ∑ x : Cube q, μ x * ∑ B : Fin n → Bool, bernWeight q c B *
          Φ (∑ i : ι, w i * ∏ l : ((C i).eraseDir j).dir,
            if B l.1 then (1 : ℝ) else 0)
          = ∑ x : Cube q, ∑ B : Fin n → Bool, μ x * (bernWeight q c B *
              Φ (∑ i : ι, w i * ∏ l : ((C i).eraseDir j).dir,
                if B l.1 then (1 : ℝ) else 0)) := by
            apply Finset.sum_congr rfl
            intro x _
            rw [Finset.mul_sum]
      _ = ∑ B : Fin n → Bool, ∑ x : Cube q, μ x * (bernWeight q c B *
              Φ (∑ i : ι, w i * ∏ l : ((C i).eraseDir j).dir,
                if B l.1 then (1 : ℝ) else 0)) := by
            rw [Finset.sum_comm]
      _ = ∑ B : Fin n → Bool, bernWeight q c B *
              Φ (∑ i : ι, w i * ∏ l : ((C i).eraseDir j).dir,
                if B l.1 then (1 : ℝ) else 0) := by
            apply Finset.sum_congr rfl
            intro B _
            rw [← Finset.sum_mul, hμsum, one_mul]
  have hstep : ∀ k : ℕ, k < j.val → E (k + 1) ≤ E k := by
    intro k hk
    let kk : Fin n := ⟨k, lt_trans hk j.isLt⟩
    have hkkpos : 0 < q kk := by
      have := hq kk
      omega
    have hqkk : (0 : ℝ) < (q kk : ℝ) := by exact_mod_cast hkkpos
    have hpoint : ∀ rest : BoolRest n kk,
        ∑ x : Cube q, μ x * Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest)))
          ≤ (1 - c kk / (q kk : ℝ)) *
              ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
            + (c kk / (q kk : ℝ)) *
              ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest))) := by
      intro rest
      let Bf : Fin n → Bool := (boolEquiv kk).symm (false, rest)
      let Bt : Fin n → Bool := (boolEquiv kk).symm (true, rest)
      let W0 : Cube q → ℝ := fun x => hybrid j k C w x Bf
      let A : Cube q → ℝ := fun x => ∑ i : ι, stepCoef j kk C w rest i x
      let yv : ι → Fin (q kk) := fun i => stepValue j kk C hkkpos i
      have hW0dep : DependsBelow kk.val W0 := by
        intro i hi x z
        exact hybrid_dependsBelow j k C w Bf i hi x z
      have hAdep : DependsBelow kk.val A := by
        intro i hi x z
        unfold A
        apply Finset.sum_congr rfl
        intro idx _
        exact stepCoef_dependsBelow j kk C w rest idx i hi x z
      have hAnonneg : ∀ x, 0 ≤ A x := by
        intro x
        unfold A
        apply Finset.sum_nonneg
        intro i _
        exact stepCoef_nonneg j kk C w hw rest i x
      have hcoefdep : ∀ i : ι, DependsBelow kk.val (fun x => stepCoef j kk C w rest i x) :=
        fun i => stepCoef_dependsBelow j kk C w rest i
      have hcoefnonneg : ∀ i : ι, ∀ x, 0 ≤ stepCoef j kk C w rest i x :=
        fun i x => stepCoef_nonneg j kk C w hw rest i x
      have hleft : ∀ x : Cube q,
          W0 x + ∑ i : ι, stepCoef j kk C w rest i x *
              (if Cube.get x kk = yv i then (1 : ℝ) else 0) =
            hybrid j (k + 1) C w x Bt := by
        intro x
        have hd := (hybrid_step_decomp j kk C w hkkpos x rest).2
        simpa only [W0, Bt, yv] using hd.symm
      have hW0A : ∀ x : Cube q, W0 x + A x = hybrid j k C w x Bt := by
        intro x
        have hd := (hybrid_step_decomp j kk C w hkkpos x rest).1
        simpa only [W0, A, Bt] using hd.symm
      have hcs := convex_step_indexed hq μ hμnonneg kk c hc (hcond kk hk)
        (W0 := W0) (A := A) (hW0dep := hW0dep) (hAdep := hAdep) (hAnonneg := hAnonneg)
        (coef := fun i x => stepCoef j kk C w rest i x)
        (hcoef_dep := hcoefdep) (hcoef_nonneg := hcoefnonneg) (yv := yv)
        (hcoef_sum := by intro x; exact le_refl _)
        (Φ := Φ) (hΦmono := hΦmono) (hΦchord := hΦchord)
      simp_rw [hW0A] at hcs
      simpa only [hleft] using hcs
    have hnext : E (k + 1) = ∑ rest : BoolRest n kk, restWeight q c kk rest *
        ∑ x : Cube q, μ x * Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest))) := by
      unfold E
      have hHB : ∀ (x : Cube q) (rest : BoolRest n kk) (b : Bool),
          Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (b, rest))) =
            Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest))) := by
        intro x rest b
        congr 1
        unfold hybrid
        apply Finset.sum_congr rfl
        intro i _
        congr 1
        exact predHybrid_succ_rest j kk (C i) x rest b
      have hinner : ∀ x : Cube q,
          ∑ B : Fin n → Bool, bernWeight q c B * Φ (hybrid j (k + 1) C w x B) =
            ∑ rest : BoolRest n kk, restWeight q c kk rest *
              Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest))) := by
        intro x
        exact sum_bernWeight_indep_k c kk
          (fun B => Φ (hybrid j (k + 1) C w x B)) (fun rest b => hHB x rest b)
      simp_rw [hinner]
      calc
        ∑ x : Cube q, μ x * ∑ rest : BoolRest n kk, restWeight q c kk rest *
            Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest)))
            = ∑ x : Cube q, ∑ rest : BoolRest n kk, μ x * (restWeight q c kk rest *
                Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest)))) := by
              apply Finset.sum_congr rfl
              intro x _
              rw [Finset.mul_sum]
        _ = ∑ rest : BoolRest n kk, ∑ x : Cube q, μ x * (restWeight q c kk rest *
                Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest)))) := by
              rw [Finset.sum_comm]
        _ = ∑ rest : BoolRest n kk, restWeight q c kk rest *
                ∑ x : Cube q, μ x * Φ (hybrid j (k + 1) C w x ((boolEquiv kk).symm (true, rest))) := by
              apply Finset.sum_congr rfl
              intro rest _
              rw [Finset.mul_sum]
              apply Finset.sum_congr rfl
              intro x _
              ring
    have hcur : E k = ∑ rest : BoolRest n kk, restWeight q c kk rest *
        ((1 - c kk / (q kk : ℝ)) *
            ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
          + (c kk / (q kk : ℝ)) *
            ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))) := by
      unfold E
      have hinner : ∀ x : Cube q,
          ∑ B : Fin n → Bool, bernWeight q c B * Φ (hybrid j k C w x B) =
            ∑ rest : BoolRest n kk, restWeight q c kk rest *
              ((1 - c kk / (q kk : ℝ)) *
                  Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                + (c kk / (q kk : ℝ)) *
                  Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))) := by
        intro x
        let Hf : BoolRest n kk → ℝ :=
          fun rest => Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
        let Ht : BoolRest n kk → ℝ :=
          fun rest => Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))
        have hrew : ∀ B : Fin n → Bool,
            Φ (hybrid j k C w x B) =
              if B kk then Ht (fun i => B i.1) else Hf (fun i => B i.1) := by
          intro B
          rw [hybrid_k_eq_ite j kk C w x B]
          by_cases h : B kk <;> simp [h, Hf, Ht, kk]
        calc
          ∑ B : Fin n → Bool, bernWeight q c B * Φ (hybrid j k C w x B)
              = ∑ B : Fin n → Bool, bernWeight q c B *
                  (if B kk then Ht (fun i => B i.1) else Hf (fun i => B i.1)) := by
                apply Finset.sum_congr rfl
                intro B _
                rw [hrew B]
          _ = ∑ rest : BoolRest n kk, restWeight q c kk rest *
                ((1 - c kk / (q kk : ℝ)) * Hf rest + (c kk / (q kk : ℝ)) * Ht rest) := by
                exact sum_bernWeight_bool_case (q := q) c kk Hf Ht
      simp_rw [hinner]
      calc
        ∑ x : Cube q, μ x * ∑ rest : BoolRest n kk, restWeight q c kk rest *
            ((1 - c kk / (q kk : ℝ)) *
                Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
              + (c kk / (q kk : ℝ)) *
                Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest))))
            = ∑ x : Cube q, ∑ rest : BoolRest n kk, μ x * (restWeight q c kk rest *
                ((1 - c kk / (q kk : ℝ)) *
                    Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                  + (c kk / (q kk : ℝ)) *
                    Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest))))) := by
              apply Finset.sum_congr rfl
              intro x _
              rw [Finset.mul_sum]
        _ = ∑ rest : BoolRest n kk, ∑ x : Cube q, μ x * (restWeight q c kk rest *
                ((1 - c kk / (q kk : ℝ)) *
                    Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                  + (c kk / (q kk : ℝ)) *
                    Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest))))) := by
              rw [Finset.sum_comm]
        _ = ∑ rest : BoolRest n kk, restWeight q c kk rest *
            ((1 - c kk / (q kk : ℝ)) *
                ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
              + (c kk / (q kk : ℝ)) *
                ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))) := by
              apply Finset.sum_congr rfl
              intro rest _
              have hsum : (∑ x : Cube q, μ x * (restWeight q c kk rest *
                  ((1 - c kk / (q kk : ℝ)) *
                      Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                    + (c kk / (q kk : ℝ)) *
                      Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))))) =
                  restWeight q c kk rest *
                    ((1 - c kk / (q kk : ℝ)) *
                        ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                      + (c kk / (q kk : ℝ)) *
                        ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))) := by
                calc
                  ∑ x : Cube q, μ x * (restWeight q c kk rest *
                      ((1 - c kk / (q kk : ℝ)) *
                          Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                        + (c kk / (q kk : ℝ)) *
                          Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))))
                      = ∑ x : Cube q,
                          (((1 - c kk / (q kk : ℝ)) * restWeight q c kk rest) *
                              (μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest))))
                            + ((c kk / (q kk : ℝ)) * restWeight q c kk rest) *
                              (μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest))))) := by
                        apply Finset.sum_congr rfl
                        intro x _
                        ring
                  _ = ((1 - c kk / (q kk : ℝ)) * restWeight q c kk rest) *
                        ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                      + ((c kk / (q kk : ℝ)) * restWeight q c kk rest) *
                        ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest))) := by
                        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
                  _ = restWeight q c kk rest *
                      ((1 - c kk / (q kk : ℝ)) *
                          ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (false, rest)))
                        + (c kk / (q kk : ℝ)) *
                          ∑ x : Cube q, μ x * Φ (hybrid j k C w x ((boolEquiv kk).symm (true, rest)))) := by
                        ring
              exact hsum
    rw [hnext, hcur]
    apply Finset.sum_le_sum
    intro rest _
    have hp : 0 ≤ restWeight q c kk rest := by
      unfold restWeight
      apply Finset.prod_nonneg
      intro i _
      by_cases h : rest i
      · simp [h]
        have hcpos : (0 : ℝ) ≤ c i.1 := le_trans zero_le_one (hc i.1).1
        -- need c/q ≥0
        have hqpos : (0 : ℝ) < (q i.1 : ℝ) := by
          have := hq i.1
          exact_mod_cast (Nat.lt_of_lt_of_le (by decide : 0 < 2) this)
        exact div_nonneg hcpos (le_of_lt hqpos)
      · simp [h]
        have hqpos : (0 : ℝ) < (q i.1 : ℝ) := by
          have := hq i.1
          exact_mod_cast (Nat.lt_of_lt_of_le (by decide : 0 < 2) this)
        have hcpos : (0 : ℝ) ≤ c i.1 := le_trans zero_le_one (hc i.1).1
        have hle : c i.1 / (q i.1 : ℝ) ≤ 1 := by
          rw [div_le_one hqpos]
          exact (hc i.1).2
        linarith
    exact mul_le_mul_of_nonneg_left (hpoint rest) hp
  have hchain : E j.val ≤ E 0 := by
    have hiter : ∀ (m : ℕ) (k : ℕ), k + m ≤ j.val → E (k + m) ≤ E k := by
      intro m
      induction m with
      | zero =>
          intro k _
          rfl
      | succ m ih =>
          intro k hk'
          calc
            E (k + (m + 1)) = E ((k + m) + 1) := by ring_nf
            _ ≤ E (k + m) := hstep (k + m) (by omega)
            _ ≤ E k := ih k (by omega)
    have := hiter j.val 0 (by omega)
    simpa using this
  rw [← hEj, ← hE0]
  exact hchain


/-- The value of the distortion multiplier on the covered part of a fibre. -/
noncomputable def inWeight (α δ : ℝ) : ℝ :=
  if α ≤ δ then 0 else (α - δ) / (α * (1 - δ))

/-- Algebra of the covered part of one fibre. -/
theorem inWeight_card (q c α δ card : ℝ) (hq : 0 < q) (hδ0 : 0 ≤ δ) (hδ1 : δ < 1)
    (hc_eq : c = 1 / (1 - δ)) (hcard : card = α * q) :
    card * inWeight α δ = q * c * max 0 (α - δ) := by
  unfold inWeight
  by_cases hα : α ≤ δ
  · simp [hα, max_eq_right (sub_nonpos.mpr hα)]
  · have hαgt : δ < α := lt_of_not_ge hα
    have hαpos : 0 < α := lt_of_le_of_lt hδ0 hαgt
    have hmax : max 0 (α - δ) = α - δ := max_eq_right (le_of_lt (sub_pos.mpr hαgt))
    rw [if_neg hα, hmax, hcard, hc_eq]
    field_simp [ne_of_gt hq, ne_of_gt hαpos, (sub_pos.mpr hδ1).ne']

/-- The covered part of a fibre contributes `q * c * (alpha - delta)_+`. -/
theorem fiber_stage_sum {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (j : Fin n) (x : Cube q) :
    ∑ y : Fin (q j), stepWeight F c j (Cube.set x j y) *
        (if y ∈ fiberSet F j x then (1 : ℝ) else 0) =
      (q j : ℝ) * c j * max 0 (alpha F j x - delta c j) := by
  classical
  have hqj : 0 < q j := by have := hq j; omega
  have hqR : (q j : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hqj)
  have hcpos : 0 < c j := lt_of_lt_of_le zero_lt_one (hc j).1
  have hδ0 : 0 ≤ delta c j := delta_nonneg j (hc j).1
  have hδ1 : delta c j < 1 := delta_lt_one j hcpos
  have hc_eq : c j = 1 / (1 - delta c j) := (inv_one_sub_delta j hcpos).symm
  have hsum : ∀ y : Fin (q j),
      stepWeight F c j (Cube.set x j y) * (if y ∈ fiberSet F j x then (1 : ℝ) else 0) =
        if y ∈ fiberSet F j x then inWeight (alpha F j x) (delta c j) else 0 := by
    intro y
    rw [stepWeight_set]
    unfold inWeight
    by_cases hmem : y ∈ fiberSet F j x <;> simp [hmem]
  simp_rw [hsum]
  rw [Finset.sum_ite_mem_eq (fiberSet F j x)
    (fun _ => inWeight (alpha F j x) (delta c j))]
  rw [Finset.sum_const, nsmul_eq_mul]
  have hcard : ((fiberSet F j x).card : ℝ) = alpha F j x * (q j : ℝ) := by
    unfold alpha
    field_simp [hqR]
  exact inWeight_card (q j : ℝ) (c j) (alpha F j x) (delta c j)
    ((fiberSet F j x).card : ℝ) (by exact_mod_cast hqj) hδ0 hδ1 hc_eq hcard

/-- A point is covered by the stage-`j` boxes. -/
def StageCovers {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) : Prop :=
  Cube.get x j ∈ fiberSet F j x

noncomputable def stageIndicator {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n)
    (x : Cube q) : ℝ := by
  classical
  exact if StageCovers F j x then 1 else 0

theorem dist_stage_mass {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (j : Fin n) :
    ∑ x : Cube q, dist F c (j.val + 1) x * stageIndicator F j x =
      c j * ∑ x : Cube q, dist F c j.val x * max 0 (alpha F j x - delta c j) := by
  classical
  have hqj : 0 < q j := by have := hq j; omega
  have hqR : (q j : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hqj)
  let y0 : Fin (q j) := ⟨0, hqj⟩
  have hleft : ∑ x : Cube q, dist F c (j.val + 1) x * stageIndicator F j x =
      ∑ r : Rest q j, ∑ y : Fin (q j),
        dist F c (j.val + 1) ((restEquiv q j).symm (r, y)) *
          stageIndicator F j ((restEquiv q j).symm (r, y)) := by
    rw [sum_cube_eq_sum_rest q j (fun x => dist F c (j.val + 1) x * stageIndicator F j x)]
  have hright : ∑ x : Cube q, dist F c j.val x * max 0 (alpha F j x - delta c j) =
      ∑ r : Rest q j, ∑ y : Fin (q j),
        dist F c j.val ((restEquiv q j).symm (r, y)) *
          max 0 (alpha F j ((restEquiv q j).symm (r, y)) - delta c j) := by
    rw [sum_cube_eq_sum_rest q j (fun x => dist F c j.val x * max 0 (alpha F j x - delta c j))]
  rw [hleft, hright, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro r _
  have hinner : (∑ y : Fin (q j),
        dist F c (j.val + 1) ((restEquiv q j).symm (r, y)) *
          stageIndicator F j ((restEquiv q j).symm (r, y))) =
      ∑ y : Fin (q j),
        dist F c j.val ((restEquiv q j).symm (r, y0)) *
          (stepWeight F c j (Cube.set ((restEquiv q j).symm (r, y0)) j y) *
            (if y ∈ fiberSet F j ((restEquiv q j).symm (r, y0)) then (1 : ℝ) else 0)) := by
    apply Finset.sum_congr rfl
    intro y _
    have hset : Cube.set ((restEquiv q j).symm (r, y0)) j y =
        (restEquiv q j).symm (r, y) := restEquiv_symm_set q j r y0 y
    have hdist : dist F c j.val ((restEquiv q j).symm (r, y)) =
        dist F c j.val ((restEquiv q j).symm (r, y0)) := by
      rw [← hset]
      exact dist_invariant F c j.val (Nat.le_of_lt j.isLt) (by simp) _ _
    have hsetF : fiberSet F j ((restEquiv q j).symm (r, y)) =
        fiberSet F j ((restEquiv q j).symm (r, y0)) := by
      rw [← hset]
      exact fiberSet_set F j _ y
    have hstage : stageIndicator F j ((restEquiv q j).symm (r, y)) =
        if y ∈ fiberSet F j ((restEquiv q j).symm (r, y0)) then (1 : ℝ) else 0 := by
      unfold stageIndicator StageCovers
      rw [hsetF, restEquiv_symm_get q j r y]
      by_cases hmem : y ∈ fiberSet F j ((restEquiv q j).symm (r, y0)) <;> simp [hmem]
    have hsucc : dist F c (j.val + 1) ((restEquiv q j).symm (r, y)) =
        dist F c j.val ((restEquiv q j).symm (r, y)) *
          stepWeight F c j ((restEquiv q j).symm (r, y)) :=
      dist_succ F c j.isLt _
    rw [hsucc, hdist, hstage, ← hset]
    ring
  rw [hinner, Finset.mul_sum]
  have hfiber := fiber_stage_sum hq F c hc j ((restEquiv q j).symm (r, y0))
  -- factor out the constant distance
  have hsum2 : (∑ y : Fin (q j),
        dist F c j.val ((restEquiv q j).symm (r, y0)) *
          (stepWeight F c j (Cube.set ((restEquiv q j).symm (r, y0)) j y) *
            (if y ∈ fiberSet F j ((restEquiv q j).symm (r, y0)) then (1 : ℝ) else 0))) =
      dist F c j.val ((restEquiv q j).symm (r, y0)) *
        ∑ y : Fin (q j),
          stepWeight F c j (Cube.set ((restEquiv q j).symm (r, y0)) j y) *
            (if y ∈ fiberSet F j ((restEquiv q j).symm (r, y0)) then (1 : ℝ) else 0) := by
    rw [Finset.mul_sum]
  rw [hsum2, hfiber]
  have halpha : ∀ y : Fin (q j),
      alpha F j ((restEquiv q j).symm (r, y)) =
        alpha F j ((restEquiv q j).symm (r, y0)) := by
    intro y
    have hset : Cube.set ((restEquiv q j).symm (r, y0)) j y =
        (restEquiv q j).symm (r, y) := restEquiv_symm_set q j r y0 y
    rw [← hset]
    exact alpha_set F j ((restEquiv q j).symm (r, y0)) y
  have hdist_all : ∀ y : Fin (q j),
      dist F c j.val ((restEquiv q j).symm (r, y)) =
        dist F c j.val ((restEquiv q j).symm (r, y0)) := by
    intro y
    have hset : Cube.set ((restEquiv q j).symm (r, y0)) j y =
        (restEquiv q j).symm (r, y) := restEquiv_symm_set q j r y0 y
    rw [← hset]
    exact dist_invariant F c j.val (Nat.le_of_lt j.isLt) (by simp) _ _
  simp_rw [halpha, hdist_all]
  have hsumconst : (∑ y : Fin (q j),
      c j * (dist F c j.val ((restEquiv q j).symm (r, y0)) *
        max 0 (alpha F j ((restEquiv q j).symm (r, y0)) - delta c j))) =
      (q j : ℝ) * (c j * (dist F c j.val ((restEquiv q j).symm (r, y0)) *
        max 0 (alpha F j ((restEquiv q j).symm (r, y0)) - delta c j))) := by
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hsumconst]
  ring


theorem sum_fin_get_eq_list_sum {α : Type*} (G : List α) (f : α → ℝ) :
    (∑ i : Fin G.length, f (G.get i)) = (G.map f).sum := by
  induction G with
  | nil => simp
  | cons a l ih =>
      change (∑ i : Fin (l.length + 1), f ((a :: l).get i)) = (List.map f (a :: l)).sum
      rw [Fin.sum_univ_succ]
      simp [ih]

theorem list_sum_ite_eq_countP {α : Type*} (G : List α) (P : α → Prop) [DecidablePred P] :
    (G.map (fun a => if P a then (1 : ℝ) else 0)).sum =
      (G.countP (fun a => decide (P a)) : ℝ) := by
  induction G with
  | nil => simp
  | cons a l ih =>
      by_cases h : P a
      · simp [h, ih, List.countP_cons]
        ring
      · simp [h, ih, List.countP_cons]

theorem sum_fin_ite_eq_countP {α : Type*} (G : List α) (P : α → Prop) [DecidablePred P] :
    (∑ i : Fin G.length, if P (G.get i) then (1 : ℕ) else 0) =
      G.countP (fun a => decide (P a)) := by
  induction G with
  | nil => simp
  | cons a l ih =>
      change (∑ i : Fin (l.length + 1), if P ((a :: l).get i) then (1 : ℕ) else 0) =
        (a :: l).countP (fun a => decide (P a))
      rw [Fin.sum_univ_succ]
      simp only [List.get_cons_zero, List.get_cons_succ']
      rw [ih]
      rw [List.countP_cons]
      by_cases h : P a <;> simp [h]
      all_goals omega

theorem card_filter_get_eq_countP {α : Type*} (G : List α) (P : α → Prop) [DecidablePred P] :
    (Finset.univ.filter (fun i : Fin G.length => P (G.get i))).card =
      G.countP (fun a => decide (P a)) := by
  rw [Finset.card_filter]
  exact sum_fin_ite_eq_countP G P


theorem sum_fin_ite_real_eq_countP {α : Type*} (G : List α) (P : α → Prop) [DecidablePred P] :
    (∑ i : Fin G.length, if P (G.get i) then (1 : ℝ) else 0) =
      (G.countP (fun a => decide (P a)) : ℝ) := by
  rw [sum_fin_get_eq_list_sum G (fun a => if P a then (1 : ℝ) else 0)]
  exact list_sum_ite_eq_countP G P

theorem stage_count_le {q : Fin n → ℕ} (F : List (Box q)) (r : ℕ)
    (hAdm : Admissible r q F) (j : Fin n) (A : Finset (Fin n)) :
    (stageBoxes F j).countP (fun b => decide (b.dir.erase j ⊆ A)) ≤
      r * (2 ^ A.card - 1) := by
  classical
  let G := stageBoxes F j
  have hIsStage : ∀ b ∈ G, IsStage j b := by
    intro b hb
    have hb' : b ∈ F.filter (fun b => decide (IsStage j b)) := by
      simpa [G, stageBoxes] using hb
    exact of_decide_eq_true (List.mem_filter.mp hb' |>.2)
  have hcount_dir : ∀ T : Finset (Fin n),
      G.countP (fun b => decide (b.dir.erase j = T)) ≤ r := by
    intro T
    have hG : G = F.filter (fun b => decide (IsStage j b)) := by
      simp [G, stageBoxes]
    have hle : G.countP (fun b => decide (b.dir.erase j = T)) ≤
        F.countP (fun b => decide (b.dir = insert j T)) := by
      rw [hG, List.countP_filter]
      apply List.countP_mono_left
      intro b _ hbp
      have hbp' := hbp
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hbp'
      obtain ⟨hpred, hstage⟩ := hbp'
      have hj : j ∈ b.dir := hstage.1
      have hdir : b.dir = insert j (b.dir.erase j) := (Finset.insert_erase hj).symm
      rw [hdir, hpred]
      simp
    exact le_trans hle (hAdm.2 (insert j T))
  let active : Finset (Fin G.length) :=
    Finset.univ.filter (fun i => (G.get i).dir.erase j ⊆ A)
  have hactive : active.card = G.countP (fun b => decide (b.dir.erase j ⊆ A)) := by
    exact card_filter_get_eq_countP G (fun b => b.dir.erase j ⊆ A)
  let f : Fin G.length → Finset (Fin n) := fun i => (G.get i).dir.erase j
  have hfiber : ∀ T ∈ active.image f, (active.filter (fun i => f i = T)).card ≤ r := by
    intro T hT
    have hle1 : (active.filter (fun i => f i = T)).card ≤
        (Finset.univ.filter (fun i : Fin G.length => f i = T)).card := by
      apply Finset.card_le_card
      intro i hi
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      exact hi.2
    have hcard : (Finset.univ.filter (fun i : Fin G.length => f i = T)).card =
        G.countP (fun b => decide (b.dir.erase j = T)) := by
      exact card_filter_get_eq_countP G (fun b => b.dir.erase j = T)
    rw [hcard] at hle1
    exact le_trans hle1 (hcount_dir T)
  have himage_subset : active.image f ⊆ A.powerset.erase ∅ := by
    intro T hT
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hT
    have hi' := hi
    simp only [active, Finset.mem_filter, Finset.mem_univ, true_and] at hi'
    have hbG : G.get i ∈ G := List.get_mem G i
    have hbF : G.get i ∈ F := by
      have hmem : G.get i ∈ F.filter (fun b => decide (IsStage j b)) := by
        simpa [G, stageBoxes] using hbG
      exact (List.mem_filter.mp hmem).1
    have hstage := hIsStage (G.get i) hbG
    have hcard : 0 < ((G.get i).dir.erase j).card := by
      have hge2 : 2 ≤ (G.get i).dir.card := hAdm.1 _ hbF
      rw [Finset.card_erase_of_mem hstage.1]
      omega
    have hne : (G.get i).dir.erase j ≠ ∅ := by
      intro hzero
      rw [hzero] at hcard
      simp at hcard
    rw [Finset.mem_erase]
    refine ⟨hne, ?_⟩
    exact Finset.mem_powerset.mpr hi'
  have hcard_image : (active.image f).card ≤ 2 ^ A.card - 1 := by
    calc
      (active.image f).card ≤ (A.powerset.erase ∅).card := Finset.card_le_card himage_subset
      _ = 2 ^ A.card - 1 := by
        rw [Finset.card_erase_of_mem (Finset.mem_powerset.mpr (Finset.empty_subset A)),
          Finset.card_powerset]
  have hbound : active.card ≤ r * (2 ^ A.card - 1) := by
    rw [Finset.card_eq_sum_card_image f active]
    calc
      ∑ T ∈ active.image f, (active.filter (fun i => f i = T)).card
          ≤ ∑ T ∈ active.image f, r := by
            apply Finset.sum_le_sum
            intro T hT
            exact hfiber T hT
      _ = (active.image f).card * r := by
            rw [Finset.sum_const, nsmul_eq_mul]
            simp
      _ ≤ (2 ^ A.card - 1) * r := Nat.mul_le_mul_right r hcard_image
      _ = r * (2 ^ A.card - 1) := Nat.mul_comm _ _
  rw [← hactive]
  exact hbound


theorem K_eq_card (B : Fin n → Bool) (j : Fin n) :
    K B j = (Finset.univ.filter (fun i : Fin n => i.val < j.val ∧ B i = true)).card := by
  unfold K
  let s : Finset (Fin n) := Finset.univ.filter (fun i : Fin n => i < j)
  change (∑ i ∈ s, if B i then (1 : ℕ) else 0) =
    (Finset.univ.filter (fun i : Fin n => i.val < j.val ∧ B i = true)).card
  rw [← Finset.card_filter (fun i : Fin n => B i = true) s]
  congr 1
  ext i
  simp [s]

theorem prod_bool_indicator {α : Type*} [DecidableEq α] (T A : Finset α) (B : α → Bool)
    (h : ∀ i ∈ T, (i ∈ A ↔ B i = true)) :
    (∏ l : T, if B l.1 then (1 : ℝ) else 0) = if T ⊆ A then 1 else 0 := by
  classical
  by_cases hsub : T ⊆ A
  · rw [if_pos hsub]
    apply Finset.prod_eq_one
    intro l _
    have hBl : B l.1 = true := (h l.1 l.2).mp (hsub l.2)
    simp [hBl]
  · rw [if_neg hsub]
    have hex : ∃ l ∈ T, l ∉ A := by
      by_contra hnone
      apply hsub
      intro l hl
      by_contra hlA
      exact hnone ⟨l, hl, hlA⟩
    obtain ⟨l, hlT, hlA⟩ := hex
    have hBl : B l = false := by
      cases hb : B l
      · rfl
      · exfalso
        exact hlA ((h l hlT).mpr hb)
    apply Finset.prod_eq_zero (Finset.mem_univ (⟨l, hlT⟩ : T))
    simp [hBl]

theorem stage_reference_le {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (r : ℕ) (hAdm : Admissible r q F) (j : Fin n)
    (B : Fin n → Bool) :
    (∑ i : Fin (stageBoxes F j).length,
        (1 / (q j : ℝ)) *
          ∏ l : (((stageBoxes F j).get i).eraseDir j).dir,
            if B l.1 then (1 : ℝ) else 0)
      ≤ ((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ) := by
  classical
  set G := stageBoxes F j
  have hqj : 0 < q j := by have := hq j; omega
  have hqR : (0 : ℝ) < (q j : ℝ) := by exact_mod_cast hqj
  let A : Finset (Fin n) :=
    Finset.univ.filter (fun i : Fin n => i.val < j.val ∧ B i = true)
  have hK : K B j = A.card := K_eq_card B j
  have hIsStage : ∀ i : Fin G.length, IsStage j (G.get i) := by
    intro i
    have hmem : G.get i ∈ F.filter (fun b => decide (IsStage j b)) := by
      have hget : G.get i ∈ G := List.get_mem G i
      simpa [G, stageBoxes] using hget
    exact of_decide_eq_true (List.mem_filter.mp hmem).2
  have hTA : ∀ i : Fin G.length, ∀ l ∈ (G.get i).dir.erase j, (l ∈ A ↔ B l = true) := by
    intro i l hl
    have hstage := hIsStage i
    have hldir : l ∈ (G.get i).dir := Finset.mem_of_mem_erase hl
    have hle : l ≤ j := hstage.2 l hldir
    have hne : l ≠ j := (Finset.mem_erase.mp hl).1
    have hle' : l.val ≤ j.val := hle
    have hvalne : l.val ≠ j.val := by
      intro h
      exact hne (Fin.ext h)
    have hlt : l.val < j.val := Nat.lt_of_le_of_ne hle' hvalne
    constructor
    · intro hmem
      simp only [A, Finset.mem_filter, Finset.mem_univ, true_and] at hmem
      exact hmem.2
    · intro hB
      simp only [A, Finset.mem_filter, Finset.mem_univ, true_and]
      exact ⟨hlt, hB⟩
  have hprod : ∀ i : Fin G.length,
      (∏ l : (((G.get i).eraseDir j).dir), if B l.1 then (1 : ℝ) else 0) =
        if (G.get i).dir.erase j ⊆ A then (1 : ℝ) else 0 := by
    intro i
    let T := ((G.get i).eraseDir j).dir
    have hTA' : ∀ l ∈ T, (l ∈ A ↔ B l = true) := by
      intro l hl
      exact hTA i l (by simpa [Box.eraseDir, T] using hl)
    have hTeq : T = (G.get i).dir.erase j := rfl
    change (∏ l : T, if B l.1 then (1 : ℝ) else 0) = if T ⊆ A then (1 : ℝ) else 0
    classical
    by_cases hsub : T ⊆ A
    · rw [if_pos hsub]
      apply Finset.prod_eq_one
      intro l _
      have hBl : B l.1 = true := (hTA' l.1 l.2).mp (hsub l.2)
      simp [hBl]
    · rw [if_neg hsub]
      have hex : ∃ l ∈ T, l ∉ A := by
        by_contra hnone
        apply hsub
        intro l hl
        by_contra hlA
        exact hnone ⟨l, hl, hlA⟩
      obtain ⟨l, hlT, hlA⟩ := hex
      have hBl : B l = false := by
        cases hb : B l
        · rfl
        · exfalso
          exact hlA ((hTA' l hlT).mpr hb)
      apply Finset.prod_eq_zero (Finset.mem_univ (⟨l, hlT⟩ : T))
      simp [hBl]
  calc
    (∑ i : Fin G.length,
        (1 / (q j : ℝ)) *
          ∏ l : (((G.get i).eraseDir j).dir),
            if B l.1 then (1 : ℝ) else 0)
        = (1 / (q j : ℝ)) * ∑ i : Fin G.length,
            (if (G.get i).dir.erase j ⊆ A then (1 : ℝ) else 0) := by
          simp_rw [hprod]
          rw [Finset.mul_sum]
    _ = (1 / (q j : ℝ)) *
          (G.countP (fun b => decide (b.dir.erase j ⊆ A)) : ℝ) := by
          congr 1
          exact sum_fin_ite_real_eq_countP G (fun b => b.dir.erase j ⊆ A)
    _ ≤ (1 / (q j : ℝ)) * (r * (2 ^ A.card - 1) : ℕ) := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          exact_mod_cast stage_count_le F r hAdm j A
    _ = ((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ) := by
          rw [hK]
          have hpow : ((2 ^ A.card - 1 : ℕ) : ℝ) = (2 : ℝ) ^ A.card - 1 := by
            rw [Nat.cast_sub (Nat.one_le_pow A.card 2 (by norm_num))]
            simp
          rw [Nat.cast_mul, hpow]
          field_simp [ne_of_gt hqR]


theorem box_containsCube_set_stage_imp {q : Fin n → ℕ} {j : Fin n} {b : Box q}
    (hstage : IsStage j b) (x : Cube q) (y : Fin (q j))
    (h : b.ContainsCube (Cube.set x j y)) :
    (b.eraseDir j).ContainsCube x ∧ b.val j hstage.1 = y := by
  constructor
  · intro i hi
    have hdir : i ∈ b.dir := Finset.mem_of_mem_erase hi
    have hine : i ≠ j := (Finset.mem_erase.mp hi).1
    have hval := h i hdir
    simpa [Cube.val_set_of_ne x j y i hine, Box.eraseDir] using hval
  · apply Fin.ext
    have hval := h j hstage.1
    have hsetself : (Cube.set x j y).1 j = y.val := by
      simp [Cube.set, Function.update]
    rw [hsetself] at hval
    exact hval.symm

noncomputable def activeIndices {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n)
    (x : Cube q) : Finset (Fin (stageBoxes F j).length) := by
  classical
  exact Finset.univ.filter (fun i =>
    ((stageBoxes F j).get i).eraseDir j |>.ContainsCube x)

theorem comp_lhs_eq {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) :
    (∑ i : Fin (stageBoxes F j).length,
        (1 / (q j : ℝ)) *
          (if ((stageBoxes F j).get i).eraseDir j |>.ContainsCube x
            then (1 : ℝ) else 0))
      = ((activeIndices F j x).card : ℝ) / (q j : ℝ) := by
  classical
  have hsum : (∑ i : Fin (stageBoxes F j).length,
        (if ((stageBoxes F j).get i).eraseDir j |>.ContainsCube x
          then (1 : ℝ) else 0)) = ((activeIndices F j x).card : ℝ) := by
    have h2 : (activeIndices F j x).card =
        (stageBoxes F j).countP (fun b => decide (((b.eraseDir j).ContainsCube x))) := by
      unfold activeIndices
      exact card_filter_get_eq_countP (stageBoxes F j) (fun b => ((b.eraseDir j).ContainsCube x))
    rw [sum_fin_ite_real_eq_countP (stageBoxes F j)
      (fun b => ((b.eraseDir j).ContainsCube x)), h2]
  rw [← Finset.mul_sum, hsum]
  ring

theorem alpha_le_active {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) (x : Cube q) :
    alpha F j x ≤ ((activeIndices F j x).card : ℝ) / (q j : ℝ) := by
  classical
  let G := stageBoxes F j
  have hIsStage : ∀ i : Fin G.length, IsStage j (G.get i) := by
    intro i
    have hget : G.get i ∈ G := List.get_mem G i
    have hmem : G.get i ∈ F.filter (fun b => decide (IsStage j b)) := by
      simpa [G, stageBoxes] using hget
    exact of_decide_eq_true (List.mem_filter.mp hmem).2
  let value : Fin G.length → Fin (q j) := fun i => (G.get i).val j (hIsStage i).1
  have hsub : fiberSet F j x ⊆ (activeIndices F j x).image value := by
    intro y hy
    unfold fiberSet at hy
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hy
    obtain ⟨b, hbF, hbStage, hbCont⟩ := hy
    have hbG : b ∈ G := by
      have hmem : b ∈ F.filter (fun b => decide (IsStage j b)) := by
        apply List.mem_filter.mpr
        exact ⟨hbF, by simpa using hbStage⟩
      simpa [G, stageBoxes] using hmem
    obtain ⟨i, hi⟩ := List.mem_iff_get.mp hbG
    have hkey := box_containsCube_set_stage_imp hbStage x y hbCont
    refine Finset.mem_image.mpr ⟨i, ?_, ?_⟩
    · simp only [activeIndices, Finset.mem_filter, Finset.mem_univ, true_and]
      rw [hi]
      exact hkey.1
    · have hv := hkey.2
      subst b
      simp only [value]
      simpa using hv
  have hcard : (fiberSet F j x).card ≤ (activeIndices F j x).card := by
    calc
      (fiberSet F j x).card ≤ ((activeIndices F j x).image value).card :=
        Finset.card_le_card hsub
      _ ≤ (activeIndices F j x).card := Finset.card_image_le
  unfold alpha
  have hcardR : ((fiberSet F j x).card : ℝ) ≤ ((activeIndices F j x).card : ℝ) := by
    exact_mod_cast hcard
  exact div_le_div_of_nonneg_right hcardR (by positivity)


theorem bernWeight_nonneg {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ))
    (B : Fin n → Bool) : 0 ≤ bernWeight q c B := by
  unfold bernWeight
  apply Finset.prod_nonneg
  intro i _
  have hqpos : (0 : ℝ) < (q i : ℝ) := by
    have := hq i
    exact_mod_cast (Nat.lt_of_lt_of_le (by decide : 0 < 2) this)
  by_cases h : B i
  · simp [h]
    exact div_nonneg (le_trans zero_le_one (hc i).1) (le_of_lt hqpos)
  · simp [h]
    have hle : c i / (q i : ℝ) ≤ 1 := by
      rw [div_le_one hqpos]
      exact (hc i).2
    linarith


theorem posPart_monotone (δ : ℝ) : Monotone (fun t : ℝ => max 0 (t - δ)) := by
  intro a b hab
  exact max_le_max le_rfl (by linarith)

theorem posPart_chord (δ W A t : ℝ) (hA : 0 ≤ A) (ht0 : 0 ≤ t) (htA : t ≤ A) :
    max 0 (W + t - δ) ≤
      (1 - t / A) * max 0 (W - δ) + (t / A) * max 0 (W + A - δ) := by
  by_cases hA0 : A = 0
  · have ht : t = 0 := le_antisymm (by simpa [hA0] using htA) ht0
    subst hA0
    subst ht
    simp
  · have hApos : 0 < A := lt_of_le_of_ne hA (Ne.symm hA0)
    by_cases h1 : W + A ≤ δ
    · have hWt : W + t - δ ≤ 0 := by linarith
      have hW : W - δ ≤ 0 := by linarith
      have hWA : W + A - δ ≤ 0 := by linarith
      rw [max_eq_left hWt, max_eq_left hW, max_eq_left hWA]
      norm_num
    · have h2 : δ < W + A := lt_of_not_ge h1
      by_cases h3 : δ ≤ W
      · have hWt : 0 ≤ W + t - δ := by linarith
        have hW : 0 ≤ W - δ := by linarith
        have hWA : 0 ≤ W + A - δ := by linarith
        rw [max_eq_right hWt, max_eq_right hW, max_eq_right hWA]
        field_simp [ne_of_gt hApos]
        linarith
      · have hWlt : W < δ := lt_of_not_ge h3
        have hW0 : max 0 (W - δ) = 0 := max_eq_left (by linarith)
        have hWApos : 0 < W + A - δ := by linarith
        have hRnonneg : 0 ≤ (t / A) * (W + A - δ) := by
          have : 0 ≤ t / A := div_nonneg ht0 (le_of_lt hApos)
          exact mul_nonneg this (le_of_lt hWApos)
        have hmul : (A - t) * (W - δ) ≤ 0 :=
          mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)
        have hineq : W + t - δ ≤ (t / A) * (W + A - δ) := by
          have hrhs : (t / A) * (W + A - δ) = t * (W + A - δ) / A := by ring
          rw [hrhs, le_div_iff₀ hApos]
          nlinarith [hmul]
        have hmaxWA : max 0 (W + A - δ) = W + A - δ := max_eq_right (le_of_lt hWApos)
        rw [hW0, hmaxWA, mul_zero, zero_add]
        exact max_le hRnonneg hineq


theorem stage_contribution_bound {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (r : ℕ) (hr : 1 ≤ r) (hAdm : Admissible r q F)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (j : Fin n) :
    c j * ∑ x : Cube q, dist F c j.val x * max 0 (alpha F j x - delta c j) ≤
      c j * ∑ B : Fin n → Bool, bernWeight q c B *
        max 0 (((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ) - delta c j) := by
  classical
  let G := stageBoxes F j
  let w : Fin G.length → ℝ := fun _ => 1 / (q j : ℝ)
  let δ := delta c j
  let Φ : ℝ → ℝ := fun t => max 0 (t - δ)
  have hqj : 0 < q j := by have := hq j; omega
  have hqR : (0 : ℝ) < (q j : ℝ) := by exact_mod_cast hqj
  have hμnonneg : ∀ x : Cube q, 0 ≤ dist F c j.val x :=
    dist_nonneg hq F c hc j.val (Nat.le_of_lt j.isLt)
  have hμsum : ∑ x : Cube q, dist F c j.val x = 1 :=
    dist_sum_one hq F c hc j.val (Nat.le_of_lt j.isLt)
  have hcond : ∀ (k : Fin n), k.val < j.val → ∀ (f : Cube q → ℝ),
      DependsBelow k.val f → (∀ x, 0 ≤ f x) → ∀ y : Fin (q k),
      ∑ x : Cube q, dist F c j.val x * (if Cube.get x k = y then f x else 0) ≤
        (c k / (q k : ℝ)) * ∑ x : Cube q, dist F c j.val x * f x := by
    intro k hk f hf hf0 y
    exact dist_cond_le hq F c hc (Nat.le_of_lt j.isLt) k hk f hf hf0 y
  have hIsStage : ∀ i : Fin G.length, IsStage j (G.get i) := by
    intro i
    have hget : G.get i ∈ G := List.get_mem G i
    have hmem : G.get i ∈ F.filter (fun b => decide (IsStage j b)) := by
      simpa [G, stageBoxes] using hget
    exact of_decide_eq_true (List.mem_filter.mp hmem).2
  have hC : ∀ i : Fin G.length, IsStage j (G.get i) := hIsStage
  have hw : ∀ i : Fin G.length, 0 ≤ w i := by
    intro i
    simp only [w]
    positivity
  have hcomp := comparison_stage (q := q) (μ := dist F c j.val) hq hμnonneg hμsum j
    (C := G.get) hC (w := w) hw c hc hcond Φ
    (posPart_monotone δ) (posPart_chord δ)
  have hcomp_lhs : ∀ x : Cube q,
      (∑ i : Fin G.length, w i *
        (if (G.get i).eraseDir j |>.ContainsCube x then (1 : ℝ) else 0)) =
        ((activeIndices F j x).card : ℝ) / (q j : ℝ) := by
    intro x
    simpa [w] using comp_lhs_eq F j x
  have h1 : ∑ x : Cube q, dist F c j.val x * Φ (alpha F j x) ≤
      ∑ x : Cube q, dist F c j.val x *
        Φ ((activeIndices F j x).card / (q j : ℝ)) := by
    apply Finset.sum_le_sum
    intro x _
    apply mul_le_mul_of_nonneg_left _ (hμnonneg x)
    exact (posPart_monotone δ) (alpha_le_active F j x)
  have h2 : ∑ x : Cube q, dist F c j.val x *
        Φ ((activeIndices F j x).card / (q j : ℝ)) ≤
      ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (∑ i : Fin G.length, w i *
          ∏ l : ((G.get i).eraseDir j).dir, if B l.1 then (1 : ℝ) else 0) := by
    have hcomp' := hcomp
    simp_rw [hcomp_lhs] at hcomp'
    simpa [Φ] using hcomp'
  have h3 : ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (∑ i : Fin G.length, w i *
          ∏ l : ((G.get i).eraseDir j).dir, if B l.1 then (1 : ℝ) else 0) ≤
      ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ)) := by
    apply Finset.sum_le_sum
    intro B _
    apply mul_le_mul_of_nonneg_left _ (bernWeight_nonneg hq c hc B)
    apply (posPart_monotone δ)
    have href := stage_reference_le hq F r hAdm j B
    simpa [w, G] using href
  have hcomb : ∑ x : Cube q, dist F c j.val x * Φ (alpha F j x) ≤
      ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ)) :=
    le_trans h1 (le_trans h2 h3)
  have hcj : 0 ≤ c j := le_trans zero_le_one (hc j).1
  calc
    c j * ∑ x : Cube q, dist F c j.val x * max 0 (alpha F j x - delta c j)
        = c j * ∑ x : Cube q, dist F c j.val x * Φ (alpha F j x) := by
          simp [Φ, δ]
    _ ≤ c j * ∑ B : Fin n → Bool, bernWeight q c B *
          Φ (((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ)) :=
          mul_le_mul_of_nonneg_left hcomb hcj
    _ = c j * ∑ B : Fin n → Bool, bernWeight q c B *
          max 0 (((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ) - delta c j) := by
          simp [Φ, δ]


theorem stageIndicator_nonneg {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n)
    (x : Cube q) : 0 ≤ stageIndicator F j x := by
  unfold stageIndicator
  split_ifs <;> norm_num

theorem stageIndicator_dependsBelow {q : Fin n → ℕ} (F : List (Box q)) (j : Fin n) :
    DependsBelow (j.val + 1) (fun x : Cube q => stageIndicator F j x) := by
  intro i hi x z
  have hji : j < i := by
    have hval : j.val < i.val := by
      have := hi
      omega
    exact hval
  have hfs : fiberSet F j (Cube.set x i z) = fiberSet F j x :=
    fiberSet_set_of_gt F hji x z
  unfold stageIndicator StageCovers
  beta_reduce
  rw [hfs, Cube.get_set_of_ne x i z j (ne_of_lt hji)]

theorem cover_stageIndicator_ge_one {q : Fin n → ℕ} (F : List (Box q))
    (hF : Covers q F) (hdir : ∀ b ∈ F, b.dir.Nonempty) (x : Cube q) :
    1 ≤ ∑ j : Fin n, stageIndicator F j x := by
  classical
  have hcov := hF ((pointEquiv q).symm x)
  obtain ⟨b, hbF, hbContains⟩ := hcov
  have hbCube : b.ContainsCube x := (Box.containsCube_iff b x).mp hbContains
  let j : Fin n := b.dir.max' (hdir b hbF)
  have hjmem : j ∈ b.dir := by
    simpa [j] using Finset.max'_mem (s := b.dir) (H := hdir b hbF)
  have hjle : ∀ i ∈ b.dir, i ≤ j := by
    intro i hi
    have := Finset.le_max' (s := b.dir) i hi
    simpa [j] using this
  have hstage : IsStage j b := ⟨hjmem, hjle⟩
  have hxstage : StageCovers F j x := by
    unfold StageCovers
    simp only [fiberSet, Finset.mem_filter, Finset.mem_univ, true_and]
    refine ⟨b, hbF, hstage, ?_⟩
    rw [Cube.set_get]
    exact hbCube
  have hind : stageIndicator F j x = 1 := by
    unfold stageIndicator
    simp [hxstage]
  calc
    1 = stageIndicator F j x := hind.symm
    _ ≤ ∑ j' : Fin n, stageIndicator F j' x := by
          have hle := Finset.single_le_sum (s := Finset.univ)
            (f := fun j' : Fin n => stageIndicator F j' x)
            (fun j' _ => stageIndicator_nonneg F j' x) (Finset.mem_univ j)
          simpa using hle

theorem one_le_sum_stage_mass {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (hF : Covers q F) (hdir : ∀ b ∈ F, b.dir.Nonempty)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) :
    1 ≤ ∑ j : Fin n, c j * ∑ x : Cube q, dist F c j.val x *
      max 0 (alpha F j x - delta c j) := by
  classical
  have hμn_nonneg : ∀ x : Cube q, 0 ≤ dist F c n x :=
    dist_nonneg hq F c hc n (le_refl n)
  have hμn_sum : ∑ x : Cube q, dist F c n x = 1 :=
    dist_sum_one hq F c hc n (le_refl n)
  have hstep1 : 1 ≤ ∑ x : Cube q, dist F c n x * ∑ j : Fin n, stageIndicator F j x := by
    rw [← hμn_sum]
    apply Finset.sum_le_sum
    intro x _
    conv_lhs => rw [← mul_one (dist F c n x)]
    exact mul_le_mul_of_nonneg_left (cover_stageIndicator_ge_one F hF hdir x) (hμn_nonneg x)
  calc
    1 ≤ ∑ x : Cube q, dist F c n x * ∑ j : Fin n, stageIndicator F j x := hstep1
    _ = ∑ x : Cube q, ∑ j : Fin n, dist F c n x * stageIndicator F j x := by
          apply Finset.sum_congr rfl
          intro x _
          rw [Finset.mul_sum]
    _ = ∑ j : Fin n, ∑ x : Cube q, dist F c n x * stageIndicator F j x := by
          rw [Finset.sum_comm]
    _ = ∑ j : Fin n, ∑ x : Cube q, dist F c (j.val + 1) x * stageIndicator F j x := by
          apply Finset.sum_congr rfl
          intro j _
          exact dist_marginal hq F c hc (j.val + 1) n (Nat.succ_le_of_lt j.isLt)
            (le_refl n) (fun x => stageIndicator F j x) (stageIndicator_dependsBelow F j)
    _ = ∑ j : Fin n, c j * ∑ x : Cube q, dist F c j.val x *
          max 0 (alpha F j x - delta c j) := by
          apply Finset.sum_congr rfl
          intro j _
          exact dist_stage_mass hq F c hc j


theorem scal_statement_proof
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (q : Fin n → ℕ) (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (hF : Covers q F) (hAdm : Admissible r q F)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) :
    1 ≤ U q r c := by
  have hdir : ∀ b ∈ F, b.dir.Nonempty := by
    intro b hb
    have h2 : 2 ≤ b.dir.card := hAdm.1 b hb
    exact Finset.card_pos.mp (by omega)
  have h1 := one_le_sum_stage_mass hq F hF hdir c hc
  have h2 : ∑ j : Fin n, c j * ∑ x : Cube q, dist F c j.val x *
        max 0 (alpha F j x - delta c j) ≤
      ∑ j : Fin n, c j * ∑ B : Fin n → Bool, bernWeight q c B *
        max 0 (((r : ℝ) * ((2 : ℝ) ^ (K B j) - 1)) / (q j : ℝ) - delta c j) := by
    apply Finset.sum_le_sum
    intro j _
    exact stage_contribution_bound hq F r hr hAdm c hc j
  exact le_trans h1 h2



theorem stage_count_le_full {q : Fin n → ℕ} (F : List (Box q)) (r : ℕ)
    (hAdm : AdmissibleFull r q F) (j : Fin n) (A : Finset (Fin n)) :
    (stageBoxes F j).countP (fun b => decide (b.dir.erase j ⊆ A)) ≤
      r * 2 ^ A.card := by
  classical
  let G := stageBoxes F j
  have hIsStage : ∀ b ∈ G, IsStage j b := by
    intro b hb
    have hb' : b ∈ F.filter (fun b => decide (IsStage j b)) := by
      simpa [G, stageBoxes] using hb
    exact of_decide_eq_true (List.mem_filter.mp hb' |>.2)
  have hcount_dir : ∀ T : Finset (Fin n),
      G.countP (fun b => decide (b.dir.erase j = T)) ≤ r := by
    intro T
    have hG : G = F.filter (fun b => decide (IsStage j b)) := by
      simp [G, stageBoxes]
    have hle : G.countP (fun b => decide (b.dir.erase j = T)) ≤
        F.countP (fun b => decide (b.dir = insert j T)) := by
      rw [hG, List.countP_filter]
      apply List.countP_mono_left
      intro b _ hbp
      have hbp' := hbp
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hbp'
      obtain ⟨hpred, hstage⟩ := hbp'
      have hj : j ∈ b.dir := hstage.1
      have hdir : b.dir = insert j (b.dir.erase j) := (Finset.insert_erase hj).symm
      rw [hdir, hpred]
      simp
    exact le_trans hle (hAdm.2 (insert j T))
  let active : Finset (Fin G.length) :=
    Finset.univ.filter (fun i => (G.get i).dir.erase j ⊆ A)
  have hactive : active.card = G.countP (fun b => decide (b.dir.erase j ⊆ A)) := by
    exact card_filter_get_eq_countP G (fun b => b.dir.erase j ⊆ A)
  let f : Fin G.length → Finset (Fin n) := fun i => (G.get i).dir.erase j
  have hfiber : ∀ T ∈ active.image f, (active.filter (fun i => f i = T)).card ≤ r := by
    intro T hT
    have hle1 : (active.filter (fun i => f i = T)).card ≤
        (Finset.univ.filter (fun i : Fin G.length => f i = T)).card := by
      apply Finset.card_le_card
      intro i hi
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      exact hi.2
    have hcard : (Finset.univ.filter (fun i : Fin G.length => f i = T)).card =
        G.countP (fun b => decide (b.dir.erase j = T)) := by
      exact card_filter_get_eq_countP G (fun b => b.dir.erase j = T)
    rw [hcard] at hle1
    exact le_trans hle1 (hcount_dir T)
  have himage_subset : active.image f ⊆ A.powerset := by
    intro T hT
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hT
    have hi' := hi
    simp only [active, Finset.mem_filter, Finset.mem_univ, true_and] at hi'
    exact Finset.mem_powerset.mpr hi'
  have hcard_image : (active.image f).card ≤ 2 ^ A.card := by
    calc
      (active.image f).card ≤ A.powerset.card := Finset.card_le_card himage_subset
      _ = 2 ^ A.card := Finset.card_powerset A
  have hbound : active.card ≤ r * 2 ^ A.card := by
    rw [Finset.card_eq_sum_card_image f active]
    calc
      ∑ T ∈ active.image f, (active.filter (fun i => f i = T)).card
          ≤ ∑ T ∈ active.image f, r := by
            apply Finset.sum_le_sum
            intro T hT
            exact hfiber T hT
      _ = (active.image f).card * r := by
            rw [Finset.sum_const, nsmul_eq_mul]
            simp
      _ ≤ (2 ^ A.card) * r := Nat.mul_le_mul_right r hcard_image
      _ = r * 2 ^ A.card := Nat.mul_comm _ _
  rw [← hactive]
  exact hbound

theorem stage_reference_le_full {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (r : ℕ) (hAdm : AdmissibleFull r q F) (j : Fin n)
    (B : Fin n → Bool) :
    (∑ i : Fin (stageBoxes F j).length,
        (1 / (q j : ℝ)) *
          ∏ l : (((stageBoxes F j).get i).eraseDir j).dir,
            if B l.1 then (1 : ℝ) else 0)
      ≤ ((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ) := by
  classical
  set G := stageBoxes F j
  have hqj : 0 < q j := by have := hq j; omega
  have hqR : (0 : ℝ) < (q j : ℝ) := by exact_mod_cast hqj
  let A : Finset (Fin n) :=
    Finset.univ.filter (fun i : Fin n => i.val < j.val ∧ B i = true)
  have hK : K B j = A.card := K_eq_card B j
  have hIsStage : ∀ i : Fin G.length, IsStage j (G.get i) := by
    intro i
    have hmem : G.get i ∈ F.filter (fun b => decide (IsStage j b)) := by
      have hget : G.get i ∈ G := List.get_mem G i
      simpa [G, stageBoxes] using hget
    exact of_decide_eq_true (List.mem_filter.mp hmem).2
  have hTA : ∀ i : Fin G.length, ∀ l ∈ (G.get i).dir.erase j, (l ∈ A ↔ B l = true) := by
    intro i l hl
    have hstage := hIsStage i
    have hldir : l ∈ (G.get i).dir := Finset.mem_of_mem_erase hl
    have hle : l ≤ j := hstage.2 l hldir
    have hne : l ≠ j := (Finset.mem_erase.mp hl).1
    have hle' : l.val ≤ j.val := hle
    have hvalne : l.val ≠ j.val := by
      intro h
      exact hne (Fin.ext h)
    have hlt : l.val < j.val := Nat.lt_of_le_of_ne hle' hvalne
    constructor
    · intro hmem
      simp only [A, Finset.mem_filter, Finset.mem_univ, true_and] at hmem
      exact hmem.2
    · intro hB
      simp only [A, Finset.mem_filter, Finset.mem_univ, true_and]
      exact ⟨hlt, hB⟩
  have hprod : ∀ i : Fin G.length,
      (∏ l : (((G.get i).eraseDir j).dir), if B l.1 then (1 : ℝ) else 0) =
        if (G.get i).dir.erase j ⊆ A then (1 : ℝ) else 0 := by
    intro i
    let T := ((G.get i).eraseDir j).dir
    have hTA' : ∀ l ∈ T, (l ∈ A ↔ B l = true) := by
      intro l hl
      exact hTA i l (by simpa [Box.eraseDir, T] using hl)
    change (∏ l : T, if B l.1 then (1 : ℝ) else 0) = if T ⊆ A then (1 : ℝ) else 0
    classical
    by_cases hsub : T ⊆ A
    · rw [if_pos hsub]
      apply Finset.prod_eq_one
      intro l _
      have hBl : B l.1 = true := (hTA' l.1 l.2).mp (hsub l.2)
      simp [hBl]
    · rw [if_neg hsub]
      have hex : ∃ l ∈ T, l ∉ A := by
        by_contra hnone
        apply hsub
        intro l hl
        by_contra hlA
        exact hnone ⟨l, hl, hlA⟩
      obtain ⟨l, hlT, hlA⟩ := hex
      have hBl : B l = false := by
        cases hb : B l
        · rfl
        · exfalso
          exact hlA ((hTA' l hlT).mpr hb)
      apply Finset.prod_eq_zero (Finset.mem_univ (⟨l, hlT⟩ : T))
      simp [hBl]
  calc
    (∑ i : Fin G.length,
        (1 / (q j : ℝ)) *
          ∏ l : (((G.get i).eraseDir j).dir),
            if B l.1 then (1 : ℝ) else 0)
        = (1 / (q j : ℝ)) * ∑ i : Fin G.length,
            (if (G.get i).dir.erase j ⊆ A then (1 : ℝ) else 0) := by
          simp_rw [hprod]
          rw [Finset.mul_sum]
    _ = (1 / (q j : ℝ)) *
          (G.countP (fun b => decide (b.dir.erase j ⊆ A)) : ℝ) := by
          congr 1
          exact sum_fin_ite_real_eq_countP G (fun b => b.dir.erase j ⊆ A)
    _ ≤ (1 / (q j : ℝ)) * (r * 2 ^ A.card : ℕ) := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          exact_mod_cast stage_count_le_full F r hAdm j A
    _ = ((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ) := by
          rw [hK, Nat.cast_mul]
          simp
          field_simp [ne_of_gt hqR]


theorem stage_contribution_bound_full {q : Fin n → ℕ} (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (r : ℕ) (hr : 1 ≤ r) (hAdm : AdmissibleFull r q F)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) (j : Fin n) :
    c j * ∑ x : Cube q, dist F c j.val x * max 0 (alpha F j x - delta c j) ≤
      c j * ∑ B : Fin n → Bool, bernWeight q c B *
        max 0 (((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ) - delta c j) := by
  classical
  let G := stageBoxes F j
  let w : Fin G.length → ℝ := fun _ => 1 / (q j : ℝ)
  let δ := delta c j
  let Φ : ℝ → ℝ := fun t => max 0 (t - δ)
  have hqj : 0 < q j := by have := hq j; omega
  have hqR : (0 : ℝ) < (q j : ℝ) := by exact_mod_cast hqj
  have hμnonneg : ∀ x : Cube q, 0 ≤ dist F c j.val x :=
    dist_nonneg hq F c hc j.val (Nat.le_of_lt j.isLt)
  have hμsum : ∑ x : Cube q, dist F c j.val x = 1 :=
    dist_sum_one hq F c hc j.val (Nat.le_of_lt j.isLt)
  have hcond : ∀ (k : Fin n), k.val < j.val → ∀ (f : Cube q → ℝ),
      DependsBelow k.val f → (∀ x, 0 ≤ f x) → ∀ y : Fin (q k),
      ∑ x : Cube q, dist F c j.val x * (if Cube.get x k = y then f x else 0) ≤
        (c k / (q k : ℝ)) * ∑ x : Cube q, dist F c j.val x * f x := by
    intro k hk f hf hf0 y
    exact dist_cond_le hq F c hc (Nat.le_of_lt j.isLt) k hk f hf hf0 y
  have hIsStage : ∀ i : Fin G.length, IsStage j (G.get i) := by
    intro i
    have hget : G.get i ∈ G := List.get_mem G i
    have hmem : G.get i ∈ F.filter (fun b => decide (IsStage j b)) := by
      simpa [G, stageBoxes] using hget
    exact of_decide_eq_true (List.mem_filter.mp hmem).2
  have hC : ∀ i : Fin G.length, IsStage j (G.get i) := hIsStage
  have hw : ∀ i : Fin G.length, 0 ≤ w i := by
    intro i
    simp only [w]
    positivity
  have hcomp := comparison_stage (q := q) (μ := dist F c j.val) hq hμnonneg hμsum j
    (C := G.get) hC (w := w) hw c hc hcond Φ
    (posPart_monotone δ) (posPart_chord δ)
  have hcomp_lhs : ∀ x : Cube q,
      (∑ i : Fin G.length, w i *
        (if (G.get i).eraseDir j |>.ContainsCube x then (1 : ℝ) else 0)) =
        ((activeIndices F j x).card : ℝ) / (q j : ℝ) := by
    intro x
    simpa [w] using comp_lhs_eq F j x
  have h1 : ∑ x : Cube q, dist F c j.val x * Φ (alpha F j x) ≤
      ∑ x : Cube q, dist F c j.val x *
        Φ ((activeIndices F j x).card / (q j : ℝ)) := by
    apply Finset.sum_le_sum
    intro x _
    apply mul_le_mul_of_nonneg_left _ (hμnonneg x)
    exact (posPart_monotone δ) (alpha_le_active F j x)
  have h2 : ∑ x : Cube q, dist F c j.val x *
        Φ ((activeIndices F j x).card / (q j : ℝ)) ≤
      ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (∑ i : Fin G.length, w i *
          ∏ l : ((G.get i).eraseDir j).dir, if B l.1 then (1 : ℝ) else 0) := by
    have hcomp' := hcomp
    simp_rw [hcomp_lhs] at hcomp'
    simpa [Φ] using hcomp'
  have h3 : ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (∑ i : Fin G.length, w i *
          ∏ l : ((G.get i).eraseDir j).dir, if B l.1 then (1 : ℝ) else 0) ≤
      ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ)) := by
    apply Finset.sum_le_sum
    intro B _
    apply mul_le_mul_of_nonneg_left _ (bernWeight_nonneg hq c hc B)
    apply (posPart_monotone δ)
    have href := stage_reference_le_full hq F r hAdm j B
    simpa [w, G] using href
  have hcomb : ∑ x : Cube q, dist F c j.val x * Φ (alpha F j x) ≤
      ∑ B : Fin n → Bool, bernWeight q c B *
        Φ (((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ)) :=
    le_trans h1 (le_trans h2 h3)
  have hcj : 0 ≤ c j := le_trans zero_le_one (hc j).1
  calc
    c j * ∑ x : Cube q, dist F c j.val x * max 0 (alpha F j x - delta c j)
        = c j * ∑ x : Cube q, dist F c j.val x * Φ (alpha F j x) := by
          simp [Φ, δ]
    _ ≤ c j * ∑ B : Fin n → Bool, bernWeight q c B *
          Φ (((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ)) :=
          mul_le_mul_of_nonneg_left hcomb hcj
    _ = c j * ∑ B : Fin n → Bool, bernWeight q c B *
          max 0 (((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ) - delta c j) := by
          simp [Φ, δ]



theorem scal_full_statement_proof
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (q : Fin n → ℕ) (hq : ∀ i, 2 ≤ q i)
    (F : List (Box q)) (hF : Covers q F) (hAdm : AdmissibleFull r q F)
    (c : Fin n → ℝ) (hc : ∀ i, 1 ≤ c i ∧ c i ≤ (q i : ℝ)) :
    1 ≤ Ufull q r c := by
  have hdir : ∀ b ∈ F, b.dir.Nonempty := hAdm.1
  have h1 := one_le_sum_stage_mass hq F hF hdir c hc
  have h2 : ∑ j : Fin n, c j * ∑ x : Cube q, dist F c j.val x *
        max 0 (alpha F j x - delta c j) ≤
      ∑ j : Fin n, c j * ∑ B : Fin n → Bool, bernWeight q c B *
        max 0 (((r : ℝ) * ((2 : ℝ) ^ (K B j))) / (q j : ℝ) - delta c j) := by
    apply Finset.sum_le_sum
    intro j _
    exact stage_contribution_bound_full hq F r hr hAdm c hc j
  exact le_trans h1 h2

end

end SquarefreeBoxCover
