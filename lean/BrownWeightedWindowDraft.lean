import Mathlib

/-!
Unregistered auxiliary draft for the weighted sliding-window continuation
(2026-12-11). No Lean build or axiom audit was possible on this host.
These lemmas do not formalize the weighted integrals, analytic prime
estimates, Vandermonde argument or either counting theorem.
-/

namespace Brocard.WeightedWindowDraft

/-- Absorbing the local cardinality error into a fixed constant. -/
theorem error_absorption {c K L B : ℝ} (hL : 0 < L)
    (hc : 0 ≤ c) (hK : K ≤ B * L) :
    c * K / L ≤ c * B := by
  apply (div_le_iff₀ hL).2
  calc
    c * K ≤ c * (B * L) := mul_le_mul_of_nonneg_left hK hc
    _ = c * B * L := by ring

/-- The two inequalities behind the stable valuation floor, including the
strict lower-prime endpoint. -/
theorem stable_floor_bracket {N H n k p : ℕ} (hlo : k * p ≤ N)
    (hhi : N + H < (k + 1) * p)
    (hn₁ : N ≤ n) (hn₂ : n ≤ N + H) :
    k * p ≤ n ∧ n < (k + 1) * p :=
  ⟨le_trans hlo hn₁, lt_of_le_of_lt hn₂ hhi⟩

/-- Main term of the stable prime-band Chebyshev difference. -/
theorem stable_band_weight {N H k : ℝ} (hk : k ≠ 0)
    (hk1 : k + 1 ≠ 0) :
    k * (N / k - (N + H) / (k + 1)) =
      N / (k + 1) - k * H / (k + 1) := by
  field_simp [hk, hk1] <;> ring

end Brocard.WeightedWindowDraft
