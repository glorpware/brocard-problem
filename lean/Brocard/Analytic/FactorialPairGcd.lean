import Mathlib.Data.Int.GCD
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.LinearCombination

/-! Claim C5.12. Suppose two products of consecutive integers differ by an integer
factor R greater than one. Choose either member of each pair. The square of their
gcd is at most R times the absolute value of the first choice plus the absolute
value of the second. -/

namespace Brocard.Analytic

/-- Writing a pair as `u * (u + 1)` allows either chosen member: for the
positive pair `a, a + 1`, take `u = a` or `u = -(a + 1)`. -/
theorem factorial_pair_gcd_bound {u v R : ℤ} (hu : u ≠ 0) (hR : 1 < R)
    (hprod : v * (v + 1) = R * (u * (u + 1))) :
    (Int.gcd u v : ℤ) ^ 2 ≤ R * |u| + |v| := by
  have hid : R * u - v = v ^ 2 - R * u ^ 2 := by
    linear_combination -hprod
  have hdiv : (Int.gcd u v : ℤ) ^ 2 ∣ R * u - v := by
    rw [hid]
    exact dvd_sub (pow_dvd_pow_of_dvd (Int.gcd_dvd_right u v) 2)
      (dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd (Int.gcd_dvd_left u v) 2) R)
  have hne : R * u - v ≠ 0 := by
    intro hzero
    have hv : v = R * u := (sub_eq_zero.mp hzero).symm
    rw [hv] at hprod
    have hvanish : R * (R - 1) * u ^ 2 = 0 := by linear_combination hprod
    exact (mul_ne_zero (mul_ne_zero (by omega) (by omega)) (pow_ne_zero 2 hu)) hvanish
  calc
    _ ≤ |R * u - v| := Int.le_of_dvd (abs_pos.mpr hne) ((dvd_abs _ _).mpr hdiv)
    _ ≤ |R * u| + |v| := abs_sub _ _
    _ = _ := by rw [abs_mul, abs_of_nonneg (by omega : 0 ≤ R)]

end Brocard.Analytic
