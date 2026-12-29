module

public import Mathlib.Tactic

open scoped BigOperators

namespace SquarefreeBoxCover

@[expose] public section

variable {n : ℕ}

/-- A point of the free box `∏ i : Fin n, Fin (q i)`. -/
abbrev Point (q : Fin n → ℕ) := (i : Fin n) → Fin (q i)

/-- A box fixing the coordinates in `dir` and leaving the others free. -/
structure Box (q : Fin n → ℕ) where
  dir : Finset (Fin n)
  val : (i : Fin n) → i ∈ dir → Fin (q i)

/-- Membership of a point in a box. -/
def Box.Contains {q : Fin n → ℕ} (b : Box q) (x : Point q) : Prop :=
  ∀ i (hi : i ∈ b.dir), x i = b.val i hi

/-- A list of boxes covers the free box if every point lies in some member. -/
def Covers (q : Fin n → ℕ) (F : List (Box q)) : Prop :=
  ∀ x : Point q, ∃ b ∈ F, b.Contains x

/-- "r-admissible" in the normalized (singleton-free) sense used by SCAL:
each direction has size at least two and at most `r` boxes have any fixed
direction.  The list formulation does not identify duplicate boxes; repeated
boxes count towards the same direction bound. -/
noncomputable def Admissible (r : ℕ) (q : Fin n → ℕ) (F : List (Box q)) : Prop :=
  (∀ b ∈ F, 2 ≤ b.dir.card) ∧
  (∀ S : Finset (Fin n), F.countP (fun b => decide (b.dir = S)) ≤ r)

/-- Admissibility before free-box normalization: singleton directions are
allowed, but directions are nonempty and each occurs at most `r` times. -/
noncomputable def AdmissibleFull (r : ℕ) (q : Fin n → ℕ) (F : List (Box q)) : Prop :=
  (∀ b ∈ F, b.dir.Nonempty) ∧
  (∀ S : Finset (Fin n), F.countP (fun b => decide (b.dir = S)) ≤ r)

/-- Product Bernoulli weight of a Boolean vector. -/
noncomputable def bernWeight (q : Fin n → ℕ) (c : Fin n → ℝ)
    (b : Fin n → Bool) : ℝ :=
  ∏ i : Fin n, if b i then c i / (q i : ℝ) else 1 - c i / (q i : ℝ)

/-- `K_j` in the SCAL statement: number of successes before coordinate `j`. -/
def K (b : Fin n → Bool) (j : Fin n) : ℕ :=
  (Finset.univ.filter (fun i : Fin n => i < j)).sum (fun i => if b i then 1 else 0)

/-- The `δ_j = 1 - 1/c_j` term. -/
noncomputable def delta (c : Fin n → ℝ) (j : Fin n) : ℝ :=
  1 - 1 / c j

/-- The scalar comparison sum `U_n^(r)(c)`. -/
noncomputable def U (q : Fin n → ℕ) (r : ℕ) (c : Fin n → ℝ) : ℝ :=
  ∑ j : Fin n, c j * ∑ b : Fin n → Bool,
    bernWeight q c b *
      max 0 (((r : ℝ) * ((2 : ℝ) ^ (K b j) - 1)) / (q j : ℝ) - delta c j)

/-- The full-box scalar comparison, where singleton directions are allowed.
This is the form used by the S1 no-2 theorem (r = 2, alphabet `p_i`). -/
noncomputable def Ufull (p : Fin n → ℕ) (r : ℕ) (c : Fin n → ℝ) : ℝ :=
  ∑ j : Fin n, c j * ∑ b : Fin n → Bool,
    bernWeight p c b *
      max 0 (((r : ℝ) * (2 : ℝ) ^ (K b j)) / (p j : ℝ) - delta c j)

