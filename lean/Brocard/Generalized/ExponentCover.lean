import Mathlib

/-!
Claim J3.1: every k ≥ 3 is divisible by 4 or by an odd prime.
-/

namespace Brocard.GeneralPower

/-- Every exponent at least 3 is detected by either 4 or an odd prime divisor. -/
theorem exponent_cover {k : ℕ} (hk : 3 ≤ k) :
    4 ∣ k ∨ ∃ q : ℕ, q.Prime ∧ 3 ≤ q ∧ q ∣ k := by
  by_cases h2 : 2 ∣ k
  · obtain ⟨t,ht⟩ := h2
    by_cases hd : 2 ∣ t
    · left
      obtain ⟨u,hu⟩ := hd
      exact ⟨u, by omega⟩
    · right
      have ht1 : t ≠ 1 := by omega
      obtain ⟨q,hq,hqt⟩ := Nat.exists_prime_and_dvd ht1
      have hne : q ≠ 2 := by rintro rfl; exact hd hqt
      exact ⟨q,hq,by have h := hq.two_le; omega, dvd_trans hqt ⟨2,by omega⟩⟩
  · right
    obtain ⟨q,hq,hqk⟩ := Nat.exists_prime_and_dvd (by omega : k ≠ 1)
    have hne : q ≠ 2 := by rintro rfl; exact h2 hqk
    exact ⟨q,hq,by have h := hq.two_le; omega,hqk⟩

end Brocard.GeneralPower
