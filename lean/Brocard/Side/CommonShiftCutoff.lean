import Mathlib
import Brocard.Side.OffsetDichotomy

/-!
Claim N2.6: a shift shared by F and (N+1)F, with N+1 a power, forces F < N·|p|².
-/

namespace Brocard.RatioGap

/-- A universal quadratic bound on the original positive target divided by
    its multiplier minus one. Signed offsets are allowed. -/
theorem common_shift_cutoff {F a x y p N : ℤ} {d : ℕ}
    (hN : 2 ≤ N) (ha : 0 ≤ a) (hx : 0 ≤ x) (hy : 1 ≤ y) (hp : p ≠ 0)
    (hr : a^(d+2) = N+1) (hf : x^(d+2)=F+p) (hg : y^(d+2)=(N+1)*F+p) :
    F < N * |p|^2 := by
  have hHg : 1 ≤ |p| := by have := abs_pos.mpr hp; omega
  have hD := offset_dichotomy (r:=d+1) ha hx (by omega : 0 ≤ y) hf (hr ▸ hg)
  rcases hD with ⟨_, hzero⟩ | hsize
  · rw [hr] at hzero
    have ht : N*p=0 := by linarith
    exact False.elim ((mul_ne_zero (by omega) hp) ht)
  · have hdiff : p - a^((d+1)+1)*p = -(N*p) := by rw [hr]; ring
    rw [hdiff, abs_neg, abs_mul, abs_of_nonneg (by omega : 0 ≤ N)] at hsize
    have h1 := (pow_le_pow_left₀ (show 0 ≤ y by omega) (le_max_left y (a*x)) (d+1)).trans hsize
    have h2 := pow_le_pow_left₀ (pow_nonneg (show 0 ≤ y by omega) (d+1)) h1 2
    have h3 : y^(d+2) ≤ (y^(d+1))^2 := by
      rw [← pow_mul]
      exact pow_le_pow_right₀ hy (by omega)
    have h4 : (N+1)*F+p ≤ (N*|p|)^2 := hg ▸ (h3.trans h2)
    have hbig := mul_le_mul_of_nonneg_right hN (sq_nonneg |p|)
    have hsq := mul_le_mul_of_nonneg_right hHg (show 0 ≤ |p| by positivity)
    have hs : 0 < N*|p|^2+p := by nlinarith [neg_le_abs p]
    by_contra! hn
    have hz := mul_le_mul_of_nonneg_left hn (show 0 ≤ N+1 by omega)
    nlinarith

end Brocard.RatioGap
