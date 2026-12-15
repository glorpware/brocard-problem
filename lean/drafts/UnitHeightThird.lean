import Mathlib

/-!
Claim A4.59, third reduction. Two pairs of integer equations force
h ∣ K²(pq + KL⁴) and j ∣ L²(pq − K⁴L), without cancelling K or L.
At K = L = 1 the range 0 < pq < j forces pq = 1 and h ∣ 2.

Uncompiled draft. The inequalities placing the multiples in their
respective intervals are proved separately in the written argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

variable {u v e f K L h j p q : ℤ}

theorem third_pair (hu : e * f * L - K ^ 2 = u * h)
    (hv : e * f * K + L ^ 2 = v * j)
    (hp : e * p = h * j + K * L ^ 2) (hq : f * q = h * j - K ^ 2 * L) :
    h ∣ K ^ 2 * (p * q + K * L ^ 4) ∧ j ∣ L ^ 2 * (p * q - K ^ 4 * L) := by
  let W := h * j + K * L * (L - K)
  have prod : e * f * (p * q) + K ^ 3 * L ^ 3 = h * j * W := by
    dsimp only [W]
    linear_combination f * q * hp + (h * j + K * L ^ 2) * hq
  constructor
  · exact ⟨L * j * W - u * (p * q), by linear_combination L * prod - p * q * hu⟩
  · exact ⟨v * (p * q) - K * h * W, by linear_combination p * q * hv - K * prod⟩

theorem unit_case (hu : e * f - 1 = u * h) (hv : e * f + 1 = v * j)
    (hp : e * p = h * j + 1) (hq : f * q = h * j - 1)
    (hpq : 0 < p * q) (hj : p * q < j) : p * q = 1 ∧ h ∣ 2 := by
  have both : h ∣ p * q + 1 ∧ j ∣ p * q - 1 := by
    simpa only [one_pow, one_mul, mul_one] using
      (third_pair (K := 1) (L := 1) (u := u) (v := v) (e := e) (f := f)
        (p := p) (q := q) (h := h) (j := j) (by simpa using hu) (by simpa using hv)
        (by simpa using hp) (by simpa using hq))
  have eq := sub_eq_zero.mp (Int.eq_zero_of_abs_lt_dvd both.2
    (abs_lt.mpr ⟨by omega, by omega⟩))
  exact ⟨eq, by simpa [eq] using both.1⟩

end Brocard.Draft.UnitHeight
