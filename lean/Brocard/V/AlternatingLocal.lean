-- --- Imports --- --

import Brocard.V.PermutationSignLift

/-!
Claim V5.2. A virtual character of degree m with sign εₚ on every nonidentity
p-element exists exactly when m is congruent to εₚ modulo the full p-part
of the group order for each prime p dividing that order. On the alternating
group for n ≥ 4, in the range 1 < m < √(2n! + 1), existence for some signs
is equivalent to n! + 1 = m².
-/

namespace Brocard.Alternating

variable {G : Type} [Group G]

-- --- Integrality on a Sylow subgroup --- --

----------------------------------------------------------------
/-- For an honest character the average is the dimension of the fixed subspace. -/
private theorem integral_average [Fintype G] (V : FDRep ℂ G) :
    ∃ a : ℤ, ∑ g, V.character g = (Nat.card G : ℂ) * (a : ℂ) := by
  have hv := FDRep.average_char_eq_finrank_invariants V
  have hcard : (Fintype.card G : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  rw [invOf_eq_inv, smul_eq_mul, inv_mul_eq_iff_eq_mul₀ hcard] at hv
  refine ⟨Module.finrank ℂ (Representation.invariants V.ρ), ?_⟩
  rw [Nat.card_eq_fintype_card, Int.cast_natCast, hv]

----------------------------------------------------------------
/-- A virtual character that is constant away from one gives a single divisibility. -/
theorem dvd_degree_sub_constant [Finite G] {m e : ℤ} (V W : FDRep ℂ G)
    (hdeg : V.character 1 - W.character 1 = (m : ℂ))
    (h : ∀ g : G, g ≠ 1 → V.character g - W.character g = (e : ℂ)) :
    (Nat.card G : ℤ) ∣ m - e := by
  classical
  letI := Fintype.ofFinite G
  obtain ⟨a, ha⟩ := integral_average V
  obtain ⟨b, hb⟩ := integral_average W
  have hs : ∑ g, (V.character g - W.character g - (e : ℂ)) = (m : ℂ) - e := by
    rw [Finset.sum_eq_single 1, hdeg]
    · intro g _ hg
      exact sub_eq_zero.mpr (h g hg)
    · simp
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ha, hb, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul, ← Nat.card_eq_fintype_card] at hs
  refine ⟨a - b - e, ?_⟩
  apply Int.cast_injective (α := ℂ)
  push_cast
  rw [← hs]
  ring

----------------------------------------------------------------
/-- On a Sylow subgroup every nonidentity element has the prescribed value. -/
theorem local_sign_congruences [Finite G] {m : ℤ} {ε : ℕ → ℤ} (V W : FDRep ℂ G)
    (h : LocalSigns m ε (V.character - W.character)) :
    SignCongruences (Nat.card G) m ε := by
  intro p hp hdiv
  letI : Fact p.Prime := ⟨hp⟩
  let P : Sylow p G := Classical.choice Sylow.nonempty
  let H := P.toSubgroup
  have hc : Nat.card H = p ^ (Nat.card G).factorization p := P.card_eq_multiplicity
  have hP : IsPGroup p H := IsPGroup.iff_card.mpr ⟨_, hc⟩
  rw [← hc]
  apply dvd_degree_sub_constant (FDRep.of (V.ρ.comp H.subtype))
    (FDRep.of (W.ρ.comp H.subtype)) h.1
  intro x hx
  have hne : x.val ≠ 1 := fun h => hx (Subtype.ext h)
  exact h.2 p hp hdiv x.val hne (by rw [Subgroup.orderOf_coe]; exact IsPGroup.iff_orderOf.mp hP x)

-- --- Existence on arbitrary finite groups --- --

----------------------------------------------------------------
/-- The extension criterion holds for virtual complex characters of any finite group. -/
theorem local_sign_lift_iff [Finite G] {m : ℤ} {ε : ℕ → ℤ} (hs : SignChoice (Nat.card G) ε) :
    (∃ V W : FDRep ℂ G, LocalSigns m ε (V.character - W.character)) ↔
      SignCongruences (Nat.card G) m ε := by
  constructor
  · rintro ⟨V, W, h⟩
    exact local_sign_congruences V W h
  · intro hc
    obtain ⟨X, Y, h, _, _⟩ := exists_permutation_sign_lift hs hc
    exact ⟨X.rep, Y.rep, h⟩

-- --- Positivity on p-subgroups --- --

attribute [local instance] FiniteAction.finite FiniteAction.action

----------------------------------------------------------------
/-- For a nonempty finite action, remove a trivial summand by taking the cycle
space of the graph of parallel edges indexed by its points. -/
private theorem remove_one_point (X : FiniteAction G) (x : X.points) :
    ∃ V : FDRep ℂ G, ∀ g, V.character g = X.rep.character g - 1 := by
  letI : MulAction G Bool :=
    { smul := fun _ b => b, one_smul := fun _ => rfl, mul_smul := fun _ _ _ => rfl }
  let s : X.points → Bool := fun _ => false
  let t : X.points → Bool := fun _ => true
  have hs : ∀ (g : G) (a : X.points), s (g • a) = g • s a := fun _ _ => rfl
  have ht : ∀ (g : G) (a : X.points), t (g • a) = g • t a := fun _ _ => rfl
  have hconn : ∀ b : Bool, Finsupp.single b 1 - Finsupp.single false 1 ∈
      LinearMap.range (graphBoundary s t) := by
    rintro (_ | _)
    · simp
    · exact LinearMap.mem_range.mpr ⟨Finsupp.single x 1, graphBoundary_single s t x⟩
  refine ⟨FDRep.of (V := ↥(LinearMap.ker (graphBoundary s t)))
    (graphCycles s t hs ht), ?_⟩
  intro g
  have hbool : Nat.card {b : Bool // g • b = b} = 2 := by
    change Nat.card {b : Bool // b = b} = 2
    simp
  rw [graphCycles_character s t hs ht false hconn, hbool, FiniteAction.rep, permutationRep_character]
  push_cast
  ring

----------------------------------------------------------------
/-- A trivial action on k points. -/
private def staticPoints (G : Type) [Group G] (k : ℕ) : FiniteAction G where
  points := Fin k
  action := { smul := fun _ i => i, one_smul := fun _ => rfl, mul_smul := fun _ _ _ => rfl }

----------------------------------------------------------------
/-- These points are fixed by every subgroup. -/
private theorem staticPoints_mark (k : ℕ) (H : Subgroup G) :
    (staticPoints G k).mark H = (k : ℤ) := by
  change (Nat.card {x : Fin k // ∀ _g ∈ H, x = x} : ℤ) = _
  simp

----------------------------------------------------------------
/-- A signed regular multiple of positive degree greater than one is honest
when its degree has the same residue as the sign. -/
theorem honest_constant_character [Finite G] {m e : ℤ}
    (hm : 1 < m) (he : e = 1 ∨ e = -1) (hd : (Nat.card G : ℤ) ∣ m - e) :
    ∃ V : FDRep ℂ G, V.character 1 = (m : ℂ) ∧ ∀ g : G, g ≠ 1 → V.character g = (e : ℂ) := by
  obtain ⟨b, hb⟩ := hd
  have hbpos : 0 < b := pos_of_mul_pos_right (by rw [← hb]; omega) (Int.natCast_nonneg _)
  let R : FiniteAction G := ⟨G⟩
  let X := (staticPoints G (e + 1).toNat).union ((staticPoints G b.toNat).pair R)
  have hpoint : Nonempty X.points := ⟨Sum.inr (⟨0, by simpa using hbpos⟩, 1)⟩
  obtain ⟨V, hv⟩ := remove_one_point X (Classical.choice hpoint)
  have heq (g : G) : V.character g = (e : ℂ) + b * (permutationRep G G).character g := by
    have hepos : 0 ≤ e + 1 := by omega
    have hr : (R.mark (Subgroup.zpowers g) : ℂ) = (permutationRep G G).character g :=
      (R.character g).symm
    rw [hv, FiniteAction.character]
    dsimp only [X]
    rw [FiniteAction.mark_union, Pi.add_apply, FiniteAction.mark_pair, Pi.mul_apply,
      staticPoints_mark, staticPoints_mark, Int.toNat_of_nonneg hepos, Int.toNat_of_nonneg hbpos.le]
    push_cast
    rw [hr]
    ring
  refine ⟨V, ?_, ?_⟩
  · rw [heq, regular_one]
    have h : (m : ℂ) - e = Nat.card G * (b : ℂ) := by exact_mod_cast hb
    linear_combination -h
  · intro g hg
    rw [heq, regular_ne_one g hg, mul_zero, add_zero]

----------------------------------------------------------------
/-- For degree greater than one, the restriction of the given virtual character
to each Sylow subgroup is the character of an honest complex representation. -/
theorem honest_on_sylow [Finite G] {m : ℤ} {ε : ℕ → ℤ} (hm : 1 < m)
    (hs : SignChoice (Nat.card G) ε) (V W : FDRep ℂ G)
    (h : LocalSigns m ε (V.character - W.character)) {p : ℕ}
    (hp : p.Prime) (hd : p ∣ Nat.card G) (P : Sylow p G) :
    ∃ T : FDRep ℂ P.toSubgroup, ∀ x : P.toSubgroup,
      T.character x = V.character x.val - W.character x.val := by
  letI : Fact p.Prime := ⟨hp⟩
  have hc : Nat.card P.toSubgroup = p ^ (Nat.card G).factorization p := P.card_eq_multiplicity
  have hP : IsPGroup p P.toSubgroup := IsPGroup.iff_card.mpr ⟨_, hc⟩
  have hdiv : (Nat.card P.toSubgroup : ℤ) ∣ m - ε p := by
    rw [hc]
    exact local_sign_congruences V W h p hp hd
  obtain ⟨T, ht, ht'⟩ := honest_constant_character (G := P.toSubgroup) hm (hs p hp hd) hdiv
  refine ⟨T, ?_⟩
  intro x
  by_cases hx : x = 1
  · subst x
    exact ht.trans h.1.symm
  have hne : x.val ≠ 1 := fun h => hx (Subtype.ext h)
  exact (ht' x hx).trans (h.2 p hp hd x.val hne
    (by rw [Subgroup.orderOf_coe]; exact IsPGroup.iff_orderOf.mp hP x)).symm

end Brocard.Alternating

namespace Brocard.Alternating

variable {N p n : ℕ} {m : ℤ}

-- --- Reassembling the prime powers --- --

----------------------------------------------------------------
/-- Each prime dividing N also divides the corresponding primary factor. -/
theorem dvd_primary_part (hN : N ≠ 0) (hp : p.Prime) (hd : p ∣ N) :
    p ∣ p ^ N.factorization p := by
  simpa only [pow_one] using pow_dvd_pow p ((hp.dvd_iff_one_le_factorization hN).mp hd)

----------------------------------------------------------------
/-- A nonzero integer modulus is the product of its primary factors. -/
theorem dvd_of_primary_parts (hN : N ≠ 0) {z : ℤ}
    (h : ∀ p : ℕ, p.Prime → p ∣ N → ((p ^ N.factorization p : ℕ) : ℤ) ∣ z) :
    (N : ℤ) ∣ z := by
  rw [Int.ofNat_dvd_left, Nat.dvd_iff_prime_pow_dvd_dvd]
  intro p k hp hd
  by_cases hk : k = 0
  · simp [hk]
  have hpn := (dvd_pow_self p hk).trans hd
  exact ((hp.pow_dvd_iff_dvd_ordProj hN).mp hd).trans
    (Int.ofNat_dvd_left.mp (h p hp hpn))

-- --- Neighboring factors --- --

----------------------------------------------------------------
/-- Writing m = 2a + 1 gives two expressions for the same half-product.
Cancel the factor prime to p. This also handles the prime two. -/
private theorem signed_primary_part {a : ℤ} (ha : m - 1 = 2 * a)
    (hd : 2 * (N : ℤ) ∣ m ^ 2 - 1) (hp : p.Prime) :
    ((p ^ N.factorization p : ℕ) : ℤ) ∣ m - 1 ∨
    ((p ^ N.factorization p : ℕ) : ℤ) ∣ m + 1 := by
  have he : m + 1 = 2 * (a + 1) := by omega
  have hu : (N : ℤ) ∣ a * (m + 1) := by
    apply Int.dvd_of_mul_dvd_mul_left (by decide : (2 : ℤ) ≠ 0)
    rwa [← mul_assoc, ← ha, show (m - 1) * (m + 1) = m ^ 2 - 1 by ring]
  have hv : (N : ℤ) ∣ (m - 1) * (a + 1) := by
    apply Int.dvd_of_mul_dvd_mul_left (by decide : (2 : ℤ) ≠ 0)
    rwa [mul_left_comm, ← he, show (m - 1) * (m + 1) = m ^ 2 - 1 by ring]
  have hpN : (p : ℤ) ^ N.factorization p ∣ (N : ℤ) := by
    exact_mod_cast Nat.ordProj_dvd N p
  have hp' := Nat.prime_iff_prime_int.mp hp
  rw [Nat.cast_pow]
  by_cases hpa : (p : ℤ) ∣ a
  · have hnot : ¬ (p : ℤ) ∣ a + 1 := by
      intro h
      exact hp'.not_dvd_one (by simpa using Int.dvd_sub h hpa)
    exact .inl (hp'.pow_dvd_of_dvd_mul_right _ hnot (hpN.trans hv))
  · exact .inr (hp'.pow_dvd_of_dvd_mul_left _ hpa (hpN.trans hu))

----------------------------------------------------------------
/-- A root modulo twice N gives compatible signs on the full primary factors. -/
theorem signs_of_modular_root (hd : 2 * (N : ℤ) ∣ m ^ 2 - 1) :
    ∃ ε : ℕ → ℤ, SignChoice N ε ∧ SignCongruences N m ε := by
  have hm : 2 ∣ m - 1 := by
    have h2 : (2 : ℤ) ∣ (m - 1) * (m + 1) := by
      rw [show (m - 1) * (m + 1) = m ^ 2 - 1 by ring]
      exact (dvd_mul_right _ _).trans hd
    rcases Int.prime_two.dvd_or_dvd h2 with h | h <;> omega
  obtain ⟨a, ha⟩ := hm
  let ε (p : ℕ) : ℤ := if ((p ^ N.factorization p : ℕ) : ℤ) ∣ m - 1 then 1 else -1
  refine ⟨ε, ?_, ?_⟩
  · intro p _ _
    dsimp [ε]
    split <;> simp
  · intro p hp _
    dsimp [ε]
    split_ifs with h
    · exact h
    · simpa only [sub_neg_eq_add] using (signed_primary_part ha hd hp).resolve_left h

----------------------------------------------------------------
/-- Divisibility by each chosen primary factor leaves one extra two in the
complementary neighbor because the degree must be odd. -/
theorem modular_root_of_signs (hN : N ≠ 0) (h2 : 2 ∣ N) {ε : ℕ → ℤ}
    (hs : SignChoice N ε) (hc : SignCongruences N m ε) :
    2 * (N : ℤ) ∣ m ^ 2 - 1 := by
  have he : (2 : ℤ) ∣ m - ε 2 := by
    have h := Int.natCast_dvd_natCast.mpr (dvd_primary_part hN Nat.prime_two h2)
    exact_mod_cast h.trans (hc 2 Nat.prime_two h2)
  have ho : (2 : ℤ) ∣ m - 1 := by
    rcases hs 2 Nat.prime_two h2 with h | h <;> omega
  obtain ⟨a, ha⟩ := ho
  have heq : m ^ 2 - 1 = 2 * (a * (m + 1)) := by
    rw [← mul_assoc, ← ha]
    ring
  rw [heq]
  apply mul_dvd_mul_left
  apply dvd_of_primary_parts hN
  intro p hp hd
  have hm := hc p hp hd
  rcases hs p hp hd with h | h
  · rw [h] at hm
    have h' : a * (m + 1) = (m - 1) * (a + 1) := by
      rw [ha, show m + 1 = 2 * (a + 1) by omega]
      ring
    rw [h']
    exact dvd_mul_of_dvd_left hm _
  · rw [h, sub_neg_eq_add] at hm
    exact dvd_mul_of_dvd_right hm _

----------------------------------------------------------------
/-- Even group order accounts for the extra two in the modulus. -/
theorem sign_congruences_iff_root (hN : N ≠ 0) (h2 : 2 ∣ N) :
    (∃ ε : ℕ → ℤ, SignChoice N ε ∧ SignCongruences N m ε) ↔
      2 * (N : ℤ) ∣ m ^ 2 - 1 :=
  ⟨fun ⟨_, hs, hc⟩ => modular_root_of_signs hN h2 hs hc, signs_of_modular_root⟩

-- --- Specialization to the alternating group --- --

----------------------------------------------------------------
/-- The order of the alternating group is even for n ≥ 4. -/
theorem two_dvd_alternating_card (hn : 4 ≤ n) : 2 ∣ Nat.card (alternatingGroup (Fin n)) := by
  apply Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 2)
  rw [alternating_card (by omega)]
  exact Nat.dvd_factorial (by decide) hn

----------------------------------------------------------------
/-- For the alternating group, the product of the neighboring factors
is a multiple of n! exactly when some prime-power signs are compatible. -/
theorem alternating_sign_congruences_iff (hn : 4 ≤ n) :
    (∃ ε : ℕ → ℤ, SignChoice (Nat.card (alternatingGroup (Fin n))) ε ∧
      SignCongruences (Nat.card (alternatingGroup (Fin n))) m ε) ↔
      (n.factorial : ℤ) ∣ m ^ 2 - 1 := by
  rw [sign_congruences_iff_root Nat.card_pos.ne' (two_dvd_alternating_card hn)]
  have heq : 2 * (Nat.card (alternatingGroup (Fin n)) : ℤ) = n.factorial := by
    exact_mod_cast alternating_card (n := n) (by omega)
  rw [heq]

end Brocard.Alternating

namespace Brocard.Alternating

variable {n : ℕ}

-- --- Exactly what the numerical equation supplies --- --

----------------------------------------------------------------
/-- Existence of a virtual character with some choice of prime-power signs. -/
def HasSignedLift (G : Type) [Group G] (m : ℤ) : Prop :=
  ∃ ε : ℕ → ℤ, SignChoice (Nat.card G) ε ∧
    ∃ V W : FDRep ℂ G, LocalSigns m ε (V.character - W.character)

----------------------------------------------------------------
/-- The extension criterion on alternating groups characterizes modular roots
without any degree bound and includes negative degrees. -/
theorem signed_lift_iff_modular_root (hn : 4 ≤ n) {m : ℤ} :
    HasSignedLift (alternatingGroup (Fin n)) m ↔ (n.factorial : ℤ) ∣ m ^ 2 - 1 := by
  rw [← alternating_sign_congruences_iff hn]
  constructor
  · rintro ⟨ε, hs, h⟩
    exact ⟨ε, hs, (local_sign_lift_iff hs).mp h⟩
  · rintro ⟨ε, hs, h⟩
    exact ⟨ε, hs, (local_sign_lift_iff hs).mpr h⟩

----------------------------------------------------------------
/-- The first positive multiple of n! is the only one inside this interval. -/
theorem signed_lift_iff_solution (hn : 4 ≤ n) {m : ℕ} (hm : 1 < m)
    (hbound : (m : ℝ) < Real.sqrt (2 * (n.factorial : ℝ) + 1)) :
    HasSignedLift (alternatingGroup (Fin n)) m ↔ IsSolution n m := by
  rw [signed_lift_iff_modular_root hn, IsSolution]
  have hs : 1 < m ^ 2 := by nlinarith
  have ht : m ^ 2 < 2 * n.factorial + 1 := by
    exact_mod_cast (Real.lt_sqrt (Nat.cast_nonneg m)).mp hbound
  have heq : (m : ℤ) ^ 2 - 1 = ((m ^ 2 - 1 : ℕ) : ℤ) := by
    rw [Nat.cast_sub hs.le, Nat.cast_pow, Nat.cast_one]
  rw [heq, Int.natCast_dvd_natCast]
  constructor
  · intro hd
    have := Nat.eq_of_dvd_of_lt_two_mul (by omega) hd (by omega)
    omega
  · intro h
    rw [← h, Nat.add_sub_cancel]

----------------------------------------------------------------
/-- The degree-and-sign test for virtual characters is exact. In the stated
range on the alternating group it recovers precisely the numerical equation. -/
theorem alternating_local_extension (hn : 4 ≤ n) :
    (∀ (m : ℤ) (ε : ℕ → ℤ), SignChoice (Nat.card (alternatingGroup (Fin n))) ε →
      ((∃ V W : FDRep ℂ (alternatingGroup (Fin n)), LocalSigns m ε (V.character - W.character)) ↔
        SignCongruences (Nat.card (alternatingGroup (Fin n))) m ε)) ∧
    ∀ m : ℕ, 1 < m → (m : ℝ) < Real.sqrt (2 * (n.factorial : ℝ) + 1) →
      (HasSignedLift (alternatingGroup (Fin n)) m ↔ IsSolution n m) :=
  ⟨fun _ _ hs => local_sign_lift_iff hs, fun _ => signed_lift_iff_solution hn⟩

end Brocard.Alternating
