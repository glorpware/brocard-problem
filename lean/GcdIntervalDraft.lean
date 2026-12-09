import Mathlib

/-!
Draft auxiliary scalar lemma for J8.8. Not compiled in this continuation.
The equality of gcd valuations with min(a,k*v) is the mathematical input.
No claim of a complete formalization of the interval formula is made.
-/

namespace Brocard.GcdIntervalDraft

theorem valuation_stratum (a b k v : ℕ) :
    min a (k * v) = b ↔
      (b = a ∧ a ≤ k * v) ∨ (b < a ∧ b = k * v) := by
  by_cases h : a ≤ k * v
  · rw [min_eq_left h]
    omega
  · have h' : k * v ≤ a := by omega
    rw [min_eq_right h']
    omega

end Brocard.GcdIntervalDraft
