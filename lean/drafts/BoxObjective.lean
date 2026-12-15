import Mathlib

/-!
Claim C10.56. Maximizing over off-diagonal entries with |1 + d| ≤ w
gives the support function determined by the absolute lag sums.

Uncompiled draft. Takes the finite trace expansion as input and proves
the box maximum including zero autocorrelation coefficients.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Finset

/-- The sign of each diagonal sum chooses the maximizing endpoint. -/
theorem lag_box_greatest {ι : Type*} (s : Finset ι) (a w : ι → ℝ)
    (D : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    IsGreatest {y : ℝ | ∃ d : ι → ℝ, (∀ i ∈ s, |1 + d i| ≤ w i) ∧
      y = D + 2 * ∑ i ∈ s, d i * a i}
      (D + 2 * ∑ i ∈ s, (-a i + w i * |a i|)) := by
  constructor
  · let d := fun i => if 0 ≤ a i then w i - 1 else -w i - 1
    refine ⟨d, ?_, ?_⟩
    · intro i hi
      have hw' := hw i hi
      apply abs_le.mpr
      dsimp only [d]
      split <;> constructor <;> linarith
    · congr 2
      refine sum_congr rfl fun i _ => ?_
      dsimp only [d]
      split
      next h =>
        rw [abs_of_nonneg h]
        ring
      next h =>
        rw [abs_of_neg (lt_of_not_ge h)]
        ring
  · rintro _ ⟨d, hd, rfl⟩
    refine add_le_add le_rfl (mul_le_mul_of_nonneg_left (sum_le_sum ?_) (by norm_num))
    intro i hi
    have h := mul_le_mul_of_nonneg_right (hd i hi) (abs_nonneg (a i))
    rw [← abs_mul] at h
    nlinarith only [(le_abs_self _).trans h]

end Brocard.Draft.Kernel
