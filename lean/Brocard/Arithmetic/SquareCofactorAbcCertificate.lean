import Mathlib.Data.Rat.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.NormNum

/-!
Claim A9.19: exact scalar certificates used in the conditional square-cofactor bound.
The main theorem checks the integer-power contradiction after the abc height bound
and the Pell growth bound have been supplied. It does not prove abc or the prime
number theorem. The helper checks the sixteen-band rational margin exactly.
-/

namespace Brocard.Packing

/-- Sixteen fixed odd-valuation prime bands already give a positive abc margin. -/
theorem sixteen_band_abc_margin :
    (3 / 2 : ℚ) *
        (∑ j ∈ Finset.range 16,
          ((1 : ℚ) / (2 * j + 1) - 1 / (2 * j + 2))) - 101 / 100 =
        18289200427 / 2750543864640 ∧
      (0 : ℚ) < 18289200427 / 2750543864640 := by
  norm_num [Finset.sum_range_succ]

/-- A purely integer certificate rules out simultaneous large-index Pell growth
and the powered abc height estimate. The analytic inputs are explicit hypotheses. -/
theorem square_cofactor_abc_integer_contradiction {D R B x : ℕ}
    (hgrowth : 16 * D ^ 3 < x ^ 2)
    (hheight : (x + 1) ^ 100 < (2 * B) ^ 100 * R ^ 101)
    (hbudget : B ^ 100 * R ^ 101 ≤ 2 ^ 100 * D ^ 150) : False := by
  have hpow : (16 * D ^ 3) ^ 50 < (x ^ 2) ^ 50 :=
    pow_lt_pow_left₀ hgrowth (Nat.zero_le _) (by decide)
  have hlow : 2 ^ 200 * D ^ 150 < x ^ 100 := by
    simpa only [mul_pow, ← pow_mul, show 3 * 50 = 150 by decide,
      show 2 * 50 = 100 by decide, show (16 : ℕ) ^ 50 = 2 ^ 200 by norm_num] using hpow
  have hhigh : (2 * B) ^ 100 * R ^ 101 ≤ 2 ^ 200 * D ^ 150 := by
    calc
      (2 * B) ^ 100 * R ^ 101 = 2 ^ 100 * (B ^ 100 * R ^ 101) := by
        rw [mul_pow, mul_assoc]
      _ ≤ 2 ^ 100 * (2 ^ 100 * D ^ 150) := Nat.mul_le_mul_left _ hbudget
      _ = 2 ^ 200 * D ^ 150 := by rw [← mul_assoc, ← pow_add]
  have hx : x ^ 100 ≤ (x + 1) ^ 100 := Nat.pow_le_pow_left (Nat.le_succ x) 100
  exact (not_lt_of_ge (hx.trans (hheight.le.trans hhigh))) hlow

/-- Both independent arithmetic checks in the claim, audited together. -/
theorem square_cofactor_certificates :
    ((3 / 2 : ℚ) *
      (∑ j ∈ Finset.range 16, ((1 : ℚ) / (2 * j + 1) - 1 / (2 * j + 2))) - 101 / 100 =
      18289200427 / 2750543864640 ∧ (0 : ℚ) < 18289200427 / 2750543864640) ∧
    ∀ D R B x : ℕ, 16 * D ^ 3 < x ^ 2 → (x + 1) ^ 100 < (2 * B) ^ 100 * R ^ 101 →
      B ^ 100 * R ^ 101 ≤ 2 ^ 100 * D ^ 150 → False :=
  ⟨sixteen_band_abc_margin, fun _ _ _ _ => square_cofactor_abc_integer_contradiction⟩

end Brocard.Packing
