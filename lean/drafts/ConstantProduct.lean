import drafts.CyclicTransition

/-!
Claim A4.50 (TD14). The negative inverse of the cyclic coefficient
selects the only possible constant product D. Once the three agreement
quotients are positive integers, a completion exists exactly when this
residue divides their greatest common divisor.

Uncompiled draft. The equivalence refers to the three agreement
divisibilities and the cyclic certificate. Checking that a prescribed
list of blocks realizes the products is a separate condition.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

def constantProduct (M R : ℕ) : ℕ := (-((R : ZMod M)⁻¹)).val

theorem inverse_certificate {M R : ℕ} (hm : 1 < M) (hc : M.Coprime R) :
    0 < constantProduct M R ∧ constantProduct M R < M ∧ M ∣ 1 + constantProduct M R * R := by
  letI : NeZero M := ⟨by omega⟩
  have hd : M ∣ 1 + constantProduct M R * R := by
    rw [← ZMod.natCast_eq_zero_iff, Nat.cast_add, Nat.cast_one, Nat.cast_mul,
      constantProduct, ZMod.natCast_zmod_val, neg_mul, mul_comm, ZMod.coe_mul_inv_eq_one R hc.symm]
    exact add_neg_cancel _
  refine ⟨?_, ZMod.val_lt _, hd⟩
  by_contra! h
  have hz : constantProduct M R = 0 := by omega
  rw [hz, zero_mul, add_zero, Nat.dvd_one] at hd
  omega

theorem constant_unique {M R D : ℕ} (hm : 1 < M) (hc : M.Coprime R)
    (hlt : D < M) (hd : M ∣ 1 + D * R) : D = constantProduct M R := by
  obtain ⟨_, hlt', hd'⟩ := inverse_certificate hm hc
  have h := (Nat.modEq_zero_iff_dvd.mpr hd).trans (Nat.modEq_zero_iff_dvd.mpr hd').symm
  have hprod := Nat.ModEq.add_left_cancel' 1 h
  exact (Nat.ModEq.cancel_right_of_coprime hc hprod).eq_of_lt_of_lt hlt hlt'

/-- The upper bound on the first quotient is supplied by Δ₁₂ < p₂ q₁ ≤ M. -/
theorem completion_iff {M R a b c : ℕ} (hm : 1 < M) (hc : M.Coprime R)
    (ha : 0 < a) (hlt : a < M) :
    (∃ D : ℕ, 0 < D ∧ D ∣ a ∧ D ∣ b ∧ D ∣ c ∧ M ∣ 1 + D * R) ↔
      constantProduct M R ∣ Nat.gcd a (Nat.gcd b c) := by
  simp only [Nat.dvd_gcd_iff]
  constructor
  · rintro ⟨D, _, h₁, h₂, h₃, h₄⟩
    rw [← constant_unique hm hc ((Nat.le_of_dvd ha h₁).trans_lt hlt) h₄]
    exact ⟨h₁, h₂, h₃⟩
  · rintro ⟨h₁, h₂, h₃⟩
    obtain ⟨h, _, hd⟩ := inverse_certificate hm hc
    exact ⟨constantProduct M R, h, h₁, h₂, h₃, hd⟩

end Brocard.Draft.UnitHeight
