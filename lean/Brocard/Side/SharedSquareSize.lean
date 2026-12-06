import Mathlib
import Brocard.Side.SharedSquareFactorization

/-!
Claim N2.5: a nonzero shared square shift bounds ax + y by (a²−1)|p|.
-/

namespace Brocard.RatioGap

theorem square_size {F a x y p : ℤ} (ha : 2 ≤ a) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hp : p ≠ 0) (hf : x^2=F+p) (hg : y^2=a^2*F+p) :
    a*x+y ≤ (a^2-1)*|p| := by
  have hpos : 0 < a^2-1 := by nlinarith
  have h := congrArg abs (square_factorization hf hg)
  rw [abs_mul, abs_mul, abs_of_pos hpos, abs_of_nonneg (by positivity : 0 ≤ a*x+y)] at h
  have hdiff : a*x-y ≠ 0 := by
    intro hz
    have hs := square_factorization hf hg
    rw [hz, zero_mul] at hs
    exact (mul_ne_zero hpos.ne' hp) hs.symm
  have habs : 1 ≤ |a*x-y| := by have := abs_pos.mpr hdiff; omega
  have := mul_le_mul_of_nonneg_right habs (show 0 ≤ a*x+y by positivity)
  linarith

end Brocard.RatioGap
