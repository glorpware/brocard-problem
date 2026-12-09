import Mathlib.Data.Nat.Basic

/-! Claim A11.12: denominator-cleared short-interval cell-width comparison. -/

namespace Brocard.Dyadic

/-- Integer power comparison behind the short-interval prime transfer at exponent
`21/40`: it is the denominator-cleared form of a cell width exceeding `x^(21/40)`.
The prime-distribution input itself is not part of this theorem. -/
theorem quotient_cell_power_margin {q T k : ℕ} (hq : 0 < q) (hk : k < 2 * q)
    (hT : (2 * q) ^ 59 ≤ T ^ 19) :
    k ^ 19 * (k + 1) ^ 40 < T ^ 19 := by
  have hk1 : k + 1 ≤ 2 * q := by omega
  have hp19 : k ^ 19 < (2 * q) ^ 19 := Nat.pow_lt_pow_left hk (by decide)
  have hp40 : 0 < (2 * q) ^ 40 := Nat.pow_pos (Nat.mul_pos (by decide) hq)
  calc
    k ^ 19 * (k + 1) ^ 40 ≤ k ^ 19 * (2 * q) ^ 40 :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hk1 40)
    _ < (2 * q) ^ 19 * (2 * q) ^ 40 := Nat.mul_lt_mul_of_pos_right hp19 hp40
    _ = (2 * q) ^ 59 := by rw [← Nat.pow_add]
    _ ≤ T ^ 19 := hT

end Brocard.Dyadic
