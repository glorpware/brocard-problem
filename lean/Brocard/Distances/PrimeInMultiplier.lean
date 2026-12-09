import Mathlib.Data.Nat.Prime.Defs
import Brocard.Distances.DifferenceIdentity

/-!
Claim M4.3: with a positive shift, some prime of b divides R − 1.
-/

namespace Brocard.CommonBase

/-- A positive common shift forces some base prime to divide the multiplier minus one. -/
theorem prime_in_multiplier {b i d F R p : ℕ} (hF : 0 < F)
    (hp : 0 < p) (h₁ : F+p=b^i) (h₂ : F*R+p=b^(i+d)) :
    ∃ q, q.Prime ∧ q ∣ b ∧ q ∣ R-1 := by
  by_contra! hc
  have co : b.Coprime (R-1) := Nat.coprime_of_dvd hc
  have hdiv : b^i ∣ F*(R-1) :=
    ⟨b^d-1, difference_identity h₁ h₂⟩
  have hsmall := Nat.le_of_dvd hF ((co.pow_left i).dvd_of_dvd_mul_right hdiv)
  omega

end Brocard.CommonBase
