module

public import ScalFormal.Defs
public import ScalFormal.Proof

open scoped BigOperators

namespace SquarefreeBoxCover

@[expose] public section

variable {n : ℕ}

/-! ## Free-box normalization

The review (REPORT.md §1.1) removes, at each coordinate, the values covered by
singleton directions, keeps `p i - r` remaining values, and restricts every
non-singleton box to the resulting product.  The two directions below package
that construction and its converse. -/

/-- The value of a box at coordinate `i`, with a harmless default when `i` is
not in the box's direction.  It is only used on boxes whose direction is
`{i}`. -/
noncomputable def boxValueAt {p : Fin n → ℕ} (i : Fin n) (hpos : 0 < p i)
    (b : Box p) : Fin (p i) :=
  if h : i ∈ b.dir then b.val i h else ⟨0, hpos⟩

/-- Values at coordinate `i` already occupied by singleton directions of `F`. -/
noncomputable def singletonValues {p : Fin n → ℕ} (F : List (Box p)) (i : Fin n)
    (hpos : 0 < p i) : Finset (Fin (p i)) := by
  classical
  exact (F.filter (fun b => decide (b.dir = {i}))).toFinset.image (boxValueAt i hpos)

/-- The values at coordinate `i` not occupied by singleton directions. -/
noncomputable def goodValues {p : Fin n → ℕ} (F : List (Box p)) (i : Fin n)
    (hpos : 0 < p i) : Finset (Fin (p i)) :=
  Finset.univ \ singletonValues F i hpos

theorem mem_singletonValues {p : Fin n → ℕ} {F : List (Box p)} {i : Fin n}
    {hpos : 0 < p i} {b : Box p} (hb : b ∈ F) (hdir : b.dir = {i})
    (hi : i ∈ b.dir) :
    b.val i hi ∈ singletonValues F i hpos := by
  classical
  unfold singletonValues
  rw [Finset.mem_image]
  refine ⟨b, ?_, ?_⟩
  · rw [List.mem_toFinset, List.mem_filter]
    exact ⟨hb, by simp [hdir]⟩
  · simp [boxValueAt, hi]

theorem singletonValues_card_le {p : Fin n → ℕ} {F : List (Box p)} {i : Fin n}
    {hpos : 0 < p i} {r : ℕ} (hAdm : AdmissibleFull r p F) :
    (singletonValues F i hpos).card ≤ r := by
  classical
  unfold singletonValues
  calc
    ((F.filter (fun b => decide (b.dir = {i}))).toFinset.image
          (boxValueAt i hpos)).card
        ≤ (F.filter (fun b => decide (b.dir = {i}))).toFinset.card :=
          Finset.card_image_le
    _ ≤ (F.filter (fun b => decide (b.dir = {i}))).length :=
          List.toFinset_card_le _
    _ = F.countP (fun b => decide (b.dir = {i})) := by
          rw [List.countP_eq_length_filter]
    _ ≤ r := hAdm.2 {i}

theorem goodValues_card {p : Fin n → ℕ} {F : List (Box p)} {i : Fin n}
    {hpos : 0 < p i} {r : ℕ} (hAdm : AdmissibleFull r p F) :
    p i - r ≤ (goodValues F i hpos).card := by
  classical
  have hle := singletonValues_card_le (F := F) (i := i) (hpos := hpos) (r := r) hAdm
  have hsdiff : (goodValues F i hpos).card =
      (Finset.univ : Finset (Fin (p i))).card - (singletonValues F i hpos).card := by
    unfold goodValues
    exact Finset.card_sdiff_of_subset (by simp)
  rw [hsdiff, Finset.card_univ, Fintype.card_fin]
  omega

/-- Pick `p i - r` good values at each coordinate. -/
theorem exists_embedding_goodValues {p : Fin n → ℕ} {F : List (Box p)} {i : Fin n}
    {hpos : 0 < p i} {r : ℕ} (hAdm : AdmissibleFull r p F) :
    ∃ e : Fin (p i - r) ↪ Fin (p i),
      ∀ y, e y ∈ goodValues F i hpos := by
  classical
  have hle := goodValues_card (F := F) (i := i) (hpos := hpos) (r := r) hAdm
  obtain ⟨T, hTsub, hTcard⟩ := Finset.exists_subset_card_eq hle
  let eT : T ≃ Fin (p i - r) := Finset.equivFinOfCardEq hTcard
  refine ⟨⟨fun y => (eT.symm y).1, ?_⟩, ?_⟩
  · intro a b h
    have h' : eT.symm a = eT.symm b := Subtype.ext h
    exact eT.symm.injective h'
  · intro y
    exact hTsub (eT.symm y).2

/-- Pull back a box along coordinate embeddings, if all its fixed values lie in
their images.  Boxes not intersecting the selected free sub-box become `none`. -/
noncomputable def pullBox {q p : Fin n → ℕ}
    (e : ∀ i, Fin (q i) ↪ Fin (p i)) (b : Box p) : Option (Box q) := by
  classical
  exact if h : ∀ i (hi : i ∈ b.dir), ∃ y : Fin (q i), e i y = b.val i hi then
    some { dir := b.dir, val := fun i hi => Classical.choose (h i hi) }
  else none

theorem pullBox_some_dir {q p : Fin n → ℕ} {e : ∀ i, Fin (q i) ↪ Fin (p i)}
    {b : Box p} {b' : Box q} (h : pullBox e b = some b') : b'.dir = b.dir := by
  classical
  unfold pullBox at h
  split_ifs at h with hh
  · have hbox :
        ({ dir := b.dir,
           val := fun i hi => Classical.choose (hh i hi) } : Box q) = b' :=
      Option.some.inj h
    rw [← hbox]

/-- A box containing the embedded point pulls back and still contains the
unembedded point. -/
theorem pullBox_some_and_contains {q p : Fin n → ℕ}
    {e : ∀ i, Fin (q i) ↪ Fin (p i)}
    (he : ∀ i, Function.Injective (e i)) {b : Box p} {x : Point q}
    (hx : b.Contains (fun i => e i (x i))) :
    ∃ b' : Box q, pullBox e b = some b' ∧ b'.Contains x := by
  classical
  have h : ∀ i (hi : i ∈ b.dir), ∃ y : Fin (q i), e i y = b.val i hi := by
    intro i hi
    exact ⟨x i, hx i hi⟩
  let b' : Box q :=
    { dir := b.dir, val := fun i hi => Classical.choose (h i hi) }
  refine ⟨b', ?_, ?_⟩
  · unfold pullBox
    rw [dif_pos h]
  · intro i hi
    have hspec := Classical.choose_spec (h i hi)
    have hxi := hx i hi
    have hchoose : Classical.choose (h i hi) = x i :=
      he i (hspec.trans hxi.symm)
    exact hchoose.symm

/-- Every pulled-back box has a direction of size at least two when all selected
values avoid the singleton directions. -/
theorem pullBox_some_card_two {q p : Fin n → ℕ} {r : ℕ}
    {F : List (Box p)} (hpos : ∀ i, 0 < p i) (hAdm : AdmissibleFull r p F)
    {e : ∀ i, Fin (q i) ↪ Fin (p i)}
    (he : ∀ i y, e i y ∈ goodValues F i (hpos i))
    {b : Box p} {b' : Box q} (hbF : b ∈ F)
    (hpb : pullBox e b = some b') :
    2 ≤ b'.dir.card := by
  classical
  unfold pullBox at hpb
  split_ifs at hpb with h
  · have hbox :
        ({ dir := b.dir,
           val := fun i hi => Classical.choose (h i hi) } : Box q) = b' :=
      Option.some.inj hpb
    have hb'dir : b'.dir = b.dir := by rw [← hbox]
    have hposcard : 0 < b.dir.card := Finset.card_pos.mpr (hAdm.1 b hbF)
    have hne : b.dir.card ≠ 1 := by
      intro hc
      obtain ⟨i, hi⟩ := Finset.card_eq_one.mp hc
      have himem : i ∈ b.dir := by simp [hi]
      obtain ⟨y, hy⟩ := h i himem
      have hbad : b.val i himem ∈ singletonValues F i (hpos i) :=
        mem_singletonValues hbF hi himem
      have hgood : e i y ∈ goodValues F i (hpos i) := he i y
      unfold goodValues at hgood
      rw [Finset.mem_sdiff] at hgood
      apply hgood.2
      rw [hy]
      exact hbad
    rw [hb'dir]
    omega

/-- Filtering and mapping a list by an option-valued map cannot increase the
number of entries satisfying a predicate that is preserved by the map. -/
theorem countP_filterMap_le_of_preserves {α β : Type*}
    (l : List α) (f : α → Option β) (P : β → Bool) (Q : α → Bool)
    (h : ∀ a b, f a = some b → (P b = true ↔ Q a = true)) :
    (l.filterMap f).countP P ≤ l.countP Q := by
  induction l with
  | nil => simp
  | cons a t ih =>
      rw [List.filterMap_cons]
      cases hfa : f a with
      | none =>
          simp only [List.countP_cons]
          exact le_trans ih (Nat.le_add_right _ _)
      | some b =>
          have hb : P b = Q a := by
            have := h a b hfa
            cases hp : P b <;> cases hq : Q a <;> simp_all
          simp only [List.countP_cons, hb]
          exact Nat.add_le_add_right ih _

/-- Normalization direction: an arbitrary `r`-admissible full-box cover of
`B_n(p)` (singleton directions allowed, each direction used at most `r` times)
gives a singleton-free `r`-admissible cover of `∏ i, Fin (p i - r)`. -/
theorem normalization_free_cover
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (p : Fin n → ℕ)
    (hp : ∀ i, r + 2 ≤ p i)
    (F : List (Box p)) (hF : Covers p F) (hAdm : AdmissibleFull r p F) :
    ∃ G : List (Box (fun i => p i - r)),
      Covers (fun i => p i - r) G ∧
      Admissible r (fun i => p i - r) G := by
  classical
  let q : Fin n → ℕ := fun i => p i - r
  have hpos : ∀ i, 0 < p i := fun i => by have := hp i; omega
  have hex : ∀ i, ∃ e : Fin (q i) ↪ Fin (p i),
      ∀ y, e y ∈ goodValues F i (hpos i) := by
    intro i
    exact exists_embedding_goodValues (F := F) (i := i) (hpos := hpos i)
      (r := r) hAdm
  choose e he using hex
  let G : List (Box q) := F.filterMap (pullBox e)
  refine ⟨G, ?_, ?_⟩
  · intro x
    obtain ⟨b, hbF, hbx⟩ := hF (fun i => e i (x i))
    obtain ⟨b', hpb, hbx'⟩ :=
      pullBox_some_and_contains (e := e) (fun i => (e i).injective) hbx
    exact ⟨b', List.mem_filterMap.mpr ⟨b, hbF, hpb⟩, hbx'⟩
  · constructor
    · intro b' hb'
      obtain ⟨b, hbF, hpb⟩ := List.mem_filterMap.mp hb'
      exact pullBox_some_card_two (q := q) (p := p) (r := r) (F := F)
        hpos hAdm he hbF hpb
    · intro S
      have hcount := countP_filterMap_le_of_preserves (l := F) (f := pullBox e)
        (P := fun b' : Box q => decide (b'.dir = S))
        (Q := fun b : Box p => decide (b.dir = S)) (by
          intro a b' hpb
          rw [pullBox_some_dir hpb])
      exact le_trans hcount (hAdm.2 S)

/-! ## Recovery direction

Conversely, embed `Fin (p i - r)` into `Fin (p i)` as the first `p i - r`
values, lift every box, and add the `r` missing singleton boxes at every
coordinate. -/

/-- The standard inclusion of the first `p i - r` values into `Fin (p i)`. -/
def firstEmbedding {p : Fin n → ℕ} (r : ℕ) (i : Fin n) :
    Fin (p i - r) ↪ Fin (p i) :=
  ⟨fun x => ⟨x.val, lt_of_lt_of_le x.isLt (Nat.sub_le (p i) r)⟩, by
    intro a b h
    exact Fin.ext (by simpa using congrArg Fin.val h)⟩

@[simp] theorem firstEmbedding_apply_val {p : Fin n → ℕ} (r : ℕ) (i : Fin n)
    (x : Fin (p i - r)) :
    (firstEmbedding (p := p) r i x).val = x.val := rfl

/-- A box on alphabet `q` transported to alphabet `p` along coordinate
embeddings. -/
def liftBox {q p : Fin n → ℕ} (e : ∀ i, Fin (q i) ↪ Fin (p i))
    (b : Box q) : Box p where
  dir := b.dir
  val := fun i hi => e i (b.val i hi)

@[simp] theorem liftBox_dir {q p : Fin n → ℕ} {e : ∀ i, Fin (q i) ↪ Fin (p i)}
    (b : Box q) : (liftBox e b).dir = b.dir := rfl

/-- The singleton box at coordinate `i` carrying the `t`-th value after the
first `p i - r` values. -/
def singletonBox {p : Fin n → ℕ} (r : ℕ) (hp : ∀ i, r ≤ p i)
    (i : Fin n) (t : Fin r) : Box p where
  dir := {i}
  val := fun k hk => by
    have hki : k = i := Finset.mem_singleton.mp hk
    exact ⟨p i - r + t.val, by
      rw [hki]
      have ht : t.val < r := t.isLt
      have hpi : r ≤ p i := hp i
      omega⟩

@[simp] theorem singletonBox_dir {p : Fin n → ℕ} (r : ℕ) (hp : ∀ i, r ≤ p i)
    (i : Fin n) (t : Fin r) :
    (singletonBox (p := p) r hp i t).dir = {i} := rfl

/-- The list of the `r` restored singleton boxes at coordinate `i`. -/
def singletonBoxes {p : Fin n → ℕ} (r : ℕ) (hp : ∀ i, r ≤ p i)
    (i : Fin n) : List (Box p) :=
  (List.finRange r).map (singletonBox (p := p) r hp i)

theorem mem_singletonBoxes {p : Fin n → ℕ} {r : ℕ} {hp : ∀ i, r ≤ p i}
    {i : Fin n} {b : Box p} :
    b ∈ singletonBoxes (p := p) r hp i ↔
      ∃ t : Fin r, singletonBox (p := p) r hp i t = b := by
  constructor
  · intro hb
    unfold singletonBoxes at hb
    rw [List.mem_map] at hb
    obtain ⟨t, -, rfl⟩ := hb
    exact ⟨t, rfl⟩
  · rintro ⟨t, rfl⟩
    exact List.mem_map.mpr ⟨t, List.mem_finRange t, rfl⟩

@[simp] theorem length_singletonBoxes {p : Fin n → ℕ} (r : ℕ)
    (hp : ∀ i, r ≤ p i) (i : Fin n) :
    (singletonBoxes (p := p) r hp i).length = r := by
  simp [singletonBoxes]

theorem countP_singletonBoxes {p : Fin n → ℕ} (r : ℕ) (hp : ∀ i, r ≤ p i)
    (i : Fin n) (S : Finset (Fin n)) :
    (singletonBoxes (p := p) r hp i).countP (fun b => decide (b.dir = S)) =
      if ({i} : Finset (Fin n)) = S then r else 0 := by
  classical
  by_cases h : ({i} : Finset (Fin n)) = S
  · rw [if_pos h, List.countP_eq_length_filter]
    have hfilter : (singletonBoxes (p := p) r hp i).filter
        (fun b => decide (b.dir = S)) = singletonBoxes (p := p) r hp i := by
      rw [List.filter_eq_self]
      intro b hb
      obtain ⟨t, rfl⟩ := (mem_singletonBoxes).mp hb
      simp [singletonBox_dir, h]
    rw [hfilter, length_singletonBoxes]
  · rw [if_neg h, List.countP_eq_zero]
    intro b hb
    obtain ⟨t, rfl⟩ := (mem_singletonBoxes).mp hb
    simp [singletonBox_dir, h]

theorem countP_flatMap_eq_sum {α β : Type*} (l : List α) (f : α → List β)
    (P : β → Bool) :
    (l.flatMap f).countP P = (l.map (fun a => (f a).countP P)).sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
      rw [List.flatMap_cons, List.countP_append, ih]
      simp [List.map_cons, List.sum_cons]

/-- The list of all `r` singleton boxes restored at every coordinate. -/
theorem countP_singletonPart_le {p : Fin n → ℕ} (r : ℕ) (hp : ∀ i, r ≤ p i)
    (S : Finset (Fin n)) :
    ((List.finRange n).flatMap (fun i => singletonBoxes (p := p) r hp i)).countP
      (fun b => decide (b.dir = S)) ≤ r := by
  classical
  rw [countP_flatMap_eq_sum]
  have hterm : ∀ i : Fin n,
      (singletonBoxes (p := p) r hp i).countP
          (fun b => decide (b.dir = S)) =
        if ({i} : Finset (Fin n)) = S then r else 0 :=
    fun i => countP_singletonBoxes r hp i S
  simp_rw [hterm]
  by_cases hS : ∃ i0 : Fin n, S = {i0}
  · obtain ⟨i0, rfl⟩ := hS
    have hfun : (fun i : Fin n =>
          if ({i} : Finset (Fin n)) = {i0} then r else 0) =
        fun i : Fin n => if i = i0 then r else 0 := by
      funext i
      by_cases h : i = i0
      · simp [h]
      · have h' : ({i} : Finset (Fin n)) ≠ {i0} := by
          intro hh
          apply h
          simpa using hh
        simp [h, h']
    rw [hfun]
    have hsum : ((List.finRange n).map
        (fun i : Fin n => if i = i0 then r else 0)).sum = r := by
      rw [← List.sum_toFinset _ (List.nodup_finRange n)]
      rw [List.toFinset_finRange]
      rw [Finset.sum_eq_single i0]
      · simp
      · intro b _ hb
        simp [hb]
      · intro h
        simp at h
    rw [hsum]
  · have hzero : ∀ i : Fin n, ({i} : Finset (Fin n)) ≠ S := by
      intro i hi
      exact hS ⟨i, hi.symm⟩
    simp [hzero]

/-- Recovery direction: from a singleton-free `r`-admissible cover of
`∏ i, Fin (p i - r)` one obtains an `r`-admissible cover of `B_n(p)` with
singleton directions allowed, by restoring the `p i - r, …, p i - 1` values at
each coordinate as singleton boxes. -/
theorem recovery_full_cover
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (p : Fin n → ℕ)
    (hp : ∀ i, r ≤ p i)
    (G : List (Box (fun i => p i - r)))
    (hG : Covers (fun i => p i - r) G)
    (hAdm : Admissible r (fun i => p i - r) G) :
    ∃ F : List (Box p), Covers p F ∧ AdmissibleFull r p F := by
  classical
  let q : Fin n → ℕ := fun i => p i - r
  let e : ∀ i, Fin (q i) ↪ Fin (p i) := fun i => firstEmbedding (p := p) r i
  let sing : List (Box p) :=
    (List.finRange n).flatMap (fun i => singletonBoxes (p := p) r hp i)
  let F : List (Box p) := G.map (liftBox e) ++ sing
  have hmemsing : ∀ {i : Fin n} {t : Fin r},
      singletonBox (p := p) r hp i t ∈ sing := by
    intro i t
    rw [List.mem_flatMap]
    refine ⟨i, List.mem_finRange i, ?_⟩
    rw [mem_singletonBoxes]
    exact ⟨t, rfl⟩
  refine ⟨F, ?_, ?_⟩
  · intro x
    by_cases hx : ∀ i, (x i).val < p i - r
    · let y : Point q := fun i => ⟨(x i).val, hx i⟩
      obtain ⟨b, hbG, hby⟩ := hG y
      refine ⟨liftBox e b, ?_, ?_⟩
      · exact List.mem_append_left _ (List.mem_map.mpr ⟨b, hbG, rfl⟩)
      · intro i hi
        apply Fin.ext
        have hval := congrArg Fin.val (hby i hi)
        simpa [liftBox, e, firstEmbedding, y] using hval
    · push_neg at hx
      obtain ⟨i, hi⟩ := hx
      let t : Fin r := ⟨(x i).val - (p i - r), by
        have hxlt := (x i).isLt
        have hpi := hp i
        omega⟩
      refine ⟨singletonBox (p := p) r hp i t, ?_, ?_⟩
      · exact List.mem_append_right _ (hmemsing (i := i) (t := t))
      · intro k hk
        have hki : k = i := Finset.mem_singleton.mp hk
        subst hki
        apply Fin.ext
        simp [singletonBox, t]
        omega
  · constructor
    · intro b hb
      change b ∈ G.map (liftBox e) ++ sing at hb
      rw [List.mem_append] at hb
      rcases hb with hb | hb
      · rw [List.mem_map] at hb
        obtain ⟨g, hgG, rfl⟩ := hb
        have h2 : 2 ≤ (liftBox e g).dir.card := hAdm.1 g hgG
        exact Finset.card_pos.mp (by omega)
      · rw [List.mem_flatMap] at hb
        obtain ⟨i, -, hbi⟩ := hb
        obtain ⟨t, rfl⟩ := (mem_singletonBoxes).mp hbi
        simp [singletonBox_dir]
    · intro S
      change (G.map (liftBox e) ++ sing).countP (fun b => decide (b.dir = S)) ≤ r
      rw [List.countP_append]
      by_cases hS : S.card = 1
      · have hA0 : (G.map (liftBox e)).countP
            (fun b => decide (b.dir = S)) = 0 := by
          rw [List.countP_eq_zero]
          intro b hb
          rw [List.mem_map] at hb
          obtain ⟨g, hgG, rfl⟩ := hb
          have h2 : 2 ≤ g.dir.card := by simpa [liftBox] using hAdm.1 g hgG
          have hne : g.dir ≠ S := by
            intro h
            rw [h] at h2
            omega
          simp [hne]
        have hB : sing.countP (fun b => decide (b.dir = S)) ≤ r :=
          countP_singletonPart_le r hp S
        rw [hA0, Nat.zero_add]
        exact hB
      · have hB0 : sing.countP (fun b => decide (b.dir = S)) = 0 := by
          rw [List.countP_eq_zero]
          intro b hb
          rw [List.mem_flatMap] at hb
          obtain ⟨i, -, hbi⟩ := hb
          obtain ⟨t, rfl⟩ := (mem_singletonBoxes).mp hbi
          have hdir : (singletonBox (p := p) r hp i t).dir = {i} := rfl
          have hne : (singletonBox (p := p) r hp i t).dir ≠ S := by
            intro h
            apply hS
            rw [← h, hdir]
            simp
          have hne' : ({i} : Finset (Fin n)) ≠ S := by
            simpa [hdir] using hne
          simp [hne']
        have hA : (G.map (liftBox e)).countP
            (fun b => decide (b.dir = S)) ≤ r := by
          rw [List.countP_map]
          have hpred : ((fun b : Box p => decide (b.dir = S)) ∘ liftBox e) =
              (fun b : Box q => decide (b.dir = S)) := by
            funext b
            rfl
          rw [hpred]
          exact hAdm.2 S
        rw [hB0, Nat.add_zero]
        exact hA

/-- The free-box normalization is an equivalence for `r`-admissible covers. -/
theorem exists_full_cover_iff_exists_free_cover
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (p : Fin n → ℕ)
    (hp : ∀ i, r + 2 ≤ p i) :
    (∃ F : List (Box p), Covers p F ∧ AdmissibleFull r p F) ↔
      ∃ G : List (Box (fun i => p i - r)),
        Covers (fun i => p i - r) G ∧
          Admissible r (fun i => p i - r) G := by
  constructor
  · rintro ⟨F, hF, hAdm⟩
    exact normalization_free_cover hn r hr p hp F hF hAdm
  · rintro ⟨G, hG, hAdm⟩
    exact recovery_full_cover hn r hr p
      (fun i => by have := hp i; omega) G hG hAdm

/-- Direct consequence of normalization and the already-proved normalized SCAL
inequality: every `r`-admissible full-box cover of `B_n(p)` satisfies
`1 ≤ U(q,r,c)` with `q i = p i - r` for every `1 ≤ c i ≤ q i`. -/
theorem scal_of_cover
    (hn : 0 < n) (r : ℕ) (hr : 1 ≤ r) (p : Fin n → ℕ)
    (hp : ∀ i, r + 2 ≤ p i)
    (F : List (Box p)) (hF : Covers p F) (hAdm : AdmissibleFull r p F)
    (c : Fin n → ℝ)
    (hc : ∀ i, 1 ≤ c i ∧ c i ≤ ((p i - r : ℕ) : ℝ)) :
    1 ≤ U (fun i => p i - r) r c := by
  obtain ⟨G, hGcov, hGadm⟩ :=
    normalization_free_cover hn r hr p hp F hF hAdm
  have hq : ∀ i, 2 ≤ p i - r := by
    intro i
    have := hp i
    omega
  exact scal_statement_proof hn r hr (fun i => p i - r) hq G hGcov hGadm c hc

end

end SquarefreeBoxCover
