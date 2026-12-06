import Mathlib

/-!
Claim H1.14: 6! lies 44 above the square below it, so no c > 11/9 can satisfy
n! − ⌊√n!⌋² ≥ c·n² for all n ≥ 6.
-/

namespace Brocard.SharpBoundary

/-- The example attaining the actual quadratic lower bound. -/
theorem six_gap : (6 : ℕ).factorial - (6 : ℕ).factorial.sqrt^2 = 44 := by
  rw [show (6:ℕ).factorial=26^2+44 by decide, Nat.sqrt_add_eq' 26 (by decide : 44≤26+26)]
  decide

/-- No uniform lower bound of this form can have a coefficient above 11/9. -/
theorem coefficient_ceiling {c : ℝ}
    (h : ∀ n : ℕ, 6≤n → c*(n:ℝ)^2 ≤ ((n.factorial-n.factorial.sqrt^2 : ℕ):ℝ)) :
    c ≤ 11/9 := by
  have atSix := h 6 (le_refl 6)
  rw [six_gap] at atSix
  norm_num at atSix ⊢
  linarith

end Brocard.SharpBoundary
