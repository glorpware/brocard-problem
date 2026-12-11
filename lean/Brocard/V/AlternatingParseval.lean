-- --- Imports --- --

import Mathlib

/-!
Claim V5.8. For d integers with sum m, let r be the remainder of m modulo d.
Then d times the sum of their squares minus m² is at least r(d − r).
The integers may be negative, as happens for multiplicities of a virtual character.
-/

namespace Brocard.Alternating

-- --- Integer multiplicities --- --

----------------------------------------------------------------
/-- Consecutive integers q and q + 1 have no integer strictly between them. -/
private theorem consecutive_square_bound (q z : ℤ) :
    (2 * q + 1) * z - q * (q + 1) ≤ z ^ 2 := by
  have h : 0 ≤ (z - q) * (z - q - 1) := by
    by_cases hz : q < z
    · exact mul_nonneg (by omega) (by omega)
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  nlinarith only [h]

----------------------------------------------------------------
/-- The remainder bounds the contribution away from the identity in Parseval's formula. -/
theorem residue_mul_complement_le {d : ℕ} {m : ℤ} (b : Fin d → ℤ)
    (hm : ∑ i, b i = m) :
    (m % (d : ℤ)) * ((d : ℤ) - m % (d : ℤ)) ≤
      (d : ℤ) * (∑ i, b i ^ 2) - m ^ 2 := by
  let q := m / (d : ℤ)
  have hsum : (2 * q + 1) * m - (d : ℤ) * (q * (q + 1)) ≤ ∑ i, b i ^ 2 := by
    have h := Finset.sum_le_sum (s := Finset.univ)
      (fun i _ => consecutive_square_bound q (b i))
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hm, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h
    exact h
  calc
    _ = (d : ℤ) * ((2 * q + 1) * m - d * (q * (q + 1))) - m ^ 2 := by
      rw [Int.emod_def]
      dsimp [q]
      ring
    _ ≤ _ := sub_le_sub (mul_le_mul_of_nonneg_left hsum (by positivity)) le_rfl

end Brocard.Alternating
