import Brocard.Arithmetic.DyadicProfileResidue

/-! Claim A11.8: every profile follows from the explicitly specified prime cells. -/

namespace Brocard.Dyadic

/-- A prime in each quotient cell `2^s + r` realizes every binary factorial
profile. The conclusion also records their common ambient interval, without
rounding or open-endpoint ambiguity. No assertion about prime distribution is
assumed implicitly: existence in every cell is the displayed hypothesis. -/
theorem all_profiles_of_prime_cells (T s : ℕ)
    (hcells : ∀ r : Fin (2 ^ s), ∃ p : ℕ,
      p.Prime ∧ T < p ^ 2 ∧
      (2 ^ s + r.val) * p ≤ T ∧ T < (2 ^ s + r.val + 1) * p) :
    ∀ r : Fin (2 ^ s), ∃ p : ℕ,
      p.Prime ∧ T < p ^ 2 ∧ T < 2 * (2 ^ s) * p ∧ (2 ^ s) * p ≤ T ∧
      ∀ i : Fin s,
        ((T / 2 ^ i.val).factorial.factorization p) % 2 =
          (r.val / 2 ^ i.val) % 2 := by
  intro r
  obtain ⟨p, hp, hb, hl, hu⟩ := hcells r
  have hr : r.val < 2 ^ s := r.isLt
  have htop : 2 ^ s + r.val + 1 ≤ 2 * (2 ^ s) := by omega
  have hlow : 2 ^ s ≤ 2 ^ s + r.val := Nat.le_add_right _ _
  refine ⟨p, hp, hb, hu.trans_le (Nat.mul_le_mul_right p htop),
    (Nat.mul_le_mul_right p hlow).trans hl, ?_⟩
  apply (factorial_profile_iff_residue hp hb r).mpr
  have hj : T / p = 2 ^ s + r.val :=
    Nat.div_eq_of_lt_le (by simpa only [Nat.mul_comm] using hl)
      (by simpa only [Nat.mul_comm] using hu)
  rw [hj, Nat.add_mod, Nat.mod_self, Nat.zero_add, Nat.mod_mod,
    Nat.mod_eq_of_lt r.isLt]

end Brocard.Dyadic
