import Mathlib

/-! Auxiliary integer-band lemma, uncompiled draft. Not a proof of the
analytic repeated-root counting theorem or of Legendre's formula. -/

namespace Brocard.Analytic

theorem stable_factorial_band_quotient {N H p j n : ℕ}
    (hp : 0 < p) (hlo : j * p ≤ N) (hhi : N + H < (j + 1) * p)
    (hn₁ : N ≤ n) (hn₂ : n ≤ N + H) :
    n / p = j := by
  apply Nat.le_antisymm
  · have hlt : n / p < j + 1 :=
      (Nat.div_lt_iff_lt_mul hp).2 (lt_of_le_of_lt hn₂ hhi)
    omega
  · exact (Nat.le_div_iff_mul_le hp).2 (le_trans hlo hn₁)

end Brocard.Analytic
