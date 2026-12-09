import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Order.Basic
import Brocard.Distances.DifferenceIdentity

/-!
Claim M4.5: a divisor of F coprime to b is smaller than R − 1.
-/

namespace Brocard.CommonBase

/-- Every divisor of the smaller factorial that is coprime to the base must fit
strictly below the factorial multiplier minus one. -/
theorem coprime_divisor_lt {b i d F R p C : ℕ} (hR : 1 < R)
    (hp : 0 < p) (hF : 0 < F) (hCF : C ∣ F) (hCb : C.Coprime b)
    (h₁ : F+p=b^i) (h₂ : F*R+p=b^(i+d)) : C<R-1 := by
  have heq := difference_identity h₁ h₂
  have hdiv : C ∣ b^i*(b^d-1) := heq ▸ (hCF.trans (dvd_mul_right F (R-1)))
  have hsmall := (hCb.pow_right i).dvd_of_dvd_mul_left hdiv
  have hh : b^d-1 < R-1 := by
    by_contra! h
    have hlow := Nat.mul_le_mul_left (b^i) h
    rw [← heq,h₁.symm,Nat.add_mul] at hlow
    have : 0 < p*(R-1) := Nat.mul_pos hp (by omega)
    omega
  by_cases hzero : b^d-1=0
  · rw [hzero,mul_zero] at heq
    rcases Nat.mul_eq_zero.mp heq with hz|hz
    · omega
    · omega
  · exact (Nat.le_of_dvd (Nat.pos_of_ne_zero hzero) hsmall).trans_lt hh

end Brocard.CommonBase
