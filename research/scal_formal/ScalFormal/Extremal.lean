module

public import ScalFormal.Defs
public import Mathlib.Data.Nat.Prime.Infinite
public import Mathlib.Data.Nat.Prime.Nth
public import Mathlib.Data.Finset.Preimage

open scoped BigOperators Topology

namespace SquarefreeBoxCover

@[expose] public section

/-! ## Consecutive primes and the extremal multiplicity

For a natural number `p`, `consecutivePrime p i` is the `i`-th prime at least
`p`.  When `p` itself is prime this is the sequence `p, p_1, p_2, ...` used in
the squarefree covering problem.  The definitions below intentionally accept
arbitrary `p`; the prime hypothesis is used only in `consecutivePrime_zero`.
-/

/-- The `i`-th prime greater than or equal to `p` (zero-indexed). -/
noncomputable def consecutivePrime (p i : ℕ) : ℕ :=
  Nat.nth Nat.Prime (Nat.count Nat.Prime p + i)

theorem consecutivePrime_prime (p i : ℕ) : (consecutivePrime p i).Prime := by
  unfold consecutivePrime
  exact Nat.nth_mem_of_infinite Nat.infinite_setOfPred_prime _

theorem consecutivePrime_pos (p i : ℕ) : 0 < consecutivePrime p i :=
  (consecutivePrime_prime p i).pos

theorem consecutivePrime_zero {p : ℕ} (hp : p.Prime) : consecutivePrime p 0 = p := by
  unfold consecutivePrime
  simpa using Nat.nth_count hp

theorem consecutivePrime_strictMono (p : ℕ) : StrictMono (consecutivePrime p) := by
  intro a b hab
  unfold consecutivePrime
  exact (Nat.nth_lt_nth Nat.infinite_setOfPred_prime).mpr (by omega)

/-- The coordinate sizes of `B_n(p)`: consecutive primes starting at `p`. -/
noncomputable def primeSizes (p n : ℕ) : Fin n → ℕ :=
  fun i => consecutivePrime p i

theorem primeSizes_prime (p n : ℕ) (i : Fin n) : (primeSizes p n i).Prime :=
  consecutivePrime_prime p i

theorem primeSizes_pos (p n : ℕ) (i : Fin n) : 0 < primeSizes p n i :=
  primeSizes_prime p n i |>.pos

/-- The box fixing every coordinate to the values of a point. -/
noncomputable def fullDirectionBox {n : ℕ} (q : Fin n → ℕ) (x : Point q) : Box q where
  dir := Finset.univ
  val := fun i _ => x i

theorem fullDirectionBox_contains {n : ℕ} (q : Fin n → ℕ) (x y : Point q) :
    (fullDirectionBox q x).Contains y ↔ y = x := by
  constructor
  · intro h
    funext i
    exact h i (Finset.mem_univ i)
  · rintro rfl i _
    rfl

/-- The finite list of all full-direction boxes, one for every point. -/
noncomputable def allPointBoxes {n : ℕ} (q : Fin n → ℕ) : List (Box q) :=
  ((Finset.univ : Finset (Point q)).toList).map (fullDirectionBox q)

theorem covers_allPointBoxes {n : ℕ} (q : Fin n → ℕ) :
    Covers q (allPointBoxes q) := by
  intro y
  refine ⟨fullDirectionBox q y, ?_, (fullDirectionBox_contains q y y).mpr rfl⟩
  unfold allPointBoxes
  exact List.mem_map.mpr
    ⟨y, Finset.mem_toList.mpr (Finset.mem_univ y), rfl⟩

theorem admissibleFull_allPointBoxes {n : ℕ} (q : Fin n → ℕ) (hn : 0 < n) :
    AdmissibleFull (allPointBoxes q).length q (allPointBoxes q) := by
  constructor
  · intro b hb
    unfold allPointBoxes at hb
    obtain ⟨x, -, rfl⟩ := List.mem_map.mp hb
    exact ⟨⟨0, hn⟩, Finset.mem_univ _⟩
  · intro S
    exact List.countP_le_length

/-- `r_p^*(n)`: the least `r` such that an `r`-admissible full-box family covers
`B_n(p)`, i.e. the product of the first `n` primes at least `p`.

For `n = 0` there is no nonempty-direction cover and the defining set is empty
(its `sInf` is the default `0`).  All theorems below assume `1 ≤ n`. -/
noncomputable def rStar (p n : ℕ) : ℕ :=
  sInf {r : ℕ | ∃ F : List (Box (primeSizes p n)),
    Covers (primeSizes p n) F ∧ AdmissibleFull r (primeSizes p n) F}

theorem nonempty_coverSet (p n : ℕ) (hn : 0 < n) :
    {r : ℕ | ∃ F : List (Box (primeSizes p n)),
      Covers (primeSizes p n) F ∧ AdmissibleFull r (primeSizes p n) F}.Nonempty := by
  refine ⟨(allPointBoxes (primeSizes p n)).length, allPointBoxes (primeSizes p n), ?_, ?_⟩
  · exact covers_allPointBoxes (primeSizes p n)
  · exact admissibleFull_allPointBoxes (primeSizes p n) hn

theorem rStar_le_of_cover {p n r : ℕ} {F : List (Box (primeSizes p n))}
    (hF : Covers (primeSizes p n) F)
    (hAdm : AdmissibleFull r (primeSizes p n) F) :
    rStar p n ≤ r := by
  unfold rStar
  exact Nat.sInf_le ⟨F, hF, hAdm⟩

theorem admissibleFull_mono {n : ℕ} {q : Fin n → ℕ} {F : List (Box q)} {r r' : ℕ}
    (h : r ≤ r') (hAdm : AdmissibleFull r q F) :
    AdmissibleFull r' q F :=
  ⟨hAdm.1, fun S => (hAdm.2 S).trans h⟩

theorem rStar_spec (p n : ℕ) (hn : 0 < n) :
    ∃ F : List (Box (primeSizes p n)),
      Covers (primeSizes p n) F ∧ AdmissibleFull (rStar p n) (primeSizes p n) F := by
  have hmem := Nat.sInf_mem (nonempty_coverSet p n hn)
  simpa [rStar] using hmem

theorem rStar_le_iff (p n : ℕ) (hn : 0 < n) (r : ℕ) :
    rStar p n ≤ r ↔
      ∃ F : List (Box (primeSizes p n)),
        Covers (primeSizes p n) F ∧ AdmissibleFull r (primeSizes p n) F := by
  constructor
  · intro h
    obtain ⟨F, hF, hAdm⟩ := rStar_spec p n hn
    exact ⟨F, hF, admissibleFull_mono h hAdm⟩
  · rintro ⟨F, hF, hAdm⟩
    exact rStar_le_of_cover hF hAdm

/-! ## Lifting boxes along `Fin n ↪ Fin m` -/

/-- Embed a box into a larger coordinate set, leaving the new coordinates free. -/
noncomputable def boxCastLE {n m : ℕ} {q : Fin n → ℕ} {q' : Fin m → ℕ}
    (h : n ≤ m) (hq : ∀ i : Fin n, q' (Fin.castLE h i) = q i) (b : Box q) : Box q' where
  dir := b.dir.map (Fin.castLEEmb h)
  val := fun i hi => by
    let j : Fin n := Classical.choose (Finset.mem_map.mp hi)
    have hj := Classical.choose_spec (Finset.mem_map.mp hi)
    have hqi : q j = q' i := by
      rw [← hj.2]
      exact (hq j).symm
    exact Fin.cast hqi (b.val j hj.1)

theorem boxCastLE_val {n m : ℕ} {q : Fin n → ℕ} {q' : Fin m → ℕ}
    (h : n ≤ m) (hq : ∀ i : Fin n, q' (Fin.castLE h i) = q i)
    {b : Box q} {i : Fin m} (hi : i ∈ b.dir.map (Fin.castLEEmb h))
    {j : Fin n} (hj : j ∈ b.dir) (hji : Fin.castLEEmb h j = i) :
    (boxCastLE h hq b).val i hi =
      Fin.cast (by rw [← hji]; exact (hq j).symm) (b.val j hj) := by
  classical
  unfold boxCastLE
  dsimp only
  let j0 : Fin n := Classical.choose (Finset.mem_map.mp hi)
  have hj0 := Classical.choose_spec (Finset.mem_map.mp hi)
  have hjj : j0 = j := (Fin.castLEEmb h).injective (by
    rw [hj0.2, hji])
  subst hjj
  apply Fin.ext
  simp only [Fin.val_cast]
  rfl

theorem covers_boxCastLE {n m : ℕ} {q : Fin n → ℕ} {q' : Fin m → ℕ}
    (h : n ≤ m) (hq : ∀ i : Fin n, q' (Fin.castLE h i) = q i)
    {F : List (Box q)} (hF : Covers q F) :
    Covers q' (F.map (boxCastLE h hq)) := by
  intro y
  let x : Point q := fun i => Fin.cast (hq i) (y (Fin.castLE h i))
  obtain ⟨b, hbF, hb⟩ := hF x
  refine ⟨boxCastLE h hq b, List.mem_map.mpr ⟨b, hbF, rfl⟩, ?_⟩
  intro i hi
  obtain ⟨j, hj, hji⟩ := Finset.mem_map.mp hi
  subst i
  rw [boxCastLE_val h hq hi hj rfl]
  have hxj := hb j hj
  dsimp [x] at hxj
  have hcast := congrArg (Fin.cast (hq j).symm) hxj
  simpa using hcast

theorem admissibleFull_boxCastLE {n m : ℕ} {q : Fin n → ℕ} {q' : Fin m → ℕ}
    (h : n ≤ m) (hq : ∀ i : Fin n, q' (Fin.castLE h i) = q i)
    {F : List (Box q)} {r : ℕ} (hAdm : AdmissibleFull r q F) :
    AdmissibleFull r q' (F.map (boxCastLE h hq)) := by
  constructor
  · intro b hb
    obtain ⟨b0, hb0, rfl⟩ := List.mem_map.mp hb
    obtain ⟨a, ha⟩ := hAdm.1 b0 hb0
    exact ⟨Fin.castLEEmb h a, Finset.mem_map.mpr ⟨a, ha, rfl⟩⟩
  · intro S
    rw [List.countP_map]
    let e := Fin.castLEEmb h
    change F.countP (fun b => decide (b.dir.map e = S)) ≤ r
    by_cases hS : (S : Set (Fin m)) ⊆ Set.range e
    · let T := S.preimage e e.injective.injOn
      have hT : T.map e = S := by
        apply Finset.ext
        intro x
        constructor
        · intro hx
          obtain ⟨y, hy, hxy⟩ := Finset.mem_map.mp hx
          rw [← hxy]
          exact Finset.mem_preimage.mp hy
        · intro hx
          rcases hS hx with ⟨y, rfl⟩
          exact Finset.mem_map.mpr ⟨y, Finset.mem_preimage.mpr hx, rfl⟩
      have hpred : ∀ b : Box q, (b.dir.map e = S) ↔ b.dir = T := by
        intro b
        constructor
        · intro hb
          apply Finset.ext
          intro x
          rw [Finset.mem_preimage, ← hb]
          simp
        · intro hb
          rw [hb, hT]
      calc
        F.countP (fun b => decide (b.dir.map e = S))
            = F.countP (fun b => decide (b.dir = T)) := by
              refine List.countP_congr ?_
              intro b _
              simp [hpred b]
        _ ≤ r := hAdm.2 T
    · have hzero : F.countP (fun b => decide (b.dir.map e = S)) = 0 := by
        rw [List.countP_eq_zero]
        intro b _ hd
        have hEq : b.dir.map e = S := of_decide_eq_true hd
        apply hS
        intro x hx
        rw [← hEq] at hx
        obtain ⟨y, hy, rfl⟩ := Finset.mem_map.mp hx
        exact ⟨y, rfl⟩
      rw [hzero]
      exact Nat.zero_le r

theorem rStar_succ_le (p n : ℕ) : rStar p (n + 2) ≤ rStar p (n + 1) := by
  let q := primeSizes p (n + 1)
  let q' := primeSizes p (n + 2)
  obtain ⟨F, hF, hAdm⟩ := rStar_spec p (n + 1) (Nat.succ_pos n)
  let h : n + 1 ≤ n + 2 := Nat.le_succ (n + 1)
  have hq : ∀ i : Fin (n + 1), q' (Fin.castLE h i) = q i := fun i => rfl
  exact rStar_le_of_cover (covers_boxCastLE h hq hF)
    (admissibleFull_boxCastLE h hq hAdm)

theorem rStar_antitone (p : ℕ) : Antitone (fun n => rStar p (n + 1)) := by
  apply antitone_nat_of_succ_le
  intro n
  exact rStar_succ_le p n

/-- The limiting multiplicity `r^*_∞(p)`, defined as the eventual value of
`r_p^*(n)` for positive `n`. -/
noncomputable def rStarInfty (p : ℕ) : ℕ :=
  sInf (Set.range fun n : ℕ => rStar p (n + 1))

theorem rStarInfty_mem (p : ℕ) :
    ∃ N : ℕ, rStar p (N + 1) = rStarInfty p := by
  have hmem := Nat.sInf_mem
    (s := Set.range fun n : ℕ => rStar p (n + 1)) ⟨rStar p 1, ⟨0, rfl⟩⟩
  simpa [rStarInfty] using hmem

theorem eventually_rStar_eq_rStarInfty (p : ℕ) :
    ∃ N : ℕ, ∀ n ≥ N, rStar p (n + 1) = rStarInfty p := by
  obtain ⟨N, hN⟩ := rStarInfty_mem p
  refine ⟨N, fun n hn => ?_⟩
  have hle : rStar p (n + 1) ≤ rStar p (N + 1) := (rStar_antitone p) hn
  have hge : rStarInfty p ≤ rStar p (n + 1) := by
    unfold rStarInfty
    exact Nat.sInf_le (Set.mem_range_self n)
  omega

theorem tendsto_rStarInfty (p : ℕ) :
    Filter.Tendsto (fun n => rStar p (n + 1)) Filter.atTop
      (nhds (rStarInfty p)) := by
  obtain ⟨N, hN⟩ := eventually_rStar_eq_rStarInfty p
  exact tendsto_nhds_of_eventually_eq (Filter.eventually_atTop.mpr ⟨N, hN⟩)

theorem tendsto_rStar (p : ℕ) :
    Filter.Tendsto (rStar p) Filter.atTop (nhds (rStarInfty p)) :=
  (Filter.tendsto_add_atTop_iff_nat 1).mp (tendsto_rStarInfty p)

end

end SquarefreeBoxCover
