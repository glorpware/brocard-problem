import Mathlib
import Brocard.Side.CommonShiftCutoff

/-!
Claim N2.7: if j ≥ 1, k ≥ 2, j + 2 = a^k, p ≠ 0 and (j+1)! + p, (j+2)! + p are both k-th
powers of integers, then j! < p².
-/

namespace Brocard.RatioGap

/-- At successive factorials in a perfect-power ratio, a nonzero common
    signed shift has square larger than the factorial preceding the pair.
    Both supplied roots may be arbitrary integers. -/
theorem factorial_pair_cutoff {j a d : ℕ} {x y p : ℤ} (hj : 1 ≤ j) (hp : p ≠ 0)
    (hr : a^(d+2) = j+2)
    (hf : x^(d+2) = (Nat.factorial (j+1) : ℤ)+p)
    (hg : y^(d+2) = (Nat.factorial (j+2) : ℤ)+p) :
    (Nat.factorial j : ℤ) < |p|^2 := by
  let N : ℤ := (j : ℤ)+1
  let F : ℤ := (Nat.factorial (j+1) : ℤ)
  have hj' : (1:ℤ) ≤ j := by exact_mod_cast hj
  have hN : 2 ≤ N := by dsimp [N]; omega
  have hfp : 0 < (Nat.factorial j : ℤ) := by exact_mod_cast Nat.factorial_pos _
  have hF : F = N*(Nat.factorial j : ℤ) := by simp [F, N, Nat.factorial_succ]
  have hG : (Nat.factorial (j+2) : ℤ) = (N+1)*F := by
    simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add_one, N, F]
  have hca : (a:ℤ)^(d+2)=N+1 := by
    dsimp [N]; exact_mod_cast hr
  have hH : 1 ≤ |p| := by have := abs_pos.mpr hp; omega
  by_cases hf0 : 0 ≤ F+p
  · have hg0 : 0 < (N+1)*F+p := by nlinarith [show 0 < F by positivity, hN]
    have hx : |x|^(d+2)=F+p := by rw [pow_abs, hf, abs_of_nonneg hf0]
    have hy : |y|^(d+2)=(N+1)*F+p := by rw [pow_abs, hg, hG, abs_of_pos hg0]
    have hy1 : 1 ≤ |y| := by
      by_contra! h
      have hz : |y|=0 := by have := abs_nonneg y; omega
      rw [hz, zero_pow (by omega : d+2 ≠ 0)] at hy
      omega
    have bound := common_shift_cutoff hN (show 0 ≤ (a:ℤ) by positivity)
      (abs_nonneg x) hy1 hp hca hx hy
    rw [hF] at bound
    exact lt_of_mul_lt_mul_left bound (by omega)
  · have h1 : (Nat.factorial j : ℤ) < F := by
      rw [hF]; nlinarith
    have h2 := mul_le_mul_of_nonneg_right hH (show 0 ≤ |p| by positivity)
    nlinarith [neg_le_abs p]

end Brocard.RatioGap
