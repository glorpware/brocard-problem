import Mathlib

/-!
Claim A8.43: let q,n,ℓ,M be real, q≥5, n≥200, q≤n, ℓ≥13, q≤13 or q≥17, and

    (q−1)(ℓ−2) ≤ (3q−1)/n + 2qM.

There is a contradiction if M≤13ℓ/50+16/25 when q≤13, and (q−1)M≤2q+(41/10)(ℓ−3) when q≥17.

The analytic upper bounds are hypotheses.
-/

namespace Brocard.OddCapacity

theorem explicit_exponent_margin {q n ell M : ℝ}
    (hq : 5 ≤ q) (hn : 200 ≤ n) (hqn : q ≤ n) (hell : 13 ≤ ell)
    (hcap : (q - 1) * (ell - 2) ≤ (3 * q - 1) / n + 2 * q * M)
    (hcases : q ≤ 13 ∨ 17 ≤ q)
    (hsmall : q ≤ 13 → M ≤ (13 / 50) * ell + 16 / 25)
    (hlarge : 17 ≤ q → (q - 1) * M ≤ 2 * q + (41 / 10) * (ell - 3)) :
    False := by
  have hn0 : 0 < n := by linarith
  have hq0 : 0 < 2 * q := by linarith
  rcases hcases with h13 | h17
  · have he : (3 * q - 1) / n ≤ 2 * q / 100 := by
      apply (div_le_iff₀ hn0).mpr
      nlinarith [mul_nonneg (show 0 ≤ q by linarith)
        (show 0 ≤ n - 200 by linarith)]
    have hm := mul_nonneg (show 0 ≤ q / 5 - 1 by linarith)
      (show 0 ≤ ell - 2 by linarith)
    have hlow : (2 / 5) * (ell - 2) - 1 / 100 ≤ M := by
      by_contra! h
      have hh := mul_pos hq0 (sub_pos.mpr h)
      nlinarith only [hcap, he, hm, hh]
    linarith only [hlow, hsmall h13, hell]
  · have he : (3 * q - 1) / n ≤ 3 := by
      apply (div_le_iff₀ hn0).mpr
      linarith
    have hq1 : 0 ≤ q - 1 := by linarith
    have hcap' := mul_le_mul_of_nonneg_left hcap hq1
    have he' := mul_le_mul_of_nonneg_left he hq1
    have hlow : (q - 2) / 2 * (ell - 2) - 3 / 2 ≤ (q - 1) * M := by
      by_contra! h
      have hh := mul_pos hq0 (sub_pos.mpr h)
      nlinarith only [hcap', he', hh, hell]
    have hcross := mul_nonneg (show 0 ≤ q - 17 by linarith)
      (show 0 ≤ ell - 13 by linarith)
    nlinarith only [hlow, hlarge h17, hcross, h17, hell]

end Brocard.OddCapacity
