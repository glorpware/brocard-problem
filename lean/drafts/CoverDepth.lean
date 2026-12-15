import Mathlib

/-!
Claim B8.139. If the list budget works below a lower score and fails
at or above an upper score, the least positive j is between the
two reciprocal cutoffs with at most one extra unit from rounding.

Uncompiled draft. The two uniform, fixed-margin tests are hypotheses.
The predicate can describe different precision grids at different j.
-/

set_option autoImplicit false

namespace Brocard.Draft.Cover

theorem depth_bracket (works : ℕ → Prop) {L a b : ℝ}
    (hL : 0 < L) (ha : 0 < a) (hb : 0 < b)
    (lo : ∀ j : ℕ, 0 < j → L / (j : ℝ) ≤ a → works j)
    (hi : ∀ j : ℕ, 0 < j → b ≤ L / (j : ℝ) → ¬works j) :
    ∃ j : ℕ, 0 < j ∧ works j ∧ (∀ k, 0 < k → works k → j ≤ k) ∧
      L / b < j ∧ (j : ℝ) < L / a + 1 := by
  classical
  have hc := Nat.ceil_pos.mpr (div_pos hL ha)
  have hw : works ⌈L / a⌉₊ := by
    apply lo _ hc
    have hd : 0 < (⌈L / a⌉₊ : ℝ) := by exact_mod_cast hc
    rw [div_le_iff₀ hd, mul_comm]
    exact (div_le_iff₀ ha).mp (Nat.le_ceil _)
  have ex : ∃ j, 0 < j ∧ works j := ⟨_, hc, hw⟩
  let j := Nat.find ex
  obtain ⟨hj, h⟩ : 0 < j ∧ works j := Nat.find_spec ex
  have hmin : ∀ k, 0 < k → works k → j ≤ k :=
    fun _ hk hk' => Nat.find_min' ex ⟨hk, hk'⟩
  refine ⟨j, hj, h, hmin, ?_, ?_⟩
  · have hlt : L / (j : ℝ) < b := lt_of_not_ge fun hh => hi j hj hh h
    have hj' : 0 < (j : ℝ) := by exact_mod_cast hj
    rw [div_lt_iff₀ hb, mul_comm]
    exact (div_lt_iff₀ hj').mp hlt
  · refine lt_of_le_of_lt ?_ (Nat.ceil_lt_add_one (div_pos hL ha).le)
    exact_mod_cast hmin _ hc hw

end Brocard.Draft.Cover
