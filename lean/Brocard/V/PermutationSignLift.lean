-- --- Imports --- --

import Brocard.V.AlternatingPositive

/-!
Claim V5.18. On any finite group, the prime-power congruences lift to a
difference of two permutation characters. The same finite actions realize
every nontrivial subgroup mark with a common sign, and all their mark
differences depend only on subgroup order.
-/

namespace Brocard.Alternating

-- --- Local character data --- --

----------------------------------------------------------------
/-- Signs are required for primes dividing N. Other values are immaterial. -/
def SignChoice (N : ℕ) (ε : ℕ → ℤ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ N → ε p = 1 ∨ ε p = -1

----------------------------------------------------------------
/-- The entire prime-power factor of N divides the signed difference. -/
def SignCongruences (N : ℕ) (m : ℤ) (ε : ℕ → ℤ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ N → ((p ^ N.factorization p : ℕ) : ℤ) ∣ m - ε p

variable {G : Type} [Group G]

----------------------------------------------------------------
/-- Prescribed signs on all nonidentity elements of prime-power order,
with no restriction on the remaining elements. -/
def LocalSigns (m : ℤ) (ε : ℕ → ℤ) (χ : G → ℂ) : Prop :=
  χ 1 = (m : ℂ) ∧ ∀ p : ℕ, p.Prime → p ∣ Nat.card G → ∀ g : G, g ≠ 1 →
    (∃ j : ℕ, orderOf g = p ^ j) → χ g = (ε p : ℂ)

end Brocard.Alternating

namespace Brocard.Alternating

open scoped Classical

variable {G : Type} [Group G]

-- --- Fibers of the regular action --- --

----------------------------------------------------------------
/-- Inversion turns the orbits of left multiplication by H into left cosets. -/
private def cosetOf (H : Subgroup G) (y : G) : G ⧸ H := QuotientGroup.mk y⁻¹

----------------------------------------------------------------
/-- Two points in the same fiber differ by an element acting on the left. -/
private theorem coset_eq {H : Subgroup G} {y z : G} :
    cosetOf H y = cosetOf H z ↔ y * z⁻¹ ∈ H := by
  simp only [cosetOf, QuotientGroup.eq, inv_inv]

----------------------------------------------------------------
/-- Every coset is represented by some point of the regular action. -/
private theorem coset_surjective (H : Subgroup G) : Function.Surjective (cosetOf H) := by
  intro c
  obtain ⟨z, rfl⟩ := QuotientGroup.mk_surjective c
  exact ⟨z⁻¹, by simp [cosetOf]⟩

----------------------------------------------------------------
/-- Translation identifies a whole fiber with the acting subgroup. -/
private theorem fiber_card (H : Subgroup G) (c : G ⧸ H) :
    Nat.card {y : G // cosetOf H y = c} = Nat.card H := by
  obtain ⟨z, rfl⟩ := coset_surjective H c
  let e : {y : G // cosetOf H y = cosetOf H z} ≃ H :=
    { toFun := fun y => ⟨y.val * z⁻¹, coset_eq.mp y.property⟩
      invFun := fun h => ⟨h.val * z, coset_eq.mpr (by simp)⟩
      left_inv := fun y => Subtype.ext (inv_mul_cancel_right y.val z)
      right_inv := fun h => Subtype.ext (mul_inv_cancel_right h.val z) }
  exact Nat.card_congr e

variable [Fintype G] {k : ℕ}

----------------------------------------------------------------
/-- Lift a collection of cosets to its union in G. -/
private noncomputable def liftCosets (H : Subgroup G) (s : Finset (G ⧸ H)) : Finset G :=
  Finset.univ.filter fun y => cosetOf H y ∈ s

----------------------------------------------------------------
/-- Each chosen coset contributes exactly d elements to the union. -/
private theorem liftCosets_card (H : Subgroup G) (s : Finset (G ⧸ H)) :
    (liftCosets H s).card = s.card * Nat.card H := by
  have hc (c : G ⧸ H) : (Finset.univ.filter fun y => cosetOf H y = c).card =
      Nat.card H := by
    rw [← Fintype.card_subtype, ← Nat.card_eq_fintype_card, fiber_card]
  rw [liftCosets, ← Finset.sum_card_fiberwise_eq_card_filter, Finset.sum_congr rfl
    (fun c _ => hc c), Finset.sum_const, smul_eq_mul]

----------------------------------------------------------------
/-- Projecting the union recovers exactly the selected cosets. -/
private theorem image_liftCosets (H : Subgroup G) (s : Finset (G ⧸ H)) :
    (liftCosets H s).image (cosetOf H) = s := by
  ext c
  constructor
  · intro hc
    obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hc
    exact (Finset.mem_filter.mp hy).2
  · intro hc
    obtain ⟨y, rfl⟩ := coset_surjective H c
    exact Finset.mem_image.mpr ⟨y, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hc⟩, rfl⟩

----------------------------------------------------------------
/-- A fixed subset is saturated under the subgroup action. -/
private theorem liftCosets_image (H : Subgroup G) (u : Block G k) (hu : ∀ g ∈ H, g • u = u) :
    liftCosets H (u.val.image (cosetOf H)) = u.val := by
  ext y
  simp only [liftCosets, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
  constructor
  · rintro ⟨z, hz, he⟩
    have hm : (y * z⁻¹) • u = u :=
      hu _ (coset_eq.mp he.symm)
    rw [← (Block.smul_eq_iff _ _).mp hm]
    exact Finset.mem_map.mpr ⟨z, hz, inv_mul_cancel_right _ _⟩
  · intro hy
    exact ⟨y, hy, rfl⟩

----------------------------------------------------------------
/-- Conversely any union of these fibers is invariant. -/
private theorem liftCosets_fixed (H : Subgroup G) (s : Finset (G ⧸ H))
    (h : (liftCosets H s).card = k) :
    let u : Block G k := ⟨liftCosets H s, h⟩
    ∀ x ∈ H, x • u = u := by
  intro u x hx
  rw [Block.smul_eq_iff]
  apply Finset.eq_of_subset_of_card_le _ (by rw [Finset.card_map])
  intro y hy
  obtain ⟨z, hz, rfl⟩ := Finset.mem_map.mp hy
  have hc : cosetOf H (x * z) = cosetOf H z :=
    coset_eq.mpr (by rw [mul_inv_cancel_right]; exact hx)
  exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hc.symm ▸ (Finset.mem_filter.mp hz).2⟩

-- --- Counting invariant subsets --- --

----------------------------------------------------------------
/-- Any fixed subset has size divisible by the order of the acting subgroup. -/
private theorem size_fixed (H : Subgroup G) (u : Block G k) (hu : ∀ g ∈ H, g • u = u) :
    (u.val.image (cosetOf H)).card * Nat.card H = k := by
  rw [← liftCosets_card, liftCosets_image H u hu, u.property]

----------------------------------------------------------------
/-- Counting unions of cosets gives an exact formula at every subgroup. -/
theorem regular_subset_subgroup_count (H : Subgroup G) (k : ℕ) :
    Nat.card {u : Block G k // ∀ g ∈ H, g • u = u} =
      if Nat.card H ∣ k then (Nat.card G / Nat.card H).choose (k / Nat.card H) else 0 := by
  split_ifs with hd
  · let Q := G ⧸ H
    letI : Fintype Q := Fintype.ofFinite Q
    have hQ : Fintype.card Q = Nat.card G / Nat.card H := by
      rw [← Nat.card_eq_fintype_card]
      apply Nat.eq_div_of_mul_eq_left (Nat.card_pos (α := H)).ne'
      exact H.index_mul_card
    let e : {u : Block G k // ∀ g ∈ H, g • u = u} ≃ {s : Finset Q // s.card = k / Nat.card H} :=
      { toFun := fun u => ⟨u.val.val.image (cosetOf H),
          Nat.eq_div_of_mul_eq_left (Nat.card_pos (α := H)).ne' (size_fixed H u.val u.property)⟩
        invFun := fun s =>
          let h : (liftCosets H s.val).card = k := by
            rw [liftCosets_card, s.property, Nat.div_mul_cancel hd]
          ⟨⟨liftCosets H s.val, h⟩, liftCosets_fixed H s.val h⟩
        left_inv := fun u => Subtype.ext (Subtype.ext (liftCosets_image H u.val u.property))
        right_inv := fun s => Subtype.ext (image_liftCosets H s.val) }
    rw [Nat.card_congr e, Nat.card_eq_fintype_card, Fintype.card_finset_len, hQ]
  · apply Nat.card_eq_zero.mpr
    left
    refine ⟨fun u => hd ?_⟩
    rw [← size_fixed H u.val u.property]
    exact dvd_mul_left _ _

end Brocard.Alternating

namespace Brocard.Alternating

noncomputable section

-- --- Finite actions --- --

----------------------------------------------------------------
/-- A finite set with a group action. The action is part of the witness. -/
structure FiniteAction (G : Type) [Group G] where
  points : Type
  [finite : Finite points]
  [action : MulAction G points]

attribute [local instance] FiniteAction.finite FiniteAction.action

variable {G : Type} [Group G]

namespace FiniteAction

----------------------------------------------------------------
/-- The number of points fixed by every element of a subgroup. -/
def mark (X : FiniteAction G) (H : Subgroup G) : ℤ :=
  Nat.card {x : X.points // ∀ g ∈ H, g • x = x}

----------------------------------------------------------------
/-- The complex permutation representation attached to the action. -/
def rep (X : FiniteAction G) : FDRep ℂ G := permutationRep G X.points

----------------------------------------------------------------
/-- Fixed-point interpolation in the integers gives genuine complex characters. -/
theorem character (X : FiniteAction G) (g : G) :
    X.rep.character g = (X.mark (Subgroup.zpowers g) : ℂ) := by
  rw [rep, permutationRep_character, mark, Int.cast_natCast]
  apply congrArg Nat.cast
  apply Nat.card_congr
  apply Equiv.subtypeEquivRight
  intro x
  constructor
  · intro hx h hh
    exact MulAction.mem_stabilizer_iff.mp
      ((Subgroup.zpowers_le.mpr (MulAction.mem_stabilizer_iff.mpr hx)) hh)
  · intro hx
    exact hx _ (Subgroup.mem_zpowers _)

----------------------------------------------------------------
/-- Disjoint union of finite G-sets. -/
def union (X Y : FiniteAction G) : FiniteAction G := ⟨X.points ⊕ Y.points⟩

----------------------------------------------------------------
/-- Cartesian product with diagonal action. -/
def pair (X Y : FiniteAction G) : FiniteAction G := ⟨X.points × Y.points⟩

----------------------------------------------------------------
/-- The empty action realizes zero. -/
def emptyAction (G : Type) [Group G] : FiniteAction G where
  points := Empty
  action := { smul := fun _ x => x, one_smul := fun _ => rfl, mul_smul := fun _ _ _ => rfl }

----------------------------------------------------------------
/-- One fixed point realizes the multiplicative identity. -/
def pointAction (G : Type) [Group G] : FiniteAction G := ⟨PUnit⟩

----------------------------------------------------------------
/-- A fixed point of a disjoint union lies in exactly one summand. -/
theorem mark_union (X Y : FiniteAction G) : (X.union Y).mark = X.mark + Y.mark := by
  funext H
  let e : {z : X.points ⊕ Y.points // ∀ g ∈ H, g • z = z} ≃
      {x : X.points // ∀ g ∈ H, g • x = x} ⊕ {y : Y.points // ∀ g ∈ H, g • y = y} :=
    { toFun := fun
        | ⟨Sum.inl x, hx⟩ => Sum.inl ⟨x, fun g hg => Sum.inl.inj (hx g hg)⟩
        | ⟨Sum.inr y, hy⟩ => Sum.inr ⟨y, fun g hg => Sum.inr.inj (hy g hg)⟩
      invFun := fun
        | Sum.inl ⟨x, hx⟩ => ⟨Sum.inl x, fun g hg => congrArg Sum.inl (hx g hg)⟩
        | Sum.inr ⟨y, hy⟩ => ⟨Sum.inr y, fun g hg => congrArg Sum.inr (hy g hg)⟩
      left_inv := by rintro ⟨x | y, h⟩ <;> rfl
      right_inv := by rintro (⟨x, h⟩ | ⟨y, h⟩) <;> rfl }
  change (Nat.card {z : X.points ⊕ Y.points // ∀ g ∈ H, g • z = z} : ℤ) = X.mark H + Y.mark H
  rw [Nat.card_congr e, Nat.card_sum, Nat.cast_add]
  rfl

----------------------------------------------------------------
/-- A pair is fixed exactly when both entries are fixed. -/
theorem mark_pair (X Y : FiniteAction G) : (X.pair Y).mark = X.mark * Y.mark := by
  funext H
  let e : {z : X.points × Y.points // ∀ g ∈ H, g • z = z} ≃
      {x : X.points // ∀ g ∈ H, g • x = x} × {y : Y.points // ∀ g ∈ H, g • y = y} :=
    { toFun := fun z => (⟨z.val.1, fun g hg => congrArg Prod.fst (z.property g hg)⟩,
        ⟨z.val.2, fun g hg => congrArg Prod.snd (z.property g hg)⟩)
      invFun := fun p => ⟨(p.1.val, p.2.val), fun g hg => Prod.ext (p.1.property g hg) (p.2.property g hg)⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  change (Nat.card {z : X.points × Y.points // ∀ g ∈ H, g • z = z} : ℤ) = X.mark H * Y.mark H
  rw [Nat.card_congr e, Nat.card_prod, Nat.cast_mul]
  rfl

----------------------------------------------------------------
/-- The empty action contributes no fixed points. -/
theorem mark_empty (G : Type) [Group G] : (emptyAction G).mark = 0 := by
  funext g
  simp [mark, emptyAction]

----------------------------------------------------------------
/-- The point action contributes one fixed point everywhere. -/
theorem mark_point (G : Type) [Group G] : (pointAction G).mark = 1 := by
  funext g
  simp [mark, pointAction]

end FiniteAction

-- --- The ring of virtual permutation characters --- --

open FiniteAction

----------------------------------------------------------------
/-- The image of the Burnside ring under the fixed-point character map. -/
def permutationMarkRing (G : Type) [Group G] : Subring (Subgroup G → ℤ) where
  carrier := {f | ∃ X Y : FiniteAction G, f = X.mark - Y.mark}
  zero_mem' := ⟨emptyAction G, emptyAction G, (sub_self _).symm⟩
  one_mem' := ⟨pointAction G, emptyAction G, by simp only [mark_point, mark_empty, sub_zero]⟩
  neg_mem' := by
    rintro f ⟨X, Y, rfl⟩
    exact ⟨Y, X, neg_sub _ _⟩
  add_mem' := by
    rintro f g ⟨X, Y, rfl⟩ ⟨U, V, rfl⟩
    exact ⟨X.union U, Y.union V, by rw [mark_union, mark_union]; ring⟩
  mul_mem' := by
    rintro f g ⟨X, Y, rfl⟩ ⟨U, V, rfl⟩
    exact ⟨(X.pair U).union (Y.pair V), (X.pair V).union (Y.pair U),
      by simp only [mark_union, mark_pair]; ring⟩

----------------------------------------------------------------
/-- Every permutation character lies in this ring. -/
theorem mark_mem (X : FiniteAction G) : X.mark ∈ permutationMarkRing G :=
  ⟨X, emptyAction G, by rw [mark_empty, sub_zero]⟩

----------------------------------------------------------------
/-- Integral constants are available on every group. -/
theorem constant_mem (G : Type) [Group G] (d : ℤ) : (fun _ : Subgroup G => d) ∈ permutationMarkRing G := by
  simpa only [show (d : Subgroup G → ℤ) = (fun _ => d) by funext g; simp] using intCast_mem (permutationMarkRing G) d

----------------------------------------------------------------
/-- Complex realizations use the very same two G-sets. -/
theorem realize_permutation {f : Subgroup G → ℤ} (hf : f ∈ permutationMarkRing G) :
    ∃ X Y : FiniteAction G, ∀ g, X.rep.character g - Y.rep.character g = (f (Subgroup.zpowers g) : ℂ) := by
  obtain ⟨X, Y, rfl⟩ := hf
  exact ⟨X, Y, fun g => by rw [character, character, Pi.sub_apply, Int.cast_sub]⟩

end
end Brocard.Alternating

namespace Brocard.Alternating

open scoped Classical

noncomputable section

-- --- A unit in the binomial formula --- --

----------------------------------------------------------------
/-- Removing a trailing zero from both base-ℓ expansions preserves the binomial
coefficient modulo ℓ. Iterating leaves a choice of one element. -/
private theorem choose_power_mod {ℓ : ℕ} (hℓ : ℓ.Prime) (u a : ℕ) :
    (u * ℓ ^ a).choose (ℓ ^ a) ≡ u [MOD ℓ] := by
  letI : Fact ℓ.Prime := ⟨hℓ⟩
  induction a with
  | zero => simp [Nat.ModEq.refl]
  | succ a ih =>
    rw [pow_succ, ← mul_assoc]
    apply Choose.choose_modEq_choose_mod_mul_choose_div_nat.trans
    rw [Nat.mul_mod_left, Nat.mul_mod_left, Nat.choose_zero_right, one_mul,
      Nat.mul_div_cancel _ hℓ.pos, Nat.mul_div_cancel _ hℓ.pos]
    exact ih

----------------------------------------------------------------
/-- Choosing exactly the full ℓ-part of an integer gives an ℓ-unit. -/
private theorem choose_part_unit {ℓ n : ℕ} (hℓ : ℓ.Prime) (hn : n ≠ 0) :
    ¬ ℓ ∣ n.choose (ℓ ^ n.factorization ℓ) := by
  have hc := choose_power_mod hℓ (n / ℓ ^ n.factorization ℓ) (n.factorization ℓ)
  rw [Nat.div_mul_cancel (Nat.ordProj_dvd n ℓ)] at hc
  exact fun h => Nat.not_dvd_ordCompl hℓ hn ((hc.dvd_iff (dvd_refl _)).mp h)

-- --- Interpolation on the subgroup marks --- --

----------------------------------------------------------------
/-- All primes in d carry the given sign. The condition is vacuous for d = 1. -/
def UniformSign (ε : ℕ → ℤ) (d : ℕ) (e : ℤ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ d → ε p = e

variable {G : Type} [Group G] [Fintype G] {ℓ : ℕ} {ε : ℕ → ℤ} {e : ℤ}

----------------------------------------------------------------
/-- At subgroup H use subsets of size |H| times the ℓ-part of the index. -/
private def separatingAction (ℓ : ℕ) (H : Subgroup G) : FiniteAction G :=
  ⟨Block G (Nat.card H * ℓ ^ (Nat.card G / Nat.card H).factorization ℓ)⟩

----------------------------------------------------------------
/-- Its mark at H is a unit modulo ℓ, even if ℓ divides |H|. -/
private theorem separating_unit (hℓ : ℓ.Prime) (H : Subgroup G) :
    ¬ (ℓ : ℤ) ∣ (separatingAction ℓ H).mark H := by
  let j := (Nat.card G / Nat.card H).factorization ℓ
  change ¬ (ℓ : ℤ) ∣ (Nat.card {u : Block G (Nat.card H * ℓ ^ j) //
    ∀ g ∈ H, g • u = u} : ℤ)
  rw [regular_subset_subgroup_count, if_pos (dvd_mul_right _ _),
    Nat.mul_div_right _ Nat.card_pos, Int.natCast_dvd_natCast]
  exact choose_part_unit hℓ (Nat.div_pos (Nat.le_of_dvd Nat.card_pos H.card_subgroup_dvd_card)
    Nat.card_pos).ne'

----------------------------------------------------------------
/-- If every prime in H has the chosen sign, then so does every prime of any
subgroup fixing one of these subsets. Only ℓ can occur outside the primes of H. -/
private theorem separating_zero (hℓ : ℓ.Prime) (he : ℓ ∣ Nat.card G → ε ℓ = e)
    (H K : Subgroup G) (hH : UniformSign ε (Nat.card H) e)
    (hK : ¬ UniformSign ε (Nat.card K) e) : (separatingAction ℓ H).mark K = 0 := by
  let j := (Nat.card G / Nat.card H).factorization ℓ
  have hd : ¬ Nat.card K ∣ Nat.card H * ℓ ^ j := by
    intro hd
    apply hK
    intro p hp hpk
    rcases hp.dvd_mul.mp (hpk.trans hd) with h | h
    · exact hH p hp h
    have heq : p = ℓ := (Nat.prime_dvd_prime_iff_eq hp hℓ).mp (hp.dvd_of_dvd_pow h)
    subst p
    exact he (hpk.trans K.card_subgroup_dvd_card)
  change (Nat.card {u : Block G (Nat.card H * ℓ ^ j) // ∀ g ∈ K, g • u = u} : ℤ) = 0
  rw [regular_subset_subgroup_count, if_neg hd, Nat.cast_zero]

----------------------------------------------------------------
/-- Multiply one vanishing factor per selected subgroup. The common value on
the complement is the product of the diagonal marks and is prime to ℓ. -/
private theorem separating_product (hℓ : ℓ.Prime) (he : ℓ ∣ Nat.card G → ε ℓ = e) :
    ∃ D : ℤ, ¬ (ℓ : ℤ) ∣ D ∧ ∃ f ∈ permutationMarkRing G, ∀ K : Subgroup G,
      f K = if UniformSign ε (Nat.card K) e then 0 else D := by
  let A := {H : Subgroup G // UniformSign ε (Nat.card H) e}
  letI : Fintype A := Fintype.ofFinite A
  let v (H : A) := (separatingAction ℓ H.val).mark
  let D := ∏ H : A, v H H.val
  let f := ∏ H : A, ((fun _ : Subgroup G => v H H.val) - v H)
  refine ⟨D, ?_, f, ?_, ?_⟩
  · exact (Nat.prime_iff_prime_int.mp hℓ).not_dvd_finset_prod
      (fun H _ => separating_unit hℓ H.val)
  · apply (permutationMarkRing G).prod_mem
    intro H _
    exact (permutationMarkRing G).sub_mem (constant_mem _ _) (mark_mem _)
  · intro K
    dsimp only [f]
    rw [Finset.prod_apply]
    split_ifs with hK
    · exact Finset.prod_eq_zero (Finset.mem_univ (⟨K, hK⟩ : A)) (sub_self _)
    · apply Finset.prod_congr rfl
      intro H _
      change v H H.val - (separatingAction ℓ H.val).mark K = v H H.val
      rw [separating_zero hℓ he _ _ H.property hK, sub_zero]

-- --- Setting the degree --- --

----------------------------------------------------------------
/-- The regular mark is concentrated at the trivial subgroup. -/
private def regularMark (G : Type) [Group G] : Subgroup G → ℤ :=
  fun H => if Nat.card H = 1 then (Nat.card G : ℤ) else 0

----------------------------------------------------------------
/-- The action on singletons is the regular action. -/
private theorem regularMark_mem (G : Type) [Group G] [Fintype G] :
    regularMark G ∈ permutationMarkRing G := by
  let X : FiniteAction G := ⟨Block G 1⟩
  have h : regularMark G = X.mark := by
    funext H
    change (if Nat.card H = 1 then (Nat.card G : ℤ) else 0) =
      (Nat.card {u : Block G 1 // ∀ g ∈ H, g • u = u} : ℤ)
    simp only [regular_subset_subgroup_count, Nat.dvd_one]
    split_ifs with h
    · rw [h, Nat.div_one, Nat.div_one, Nat.choose_one_right]
    · simp
  rw [h]
  exact mark_mem X

----------------------------------------------------------------
/-- A scaled prescription includes the degree, a function of subgroup order,
and the sign at each nontrivial subgroup with a common prime sign. -/
def ScaledMarks (m : ℤ) (ε : ℕ → ℤ) (d : ℤ) (f : Subgroup G → ℤ) : Prop :=
  f ⊥ = d * m ∧
  (∀ H K : Subgroup G, Nat.card H = Nat.card K → f H = f K) ∧
  ∀ H : Subgroup G, H ≠ ⊥ → ∀ s : ℤ, UniformSign ε (Nat.card H) s → f H = d * s

----------------------------------------------------------------
/-- At every prime, including those outside the group order, a sign can be
chosen so that the degree correction has an integral coefficient. -/
private theorem local_choice {N : ℕ} {m : ℤ} (hℓ : ℓ.Prime)
    (hs : SignChoice N ε) (hc : SignCongruences N m ε) :
    ∃ e b : ℤ, (e = 1 ∨ e = -1) ∧ (ℓ ∣ N → ε ℓ = e) ∧
      m - e = ((ℓ ^ N.factorization ℓ : ℕ) : ℤ) * b := by
  by_cases hd : ℓ ∣ N
  · obtain ⟨b, hb⟩ := hc ℓ hℓ hd
    exact ⟨ε ℓ, b, hs ℓ hℓ hd, fun _ => rfl, hb⟩
  · exact ⟨1, m - 1, .inl rfl, fun h => (hd h).elim, by
      simp [Nat.factorization_eq_zero_of_not_dvd hd]⟩

----------------------------------------------------------------
/-- Correct the degree by a multiple of the regular mark. For each prime
this realizes the prescription with a multiplier avoiding that prime. -/
private theorem local_multiplier {m : ℤ} (hℓ : ℓ.Prime)
    (hs : SignChoice (Nat.card G) ε) (hc : SignCongruences (Nat.card G) m ε) :
    ∃ d : ℤ, ¬ (ℓ : ℤ) ∣ d ∧ ∃ f ∈ permutationMarkRing G, ScaledMarks m ε d f := by
  obtain ⟨e, b, he, heℓ, hb⟩ := local_choice hℓ hs hc
  obtain ⟨D, hD, f, hf, hval⟩ := separating_product hℓ heℓ
  let L := ℓ ^ (Nat.card G).factorization ℓ
  let U := Nat.card G / L
  let F : Subgroup G → ℤ := fun H => (U : ℤ) * e * (D - 2 * f H) + D * b * regularMark G H
  have hF : F ∈ permutationMarkRing G := by
    apply (permutationMarkRing G).add_mem
    · exact (permutationMarkRing G).mul_mem (constant_mem _ ((U : ℤ) * e))
        ((permutationMarkRing G).sub_mem (constant_mem _ D)
          ((permutationMarkRing G).mul_mem (constant_mem _ 2) hf))
    · exact (permutationMarkRing G).mul_mem (constant_mem _ (D * b)) (regularMark_mem G)
  refine ⟨(U : ℤ) * D, ?_, F, hF, ?_, ?_, ?_⟩
  · apply (Nat.prime_iff_prime_int.mp hℓ).not_dvd_mul _ hD
    rw [Int.natCast_dvd_natCast]
    exact Nat.not_dvd_ordCompl hℓ Nat.card_pos.ne'
  · have hbot : UniformSign ε 1 e := fun _ hp hd => (hp.not_dvd_one hd).elim
    have hu : (Nat.card G : ℤ) = (L : ℤ) * U := by
      exact_mod_cast (Nat.ordProj_mul_ordCompl_eq_self (Nat.card G) ℓ).symm
    have hm : m = e + (L : ℤ) * b := by rw [← show m - e = (L : ℤ) * b from hb]; ring
    simp only [F, hval, if_pos hbot, regularMark, Subgroup.card_bot, if_true]
    rw [hu, hm]
    ring
  · intro H K h
    simp only [F, hval, regularMark, h]
  · intro H hH s hunif
    have hn := mt Subgroup.card_eq_one.mp hH
    obtain ⟨p, hp, hd⟩ := Nat.exists_prime_and_dvd hn
    have hsign := hs p hp (hd.trans H.card_subgroup_dvd_card)
    have hps := hunif p hp hd
    simp only [F, hval, regularMark, if_neg hn, mul_zero, add_zero]
    split_ifs with h
    · rw [show s = e from hps.symm.trans (h p hp hd)]
      ring
    · have hse : s ≠ e := fun heq => h (heq ▸ hunif)
      rw [show s = -e by omega]
      ring

-- --- Combining local constructions --- --

----------------------------------------------------------------
/-- Multipliers realized by virtual G-sets form an ideal in the integers. -/
private def multipliers (G : Type) [Group G] (m : ℤ) (ε : ℕ → ℤ) : Ideal ℤ where
  carrier := {d | ∃ f ∈ permutationMarkRing G, ScaledMarks m ε d f}
  zero_mem' := by
    refine ⟨0, (permutationMarkRing G).zero_mem, ?_⟩
    simp [ScaledMarks]
  add_mem' := by
    rintro a b ⟨f, hf, fa, fo, fs⟩ ⟨g, hg, gb, go, gs⟩
    refine ⟨f + g, (permutationMarkRing G).add_mem hf hg, ?_, ?_, ?_⟩
    · rw [Pi.add_apply, fa, gb, add_mul]
    · intro H K h
      rw [Pi.add_apply, Pi.add_apply, fo H K h, go H K h]
    · intro H hH s hs
      rw [Pi.add_apply, fs H hH s hs, gs H hH s hs, add_mul]
  smul_mem' := by
    rintro a b ⟨f, hf, fb, fo, fs⟩
    refine ⟨(fun _ => a) * f, (permutationMarkRing G).mul_mem (constant_mem _ a) hf, ?_, ?_, ?_⟩
    · rw [Pi.mul_apply, fb, smul_eq_mul, mul_assoc]
    · intro H K h
      rw [Pi.mul_apply, Pi.mul_apply, fo H K h]
    · intro H hH s hs
      rw [Pi.mul_apply, fs H hH s hs, smul_eq_mul, mul_assoc]

----------------------------------------------------------------
/-- An ideal containing an element prime to ℓ for every prime ℓ has unit generator. -/
private theorem one_mem_of_local (I : Ideal ℤ)
    (h : ∀ ℓ : ℕ, ℓ.Prime → ∃ d ∈ I, ¬ (ℓ : ℤ) ∣ d) : 1 ∈ I := by
  obtain ⟨a, ha⟩ := Submodule.IsPrincipal.principal I
  change I = Ideal.span {a} at ha
  have hu : a.natAbs = 1 := by
    by_contra hn
    obtain ⟨ℓ, hℓ, hd⟩ := Nat.exists_prime_and_dvd hn
    obtain ⟨d, hi, hnd⟩ := h ℓ hℓ
    rw [ha, Ideal.mem_span_singleton] at hi
    exact hnd ((Int.ofNat_dvd_left.mpr hd).trans hi)
  rw [ha, Ideal.mem_span_singleton, ← Int.natAbs_dvd, hu, Nat.cast_one]

----------------------------------------------------------------
/-- For any finite group, the prime-power congruences give two finite G-sets
whose difference has the requested degree and the prescribed mark on every
nontrivial subgroup with a common prime sign. All marks depend only on subgroup order. -/
theorem exists_permutation_marks {m : ℤ} (hs : SignChoice (Nat.card G) ε)
    (hc : SignCongruences (Nat.card G) m ε) :
    ∃ X Y : FiniteAction G, (X.mark - Y.mark) ⊥ = m ∧
      (∀ H K : Subgroup G, Nat.card H = Nat.card K →
        (X.mark - Y.mark) H = (X.mark - Y.mark) K) ∧
      ∀ H : Subgroup G, H ≠ ⊥ → ∀ s : ℤ, UniformSign ε (Nat.card H) s →
        (X.mark - Y.mark) H = s := by
  have h : 1 ∈ multipliers G m ε := by
    apply one_mem_of_local
    intro ℓ hℓ
    obtain ⟨d, hd, hf⟩ := local_multiplier hℓ hs hc
    exact ⟨d, hf, hd⟩
  obtain ⟨f, ⟨X, Y, rfl⟩, hdeg, horder, hunif⟩ := h
  exact ⟨X, Y, by simpa using hdeg, horder, fun H hH s hu => by simpa using hunif H hH s hu⟩

-- --- Passing from marks to characters --- --

omit [Fintype G] in
----------------------------------------------------------------
/-- The order conditions on subgroups give the element values on cyclic subgroups. -/
theorem permutation_trace_of_marks {m : ℤ} {X Y : FiniteAction G}
    (hdeg : (X.mark - Y.mark) ⊥ = m)
    (hu : ∀ H : Subgroup G, H ≠ ⊥ → ∀ s : ℤ, UniformSign ε (Nat.card H) s →
      (X.mark - Y.mark) H = s) :
    LocalSigns m ε (X.rep.character - Y.rep.character) ∧
    ∀ g : G, g ≠ 1 → ∀ s : ℤ, UniformSign ε (orderOf g) s →
      X.rep.character g - Y.rep.character g = (s : ℂ) := by
  have he (g : G) : X.rep.character g - Y.rep.character g =
      ((X.mark - Y.mark) (Subgroup.zpowers g) : ℂ) := by
    rw [FiniteAction.character, FiniteAction.character, Pi.sub_apply, Int.cast_sub]
  have hall (g : G) (hg : g ≠ 1) (s : ℤ) (hs : UniformSign ε (orderOf g) s) :
      X.rep.character g - Y.rep.character g = (s : ℂ) := by
    have hn : Subgroup.zpowers g ≠ ⊥ := by
      rw [ne_eq, ← Subgroup.card_eq_one, Nat.card_zpowers]
      exact mt orderOf_eq_one_iff.mp hg
    rw [he, hu _ hn s (by rwa [Nat.card_zpowers])]
  refine ⟨⟨?_, ?_⟩, hall⟩
  · have hbot : Subgroup.zpowers (1 : G) = ⊥ := by
      rw [← Subgroup.card_eq_one, Nat.card_zpowers, orderOf_one]
    rw [Pi.sub_apply, he, hbot, hdeg]
  · rintro p hp _ g hg ⟨j, hj⟩
    apply hall g hg
    intro q hq hqd
    rw [hj] at hqd
    rw [(Nat.prime_dvd_prime_iff_eq hq hp).mp (hq.dvd_of_dvd_pow hqd)]

omit [Fintype G] in
----------------------------------------------------------------
/-- On any finite group, the congruences lift to a difference of two permutation
characters. The same finite actions realize every nontrivial subgroup mark with
a common sign, and all their mark differences depend only on subgroup order. -/
theorem exists_permutation_sign_lift [Finite G] {m : ℤ} (hs : SignChoice (Nat.card G) ε)
    (hc : SignCongruences (Nat.card G) m ε) :
    ∃ X Y : FiniteAction G, LocalSigns m ε (X.rep.character - Y.rep.character) ∧
      (∀ H K : Subgroup G, Nat.card H = Nat.card K →
        (X.mark - Y.mark) H = (X.mark - Y.mark) K) ∧
      ∀ H : Subgroup G, H ≠ ⊥ → ∀ s : ℤ, UniformSign ε (Nat.card H) s →
        (X.mark - Y.mark) H = s := by
  letI := Fintype.ofFinite G
  obtain ⟨X, Y, hdeg, horder, hunif⟩ := exists_permutation_marks hs hc
  exact ⟨X, Y, (permutation_trace_of_marks hdeg hunif).1, horder, hunif⟩

end
end Brocard.Alternating
