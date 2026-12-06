import Mathlib
import Brocard.Side.SeparatedPowers

/-!
Claim N2.3: offsets of targets in a perfect-power ratio scale exactly or differ a lot.
-/

namespace Brocard.RatioGap

/-- Different perturbations of targets in a perfect-power ratio either scale
    exactly with the targets or have a large discrepancy. -/
theorem offset_dichotomy {F a x y p q : ℤ} {r : ℕ}
    (ha : 0 ≤ a) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hxF : x^(r+1) = F+p) (hyF : y^(r+1) = a^(r+1)*F+q) :
    (y = a*x ∧ q = a^(r+1)*p) ∨
      max y (a*x)^r ≤ |q - a^(r+1)*p| := by
  have hid : y^(r+1) - (a*x)^(r+1) = q - a^(r+1)*p := by
    rw [mul_pow, hxF, hyF]; ring
  by_cases h : y = a*x
  · left; exact ⟨h, by rw [h, sub_self] at hid; linarith⟩
  · right; rw [← hid]; exact separated_powers hy (mul_nonneg ha hx) h r

end Brocard.RatioGap
